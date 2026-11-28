# PS MTP Explorer Plus — Russian language, Phase 2

This kit adds a selectable Russian interface while preserving the existing themes, including Glass.

## Files to add to the repository

1. `tools/apply_russian_translation.py` — applies the source changes and creates `russian-source-files.zip`.
2. `.github/workflows/build-ps4.yml` — updated build workflow. It applies the localization, commits the changed source files to the selected branch, builds the production PKG, checks the package, and uploads the PKG plus the source archive.

## Upload steps (Android / GitHub)

1. Open `kiabi-design/PS-MTP-Explorer-Plus` and select branch `phase-2-russian-language`.
2. Upload `tools/apply_russian_translation.py` into the existing `tools` folder.
3. Replace `.github/workflows/build-ps4.yml` with the version from this kit.
4. Commit both files to `phase-2-russian-language`.
5. Open **Actions → Build PS4 PKG → Run workflow**. Select `phase-2-russian-language` in the branch selector and start it.
6. Wait for the workflow to finish. Download the artifact named `PS-MTP-Explorer-Plus-Russian-Phase2`.

The workflow requests `contents: write` so it can commit the localized source files back to the selected branch. If the repository's Actions settings restrict workflow write access, enable read/write access under **Settings → Actions → General → Workflow permissions**.

## What the migration changes

- Adds English / Russian language selection in Settings.
- Saves the language choice in preferences schema v7; existing v1–v6 preferences remain readable and default to English.
- Translates the settings page, common UI labels, progress messages, many dialogs and PS4 notifications.
- Keeps the current theme selection and Glass renderer intact.
- Includes `russian-source-files.zip` in the Actions artifact.

## Important verification note

This kit has been checked against the source blocks fetched from the `phase-2-russian-language` branch. The final compiler, package inspection, and PS4 runtime checks still happen in GitHub Actions and on the console. Do not install a PKG unless the workflow completes successfully.
