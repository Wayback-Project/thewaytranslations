# Whole-Bible divine-reference and grammar audit — status 14 December 2026

## Status

The audit is **in progress**. Two correction batches covering 17 references have been prepared from the current GitHub `main` baseline. The new canonical SHA-256 is `795ce847c69f80c6877b63bdbaebaefcf51ea1a789b5f32d0aea4050eaf5510b`. This does **not** mean the full 31,102-verse review is complete.

The accompanying [masculine-pronoun review queue](2026-12-14-masculine-pronoun-review-queue.tsv) lists every verse in the released corpus containing `he`, `him`, `his`, or `himself`, with adjacent verse context and a review status. It is a discovery and tracking aid, not an error list: many entries refer correctly to Yeshua, named men, or other masculine referents. At this point 9,673 current verses containing masculine pronouns are in the queue. These are not all errors; 9,672 entries remain to be contextually adjudicated, and one already-corrected verse remains because it contains a human masculine referent. The 17 correction references are documented in two exact change reports.

## First release batch

| Reference | Finding | Released treatment |
|---|---|---|
| Isaiah 26:3 | Singular indefinite “whoever/they” had incorrect third-person singular verb agreement. | “because they trust in you.” |
| Isaiah 26:5 | Context continues the explicit YHWH subject from verse 4; the Hebrew verbs are singular. | Replaced four ambiguous divine “he” subjects with “YHWH.” |
| Psalms 147:10 | YHWH remains the subject in the surrounding passage; singular verb in Hebrew. | “YHWH takes no pleasure…” |
| Proverbs 15:9 | Contrast is about what YHWH rejects and whom YHWH loves; Hebrew verb is singular. | “but YHWH loves…” |
| 2 Corinthians 11:20 | Singular “they” refers to “a person”; four verbs incorrectly had an extra `s`. | “they bring/devour/take/exalt/strike.” |

Hebrew checks consulted for Isaiah 26:5, Psalm 147:10, and Proverbs 15:9: [Isaiah 26:5 Hebrew analysis](https://biblehub.com/text/isaiah/26-5.htm), [Psalm 147:10 Hebrew analysis](https://biblehub.com/text/psalms/147-10.htm), and [Proverbs 15:9 Hebrew analysis](https://biblehub.com/text/proverbs/15-9.htm). The change records explain each contextual decision.

## Second release batch

The follow-up batch addresses Leviticus 16:17; Leviticus 25:26; Numbers 35:8; Ezra 1:4; Job 12:14; Psalms 57:3; Isaiah 19:17; Isaiah 44:13; Jeremiah 5:28; Daniel 5:21; John 16:2; and 1 Corinthians 14:5. It includes singular-they agreement repairs, explicit YHWH/Elohim subjects where the context is clear, and a Jeremiah 5:28 verb phrase checked against Hebrew morphology. Exact before/after wording and rationale are in the [follow-up release report](2026-12-14-grammar-divine-reference-followup.json) and [editor note](../../editor-notes/consistency/2026-12-14-grammar-divine-reference-followup.md).

## Review method and safeguards

1. Fetch the canonical translation repository and verify its published GitHub `main` state before review. The canonical EPUB, its SHA-256, and release history are the source of truth; local working translation files are not assumed current.
2. Extract all 31,102 verse records and scan for masculine pronouns, divine names/titles, singular-they agreement, and grammar patterns. These scans discover candidates only.
3. Read each candidate with nearby verses and identify its grammatical antecedent. Check Hebrew/Greek evidence when a divine referent or verb agreement depends on it. Keep clear human and Yeshua references masculine. Do not replace every pronoun mechanically.
4. Record each case as confirmed, corrected, valid as written, or unresolved. Do not release unresolved cases. Preserve exact before/after text and rationale.
5. Apply only exact approved verse changes to the canonical EPUB and editable source, archive the old EPUB, and assert that the whole-corpus diff is limited to the approved references. Validate EPUB structure, links, counts, and hashes.
6. Regenerate the public reader JSON, downloadable EPUBs, web/mobile update feed, and mobile release pin from the new canonical hash. Verify the deployed Netlify branch and live feed. Text-only changes do not require a new executable mobile build if the existing update mechanism accepts the feed; verify that behavior and do not claim device testing unless performed.
7. Append the same release provenance and exact changes to the public repository and print handoff ledger. A print handoff is not an updated/typeset print master.

## Review progress and limits

The 9,673-verse queue is a concrete denominator for the current masculine-pronoun track, not a claim that those verses are errors. Two batches have resolved 17 references. All other entries remain pending until they have been read in context. A separate grammar track must also cover the full corpus, including agreement, articles, tense, sentence structure, and malformed text. Automated grammar flags can be false positives and are not approved edits.

The first-pass pattern scan found 21 apparent singular-they/third-person-verb candidates before adjudication; most require distinguishing actual agreement errors from nouns ending in `s`, modal constructions, plural subjects, and embedded-clause subjects. Isaiah 26:3, 2 Corinthians 11:20, and the 12 follow-up references listed in the release report were confirmed and released. A current high-recall lexical scan still flags 30 verse records for `they` followed by an `-s` form; most may be valid plural constructions or other false positives and remain pending contextual review. The candidate list is in [singular-they agreement candidates](2026-12-14-singular-they-agreement-candidates.tsv). Remaining candidates will be dispositioned individually before any later correction release.

## Cross-repository release status

The first five-verse batch is live verified. The twelve-verse follow-up is being synchronized as the current content release; canonical release is complete, but production and mobile metadata are not marked current until live hashes and all 12 target verses pass.

- Canonical Scripture artifact commit: `2e08f1a171f22bc99bc8ce0971dc3b2b8f7a51eb`; EPUB SHA-256 `9394e12410c24e82147f48a85f723ba127833d029eee3ab96655bdf0108bfd99`.
- Production website branch commit: `b8892810e4c4fd940d9f07fbfb0bf955c80401d1`. The public EPUB download and five live reader entries were fetched and verified against the canonical SHA/text.
- Production primary mobile feed: release `way-9394e12410c24e82`, content SHA-256 `732bd98cfaf8dca1f9255020e69d6e6e358e0f1ab915bc0b63ee7179e097fb7c`; complete live payload checksum verified.
- Public canonical fallback: release `canonical-9394e12410c24e82`, content SHA-256 `586e892b2c3772d2d2bfb7f6fb9c29c94a20da36d7cf4084c52125883fae432f`; live manifest verified.
- Native app metadata pin updated at `drafthead/biblewithoriginalnamesMobileApp` commit `a4ba236`. The generated reader package was synchronized locally; reader-release, Corinthians, original-name, and seamless-update checks passed. This did not build an executable or test a physical phone.
- Print handoff: five exact entries and release provenance appended to the maintained print register. The full print Word master, typeset PDF, and physical proof have not been updated.

The whole-Bible contextual review remains in progress. The remaining 9,672 queue entries still require individual decisions and no-change dispositions.
