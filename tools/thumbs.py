#!/usr/bin/env python3
"""포스터 미리보기 그림 만들기 (macOS)

  python3 tools/thumbs.py

assets/files/ 아래 posters 폴더의 PDF마다 첫 페이지를 같은 이름의 .jpg 로 만듭니다.
(예: assets/files/2027/posters/p01-hong.pdf → p01-hong.jpg)
자료실의 포스터 카드가 이 그림을 미리보기로 씁니다. 그림이 없으면 PDF 아이콘이 대신 보입니다.
이미 있고 PDF보다 새 그림이면 건너뜁니다. macOS 기본 도구(sips)를 사용합니다.
"""
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ROOT / 'assets' / 'files'

if not shutil.which('sips'):
    sys.exit('sips 를 찾을 수 없습니다 (macOS 에서 실행하세요).')

pdfs = sorted(FILES.glob('*/posters/*.pdf')) + sorted(FILES.glob('*/posters/*.PDF'))
if not pdfs:
    print('assets/files/<연도>/posters/ 에 PDF가 없습니다.')
for pdf in pdfs:
    jpg = pdf.with_suffix('.jpg')
    if jpg.exists() and jpg.stat().st_mtime >= pdf.stat().st_mtime:
        print(f'건너뜀  {jpg.relative_to(ROOT)}')
        continue
    run = lambda *a: subprocess.run(['sips', *a], check=True, capture_output=True)
    run('-s', 'format', 'jpeg', '-s', 'formatOptions', '82', str(pdf), '--out', str(jpg))
    run('-Z', '900', str(jpg))  # 긴 변 900px
    print(f'만듦    {jpg.relative_to(ROOT)}')
