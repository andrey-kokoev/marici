// Watched Hall obligations for d=6 or 7 and exact target a<=7.
// rustc -O ramsey_saturated_profile.rs; arguments: d m [a] [--both], default a=d.
// For d=6, a=7, --both outputs x^6 and x^7 in one pass over the sources.
// Input: smaller graph6 sources containing all shapes with alpha<a.
// Output: labels,alpha,b0,...,b6,predicted (per fixed start).
use std::collections::HashMap;
use std::hash::{BuildHasherDefault, Hasher};
use std::io::{self, BufRead};

#[allow(dead_code)]
mod census {
    include!("ramsey_layer0_orbit_sum.rs");
    pub fn weight(g: &[u32]) -> u128 {
        let numerator = (1..=g.len() as u128).product::<u128>();
        let denominator = aut(g) as u128;
        assert_eq!(numerator % denominator, 0);
        numerator / denominator
    }
}

// Fast exact hash keys; the map still tests profile equality.
#[derive(Default)]
struct ProfileHasher(u64);
impl Hasher for ProfileHasher {
    fn finish(&self) -> u64 {
        self.0
    }
    fn write(&mut self, bytes: &[u8]) {
        for &b in bytes {
            self.0 = (self.0.rotate_left(5) ^ b as u64).wrapping_mul(0x517cc1b727220a95);
        }
    }
    fn write_u16(&mut self, n: u16) {
        self.0 = (self.0.rotate_left(5) ^ n as u64).wrapping_mul(0x517cc1b727220a95);
    }
    fn write_usize(&mut self, n: usize) {
        self.0 = n as u64;
    }
}

type ProfileMap = HashMap<Vec<u16>, u64, BuildHasherDefault<ProfileHasher>>;

fn rows_for<const N: usize>(ind: &[u16], m: usize) -> Vec<[u64; N]> {
    let mut hits = vec![[0; N]; 1 << m];
    for &s in ind {
        for (i, &row) in ind.iter().enumerate() {
            if row & s != 0 {
                hits[s as usize][i / 64] |= 1 << (i % 64);
            }
        }
    }
    hits
}

fn intersect<const N: usize>(a: &mut [u64; N], b: &[u64; N]) {
    for i in 0..N {
        a[i] &= b[i];
    }
}

fn tail<const N: usize>(p: &[u16], hits: &[[u64; N]], mut options: [u64; N]) -> u64 {
    if p.is_empty() {
        return options
            .iter()
            .map(|w| w.count_ones() as u64)
            .sum::<u64>()
            .pow(2);
    }
    for &code in p {
        if code & 7 == 2 {
            intersect(&mut options, &hits[(code >> 3) as usize]);
        }
    }
    let mut sum = 0;
    for (w, &word) in options.iter().enumerate() {
        let mut candidates = word;
        while candidates != 0 {
            let bit = candidates & candidates.wrapping_neg();
            candidates ^= bit;
            let mut last = options;
            for &code in p {
                let h = &hits[(code >> 3) as usize];
                if code & 7 == 1 && h[w] & bit == 0 {
                    intersect(&mut last, h);
                }
            }
            sum += last
                .iter()
                .map(|word| word.count_ones() as u64)
                .sum::<u64>();
        }
    }
    sum
}

fn count<const N: usize>(ind: &[u16], m: usize, d: usize, k: usize, b: usize) -> u64 {
    if d > k || b >= k {
        return 0;
    }
    let excess = k - d;
    if b <= excess {
        return (ind.len() as u64).pow(d as u32);
    }
    let hits = rows_for::<N>(ind, m);
    let mut all = [0; N];
    for i in 0..ind.len() {
        all[i / 64] |= 1 << (i % 64);
    }
    let first = ind
        .iter()
        .filter(|&&s| s.count_ones() as usize > excess)
        .map(|&s| (s << 3) | (s.count_ones() as u16 - excess as u16))
        .collect();
    let mut states = ProfileMap::default();
    states.insert(first, 1);
    for remaining in (3..=d as u16).rev() {
        let mut next = ProfileMap::default();
        let mut scratch = Vec::new();
        // Every proper subset has smaller numeric mask. Process in that order.
        for (profile, weight) in states {
            if profile.is_empty() {
                *next.entry(profile).or_default() += weight * ind.len() as u64;
                continue;
            }
            let mut options = all;
            for &code in &profile {
                if code & 7 == remaining {
                    intersect(&mut options, &hits[(code >> 3) as usize]);
                }
            }
            for (w, &word) in options.iter().enumerate() {
                let mut candidates = word;
                while candidates != 0 {
                    let row = ind[64 * w + candidates.trailing_zeros() as usize];
                    candidates &= candidates - 1;
                    scratch.clear();
                    for &code in &profile {
                        let x = code >> 3;
                        let need = (code & 7) - u16::from(row & x != 0);
                        if need != 0
                            && !scratch.iter().any(|&smaller| {
                                (smaller >> 3) & x == smaller >> 3 && smaller & 7 >= need
                            })
                        {
                            scratch.push((x << 3) | need);
                        }
                    }
                    if let Some(v) = next.get_mut(&scratch) {
                        *v += weight;
                    } else {
                        next.insert(scratch.clone(), weight);
                    }
                }
            }
        }
        states = next;
    }
    states
        .into_iter()
        .map(|(p, w)| w * tail(&p, &hits, all))
        .sum()
}

fn eval(g: &[u32], d: usize, a: usize) -> (usize, u128, u128) {
    let mut ind = vec![0u16];
    for (i, &adj) in g.iter().enumerate() {
        for j in 0..ind.len() {
            if ind[j] as u32 & adj == 0 {
                ind.push(ind[j] | (1 << i));
            }
        }
    }
    let b = ind.iter().map(|s| s.count_ones() as usize).max().unwrap();
    if b >= a {
        return (0, 0, 0);
    }
    assert!((ind.len() as u128).pow(d as u32) <= u64::MAX as u128);
    let m = g.len();
    let bounded = |k| match ind.len() {
        0..=64 => count::<1>(&ind, m, d, k, b),
        65..=128 => count::<2>(&ind, m, d, k, b),
        129..=256 => count::<4>(&ind, m, d, k, b),
        257..=512 => count::<8>(&ind, m, d, k, b),
        _ => panic!("too many independent row types"),
    };
    let lower = bounded(a - 1);
    let exact = bounded(a) - lower;
    let weight = census::weight(g);
    (b, weight * lower as u128, weight * exact as u128)
}

fn main() {
    let args: Vec<_> = std::env::args().collect();
    let d: usize = args[1].parse().unwrap();
    let m: usize = args[2].parse().unwrap();
    let a: usize = args.get(3).map_or(d, |s| s.parse().unwrap());
    assert!((6..=7).contains(&d) && (d..=7).contains(&a) && m <= 11);
    let both = args.iter().any(|s| s == "--both");
    assert!(!both || (d, a) == (6, 7));
    let mut sums = [[0; 7]; 2];
    let mut seen = 0;
    for line in io::stdin().lock().lines() {
        let line = line.unwrap();
        let bytes = line.trim_end().as_bytes();
        assert_eq!(bytes[0], 63 + m as u8);
        let mut g = vec![0; m];
        let mut k = 0;
        for j in 0..m {
            for i in 0..j {
                if (bytes[1 + k / 6] - 63) & (32 >> (k % 6)) != 0 {
                    g[i] |= 1 << j;
                    g[j] |= 1 << i;
                }
                k += 1;
            }
        }
        let (b, lower, n) = eval(&g, d, a);
        sums[0][b] += lower;
        sums[1][b] += n;
        seen += 1;
    }
    assert!(seen > 0);
    for i in if both { 0..2 } else { 1..2 } {
        print!("{},{}", m + d + 1, a + i - 1);
        for n in sums[i] {
            print!(",{n}");
        }
        println!(",{}", sums[i].iter().sum::<u128>());
    }
}
