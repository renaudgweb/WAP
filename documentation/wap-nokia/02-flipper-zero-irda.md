# 02 — Flipper Zero comme interface IrDA

Statuts : **Confirmé** · **Probable** · **À expérimenter** · **Impossible** · **Inconnu**. Sources `[S#]` : [08-sources-documentation.md](08-sources-documentation.md).

## En bref

- L'**infrarouge intégré** du Flipper est de l'IR « grand public » (CIR) : un récepteur démodulateur à 38 kHz. Il ne peut pas parler IrDA **Probable** [S27] [S33]. Le raisonnement figure plus bas ; aucun schéma officiel n'a été lu.
- Le microcontrôleur, un **STM32WB55**, possède un **codeur/décodeur IrDA SIR** sur son USART, jusqu'à 115,2 kbit/s **Confirmé** [S28] [S29]. Cet USART sort sur les broches **13 (TX) et 14 (RX)** du connecteur GPIO **Confirmé** [S26].
- Avec un **transceiver IrDA externe**, le Flipper peut donc fournir la **couche physique** SIR. Le firmware officiel n'a cependant **aucune fonction IrDA** **Confirmé** [S26] [S27]. Il faut soit une petite appli modifiée, soit un module qui embarque son propre codeur (MCP2120).
- La vraie difficulté est **ailleurs**. Toute la pile au-dessus de la couche physique (IrLAP, IrLMP, IAS, Tiny TP, OBEX ou PhoNet) doit tourner quelque part. Or Ubuntu 26.04 ne l'a plus [S14] [S39].
- **Voie réaliste** : utiliser le Flipper comme simple « dongle SIR série » sous un **Linux ancien** (Ubuntu 18.04, voir [03](03-usb2ir3-irda.md)) avec `irtty-sir`. **À expérimenter**. L'USB2IR3 fait la même chose avec moins de pièces.
- Le Flipper n'apporte rien pour le 6310i : sa radio est en **Bluetooth Low Energy**, pas en Bluetooth classique **Probable**.

## IR grand public et IrDA

| | IR grand public (télécommandes, IR du Flipper) | IrDA SIR (7110, 6310i) |
|---|---|---|
| Modulation | Salves d'une **porteuse** de 33-40 kHz ou 50-60 kHz (NEC : 38 kHz) [S33] | **Pas de porteuse** : une impulsion par bit « 0 », de 3/16 du temps bit [S28] [S32] |
| Durée d'impulsion | Plusieurs périodes de porteuse (≈ 26 µs par période à 38 kHz) | 1,63 µs à 115,2 kbit/s ; 19,5 µs à 9 600 bit/s (3/16 du bit) |
| Longueur d'onde | 870 nm ou 930-950 nm (préférée) [S33] | 850-900 nm [S32] |
| Débit | Quelques centaines de bit/s, trames courtes | 2,4 à 115,2 kbit/s en SIR [S32] |
| Protocole | Codes de touches, **non standardisés** [S33] | Pile normalisée : IrLAP, IrLMP, IAS, Tiny TP, puis OBEX, IrCOMM… [S32] |
| Sens | Unidirectionnel | **Half-duplex** bidirectionnel [S28] [S32] |
| Portée | Plusieurs mètres | 5 à 60 cm en pratique, 1 m par norme [S30] [S32] |

**Conséquence** : un récepteur TSOP à 38 kHz ne laisse passer que des salves modulées à 38 kHz. Une impulsion IrDA isolée de 1,6 à 20 µs ne contient aucune porteuse, et le TSOP ne la restitue pas. L'émetteur IR du Flipper, lui, est piloté par des timers pour produire des salves modulées. Les modules IR « télécommande » vendus pour le Flipper (TSOP, LED 940 nm) sont donc **inutilisables** pour l'IrDA. Il faut un **vrai transceiver IrDA** **Probable** [S27] [S33]. Ce point est un raisonnement physique appuyé par un témoignage du forum, sans schéma officiel.

## Ce qu'offre le matériel du Flipper

### Microcontrôleur

- **STM32WB55** : un USART (ISO 7816, **IrDA**, Modbus, Smartcard) et un LPUART **Confirmé** [S29].
- **Mode IrDA de l'USART** :
  - « The USART only supports bit rates up to 115.2 Kbits/s for the SIR ENDEC. In normal mode, the transmitted pulse width is specified as 3/16 of a bit period » **Confirmé** [S28] ;
  - la FIFO n'est pas disponible en mode IrDA **Confirmé** [S28].
- **LPUART en IrDA** : **Inconnu**. Ce n'est pas utile ici, car seul l'USART est concerné.

### Connecteur GPIO

| Broche | Signal | Usage IrDA |
|---|---|---|
| 13 | PB6 = USART1_TX (AF7) | Vers l'entrée TXD du transceiver [S26] |
| 14 | PB7 = USART1_RX (AF7) | Depuis la sortie RXD du transceiver [S26] |
| 15 / 16 | PC1 / PC0 = LPUART1 TX / RX | Non utilisées (pas d'IrDA confirmé) [S26] |
| 2, 3 / 6, 7 | Recopie de RTS/DTR de l'USB (option du pont) | Mode commande d'un MCP2120, si besoin [S26] |
| 9 | 3,3 V, 1,2 A max. | Alimentation du transceiver [S25] |
| 8, 11, 18 | Masse (brochage usuel du Flipper, à vérifier sur la sérigraphie) | Masse |

Contraintes électriques **Confirmé** [S25] :

- logique en 3,3 V ;
- tolérance au 5 V **seulement** sur une broche configurée en entrée ;
- 20 mA au plus par broche ;
- résistances série de 51 Ω.

### Modules IrDA envisageables

| Module | Contenu | Côté Flipper | Statut |
|---|---|---|---|
| Transceiver nu **Vishay TFDU4101** (ou carte qui le porte) | SIR 115,2 kbit/s ; alimentation de 2,4 à 5,5 V ; ≥ 1 m ; sortie RXD à durée fixe « compatible standard Endecs » [S30] | L'USART doit être en **mode IrDA** (codeur 3/16 dans le STM32) ; appli modifiée | Composant **Confirmé** (fiche Rev. 2.5 de 2024) ; montage **À expérimenter** |
| **IrDA 2 click** (MikroElektronika) | **MCP2120** (codeur/décodeur) + TFDU4101 [S31] | L'USART reste en **UART normal** ; le pont USB-UART officiel suffit | **Probable** (fiche lue par extraits) ; disponibilité à vérifier |
| **IrDA 3 click** (MikroElektronika) | Codeur/décodeur (MCP2122 ?) + TFDU4101, 3,3 ou 5 V [S31] | UART normal ; le MCP2122 demande une horloge à 16 fois le débit (point non vérifié) | **Inconnu** (composant exact non confirmé) |
| Module IR « télécommande » (TSOP, LED 940 nm) | Récepteur à 38 kHz | — | **Impossible** pour l'IrDA |

Câblage d'un TFDU4101, d'après le brochage de la fiche [S30] :

- VCC1 sur 3,3 V ;
- anode de la LED sur VCC2, avec la résistance de limitation prévue par la fiche ;
- TXD sur la broche 13 ;
- RXD sur la broche 14 ;
- SD (arrêt) à la masse ;
- GND à la masse.

La polarité de RXD (sortie active à l'état bas) et sa compatibilité avec le décodeur du STM32 sont **À expérimenter** (test F2 de [07](07-protocoles-experimentaux.md)).

## Ce que permet le firmware officiel

### Appli GPIO → USB-UART Bridge

Description d'après [S26], **Confirmé** :

- **Broches** : « 13,14 » (USART) ou « 15,16 » (LPUART).
- **Débit** :
  - valeurs fixes de 1 200 à 921 600 bit/s ;
  - ou **« Host »** : le débit suit le `SET_LINE_CODING` envoyé par le PC (`furi_hal_serial_set_br`). Quand Linux change la vitesse du port (9 600, puis 115 200 bit/s pendant la négociation IrDA), le Flipper suit.
- **Canal USB** :
  - « 0 » : le port série unique remplace la CLI ;
  - « 1 » : double CDC, la CLI reste sur l'autre port.
- **Signaux de contrôle** :
  - RTS et DTR de l'USB recopiés sur les broches 2,3, 6,7 ou 16,15 ;
  - DE/RE sur la broche 4 (pour un RS-485) ;
  - **pas** de contrôle de flux matériel.
- **Aucun réglage IrDA** : l'USART est initialisé en UART asynchrone classique.

### Limites pour l'IrDA

1. Le mode IrDA de l'USART n'est jamais activé, et aucune fonction `furi_hal_*` ne l'expose **Confirmé** [S26].
2. Le SDK publie bien les en-têtes `stm32wbxx_ll_usart.h` [S26]. Les fonctions LL du STM32 qui activent l'IrDA sont des fonctions `static inline` sur les registres. Une appli externe (FAP) devrait donc pouvoir activer le mode IrDA (bit IREN) après l'initialisation par `furi_hal_serial` **Probable**.

   Deux risques sont à vérifier :
   - l'initialisation Flipper active-t-elle la FIFO, incompatible avec l'IrDA [S28] ?
   - le changement de débit (« Host ») conserve-t-il le mode IrDA ?

## Où faire tourner la pile IrDA ?

Le Flipper ne fournit au mieux que la couche **IrPHY**. Il reste trois architectures :

| | Architecture | Ce qu'il faut | Statut |
|---|---|---|---|
| **A** | **Flipper = dongle SIR** ; pile IrDA du noyau Linux **ancien** (Ubuntu 18.04, `irtty-sir` sur `/dev/ttyACM*`) | VM ou machine en 18.04 (voir [03](03-usb2ir3-irda.md)) ; variante A1 (MCP2120, firmware officiel) ou A2 (TFDU4101 seul, appli IrDA) | **À expérimenter** ; aucun code à écrire en A1 |
| **B** | Pile IrDA **sur le Flipper** (IrLAP, IrLMP, IAS, Tiny TP, puis OBEX ou PhoNet), pilotée depuis Ubuntu 26.04 par la CLI ou un port CDC | Développement embarqué important, en C, avec les temporisations d'IrLAP | **Inconnu** : aucun projet existant trouvé [S27] |
| **C** | Pile IrDA **en espace utilisateur** sur Ubuntu 26.04 ; le Flipper ne fait que le PHY (comme A2) | Écrire IrLAP, IrLMP, IAS, Tiny TP et OBEX/PhoNet (par exemple en Python) au-dessus du tramage SIR asynchrone (BOF/EOF, échappement, FCS) | **Inconnu** : aucun projet maintenu trouvé (voir [08](08-sources-documentation.md#points-non-vérifiés)) |

Couches nécessaires selon ce qu'on veut faire avec le 7110 (détail dans [01](01-nokia-7110-irda.md#couches-irda-nécessaires-selon-lusage)) :

- **voir le téléphone** : IrPHY et IrLAP ;
- **gnokii** : jusqu'à IrLMP et IAS ;
- **carte de visite** : jusqu'à Tiny TP et IrOBEX ;
- **modem** : jusqu'à IrCOMM.

**IrDA n'apporte jamais de porteuse WAP au 7110** [S2]. Même réussie, l'architecture A, B ou C ne sert qu'à configurer le téléphone ou à échanger des cartes, pas à afficher le site.

## Communication entre Ubuntu et le Flipper

- **Port série** : le Flipper apparaît comme un port **CDC ACM**, `/dev/ttyACM0` (CLI), et `/dev/ttyACM1` en double CDC [S26]. Relever son identifiant avec `lsusb`.
- **Exclusivité** : un seul programme à la fois par port. Fermer qFlipper et tout terminal série avant d'utiliser le pont **Probable**.
- **Droits** : sous Ubuntu, les `/dev/ttyACM*` appartiennent en général au groupe `dialout` **Probable**. Vérifier avec `ls -l /dev/ttyACM*`.
- **Vers une VM 18.04** : rediriger le périphérique USB du Flipper vers la VM (voir la procédure de [03](03-usb2ir3-irda.md#procédure-dans-ubuntu-1804)). Le port y apparaît alors comme un `/dev/ttyACM*`.

## Procédure de l'architecture A (à expérimenter)

Matériel :

- un Flipper Zero ;
- un module IrDA (variante A1 : IrDA 2 click ou carte équivalente à MCP2120 ; variante A2 : carte TFDU4101) ;
- des fils Dupont ;
- le Nokia 7110 (ou le 6310i, qui a aussi l'IrDA [S6]).

Logiciel : Ubuntu 18.04, noyau 4.15, en VM ou sur une autre machine (voir [03](03-usb2ir3-irda.md)), avec `irda-utils`.

1. **Câblage** (Flipper hors tension) :
   - 3,3 V sur la broche 9 ;
   - masse ;
   - TX du Flipper (broche 13) vers l'entrée du module ;
   - RX du Flipper (broche 14) vers la sortie du module.

   Pour le MCP2120 en variante A1 : régler le débit par ses broches de sélection sur **9 600 bit/s fixe** (« hardware mode », d'après sa fiche, non lue ici : **Inconnu** pour le brochage de la carte click). On évite ainsi le mode commande.
2. **Sur le Flipper** : GPIO → USB-UART Bridge → Config :
   - UART Pins : **13,14** ;
   - Baudrate : **Host** ;
   - USB Channel : **1** (pour garder la CLI) ;
   - lancer le pont [S26].

   En variante A2, lancer à la place l'appli modifiée qui active le mode IrDA (développement, voir plus bas).
3. **Sur l'hôte** : `lsusb`, puis `ls -l /dev/ttyACM*`. Rediriger le Flipper vers la VM si besoin.
4. **Dans Ubuntu 18.04** (root) :

   ```sh
   echo 9600 > /proc/sys/net/irda/max_baud_rate   # variante A1 à 9 600 fixe
   irattach /dev/ttyACM1 -s                        # irtty-sir sur le port du pont, découverte active
   irdadump                                        # trafic IrDA : XID de découverte
   ```

   Sources :
   - `irattach <tty> -s` : [S18], qui décrit `irtty`, « SIR only » ;
   - `irdadump` : [S13] ;
   - réglage `/proc/sys/net/irda/max_baud_rate` : [S19], qui le montre avec 115 200.

   Le numéro du port (`ttyACM0` ou `ttyACM1`) dépend du canal USB choisi.
5. **Sur le téléphone** : activer l'infrarouge (7110 : Menu 9 ; 6310i : Menu 10) [S1] [S6] et le placer à moins de 50 cm du module.
6. **Attendu** : `irdadump` affiche des trames de découverte (XID) avec le nom du téléphone, sur le modèle « … Nokia 6100 hint=… [ PnP Telephony ] » [S13].

   Sans réponse, vérifier dans l'ordre :
   - l'alignement et la distance ;
   - l'alimentation du module ;
   - le débit du pont ;
   - la polarité RX (test F2).
7. Ensuite, comme avec l'USB2IR3 : gnokii en `connection = irda`, ou OBEX (voir [03](03-usb2ir3-irda.md)).

## Développements identifiés

| Développement | Taille | Utilité |
|---|---|---|
| **Appli Flipper « pont USB-IrDA »** : copie de l'appli USB-UART Bridge, plus l'activation du mode IrDA de l'USART (sans FIFO, débit « Host ») | Petite | Variante A2 sans MCP2120 |
| **Pile IrDA embarquée sur le Flipper** (IrLAP, IrLMP, IAS, Tiny TP, OBEX/PhoNet) | Importante | Architecture B, utilisable depuis Ubuntu 26.04 |
| **Pile IrDA en espace utilisateur sur Ubuntu 26.04** | Importante | Architecture C ; servirait aussi à l'USB2IR3 si l'on écrivait un pilote libusb du STIr4200 (encore plus gros) |

## Alternatives sans Flipper

- **USB2IR3 sous Ubuntu 18.04** : même pile, pilote `stir4200` prêt à l'emploi [S15]. C'est l'alternative recommandée (voir [03](03-usb2ir3-irda.md)).
- **Adaptateur USB-série 3,3 V et module MCP2120** : même principe que A1, sans Flipper. `irattach` connaît un pilote de dongle `mcp2120` (`-d mcp2120`) [S18], compilé dans le noyau 18.04 (`MCP2120_DONGLE=m`) [S15].
- **Vieux portable avec un port IrDA intégré**, sous une distribution à noyau ≤ 4.16.

## Problèmes potentiels

| Symptôme | Piste |
|---|---|
| Aucune trame dans `irdadump` | Distance (< 50 cm), alignement (le cône d'émission IrDA est étroit), lumière ambiante, alimentation du module, IR du téléphone non activé ou délai de 2 min dépassé [S1] |
| Trames illisibles | Débit du pont différent de celui du module (MCP2120 figé) ; mettre `max_baud_rate` à 9 600 |
| Écho de sa propre émission | En half-duplex, le récepteur voit l'émetteur [S32] ; vérifier que le module ou le mode IrDA du STM32 ignore la réception pendant l'émission (**À expérimenter**) |
| Port occupé | Fermer qFlipper et les terminaux série ; utiliser le canal USB 1 |
| Liaison très lente | Normal à 9 600 bit/s, et gnokii est lent en IrDA [S22] |
