# Prompt: Extract legal/tax citations from the Crrow777 transcripts

You are scanning interview transcripts for citations to authoritative legal/tax
sources so they can be folded into the shared master register at
`~/Projects/citation-register/register.json` (schema: that repo's `SCHEMA.md`).

## Input

All files in `transcripts/MD/*.md` (episodes: 256, 274, 285, 298, 374.5, 393.5,
394.5, 484, 551, 599). Attribute every citation to the episode number and, where
possible, the speaker who said it (usually `>>KL:`, but capture it regardless of
speaker — Crow/Jason may also cite something).

## What counts as a citation

- **SCOTUS / federal court cases** — by name ("Brushaber v. Union Pacific
  Railroad"), by reporter cite ("240 U.S. 1"), or both.
- **U.S. Code / IRC sections** — "26 U.S.C. § 61", "Section 3401", "26 USC 7701".
- **CFR sections** — "26 CFR 1.1-1".
- **Treasury Decisions** — "T.D. 8734", "Treasury Decision 2313".
- **IRS decisions/rulings, Revenue Rulings, IRS forms** — "Form 1040", "Rev. Rul.
  ...".
- **Constitutional references** — "16th Amendment", "Article I, Section 8, Clause
  1".
- **Acts of Congress, Executive Orders, secondary authorities** (dictionaries,
  IRM, Cumulative Bulletin, etc.) if named.

Capture a citation even if KL's spoken form is informal or approximate (e.g. "the
Brushaber case", "section thirty-four-oh-one") — normalize it to canonical form in
the record, but keep the as-spoken text as `matched_by` context.

## Do NOT invent URLs

Never fabricate or guess a source URL. For USC/CFR/Treasury Decisions, use the
resolver templates already defined in `citation-register/register.json`'s
`resolvers` block (read that file first). For a case, form, act, etc. with no
resolver formula, check whether it already exists in `register.json` — if so, reuse
its `url` and other fields; if not, leave `url` as `null` and flag it for manual
verification rather than guessing.

## Output — two files

### 1. Human-readable sidecar (for this project)

`transcripts/MD/citations-sidecar.md` — one combined file across all 10 episodes,
grouped by category (cases, USC sections, CFR sections, Treasury Decisions,
constitution, IRS forms, acts/EOs, secondary authorities), each entry showing:

- Citation (canonical form) + the as-spoken/as-written text if it differs.
- Episode number(s) it appears in, with a locating quote.
- URL if resolved, or `[UNRESOLVED — needs manual verification]` if not.
- Whether it already exists in the master register (`register.json`) or is new.

### 2. Pending file for the master register

`~/Projects/citation-register/pending/KL_on_Crrow_<YYYY-MM-DD>.json` — **only new
citations not already present in `register.json`**, in that repo's per-category
record shape (see `SCHEMA.md`), each with a `sources` entry:

```json
{"project": "KL_on_Crrow", "matched_by": "transcript-scan (extract_citations.md)",
 "episodes": ["256", "484"]}
```

Do not edit `register.json` directly — per its own README/SCHEMA, additions go
through `pending/` for human review.

## Notes

- If a citation already exists in `register.json` but this project cites it too,
  still record that as a new `sources` entry to append (in the pending file) rather
  than skipping it — provenance across projects is the point of the `sources[]`
  array.
- If two episodes give conflicting info about the same citation (e.g. different
  case name spellings), don't silently pick one — note the conflict in the sidecar
  so a human can resolve it, consistent with the register's `conflicts[]`
  convention.
- This pass is independent of the KL-ideas summary — see
  `prompts/summarize_KL_ideas.md` for that one.
