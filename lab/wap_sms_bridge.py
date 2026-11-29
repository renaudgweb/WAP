#!/usr/bin/env python3
"""Pont WAP sur SMS : SMSC d'osmo-msc (SMPP 3.4) <-> wapbox Kannel (WDP sur UDP).

En porteuse SMS, le Nokia 7110 envoie au numéro de la passerelle des SMS 8 bits
avec un UDH de ports (IE 0x05, port de destination 9200 ou 9201). Kannel ne reçoit
le WAP que sur UDP : ce pont réassemble les SMS, transmet le datagramme au wapbox
et renvoie la réponse en SMS concaténés.

  python3 wap_sms_bridge.py [--smpp 127.0.0.1:2775] [--system-id wapgw]
                            [--password wap] [--number 9200] [--kannel 127.0.0.1]
  python3 wap_sms_bridge.py --self-test [--kannel 127.0.0.1] [--url http://127.0.0.1/WAP/test.php]

Bibliothèque standard uniquement. Côté osmo-msc : ESME avec default-route
(voir lab/osmocom/osmo-msc.cfg).
"""
import argparse
import select
import socket
import struct
import sys
import time

BIND_TRX, DELIVER_SM, SUBMIT_SM, UNBIND, ENQUIRE = 0x09, 0x05, 0x04, 0x06, 0x15
RESP = 0x80000000          # bit "réponse" des command_id SMPP
UDHI = 0x40                # esm_class : le message commence par un UDH
DATA_8BIT = 0x04           # data_coding : données 8 bits
SEG = 140 - 1 - 6 - 5      # charge utile par SMS concaténé (UDHL + ports + concaténation)


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def cstr(s):
    return s.encode("ascii") + b"\0"


def read_cstr(b, i):
    j = b.index(b"\0", i)
    return b[i:j].decode("latin-1"), j + 1


def parse_sm(body):
    """Corps d'un deliver_sm -> (source, destination, esm_class, short_message)."""
    _, i = read_cstr(body, 0)              # service_type
    src, i = read_cstr(body, i + 2)        # après source_addr_ton/npi
    dst, i = read_cstr(body, i + 2)        # après dest_addr_ton/npi
    esm = body[i]
    _, i = read_cstr(body, i + 3)          # schedule_delivery_time (après esm, pid, priority)
    _, i = read_cstr(body, i)              # validity_period
    n = body[i + 4]                        # registered, replace, data_coding, default_id, sm_length
    return src, dst, esm, body[i + 5:i + 5 + n]


def submit_sm(src, dst, ud):
    """Corps d'un submit_sm 8 bits avec UDH. NPI 1 (ISDN) : osmo-msc cherche le MSISDN."""
    return (b"\0" + bytes([0, 1]) + cstr(src) + bytes([0, 1]) + cstr(dst)
            + bytes([UDHI, 0, 0]) + b"\0\0" + bytes([0, 0, DATA_8BIT, 0, len(ud)]) + ud)


def parse_udh(ud):
    """-> (ports (dst, src) ou None, concat (ref, total, n) ou None, données).
    Les IE peuvent arriver dans n'importe quel ordre : le 7110 met la concaténation en premier."""
    end, i, ports, concat = 1 + ud[0], 1, None, None
    while i + 1 < end:
        iei, n = ud[i], ud[i + 1]
        v = ud[i + 2:i + 2 + n]
        if iei == 0x05 and n == 4:
            ports = struct.unpack(">HH", v)
        elif iei == 0x00 and n == 3:
            concat = (v[0], v[1], v[2])
        elif iei == 0x08 and n == 4:
            concat = (v[0] << 8 | v[1], v[2], v[3])
        i += 2 + n
    return ports, concat, ud[end:]


def segments(data, dport, sport, ref):
    """Découpe un datagramme en UD de SMS : UDH ports, plus concaténation si plusieurs SMS."""
    ports = struct.pack(">BBHH", 0x05, 4, dport, sport)
    if len(data) <= 140 - 1 - 6:
        return [bytes([6]) + ports + data]
    chunks = [data[i:i + SEG] for i in range(0, len(data), SEG)]
    return [bytes([11]) + ports + bytes([0x00, 3, ref, len(chunks), k + 1]) + c
            for k, c in enumerate(chunks)]


class Bridge:
    """Un socket UDP par (MSISDN, port source, port destination) : Kannel voit un client distinct."""

    def __init__(self, kannel, send_sms):
        self.kannel, self.send_sms = kannel, send_sms
        self.socks, self.peer, self.parts, self.ref = {}, {}, {}, 0
        # ponytail: état en mémoire, sans délai d'expiration ; un SMS perdu laisse un réassemblage
        # incomplet jusqu'au redémarrage. Ajouter une purge horodatée si le pont tourne longtemps.

    def from_sms(self, msisdn, ud):
        ports, concat, data = parse_udh(ud)
        if not ports:
            log("SMS sans UDH de ports ignoré, de", msisdn)
            return
        if concat:
            ref, total, n = concat
            p = self.parts.setdefault((msisdn, ref), {})
            p[n] = data
            if len(p) < total:
                return
            del self.parts[(msisdn, ref)]
            data = b"".join(p[k] for k in sorted(p))
        dport, sport = ports
        key = (msisdn, sport, dport)
        s = self.socks.get(key)
        if s is None:
            s = self.socks[key] = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.bind(("", 0))
            self.peer[s] = key
        log("SMS -> UDP", msisdn, f"{sport}->{dport}", len(data), "o")
        s.sendto(data, (self.kannel, dport))

    def from_udp(self, s):
        data = s.recv(65535)
        msisdn, sport, dport = self.peer[s]
        self.ref = (self.ref + 1) & 0xFF
        parts = segments(data, sport, dport, self.ref)
        log("UDP -> SMS", msisdn, len(data), "o en", len(parts), "SMS")
        for ud in parts:
            self.send_sms(msisdn, ud)


class Smpp:
    def __init__(self, host, port, system_id, password):
        self.s = socket.create_connection((host, port))
        self.seq = 0
        self.send(BIND_TRX, cstr(system_id) + cstr(password) + b"\0" + bytes([0x34, 0, 0]) + b"\0")
        cid, status, _, _ = self.recv()
        if cid != BIND_TRX | RESP or status:
            sys.exit(f"SMPP : bind refusé (commande {cid:#x}, statut {status})")
        log("SMPP : lié à", f"{host}:{port}", "en tant que", system_id)

    def send(self, cid, body=b"", seq=None):
        if seq is None:
            self.seq = self.seq % 0x7FFFFFFF + 1
            seq = self.seq
        self.s.sendall(struct.pack(">IIII", 16 + len(body), cid, 0, seq) + body)

    def recv(self):
        n, cid, status, seq = struct.unpack(">IIII", self._read(16))
        return cid, status, seq, self._read(n - 16)

    def _read(self, n):
        b = b""
        while len(b) < n:
            c = self.s.recv(n - len(b))
            if not c:
                sys.exit("SMPP : connexion fermée par le SMSC")
            b += c
        return b


def run(a):
    host, port = a.smpp.rsplit(":", 1)
    smpp = Smpp(host, int(port), a.system_id, a.password)
    bridge = Bridge(a.kannel, lambda msisdn, ud: smpp.send(SUBMIT_SM, submit_sm(a.number, msisdn, ud)))
    while True:
        ready, _, _ = select.select([smpp.s, *bridge.peer], [], [], 30)
        if not ready:
            smpp.send(ENQUIRE)                         # maintien de la liaison
        for s in ready:
            if s is not smpp.s:
                bridge.from_udp(s)
                continue
            cid, status, seq, body = smpp.recv()
            if cid == DELIVER_SM:
                smpp.send(DELIVER_SM | RESP, b"\0", seq)
                src, _, esm, ud = parse_sm(body)
                if esm & UDHI:
                    bridge.from_sms(src, ud)
            elif cid == ENQUIRE:
                smpp.send(ENQUIRE | RESP, b"", seq)
            elif cid == UNBIND:
                smpp.send(UNBIND | RESP, b"", seq)
                sys.exit("SMPP : unbind reçu")
            elif cid == SUBMIT_SM | RESP and status:
                log("SMPP : submit_sm refusé, statut", status)


def self_test(kannel, url):
    # Requête WSP sans connexion : TID, GET (0x40), longueur d'URI (uintvar sur 1 octet), URI,
    # puis « Accept: application/vnd.wap.wmlc » (0x80 0x94), sans quoi Kannel répond 406.
    uri = url.encode("ascii")
    assert len(uri) < 128, "URL trop longue pour l'auto-test"
    get = bytes([0x01, 0x40, len(uri)]) + uri + bytes([0x80, 0x94])

    # 1. Découpage puis analyse, dans les deux ordres d'IE (Kannel/7110).
    sms = segments(bytes(range(256)) + bytes(44), 9200, 49152, 7)
    assert len(sms) == 3 and all(len(u) <= 140 for u in sms)
    assert parse_udh(sms[0]) == ((9200, 49152), (7, 3, 1), bytes(range(SEG)))
    nokia = bytes([11, 0x00, 3, 7, 3, 1, 0x05, 4, 0x23, 0xF0, 0xC0, 0x00]) + b"x"
    assert parse_udh(nokia) == ((9200, 49152), (7, 3, 1), b"x")
    assert len(segments(b"y" * 133, 1, 2, 0)) == 1 and len(segments(b"y" * 134, 1, 2, 0)) == 2

    # 2. Aller-retour SMPP : un deliver_sm construit comme celui d'osmo-msc se relit à l'identique.
    body = b"CMT\0" + bytes([3, 1]) + cstr("1001") + bytes([0, 1]) + cstr("9200") \
        + bytes([UDHI, 0, 0]) + b"\0\0" + bytes([0, 0, DATA_8BIT, 0, len(sms[1])]) + sms[1]
    assert parse_sm(body) == ("1001", "9200", UDHI, sms[1])
    assert parse_sm(submit_sm("9200", "1001", sms[2]))[1:] == ("1001", UDHI, sms[2])

    # 3. Réassemblage hors ordre, puis vrai GET vers le wapbox (UDP 9200) s'il tourne.
    out = []
    br = Bridge(kannel, lambda msisdn, ud: out.append((msisdn, ud)))
    half = [bytes([11, 0x00, 3, 9, 2, k + 1, 0x05, 4, 0x23, 0xF0, 0xC0, 0x00]) + c
            for k, c in enumerate((get[:10], get[10:]))]   # GET coupé en 2 SMS, ordre 7110
    br.from_sms("1001", half[1])
    assert not out and not br.peer
    br.from_sms("1001", half[0])
    (s,) = br.peer
    if select.select([s], [], [], 5)[0]:
        br.from_udp(s)
        reply = b"".join(parse_udh(ud)[2] for _, ud in out)
        assert out[0][0] == "1001" and parse_udh(out[0][1])[0] == (49152, 9200)
        assert reply[:2] == bytes([0x01, 0x04]), reply[:8]   # même TID, PDU Reply
        # Statut WSP 0x20 = HTTP 200 ; 0x62 = 502 : Kannel n'a pas pu joindre l'URL.
        assert reply[2] == 0x20, f"Kannel répond le statut WSP {reply[2]:#04x} pour {url}"
        print(f"auto-test OK : {url} via le pont et Kannel, statut 200, {len(out)} SMS")
    else:
        print(f"auto-test OK (sans Kannel : aucune réponse UDP de {kannel}:9200)")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Pont WAP sur SMS (SMPP <-> UDP Kannel)")
    p.add_argument("--smpp", default="127.0.0.1:2775", help="SMSC osmo-msc (hôte:port)")
    p.add_argument("--system-id", default="wapgw")
    p.add_argument("--password", default="wap")
    p.add_argument("--number", default="9200", help="numéro SMS de la passerelle")
    p.add_argument("--kannel", default="127.0.0.1", help="hôte du bearerbox Kannel")
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--url", default="http://127.0.0.1/WAP/test.php", help="page demandée par --self-test")
    a = p.parse_args()
    if a.self_test:
        self_test(a.kannel, a.url)
    else:
        run(a)
