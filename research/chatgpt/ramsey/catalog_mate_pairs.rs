// stdin: 15 adjacency masks then triples (mate A mask, mate B mask, mutual bit).
// Search both colors, with ordered mates, on every induced copy of the common base.
use std::{env,fs,io::{self,Read},collections::HashMap};
const ALL:u64=(1<<42)-1;
type Key=(u64,u64,u64);
struct Search<'a>{r:&'a[u64],g:&'a[u64;42],keys:&'a HashMap<Key,usize>,found:Vec<bool>,bases:u64}
impl Search<'_>{fn visit(&mut self,k:usize,d:[u64;15],used:u64,map:&mut[usize;15]){
 if k==15{self.bases+=1;let mut rows=Vec::new();let mut free=ALL^used;while free!=0{let v=free.trailing_zeros() as usize;free&=free-1;let mask=map.iter().enumerate().fold(0,|a,(j,&u)|a|((self.g[v]>>u&1)<<j));rows.push((v,mask))}for &(v,a) in &rows{for &(w,b) in &rows{if v!=w{if let Some(&i)=self.keys.get(&(a,b,self.g[v]>>w&1)){self.found[i]=true}}}}return}
 let mut a=d[k];while a!=0{let v=a.trailing_zeros() as usize;a&=a-1;map[k]=v;let bit=1<<v;let mut h=d;let mut ok=true;for j in k+1..15{h[j]&=if self.r[k]>>j&1!=0{self.g[v]}else{ALL^(self.g[v]|bit)};if h[j]==0{ok=false;break}}if ok{self.visit(k+1,h,used|bit,map)}}}}
fn main(){let mut s=String::new();io::stdin().read_to_string(&mut s).unwrap();let r:Vec<u64>=s.split_whitespace().map(|v|v.parse().unwrap()).collect();let keys:HashMap<Key,usize>=r[15..].chunks(3).enumerate().map(|(i,k)|((k[0],k[1],k[2]),i)).collect();let mut totals=vec![0;keys.len()];let mut bases=0;let mut hosts=0;
 for l in fs::read_to_string(env::args().nth(1).unwrap()).unwrap().lines(){let b=l.as_bytes();assert_eq!(b[0],105);let mut g=[0;42];let mut p=0;for j in 1..42{for i in 0..j{if (b[1+p/6]-63)>>(5-p%6)&1!=0{g[i]|=1<<j;g[j]|=1<<i}p+=1}}for _ in 0..2{let mut t=Search{r:&r,g:&g,keys:&keys,found:vec![false;keys.len()],bases:0};t.visit(0,[ALL;15],0,&mut[0;15]);bases+=t.bases;for(i,yes)in t.found.into_iter().enumerate(){if yes{totals[i]+=1}}hosts+=1;for i in 0..42{g[i]^=ALL^(1<<i)}}}assert_eq!((hosts,bases),(656,25096));for n in totals{println!("{n}")}}
