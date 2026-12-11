// rustc -O ramsey_exact5_signed.rs; feed one complete r36_N graph6 catalogue
// on stdin (decompress first). Default: emit L,d0_a5,...,d5_a5 as a CSV row.
// --pairs: instead emit L,alpha,negative,positive (alpha=3,4,5), weighting
// every shape by its positive/negative edge counts, not its root degrees.
use std::io::{self,BufRead};
#[allow(dead_code)]
mod census {
    include!("ramsey_layer0_orbit_sum.rs");
    pub fn weight(g:&[u32])->u128 {(1..=g.len() as u128).product::<u128>() / aut(g) as u128}
}
fn has_independent_set(g:&[u32],mut v:u32,k:u32)->bool {
    if k==0 {return true}
    while v.count_ones()>=k {
        let i=v.trailing_zeros() as usize; v &= v-1;
        if has_independent_set(g,v & !g[i],k-1) {return true}
    }
    false
}
fn main(){
    let pairs=std::env::args().any(|arg| arg=="--pairs");
    let mut incidences=[[0u128;2];3];
    let mut sums=[0u128;6]; let mut n=0;
    for line in io::stdin().lock().lines(){
        let line=line.unwrap(); let b=line.trim_end().as_bytes(); let size=(b[0]-63) as usize;
        assert!(n==0 || size==n); n=size;
        let mut g=vec![0u32;n];let mut k=0;
        for j in 0..n {for i in 0..j {if (b[1+k/6]-63)&(32>>(k%6))!=0 {g[i]|=1<<j;g[j]|=1<<i;} k+=1;}}
        // r36 catalogues have alpha <= 5.
        if pairs {
            if let Some(a)=(3..=5).rev().find(|&a| has_independent_set(&g,(1<<n)-1,a)) {
                let e=g.iter().map(|v|v.count_ones() as u128).sum::<u128>()/2;
                let w=census::weight(&g);
                let slots=&mut incidences[(a-3) as usize];
                slots[0]+=w*((n*(n-1)/2) as u128-e); slots[1]+=w*e;
            }
            continue
        }
        if !has_independent_set(&g,(1<<n)-1,5){continue}
        let w=census::weight(&g);
        for neighbors in g {sums[neighbors.count_ones() as usize]+=w;}
    }
    assert!(n>0);
    if pairs {
        let den=(n*(n-1)/2) as u128;
        for (i,[neg,pos]) in incidences.iter().copied().enumerate(){
            assert_eq!(neg%den,0);assert_eq!(pos%den,0);
            println!("{n},{},{},{}",i+3,neg/den,pos/den);
        }
        return
    }
    print!("{n}");
    for (d,sum) in sums.iter().enumerate(){
        let starts=if d<n {(0..d).fold(1u128,|c,i|c*(n-1-i) as u128/(i+1) as u128)}else{0};
        let den=n as u128*starts;
        if den==0 {assert_eq!(*sum,0);print!(",0")}else{assert_eq!(sum%den,0);print!(",{}",sum/den)}
    }println!();
}
