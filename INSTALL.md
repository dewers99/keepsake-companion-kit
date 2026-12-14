# Installing the Keepsake Companion Kit

The kit is plain text — `AGENT.md`, the `skills/` folders, and
`templates/`. Anything that can read long instructions can run it.
Pick your tool below. Each guide states its honest limits; platforms
change, so when in doubt, check your tool's docs.

Two ways to get the files: (1) download the kit (ZIP) and attach the
files to your AI chat, or (2) give your AI the repo link or folder
and let it fetch the kit:
https://github.com/dewers99/keepsake-companion-kit. Git users:
`git clone https://github.com/dewers99/keepsake-companion-kit`.

**One thing matters more for Keepsake than for most kits: your
journal is files.** The keeper maintains a real journal — a store
file, an index, and one folder per event — in a place *you* choose
(a folder on your computer, a synced drive) inside a folder named
`Keepsake`. So the real install question is whether your AI tool
can read and write files where your journal lives. The matrix
below is the honest summary; the per-platform notes follow it.

## Which setup are you getting? Three honest levels

Platforms differ in one thing that matters: whether your companion can
keep its own files. That decides what the kit can promise you. Find your
tool in one of these three levels — the per-platform guides below say
which one you're in.

**Keeps its own files** — Muse AI, Cursor / coding agents, Claude Code.
Your companion reads and writes real files you own, so your journal stay current,
the pending list can be checked by the kit's own script, and scheduled
checks can leave a stamp you can audit. This is the full kit.

**Remembers you; you keep the files** — ChatGPT (Projects), Claude
(Projects and Cowork), Google Gemini (skills), Microsoft Copilot. Your
companion keeps its persona and remembers you between chats, and most
of these tools can now run a scheduled prompt — but it cannot write
your journal itself. You carry the files: it hands you updated text, you save
it. A scheduled run can remind; it cannot file, stamp, or enforce. It
is a trigger, not a guarantee.

**Session by session** — any other tool, or paste-in use anywhere. The
companion works fully inside the conversation; continuity is what you
bring back next time. Nothing is promised between sessions, and the
companion will say so plainly.

**The honest promise, on every level:** the kit's rules of conduct are
the same everywhere. What changes is bookkeeping. Where files are
writable, follow-ups, update checks, and stamps are mechanical and
auditable. Where they aren't, the same jobs run on a pending list
checked at calm moments, and the companion never pretends a save, a
check, or a reminder happened when it didn't.

**Follow-ups and checks run on a pending list.** Anything waiting on a
calm moment — a follow-up question, an unanswered offer, the next
update check, the feedback offer — goes on one pending list with a due
date. At a calm contact, due items surface as one line total, at most
twice per item, then they rest. Where your tool can run code, the
included `scripts/pending.py` (standalone, no account, nothing to
install beyond Python 3) scans the list and stamps update checks, so
they don't depend on the companion remembering to look. Where it
can't, the companion checks the list itself at calm moments. A
scheduled task, where your tool offers one, is a welcome nudge to run
that check — the pending list is the check.

---

| Platform | Persona persists? | Can the keeper save your journal? | Saved as… |
|---|---|---|---|
| Muse AI | Per the platform's own capabilities | Where your Muse setup supports file storage you control | Files in your chosen place |
| ChatGPT (Projects) | Yes, inside the project | Uploads are read-mostly; the keeper gives you updated files to keep | Files you download and store yourself |
| Claude (Projects) | Yes, inside the project | Project files persist with the project | Files in the project |
| Google Gemini (skills) | Yes, as a skill | No — skill files are user-managed; no journal file store | Text you copy out and keep |
| Microsoft Copilot | Yes — custom instructions + saved memories | No — memory isn't a journal file store | Text you copy out and keep |
| Cursor / coding agents | Yes — files in the workspace | Yes — full read/write in the project folder | Real files, in your workspace |
| Any other AI tool | Varies | Varies — ask the companion what it can actually save | Varies |

**The standing rule, on every platform:** the companion never
pretends it saved something it can't. If your tool can't write
files, the keeper says so plainly and hands you the journal's text
— the store, the index, an event's story — as copy-paste blocks to
keep in your own folder. A journal kept honestly by hand beats a
journal an AI only claimed to keep.

---

## Muse AI (recommended)

1. Share the kit's repo/folder link with your Muse AI assistant, or
   paste in `AGENT.md` plus the `skills/` files.
2. Tell it: "Install this companion kit and start intake with me."
3. During intake, choose where your journal lives — the parent
   location for your `Keepsake` folder — somewhere your setup can
   actually reach and keep.

**Honest limits:** The persona persists per the platform's own
capabilities. What your Muse AI can store depends on the version
you're using — check your tool's docs, or just ask your companion
what it can actually keep. The companion will never pretend it
saved something it can't.

## ChatGPT

Use **Projects**: create a project, upload the kit files (`AGENT.md`,
`skills/`, `templates/`) to the project, and start your conversation
there.

**Honest limits:** Project files are largely read-side — ChatGPT
can read what you upload but keeping the journal *updated* usually
means the keeper hands you revised files (the store, the index) to
download and replace yourself. Context has limits too: very long
projects can lose track of earlier details. Keep your journal files
in the project current, and check your tool's docs for current
limits. ChatGPT's scheduled tasks can run a weekly prompt, but a task
created inside a project can't read that project's files — a scheduled
run can remind you a check is due; it cannot touch the journal.

## Claude

Claude splits by surface. **Classic Projects:** create a project,
upload the kit files (`AGENT.md`, `skills/`, `templates/`) to the
project, and chat inside it. **Cowork** (paid plans) adds scheduled
tasks and account files. **Claude Code** works in a real folder —
point it at your `Keepsake` folder's parent and it keeps the journal
directly, like Cursor below.

**Honest limits:** In classic Projects, knowledge persists across
conversations but is read-side; each conversation still has a context
limit, and long threads can drop earlier details. Whether Cowork can
write back into the same files your chats read depends on your surface
and plan — check your tool's docs, and believe a journal save only
when you can see the file.

## Google Gemini

Use **skills**: create a Gemini skill, put the kit's instructions
(`AGENT.md` content and the skills) in it, and add the kit files you
want it to carry — plain files, within Gemini's documented limits
(skill files up to 100 MB; archives and GitHub files aren't supported,
so add the files themselves, not a ZIP or a repo link). Invoke it by
name (`/name`) when you want your keeper; skills can also auto-apply
when a conversation matches and are stackable alongside other skills.

**Already installed as a Gem?** Google is retiring Gems: on personal
accounts they're read-only now and are removed December 17, 2026,
auto-transitioning to skills. When yours transitions, check the resulting
skill still carries the kit's instructions and files — if anything's
missing, add it back from your kit download.

**Honest limits:** The skill keeps its instructions across sessions,
but its files are user-managed and Gemini offers no general file store
for a journal — the keeper will work from what you paste in and hand
you updated journal text to keep in your own folder. Gemini's
scheduled prompts can remind you a check is due; they cannot write
the journal.

## Microsoft Copilot

Copilot now keeps **custom instructions and saved memories on
personal accounts**: put the kit's standing instructions in custom
instructions where your surface allows, and attach `AGENT.md` plus
the skills you want for the full library. Scheduled tasks are rolling
out to personal accounts (plan-dependent) and can nudge a weekly
check. Keep your journal folder yourself, and paste in the store and
index at the start of a session so the keeper is working from your
real journal, not a fresh memory.

**Honest limits:** Memory remembers you; it is not a journal. Copilot
still has no file store for your `Keepsake` folder — everything the
keeper records, you save. It works — the journal lives with you, and
the keeper visits it, now remembering the way.

## Cursor / coding agents

Drop the kit files into your project workspace and point the agent
at `AGENT.md`. Because these tools read and write real files, this
is the most durable setup for Keepsake: point the workspace at (or
inside) the place your journal lives, and the keeper maintains the
actual `Keepsake` folder directly.

**Honest limits:** It's file-based, so everything the companion
"remembers" is in the files — which is exactly how Keepsake is
designed to work. Your journal's privacy is your folder's privacy:
keep the workspace somewhere you control.

## Any other AI tool

Paste `AGENT.md` plus the skills you want into the tool's
system/persona prompt, or attach the files to the conversation.
During intake, be explicit about how the journal will be kept:
files the tool can write, or text you'll keep yourself.

**Honest limits:** Capabilities vary widely. Ask the companion,
early, "what can you actually save, and where?" — and believe its
answer only if it can show you the saved file or text. The keeper
will never pretend it saved something it can't.

---

## Updates

The kit never updates itself silently, and never nags.

- First check: **one week after your recorded install date**; then
  weekly (default), monthly, or off — your choice.
- The keeper compares this repo's `VERSION` file against your
  installed version, shows you exactly what changed, and you apply
  an update by re-running the install message with the new version.
- **Calm moments only** — never mid-planning, never during a
  wrap-up, never near a hard memory. A declined check stays
  declined.
- If you installed by giving your AI the repo link and it re-fetches
  every session, you're already current — no check needed.

Your journal is never part of an update: the kit's files change,
your `Keepsake` folder doesn't. Updates never touch your records.

**How the check fires:** the due date lives on the pending list.
Where your tool offers scheduled tasks (ChatGPT, Claude on paid
plans, Gemini, Copilot as it rolls out, Muse), one weekly task can
nudge the check; everywhere else it surfaces at your next calm
contact. A check that finds no update stays silent and stamps the
record where files are writable; where they aren't, the keeper hands
you the stamp line to keep. Updates surface only when one exists.

## Feedback

Two weeks after install, at a calm moment, the keeper offers the
kit's anonymous feedback form once — skippable, never nagging, and
a "no thanks" means never ask again. Any time you mention feedback
or suggestions, the keeper shares the link.

Feedback form: https://tally.so/r/Qoooa7
