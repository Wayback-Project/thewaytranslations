# Whole-Bible divine-reference and grammar audit — status 14 December 2026

## Status

The audit is **in progress**. Two correction batches covering 17 references have been prepared from the current GitHub `main` baseline. The new canonical SHA-256 is `795ce847c69f80c6877b63bdbaebaefcf51ea1a789b5f32d0aea4050eaf5510b`. This does **not** mean the full 31,102-verse review is complete.

The accompanying [masculine-pronoun review queue](2026-12-14-masculine-pronoun-review-queue.tsv) lists every verse in the released corpus containing `he`, `him`, `his`, or `himself`, with adjacent verse context and a review status. It is a discovery and tracking aid, not an error list: many entries refer correctly to Yeshua, named men, or other masculine referents. At this point 9,673 current verses containing masculine pronouns are in the queue. These are not all errors; three are marked resolved in released batches and 9,670 remain to be contextually adjudicated. The 17 correction references are documented in two exact change reports.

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

The 9,673-verse queue is a concrete denominator for the current masculine-pronoun track, not a claim that those verses are errors. Two batches have released 17 verse changes. The current pronoun queue marks three pronoun-bearing entries as resolved and 9,670 as pending contextual decisions. A separate grammar track must also cover the full corpus, including agreement, articles, tense, sentence structure, and malformed text. Automated grammar flags can be false positives and are not approved edits.

The first-pass pattern scan found 21 apparent singular-they/third-person-verb candidates before adjudication; most require distinguishing actual agreement errors from nouns ending in `s`, modal constructions, plural subjects, and embedded-clause subjects. Isaiah 26:3, 2 Corinthians 11:20, and the 12 follow-up references listed in the release report were confirmed and released. A refreshed direct-word scan flags 30 verse records. Context review classifies 25 as grammatical/no change from this scan, one as already corrected, and four as proposals: Judges 8:35, Job 37:7, Isaiah 50:4, and Ezekiel 33:12. The current-wording ledger is [here](2026-12-15-singular-they-candidates.tsv); rationale for each proposal and the broader open issues are in [open editorial proposals](2026-12-15-open-editorial-proposals.md).

## Cross-repository release status

Both digital correction batches are live and verified as of 14 December 2026. The 17 exact changes match across the canonical EPUB, Netlify reader and EPUB downloads, primary mobile update feed, public GitHub fallback, and the native app's pinned feed metadata.

- Canonical Scripture artifact commit: `300f37c777b18bf361c133e0284fd4c9fd99f425`; EPUB SHA-256 `795ce847c69f80c6877b63bdbaebaefcf51ea1a789b5f32d0aea4050eaf5510b`.
- Production website branch commit: `27ad75bbdf14e7677fce992756a8ad8d2e55edde`. The public EPUB download returned HTTP 200 and matched the canonical EPUB byte hash. All 17 changed reader entries were fetched live and matched exact wording and source SHA.
- Production primary mobile feed: release `way-795ce847c69f80c6`, content SHA-256 `9f83b2bcd91fa2b554fdb1d3df20429a5de1184f7a2cbda6df799d7c9a3a17e4`; complete live payload checksum verified.
- Public canonical fallback: release `canonical-795ce847c69f80c6`, content SHA-256 `4c7d038966f85580806b24c0a61d0e8b5d7a425449b94f1871d068ad9ac6a4e2`; live manifest and payload checksum verified.
- Native app metadata pin updated at `drafthead/biblewithoriginalnamesMobileApp` commit `f3a7eb658051f16701e5438ed1337a881aff0930`. The generated reader package was synchronized locally; reader-release, Corinthians, original-name, and seamless-update checks passed. This was a content-only release: no new executable was built and no physical phone was tested.
- Print handoff: both correction batches, exact before/after text, rationale, and current release provenance are appended to “For Print Update — Bible with Original Names.” The full print Word master, typeset PDF, and physical proof have not been updated or proofed.

The whole-Bible contextual review remains in progress. The current queue has 9,673 pronoun-bearing verse records: three resolved in released changes and 9,670 awaiting contextual decisions. The refreshed singular-they scan has four proposed corrections, 25 no-change dispositions, and one already released correction. These are not counts of additional confirmed errors. The broader grammar review across all 31,102 verses is also incomplete.
