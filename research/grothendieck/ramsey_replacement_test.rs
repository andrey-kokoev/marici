//! Input: one adjacency list (decimal row masks) per graph, nondecreasing order.
//! For the final order, report new positive pairs with no simple realization.
use std::collections::{BTreeMap, HashSet};
use std::io::{self, BufRead};
fn main() {
    let n: usize = std::env::args().nth(1).unwrap().parse().unwrap();
    let direct = std::env::args().nth(2).as_deref() == Some("--graph6");
    let mut counts = vec![0usize; n + 1];
    let mut old = HashSet::new();
    let mut easy = HashSet::new();
    let mut hard = BTreeMap::new();
    for l in io::stdin().lock().lines() {
        let l = l.unwrap();
        let g: Vec<usize> = if direct {
            decode6(&l)
        } else {
            l.split_whitespace().map(|s| s.parse().unwrap()).collect()
        };
        let k = g.len();
        assert!(k <= n);
        counts[k] += 1;
        if direct && k < n {
            scan(&g, n, &mut old, &mut hard);
            continue;
        }
        scan(&g, n, &mut easy, &mut hard);
        if !direct && k + 1 == n {
            let mut child = g.clone();
            child.push(0);
            for s in 0usize..1 << k {
                let d = s.count_ones();
                if (0..k).any(|v| {
                    let f = s >> v & 1;
                    g[v].count_ones() + (f as u32) < d || (f == 1 && g[v] & s != 0)
                }) {
                    continue;
                }
                for v in 0..k {
                    child[v] = g[v] | ((s >> v & 1) << k)
                }
                child[k] = s;
                scan(&child, n, &mut easy, &mut hard);
            }
        }
    }
    if direct {
        assert!(counts.iter().all(|&x| x > 0));
        println!("shape counts: {counts:?}");
        println!(
            "smaller-order positive pairs: {}; new with a reducible realization: {}",
            old.len(),
            easy.difference(&old).count()
        );
        println!(
            "new equal-coordinate pairs with a reducible realization: {}",
            easy.difference(&old).filter(|&&(a, b)| a == b).count()
        );
    }
    hard.retain(|key, _| !easy.contains(key) && !old.contains(key));
    println!("order {n}: {} irreducible first appearances", hard.len());
    for (key, w) in hard.iter().take(20) {
        println!("{key:?}: {w:?}")
    }
}
fn decode6(line: &str) -> Vec<usize> {
    let s = line.as_bytes();
    let n = (s[0] - 63) as usize;
    assert!(n < 32);
    let mut g = vec![0; n];
    let mut i = 0;
    for v in 1..n {
        for u in 0..v {
            if (s[1 + i / 6] - 63) >> (5 - i % 6) & 1 != 0 {
                g[v] |= 1 << u;
                g[u] |= 1 << v;
            }
            i += 1;
        }
    }
    assert_eq!(s.len(), 1 + (i + 5) / 6);
    g
}
fn scan(
    g: &[usize],
    n: usize,
    easy: &mut HashSet<(u32, u32)>,
    hard: &mut BTreeMap<(u32, u32), (Vec<usize>, usize)>,
) {
    let k = g.len();
    let full = (1 << k) - 1;
    let mut comp = if k == 0 { 0 } else { 1 };
    loop {
        let was = comp;
        for v in 0..k {
            if comp >> v & 1 == 1 {
                comp |= g[v]
            }
        }
        if was == comp {
            break;
        }
    }
    let simple = k < n
        || comp != full
        || g.iter()
            .enumerate()
            .any(|(j, x)| x.count_ones() <= 2 || g[..j].contains(x));
    let mut rank = vec![1u32; full + 1];
    let mut ind = vec![true; full + 1];
    for s in 1..=full {
        let v = s.trailing_zeros() as usize;
        let r = s & (s - 1);
        rank[s] = rank[r] + rank[r & !g[v]];
        ind[s] = ind[r] && r & g[v] == 0;
    }
    for p in 0..=full {
        if ind[p] {
            let key = (rank[full], rank[full ^ p]);
            if simple {
                easy.insert(key);
            } else if !easy.contains(&key) {
                hard.entry(key).or_insert_with(|| (g.to_vec(), p));
            }
        }
    }
}
