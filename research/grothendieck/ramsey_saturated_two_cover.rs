// rustc -O ramsey_saturated_two_cover.rs; run with a=3,4,5 as argument.
// No catalogue input. Predict saturated-root rejections when |B|=a+2.
use std::env;
fn fact(n:usize)->u128 {(1..=n as u128).product()}
fn board_count(adj:&[usize],a:usize)->(usize,u128) {
    let full=(1<<adj.len())-1;let mut alpha=vec![0usize;full+1];
    for s in 1..=full {let i=s.trailing_zeros() as usize;let rest=s&(s-1);
        alpha[s]=alpha[rest].max(1+alpha[rest & !adj[i]]);
    }
    if alpha[full]!=a {return (0,0)}
    let covers=(0..=full).filter(|&s|s.count_ones()==2 && alpha[full^s]==a && (full^s).count_ones() as usize==a).count();
    let independent:Vec<_>=(0..=full).filter(|&s|alpha[s]==s.count_ones() as usize).collect();
    // A subset J of rows can join an independent subset of B outside their
    // union. Forbid |J|+alpha(B-union)>a as soon as J is present.
    struct Search<'a>{full:usize,a:usize,alpha:&'a [usize],ind:&'a [usize],unions:[usize;32],total:u128}
    impl Search<'_>{fn visit(&mut self,depth:usize,first:usize,repeat:usize,perm:u128){
        let half=1<<depth;
        for i in first..self.ind.len(){let row=self.ind[i];let mut ok=true;
            for j in 0..half {let u=self.unions[j]|row;self.unions[j+half]=u;
                if 1+j.count_ones() as usize+self.alpha[self.full^u]>self.a {ok=false;break}
            }
            if !ok {continue}
            let r=if i==first {repeat+1} else {1};let ways=perm*(depth as u128+1)/r as u128;
            if depth+1==self.a {self.total+=ways} else {self.visit(depth+1,i,r,ways)}
        }
    }}
    let mut search=Search{full,a,alpha:&alpha,ind:&independent,unions:[0;32],total:0};search.visit(0,0,0,1);
    (covers,search.total)
}
fn main(){let a:usize=env::args().nth(1).unwrap().parse().unwrap();assert!((2..=5).contains(&a));
    let n=a+2;let mut totals=[0u128;5];let mut marked_shapes=[0u128;5];let mut passing=[0u128;5];
    for link in [false,true] {for p in 0..=a {for q in 0..=a-p {for r in 0..=a-p-q {
        if link && r>0 {continue}
        let z=a-p-q-r; let mut adj=vec![0;n];
        let mut edge=|i:usize,j:usize|{adj[i]|=1<<j;adj[j]|=1<<i;};if link {edge(0,1)}
        for i in 0..a {if i<p || (p+q..p+q+r).contains(&i){edge(0,i+2)}
            if (p..p+q+r).contains(&i){edge(1,i+2)} }
        let (tau,boards)=board_count(&adj,a);if tau==0{continue}
        let formula=1+usize::from(p+r==1)+usize::from(q+r==1)+usize::from(!link && p+q+r==2);
        assert_eq!(tau,formula);
        let placements=(n*(n-1)/2) as u128 * fact(a)/(fact(p)*fact(q)*fact(r)*fact(z));
        totals[tau]+=placements*boards;marked_shapes[tau]+=placements;
        if boards>0{passing[tau]+=placements;}
        println!("type,{},{},{p},{q},{r},{z},{tau},{boards}",a,u8::from(link));
    }}}}
    for t in 1..=4 {let div=t as u128;assert_eq!(totals[t]%div,0);assert_eq!(marked_shapes[t]%div,0);assert_eq!(passing[t]%div,0);
        println!("sum,{a},{t},{},{},{}",marked_shapes[t]/div,passing[t]/div,totals[t]/div);
    }
}
