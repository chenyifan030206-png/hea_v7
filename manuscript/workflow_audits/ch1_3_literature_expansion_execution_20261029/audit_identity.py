from acquire import *
import bibtexparser, difflib, html, unicodedata
def norm(x):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',html.unescape(x)).lower())
def run():
    entries=bibtexparser.loads((ROOT/'manuscript/latex/bib/references.bib').read_text(encoding='utf-8-sig')).entries
    used=set()
    for p in (ROOT/'manuscript/latex/sections').glob('0[123]*.tex'):
        used.update(k.strip() for m in re.finditer(r'\\cite\w*\{([^}]+)\}',p.read_text(encoding='utf-8')) for k in m[1].split(','))
    rows=[]
    for e in entries:
        doi=e.get('doi','').lower()
        c,cs=public_json('https://api.crossref.org/works/'+doi,'cr') if doi else (None,'no_doi')
        c=(c or {}).get('message',{})
        title=' '.join(c.get('title',[]))
        rows.append({'key':e['ID'],'used_ch1_3':e['ID'] in used,'doi':doi,'status':cs,'local_title':e.get('title',''),'verified_title':title,'title_similarity':round(difflib.SequenceMatcher(None,norm(e.get('title','')),norm(title)).ratio(),3),'local_year':e.get('year',''),'published_date':str(c.get('published',{}).get('date-parts','')),'print_date':str(c.get('published-print',{}).get('date-parts','')),'local_volume':e.get('volume',''),'registry_volume':c.get('volume',''),'local_pages':e.get('pages',''),'registry_pages':c.get('page') or c.get('article-number',''),'local_authors':e.get('author',''),'registry_authors':'; '.join(x.get('given','')+' '+x.get('family','') for x in c.get('author',[]))})
    table('BIB_IDENTITY_ALL_ENTRIES.csv',rows)
    for r in rows:
        if r['used_ch1_3'] or r['title_similarity']<.7:print(json.dumps({k:r[k] for k in ['key','used_ch1_3','title_similarity','local_title','verified_title','local_year','published_date','local_pages','registry_pages']},ensure_ascii=False))
if __name__=='__main__':run()
