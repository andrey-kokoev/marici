//! Symmetry-reduced union sum. Input and normalization: ramsey_seven_cover_basis.py.
use std::io::{self, BufRead};
const FACT: [u64; 8] = [1, 1, 2, 6, 24, 120, 720, 5040];
const N: usize = 128;
fn gcd(mut a: i64, mut b: i64) -> i64 {
    while b != 0 {
        let t = a % b;
        a = b;
        b = t;
    }
    a
}
#[derive(Clone, Copy, Default)]
struct Cache {
    bad: u128,
    eq: u128,
    w: [i64; 12],
    valid: bool,
}
struct Job {
    k: usize,
    u: usize,
    within: u128,
    need: [u128; 3],
    touch: [u128; N],
    inc: [u32; N],
    contain: [u128; 7],
    tests: Vec<(u128, i64)>,
    scales: Vec<i64>,
    recip: [(usize, i64); 129],
    cache: Vec<Cache>,
    free: Vec<usize>,
    vertices: Vec<(usize, usize, usize)>,
    before: [usize; 7],
    // Dense inside array: (scale,j,vertex,number of hits); outside: (scale,j,degree),
    // counted once per pinned label. Total weight per j suffices for free roots.
    inside: Vec<i128>,
    outside: Vec<i128>,
    total: Vec<i128>,
}
impl Job {
    fn new(k: usize, u: usize, allowed: u128) -> Self {
        let mut g = Self {
            k,
            u,
            within: 0,
            need: [0; 3],
            touch: [0; N],
            inc: [0; N],
            contain: [0; 7],
            tests: vec![],
            scales: vec![],
            recip: [(0, 0); 129],
            cache: vec![Cache::default(); 8192],
            free: vec![],
            vertices: vec![],
            before: [0; 7],
            inside: vec![],
            outside: vec![],
            total: vec![],
        };
        let size = 1 << k;
        for t in 0usize..size {
            if allowed >> t & 1 == 0 {
                continue;
            }
            if t & u == 0 {
                g.free.push(t)
            }
            if t == 0 || t & u != t {
                continue;
            }
            g.within |= 1 << t;
            for v in 0..k {
                if t >> v & 1 != 0 {
                    g.contain[v] |= 1 << t
                }
            }
            for i in 0..3 {
                if t.count_ones() >> i & 1 != 0 {
                    g.need[i] |= 1 << t
                }
            }
            for x in 0..size {
                if x & t != 0 {
                    g.touch[x] |= 1 << t
                }
            }
        }
        for v in 0..k {
            let b = g.free.iter().filter(|t| *t >> v & 1 != 0).count();
            let e = (0..k)
                .filter(|&w| w != v && allowed >> ((1 << w) | (1 << v)) & 1 == 0)
                .count();
            g.vertices.push((g.free.len() - b, b, e));
        }
        for x in 0..size {
            g.inc[x] = (0..k).map(|v| (((x >> v) & 1) as u32) << (4 * v)).sum()
        }
        for v in 0..size {
            if v & u == v {
                let m = (1..size)
                    .filter(|t| t & v == *t && allowed >> t & 1 != 0)
                    .fold(0, |a, t| a | (1 << t));
                g.tests
                    .push((m, if (u ^ v).count_ones() % 2 == 0 { 1 } else { -1 }));
            }
        }
        // Disjoint denominator buckets avoid a 184-bit common scale. A term may
        // contribute to several buckets. Combine the buckets exactly in Python.
        let mut qs = vec![];
        for q in 1..=size as i64 {
            let i = g
                .scales
                .iter()
                .position(|&s| s / gcd(s, q) <= 100_000_000_000_000 / q)
                .unwrap_or(g.scales.len());
            if i == g.scales.len() {
                g.scales.push(q)
            } else {
                g.scales[i] = g.scales[i] / gcd(g.scales[i], q) * q
            }
            qs.push(i);
        }
        assert!(g.scales.len() <= 12);
        for (q, &i) in qs.iter().enumerate() {
            g.recip[q + 1] = (i, g.scales[i] / (q as i64 + 1));
        }
        let n = g.scales.len();
        g.inside = vec![0; n * 8 * 7 * 8];
        g.outside = vec![0; n * 8 * 8];
        g.total = vec![0; n * 8];
        g
    }
    fn output(&self) {
        for (i, scale) in self.scales.iter().enumerate() {
            for j in 0..=self.k {
                for (v, &(a, b, e)) in self.vertices.iter().enumerate() {
                    for h in 0..=j {
                        let w = self.inside[((i * 8 + j) * 7 + v) * 8 + h];
                        if w != 0 {
                            println!("0 {j} {a} {b} {} {scale} {w}", e + h)
                        }
                    }
                }
                let w = self.total[i * 8 + j];
                if w != 0 {
                    for x in &self.free {
                        println!("1 {j} {} 0 {} {scale} {w}", self.free.len(), x.count_ones())
                    }
                }
                if j > 0 {
                    for d in 0..=self.k {
                        let w = self.outside[(i * 8 + j) * 8 + d];
                        if w != 0 {
                            println!("2 {} {} 0 {d} {scale} {w}", j - 1, self.free.len())
                        }
                    }
                }
            }
        }
    }
    #[inline]
    fn leaf(&mut self, j: usize, h: [u128; 3], degrees: u32, mult: u64) {
        let [x, y, z] = h;
        let [a, b, c] = self.need;
        let p = !(z ^ c);
        let q = p & !(y ^ b);
        let eq = q & !(x ^ a) & self.within;
        let bad = ((!z & c) | (p & !y & b) | (q & !x & a)) & self.within;
        let key = eq.wrapping_mul(0x9e3779b97f4a7c15) ^ bad.rotate_left(53);
        let h = (key as u64) ^ (key >> 64) as u64;
        let slot = (h.wrapping_mul(0x9e3779b97f4a7c15) >> 51) as usize;
        let cache = &mut self.cache[slot];
        // The union weight depends only on the deficient and tight tests,
        // not on the particular pinned types. Check both masks on cache hits.
        if !cache.valid || cache.bad != bad || cache.eq != eq {
            cache.valid = true;
            cache.bad = bad;
            cache.eq = eq;
            cache.w = [0; 12];
            if (0..self.k).all(|v| self.u >> v & 1 == 0 || self.contain[v] & (bad | eq) != 0) {
                for &(m, s) in &self.tests {
                    if m & bad == 0 {
                        let (i, a) = self.recip[1 + (eq & m).count_ones() as usize];
                        cache.w[i] += s * a;
                    }
                }
            }
        }
        for i in 0..self.scales.len() {
            let w = cache.w[i];
            if w == 0 {
                continue;
            }
            let w = w as i128 * mult as i128;
            self.total[i * 8 + j] += w;
            for v in 0..self.k {
                self.inside[((i * 8 + j) * 7 + v) * 8 + ((degrees >> (4 * v)) & 7) as usize] += w;
            }
            for t in &self.before[..j] {
                self.outside[(i * 8 + j) * 8 + *t] += w;
            }
        }
    }
    fn visit(
        &mut self,
        pools: &[(usize, Vec<usize>)],
        idx: usize,
        n: usize,
        start: usize,
        run: usize,
        den: u64,
        depth: usize,
        h: [u128; 3],
        deg: u32,
        wt: u64,
    ) {
        if idx == pools.len() {
            self.leaf(depth, h, deg, wt);
            return;
        }
        if n == 0 {
            let w = wt * (FACT[pools[idx].0] / den);
            self.visit(
                pools,
                idx + 1,
                pools.get(idx + 1).map_or(0, |p| p.0),
                0,
                0,
                1,
                depth,
                h,
                deg,
                w,
            );
            return;
        }
        for ix in start..pools[idx].1.len() {
            let x = pools[idx].1[ix];
            let r = if ix == start { run + 1 } else { 1 };
            let t = self.touch[x];
            self.before[depth] = x.count_ones() as usize;
            self.visit(
                pools,
                idx,
                n - 1,
                ix,
                r,
                den * r as u64,
                depth + 1,
                [h[0] ^ t, h[1] ^ (h[0] & t), h[2] ^ (h[0] & h[1] & t)],
                deg + self.inc[x],
                wt,
            );
        }
    }
}
fn main() {
    let mut job = None;
    for line in io::stdin().lock().lines() {
        let line = line.unwrap();
        let mut r = line.split_whitespace();
        let tag = r.next().unwrap();
        if tag == "job" {
            if let Some(g) = job.take() {
                let g: Job = g;
                g.output()
            }
            job = Some(Job::new(
                r.next().unwrap().parse().unwrap(),
                r.next().unwrap().parse().unwrap(),
                r.next().unwrap().parse().unwrap(),
            ));
            continue;
        }
        let g = job.as_mut().unwrap();
        let wt: u64 = tag.parse().unwrap();
        let masklist = |s: &str| -> Vec<usize> {
            if s == "-" {
                vec![]
            } else {
                s.split(',').map(|v| v.parse().unwrap()).collect()
            }
        };
        let chosen = masklist(r.next().unwrap());
        let mut h = [0; 3];
        let mut deg = 0;
        for (i, &x) in chosen.iter().enumerate() {
            let t = g.touch[x];
            h = [h[0] ^ t, h[1] ^ (h[0] & t), h[2] ^ (h[0] & h[1] & t)];
            deg += g.inc[x];
            g.before[i] = x.count_ones() as usize;
        }
        let pools: Vec<_> = r
            .map(|p| {
                let (m, v) = p.split_once(':').unwrap();
                (m.parse().unwrap(), masklist(v))
            })
            .collect();
        g.visit(
            &pools,
            0,
            pools.first().map_or(0, |p| p.0),
            0,
            0,
            1,
            chosen.len(),
            h,
            deg,
            wt,
        );
    }
    if let Some(g) = job {
        g.output()
    }
}
