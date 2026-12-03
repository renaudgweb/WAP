# 01 — Nokia 7110 et infrarouge IrDA

Statuts : **Confirmé** · **Probable** · **À expérimenter** · **Impossible** · **Inconnu**. Sources `[S#]` : [08-sources-documentation.md](08-sources-documentation.md).

## En bref

- Le port IrDA du 7110 sert à échanger des **cartes de visite et des notes d'agenda** avec un téléphone ou un PC **Confirmé** [S1]. gnokii peut aussi s'en servir pour **piloter le téléphone** par le protocole Nokia PhoNet **Confirmé** [S19] [S20].
- Ce n'est **pas une porteuse WAP**. Le navigateur ne connaît que le **CSD** (appel de données) et le **SMS** **Confirmé** [S2]. Aucun site ne peut donc être consulté « par l'infrarouge » : **Impossible**.
- Le téléphone n'a **aucune mémoire de fichiers** [S3]. Il ne reçoit en IR que des cartes de visite et des notes d'agenda [S1] : un fichier WML transféré ne peut être ni stocké ni ouvert. **Impossible**.
- Le 7110 est en WAP 1.1, **sans push** [S2]. On ne peut pas lui « envoyer une page », seulement des réglages et des signets (OTA par SMS, ou écriture par gnokii).
- Usage utile de l'IrDA : écrire les **réglages WAP et les signets** du labo avec gnokii. **À expérimenter**, et seulement avec une pile IrDA Linux ancienne (voir [03](03-usb2ir3-irda.md)).
- Pour afficher le site, il faut le **réseau GSM privé** du labo existant (voir [`docs/`](../../docs/README.md)).

## Fiche technique WAP (partie D)

| Caractéristique | Valeur | Statut |
|---|---|---|
| Navigateur, protocole | WAP 1.1, toutes les fonctions obligatoires | Confirmé [S2] |
| Langage | WML 1.1 | Confirmé [S2] |
| Script | WMLScript 1.1 (WMLS), avec affectation de tâches aux touches et minuterie | Confirmé [S2] |
| Images | WBMP uniquement ; zone d'image de 96 × 44 (défilante à partir de la version 4.94) | Confirmé [S2] |
| Types MIME (liste générale WAP de la FAQ) | `text/vnd.wap.wml`, `application/vnd.wap.wmlc`, `text/vnd.wap.wmlscript`, `application/vnd.wap.wmlscriptc`, `image/vnd.wap.wbmp` | Confirmé [S2] ; ce sont les types servis par le `.htaccess` du dépôt [S41] |
| Taille maximale d'un deck ou d'une image | ≈ 1,3 Ko binaire (WMLC) ; le dépôt retient ≈ 1 400 octets | Confirmé [S2] [S41] |
| Cache | 32,5 Ko au total, 1 536 octets max. par entrée ; les URL de plus de 128 octets ne sont pas mises en cache | Confirmé [S2] |
| Signets | 15 au maximum ; URL ≤ 255 caractères (page d'accueil ≤ 100) | Confirmé [S2] |
| Push WAP, cookies | **Non** (hors de WAP 1.1) | Confirmé [S2] |
| Sécurité | WTLS classe 2 ; le Kannel des paquets n'a pas de WTLS | Confirmé [S2] [S41] |
| Porteuses WAP | Data (CSD) et SMS | Confirmé [S2] |
| Réception de réglages | Tous les réglages du navigateur par SMS (OTA) ; signets OTA à partir de la version 4.94 | Confirmé [S2] |
| Java | Non | Confirmé [S2] |
| Mémoire de fichiers, carte mémoire | Non | Confirmé [S3] |
| Écran | 96 × 65 monochrome, dont 96 × 44 pour le contenu (4 lignes) | Confirmé [S2] [S3] |
| Firmware | User-Agents relevés `Nokia7110/1.0 (04.88)` et `(05.01)`. Certaines fonctions dépendent de la version 4.94 | Confirmé [S41] [S2] |

## Ce que l'infrarouge du 7110 sait faire

### D'après Nokia

- **Objets échangés** : « You can send or receive data such as business cards (names and numbers stored in the phone book) and calendar notes to or from a compatible phone or data device (for example, a computer) » **Confirmé** [S1, p. 78].
- **Réception** : on active le port avec **Menu 9 (Infrarouge)**. Si rien ne commence dans les **2 minutes**, la liaison est abandonnée. Distance conseillée : **1 m au plus** **Confirmé** [S1, p. 78].
- **Envoi d'une carte** : depuis le répertoire, option « Send card via IR » **Confirmé** [S1, p. 52]. Les caractères chinois ne passent pas en IR.
- **Côté PC** : il faut une « appropriate application ». Le protocole n'est **pas nommé** (IrOBEX ? IrMC ?) **Inconnu**.

### D'après gnokii

- **Protocole** : gnokii parle au 7110 en IrDA par le service IrLMP **`Nokia:PhoNet`**, découvert par IAS (`AF_IRDA`, `connect()` sur « Nokia:PhoNet ») **Confirmé** [S20, `unixirda.c`]. C'est le protocole de gestion Nokia (répertoire, SMS, réglages…).
- **Pilote** : `nk7110` gère les modèles `7110|6210|6250|7190`. Il implémente la **lecture, l'écriture et l'effacement des signets WAP**, ainsi que la **lecture, l'écriture et l'activation des réglages WAP** **Confirmé** [S20]. Le comportement réel sur un 7110 n'est pas documenté : **À expérimenter**.
- **Configuration documentée pour un 7110 en IrDA** : `connection = irda`, `model = 6210`, `port = /dev/ircomm0`, après `irattach irda0 -s` **Confirmé** [S19].
- **Lenteur** : en IrDA, gnokii est environ 10 fois plus lent que par câble (mesure de 2004 sur un 6210) **Confirmé** [S22].
- **Modem** : README-7110 indique que ces téléphones ont « a builtin hardware modem ». gnokii-IrDA-Linux propose de tester `AT` sur `/dev/ircomm0`. Le 7110 est donc **probablement** joignable comme modem IrCOMM **Probable** [S19]. Le manuel ne mentionne que le modem par câble [S3].

### Couches IrDA nécessaires selon l'usage

| Usage | Couches | Notes |
|---|---|---|
| Découverte du téléphone | IrPHY (SIR) + IrLAP (trames XID) | Premier test de toute chaîne IrDA |
| Carte de visite ou note d'agenda vers ou depuis le PC | IrPHY + IrLAP + IrLMP + IAS + **Tiny TP** + **IrOBEX** (si le 7110 utilise OBEX : Inconnu) | « Tiny TP is mandatory for OBEX » [S32] |
| gnokii (PhoNet) : réglages, signets, SMS, répertoire | IrPHY + IrLAP + IrLMP + IAS (service `Nokia:PhoNet`) ; socket `SOCK_STREAM` | [S20] |
| Modem (AT, appel de données sortant) | IrPHY + IrLAP + IrLMP + IAS + Tiny TP + **IrCOMM** (`/dev/ircomm0`) | [S13] [S19]. Le téléphone y sert de modem au PC : c'est le sens inverse de ce que demande le WAP |
| IrLAN, IrNET (IP sur IrDA) | — | Aucun indice que le 7110 les gère **Inconnu**. Même s'il le faisait, son navigateur n'a pas de porteuse IrDA **Impossible** [S2] |

## Ce que l'infrarouge ne permet pas

| Idée | Verdict | Raison |
|---|---|---|
| Naviguer en WAP par l'IrDA | **Impossible** | Porteuses du navigateur : CSD et SMS seulement [S2] |
| Copier des fichiers WML, WMLC ou WBMP dans le téléphone | **Impossible** | Pas de mémoire de fichiers [S3] ; l'IR ne reçoit que des cartes et des notes [S1] |
| Ouvrir un fichier local dans le navigateur | **Impossible** | Aucun stockage ; le navigateur charge les decks par la passerelle [S2] |
| Recevoir une page par push | **Impossible** | Pas de push en WAP 1.1 [S2] |
| Recevoir un signet ou des réglages | **Confirmé** par SMS (OTA) [S2] ; par IrDA avec gnokii : **À expérimenter** [S20] | Voir ci-dessous |

## Ce qui reste utile

1. **Réglages du navigateur et signets** pour le labo GSM :
   - par **SMS OTA** : prévu par le téléphone [S2] et faisable avec le groupe `ota-setting` de Kannel (voir [`docs/kannel.md`](../../docs/kannel.md)) ;
   - par **IrDA avec gnokii** : `--writewapbookmark`, `--writewapsetting` et `--activatewapsetting` [S21], dans un environnement Linux doté d'une pile IrDA (voir [03](03-usb2ir3-irda.md)) **À expérimenter** ;
   - à la main : profil décrit dans [`docs/nokia-7110.md`](../../docs/nokia-7110.md).
2. **Diagnostic** : `gnokii --identify` donne le modèle et la version du firmware [S23]. Ces informations comptent pour les fonctions apparues en version 4.94.
3. **Consultation du site** : uniquement par le réseau GSM privé, porteuse SMS (pont `lab/wap_sms_bridge.py`) puis CSD (voir [05](05-transfert-site-wap.md#scénario-3--hébergement-local-sur-ubuntu)).

## État des outils côté PC (résumé)

Le détail figure dans [02](02-flipper-zero-irda.md) et [03](03-usb2ir3-irda.md).

| Élément | Ubuntu 26.04 (noyau 7.0) | Ubuntu 18.04 (noyau 4.15) |
|---|---|---|
| Pile IrDA (`irda`, `ircomm`, `irtty-sir`, socket `AF_IRDA`) | **Absente** : retirée en 4.17 [S14] [S39] | **Présente** en staging [S15] |
| `irda-utils` (`irattach`, `irdadump`) | **Absent** des dépôts [S39] | 0.9.18-14ubuntu2 [S16] |
| gnokii en IrDA (`connection = irda`) | **Impossible** : pas d'`AF_IRDA` | Probable : paquet 0.6.31 publié [S16] |
| gammu en IrDA (`irdaphonet`, …) | **Impossible** (gammu passe par `/dev/ircomm0`) [S24] | Probable (gammu 1.39) [S16] |
| `obexftp -i` (OBEX sur IrDA) | **Impossible** : pas d'`AF_IRDA` | Probable (obexftp 0.24) [S16] |
