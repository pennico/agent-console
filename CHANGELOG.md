# Changelog

All notable changes are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

- **Hash-locked container package**: the image installs `cryptography` from
  `deploy/requirements.lock` with `pip install --require-hashes`; copy that
  file next to the Dockerfile when you install or update
  (docs/INSTALL.md). The update rebuilds with `--pull`. Dependabot watches
  the GitHub Actions; CONTRIBUTING.md says how to bump the lock and the base
  image.
- **The agent loop is optional**: a config without a `[runner]` section has no
  agent loop. The collector then writes `"agent_runner": null` and never reads
  the runner's folders or container; the page leaves out the runner section,
  workers, overseer, Telegram bridge, agent-memory, the Roles view and the
  loop's schedules; the loop's actions (`overseer-now`, `pause`, `resume`,
  `stop-session`, `role-model`, `backend`) answer "not configured" and the
  runner container is no longer a restart/stop/start target. Configs that
  have the section work as before. The host action runner is unchanged.
- Host cron jobs moved from `agent_runner.cron` to a top-level `cron` in
  `status.json` (the page still reads the old place), and a cron job's
  schedule controls now also show in the Schedules view when it belongs to
  no project worker.
- **Your own commands in the console terminal**: `[terminal.commands.<name>]` in
  the config (fixed argv steps, an optional read-only `preview` shown before
  the y/N question, `notes`). Open one with `?arg=run&arg=<name>`, for example
  from a dashboard button. Malformed entries are ignored; nothing from the URL
  reaches a command.
- **The console terminal works through Tailscale Serve**: the shipped unit no
  longer passes `--auth-header Tailscale-User-Login` to ttyd. Serve does not
  send that header on the websocket upgrade, so ttyd refused every session
  ("Press ⏎ to Reconnect"). See SECURITY.md for what protects the terminal now.
- **The Telegram bridge can run in its own container**: `[runner] bridge_container`
  (and `bridge_state` for its state file) makes the console read that container
  for the bridge's status, place and log command, instead of a process inside
  the runner.
- **job-bot without a mail monitor or Telegram chat**: `[jobbot] mail_monitor =
  false` and `chat = false` leave those parts out of the Agents and Schedules
  views. `[jobbot] last_run_file` gives the last run time when the container log
  no longer has it (a recreated container starts with an empty log).
- **Overwatch "last run" shows again**: read from `systemctl list-timers`
  (microseconds); `systemctl show` prints it as a local date, which read as no run.
- The bridge "drains the notification spool" (wording left from ntfy).

- **Touch ID / Face ID still unlocks after five wrong passwords**: the
  ten-minute lockout now holds back only the password, and a refused passkey
  does not count towards it (the same in media-library and the finance
  console). Parallel wrong passwords can no longer get past five checks.
- **Unlocking here unlocks the other consoles on this host** that read the
  same password file (media-library, for one): the unlock also sets a signed
  cookie they accept, and Lock clears it. This console never takes that cookie
  for its own actions: only its own unlock opens them.

## [0.2.0] - 2026-10-25

- **New layout, after media-library.**
  - A shaded header with search, unlock, Ask Claude and Account.
  - A hideable left pane with the view switch (Agents | Schedules |
    Connections), the Agents modes, and the groups with counts.
  - A toolbar with status chips (All, Running, Needs a look, Off), a filter
    box and a Cards | List switch.
  - Items as cards or a list.
  - A detail pane on the right that becomes a bottom sheet on phones;
    Escape or ✕ closes it.
  - The warm palette in light and dark mode.

## [0.1.0] - 2026-10-24

First release.

- **Agents view**, with two modes.
  - *By location*: containers, project workers, overseer, Telegram bridge,
    memory service, job bot, Claude Code Remote Control and chats, review
    timers.
  - *Roles*: a projects × roles grid and a list of the roles, with a
    "Model for this role" control.
- **Schedules view**: a 7-day timeline and a list grouped by cadence, with
  change and stop controls for worker ticks, GitHub Actions crons, host cron
  jobs, systemd timers and the job bot.
- **Connections view**: credentials and services from the private catalog,
  plus every Infisical folder with its key names and render state.
- **Lifecycle**: a "new" tag for things first seen this week, a
  Decommissioned group for things that are off, and a History group for
  removed things (`ledger.json`).
- **Search** across all views, including Infisical key names. Hover hints
  for models, cadences, connections and status. Clickable header counts.
- **Ask Claude** button: copies your question plus the selected item's
  context and opens Claude (no server-side chat).
- **Account** box: login, session, passkeys, host facts (OS, uptime, load,
  memory, disks, containers), version and your links.
- **Actions** through a host runner with a fixed allow-list:
  - restart, stop or start a container;
  - pause or resume a worker, or stop its current session;
  - run the overseer now;
  - switch the backend mode, or pin a model per role;
  - change the job bot's run time or mail interval;
  - reschedule, pause or resume a host cron job;
  - re-render the Infisical templates.
- **Console terminal** (ttyd + `term.py`) for changes that need sudo:
  - run a review timer now;
  - turn a timer on or off;
  - change a timer's calendar;
  - accept the current security state.
- **Unlock** with a password (scrypt) or a passkey (Touch ID / Face ID).
  Sessions last 30 minutes; five failures block unlocking for 10 minutes.
  Every action is audited.
- **Site specifics** (paths, names, descriptions, links, connections) come
  from `console.toml` and `catalog.json`; the code carries none.
- **Tests:**
  - runner allow-list;
  - web side as real processes;
  - passkeys with a software authenticator;
  - console terminal;
  - collector on a fake server, including a check that no secret value
    leaks;
  - page smoke test.
- **CI:** lint, tests on Python 3.11 and 3.13, image build, and a scan for
  private patterns. Tagged releases are drafted by a workflow.

[0.1.0]: https://github.com/pennico/agent-console/releases/tag/v0.1.0
