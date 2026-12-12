//! rustc -O check_delta_four.rs && ./check_delta_four
//! All positions and catalogue indices start at zero. A mask is a site set.
const ALL: u64 = (1 << 42) - 1;
type Graph = [u64; 42];
fn bit(i: usize) -> u64 {
    1 << i
}
fn sites(mut s: u64) -> impl Iterator<Item = usize> {
    std::iter::from_fn(move || {
        if s == 0 {
            return None;
        }
        let i = s.trailing_zeros() as usize;
        s &= s - 1;
        Some(i)
    })
}
fn read(line: &str) -> [Graph; 2] {
    let bytes = line.as_bytes();
    assert_eq!(bytes[0], 63 + 42);
    let mut g = [0; 42];
    let mut h = [0; 42];
    let mut k = 0;
    for j in 0..42 {
        for i in 0..j {
            if (bytes[1 + k / 6] - 63) & (32 >> (k % 6)) != 0 {
                g[i] |= bit(j);
                g[j] |= bit(i);
            }
            k += 1;
        }
    }
    for i in 0..42 {
        h[i] = ALL ^ bit(i) ^ g[i];
    }
    [g, h]
}
// A K4 through p,i of color c is an edge in their common c-neighborhood.
// A deletion must cover those edges. Return an actual minimum cover.
fn cover(g: &Graph, s: u64) -> u64 {
    for i in sites(s) {
        let neighbors = s & g[i];
        if neighbors != 0 {
            let a = bit(i) | cover(g, s ^ bit(i));
            let b = neighbors | cover(g, s ^ neighbors);
            return if a.count_ones() <= b.count_ones() {
                a
            } else {
                b
            };
        }
    }
    0
}
fn clique(g: &Graph, s: u64, k: u32) -> bool {
    if k == 0 {
        return true;
    }
    if s.count_ones() < k {
        return false;
    }
    sites(s).any(|i| clique(g, s & g[i] & (bit(i) - 1), k - 1))
}
// Enumerate all size-three covers when the minimum is three.
fn triples(g: &Graph, s: u64, d: u64, out: &mut Vec<u64>) {
    for i in sites(s) {
        if let Some(j) = sites(s & g[i]).next() {
            if d.count_ones() < 3 {
                for v in [i, j] {
                    triples(g, s ^ bit(v), d | bit(v), out);
                }
            }
            return;
        }
    }
    assert_eq!(d.count_ones(), 3);
    out.push(d);
}
// Check all changes among uncovered sites. Covered sites cannot change.
fn alternative(graphs: &[Graph; 2], p: usize, d: u64) -> Option<u64> {
    let mut free = 0;
    for g in graphs {
        for i in sites(g[p] & !d) {
            if !clique(g, g[p] & g[i] & !d, 2) {
                free |= bit(i);
            }
        }
    }
    let mut f = free;
    while f != 0 {
        // A new K4 must contain a flipped site and an edge in its new link.
        if graphs.iter().all(|g| {
            let row = (g[p] ^ f) & !d;
            sites(row & f).all(|i| !clique(g, row & g[i], 2))
        }) {
            return Some(f);
        }
        f = (f - 1) & free;
    }
    None
}
fn main() {
    let data = include_str!("../../grothendieck/r55_42some.g6");
    let mut hist = [0usize; 42];
    let mut single = 42;
    let mut double = 42;
    let mut witness = (0, 0, 0, 0);
    let mut candidates = 0u64;
    let mut mixed = None;
    for (idx, line) in data.lines().enumerate() {
        let graphs = read(line);
        for g in &graphs {
            assert!(!clique(g, ALL, 5));
        }
        for p in 0..42 {
            let mut min = [42; 2];
            let mut covers = [Vec::new(), Vec::new()];
            for (c, g) in graphs.iter().enumerate() {
                for i in sites(g[p]) {
                    let d = cover(g, g[p] & g[i]);
                    let cost = d.count_ones();
                    min[c] = min[c].min(cost);
                    assert!(cost >= 3);
                    if cost == 3 {
                        triples(g, g[p] & g[i], 0, &mut covers[c]);
                    }
                    if i < p {
                        hist[cost as usize] += 1;
                        let h = &graphs[1 - c];
                        let both = d | cover(h, h[p] & h[i]);
                        if both.count_ones() < single {
                            single = both.count_ones();
                            witness = (idx, p, i, both);
                        }
                    }
                }
            }
            // Changes of both colors must erase old K4s in disjoint sets.
            double = double.min(min[0] + min[1]);
            for v in &mut covers {
                v.sort_unstable();
                v.dedup();
            }
            for &a in &covers[0] {
                for &b in &covers[1] {
                    candidates += 1;
                    if let Some(f) = alternative(&graphs, p, a | b) {
                        mixed.get_or_insert((idx, p, a | b, f));
                    }
                }
            }
        }
    }
    assert_eq!(data.lines().count(), 328);
    assert_eq!(hist.iter().sum::<usize>(), 328 * 861);
    assert_eq!(single, 7);
    assert_eq!(double, 6);
    assert!(mixed.is_none());
    println!("coverage histogram by minimum deletions: {hist:?}");
    let (idx, p, i, d) = witness;
    println!(
        "single flip: {single}, host {idx}, last {p}, flip {i}, delete {:?}",
        sites(d).collect::<Vec<_>>()
    );
    println!(
        "mixed flip lower bound: {double}; {candidates} candidate masks; first collision {mixed:?}"
    );
    let graphs = read(data.lines().nth(idx).unwrap());
    for g in &graphs {
        assert!(!clique(g, g[p] & g[i] & !d, 2));
        let mut changed = *g;
        changed[p] ^= bit(i);
        changed[i] ^= bit(p);
        assert!(!clique(&changed, ALL ^ d, 5));
    }
}
