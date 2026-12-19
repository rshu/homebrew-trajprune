# TrajPrune for Homebrew

[TrajPrune](https://github.com/rshu/TrajPrune) inspects, filters, and safely prunes local coding-agent sessions across OpenCode (1.x & 2.x), Claude Code, and Codex.

## Install

Register the tap once, trust the formula on Homebrew 6 or later, then install:

```sh
brew tap rshu/trajprune
brew trust --formula rshu/trajprune/trajprune
brew install trajprune
```

The tap and [formula trust](https://docs.brew.sh/Tap-Trust) are one-time setup.
On older Homebrew versions, skip the `brew trust` command.

## Run

```sh
trajprune
```

Open the local URL printed in your terminal (`http://127.0.0.1:4317`). To explore with synthetic demo data:

```sh
trajprune --demo
```

## Upgrade

```sh
brew update
brew upgrade trajprune
```

## Maintaining the formula

1. Publish a `vX.Y.Z` GitHub Release in [`rshu/TrajPrune`](https://github.com/rshu/TrajPrune/releases).
2. Run [Update formula](https://github.com/rshu/homebrew-trajprune/actions/workflows/update.yml) with `version: X.Y.Z` (or configure `HOMEBREW_TAP_TOKEN` on `rshu/TrajPrune` to dispatch it automatically).
3. Review the prepared branch and passing [Test formula](https://github.com/rshu/homebrew-trajprune/actions/workflows/test.yml) workflow, then merge into `main`.

To generate and test an update locally:

```sh
python3 .github/scripts/update_formula.py --version X.Y.Z
brew style Formula/trajprune.rb
brew install --build-from-source trajprune
brew test trajprune
brew audit --strict --online trajprune
```
