#!/usr/bin/env python3
"""Fail-closed exact John 16:23 correction and approved John-source reconciliation."""
from __future__ import annotations
import hashlib, json, os, shutil, tempfile, zipfile
from datetime import datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET

import release_2026_09_30_kingdom_residuals as rel

base = rel.base
ROOT, EPUB, REG = rel.ROOT, rel.EPUB, rel.REGISTRY
SOURCE = ROOT / 'original-documents' / 'john_restorative_translation.txt'
LEDGER = ROOT / 'tools/local/2026-12-07-john-16-23-release-ledger.json'
REPORT = ROOT / 'change-logs/reports/2026-12-07-john-16-23-release.json'
NOTE = ROOT / 'editor-notes/consistency/2026-12-07-john-16-23-release.md'
BASELINE = '3e15eac8b67f5579f2df8c706f9269e7533a03c80e16872adc739a7ff35c4432'

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def exact_replace(text: str, before: str, after: str, label: str) -> str:
    count = text.count(before)
    if count != 1:
        raise RuntimeError(f'STOP: {label}: expected one exact source match, found {count}')
    return text.replace(before, after, 1)

def execute(check_only: bool = False) -> None:
    ledger = json.loads(LEDGER.read_text(encoding='utf-8'))
    if ledger.get('status') != 'authorized exact finite release':
        raise RuntimeError('STOP: release ledger is not authorized')
    if ledger.get('baselineSha256') != BASELINE or sha(EPUB) != BASELINE:
        raise RuntimeError('STOP: canonical EPUB baseline SHA mismatch')
    registry = json.loads(REG.read_text(encoding='utf-8'))
    if registry.get('canonicalEpubSha256') != BASELINE:
        raise RuntimeError('STOP: canonical registry SHA mismatch')
    before = rel.collect_verses(EPUB, slugs=rel.ALL_SLUGS)
    if len(before) != 31102:
        raise RuntimeError(f'STOP: expected 31,102 verse records, got {len(before)}')
    rows = ledger['rows']
    for row in rows:
        key = (row['slug'], row['chapter'], row['verse'])
        if before.get(key) != row['original']:
            raise RuntimeError('STOP: exact canonical before-text mismatch: ' + row['reference'])

    src_text = SOURCE.read_text(encoding='utf-8')
    reconciled = src_text
    for row in ledger['sourceReconciliation']:
        reconciled = exact_replace(reconciled, row['before'], row['after'], row['reference'])
    if check_only:
        print(json.dumps({'status':'PASS_CHECK_ONLY','baselineSha256':BASELINE,
                          'verseRecords':len(before),'changedVerses':[r['reference'] for r in rows],
                          'sourceReconciliations':[r['reference'] for r in ledger['sourceReconciliation']]}, indent=2))
        return

    with zipfile.ZipFile(EPUB) as zin:
        infos = zin.infolist()
        original = {i.filename: zin.read(i.filename) for i in infos}
        member = base.find_book_member(zin, 'john')
    amended = dict(original)
    xhtml = amended[member].decode('utf-8')
    for row in rows:
        xhtml = rel.replace_one_verse(xhtml, row['slug'], row['chapter'], row['verse'], row['original'], row['final'])
    ET.fromstring(xhtml.encode('utf-8'))
    amended[member] = xhtml.encode('utf-8')
    changed_members = {name for name in original if original[name] != amended[name]}
    if changed_members != {member}:
        raise RuntimeError('STOP: EPUB member diff outside John: ' + repr(changed_members))

    fd, tmp_name = tempfile.mkstemp(prefix='way-john16-release-', suffix='.epub', dir=EPUB.parent)
    os.close(fd)
    trial = Path(tmp_name)
    try:
        with zipfile.ZipFile(trial, 'w') as zout:
            for item in infos:
                zout.writestr(item, amended[item.filename], compress_type=item.compress_type)
        base.validate_epub(trial)
        after = rel.collect_verses(trial, slugs=rel.ALL_SLUGS)
        if len(after) != 31102:
            raise RuntimeError('STOP: post-release verse inventory changed')
        expected = {(r['slug'], r['chapter'], r['verse']) for r in rows}
        diff = {k for k in before if before[k] != after.get(k)}
        if diff != expected:
            raise RuntimeError('STOP: whole-Bible diff not exact: ' + repr(diff ^ expected))
        for row in rows:
            if after[(row['slug'], row['chapter'], row['verse'])] != row['final']:
                raise RuntimeError('STOP: final text mismatch: ' + row['reference'])
        if not any(token in after[('john',11,35)] for token in ('Yeshua','he','He')):
            raise RuntimeError('STOP: protected Yeshua masculine reference changed')
        if not all(token in after[('exodus',35,34)] for token in ('his heart','he may teach','both he')):
            raise RuntimeError('STOP: protected Bezalel masculine references changed')

        new_sha = sha(trial)
        now = datetime.now(timezone.utc)
        generated = now.replace(microsecond=0).isoformat().replace('+00:00','Z')
        stamp = now.strftime('%Y-%m-%d_%H%M%SUTC')
        archive_dir = ROOT / 'rendered-documents-history' / stamp
        archive_dir.mkdir(parents=True, exist_ok=False)
        archive = archive_dir / EPUB.name
        shutil.copy2(EPUB, archive)
        if sha(archive) != BASELINE:
            raise RuntimeError('STOP: archived EPUB checksum mismatch')
        shutil.move(trial, EPUB)
        if sha(EPUB) != new_sha:
            raise RuntimeError('STOP: released EPUB checksum mismatch')
        SOURCE.write_text(reconciled, encoding='utf-8')
        registry['canonicalEpubSha256'] = new_sha
        REG.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        fallback = base.build_fallback(EPUB, registry, new_sha, generated)
        if (fallback['bookCount'], fallback['chapterCount'], fallback['verseSearchCount']) != (66,1189,31102):
            raise RuntimeError('STOP: canonical mobile fallback inventory mismatch')

        report = {
          'release':'John 16:23 divine-referent consistency', 'generatedAt':generated,
          'priorEpubSha256':BASELINE, 'releasedEpubSha256':new_sha,
          'changedVerseCount':len(rows), 'changedReferences':[r['reference'] for r in rows],
          'changes':rows, 'sourceReconciliation':ledger['sourceReconciliation'],
          'archivedPriorEpub':archive.relative_to(ROOT).as_posix(), 'canonicalFallback':fallback,
          'qa':{'exactWholeBibleDiff':True,'onlyJohnEpubMemberChanged':True,
                'verseRecords':31102,'epubZipXmlLinks':'pass',
                'protectedYeshuaMasculineReference':True,'protectedBezalelMasculineReferences':True,
                'editableJohnSourceReconciled':True},
          'downstreamStatus':'Website reader, downloadable EPUB, primary mobile feed, and mobile release pin must be synchronized and verified separately.'
        }
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        NOTE.parent.mkdir(parents=True, exist_ok=True)
        NOTE.write_text('# John 16:23 divine-referent consistency\n\n'
          f'Release date: 2026-12-07\n\nPrior canonical EPUB SHA-256: '+BASELINE+
          f'\nReleased canonical EPUB SHA-256: {new_sha}\n\n'
          '## Exact Scripture change\n\nCURRENT: '+rows[0]['original']+
          '\n\nFINAL: '+rows[0]['final']+'\n\nRATIONALE: '+rows[0]['rationale']+
          '\n\n## Source reconciliation\n\nJohn 16:27 editable source was aligned with its already approved canonical final wording. '
          'This did not create a second Scripture change.\n\n## QA\n\n'
          '- Exact whole-Bible EPUB diff: John 16:23 only.\n'
          '- 66 books / 1,189 chapters / 31,102 verse records preserved.\n'
          '- EPUB ZIP, XML, links and anchors validated.\n'
          '- John 11:35 Yeshua and Exodus 35:34 Bezalel masculine references preserved.\n'
          '- Prior EPUB archived before replacement.\n'
          '- Website and mobile synchronization remains a separate verified release step.\n', encoding='utf-8')
        print(json.dumps({'status':'RELEASED','priorSha256':BASELINE,'newSha256':new_sha,
                          'changedVerses':['John 16:23'],'canonicalFallbackReleaseId':fallback['releaseId'],
                          'canonicalFallbackContentSha256':fallback['contentSha256']}, indent=2))
    finally:
        if trial.exists(): trial.unlink()

if __name__ == '__main__':
    execute(check_only='--check' in os.sys.argv)
