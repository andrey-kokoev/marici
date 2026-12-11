"""Test each choice of a small row against all other pairs at once.
Temporary assumptions only. No branch is extended to a complete coloring.
"""
from check_38_pair_rows import paired,joint,check,profiles


def conditioned(s,edges,clauses,allowed,red,small,tests,by,live,D,two=False):
    n=len(s)
    def bits(mask):
        while mask:
            b=mask&-mask; yield b.bit_length()-1;mask^=b
    rel={}
    for i in range(n):
        for t in bits(live[i]):
            r=D[i][t];row=[]
            for j in range(n):
                ok=live[j]
                if i!=j:
                    if r>>j&1:
                        ok &= by[j][i]
                        for w in bits(r):ok &= ~by[j][w]
                    else:ok &= ~by[j][i]
                    for x,hit in tests[i][j]:
                        if not r&x:ok &=hit
                row.append(ok)
            rel[i,t]=row
    # Prune conditional domains. A forbidden blue group also needs an edge
    # jointly supported by the two incident row domains after pruning.
    cs=sorted({c&allowed for c in clauses if not c&red},key=int.bit_count)
    end={b:p for p,b in edges.items()}
    def valid(i,t,j2=None,t2=None,units=False):
        L=live[:];L[i]=1<<t
        if j2 is not None:L[j2]=1<<t2
        while True:
            changed=False
            for j in range(n):
                keep=0
                for a in bits(L[j]):
                    if all(x&y for x,y in zip(L,rel[j,a])):keep |= 1<<a
                if not keep:return False
                if L[j]!=keep:changed=True;L[j]=keep
            if changed:continue
            possible=sum(b for (j,k),b in edges.items() if L[j]&by[j][k] and L[k]&by[k][j]);must=0
            for c in cs:
                a=c&possible
                if not a:return False
                if units and a&(a-1)==0:must|=a
            for a in bits(must):
                j,k=end[1<<a];u=L[j]&by[j][k];v=L[k]&by[k][j]
                if not u or not v:return False
                if u!=L[j] or v!=L[k]:changed=True;L[j],L[k]=u,v
            if not changed:return True
    before=sum(m.bit_count() for m in live); tested=0
    # Test the smallest domains first. Stop after two distinct row positions
    # or as soon as all choices of a row are contradicted.
    anchors=sorted(range(n),key=lambda i:live[i].bit_count())[:2]
    for i in anchors:
        num=live[i].bit_count();keep=0
        for t in bits(live[i]):
            tested+=1
            if valid(i,t):keep|=1<<t
        live[i]=keep
        print('row',i,'options',num,'survive',keep.bit_count(),flush=True)
        if not keep:return ('rejected via conditioning',red.bit_count(),tested)
    if two:
        i,j=anchors; total=live[i].bit_count()*live[j].bit_count();agree=0;basic=0;enhanced=0;left=set();right=set()
        for t in bits(live[i]):
            for u in bits(rel[i,t][j]&live[j]):
                agree+=1
                if not valid(i,t,j,u):continue
                basic+=1
                if valid(i,t,j,u,units=True):enhanced+=1;left.add(t);right.add(u)
        return ('pair conditioning',red.bit_count(),total,agree,basic,enhanced,len(left),len(right))
    return ('open via conditioning',red.bit_count(),tested,before-sum(m.bit_count() for m in live))

if __name__=='__main__':
    import sys
    def record(s):
        r=check(s,lambda *a:joint(*a,on_stable=lambda *b:paired(*b,on_stable=lambda *c:conditioned(*c,two='--pair' in sys.argv))))
        if 'conditioning' in r[0]:print(r,flush=True)
    profiles(6,record)
