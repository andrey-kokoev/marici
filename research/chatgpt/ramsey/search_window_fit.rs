// Place a labeled endpoint on the 43-ring. Chords of doubled length <=w
// may be repaired in either direction. Longer chords must match Exoo's mask.
// Work modulo translation first; move the hole to an unused position afterward.
use std::{env,fs};
fn dfs(vs:u32,d:[u64;24],m:&mut [usize;24],g:&[u32],e:&[[u64;43];2],n:&mut usize,lim:usize)->bool{
 if vs==0{return true} *n+=1;if *n>lim{return false}
 let mut v=vs;let mut i=0;let mut k=64;while v!=0{let j=v.trailing_zeros()as usize;v&=v-1;let z=d[j].count_ones();if z<k{i=j;k=z}}let next=vs&!(1<<i);let mut a=d[i];while a!=0{let x=a.trailing_zeros()as usize;a&=a-1;let mut h=d;let mut v=next;let mut good=true;while v!=0{let j=v.trailing_zeros()as usize;v&=v-1;h[j]&=e[((g[i]>>j)&1)as usize][x];if h[j]==0{good=false;break}}if good{m[i]=x;if dfs(next,h,m,g,e,n,lim){return true}if *n>lim{return false}}}false
}
fn main(){let args:Vec<_>=env::args().collect();let g:Vec<u32>=fs::read_to_string(&args[1]).unwrap().split_whitespace().map(|x|x.parse().unwrap()).collect();let lim=args[2].parse().unwrap();let red=[1,2,7,10,12,13,14,16,18,20,21];for w in args[3..].iter().map(|s|s.parse::<usize>().unwrap()){let mut e=[[0u64;43];2];for i in 0..43usize{for j in 0..43usize{if i!=j{let a=i.abs_diff(j);let b=2*a%43;for c in 0..2{if b.min(43-b)<=w||red.contains(&a.min(43-a))==(c==1){e[c][i]|=1<<j}}}}}let mut d=[(1u64<<43)-1;24];d[0]=1;d[1]=(1<<22)-2;let mut m=[0;24];let mut n=0;let z=dfs((1<<24)-1,d,&mut m,&g,&e,&mut n,lim);println!("w={w} {z} nodes={n} coords={:?}",if z{&m[..]}else{&m[..0]});if z{break}}}
