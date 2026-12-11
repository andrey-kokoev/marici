// Fix d=a. Predict finishes on L labels from one representative per parent
// on n=L-1 labels. Input: complete r36_n graph6 catalogue on stdin. Output:
// L,a,candidates,rejected,predicted (counts per specified neighborhood).
use std::io::{self,BufRead};
#[allow(dead_code)]
mod census {
    include!("ramsey_layer0_orbit_sum.rs");
    pub fn weight(g:&[u32])->u128 {
        let f=(1..=g.len() as u128).product::<u128>(); let s=aut(g) as u128;
        assert_eq!(f%s,0);f/s
    }
}
fn maxima(g:&[u32],mut avail:u32,s:u32,best:&mut u32,sets:&mut Vec<u32>){
    let size=s.count_ones();
    if size>*best {sets.clear(); *best=size;}
    if size==*best {sets.push(s);}
    while size+avail.count_ones()>=*best && avail!=0 {
        let i=avail.trailing_zeros() as usize;avail &= avail-1;
        maxima(g,avail & !g[i],s|(1<<i),best,sets);
    }
}
fn main(){
    let n:usize=std::env::args().nth(1).unwrap().parse().unwrap();
    let mut counts=[[0u128;2];3];let mut lines=0;
    for line in io::stdin().lock().lines(){
        let line=line.unwrap();let bytes=line.trim_end().as_bytes();assert_eq!((bytes[0]-63) as usize,n);
        let mut g=vec![0u32;n];let mut k=0;
        for j in 0..n {for i in 0..j {
            if (bytes[1+k/6]-63)&(32>>(k%6))!=0 {g[i]|=1<<j;g[j]|=1<<i;}k+=1;
        }}
        let mut a=0;let mut sets=Vec::new();maxima(&g,(1<<n)-1,0,&mut a,&mut sets);lines+=1;
        if !(3..=5).contains(&a){continue}
        let rejected=sets.iter().filter(|&&s|sets.iter().any(|&t|s&t==0)).count();
        let weight=census::weight(&g); let row=&mut counts[(a-3) as usize];
        row[0]+=weight*sets.len() as u128; row[1]+=weight*rejected as u128;
    }
    assert!(lines>0);
    for (i,[total,bad]) in counts.iter().copied().enumerate(){
        let a=i+3; let choices=if n<a {1} else {(0..a).fold(1u128,|v,j|v*(n-j) as u128/(j+1) as u128)};
        assert_eq!(total%choices,0);assert_eq!(bad%choices,0);
        let (total,bad)=(total/choices,bad/choices);
        if n<2*a {assert_eq!(bad,0);}
        println!("{},{a},{total},{bad},{}",n+1,total-bad);
    }
}
