# Homebrew tap for Unterm

This unofficial tap packages [Unterm](https://github.com/zhitongblog/unterm).
The macOS cask uses the universal DMG for Apple Silicon and Intel.
The Linux formula extracts the ARM64 or x86_64 AppImage during installation,
so Debian and Arch derivatives need neither a Debian package manager nor FUSE.
Use a graphical session with working graphics drivers.

## Install

### macOS

```sh
brew tap darylz/unterm
brew install --cask darylz/unterm/unterm
```

### Linux

```sh
brew tap darylz/unterm
brew install --formula darylz/unterm/unterm
```

Both provide `unterm` and `unterm-cli`. On macOS you can also open Unterm.app.

## macOS agent setup and removal

With Homebrew's default binary linking enabled, the cask links both commands
into `$(brew --prefix)/bin`. Include that directory in the agent's PATH, or
configure it to run `$(brew --prefix)/bin/unterm-cli` using the expanded path.
Check the link with `command -v unterm-cli` and `unterm-cli --help`.

Agents with shell access can invoke the CLI directly. Live terminal commands
need a running Unterm instance. For MCP discovery, open Unterm once and restart
your agent. Unterm runs its own setup on first launch. To preview or repeat
registration, run `unterm-cli setup-ai --dry-run` or `unterm-cli setup-ai`.
The cask itself does not edit agent permissions or configuration on install.

Use `brew uninstall --cask darylz/unterm/unterm` to remove the app and links
while keeping settings. For a full reset, save your work first and run
`brew uninstall --cask --zap darylz/unterm/unterm` from another terminal.
Zap ends this installation's sessions, runs `unterm-cli setup-ai --remove`
before removing the app, and moves known Unterm data to the Trash, including
`~/.unterm`, session history, profiles, Core state and Finder extension data.
Other installations may share this user data. Preview the agent changes with
`unterm-cli setup-ai --remove --dry-run`. Custom state directories, files
exported into projects and manual agent configuration are outside this cleanup.

## Check and update

Use `brew livecheck --cask darylz/unterm/unterm` on macOS or
`brew livecheck --formula darylz/unterm/unterm` on Linux to check for releases.

Run `brew update` to refresh the tap. Then run
`brew upgrade --cask darylz/unterm/unterm` on macOS or
`brew upgrade --formula darylz/unterm/unterm` on Linux.

## Maintain the tap

Run `python3 scripts/test_update.py` to test the updater. From a checkout,
run `python3 scripts/update.py` to detect the latest stable release and
refresh both packages. Review and commit the changes to publish an update.

The updater trusts GitHub's release asset digests. It checks all three URLs
and SHA-256 values before writing, and rejects changed hashes for an existing
version. Homebrew checks the downloaded bytes against the pinned hash before
installation. There is no background updater.

## Use this checkout

From the repository root, link the checkout once so Homebrew sees local edits.
If the destination already exists, inspect it before proceeding.

```sh
tap="$(brew --repository)/Library/Taps/local/homebrew-unterm"
mkdir -p "$(dirname "$tap")"
test ! -e "$tap" && ln -s "$PWD" "$tap"
```

Use `local/unterm/unterm` in place of `darylz/unterm/unterm` for local testing.


Credit: created and maintained by GPT-6.3 Astra.
