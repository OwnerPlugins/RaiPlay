<h1 align="center">📺 RaiPlay for Enigma2</h1>

<p align="center">
  <a href="https://github.com/OwnerPlugins/RaiPlay"><img src="https://img.shields.io/badge/Version-2.1-blue.svg" alt="Version 2.1"></a>
  <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/"><img src="https://img.shields.io/badge/License-CC_BY_NC_SA_4.0-lightgrey.svg" alt="License"></a>
  <a href="https://python.org"><img src="https://img.shields.io/badge/Python-3.x-yellow.svg" alt="Python 3"></a>
  <a href="https://github.com/OwnerPlugins/RaiPlay/actions/workflows/pylint.yml"><img src="https://github.com/OwnerPlugins/RaiPlay/actions/workflows/pylint.yml/badge.svg" alt="pylint"></a>
</p>

<p align="center">
  <a href="https://ko-fi.com/lululla"><img src="https://img.shields.io/badge/_-Ko--fi-red.svg?logo=kofi&labelColor=555555&style=for-the-badge" alt="Ko-fi"></a>
  <a href="https://paypal.me/belfagor2005"><img src="https://img.shields.io/badge/_-PayPal-green.svg?logo=paypal&labelColor=555555&style=for-the-badge" alt="PayPal"></a>
</p>

<p align="center">
  <img src="usr/lib/enigma2/python/Plugins/Extensions/RaiPlay/logo.png" height="140">
</p>

Enigma2 plugin to **browse, play and download** Rai content: live TV and radio,
Replay TV, On Demand (series, films, programs), TG / TGR / RaiNews, Rai Sport
and the **RaiPlay Sound** radio catalogue.

---

## What's new in 2.1

- Player: the radio service type (`4097:0:2`) is used only for radio
  (Live Radio and RaiPlay Sound / radio episodes); every other stream is
  video and starts as `4097:0:1`. The type is set by the screen that opens
  the player, no longer guessed from the URL.

## What's new in 2.0

### Hybrid skin (HD / FHD / WQHD / UHD)
- One set of skin templates designed on a 1920×1080 grid
  (`res/skins/hybrid/*.xml`), scaled at runtime by `HybridSkin.py` to the
  real desktop size: 1280, 1920, 2560 or 3840 pixels wide.
- Graphics drawn natively for every resolution (`res/pics/hybrid/hd|fhd|wqhd`),
  so nothing is blurry. `res/pics/hybrid/make_pics.py` regenerates them
  (colours and layout in one place).
- New layout: header with logo, title, clock and date; list on the left;
  live TV and poster on the right; colour-key bar and remote hints at the
  bottom; a help line that tells what the keys do on every screen.
- Screens are centred (`position="center,center"`).
- The settings screen uses the same skin.

### Multiple download
On every list that leads to the player (the screens where OK opens
*Play / Download / Play & Download*):

| Key | Action |
|-----|--------|
| 🟡 YELLOW | select / deselect the episode (a check box appears, the cursor moves on) |
| 🔵 BLUE | select / deselect all the episodes of the list |
| 🟢 GREEN | add the selected episodes to the download queue (nothing selected = whole list) |
| 🔴 RED | open the Download Manager |
| HELP | short guide on screen |

The same functions are in the **OK menu**. Rows that open another list
(series, seasons, categories, "next page", "full archive") are never
selectable, and the keys only appear on episode rows. Live channels are
excluded.

- Episodes are added instantly; the real video link is resolved only when
  the download starts (no burst of requests to Rai, no expired tokens).
- **Sequential queue**: downloads start one at a time, automatically.
- Duplicates are skipped; two episodes never write the same file.
- Supported pages: RaiPlay `.json` episode pages, relinker links,
  `.html` replay pages and TG archive pages.

### RaiPlay Sound
- *Radio Programs A-Z* now reads the RaiPlay Sound catalogue
  (the old RaiRadioMobile list is frozen since 2021 and its links are dead).
- Episodes play as radio services (`4097:0:2`), with browser headers for the
  Rai podcast CDN.

### Other changes
- Buy-me-a-coffee panel with **PayPal** and **Ko-fi** QR codes on the main
  menu and in the Info screen.
- Debug log switch: *Menu → RaiPlay settings → Debug log* (off by default).
  With it off only errors and warnings reach the Enigma2 log.
- Posters downloaded in the background and cached in `/tmp/raiplay_posters`
  (works on Python 3.14 / new Twisted images).
- Short, readable error messages (content removed from RaiPlay, Rai server
  not available…).
- 15 languages, one `locale` folder: en, it, de, fr, es, pt, nl, pl, ru, uk,
  tr, ar, el, fa, zh. `update_translations.py` keeps the same list
  (override with the `KEEP_LANGS` environment variable).
- Fixes: *Play & Download* menu choice, Download Manager crash on HD/WQHD,
  GUI freeze in long A-Z lists, enigma2 watchdog kill when a media link was
  opened as a page, INFO key on images without the `info` action.

---

## Installation

**Installer (telnet / ssh):**
```sh
wget -q --no-check-certificate https://raw.githubusercontent.com/OwnerPlugins/RaiPlay/main/installer.sh -O - | /bin/sh
```

**Manual:** copy `usr/lib/enigma2/python/Plugins/Extensions/RaiPlay` to the
same path on the receiver and restart the GUI.

Requirements: Enigma2 with Python 3, `python3-requests`; ServiceApp is used
when installed (needed for DRM content).

---

## Usage

| Screen | Keys |
|--------|------|
| Lists | OK open / play menu · EXIT back · INFO plugin info · MENU settings (main menu) |
| Episode lists | YELLOW / BLUE / GREEN / RED / HELP for multiple download |
| Download Manager | OK start / pause · GREEN start / stop · YELLOW remove · RED back |
| Player | INFO / TV switch player engine (4097 → 5002 → 5001 → 8192) |
| Settings | LEFT / RIGHT change · GREEN save · RED / EXIT cancel |

Downloads are saved in the folder chosen in the settings
(default: the Enigma2 movie folder) and listed in `raiplay_downloads.json`.

---

## Project layout

```
RaiPlay/
├── plugin.py                  screens, API, player
├── RaiPlayDownloadManager.py  queue, sequential downloads, link resolution
├── HybridSkin.py              runtime skin scaling
├── logger.py                  debug-log switch
├── res/skins/hybrid/          settings.xml, main.xml, download.xml, info.xml, config.xml
├── res/pics/hybrid/           graphics per resolution + make_pics.py
└── locale/                    15 languages (.po / .mo)
```

---

## License

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — see [LICENSE](LICENSE).

## Credits

Developed by **Lululla**. Rai, RaiPlay and RaiPlay Sound are trademarks of
RAI – Radiotelevisione Italiana; this plugin is not affiliated with Rai.

If you like the plugin, a coffee helps keep it alive:
[Ko-fi](https://ko-fi.com/lululla) · [PayPal](https://paypal.me/belfagor2005)
