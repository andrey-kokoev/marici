// A branch holds an admitted matrix and a prefix of the next column. A probe
// checks one possible forbidden clique, moving one lattice edge per tick.
function forwardEngine(l,k){
 const root={g:[['—']],p:[]},stack=[root];let branch=root,probes=[],hits={},phase='select',max=1,count=0,closed=0,best=root.g;
 function* subsets(a,size,start=0,pick=[]){if(!size){yield pick.slice();return}for(let i=start;i<=a.length-size;i++){pick.push(a[i]);yield* subsets(a,size-1,i+1,pick);pick.pop()}}
 function start(){probes=[];hits={};const {g,p}=branch,n=g.length,v=p.length;
 for(const [color,size] of [['R',l],['B',k]]){
 // Enumerate possible witnesses without inspecting any marks. Each probe reads
 // its required links only when it reaches their signal-board coordinates.
 for(const sub of subsets(Array.from({length:v},(_,i)=>i),size-2)){
 const group=[...sub,v,n],cells=[];for(const u of sub){cells.push([u,n],[u,v])}for(let j=0;j<sub.length;j++)for(let i=0;i<j;i++)cells.push([sub[i],sub[j]]);
 probes.push({i:v,j:n,color,group,cells,at:0,returning:!cells.length})}}
 phase='probe';return `Test both colors for link ${v}–${n}.`}
 function move(q,i,j){if(q.i!==i)q.i+=Math.sign(i-q.i);else if(q.j!==j)q.j+=Math.sign(j-q.j)}
 function tick(){if(phase==='done')return 'Search complete.';if(phase==='select'){if(!stack.length){phase='done';return `All branches checked. Largest matrix: ${max} records.`}branch=stack.pop();const {g,p}=branch;if(p.length===g.length){const next=g.map((r,i)=>[...r,p[i]]);next.push([...p,'—']);branch={g:next,p:[]};stack.push(branch);count++;if(next.length>max){max=next.length;best=next}hits={};probes=[];return `Admit record ${g.length}. Matrix is symmetric.`}return start()}
 const {g,p}=branch,n=g.length,v=p.length;
 if(phase==='probe'){probes=probes.filter(q=>{if(hits[q.color])return false;if(q.returning){move(q,v,n);if(q.i===v&&q.j===n){hits[q.color]=q.group;return false}return true}const [i,j]=q.cells[q.at];move(q,i,j);if(q.i===i&&q.j===j){if((j===n?p[i]:g[i][j])!==q.color)return false;if(++q.at===q.cells.length)q.returning=true}return true});if(!probes.length)phase='resolve';return probes.length?`${probes.length} probes in transit.`:'All probe checks finished.'}
 for(const c of ['B','R'])if(!hits[c])stack.push({g,p:[...p,c]});if(hits.R&&hits.B)closed++;phase='select';return hits.R&&hits.B?'Neither color is legal. Close this branch.':hits.R||hits.B?'One legal color. Extend this branch.':'Both colors are legal. Keep both branches.'}
 return {tick,get state(){return {branch,probes,hits,max,count,closed,best,done:phase==='done',pending:stack.length}}}
}
if(typeof document!=='undefined')(()=>{
 const $=id=>document.getElementById(id);let engine,ticks,job,msg,runLimit;
 function draw(){const s=engine.state,{g,p}=s.branch,n=g.length,loc=new Map();for(const q of s.probes){const key=q.i+','+q.j;loc.set(key,(loc.get(key)||0)+1)}let h='<tr><th></th>';for(let j=0;j<=n;j++)h+=`<th>${j}</th>`;h+='</tr>';for(let i=0;i<n;i++){h+=`<tr><th>${i}</th>`;for(let j=0;j<=n;j++){let c=j===n?p[i]||'?':g[i][j],a=loc.get(i+','+j);h+=`<td class="${c} ${a?'changed':''}">${c}${a?`<sup>${a}</sup>`:''}</td>`}h+='</tr>'}$('fgrid').innerHTML=h;$('fmsg').textContent=`Tick ${ticks}. ${msg} Largest admitted: ${s.max}. Closed branches: ${s.closed}.`; $('fhits').textContent=Object.entries(s.hits).map(([c,a])=>`${c} forbidden: ${a.join('–')}.`).join(' ');$('ftick').disabled=$('frun').disabled=s.done}
 function stop(){clearTimeout(job);job=null;$('fstop').disabled=true}function reset(){stop();engine=forwardEngine(+$('fl').value,+$('fk').value);ticks=0;msg='One record. No preset links.';draw()}function step(){msg=engine.tick();ticks++}function batch(){const end=performance.now()+18;while(!engine.state.done&&ticks<runLimit&&performance.now()<end)step();draw();if(engine.state.done||ticks>=runLimit){stop();if(!engine.state.done)$('fmsg').textContent+=' Paused after five million ticks. Select Run branches to continue.'}else job=setTimeout(batch,0)}
 $('fl').onchange=$('fk').onchange=$('freset').onclick=reset;$('ftick').onclick=()=>{stop();step();draw()};$('frun').onclick=()=>{stop();runLimit=ticks+5000000;$('fstop').disabled=false;batch()};$('fstop').onclick=stop;reset();})();
