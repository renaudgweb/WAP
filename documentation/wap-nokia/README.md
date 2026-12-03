# Transmettre un site WAP au Nokia 7110 (IrDA) et au Nokia 6310i (Bluetooth)

Étude technique du **03/12/2026**. Elle repose sur une recherche documentaire et sur des vérifications **en lecture seule** de la machine (Ubuntu 26.04.1, noyau 7.0). **Aucun test matériel n'a été fait** : aucun téléphone, adaptateur IrDA ou Flipper n'était branché. Rien n'a été installé.

Elle complète le labo GSM privé décrit dans [`docs/`](../../docs/README.md), qui reste la voie de consultation du site.

## Statuts utilisés

| Statut | Sens |
|---|---|
| **Confirmé** | Fonction documentée par une source fiable, ou constatée sur la machine |
| **Probable** | Techniquement plausible et étayé, mais pas vérifié |
| **À expérimenter** | Seul un test matériel peut trancher |
| **Impossible** | Incompatibilité technique identifiée |
| **Inconnu** | Information introuvable ou insuffisante |

Les références `[S#]` renvoient à [08-sources-documentation.md](08-sources-documentation.md).

## Conclusion principale

**Ni l'infrarouge du 7110 ni le Bluetooth du 6310i ne sont des porteuses WAP.**

- Le navigateur du 7110 ne connaît que le **CSD** et le **SMS** [S2]. Celui du 6310i ne connaît que le **CSD** et le **GPRS** [S4] [S5].
- Aucun des deux ne peut stocker ni ouvrir des fichiers WML [S3] [S5].
- L'IrDA et le Bluetooth servent à trois choses :
  1. échanger des **cartes de visite et des notes d'agenda** [S1] [S5] [S6] ;
  2. faire du téléphone le **modem du PC**, c'est-à-dire le sens inverse ;
  3. **piloter le téléphone** avec gnokii ou gammu : signets, réglages WAP, applications Java [S20] [S24].

Pour **afficher le site dans le navigateur**, il faut un **réseau GSM privé** :

- 7110 : SMS puis CSD, comme le labo existant ;
- 6310i : CSD, ou GPRS (extension du labo).

Le lien local (IrDA ou Bluetooth) ne sert qu'à **préparer** le téléphone.

## Réponses aux questions de la mission

**1. Possibilités réelles des deux téléphones**

| | Nokia 7110 | Nokia 6310i |
|---|---|---|
| Navigateur | WAP 1.1, WML 1.1, WMLScript 1.1, WBMP, sans push ni cookies ; ≈ 1,3 Ko par deck [S2] | WAP 1.2.1, WBMP et GIF, push SI (Service inbox), cookies [S4] [S5] |
| Porteuses WAP | CSD, SMS [S2] | CSD, GPRS [S4] [S5] |
| Lien local | IrDA : cartes et notes ; PhoNet (gnokii) [S1] [S20] | Bluetooth 1.1 (HSP, HFP, DUN, OPP ; FTP et Fax probables) ; IrDA (vCard, vCal) [S6] [S7] [S8] |
| Fichiers WAP en local | **Impossible** | **Impossible** dans le navigateur |
| Java | Non | MIDP 1.0, ≤ 30 Ko par application [S5] |

Détails : [01](01-nokia-7110-irda.md), [04](04-nokia-6310i-bluetooth.md), [06](06-comparatif-solutions.md#comparatif-des-téléphones-partie-d).

**2. Meilleure méthode pour chaque téléphone**

- **7110** : héberger le site sur Ubuntu (Apache + Kannel) et le consulter par le **labo GSM**, en SMS puis en CSD. On peut écrire les signets et les réglages par IrDA avec gnokii (**À expérimenter**). Les réglages OTA par SMS et la saisie manuelle restent les plus simples.
- **6310i** :
  - en **Bluetooth natif sous Ubuntu 26.04**, sans installation : appairage, puis envoi OPP de vCard et de vCal ;
  - avec gnokii ou gammu : signets, réglages et MIDlet (**À expérimenter**) ;
  - **consultation** par le CSD du labo ou par un GPRS privé à construire.

Voir [06](06-comparatif-solutions.md#recommandation).

**3. Le Flipper Zero peut-il servir d'interface IrDA ?**

**Pas tel quel.**

- Son IR intégré est un récepteur de télécommande à 38 kHz, incompatible avec l'IrDA **Probable** [S27] [S33].
- Avec un **transceiver IrDA externe** sur les broches 13 et 14, l'USART du STM32WB55 sait coder et décoder le SIR jusqu'à 115,2 kbit/s **Confirmé** [S26] [S28] [S29].
- Il faut cependant soit une petite appli modifiée, soit un module à codeur MCP2120. Surtout, il faut une **pile IrDA**, que Linux n'a plus depuis 4.17 [S14].
- Utilisable comme « dongle SIR » sous Ubuntu 18.04 : **À expérimenter**, sans avantage sur l'USB2IR3. Voir [02](02-flipper-zero-irda.md).

**4. L'USB2IR3 est-il exploitable sous Ubuntu ?**

**Non sous Ubuntu 26.04** : sa puce SigmaTel **STIr4200** [S10] dépendait du pilote `stir4200`, supprimé avec la pile IrDA en 4.17 [S14] [S39].

**Oui, probablement, sous Ubuntu 18.04** (noyau GA 4.15) : la config confirme `CONFIG_IRDA=m` et `SIGMATEL_FIR=m` [S15], et `irda-utils` est publié [S16]. On peut l'utiliser en VM avec redirection USB ou sur une autre machine (**À expérimenter**). Voir [03](03-usb2ir3-irda.md).

**5. Transférer des fichiers vers le 6310i en Bluetooth**

- **vCard et vCal** : oui, avec `bluetoothctl` puis `obexctl` (`connect <adr> opp`, `send <fichier>`) **Confirmé** côté téléphone [S5] [S35]. La chaîne complète est **À expérimenter**.
- **Autres types** (WML, images) : **Inconnu**, refus probable.
- **Arborescence** : impossible en OPP.

Voir [04](04-nokia-6310i-bluetooth.md#procédure-ubuntu-2604-aucune-installation-requise-pour-les-étapes-1-à-5).

**6. Transfert de fichiers, push WAP et hébergement local**

| | Ce qui circule | Besoin de réseau GSM | Affiche le site ? |
|---|---|---|---|
| Transfert de fichiers (OBEX) | Un objet (vCard…) | Non | Non |
| Push WAP (SI) | Une notification avec une URL | Oui, pour l'envoi et pour le chargement de la page | Indirectement (6310i seulement) |
| Hébergement local + passerelle | Les decks, chargés à la demande | Oui (porteuse CSD, SMS ou GPRS) | **Oui** |

Voir [05](05-transfert-site-wap.md).

**7. Reproduire les manipulations**

- procédures : [02](02-flipper-zero-irda.md), [03](03-usb2ir3-irda.md), [04](04-nokia-6310i-bluetooth.md) ;
- plan de tests gradué : [07](07-protocoles-experimentaux.md).

**8. Développements logiciels identifiés**

| Développement | Taille | Utilité | Priorité |
|---|---|---|---|
| Aucun pour la piste Bluetooth de base | — | Les outils sont déjà installés | — |
| Appli Flipper « pont USB-IrDA » (mode IrDA de l'USART) | Petite | Flipper avec un TFDU4101 seul | Basse |
| Pile IrDA en espace utilisateur (Ubuntu 26.04) ou embarquée sur le Flipper | Importante | IrDA sans environnement 18.04 | Basse |
| MIDlet MIDP 1.0 reprenant le contenu du site (≤ 30 Ko, images converties) | Moyenne | Contenu lisible hors réseau sur le 6310i | Selon l'envie |
| Extension GPRS du labo Osmocom (osmo-pcu, osmo-sgsn, osmo-ggsn) | Configuration | Navigation du 6310i en GPRS | Moyenne |
| Envoi de push SI par la PPG de Kannel sur SMS dans le labo | Configuration | « Envoyer une page » au 6310i | Moyenne |

## Fichiers

| Fichier | Contenu |
|---|---|
| [01-nokia-7110-irda.md](01-nokia-7110-irda.md) | Capacités WAP et IrDA du 7110, couches IrDA par usage, limites |
| [02-flipper-zero-irda.md](02-flipper-zero-irda.md) | IR grand public et IrDA, STM32WB55, broches, modules, architectures, procédure |
| [03-usb2ir3-irda.md](03-usb2ir3-irda.md) | STIr4200, historique Linux, état des outils, environnement Ubuntu 18.04, procédure |
| [04-nokia-6310i-bluetooth.md](04-nokia-6310i-bluetooth.md) | Capacités du 6310i, profils, outils BlueZ, procédure complète |
| [05-transfert-site-wap.md](05-transfert-site-wap.md) | Les quatre scénarios : fichiers, push, hébergement local, hybride |
| [06-comparatif-solutions.md](06-comparatif-solutions.md) | Tableau des trois architectures, comparatif des téléphones, recommandation |
| [07-protocoles-experimentaux.md](07-protocoles-experimentaux.md) | Tests B (Bluetooth), U (USB2IR3) et F (Flipper), avec fiche de relevé |
| [08-sources-documentation.md](08-sources-documentation.md) | Bibliographie, points non vérifiés, sources inaccessibles |

## Environnement constaté (03/12/2026, lecture seule) [S39]

- Ubuntu 26.04.1 LTS, noyau 7.0.0-44 : **pas de pile IrDA** ; module `ir-usb` présent mais sans rapport avec le STIr4200.
- Bluetooth Intel AX201 (`hci0`, service actif) ; BlueZ 5.85 et obexd installés.
- Disponibles mais non installés : `obexftp`, `ussp-push`, `gnokii-cli`, `gammu`, `blueman`.
- `irda-utils` est **absent** des dépôts.
