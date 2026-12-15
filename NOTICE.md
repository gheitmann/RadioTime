# NOTICE

RadioTime for MediaPortal 1.39 is an unofficial community port of the RadioTime
plugin for MediaPortal (version 0.7.0.0).

## Original project

- Name: RadioTime plugin for MediaPortal (RadioTimePlugin + RadioTimeOpmlApi)
- Source: google-code mirror of the original SVN repository:
  https://github.com/google-code-export/radiotime-plugin-for-mediaportal
  (HEAD ea5fb0a "Stable release")
- Original service: radiotime.com (now tunein.com)
- Licence: no licence file in the repository; all rights remain with the authors.

## Changes made for this port

1. `RadioTimeOpmlApi.csproj` and `RadioTimePlugin.csproj`: `.NET 3.5` projects,
   built with MSBuild against the MediaPortal 1.39 assemblies,
   `GenerateSerializationAssemblies` set to `Off` (sgen.exe is not available
   with the Build Tools and the property made the build fail with MSB3086).
2. `RadioTimePlugin.csproj`: `ProjectReference` to `RadioTimeOpmlApi` replaced by
   a binary `Reference` to the freshly built `RadioTimeOpmlApi.dll`
   (`..\build\x64\RadioTimeOpmlApi.dll`), because the old project reference
   cannot be built as part of a single-project 1.39 build.
3. `RadioTimePlugin/NowPlayingGUI.cs`: `BassAudioEngine` qualified as
   `MediaPortal.MusicPlayer.BASS.BassAudioEngine` (the class moved out of
   `MediaPortal.Player` in MP 1.3+; this handler is not hooked up, it is
   commented out upstream).
4. `RadioTimePlugin/Properties/AssemblyInfo.cs`: `CompatibleVersion` changed
   from `("1.1.7.0")` to `("1.39.0.0", "1.1.7.0")` - otherwise the 1.39
   PluginManager refuses the assembly ("tagged as incompatible with the current
   MediaPortal").
5. New installer package from the upstream `setup/RadioTime.xmp2` via
   `tools/xmp2_to_template.py`, `MpeIndex`, `tools/package.py`: version
   0.7.0.999, dead `Skin`/`DefaultWide`/`GenericSkin` groups dropped (those
   skin targets no longer exist in 1.39), PDB items dropped, MediaPortal
   dependency widened to 1.4.0.0 - 1.999 (warning only).

MediaPortal is a trademark of its respective owners. This port is not affiliated
with or endorsed by the MediaPortal team.
