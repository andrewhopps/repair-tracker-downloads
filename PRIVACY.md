# Repair Tracker privacy

**Short version:** your jobs, customers and photos stay on your own PC or your own server. Repair Tracker has no
accounts with us, no ads, no tracking and no usage statistics. Nothing about your shop or your customers is sent to the
author of Repair Tracker. A few features you choose to use do talk to other services; they are all listed below.

## Where your data lives

| Setup | Where everything is kept |
| --- | --- |
| **This PC only** | On the PC, in `%LOCALAPPDATA%\RepairTracker` (database, photos, settings). Automatic backups go to `Documents\Repair Tracker backups`. |
| **With a server** | On the server you run (database in PostgreSQL, photos and library files in its data folder, backups in `photos/Backups`). Each PC keeps a cache of photos it has shown, in `%LOCALAPPDATA%\RepairTracker\Cache`. |

Passwords for server accounts are stored hashed (never as plain text). On a PC, the saved sign-in and any passwords for
email or texts are encrypted with Windows' own protection for your Windows account. Uninstalling the app leaves your
data in place unless you tick the box to remove it.

## What is sent, and when

| What | Sent to | When | What's in it |
| --- | --- | --- | --- |
| **Update check** | GitHub (ghcr.io), the public download | The app or server starts, and once an hour on a server | A normal web request: your internet address and the app's name. Nothing about your shop. Turn it off with `AUTO_UPDATE=false` (server) or `REPAIRTRACKER_AUTO_UPDATE=false` (PC). |
| **Find my server** | Computers on your own network only | You click Find my server | A quick "are you a Repair Tracker server?" request to each address on your network. |
| **Problem reports and feedback** | GitHub, as a public issue on the downloads page | Only when you click Report a problem or Send feedback, and then post it | The report opens in your browser first so you can read and change it before posting. It has the app version, Windows version and the error. No customer data unless you type it in. Posting needs your own GitHub account, and the issue is public. Crash details are also saved on the PC in `%LOCALAPPDATA%\RepairTracker\Logs`. |
| **AI photo check** | Anthropic (the makers of Claude), with your own API key | Only if you've added an Anthropic API key, and only when you click Check with AI | The photo, the device type, brand and model, the reported problem, your diagnosis notes and any readings that are off. No customer name or contact details. Anthropic's own terms and privacy policy apply to your key. |
| **Customer texts and emails** | Your own email provider (SMTP) and/or your own Twilio account | Only if you've set them up, when a message is sent | The customer's phone number or email address and the message. Your providers' terms apply. |
| **iFixit repair guides** | iFixit's public API | When you open a job's Schematics & guides tab, or search guides | The brand and model being looked up. |
| **Lookup buttons** (Google, ElektroTanya, Badcaps, datasheets…) | That website, in your web browser | Only when you click one | The brand and model (or part number) being searched for. |
| **Customer status page and booking form** | Your own server | When a customer opens a link you gave them, or books online | Shows that job's status, device and money summary (or takes the booking). Only reachable from outside your shop if you set up outside access yourself. |

Nothing else leaves your PC or server. If you turn none of the optional features on, the only outside connection is
the update check.

## Your customers

You decide what customer information to keep, and you're responsible for it under the law where you work (for example
telling customers how you use their details, and deleting them when asked). You can edit or delete any customer or
job at any time, and export everything to Excel from *Shop tools → Export*.

## Questions

Ask at <https://github.com/andrewhopps/repair-tracker-downloads/issues>.
