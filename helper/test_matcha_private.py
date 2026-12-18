"""Round trip, tampering, wrong recipient, size, and the stdio protocol. Run: uv run --with cryptography>=47 --with pytest pytest helper"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import matcha_private as mp  # noqa: E402


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    monkeypatch.setattr(mp, "HOME", tmp_path)


def test_seal_open_both_ways_and_refuse_forgeries():
    ada, ben, eve = mp.Keys("ada@x"), mp.Keys("ben@x"), mp.Keys("eve@x")
    ben_kem, ben_sig = mp.b64(ben.kem_pub), mp.b64(ben.sig_pub)
    ada_kem, ada_sig = mp.b64(ada.kem_pub), mp.b64(ada.sig_pub)
    sealed = mp.seal(ada, "茶？ Tea on Sunday\u200b", ben_kem)
    assert len(sealed) < 8000 and "Tea on Sunday".encode() not in mp.unb64(sealed[5:].split(".")[0])
    got = mp.open_(ben, sealed, ada_sig, ada_kem)
    assert got["text"] == "茶？ Tea on Sunday" and got["signatureVerified"] and not got["fromMe"]
    assert mp.open_(ada, sealed, None, None)["fromMe"]  # the sender can reread it
    with pytest.raises(mp.HelperError):
        mp.open_(eve, sealed, ada_sig, ada_kem)  # not a recipient
    with pytest.raises(mp.HelperError):
        mp.open_(ben, sealed, mp.b64(eve.sig_pub), mp.b64(eve.kem_pub))  # wrong sender keys
    body, sig = sealed[5:].split(".")
    raw = bytearray(mp.unb64(body)); raw[-1] ^= 1
    with pytest.raises(mp.HelperError):
        mp.open_(ben, f"mtc1.{mp.b64(bytes(raw))}.{sig}", ada_sig, ada_kem)  # tampered
    forged = mp.seal(eve, "hi", ben_kem)  # Eve cannot pass as Ada
    with pytest.raises(mp.HelperError):
        mp.open_(ben, forged, ada_sig, ada_kem)
    assert mp.Keys("ADA@x ").fp == ada.fp  # keys persist per account
    assert mp.safety_number(ada, ben_kem, ben_sig) == mp.safety_number(ben, ada_kem, ada_sig)


def test_longest_text_fits_matcha_limit():
    ada, ben = mp.Keys("a"), mp.Keys("b")
    assert len(mp.seal(ada, "茶" * mp.MAX_TEXT, mp.b64(ben.kem_pub))) < 20_000
    with pytest.raises(mp.HelperError):
        mp.seal(ada, "x" * (mp.MAX_TEXT + 1), mp.b64(ben.kem_pub))


def test_stdio_protocol(tmp_path):
    lines = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
             {"jsonrpc": "2.0", "method": "notifications/initialized"},
             {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
             {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "private_setup", "arguments": {"account": "a@x"}}}]
    out = subprocess.run([sys.executable, str(Path(mp.__file__))], input="\n".join(json.dumps(x) for x in lines), text=True,
                         capture_output=True, env={**os.environ, "MATCHA_PRIVATE_HOME": str(tmp_path)}, check=True).stdout
    replies = [json.loads(x) for x in out.splitlines()]
    assert [r["id"] for r in replies] == [1, 2, 3]
    assert len(replies[1]["result"]["tools"]) == 4
    assert len(mp.unb64(replies[2]["result"]["structuredContent"]["kemPublic"])) == 1184
    assert oct(next(tmp_path.iterdir()).stat().st_mode)[-3:] == "600"
