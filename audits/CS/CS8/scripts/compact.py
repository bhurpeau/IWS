import sys,re
for fn in sys.argv[1:]:
    out=[];F=[];E=[];fstart=None
    def flush():
        global F,E,fstart
        if F or E:
            out.append(f"[{fstart}] F: "+" ".join(F)); out.append("     E: "+" ".join(E))
        F=[];E=[];fstart=None
    for l in open(fn):
        l=l.rstrip('\n')
        m=re.match(r'^(\d+)([FE]) (.*)$',l)
        if m:
            if m.group(2)=='F':
                if E: flush()
                if fstart is None: fstart=m.group(1)
                F.append(m.group(3).strip())
            else:
                E.append(m.group(3).strip())
        else:
            flush()
    flush()
    open(fn.replace('diffonly/','compact/'),'w').write("\n".join(out)+"\n")
