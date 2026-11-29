"""Necessary weighted-subset counts for independent equality-group verdicts."""
def partitions(n,k,lo=1):
 if k==0:
    if n==0:yield ()
    return
 for i in range(lo,n//k+1):
    for p in partitions(n-i,k-1,i):yield (i,)+p
for k in range(8,16):
 ok=[];total=0
 for p in partitions(36,k):
    if max(p)>5:continue  # exact single-class bound: ramsey_one_group_shapes.py
    a=[1]+[0]*15;total+=1
    for w in p:
        for n in range(15,w-1,-1):a[n]+=a[n-w]
    if a[14]>=126 and a[15]>=84:ok.append((p,a[14],a[15]))
 print(k,total,len(ok),ok[:1]);
 if ok:break
