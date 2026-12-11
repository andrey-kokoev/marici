"""Read the same port edge as loss of a blue six and creation of a red triangle."""
from ramsey_relative_sign_joint_context import graph,grow,build,verdict,D,combinations,sha256,json

def run():
    src=json.loads((D.parent/'ramsey_port_repair_orbits.json').read_text());S=grow(tuple(tuple(x-1 for x in s) for s in src['supports']),1);a=graph(9,S,0);pairs=list(combinations(range(5),2));report={};counts=0
    for k,f in [(7,{6,7}),(9,{8})]:
        terms={}
        for q in combinations(sorted(set(range(14))-f),6):
            if all(not a[i]>>j&1 for i,j in combinations(q,2)):
                P=frozenset(i-8 for i in q if i>=9);terms.setdefault(P,[]).append([i+1 for i in q if i<9])
        mins=[p for p in terms if not any(t<p for t in terms)];report[k]=[dict(ports=sorted(p),site_witnesses=terms[p]) for p in sorted(mins,key=sorted)]
        if k==7:assert set(mins)==set(map(frozenset,combinations([1,2,3,4],3)))
        else:assert all(p&{1,i,4} for p in mins for i in [2,3]);assert all(8 not in S[i-1] for i in [1,2,3,4])
    for c in range(1024):
        if not verdict(graph(9,S,c)):continue
        counts+=1;red=lambda i,j:bool(c>>pairs.index((i-1,j-1))&1);assert red(2,4) or red(3,4)
        for i in (2,3):assert verdict(build({9:(1,i,4)},S,c))==(not red(i,4))
    out=dict(protocol_sha=sha256((D.parent/'ramsey_decoder_witness_protocol.md').read_bytes()).hexdigest(),source_geometry_minimal_terms=report,verified_legal_parents=counts);print(out);dest=D.parent/'ramsey_decoder_witness.json';s=json.dumps(out,indent=2)+'\n';assert not dest.exists() or dest.read_text()==s;dest.write_text(s)
if __name__=='__main__':run()
