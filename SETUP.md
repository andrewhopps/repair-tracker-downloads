# Setting up Repair Tracker

There are two ways to run Repair Tracker. Pick one; you can switch from the first to the second later without losing
anything.

| | **One PC** | **Shared server** |
|---|---|---|
| Good for | One person on one Windows PC | Several PCs, plus phones and tablets |
| What you need | Just the Windows app | Any computer that stays on and can run Docker (a spare PC, a NAS, a home server, a Proxmox VM…) |
| Setup time | 1 minute | About 10 minutes |
| Phone pages, customer status links, AI photo check | No | Yes |

## One PC

1. [Download `RepairTracker-Setup.exe`](https://github.com/andrewhopps/repair-tracker-downloads/releases/latest/download/RepairTracker-Setup.exe) and open it. It adds Repair Tracker to the Start menu and
   desktop and asks for your shop's name and logo (both optional). No administrator password needed. (If Windows shows
   a blue "Windows protected your PC" box, click **More info**, then **Run anyway**. It appears because the app isn't
   signed.) Rather not install? [`RepairTracker.exe`](https://github.com/andrewhopps/repair-tracker-downloads/releases/latest/download/RepairTracker.exe) runs as it is.
2. Click **No server? Use this PC only**.

That's it. Your jobs and photos are kept in `%LOCALAPPDATA%\RepairTracker` (paste that into Explorer's address bar to
see them), the app updates itself when it opens, and **Back up…** saves everything into one zip whenever you like.

To share with more PCs later: set up a server (below), then click **Settings → Server and sign-in** in the app. It signs you in to the new
server and moves your jobs, customers, parts and photos onto it.

## Shared server

```
 PCs (Windows app) ─┐
                    ├──► server computer :8080 ── Repair Tracker ── database
 Phones / tablets ──┘          (Docker)                     └── photos, library files, nightly backups
   (web browser)
```

### 1. Start the server

On the computer that will be the server, with [Docker](https://docs.docker.com/get-docker/) installed
(on Windows or a Mac that's Docker Desktop):

**Linux, a NAS, a Mac, or a VM** (in a terminal):

```bash
mkdir repair-tracker && cd repair-tracker
docker run --rm ghcr.io/andrewhopps/repair-tracker-server compose > docker-compose.yml
docker compose up -d
```

**Windows** (in PowerShell):

```powershell
mkdir repair-tracker; cd repair-tracker
docker run --rm ghcr.io/andrewhopps/repair-tracker-server compose | Set-Content -Encoding ascii docker-compose.yml
docker compose up -d
```

**Portainer:** *Stacks → Add stack*, name it `repair-tracker`, paste the contents of
[docker-compose.yml](docker-compose.yml) into the web editor, and click **Deploy the stack**.

No settings are needed: there are no passwords or tokens to make up. The database, photos and backups all live in the
`repair-tracker` folder (photos in `photos/`, nightly database copies in `backups/`).

Tip: give the server computer a fixed address (a "DHCP reservation" in your router's settings), so PCs and phones can
always find it.

### 2. Set it up in a browser

Open `http://<server's address>:8080` (for example `http://192.168.1.50:8080`) in any browser on your network. The
first time, it asks for:

- your **shop name** (printed on tickets and receipts),
- the **username and password** you'll use everywhere (you can add more people later),
- your **currency** and **time zone** (filled in from your browser),
- optionally an **Anthropic API key** for the AI photo check (see below; you can add it later).

You can also do this from the Windows app: it notices a brand-new server and asks the same questions.

### 3. Each PC

[Download the installer](https://github.com/andrewhopps/repair-tracker-downloads/releases/latest/download/RepairTracker-Setup.exe)
(or click **Get the Windows app** on the server's web page for the plain RepairTracker.exe), open it, click
**Find my server**, and sign in. Find my server looks for Repair Tracker servers on your network, so you don't need to
know the address. If it doesn't find yours (some networks block it), type the address, e.g. `192.168.1.50:8080`.

Moving from "this PC only"? Click **Settings → Server and sign-in** in the app instead, as described above.

### 4. Phones and tablets

Open `http://<server's address>:8080` and sign in. On iPhone use Share → **Add to Home Screen**; on Android, the ⋮ menu
→ **Add to Home screen**. You can search jobs (or scan a label), change the status, add notes, take photos, book in new
jobs, and use the library and bench tools.

### 5. More people

In the Windows app, **Settings → Server and sign-in** → **Add…** a user for each person and pick their role: **Owner** (everything),
**Technician** (jobs, prices and stock) or **Front desk** (jobs, customers and payments; no deleting, prices or
settings). Only owners can add people, change settings, see backups and move data. *Shop tools → Activity log* shows who
changed what.

## Updates

Nothing to do. Like a game server, the server downloads the newest version every time it starts and checks once an hour
while it runs (a new version restarts it, which takes a few seconds). Each PC's app updates itself from the server
when it opens, and "this PC only" apps update themselves directly. Updates come from a public download, so no GitHub
account is needed.

To turn automatic updates off, add `AUTO_UPDATE=false` to `.env` (below) and update by hand with
`docker compose pull && docker compose up -d`.

## Changing settings (optional)

Everything works without this. To change something, make a file called `.env` next to `docker-compose.yml` with only
the lines you want (the full list, with explanations, is in [.env.example](.env.example)), then run
`docker compose up -d` again. In Portainer, add them under *Environment variables* on the stack instead.

| Setting | What it does | Default |
|---|---|---|
| `PORT` | The port for the web page and the apps | `8080` |
| `PHOTOS_PATH` | Where photos, library files and the daily backup zips go, e.g. a NAS share | `./photos` |
| `BACKUPS_PATH` | Where the nightly database copies go | `./backups` |
| `TZ` | Time zone, e.g. `America/Chicago` | the one picked at setup |
| `AUTO_UPDATE` | `false` stops automatic updates | `true` |
| `ANTHROPIC_API_KEY` | AI photo check key (easier to paste in the app) | off |

## Keeping photos on a NAS (optional)

The database should stay on the server computer's own disk, but photos and backups can go on a NAS so its snapshots
cover them. For example, with TrueNAS and the server on a separate Linux VM:

1. TrueNAS: **Datasets → Add Dataset** named `repair-tracker`. **Shares → UNIX (NFS) Shares → Add** for it; under
   *Advanced Options* set **Mapall User** to `root` (or the dataset's owner), and under *Networks/Hosts* add the server
   VM's address. Make sure the NFS service is running.
2. On the server VM:
   ```bash
   sudo apt install -y nfs-common
   sudo mkdir -p /mnt/nas/repair-tracker
   echo "<NAS-IP>:/mnt/<pool>/repair-tracker /mnt/nas/repair-tracker nfs defaults,_netdev 0 0" | sudo tee -a /etc/fstab
   sudo mount -a
   sudo mkdir -p /mnt/nas/repair-tracker/photos /mnt/nas/repair-tracker/backups
   ```
3. In `.env`: `PHOTOS_PATH=/mnt/nas/repair-tracker/photos` and `BACKUPS_PATH=/mnt/nas/repair-tracker/backups`, then
   `docker compose up -d`. Set up a **Periodic Snapshot Task** for the dataset on TrueNAS.

Other NAS systems (Synology, Unraid, a Windows share) work the same way: mount the share on the server computer and
point `PHOTOS_PATH` at it.

## AI photo check (optional)

The job's **Bench** tab (and the phone page) can send a board photo to Claude, Anthropic's AI, which marks anything
that looks wrong (burnt parts, corrosion, cracks, missing parts) and suggests what to measure next. It's off until you
add an API key, and it costs a few cents per photo, billed to your own Anthropic account.

1. Go to [console.anthropic.com](https://console.anthropic.com), sign up, add a little credit under **Billing**, then
   **API keys** → **Create key**. Copy it (it starts with `sk-ant-`).
2. Paste it on the setup page, or later in the Windows app: **Settings → Server and sign-in** → **AI photo check** → **Save key**.

The key stays on the server; PCs and phones never see it, and it isn't included in backups. The photo, the device, the
customer's complaint, your diagnosis notes and any readings that are off are sent to Anthropic; customer names and
phone numbers aren't. The server needs internet access to reach `api.anthropic.com`.

## Using it away from the shop

Don't forward port 8080 on your router: the connection isn't encrypted. Instead install
[Tailscale](https://tailscale.com/download) (free for personal use) on the server and on your laptop or phone, then
use the server's Tailscale address (e.g. `100.x.y.z:8080`) as the server address.

## Customer status page (needs a public address)

Each job can have a private link (and QR code) the customer opens to see where their repair is up to: *Print and send →
Customer status link…* in the Windows app, or the **Status link** section on the phone page. The page shows the
status, dates, warranty and your message; never your notes, readings or parts, and prices only if you tick the box.

Out of the box the link only works **on your own network**. To let customers open it from anywhere, pick one:

- **Tailscale Funnel.** On the server run `sudo tailscale funnel --bg 8080`. Tailscale gives you an
  `https://<name>.<tailnet>.ts.net` address. Put it in the Windows app under **Settings → Shop settings → Customer status page**.
  Funnel makes the whole server reachable at that address (sign-in is still needed for everything except status
  pages), so use strong passwords.
- **A reverse proxy you already run** (Nginx Proxy Manager, Caddy, Traefik, Cloudflare Tunnel). Forward only paths
  starting with `/s/` to `http://<server's address>:8080`, with HTTPS. Put the public address in **Settings → Shop settings →
  Customer status page**.

Nothing is made public until you set one of these up yourself.

## Texts and emails to customers (optional)

In the Windows app, **Settings → Customer texts and emails…** (owners only). Fill in either or both, then **Send a test**:

- **Email:** your email provider's SMTP settings (server, port 587, user name, password, from address). For Gmail or
  Outlook use an *app password*, not your normal password.
- **Texts:** a [Twilio](https://www.twilio.com) account's SID, auth token and the number to send from (Twilio charges a
  few cents a text).

Then choose which statuses send an update by themselves (Done, by default) and edit the message. Only customers with
"Send me updates" ticked (by text, email or both) get automatic ones. Passwords and tokens stay on the server and are
never in backups. Nothing is sent until you set this up.

## Online booking form (optional, needs a public address)

**Settings → Online booking form…** turns on a form at `http://<server>:8080/book` where customers ask for a repair (name,
contact, device, problem). New requests show as a banner in the app and on the phone page; **Accept** makes the job and
the customer, **Decline** hides it. Like the status page, it only works from outside your network once you give the
server a public address (see above; with a reverse proxy, also forward `/book`). It's limited to a few requests an
hour from each address, to stop spam.

## Scanning label QR codes with a phone

Labels hold a link to the job's page on the server, so a phone's own camera app opens the job (when the phone is on
your network or Tailscale). In the phone page, the **Scan** button reads labels too: with `https://` (e.g.
`tailscale serve`) it uses the live camera; on plain `http://` it asks you to take a photo of the label instead.

## Backups

- **Database:** a copy is saved every night to the `backups` folder (`repairtracker-YYYY-MM-DD.sql.gz`), keeping 30 days.
- **Photos and library files:** they're in the `photos` folder; copy it somewhere safe now and then, or use NAS snapshots.
- **Everything in one zip, every day:** the server saves a backup zip (jobs, photos and library files) into
  `photos/Backups` every day and keeps the newest 7 (change both in **Shop tools → Backups and restore…**). The same window lists them,
  downloads one, makes one now, or **restores** one with one click (it saves a safety backup first). User accounts
  and passwords aren't in the zips, so everyone can still sign in after a restore.
- **Any time:** **Back up…** in the Windows app downloads the same zip to your PC.

Restoring a nightly database copy by hand (this replaces what's in the database now):

```bash
cd repair-tracker
docker compose stop server
docker compose exec db dropdb -U repairtracker repairtracker
docker compose exec db createdb -U repairtracker repairtracker
gunzip -c backups/repairtracker-2027-01-15.sql.gz | docker compose exec -T db psql -q -U repairtracker repairtracker
docker compose start server
```

## If something's wrong

- `docker compose ps` should show `db` (healthy), `server` and `backup` as Up.
- `docker compose logs server` shows the server's messages; lines starting with "Updates:" say what the updater did.
  "isn't allowed to write to /data" means the photos folder's permissions (on a NAS: the share's Mapall User).
- **Find my server finds nothing:** check the PC and server are on the same network, and that the server computer's
  firewall allows port 8080. Typing the address always works.
- **Forgot the owner's password?** Another owner can set it in **Settings → Server and sign-in**. If you're the only owner:
  `docker compose exec db psql -U repairtracker -c "DELETE FROM Users;"`, then open the web page: it asks you to
  set up an account again (jobs and settings aren't touched; other users need re-adding).

## Coming from version 0.7 or earlier

Your server keeps working as it is. Optional tidy-ups, once it shows version 0.8 (bottom of the web page):

- `UPDATE_TOKEN` isn't needed any more (updates come from the public download), so you can delete it from `.env` or
  Portainer, and delete the token on GitHub.
- The `docker login ghcr.io` step isn't needed any more either; the server image is public.
- `ADMIN_USERNAME` and `ADMIN_PASSWORD` are only used when there are no accounts, so they can go too.
