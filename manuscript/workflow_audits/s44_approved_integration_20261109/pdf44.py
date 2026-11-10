from integrate44 import *
from pypdf import PdfReader
from PIL import Image,ImageDraw
def run():
    log=(LATEX/'main_elsevier.log').read_text(encoding='utf-8',errors='replace')
    patterns=dict(fatal=r'Fatal error',undefined_citations=r'Citation .* undefined',undefined_references=r'Reference .* undefined',duplicate_labels=r'multiply defined',overfull_hbox=r'Overfull \\hbox',underfull_hbox=r'Underfull \\hbox',overfull_vbox=r'Overfull \\vbox',missing_characters=r'Missing character')
    old=(OUT/'backups/manuscript/latex/main_elsevier.log').read_text(encoding='utf-8',errors='replace')
    stats={k:len(re.findall(p,log)) for k,p in patterns.items()};prior={k:len(re.findall(p,old)) for k,p in patterns.items()}
    assert not any(stats[k] for k in ['fatal','undefined_citations','undefined_references','duplicate_labels','overfull_hbox','missing_characters'])
    r=PdfReader(ROOT/PDF);pages=[]
    for i,p in enumerate(r.pages):
        t=p.extract_text();pages.append(dict(physical_page=i+1,characters=len(t),s44_start='适用域约束下' in t,fig8_caption='Candidate-space distribution' in t,fig9_caption='Screening-evidence matrix' in t,table_caption='Nominal compositions' in t,reference_page='References' in t))
        write('pdf_text/page_'+str(i+1).zfill(2)+'.txt',t)
    table('PDF_PAGE_MAP.csv',pages)
    aux=(LATEX/'main_elsevier.aux').read_text(encoding='utf-8',errors='replace')
    cited=dict(re.findall(r'\\bibcite\{([^}]+)\}\{\{([0-9]+)\}',aux))
    labels={k:v for k,v in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}',aux)}
    table('S44_FINAL_CITATION_NUMBERS.csv',[dict(key=k,pdf_number=cited[k]) for k in KEYS])
    table('ALL_FINAL_CITATION_NUMBERS.csv',[dict(key=k,pdf_number=v) for k,v in cited.items()])
    bbl=(LATEX/'main_elsevier.bbl').read_text(encoding='utf-8',errors='replace')
    count=len(re.findall(r'\\bibitem',bbl));assert count==len(cited)
    table('FIGURE_TABLE_LABELS.csv',[dict(label=k,number=v) for k,v in labels.items() if k.startswith(('fig:','tab:'))])
    changes=[]
    for k,p in patterns.items():
        for m in re.finditer(p,log):changes.append(dict(kind=k,context=log[max(0,m.start()-100):m.end()+160].replace('\n',' ')))
    table('BUILD_WARNINGS.csv',changes)
    for n in ['main_elsevier.log','main_elsevier.blg','main_elsevier.aux','main_elsevier.bbl','main_elsevier.fls']:
        shutil.copyfile(LATEX/n,OUT/n)
    stats.update(pdf_pages=len(r.pages),pdf_sha256=sha(ROOT/PDF),reference_count=count,prior_warnings=prior,table_label_number=labels.get('tab:validation_compositions'),temporary_jobname=False)
    write('BUILD_QA.json',json.dumps(stats,indent=2));print(json.dumps(stats,indent=2))
    dest=OUT/'pdf_pages';dest.mkdir(exist_ok=True)
    subprocess.run(['pdftoppm','-scale-to','800','-png',str(ROOT/PDF),str(dest/'all')],check=True)
    for i in [p['physical_page'] for p in pages if p['s44_start'] or p['fig8_caption'] or p['fig9_caption'] or p['table_caption']]:
        subprocess.run(['pdftoppm','-f',str(i),'-l',str(i),'-scale-to','1900','-png',str(ROOT/PDF),str(dest/'detail')],check=True)
    ims=[]
    for p in sorted(dest.glob('all-*.png')):
        im=Image.open(p).convert('RGB');im.thumbnail((240,340));tile=Image.new('RGB',(260,370),'white');tile.paste(im,((260-im.width)//2,20));ImageDraw.Draw(tile).text((10,3),p.stem,fill='black');ims.append(tile)
    sheet=Image.new('RGB',(260*5,370*((len(ims)+4)//5)),'#cccccc')
    for i,im in enumerate(ims):sheet.paste(im,((i%5)*260,(i//5)*370))
    sheet.save(dest/'CONTACT_SHEET.png')
if __name__=='__main__':run()
