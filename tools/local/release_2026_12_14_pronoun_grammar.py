#!/usr/bin/env python3
"""Fail-closed five-verse, context-reviewed Scripture release."""
from __future__ import annotations
import hashlib, json, os, shutil, tempfile, zipfile
from datetime import datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET

import release_2026_09_30_kingdom_residuals as rel

base = rel.base
ROOT, EPUB, REG = rel.ROOT, rel.EPUB, rel.REGISTRY
LEDGER = ROOT / 'tools/local/2026-12-14-divine-pronoun-grammar-release-ledger.json'
REPORT = ROOT / 'change-logs/reports/2026-12-14-divine-pronoun-grammar-release.json'
NOTE = ROOT / 'editor-notes/consistency/2026-12-14-divine-pronoun-grammar-release.md'
BASELINE = '60e54bd150cfa7bfa7fd21db71c5ce5561556cc45462cda7274347464cd8a937'
SOURCES = {
    'isaiah': ROOT / 'original-documents/rest_of_old_testament_restorative_translation.txt',
    'psalms': ROOT / 'original-documents/exodus_to_ecclesiastes_restorative_translation.txt',
    'proverbs': ROOT / 'original-documents/exodus_to_ecclesiastes_restorative_translation.txt',
    '2-corinthians': ROOT / 'original-documents/rest_of_new_testament_restorative_translation.txt',
}
SOURCE_BEFORE = {
    'Psalms 147:10': "He doesn't delight in the strength of the horse. They takes no pleasure in the legs of a person.",
}

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    if n != 1:
        raise RuntimeError(f'STOP {label}: expected one exact match, found {n}')
    return text.replace(old, new, 1)

def execute(check_only=False):
    ledger = json.loads(LEDGER.read_text(encoding='utf-8'))
    if ledger.get('status') != 'authorized exact finite release':
        raise RuntimeError('STOP: release ledger not authorized')
    if sha(EPUB) != BASELINE:
        raise RuntimeError('STOP: canonical EPUB baseline SHA mismatch')
    registry = json.loads(REG.read_text(encoding='utf-8'))
    if registry.get('canonicalEpubSha256') != BASELINE:
        raise RuntimeError('STOP: canonical registry baseline SHA mismatch')
    before = rel.collect_verses(EPUB, slugs=rel.ALL_SLUGS)
    if len(before) != 31102:
        raise RuntimeError(f'STOP: expected 31,102 verse records, got {len(before)}')
    rows = ledger['rows']
    for row in rows:
        key = (row['slug'], row['chapter'], row['verse'])
        if before.get(key) != row['original']:
            raise RuntimeError(f"STOP: canonical before-text mismatch: {row['reference']}")

    source_updates = {}
    for slug, source in SOURCES.items():
        source_updates[source] = source_updates.get(source, source.read_text(encoding='utf-8'))
    for row in rows:
        source = SOURCES[row['slug']]
        source_before = SOURCE_BEFORE.get(row['reference'], row['original'])
        old = f"{row['verse']}. {source_before}"
        new = f"{row['verse']}. {row['final']}"
        source_updates[source] = replace_once(source_updates[source], old, new, row['reference'])
    if check_only:
        print(json.dumps({'status':'PASS_CHECK_ONLY','baselineSha256':BASELINE,
          'verseRecords':len(before),'changedReferences':[r['reference'] for r in rows],
          'sourceFiles':[p.relative_to(ROOT).as_posix() for p in source_updates]},indent=2))
        return

    with zipfile.ZipFile(EPUB) as zin:
        infos = zin.infolist()
        original = {i.filename: zin.read(i.filename) for i in infos}
        amended = dict(original)
        book_members = {}
        for row in rows:
            slug = row['slug']
            if slug not in book_members:
                book_members[slug] = base.find_book_member(zin, slug)
            name = book_members[slug]
            xhtml = amended[name].decode('utf-8')
            xhtml = rel.replace_one_verse(xhtml, slug, row['chapter'], row['verse'], row['original'], row['final'])
            ET.fromstring(xhtml.encode('utf-8'))
            amended[name] = xhtml.encode('utf-8')
    changed_members = {name for name in original if original[name] != amended[name]}
    expected_members = {book_members[s] for s in book_members}
    if changed_members != expected_members:
        raise RuntimeError('STOP: unexpected EPUB-member diff: ' + repr(changed_members ^ expected_members))

    fd, tmp_name = tempfile.mkstemp(prefix='way-pronoun-grammar-',suffix='.epub',dir=EPUB.parent)
    os.close(fd); trial = Path(tmp_name)
    try:
        with zipfile.ZipFile(trial,'w') as zout:
            for item in infos:
                zout.writestr(item, amended[item.filename], compress_type=item.compress_type)
        base.validate_epub(trial)
        after = rel.collect_verses(trial, slugs=rel.ALL_SLUGS)
        if len(after) != 31102:
            raise RuntimeError('STOP: post-release verse inventory changed')
        expected = {(r['slug'],r['chapter'],r['verse']) for r in rows}
        diff = {k for k in before if before[k] != after.get(k)}
        if diff != expected:
            raise RuntimeError('STOP: whole-Bible diff is not exact: '+repr(diff ^ expected))
        for row in rows:
            if after[(row['slug'],row['chapter'],row['verse'])] != row['final']:
                raise RuntimeError('STOP: final verse mismatch '+row['reference'])
        checks = {
          ('isaiah',26,4): 'Trust in YHWH forever',
          ('isaiah',26,6): 'The foot shall tread it down',
          ('psalms',147,11): 'YHWH takes pleasure',
          ('proverbs',15,8): 'YHWH', ('proverbs',15,11): 'YHWH',
          ('2-corinthians',11,19): 'being wise', ('2-corinthians',11,21): 'I speak by way',
        }
        for key, token in checks.items():
            if token not in after[key]:
                raise RuntimeError(f'STOP: protected context check failed {key}: {token}')

        new_sha = sha(trial)
        now = datetime.now(timezone.utc)
        generated = now.replace(microsecond=0).isoformat().replace('+00:00','Z')
        stamp = now.strftime('%Y-%m-%d_%H%M%SUTC')
        archive_dir = ROOT/'rendered-documents-history'/stamp
        archive_dir.mkdir(parents=True,exist_ok=False)
        archive = archive_dir/EPUB.name
        shutil.copy2(EPUB,archive)
        if sha(archive) != BASELINE:
            raise RuntimeError('STOP: prior EPUB archive checksum mismatch')
        shutil.move(trial,EPUB)
        if sha(EPUB) != new_sha:
            raise RuntimeError('STOP: released EPUB checksum mismatch')
        for path, text in source_updates.items():
            path.write_text(text,encoding='utf-8')
        registry['canonicalEpubSha256'] = new_sha
        REG.write_text(json.dumps(registry,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        fallback = base.build_fallback(EPUB,registry,new_sha,generated)
        if (fallback['bookCount'],fallback['chapterCount'],fallback['verseSearchCount']) != (66,1189,31102):
            raise RuntimeError('STOP: canonical fallback coverage mismatch')

        report = {
          'release':ledger['release'],'generatedAt':generated,'priorEpubSha256':BASELINE,
          'releasedEpubSha256':new_sha,'changedVerseCount':len(rows),
          'changedReferences':[r['reference'] for r in rows],'changes':rows,
          'sourceFilesUpdated':[p.relative_to(ROOT).as_posix() for p in source_updates],
          'archivedPriorEpub':archive.relative_to(ROOT).as_posix(),
          'canonicalFallback':fallback,
          'qa':{'exactWholeBibleDiff':True,'changedVerseCount':5,'verseRecords':31102,
             'bookCount':66,'chapterCount':1189,'epubZipXmlLinks':'pass',
             'onlyExpectedBookMembersChanged':True,'protectedContextChecks':'pass',
             'editableSourceFilesReconciled':True},
          'downstreamStatus':'Website reader, public EPUB paths, primary mobile feed and mobile release pin require separate synchronization and live verification.'
        }
        REPORT.parent.mkdir(parents=True,exist_ok=True)
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        note = ['# Whole-Bible divine-pronoun and grammar release: first batch','',
          f'Release generated: {generated}','',f'Prior canonical EPUB SHA-256: `{BASELINE}`',
          f'Released canonical EPUB SHA-256: `{new_sha}`',
          f"Prior EPUB archived at `{archive.relative_to(ROOT).as_posix()}`.",'',
          '## Exact changes','']
        for row in rows:
            note += [f"### {row['reference']}",'',f"Before: {row['original']}",'',f"After: {row['final']}",'',f"Editorial note: {row['rationale']}",'']
        note += ['## Validation','',
          '- Exact whole-Bible diff: these five verses only.','- 66 books, 1,189 chapters, and 31,102 verse records retained.',
          '- EPUB ZIP/XML/internal links validated.','- Context checkpoints in adjacent verses passed.',
          '- Canonical mobile fallback rebuilt with the new EPUB hash.',
          '- Website, production feeds, and mobile release pin must be synchronized and independently verified.',
          '- This first batch does not complete the whole-Bible audit.']
        NOTE.parent.mkdir(parents=True,exist_ok=True)
        NOTE.write_text('\n'.join(note)+'\n',encoding='utf-8')
        base.append_once(base.HISTORY_LOG,new_sha,
          f'- **{stamp}** — Five-verse divine-pronoun/grammar first batch. Prior EPUB archived at `{archive.relative_to(ROOT).as_posix()}`; new SHA-256 `{new_sha}`.')
        base.append_once(rel.REFRESH,'## 2026-12-14 whole-Bible divine-pronoun and grammar first batch',
          f'''## 2026-12-14 whole-Bible divine-pronoun and grammar first batch\n\nFive exact, context-reviewed corrections in Isaiah 26:3, Isaiah 26:5, Psalms 147:10, Proverbs 15:9, and 2 Corinthians 11:20. This is an initial finite batch, not completion of the whole-Bible audit. Canonical SHA-256: `{new_sha}`. See `../editor-notes/consistency/2026-12-14-divine-pronoun-grammar-release.md` and `../change-logs/reports/2026-12-14-divine-pronoun-grammar-release.json`.''')
        for readme in (rel.ROOT_README, rel.CURRENT_README):
            text = readme.read_text(encoding='utf-8')
            if BASELINE not in text:
                raise RuntimeError('STOP: README canonical SHA not found: '+str(readme))
            text = text.replace(BASELINE,new_sha,1)
            if readme == rel.CURRENT_README:
                heading = '### Latest released John 16:23 divine-referent correction — December 7, 2026'
                text = text.replace(heading, '### Latest released five-verse grammar and divine-reference correction — December 14, 2026\n\nIsaiah 26:3, Isaiah 26:5, Psalms 147:10, Proverbs 15:9, and 2 Corinthians 11:20 were corrected after context review. The update fixes singular-they verb agreement, makes the divine subject explicit where the passage clearly refers to YHWH, and preserves singular-they where it refers to a person. This is the first release batch of an ongoing whole-Bible audit, not a completed audit. Canonical SHA-256: `'+new_sha+'`. See `../change-logs/reports/2026-12-14-divine-pronoun-grammar-release.json` and `../editor-notes/consistency/2026-12-14-divine-pronoun-grammar-release.md`.\n\n'+heading)
            readme.write_text(text,encoding='utf-8')
        print(json.dumps({'status':'RELEASED','priorSha256':BASELINE,'newSha256':new_sha,
          'changedReferences':[r['reference'] for r in rows],
          'canonicalFallbackReleaseId':fallback['releaseId'],
          'canonicalFallbackContentSha256':fallback['contentSha256']},indent=2))
    finally:
        if trial.exists(): trial.unlink()

if __name__ == '__main__':
    execute(check_only='--check' in os.sys.argv)
