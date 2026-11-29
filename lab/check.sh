#!/bin/sh
# Contrôles du contenu WAP, du serveur et de la passerelle, sans radio.
#   sh lab/check.sh [URL de base]        (défaut : http://127.0.0.1/WAP)
# Outils : php, xmllint (libxml2-utils), kannel-extras ; les étapes absentes sont signalées SKIP.
cd "$(dirname "$0")/.." || exit 1
BASE=${1:-http://127.0.0.1/WAP}
T=/usr/lib/kannel/test
MAX=1400                                  # WMLC max par deck accepté par le Nokia 7110
fail=0
ok()   { echo "OK   $*"; }
ko()   { echo "FAIL $*"; fail=1; }
skip() { echo "SKIP $*"; }
tmp=$(mktemp -d) && trap 'rm -rf "$tmp"' EXIT

for f in *.php; do
    php -l "$f" >/dev/null 2>&1 && ok "php -l $f" || ko "php -l $f"
    php -d display_errors=1 -d error_reporting=-1 "$f" > "$tmp/$f.wml" 2>&1
    if command -v xmllint >/dev/null; then
        xmllint --noout "$tmp/$f.wml" 2>/dev/null && ok "XML bien formé $f" || ko "XML $f"
    else skip "xmllint absent"; fi
    if [ -x "$T/wml_tester" ]; then
        if "$T/wml_tester" -b -c UTF-8 -f "$tmp/$f.wmlc" "$tmp/$f.wml" >/dev/null 2>&1; then
            n=$(wc -c < "$tmp/$f.wmlc")
            [ "$n" -lt "$MAX" ] && ok "WMLC $f : $n o" || ko "WMLC $f : $n o (>= $MAX)"
        else ko "compilation WMLC $f"; fi
    else skip "wml_tester absent (kannel-extras)"; fi
done

python3 -I lab/wap_sms_bridge.py --self-test --url "$BASE/test.php" >/dev/null 2>&1 \
    && ok "pont SMS : auto-test" || ko "pont SMS : auto-test (python3 lab/wap_sms_bridge.py --self-test)"

if curl -s -o /dev/null "$BASE/index.php"; then
    for f in index cryptos iss test; do
        curl -sI "$BASE/$f.php" | grep -qi '^content-type: text/vnd.wap.wml' \
            && ok "type MIME $f.php" || ko "type MIME $f.php"
    done
    curl -sI "$BASE/images/logo.wbmp" | grep -qi '^content-type: image/vnd.wap.wbmp' \
        && ok "type MIME WBMP (.htaccess)" || ko "type MIME WBMP : AllowOverride FileInfo ?"
else skip "serveur web injoignable : $BASE"; fi

if [ -x "$T/fakewap" ] && ss -lun | grep -q ':9201 '; then
    for m in "0 9200" "1 9201"; do
        set -- $m
        for f in index test; do
            "$T/fakewap" -g 127.0.0.1 -M "$1" -p "$2" "$BASE/$f.php" 2>&1 | grep -q 'status code 200OK' \
                && ok "WSP port $2 $f.php" || ko "WSP port $2 $f.php"
        done
    done
else skip "Kannel ne tourne pas (UDP 9201) ou fakewap absent"; fi

exit $fail
