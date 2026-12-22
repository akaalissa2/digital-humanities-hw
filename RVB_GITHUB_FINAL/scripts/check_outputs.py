#!/usr/bin/env python3
"""Fail fast on inconsistent final outputs. Run in repository root."""
from pathlib import Path
import csv, json, collections
P=Path('outputs/analysis')
def read(f):
 with (P/f).open(encoding='utf-8-sig',newline='') as h:return list(csv.DictReader(h))
def go():
 reports=sorted(P.glob('v10_report.json'))
 if not reports:raise FileNotFoundError('outputs/analysis/v10_report.json отсутствует')
 report=json.loads(reports[-1].read_text(encoding='utf-8'))
 letters=read('v10_letters.csv'); candidates=read('v10_candidates.csv')
 assert len(letters)==284,(len(letters),'letters')
 assert len({r['url'] for r in letters})==284,'duplicate URL'
 assert all(r.get('text','').strip() for r in letters),'empty text'
 assert len({r['author'] for r in letters})==14,'authors'
 assert report['rules_hash']=='36104121cff8','rules hash drift'
 assert len(candidates)==825,'candidate count mismatch'
 assert dict(collections.Counter(r['kind'] for r in candidates))=={'salutation':296,'closing':235,'signature':294}
 assert len({r['candidate_id'] for r in candidates})==825,'candidate id repeated'
 rest=P/'letters_restored.csv'
 if rest.exists():
  rr=read('letters_restored.csv');assert len(rr)==284 and all(r['addressee'].strip() for r in rr)
  print('Восстановленные адресаты: 284/284 (часть по заголовку серии)')
 print('PASS: 284 писем, 14 авторов, 825 кандидатов, версия правил',report['rules_hash'])
 print('Ограничение: проверены локальные файлы, не 14 живых указателей RVB.')
if __name__=='__main__':go()
