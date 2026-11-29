# Nokia 7110

Repères : [V] vérifié · [H] hypothèse · [E] à expérimenter.

## Capacités

| Domaine | Ce que l'on sait |
|---|---|
| Radio | GSM 900/1800 bi-bande [V, Wikipédia]. CSD pour les données, ni GPRS ni Wi-Fi [V]. 9,6 kbit/s, sans HSCSD [H] |
| WAP | WAP 1.1 : WML 1.1, WMLScript 1.1, WBMP, HTTP Basic, WTLS classe 2 [V, FAQ filibeto]. Cookies non pris en charge [V] |
| Porteuses WAP | **Data** (CSD + PPP) [V, Kannel] et **SMS** [V, fil Discourse Osmocom] |
| Firmware | User-Agents relevés : `Nokia7110/1.0 (04.88)` et `(05.01)` [V]. Le comportement peut changer selon la version [H] |
| Écran | 96×65 pixels, monochrome [H]. Les WBMP du dépôt font au plus 96 px de large [V] |
| Taille des decks | Environ **1 400 octets de WMLC** au maximum [V, liste www-mobile du W3C, 2001]. Les sources divergent sur la cause (taille de SDU WSP par défaut ou mémoire). Un deck est toujours téléchargé en entier |

Ne fonctionnent pas avec ce téléphone :

- HTTPS et TLS moderne ;
- WTLS : le 7110 le gère, mais pas le Kannel des paquets ;
- WML 1.2 et plus, XHTML-MP ;
- cookies ;
- gros decks ;
- images autres que WBMP.

## Profil WAP

Menu Services → Paramètres → profil actif. Libellés anglais d'après la page de compatibilité Kannel [V]. Les libellés en français et l'ordre exact du menu restent à relever sur l'appareil [E].

Champs communs aux deux porteuses :

| Champ | Valeur |
|---|---|
| Homepage | `http://<IP-du-serveur>/WAP/index.php`. Avec Kannel et Apache sur la même machine, `http://127.0.0.1/WAP/index.php` convient |
| Connection security | **Off** (pas de WTLS) |

### Porteuse SMS (étape A)

| Champ | Valeur |
|---|---|
| Connection type | **Temporary** (WSP sans connexion, port 9200) conseillé. Continuous (9201) à tester [E] |
| Bearer | **SMS** |
| Numéro du serveur | 9200 : numéro de la passerelle, qu'aucun abonné ne doit porter [H, libellé exact à relever] |
| Numéro du centre de messages | Celui que l'on donne au SMSC d'osmo-msc. La valeur est à relever sur le réseau [E] |

### Porteuse Data / CSD (étape B)

| Champ | Valeur |
|---|---|
| Connection type | **Continuous** (WSP/WTP, port 9201) |
| Bearer | Data |
| Dial-up number | MSISDN du modem GSM du labo (par exemple 1002) |
| IP address | IP du serveur côté lien PPP |
| Authentication type | Normal |
| Data call type | ISDN d'abord, puis Analogue [E] |
| Data call speed | Autobauding |
| User name / Password | Identifiants PAP de pppd |

Kannel peut aussi envoyer ce profil par SMS (`ota-setting`, voir [kannel.md](kannel.md)). Cette voie n'est pas testée.

## Mise sur le réseau de labo

- **SIM** : utiliser une SIM programmable dont l'IMSI (001-01…) et la Ki sont connues et déclarées dans osmo-hlr. Avec `authentication optional`, l'IMSI seule suffit. Le 7110 date de 1999 : vérifier qu'il accepte la tension de la SIM (3 V ou 5 V) [H].
- **Réseau** : sélection manuelle du réseau 001-01 si le téléphone ne s'y inscrit pas seul [H].
- **Horloge** : une BTS SDR mal calée peut empêcher l'inscription. Utiliser une référence externe ou un GPSDO [H].

## Contraintes de contenu (vérifiées sur le dépôt)

- **WML** : 1.1 strict.
  - Le texte et les liens vont dans des `<p>`.
  - Les entités nommées HTML comme `&copy;` sont interdites : écrire `&#169;`.
  - Les `$` littéraux se doublent, et les données externes s'échappent (fonction `wml()` de `iss.php` et `test.php`).
- **Taille** : rester sous environ 1 400 o de WMLC par deck. Les tailles se mesurent avec `lab/check.sh` ; sinon, découper en plusieurs decks.
- **Images** : WBMP type 0, au plus 96 px de large, avec `width`, `height` et `alt` toujours renseignés.
- **Navigation** : `<do type="options">` place une entrée dans le menu Options. Quand `<do type="prev">` porte un `<go>`, il remplace l'action de la touche Retour.

## Sources

- https://en.wikipedia.org/wiki/Nokia_7110
- https://www.filibeto.org/mobile/faq.html (FAQ 7110 : WAP 1.1, WTLS, cookies)
- https://github.com/bevelgacom/WAP-Browser-data (User-Agents)
- https://www.kannel.org/compatibility.shtml (profil du 7110 avec Kannel)
- https://lists.w3.org/Archives/Public/www-mobile/2001Apr/0001.html (limite d'environ 1 400 o)
- https://discourse.osmocom.org/t/wap-over-sms-experiments-nokia-7110/414 (WAP sur SMS avec le 7110 ; seuls des extraits ont pu être lus, la page étant protégée contre les robots)
