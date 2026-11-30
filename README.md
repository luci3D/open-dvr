# open-dvr

An open recorder for the BAYCKRC / COOAI "MINI DVR", a small analog FPV DVR board (Goke GK7202V300 SoC + Techpoint TP2850 video decoder). It's built on open-source work from the [OpenIPC](https://openipc.org) project.

- Real 50 fps PAL and 59.94 fps NTSC: every video field is recorded, where the stock firmware repeats each picture twice.
- H.264 in MPEG-TS clips, safe against power cuts, with the board's microphone as an in-sync MP3 track.
- Runs from the SD card through the board's own boot hook. Nothing is flashed, and removing the files brings back the stock firmware.

| Folder | What |
|---|---|
| [`dvr-recorder/`](dvr-recorder/) | The recorder (`dvrrec`): specs, wiring, settings, build steps, credits |
| [`dvr-probe/`](dvr-probe/) | The SD card probe script used to work out the hardware |
| [`imu-probe/`](imu-probe/) | IMU test for the next, Rockchip-based generation (see [`ROADMAP.md`](ROADMAP.md)) |
| [`whoop-board/`](whoop-board/) | Design notes for the whoop DVR board (stage 2): decisions, weight budget, storage, sourcing |

Quick start: download `open-dvr-0.9.zip` from the [Releases](https://github.com/luci3D/open-dvr/releases) page, extract it into the top folder of the board's SD card, and power on. The zip has its own `README.txt` with the button, the LEDs and every `config.txt` setting. The technical details are in [`dvr-recorder/README.md`](dvr-recorder/README.md).

Where the project goes from here: [`ROADMAP.md`](ROADMAP.md). Stage 1, this board, is done; stage 2 is our own hardware on the Rockchip RV1103.

## Licence

GPL-3.0, see [`LICENSE`](LICENSE). Third-party parts keep their own licences; see [Credits and licences](dvr-recorder/README.md#credits-and-licences).

Not affiliated with OpenIPC or with the board's maker.
