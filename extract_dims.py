from pathlib import Path
import pypdf
p=Path(r'C:\Users\space\OneDrive\Desktop\Microchannel_research\Dropletgeneration.pdf')
reader=pypdf.PdfReader(str(p))
kw=['mm','μm','um','micron','micrometre','micrometer','mm,','mm)','mm.','mm;','diameter','width','depth','radius','nozzle','junction','T-junction','T junction','channel']
out=[]
for i,page in enumerate(reader.pages):
    text=page.extract_text() or ''
    lines=text.splitlines()
    for ln in lines:
        lnl=ln.lower()
        if any(k in lnl for k in kw):
            out.append(f"Page {i+1}: {ln}")

outpath=p.parent / 'droplet_dims.txt'
with open(outpath,'w',encoding='utf-8') as f:
    if out:
        for o in out:
            f.write(o + '\n')
    else:
        f.write('No matching lines found.')
print('Wrote', outpath)
