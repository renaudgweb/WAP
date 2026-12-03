# 07 — Protocoles expérimentaux

Statuts : **Confirmé** · **Probable** · **À expérimenter** · **Impossible** · **Inconnu**. Sources `[S#]` : [08-sources-documentation.md](08-sources-documentation.md).

**Aucun de ces tests n'a encore été réalisé.** Les « résultats attendus » ne sont que des prévisions tirées de la documentation. Seul le relevé fait sur le matériel compte.

## Règles communes

- **Avant toute série** : relever la version du firmware des téléphones (`gnokii --identify` ou `gammu identify`), la version d'Ubuntu (`lsb_release -a`) et celle du noyau (`uname -r`).
- **Un test à la fois** : passer au suivant seulement si le précédent réussit, sauf mention contraire.
- **Conserver les traces** :
  - Bluetooth : sortie de `btmon` ;
  - IrDA : sortie d'`irdadump` ;
  - toujours : messages exacts affichés par le téléphone.
- **Mettre à jour les statuts** des fichiers 01 à 06 après chaque test : un « À expérimenter » devient « Confirmé » ou « Impossible ».

Fiche de relevé à copier pour chaque test :

```
Test : ____   Date : ____   Opérateur : ____
Matériel : ____ (firmware ____)   Ubuntu : ____   Noyau : ____
Commandes exactes : ____
Résultat observé : ____
Message du téléphone : ____
Verdict : réussi / échoué / partiel        Nouveau statut : ____
Traces jointes : ____
```

## Piste B — Bluetooth, Nokia 6310i, Ubuntu 26.04

Procédure détaillée : [04](04-nokia-6310i-bluetooth.md). Les tests B1 à B6 ne demandent aucune installation.

### B1 — Détection du téléphone

- **Objectif** : Ubuntu voit le 6310i.
- **Manipulations** :
  - sur le téléphone : Menu 11 → On, visibilité « Shown to all » ;
  - sur le PC : `bluetoothctl` → `power on`, `scan bredr`.
- **Résultat attendu** : une ligne `[NEW] Device XX:… Nokia 6310i`.
- **Critère de réussite** : adresse et nom relevés.
- **Limites** : la découverte ne prouve rien sur l'appairage.

### B2 — Établissement de la liaison et inventaire des services

- **Objectif** :
  - appairer un appareil Bluetooth 1.1 avec l'AX201 ;
  - lister les profils et les canaux réellement exposés.
- **Manipulations** :
  - `agent on`, `default-agent`, `pair <adr>` (code PIN identique des deux côtés), `trust <adr>`, `info <adr>` ;
  - `sdptool browse <adr>` ;
  - `obexctl` → `connect <adr> ftp` → `ls`.
- **Résultat attendu** :
  - `Paired: yes` ;
  - UUID 0x1105 (OPP) et 0x1103 (DUN) au moins ;
  - présence de 0x1106 (FTP) **Inconnue**.
- **Critère de réussite** : appairage stable ; table des services et des canaux RFCOMM consignée.
- **Limites** :
  - une seule connexion active à la fois [S5] ;
  - en cas d'échec de l'appairage, consigner la sortie de `btmon` : c'est le point **À expérimenter** de l'AX201.

### B3 — Transfert d'un fichier simple

- **Objectif** : un objet envoyé par OPP arrive sur le téléphone.
- **Manipulations** :
  - **a)** `labo.vcf` (vCard 2.1, CRLF) : `obexctl` → `connect <adr> opp` → `send /chemin/absolu/labo.vcf` ;
  - **b)** un fichier texte `note.txt` par la même méthode.
- **Résultat attendu** :
  - a) « Carte de visite reçue » sur le téléphone, puis enregistrement possible [S6] ;
  - b) **Inconnu** : refus probable.
- **Critère de réussite** : a) carte visible dans le répertoire ; b) comportement consigné (accepté, refusé, message).
- **Limites** : la réussite de a) ne dit rien des autres formats.

### B4 — Transfert d'une page WML minimale

- **Objectif** : savoir si le 6310i accepte un `.wml` ou un `.wmlc` par OPP.
- **Manipulations** :
  - créer `mini.wml` : `<?xml version="1.0"?><!DOCTYPE wml PUBLIC "-//WAPFORUM//DTD WML 1.1//EN" "http://www.wapforum.org/DTD/wml_1.1.xml"><wml><card id="c"><p>Test</p></card></wml>` ;
  - le compiler en `mini.wmlc` avec `wml_tester` de Kannel (déjà installé, voir [`docs/kannel.md`](../../docs/kannel.md)) ;
  - envoyer les deux par `send`.
- **Résultat attendu** : refus (format non pris en charge) **Probable**.
- **Critère de réussite** : comportement consigné. S'il y a acceptation, noter **où** le téléphone range le fichier.
- **Limites** : une acceptation ne garantit pas la consultation (B6).

### B5 — Transfert d'un ensemble de ressources

- **Objectif** : envoyer une page et ses images (`images/logo.wbmp` du dépôt, plus un GIF).
- **Manipulations** :
  - `send` successifs ;
  - essai par `connect <adr> ftp`, puis `cp /chemin/fichier :fichier`, si B2 a montré un FTP utilisable.
- **Résultat attendu** : **Inconnu** ; refus probable en OPP ; FTP inconnu.
- **Critère de réussite** : comportement consigné pour chaque type (WBMP, GIF).
- **Limites** : OPP n'a pas de dossiers ; l'arborescence est perdue.

### B6 — Consultation

- **Objectif** : ouvrir dans le navigateur un contenu reçu en B4 ou en B5.
- **Manipulations** : explorer les menus du téléphone (Services, Extras, messages) à la recherche du fichier reçu.
- **Résultat attendu** : **Impossible** d'après la documentation [S4] [S5].
- **Critère de réussite** : le deck s'affiche. Sinon, l'impossibilité est confirmée.
- **Limites** : sans B4 ou B5 réussi, le test est sans objet.

### B7 — Site complet

- **Objectif** : naviguer dans le site (plusieurs pages, images, liens).
- **Manipulations** : par Bluetooth, sans objet : il n'y a pas de porteuse ([05](05-transfert-site-wap.md#liaison-réseau--par-où-passer-)). Le test se fait **par le réseau GSM privé**, en CSD ou en GPRS (hors de cette étude).
- **Résultat attendu** : **Impossible** par Bluetooth.
- **Critère de réussite** : —
- **Limites** : dépend du labo GSM.

### B8 — Liaison de gestion (gnokii ou gammu)

*Installation requise : `gnokii-cli` ou `gammu`.*

- **Objectif** : piloter le 6310i en Bluetooth.
- **Manipulations** :
  - `gnokii --identify` (config `connection = bluetooth`, `model = 6310i`) ;
  - `gammu identify` (`connection = bluerfphonet`, puis `bluephonet`).
- **Résultat attendu** : modèle, IMEI et firmware affichés **Probable** [S20] [S24].
- **Critère de réussite** : réponse de l'un des deux outils ; noter la connexion et le canal qui marchent.
- **Limites** : un firmware antérieur à 5.50 impose `bluerfphonet` [S24].

### B9 — Signet et réglages WAP

- **Objectif** : préparer le navigateur pour le labo sans saisie manuelle.
- **Manipulations** :
  - `gnokii --writewapbookmark "Labo WAP" "http://<IP>/WAP/index.php"`, puis vérifier dans Services → Signets ;
  - `gnokii --getwapsetting 1 -r` (lecture seule, pour documenter le format).
- **Résultat attendu** : signet visible **À expérimenter** [S20] [S21].
- **Critère de réussite** : signet présent et correct sur le téléphone.
- **Limites** : l'écriture d'un jeu de réglages complet (`--writewapsetting`) demande un fichier au format brut ; la tester après la lecture.

### B10 — Installation d'une MIDlet

- **Objectif** : vérifier qu'une application Java peut être installée en Bluetooth.
- **Manipulations** : prendre une MIDlet MIDP 1.0 de moins de 30 Ko (`.jad` + `.jar`), puis lancer `gammu nokiaaddfile Application <nom>`.
- **Résultat attendu** : l'application apparaît dans le menu des applications **À expérimenter** [S5] [S9] [S24].
- **Critère de réussite** : l'application se lance.
- **Limites** : prérequis à toute « version MIDlet » du site (développement).

### B11 — Dépôt d'un push SI

- **Objectif** : savoir si un SI déposé par Bluetooth arrive dans la Service inbox.
- **Manipulations** : `gammu savesms WAPINDICATOR "http://<IP>/WAP/index.php" "Labo WAP"` ; regarder la Service inbox et les dossiers de messages.
- **Résultat attendu** : **Inconnu**.
- **Critère de réussite** : message présent dans la Service inbox, avec « Retrieve » qui propose l'URL.
- **Limites** : même réussi, l'ouverture de l'URL demande une porteuse réseau.

## Piste U — USB2IR3, environnement Ubuntu 18.04

Procédure détaillée : [03](03-usb2ir3-irda.md). Téléphone : 7110 (le 6310i, qui a l'IrDA [S6], peut servir de second témoin).

### U0 — Environnement

- **Objectif** : disposer d'un noyau avec la pile IrDA.
- **Manipulations** : VM ou machine 18.04 ; `uname -r` ; `sudo apt install irda-utils obexftp gnokii-cli` ; redirection USB de `066f:4200`.
- **Résultat attendu** : noyau `4.15.0-…` ; paquets installés **Probable** [S15] [S16].
- **Critère de réussite** : `lsusb` montre l'adaptateur **dans** l'environnement 18.04.
- **Limites** : la redirection USB 1.1 dans QEMU est **À expérimenter** [S42].

### U1 — Détection de l'adaptateur

- **Objectif** : le pilote `stir4200` prend l'adaptateur en charge.
- **Manipulations** : `dmesg | grep -i -E 'stir|irda'`, `lsmod`, `ip link show irda0`.
- **Résultat attendu** : interface `irda0` créée **Probable**.
- **Critère de réussite** : `irda0` présente.
- **Limites** : ne teste pas encore l'optique.

### U2 — Détection du téléphone (liaison IrDA)

- **Objectif** : découverte IrLAP du 7110.
- **Manipulations** : `sudo irattach irda0 -s` ; `sudo irdadump` ; sur le 7110, Menu 9 ; distance de 20 à 50 cm.
- **Résultat attendu** : trames `xid:rsp` avec le nom du téléphone **À expérimenter** [S13] [S18].
- **Critère de réussite** : le nom du téléphone apparaît ; noter les « hints » annoncés (PnP, Modem, IrCOMM, IrOBEX…).
- **Limites** : la fenêtre de réception du téléphone dure 2 minutes [S1].

### U3 — Liaison PhoNet (gnokii)

- **Objectif** : gnokii joint le 7110 par `Nokia:PhoNet`.
- **Manipulations** : configuration `connection = irda`, `model = 6210` (ou `7110`) ; `gnokii --identify`.
- **Résultat attendu** : modèle `NSE-5` et version du firmware **À expérimenter** [S19] [S20].
- **Critère de réussite** : réponse correcte.
- **Limites** : lenteur connue [S22].

### U4 — Modem IrCOMM

- **Objectif** : confirmer que le 7110 expose un modem IrCOMM.
- **Manipulations** : `sudo modprobe ircomm-tty` ; `minicom -D /dev/ircomm0` ; `AT`.
- **Résultat attendu** : `OK` **Probable** [S19].
- **Critère de réussite** : réponse `OK`.
- **Limites** : sans utilité pour le WAP (sens PC → réseau) ; test de diagnostic seulement.

### U5 — Transfert d'un fichier simple (carte de visite)

- **Objectif** : découvrir le protocole IR des cartes de visite du 7110.
- **Manipulations** : 7110 en réception (Menu 9) ; `obexftp --irda --nopath --noconn --uuid none --put labo.vcf`. Dans l'autre sens : envoyer une carte depuis le 7110 vers un récepteur OBEX (`obexpushd`, s'il est disponible dans 18.04 : Inconnu).
- **Résultat attendu** : **Inconnu** (OBEX ou protocole propre à Nokia).
- **Critère de réussite** : carte reçue ; protocole identifié dans `irdadump` (classe IAS « OBEX » ou autre).
- **Limites** : un échec n'exclut pas un protocole propriétaire.

### U6 — Page WML, ressources et consultation

- **Objectif** : clore la question du transfert de WML sur le 7110.
- **Manipulations** : `obexftp --irda … --put mini.wml`.
- **Résultat attendu** : **Impossible** : pas de mémoire de fichiers [S3] ; l'IR n'accepte que des cartes et des notes [S1].
- **Critère de réussite** : refus consigné.
- **Limites** : test de confirmation seulement. Le site complet (test 7) passe par le labo GSM.

### U7 — Signets et réglages par IrDA

- **Objectif** : écrire le signet du labo avec gnokii.
- **Manipulations** : `gnokii --writewapbookmark "Labo WAP" "http://<IP>/WAP/index.php"` ; `gnokii --getwapsetting 1 -r`.
- **Résultat attendu** : signet visible dans Services **À expérimenter** [S20].
- **Critère de réussite** : signet correct sur le téléphone.
- **Limites** : un firmware antérieur à 4.94 peut limiter les signets [S2].

## Piste F — Flipper Zero + module IrDA

Procédure : [02](02-flipper-zero-irda.md). La piste F reprend les tests U2 à U7 une fois le Flipper reconnu comme dongle.

### F0 — Pont USB-UART

- **Objectif** : le Flipper apparaît comme un port série et suit le débit choisi par le PC.
- **Manipulations** :
  - lancer le pont (13,14 ; « Host » ; canal 1) ;
  - `lsusb`, `ls -l /dev/ttyACM*` ;
  - boucler TX (13) sur RX (14) **sans module** et envoyer du texte avec `minicom -D /dev/ttyACM1 -b 9600`.
- **Résultat attendu** : écho du texte **Probable** [S26].
- **Critère de réussite** : écho correct à 9 600 puis à 115 200 bit/s.
- **Limites** : ne teste pas l'IrDA.

### F1 — Module et alimentation

- **Objectif** : vérifier le câblage du module (3,3 V, masse, TX, RX, SD).
- **Manipulations** : mesurer au multimètre ; regarder la LED IR émettre avec une caméra de téléphone récent pendant un envoi.
- **Résultat attendu** : tension correcte ; scintillement visible pendant l'émission **Probable**.
- **Critère de réussite** : émission visible.
- **Limites** : la caméra ne dit rien de la forme des impulsions.

### F2 — Forme des impulsions (polarité, 3/16)

- **Objectif** : confirmer que le module et l'USART (en mode IrDA, ou le MCP2120) produisent et décodent des impulsions IrDA.
- **Manipulations** : oscilloscope ou analyseur logique sur TXD et RXD du module, en émission vers le téléphone (U2) ou vers l'USB2IR3.
- **Résultat attendu** :
  - impulsions de 3/16 du bit en émission [S28] ;
  - impulsions basses de durée fixe sur RXD [S30].
- **Critère de réussite** : décodage correct d'octets connus.
- **Limites** : instrument nécessaire.

### F3 — Découverte du téléphone

- **Objectif** : IrLAP fonctionne à travers le Flipper.
- **Manipulations** : dans 18.04, `irattach /dev/ttyACM1 -s` (avec `-d mcp2120` ou `max_baud_rate` à 9 600 selon le module) ; `irdadump`.
- **Résultat attendu** : comme U2 **À expérimenter**.
- **Critère de réussite** : nom du téléphone visible.
- **Limites** : latence USB et VM ; débit limité.

### F4 — gnokii à travers le Flipper

- **Objectif** : refaire U3 et U7 avec le Flipper.
- **Résultat attendu** : comme U3 et U7, en plus lent **À expérimenter**.
- **Critère de réussite** : `--identify` et l'écriture d'un signet réussissent.
- **Limites** : sans gain fonctionnel par rapport à l'USB2IR3.

## Correspondance avec les 7 tests demandés

| Test demandé | Piste B (6310i) | Piste U (USB2IR3) | Piste F (Flipper) |
|---|---|---|---|
| 1. Détection du téléphone | B1 | U2 (après U0 et U1) | F3 (après F0 à F2) |
| 2. Établissement de la liaison | B2 | U2, U3 | F3, F4 |
| 3. Fichier simple | B3 | U5 | comme U5 |
| 4. Page WML minimale | B4 | U6 | comme U6 |
| 5. Ensemble de ressources | B5 | U6 | comme U6 |
| 6. Consultation | B6 | U6 (Impossible attendu) | — |
| 7. Site complet | B7 → labo GSM | → labo GSM | → labo GSM |
| Tests en plus | B8 à B11 (gestion, signet, MIDlet, SI) | U4 (modem), U7 (signets) | F4 |
