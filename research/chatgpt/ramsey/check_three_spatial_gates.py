"""Eliminate later point coordinates. Four free parameters in the first write,
then three scalar distance tests and discrete sphere-side choices. The graph
supplies contact incidences, not coordinates. All labels below are writer roles.
"""
from itertools import combinations
from check_forward_spatial_pole_gate import add,sub,scale,dot,cross,sq,graphs,forward


def unit(v,sqrt):return scale(v,1/sqrt(dot(v,v)))
def cs(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)


def eight(params,sqrt):
    t,u,v,z=params
    h=sqrt(5);r=sqrt((5+h)/10);X=r*(h-1)/4;Y=(1+h)/4;B=-r*(1+h)/4
    a=(r,0,0);head=(X,Y,0);n=(B,0.5,0);b=(B,-0.5,0);w=(X,-Y,0);Z=(0,0,1)
    mid=scale(add(a,b),0.5);off=sub(w,mid);c,s=cs(t)
    x=add(mid,add(scale(off,c),scale(Z,sqrt(dot(off,off))*s)))
    den=1+u*u+v*v;y=add(w,(2*u/den,2*v/den,(u*u+v*v-1)/den))
    axis=unit(sub(y,x),sqrt);orig=sub(b,a);e=unit(sub(orig,scale(axis,dot(orig,axis))),sqrt);f=cross(axis,e);c,s=cs(z)
    p=add(scale(add(x,y),0.5),scale(add(scale(e,c),scale(f,s)),sqrt(1-sq(x,y)/4)))
    return [a,head,n,b,w,p,x,y]


def trilat(P,row,sqrt,sign):
    a,b,c=[P[v] for v in row];u=sub(b,a);v=sub(c,a);n=cross(u,v);d=dot(n,n)
    off=scale(add(scale(cross(v,n),dot(u,u)),scale(cross(n,u),dot(v,v))),1/(2*d))
    return add(add(a,off),scale(n,sign*sqrt((1-dot(off,off))/d)))


def schedule():
    G,tag,rows=graphs();H,_=forward(G,(0,1),tag);extra=sorted(H.keys()-G.keys());mirrors=[];last=[]
    for x in extra:
        q=sorted(H[x]&G.keys())
        if len(q)==3:
            old,=set.intersection(*(G[v] for v in q));mirrors.append((x,q,old))
        else:last.append((x,q))
    for x,q in last:q.extend(v for v,r,w in mirrors if x in H[v])
    assert all(len(q)==3 for x,q in last) and mirrors[1][0] in H[mirrors[0][0]] and last[1][0] in H[last[0][0]]
    return rows,mirrors,last,H


def evaluate(params,mask,sqrt,plan):
    rows,mirrors,last,_=plan;P=eight(params,sqrt)
    side=lambda i:1 if mask&(1<<i) else -1
    A=[trilat(P,row,sqrt,side(j)) for j,row in enumerate(rows)]
    u,v,w=(sub(x,A[0]) for x in A[1:]);M=(cross(v,w),cross(w,u),cross(u,v));det=dot(u,M[0])
    disp=scale(add(add(scale(M[0],dot(u,u)),scale(M[1],dot(v,v))),scale(M[2],dot(w,w))),1/(2*det))
    P+= [add(A[0],disp)]+A
    for x,(i,j,k),old in mirrors:
        norm=cross(sub(P[j],P[i]),sub(P[k],P[i]));assert x==len(P)
        P.append(sub(P[old],scale(norm,2*dot(sub(P[old],P[i]),norm)/dot(norm,norm))))
    for m,(x,q) in enumerate(last):
        assert x==len(P);P.append(trilat(P,q,sqrt,side(m+4)))
    return (dot(disp,disp)-1,sq(P[mirrors[0][0]],P[mirrors[1][0]])-1,sq(P[last[0][0]],P[last[1][0]])-1),P
