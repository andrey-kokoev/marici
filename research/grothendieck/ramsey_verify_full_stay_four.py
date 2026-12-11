"""Check all four components against labeled counts. Requires rustc on PATH."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
from ramsey_full_stay_row import row, families, PARENTS
from ramsey_near_stay_transfer import labeled_four

if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/('check.exe' if os.name=='nt' else 'check')
        subprocess.run(['rustc','-O',Path(__file__).with_name('ramsey_four_label_check.rs'),'-o',exe],check=True)
        for name,g,s,k in zip('AB',PARENTS,(9,17),(32,8)):
            for arms in ((2,k,2|k),(0,2|k,2|k)):
                _,I,M,_=families(g,s,arms); M=sorted(M);N=[x for x in I if x.bit_count()==M[0].bit_count()-1]
                res,_=row(I,M,N,4)
                data=''.join(f'{x} {sum(1<<i for i,m in enumerate(M) if not x&m)}\n' for x in I)
                raw=subprocess.check_output([exe],input=data,text=True)
                assert [tuple(map(int,z.split())) for z in raw.splitlines()]==[res[j] for j in ('empty/top','edge','star')]
                assert labeled_four(I,M,N)==res['empty/near'];print('all components matched:',name,len(I),flush=True)
