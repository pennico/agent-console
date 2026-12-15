# Contributing

Thanks for your interest in improving agent-console. Please read the
[Code of Conduct](CODE_OF_CONDUCT.md) first.

## Ground rules

- **The runner's allow-list is the trust boundary.** A new action needs a
  fixed target list, a strict value pattern, a fixed argument list (never a
  shell), and tests showing that bad targets and values are refused.
- **Names, never values.** Nothing that reads `.env` files, templates or
  logs may put a secret value into `status.json`, the audit log or the page.
  `tests/test_collector.py` plants values and checks that none leak; extend
  it when you read a new source.
- **No site specifics in the code.** Paths, names, descriptions and links
  belong in `console.toml` or `catalog.json`. CI runs
  `scripts/scan-private.sh` on the tree and on the new commits (messages,
  added lines; author and committer must be GitHub noreply addresses).
- **Standard library only** on the host. The container adds `cryptography`
  for passkeys, installed from `deploy/requirements.lock` with
  `--require-hashes`.
- **One file for the page.** `console/index.html` has no build step and
  makes no external requests.

## Development

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q                       # needs node for the page smoke tests
ruff check .
scripts/scan-private.sh
scripts/scan-private.sh --history origin/main..HEAD   # your commits: messages, added lines, noreply identities
```

CI runs the scan, ruff, the tests on Python 3.11 and 3.13, and an image
build; it must be green before a PR can merge.

## Dependencies and the image

- **cryptography** (the container's only package): change the version in
  `deploy/requirements.txt` and `requirements-dev.txt` together, then
  regenerate the hash lock from `deploy/`:
  `uv pip compile requirements.txt --generate-hashes --universal
  --python-version 3.13 -o requirements.lock`. Check it in a fresh venv
  (`pip install --require-hashes -r deploy/requirements.lock`) and let CI's
  image build confirm the Alpine wheels.
- **Base image** (`python:3.13-alpine` in `deploy/Dockerfile`): pinned by
  tag, so a rebuild with `docker compose build --pull` takes its newest
  patch image; moving to a new Python minor is a change to that `FROM`
  line, with the tests run on that version.
- **GitHub Actions** are pinned by commit SHA (the tag in a comment);
  Dependabot proposes updates monthly (`.github/dependabot.yml`).

## Pull requests

1. Fork, create a branch, and make your change with a minimal diff.
2. Add or update tests for the behavior you changed.
3. Open a PR against `main` describing what changed and how you tested it.
   Say explicitly if it changes what an action may do.
