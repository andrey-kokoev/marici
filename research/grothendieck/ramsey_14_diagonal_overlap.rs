// Recompute the 13 -> 14 diagonal arrow by unions of missed negative five-sets.
// Feed the complete 13-label (3,6) graph6 catalogue on stdin.
use std::io::{self, BufRead};

#[allow(dead_code)]
mod catalogue {
    include!("ramsey_layer0_orbit_sum.rs");
    pub fn automorphisms(g: &[u32]) -> u64 { aut(g) }
}

const N: usize = 13;
const LIMIT: usize = 1 << N;
const FULL: u32 = LIMIT as u32 - 1;

fn witnesses(g: &[u32], mut free: u32, chosen: u32, needed: u32, out: &mut Vec<u32>) {
    if needed == 0 { out.push(chosen); return; }
    while free.count_ones() >= needed {
        let b = free & free.wrapping_neg();
        free ^= b;
        witnesses(g, free & !g[b.trailing_zeros() as usize], chosen | b, needed - 1, out);
    }
}

// Independent subsets of an induced complement: delete one vertex, or take it
// and delete its positive neighbors. Memoize across the witness unions.
fn independent(g: &[u32], free: u32, memo: &mut [u16]) -> u16 {
    if memo[free as usize] != 0 { return memo[free as usize]; }
    let b = free & free.wrapping_neg();
    let rest = free ^ b;
    let count = independent(g, rest, memo) + independent(g, rest & !g[b.trailing_zeros() as usize], memo);
    memo[free as usize] = count;
    count
}

fn main() {
    let mut parents = 0i128;
    let mut terms = [0u64; N+1];
    let mut subtotal = [0i128; N+1];
    let mut seven_motifs = [0i128; 2]; // Two separate edges, then a four-cycle.
    let mut coeff = [0i32; LIMIT];
    let mut stamps = [0u32; LIMIT];
    let mut stamp = 0;
    let mut ws = Vec::new();
    let mut touched = Vec::new();
    let mut current = Vec::new();
    for line in io::stdin().lock().lines() {
        let line = line.unwrap();
        let line = line.trim_end().as_bytes();
        assert_eq!(line[0], 63+N as u8);
        let mut g = [0u32; N];
        for j in 1..N {
            for i in 0..j {
                let k = j*(j-1)/2+i;
                if (line[1+k/6]-63) & (32 >> (k%6)) != 0 {
                    g[i] |= 1<<j;
                    g[j] |= 1<<i;
                }
            }
        }
        ws.clear();
        witnesses(&g, FULL, 0, 5, &mut ws);
        if ws.is_empty() { continue; }
        let factorial: i128 = (1..=N as i128).product();
        let aut = catalogue::automorphisms(&g) as i128;
        assert_eq!(factorial%aut, 0);
        let w = factorial/aut;
        parents += w;

        // Coefficients of product_T (1 - e_T), where e_A e_B = e_(A union B).
        current.clear();
        current.push((0u32, 1i32));
        for &t in &ws {
            stamp += 1;
            touched.clear();
            for &(u,c) in &current {
                for (v,a) in [(u,c),(u|t,-c)] {
                    let vi = v as usize;
                    if stamps[vi] != stamp {
                        stamps[vi] = stamp;
                        coeff[vi] = 0;
                        touched.push(v);
                    }
                    coeff[vi] += a;
                }
            }
            current.clear();
            for &v in &touched {
                let c = coeff[v as usize];
                if c != 0 { current.push((v,c)); }
            }
        }
        let mut memo = [0u16; LIMIT];
        memo[0] = 1;
        for &(u,c) in &current {
            if u==0 { continue; }
            let size = u.count_ones() as usize;
            terms[size] += 1;
            let value = -w * c as i128 * independent(&g, FULL^u, &mut memo) as i128;
            subtotal[size] += value;
            if size <= 7 {
                let mut degrees: Vec<u32> = (0..N).filter(|&i| u & (1<<i) != 0)
                    .map(|i| (g[i]&u).count_ones()).collect();
                degrees.sort_unstable();
                match (size, c) {
                    (5,-1) => assert_eq!(degrees, [0; 5]),
                    (6,1) => assert_eq!(degrees, [0,0,0,0,1,1]),
                    (7,-1) => {
                        assert_eq!(degrees, [0,0,0,1,1,1,1]);
                        seven_motifs[0] += value;
                    }
                    (7,1) => {
                        assert_eq!(degrees, [0,0,0,2,2,2,2]);
                        seven_motifs[1] += value;
                    }
                    _ => panic!("unexpected coefficient on a small union"),
                }
            }
        }
    }
    assert_eq!(parents, 1_559_818_441_744_920);
    println!("union_size,nonzero_terms_across_unlabeled_parents,signed_labeled_contribution");
    for k in 5..=N { println!("{k},{},{}",terms[k],subtotal[k]); }
    let total: i128 = subtotal.iter().sum();
    assert_eq!(total, 366_631_174_165_503_240);
    println!("total,{},{total}",terms.iter().sum::<u64>());
    assert_eq!(seven_motifs.iter().sum::<i128>(), subtotal[7]);
    println!("seven labels, two separate edges: {}",seven_motifs[0]);
    println!("seven labels, four-cycle: {}",seven_motifs[1]);
}
