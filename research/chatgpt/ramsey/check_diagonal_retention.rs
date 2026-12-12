//! Input: one order-42 graph6 record per line. Compile with rustc -O.
use std::io::{self, BufRead};
type Graph = [u64; 42];
const ALL: u64 = (1 << 42) - 1;
fn bits(mut m: u64) -> impl Iterator<Item = usize> {
    std::iter::from_fn(move || {
        if m == 0 {
            return None;
        }
        let i = m.trailing_zeros() as usize;
        m &= m - 1;
        Some(i)
    })
}
fn parse(s: &str) -> Graph {
    let b = s.as_bytes();
    assert_eq!(b[0], 105);
    let mut g = [0; 42];
    let mut k = 0;
    for j in 0..42 {
        for i in 0..j {
            if (b[1 + k / 6] - 63) >> (5 - k % 6) & 1 == 1 {
                g[i] |= 1 << j;
                g[j] |= 1 << i;
            }
            k += 1;
        }
    }
    g
}
fn complement(g: &Graph) -> Graph {
    std::array::from_fn(|i| ALL ^ g[i] ^ (1 << i))
}
fn clique(g: &Graph, mut m: u64, k: u32) -> bool {
    if k == 1 {
        return m != 0;
    }
    while m.count_ones() >= k {
        let i = m.trailing_zeros() as usize;
        m &= m - 1;
        if clique(g, m & g[i], k - 1) {
            return true;
        }
    }
    false
}
// Each selected vertex creates forbidden triples, each selected edge creates
// forbidden pairs, and each selected triangle removes its common neighbors.
fn find(
    g: &Graph,
    mut free: u64,
    chosen: u64,
    need: u32,
    ban: &Graph,
    mut all: Option<&mut Vec<u64>>,
) -> Option<u64> {
    if need == 0 {
        if let Some(out) = all {
            out.push(chosen);
            return None;
        }
        return Some(chosen);
    }
    if free.count_ones() < need {
        return None;
    }
    // Greedy disjoint forbidden pairs bound the number of selectable sites.
    let mut rest = free;
    let mut upper = free.count_ones();
    let mut best = 0;
    let mut score = 0;
    for i in bits(free) {
        let r = ban[i] & free;
        let s = 64 * r.count_ones() + (g[i] & free).count_ones();
        if s >= score {
            score = s;
            best = i
        }
        if rest >> i & 1 != 0 && r & rest != 0 {
            rest &= !(1 << i);
            let p = r & rest;
            rest ^= p & p.wrapping_neg();
            upper -= 1;
            if upper < need {
                return None;
            }
        }
    }
    let i = best;
    free ^= 1 << i;
    let next = free & !ban[i];
    if next.count_ones() + 1 >= need {
        let mut more = *ban;
        for v in bits(chosen & g[i]) {
            let common = next & g[i] & g[v];
            for j in bits(common) {
                more[j] |= common & g[j]
            }
        }
        if let Some(m) = find(
            g,
            next,
            chosen | (1 << i),
            need - 1,
            &more,
            all.as_deref_mut(),
        ) {
            return Some(m);
        }
    }
    find(g, free, chosen, need, ban, all)
}
// Any legal 17 is 8-regular and a nonadjacent pair has four common neighbors.
// Fix its least site, choose its eight neighbors, then filter the other side.
fn core(g: &Graph, h: &Graph, mut pool: u64, a: u64, other: u64) -> bool {
    if a.count_ones() == 8 {
        let b: u64 = bits(other)
            .filter(|&i| (g[i] & a).count_ones() == 4)
            .fold(0, |m, i| m | (1 << i));
        if b.count_ones() < 8 {
            return false;
        }
        return finish(g, h, a, b, 0);
    }
    while pool.count_ones() + a.count_ones() >= 8 {
        let i = pool.trailing_zeros() as usize;
        pool &= pool - 1;
        if !clique(g, g[i] & a, 2)
            && !clique(h, h[i] & a, 3)
            && core(g, h, pool, a | (1 << i), other)
        {
            return true;
        }
    }
    false
}
fn finish(g: &Graph, h: &Graph, a: u64, mut pool: u64, b: u64) -> bool {
    if b.count_ones() == 8 {
        return true;
    }
    while pool.count_ones() + b.count_ones() >= 8 {
        let i = pool.trailing_zeros() as usize;
        pool &= pool - 1;
        if !clique(h, h[i] & b, 2)
            && !clique(h, h[i] & (a | b), 3)
            && !clique(g, g[i] & (a | b), 3)
            && finish(g, h, a, pool, b | (1 << i))
        {
            return true;
        }
    }
    false
}
// Earlier sites adjacent to each successive site in the reference eight.
// Preserve both colors, including the pentagon and its directed edge 0 -> 1.
fn eight(g: &Graph, pool: u64, image: &mut [usize; 8], k: usize) -> bool {
    const PREV: [u64; 8] = [0, 1, 2, 4, 9, 0, 41, 48];
    if k == 8 {
        return true;
    }
    let mut options = pool;
    for j in 0..k {
        let ns = g[image[j]];
        options &= if PREV[k] >> j & 1 != 0 { ns } else { !ns };
    }
    for v in bits(options) {
        image[k] = v;
        if eight(g, pool ^ (1 << v), image, k + 1) {
            return true;
        }
    }
    false
}
fn intermediate(idx: usize, g: &Graph, h: &Graph) {
    let mut count = 0;
    let mut neighborhoods = 0;
    let mut largest = 0;
    let mut nested = 0;
    let mut outside_min = usize::MAX;
    for (y, n) in [(g, h), (h, g)] {
        let mut sets = Vec::with_capacity(16);
        find(y, ALL, 0, 22, &[0; 42], Some(&mut sets));
        for m in sets {
            assert!(!clique(y, m, 4));
            count += 1;
            neighborhoods += usize::from(y.contains(&m));
            for v in bits(ALL ^ m) {
                let a = m & y[v];
                let triangles = bits(a)
                    .map(|i| {
                        bits(a & y[i])
                            .map(|j| (a & y[i] & y[j]).count_ones() as usize)
                            .sum::<usize>()
                    })
                    .sum::<usize>()
                    / 6;
                outside_min = outside_min.min(triangles);
            }
            for k in ((nested + 1)..=17).rev() {
                let mut mids = Vec::with_capacity(16);
                find(n, m, 0, k, &[0; 42], Some(&mut mids));
                if !mids.is_empty() {
                    largest = largest.max(k);
                }
                if mids.iter().any(|&p| eight(y, p, &mut [0; 8], 0)) {
                    nested = k;
                    break;
                }
            }
        }
    }
    // A 23-set would contain a 22-set with an outside site that makes no Y four.
    assert!(count > 0 && outside_min > 0);
    println!("{idx} {count} {neighborhoods} {largest} {nested} {outside_min}");
}
// The reference graph in route labels (0..7 are the original marked eight).
const REF: [u64; 17] = [
    80978, 118021, 111370, 55892, 87689, 93120, 44585, 62768, 7846, 66940, 33747, 20843, 10653,
    102629, 100538, 25806, 25143,
];
const FULL: u64 = (1 << 17) - 1;
// Each degree occurs at most 15 times. Use a four-bit counter per degree.
fn degrees(g: &[u64], m: u64) -> u64 {
    bits(m).map(|v| 1u64 << (4 * (g[v] & m).count_ones())).sum()
}
// Domains contain unused host vertices with matching degrees and matching
// contacts to all previous images. Branch on the smallest current domain.
fn iso(mut src: u64, domains: &[u64; 17], y: &Graph) -> bool {
    if src == 0 {
        return true;
    }
    let i = bits(src).min_by_key(|&i| domains[i].count_ones()).unwrap();
    src ^= 1 << i;
    'choice: for v in bits(domains[i]) {
        let mut next = *domains;
        for j in bits(src) {
            next[j] &= if REF[i] >> j & 1 != 0 {
                y[v]
            } else {
                !(y[v] | (1 << v))
            };
            if next[j] == 0 {
                continue 'choice;
            }
        }
        if iso(src, &next, y) {
            return true;
        }
    }
    false
}
type Templates = std::collections::HashMap<u64, Vec<u64>>;
fn templates() -> Templates {
    let mut t = Templates::new();
    for src in 0..=FULL {
        if matches!(src.count_ones(), 14 | 15) {
            t.entry(degrees(&REF, src)).or_default().push(src)
        }
    }
    t
}
// Can a new site be added outside the host? Both contact classes must
// avoid a triangle of their own color. Each can have at most eight sites.
fn add_one(y: &Graph, n: &Graph, free: u64, a: u64, b: u64) -> bool {
    if free == 0 {
        return true;
    }
    let i = free.trailing_zeros() as usize;
    let bit = 1 << i;
    (a.count_ones() < 8 && !clique(y, y[i] & a, 2) && add_one(y, n, free ^ bit, a | bit, b))
        || (b.count_ones() < 8 && !clique(n, n[i] & b, 2) && add_one(y, n, free ^ bit, a, b | bit))
}
fn release(idx: usize, g: &Graph, h: &Graph, t: &Templates) {
    for (c, (y, n)) in [(g, h), (h, g)].iter().copied().enumerate() {
        let mut sets = Vec::new();
        find(y, ALL, 0, 22, &[0; 42], Some(&mut sets));
        let mut seen = std::collections::HashSet::new();
        let mut counts = [[0usize; 6]; 2];
        for m in sets {
            let mut mids = Vec::new();
            for k in [14, 15] {
                find(n, m, 0, k, &[0; 42], Some(&mut mids));
            }
            for p in mids {
                if !seen.insert(p) {
                    continue;
                }
                let a = &mut counts[p.count_ones() as usize - 14];
                a[0] += 1;
                a[5] += usize::from(add_one(y, n, p, 0, 0));
                let Some(list) = t.get(&degrees(y, p)) else {
                    continue;
                };
                a[1] += 1;
                let mut by_degree = [0u64; 16];
                for i in bits(p) {
                    by_degree[(y[i] & p).count_ones() as usize] |= 1 << i;
                }
                let mut any = false;
                for &src in list {
                    let dom =
                        std::array::from_fn(|i| by_degree[(REF[i] & src).count_ones() as usize]);
                    if iso(src, &dom, y) {
                        any = true;
                        if src & 255 == 255 {
                            a[4] += 1;
                            break;
                        }
                    }
                }
                if any {
                    a[2] += 1;
                    if eight(y, p, &mut [0; 8], 0) {
                        a[3] += 1;
                    }
                }
            }
        }
        for (k, [total, deg, matched, with8, fixed8, extendible]) in counts.iter().enumerate() {
            println!(
                "{idx} {c} {} {total} {deg} {matched} {with8} {fixed8} {extendible}",
                k + 14
            );
        }
    }
}
// The first eight reference sites are mandatory. After that compare both
// arbitrary subsets and prefixes in reference label order. Each match lives
// inside a retained 14/15, not merely somewhere in the host.
#[derive(Default)]
struct Common {
    size: u32,
    prefix: u32,
    masks: std::collections::BTreeSet<u64>,
    rows: std::collections::BTreeSet<u64>,
    source: u64,
    target: u64,
    parent: u64,
    block: u64,
    color: usize,
}
fn extra(
    y: &Graph,
    choices: &[(usize, usize)],
    src: u64,
    dst: u64,
    context: (usize, u64, u64),
    best: &mut Common,
) {
    best.masks.insert(src >> 8);
    best.prefix = best.prefix.max(src.trailing_ones());
    if src.count_ones() > best.size {
        best.size = src.count_ones();
        best.source = src;
        best.target = dst;
        (best.color, best.parent, best.block) = context;
    }
    for (k, &(i, v)) in choices.iter().enumerate() {
        let next: Vec<_> = choices[k + 1..]
            .iter()
            .copied()
            .filter(|&(j, w)| v != w && i != j && (REF[i] >> j & 1) == (y[v] >> w & 1))
            .collect();
        extra(y, &next, src | (1 << i), dst | (1 << v), context, best);
    }
}
fn anchors(
    y: &Graph,
    free: u64,
    image: &mut [usize; 8],
    k: usize,
    context: (usize, u64, u64),
    best: &mut Common,
) {
    if k == 8 {
        let mut choices = Vec::new();
        for v in bits(free) {
            let trace = image
                .iter()
                .enumerate()
                .fold(0u64, |m, (i, &w)| m | ((y[v] >> w & 1) << i));
            for i in 8..17 {
                if REF[i] & 255 == trace {
                    choices.push((i, v));
                }
            }
        }
        // Universal mask 129: append reference sites 8 and 15, in that order.
        for &(i, a) in &choices {
            if i != 8 {
                continue;
            }
            for &(j, b) in &choices {
                if j != 15 || (y[a] >> b & 1) != (REF[8] >> 15 & 1) {
                    continue;
                }
                for v in bits(free & !(1 << a) & !(1 << b)) {
                    let row = image
                        .iter()
                        .copied()
                        .chain([a, b])
                        .enumerate()
                        .fold(0u64, |m, (i, w)| m | ((y[v] >> w & 1) << i));
                    best.rows.insert(row);
                }
            }
        }
        extra(y, &choices, 255, context.1 ^ free, context, best);
        return;
    }
    let mut options = free;
    for j in 0..k {
        let ns = y[image[j]];
        options &= if REF[k] >> j & 1 == 1 { ns } else { !ns };
    }
    for v in bits(options) {
        image[k] = v;
        anchors(y, free ^ (1 << v), image, k + 1, context, best);
    }
}
fn common(idx: usize, g: &Graph, h: &Graph) {
    let mut results = [Common::default(), Common::default()];
    for (c, (y, n)) in [(g, h), (h, g)].iter().copied().enumerate() {
        let mut blocks = Vec::new();
        find(y, ALL, 0, 22, &[0; 42], Some(&mut blocks));
        let mut seen = std::collections::HashSet::new();
        for m in blocks {
            let mut mids = Vec::new();
            for k in [14, 15] {
                find(n, m, 0, k, &[0; 42], Some(&mut mids));
            }
            for p in mids {
                if seen.insert(p) {
                    anchors(
                        y,
                        p,
                        &mut [0; 8],
                        0,
                        (c, p, m),
                        &mut results[p.count_ones() as usize - 14],
                    );
                }
            }
        }
    }
    for (k, r) in results.iter().enumerate() {
        if r.size == 0 {
            continue;
        }
        assert!(r.source & 255 == 255 && r.target & !r.parent == 0 && r.parent & !r.block == 0);
        let y = if r.color == 0 { g } else { h };
        assert!(iso(r.source, &[r.target; 17], y));
        if std::env::args().any(|a| a == "--rows") {
            if k == 0 {
                assert!(!r.rows.is_empty());
                println!(
                    "{idx} {}",
                    r.rows
                        .iter()
                        .map(u64::to_string)
                        .collect::<Vec<_>>()
                        .join(",")
                );
            }
            continue;
        }
        println!(
            "{idx} {} {} {} {} {} {} {} {} {}",
            14 + k,
            r.size,
            r.prefix,
            r.color,
            r.source,
            r.target,
            r.parent,
            r.block,
            r.masks
                .iter()
                .map(u64::to_string)
                .collect::<Vec<_>>()
                .join(",")
        );
    }
}
fn main() {
    let t = templates();
    assert_eq!(t.values().map(Vec::len).sum::<usize>(), 816);
    let mut original = [0; 42];
    original[..17].copy_from_slice(&REF);
    for &src in t.values().flatten() {
        assert!(iso(src, &[src; 17], &original));
        assert!(add_one(&original, &complement(&original), src, 0, 0));
    }
    let test_release = std::env::args().any(|a| a == "--release");
    let audit = std::env::args().any(|a| a == "--intermediate");
    for (idx, line) in io::stdin().lock().lines().enumerate() {
        let g = parse(&line.unwrap());
        let h = complement(&g);
        assert!(!clique(&g, ALL, 5) && !clique(&h, ALL, 5));
        if std::env::args().any(|a| a == "--common" || a == "--rows") {
            common(idx, &g, &h);
            continue;
        }
        if test_release {
            release(idx, &g, &h, &t);
            continue;
        }
        if audit {
            intermediate(idx, &g, &h);
            continue;
        }
        let has17 = (0..26).any(|i| {
            let later = ALL << (i + 1);
            core(&g, &h, g[i] & later, 0, h[i] & later)
        });
        let mut max = 0;
        let mut witness = 0;
        let mut color = 0;
        for (c, r) in [&g, &h].iter().enumerate() {
            for k in ((max + 1)..=24).rev() {
                if let Some(m) = find(r, ALL, 0, k, &[0; 42], None) {
                    assert_eq!(m.count_ones(), k);
                    assert!(!clique(r, m, 4));
                    max = k;
                    witness = m;
                    color = c;
                    break;
                }
            }
        }
        assert!(eight(&g, ALL, &mut [0; 8], 0));
        let nested = eight(if color == 0 { &g } else { &h }, witness, &mut [0; 8], 0);
        println!("{idx} {has17} {max} {color} {witness} {nested}");
    }
}
