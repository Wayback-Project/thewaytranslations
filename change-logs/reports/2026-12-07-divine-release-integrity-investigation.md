# Divine release integrity investigation — 2026-12-07

**Status: INVESTIGATION / HOLD — do not rebuild canonical EPUB from editable source without a reconciliation gate.**

## Reported symptom
John 16:23 in the currently deployed Netlify Scripture data contains `he will give it to you` immediately after `the Cosmic Parent`. This is an uncorrected, unmistakable divine-referent masculine pronoun. The approved October 12 ledger corrected the parallel construction in John 15:16 but omitted John 16:23.

## Rollback hypothesis and evidence
- Canonical public GitHub `main` is `a423edd9368068acbbe4777e6a361f9652522b75` (Divine Consistency Check), a descendant of the October releases. GitHub's commit history of `current-form-documents/the-way-current.epub` includes the October 12/14 and October 28 releases before November 25; there is no evidence that November reset the repository to a pre-October commit.
- Production `netlify` mobile manifest declares canonical SHA `3e15eac8b67f5579f2df8c706f9269e7533a03c80e16872adc739a7ff35c4432`, commit `a423edd9368068acbbe4777e6a361f9652522b75`, release `way-3e15eac8b67f5579`. Its Exodus JSON contains all five approved November corrections.
- Compared **all 45 October 12 approved verse final strings** against current production Netlify per-book JSON: **44 exact matches**; Hebrews 1:3 differs only because the later approved moral-failure terminology replaced `sins` with `moral failures`; the old before-text was not restored.
- Compared **all 72 replacement fragments** in the October 14 approved Acts–Revelation 66-verse ledger against current production JSON: **70 exact matches**; 1 John 1:9 and Romans 8:3 contain later approved `moral failures` / `wrongdoing` vocabulary and retain the God-referent correction. Neither old before-text was restored.
- John 16:27 currently says `for the Cosmic Parent loves you`, matching its October approved final.
- **Finding: no wholesale October rollback demonstrated.** The reported John 16:23 is a real **coverage omission**, not evidence of a return to an older October EPUB.
- **Separate high-risk source/EPUB divergence:** the editable `original-documents/john_restorative_translation.txt` still says `for the Cosmic Parent himself loves you` at John 16:27, while the canonical EPUB and Netlify book data correctly say `for the Cosmic Parent loves you`. This is a stale editable source, and any unguarded rebuild from it could reintroduce an already-fixed masculine reference. The current canonical EPUB must remain the release authority until source-vs-EPUB reconciliation is complete.

## Exact John 16:23 candidate
**Before:** `"In that day you will ask me no questions. Most certainly I tell you, whatever you may seek of the Cosmic Parent in the living authority and presence of my name, he will give it to you.`

**Proposed after:** `"In that day you will ask me no questions. Most certainly I tell you, whatever you may seek of the Cosmic Parent in the living authority and presence of my name, the Cosmic Parent will give it to you.`

This follows the approved John 15:16 precedent. Yeshua's first-person `my name` is preserved.

## Required gates before a further public release
1. Enumerate every approved October/November exact correction ledger and compare their final state against the current canonical EPUB. Allow documented later intentional terminology revisions, never old before-text reappearances.
2. Compare editable source files with the current canonical EPUB on all previously changed verses; classify stale source text, not as a reason to revert the canonical EPUB.
3. Audit other uncorrected unmistakable divine-referent masculine pronouns in the NT and OT, reviewing antecedents and preserving Yeshua and human male references.
4. Freeze an exact approved before/after ledger; produce a fail-closed whole-Bible EPUB diff with only those approved changes, 66/1189/31102, ZIP/XML/anchors and prior-approved regression checks.
5. Archive prior EPUB, regenerate canonical GitHub mobile fallback and registry SHA, Netlify web reader, download EPUB, primary mobile manifest/content SHA, and native provenance pins.
6. Verify the **actual deployed** website and update feed by downloading content and matching every approved verse and SHA. Do not claim individual phones have updated until a client checks and activates the verified content.
7. Append exact print handoff rows and mark physical print master/PDF/proof as separate.
8. Add permanent CI gate: all prior approved divine-referent ledger transformations must remain in the new canonical EPUB, with explicit later-release overrides; reject source rebuilds that restore any prior masculine God reference.

**No Scripture, EPUB, mobile feed, Netlify reader or print files are changed by this investigation report.**
