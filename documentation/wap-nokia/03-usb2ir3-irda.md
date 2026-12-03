# 03 — Adaptateur USB2IR3 sous Ubuntu

Statuts : **Confirmé** · **Probable** · **À expérimenter** · **Impossible** · **Inconnu**. Sources `[S#]` : [08-sources-documentation.md](08-sources-documentation.md).

## En bref

- L'**USB2IR3** (StarTech) utilise la puce **SigmaTel STIr4200** : USB 1.1, IrDA 1.1, en FIR, MIR, SIR et ASKIR, avec une portée de 1 m. StarTech ne fournit que des pilotes **Windows** **Confirmé** [S10] [S11].
- Sous Linux, ce dongle relevait du pilote **`stir4200`** (option `SIGMATEL_FIR`). Ce pilote faisait partie de la pile IrDA du noyau. Le pilote générique `irda-usb` ne le prend pas en charge, car la puce ne suit pas la spécification USB-IrDA **Confirmé** [S12] [S13].
- La pile IrDA et ses pilotes ont été **supprimés en 2018, dans la fenêtre de fusion de 4.17** **Confirmé** [S14]. Ubuntu 26.04 (noyau 7.0) n'a ni pile IrDA, ni `stir4200`, ni `irda-utils` **Confirmé** [S39]. L'adaptateur y est **inexploitable nativement** : **Impossible** sans développement lourd.
- **Ubuntu 18.04 (noyau 4.15)** compile encore la pile en staging : `CONFIG_IRDA=m`, `IRCOMM`, `IRTTY_SIR`, **`SIGMATEL_FIR=m`** **Confirmé** [S15]. Elle publie aussi `irda-utils`, `obexftp` et `gnokii` [S16]. Dans une VM 18.04 avec redirection USB, ou sur une machine en 18.04, l'adaptateur est **probablement exploitable**. **À expérimenter**.
- Même en fonctionnement, il ne servira pour le 7110 qu'à :
  - échanger des cartes de visite et des notes d'agenda ;
  - le piloter avec gnokii (réglages et signets WAP) ;
  - éventuellement l'utiliser comme modem.

  Ce n'est pas une porteuse WAP (voir [01](01-nokia-7110-irda.md)).

## Identification

| Élément | Valeur | Statut |
|---|---|---|
| Fabricant, modèle | StarTech.com USB2IR3 « USB to Infrared IrDA Adapter » | Confirmé [S10] |
| Puce | « Chipset ID: Sigmatel - STir4200 » | Confirmé [S10] |
| Interface | USB 1.1, 12 Mbit/s, alimenté par l'USB | Confirmé [S10] |
| Modes IR | FIR 4 Mbit/s, MIR 1,15 Mbit/s, SIR 115,2 kbit/s, ASKIR 56 kbit/s ; IrDA 1.1 | Confirmé [S10] |
| Portée | 1 m en vue directe | Confirmé [S10] |
| Systèmes annoncés | Windows 2000, XP et Vista (32/64 bits) ; le manuel cite aussi Windows 7 | Confirmé [S10] ; Probable [S11] |
| Identifiant USB | `066f:4200` (SigmaTel) | Probable [S12] ; à relever avec `lsusb` |
| Disponibilité | Épuisé chez les revendeurs consultés | Probable [S11] |

## Linux : historique et état actuel

| Date, version | Événement | Source |
|---|---|---|
| Ère 2.4-2.6 | Pile Linux-IrDA complète : `irda`, `irtty-sir`, `ircomm-tty`, `irnet`, `irlan`, pilotes FIR dont `stir4200`, outils `irda-utils` | [S13] |
| Août 2017 | Greg Kroah-Hartman déplace la pile dans `drivers/staging` « so we can delete it » | [S14] |
| Noyau 4.15 (Ubuntu 18.04) | Pile toujours compilée, sous « Staging drivers >> IrDA (infrared) subsystem support », avec `SIGMATEL_FIR=m` | [S15] |
| 14/03/2018 | Commit « staging: irda: remove the irda network stack and drivers », fusionné pour 4.17-rc1 | [S14] |
| 16/04/2018 | Retrait des derniers restes (sysctl, documentation) | [S14] |
| Debian | `irda-utils` 0.9.18-15 (2017) est la dernière version ; le paquet est absent de toutes les suites actuelles | [S17] |
| Ubuntu | `irda-utils` publié jusqu'à Focal 20.04. Mais le noyau de 20.04 (5.4) n'a plus la pile | [S16] [S14] |
| Ubuntu 26.04 | Pas de `CONFIG_IRDA`, pas de `linux/irda.h`, pas d'`irda-utils` | [S39] |

### Ce qu'il y a quand même dans Ubuntu 26.04

- **Le module `ir-usb`** (`CONFIG_USB_SERIAL_IR`) **Confirmé** [S39].

  Il ne gère que les dongles conformes à la classe USB « IrDA Bridge » (FE/02/00) et trois modèles (09C4:0011, 08E9:0100, 050F:0180). Il les présente comme un simple port série, **sans pile IrDA**. Le *HOWTO* le disait déjà « NOT compatible with the IrDA stack » [S13]. Il ne vise **pas** le STIr4200.
- **Un portage hors arbre** de la pile IrDA, maintenu pour les noyaux 5.x à 7.x : **Inconnu** (une recherche GitHub n'a rien donné). La suppression a retiré plusieurs dizaines de milliers de lignes : le pull de 4.17-rc1 annonce environ 91 000 lignes supprimées, dont l'essentiel vient de l'IrDA [S14]. Les réintégrer dans un noyau de 2026 serait un très gros travail. Ce n'est pas recommandé.

### Outils demandés : disponibilité réelle

| Outil | Rôle | Ubuntu 26.04 | Ubuntu 18.04 |
|---|---|---|---|
| `irda-utils` (`irattach`, `irdadump`, `irdaping`) | Attacher un port IrDA, observer le trafic, tester une liaison | **Absent** [S39] | 0.9.18-14ubuntu2 [S16] |
| `irattach` | Attache un TTY (`irtty-sir`, SIR) ou une interface `irda0` (pilote FIR/USB) à la pile ; `-s` lance la découverte ; `-d` ajoute un pilote de dongle série | **Impossible** (pas de pile) | **Confirmé** [S18] |
| `irnet` | PPP sur IrDA (IrLMP) | **Impossible** | Module `IRNET=m` [S15] ; non géré par le 7110 (Inconnu) |
| `ircomm` (`ircomm`, `ircomm-tty`, `/dev/ircomm0`) | Port série virtuel sur IrDA (modem, AT) | **Impossible** | `IRCOMM=m` [S15] |
| OpenOBEX (`libopenobex`, `openobex-apps`) | Bibliothèque et outils OBEX | Paquet 1.7.2 présent, mais sans transport IrDA possible (pas d'`AF_IRDA` dans le noyau) **Impossible** en IrDA | Probable |
| `obexftp -i` | Transfert OBEX sur IrDA | **Impossible** en IrDA (0.24.2 présent pour le Bluetooth) [S36] [S39] | 0.24-5build4 [S16] : Probable |
| obexd de BlueZ (« Linux OBEX » actuel) | OBEX sur Bluetooth | Installé [S39], **sans IrDA** | — |
| gnokii, `connection = irda` | PhoNet sur IrDA (`AF_IRDA`, « Nokia:PhoNet ») | **Impossible** [S20] | 0.6.31 [S16] : Probable |
| gammu, connexions `irda*` | Passe par `/dev/ircomm0` (« Native IrDA is not supported on Linux ») | **Impossible** [S24] | gammu 1.39.0 [S16] : Probable |
| bluez | Bluetooth uniquement | Sans objet pour l'IrDA | — |

## Choisir un environnement IrDA

| Option | Avantages | Inconvénients | Statut |
|---|---|---|---|
| **VM Ubuntu 18.04 + redirection USB** (QEMU/KVM sur l'hôte 26.04) | Pas de seconde machine ; on garde 26.04 | USB 1.1 redirigé : latence ; il faut installer un hyperviseur sur l'hôte (décision de l'utilisateur) | **À expérimenter** |
| **Machine physique ou clé USB amorçable en 18.04** | Accès USB direct, le plus fiable | Seconde machine, ou redémarrage | **Probable** |
| **Vieux portable à port IrDA intégré** sous une distribution à noyau ≤ 4.16 | Pas d'adaptateur | Matériel à trouver ; puce IrDA propre à chaque portable | Inconnu |
| Portage de la pile sur un noyau récent | — | Très gros travail | Non recommandé |

**Important** : seul le noyau **GA 4.15** de 18.04 contient la pile. Les noyaux HWE de 18.04 (5.x) ne l'ont plus [S14]. Les images 18.04.2 et suivantes installent souvent un noyau HWE **Probable**. Vérifier `uname -r` (attendu : `4.15.0-…`) et installer au besoin le méta-paquet `linux-generic` (noyau GA).

**Sécurité** : 18.04 n'est plus dans son support standard. Une fois les paquets installés, garder la VM ou la machine **hors réseau**. Elle ne sert qu'à l'IrDA.

## Procédure dans Ubuntu 18.04

Toute cette procédure est **À expérimenter** : aucun test matériel n'a été fait.

### 1. Matériel et prérequis

- Adaptateur USB2IR3, téléphone Nokia 7110 chargé (ou 6310i, qui a aussi l'IrDA [S6]).
- Hôte Ubuntu 26.04 avec un hyperviseur, ou une machine en 18.04.
- Image d'installation Ubuntu 18.04 amd64 (archives Ubuntu).
- Dépendances dans 18.04 : `irda-utils`, `obexftp`, gnokii (paquet `gnokii-cli`), `minicom` (facultatif, pour le test du modem).

### 2. Détection sur l'hôte 26.04 (lecture seule)

```sh
lsusb                                   # attendu : une ligne 066f:4200 (SigmaTel)
lsusb -v -d 066f:4200 | grep -E 'idVendor|idProduct|bInterfaceClass'
sudo dmesg | tail                       # aucun pilote ne doit s'y lier sur 26.04
grep -i irda /boot/config-$(uname -r)   # vide : pas de pile IrDA
```

### 3. VM avec redirection USB (si on choisit la VM)

Ces commandes s'exécutent sur l'hôte, après installation d'un hyperviseur : `sudo apt install qemu-system-x86 qemu-utils`. **Cette installation modifie le système** ; elle reste à la décision de l'utilisateur.

```sh
qemu-img create -f qcow2 bionic-irda.qcow2 20G
# installation : ajouter -cdrom ubuntu-18.04.x-live-server-amd64.iso au premier lancement
sudo qemu-system-x86_64 -enable-kvm -m 2048 \
  -drive file=bionic-irda.qcow2,format=qcow2 \
  -device qemu-xhci \
  -device usb-host,vendorid=0x066f,productid=0x4200
```

- La syntaxe `usb-host,vendorid=…,productid=…` est celle de la documentation QEMU, qui qualifie la fonction d'expérimentale [S42].
- `sudo` sert à donner à QEMU l'accès à `/dev/bus/usb`. Une règle udev dédiée peut le remplacer.
- Pour le Flipper (voir [02](02-flipper-zero-irda.md)), remplacer les identifiants par ceux affichés par `lsusb`.

### 4. Dans Ubuntu 18.04 : installation et chargement

```sh
uname -r                                    # doit commencer par 4.15.0
sudo apt install irda-utils obexftp gnokii-cli minicom
# brancher (ou rediriger) l'adaptateur, puis :
dmesg | grep -i -E 'stir|irda'              # le pilote stir4200 doit s'annoncer
lsmod | grep -E 'stir4200|irda'
ip link show irda0                          # interface créée par le pilote
```

Si le module ne se charge pas tout seul : `sudo modprobe stir4200`. Le nom du module vient du fichier source `stir4200.c` **Probable**.

### 5. Établir la liaison

```sh
sudo irattach irda0 -s     # interface FIR/USB + découverte [S18]
sudo irdadump              # observer les trames (Ctrl-C pour quitter) [S13]
```

- Sur le 7110 : **Menu 9 (Infrarouge)**. Le téléphone attend 2 minutes [S1]. Le placer face à l'adaptateur, à moins de 1 m, idéalement 20 à 50 cm.
- Attendu dans `irdadump` : des trames `xid:cmd` (PC) et `xid:rsp` (téléphone) avec le nom de l'appareil, comme « … Nokia 6100 hint=8101 [ PnP Telephony ] » [S13].
- Liste des appareils vus : `cat /proc/net/irda/discovery` (interface de l'ancienne pile) **Probable**.

### 6. Échanges possibles

**a) gnokii (PhoNet sur IrDA) : réglages et signets WAP.**

Le fichier de configuration de gnokii est probablement `~/.config/gnokii/config` (`~/.gnokiirc` dans les anciennes versions) **Probable**. Le vérifier dans la section FILES de `man gnokii`. Contenu documenté pour un 7110 [S19] :

```ini
[global]
port = /dev/ircomm0
model = 6210
connection = irda
```

Le pilote `nk7110` accepte aussi le modèle `7110` [S20]. Commandes, d'après [S21] et [S23] :

```sh
gnokii --identify                       # modèle, IMEI, version du firmware
gnokii --getwapsetting 1 -r             # lire le jeu de réglages WAP n° 1 (format brut)
gnokii --getwapbookmark 1               # lire le signet n° 1
gnokii --writewapbookmark "Labo WAP" "http://192.168.1.10/WAP/index.php"
gnokii --getwapsetting 1 -r > wap1.txt  # modèle à éditer…
gnokii --writewapsetting < wap1.txt     # …puis réécrire
gnokii --activatewapsetting 1
```

- L'adresse IP est un exemple : avec Kannel, c'est l'adresse vue par la passerelle (voir [`docs/nokia-7110.md`](../../docs/nokia-7110.md)).
- Si la négociation de vitesse échoue, réduire le débit maximal : `echo 115200 > /proc/sys/net/irda/max_baud_rate`, ou une valeur plus basse [S19].

**b) Modem IrCOMM (diagnostic).**

```sh
sudo modprobe ircomm-tty
minicom -D /dev/ircomm0       # taper AT puis Entrée : « OK » attendu [S19]
```

Ce test confirme la pile IrCOMM, mais il ne sert pas au WAP : le téléphone devient le modem du PC.

**c) Carte de visite par OBEX.**

```sh
printf 'BEGIN:VCARD\r\nVERSION:2.1\r\nN:Labo;WAP\r\nTEL:0123456789\r\nEND:VCARD\r\n' > labo.vcf
obexftp --irda --nopath --noconn --uuid none --put labo.vcf   # OBEX PUSH [S36]
```

Le 7110 doit être en réception (Menu 9). Que le 7110 parle OBEX en IR est **Inconnu**. Il peut aussi utiliser un protocole propre à Nokia.

### 7. Vérifications

- `irdadump` montre des échanges `xid` puis `snrm`/`ua` (connexion IrLAP) pendant gnokii ou obexftp.
- gnokii : `--identify` répond ; un signet écrit apparaît dans le menu Services → Signets du téléphone.
- OBEX : le téléphone affiche « Carte de visite reçue » [S1].

## Problèmes potentiels et solutions

| Problème | Cause probable | Solution |
|---|---|---|
| Aucun pilote sur 26.04 | Pile IrDA retirée [S14] | Passer à 18.04 (GA 4.15) |
| `stir4200` absent dans 18.04 | Noyau HWE (5.x) au lieu de GA | Installer `linux-generic`, redémarrer sur le 4.15 |
| Périphérique invisible dans la VM | Droits sur `/dev/bus/usb`, ou mauvais identifiants | Lancer QEMU avec les droits, vérifier `lsusb` sur l'hôte |
| Conflit avec `ir-usb` | Les deux pilotes visent des dongles différents, mais `ir-usb` est incompatible avec la pile [S13] | Ne pas charger `ir-usb` dans la VM |
| Découverte vide | Port IR du téléphone fermé ou délai expiré, distance, lumière forte | Relancer Menu 9 juste avant, rapprocher les appareils, baisser la lumière |
| La connexion tombe en cours de transfert | Négociation à 115 200 instable via USB et VM | Limiter `max_baud_rate` à 9 600 [S19] |
| gnokii très lent | Connu en IrDA [S22] | Patience ; limiter le nombre d'opérations |
| `obexftp` refusé par le 7110 | Protocole IR du 7110 inconnu (OBEX ? IrMC ?) | Noter le résultat (test U5) ; passer par gnokii |

## Conclusion

L'USB2IR3 est **un bon candidat pour l'IrDA**, à condition d'accepter un **environnement Ubuntu 18.04 isolé**. Sur Ubuntu 26.04, il n'est utilisable qu'en écrivant un pilote et une pile complète, ce qui sort du cadre. Dans tous les cas, il ne transmet pas le site WAP au navigateur du 7110. Il permet seulement de **configurer** le téléphone pour le labo GSM.
