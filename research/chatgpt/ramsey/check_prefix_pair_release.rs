// Keep 0..7; skip two of 8..15 (three with rustc --cfg triple). Enumerate every induced subset of
// 16..23. Count HOSTS, not embeddings, per omission pair and retained mask.
use std::{env,fs,io::{self,Read}};
const ALL:u64=(1<<42)-1;
const RELEASE:u32=if cfg!(triple){3}else{2};
fn visit(k:usize,r:&[u64],g:&[u64;42],d:&[u64;24],omit:u8,tail:u8,seen:&mut[[bool;256]]){
 if k==24{seen[omit as usize][tail as usize]=true;return}
 if k>=8 && k<16 && omit.count_ones()<RELEASE {visit(k+1,r,g,d,omit|(1<<(k-8)),tail,seen)}
 if k<16 && omit.count_ones()+((15-k)as u32)<RELEASE{return}
 if k>=16{visit(k+1,r,g,d,omit,tail,seen)}
 let mut a=d[k];while a!=0{let v=a.trailing_zeros() as usize;a&=a-1;let mut h=*d;let mut ok=true;for j in k+1..24{h[j]&=if r[k]>>j&1!=0{g[v]}else{ALL^(g[v]|1<<v)};if h[j]==0 && (j<8 || (j<16 && omit.count_ones()==RELEASE)){ok=false;break}}if ok{visit(k+1,r,g,&h,omit,if k>=16{tail|(1<<(k-16))}else{tail},seen)}}}
fn main(){let mut s=String::new();io::stdin().read_to_string(&mut s).unwrap();let r:Vec<u64>=s.split_whitespace().map(|w|w.parse().unwrap()).collect();assert_eq!(r.len(),24);let mut counts=vec![[0u16;256];256];for l in fs::read_to_string(env::args().nth(1).unwrap()).unwrap().lines(){let b=l.as_bytes();assert_eq!(b[0],105);let mut g=[0;42];let mut p=0;for j in 1..42{for i in 0..j{if (b[1+p/6]-63)>>(5-p%6)&1!=0{g[i]|=1<<j;g[j]|=1<<i}p+=1}}for _ in 0..2{let mut seen=vec![[false;256];256];visit(0,&r,&g,&[ALL;24],0,0,&mut seen);for o in 0..256{if (o as u8).count_ones()==RELEASE{for t in 0..256{counts[o][t]+=seen[o][t] as u16}}}for i in 0..42{g[i]^=ALL^(1<<i)}}}for(o,row)in counts.iter().enumerate(){for(t,&n)in row.iter().enumerate(){if n>0{println!("{o} {t} {n}")}}}}
