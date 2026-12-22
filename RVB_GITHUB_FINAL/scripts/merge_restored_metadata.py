#!/usr/bin/env python3
"""Merge source-based restoration audit into local V10.1 letter export; no overwrites of source file."""
from pathlib import Path
import argparse, csv

def read_csv(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--letters',type=Path,default=Path('outputs/analysis/v10_letters.csv'))
    ap.add_argument('--audit',type=Path,default=Path('data/processed/restoration_audit.csv'))
    ap.add_argument('--output',type=Path,default=Path('outputs/analysis/letters_restored.csv'))
    args=ap.parse_args()
    letters=read_csv(args.letters);audit=read_csv(args.audit)
    mapping={a['url']:a for a in audit}
    if len(mapping)!=89: raise ValueError(f'Ожидалось 89 изменений, получено {len(mapping)}')
    audit_fields=['addressee_resolution','addressee_evidence_heading','addressee_evidence_url','addressee_scope','addressee_confidence','addressee_review_note','addressee_recovered']
    for r in letters:
        a=mapping.get(r['url'])
        if a:
            if r.get('addressee','').strip():
                raise ValueError('Уже заполненный адресат: '+r['url'])
            for k in ['addressee','addressee_raw']+audit_fields: r[k]=a.get(k,'')
        else:
            for k in audit_fields:r.setdefault(k,'')
    fields=list(dict.fromkeys([k for r in letters for k in r.keys()]))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    if args.output.exists():raise FileExistsError('Результат существует: '+str(args.output))
    with args.output.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(letters)
    print('Писем:',len(letters),'| с адресатом:',sum(bool(r.get('addressee')) for r in letters),'| путь:',args.output)
if __name__=='__main__':main()
