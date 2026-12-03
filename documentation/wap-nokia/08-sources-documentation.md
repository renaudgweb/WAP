# 08 — Sources et documentation

Toutes les références `[S#]` des autres fichiers renvoient à cette page. Les sources ont été consultées le **03/12/2026**, sauf mention contraire.

Fiabilité :

- **Haute** : document constructeur, code source, spécification, ou mesure locale.
- **Moyenne** : encyclopédie, base de données commerciale, documentation ancienne ou lue par extrait.
- **Faible** : témoignage isolé d'utilisateur.

## Téléphones

| ID | Document | Lien | Date | Ce qui est confirmé | Fiabilité |
|---|---|---|---|---|---|
| S1 | Nokia 7110 Owner's Manual (copie manualslib n° 360588), pages imprimées 52, 67 et 78 | https://www.manualslib.com/manual/360588/Nokia-7110.html | ≈ 1999 | IR : cartes de visite et notes d'agenda vers un téléphone ou un PC « running an appropriate application » ; activation par Menu 9 « Infrared » ; ≤ 1 m ; abandon après 2 min. Services WAP : Menu 10, jeux de connexion, réglages reçus en OTA | Haute (texte OCR partiel) |
| S2 | FAQ Nokia 7110 (Forum Nokia, miroir filibeto.org) | https://www.filibeto.org/mobile/faq.html | maj. 03/04/2005 | WAP 1.1, WML 1.1, WMLS 1.1, WBMP ; pas de push ni de cookies ; ≈ 1,3 Ko binaire max. par deck ou image ; cache 32,5 Ko ; 15 signets ; porteuses CSD et SMS ; réglages et signets OTA par SMS (logiciel ≥ 4.94) ; pas de Java ; image max. 96 × 44 ; types MIME WAP | Haute (FAQ constructeur, miroir) |
| S3 | Wikipédia, « Nokia 7110 » | https://en.wikipedia.org/wiki/Nokia_7110 | consulté le 03/12/2026 | Émetteur-récepteur IrDA standard ; CSD seulement ; modem par câble ; pas de mémoire utilisateur ni de stockage amovible ; écran 96 × 65 | Moyenne |
| S4 | Forum Nokia, *WAP Service Developer's Guide for Nokia Series 30 Phones with WML Browser*, v1.1 | https://archive.org/download/manualsonline-id-83072bfe-5143-4a19-a621-81c3a278fa85/83072bfe-5143-4a19-a621-81c3a278fa85.pdf | 09/06/2003 | 6310i : WAP 1.2.1, GSM 900/1800/1900, porteuses CSD et GPRS ; push Service Indication et Service Inbox ; WBMP, GIF 87a et 89a ; zone d'application 96 × 45 ; WTAI ; cookies. SAR présent sur « certains » Series 30 | Haute |
| S5 | Nokia 6310i User Manual (manualslib n° 632690, © 2004), pages 9, 10, 37, 41-42, 45-50 et 53 | https://www.manualslib.com/manual/632690/Nokia-6310i.html | 2004 | Bluetooth : cartes de visite et notes d'agenda, modem fax/données, code d'appairage de 1 à 16 chiffres, une seule connexion à la fois. Java : applications ≤ 30 Ko via Application Installer (PC Suite) ou WAP. Services : porteuse GPRS ou « GSM data ». Service inbox, 25 signets, cache de 20 entrées, cookies | Haute |
| S6 | Nokia 6310i User manual (US, manualslib n° 738749), pages imprimées 71 à 75 | https://www.manualslib.com/manual/738749/Nokia-6310i.html | ≈ 2002 | IR : vCard et vCal, Menu 10 « Infrared », ≈ 1 m. Bluetooth : Menu 11, portée ≈ 10 m ; appairage nécessaire pour les connexions données et fax | Haute |
| S7 | Phone Scoop, fiche « Nokia 6310i » | https://www.phonescoop.com/phones/phone.php?p=122 | consulté le 03/12/2026 | Bluetooth 1.1, profils HSP, HFP, DUN, OPP, FTP et Fax ; MIDP 1.0 ; WAP 1.2.1 ; GPRS et HSCSD ; IR ; stockage non extensible | Moyenne |
| S8 | Wikipédia, « Nokia 6310 » (6310i) | https://en.wikipedia.org/wiki/Nokia_6310i | consulté le 03/12/2026 | Bluetooth 1.1 (HFP, HSP, OPP, DUN) ; CLDC 1.0, MIDP 1.0, Nokia UI API ; navigateur WAP 1.2.1 | Moyenne |
| S9 | Blog grep.be, « Deploying MIDlets », commentaire du 06/08/2006 | https://grep.be/blog/en/computer/play/deploying_midlets/ | 2006 | Un possesseur de 6310i installe une MIDlet avec `gammu --nokiaaddfile Application appname`. La liaison utilisée n'est pas précisée | Faible |

## IrDA, Linux et adaptateur USB2IR3

| ID | Document | Lien | Date | Ce qui est confirmé | Fiabilité |
|---|---|---|---|---|---|
| S10 | StarTech, fiche technique USB2IR3 | https://media.startech.com/cms/pdfs/usb2ir3_datasheet.pdf | non datée | « Chipset ID: Sigmatel - STir4200 » ; USB 1.1 ; FIR, MIR, SIR et ASKIR ; portée 1 m ; Windows 2000, XP et Vista | Haute |
| S11 | StarTech, manuel USB2IR3 | https://sgcdn.startech.com/005329/media/sets/USB2IR3_Manual/USB2IR3.pdf | 2012 | Puce STIr4200 et pilotes Windows (lu par extrait de recherche, pas en entier) | Moyenne |
| S12 | Linux, `drivers/net/irda/irda-usb.c` (commentaire sur SigmaTel 0x66f:0x4200) | https://kunit.googlesource.com/linux/+/7574aa92f9b4952c458024e1fa51f20fed65ba07/drivers/net/irda/irda-usb.c | ≤ 2017 | Les dongles SigmaTel (0x66f, 0x4200) ne suivent pas la spécification USB-IrDA et ne sont pas gérés par `irda-usb` (ils relèvent de `stir4200`) | Haute (code, lu par extrait) |
| S13 | *Linux Infrared HOWTO*, § 4.6 « IrDA and USB » et § 3.10 « Cellular Phone Connection » | https://www.iitk.ac.in/LDP/HOWTO/Infrared-HOWTO/infrared-howto-s-irda-usb.html et https://www.iitk.ac.in/LDP/HOWTO/Infrared-HOWTO/infrared-howto-s-cellular-phone-connection.html | ère du noyau 2.4 (≈ 2003) | SigmaTel non conforme IrDA-USB ; `ir-usb` incompatible avec la pile IrDA ; commandes `irattach`, `irdadump` et `/dev/ircomm0` ; téléphones en IrCOMM, IrOBEX ou IrMC | Moyenne (ancien) |
| S14 | LKML : « [PATCH 0/4] irda: move it to drivers/staging so we can delete it » ; pull « Staging/IIO driver changes for 4.17-rc1 » ; commit edf5c17d « staging: irda: remove remaining remants of irda code removal » | https://lkml.indiana.edu/hypermail/linux/kernel/1708.3/03497.html ; https://lkml.rescloud.iu.edu/1804.0/02685.html ; https://tangled.org/tjh.dev/kernel/commit/edf5c17d866eada03b8750368a12dc3def77d608 | 08/2017 ; 04/2018 ; 16/04/2018 | Pile IrDA déplacée en staging en 2017 pour être supprimée ; suppression de la pile et des pilotes (commit de G. Kroah-Hartman du 14/03/2018) fusionnée pendant la fenêtre de 4.17 ; derniers restes retirés en 4.17-rc | Haute (miroirs ; kernel.org a refusé l'accès automatisé) |
| S15 | Ubuntu 18.04 (bionic), `debian.master/config/annotations` du noyau 4.15 | https://git.launchpad.net/~ubuntu-kernel/ubuntu/+source/linux/+git/bionic/plain/debian.master/config/annotations | consulté le 03/12/2026 | Menu « Staging drivers >> IrDA » : `CONFIG_IRDA=m`, `IRLAN`, `IRNET`, `IRCOMM`, `IRTTY_SIR`, `USB_IRDA`, **`SIGMATEL_FIR=m`** (pilote `stir4200`), `MCP2120_DONGLE=m` | Haute |
| S16 | Launchpad, paquet source `irda-utils` ; API Launchpad (bionic) | https://launchpad.net/ubuntu/+source/irda-utils | consulté le 03/12/2026 | Trusty 0.9.18-12ubuntu1, Xenial 0.9.18-14ubuntu1, **Bionic 0.9.18-14ubuntu2**, Focal 0.9.18-15ubuntu1. Bionic publie aussi `obexftp` 0.24-5build4, `gnokii` 0.6.31+dfsg-2ubuntu6 et `gammu` 1.39.0-1 | Haute |
| S17 | Debian : archive `irda-utils` et recherche packages.debian.org | https://archive.debian.org/debian/pool/main/i/irda-utils/ ; https://packages.debian.org/search?keywords=irda-utils | consulté le 03/12/2026 | Dernière version 0.9.18-15 (20/01/2017) ; absent de toutes les suites actuelles | Haute |
| S18 | Page de manuel `irattach(8)`, irda-utils 0.9.18-15 | https://manpages.debian.org/stretch/irda-utils/irattach.8.en.html | 2017 | Syntaxe `irattach [<dev>] [-s] [-d dongle] [-v] [-h]` ; `-s` lance la découverte ; `-d` ajoute un pilote de dongle série (`mcp2120`, `actisys+`…) ; `<dev>` est un TTY (irtty, SIR seulement) ou une interface `irda0` (pilote FIR ou USB) | Haute |
| S19 | gnokii, documentation : `Docs/README-7110`, `Docs/gnokii-IrDA-Linux`, `Docs/sample/gnokiirc` | https://github.com/pkot/gnokii/blob/pkot-test/Docs/README-7110 ; https://github.com/pkot/gnokii/blob/pkot-test/Docs/gnokii-IrDA-Linux ; https://github.com/pkot/gnokii/blob/pkot-test/Docs/sample/gnokiirc | non datées (≈ 2002-2004) | Pilote 7110 en IrDA : `connection = irda` ; config `port = /dev/ircomm0`, `model = 6210` « pour un 6210 ou un 7110 » ; `irattach irda0 -s` ; test `AT` sur `/dev/ircomm0` ; `echo 115200 > /proc/sys/net/irda/max_baud_rate` ; modem matériel intégré | Moyenne-haute |
| S20 | gnokii, sources (branche savannah) : `common/phones/nk7110.c`, `common/phones/nk6510.c`, `common/devices/unixirda.c`, `common/devices/unixbluetooth.c` | https://github.com/pkot/gnokii/tree/savannah/common | consulté le 03/12/2026 | nk7110 : modèles `7110\|6210\|6250\|7190` ; nk6510 : `…\|6310i\|…`. Les deux pilotes implémentent la lecture, l'écriture et l'effacement des signets WAP, ainsi que la lecture, l'écriture et l'activation des réglages WAP. IrDA : socket `AF_IRDA`, service IAS **`Nokia:PhoNet`**. Bluetooth : socket RFCOMM ; nk6510 force le **canal 14** | Haute |
| S21 | Page de manuel `gnokii(1)`, Ubuntu noble (0.6.31) | https://manpages.ubuntu.com/manpages/noble/man1/gnokii.1.html | consulté le 03/12/2026 | `--getwapbookmark`, `--writewapbookmark name URL`, `--deletewapbookmark`, `--getwapsetting n [-r]`, `--writewapsetting` (stdin), `--activatewapsetting n`, `--sendsms … -w\|--wappush url` ; `connection = bluetooth`, `port = <adresse>` | Haute |
| S22 | Liste gnokii-users : messages de 2002-04 (msg00348) et 2004-02 (msg00154) | https://lists.gnu.org/archive/html/gnokii-users/2002-04/msg00348.html ; https://lists.gnu.org/archive/html/gnokii-users/2004-02/msg00154.html | 12/04/2002 ; 22/02/2004 | Le pilote nk7110 passe par des sockets IrDA. En IrDA, la lecture de 500 contacts prend environ 3 min 20 s, contre 19 s par câble | Moyenne |
| S23 | gnokii 0.6.31, notes de version | https://ftp.samba.org/pub/gnokii/gnokii/gnokii-0.6.31.txt | 02/12/2011 | Dernière version publiée ; prise en charge des séries 7110/6210 et 6510/6310 ; push WAP ajouté en 0.6.14 ; test `--identify` | Haute |
| S24 | Gammu : manuel de la commande, page de configuration, page des versions | https://docs.gammu.org/gammu/index.html ; https://docs.gammu.org/config/index.html ; https://github.com/gammu/gammu/releases | consulté le 03/12/2026 | Connexions `bluephonet`, `bluerfphonet` (« 6310, 6310i with firmware lower than 5.50 »), `blueobex` et `irdaphonet`. « Native IrDA is not supported on Linux » : il faut passer par `/dev/ircomm0`. `nokiaaddfile APPLICATION\|GAME file`, `sendsms`/`savesms WAPINDICATOR URL Title`, `getwapbookmark`, `getwapsettings`. Dernière version 1.45.2 (projet actif) | Haute |

## Flipper Zero et électronique infrarouge

| ID | Document | Lien | Date | Ce qui est confirmé | Fiabilité |
|---|---|---|---|---|---|
| S25 | Flipper, documentation « GPIO & modules » | https://docs.flipper.net/gpio-and-modules | consulté le 03/12/2026 | E/S en 3,3 V, tolérantes au 5 V seulement en entrée ; 20 mA par broche ; 3,3 V sur la broche 9 (1,2 A max.) ; 5 V sur la broche 1 ; « Flipper Zero acts as a USB to Serial UART converter » | Haute |
| S26 | Firmware Flipper Zero (branche dev) : `applications/main/gpio/usb_uart_bridge.c`, `scenes/gpio_scene_usb_uart_config.c`, `targets/f7/furi_hal/furi_hal_serial.c`, `furi_hal_resources.c`, `targets/f7/api_symbols.csv` | https://github.com/flipperdevices/flipperzero-firmware | consulté le 03/12/2026 | Broches 13/14 = PB6/PB7 (USART1) ; 15/16 = PC1/PC0 (LPUART1). Débit « Host » recopié depuis le `SET_LINE_CODING` du PC ; débits fixes de 1 200 à 921 600 ; RTS/DTR recopiés sur les broches 2,3 / 6,7 / 16,15 ; DE/RE sur la broche 4 ; pas de contrôle de flux matériel ; aucune fonction IrDA. En-têtes `stm32wbxx_ll_usart.h` et `ll_lpuart.h` exposés au SDK | Haute |
| S27 | Forum Flipper : « IR FTP App ?! » et « Use Flipper Zero as USB-IrDA adapter » | https://forum.flipper.net/t/ir-ftp-app/19368 ; https://forum.flipper.net/t/use-flipper-zero-as-usb-irda-adapter/7729 | 22/08/2023 ; 19/10/2022 | L'IR intégré est du CIR ; récepteur TSOP-75338 figé à 38 kHz, « won't work with any SIR specification » ; « No IRDA out of the box, it needs another GPIO board ». Aucune appli IrDA ; aucune réponse officielle | Faible-moyenne |
| S28 | ST, formation produit « STM32WB – USART » | https://www.st.com/resource/en/product_training/STM32WB-Peripheral-USART-interface-USART.pdf | non datée | L'USART gère l'IrDA, en half-duplex. Codeur et décodeur SIR jusqu'à **115,2 kbit/s**, impulsion de 3/16 de bit en mode normal. FIFO indisponible en mode IrDA | Haute |
| S29 | ST, page produit STM32WB55 | https://www.st.com/en/microcontrollers-microprocessors/stm32wb55vg.html | consulté le 03/12/2026 | Un USART (ISO 7816, IrDA, Modbus, Smartcard) et un LPUART (lu par extrait de recherche) | Haute |
| S30 | Vishay, TFDU4101, fiche technique Rev. 2.5 et page produit | https://www.vishay.com/docs/81288/tfdu4101.pdf ; https://www.vishay.com/en/product/81288/ | 10/04/2024 | Émetteur-récepteur SIR 115,2 kbit/s, conforme à la couche physique IrDA ; 2,4 à 5,5 V ; liaison de 0 à ≥ 1 m. La sortie RXD délivre une impulsion de durée fixe, « compatible standard Endecs » : il faut donc un codeur SIR en amont | Haute |
| S31 | MikroElektronika, IrDA 2 click et IrDA 3 click ; fiche Microchip MIKROE-1195 | https://www.mikroe.com/irda-2-click ; https://www.mikroe.com/irda-3-click ; https://www.microchip.com/en-us/development-tool/mikroe-1195 | consulté le 03/12/2026 | IrDA 2 click : MCP2120 (codeur/décodeur) + TFDU4101. IrDA 3 click : codeur/décodeur + TFDU4101, sous 3,3 ou 5 V. L'annonce SparkFun est retirée du catalogue | Moyenne (pages lues par extraits, accès direct refusé) |
| S32 | Wikipédia, « Infrared Data Association » | https://en.wikipedia.org/wiki/Infrared_Data_Association | consulté le 03/12/2026 | IrPHY, IrLAP et IrLMP obligatoires ; Tiny TP, IrCOMM, OBEX et IrLAN optionnels ; « Tiny TP is mandatory for OBEX ». SIR de 2,4 à 115,2 kbit/s, impulsion 3/16 ; half-duplex ; 850-900 nm ; usage typique de 5 à 60 cm | Moyenne (bandeau « texte possiblement généré par un LLM », février 2026) |
| S33 | Wikipédia, « Consumer IR » | https://en.wikipedia.org/wiki/Consumer_IR | consulté le 03/12/2026 | Porteuse « typically 33–40 kHz or 50–60 kHz » (NEC 38 kHz, RC-5 36 kHz) ; 870 nm et 930-950 nm ; protocoles non standardisés | Moyenne |

## Bluetooth et outils OBEX

| ID | Document | Lien | Date | Ce qui est confirmé | Fiabilité |
|---|---|---|---|---|---|
| S34 | BlueZ 5.85, pages de manuel locales : `bluetoothctl(1)` et `bluetoothctl-*(1)`, `obexctl(1)`, `sdptool(1)`, `rfcomm(1)`, `hcitool(1)` | `/usr/share/man/man1/` (Ubuntu 26.04) | 03/12/2026 | `scan <on/off/bredr/le>`, `pair`, `trust`, `info`, `agent <on/off/capability>`, `default-agent`, `connect <dev> [uuid]`. `sdptool search [--bdaddr] OPUSH\|FTP\|DUN\|SP…`, `sdptool browse [bdaddr]` | Haute |
| S35 | BlueZ, sources : `tools/obexctl.c`, `tools/sdptool.c`, `doc/org.bluez.obex.Client.rst`, `doc/org.bluez.obex.ObjectPush.rst` | https://github.com/bluez/bluez | consulté le 03/12/2026 | obexctl : `connect <dev> [uuid] [channel\|PSM]` (cible `opp` par défaut), `send <file>`, `ls`, `cd`, `cp`, `mkdir`, `rm`. Cibles obexd : `ftp`, `map`, `opp`, `pbap`, `sync`. `SendFile` pour OPP. `sdptool browse <adresse>` interroge directement l'appareil distant (`sdp_connect(&interface, bdaddr, …)`), sans passer par la base SDP locale | Haute (table des commandes lue par résumé) |
| S36 | Page de manuel `obexftp(1)` 0.24.2 | https://manpages.debian.org/testing/obexftp/obexftp.1.en.html | consulté le 03/12/2026 | `-i/--irda`, `-b/--bluetooth [device]`, `-B/--channel`, `-U/--uuid none\|FBS\|IRMC…`, `-H/--noconn`, `-S/--nopath`, `-p/--put`, `-l/--list`. Exemple : `obexftp --bluetooth --nopath --noconn --uuid none --put bar` (OBEX PUSH) | Haute |
| S37 | Page de manuel `ussp-push(1)` 0.11 | https://manpages.debian.org/testing/ussp-push/ussp-push.1.en.html | consulté le 03/12/2026 | `ussp-push [--dev devid] [--timeo sec] [--debug] {DEVICE \| BTADDR@[BTCHAN]} LFILE RFILE` | Haute |
| S38 | API Launchpad (versions publiées par série) | https://api.launchpad.net/1.0/ubuntu/+archive/primary | 03/12/2026 | BlueZ : 22.04 = 5.64, 24.04 = 5.72, 26.04 = 5.85 ; noble : gammu 1.42.0, gnokii 0.6.31, obexftp 0.24 | Haute |
| S39 | Contrôles locaux en lecture seule | Machine de l'utilisateur | 03/12/2026 | Ubuntu 26.04.1, noyau 7.0.0-44 : pas de `CONFIG_IRDA`, `ir-usb` (alias FE/02/00, 09C4:0011, 08E9:0100, 050F:0180), `/usr/include/linux/irda.h` absent, `irda-utils` absent des dépôts. Bluetooth Intel AX201 ; paquets `bluez` et `bluez-obexd` 5.85 installés (`obexctl`, `sdptool`, `rfcomm`, `hcitool` présents ; obexd activé par D-Bus en service utilisateur). `obexftp` 0.24.2, `openobex-apps` 1.7.2, `obexpushd`, `ussp-push`, `bluez-tools`, `gnokii` 0.6.31, `gammu` 1.42.0 et `blueman` 2.4.4 disponibles ; `wammu` absent | Haute |
| S40 | Kannel 1.4.5 installé : `/usr/lib/kannel/test/test_ppg -h`, `smstestppg.txt`, `iptestppg.txt` | Machine de l'utilisateur | 03/12/2026 | La PPG de Kannel accepte des documents PAP avec `bearer="sms"` (adresse `WAPPUSH=+numéro/TYPE=PLMN`) ou `bearer="CSD"` (adresse IPv4) ; contenu SI par défaut ; SL et WML acceptés | Haute |
| S41 | Documentation du dépôt : `docs/README.md`, `docs/nokia-7110.md`, `docs/kannel.md`, `docs/osmocom.md`, `.htaccess` | [`../../docs/`](../../docs/README.md) | 29/11/2026 | Labo GSM privé (Osmocom + Kannel), pont WAP sur SMS, contraintes WML 1.1, types MIME servis | Haute |
| S42 | QEMU, `docs/system/devices/usb.rst` | https://qemu.googlesource.com/qemu/+/1e54185745ba896af2beb5259b61ba6473e9881e/docs/system/devices/usb.rst | consulté par extrait le 03/12/2026 | `-device usb-host,vendorid=0x…,productid=0x…` redirige un périphérique USB de l'hôte vers l'invité (fonction notée expérimentale) | Haute (lu par extrait) |

## Points non vérifiés

Ces points restent ouverts. Les autres fichiers les donnent avec le statut indiqué ici.

| Point | Statut | Pour trancher |
|---|---|---|
| Protocole exact des cartes de visite IR du 7110 (IrOBEX ou IrMC) | Inconnu | Test U5 ([07](07-protocoles-experimentaux.md)) |
| 7110 utilisé comme modem IrCOMM (AT) depuis un PC | Probable [S19] | Test U4 |
| Identifiant USB de l'USB2IR3 (`066f:4200`) | Probable [S12] | `lsusb` à réception |
| Débits IrDA négociés par le 7110 (9 600 à 115 200 ?) | Inconnu | `irdadump` |
| Taille maximale d'un deck sur le 6310i | Inconnu (renvoyée à un document « Nokia WAP Phone Characteristics » introuvable) | Test sur réseau |
| WMLScript sur le 6310i | Probable : le document de conformité WAP 1.2.1 ne le cite pas explicitement [S4] | Test sur réseau |
| Types d'objets acceptés en OPP par le 6310i, hors vCard et vCal | Inconnu | Tests B4 et B5 |
| Rôle du profil FTP annoncé pour le 6310i | Inconnu ; les sources divergent [S7] [S8] | Test B2 (SDP) |
| Mémoire Java totale du 6310i | Inconnu (seule la limite de 30 Ko par application est documentée) [S5] | — |
| Appairage du contrôleur Intel AX201 avec un appareil Bluetooth 1.1 (code PIN « legacy ») | À expérimenter | Test B2 |
| `gammu savesms WAPINDICATOR` : le message arrive-t-il dans la Service inbox ? | Inconnu | Test B11 |
| Mode IrDA de l'USART du Flipper activable depuis une appli externe | Probable [S26] [S28] | Développement + test F |
| Polarité et durée des impulsions reçues (TFDU4101 vers USART STM32) | À expérimenter | Test F2 |
| Composant codeur de l'IrDA 3 click (MCP2122 ?) et brochage du MCP2120 sur le mikroBUS | Inconnu (pages constructeur inaccessibles) | Schéma de la carte |
| Pile IrDA dans le noyau Debian 9 (4.9) | Inconnu (la config lue ne contient que la section des pilotes) | Inutile : Ubuntu 18.04 est confirmée [S15] |
| Passthrough USB d'un STIr4200 vers une VM | À expérimenter | Test U0 |
| Portage maintenu de la pile IrDA pour les noyaux ≥ 5.x | Inconnu : une recherche GitHub ne renvoie aucun résultat, ce qui ne prouve pas l'absence | — |
| Solutions Windows (XP ou 7 en VM avec les pilotes StarTech) | Non étudié | — |

## Sources inaccessibles pendant l'étude

- **kannel.org** (page de compatibilité, guide utilisateur) : erreur de certificat TLS. La page de compatibilité reste citée dans [`docs/nokia-7110.md`](../../docs/nokia-7110.md), d'après une consultation antérieure.
- **git.kernel.org** et **lore.kernel.org** : HTTP 403 pour les robots. Des miroirs ont été utilisés (S14).
- **mikroe.com** et **microchip.com** : HTTP 403. Seuls des extraits de recherche ont pu être lus (S31).
- **st.com**, manuel de référence RM0434 : délai dépassé. Il est remplacé par S28 et S29.
- **manualowl.com** (manuel du 7110) : HTTP 403.
- **Spécifications WAP Forum et IrDA d'origine** (WAP-167 SI, WAP-168 SL, IrLAP, IrLMP, IrOBEX) : elles n'ont pas été lues. Les éléments de protocole viennent de S4, S32 et des sources Linux (S13, S20).
