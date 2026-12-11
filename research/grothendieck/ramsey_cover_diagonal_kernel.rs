//! Exact j=0 sums. Input: one labeling weight and the seven adjacency rows.
//! The last two vertices are distinguishable (fixed label order). Extending
//! every independent neighborhood therefore needs no extra symmetry factor.
use std::io::{self, BufRead, Write};

struct Table {
    stride: usize,
    sums: Vec<i64>,
}
impl Table {
    fn new(n: usize) -> Self {
        let stride = (1 << n) + 1;
        Self {
            stride,
            sums: vec![0; (n + 1) * stride * stride],
        }
    }
    fn add_graph(&mut self, i: &[usize], ind: &[usize], w: i64) {
        // Store (degree,a,b), including b=0, before testing for cancellation.
        let rows: Vec<_> = i.iter().map(|&a| a * self.stride).collect();
        let sign: Vec<_> = (0..i.len())
            .map(|u| if u.count_ones() % 2 == 0 { w } else { -w })
            .collect();
        let mut hist = vec![0i64; i.len().trailing_zeros() as usize + 1];
        let block = self.stride * self.stride;
        for &d in ind {
            let e = d.count_ones() as usize;
            hist[e] += 1;
            let bins = &mut self.sums[e * block..(e + 1) * block];
            for u in 0..i.len() {
                bins[rows[u] + i[u | d]] += sign[u];
            }
        }
        // Including the root in U contributes to the zero-neighbor base
        // with opposite sign. Only the cardinality of D matters here.
        for (e, &mult) in hist.iter().enumerate() {
            if mult != 0 {
                for u in 0..i.len() {
                    self.sums[e * block + rows[u]] -= mult * sign[u];
                }
            }
        }
    }
}
fn extend(i: &[usize], ind: &[usize], w: i64, tables: &mut [Table]) {
    let (first, rest) = tables.split_first_mut().unwrap();
    first.add_graph(i, ind, w);
    if rest.is_empty() {
        return;
    }
    let bit = i.len();
    for &x in ind {
        let mut next: Vec<_> = (0..bit).map(|s| i[s] + i[s | x]).collect();
        next.extend_from_slice(i);
        let mut sets = ind.to_vec();
        sets.extend(ind.iter().filter(|&&d| d & x == 0).map(|&d| d | bit));
        extend(&next, &sets, w, rest);
    }
}
fn main() {
    // Optional argument n: consume weighted representatives of order n,
    // with no further labeled extensions. Default retains the old control.
    let order = std::env::args().nth(1).map(|s| s.parse::<usize>().unwrap());
    let first = order.unwrap_or(7);
    let last = order.unwrap_or(9);
    let mut tables: Vec<_> = (first..=last).map(Table::new).collect();
    for line in io::stdin().lock().lines() {
        let line = line.unwrap();
        let nums: Vec<usize> = line
            .split_whitespace()
            .map(|s| s.parse().unwrap())
            .collect();
        let adj = &nums[1..];
        assert_eq!(adj.len(), first);
        let ind: Vec<_> = (0..1usize<<first)
            .filter(|s| {
                adj.iter()
                    .enumerate()
                    .all(|(v, r)| s >> v & 1 == 0 || s & r == 0)
            })
            .collect();
        let i: Vec<_> = (0..1usize<<first)
            .map(|s| ind.iter().filter(|&&d| s & d == 0).count())
            .collect();
        extend(&i, &ind, nums[0] as i64, &mut tables);
    }
    let mut out = io::BufWriter::new(io::stdout().lock());
    for (k, t) in (first+1..=last+1).zip(tables) {
        for (ix, &c) in t.sums.iter().enumerate() {
            if c != 0 {
                let b = ix % t.stride;
                let a = (ix / t.stride) % t.stride;
                let e = ix / t.stride / t.stride;
                writeln!(out, "{k} {a} {b} {e} {c}").unwrap();
            }
        }
    }
}
