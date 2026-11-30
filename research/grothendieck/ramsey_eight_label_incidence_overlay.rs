// rustc -O; counts fixed-label triangle-free graphs at n=8 and alpha=4.
fn grow(n:usize, adj:&mut [u8;8], ind:&[u8], square:bool, h:&mut [[u64;2];9]) {
 if n==8 {
  if ind.iter().any(|s|s.count_ones()==4) {h[adj.iter().filter(|&&x|x==0).count()][square as usize]+=1;}
  return
 }
 for &s in ind { // independent positive partners, hence no positive triangle
  if ind.iter().any(|&u|u&s==0 && u.count_ones()==4){continue}
  let sq=square || adj[..n].iter().any(|&nb|(nb&s).count_ones()>=2);
  let mut next=ind.to_vec();next.extend(ind.iter().filter(|&&u|u&s==0).map(|&u|u|(1<<n)));
  for i in 0..n{if s>>i&1!=0{adj[i]|=1<<n}}adj[n]=s;
  grow(n+1,adj,&next,sq,h);
  adj[n]=0;for i in 0..n{adj[i]&=!(1<<n)}
 }
}
fn main(){let mut h=[[0;2];9];grow(0,&mut [0;8],&[0],false,&mut h);println!("{h:?}");assert_eq!(h.iter().flatten().sum::<u64>(),2710977)}
