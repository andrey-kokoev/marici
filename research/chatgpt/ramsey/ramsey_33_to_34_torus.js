// The matrix sites tile S¹ × S¹. Columns go around the main ring;
// rows go around its tube. No display-side simulation or timer.
window.makeRamseyTorus = function (host, inspect) {
  let renderer;
  try { renderer = new THREE.WebGLRenderer({antialias:true}); }
  catch (_) { host.style.height='auto'; host.textContent='WebGL unavailable. Use the live flat grid below.'; inspect.hidden=true; return ()=>{}; }
  const scene=new THREE.Scene(), camera=new THREE.PerspectiveCamera(38,1,.1,80);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,2)); renderer.setClearColor(0x111e30);
  const canvas=renderer.domElement; host.appendChild(canvas);canvas.style.display='block';canvas.setAttribute('aria-label','Interactive torus with cellular automaton tiles');
  const ring=3,tube=1.15,tiles=[];
  function build(size){for(const tile of tiles){scene.remove(tile);tile.geometry.dispose();tile.material.dispose()}tiles.length=0;const turn=2*Math.PI/size;
  for(let i=0;i<size;i++)for(let j=0;j<size;j++){
    const vertices=[],indices=[],n=6;
    for(let a=0;a<=n;a++)for(let b=0;b<=n;b++){
      const u=(j-5+(a/n-.5)*.97)*turn, v=(i+(b/n-.5)*.95)*turn;
      const r=ring+tube*Math.cos(v); vertices.push(r*Math.sin(u),tube*Math.sin(v),r*Math.cos(u));
      if(a<n&&b<n){const k=a*(n+1)+b;indices.push(k,k+n+1,k+1,k+1,k+n+1,k+n+2);}
    }
    const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.Float32BufferAttribute(vertices,3));geo.setIndex(indices);geo.computeVertexNormals();
    const mesh=new THREE.Mesh(geo,new THREE.MeshPhongMaterial({color:0x334455,shininess:20}));mesh.userData={i,j};tiles.push(mesh);scene.add(mesh);
  }
  }
  scene.add(new THREE.AmbientLight(0xffffff,.82));const sun=new THREE.DirectionalLight(0xffffff,.7);sun.position.set(2,7,6);scene.add(sun);
  camera.position.set(0,7,10);const controls=new THREE.OrbitControls(camera,canvas);controls.enablePan=false;controls.minDistance=6;controls.maxDistance=22;
  const paint=()=>renderer.render(scene,camera);controls.addEventListener('change',paint);
  function resize(){const w=host.clientWidth,h=host.clientHeight;if(!w||!h)return;renderer.setSize(w,h);camera.aspect=w/h;camera.fov=2*Math.atan(Math.tan(19*Math.PI/180)/Math.min(1,w/h))*180/Math.PI;camera.updateProjectionMatrix();paint()}
  new ResizeObserver(resize).observe(host);controls.update();resize();
  const ray=new THREE.Raycaster(), pointer=new THREE.Vector2(),help=inspect.textContent;let last=null,labels=[],hover=null;
  function describe(){if(!hover||!last){inspect.textContent=help;return}const {i,j}=hover.userData,s=last[i][j];inspect.textContent=`Cell (${labels[i]}, ${labels[j]}) · ${s.flash&&s.h>=0?'wake + pulse '+s.h:s.h>=0?'pulse '+s.h:s.flash?'wake pulse':s.seen?'visited':'sleeping'} · stored mark ${s.v||'pending'}`}
  canvas.addEventListener('pointermove',e=>{const rect=canvas.getBoundingClientRect();pointer.set(2*(e.clientX-rect.left)/rect.width-1,1-2*(e.clientY-rect.top)/rect.height);ray.setFromCamera(pointer,camera);hover=ray.intersectObjects(tiles)[0]?.object;describe()});canvas.addEventListener('pointerleave',()=>{hover=null;describe()});
  return function update(grid,label,tick){last=grid;if(grid.length**2!==tiles.length){hover=null;build(grid.length)}labels=Array.from({length:grid.length},(_,i)=>label(i));for(const tile of tiles){const {i,j}=tile.userData,s=grid[i][j];tile.material.color.setHex(s.h>=0?0x19d8c5:s.flash?(tick===0?0x71bbff:0xffcb44):s.v==='R'?0xc65360:s.v==='B'?0x3e86cd:s.diag?0x929eb3:s.seen?0x505d70:0x28374e)}describe();paint()};
};
