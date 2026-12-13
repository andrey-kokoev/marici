// rustc -O --edition=2021 check_profile_five.rs
// Exhaust the eleven-site gap and test for a twelve-site witness.
use std::collections::HashMap;
type Mask = u32;
type Graph = Vec<Mask>;
fn bits(mut s: Mask) -> impl Iterator<Item = usize> {
    std::iter::from_fn(move || {
        if s == 0 {
            None
        } else {
            let i = s.trailing_zeros();
            s &= s - 1;
            Some(i as usize)
        }
    })
}
fn independent(g: &Graph) -> Vec<Mask> {
    let mut sets = vec![0];
    for (i, &a) in g.iter().enumerate() {
        for j in 0..sets.len() {
            let s = sets[j];
            if s & a == 0 {
                sets.push(s | 1 << i)
            }
        }
    }
    sets
}
fn extend(g: &Graph, s: Mask) -> Graph {
    let mut t = g.clone();
    for i in bits(s) {
        t[i] |= 1 << g.len()
    }
    t.push(s);
    t
}
// Invariant for bucketing only. Discard a graph only on an exact bijection.
fn signatures(g: &Graph) -> Vec<Vec<u32>> {
    g.iter()
        .map(|&a| {
            let mut v: Vec<_> = bits(a).map(|i| g[i].count_ones()).collect();
            v.sort();
            v
        })
        .collect()
}
fn iso(g: &Graph, t: &Graph) -> bool {
    let a = signatures(g);
    let b = signatures(t);
    let opts: Vec<Mask> = a
        .iter()
        .map(|v| {
            b.iter()
                .enumerate()
                .filter(|(_, w)| v == *w)
                .map(|(i, _)| 1 << i)
                .sum()
        })
        .collect();
    fn go(g: &Graph, t: &Graph, o: &[Mask], map: &mut [Mask], used: Mask, i: usize) -> bool {
        if i == g.len() {
            return true;
        }
        let need = bits(g[i] & ((1 << i) - 1)).fold(0, |m, j| m | map[j]);
        for k in bits(o[i] & !used) {
            if t[k] & used == need {
                map[i] = 1 << k;
                if go(g, t, o, map, used | 1 << k, i + 1) {
                    return true;
                }
            }
        }
        false
    }
    go(g, t, &opts, &mut vec![0; g.len()], 0, 0)
}
fn next_level(level: &[Graph], h: u32) -> Vec<Graph> {
    let mut buckets: HashMap<_, Vec<Graph>> = HashMap::new();
    for g in level {
        let sets = independent(g);
        let big: Vec<_> = sets
            .iter()
            .copied()
            .filter(|s| s.count_ones() == h - 1)
            .collect();
        for s in sets {
            if big.iter().any(|t| t & s == 0) {
                continue;
            }
            let t = extend(g, s);
            if t.iter().any(|a| a.count_ones() < s.count_ones()) {
                continue;
            }
            let mut key = signatures(&t);
            key.sort();
            let bucket = buckets.entry(key).or_default();
            if !bucket.iter().any(|other| iso(&t, other)) {
                bucket.push(t)
            }
        }
    }
    buckets.into_values().flatten().collect()
}
struct Search {
    g: Graph,
    d: usize,
    options: Vec<Mask>,
    alpha: Vec<u32>,
    chosen: [Mask; 4],
    allowed: [Mask; 16],
    counts: [u64; 3],
}
impl Search {
    fn new(g: Graph, d: usize) -> Self {
        let full = (1 << g.len()) - 1;
        let mut alpha = vec![0; full as usize + 1];
        for m in 1..=full as usize {
            let i = m.trailing_zeros() as usize;
            let a = m & (m - 1);
            let b = a & !(g[i] as usize);
            alpha[m] = alpha[a].max(1 + alpha[b]);
        }
        let mut options = independent(&g);
        options.remove(0);
        options.sort_by_key(|s| s.count_ones());
        Self {
            g,
            d,
            options,
            alpha,
            chosen: [0; 4],
            allowed: [full; 16],
            counts: [0; 3],
        }
    }
    // For subset s of D, allowed[s] is the common non-neighbour set in H.
    fn visit(&mut self, k: usize, start: usize) {
        let bit = 1 << k;
        let missing = self.allowed[bit - 1];
        let last = k + 1 == self.d;
        'option: for j in start..self.options.len() {
            let a = self.options[j];
            if last && missing & !a != 0 {
                continue;
            }
            for s in 0..bit {
                let m = self.allowed[s] & !a;
                if self.alpha[m as usize] + s.count_ones() + 1 > 5 {
                    continue 'option;
                }
                self.allowed[bit + s] = m;
            }
            self.chosen[k] = a;
            if !last {
                self.visit(k + 1, j);
                continue;
            }
            self.counts[0] += 1;
            self.test();
        }
    }
    fn test(&mut self) {
        let mut graph = self.g.clone();
        for &a in &self.chosen[..self.d] {
            graph = extend(&graph, a)
        }
        let all = (1 << graph.len()) - 1;
        let class = all ^ ((1 << self.g.len()) - 1);
        let sets = independent(&graph);
        let maxima: Vec<_> = sets
            .iter()
            .copied()
            .filter(|t| t.count_ones() == 5)
            .collect();
        if maxima.is_empty() || maxima.iter().any(|m| maxima.iter().all(|t| m & t != 0)) {
            return;
        }
        self.counts[1] += 1;
        // Every independent transversal contains a core. If its complement
        // of neighbours is independent for the core, it stays the same for
        // the transversal, so testing all transversals is equivalent.
        let mut hits = vec![];
        for t in sets {
            if !maxima.iter().all(|m| m & t != 0) {
                continue;
            }
            let outside = bits(t).fold(0, |b, i| b | graph[i]);
            let row = all ^ outside;
            if bits(row).any(|i| graph[i] & row != 0) {
                return;
            }
            if !hits.contains(&row) {
                hits.push(row)
            }
        }
        if hits.len() < 3 || hits.iter().any(|r| r.count_ones() < 3) {
            return;
        }
        if hits.iter().any(|r| hits.iter().any(|t| r | t == all)) {
            return;
        }
        for i in 0..graph.len() {
            if !hits.iter().any(|t| t & (1 << i) != 0) {
                return;
            }
            for j in 0..=i {
                if !hits.iter().any(|t| t & ((1 << i) | (1 << j)) == 0) {
                    return;
                }
            }
        }
        if !hits.contains(&class) || hits.iter().any(|&r| r != class && r & class != 0) {
            return;
        }
        // Noncrown: two distinct rejected sets overlap.
        if hits
            .iter()
            .any(|r| hits.iter().any(|t| r != t && r & t != 0))
        {
            self.counts[2] += 1;
        }
    }
}
fn main() {
    let mut level = vec![vec![]];
    for n in 1..=9 {
        level = next_level(&level, 5);
        if n < 7 {
            continue;
        }
        let d = if n == 7 { 4 } else { 3 };
        let mut total = [0u64; 3];
        for g in &level {
            let mut search = Search::new(g.clone(), d);
            search.visit(0, 0);
            for i in 0..3 {
                total[i] += search.counts[i]
            }
        }
        println!("outside={n} class={d}: {} graphs {total:?}", level.len());
        assert_eq!(total[2] > 0, n == 9);
    }
}
