"""Reorder only same-group keys in approved4.3 from actual BibTeX numbering."""
from core39 import *
def sort():
    aux=(LATEX/'main_elsevier.aux').read_text(encoding='utf-8');nums={k:int(n) for k,n in re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',aux)}
    p=ROOT/S4;data=p.read_bytes();pre,sec,post=split_s43(data);s=sec.decode('utf-8');changes=[]
    def fix(m):
        ks=m.group(1).split(',');assert all(k in nums for k in ks);ordered=sorted(ks,key=nums.get)
        if ks!=ordered:changes.append(dict(before=','.join(ks),before_numbers=','.join(str(nums[k]) for k in ks),after=','.join(ordered),after_numbers=','.join(str(nums[k]) for k in ordered)))
        return '\\cite{'+','.join(ordered)+'}'
    new=re.sub(r'\\cite\{([^}]+)\}',fix,s);p.write_bytes(pre+new.encode('utf-8')+post);table('CITATION_GROUP_SORT_FIXES.csv',changes)
    print('Same-group sorting changes',len(changes));assert len(changes)==3
if __name__=='__main__':sort()
