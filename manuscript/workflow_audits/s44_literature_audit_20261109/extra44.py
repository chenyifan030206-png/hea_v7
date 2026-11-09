from sources44 import *
import subprocess
for d in DOIS[-1:]:fetch('https://api.crossref.org/works/'+d,CACHE/'public'/(slug(d)+'.json'))
for name,url in [
 ('khat22','https://par.nsf.gov/servlets/purl/10343399'),
 ('myung','https://pubs.rsc.org/en/content/articlepdf/2024/dd/d4dd00281d')]:
    b=fetch(url,CACHE/'public'/(name+'.pdf'))
    if b.startswith(b'%PDF'):subprocess.run(['pdftotext','-layout',str(CACHE/'public'/(name+'.pdf')),str(CACHE/'public'/(name+'_pdf.txt'))],check=True)
for name,url in [
 ('openalex_schultz','https://api.openalex.org/works/https://doi.org/10.1038/s41524-025-01573-x'),
 ('openalex_forward_verified','https://api.openalex.org/works?filter=cites:W4409175124&per-page=8'),
 ('semantic_schultz','https://api.semanticscholar.org/graph/v1/paper/DOI:10.1038/s41524-025-01573-x?fields=title,year,references.title,references.externalIds,citations.title,citations.externalIds')]:
    fetch(url,CACHE/'public'/(name+'.json'))
csvwrite(OUT/'EXTRA_PUBLIC_ACCESS_LOG.csv',logs)
