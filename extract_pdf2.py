import sys
try:
    import pypdf
except Exception:
    import subprocess, sys
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--user', 'pypdf'])
    import pypdf
from pathlib import Path
p=Path(r'C:\Users\space\OneDrive\Desktop\Microchannel_research\Dropletgeneration.pdf')
if not p.exists():
    print('PDF not found at', p)
    sys.exit(1)
reader=pypdf.PdfReader(str(p))
kwds=['T-junction','T junction','T-Junction','junction','channel','width','depth','mm','um','μm','micron','nozzle','diameter','radius','cross','section','T junction']
found={}
for i,page in enumerate(reader.pages):
    try:
        text=page.extract_text() or ''
    except Exception as e:
        text=''
    low=text.lower()
    if any(k.lower() in low for k in kwds):
        lines=[ln.strip() for ln in text.splitlines() if any(k.lower() in ln.lower() for k in kwds)]
        if lines:
            found[i+1]=lines
if not found:
    print('No keyword matches found via text extraction. PDF may be scanned or text-encoding is non-extractable.')
else:
    for pg,lines in found.items():
        print(f"--- Page {pg} ---")
        for ln in lines[:50]:
            print(ln)
