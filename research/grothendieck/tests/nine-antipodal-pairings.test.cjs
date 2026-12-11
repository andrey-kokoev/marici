'use strict';
// Algebra checks on nine explicitly named permutations. No graph/coloring search.
const test = require('node:test');
const assert = require('node:assert/strict');
function permutation(...cycles) {
  const p=[1,2,3,4];
  for(const cycle of cycles) cycle.forEach((i,k) => { p[i-1]=cycle[(k+1)%cycle.length]; });
  return p;
}
const compose=(p,q)=>q.map(i=>p[i-1]);
const key=p=>p.join('');
function inverse(p) { const q=[]; p.forEach((j,i)=>{q[j-1]=i+1;}); return q; }
const conjugate=(g,p)=>compose(compose(g,p),inverse(g));
const fibers=[
  [permutation([1,2],[3,4]),permutation([1,3,2,4]),permutation([1,4,2,3])],
  [permutation([1,3],[2,4]),permutation([1,2,3,4]),permutation([1,4,3,2])],
  [permutation([1,4],[2,3]),permutation([1,2,4,3]),permutation([1,3,4,2])]
];
const states=fibers.flat();
function orbitSizes(g, domain) {
  const keys=new Set(domain.map(key)), seen=new Set(), sizes=[];
  for(const initial of domain) {
    if(seen.has(key(initial))) continue;
    let p=initial, size=0;
    do {
      assert(keys.has(key(p)), 'domain must be preserved');
      assert(!seen.has(key(p)), 'an orbit must return to its start');
      seen.add(key(p)); size++; p=conjugate(g,p);
    } while(key(p)!==key(initial));
    sizes.push(size);
  }
  return sizes.sort((a,b)=>a-b);
}
test('the three declared fibers have distinct states and inverse square roots',()=>{
  assert.equal(new Set(states.map(key)).size,9);
  for(const p of states) assert(p.every((j,i)=>j!==i+1));
  for(const [p,q,r] of fibers) {
    assert.deepEqual(compose(q,q),p);
    assert.deepEqual(compose(r,r),p);
    assert.deepEqual(inverse(q),r);
  }
});
test('middle multiplicities recover each fiber but not its root orientation',()=>{
  const pairs=[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]];
  const counts=p=>pairs.map(s=>s.filter(i=>!s.includes(p[i-1])).length);
  for(const [p,q,r] of fibers) {
    assert.deepEqual(counts(q),counts(r));
    assert.deepEqual(counts(p).map(x=>x===0),counts(q).map(x=>x===2));
    assert.equal(counts(p).filter(x=>x===0).length,2);
    assert(counts(q).every(x=>x>0));
  }
});
test('the retained square and marked conjugation matching have the stated types',()=>{
  const q=permutation([1,2,3,4]);
  const h=compose(q,q);
  const remaining=states.filter(s=>key(s)!==key(q));
  assert.deepEqual(orbitSizes(h,remaining),[1,1,1,1,2,2]);
  const [x,p0,p1]=fibers[0];
  const [y,t0,t1]=fibers[2];
  assert.deepEqual(conjugate(q,x),y);
  assert.deepEqual(conjugate(q,p0),t0);
  assert.deepEqual(conjugate(q,p1),t1);
  assert.deepEqual(conjugate(h,p0),p1);
  assert.deepEqual(conjugate(h,t0),t1);
  for(const fixed of [inverse(q),h,x,y]) assert.deepEqual(conjugate(h,fixed),fixed);
});
test('each deletion retains a conjugation action of cycle type 1+1+2+4',()=>{
  for(const [p,q,r] of fibers) {
    assert.deepEqual(orbitSizes(q,states),[1,1,1,2,4]);
    for(const omitted of [p,q,r]) {
      const generator=key(omitted)===key(r) ? r : q;
      assert.deepEqual(conjugate(generator,omitted),omitted);
      const remaining=states.filter(s=>key(s)!==key(omitted));
      assert.deepEqual(orbitSizes(generator,remaining),[1,1,2,4]);
    }
  }
});
