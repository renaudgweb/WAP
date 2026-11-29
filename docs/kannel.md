# Passerelle WAP : Kannel

Repères : [V] vérifié · [H] hypothèse · [E] à expérimenter. Ce qui suit s'appuie sur Kannel 1.4.5 : paquet Ubuntu `1.4.5-20ubuntu3` et sources Debian `1.4.5-23`.

## Rôle

Un téléphone WAP 1.x ne parle pas HTTP. Il envoie du **WSP** (sur WTP ou sans connexion) au-dessus de **WDP**, et WDP circule sur UDP/IP ou sur SMS. La passerelle :

1. termine WDP, WTP et WSP ;
2. transforme la requête WSP en requête HTTP vers le serveur d'origine (ici Apache) ;
3. **compile** le WML en WMLC (WBXML) et le WMLScript en bytecode ;
4. renvoie la réponse en WSP.

Kannel n'est pas un proxy HTTP complet : il ne transcode pas le HTML en WML [V]. Le contenu doit donc déjà être du WML 1.1, ce qui est le cas des pages du dépôt.

```
WAE (WML 1.1, WMLScript 1.1, WBMP)
WSP     sessions, en-têtes binaires      ┐
WTP     transactions, retransmissions    │ wapbox
WTLS    chiffrement (absent ici)         │
WDP     ports : UDP ou UDH de SMS        ┘ bearerbox
porteuse : CSD + PPP + IP, ou SMS
```

## Ce que fait le paquet Ubuntu [V]

- **Trois démons** : `bearerbox` (porteuses : UDP, SMSC), `wapbox` (pile WAP), `smsbox` (SMS, OTA). `/etc/default/kannel` contient `START_WAPBOX=1`, et la config livrée est déjà une passerelle WAP.
- **Ports UDP** : `wdp-interface-name` ouvre l'écoute sur 9200–9208. 9200 = WSP sans connexion (profil « Temporary » du téléphone), 9201 = WSP sur WTP (« Continuous »), 9202/9203 = variantes WTLS.
- **Pas de WTLS** : `configure` attend `--with-wtls=openssl`, absent de `debian/rules`. « Connection security » doit rester sur **Off**.
- **Pas de pull WAP sur SMS** : le bearerbox n'oriente jamais un SMS entrant vers le wapbox (`bb_smscconn.c`), et le wapbox ne traite que des `wdp_datagram` (`wapbox.c`). Il n'émet des SMS que pour le **Push** (SI/SL, PPG). D'où [`lab/wap_sms_bridge.py`](../lab/wap_sms_bridge.py).
- **OTA** : le groupe `ota-setting` de smsbox envoie un profil de navigateur par SMS (porteuse data/sms, appel isdn/analog, cont = 9201, temp = 9200, PAP/CHAP). C'est une alternative à la saisie manuelle sur le 7110 ; il faut alors un smsbox relié à osmo-msc en SMPP. Facultatif, non testé.
- **HTTPS vers l'origine** : compilé (`--enable-ssl`), inutile ici.
- **Outils `kannel-extras`**, dans `/usr/lib/kannel/test/` : `fakewap` (client WSP/WTP simulé), `wml_tester` (compilateur WML → WMLC), `wapproxy`, `drive_wapbox`, `test_http_server`, `fakesmsc`. `wml_tester -f` **ajoute** à la fin du fichier de sortie au lieu de l'écraser : utiliser un fichier neuf.

## Installation et configuration

```sh
sudo apt install kannel kannel-extras libxml2-utils
sudo cp lab/kannel.conf /etc/kannel/kannel.conf      # changer admin-password
sudo systemctl restart kannel
curl "http://127.0.0.1:13000/status?password=change-me"
```

[`lab/kannel.conf`](../lab/kannel.conf) reprend la config Ubuntu. La seule différence : la page d'administration est accessible en local, avec un mot de passe de remplacement. `wdp-interface-name = "*"` est nécessaire pour les clients PPP de l'étape CSD. Sur un PC relié à un autre réseau, filtrer UDP 9200–9208 ou mettre l'IP du labo.

## Intégration du dépôt (serveur d'origine)

- **Apache** : copier ou lier le dépôt dans `/var/www/html/WAP`, avec `AllowOverride FileInfo` pour que le `.htaccess` (types MIME WAP) s'applique. HTTP simple, sans redirection HTTPS.
- **URL** : Kannel va chercher les URL lui-même. `http://127.0.0.1/WAP/index.php` fonctionne donc comme page d'accueil quand Kannel et Apache sont sur la même machine.
- **Pages** :
  - en-tête `Content-type: text/vnd.wap.wml; charset=utf-8` ;
  - DOCTYPE WML 1.1 ;
  - liens relatifs ;
  - pas de cookies (le 7110 n'en gère pas).
- **Tailles WMLC** mesurées avec `wml_tester` [V] :

  | Page | WMLC |
  |---|---|
  | index | 299 o |
  | test | 208 o |
  | cryptos | 436 o |
  | iss | 637 o |

  Toutes restent sous la limite d'environ 1 400 o du 7110.
- **Hors ligne** : `cryptos.php` et `iss.php` affichent « Service unavailable », et `test.php` affiche le User-Agent transmis par la passerelle. Sur le 7110, c'est un moyen de lire sa version de firmware.

## Pont WAP sur SMS (`lab/wap_sms_bridge.py`)

Bibliothèque standard Python uniquement.

```
7110 ──SMS 8 bits, UDH ports (05 04 dst src) + concat (00 03 ref n i)──► osmo-msc (SMSC)
   osmo-msc ──deliver_sm (esm_class 0x40, data_coding 0x04)──► pont (ESME « wapgw »)
   pont : réassemblage par (MSISDN, réf) → UDP vers Kannel:dst (9200/9201),
          un socket UDP par (MSISDN, port source, port destination)
   Kannel ──réponse UDP──► pont ──submit_sm (UDH ports + concat, 128 o par SMS)──► 7110
```

- **SMPP côté osmo-msc** [V, code source `libsmpputil/smpp_msc.c`] : UDHI passe dans les deux sens. `data_coding` 0x04 correspond aux données 8 bits. Le `source_addr` d'un `deliver_sm` est le MSISDN de l'émetteur. Un `submit_sm` avec NPI 1 cherche son destinataire par MSISDN.
- **Ordre des IE** : le pont accepte n'importe quel ordre. D'après le fil Discourse d'Osmocom, le 7110 met la concaténation en premier. En réponse, le pont envoie les ports d'abord, comme Kannel en Push ; que le 7110 l'accepte reste à confirmer [E].
- **Lancement** : `python3 lab/wap_sms_bridge.py --number 9200`, après osmo-msc. Options : `--smpp`, `--system-id`, `--password`, `--kannel`.
- **Auto-test** : `python3 lab/wap_sms_bridge.py --self-test [--url http://127.0.0.1/WAP/test.php]`.
  - Sans Kannel, il vérifie le découpage, l'analyse des UDH (dans les deux ordres), l'aller-retour des PDU SMPP et le réassemblage hors ordre.
  - Si Kannel tourne, il envoie en plus un vrai GET WSP, coupé en 2 SMS, avec `Accept: application/vnd.wap.wmlc` : sans cet en-tête, Kannel répond 406. Il exige alors un statut 200.
  - Résultat du 29/11/2026 [V] : `test.php` revient en 265 o, soit 3 SMS.
- **Limites** :
  - état en mémoire, sans expiration des SMS incomplets ;
  - environ 3 SMS pour la page d'accueil, et jusqu'à 11 pour un deck de 1 400 o ;
  - en SMS, les minuteurs de WTP peuvent déclencher des retransmissions. Préférer le profil « Temporary » (9200) [E].

## Tests sans radio

```sh
sh lab/check.sh                                         # tout d'un coup
/usr/lib/kannel/test/fakewap -g 127.0.0.1 -M 1 -p 9201 http://127.0.0.1/WAP/test.php
/usr/lib/kannel/test/fakewap -g 127.0.0.1 -M 0 -p 9200 http://127.0.0.1/WAP/index.php
```

- **Succès** : `fakewap` affiche `Received WSP Reply with status code 200OK` [V, source de `fakewap.c`]. L'option `-w fichier` enregistre le WMLC reçu.
- **Capture** : `sudo tshark -i lo -f "udp portrange 9200-9201" -d udp.port==9201,wtp-udp -V` [H, nom du dissecteur].
- **Navigateurs** :
  - Opera 12.16 affiche le WML **en HTTP direct**, sans WSP : utile pour la mise en page, mais plus permissif qu'un téléphone ;
  - l'émulateur 7110 du Nokia WAP Toolkit 1.3b fonctionnait avec Kannel, mais il perd ses réglages de passerelle à chaque redémarrage [V, page de compatibilité Kannel]. Logiciel Windows ancien, disponibilité incertaine [H].

## Sources

- https://www.kannel.org/compatibility.shtml : profil du 7110 et de l'émulateur.
- Sources Debian `kannel 1.4.5-23` : `gw/bb_smscconn.c`, `gw/bb_boxc.c`, `gw/wapbox.c`, `test/fakewap.c`, `test/wml_tester.c`, `doc/userguide/userguide.xml`, `configure.in`, `debian/rules`.
- Sources osmo-msc : `src/libsmpputil/smpp_msc.c`, `smpp_vty.c`.
- Spécifications WAP 1.x du WAP Forum (WSP, WTP, WDP, WTLS, WML 1.1), archivées par l'Open Mobile Alliance. Références exactes [H].
