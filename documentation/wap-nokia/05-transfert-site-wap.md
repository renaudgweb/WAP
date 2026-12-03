# 05 — Méthodes de transfert et de consultation d'un site WAP

Statuts : **Confirmé** · **Probable** · **À expérimenter** · **Impossible** · **Inconnu**. Sources `[S#]` : [08-sources-documentation.md](08-sources-documentation.md).

## Cinq mécanismes à ne pas confondre

| Mécanisme | Ce qui circule | Couche | Exemple | Utile pour afficher le site ? |
|---|---|---|---|---|
| **Transfert d'objet** (OBEX) | Un fichier (vCard, vCal…) déposé dans une application du téléphone | OBEX sur Tiny TP (IrDA) ou sur RFCOMM (Bluetooth) | `obexctl send labo.vcf` | Non : aucun des deux téléphones n'a d'endroit où ranger ni ouvrir du WML |
| **Gestion du téléphone** (PhoNet/FBUS) | Commandes propriétaires Nokia : répertoire, SMS, réglages, signets, Java | IrLMP (IrDA) ou RFCOMM (Bluetooth) | `gnokii --writewapbookmark` | Indirectement : prépare le navigateur (signet, réglages) |
| **Réglages et signets OTA** (Smart Messaging) | Un SMS binaire qui contient un profil ou un signet | SMS, donc réseau GSM | Groupe `ota-setting` de Kannel | Indirectement |
| **Push WAP** (SI/SL) | Une *notification* (texte et URL) ; le contenu est ensuite **chargé** par le navigateur | WSP Push, sur SMS ou sur IP | PPG de Kannel ; `gammu sendsms WAPINDICATOR` | Indirectement : ne transporte pas la page |
| **Navigation** (pull) | Requêtes WSP et decks WMLC | WSP/WTP/WDP sur UDP (CSD, GPRS) ou sur SMS, jusqu'à une **passerelle** puis HTTP | Kannel + Apache | **Oui** : c'est le seul mécanisme qui affiche le site dans le navigateur |

Points clés :

- **OBEX n'est pas une liaison réseau.** Il transporte des objets entre deux applications. Il n'y a ni IP, ni UDP, ni WDP. Le navigateur WAP ne peut donc rien en faire.
- **DUN et IrCOMM ne sont pas des porteuses WAP pour le téléphone.** Le téléphone y joue le rôle de modem du PC : le PC sort vers le réseau GSM, pas l'inverse.

## Scénario 1 — Transfert direct de fichiers

| Question | Nokia 7110 | Nokia 6310i |
|---|---|---|
| Fichiers WML | **Impossible** : pas de mémoire de fichiers [S3] ; l'IR ne reçoit que des cartes et des notes [S1] | **Inconnu** (OPP documenté pour vCard et vCal seulement [S5] [S6]) ; refus probable |
| Fichiers WMLC | **Impossible** | **Inconnu** |
| Images WBMP | **Impossible** | **Inconnu** |
| Dossiers, arborescence | **Impossible** | OPP sans dossiers (Probable). Le contenu du profil FTP est **Inconnu** |
| Stockage disponible | Aucun [S3] | Aucun stockage de fichiers documenté ; mémoire Java ≤ 30 Ko par application [S5] |
| Ouvrir un fichier local dans le navigateur | **Impossible** | **Impossible** d'après la documentation : le navigateur charge par une porteuse (GPRS ou GSM data) [S4] [S5] ; aucun visualiseur de fichiers documenté |

**Conclusion** : sur ces deux téléphones, transférer un fichier ne permet pas de le consulter. Les tests B4 et B5 de [07](07-protocoles-experimentaux.md) ne servent qu'à fermer la question du 6310i.

## Scénario 2 — Envoi d'une page

| Mécanisme | Nokia 7110 | Nokia 6310i |
|---|---|---|
| Push **Service Indication** (SI) | **Impossible** : pas de push en WAP 1.1 [S2] | **Confirmé** : SI rangé dans la Service inbox, puis « Retrieve » lance le navigateur [S4] [S5] |
| Push **Service Loading** (SL), chargement automatique | **Impossible** | **Inconnu** : seul le SI est documenté [S4] |
| Signet reçu | Par SMS OTA à partir de la version 4.94 [S2] ; par gnokii en IrDA : **À expérimenter** [S20] | Par message texte [S5] ; par gnokii ou gammu en Bluetooth : **À expérimenter** [S20] [S24] |
| Réglages reçus | Par SMS OTA [S2] ; Kannel `ota-setting` ([`docs/kannel.md`](../../docs/kannel.md)) | Par SMS (« Service settings ») [S5] |

**Transport d'un push** :

- **Par le réseau** : la PPG de Kannel accepte un document PAP avec `bearer="sms"` (adresse `WAPPUSH=+numéro/TYPE=PLMN`) ou `bearer="CSD"` (adresse IPv4) **Confirmé** [S40]. Le SMS doit ensuite passer par un SMSC, celui d'osmo-msc dans le labo (voir [`docs/osmocom.md`](../../docs/osmocom.md)). `gnokii --sendsms … --wappush url` [S21] et `gammu sendsms WAPINDICATOR` [S24] passent eux aussi par le réseau GSM, via le téléphone relié au PC.
- **Sans réseau** : `gammu savesms WAPINDICATOR URL Titre` dépose le message dans un dossier SMS du 6310i par Bluetooth [S24]. Que le téléphone le traite comme un vrai SI est **Inconnu** (test B11).

**Après réception** : un SI ne contient que du texte et une URL [S4]. Pour afficher la page, le navigateur doit la **charger par une porteuse**. Le scénario 2 retombe donc sur le scénario 3.

## Scénario 3 — Hébergement local sur Ubuntu

### Ce qui est déjà en place dans le dépôt

D'après [S41] :

- **Serveur HTTP** : Apache + PHP, ou `php -S` pour les essais.
- **Types MIME** WAP servis par `.htaccess` :
  - `text/vnd.wap.wml` (.wml) ;
  - `image/vnd.wap.wbmp` (.wbmp) ;
  - `application/vnd.wap.wmlc` (.wmlc) ;
  - `text/vnd.wap.wmlscript` (.wmls) ;
  - `application/vnd.wap.wmlscriptc` (.wmlsc).
- **Passerelle WAP** Kannel 1.4.5 : WSP/WTP sur UDP 9200 et 9201 ; compilation WML → WMLC ; pas de WTLS.
- **Pages** en WML 1.1 strict, decks de 208 à 637 octets en WMLC (`lab/check.sh`).

Les deux téléphones sont des **WAP 1.x** (7110 : 1.1 ; 6310i : 1.2.1) [S2] [S4]. Ils parlent **WSP**, pas HTTP. **Une passerelle est donc indispensable** : Kannel.

### Contraintes des navigateurs

| Contrainte | 7110 | 6310i |
|---|---|---|
| Version de WML visée | 1.1 [S2] | 1.2.1 accepte le WML 1.1 (Probable) |
| Taille d'un deck | ≈ 1,3 à 1,4 Ko de WMLC [S2] [S41] | Inconnue ; rester sous la limite du 7110 si le même site sert aux deux |
| Images | WBMP ≤ 96 × 44 [S2] | WBMP et GIF ; zone graphique de 78 × 30, défilante [S4] |
| Cookies | Non [S2] | Oui [S5] |
| URL | Page d'accueil ≤ 100 caractères, signet ≤ 255 ; pas de cache au-delà de 128 octets [S2] | Inconnu |
| Sécurité | HTTP seulement, « Connection security » sur Off (pas de WTLS dans Kannel) [S41] | Idem |
| DNS | Inutile : c'est Kannel qui charge les URL [S41] | Idem |
| Type MIME supplémentaire | — | `image/gif` pour les GIF. Pour une MIDlet par WAP : `text/vnd.sun.j2me.app-descriptor` (.jad) et `application/java-archive` (.jar), valeurs usuelles de MIDP **non vérifiées ici** |

### Liaison réseau : par où passer ?

| Liaison envisagée | 7110 | 6310i | Statut |
|---|---|---|---|
| IrDA (IrLAN, IrNET, IrCOMM) | Pas de porteuse IrDA dans le navigateur [S2] | Idem [S4] [S5] | **Impossible** |
| Bluetooth (OBEX, DUN, PAN) | — | Pas de porteuse Bluetooth ; DUN dans le mauvais sens ; pas de PAN | **Impossible** |
| **SMS** (réseau GSM privé + `lab/wap_sms_bridge.py`) | Porteuse prévue [S2] ; pont écrit et testé jusqu'à Kannel [S41] | Pas de porteuse SMS dans le tableau Forum Nokia [S4] | 7110 : **À expérimenter** (labo) ; 6310i : **Probable** que non |
| **CSD** (« Data » / « GSM data ») vers un modem GSM, puis pppd | Prévu [S2] ; étape B du labo [S41] | Prévu [S4] [S5] | **À expérimenter** (labo) |
| **GPRS** (Osmocom : osmo-pcu, osmo-sgsn, osmo-ggsn) | Le 7110 n'a pas de GPRS [S3] | Porteuse principale [S4] [S5] | 6310i : **Probable**, mais demande d'étendre le labo (composants non installés, voir [`docs/osmocom.md`](../../docs/osmocom.md)) |

Toutes ces liaisons radio exigent le **réseau GSM privé en enceinte blindée**, avec ses contraintes réglementaires (voir [`docs/README.md`](../../docs/README.md)). Aucune liaison sans radio n'existe pour ces deux téléphones.

## Scénario 4 — Préparation sur Ubuntu, puis transfert et consultation

| Variante | Faisabilité | Commentaire |
|---|---|---|
| Préparer les fichiers WML, WMLC et WBMP et les copier dans le téléphone pour les lire hors ligne | **Impossible** (7110) ; **Impossible** d'après la documentation (6310i) | Voir le scénario 1 |
| Préparer le site, puis **déposer seulement un signet et les réglages** par IrDA ou Bluetooth, et consulter par le réseau GSM privé | **À expérimenter** | C'est la forme réaliste du scénario 4. Ubuntu héberge (scénario 3) et le lien local ne sert qu'à configurer |
| **Embarquer le contenu dans une MIDlet** (6310i) : textes et images convertis en application MIDP 1.0, installée par `gammu nokiaaddfile` en Bluetooth | **À expérimenter** ; demande un **développement** | Seul moyen d'afficher le contenu **sans réseau**. Ce n'est plus du WAP : pas de navigateur, pas de liens HTTP. Limite de 30 Ko [S5]. MIDP 1.0 n'affiche que des images PNG (point non vérifié ici) : il faudrait convertir les WBMP |
| Idem sur le 7110 | **Impossible** | Pas de Java [S2] |

### Organisation recommandée des fichiers

Pour la voie réseau, garder la structure actuelle du dépôt : `index.php`, `test.php` et les autres pages à la racine, les images dans `images/`.

- Écrire en WML 1.1 ; Kannel compile en WMLC.
- WBMP pour les deux téléphones. GIF possible pour le seul 6310i : servir le format selon le User-Agent, ou s'en tenir au WBMP.
- Un deck sous 1,3 Ko de WMLC ; vérification avec `lab/check.sh`.

## Récapitulatif

| Scénario | 7110 (IrDA) | 6310i (Bluetooth) |
|---|---|---|
| 1. Transfert direct de fichiers | Impossible | Inconnu pour le transfert ; consultation impossible |
| 2. Envoi d'une page (push) | Impossible ; signet et réglages seulement | SI : Confirmé par le réseau ; par Bluetooth (`savesms`) : Inconnu |
| 3. Hébergement local | Possible **seulement** par le GSM privé (SMS ou CSD) : À expérimenter | Possible **seulement** par le GSM privé (CSD) ou un GPRS privé : À expérimenter |
| 4. Hybride | Configuration par IrDA plus consultation par GSM : À expérimenter | Configuration par Bluetooth plus consultation par GSM/GPRS : À expérimenter ; MIDlet hors ligne : À expérimenter (développement) |
