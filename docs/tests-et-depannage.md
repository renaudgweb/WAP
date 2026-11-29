# Feuille de route, tests et dépannage

Repères : [V] vérifié · [H] hypothèse · [E] à expérimenter. Chaque étape se valide seule, dans l'ordre. Les étapes 0 à 4 n'émettent aucun signal radio.

## Feuille de route

| # | Étape | Prérequis | Critère de validation | État |
|---|---|---|---|---|
| 0 | Serveur web | apache2, php, php-curl ; dépôt dans `/var/www/html/WAP` ; `AllowOverride FileInfo` | `sh lab/check.sh` : types MIME OK pour les 4 pages et pour le WBMP | à faire |
| 1 | Contenu | libxml2-utils, kannel-extras | `lab/check.sh` : PHP, XML bien formé, WMLC < 1 400 o | **fait** le 29/11/2026 [V] |
| 2 | Passerelle sans radio | kannel + `lab/kannel.conf` | `fakewap` reçoit 200OK sur 9200 et 9201 pour index et test ; requêtes visibles dans `/var/log/kannel/` | **fait** le 29/11/2026 avec Kannel 1.4.5 (config Ubuntu par défaut) et `php -S 127.0.0.1:8080` à la place d'Apache [V] |
| 3 | Cœur GSM simulé | Paquets Osmocom, `lab/osmocom/osmo-msc.cfg`, `fake_trx` + trxcon (à compiler) + `mobile` | Inscription du `mobile` (`show subscriber`), SMS reçu, `show smpp esme` montre `wapgw` lié | à faire [E] |
| 4 | Pont WAP sur SMS | python3 | `--self-test --url …/test.php` : statut 200 de Kannel à travers le pont ; bind accepté par osmo-msc | côté Kannel **fait** le 29/11/2026 (test.php : réponse de 265 o en 3 SMS) [V] ; bind SMPP à faire |
| 5 | Matériel et réglementation | SDR, horloge, enceinte, atténuateurs, SIM, réponse ANFR/Arcep | Inventaire complet, autorisation ou protocole d'essai écrit | à faire |
| 6 | Radio en enceinte | osmo-trx + étape 3 | Le 7110 voit 001-01, s'inscrit et reçoit le SMS envoyé depuis le VTY ; `silent-call ... data-9600-nt` établi | à faire |
| 7 | **WAP sur SMS de bout en bout** | Étapes 4 et 6, profil SMS | `index.php` puis `test.php` s'affichent sur le 7110, images comprises | à faire |
| 8 | **CSD (expérimental)** | Modem GSM, pppd, profil Data | Appel connecté (CLEARMODE dans osmo-mgw), PPP monté, page affichée par le port 9201 | à faire [E] |

## Scénarios de test

Matrice finale à remplir :

| Porteuse | Mode | index | test | cryptos/iss (hors ligne) | Remarques |
|---|---|---|---|---|---|
| SMS | Temporary (9200) | | | | |
| SMS | Continuous (9201) | | | | |
| CSD | Continuous (9201) | | | | |
| CSD | Temporary (9200) | | | | |

Pour chaque case : temps d'affichage, nombre de SMS ou durée de l'appel, extraits de journaux en cas d'échec.

## Diagnostic par couche

| Couche | Outil | Ce qu'on regarde |
|---|---|---|
| Contenu | `lab/check.sh`, `wml_tester -s` | XML, taille WMLC |
| HTTP | `curl -I http://127.0.0.1/WAP/index.php` | `Content-Type: text/vnd.wap.wml` |
| WAP | `fakewap`, journaux Kannel, statut `:13000/status` | Statut WSP, erreurs de compilation, sessions |
| UDP | `tshark -i lo udp portrange 9200-9201` | Requêtes et réponses WSP/WTP |
| Pont | Sortie du pont (`SMS -> UDP`, `UDP -> SMS`) | Réassemblage, taille, nombre de SMS |
| SMPP | `show smpp esme` (VTY msc), `tshark -i lo tcp port 2775` | Bind, deliver_sm et submit_sm, statut |
| GSM | VTY msc/bsc/hlr, `journalctl -u osmo-*` | Inscription, SMS, assignation de canal |
| Radio | GSMTAP (UDP 4729) dans Wireshark, journal osmo-trx | BCCH, RACH, bursts, RLP (`gsmtap-rlp`) |

## Dépannage

| Symptôme | Causes probables | Vérification ou remède |
|---|---|---|
| Le navigateur ou Kannel reçoit `text/html` | `.htaccess` ignoré, ou PHP non exécuté | `AllowOverride FileInfo`, module PHP d'Apache |
| « Service unavailable » sur cryptos/iss | Pas d'Internet (attendu en labo) | Utiliser `test.php` |
| `fakewap` sans réponse | wapbox arrêté, `START_WAPBOX`, mauvais port | `ss -lun \| grep 920` ; `/var/log/kannel/wapbox.log` |
| Statut WSP 0x62 (502) | URL injoignable depuis Kannel (serveur web arrêté, mauvais port) | `curl` depuis la machine Kannel ; `--url` de l'auto-test |
| Statut WSP 0x46 (406) | Requête sans `Accept` compatible : Kannel ne livre pas le WML [V] | Le 7110 envoie ses `Accept` ; un client de test doit envoyer `Accept: application/vnd.wap.wmlc` |
| Autre statut WSP différent de 200 | Erreur côté serveur, ou erreur de compilation WML | `wapbox.log`, `wml_tester -s` |
| Le 7110 affiche une erreur de contenu | Deck trop gros, WML non conforme | `lab/check.sh` ; découper le deck |
| Le pont : `bind refusé` | ESME ou mot de passe différent dans `osmo-msc.cfg`, ou `policy closed` | `show smpp esme`, `--system-id`, `--password` |
| Le pont ne reçoit rien | 9200 attribué à un abonné, ou `default-route` absent | `show subscriber msisdn 9200` ; config SMPP |
| SMS reçus, mais aucune page | Ordre ou format des UDH, minuteurs WTP | Sortie du pont, capture SMPP ; passer en Temporary (9200) |
| osmo-msc ou osmo-bsc ne se connecte pas à osmo-stp | Module `sctp` absent | `sudo modprobe sctp` ; journal d'osmo-stp |
| Le 7110 ne voit pas le réseau | Bande ou ARFCN, puissance, horloge | `show bts 0`, ARFCN 871 (DCS1800) par défaut, `clock-ref`, atténuation |
| Le 7110 voit le réseau mais ne s'inscrit pas | IMSI absente du HLR, authentification, SIM | `show subscriber imsi …` (hlr), `authentication optional` |
| L'appel CSD échoue | Bearer capabilities, modem, CLEARMODE | Journaux msc/mgw, essayer ISDN puis Analogue, `AT+CBST` |

## Risques

| Risque | Niveau | Parade |
|---|---|---|
| Le CSD mobile à mobile ne fonctionne pas | Élevé | L'étape A (SMS) atteint déjà l'objectif ; en dernier recours, IWF maison |
| Réglementation : enceinte non reconnue | Élevé | Réponse écrite de l'ANFR ou de l'Arcep avant l'étape 6 |
| Le 7110 refuse la SIM ou la BTS | Moyen | Plusieurs SIM, GPSDO, sélection manuelle |
| UDH ou minuteurs WTP en SMS | Moyen | Profil Temporary, captures |
| Paquets OsmocomBB incomplets (trxcon) | Moyen | Compiler depuis les sources |
| Kannel peu maintenu, LimeSuite vieillissant | Faible à moyen | Paquets figés, B210 |
| Matériel de 1999 (batterie, écran, clavier) | Moyen | Second exemplaire |
