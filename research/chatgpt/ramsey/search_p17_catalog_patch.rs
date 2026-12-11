// Search labeled placements of P17 inside known order-42 controls. Score by
// changed seed pairs. Keep a 41-vertex patch with the fewest bad five-sets.
use std::{fs,env};
struct R(u64);impl R{fn next(&mut self)->u64{let mut x=self.0;x^=x<<13;x^=x>>7;x^=x<<17;self.0=x;x}fn idx(&mut self,n:usize)->usize{(self.next()%n as u64) as usize}}
fn pop(s:&mut u64)->usize{let x=s.trailing_zeros()as usize;*s&=*s-1;x}
fn visit(g:&[u64],mut s:u64,pre:u64,k:usize,ct:&mut usize,deg:&mut [usize;42]){if k==0{*ct+=1;let mut p=pre;while p!=0{deg[pop(&mut p)]+=1}return}while s.count_ones()as usize>=k{let i=pop(&mut s);visit(g,s&g[i],pre|1<<i,k-1,ct,deg)}}
fn main(){let args:Vec<_>=env::args().collect();let data=fs::read_to_string(&args[1]).unwrap();let mut r=R(55711);let mut best=usize::MAX;let mut nbest=usize::MAX;let steps:usize=args[3].parse().unwrap();let mut pg=[[0i32;17];17];for x in 0..17{for t in 1..17{pg[x][(x+t*t)%17]=1;}}
for (idx,line) in data.lines().enumerate(){let bits=line.as_bytes();let mut b=0;let mut mat=[[0i32;42];42];for j in 1..42{for i in 0..j{let z=(((bits[b/6+1]-63)>>(5-b%6))&1)as i32;mat[i][j]=z;mat[j][i]=z;b+=1;}}
let mut m:Vec<_>=(0..42).collect();let mut cost:i32=(0..17).map(|j|(0..j).map(|i|mat[m[i]][m[j]]^pg[i][j]).sum::<i32>()).sum();let mut local=100;
for it in 0..steps {let i=r.idx(17);let mut j=r.idx(41);if j>=i{j+=1};let mut d=0;for k in 0..17{if k!=i&&k!=j{let x=mat[m[i]][m[k]];let y=mat[m[j]][m[k]];d+=(y^pg[i][k])-(x^pg[i][k]);if j<17{d+=(x^pg[j][k])-(y^pg[j][k]);}}}
if d<=0||r.idx(100000)<(if it%5000<1000{[100000,43000,18000,8000,3400,1450,620,270,115,50]}else{[100000,18000,3200,580,100,18,3,1,0,0]})[usize::min(d as usize,9)]{m.swap(i,j);cost+=d}
if cost<local {local=cost;if (cost as usize)<nbest{nbest=cost as usize;}if cost<=14{let mut g=vec![0u64;42];for i in 0..42{for j in 0..i{let red=if i<17{pg[i][j]}else{mat[m[i]][m[j]]};if red==1{g[i]|=1<<j;g[j]|=1<<i}}}let mut deg=[0;42];let mut ct=0;let full=(1<<42)-1;visit(&g,full,0,5,&mut ct,&mut deg);let blue:Vec<_>=g.iter().enumerate().map(|(i,&a)|full^a^(1<<i)).collect();visit(&blue,full,0,5,&mut ct,&mut deg);let del=(17..42).max_by_key(|&x|deg[x]).unwrap();if ct-deg[del]<best{best=ct-deg[del];let mut rows=vec![];for i in 0..42{if i!=del{rows.push((g[i]&((1<<del)-1))|((g[i]>>(del+1))<<del));}}fs::write(&args[2],rows.iter().map(|x|format!("{}\n",x)).collect::<String>()).unwrap();println!("line {idx} core edits {cost} remaining 41-clashes {best}");}}}
if it%5000==4999{local=100;}}
}println!("min sampled seed edits {nbest}, min clashes {best}");}
