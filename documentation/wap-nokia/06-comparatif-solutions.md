# 06 — Comparatif des solutions

Statuts : **Confirmé** · **Probable** · **À expérimenter** · **Impossible** · **Inconnu**. Sources `[S#]` : [08-sources-documentation.md](08-sources-documentation.md).

Chaque cellule donne la réponse, puis son statut. « Site » désigne le site WAP du dépôt.

## Les trois architectures

| Critère | Flipper Zero + IrDA (7110) | USB2IR3 + IrDA (7110) | Bluetooth (6310i) |
|---|---|---|---|
| **Matériel nécessaire** | Flipper Zero ; module IrDA (TFDU4101 nu, ou carte MCP2120 + TFDU4101 de type IrDA 2 click) ; fils ; machine ou VM Ubuntu 18.04 — **Confirmé** pour les composants [S26] [S30] [S31] | Adaptateur USB2IR3 (STIr4200, épuisé) ; machine ou VM Ubuntu 18.04 — **Confirmé** [S10] [S15] | Contrôleur Bluetooth du PC (Intel AX201 présent) — **Confirmé** [S39] |
| **Compatibilité Ubuntu** | 26.04 : pont série **Confirmé** (CDC ACM), mais pile IrDA **Impossible** [S14] [S39]. 18.04 (GA 4.15) : `irtty-sir` — **Probable** [S15] | 26.04 : **Impossible** [S39]. 18.04 (GA 4.15) : `stir4200` (`SIGMATEL_FIR=m`) — **Probable** [S15] | 22.04, 24.04 et 26.04 : BlueZ 5.64, 5.72 et 5.85 — **Confirmé** [S38] [S39] |
| **Pilotes nécessaires** | `cdc_acm` (hôte) ; dans 18.04 : `irda`, `irtty-sir`, en option `mcp2120-sir`, plus `ircomm-tty` — **Probable** [S15] [S18] | Dans 18.04 : `irda`, `stir4200`, plus `ircomm-tty` — **Probable** [S15] | Pilote `btusb` et pile BlueZ, déjà actifs (`hci0`) — **Confirmé** [S39] |
| **Complexité de configuration** | **Élevée** : câblage, appli Flipper (et développement pour un TFDU4101 seul), VM avec redirection USB, `irattach`, gnokii | **Moyenne** : VM ou machine 18.04 avec redirection USB, `irattach irda0 -s`, gnokii | **Faible** : `bluetoothctl` et `obexctl`, sans installation ; gnokii ou gammu en plus pour aller plus loin |
| **Transfert de fichiers** | Cartes de visite et notes d'agenda seulement [S1] ; protocole IR inconnu — **À expérimenter** | Idem — **À expérimenter** | vCard et vCal par OPP — **Confirmé** côté téléphone [S5] [S6] ; chaîne Ubuntu → 6310i **À expérimenter** |
| **Transfert WML** | **Impossible** (pas de mémoire de fichiers) [S1] [S3] | **Impossible** [S1] [S3] | **Inconnu** (refus probable) ; consultation **Impossible** [S4] [S5] |
| **Transfert d'images** | **Impossible** | **Impossible** | **Inconnu** |
| **Transfert de plusieurs fichiers** | **Impossible** | **Impossible** | Plusieurs OPP successifs pour vCard/vCal **Probable** ; arborescence **Impossible** en OPP ; FTP **Inconnu** |
| **Connexion réseau** | **Impossible** : pas de porteuse WAP IrDA, pas d'IrLAN ni d'IrNET connus [S2] | **Impossible** [S2] | **Impossible** : DUN dans le mauvais sens, pas de PAN [S5] [S7] |
| **Consultation locale du site** | **Impossible** | **Impossible** | **Impossible** dans le navigateur ; MIDlet hors ligne **À expérimenter** (développement) [S5] [S9] |
| **Ce que la liaison apporte vraiment** | Signets et réglages WAP par gnokii (PhoNet) — **À expérimenter** [S20] | Idem — **À expérimenter** [S20] | Signets et réglages (gnokii, gammu), MIDlet (gammu), dépôt de SI (gammu) — **À expérimenter** [S20] [S24] |
| **Limitations** | Pile IrDA absente des noyaux ≥ 4.17 ; 115,2 kbit/s max. [S28] ; firmware sans IrDA [S26] ; half-duplex et alignement ; gnokii lent [S22] | Pile absente des noyaux ≥ 4.17 ; Ubuntu 18.04 hors support standard ; matériel épuisé ; gnokii lent | Bluetooth 1.1 ; une connexion à la fois [S5] ; Java ≤ 30 Ko [S5] ; profils réels à vérifier par SDP |
| **Faisabilité globale** | Liaison IrDA **À expérimenter** (sans avantage sur l'USB2IR3) ; site WAP **Impossible** par cette voie | Liaison IrDA **Probable** dans 18.04 ; site WAP **Impossible** par cette voie | Liaison Bluetooth **Probable** (outils natifs) ; site WAP **Impossible** par cette voie ; configuration et MIDlet **À expérimenter** |

## Comparatif des téléphones (partie D)

| Caractéristique | Nokia 7110 | Nokia 6310i |
|---|---|---|
| Navigateur, version WAP | WAP 1.1 — Confirmé [S2] | WAP 1.2.1 — Confirmé [S4] [S7] |
| WML | 1.1 — Confirmé [S2] | WML — Confirmé [S5] ; version 1.2 Probable ; WML 1.1 accepté (Probable) |
| WMLScript | 1.1 — Confirmé [S2] | Probable (non cité explicitement) [S4] |
| Images | WBMP seulement, ≤ 96 × 44 — Confirmé [S2] | WBMP, GIF 87a, GIF 89a — Confirmé [S4] |
| Types MIME | WML, WMLC, WMLS, WMLSC, WBMP — Confirmé [S2] | Les mêmes, plus `image/gif` — Confirmé [S4] ; JAD/JAR pour Java (valeurs usuelles, non vérifiées) |
| Taille max. d'un deck | ≈ 1,3 Ko binaire — Confirmé [S2] | Inconnu |
| Cache, signets | 32,5 Ko ; 15 signets — Confirmé [S2] | 20 entrées ; 25 signets — Confirmé [S5] |
| Push WAP | Non — Confirmé [S2] | SI et Service inbox — Confirmé [S4] [S5] |
| Cookies | Non — Confirmé [S2] | Oui — Confirmé [S5] |
| Porteuses WAP | CSD, SMS — Confirmé [S2] | CSD (« GSM data »), GPRS — Confirmé [S4] [S5] ; HSCSD — Probable [S7] |
| Java | Non — Confirmé [S2] | MIDP 1.0, CLDC 1.0 ; ≤ 30 Ko par application — Confirmé [S5] [S8] |
| Stockage de fichiers | Aucun — Confirmé [S3] | Aucun documenté ; non extensible — Confirmé [S5] [S7] |
| Réception d'objets | IR : cartes de visite, notes d'agenda — Confirmé [S1] ; SMS : réglages et signets OTA — Confirmé [S2] | IR et Bluetooth : vCard, vCal — Confirmé [S5] [S6] ; SMS : réglages, signets, SI — Confirmé [S4] [S5] |
| IrDA | Oui : cartes, notes ; PhoNet (gnokii) ; modem IrCOMM probable — [S1] [S19] [S20] | Oui : vCard, vCal (Menu 10) — Confirmé [S6] |
| Bluetooth | Non | 1.1 : HSP, HFP, DUN, OPP (FTP et Fax probables) — [S7] [S8] |
| Gestion par logiciel libre | gnokii `nk7110` (IrDA, câble) — Confirmé [S20] | gnokii `nk6510` (Bluetooth canal 14) ; gammu (`bluephonet`, `bluerfphonet`) — Confirmé [S20] [S24] |

## Recommandation

### Nokia 7110

1. **Consultation du site** : il n'y a pas d'autre voie que le **labo GSM privé** existant, d'abord sur la porteuse SMS, puis sur le CSD (voir [`docs/README.md`](../../docs/README.md)).
2. **Configuration du navigateur** : par SMS OTA (Kannel `ota-setting`) une fois le réseau en place, ou à la main.
3. **IrDA** : utile seulement pour écrire signets et réglages avec gnokii, sous **Ubuntu 18.04 + USB2IR3**. C'est un confort, pas une nécessité. Le **Flipper** n'est à envisager que si l'USB2IR3 ne fonctionne pas, ou pour le plaisir du montage.

### Nokia 6310i

1. **Commencer par le Bluetooth sous Ubuntu 26.04** : aucun matériel ni aucune installation de plus pour les tests B1 à B5.
2. **Consultation du site** : le 6310i a besoin du **CSD** (déjà prévu dans le labo) ou d'un **GPRS privé** (extension Osmocom à étudier). Le pont SMS du labo ne lui sert probablement pas : pas de porteuse SMS documentée [S4].
3. **Push** : un SI envoyé par la PPG de Kannel sur SMS dans le réseau privé est la seule façon documentée de « lui envoyer une page » ; le navigateur charge ensuite la page par sa porteuse.
4. **Hors réseau** : la seule piste est une **MIDlet** (≤ 30 Ko) installée par gammu. C'est un développement à part, qui ne passe pas par le navigateur WAP.

### Ordre de travail conseillé

1. Bluetooth 6310i : tests B1 à B5 (sans installation).
2. Bluetooth 6310i : gnokii ou gammu (tests B6 à B11), après installation des paquets.
3. USB2IR3 : VM Ubuntu 18.04 (tests U0 à U7).
4. Flipper : seulement si l'IrDA reste nécessaire et que l'USB2IR3 échoue (tests F0 à F4).
5. En parallèle : le labo GSM (feuille de route de [`docs/tests-et-depannage.md`](../../docs/tests-et-depannage.md)).
