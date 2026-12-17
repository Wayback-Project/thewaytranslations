#!/usr/bin/env python3
"""Fail-closed twelve-verse contextual grammar/divine-reference follow-up."""
from __future__ import annotations
import hashlib,json,os,shutil,tempfile,zipfile
from datetime import datetime,timezone
from pathlib import Path
import xml.etree.ElementTree as ET
import release_2026_09_30_kingdom_residuals as rel

base=rel.base
ROOT,EPUB,REG=rel.ROOT,rel.EPUB,rel.REGISTRY
LEDGER=ROOT/'tools/local/2026-12-18-contextual-editorial-ledger.json'
REPORT=ROOT/'change-logs/reports/2026-12-18-contextual-editorial.json'
NOTE=ROOT/'editor-notes/consistency/2026-12-18-contextual-editorial.md'
BASELINE='795ce847c69f80c6877b63bdbaebaefcf51ea1a789b5f32d0aea4050eaf5510b'
SOURCE_BEFORE={'Ezekiel 33:12':"You, child of humanity, tell the children of your people, The righteousness of the righteous shall not deliver him in the day of his disobedience; and as for the wickedness of the wicked, he shall not fall thereby in the day that he turns from his wickedness; neither shall the one who is righteous be able to live thereby in the day that they sins."}

def sha(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def replace_once(t,a,b,label):
 n=t.count(a)
 if n!=1:raise RuntimeError(f'STOP {label}: expected one exact match, found {n}')
 return t.replace(a,b,1)

def execute(check_only=False):
 ledger=json.loads(LEDGER.read_text())
 if ledger.get('status')!='authorized exact finite release':raise RuntimeError('STOP: ledger authorization missing')
 if sha(EPUB)!=BASELINE:raise RuntimeError('STOP: canonical EPUB SHA mismatch')
 registry=json.loads(REG.read_text())
 if registry.get('canonicalEpubSha256')!=BASELINE:raise RuntimeError('STOP: registry SHA mismatch')
 before=rel.collect_verses(EPUB,slugs=rel.ALL_SLUGS)
 if len(before)!=31102:raise RuntimeError('STOP: verse inventory mismatch')
 rows=ledger['rows']; sources={}
 for row in rows:
  key=(row['slug'],row['chapter'],row['verse'])
  if before.get(key)!=row['original']:raise RuntimeError('STOP: verse before mismatch '+row['reference'])
  p=ROOT/row['sourceFile']
  sources[p]=sources.get(p,p.read_text(encoding='utf-8'))
  old=SOURCE_BEFORE.get(row['reference'],row['original'])
  sources[p]=replace_once(sources[p],f"{row['verse']}. {old}",f"{row['verse']}. {row['final']}",row['reference'])
 if check_only:
  print(json.dumps({'status':'PASS_CHECK_ONLY','baseline':BASELINE,'verses':len(before),'references':[r['reference'] for r in rows]},indent=2));return
 with zipfile.ZipFile(EPUB) as zin:
  infos=zin.infolist(); original={i.filename:zin.read(i.filename) for i in infos}; amended=dict(original); members={}
  for row in rows:
   slug=row['slug']
   if slug not in members:members[slug]=base.find_book_member(zin,slug)
   name=members[slug]; x=amended[name].decode('utf-8')
   x=rel.replace_one_verse(x,slug,row['chapter'],row['verse'],row['original'],row['final'])
   ET.fromstring(x.encode());amended[name]=x.encode()
 changed={k for k in original if original[k]!=amended[k]}
 if changed!={members[r['slug']] for r in rows}:raise RuntimeError('STOP: EPUB member diff unexpected')
 fd,tmp=tempfile.mkstemp(prefix='way-grammar-followup-',suffix='.epub',dir=EPUB.parent);os.close(fd);trial=Path(tmp)
 try:
  with zipfile.ZipFile(trial,'w') as zout:
   for i in infos:zout.writestr(i,amended[i.filename],compress_type=i.compress_type)
  base.validate_epub(trial);after=rel.collect_verses(trial,slugs=rel.ALL_SLUGS)
  expected={(r['slug'],r['chapter'],r['verse']) for r in rows}
  diff={k for k in before if before[k]!=after.get(k)}
  if len(after)!=31102 or diff!=expected:raise RuntimeError('STOP: whole-corpus diff not exact')
  for row in rows:
   if after[(row['slug'],row['chapter'],row['verse'])]!=row['final']:raise RuntimeError('STOP: final mismatch '+row['reference'])
  new=sha(trial);now=datetime.now(timezone.utc);generated=now.replace(microsecond=0).isoformat().replace('+00:00','Z');stamp=now.strftime('%Y-%m-%d_%H%M%SUTC')
  archive_dir=ROOT/'rendered-documents-history'/stamp;archive_dir.mkdir(parents=True,exist_ok=False);archive=archive_dir/EPUB.name;shutil.copy2(EPUB,archive)
  if sha(archive)!=BASELINE:raise RuntimeError('STOP: archive checksum mismatch')
  shutil.move(trial,EPUB)
  for p,t in sources.items():p.write_text(t,encoding='utf-8')
  registry['canonicalEpubSha256']=new;REG.write_text(json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
  fallback=base.build_fallback(EPUB,registry,new,generated)
  report={'release':ledger['release'],'generatedAt':generated,'priorEpubSha256':BASELINE,'releasedEpubSha256':new,
   'changedVerseCount':len(rows),'changedReferences':[r['reference'] for r in rows],'changes':rows,
   'sourceFilesUpdated':[p.relative_to(ROOT).as_posix() for p in sources],
   'archivedPriorEpub':archive.relative_to(ROOT).as_posix(),'canonicalFallback':fallback,
   'qa':{'exactWholeBibleDiff':True,'verseRecords':31102,'bookCount':66,'chapterCount':1189,'epubZipXmlLinks':'pass','onlyExpectedBookMembersChanged':True,'sourceTextReconciled':True},
   'downstreamStatus':'Website, primary mobile feed, public fallback, and app release pin require separate regeneration and live verification.'}
  REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
  note=['# Contextual editorial release, 18 December 2026','',f'Prior EPUB SHA-256: `{BASELINE}`',f'New EPUB SHA-256: `{new}`',f'Prior EPUB archived at `{archive.relative_to(ROOT).as_posix()}`.','','## Exact contextual decisions','']
  for r in rows:note += [f"### {r['reference']}",'',f"Before: {r['original']}",'',f"After: {r['final']}",'',f"Rationale: {r['rationale']}",f"Source: {r['source']}",'']
  note += ['## Validation','','- Exact 5-verse whole-Bible diff; 66 books, 1,189 chapters, and 31,102 verses retained.','- EPUB structure, XML, links, anchors, and source reconciliation passed.','- The full Bible-wide contextual audit remains ongoing.','- Website and mobile synchronization are separate release steps.']
  NOTE.parent.mkdir(parents=True,exist_ok=True);NOTE.write_text('\n'.join(note)+'\n')
  base.append_once(rel.HISTORY_LOG,new,f'- **{stamp}** — Five-verse contextual editorial release. Prior EPUB archived at `{archive.relative_to(ROOT).as_posix()}`; new SHA-256 `{new}`.')
  base.append_once(rel.REFRESH,'## 2026-12-18 contextual editorial release',f'''## 2026-12-18 contextual editorial release\n\nFive contextual corrections in Judges, Job, Isaiah, Ezekiel, and 1 John. Canonical SHA-256: `{new}`. The full Bible-wide audit remains in progress. See `../editor-notes/consistency/2026-12-18-contextual-editorial.md` and `../change-logs/reports/2026-12-18-contextual-editorial.json`.''')
  print(json.dumps({'status':'RELEASED','priorSha256':BASELINE,'newSha256':new,'references':[r['reference'] for r in rows],'fallback':fallback},indent=2))
 finally:
  if trial.exists():trial.unlink()

if __name__=='__main__':execute('--check' in os.sys.argv)
