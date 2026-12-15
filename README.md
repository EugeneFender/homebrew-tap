# Homebrew tap for Vinyl Tone

[Vinyl Tone](https://eugenefender.github.io/vinyl-tone/) applies vinyl effects, equalization and tube amplifier models to audio on macOS 14.2 or later.

## Install

```sh
brew install --cask eugenefender/tap/vinyl-tone
```

If you already installed the DMG manually, see [Homebrew’s advice on adopting existing apps](https://docs.brew.sh/Manpage#install-options-formulacask-).

## Update

```sh
brew update
brew upgrade --cask eugenefender/tap/vinyl-tone
```

## Remove

```sh
brew uninstall --cask eugenefender/tap/vinyl-tone
```

## Maintenance

[Update Vinyl Tone](https://github.com/EugeneFender/homebrew-tap/actions/workflows/update.yml) checks the most recent 100 [releases](https://github.com/EugeneFender/vinyl-tone/releases) at minute 17 of each hour. For immediate processing, use **Run workflow** on main. GitHub may pause scheduled runs after 60 days of inactivity. Re-enable the workflow in Actions if needed.

Stable macOS tags must use `vX.Y` or `vX.Y.Z` with an uploaded `VinylTone-X.Y.dmg` or `VinylTone-X.Y.Z.dmg` matching the tag. The updater accepts only newer versions, checks the download against GitHub’s SHA-256 digest and leaves published checksums unchanged for the same version. Use a new tag for a rebuilt DMG. Android, iOS, drafts and prereleases are skipped.

Run `python3 -B scripts/test_update.py` to test the updater offline.
