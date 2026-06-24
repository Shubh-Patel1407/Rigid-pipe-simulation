from pathlib import Path
import pypdf
p=Path(r'C:\Users\space\OneDrive\Desktop\Microchannel_research\Dropletgeneration.pdf')
reader=pypdf.PdfReader(str(p))
kwds=['t-junction','t junction','t-junction','junction','channel','width','depth','mm','um','\u03bcm','\u00b5m','micron','nozzle','diameter','radius','t junction']
found={}
for i,page in enumerate(reader.pages):
    text=page.extract_text() or ''
    low=text.lower()
    if any(k in low for k in kwds):
        lines=[ln for ln in text.splitlines() if any(k in ln.lower() for k in kwds)]
        if lines:
            found[i+1]=lines
if not found:
    print('No matches')
else:
    for pg,lines in found.items():
        print('--- Page',pg,'---')
        for ln in lines[:200]:
            print(ln)
