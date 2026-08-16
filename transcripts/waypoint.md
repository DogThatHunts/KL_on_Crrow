# Waypoint: Transcript Conversion

## What was done

Converted 10 Crrow777 Radio transcript PDFs to Markdown, cleaned up artifacts.

## Source files processed (in order)

| Episode | PDF | Markdown |
|---------|-----|----------|
| 256 | `256-TranscriptFull.pdf` | `256-TranscriptFull.md` |
| 274 | `274-TranscriptFull.pdf` | `274-TranscriptFull.md` |
| 285 | `285-TranscriptFull.pdf` | `285-TranscriptFull.md` |
| 298 | `298-TranscriptFull.pdf` | `298-TranscriptFull.md` |
| 374.5 | `374.5-TranscriptFull.pdf` | `374.5-TranscriptFull.md` |
| 393.5 | `393.5-TranscriptFull.pdf` | `393.5-TranscriptFull.md` |
| 394.5 | `394.5-TranscriptFull.pdf` | `394.5-TranscriptFull.md` |
| 484 | `484-TranscriptFull-.pdf` | `484-TranscriptFull-.md` |
| 551 | `551-TranscriptFull-.pdf` | `551-TranscriptFull-.md` |
| 599 | `599-TranscriptFull-.pdf` | `599-TranscriptFull-.md` |

## Cleanup applied during PDF → Markdown conversion

- **Speaker attribution preserved** — `>>Crow:`, `>>Jason:`, `>>KL:` format retained throughout.
- **Page numbers removed** — standalone numeric lines (e.g., `1`, `46`) stripped.
- **Form feeds removed** — `\f` page-break artifacts handled so mid-sentence page breaks flow into single paragraphs.
- **Wrapped lines joined** — line-wrapped paragraphs reassembled into continuous sentences.
- **Horizontal rules added** — asterisk-only separator lines between hours converted to `---`.
- **Order and naming retained** — files sorted numerically; base names unchanged except for `.pdf` → `.md` extension.


## Tooling

- `pdftotext` (Poppler) for text extraction.
- `convert.py` — local Python script that performed the initial conversion and cleanup.

## KL ideas summary + citation extraction (2026-08-15)

- `prompts/summarize_KL_ideas.md` — prompt spec for summarizing KL's *legal* ideas
  only (medical/health claims filtered out per-idea, not per-episode; legal holdings
  arising in a medical context, e.g. due-process right-to-refuse-treatment case law,
  are kept). Run against all 10 transcripts → `summaries/KL-ideas-Crrow.md` (463 lines, 77
  claim entries across 16 topics, 12 inline + 15 rolled-up flagged contradictions,
  each entry linked back to its source transcript with a locating quote).
- `prompts/extract_citations.md` — prompt spec for extracting legal/tax citations
  (SCOTUS/federal cases, USC/CFR, Treasury Decisions, IRS forms, constitutional
  refs, Acts of Congress, Executive Orders/Proclamations) for the shared master
  register at `~/Projects/citation-register/`. Never invents URLs — resolves via
  the register's `resolvers` templates or reuses an existing record; leaves the rest
  `[UNRESOLVED]`. Run against all 10 transcripts →
  - `MD/citations-sidecar.md` — human-readable, all episodes combined, grouped by
    category, with resolved/unresolved status and register membership per entry.
  - `~/Projects/citation-register/pending/KL_on_Crrow_2026-08-15.json` — proposed
    new entries only, in the register's schema (per its "don't edit register.json
    directly" workflow — awaiting human review before merge).
  - 31 cases, 5 USC sections, 7 constitution refs, 6 constitution clauses, 13 Acts
    of Congress, 2 Executive Orders/Proclamations, 1 IRS form, 1 secondary authority
    found; roughly two-thirds new to the register (this corpus skews toward
    citizenship/jurisdiction case law and 1933 emergency-powers statutes, not the
    register's existing Title 26/IRC-heavy content).
  - **`citation-conflicts.md`** — 10 flagged conflicts (case name spelling/year
    discrepancies, a Title 12 §95a-vs-§95b mismatch, a Title 15-vs-50 TWEA
    codification mismatch, "Proclamation 2040" vs. "Proclamation 24") that were
    deliberately left unresolved rather than silently picked — needs human review
    against primary sources before folding into `register.json`.

## Citation review pass (2026-08-15)

- `~/Projects/citation-register/pending/KL_on_Crrow_2026-08-15_REVIEW.md` — every
  entry in the pending file verified against Justia, Cornell LII, CourtListener, and
  the American Presidency Project. Outcome: ~24 ready to merge as-is, ~23 need a
  fill-in correction (mostly filling `null` cite/year/court/url fields, plus a few
  real fixes — see below), 2 need further human research, 2 recommended for
  dropping (unverifiable), 3 need recategorizing.
- **9 of the 10 flagged conflicts in `citation-conflicts.md` resolved** (Cohens v.
  Virginia, Evatt spelling, Ortiz party order, Sánchez Valle spelling+year,
  MacDonald/Tashiro v. Jordan, Myriad Genetics party framing, the §95a/§95b split,
  the Title 15-vs-50 TWEA codification, "Proclamation 24" being a mis-transcription
  of "2040"). **1 still open**: the *United States v. Austin Gary Cooper* year
  conflict — see `citation-conflicts.md` item 3 for the narrowed-but-unresolved
  detail (confirmed 1989–90 criminal conviction + 2003 civil injunction, neither
  matches episode 274's spoken "1996").
- Bonus finding: the register's own existing *Dred Scott v. Sandford* `year` field
  (1856) is wrong — should be 1857. Not a KL-transcript error; a pre-existing
  register data issue surfaced by this review.
- Also surfaced: *United States v. Slater* is ambiguous between two unrelated real
  1982 cases (needs the actual 274 transcript passage to disambiguate); *United
  States v. Valentine*'s party order is reversed from the real caption; "War Powers
  Act of March 1933" isn't a real distinct statute (drop recommended).
- **Schema change applied** (2026-08-15): added two new top-level categories to
  `citation-register/register.json` (currently empty — no data merged into them
  yet) — `foreign_statutes` (for the Cestui Que Vie Act, a real 1666 English statute
  miscategorized as a U.S. Act of Congress) and `presidential_proclamations` (for
  Proclamations 2039/2040, miscategorized as Executive Orders). Documented in
  `SCHEMA.md`; validated with `tools/validate_register.py`; logged in
  `CHANGELOG.md`.

## Merged into citation-register (2026-08-15, "Phase 0")

- `pending/KL_on_Crrow_2026-08-15.json` has been merged into
  `citation-register/register.json` via
  `citation-register/tools/apply_KL_on_Crrow_2026-08-15.py` (one-time script, kept
  in that repo). 62 actions applied: `cases` 47→69 (6 existing-record source-appends
  + 22 new, including a fix to the register's own pre-existing *Dred Scott* year
  error, 1856→1857), `usc_sections` 80→86, `acts_of_congress` 16→26,
  `constitution` 9→13, `constitution_clauses` 6→12, `irs_forms` 24→25,
  `secondary_authorities` 2→3, plus first entries in two new categories,
  `foreign_statutes` (0→1) and `presidential_proclamations` (0→2).
  `citation-register/tools/validate_register.py` passes clean post-merge.
- Both `pending/KL_on_Crrow_2026-08-15.json` and `_REVIEW.md` were **deleted**
  after the merge (repo convention — content preserved in that repo's
  `CHANGELOG.md` and `TBD_later.md`, and in this project's `citation-conflicts.md`).
- **Held back, not merged**: *United States v. Austin Gary Cooper* (year conflict
  still open — 274 says "1996," confirmed real proceedings are 1989–90 and 2003,
  neither matches) and *United States v. Slater* (ambiguous between two unrelated
  real 1982 cases — needs the actual 274 transcript passage to disambiguate). Both
  logged as open items in `citation-register/TBD_later.md` (items 4–5) rather than
  guessed into the register.
- **Dropped, not merged**: *MacDonald v. Jordan* (couldn't verify it exists — likely
  a conflation with *Tashiro v. Jordan*, which **was** added). Logged in
  `TBD_later.md` (item 6).
- **Confirmed no impact on dave_champion's published site** — its build reads its
  own local `citations/link_register.json`, not `citation-register/register.json`,
  and isn't wired up to it yet.

## "The War Powers Act, 1933" — re-added with sourcing (2026-08-15, same day)

The drop decision above for "War Powers Act of March 1933" was reversed: added to
`citation-register/register.json`'s `acts_of_congress[]` as `"The War Powers Act,
1933"`, sourced to CRS Report 95-753 ("The Withdrawal of Gold from Public
Circulation, 1933-1934: History and Analysis," 1996 —
https://www.everycrsreport.com/files/19960820_95-753_9f0fe5a5990563d678b0867f5693e5da564e1d24.pdf),
which itself calls it the "so-called 'War Powers Act of 1933.'" The record carries
an explicit `caveat` field: **not an actual Act of Congress**, refers to the
amendment made to Trading with the Enemy Act §5(b) by the Emergency Banking Relief
Act — plus a `see_also` cross-reference to both of those real, already-registered
acts. Episodes 256/484 are attributed to this record via `sources[]`. Convention
going forward (noted in `citation-register/CHANGELOG.md`): any project citing "War
Powers Act, 1933" or similar phrasing should append a source to this same record
rather than create a duplicate. `citation-conflicts.md` updated to match.

## Architecture follow-up (parked, not started)

Discussed a plan to make `dave_champion`'s local `link_register.json` an actual
subset of `citation-register/register.json` (git submodule + a project-filtered
view in the build scripts, since dave_champion's readers shouldn't see
KL_on_Crrow-only citations), and to extend the same model to
`transcription-agent/publisher`'s `citations.py`. Explicitly parked as its own
dedicated follow-up, not part of this pass:
- **Prerequisite — DONE, verified and merged (2026-08-15)**:
  `dave_champion/books/american-tax-bible/new_citations.md` turned out to have 328
  citations across 8 categories (not just the ~63 cases originally estimated).
  Verified via 6 parallel agents against Justia, CourtListener, Cornell LII,
  OpenJurist, govinfo.gov, congress.gov, and direct book-PDF extraction for
  OCR-garble resolution; user reviewed the resulting open-items HTML tool and
  authorized accepting all the review's best-guess resolutions (source book is
  low-priority — speed over perfection). Merged into `citation-register/register.json`
  via `tools/apply_dave_champion_atb_2026-08-15.py`: `cases` 69→133,
  `usc_sections` 86→274, `cfr_sections` 34→47, `constitution` 13→14,
  `constitution_clauses` 12→16, `irs_forms` 25→35, `acts_of_congress` 26→33. Full
  detail in `citation-register/CHANGELOG.md`. Notable: discovered and fixed 5
  cross-book duplicate acts (Book #1 had already registered several of the same
  acts under generic unverified links — these were enriched with Book #2's
  occurrences and upgraded to specific verified Statutes-at-Large/Pub.L.
  citations, rather than creating duplicates). A further cross-book dedup
  opportunity this surfaced but didn't resolve is logged in `TBD_later.md` item 8.
  `pending/dave_champion_american-tax-bible_2026-08-15_REVIEW.md` and its
  companion open-items HTML tool were both deleted post-merge per convention.
- **dave_champion wiring**: submodule `citation-register` into `dave_champion/citations/`;
  update `books/*/build_html.py` and `citations/build_register_html.py` to read the
  submodule's data, filtered to `sources[].project` starting with `dave_champion/`.
  Submodule = corrections propagate only when someone bumps the pin and rebuilds,
  not automatically — flagged as a deliberate choice, not the CI-automated
  alternative.
- **transcription-agent/publisher wiring**: `citations.py` is regex + hardcoded
  Python dicts (`_FORM_URLS`, `_CASE_LINKS`), not JSON-driven like the books —
  needs its own refactor (generate the dicts from the submodule at build/import
  time, or query the register directly) with its test suite
  (`publisher/tests/test_citations.py`) kept green.
- This touches a **live public GitHub Pages site** (dave_champion) — any of the
  above should be tested locally before deploy.

## Correction: KL_on_RiceRadio is a real sibling project, not a stale name (2026-08-15)

While updating `citation-register`'s docs, initially and **incorrectly** treated
every "KL_on_RiceRadio" reference in that repo's `SCHEMA.md`/`README.md` and in
`dave_champion/WAYPOINT.md` as a leftover placeholder name for *this* project
(`KL_on_Crrow`) and renamed them accordingly. That was wrong: `KL_on_RiceRadio` is
a genuinely separate, real, actively-worked sibling project at
`~/Projects/kl/KL_on_RiceRadio/` — same speaker "KL," a different show
(RiceTVX/Stranger Than Fiction, 13 `.txt` transcripts), with its own
`prompts/summarize_KL_ideas.md` + `prompts/extract_citations.md` (adapted from
this project's) and its own completed idea-summary,
`summaries/KL-ideas-RiceRadio.md`. It has **not** had a citations pass run against
`citation-register` yet. All the incorrect renames were reverted and corrected
across `citation-register/SCHEMA.md`, `citation-register/README.md`, and
`dave_champion/WAYPOINT.md` to properly distinguish the two real KL projects
rather than merge their identities.

## Still open

- Spot-check episodes 256/274/285 in `summaries/KL-ideas-Crrow.md` — the agent that
  produced it read those three directly after some of its own subagents stalled;
  worth an extra look before treating the summary as final.
- `KL_on_RiceRadio` (sibling project, see correction above) has a completed
  idea-summary but no citation-extraction/verification/merge pass yet — same
  Phase 0/Phase 1 treatment this project got would apply there too, whenever
  that project's owner wants it done.
