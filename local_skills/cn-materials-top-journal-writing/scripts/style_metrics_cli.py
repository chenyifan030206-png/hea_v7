#!/usr/bin/env python3
"""Lightweight, non-diagnostic Chinese prose audit for .txt/.md/.docx/.pdf.

Usage:
  python style_metrics_cli.py file.docx --out metrics.json
  python style_metrics_cli.py file.pdf --pages 98-108 --out metrics.json

Statistics are heuristic indicators for revision, never AI-authorship scores.
"""
import argparse, json, re, statistics
from pathlib import Path


def text_from(path, pages=None):
    ext=path.suffix.lower()
    if ext in ('.txt','.md','.tex'):
        return path.read_text(encoding='utf-8-sig',errors='replace')
    if ext=='.docx':
        from docx import Document
        return '\n'.join(p.text for p in Document(str(path)).paragraphs)
    if ext=='.pdf':
        import fitz
        d=fitz.open(str(path))
        ids=range(len(d)) if not pages else [p-1 for p in pages]
        return '\n'.join(d[i].get_text() for i in ids if 0<=i<len(d))
    raise ValueError('Unsupported suffix: '+ext)


def pages_parse(s):
    out=[]
    for p in s.split(','):
        if '-' in p:
            a,b=map(int,p.split('-',1));out.extend(range(a,b+1))
        else:out.append(int(p))
    return sorted(set(out))


def metrics(s):
    s=re.sub(r'\\(?:cite|ref|label|input)\{[^{}]*\}', '',s)
    s=re.sub(r'\s+', '',s)
    n_zh=len(re.findall(r'[\u4e00-\u9fff]',s))
    cuts=re.split(r'[。！？]',s)
    sent=[len(re.findall(r'[\u4e00-\u9fff]',q)) for q in cuts]
    sent=[n for n in sent if n>=5]
    patt={
        'figure_mentions':r'图\d+(?:[-.]\d+)?',
        'formulaic_figure_intro':r'由图[^。]{0,16}(?:可知|可见)|如图\d+[^。]{0,12}所示',
        'causals':r'这是由于|由于|因此|导致|使得',
        'defensive_markers':r'不能|无法|并不|尚未|避免|不是[^。]{0,40}而是',
        'strong_verbs':r'证明|充分验证|必然|显著',
        'colons':r'：', 'semicolons':r'；',
    }
    return {'chinese_chars':n_zh,'sentences':len(sent),
       'mean_hanzi_sentence_length':round(statistics.mean(sent),1) if sent else None,
       'median_hanzi_sentence_length':round(statistics.median(sent),1) if sent else None,
       'p25_hanzi':sorted(sent)[int(.25*(len(sent)-1))] if sent else None,
       'p75_hanzi':sorted(sent)[int(.75*(len(sent)-1))] if sent else None,
       'count':{k:len(re.findall(p,s)) for k,p in patt.items()},
       'method_note':'Descriptive heuristic, not an AI authorship detector; PDF may include captions/headers.'}


def main():
    a=argparse.ArgumentParser();a.add_argument('file');a.add_argument('--pages',help='1-based ranges e.g. 90-95,101,105-108');a.add_argument('--out');args=a.parse_args()
    p=Path(args.file)
    out=metrics(text_from(p,pages_parse(args.pages) if args.pages else None))
    if args.out:Path(args.out).write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
