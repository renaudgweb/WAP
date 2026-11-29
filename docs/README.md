# Labo WAP : Nokia 7110 sur réseau GSM privé

Objectif : afficher les pages WML de ce dépôt sur un vrai **Nokia 7110** (WAP 1.1, 1999). Le téléphone passe par un réseau GSM 2G de laboratoire, isolé et autorisé (Osmocom + SDR), puis par la passerelle WAP **Kannel** et par Apache/PHP. Aucun opérateur ni accès Internet n'est nécessaire.

Repères utilisés dans toute la documentation :

- **[V]** vérifié (source citée, code source lu ou mesure faite le 29/11/2026) ;
- **[H]** hypothèse, ou souvenir non revérifié ;
- **[E]** à confirmer par l'expérience.

| Document | Contenu |
|---|---|
| [osmocom.md](osmocom.md) | Réseau GSM : composants, interfaces, installation, abonnés, simulation sans radio, diagnostic |
| [kannel.md](kannel.md) | Passerelle WAP, protocoles WAP 1.x, configuration, pont WAP sur SMS, tests sans radio |
| [nokia-7110.md](nokia-7110.md) | Capacités du téléphone, profils WAP (SMS et données), contraintes de contenu |
| [tests-et-depannage.md](tests-et-depannage.md) | Feuille de route, scénarios de test, diagnostic, dépannage |

Fichiers du labo, dans [`../lab/`](../lab) :

- `kannel.conf` : configuration de la passerelle ;
- `osmocom/osmo-msc.cfg` : SMSC exposé en SMPP ;
- `wap_sms_bridge.py` : pont entre SMPP et UDP ;
- `check.sh` : contrôles sans radio.

## Reprendre le projet

Situation au 29/11/2026 :

- étapes 1 et 2 validées avec Kannel 1.4.5 et `php -S` ;
- pont SMS testé jusqu'à Kannel ;
- rien encore côté Osmocom.

Prochaines étapes :

1. **Kannel** : la config installée garde le mot de passe d'administration par défaut, `bar`. Pour installer celle du labo :

   ```sh
   sudo cp lab/kannel.conf /etc/kannel/kannel.conf
   sudo nano /etc/kannel/kannel.conf      # remplacer admin-password
   sudo systemctl restart kannel
   ```

2. **Apache** : copier le site, sans lien symbolique, car Apache ne peut pas traverser un dossier personnel en `750`. Ensuite, autoriser le `.htaccess` et refaire les contrôles :

   ```sh
   sudo rsync -a --delete --exclude .git ./ /var/www/html/WAP/
   printf '<Directory /var/www/html/WAP>\n    AllowOverride FileInfo\n</Directory>\n' \
     | sudo tee /etc/apache2/conf-available/wap.conf
   sudo a2enconf wap && sudo systemctl restart apache2
   sh lab/check.sh                        # tout doit être OK, WBMP compris
   ```

3. **Osmocom** : installer les paquets du dépôt Osmocom (voir [osmocom.md](osmocom.md#installation-ubuntu-2604)), puis faire l'étape 3 de la [feuille de route](tests-et-depannage.md#feuille-de-route), la simulation GSM sans radio.

## Pourquoi un réseau privé

Les opérateurs français ferment la 2G :

- Orange, par vagues à partir du 31/03/2026 ;
- SFR et Bouygues Telecom, à partir du 15/11/2026, avec une généralisation en décembre 2026.

Leurs bandes 900 et 1800 MHz passent à la 4G et à la 5G [V, Arcep]. Le 7110 n'a ni GPRS ni Wi-Fi : sans réseau GSM, il ne peut plus rien charger.

## Architecture

```
 ┌─────────────── enceinte blindée (aucun rayonnement extérieur) ───────────────┐
 │ Nokia 7110 ── Um (GSM 1800 ou 900) ── antenne + atténuateurs ── SDR           │
 └──────────────────────────────────────────────────────────────────────────────┘
                          │ USB3
 osmo-trx-uhd|lms ─TRXC/TRXD─ osmo-bts-trx ─Abis/IP─ osmo-bsc ─AoIP─ osmo-stp
                                                       │ MGCP           │ M3UA
                                                  osmo-mgw ─MGCP─ osmo-msc ─GSUP─ osmo-hlr
                                                                   │   │
                       SMSC/SMPP (TCP 2775) ───────────────────────┘   └─ appel CSD (étape B)
                                │                                          │
                  lab/wap_sms_bridge.py                     modem GSM ─série─ pppd
                  (SMS + UDH ports ↔ UDP)                                  │ IP
                                └──────────► Kannel (UDP 9200/9201) ◄──────┘
                                                   │ HTTP
                                    Apache + PHP : index.php, test.php…
```

Kannel ne reçoit le WAP que sur UDP [V]. Le 7110 propose deux porteuses ; il faut donc un adaptateur pour chacune :

| Porteuse | Chemin | État |
|---|---|---|
| **A : SMS** (prioritaire) | SMS 8 bits avec UDH de ports → SMSC d'osmo-msc → SMPP → `wap_sms_bridge.py` → UDP vers Kannel | Pont écrit et auto-testé. Bout en bout [E] |
| **B : CSD** (appel de données, comme à l'époque) | Appel de données mobile à mobile vers un modem GSM du labo, qui termine RLP/L2R → série → `pppd` → IP → UDP vers Kannel | Osmocom fait du CSD [V] mais n'a **pas d'IWF** [V]. Ce montage [E] n'est documenté nulle part |

Kannel récupère lui-même les URL : aucun DNS n'est nécessaire. La page d'accueil du téléphone est `http://<IP-du-serveur>/WAP/index.php`.

## Inventaire matériel

| Élément | Indispensable | Remarque |
|---|---|---|
| PC Linux, USB3 | Oui | Ubuntu 26.04 LTS (actuel) ou Debian 13 |
| Nokia 7110 + batterie en état | Oui | Un second exemplaire est conseillé |
| SDR full-duplex pris en charge par osmo-trx | Oui | USRP B210 recommandé, B200mini, ou LimeSDR (voir [osmocom.md](osmocom.md#sdr)) |
| Référence d'horloge (GPSDO ou 10 MHz) | Fortement conseillée | Les vieux téléphones tolèrent mal une BTS décalée [H] |
| Enceinte blindée RF, atténuateurs 30–60 dB, câbles SMA | Oui | Réglementation, voir plus bas |
| SIM programmables (sysmoISIM ou équivalent) + lecteur PC/SC + pySim | Oui | La tension SIM acceptée par le 7110 est à vérifier [H] |
| Modem GSM acceptant les appels de données entrants | Étape B uniquement | `AT+CBST`, `ATA` ; modèle à choisir [H] |

## Inventaire logiciel et versions

Versions disponibles au 29/11/2026 [V] :

| Logiciel | Version | Source |
|---|---|---|
| PHP / Apache | 8.5.4 / paquet Ubuntu | Ubuntu 26.04 |
| Kannel (bearerbox, wapbox, kannel-extras) | 1.4.5 (19/06/2018, dernière stable) | Ubuntu `1.4.5-20ubuntu3` |
| osmo-trx (uhd, lms) | 1.8.0 | Dépôt Osmocom `latest` |
| osmo-bts-trx | 1.12.0 | idem |
| osmo-bsc | 1.15.0 | idem |
| osmo-msc | 1.16.0 (avec SMPP) | idem |
| osmo-mgw | 1.16.1 | idem |
| osmo-hlr | 1.9.5 | idem |
| osmo-stp | 2.3.0 | idem |
| OsmocomBB (layer23, trx-toolkit) | 0.2.0 | idem. Le paquet `osmocom-bb-trxcon` est **vide** [V], voir [osmocom.md](osmocom.md#simulation) |
| UHD / LimeSuite | 4.9.0.1 / 23.11 | Ubuntu 26.04 |

Compatibilité des versions :

- **CSD** : il faut au moins osmo-bts 1.7, osmo-bsc 1.11 et osmo-msc 1.11. Le mode non transparent (RLP) n'est correct qu'à partir d'osmo-bts 1.9 [V, changelogs].
- **Paquets Ubuntu** : ils sont plus anciens (osmo-bsc et osmo-msc 1.13, osmo-bts 1.9), et le paquet `osmo-trx` d'Ubuntu ne contient que `osmo-trx-lms` [V]. On installe donc **tous** les `osmo-*` depuis le dépôt Osmocom.
- **OsmoNITB** : il est abandonné ; il n'en existe plus de paquet [V].

## Réglementation (France)

- **Délit** : utiliser des fréquences sans autorisation, ou provoquer un brouillage, est puni de 6 mois d'emprisonnement et de 30 000 € d'amende (art. L39-1 du CPCE) [V, ANFR].
- **Autorisation** : toute expérimentation radio passe par une demande préalable auprès de l'Arcep (formulaire « expérimentations et essais industriels », redevance, rapport de résultats) [V].
- **Bandes occupées** : les bandes 900 et 1800 MHz restent attribuées aux opérateurs pour la 4G et la 5G [V]. Un émetteur GSM qui rayonne les brouille.
- **Enceinte blindée** : aucun texte trouvé ne l'exempte explicitement [H]. Avant toute émission, **interroger l'ANFR ou l'Arcep** et conserver leur réponse. Ne travailler qu'en enceinte blindée, à puissance minimale, avec atténuateurs, sans antenne extérieure.
- **Ce qui est réglementé** : posséder un SDR ne l'est pas, émettre l'est [H].
- **Sans radio** : tout ce qui se teste sans émettre se teste ainsi, avec `fakewap`, `fake_trx` et les auto-tests (voir [tests-et-depannage.md](tests-et-depannage.md)).

## Limites connues

- **Pas de WTLS** : le paquet Kannel est compilé sans `--with-wtls` [V]. Régler « Connection security: Off » sur le téléphone.
- **Pas de pull WAP sur SMS dans Kannel** [V] : d'où `wap_sms_bridge.py`. Le pont garde son état en mémoire, sans expiration des SMS incomplets.
- **Pas d'IWF Osmocom** [V] : l'étape B repose sur un modem GSM, en appel mobile à mobile [E].
- **Taille des decks** : environ 1 400 octets de WMLC au maximum pour le 7110 [V]. Valeurs actuelles [V, `wml_tester`] :

  | Page | WMLC |
  |---|---|
  | index | 299 o |
  | test | 208 o |
  | cryptos | 436 o |
  | iss | 637 o |

- **Pages hors ligne** : `cryptos.php` et `iss.php` appellent des API Internet. Hors ligne, elles affichent « Service unavailable » ; `test.php` ne dépend de rien.
- **Kannel** : 1.4.5 date de 2018 et le projet évolue peu, mais le paquet est maintenu par Debian et Ubuntu.

## Sources

- Osmocom :
  - wiki CSD : https://osmocom.org/projects/cellular-infrastructure/wiki/CSD
  - changelogs `debian/changelog` des dépôts `osmocom/*` (miroirs GitHub)
  - paquets : https://downloads.osmocom.org/packages/osmocom:/latest/xUbuntu_26.04/
- Kannel :
  - compatibilité : https://www.kannel.org/compatibility.shtml
  - sources Debian `kannel 1.4.5-23` : `gw/bb_smscconn.c`, `gw/bb_boxc.c`, `gw/wapbox.c`, `doc/userguide/userguide.xml`, `debian/rules`
- Arcep :
  - extinction 2G/3G : https://www.arcep.fr/mes-demarches-et-services/consommateurs/fiches-pratiques/extinction-reseaux-mobiles-2g-3g.html
  - formulaire d'expérimentation : https://www.arcep.fr/mes-demarches-et-services/entreprises/fiches-pratiques/les-formulaires-de-demandes-dautorisation-de-modification-ou-de-suppression-dutilisation-de-frequences/demande-dautorisation-dutilisation-de-frequences-pour-des-experimentations-et-essais-industriels.html
- ANFR : https://www.anfr.fr/controler/sources-possibles/utilisation-non-conforme-de-frequence-ou-dequipement-radioelectrique
