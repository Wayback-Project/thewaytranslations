# EPUB Refresh Instructions

## Canonical electronic authority

By editor direction for the September 2026 release line, `current-form-documents/the-way-current.epub` is the authoritative electronic reading edition. The files under `original-documents/` are older working sources and must not be used to overwrite the current-form EPUB unless a later explicit reconciliation decision says otherwise.

There is one current whole-Bible artifact in this directory: `the-way-current.epub`. Older instructions referring to a separate `newtestament.epub` are obsolete.

## Release procedure

1. Begin from the current canonical EPUB.
2. Make only editor-approved changes and maintain an exact before/after ledger.
3. Archive the prior EPUB under `rendered-documents-history/<YYYY-MM-DD_HHMMUTC>/` before replacement.
4. Validate ZIP integrity, `mimetype` placement/compression, 66 canonical books, 1,189 chapters, verse inventory, XML, internal links/anchors, and terminology/formatting checks.
5. Record the actual SHA-256 of the finished binary in this directory's README and the repository README.
6. Append the archive transaction to `rendered-documents-history/LOG.md`.
7. Synchronize downstream readers from the exact finished EPUB; do not maintain a separate hand-edited Bible text in the reader.

## 2026-09-10 consistency release

The completed whole-Bible divine-pronoun consistency release contains **1126** reviewed verse-level edits. Canonical SHA-256: `71a0b125ed27706bd4318d075d53e249388ed5a36fdc5f0a2d754a8e0ea1ada5`. See `../editor-notes/consistency/2026-09-10-whole-bible-divine-pronouns.md` and `../change-logs/reports/2026-09-10-whole-bible-divine-pronoun-consistency.json`.

The prior canonical artifact (SHA-256 `04722fbaeb2b5394df83a4a4c9056a7edc6dfe4f00b0d4ccc8630880bb69eb15`) is archived at `../rendered-documents-history/2026-09-10_0352UTC/the-way-current.epub`.

Current `<<` / `>>` formatting artifact count in the canonical EPUB is **0**.

## Existing terminology carried forward

The September 2026 release line also carries forward the accepted source-sensitive terminology rule: `satan` / `ha-satan` / `Satanas` → **the Adversary**; `diabolos` → **the Slanderer**; `daimonion` remains **demon**. Earlier Yeshua-sayings work already present in the current-form EPUB is preserved unchanged except where a verse is listed in the exact consistency ledger.

## 2026-09-14 English article grammar consistency

A whole-Bible `a`/`an` audit corrected **38** genuine English article-agreement errors while retaining **29** pronunciation-based exceptions. No theological or lexical wording was changed. Canonical SHA-256: `bfd2e746afdb810d4b0b35abf66fe71da394abee77099f9c8f481102ab242f53`. See `../editor-notes/consistency/2026-09-14-english-article-grammar-consistency.md` and `../change-logs/reports/2026-09-14-english-article-grammar-consistency.json`.

## 2026-09-14 Psalms and Proverbs inclusive human/divine pronouns

A source-sensitive reviewed release corrected **254** verse-level pronoun/inclusive-language inconsistencies in Psalms and Proverbs only. Actual male persons and male kinship/royal referents were preserved; Psalm 110:5–7 remains explicitly unresolved. Unmistakably divine masculine pronouns were replaced by the established divine name/title. Canonical SHA-256: `feb0a7ad83de3c31df389a61db02dda4b5eecf2655caaad7cda4be911df3f55a`. See `../editor-notes/consistency/2026-09-14-psalms-proverbs-inclusive-pronouns.md` and `../change-logs/reports/2026-09-14-psalms-proverbs-inclusive-pronouns.json`.

## 2026-09-14 Ecclesiastes inclusive language + Isaiah 1:16

A whole-book Ecclesiastes review corrected generic-human pronoun chains, unmistakable divine-pronoun remnants, and contextually inappropriate `brokenness` renderings. Source-marked male referents were preserved. Isaiah 1:16 was separately corrected to `Put away the harm of your doings ... Cease doing harm.` Canonical SHA-256: `0e66242a07b5303337f90078ae8639a1fca264031b63962fb109f79033e48c30`. See `../editor-notes/consistency/2026-09-14-ecclesiastes-inclusive-language-isaiah-harm.md` and `../change-logs/reports/2026-09-14-ecclesiastes-inclusive-language-isaiah-harm.json`.

## 2026-09-14 Lexicon update — prior AI wording cleanup

Finite 369-verse release repairing prior AI lexical flattening and 23 hand-reviewed generic-person pronoun chains. No heuristic divine-pronoun or broad masculine-term rewrites were included. Canonical SHA-256: `d48ec5b7da0db10c7c44c518793228dc5b2d69edc6e57de838486d2aefbcf62f`. See `../editor-notes/consistency/2026-09-14-lexicon-update-ai-cleanup.md` and `../change-logs/reports/2026-09-14-lexicon-update-ai-cleanup.json`.

## 2026-09-15 Romans structural mapping and malformed-English correction

Controlled release: corrected malformed English at Romans 5:19, 8:9, and 14:2; restored Romans 14:23 and Romans 16:25–27 to a coherent verse structure while preserving Romans 16:24 and the existing doxology wording; removed one pre-existing duplicate Genesis 24:4 paragraph while preserving the canonical “my kin” wording. NT unique verse paragraphs are now 7,957 / 7,957 and the 31,102 search records contain no duplicate verse references. Canonical SHA-256: `edd3182ff57b54471505189628b82238c85d2d9c8b4edbba14339695eac827cd`. See `../editor-notes/consistency/2026-09-15-romans-structural-cleanup.md` and `../change-logs/reports/2026-09-15-romans-structural-cleanup.json`.

## 2026-09-26 Direct evil → brokenness / broken release

Finite 124-verse canonical release from the approved whole-Bible terminology review. Only the lexical word `evil` was changed: noun/abstract slots → `brokenness`; adjective/predicate/substantive-adjective slots → `broken`. No contextual phrase rewrites. Canonical SHA-256: `6a3a0dbc91949b082fdcf7c93d0832fe6762440933d8528009cf44b2271dfb92`. See `../editor-notes/consistency/2026-09-26-evil-to-brokenness-direct-release.md` and `../change-logs/reports/2026-09-26-evil-to-brokenness-direct-release.json`.

## 2026-09-29 Divine-language final release

Finite 176-verse release from the frozen final review: 124 divine-pronoun edits, 40 divine `King` → `Sovereign`, 11 active divine-rule `kingdom` → `reign`, and Daniel 7:27's source/collective correction. Psalm 45:6 remains unchanged. No unrelated Scripture cleanup. Canonical SHA-256: `aec31f9c9248cd42913c561c4cd5155fb35c39dddc657b16e53c370edff7a615`. See `../editor-notes/consistency/2026-09-29-divine-language-release.md` and `../change-logs/reports/2026-09-29-divine-language-release.json`.

## 2026-09-30 Daniel 7 kingdom residual → reign correction

Exact three-verse follow-up after a fresh whole-Bible `kingdom/kingdoms` residual audit. Daniel 7:18, 7:22, and the singular rule/authority terms in 7:27 use `reign`; human/geopolitical kingdoms remain `kingdom`, including Daniel 7:23-24 and `kingdoms under the whole sky` in 7:27. Canonical SHA-256: `91b1daa6b2f796ebf4fd3c149cf4fabc8faabba796f0063bdb6ab8e0565492d7`. See `../editor-notes/consistency/2026-09-30-kingdom-residual-release.md` and `../change-logs/reports/2026-09-30-kingdom-residual-release.json`.

## 2026-09-30 quotation nesting spacing normalization

Finite 19-verse Genesis typography correction from the whole-Bible quotation audit. Only whitespace between nested curly quotation marks changed; no words or quotation levels changed. Dense straight-quote candidates with legitimate nested speech were retained. Canonical SHA-256: `a1493bfd9f38181c5e552880f7156ef609a8e83550ee459d9ed01db4b3db1c89`. See `../editor-notes/consistency/2026-09-30-quotation-spacing-release.md` and `../change-logs/reports/2026-09-30-quotation-spacing-release.json`.

## 2026-10-12 Luke 2:52 “the people”

One-verse release replacing “Elohim and people” with “Elohim and the people.” New EPUB SHA-256: 3b67b7bded16824e5a32e5a100bd4e52b0dffc1fa2ff62997aa6c66692ef9a1e. No other Scripture changes.

## 2026-10-12 NT divine-referent residual release

45 exact God/Father/YHWH/Cosmic Parent pronoun corrections; 1 Peter 4:19 among them. Yeshua and other real male pronouns retained. New canonical EPUB SHA-256: 93c1cc170a04ba917b779249059e69e4ff01104a806cbb916c3a325c12eb1af6. See editor-notes/consistency/2026-10-12-nt-divine-referent-release.md

## 2026-10-12 1 Timothy 6:15 God/Sovereign follow-up

After the 45-verse NT God/Father pronoun correction, exactly 1 Timothy 6:15 was reviewed and corrected: divine he → God and divine King of kings → Sovereign of sovereigns. Canonical EPUB SHA-256 5afdb333aa06d83d4f98211251d563c6ba2077ca054a08cf7a000a4f399c29a0. No other Scripture text changed.

## 2026-10-13 1 Corinthians 13:11 adult

Single-verse source-faithful maturity contrast: "Now that I have become a person" → "Now that I have become an adult". Exact whole-Bible diff: one verse; new canonical EPUB SHA-256: 9a8793547680e7b8c1dc84ad5fb416ca2df484f1d0b5716a8c48ea09cfdaf87a. Physical print working master/PDF must be updated and proofed separately.

## 2026-10-14 Romans 11:34–36 God referents

Correct exactly three verses. Romans 11:35 first him is God, second him is hypothetical human giver (render “them”); new canonical EPUB SHA-256 66dd3351d1f4d79b35d50f167e6f311fc39ee73f3c7c9266ee779d25308aefef. Physical print working Word master and PDF require separate reflow/proof.

## 2026-10-14 Acts–Revelation divine-pronoun audit

23 books / 4178 verses scanned, 66 reviewed exact God/Cosmic Parent/Master reference corrections in 16 books. Canonical EPUB SHA-256 58ccf8deb2f65ecaa0b35ce7b35137221c95998cee23d6461d98e250c297b4fc. Only ledger verses changed; all Yeshua and human male uses preserved where distinguished. Requires separate Word/PDF physical print proof.

## 2026-10-14 Romans God referent four-verse followup

Additional 4 contextual God/pronoun verses after 66-verse Acts–Revelation release, only 4 verse whole Bible diff. New canonical EPUB SHA 094be0ae8786e2e407515b5485946fc8ce35162fc4d0e62815b7983cf3ec4ffa. Older Word/PDF print master not automatically updated.

## 2026-10-15 Chata 54-verse finite release

Exactly 54 context-sensitive edits from approved finite ledger. New canonical SHA-256: b5500415431a339ba10c7021e9b091b7af38f0badb2a4d9e1e7cc0e15f46b943. Remaining Chata instances pending contextual review. No earlier God-pronoun revisions changed.

## 2026-10-15 Chata 666-verse finite release

Exactly 666 context-sensitive edits from approved finite ledger. New canonical SHA-256: b1775a6ba98b7fbbef2a733890b5087e0835bcb4d647e520610704c6afdfb73e. Remaining Chata instances pending contextual review. No earlier God-pronoun revisions changed.

## 2026-10-15 Chata 17 post-wave2 copyedits

Exactly 17 idiomatic grammar and semantic copyedits, preserving previous 666 verse corrections. New canonical SHA-256: 4fbfbd979b9f6a37397ac21c17ad25bcae4d7743559fd8454abdfcd6d819df98. Remaining Chata instances pending contextual review. No earlier God-pronoun revisions changed.

## 2026-10-15 Genesis person-language release

10 context-sensitive Genesis 2–5 verse changes; canonical SHA-256: 785a21b93491ca5433f0bfaff849cfd7eb6f42957072cd5fe722a60dfb0d0a90. See exact editorial ledger and original Hebrew rationale.

## 2026-10-20 Nine NT source-name / Greek gloss corrections

Exact 9 verses across Acts, John, Matthew, Mark and Luke; new canonical SHA-256 34d774bf0ed3a5e1f628adca9da3bcb9b91db5d247fd41d435447496694aaba1. Greek alias / apostle-list fidelity and whole-Bible QA verified.

## 2026-10-28 sovereign staged canonical release

4 exact changed verses; canonical EPUB SHA-256 8454b4676d3c1766755f59fa234bddea57a30062d6d405eb80f368ea526ad784. See change-logs/reports/2026-10-28-sovereign-prayer-side-sovereign.json.

## 2026-10-28 prayer staged canonical release

8 exact changed verses; canonical EPUB SHA-256 23f45131ddcf7e5dd420561ccb1057d2ca9871e895d818a0e0b049e3f41f2dde. See change-logs/reports/2026-10-28-sovereign-prayer-side-prayer.json.

## 2026-10-28 rib staged canonical release

2 exact changed verses; canonical EPUB SHA-256 5fd2cbd9544e95e69abbb6fc74d9fde16553fa42cc95b4b79d196098486757e9. See change-logs/reports/2026-10-28-sovereign-prayer-side-rib.json.

## 2026-11-25 Divine Consistency Check

Five exact Exodus divine-referent consistency corrections: 14:25, 33:14, 33:19, 35:34, 35:35. Yeshua and human male pronouns remain protected; Exodus 35:34 changes only the divine first pronoun. Canonical EPUB SHA-256: `3e15eac8b67f5579f2df8c706f9269e7533a03c80e16872adc739a7ff35c4432`. See `../change-logs/reports/2026-11-25-divine-consistency-check.json`.

## 2026-12-07 John 16:23 divine-referent consistency

One exact verse correction: John 16:23 replaces the divine pronoun whose antecedent is “the Cosmic Parent” with the explicit title. The editable source was reconciled at John 16:23 and 16:27; John 16:27 was already correct in the canonical EPUB and was not a second Scripture change. The exact whole-Bible diff is John 16:23 only. Canonical EPUB SHA-256: `60e54bd150cfa7bfa7fd21db71c5ce5561556cc45462cda7274347464cd8a937`. See `../change-logs/reports/2026-12-07-john-16-23-release.json` and `../editor-notes/consistency/2026-12-07-john-16-23-release.md`.

## 2026-12-14 whole-Bible divine-pronoun and grammar first batch

Five exact, context-reviewed corrections in Isaiah 26:3, Isaiah 26:5, Psalms 147:10, Proverbs 15:9, and 2 Corinthians 11:20. This is an initial finite batch, not completion of the whole-Bible audit. Canonical SHA-256: `9394e12410c24e82147f48a85f723ba127833d029eee3ab96655bdf0108bfd99`. See `../editor-notes/consistency/2026-12-14-divine-pronoun-grammar-release.md` and `../change-logs/reports/2026-12-14-divine-pronoun-grammar-release.json`.

## 2026-12-14 contextual grammar and divine-reference follow-up

Twelve exact corrections across Leviticus, Numbers, Ezra, Job, Psalms, Isaiah, Jeremiah, Daniel, John, and 1 Corinthians. Canonical SHA-256: `795ce847c69f80c6877b63bdbaebaefcf51ea1a789b5f32d0aea4050eaf5510b`. The full Bible-wide audit remains in progress. See `../editor-notes/consistency/2026-12-14-grammar-divine-reference-followup.md` and `../change-logs/reports/2026-12-14-grammar-divine-reference-followup.json`.

## 2026-12-18 contextual editorial release

Five contextual corrections in Judges, Job, Isaiah, Ezekiel, and 1 John. Canonical SHA-256: `0aece8ec5ec42db11bcadb8982232ea04fa31c552c030eddaaf7a659d7fec359`. The full Bible-wide audit remains in progress. See `../editor-notes/consistency/2026-12-18-contextual-editorial.md` and `../change-logs/reports/2026-12-18-contextual-editorial.json`.

## 2026-12-18 contextual punctuation release

Two corrections in Acts and 2 Kings. Canonical SHA-256: `80bfb902f33c5de55fc49cfaa262cf533b2788318aa8b9c78807d7fe8e52ebdd`. The full Bible-wide audit remains in progress. See `../editor-notes/consistency/2026-12-18-contextual-punctuation.md` and `../change-logs/reports/2026-12-18-contextual-punctuation.json`.
