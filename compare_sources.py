"""Compare Lean source text in two public releases. Python 3.10+ and Git."""
import hashlib
import re
import subprocess
import sys
import tarfile
from collections import Counter
from pathlib import Path

# The gln README revision contains the same Lean files as the original release.
REV = "9924a353b78b2920c20fdf585ae0e302d6206451"
IMPORT = re.compile(r"(?m)^[ \t]*(?:public[ \t]+)?import[ \t]+[^\n]*\n?")
WORD = re.compile(r"[^\W\d][\w']*")
FOLDERS = ("AbcConjecture", "ZilberPink", "Reciprocity", "Functoriality")


def fingerprint(data):
    # A text comparison, not a Lean parser. Preserve repeated-word patterns,
    # punctuation, numbers, line breaks and indentation inside each body.
    body = IMPORT.sub("", data.decode("utf-8")).strip()
    if len(body.splitlines()) < 30:
        return None
    names = {}
    def rename(match):
        return names.setdefault(match[0], f"@{len(names)}@")
    return hashlib.sha256(WORD.sub(rename, body).encode()).digest()


def members(stream):
    with tarfile.open(fileobj=stream, mode="r|*", bufsize=1024*1024) as archive:
        for item in archive:
            if item.isfile() and item.name.endswith(".lean"):
                yield item.name, archive.extractfile(item).read()


def main(gln, originals):
    before = {}
    parts = (originals / "tarballs.sha256").read_text().splitlines()
    if len(parts) != 14:
        raise ValueError("Expected all 14 archives")
    for line in parts:
        expected, name = line.split()
        path = originals / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Checksum mismatch for {name}")
        with path.open("rb") as stream:
            for source, data in members(stream):
                key = fingerprint(data)
                if key:
                    before.setdefault(key, (name, source))
    checked, matched = Counter(), Counter()
    example = {}
    cmd = ["git", "-C", gln, "archive", REV, "--", *FOLDERS]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        for source, data in members(proc.stdout):
            folder = source.split("/")[0]
            key = fingerprint(data)
            if key:
                checked[folder] += 1
                if key in before:
                    matched[folder] += 1
                    example.setdefault(folder, (source, *before[key]))
        proc.stdout.read()
        if proc.wait():
            raise RuntimeError("git archive failed")
    for folder in FOLDERS:
        print(folder, matched[folder], "of", checked[folder], example.get(folder, ""))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 compare_sources.py GLN_REPO ORIGINAL_ARCHIVE_DIR")
    main(Path(sys.argv[1]), Path(sys.argv[2]))
