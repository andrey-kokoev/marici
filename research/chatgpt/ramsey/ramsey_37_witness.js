// A 22-vertex witness on two rings of 11. Only links to vertex 23 can change.
(()=>{
  const table=document.getElementById('witness'), note=document.getElementById('conflict');
  const proposed=Array(22).fill(false), vertices=proposed.map((_,i)=>i);
  function red(i,j){
    if(i>j)return red(j,i);
    if(j===22)return proposed[i];
    const d=(j-i)%11;
    if(i<11&&j>=11)return d===0||d===4;
    return (i<11?[1,3,8,10]:[2,3,8,9]).includes(d);
  }
  function blueGroup(options,size){
    if(!size)return [];
    for(let i=0;i<=options.length-size;i++){
      const v=options[i],rest=blueGroup(options.slice(i+1).filter(w=>!red(v,w)),size-1);
      if(rest)return [v,...rest];
    }
    return null;
  }
  function conflict(){
    const r=vertices.filter(i=>proposed[i]);
    for(const i of r)for(const j of r)if(i<j&&red(i,j))return [i,j,22];
    return [...blueGroup(vertices.filter(i=>!proposed[i]),6),22];
  }
  function draw(){
    const group=conflict();note.textContent='Cannot admit record 23. '+(group.length===3?'Red triangle':'Blue clique of seven')+': '+group.map(v=>v+1).join(', ')+'.';
    const active=table.contains(document.activeElement)?document.activeElement.id:null;
    let html='<tr><th></th>';
    for(let i=0;i<23;i++)html+=`<th scope="col">${i+1}</th>`;
    html+='</tr>';
    for(let i=0;i<23;i++){
      html+=`<tr><th scope="row">${i+1}</th>`;
      for(let j=0;j<23;j++){
        if(i===j){html+='<td>—</td>';continue}
        const mark=red(i,j)?'R':'B',editable=i===22||j===22;
        html+=`<td class="${mark} ${group.includes(i)&&group.includes(j)?'conflictEdge':''} ${editable?'proposal':''}">`+(editable?`<button id="link-${i}-${j}" data-link="${Math.min(i,j)}" aria-label="Change link ${i+1}, ${j+1}: ${mark}">${mark}</button>`:mark)+'</td>';
      }
      html+='</tr>';
    }
    table.innerHTML=html;if(active)document.getElementById(active)?.focus({preventScroll:true});
  }
  table.onclick=e=>{const b=e.target.closest('button');if(b){const i=Number(b.dataset.link);proposed[i]=!proposed[i];draw()}};
  document.getElementById('clearLinks').onclick=()=>{proposed.fill(false);draw()};draw();
})();
