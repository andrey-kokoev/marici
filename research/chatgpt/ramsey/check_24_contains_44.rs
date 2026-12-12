// Read McKay's r45_24.g6 on stdin. Can deletion of seven sites hit all independent fours?
use std::io::{self,BufRead};
fn bit(x:u32)->u32{x & x.wrapping_neg()}
fn row(ns:&[u32;24], x:u32)->u32{ns[x.trailing_zeros() as usize]}
// Find a clique of size k in the nonedge graph, prioritizing undeletable vertices.
fn clique(ns:&[u32;24], mut s:u32, keep:u32,k:u32)->u32 {
 if k==1{return bit(s)}
 while s.count_ones()>=k {let t=s&keep;let v=bit(if t!=0{t}else{s});s^=v;
 let h=clique(ns,s&row(ns,v),keep,k-1);if h!=0{return h|v}}
 0
}
fn search(ns:&[u32;24],s:u32,mut keep:u32,left:u32)->bool {
 let h=clique(ns,s,keep,4);if h==0{println!("survivor mask {}",s);return true} if left==0{return false}
 let mut choices=h & !keep;while choices!=0{let v=bit(choices);choices^=v;
 if search(ns,s^v,keep,left-1){return true}keep|=v} false
}
fn main(){let mut total=0;for l in io::stdin().lock().lines(){let l=l.unwrap();let b=l.as_bytes();assert_eq!((b.len(),b[0]),(47,87));let mut ns=[0;24];let mut k=0;
 for j in 1..24 {for i in 0..j{if (b[1+k/6]-63)&(32>>(k%6))==0{ns[i]|=1<<j;ns[j]|=1<<i}k+=1}}
 total+=1;if search(&ns,(1<<24)-1,0,7){println!("candidate record {}: {}",total,l);return}}
 println!("exhausted {} records",total)}
