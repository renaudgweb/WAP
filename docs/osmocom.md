# Réseau GSM de labo avec Osmocom

Repères : [V] vérifié · [H] hypothèse · [E] à expérimenter. Versions vérifiées au 29/11/2026, voir [README](README.md).

## Composants

| Composant | Rôle | Pour ce projet |
|---|---|---|
| **OsmoTRX** (`osmo-trx-uhd`, `osmo-trx-lms`) | Couche physique sur SDR : échantillons IQ ↔ bursts GSM | Oui (radio) |
| **OsmoBTS** (`osmo-bts-trx`) | BTS : couches 1 et 2, codage canal. Pour le CSD, adaptation de débit V.110 vers RTP CLEARMODE [V] | Oui |
| **OsmoBSC** | Gestion radio : canaux, assignation, paging | Oui |
| **OsmoMSC** | Mobilité, appels (MNCC interne), **SMSC intégré**, **SMPP** | Oui |
| **OsmoHLR** | Base des abonnés (SQLite), clés d'authentification | Oui |
| **OsmoSTP** | Routage SIGTRAN (M3UA/SCCP) entre BSC et MSC | Oui |
| **OsmoMGW** | Flux RTP : voix et CSD en CLEARMODE [V]. Une seule instance, partagée par la BSC (port local 2727) et la MSC (2728) [V, configs par défaut] | Oui |
| OsmoNITB | Ancien tout-en-un (BSC + MSC + HLR) | **Abandonné** : aucun paquet [V] |
| osmo-sip-connector | Passerelle MNCC ↔ SIP | Non : pas de SIP ici, et son changelog ne parle pas de CSD [V] |
| OsmoSGSN, OsmoGGSN, OsmoPCU | GPRS | Non : le 7110 n'a pas de GPRS |
| **OsmocomBB** | Pile côté téléphone (`mobile`, `trxcon`, `trx_toolkit`) | Tests sans radio uniquement |

### État du CSD dans Osmocom [V]

D'après les changelogs `debian/changelog` et le wiki CSD :

- **osmo-bts** :
  - 1.7 : ordonnancement CSD sur osmo-bts-trx, FACCH, TCH/F2.4, CLEARMODE (RFC 4040) ;
  - 1.8 : trames RLP encapsulées en GSMTAP ;
  - 1.9 : modes non transparents (NT) correctement alignés, demi-débit, TCH/F14.4.
- **osmo-bsc 1.11** : CSD et débits NT. La version 1.15 ajoute le CSD compressé (TW-TS-007).
- **osmo-msc** :
  - 1.11 : CSD avec MNCC externe, `mncc_builtin: permit data bearer types`, codec CLEARMODE ;
  - 1.12 : bearer « 3,1 kHz audio » et fax, rate adaptation forcée en V.110 ;
  - 1.13 : `silent-call` en modes données.
- **libosmocore** (1.9 et 1.10) : codage TCH/F9.6…14.4, V.110, encodeur/décodeur RLP, adaptateur de terminal V.110. Ce sont des **briques de bibliothèque**, pas un service.
- **IWF** : il n'en existe **pas**. Le wiki précise que la BTS produit du V.110 sur RTP CLEARMODE à 64 kbit/s, et que l'interfonctionnement (modem, ISDN) est le rôle d'une IWF qu'Osmocom ne fournit pas.
- **OsmocomBB** : le CSD est assez mûr pour les appels transparents asynchrones uniquement. `virtphy` ne gère pas le CSD (ticket #6348).

## Interfaces et ports

| Lien | Protocole | Port par défaut |
|---|---|---|
| osmo-trx ↔ osmo-bts-trx | TRXC / TRXD (UDP) | base 5700 [V, `fake_trx.py`] |
| osmo-bts-trx ↔ osmo-bsc | Abis/IP (IPA : OML, RSL) + RTP | TCP 3002 / 3003 [H] |
| osmo-bsc ↔ osmo-stp ↔ osmo-msc | AoIP : BSSAP / SCCP / M3UA sur SCTP | 2905 [V, `osmo-stp.cfg`] |
| osmo-bsc, osmo-msc ↔ osmo-mgw | MGCP (UDP) + RTP 4002-16001 | 2427 [V] |
| osmo-msc ↔ osmo-hlr | GSUP (IPA, TCP) | 4222 [V, chaîne du binaire] |
| osmo-msc ↔ ESME (`wap_sms_bridge.py`) | SMPP 3.4 (TCP) | 2775 [V, `lab/osmocom/osmo-msc.cfg`] |
| VTY (telnet 127.0.0.1) | bts 4241, bsc 4242, mgw 4243, msc 4254, hlr 4258, stp 4239, trx 4237 | [H] |

M3UA utilise SCTP : le module noyau `sctp` doit pouvoir se charger (`sudo modprobe sctp`) [H, il n'est pas chargé sur ce PC].

## Installation (Ubuntu 26.04)

On utilise le dépôt Osmocom `latest` : ses versions sont cohérentes entre elles et plus récentes que celles d'Ubuntu [V].

```sh
sudo wget -O /etc/apt/keyrings/osmocom-latest.asc \
  https://downloads.osmocom.org/packages/osmocom:/latest/xUbuntu_26.04/Release.key
echo "deb [signed-by=/etc/apt/keyrings/osmocom-latest.asc] https://downloads.osmocom.org/packages/osmocom:/latest/xUbuntu_26.04/ ./" \
  | sudo tee /etc/apt/sources.list.d/osmocom-latest.list
sudo apt update
sudo apt install osmo-stp osmo-hlr osmo-msc osmo-mgw osmo-bsc osmo-bts-trx \
  osmo-trx-uhd uhd-host            # ou osmo-trx-lms limesuite
sudo apt install osmocom-bb-trx-toolkit osmocom-bb-layer23   # simulation, facultatif
```

Les versions Osmocom l'emportent sans priorité APT particulière, parce qu'elles sont plus récentes. Ajouter une priorité dans `/etc/apt/preferences.d/` seulement si Ubuntu publie un jour plus récent.

Pour un USRP : `sudo uhd_images_downloader`, puis `uhd_find_devices` et `uhd_usrp_probe` [H].

## Configuration

Les configs installées dans `/etc/osmocom/*.cfg` forment déjà un réseau complet en local [V] :

- PLMN 001-01 ;
- BTS en DCS1800, ARFCN 871, 1 TRX ;
- TS0 en CCCH+SDCCH4, TS1 à TS7 en TCH/F (le CSD a besoin de TCH/F) ;
- `encryption a5 0`.

Seule celle de la MSC change :

```sh
sudo cp lab/osmocom/osmo-msc.cfg /etc/osmocom/osmo-msc.cfg
sudo systemctl restart osmo-stp osmo-hlr osmo-mgw osmo-msc osmo-bsc
```

[`lab/osmocom/osmo-msc.cfg`](../lab/osmocom/osmo-msc.cfg) ajoute deux réglages ; la syntaxe a été lue dans le code source d'osmo-msc [V], la configuration n'a pas encore été chargée [E] :

- `authentication optional` : une SIM dont la Ki est inconnue peut s'inscrire, à condition que son IMSI soit dans le HLR.
- Un bloc `smpp` en écoute sur `127.0.0.1:2775`, avec l'ESME `wapgw` (mot de passe `wap`) et la directive `default-route`. Tout SMS adressé à un numéro qui n'est pas un abonné (par exemple 9200, le numéro de la passerelle) part vers le pont. **Ne donner le numéro 9200 à aucun abonné.**

Côté radio, `/etc/osmocom/osmo-trx-uhd.cfg` contient `clock-ref external`. Sans référence 10 MHz ni GPSDO, il faut le remplacer par `clock-ref internal` ; l'option `gpsdo` existe aussi [V, chaînes du binaire].

### Abonnés (VTY d'osmo-hlr, `telnet 127.0.0.1 4258`, puis `enable`)

```
subscriber imsi 001010000000001 create
subscriber imsi 001010000000001 update msisdn 1001
subscriber imsi 001010000000001 update aud2g comp128v1 ki 00112233445566778899AABBCCDDEEFF
show subscriber imsi 001010000000001
```

La syntaxe vient des chaînes du binaire osmo-hlr 1.9.5 [V]. L'algorithme et la Ki sont ceux de la SIM programmée avec pySim. Pour le modem de l'étape B, créer un second abonné, par exemple 1002.

### Tests depuis le VTY d'osmo-msc (`telnet 127.0.0.1 4254`, puis `enable`)

Syntaxe vérifiée dans les chaînes du binaire 1.16.0 [V] :

```
show subscriber msisdn 1001
subscriber msisdn 1001 sms sender msisdn 9999 send Bonjour du labo
subscriber msisdn 1001 silent-call start tch/f data-9600-nt
subscriber msisdn 1001 silent-call stop
show smpp esme
```

`silent-call ... data-9600-nt` ouvre un canal CSD 9,6 kbit/s non transparent vers le téléphone, sans le faire sonner. C'est un bon test radio du CSD avant l'étape B. Dans la config de la BTS, `gsmtap-rlp` envoie les trames RLP à Wireshark [V].

<a id="simulation"></a>
## Simulation sans radio

`fake_trx.py` (paquet `osmocom-bb-trx-toolkit`) relie osmo-bts-trx (UDP 5700) à un téléphone virtuel OsmocomBB (UDP 6700), sans aucun signal radio [V, options de `fake_trx.py`] :

```
osmo-bts-trx ⇄ fake_trx.py ⇄ trxcon ⇄ mobile (layer23)
```

1. Démarrer le cœur (stp, hlr, mgw, msc, bsc) et osmo-bts-trx **sans** osmo-trx.
2. Lancer `python3 /usr/share/osmocom-bb/trx_toolkit/fake_trx.py`.
3. Lancer `trxcon`, puis `mobile` avec une SIM de test, configurée dans `mobile.cfg`. Créer l'IMSI de test dans le HLR.

Ce que l'on valide ainsi : configs du cœur, inscription (location update), SMS (`sms sender ... send`), pont SMPP.

Limites :

- **Paquet `osmocom-bb-trxcon` 0.2.0 vide** [V] : il ne contient que sa documentation, alors que son `debian/*.install` prévoit `usr/bin/trxcon`. Il manque aussi `mobile.cfg`. Il faut compiler `src/host/trxcon` d'osmocom-bb depuis les sources, ou attendre une version corrigée. Procédure [E].
- `mobile` n'envoie que des SMS texte : il ne peut pas produire les SMS binaires du 7110. Le pont se teste donc à part, avec son `--self-test`, et en vrai avec le téléphone.
- Pas de CSD non transparent dans OsmocomBB : l'étape B ne se simule pas.

<a id="sdr"></a>
## Choix du SDR

| SDR | Backend BTS | Atouts | Limites | Prix indicatif [H] |
|---|---|---|---|---|
| **USRP B210** | `osmo-trx-uhd` [V] | Le plus utilisé avec Osmocom, UHD 4.9 dans Ubuntu, carte GPSDO en option | Prix | 2 000 à 2 500 € |
| USRP B200mini(-i) | `osmo-trx-uhd` | Compact, 1×1 suffit pour 1 TRX | Pas de GPSDO intégré | ~1 500 € |
| LimeSDR USB / Mini | `osmo-trx-lms` [V] | Prix | LimeSuite 23.11 vieillissant (remplacé par LimeSuiteNG), disponibilité variable, dérive d'horloge, support du Mini 2.0 [H] | 400 à 700 € |
| bladeRF 2.0 | aucun (`osmo-trx-ms-blade` sert le côté téléphone) [V] | — | Ne fait pas BTS | — |
| HackRF, PlutoSDR | aucun dans les paquets [V] (HackRF est en plus semi-duplex) | — | — | — |

Recommandation : **B210 + référence 10 MHz ou GPSDO**, en enceinte blindée, avec atténuateurs sur l'émission et la réception.

Pour le temps réel, osmo-trx doit tourner **sur l'hôte**, pas dans une VM (accès USB3) [H] :

- gouverneur CPU `performance` ;
- `cpu-sched policy rr 18`, déjà dans la config par défaut [V].

Le cœur (STP, HLR, MSC, BSC, MGW) peut tourner en VM ou en conteneur [H].

## Étape B : CSD mobile à mobile [E]

Personne ne l'a documenté ; c'est le point le plus risqué du projet.

1. Inscrire sur le réseau un **modem GSM** acceptant les appels de données entrants, avec une SIM et un MSISDN (1002).
2. Configurer le modem en réponse automatique (`ATS0=1`) et en données 9600 non transparent asynchrone (`AT+CBST=7,0,1`) [H, à adapter au modèle].
3. Lancer `pppd` sur son port série, en mode passif, avec une adresse de chaque côté et l'authentification PAP.
4. Sur le 7110 : porteuse Data, numéro d'appel 1002, passerelle = IP Linux du lien PPP, port 9201.
5. osmo-msc passe l'appel de données du 7110 au modem grâce au MNCC interne (`mncc internal`, valeur par défaut) [V]. osmo-mgw relie les deux flux CLEARMODE. RLP circule alors de bout en bout entre le 7110 et le modem [E].

Points à surveiller :

- la cohérence des bearer capabilities (régler le 7110 en « ISDN » plutôt qu'« analogique ») [E] ;
- les journaux d'osmo-msc et d'osmo-mgw (codec CLEARMODE) ;
- GSMTAP RLP dans Wireshark.

Repli si ça échoue : une IWF maison à partir de libosmocore (RLP, V.110, RA2). L'effort est élevé ; ce n'est pas prévu.

## Diagnostic

- Journaux : `journalctl -u osmo-msc -f`, et de même pour chaque service.
- VTY : `show bts 0`, `show trx`, `show lchan summary` (bsc) ; `show subscriber`, `show smpp esme` (msc) ; `show subscribers all` (hlr).
- Wireshark :
  - interface `lo` pour SCCP/M3UA, MGCP, RTP, SMPP (port 2775) et WSP/WTP (UDP 9200/9201) ;
  - GSMTAP (UDP 4729) pour la radio : `gsmtap-remote-host 127.0.0.1` et `gsmtap-sapi enable-all` dans la config de la BTS [V, syntaxe].
- SDR : `uhd_find_devices`, `uhd_usrp_probe`, `LimeUtil --find` [H].
