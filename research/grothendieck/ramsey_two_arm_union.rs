// Predict fixed-degree-two Exactly 5 finishes from the graph on L-3 labels.
// rustc -O ramsey_two_arm_union.rs; pass m=L-3 and the complete r36_m graph6
// catalogue on stdin. For m=0 pass empty stdin. No child graph is generated.
// With --three, m=L-4. Emit three source counts, their sum, then the two
// corrections to the test which ignores the pair-union bit.
use std::io::{self, BufRead};
#[allow(dead_code)]
mod census {
    include!("ramsey_layer0_orbit_sum.rs");
    pub fn weight(g: &[u32]) -> u128 {
        let f=(1..=g.len() as u128).product::<u128>(); let s=aut(g) as u128;
        assert_eq!(f%s,0); f/s
    }
}
fn has_five(g:&[u32],mut s:u32,k:u32)->bool {
    if k==0 {return true}
    while s.count_ones()>=k {
        let i=s.trailing_zeros() as usize;s &= s-1;
        if has_five(g,s & !g[i],k-1){return true}
    } false
}
// Each vertex of the union belongs to arm A, B, or both. An edge forces
// its endpoints to opposite singleton arms. Count assignments by component.
fn assignments(g:&[u32], mut remaining:u32)->u64 {
    let mut ways=1;
    while remaining!=0 {
        let seed=1u32<<remaining.trailing_zeros(); let v=seed.trailing_zeros() as usize;
        if g[v]&remaining==0 {ways*=3; remaining ^= seed; continue}
        let mut colors=[seed,0];let mut frontier=seed;let mut side=0;
        while frontier!=0 {
            let mut next=0;while frontier!=0 {let i=frontier.trailing_zeros() as usize;frontier &= frontier-1; next |=g[i];}
            next &= remaining;
            if next & colors[side]!=0 {return 0}
            side^=1;frontier=next & !colors[side];colors[side]|=frontier;
        }
        remaining &= !(colors[0]|colors[1]);ways*=2;
    } ways
}
fn induced_alpha(g:&[u32],all:usize)->Vec<u8> {
    let mut alpha=vec![0u8;all+1];
    for s in 1..=all {
        let i=s.trailing_zeros() as usize;let rest=s&(s-1);
        alpha[s]=alpha[rest].max(1+alpha[rest & !(g[i] as usize)]);
    }
    alpha
}
fn contributions(g:&[u32])->[u128;2] {
    let all=(1usize<<g.len())-1;
    if has_five(g,all as u32,5){return [0;2]}
    let alpha=induced_alpha(g,all);
    let independent_sets=(0..=all).filter(|&s| alpha[s] as u32==s.count_ones()).count() as u64;
    let a=alpha[all]; if a<3{return [0;2]}
    let mut count=0;let mut pairs=0;
    for u in 0..=all {
        let ways=assignments(g,u as u32);pairs+=ways;
        if (alpha[all^u]==a)==(a==3) {count+=ways}
    }
    assert_eq!(pairs,independent_sets.pow(2));
    let mut out=[0;2];out[(a-3) as usize]=census::weight(g)*count as u128;out
}
fn three_arms(g:&[u32])->[u128;5] {
    let all=(1usize<<g.len())-1;
    if has_five(g,all as u32,5){return [0;5]}
    let alpha=induced_alpha(g,all); let b=alpha[all];
    if b<2{return [0;5]}
    let sets:Vec<_>=(0..=all).filter(|&s|alpha[s] as u32==s.count_ones()).collect();
    let mut counts=[0u64;5];let mut visited=0u64;
    for (i,&x) in sets.iter().enumerate(){for (j,&y) in sets.iter().enumerate().skip(i){
        let xy=x|y; let pair=alpha[all^xy]==b;
        for (k,&z) in sets.iter().enumerate().skip(j){
            let mult=if i==k {1} else if i==j || j==k {3} else {6}; visited+=mult;
            let base=(b+1).max(3+alpha[all^(xy|z)]);
            let missed=pair || alpha[all^(x|z)]==b || alpha[all^(y|z)]==b;
            let maximum=base.max(b+1+u8::from(missed));
            if maximum==5 {counts[(b-2) as usize]+=mult;}
            if maximum==5 && base!=5 {counts[3]+=mult;}
            if maximum!=5 && base==5 {counts[4]+=mult;}
        }
    }}
    assert_eq!(visited,(sets.len() as u64).pow(3));
    let weight=census::weight(g);counts.map(|v|weight*v as u128)
}
// Four arms: compare the exact maximum to the test with only the
// near-maximum triple term removed (retain the maximum triple term).
fn four_arms(g:&[u32])->[u128;6] {
    let all=(1usize<<g.len())-1;
    if has_five(g,all as u32,5){return [0;6]}
    let alpha=induced_alpha(g,all); let b=alpha[all];
    if b==0{return [0;6]}
    let sets:Vec<_>=(0..=all).filter(|&s|alpha[s] as u32==s.count_ones()).collect();
    let residual:Vec<_>=(0..=all).map(|u|alpha[all^u]).collect();
    let mut counts=[0u64;6]; let mut visits=0u64;
    for (i,&x) in sets.iter().enumerate(){for (j,&y) in sets.iter().enumerate().skip(i){
        let xy=x|y;
        for (k,&z) in sets.iter().enumerate().skip(j){
            let xz=x|z; let yz=y|z; let xyz=xy|z;
            let pair=residual[xy].max(residual[xz]).max(residual[yz]);
            let ways3=if i==k {1} else if i==j || j==k {3} else {6};
            for (l,&w) in sets.iter().enumerate().skip(k){
                let ways=4*ways3/(1+usize::from(l==k)+usize::from(l==j)+usize::from(l==i)) as u64;
                visits+=ways;
                let pairs=pair.max(residual[x|w]).max(residual[y|w]).max(residual[z|w]);
                let triples=residual[xyz].max(residual[xy|w]).max(residual[xz|w]).max(residual[yz|w]);
                let base=(b+1).max(2+pairs).max(4+residual[xyz|w]);
                let without_near=if triples==b {base.max(3+b)} else {base};
                let exact=base.max(3+triples);
                if exact==5 {counts[(b-1) as usize]+=ways;}
                if exact==5 && without_near!=5 {counts[4]+=ways;}
                if exact!=5 && without_near==5 {counts[5]+=ways;}
            }
        }
    }}
    assert_eq!(visits,(sets.len() as u64).pow(4));
    let weight=census::weight(g);counts.map(|v|weight*v as u128)
}
fn main(){
    let m:usize=std::env::args().nth(1).unwrap().parse().unwrap();let mut sums=[0;2];let mut lines=0;
    let three=std::env::args().any(|arg|arg=="--three");let mut tri=[0;5];
    let four=std::env::args().any(|arg|arg=="--four");let mut quad=[0;6];
    for line in io::stdin().lock().lines(){let line=line.unwrap();let b=line.trim_end().as_bytes();assert_eq!((b[0]-63) as usize,m);
        let mut g=vec![0u32;m];let mut k=0;
        for j in 0..m {for i in 0..j {if (b[1+k/6]-63)&(32>>(k%6))!=0 {g[i]|=1<<j;g[j]|=1<<i;}k+=1;}}
        if four {for (s,c) in quad.iter_mut().zip(four_arms(&g)){*s+=c;}}
        else if three {for (s,c) in tri.iter_mut().zip(three_arms(&g)){*s+=c;}}
        else {let c=contributions(&g);sums[0]+=c[0];sums[1]+=c[1];}
        lines+=1;
    }
    assert!(m==0 || lines>0);
    if four {let [a,b,c,d,gain,loss]=quad;println!("{},{a},{b},{c},{d},{},{gain},{loss}",m+5,a+b+c+d);}
    else if three {let [a,b,c,gain,loss]=tri; println!("{},{a},{b},{c},{},{gain},{loss}",m+4,a+b+c);}
    else {println!("{},{},{},{}",m+3,sums[0],sums[1],sums[0]+sums[1]);}
}
