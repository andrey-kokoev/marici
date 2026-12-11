// Print all row masks on the marked base in any catalogue embedding.
// stdin: route-A adjacency masks; argv[1]: catalogue graph6 file.
use std::{fs,env,io::{self,Read}};
const ALL:u64=(1<<42)-1;
fn visit(k:usize,d:[u64;14],used:u64,map:&mut[usize;14],r:&[u64],g:&[u64;42],seen:&mut[bool],n:&mut u64){
 if k==14{*n+=1;let mut free=ALL^used;while free!=0{let v=free.trailing_zeros() as usize;free&=free-1;let mask=map.iter().enumerate().fold(0,|s,(j,&u)|s|(((g[v]>>u)&1) as usize)<<j);seen[mask]=true}return}
 let mut a=d[k];while a!=0{let v=a.trailing_zeros() as usize;a&=a-1;map[k]=v;let bit=1<<v;let mut h=d;let mut ok=true;for j in k+1..14{h[j]&=if r[k]>>j&1!=0{g[v]}else{ALL^(g[v]|bit)};if h[j]==0{ok=false;break}}if ok{visit(k+1,h,used|bit,map,r,g,seen,n)}}}
fn main(){let mut s=String::new();io::stdin().read_to_string(&mut s).unwrap();let r:Vec<u64>=s.split_whitespace().map(|v|v.parse().unwrap()).collect();let mut seen=vec![false;1<<14];let mut n=0;let mut hosts=0;for l in fs::read_to_string(env::args().nth(1).unwrap()).unwrap().lines(){let b=l.as_bytes();assert_eq!(b[0],105);let mut g=[0;42];let mut p=0;for j in 1..42{for i in 0..j{if (b[1+p/6]-63)>>(5-p%6)&1!=0{g[i]|=1<<j;g[j]|=1<<i}p+=1}}for _ in 0..2{visit(0,[ALL;14],0,&mut[0;14],&r,&g,&mut seen,&mut n);for i in 0..42{g[i]^=ALL^(1<<i)}hosts+=1}}eprintln!("{hosts} hosts, {n} embeddings");for (i,&ok) in seen.iter().enumerate(){if ok{println!("{i}")}}}
