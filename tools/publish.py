#!/usr/bin/env python3
"""publish.py - put an artifact behind a stable URL, and prove a manifest still matches.

Three modes, because the studio runs on two boxes:

  hash   <path>
      Runs wherever the bytes are. Prints one line: bytes, sha256, md5.

  push   <path> --sha256 H --bytes N [--note "why"] [--manifest FILE] [--name NAME]
      Runs where the tools CLI is available. Uploads to the studio folder in Drive,
      re-reads the uploaded file's metadata, and writes the manifest line.

  verify <manifest>
      Runs where the tools CLI is available. Re-reads every file in the manifest and
      reports OK, CHANGED or GONE. Exit code 1 if anything is not OK.

Manifest line, pipe separated, one artifact per line:

  name | bytes | sha256 | drive_file_id | url | modified_time | note

The hash is the contract. verify compares what the storage says about the file; the
consumer compares the hash after downloading. Both have to pass.
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys

FOLDER_NAME = "Closa studio media"

# Drive converts text-ish types into Google Docs, which changes the bytes and breaks
# the hash. Media keeps its own type; everything else goes up as a binary blob.
MIME = {
    ".mp4": "video/mp4", ".mov": "video/quicktime", ".m4v": "video/x-m4v",
    ".wav": "audio/wav", ".mp3": "audio/mpeg", ".m4a": "audio/mp4",
    ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
    ".webp": "image/webp", ".pdf": "application/pdf", ".zip": "application/zip",
}


def mime_for(path, override=""):
    if override:
        return override
    return MIME.get(os.path.splitext(path)[1].lower(), "application/octet-stream")
SEP = " | "
HEADER = "# name | bytes | sha256 | drive_file_id | url | modified_time | note"


def tools(*args):
    """Call the tools CLI and return parsed JSON, or exit with its error."""
    cmd = ["tools"] + list(args) + ["--json"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.stderr.write("FAILED: %s\n%s\n" % (" ".join(cmd), (p.stderr or p.stdout).strip()))
        sys.exit(2)
    out = p.stdout.strip()
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        sys.stderr.write("FAILED: non-JSON from %s\n%s\n" % (" ".join(cmd), out[:400]))
        sys.exit(2)


def hashes(path):
    sha = hashlib.sha256()
    md5 = hashlib.md5()
    size = 0
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            sha.update(chunk)
            md5.update(chunk)
            size += len(chunk)
    return size, sha.hexdigest(), md5.hexdigest()


def studio_folder():
    q = "name = '%s' and mimeType = 'application/vnd.google-apps.folder' and trashed = false" % FOLDER_NAME
    found = tools("google-drive", "search", "--query", q, "--limit", "5")
    files = found.get("files") or []
    if files:
        return files[0]["id"]
    made = tools("google-drive", "create-folder", "--name", FOLDER_NAME)
    return made["file"]["id"]


def cmd_hash(a):
    size, sha, md5 = hashes(a.path)
    print("bytes=%d sha256=%s md5=%s" % (size, sha, md5))
    return 0


def cmd_push(a):
    if not os.path.exists(a.path) and not a.path.startswith("/"):
        sys.stderr.write("path must be absolute and readable by the tools CLI\n")
        return 2
    folder = studio_folder()
    name = a.name or os.path.basename(a.path)
    up = tools("google-drive", "upload", "--file-path", a.path, "--name", name,
               "--parent-id", folder, "--mime-type", mime_for(name, a.mime_type))
    fid = up["file"]["id"]
    meta = tools("google-drive", "get-file", "--file-id", fid)["file"]
    if str(meta.get("mime_type", "")).startswith("application/vnd.google-apps"):
        sys.stderr.write("WARNING: stored as %s - the bytes were converted and the hash will not "
                         "match. Re-push with --mime-type application/octet-stream.\n"
                         % meta.get("mime_type"))
    size = meta.get("size") or 0
    if a.bytes and int(a.bytes) != int(size):
        sys.stderr.write("WARNING: local size %s != stored size %s. The manifest records the stored size.\n"
                         % (a.bytes, size))
    line = SEP.join([meta.get("name", name), str(size), a.sha256 or "UNHASHED",
                     fid, meta.get("web_view_link", ""), meta.get("modified_time", ""),
                     (a.note or "").replace("\n", " ")])
    print(line)
    if a.manifest:
        new = not os.path.exists(a.manifest)
        with open(a.manifest, "a") as f:
            if new:
                f.write(HEADER + "\n")
            f.write(line + "\n")
        print("appended to %s" % a.manifest, file=sys.stderr)
    return 0


def cmd_verify(a):
    if not os.path.exists(a.manifest):
        sys.stderr.write("no manifest at %s\n" % a.manifest)
        return 2
    rows = []
    with open(a.manifest) as f:
        for raw in f:
            raw = raw.rstrip("\n")
            if not raw.strip() or raw.startswith("#"):
                continue
            parts = [p.strip() for p in raw.split(SEP)]
            while len(parts) < 7:
                parts.append("")
            rows.append(parts)
    bad = 0
    for name, size, sha, fid, url, mtime, note in rows:
        try:
            meta = tools("google-drive", "get-file", "--file-id", fid)["file"]
        except SystemExit:
            print("GONE     %-40s %s" % (name, fid))
            bad += 1
            continue
        stored_size = int(meta.get("size") or 0)
        stored_mtime = meta.get("modified_time", "")
        if meta.get("trashed"):
            print("TRASHED  %-40s %s" % (name, fid))
            bad += 1
        elif stored_size != int(size) or stored_mtime != mtime:
            print("CHANGED  %-40s stored %s/%s, manifest %s/%s"
                  % (name, stored_size, stored_mtime, size, mtime))
            bad += 1
        else:
            print("OK       %-40s %s bytes sha256 %s" % (name, size, sha[:16] + "..."))
    print("\n%d of %d not OK" % (bad, len(rows)))
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description="Publish an artifact and verify a manifest.")
    sub = ap.add_subparsers(dest="mode", required=True)

    h = sub.add_parser("hash", help="hash a local file")
    h.add_argument("path")
    h.set_defaults(func=cmd_hash)

    p = sub.add_parser("push", help="upload and write a manifest line")
    p.add_argument("path")
    p.add_argument("--sha256", default="")
    p.add_argument("--bytes", default="")
    p.add_argument("--note", default="")
    p.add_argument("--manifest", default="")
    p.add_argument("--name", default="")
    p.add_argument("--mime-type", default="")
    p.set_defaults(func=cmd_push)

    v = sub.add_parser("verify", help="re-check every file in a manifest")
    v.add_argument("manifest")
    v.set_defaults(func=cmd_verify)

    a = ap.parse_args()
    sys.exit(a.func(a))


if __name__ == "__main__":
    main()
