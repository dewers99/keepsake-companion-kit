# Changelog

## Unreleased

(nothing yet)

## [1.1.0] — 2026-12-14

- **Dates are computed, never felt.** A temporal-accuracy
  discipline for the keeper, kit-wide in `AGENT.md` ("How you
  talk") and in full in the `event-planning` module: anchor on
  today's date each conversation; compute every weekday,
  relative day, and countdown from that anchor instead of
  stating it from feel; the full date leads in itineraries,
  packing lists, and event records, with relative phrases
  following only when computed; in multi-day plans, name the
  date each relative word hangs off; a caught date slip
  re-derives every relative statement in the same plan. The
  module's own confirmation example now leads with the full
  date, and the itinerary template's day headings carry the
  full date derived from the event's stored dates.

- **Three honest levels in INSTALL.md.** The install guide now opens with plain names for what each setup can actually do — *Keeps its own files*, *Remembers you; you keep the files*, and *Session by session* — with the promise stated per level: the conduct rules hold everywhere, bookkeeping is mechanical only where files are writable, and a scheduled run is a trigger, not a guarantee. Per-platform corrections ride with it (Copilot custom instructions and saved memories, the Claude classic/Cowork/Code split, the ChatGPT scheduled-task project-file limit).

- **Gemini installs skills-first.** The Gemini guide now creates a Gemini skill carrying the kit, with kit files as plain files within the documented limits; Gems appear only as a migration note. The honest limits stand: skill files are user-managed and the companion cannot write durable kit state there.

- **Pending list — the trigger floor.** AGENT.md gains a bounded follow-up floor: open items surface as one line total at a calm moment (never around grief or tender material), at most two follow-ups per item, then the item rests; a decline closes it.

- **Optional pending script.** `scripts/pending.py` (standalone, no account or network) scans the pending list for due items and stamps update checks; `templates/pending.template.md` defines the list. An enhancement where code can run — the procedural floor stands without it.

- **Update checks are silent, but stamped.** A check that finds no update leaves no chat note; it stamps the profile and rolls the due date forward, and an available update still surfaces.
## [