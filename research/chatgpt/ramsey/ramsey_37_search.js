// Independent of the displayed witness. Also runnable with Node for verification.
function search37(mode,report,seed=137){
 const n=22,full=(1<<n)-1,bit=i=>1<<i,idx=b=>31-Math.clz32(b),pop=x=>{let k=0;while(x){x&=x-1;k++}return k};
 function random(m){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%m}
 const g=Array(n).fill(0);function edge(i,j){g[i]^=bit(j);g[j]^=bit(i)}
 function seven(s,k){if(!k)return 0;while(pop(s)>=k){let b=s&-s;s^=b;let r=seven(s&~g[idx(b)],k-1);if(r>=0)return b|r}return -1}
 function triangle(){for(let i=0;i<n;i++)for(let j=0;j<i;j++)if((g[i]&bit(j))&&(g[i]&g[j]))return true;return false}
 function offsets(m){return Array.from({length:11},(_,i)=>i).filter(i=>m&bit(i))}
 function ring(){const masks=[];for(let s=0;s<32;s++){let m=0;for(let i=1;i<=5;i++)if(s&bit(i-1))m|=bit(i)|bit(11-i);if(!offsets(m).some(i=>offsets(m).some(j=>m&bit((j-i+11)%11))))masks.push(m)}
 let tested=0;for(const a of masks)for(const b of masks)for(let c=0;c<2048;c++){
 // Rotate ring B to put a cross link at offset zero. Other rotations are equivalent.
 if(c&&!(c&1))continue;const ds=offsets(c);if(ds.some(i=>ds.some(j=>(a|b)&bit((j-i+11)%11))))continue;
 g.fill(0);for(let i=0;i<11;i++){for(let j=i+1;j<11;j++){if(a&bit(j-i))edge(i,j);if(b&bit(j-i))edge(i+11,j+11)}for(const d of ds)edge(i,11+(i+d)%11)}tested++;
 if(seven(full,7)<0&&!triangle())return `Found after checking ${tested} triangle-free candidates. Red offsets: A {${offsets(a)}}, B {${offsets(b)}}, A to B {${ds}}.`;
 }return 'No rule found.'}
 // Enumerate color-preserving permutations with no fixed point; require two 11-cycles.
 function rings(){const p=Array(n).fill(-1),deg=g.map(pop);function rec(i,used){if(i===n){let seen=0,cycles=[];for(let v=0;v<n;v++)if(!(seen&bit(v))){let c=[],j=v;while(!(seen&bit(j))){c.push(j);seen|=bit(j);j=p[j]}if(c.length!==11)return null;cycles.push(c)}return cycles}
 for(let j=0;j<n;j++){if(j===i||(used&bit(j))||deg[i]!==deg[j])continue;let ok=true;for(let k=0;k<i;k++)if(!!(g[i]&bit(k))!==!!(g[j]&bit(p[k]))){ok=false;break}if(!ok)continue;p[i]=j;let r=rec(i+1,used|bit(j));if(r)return r}return null}return rec(0,0)}
 if(mode==='ring')return ring();
 const pairs=[];for(let i=0;i<n;i++)for(let j=0;j<i;j++)pairs.push([i,j]);
 function saturate(){for(let t=pairs.length-1;t>=0;t--){let k=random(t+1);[pairs[t],pairs[k]]=[pairs[k],pairs[t]];const [i,j]=pairs[t];if(!(g[i]&bit(j))&&!(g[i]&g[j]))edge(i,j)}}
 for(let t=0;t<60000;t++){if(t%300===0)g.fill(0);saturate();let bad=seven(full,7);if(bad<0){if(triangle())throw Error('Triangle in candidate');let r=rings();return `Found a verified 22-record grid after ${t+1} candidates. `+(r?`Two rotating rings (record numbers): ${r.map(c=>c.map(v=>v+1).join(', ')).join(' / ')}. Red offsets: ${[ [r[0],r[0]],[r[1],r[1]],[r[0],r[1]] ].map(([a,b])=>b.map((v,i)=>g[a[0]]&bit(v)?i:null).filter(x=>x!==null).join(',')).join(' / ')}.`:'No color-preserving rotation with two 11-cycles.')}
 if(t%5000===0)report(`Candidate ${t+1}: blue seven at ${Array.from({length:n},(_,i)=>i).filter(i=>bad&bit(i)).map(i=>i+1).join(', ')}. Changing a link.`);
 const v=[];while(bad){let b=bad&-bad;v.push(idx(b));bad^=b}let i=v.splice(random(7),1)[0],j=v[random(6)],common=g[i]&g[j];while(common){let b=common&-common;edge(random(2)?i:j,idx(b));common^=b}edge(i,j);
 }return 'Stopped after 60,000 candidates. No witness found in this run. This is not a proof that none exists.'
}
if(typeof module!=='undefined')module.exports=search37;
