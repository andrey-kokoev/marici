// Selector only. Bit u of a u32 represents a port subset u.
fn main(){let mut rng=173u64;let mut next=||{rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;rng as usize};
 let mut cap=[0u32;512];for x in 1..512{cap[x]=if x&1==1{1+cap[x>>2]}else{cap[x>>1]};}
 let pool:Vec<usize>=(1usize..512).filter(|x| x&(x<<1)==0 && (2..=4).contains(&x.count_ones())).collect();let mut sub=[0u32;32];for u in 0..32{for m in 0..32{if u&m==u{sub[u]|=1u32<<m}}}
 let es:Vec<usize>=(0..5).flat_map(|i|(i+1..5).map(move |j|1<<i|1<<j)).collect();let single:u32=(0..5).map(|i|1u32<<(1<<i)).sum();let double:u32=es.iter().map(|e|1u32<<e).sum();
 for iter in 0..2000000{let rows:[usize;5]=std::array::from_fn(|_|pool[next()%pool.len()]);if rows.iter().all(|x|x.count_ones()==3){continue}let mut free=[511usize;32];let mut danger=0u32;
 for u in 1usize..32{let i=u.trailing_zeros() as usize;free[u]=free[u&(u-1)]&!rows[i];if cap[free[u]]+u.count_ones()>=7{danger|=1<<u}}
 let opts:Vec<usize>=(0..10).filter(|&i|{let e=es[i];let a=e.trailing_zeros() as usize;let b=(e&(e-1)).trailing_zeros() as usize;rows[a]&rows[b]==0 && danger&!sub[e]!=0}).collect();let mut reps=[vec![],vec![]];for &i in &opts{for &j in &opts{if j>i && danger&!(sub[es[i]]|sub[es[j]])==0{reps[(es[i]&es[j]==0) as usize].push((i,j))}}}if reps.iter().any(Vec::is_empty){continue}
 let mut og=[0u32;8];let mut ng=[0u32;8];let mut clean=[u32::MAX;8];for z in 0..8{let cut=(2<<z)-1;let flank=3<<z;for i in 0..5{if rows[i]&flank!=0{clean[z]&=!sub[1<<i]}}for u in 0usize..32{let f=free[u];let k=u.count_ones();if cap[f&cut]+cap[f&!cut]+k>=7{og[z]|=1<<u}let f=f&!flank;if cap[f&cut]+cap[f&!cut]+k>=6{ng[z]|=1<<u}}}
 let eval=|r:(usize,usize)|{let live=!(sub[es[r.0]]|sub[es[r.1]]);let mut p=[0u32;8];for z in 0..8{if og[z]&live!=0{continue}p[z]=clean[z]&live;let mut d=ng[z]&live;while d!=0{let u=d.trailing_zeros() as usize;d&=d-1; // erase marks disjoint from u
 let mut m=31^u;loop{p[z]&=!(1<<m);if m==0{break}m=(m-1)&(31^u);}}}p};let tot=|a:[u32;8]|a.iter().map(|v|(v&single).count_ones()).sum::<u32>();
 for &r in &reps[0]{let a=eval(r);let s=tot(a);if s==0{continue}for &t in &reps[1]{if r.0!=t.0 && r.0!=t.1 && r.1!=t.0 && r.1!=t.1{continue}let b=eval(t);if tot(b)!=s{continue}for z in 0..8{let diff=(a[z]^b[z])&double;if diff!=0{println!("draw {} rows {:?} repair codes {} {} singles {} gap {} markmask {}",iter+1,rows,(1<<r.0)|(1<<r.1),(1<<t.0)|(1<<t.1),s,z+1,diff.trailing_zeros());return}}}}
 }println!("no separator in budget");}
