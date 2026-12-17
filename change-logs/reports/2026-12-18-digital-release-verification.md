# December 18 digital Scripture release verification

## Released wording

The [contextual editorial record](2026-12-18-contextual-editorial.json) and [punctuation follow-up](2026-12-18-contextual-punctuation.json) contain the exact before and after text, source links, and reasons for all seven changes.

- Judges 8:35
- Job 37:7
- Isaiah 50:4
- Ezekiel 33:12
- 1 John 2:29
- Acts 19:2
- 2 Kings 17:38

The first five changes were followed by two additional findings from a whole-corpus repeated-word scan. The final EPUB retains 66 books, 1,189 chapters and 31,102 verse records. Each release compared all verse records with the preceding EPUB and allowed only the listed changes.

## Published artifacts

- Canonical content commit `bf5d5eda9f77711cf3c9844734118468f8c07134`.
- EPUB SHA-256 `80bfb902f33c5de55fc49cfaa262cf533b2788318aa8b9c78807d7fe8e52ebdd`.
- [Netlify source commit](https://github.com/drafthead/waywebsitenetlify/commit/9f63116cc7457ffa8ee06ec88bb63159dbe44934) on the netlify branch.
- [Mobile release pin](https://github.com/drafthead/biblewithoriginalnamesMobileApp/commit/a55bfe9ecfdea4279804e52a06019f228f40af7f).
- Primary feed `way-80bfb902f33c5de5` with content SHA-256 `44238a08c5443bd2afdcae8cda34e8035df675bf4f152dbe22c9875132bb6959`.
- Canonical fallback `canonical-80bfb902f33c5de5` with content SHA-256 `c33524fa5dbbd7ea251d2d148ac08a0f141fb9c934102a721256206f56deb716`.

## Verification

The live downloadable EPUB, primary manifest and content, and public GitHub fallback manifest and content were fetched and their SHA-256 values verified. All seven live reader verse texts matched the released wording. The mobile reader, original-name, Corinthians and seamless-update checks passed locally. The GitHub branch URL briefly served a cached earlier manifest before refreshing. Each feed is checksum validated.

This is a content-only release. Compatible installed apps receive the update through their existing update channel at a safe activation point. No physical device or new native store binary was tested. The print master and typeset proof require a separate handoff.

## Remaining review

The wider contextual and grammar audit is still open. A scan of the corpus and review of flagged passages do not establish that every verse has been individually adjudicated. The [editorial notes](../../editor-notes/consistency/2026-12-18-contextual-editorial.md) explain the retained and unresolved referents. The [earlier queue](2026-12-14-whole-bible-audit-status.md) is a historical baseline and should be refreshed before its counts are used as current status.

## Pipeline reconciliation follow-up

The December 7 cross-repository runbook and December canonical integrity plan were checked against this release. The separate print handoff now contains the seven exact Current → Final rows and release provenance. The physical print master and PDF remain unchanged.

Website `main` was separately aligned at `329d43eba1332d4f9b4819c81c101ecbbd624500` without merging unrelated UI work. Its build subsequently generated `245e528684c392908f7b8a990a29538e424d4c36`. Both website branches identify the same canonical EPUB and have identical book and search content. The independently generated main feed has a different payload hash because its generation timestamp differs. Production remains the `netlify` branch and its feed hash above governs live delivery.

The current canonical EPUB matches all 29 exact final rows from the November 25, December 14 and December 18 release reports checked here. The older 1,366-row historical regression result was recorded at its earlier baseline and has not been fully rerun in this follow-up. The permanent cumulative-registry CI gate proposed in the integrity plan remains outstanding. The full contextual audit and physical-device and print proof checks remain open.
