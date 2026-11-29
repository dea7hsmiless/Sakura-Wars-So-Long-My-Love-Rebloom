# Rebloom 0.2 — release notes

**2026-11-27** — Windows x64, Linux x86-64, Android arm64, iOS arm64 — Sakura Wars V: So Long, My Love

Second release. The 0.1 build runs the game; 0.2 makes it installable, sharper, and playable on
hardware it previously refused to start on.

## Highlights

- **Runs on older processors.** The Windows and Linux builds are no longer compiled with AVX2, which
  older CPUs do not have: such a machine used to stop at the first AVX2 instruction. The reproduced
  binaries contain no AVX2-only instructions, and the arithmetic is unchanged. A rebuild on a newer
  machine can ask for AVX2 again with `PS2_AVX2=1` for slightly faster vector work.
- **PCSX2 texture packs.** Point the launcher at a PCSX2 pack (`.dds` files) and the 4x art is used
  in game. Archives (`.zip`, `.7z`, `.rar`) install directly; there is a **Textures** page and a
  pack card that reports how much of the art is upscaled. Verified on a real pack: 50,461
  replacements indexed, live 4x loads during play. Installing a big pack now shows a progress window
  and leaves the launcher responsive; it used to freeze for the length of the copy.
- **Keyboard rebinding works like a modern game.** Click a key, the row says *Press a key...
  (Esc cancels)*, and the next key is bound. No dialog to open and close.
- **`chdunpack.exe` ships with the launcher.** Importing a `.chd` unpacks it with the tool beside
  the launcher, so the format most PS2 backups come in needs no other program.
- **RecompLauncher support.** A `recomplauncher.json` at the top of the release gives Easy Setup:
  the player picks their disc, it is checked by serial, and the game starts with no launcher
  window. Disc 2 is optional. Saves and logs are named so the launcher can back them up, and the
  display settings (resolution, 2D filter, picture look, aspect, deinterlace) appear on the game's
  page in RecompLauncher instead of only inside the game's own launcher.
- **Colour-accurate frames.** The IPU's YUV conversion is done eight pixels at a time with integer
  arithmetic, checked against the plain version for identical output.

## Fixed

- **Missing texture on some cards.** Draw paths gated only on the legacy texture switch ignored
  PCSX2 packs; four paths now also accept the pack.
- **The launcher froze while installing a texture pack.** A large pack is tens of thousands of files,
  and the copy ran on the window's own thread, so the launcher stopped responding for minutes with no
  sign of progress. The copy now runs in the background behind a progress window that names the stage
  and counts the files.
- **Android could not draw at all.** The graphics device was set up with Vulkan's bare-minimum
  four storage buffers per shader stage, while the draw program binds seven, so every pipeline
  was invalid and the game aborted a few frames in. It now asks for what the device actually
  offers. This is the same fix Apple already needed. The PlayStation 2 boot screen and the
  game's own middleware have since been seen running on Android with this build.

## Known

- 2x/3x picture scaling still shows slightly jagged edges on diagonals. Being worked on.
- A trail can still appear across some scene fades at 2x/3x. Reported, not yet reproduced here.
- Ultra-wide is a stretch, not a wider field of view.
- Android is a debug-signed sideload; iOS is unsigned and needs your own signing. Android has been
  run on an emulator with the host GPU; it has not yet been played on a phone.
- The HD texture pack is not bundled. It is a separate download you install through the launcher.

## Install

**Windows** — extract the zip anywhere and run `Rebloom Launcher.exe`. Then **Install** and pick
your disc image (`.iso` or `.chd`).

**Linux** — run the AppImage (mark it executable first), or extract the tar.gz. Both keep discs,
saves and settings in `~/.local/share/rebloom`.

**Android** — sideload the APK, open **Rebloom**, **Import disc...**, then **Play**. Android 9+
arm64 with a Vulkan GPU.

**iOS** — build with `mobile/ios/build_ios.py`, sign the IPA with your own certificate, install it,
and import Disc 1 through the Files picker.

## Updating

**Copy the new files over the old folder. Do not delete the folder first.**

Saves live in `game\data\` - the memory card and the quick-save states - together with your
`discs\`, `textures\` and settings. An update replaces the program (`SakuraWarsV.exe`) and the DLLs
beside it and leaves everything else alone, so copying the new release over the top keeps all of it.
Deleting the old folder first takes your saves with it, and nothing can bring them back.

On Android, install over 0.1 directly: 0.2 is signed with the same key, so the update is accepted
and your discs, saves and texture packs stay where they are. Do not uninstall first.
