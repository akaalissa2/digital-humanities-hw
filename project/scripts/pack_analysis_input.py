#!/usr/bin/env python3
"""Package V6 output and optional historical dev annotation for the analysis notebook."""
from pathlib import Path
import argparse,zipfile

def main():
 p=argparse.ArgumentParser()
 p.add_argument('--v6',type=Path,default=Path('outputs/preprocessing/v6_results.zip'))
 p.add_argument('--approved',type=Path,default=Path('data/private/approved_50.csv'))
 p.add_argument('--output',type=Path,default=Path('data/private/rvb_v8_input.zip'))
 a=p.parse_args()
 if not a.v6.is_file() or not zipfile.is_zipfile(a.v6):raise FileNotFoundError(f'Нет V6 ZIP: {a.v6}')
 if a.output.exists():raise FileExistsError(f'Не перезаписываем существующий архив: {a.output}')
 a.output.parent.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(a.output,'w',zipfile.ZIP_DEFLATED) as z:
  z.write(a.v6,'v6_results.zip')
  if a.approved.is_file():z.write(a.approved,'approved_50.csv')
 with zipfile.ZipFile(a.output) as z:
  assert z.testzip() is None
 print('Готово:',a.output,'| файлы:',z.namelist())
if __name__=='__main__':main()
