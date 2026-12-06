# Cross-repository integrity review — 7 December 2026

## Outcome

The canonical EPUB, production web reader and download, both public Scripture-data feeds, and the mobile repository's release pin now refer to the same December 7 content release. The specific Scripture change in this release is John 16:23. The complete Bible was rebuilt from the canonical EPUB; this was not a regenerated translation from editable source documents.

## What looked wrong and what the history showed

The first apparent large EPUB-versus-site mismatch came from comparing production with an old local canonical checkout. That checkout's Git references had not been refreshed. After fetching the public canonical repository, its November 25 EPUB at commit `a423edd9368068acbbe4777e6a361f9652522b75` had SHA-256 `3e15eac8b67f5579f2df8c706f9269e7533a03c80e16872adc739a7ff35c4432`, matching the production website EPUB byte-for-byte. The large local comparison was therefore not evidence that production had lost thousands of verses.

The mobile checkout also initially appeared old because its local branch was behind `origin/main`. The public mobile main already included the November 25 pin in commit `e8736d9`; its release documentation followed in `05ba432`. After fast-forwarding, that pin correctly matched the then-current website and canonical EPUB. The actual outstanding issue was a newer exact correction that needed to move through the canonical, web, and mobile metadata path.

## Timeline and release chain

- **November 25 — canonical:** `Wayback-Project/thewaytranslations` commit `a423edd9368068acbbe4777e6a361f9652522b75`, EPUB SHA `3e15eac8b67f5579f2df8c706f9269e7533a03c80e16872adc739a7ff35c4432`.
- **November 25 — web:** `drafthead/waywebsitenetlify` production branch `netlify`, commit `4ee96466a262525102f8f784eb9f232e1c7d4792`; its reader and EPUB matched the canonical artifact. The mobile primary feed was `way-3e15eac8b67f5579`.
- **November 25 — mobile:** `drafthead/biblewithoriginalnamesMobileApp` commit `e8736d9` pinned that same canonical and website release; documentation commit `05ba432` described content-only delivery.
- **December 7 — canonical update:** commit `b0df82fecef32a02b46cf1d3afad862248f23bf4` releases John 16:23. The editable source at John 16:27 was aligned to its already-approved canonical reading. The canonical EPUB SHA is now `60e54bd150cfa7bfa7fd21db71c5ce5561556cc45462cda7274347464cd8a937`.
- **December 7 — production web:** branch `netlify`, commit `5a3bf5997a0afa22c5d3a74137b5e22fba672c30`. It regenerates the entire reader, search index, EPUB and primary mobile content feed from that exact EPUB.
- **December 7 — mobile pin:** `drafthead/biblewithoriginalnamesMobileApp` main commit `ba863c13394b151a74c47ecfa6b515b56f85e8cd` records the canonical and website hashes, release IDs and content-only delivery. The native web-reader sync check was adjusted to accept the website's current Home-picker startup expression.

## Exact scope

John 16:23 now reads: “In that day you will ask me no questions. Most certainly I tell you, whatever you may seek of the Cosmic Parent in the living authority and presence of my name, the Cosmic Parent will give it to you.” The correction makes the named antecedent explicit. No other Scripture verse changed in this EPUB release. John 16:27 source reconciliation does not count as another change because its approved canonical wording was already present in the EPUB.

## Live and local verification

- Canonical EPUB SHA-256: `60e54bd150cfa7bfa7fd21db71c5ce5561556cc45462cda7274347464cd8a937`.
- Public Netlify `/media/The Way Version.epub` returned HTTP 200 and the same SHA-256.
- Public `/app/version.json`, book index, John book JSON and mobile update manifest all identify that same canonical SHA.
- The public reader JSON and primary mobile feed both contain the corrected John 16:23 text.
- Primary feed: `way-60e54bd150cfa7bf`; SHA-256 `ccb3db18baee470cf812a5a26f979d54038e817733a4aabec941648a24a11158` (29,814,584 bytes).
- Canonical GitHub fallback feed: `canonical-60e54bd150cfa7bf`; SHA-256 `45198bd13e1c5a0eef3192274e554178dfa5901cbe5d4eabec074b138193f75c` (30,156,440 bytes). Both public payloads were downloaded and their checksums verified.
- Inventory remains 66 books, 1,189 chapters and 31,102 searchable verse records. EPUB archive/XML/link checks and exact whole-Bible diff checks passed. The preceding approved corrections and protected male referents were retained.
- Mobile release, original-name, Corinthians, and seamless-update validators passed against a freshly synchronized copy of the production web reader.

## Mobile delivery limits and separate follow-up

This is a **Bible-data-only** change. Compatible installed apps can retrieve the verified feed through the existing automatic or manual update path; an individual device was not remotely inspected, so the exact time it displays the update depends on its next check and safe activation point. No new iOS or Android binary was built, uploaded, or installed.

One separate validation exposed an existing website-to-native speech-controller mismatch: the mobile repository's speech contract expects an Android WebView bridge, while the current website `traditional-name-speech.js` still calls browser `speechSynthesis` directly. The Bible content-feed checks do not depend on that pronunciation feature. This release did not change that controller; it should be handled as a separate code change and native build, rather than hidden inside a text-only release.

The prior audit's 719 cross-verse and 2,368 same-verse contextual candidates remain review queues. They are not approved changes, and this release does not claim a completed whole-Bible contextual pronoun review.
