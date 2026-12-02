# Strata — the cemetery, the farm and the law

Served at `/strata/` on bucklerfamily.estate (the estate build reads this repository's `main`, folder `public/`). Nav slot: not yet allocated; the slot decision is the owner's.

The story of the early-medieval monastic cemetery beside St Dochdwy's church, Llandough-juxta-Penarth, of Great House Farm (Tŷ Mawr), and of the title, court and planning record that runs alongside them. It is drawn as an archaeological section: seven layers, newest at the top. Tap a layer, then drill down. Every detail carries four context notes: why it matters, the pattern in past events, its bearing on future events, and parallel events. Related links move sideways between connected moments.

Out of scope: Llandough-juxta-Cowbridge and the Cowbridge-area Great Houses.

Sources: Holbrook and Thomas, Medieval Archaeology 49 (2005); GGAT 1990 assessment (NMR AENT41_15); planning files 89/01396/OUT and 92/00671/RES; BP Properties Ltd v Buckler [1987] EWCA Civ 2; Coflein NPRN 20182; Museum Wales FOI 2026-032. Each node in the data lists its own sources.

## Files
- `public/data/story.json` — the story tree. Each node: `id`, `title`, `date`, `status`, `summary`, `context{why,past,future,parallel}`, `sources[]`, `links[]` (ids of related nodes), `children[]`. Edit this, then rebuild.
- `public/data/story.txt` — not committed: run `python3 tools/build.py` to write the same story as plain text with `{ }` around every tangent. The page shows the same brace text at the bottom.
- `tools/build.py` — regenerates `story.txt` from `story.json`.
- `public/index.html` — the page; it loads `story.json` and builds the brace text at the bottom itself.

## Status labels
Document · Published · Court record · Family account · Open question · Theory (yellow on green, as on the wiki). Labels describe the evidence, not findings of any court or authority.

## Rules for editors (human or agent)
- Base every statement on catalogued evidence; where evidence is missing, mark it Open question rather than fill the gap.
- Follow the site's banned-word list and run `tools/agent_lint.py` from the central repository before a PR.
- No outbound links; apex paths only.
- Ids are stable: never rename an id, because `#id` links point at it.

## Change log
| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-02 | First release: 53 nodes in seven layers (Roman villa, cemetery, house, title 1876–1983, courts 1974–1990, planning and the 1994 dig, records 2025–26). |
