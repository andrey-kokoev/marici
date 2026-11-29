// Flip the last two hops of one displayed path without changing any contact.
import assert from 'node:assert/strict';
import {site,route} from '../../../examples/ramsey-cube/fcc.mjs';
import {vertices,relation} from '../../../examples/ramsey-cube/model.mjs';
const p=route(3,14), q=route(12,14), alt=structuredClone(p);
assert.equal(relation(3,14),'R'); assert.equal(relation(12,14),'R');
alt[alt.length-2]=q.at(-2);
const dist=(a,b)=>a.reduce((d,x,i)=>d+(x-b[i])**2,0);
assert.ok(alt.every((x,i)=>!i||dist(x,alt[i-1])===2));
assert.ok(!vertices.some(v=>dist(site(v),alt.at(-2))===0));
assert.equal(dist(alt.at(-2),site(14)),2); // permitted final corner approach
assert.equal(new Set(alt.map(String)).size,alt.length);
const edges=r=>r.slice(1).map((x,i)=>[String(r[i]),String(x)].sort().join(':'));
const common=r=>edges(r).filter(e=>edges(q).includes(e));
assert.equal(common(p).length,0);assert.equal(common(alt).length,1);
console.log(JSON.stringify({anchor:site(14),oldApproach:p.at(-2),newApproach:alt.at(-2),length:p.length-1,oldShared:common(p),newShared:common(alt)}));
