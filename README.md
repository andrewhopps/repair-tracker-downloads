# Repair Tracker

A Windows program for keeping track of electronics repair jobs: customers, devices, photos, parts stock, estimates,
payments, printed tickets and labels, a schematic library, bench tools (meter readings, board maps, donor parts) and an
optional AI photo check. Use it on one PC, or run a small server so every PC, phone and tablet in your shop shares the
same jobs.

## Download

**[⬇ RepairTracker.exe for Windows](https://github.com/andrewhopps/repair-tracker-downloads/releases/latest/download/RepairTracker.exe)**
(64-bit Windows 10 or 11, nothing else to install)

The first time, Windows may show a blue "Windows protected your PC" box because the program isn't signed. Click
**More info**, then **Run anyway**. After that it keeps itself up to date.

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

## Versions

Every version is listed under [Releases](https://github.com/andrewhopps/repair-tracker-downloads/releases). Servers
and apps update themselves, so you normally never need to come back here.

This page only holds the downloads; it copies each new version automatically (see `.github/workflows/publish.yml`).
