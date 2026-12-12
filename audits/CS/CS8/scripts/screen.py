import sys,re
neg_fr=re.compile(r"\b(pas|jamais|aucun\w*|ni|sans|non|nul\w*|rien)\b",re.I)
neg_en=re.compile(r"\b(not|no|never|none|nor|neither|without|non|nothing|cannot|n't)\b|n't",re.I)
mod_fr=re.compile(r"\b(peut|peuvent|pourrait|doit|doivent|suffit|nécessaire\w*|seulement|uniquement|exactement|approch\w*|conditionnel\w*|relativ\w*|unique\w*|ouvert\w*)\b",re.I)
mod_en=re.compile(r"\b(can|may|might|could|must|suffices?|necessar\w*|only|solely|exact\w*|approximat\w*|conditional\w*|relative\w*|unique\w*|open)\b",re.I)
def math(s): return sorted(re.findall(r'\\\((.*?)\\\)',s))
def cmds(s): return sorted(re.findall(r'\\(?:c?ref|Cref|eqref|label|cite)\{[^}]*\}',s))
def nums(s):
    s=s.replace('{,}','.').replace('{.}','.')
    return sorted(re.findall(r'(?<![A-Za-z\\])\d+(?:[.,]\d+)?',s))
for fn in sys.argv[1:]:
    L=open(fn).read().split('\n')
    for i in range(0,len(L)-1,2):
        if not L[i].startswith('['): continue
        f=L[i].split(' F: ',1)[1]; e=L[i+1].split(' E: ',1)[1] if ' E: ' in L[i+1] else ''
        flags=[]
        if math(f)!=math(e): flags.append('MATH')
        if cmds(f)!=cmds(e): flags.append('REF')
        nf=[x.replace(',','.') for x in nums(f)]; ne=[x for x in nums(e)]
        if nf!=ne: flags.append(f'NUM{nf}vs{ne}')
        a=len(neg_fr.findall(f)); b=len(neg_en.findall(e))
        if a!=b: flags.append(f'NEG{a}/{b}')
        a=len(mod_fr.findall(f)); b=len(mod_en.findall(e))
        if abs(a-b)>=1: flags.append(f'MOD{a}/{b}')
        if not e: flags.append('ENVIDE')
        if flags: print(fn.split('/')[-1],L[i].split(']')[0]+']',' '.join(flags))
