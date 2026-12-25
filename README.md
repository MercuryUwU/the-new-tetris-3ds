# The New Tetris for 3DS

> **Version 1.0.** Plays on a New 2DS / New 3DS, with sound, quick saves and a choice of screen size.

The N64 game, recompiled to run directly on the New 3DS. It is not an emulator.

![cover](images/cover.png)

![screenshots](images/screenshots.png)

## Support

Donations are very much appreciated, but never required: ☕ [ko-fi.com/mercuryuwu](https://ko-fi.com/mercuryuwu)

## Download

- [Download 1.0 from Releases](../../releases/latest), or [directly from this repo](downloads/NewTetris-3DS-v1.0.zip): `.cia` for FBI and `.3dsx` for the Homebrew Launcher.

**No ROM is included.** You need your own copy: The New Tetris (USA), `.z64`, 12 MB, sha1 `83fff25e82181a6993f28c91b9eeb8430396838b`.

## Install

Your New 3DS, New 3DS XL or New 2DS XL needs custom firmware (Luma3DS).
1. Unzip the download and copy the `3ds` folder to the root of your SD card.
2. Put your ROM (any file name) in `/3ds/NewTetris/`.
3. Install `NewTetris3DS.cia` with FBI, or start `NewTetris3DS.3dsx` from the Homebrew Launcher.

## Controls

| 3DS | Game |
|---|---|
| D-Pad left / right | Move the piece |
| D-Pad down / up | Fall faster / drop |
| A / B | Turn the piece |
| L | Hold a piece |
| START | Pause |
| X / Y / ZR | C-Up / C-Left / C-Right |
| R / ZL | R / Z |
| SELECT | All options |

## Bottom screen

- **Save / Load:** quick saves in three slots. A quick save from another version does not load.
- **Screen size:** *4:3* is the original shape, *Wide* is a little wider, and *Stretch* fills the whole top screen. The choice is remembered.
- **SELECT:** sound, brightness, frame rate and controls.

The game's own saves carry over between versions.

## Good to know

- Tested on a real New 2DS and in an emulator, mostly in one-player Marathon. The other modes and multiplayer are not fully tested.
- The dark strip at the bottom right of the match screen is in the game's own picture. A TV hid it.

## Report a bug

Open a [bug report](../../issues/new?template=bug_report.yml) with your 3DS model, the app version, `/3ds/NewTetris/log.txt` and a photo of the screen.

## Build it yourself

See [source/BUILD.txt](source/BUILD.txt). It needs your own ROM. Code made from the ROM is not in this repository.

## Files in the download

| File | Size | SHA-256 |
|---|---|---|
| `NewTetris3DS.cia` | 2,270,656 bytes | `0cc8200d0a9b76daceb85fca35b8ce770ff91e6caa3255efd9294853dcaccf60` |
| `3ds/NewTetris/NewTetris3DS.3dsx` | 3,829,136 bytes | `c4189ea49a3469badf98e5dbd30a9102246736a8ed3a91fa43b52af7834b3af6` |

## More 3DS ports

- [Beetle Adventure Racing! (N64)](https://github.com/MercuryUwU/beetle-adventure-racing-3ds)
- [Ogre Battle 64: Person of Lordly Caliber (N64)](https://github.com/MercuryUwU/ogre-battle-64-3ds)
- [Quest 64 (N64)](https://github.com/MercuryUwU/quest-64-3ds)
- [Blast Corps (N64)](https://github.com/MercuryUwU/blast-corps-3ds)
- [Hybrid Heaven (N64)](https://github.com/MercuryUwU/hybrid-heaven-3ds)
- [Chase H.Q. II (Genesis)](https://github.com/MercuryUwU/chase-hq-2-3ds)
- [007 The World Is Not Enough (N64)](https://github.com/MercuryUwU/007-the-world-is-not-enough-3ds)
- [1080 Snowboarding (N64)](https://github.com/MercuryUwU/1080-snowboarding-3ds)
- **The New Tetris (N64)** ⬅ this repo
- [Super Robot Taisen 64 (N64)](https://github.com/MercuryUwU/super-robot-taisen-64-3ds)
- [Final Fantasy (NES)](https://github.com/MercuryUwU/final-fantasy-3ds)
- [Sonic The Hedgehog (Genesis)](https://github.com/MercuryUwU/sonic-the-hedgehog-3ds)
- [Sonic The Hedgehog 2 (Genesis)](https://github.com/MercuryUwU/sonic-the-hedgehog-2-3ds)
- [Digimon Rumble Arena (PS1)](https://github.com/MercuryUwU/digimon-rumble-arena-3ds)

## Credits and licenses

- 3DS port and testing: [MercuryUwU](https://github.com/MercuryUwU)
- Sound code from [mupen64plus-rsp-hle](https://github.com/mupen64plus/mupen64plus-rsp-hle) (GPL-2.0 or later); its source is in `source/patches/rt64-3ds/0005-*.patch`
- [N64Recomp](https://github.com/N64Recomp/N64Recomp) (MIT) and [N64ModernRuntime](https://github.com/N64Recomp/N64ModernRuntime) (GPL-3.0) by Wiseguy and contributors
- [rt64-3ds](https://github.com/oneup03/rt64-3ds) by oneup03 (MIT), based on [RT64](https://github.com/rt64/rt64)
- [pycgfx](https://github.com/skyfloogle/pycgfx) by skyfloogle (MIT), for the 3D banner
- OpenDSP, [devkitPro](https://github.com/devkitPro), libctru and citro3d
- Icon and banner: the game's cover art and title logo, which belong to the game's owners

License: GPL-3.0 (see LICENSE). Other licenses are in [licenses](licenses).

Tetris and The New Tetris are trademarks of their owners. This is a free fan project, not made, approved or supported by the game's publishers. Please don't ask for ROMs or share them.
