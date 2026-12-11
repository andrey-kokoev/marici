//! Native inner loop for the five- and six-pin terms of the six-cover basis.
//! See ramsey_six_cover_basis.py for the build, inputs, and normalization.
use std::{collections::BTreeMap, env};
struct Job {
    u: usize, types: Vec<usize>, pins: Vec<(usize,u64)>, tests: Vec<(u64,i128)>,
    need: [u64;3], contains: [u64;6], recip: [i128;65],
    // Keys: (0=inside,1=outside-free,2=outside-pinned, j, a, b, e).
    sums: BTreeMap<(u8,usize,usize,usize,usize),i128>,
    vertices: Vec<(usize,usize,usize)>, free: Vec<usize>,
}
impl Job {
    fn visit(&mut self, j:usize, start:usize, depth:usize, run:usize, denom:i128,
             h:[u64;3], chosen:&mut [usize;6]) {
        if depth<j {
            for ix in start..self.pins.len() {
                let (x,t)=self.pins[ix];
                chosen[depth]=x;
                let r=if depth!=0 && ix==start {run+1} else {1};
                self.visit(j,ix,depth+1,r,denom*r as i128,
                           [h[0]^t,h[1]^(h[0]&t),h[2]^(h[0]&h[1]&t)],chosen);
            }
            return
        }
        let [x,y,z]=h; let [a,b,c]=self.need;
        let p=!(z^c); let q=p&!(y^b);
        let eq=q&!(x^a); let bad=(!z&c)|(p&!y&b)|(q&!x&a);
        // If no tight or deficient constraint uses v, the two union terms
        // that differ by v cancel, with identical denominators.
        for v in 0..6 {if self.u>>v&1!=0 && self.contains[v]&(eq|bad)==0 {return}}
        let mut w=0;
        for &(m,sign) in &self.tests {if bad&m==0 {w+=sign*self.recip[1+(eq&m).count_ones() as usize]}}
        if w==0 {return}
        w*=if j==5 {120} else {720}/denom;
        for (v,&(degree,a,b)) in self.vertices.iter().enumerate() {
            let bit=1<<v;
            let hits=((x>>bit&1)+2*(y>>bit&1)+4*(z>>bit&1)) as usize;
            *self.sums.entry((0,j,a,b,degree+hits)).or_default()+=w;
        }
        for &s in &self.free {
            *self.sums.entry((1,j,self.free.len(),0,s.count_ones() as usize)).or_default()+=w;
        }
        for &s in &chosen[..j] {
            *self.sums.entry((2,j-1,self.free.len(),0,s.count_ones() as usize)).or_default()+=w;
        }
    }
}
fn main(){
    let args:Vec<String>=env::args().collect();
    let u:usize=args[1].parse().unwrap(); let scale:i128=args[2].parse().unwrap();
    let allowed:u64=args[3].parse().unwrap();
    let mut g=Job{u,types:(0..64).filter(|s|allowed>>s&1!=0).collect(),pins:vec![],tests:vec![],need:[0;3],contains:[0;6],recip:[0;65],sums:BTreeMap::new(),vertices:vec![],free:vec![]};
    for q in 1..65 {g.recip[q]=scale/q as i128}
    for &s in &g.types {
        for i in 0..3 {if s.count_ones()>>i&1!=0 {g.need[i]|=1<<s}}
        for i in 0..6 {if s>>i&1!=0 && s&u==s {g.contains[i]|=1<<s}}
        if s&u==0 {g.free.push(s)}else{g.pins.push((s,g.types.iter().filter(|&&t|t&s!=0).fold(0,|a,&t|a|(1<<t))))}
    }
    for v in 0..6 {
        let deg=(0..6).filter(|i|*i!=v && allowed>>((1<<i)|(1<<v))&1==0).count();
        let b=g.free.iter().filter(|&&s|s>>v&1!=0).count();
        g.vertices.push((deg,g.free.len()-b,b));
    }
    for v in 0..64usize {if v&u==v {
        let mask=g.types.iter().filter(|&&t|t!=0 && t&v==t).fold(0,|a,&t|a|(1<<t));
        g.tests.push((mask,if (u^v).count_ones()%2==0 {1} else {-1}));
    }}
    for j in 5..=u.count_ones() as usize {g.visit(j,0,0,0,1,[0;3],&mut [0;6])}
    for ((ty,j,a,b,e),w) in g.sums {if w!=0 {println!("{ty} {j} {a} {b} {e} {w}")}}
}
