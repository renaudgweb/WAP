# 04 — Nokia 6310i et Bluetooth

Statuts : **Confirmé** · **Probable** · **À expérimenter** · **Impossible** · **Inconnu**. Sources `[S#]` : [08-sources-documentation.md](08-sources-documentation.md).

## En bref

- Le 6310i a le **Bluetooth 1.1** **Confirmé** [S7] [S8]. Nokia documente deux usages : l'**envoi et la réception de cartes de visite et de notes d'agenda**, et le **modem fax/données** pour un PC **Confirmé** [S5]. Les profils annoncés sont HSP, HFP, DUN et OPP ; **FTP** et **Fax** n'apparaissent que dans une des deux bases consultées [S7] [S8].
- Ubuntu 26.04 a **tout ce qu'il faut, sans pile ancienne** : BlueZ 5.85 et obexd sont déjà installés [S39].
- **OBEX Object Push** fonctionne pour les **vCard et vCal** **Confirmé** côté téléphone [S5] [S6]. Pour les fichiers WML, WMLC, WBMP ou GIF : **Inconnu**, et refus probable. Même accepté, un tel fichier n'aurait **aucun endroit où être ouvert** : pas de gestionnaire de fichiers, pas de stockage extensible [S5] [S7].
- Le Bluetooth **n'est pas une porteuse WAP**. Le navigateur utilise **GPRS** ou **« GSM data » (CSD)** **Confirmé** [S4] [S5]. Le profil DUN fait du téléphone le modem du PC, c'est-à-dire le sens inverse. Aucun profil réseau (LAN, PAN) n'est annoncé. Consulter le site par Bluetooth est donc **Impossible**.
- Ce que le Bluetooth permet d'utile :
  1. **écrire les signets et les réglages WAP** avec gnokii (pilote `nk6510`) ou gammu **À expérimenter** [S20] [S21] [S24] ;
  2. **installer une MIDlet** Java de 30 Ko au plus avec `gammu nokiaaddfile` **À expérimenter** [S5] [S9] [S24]. C'est la seule façon d'afficher du contenu sans réseau, hors du navigateur WAP ;
  3. **déposer un SMS de type push SI** avec `gammu savesms WAPINDICATOR`. Son traitement par la Service inbox est **Inconnu** [S24].

## Fiche technique (partie D)

| Caractéristique | Valeur | Statut |
|---|---|---|
| Navigateur, protocole | WAP 1.2.1 (conformité « June 2000 ») | Confirmé [S4] [S7] |
| Langage | WML (le manuel : « The WAP services use Wireless Mark-Up Language (WML) » ; HTML non affiché) | Confirmé [S5] ; version WML 1.2 Probable (WAP 1.2.1) ; le WML 1.1 du dépôt devrait passer (Probable) |
| WMLScript | Non cité explicitement ; les bibliothèques publiques WTAI sont prises en charge | Probable [S4] |
| Images | WBMP, GIF 87a, GIF 89a animé (≤ 13 images, ≤ 2,4 Ko). Zone d'application 96 × 45 ; zone graphique de 78 × 30, défilante | Confirmé [S4] |
| Push | **Service Indication** (SI), rangée dans la **Service inbox** ; la réception se règle dans le téléphone | Confirmé [S4] [S5] |
| Cookies | Oui (réglage activable) | Confirmé [S5] |
| Signets, cache | 25 signets ; cache de 20 entrées ; signets reçus par message texte | Confirmé [S5] |
| Porteuses WAP | GPRS, « GSM data » (CSD) ; HSCSD annoncé en Europe | Confirmé [S4] [S5] ; HSCSD Probable [S7] |
| Porteuse SMS pour le WAP | Absente du tableau Forum Nokia (« CSD, GPRS ») | Probable [S4] |
| Taille maximale d'un deck | Renvoyée à un document Forum Nokia introuvable | Inconnu |
| SAR (segmentation WTP) | « Some of the Series 30 phones » : 6310i non précisé | Inconnu [S4] |
| Java | CLDC 1.0, MIDP 1.0, Nokia UI API ; applications ≤ 30 Ko chacune ; installation par WAP ou par le PC (Application Installer de PC Suite) | Confirmé [S5] [S8] |
| Mémoire Java totale | — | Inconnu |
| Stockage de fichiers | Pas de galerie documentée ; stockage non extensible | Confirmé [S5] [S7] |
| Écran | 96 × 65, 6 lignes de texte | Confirmé [S7] |
| Bluetooth | 1.1 ; activé par Menu 11 ; code d'appairage de 1 à 16 chiffres ; une connexion active à la fois ; visibilité « Shown to all » ou « Hidden » ; option « Request conn. authorisation » | Confirmé [S5] [S6] [S7] |
| Profils | HSP, HFP, DUN, OPP [S8] ; plus FTP et Fax [S7] | HSP/HFP/DUN/OPP **Confirmé** ; FTP et Fax **Probable** |
| IrDA | vCard et vCal ; activé par Menu 10 ; ≈ 1 m | Confirmé [S6] |

## Profils Bluetooth et usage pour le WAP

| Profil ou canal | Rôle du 6310i | Intérêt pour le site WAP | Statut |
|---|---|---|---|
| **OPP** (OBEX Object Push) | Reçoit et envoie des objets | vCard et vCal seulement ; autres types inconnus | Confirmé (vCard/vCal) ; autres types **Inconnu** |
| **FTP** (OBEX File Transfer) | Serveur de fichiers ? | Les sources ne disent pas ce qu'il expose | **Inconnu** ; à explorer (test B2) |
| **DUN** | **Passerelle** : le téléphone est le modem du PC | Sens inverse : le PC sort par le réseau du téléphone | Confirmé ; **Impossible** comme porteuse WAP |
| HSP, HFP | Audio | Aucun | — |
| Fax | Modem fax | Aucun | — |
| RFCOMM Nokia (PhoNet/FBUS) | Gestion du téléphone (gnokii : canal **14** forcé pour la gamme 6510 ; gammu : `bluephonet` ou `bluerfphonet`) | Écrire signets et réglages ; installer une MIDlet | Probable [S20] [S24] |
| LAN Access, PAN | Non annoncés | Il n'y a pas d'IP entre le PC et le téléphone | **Impossible** |

## Outils Ubuntu : nécessaires, optionnels, obsolètes

| Outil | Paquet (26.04) | État | Usage ici | Avis |
|---|---|---|---|---|
| `bluetoothctl` | `bluez` 5.85, installé | Outil de référence de BlueZ 5 [S34] | Allumer, scanner, appairer, faire confiance, lister les UUID | **Nécessaire** |
| `obexd` | `bluez-obexd` 5.85, installé ; service utilisateur activé par D-Bus | Démon OBEX actuel [S35] [S39] | Sessions OPP et FTP | **Nécessaire** (automatique) |
| `obexctl` | `bluez`, installé | Client en ligne de commande d'obexd [S35] | `connect … opp`, `send` ; `connect … ftp`, `ls` | **Nécessaire** |
| `sdptool` | `bluez`, présent | Outil de l'ère BlueZ 4, toujours livré [S39]. `browse <adresse>` interroge l'appareil distant directement [S35] | Liste détaillée des services et canaux RFCOMM | **Utile** (ancien) |
| `rfcomm`, `hcitool`, `hciconfig` | `bluez`, présents | Anciens outils, remplacés par `bluetoothctl` et `btmgmt` | Non nécessaires | **Obsolètes** (Probable) |
| `obexftp` | 0.24.2, disponible, non installé | OpenOBEX, projet ancien mais empaqueté [S36] | Alternative à obexctl, sans D-Bus | Optionnel |
| `ussp-push` | 0.11, disponible | Client OBEX Push minimal [S37] | Alternative pour un envoi unique | Optionnel |
| `bluez-tools` (`bt-device`, `bt-obex`…) | Version de 2017 | Non maintenu depuis 2017 [S39] | — | Non nécessaire |
| `blueman`, `gnome-bluetooth-sendto` | Disponibles | Interfaces graphiques | Appairage et envoi à la souris | Optionnel |
| `gnokii` (`gnokii-cli`) | 0.6.31 (dernière version, 2011) [S23] | Ancien, toujours empaqueté | Signets et réglages WAP sur le 6310i (`nk6510`) | Utile, **À expérimenter** |
| `gammu` | 1.42.0 (projet en amont actif : 1.45.2) [S24] [S39] | Maintenu | `identify`, `nokiaaddfile`, `getwapbookmark`, `savesms WAPINDICATOR` | Utile, **À expérimenter** |

**Différences entre versions d'Ubuntu** : BlueZ 5.64 en 22.04, 5.72 en 24.04, 5.85 en 26.04 [S38].

- Les commandes `bluetoothctl` utilisées ici (`power`, `agent`, `default-agent`, `scan`, `pair`, `trust`, `info`, `connect`) sont celles de la page de manuel de 5.85 [S34]. Elles existent aussi dans les versions 5.6x et 5.7x **Probable**.
- Sur 26.04, le manuel est découpé par sous-menu (`bluetoothctl-scan(1)`, `bluetoothctl-mgmt(1)`…) [S34].
- L'option `scan bredr` (scan Bluetooth classique seul) figure dans le manuel de 5.85. Sur une version plus ancienne, utiliser `scan on`.

## Procédure (Ubuntu 26.04, aucune installation requise pour les étapes 1 à 5)

Statut général : **À expérimenter**. Aucune de ces commandes n'a été lancée face à un vrai 6310i.

### 0. Préparer le téléphone

1. **Menu 11 (Bluetooth) → On** [S6].
2. **Visibilité** : « Shown to all » [S5].
3. **Nom** : relever le nom Bluetooth du téléphone (par défaut « Nokia 6310i ») [S5].
4. **Firmware** : relever la version. gammu la donne (`gammu identify`). Elle détermine la connexion gammu (`bluerfphonet` avant 5.50) [S24].

### 1. Détecter le téléphone

```sh
bluetoothctl
[bluetooth]# power on
[bluetooth]# agent on
[bluetooth]# default-agent
[bluetooth]# scan bredr          # Bluetooth classique ; « scan on » sur les anciennes versions
#   attendre une ligne « [NEW] Device XX:XX:XX:XX:XX:XX Nokia 6310i »
[bluetooth]# scan off
[bluetooth]# devices
```

Commandes tirées de `bluetoothctl(1)` 5.85 [S34].

### 2. Appairer et faire confiance

```sh
[bluetooth]# pair XX:XX:XX:XX:XX:XX
#   appareil Bluetooth 1.1 : appairage « legacy » par code PIN.
#   L'agent de bluetoothctl demande un code PIN : saisir par ex. 1234,
#   puis le même code sur le téléphone quand il le demande (1 à 16 chiffres [S5]).
[bluetooth]# trust XX:XX:XX:XX:XX:XX
[bluetooth]# info XX:XX:XX:XX:XX:XX
```

- `info` affiche `Paired: yes`, `Trusted: yes` et la liste des **UUID**. Correspondances usuelles :
  - 0x1105 : OBEX Object Push ;
  - 0x1106 : OBEX File Transfer ;
  - 0x1103 : Dial-up Networking ;
  - 0x1101 : Serial Port ;
  - 0x1108 et 0x111e : casque et mains libres.
- La demande de code PIN par l'agent pour un appareil sans « Secure Simple Pairing » est **Probable**. Le comportement du contrôleur AX201 face à un appareil 1.1 est **À expérimenter**.

### 3. Vérifier les services et les profils

```sh
sdptool browse XX:XX:XX:XX:XX:XX              # tous les enregistrements SDP [S34]
sdptool search --bdaddr XX:XX:XX:XX:XX:XX OPUSH
sdptool search --bdaddr XX:XX:XX:XX:XX:XX FTP
sdptool search --bdaddr XX:XX:XX:XX:XX:XX DUN
sdptool search --bdaddr XX:XX:XX:XX:XX:XX SP
```

- Pour chaque service, noter le **canal RFCOMM** (« Channel: N »). Ces canaux servent à `obexftp -B` et à `ussp-push`.
- `sdptool browse <adresse>` interroge le téléphone directement [S35]. L'option `--compat` de bluetoothd ne devrait pas être nécessaire **Probable**.
- Si `sdptool` échoue, la liste d'UUID de `bluetoothctl info` suffit pour savoir **quels** profils existent, mais pas pour connaître les canaux.

### 4. Envoyer un fichier (OBEX Object Push)

Fichier de test (vCard 2.1, fins de ligne CRLF) :

```sh
printf 'BEGIN:VCARD\r\nVERSION:2.1\r\nN:Labo;WAP\r\nTEL:0123456789\r\nEND:VCARD\r\n' > ~/labo.vcf
```

**Avec obexctl** (recommandé : utilise obexd, déjà installé) :

```sh
obexctl
[obex]# connect XX:XX:XX:XX:XX:XX opp
[XX:XX…]# send /home/<utilisateur>/labo.vcf
#   suivre l'état du transfert affiché (queued → active → complete / error)
[XX:XX…]# disconnect
[obex]# quit
```

- `connect <dev> [uuid] [channel|PSM]`, avec la cible `opp` par défaut, et `send <file>` sont tirés de `tools/obexctl.c` [S35].
- `send` attend un chemin **absolu**, car il est transmis tel quel à obexd **Probable**.

**Alternatives** (après `sudo apt install obexftp` ou `sudo apt install ussp-push`) :

```sh
obexftp --bluetooth XX:XX:XX:XX:XX:XX --channel N --nopath --noconn --uuid none --put labo.vcf  # [S36]
ussp-push XX:XX:XX:XX:XX:XX@N labo.vcf labo.vcf                                                  # [S37]
```

Ici, `N` est le canal OPUSH relevé à l'étape 3.

### 5. Plusieurs fichiers, arborescence

- **OPP** envoie **un objet par opération**. On répète `send` pour chaque fichier. OPP n'a pas de notion de dossier : une arborescence ne peut pas être conservée **Probable** (nature du profil).
- **FTP**, si le 6310i l'expose vraiment :

  ```sh
  obexctl
  [obex]# connect XX:XX:XX:XX:XX:XX ftp
  [XX:XX…]# ls
  [XX:XX…]# cd <dossier>
  [XX:XX…]# cp /home/<utilisateur>/fichier :fichier    # envoi (put) ; « : » en tête désigne le fichier distant (Probable [S35])
  ```

  Ce que le téléphone expose en FTP est **Inconnu**. Il faut d'abord voir si `connect … ftp` réussit et ce que `ls` renvoie (test B2).

### 6. Vérifier le transfert

- **Téléphone** : message de réception (carte de visite ou note d'agenda reçue), puis **Afficher** → **Enregistrer** [S6].
- **PC** : obexctl indique la fin du transfert. En cas d'échec, regarder `journalctl --user -u obex -e` (obexd tourne en service utilisateur [S39]).
- **Trace bas niveau** : `sudo btmon` dans un autre terminal (outil du paquet `bluez` [S39]).

### 7. Piloter le téléphone (signets, réglages, Java)

Ces étapes demandent `sudo apt install gnokii-cli` ou `sudo apt install gammu`. Toutes sont **À expérimenter**.

**gnokii** (pilote `nk6510` : le 6310i figure dans sa liste de modèles ; en Bluetooth, il force le canal RFCOMM 14 [S20]). Configuration, d'après `gnokii(1)` [S21] :

```ini
[global]
port = XX:XX:XX:XX:XX:XX
model = 6310i
connection = bluetooth
```

```sh
gnokii --identify
gnokii --getwapbookmark 1
gnokii --writewapbookmark "Labo WAP" "http://192.168.1.10/WAP/index.php"
gnokii --getwapsetting 1 -r
gnokii --activatewapsetting 1
```

**gammu** (`~/.gammurc`, d'après la page de configuration [S24]) :

```ini
[gammu]
device = XX:XX:XX:XX:XX:XX
connection = bluerfphonet    ; firmware < 5.50 ; sinon essayer bluephonet
```

```sh
gammu identify
gammu getwapbookmark 1
gammu getwapsettings 1
gammu nokiaaddfile Application monappli      # monappli.jad + monappli.jar dans le dossier courant [S24]
gammu savesms WAPINDICATOR "http://192.168.1.10/WAP/index.php" "Labo WAP"
```

- Un possesseur de 6310i a installé une MIDlet avec `gammu --nokiaaddfile Application appname` en 2006, sans préciser la liaison [S9]. La limite est de **30 Ko** par application [S5].
- `savesms` range le message dans un dossier SMS du téléphone. Qu'un SI déposé ainsi apparaisse dans la **Service inbox** est **Inconnu**. En temps normal, un SI arrive par le réseau (voir [05](05-transfert-site-wap.md)).

## Formats de fichiers

| Format | Extension, type | Accepté en Bluetooth ? | Consultable ? |
|---|---|---|---|
| Carte de visite | `.vcf`, vCard | **Confirmé** [S5] [S6] | Oui, dans le répertoire |
| Note d'agenda | `.vcs`, vCalendar | **Confirmé** [S5] [S6] | Oui, dans l'agenda |
| WML, WMLC | `.wml`, `.wmlc` | **Inconnu** (aucune mention) | **Impossible** en local : le navigateur ne charge que par une porteuse [S4] [S5] |
| WBMP, GIF | `.wbmp`, `.gif` | **Inconnu** | Pas de visionneuse de fichiers documentée (Inconnu) |
| MIDlet | `.jad` + `.jar` | Par OPP : **Inconnu** ; par gammu (PhoNet) : **Probable** [S9] | Oui, comme application Java (pas dans le navigateur) |
| Sonneries, logos | — | Par SMS (Smart Messaging) ; en Bluetooth : **Inconnu** | — |

## Problèmes potentiels et solutions

| Problème | Piste |
|---|---|
| Le téléphone n'apparaît pas au scan | Bluetooth activé et visibilité « Shown to all » [S5] ; utiliser `scan bredr` ; un 1.1 ne répond qu'aux recherches classiques |
| Appairage refusé ou sans demande de PIN | Relancer `agent on` et `default-agent` ; supprimer l'appareil (`remove`) puis recommencer ; lancer l'appairage depuis le téléphone ; essayer `blueman` |
| « Connection refused » en OPP | Le 6310i n'accepte qu'**une connexion à la fois** [S5] : couper un kit mains libres ou une autre session ; vérifier l'option « Request conn. authorisation » |
| Fichier refusé | Type non pris en charge (attendu hors vCard/vCal) ; noter le message exact |
| gammu ne se connecte pas | Firmware antérieur à 5.50 : `bluerfphonet` ; sinon `bluephonet` ; essayer d'imposer un canal `device = XX:…/15` ou `/14` [S24] [S20] |
| obexctl ne démarre pas de session | Vérifier `systemctl --user status obex` ; obexd est activé à la demande par D-Bus [S39] |
| Coupures | Rapprocher le téléphone ; le Bluetooth 1.1 est lent, les transferts prennent du temps |
