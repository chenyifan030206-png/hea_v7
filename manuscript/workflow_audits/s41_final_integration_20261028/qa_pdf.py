"""Extract real physical float locations, citation numbers, and render every page."""
import s41_task as t
import sys,re,subprocess,json
from pypdf import PdfReader
from PIL import Image,ImageDraw
mode=sys.argv[1];directory=t.L if mode=='formal' else t.A/'remote_build'
pdf=directory/'main_elsevier.pdf';r=PdfReader(pdf);aux=(directory/'main_elsevier.aux').read_text(encoding='utf-8');bbl=(directory/'main_elsevier.bbl').read_text(encoding='utf-8')
keys=re.findall(r'\\bibitem(?:\[[^]]*\])?\{([^}]+)\}',bbl)
citations=[{'key':k,'rendered_number':keys.index(k)+1,'doi':d,'version':mode} for k,d in zip(t.KEYS,t.DOIS)]
t.table(mode+'_CITATION_NUMBERS.csv',citations)
dest=r.named_destinations;rows=[]
for label,tail in re.findall(r'\\newlabel\{([^}]+)\}(.*)',aux):
    anchor=re.search(r'\}\{([^{}]+)\}\{\}\}',tail)
    if anchor and anchor[1] in dest:rows.append({'label':label,'physical_page':r.get_destination_page_number(dest[anchor[1]])+1,'aux':tail})
t.table(mode+'_ALL_LABEL_PAGES.csv',rows)
out=t.A/('pdf_'+mode);out.mkdir(exist_ok=True)
for n in range(1,len(r.pages)+1):
    subprocess.run(['pdftoppm','-f',str(n),'-l',str(n),'-singlefile','-r','115','-png',str(pdf),str(out/f'page-{n:02d}')],check=True,capture_output=True)
for start in range(0,len(r.pages),4):
    sheet=Image.new('RGB',(1600,2260),'#ddd');draw=ImageDraw.Draw(sheet)
    for j,n in enumerate(range(start+1,min(start+5,len(r.pages)+1))):
        im=Image.open(out/f'page-{n:02d}.png');im.thumbnail((780,1085));x=(j%2)*800+(800-im.width)//2;y=(j//2)*1130+28;sheet.paste(im,(x,y));draw.text(((j%2)*800+12,(j//2)*1130+8),f'{mode} physical page {n}',fill='black')
    sheet.save(out/f'contact-{start//4+1}.png')
t.js(mode+'_PDF_CHECK.json',{'pages':len(r.pages),'citations':citations,'relevant_labels':[x for x in rows if x['label'] in ['subsec:data_task_role','subsec:surrogate_performance','fig:data_task_role','fig:feature_optimization_gain','fig:surrogate_oof_diagnostics','tab:vc_reference_profiles','tab:validation_alloy_compositions']],'full_page_render_count':len(r.pages)})
print((t.A/(mode+'_PDF_CHECK.json')).read_text(encoding='utf-8'))
