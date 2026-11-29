"""Seven new ports: test column coverage against exact mixed blue-clique constraints on P8. Column 9 cannot join a blue clique containing a port."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import json
from ramsey_append_column_pair_veto import triples


def run():
    rows=sorted(triples(9)-triples(8)); tests=[]; misses=Counter();examples={}
    for k in range(2,5):
        for I in combinations(range(1,9),k):
            if any(b==a+1 for a,b in zip(I,I[1:])):continue
            hits=sum(1<<j for j,r in enumerate(rows) if set(I).intersection(r));tests.append((I,hits))
    n=passed=legal=0
    for ix in combinations(range(15),7):
        n+=1; fam=[rows[j] for j in ix];s=sum(1<<j for j in ix)
        if not set(range(1,7))<=set().union(*fam):continue
        passed+=1
        for I,hits in tests:
            if (hits&s).bit_count()>=len(I)-1:continue
            misses[len(I)]+=1
            examples.setdefault(len(I),dict(rows=fam,columns=I,blue_rows=[r for r in fam if not set(r).intersection(I)]));break
        else:legal+=1
    assert legal==4501
    return dict(total=n,six_columns_covered=passed,legal=legal,first_failure_by_size=misses,examples=examples)
if __name__=='__main__':
    result=run();print(result);(Path(__file__).resolve().parents[1]/'results/ramsey_append_column_seven_cover.json').write_text(json.dumps(result,indent=2)+'\n')
