// stdin: 24 route row masks. Require 0..7, and maximize preserved labels.
// Keep all ties. Upper bound counts optional roles with nonempty domains.
use std::{env,fs,io::{self,Read},collections::{BTreeMap,BTreeSet}};
const ALL:u64=(1<<42)-1;
struct Search{r:[u64;24],g:[u64;42],best:u32,h:usize,win:BTreeMap<u32,BTreeSet<usize>>,witness:Vec<(usize,usize)>}
impl Search{fn visit(&mut self,k:usize,d:&[u64;24],mask:u32,mp:&mut[usize;24]){
 if k>=8{let ub=mask.count_ones()+d[k..].iter().filter(|&&v|v!=0).count() as u32;if ub<self.best{return}}
 if k==24{let n=mask.count_ones();if n>self.best{self.best=n;self.win.clear();self.witness.clear()}if self.witness.is_empty(){self.witness=(0..24).filter(|&j|mask>>j&1!=0).map(|j|(j,mp[j])).collect();eprintln!("order {} host {} witness {:?}",n,self.h,self.witness)}self.win.entry(mask).or_default().insert(self.h);return}
 let mut a=d[k];while a!=0{let v=a.trailing_zeros()as usize;a&=a-1;mp[k]=v;let mut h=*d;let mut ok=true;for j in k+1..24{h[j]&=if self.r[k]>>j&1!=0{self.g[v]}else{ALL^(self.g[v]|1<<v)};if j<8 && h[j]==0{ok=false;break}}if ok{self.visit(k+1,&h,mask|(1<<k),mp)}}if k>=8{self.visit(k+1,d,mask,mp)}
}}
fn main(){let mut text=String::new();io::stdin().read_to_string(&mut text).unwrap();let r:Vec<u64>=text.split_whitespace().map(|s|s.parse().unwrap()).collect();let mut s=Search{r:[0;24],g:[0;42],best:16,h:0,win:BTreeMap::new(),witness:vec![]};s.r.copy_from_slice(&r);for line in fs::read_to_string(env::args().nth(1).unwrap()).unwrap().lines(){let b=line.as_bytes();assert_eq!(b[0],105);s.g=[0;42];let mut p=0;for j in 1..42{for i in 0..j{if (b[1+p/6]-63)>>(5-p%6)&1!=0{s.g[i]|=1<<j;s.g[j]|=1<<i}p+=1}}for _ in 0..2{s.visit(0,&[ALL;24],0,&mut[0;24]);s.h+=1;for i in 0..42{s.g[i]^=ALL^(1<<i)}}}println!("hosts {} maximum {} subsets {}",s.h,s.best,s.win.len());for(mask,hosts)in s.win{println!("{} {}",mask,hosts.len())}}
