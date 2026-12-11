// External catalogue audit only. Never imported by a constructor.
// node audit_order15_embeddings.cjs r45_24.g6 '<15 adjacency masks in JSON>'
const fs=require('node:fs'),crypto=require('node:crypto');
const bytes=fs.readFileSync(process.argv[2]), base=JSON.parse(process.argv[3]);
const lines=bytes.toString('ascii').trimEnd().split(/\r?\n/);
const A=new Int32Array(24), map=new Int32Array(15), X=(1<<24)-1;
const bit=i=>1<<i, idx=b=>31-Math.clz32(b);
function count(b){let n=0;while(b){b&=b-1;n++;}return n;}
const beforePrimary=process.argv[4]==='--before-primary';
const order=beforePrimary?[13,2,0,1,3,6,4,10,5,7,8,9,11,12]:[13,14,2,0,1,3,6,4,10,5,7,8,9,11,12];
const prefixMask=(1<<order.length)-1;
const hist={}, witnesses={},counts={graphs:0,embeddings:0}, hits=[], copyCounts={};
function visit(i,used,line){
 if(i===order.length){
   let key;
   if(beforePrimary){
      let want=0;for(const v of order)if(base[14]&bit(v))want|=bit(map[v]);
      key='primary absent';
      for(let t=X^used;t;t&=t-1)if((A[idx(t&-t)]&used)===want){key='primary present';break;}
   }else{
      key=[0,1,3,4,6,10].map(v=>count(A[map[13]]&A[map[v]])).join(',');
      // Independently measure the copy condition on the original seven
      // entry contacts. Do not require either trace during matching.
      let N=0;for(let j=0;j<13;j++)if(base[13]&bit(j))N|=bit(map[j]);
      const traces=[0,0];for(let t=(X^used)&A[map[13]];t;t&=t-1){
         const r=A[idx(t&-t)]&N;
         for(const v of [0,1])if(r===(A[map[v]]&N))traces[v]++;
      }
      const k=traces.join(',');copyCounts[k]=(copyCounts[k]||0)+1;
   }
   hist[key]=(hist[key]||0)+1;
   if(!witnesses[key]) witnesses[key]={line,map:[...map.slice(0,i)]};
   counts.embeddings++;return;
 }
 const v=order[i];let cand=X^used;
 for(let j=0;j<i && cand;j++){
   const u=order[j];cand&=base[v]&bit(u)?A[map[u]]:~A[map[u]];
 }
 for(let t=cand;t;t&=t-1){const b=t&-t,k=idx(b);
   if(i<2 && count(A[k])<count(base[v]&prefixMask))continue;
   // The source fixes four common neighbors of its first edge (13,14).
   // A fifth is impossible in a legal host. Source vertex 2 meets all four.
   if(i===1 && count(A[k]&A[map[13]])!==4)continue;
   if(i===2 && !beforePrimary && (A[map[13]]&A[map[14]]&~A[k]))continue;
   map[v]=k;visit(i+1,used|b,line);
 }
}
for(let i=0;i<lines.length;i++){
 const s=lines[i];if(s.length!==47||s.charCodeAt(0)!==87)throw Error('expected graph6 at order 24');
 let off=0;A.fill(0);
 for(let b=1;b<24;b++)for(let a=0;a<b;a++,off++)if((s.charCodeAt(1+Math.floor(off/6))-63)&(1<<(5-off%6))){A[a]|=bit(b);A[b]|=bit(a);}
 const before=counts.embeddings;visit(0,0,i+1);
 if(counts.embeddings>before){counts.graphs++;hits.push([i+1,counts.embeddings-before]);}
}
console.log(JSON.stringify({sha256:crypto.createHash('sha256').update(bytes).digest('hex'),lines:lines.length,counts,hist,witnesses,hits,copyCounts}));
