#!/usr/bin/env python3
"""Upload one approved image to the GoHighLevel media library and print its URL.

OWNER-GATE: this script makes one network call, and only when run with --approved
after the owner said yes to this exact file in this run. Without --approved it
checks the file and prints what it would send, then stops.

Reads the token from the environment variable GHL_PIT (a Private Integration token
with medias.write). Never prints, logs or saves the token. Sends nothing else,
enrolls nobody, schedules nothing.

UNVERIFIED: the endpoint and Version header below come from the HighLevel MCP's
upload-media-content description (2026-12-17). Confirm on the first approved run.

Usage:
  python3 upload_media.py FILE --location LOCATION_ID [--name NAME] [--approved]
"""
import argparse, json, mimetypes, os, sys, uuid
import urllib.request, urllib.error

ENDPOINT = "https://services.leadconnectorhq.com/medias/upload-file"
VERSION = "2021-07-28"
MAX_BYTES = 25 * 1024 * 1024
ALLOWED = {".png", ".jpg", ".jpeg", ".webp"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--location", required=True)
    ap.add_argument("--name")
    ap.add_argument("--approved", action="store_true", help="the owner said yes to this file")
    a = ap.parse_args()

    ext = os.path.splitext(a.file)[1].lower()
    if ext not in ALLOWED:
        sys.exit(f"CHECK: {ext or 'no extension'} is not an image type this skill uploads")
    if not os.path.isfile(a.file):
        sys.exit("MISSING: file not found")
    size = os.path.getsize(a.file)
    if size > MAX_BYTES:
        sys.exit(f"CHECK: file is {size} bytes, over the 25 MB limit")
    name = a.name or os.path.basename(a.file)

    if not a.approved:
        print(f"DRY RUN: would upload {name} ({size} bytes) to location {a.location}. "
              "Run again with --approved after the owner's yes.")
        return
    token = os.environ.get("GHL_PIT")
    if not token:
        sys.exit("MISSING: GHL_PIT is not set. The owner creates a Private Integration "
                 "token with medias.write and sets it as an environment variable.")

    boundary = uuid.uuid4().hex
    ctype = mimetypes.guess_type(a.file)[0] or "application/octet-stream"
    with open(a.file, "rb") as f:
        data = f.read()
    parts = []
    for k, v in (("name", name), ("hosted", "false")):
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\n'
                 f'Content-Type: {ctype}\r\n\r\n'.encode() + data + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    body = b"".join(parts)

    # OWNER-GATE: reached only with --approved, after the owner's yes to this file.
    req = urllib.request.Request(ENDPOINT + "?altType=location&altId=" + a.location, data=body, method="POST")
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Version", VERSION)
    req.add_header("Accept", "application/json")
    req.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
    try:
        # OWNER-GATE: the one upload call; --approved was checked above.
        with urllib.request.urlopen(req, timeout=60) as r:
            res = json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        if e.code in (401, 403):
            sys.exit(f"CHECK: {e.code}. The token is missing medias.write or is for another location.")
        sys.exit(f"CHECK: upload failed with HTTP {e.code}")
    except urllib.error.URLError as e:
        sys.exit(f"CHECK: could not reach GoHighLevel ({e.reason})")
    url = res.get("url") or res.get("fileUrl") or ""
    print(json.dumps({"fileId": res.get("fileId") or res.get("id"), "url": url}))
    if not url:
        print("CHECK: no URL in the response. Find the file in Media Storage and copy its URL.")

if __name__ == "__main__":
    main()
