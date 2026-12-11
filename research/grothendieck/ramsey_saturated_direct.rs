// Direct, accepted-only, saturated finishes. rustc -O ramsey_saturated_direct.rs
// Arguments: a (3..=7), m=L-a-1. Feed a complete triangle-free graph6
// catalogue containing every source with alpha <= a-1 on stdin;
// for m=0 use empty stdin. For m<=7, --generate builds the smaller shapes
// from pair masks instead. No parent candidate or rejection count is used.
use std::io::{self, BufRead};
#[allow(dead_code)]
mod census {
    include!("ramsey_layer0_orbit_sum.rs");
    pub fn weight(g: &[u32]) -> u128 {
        let f = (1..=g.len() as u128).product::<u128>();
        let s = aut(g) as u128;
        assert_eq!(f % s, 0);
        f / s
    }
}
fn has_set(g: &[u32], mut pool: u32, k: u32) -> bool {
    if k == 0 {
        return true;
    }
    while pool.count_ones() >= k {
        let i = pool.trailing_zeros() as usize;
        pool &= pool - 1;
        if has_set(g, pool & !g[i], k - 1) {
            return true;
        }
    }
    false
}
type Mask<const N: usize> = [u64; N];
struct Test<const N: usize> {
    a: usize,
    all: usize,
    sets: Vec<usize>,
    alpha: Vec<usize>,
    hit: Vec<Mask<N>>,
    residuals: [usize; 128],
}
impl<const N: usize> Test<N> {
    fn visit(
        &mut self,
        depth: usize,
        options: Mask<N>,
        first: usize,
        repeat: usize,
        weight: u64,
    ) -> u64 {
        // Residuals for all subsets of the prefix. Options already satisfy
        // all old obligations. On adding a row, intersect only the new ones.
        if depth + 1 == self.a {
            let same = options[first / 64] >> (first % 64);
            let larger = (same >> 1).count_ones()
                + options[first / 64 + 1..]
                    .iter()
                    .map(|w| w.count_ones())
                    .sum::<u32>();
            return weight * self.a as u64 * (larger as u64)
                + if same & 1 != 0 {
                    weight * self.a as u64 / (repeat + 1) as u64
                } else {
                    0
                };
        }
        let mut result = 0;
        for (word, &bits) in options.iter().enumerate().skip(first / 64) {
            let mut bits = if word == first / 64 {
                bits & (u64::MAX << (first % 64))
            } else {
                bits
            };
            while bits != 0 {
                let i = 64 * word + bits.trailing_zeros() as usize;
                bits &= bits - 1;
                let reps = if i == first { repeat + 1 } else { 1 };
                let ways = weight * (depth + 1) as u64 / reps as u64;

                let half = 1usize << depth;
                let row = self.sets[i];
                let mut next = options;
                for j in (0..half).rev() {
                    let r = self.residuals[j] & !row;
                    self.residuals[half + j] = r;
                    let slack = self.a - 1 - j.count_ones() as usize;
                    if self.alpha[r] == slack {
                        let hits = self.hit[slack * (self.all + 1) + r];
                        for w in 0..N {
                            next[w] &= hits[w];
                        }
                        if next == [0; N] {
                            break;
                        }
                    }
                }
                if next != [0; N] {
                    result += self.visit(depth + 1, next, i, reps, ways);
                }
            }
        }
        result
    }
}
fn direct(g: &[u32], a: usize) -> (usize, u128) {
    let all = (1usize << g.len()) - 1;
    if has_set(g, all as u32, a as u32) {
        return (0, 0);
    }
    let mut alpha = vec![0; all + 1];
    let mut sets = vec![0];
    for s in 1..=all {
        let v = s.trailing_zeros() as usize;
        let rest = s & (s - 1);
        alpha[s] = alpha[rest].max(1 + alpha[rest & !(g[v] as usize)]);
        if alpha[s] == s.count_ones() as usize {
            sets.push(s);
        }
    }
    let b = alpha[all];
    let n = match sets.len() {
        0..=64 => eval::<1>(a, all, sets, alpha),
        65..=128 => eval::<2>(a, all, sets, alpha),
        129..=256 => eval::<4>(a, all, sets, alpha),
        _ => eval::<8>(a, all, sets, alpha),
    };
    (b, census::weight(g) * n as u128)
}
fn eval<const N: usize>(a: usize, all: usize, sets: Vec<usize>, alpha: Vec<usize>) -> u64 {
    assert!(sets.len() <= 64 * N && a <= 7);
    assert!((sets.len() as u128).pow(a as u32) <= u64::MAX as u128);
    let mut options = [0; N];
    for i in 0..sets.len() {
        options[i / 64] |= 1u64 << (i % 64);
    }
    let mut hit = vec![[0; N]; a * (all + 1)];
    for r in 0..=all {
        let b = alpha[r];
        if b == 0 {
            continue;
        }
        let h = &mut hit[b * (all + 1) + r];
        for (i, &row) in sets.iter().enumerate() {
            if alpha[r & !row] < b {
                h[i / 64] |= 1u64 << (i % 64);
            }
        }
    }
    let mut t = Test {
        a,
        all,
        sets,
        alpha,
        hit,
        residuals: [0; 128],
    };
    t.residuals[0] = all;
    t.visit(0, options, 0, 0, 1)
}
// Independent of graph6 input: for a small outside set, partition the
// entire labeled graph cube by relabeling and check each orbit size.
fn generate(m: usize, a: usize, sums: &mut [u128]) {
    assert!(m <= 7);
    let edges: Vec<_> = (0..m).flat_map(|j| (0..j).map(move |i| (i, j))).collect();
    let mut perms = vec![vec![]];
    for v in 0..m {
        perms = perms
            .into_iter()
            .flat_map(|p| {
                (0..=p.len()).map(move |i| {
                    let mut q = p.clone();
                    q.insert(i, v);
                    q
                })
            })
            .collect();
    }
    let maps: Vec<Vec<_>> = perms
        .iter()
        .map(|p| {
            edges
                .iter()
                .map(|&(i, j)| {
                    let (x, y) = (p[i].min(p[j]), p[i].max(p[j]));
                    1usize << (y * (y - 1) / 2 + x)
                })
                .collect()
        })
        .collect();
    let mut seen = vec![false; 1 << edges.len()];
    for mask in 0..seen.len() {
        if seen[mask] {
            continue;
        }
        let on: Vec<_> = (0..edges.len()).filter(|i| mask & (1 << i) != 0).collect();
        let mut size = 0;
        for map in &maps {
            let image = on.iter().fold(0, |s, &i| s | map[i]);
            if !seen[image] {
                seen[image] = true;
                size += 1;
            }
        }
        let mut g = vec![0; m];
        for &i in &on {
            let (u, v) = edges[i];
            g[u] |= 1 << v;
            g[v] |= 1 << u;
        }
        if on.iter().any(|&i| {
            let (u, v) = edges[i];
            g[u] & g[v] != 0
        }) {
            continue;
        }
        assert_eq!(size, census::weight(&g));
        let (b, c) = direct(&g, a);
        sums[b] += c;
    }
}
fn main() {
    let args: Vec<_> = std::env::args().collect();
    let a: usize = args[1].parse().unwrap();
    let m: usize = args[2].parse().unwrap();
    assert!((3..=7).contains(&a));
    let mut sums = vec![0; a];
    let mut lines = 0;
    if args.iter().any(|s| s == "--generate") {
        generate(m, a, &mut sums);
    } else {
        for line in io::stdin().lock().lines() {
            let line = line.unwrap();
            let bytes = line.trim_end().as_bytes();
            assert_eq!((bytes[0] - 63) as usize, m);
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
            let (b, c) = direct(&g, a);
            sums[b] += c;
            lines += 1;
        }
        if m == 0 && lines == 0 {
            sums[0] = direct(&[], a).1;
        } else {
            assert!(lines > 0);
        }
    }
    print!("{},{}", m + a + 1, a);
    for b in 0..a.max(5) {
        print!(",{}", sums.get(b).unwrap_or(&0));
    }
    println!(",{}", sums.iter().sum::<u128>());
}
