// Read graph6 (one representative per line) on stdin and sum n!/|Aut|.
// Equitable partition by neighbor counts; then enumerate only maps in a cell,
// checking adjacency against every earlier mapped vertex. u128 for totals.
use std::io::{self,BufRead};
fn aut(g:&[u32])->u64 {
 let n=g.len();let full=(1u32<<n)-1;let mut cls=vec![full];let mut h=Vec::new();let mut bucket=[0u32;32];let mut id=0;
 while id<cls.len(){let split=cls[id];id+=1;
  for j in 0..cls.len(){let c=cls[j];if c.count_ones()<2{continue}let mut m=c;let mut mask=0u32;
   while m!=0{let i=m.trailing_zeros() as usize;m&=m-1;let k=(g[i]&split).count_ones() as usize;bucket[k]|=1<<i;mask|=1<<k;}
   let mut s=mask;while s!=0{let k=s.trailing_zeros() as usize;s&=s-1;let z=bucket[k];bucket[k]=0;if s==0{cls[j]=z;}else{h.push(z);}}
  }cls.append(&mut h);
 }
 let mut vs=Vec::new();let mut groups=vec![0;n];cls.sort_unstable_by_key(|c|c.count_ones());for &c in &cls{let mut m=c;while m!=0{let i=m.trailing_zeros() as usize;m&=m-1;vs.push(i);groups[i]=c;}}
 fn rec(g:&[u32],vs:&[usize],grp:&[u32],k:usize,free:u32,p:&mut [usize])->u64{if k==vs.len(){return 1}let i=vs[k];let mut opt=grp[i]&free;
 for &j in &vs[..k]{if g[i]&(1<<j)!=0{opt&=g[p[j]]}else{opt&=!g[p[j]]}if opt==0{return 0}}
 let mut z=0;while opt!=0{let b=opt&opt.wrapping_neg();opt^=b;p[i]=b.trailing_zeros() as usize;z+=rec(g,vs,grp,k+1,free^b,p)}z}
 rec(g,&vs,&groups,0,full,&mut vec![0;n])
}
fn main(){let mut input=io::stdin().lock();let mut row=Vec::new();let mut count=0;let mut sum=0u128;let mut n=0;loop{row.clear();if input.read_until(b'\n',&mut row).unwrap()==0{break}n=(row[0]-63) as usize;let mut g=vec![0;n];let mut b=0;for j in 0..n{for i in 0..j{if (row[1+b/6]-63)&(32>>(b%6))!=0{g[i]|=1<<j;g[j]|=1<<i}b+=1;}}let a=aut(&g) as u128;let f=(1..=n as u128).product::<u128>();assert_eq!(f%a,0);sum+=f/a;count+=1;}println!("n={n} shapes={count} labeled={sum}");}
