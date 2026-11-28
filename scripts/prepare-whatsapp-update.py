#!/usr/bin/env python3
"""Apply the reviewed WhatsApp source bundle while preserving official Firebase and Vite settings."""
from pathlib import Path
from zipfile import ZipFile
import shutil

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / 'whatsapp-source-sanitized.zip'
PRESERVED = {
    'src/components/EstriboSummaryByMedida.tsx',
    'src/components/SummaryStrip.tsx',
    'src/lib/localTestStore.ts',
}
PROTECTED = {'firebase-applet-config.json', 'firestore.rules', 'vite.config.ts'}
if not BUNDLE.is_file():
    raise SystemExit(f'Missing source bundle: {BUNDLE}')
with ZipFile(BUNDLE) as archive:
    for name in archive.namelist():
        if name.startswith('/') or '..' in Path(name).parts:
            raise SystemExit(f'Unsafe path in bundle: {name}')
        if name in PROTECTED or name.endswith('/firestore.rules'):
            raise SystemExit(f'Protected file found in bundle: {name}')
        if name in PRESERVED:
            continue
        target = ROOT / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with archive.open(name) as source, target.open('wb') as destination:
            shutil.copyfileobj(source, destination)
print('Applied sanitized WhatsApp source bundle; official Firebase config, Firestore rules, Vite base, and compatibility files were preserved.')
