# RadioTime 0.7.0.0 — Port-Worksheet (MediaPortal 1.39)

## Quelle

| | |
|---|---|
| Repo | `github.com/google-code-export/radiotime-plugin-for-mediaportal`, HEAD `ea5fb0a` "Stable release" (Google-Code-Spiegel des SVN-Repos) |
| Projekte | `RadioTimePlugin` (0.7.0.0), `RadioTimeOpmlApi` (0.6.7.0), beide .NET 3.5, aus dem 2009er SVN-Checkout (0.2.0.0) fehlte die OPML-API komplett |
| Installer | `setup/RadioTime.xmp2` (alte Schema-Variante mit zusaetzlicher `UniqueFileList` + Icon-Parametern) |

## Buildhuerden und Fixes

1. `error MSB3086: sgen.exe nicht gefunden` in beiden Projekten -> `GenerateSerializationAssemblies=Off`.
2. `ProjectReference` auf `RadioTimeOpmlApi.csproj` (v3.5) bricht im 1.39-Build -> erst `RadioTimeOpmlApi` einzeln gebaut (`build/x64/RadioTimeOpmlApi.dll`, 0 Fehler), dann im Plugin per binaerem `Reference` + HintPath eingebunden.
3. `error CS0246: BassAudioEngine` in `NowPlayingGUI.cs` (Handler ist auskommentiert/ungenutzt) -> Namespace `MediaPortal.MusicPlayer.BASS` (Klasse liegt in 1.39 in Core.dll).
4. Laufzeit x64: `PluginManager: ... is tagged as incompatible with the current MediaPortal` -> `[assembly: CompatibleVersion("1.39.0.0", "1.1.7.0")]` (vorher einstellig `"1.1.7.0"`).
5. `MpeIndex`: `InvalidOperationException / NullReferenceException in FileItem.get_ZipFileName` -> Ursache: `Icon`-Parameter (Value `radiotime_playlogo_100.png`, Datei nicht im Template-Ordner) und `GenericSkinFile`-Gruppe; beides entfernt (DefaultWide/[DEFAULT]-Skin-Ziele existieren in 1.39 nicht), PDB-Eintraege entfernt. Danach 8/9 Eintraege serialisiert.

## Tests

| Lauf | Ergebnis |
|---|---|
| Build x64 / x86 | 0 Fehler, `RadioTimePlugin.dll` 64.512 B AnyCPU, `RadioTimeOpmlApi.dll` 229.376 B AnyCPU |
| x64 Client | `RadioTimePlugin.dll file version: 0.7.0.0`, `End loading` 175,6 ms, keine Fehler |
| x86 Client | `RadioTimePlugin.dll file version: 0.7.0.0`, `End loading` 169,6 ms, keine Fehler |
| Paketinstall x64 | 18 Dateien geschrieben, danach erneut geladen (175,6 ms, keine Fehler) |

Nicht geprueft: die Live-Abfragen an den RadioTime-OPML-Dienst von 2011 (Legacy-Endpunkt von tunein.com).

## Paket

`tools/xmp2_to_template.py` (Version 0.7.0.999, MP-Dependency 1.4.0.0-1.999 WarnOnly, Skin-/GenericSkin-Gruppen + PDBs raus,
Lokals relative zu `packaging/`: `..\build\x64\RadioTime*.dll`, `..\setup\language\RadioTime\*`, `..\setup\settings\extension_settings.xml`),
MpeIndex `installable=8`, `package.py` -> 9 Dateien, 108.817 B, SHA-256 `16876077ef82e61b33e8b7bd5c8d647bd42b7b8809fae6a0edce362d26a4f7c0`.
