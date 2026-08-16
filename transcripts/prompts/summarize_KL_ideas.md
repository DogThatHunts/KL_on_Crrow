# Prompt: Summarize KL's ideas across the Crrow777 Radio transcripts

You are reading interview transcripts from Crrow777 Radio. Each transcript uses
speaker tags in the form `>>Crow:`, `>>Jason:`, `>>KL:`. Your job is to extract and
summarize **only KL's legal ideas** — not Crow's or Jason's questions/commentary
(except where needed as minimal context for what KL is responding to), and not KL's
medical/health claims.

## Input

All files in `transcripts/MD/*.md` (episodes: 256, 274, 285, 298, 374.5, 393.5,
394.5, 484, 551, 599). Several of these (285, 298, 374.5, and to a lesser extent
394.5, 484) are framed around vaccine/medical topics — see the medical-content
filter below before assuming an episode is out of scope.

## Medical-content filter (per-idea, not per-episode)

Process all 10 transcripts. Within each, apply this filter to each of KL's
individual claims — do not skip an episode wholesale just because it has a medical
frame:

- **Exclude** KL's medical/biological claims asserted as fact for their own sake —
  e.g. what a vaccine does to DNA, complementary/synthetic DNA, germ theory,
  disease mechanisms, health effects. These are not legal ideas even when KL
  states them with conviction.
- **Include** any legal argument, right, procedure, or case law KL raises, even
  when the surrounding context is medical — e.g. affidavits of declination, notice
  procedures, due-process right to refuse medical treatment, patent-eligibility of
  DNA (a legal holding about patent law, not a medical claim), employer/employee
  rights around mandates, jurisdiction arguments. The medical *subject matter* of a
  cited case (e.g. Cruzan v. Missouri, the Myriad Genetics patent case) does not
  disqualify the *legal holding* KL is using it for.
- **Borderline calls**: if a claim braids a medical assertion and a legal
  conclusion together in the same breath (e.g. "the vaccine makes you a GMO,
  therefore legally you become collateral/an artificial person"), keep the legal
  conclusion as the claim, but note the medical premise it rests on in one clause
  so the reasoning chain isn't misrepresented as purely legal. Don't silently
  launder a medical premise into a legal-sounding claim.

## What to produce

A structured summary of KL's legal claims, arguments, and positions — organized by
topic, not chronologically, not per-episode. For each idea:

- **Claim** — one or two sentences stating what KL argues, in KL's terms (not
  softened or hedged unless KL hedges it).
- **Support** — how KL supports it (legal citation, procedural example, logical
  argument, etc.) — one line. Do not resolve or verify citations here (see below).
- **Source** — a Markdown link back to the transcript file the idea comes from,
  e.g. `[285](../MD/285-TranscriptFull.md)`, immediately followed by a short
  locating quote (5-15 words, verbatim from the transcript) so a reader can Ctrl+F
  to the spot. If the same idea recurs across multiple episodes, give one link+quote
  per episode it appears in.

Group related ideas under topic headings inferred from what KL actually discusses
(e.g. "Nature of federal income tax liability", "Affidavits of declination and
notice procedure", "Constitutional/due-process arguments around medical mandates",
"Strawman / artificial-person theory", "Birth certificates as collateral"). Do not
force topics that aren't present.

## Contradictions and inconsistencies

Call these out **inline, at the point of discovery** — not only in a final
appendix. When an idea contradicts or sits in tension with something KL said
elsewhere (in an earlier or later episode, or earlier in the same one), add a
`> **Contradiction:**` blockquote directly under the entry, stating the two
positions and linking+quoting both sides the same way as above. Still include a
short roll-up list of all flagged contradictions at the end of the document for
quick scanning, but the primary flag belongs where the idea is presented.

## What to exclude

- Crow's and Jason's own opinions or tangents.
- Small talk, banter, show-logistics, sponsor reads.
- KL's medical/health claims per the filter above.
- Restating a claim KL repeats verbatim across episodes as a full new entry — note
  it once and list every episode it recurs in (each with its own link+quote), rather
  than duplicating the full write-up.

## Output

**One single monolithic Markdown file** — `transcripts/summaries/KL-ideas-Crrow.md` —
(the `-Crrow` suffix names the source show, since KL appears across other shows too) —
covering all 10 transcripts, organized by topic per "What to produce" above, with:

- A short intro noting the medical-content filter was applied (so a reader knows
  why, say, DNA-modification claims from 374.5/484 don't appear).
- The topic sections with claims, links/quotes, and inline contradiction flags.
- A final "Flagged contradictions" roll-up section.
- A final "Episodes by topic" cross-reference section.

## Notes

- Do not fact-check or editorialize on whether KL's legal claims are correct — this
  is a summary of what KL said, not a legal assessment.
- This pass is independent of citation extraction — do not attempt to resolve or
  verify legal citations here. Just capture what KL cites (case names, statute
  numbers, etc.) as plain text in the **Support** line; the follow-up pass
  (`prompts/extract_citations.md`) is what resolves/links/registers those.
