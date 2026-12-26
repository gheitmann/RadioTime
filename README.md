# RadioTime for MediaPortal 1.39

RadioTime (now TuneIn) lets you browse and play online radio stations from
radiotime.com/tunein.com inside MediaPortal (window plugin with presets and a
mini guide, 6 UI languages).

This repository is an **unofficial MediaPortal 1.39 port** of the RadioTime
plugin 0.7.0.0 (original: `google-code-export/radiotime-plugin-for-mediaportal`,
HEAD `ea5fb0a` "Stable release").

## Version and package

| Item | Value |
|---|---|
| Version | **0.7.2.0** (plugin binary 0.7.0.0) |
| Package | `dist/RadioTime-0.7.2.0-MP139.mpe1` - 9 payload files |
| Files | `%Plugins%\Windows\RadioTimePlugin.dll` (64,512 B), `RadioTimeOpmlApi.dll` (229,376 B, both AnyCPU) |
| Languages | `%Language%\RadioTime\{en-US,de,fr,da,nl,ru}.xml` |
| Settings | `%Settings%\extension_settings.xml` (template) |
| Skins | None in the package: the maintained MediaPortal 1.39 skins carry the RadioTime layouts and media |

## Port changes

- `GenerateSerializationAssemblies=Off` in both projects (sgen.exe missing in
  Build Tools -> `error MSB3086`).
- `RadioTimePlugin.csproj`: old `ProjectReference` to `RadioTimeOpmlApi` replaced
  by a binary `Reference` to the built `RadioTimeOpmlApi.dll`.
- `NowPlayingGUI.cs`: `BassAudioEngine` -> `MediaPortal.MusicPlayer.BASS.BassAudioEngine`.
- `AssemblyInfo.cs`: `CompatibleVersion("1.39.0.0", "1.1.7.0")` (with the old
  single-argument attribute 1.39 rejects the plugin as incompatible).
- Package 0.7.2.0 ships only the plugin payload: the bundled `Skins/` tree
  (26 per-skin RadioTime layouts and media, 156 files) and its generator were
  removed; the maintained skins own the layouts.
- Installer package re-built from `setup/RadioTime.xmp2`: version 0.7.0.999,
  obsolete `Skin`/`GenericSkin` groups (`%Skin%\DefaultWide`, `%Skin%\[DEFAULT]`)
  and PDB items dropped, MediaPortal dependency 1.4.0.0 - 1.999 (warning only).

## Verification

| Check | Result |
|---|---|
| Build x64 / x86 (MSBuild, Build Tools 18) | 0 errors (6/8 warnings) - `RadioTimeOpmlApi.dll` 0.6.7.0, `RadioTimePlugin.dll` 0.7.0.0, both AnyCPU |
| Client x64 | `RadioTimePlugin.dll file version: 0.7.0.0`, loaded without errors (`End loading` 175 ms) |
| Client x86 | same, loaded without errors (170 ms) |
| Package install (x64) | 18 files written; plugin loads from the package |

Not verified: the live radiotime/tunein directory calls (the plugin targets the
old RadioTime OPML API from 2011; whether tunein.com still answers that legacy
endpoint was not checked).

Origin and licence: see `NOTICE.md`.

## Skins

The package ships only the plugin payload and no `%Skin%` files. The maintained
MediaPortal 1.39 skins carry this plugin's layouts and media.

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (RadioTime, x64, 1920x1080, seeded test data):

| Skin | View | Screenshot |
| --- | --- | --- |
| Apollo | Interaction state | ![RadioTime - Apollo - Interaction state](docs/screenshots/x64-Apollo-interact-02.png) |
| Apollo | Main window | ![RadioTime - Apollo - Main window](docs/screenshots/x64-Apollo-main-01.png) |
| Ares | Interaction state | ![RadioTime - Ares - Interaction state](docs/screenshots/x64-Ares-interact-02.png) |
| Ares | Main window | ![RadioTime - Ares - Main window](docs/screenshots/x64-Ares-main-01.png) |
