# Whole-Bible divine-reference and grammar audit — status 14 December 2026

## Status

The audit is **in progress**. The latest canonical artifact is the GitHub `main` EPUB at commit `a08fbf7bdcfd2204894a7db7997dd7e8431e61cd`, SHA-256 `60e54bd150cfa7bfa7fd21db71c5ce5561556cc45462cda7274347464cd8a937`. A first five-verse correction batch has now been released as canonical SHA-256 `9394e12410c24e82147f48a85f723ba127833d029eee3ab96655bdf0108bfd99`. It does **not** mean the full 31,102-verse review is complete.

The accompanying [masculine-pronoun review queue](2026-12-14-masculine-pronoun-review-queue.tsv) lists every verse in the released corpus containing `he`, `him`, `his`, or `himself`, with adjacent verse context and a review status. It is a discovery and tracking aid, not an error list: many entries refer correctly to Yeshua, named men, or other masculine referents. At this point 9,674 verses are in the queue; five have been resolved in the first batch and the remaining entries still require contextual adjudication.

## First release batch

| Reference | Finding | Released treatment |
|---|---|---|
| Isaiah 26:3 | Singular indefinite “whoever/they” had incorrect third-person singular verb agreement. | “because they trust in you.” |
| Isaiah 26:5 | Context continues the explicit YHWH subject from verse 4; the Hebrew verbs are singular. | Replaced four ambiguous divine “he” subjects with “YHWH.” |
| Psalms 147:10 | YHWH remains the subject in the surrounding passage; singular verb in Hebrew. | “YHWH takes no pleasure…” |
| Proverbs 15:9 | Contrast is about what YHWH rejects and whom YHWH loves; Hebrew verb is singular. | “but YHWH loves…” |
| 2 Corinthians 11:20 | Singular “they” refers to “a person”; four verbs incorrectly had an extra `s`. | “they bring/devour/take/exalt/strike.” |

Hebrew checks consulted for Isaiah 26:5, Psalm 147:10, and Proverbs 15:9: [Isaiah 26:5 Hebrew analysis](https://biblehub.com/text/isaiah/26-5.htm), [Psalm 147:10 Hebrew analysis](https://biblehub.com/text/psalms/147-10.htm), and [Proverbs 15:9 Hebrew analysis](https://biblehub.com/text/proverbs/15-9.htm). The change records explain each contextual decision.

## Review method and safeguards

1. Fetch the canonical translation repository and verify its published GitHub `main` state before review. The canonical EPUB, its SHA-256, and release history are the source of truth; local working translation files are not assumed current.
2. Extract all 31,102 verse records and scan for masculine pronouns, divine names/titles, singular-they agreement, and grammar patterns. These scans discover candidates only.
3. Read each candidate with nearby verses and identify its grammatical antecedent. Check Hebrew/Greek evidence when a divine referent or verb agreement depends on it. Keep clear human and Yeshua references masculine. Do not replace every pronoun mechanically.
4. Record each case as confirmed, corrected, valid as written, or unresolved. Do not release unresolved cases. Preserve exact before/after text and rationale.
5. Apply only exact approved verse changes to the canonical EPUB and editable source, archive the old EPUB, and assert that the whole-corpus diff is limited to the approved references. Validate EPUB structure, links, counts, and hashes.
6. Regenerate the public reader JSON, downloadable EPUBs, web/mobile update feed, and mobile release pin from the new canonical hash. Verify the deployed Netlify branch and live feed. Text-only changes do not require a new executable mobile build if the existing update mechanism accepts the feed; verify that behavior and do not claim device testing unless performed.
7. Append the same release provenance and exact changes to the public repository and print handoff ledger. A print handoff is not an updated/typeset print master.

## Review progress and limits

The 9,674-verse queue is a concrete denominator for the pronoun track, not a claim that those verses are errors. The completed first batch covers five references. All other entries remain pending until they have been read in context. A separate grammar track must also cover the full corpus, including agreement, articles, tense, sentence structure, and malformed text. Automated grammar flags can be false positives and are not approved edits.

The first-pass pattern scan found 21 apparent singular-they/third-person-verb candidates before adjudication; most require distinguishing actual agreement errors from nouns ending in `s`, modal constructions, plural subjects, and embedded-clause subjects. Isaiah 26:3 and 2 Corinthians 11:20 were confirmed in the released batch. Remaining candidates will be dispositioned individually in the audit tracker before any later correction release.

## Cross-repository release status

Canonical EPUB and fallback: released in this commit. Website/Netlify source, deployed EPUB copies, web reader corpus, primary mobile feed, and native app release pin: pending this downstream synchronization. Print handoff: pending appended release record. Each will be marked complete only after hashes and the five displayed verses have been verified at their destination.
