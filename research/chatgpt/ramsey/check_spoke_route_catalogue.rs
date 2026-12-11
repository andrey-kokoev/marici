// Feed the 24 adjacency masks from check_square_source_growth.run on stdin.
// Enumerate every labeled realization of vertices 0..12, extending each in
// route order. Updating a domain enforces both colors and distinctness.
use std::{env,fs,io::{self,Read}};
const ALL:u64=(1<<42)-1;
fn visit(k:usize,d:[u64;24],r:&[u64],g:&[u64;42],map:&mut[usize;24],count:&mut[u64;25],wit:&mut[Vec<usize>;25]){
 let mut a=d[k];while a!=0 {let v=a.trailing_zeros() as usize;a&=a-1;map[k]=v;
 if k>=12 {count[k+1]+=1;if wit[k+1].is_empty(){wit[k+1]=map[..=k].to_vec()}}
 if k==23{continue}let mut h=d;let neg=ALL^((1<<v)|g[v]);let mut ok=true;
 for j in k+1..24 {h[j]&=if r[k]>>j&1!=0 {g[v]}else{neg};if h[j]==0 && j<13 {ok=false;break}}
 if ok {visit(k+1,h,r,g,map,count,wit)}
 }}
fn main(){let mut text=String::new();io::stdin().read_to_string(&mut text).unwrap();let r:Vec<u64>=text.split_whitespace().map(|s|s.parse().unwrap()).collect();assert_eq!(r.len(),24);
 let data=fs::read_to_string(env::args().nth(1).unwrap()).unwrap();let mut hosts=[0;25];let mut total=[0u64;25];let mut best=0;let mut n=0;
 for (ix,line) in data.lines().enumerate(){let bytes=line.as_bytes();assert_eq!(bytes[0]-63,42);let mut g=[0u64;42];let mut b=0;for j in 1..42{for i in 0..j{if (bytes[1+b/6]-63)>>(5-b%6)&1!=0 {g[i]|=1<<j;g[j]|=1<<i}b+=1}}
 for c in 0..2{if c==1{for i in 0..42{g[i]^=ALL^(1<<i)}}let mut count=[0;25];let mut wit=std::array::from_fn(|_|Vec::new());visit(0,[ALL;24],&r,&g,&mut[0;24],&mut count,&mut wit);for k in 13..25{if count[k]>0 {hosts[k]+=1;total[k]+=count[k];if k>best {best=k;println!("order {} index {} complement {} witness {:?}",k,ix,c,wit[k])}}}n+=1;}}
 println!("{} hosts; order / surviving hosts / labeled maps",n);for k in 13..25{println!("{} {} {}",k,hosts[k],total[k])}}
