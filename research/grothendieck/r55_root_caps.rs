// Exhaust the labelled cyclic distance assignments on Z/45 up to label exchange.
const N:usize=45;
const ALL:u64=(1<<N)-1;
fn shift(x:u64,i:usize)->u64 {((x<<i)&ALL)|(x>>(N-i))}
fn passes(s:u64,cap:u32)->(bool,bool){
 let mut pair=true; let mut triple=true;
 for t in [s,ALL^1^s] {
  let mut a=t;
  while a!=0 {let i=a.trailing_zeros() as usize;a&=a-1;let c=t&shift(t,i);
   if c.count_ones()>13 {pair=false;}
   if triple {let mut b=c;while b!=0 {let j=b.trailing_zeros() as usize;b&=b-1;if (c&shift(t,j)).count_ones()>cap {triple=false;break}}}
   if !pair && !triple{return (false,false)}
  }
 }
 (pair,triple)
}
fn main(){let mut cnt=[0u32;4];let mut ex=None;
 for m in 0u32..1<<21 {let h=(m<<1)|1;let mut s=0u64;for i in 1..=22{if (h>>(i-1))&1!=0{s|=(1<<i)|(1<<(N-i))}}
 let (p,t)=passes(s,4);cnt[(p as usize)*2+t as usize]+=1;if ex.is_none()&&passes(s,5).1{ex=Some(h)}}
 println!("[neither,triple only,pair only,both]={:?}; first cap-5 pass {:?}",cnt,ex);
}
