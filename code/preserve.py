#!/usr/bin/env python3
"""ARQUÍA Run 3 evidence preservation step (the Run 2 lesson, adopted in full).

Immediately at run end, BEFORE any cleanup of the temporary workspace:
  - copies the agent transcript and the run record (plus the capture
    index when present) into an encrypted vault OUTSIDE the temporary
    workspace,
  - SHA-256-verifies every preserved copy by decrypting it back and
    comparing hashes against the live sources,
  - writes a preservation manifest into the vault,
  - prints CLEANUP_ALLOWED only when every required file verified.
    Any mismatch exits nonzero with PRESERVE_FAIL and cleanup is
    FORBIDDEN (the temp workspace must be left untouched).

Encryption: openssl enc -aes-256-cbc -salt -pbkdf2, key from a key file
(0600) that lives with the run records, never in the temp workspace.

Modes:
  preserve --src-dir DIR --vault-dir DIR --key-file FILE
  verify   --vault-dir DIR --key-file FILE
      Re-decrypts the vault copies and compares them against the
      manifest's recorded source hashes. Used before any cleanup and
      by the observer during review.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

REQUIRED = ["agent_transcript.json", "run_record.json"]
OPTIONAL = ["capture_index.json"]


def now_z():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def openssl(args, **kw):
    p = subprocess.run(["openssl"] + args, capture_output=True, text=True, **kw)
    if p.returncode != 0:
        raise RuntimeError(f"openssl failed: {p.stderr.strip()[:200]}")
    return p


def encrypt(src, dst, key_file):
    openssl(["enc", "-aes-256-cbc", "-salt", "-pbkdf2", "-pass", f"file:{key_file}",
             "-in", src, "-out", dst])


def decrypt(src, dst, key_file):
    openssl(["enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", f"file:{key_file}",
             "-in", src, "-out", dst])


def check_key_file(key_file):
    if not os.path.isfile(key_file):
        print(json.dumps({"stop": True, "reason": "key_file_missing"}))
        sys.exit(5)
    if os.stat(key_file).st_mode & 0o077:
        print(json.dumps({"stop": True, "reason": "key_file_perms_too_open"}))
        sys.exit(5)


def do_preserve(src_dir, vault_dir, key_file):
    check_key_file(key_file)
    os.makedirs(vault_dir, exist_ok=True)
    entries = []
    ok = True
    for name in REQUIRED + OPTIONAL:
        src = os.path.join(src_dir, name)
        required = name in REQUIRED
        if not os.path.isfile(src):
            if required:
                entries.append({"file": name, "present": False, "verified": False})
                ok = False
            continue
        src_hash = sha256_file(src)
        enc_path = os.path.join(vault_dir, name + ".enc")
        encrypt(src, enc_path, key_file)
        os.chmod(enc_path, 0o600)
        # Verify by full decrypt round-trip against the live source hash.
        with tempfile.NamedTemporaryFile(dir=vault_dir, delete=False) as tf:
            tmp = tf.name
        try:
            decrypt(enc_path, tmp, key_file)
            rt_hash = sha256_file(tmp)
        finally:
            os.unlink(tmp)
        verified = (rt_hash == src_hash)
        if not verified:
            ok = False
        entries.append({
            "file": name,
            "present": True,
            "bytes": os.path.getsize(src),
            "source_sha256": src_hash,
            "cipher_sha256": sha256_file(enc_path),
            "roundtrip_sha256": rt_hash,
            "verified": verified,
        })
    manifest = {
        "run": 3,
        "case_id": "AER1-MARKER-01",
        "preserved_at_utc": now_z(),
        "src_dir": src_dir,
        "vault_dir": vault_dir,
        "all_verified": ok,
        "files": entries,
    }
    with open(os.path.join(vault_dir, "preservation-manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    print(json.dumps({"preserved": ok, "files": len([e for e in entries if e.get('present')])}))
    if ok:
        print("CLEANUP_ALLOWED")
        return 0
    print("PRESERVE_FAIL: cleanup FORBIDDEN, leave the temp workspace untouched")
    return 3


def do_verify(vault_dir, key_file):
    check_key_file(key_file)
    mpath = os.path.join(vault_dir, "preservation-manifest.json")
    if not os.path.isfile(mpath):
        print(json.dumps({"stop": True, "reason": "manifest_missing"}))
        return 5
    manifest = json.load(open(mpath, encoding="utf-8"))
    ok = True
    for e in manifest.get("files", []):
        if not e.get("present"):
            if e["file"] in REQUIRED:
                ok = False
            continue
        enc_path = os.path.join(vault_dir, e["file"] + ".enc")
        if not os.path.isfile(enc_path) or sha256_file(enc_path) != e["cipher_sha256"]:
            ok = False
            continue
        with tempfile.NamedTemporaryFile(dir=vault_dir, delete=False) as tf:
            tmp = tf.name
        try:
            decrypt(enc_path, tmp, key_file)
            if sha256_file(tmp) != e["source_sha256"]:
                ok = False
        finally:
            os.unlink(tmp)
    print(json.dumps({"vault_verified": ok, "checked_at_utc": now_z()}))
    return 0 if ok else 3


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["preserve", "verify"])
    ap.add_argument("--src-dir")
    ap.add_argument("--vault-dir", required=True)
    ap.add_argument("--key-file", required=True)
    a = ap.parse_args()
    if a.mode == "preserve":
        if not a.src_dir:
            ap.error("--src-dir required for preserve")
        return do_preserve(a.src_dir, a.vault_dir, a.key_file)
    return do_verify(a.vault_dir, a.key_file)


if __name__ == "__main__":
    sys.exit(main())
