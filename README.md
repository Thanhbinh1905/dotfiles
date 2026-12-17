# dotfiles

My Linux workstation, managed with Nix flakes and Home Manager.

## Apply

```sh
./bootstrap.sh
```

That links this repo to `~/.dotfiles` and switches to the generation described by
`home.nix`. Re-run it after changing a package list or a `dconf` key. To check a
change builds without touching the machine:

```sh
./bootstrap.sh --check
```

To reset just the desktop appearance - after GNOME Settings or another tool has
moved something - without building a generation:

```sh
./bootstrap.sh --appearance
```

## What is managed

`home.nix` is the whole configuration, with the `dconf` keys split into
`appearance.nix`. It does two different things.

Nix manages the desktop appearance, native Telegram, and Vietnamese input:
MacTahoe dark theme, WhiteSur icons and cursors, the GNOME User Themes extension,
dash-to-dock geometry, dark colour scheme, Fcitx5-Unikey, and oh-my-zsh with the
dracula prompt. Change `home.nix` or `appearance.nix`, then run `./bootstrap.sh`.

`appearance.nix` holds every `dconf` key exactly once. `home.nix` feeds it to
`dconf.settings`, and `flake.nix` renders the same attrset into the standalone
`./bootstrap.sh --appearance` using Home Manager's own serializer, so the two
cannot drift.

**Live wallpaper startup** - the optional `liveWallpaper` feature links a GNOME
autostart entry for Hidamari. Install the system Flatpak separately with
`flatpak install --system flathub io.github.jeffshee.Hidamari`. The selected video
and runtime configuration stay in the user's Flatpak data, outside this public repo.

**Symlinked out of the store** - every config file under `home/`, pointed at
through `~/.dotfiles` with `mkOutOfStoreSymlink`. The file in this repo *is* the
live config: edit `home/.zshrc` or `home/.config/nvim/` and the change is
already in effect. No rebuild.

Managed this way: zsh, ghostty, neovim, herdr, Fcitx5 profile files, VS Code
`settings.json`, and the agent settings for Claude and Pi.

### Vietnamese input

The `inputMethod` feature installs Fcitx5 with the Unikey addon. Home Manager
starts Fcitx through GNOME's `org.freedesktop.IBus.session.GNOME` unit. A
`Hidden=true` desktop entry suppresses the package's separate autostart. GNOME
uses Fcitx's IBus-protocol frontend on Wayland; its source remains the US XKB
keyboard while Fcitx manages Unikey. GTK input-module variables stay unset, so
GTK Wayland apps use GNOME's native input path. Qt keeps `QT_IM_MODULE=ibus`
and uses Fcitx's IBus-protocol frontend. SDL and XIM use Fcitx; GLFW uses IBus.
The Nix Qt plugin path is not injected into distro or sandboxed runtimes.

The IBus daemon and Bamboo engine are no longer managed. The Nix IBus output is
retained only for `org.freedesktop.portal.IBus`, used by sandboxed clients such
as the Telegram Snap through `IBUS_USE_PORTAL=1`. This keeps the existing Qt
IBus module and portal route instead of requiring the Nix Fcitx Qt plugin in the
Snap. The native Telegram package is independent and does not alter the Snap,
its data, or AppArmor policy. Do not purge the distribution's IBus packages;
GNOME and applications may depend on their libraries or compatibility services.

### Pi's proxy provider

`home/.pi/agent/models.json` overrides Pi's `openai` provider: it routes through
9router on this machine's Tailscale IP and turns off the explicit prompt-cache
mode the Codex backend rejects, which is what makes compaction and summarization
work through the proxy. Pi reads only `models.json`; a `models.jsonc` next to it
is ignored.

The proxy key is not in this repo and must never be - the repo is public. The
managed file resolves it at runtime with Pi's documented `!command` syntax, from
`~/.pi/agent/9router.local` (mode `0600`, never copied into the Nix store).
Create the key in the 9router dashboard. If the file is missing, `./bootstrap.sh`
warns and continues, and Pi then fails with
`Failed to resolve API key for provider "openai" from shell command: cat ...`
rather than going quietly unauthenticated. Writing the key into that file is the
only manual step.

### Application-owned runtime state

One managed file is also written by its own application, through the symlink
and straight into this working tree.

Pi records the changelog version it has shown into `home/.pi/agent/settings.json`.
That value changes with every Pi release, so `./bootstrap.sh` installs a local
Git clean filter (`scripts/normalize-pi-settings.py`) that drops the field before
Git compares the file. `git diff` is empty and there is never anything to commit;
`git status` marks the path until the next `git add`, which stages nothing.
Deliberate preference edits still show up as ordinary diffs. The filter is
registered `required`, so if the script ever goes missing Git refuses the
operation instead of quietly letting the churn back in. It lives in
`.git/config`, so a fresh clone has it only after the first `./bootstrap.sh`;
`./bootstrap.sh --check` stays side-effect free and installs nothing.

### Topgrade

Topgrade is installed by Nix and its configuration is linked from
`home/.config/topgrade.toml`. It updates Nix, Home Manager, the distribution's
system package manager, and the configured repositories at
`/home/thanhbinh/firstmate` and `/home/thanhbinh/data/Personal`.

The npm step is deliberately excluded. It would update the nvm globals that
provide Claude, Codex, Pi, and the `-axi` tools, and an unattended breaking
update could interrupt work in flight. Remove the `node` entry from `disable`
in `home/.config/topgrade.toml` deliberately when you want Topgrade to manage
them.

Check what would run, then run the updates:

```sh
topgrade --dry-run
topgrade
```

### The global agent policy

`home/AGENTS.md` is one policy file, linked into all three agents' global memory:

| Agent | Global memory path |
| --- | --- |
| Claude Code | `~/.claude/CLAUDE.md` |
| Codex | `~/.codex/AGENTS.md` |
| Pi | `~/.pi/agent/AGENTS.md` |

Edit `home/AGENTS.md` and all three see it on their next run. Keep it
project-agnostic - per-repository rules belong in that repository's own
`AGENTS.md`.

Note it is linked directly, not through a `CLAUDE.md` containing `@AGENTS.md`:
that import resolves relative to `~/.claude/`, so it would look for
`~/.claude/AGENTS.md`, which nothing creates.

### Own skills

`home/.agents/skills/<name>/` holds skills written for this workstation. Each
one is linked to `~/.agents/skills/<name>` (Codex, Pi) and
`~/.claude/skills/<name>` (Claude Code) by its own pair of lines in `home.nix`.
Other skills installed with `npx skills` stay unmanaged in the same folders.

| Skill | What |
| --- | --- |
| `axi` | AXI principles and scaffolding for building agent-ergonomic CLI tools. |
| `business-spec` | Business specification (TÀI LIỆU ĐẶC TẢ) as .docx and Markdown from one template. |
| `vision` | Evidence-based project vision skill, vendored unchanged from `kunchenguid/vision` at `acf4d656188e55ce9633774e4d0c848e9ae49a02`. |

## What is deliberately not managed

`~/.codex/config.toml`. Codex writes back into it: 29 per-project
`trust_level` entries, four `[mcp_servers]` blocks and hook trust hashes on this
machine. Linking it means every switch replaces that state with whatever the
repo happens to hold, and it would put a machine-specific trust list into git.
Codex owns that file. `~/.claude/settings.json` and `~/.pi/agent/settings.json`
are linked despite also being written back to, because what they write is
preferences rather than trust decisions. Git filters hide only the known
application-generated runtime fields; deliberate preference changes remain
reviewable.

`~/.config/opencode/AGENTS.md` is left alone too. Tools such as CodeGraph and
nodeterm inject marked blocks into it, and linking it would both write those
blocks into this repo and leak them into the policy Claude, Codex and Pi share.
opencode therefore does not get the global policy.


The agent CLIs themselves (`claude`, `codex`, `pi`) and the Node toolchain.
They self-update with `npm install -g`, which needs a writable prefix, and the
Nix store is read-only. They live under nvm, and `home/.zshrc` orders PATH so
nvm wins over the Nix profile. VS Code is installed by hand; only its
`settings.json` is linked.

Also unmanaged: application-owned runtime files not listed above, plus all
credentials, sessions and caches.

## Layout

| Path | What |
| --- | --- |
| `flake.nix` | Entry point. Holds the only copy of `username`. |
| `home.nix` | The entire Home Manager configuration. |
| `appearance.nix` | Every `dconf` key, once. Read by `home.nix` and by `--appearance`. |
| `bootstrap.sh` | Links `~/.dotfiles`, then switches. |
| `home/` | The real config files, symlinked into place. |
| `scripts/normalize-pi-settings.py` | Git clean filter that drops Pi's changelog bookkeeping. |
| `AGENTS.md` | Agent policy for working on this repo. |
