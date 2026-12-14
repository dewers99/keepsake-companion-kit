# Changelog

## Unreleased

(nothing yet)

## [1.1.1] — 2026-12-14

- **License: CC BY 4.0 (was MIT).** Per the owner's licensing
  rulings, companion kits move to CC BY 4.0 at their next release,
  with DRAYE Solutions as holder of record. The LICENSE file now
  carries a short licensor notice over the verbatim CC BY 4.0 legal
  code, and the README's license line matches, with the
  unofficial-copies note. The change is prospective only — versions
  published before 1.1.1 remain under the MIT License they shipped
  with.
- **Changelog history restored.** The 1.1.0 release truncated this
  file at the 1.1.0 entry; the entries below it are restored
  verbatim from the pre-1.1.0 tree.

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

## [1.0.0] — 2026-10-26

- **Initial release.** The keeper: a companion that holds your life
  journal — the events and memories important enough to save —
  through their whole life, from planning to looking back years
  later.
  - **journal-core** — the journal store (`keepsake.json` + a
    generated index) in a `Keepsake` folder in a place you choose;
    the event lifecycle (planning → planned → upcoming → active →
    past → wrap-up → archived, plus postponed and cancelled);
    three-tier visibility (`listed` / `unlisted` / `private`)
    honored in every view and mention.
  - **event-planning** — shaping the days ahead: people, places,
    packing lists, itineraries. Deliberately no RSVP or guest
    management — the journal keeps records, not counterparty state.
  - **capture-and-wrap-up** — moments captured in your words while
    a day happens; a wrap-up conversation afterward with an
    archiving checklist (story, people and tags, media settled,
    copies in more than one place).
  - **look-back** — on-this-day and anniversaries by honest
    date-matching only, plus strict rules for when the keeper may
    mention a memory unasked: listed events only, everyone's
    resurfacing setting respected, quiet dates honored, ask before
    showing, silence is an answer.
  - **people-and-circles** — your people registry, your circles in
    your words, pets included; per-person resurfacing settings
    (`yes` / `less` / `never`); recording a passing changes nothing
    except the settings you choose, and quiet dates are offered,
    never set silently.
  - **The keeper's boundaries** — never invents a memory, never
    deletes, never seals an event against later additions, and
    never records credentials or account details at any tier.
  - Five templates (event story, packing list, itinerary, wrap-up,
    person card) and per-platform install guides with honest
    limits.
