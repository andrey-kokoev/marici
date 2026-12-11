// stdin: adjacency masks, one per labeled base vertex. Print host index and map.
use std::{env,fs,io::{self,Read}};
const ALL:u64=(1<<42)-1;
fn visit(k:usize,r:&[u64],g:&[u64;42],d:&[u64;42],map:&mut Vec<usize>,host:usize){
 if k==r.len(){print!("{}",host);for v in map{print!(" {}",v)}println!();return}
 let mut a=d[k];while a!=0{let v=a.trailing_zeros() as usize;a&=a-1;let mut h=*d;let mut ok=true;for j in k+1..r.len(){h[j]&=if r[k]>>j&1!=0{g[v]}else{ALL^(g[v]|1<<v)};if h[j]==0{ok=false;break}}if ok{map.push(v);visit(k+1,r,g,&h,map,host);map.pop();}}}
fn main(){let mut s=String::new();io::stdin().read_to_string(&mut s).unwrap();let r:Vec<u64>=s.split_whitespace().map(|w|w.parse().unwrap()).collect();assert!(r.len()<=42);for(ix,l)in fs::read_to_string(env::args().nth(1).unwrap()).unwrap().lines().enumerate(){let b=l.as_bytes();assert_eq!(b[0],105);let mut g=[0;42];let mut p=0;for j in 1..42{for i in 0..j{if (b[1+p/6]-63)>>(5-p%6)&1!=0{g[i]|=1<<j;g[j]|=1<<i}p+=1}}for c in 0..2{visit(0,&r,&g,&[ALL;42],&mut vec![],2*ix+c);for i in 0..42{g[i]^=ALL^(1<<i)}}}}
