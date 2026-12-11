// Labeled reference. Input: adjacency masks of one parent. Enumerate three
// support rows. At a third increase every new maximum contains the third label.
use std::io::{self, Read};
fn add(l: &[usize], s: usize, v: usize) -> Vec<usize> {
    let mut k = l.to_vec();
    k.extend(l.iter().filter(|&&t| t & s == 0).map(|&t| t | v));
    k
}
fn main() {
    let mut text = String::new();
    io::stdin().read_to_string(&mut text).unwrap();
    let g: Vec<usize> = text
        .split_whitespace()
        .map(|s| s.parse().unwrap())
        .collect();
    let mut i = vec![0];
    for (j, s) in g.iter().enumerate() {
        i = add(&i, *s, 1 << j)
    }
    let a = i.iter().map(|t| t.count_ones()).max().unwrap();
    let v = 1 << g.len();
    let (mut pieces, mut total, mut gain) = (0u64, 0u64, 0u64);
    for &x in &i {
        let j = add(&i, x, v);
        let m: Vec<_> = j
            .iter()
            .copied()
            .filter(|t| t.count_ones() == a + 1)
            .collect();
        if m.is_empty() {
            continue;
        }
        for &y in &j {
            if m.iter().any(|&t| t & y == 0) {
                continue;
            }
            let k = add(&j, y, v * 2);
            let m: Vec<_> = k
                .iter()
                .copied()
                .filter(|t| t.count_ones() == a + 1)
                .collect();
            let blocks = (k.len() + 63) / 64;
            let mut dis = vec![vec![0u64; blocks]; g.len() + 2];
            for (b, row) in dis.iter_mut().enumerate() {
                for (p, &t) in k.iter().enumerate() {
                    if t >> b & 1 == 0 {
                        row[p / 64] |= 1 << (p % 64)
                    }
                }
            }
            let avoid: Vec<Vec<u64>> = m
                .iter()
                .map(|&w| {
                    let mut bits = vec![0; blocks];
                    for (p, &t) in k.iter().enumerate() {
                        if t & w == 0 {
                            bits[p / 64] |= 1 << (p % 64)
                        }
                    }
                    bits
                })
                .collect();
            let mut union = vec![0; blocks];
            for &z in &k {
                union.fill(0);
                for (h, w) in m.iter().enumerate() {
                    if z & w == 0 {
                        for (b, f) in union.iter_mut().zip(&avoid[h]) {
                            *b |= *f
                        }
                    }
                }
                let d: u32 = union.iter().map(|t| t.count_ones()).sum();
                if d == 0 {
                    continue;
                }
                gain += d as u64;
                pieces += 1;
                let mut avail = vec![!0u64; blocks];
                if k.len() % 64 != 0 {
                    avail[blocks - 1] = (1 << (k.len() % 64)) - 1
                }
                let mut s = z;
                while s != 0 {
                    let b = s.trailing_zeros() as usize;
                    s &= s - 1;
                    for (n, d) in avail.iter_mut().zip(&dis[b]) {
                        *n &= *d
                    }
                }
                total += k.len() as u64 + avail.iter().map(|s| s.count_ones() as u64).sum::<u64>();
            }
        }
    }
    println!("{} {} {}", pieces, total - gain, gain);
}
