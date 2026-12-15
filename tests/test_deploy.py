"""The image's only package: the version the tests use is the one the image installs, hash-locked."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _pin(path, name):
    found = re.findall(rf"^{name}==([^\s;\\]+)", (ROOT / path).read_text(), re.M)
    assert len(found) == 1, f"{path}: expected one {name}== line, found {found}"
    return found[0]


def test_cryptography_pin_is_the_same_for_tests_and_image():
    dev = _pin("requirements-dev.txt", "cryptography")
    assert _pin("deploy/requirements.txt", "cryptography") == dev
    assert _pin("deploy/requirements.lock", "cryptography") == dev


def test_every_locked_package_has_hashes_and_the_dockerfile_requires_them():
    entries = re.split(r"\n(?=[a-z])", (ROOT / "deploy/requirements.lock").read_text())
    pins = [e for e in entries if re.match(r"[a-z0-9_.-]+==", e)]
    assert pins and all("--hash=sha256:" in e for e in pins)
    dockerfile = (ROOT / "deploy/Dockerfile").read_text()
    assert "--require-hashes -r /tmp/requirements.lock" in dockerfile
    assert not re.search(r"pip install[^\n]*==", dockerfile)
