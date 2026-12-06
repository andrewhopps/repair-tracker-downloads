# Repair Tracker

A Windows program for keeping track of electronics repair jobs: customers, devices, photos, parts stock, estimates,
payments, printed tickets and labels, a schematic library, bench tools (meter readings, board maps, donor parts) and an
optional AI photo check. Use it on one PC, or run a small server so every PC, phone and tablet in your shop shares the
same jobs.

**Website:** <https://andrewhopps.github.io/repair-tracker-downloads/>

## Download

**[⬇ RepairTracker-Setup.exe](https://github.com/andrewhopps/repair-tracker-downloads/releases/latest/download/RepairTracker-Setup.exe)**
(recommended: 64-bit Windows 10 or 11, nothing else to install)

The installer adds Repair Tracker to the Start menu and the desktop, asks for your shop's name and logo (optional), and
can be removed from *Settings → Apps* like any other program. It installs just for you, so no administrator password
is needed. Rather not install anything? **[RepairTracker.exe](https://github.com/andrewhopps/repair-tracker-downloads/releases/latest/download/RepairTracker.exe)**
runs as it is, from any folder.

The first time, Windows may show a blue "Windows protected your PC" box because the program isn't signed. Click
**More info**, then **Run anyway**. After that it keeps itself up to date.

Setting up several PCs at once? `RepairTracker-Setup.exe /S /SHOP="Your shop name" /LOGO="C:\path\to\logo.png"`
installs silently (add `/NODESKTOP` to skip the desktop shortcut).

## Getting started

- **One PC:** open the app and click **No server? Use this PC only**. Done.
- **Several PCs and phones:** on any computer that stays on and has [Docker](https://docs.docker.com/get-docker/):

  ```bash
  mkdir repair-tracker && cd repair-tracker
  curl -fsSLO https://raw.githubusercontent.com/andrewhopps/repair-tracker-downloads/main/docker-compose.yml
  docker compose up -d
  ```

  Then open `http://<that computer's address>:8080` in a browser and fill in the setup page. On each PC, open the app
  and click **Find my server**. (Portainer: *Stacks → Add stack*, paste [docker-compose.yml](docker-compose.yml).)

The full guide, including Windows/PowerShell steps, NAS storage, backups, the AI photo check and using it away from
the shop, is in **[SETUP.md](SETUP.md)**.

## Your shop's name and logo

Add them in the installer, on the first start, or any time in the app under *Settings → Shop settings* (or on the web
pages under *About → Shop name and logo*). They show at the top of the app, on repair tickets, estimates and receipts,
on the phone and web pages, on the customer status page and on the online booking form.

## License and privacy

- **[License](LICENSE.md):** free for personal use. Using Repair Tracker in a business (a repair shop, or any paid
  repairs) needs a business license: [ask here](https://github.com/andrewhopps/repair-tracker-downloads/issues/new?template=business-license.md).
  Businesses may try it free for 30 days.
- **[Privacy](PRIVACY.md):** your jobs, customers and photos stay on your own PC or server. No accounts, ads or
  tracking. The page lists the few optional features that talk to other services, and exactly what they send.

Both are also in the app under *Help → About Repair Tracker*.

## Versions

Every version is listed under [Releases](https://github.com/andrewhopps/repair-tracker-downloads/releases), with what
changed; all the notes are in [RELEASE-NOTES.md](RELEASE-NOTES.md). Servers and apps update themselves, and the app
shows what's new after each update, so you normally never need to come back here.

This page only holds the downloads; it copies each new version automatically (see `.github/workflows/publish.yml`).
