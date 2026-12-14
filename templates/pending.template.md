# Pending list

Things waiting on a calm moment: a follow-up question, an unanswered
offer, the next update check, the feedback offer. One item per line:

- [ ] YYYY-MM-DD | what is waiting, in plain words | tries: 0

Rules the companion follows (see AGENT.md, "Pending list"):

- At a calm contact, due items surface as **one line total** — never a
  list of questions, never mid-task or in a hard moment.
- `tries` counts follow-ups already made. After two, the item rests:
  it stays on the list for the record but is not raised again.
- A "no thanks" closes an item: mark it `- [x]` and it is done.
- Where the tool can run code, `scripts/pending.py scan` reads this
  file and prints what is due, so the check does not depend on the
  companion remembering to look.
