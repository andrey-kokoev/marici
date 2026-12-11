//! Group active pin configurations by multiplicities. No pin labels, padding
//! parameter, or cover row are enumerated. Input per line: graph adjacency
//! masks; semicolon; sorted multiset of hit counts including one empty set.
use std::{
    collections::BTreeMap,
    io::{self, BufRead},
};
struct Job {
    types: Vec<usize>,
    subs: Vec<Vec<usize>>,
    left: Vec<usize>,
    hit: Vec<i32>,
    upper: Vec<i32>,
    result: BTreeMap<Vec<i32>, usize>,
}
impl Job {
    fn walk(&mut self, i: usize) {
        if i == self.types.len() {
            let mut exact = self.upper.clone();
            let mut key = vec![];
            for ix in (1..i).rev() {
                let t = self.types[ix];
                let v = exact[t];
                if v < 0 {
                    return;
                }
                if v != 0 {
                    key.push(v);
                    for &s in &self.subs[ix] {
                        exact[s] -= v;
                    }
                }
            }
            key.sort_unstable();
            *self.result.entry(key).or_default() += 1;
            return;
        }
        let t = self.types[i];
        let mut partial = 0;
        let mut min = 0;
        for &s in &self.subs[i] {
            partial += if s.count_ones() % 2 == 1 {
                self.hit[s]
            } else {
                -self.hit[s]
            };
            min = min.max(self.hit[s]);
        }
        for h in (min as usize)..self.left.len() {
            if self.left[h] == 0 || (i == 0 && h != 0) {
                continue;
            }
            let a = partial
                + if t.count_ones() % 2 == 1 {
                    h as i32
                } else {
                    -(h as i32)
                };
            if a < 0 || self.subs[i].iter().any(|&s| s != 0 && self.upper[s] < a) {
                continue;
            }
            self.left[h] -= 1;
            self.hit[t] = h as i32;
            self.upper[t] = a;
            self.walk(i + 1);
            self.left[h] += 1;
        }
    }
}
fn numbers(s: &str) -> Vec<usize> {
    s.split_whitespace().map(|v| v.parse().unwrap()).collect()
}
fn main() {
    for line in io::stdin().lock().lines() {
        let l = line.unwrap();
        let (g, h) = l.split_once(';').unwrap();
        let adj = numbers(g);
        let hits = numbers(h);
        let mut types: Vec<_> = (0..1usize << adj.len())
            .filter(|&s| {
                adj.iter()
                    .enumerate()
                    .all(|(v, r)| s >> v & 1 == 0 || s & r == 0)
            })
            .collect();
        types.sort_by_key(|&s| (s.count_ones(), s));
        assert_eq!(hits.len(), types.len());
        let mut left = vec![0; 1 + hits.iter().max().unwrap()];
        for v in hits {
            left[v] += 1
        }
        let subs = types
            .iter()
            .map(|&t| {
                types
                    .iter()
                    .copied()
                    .filter(|&s| s != t && s & t == s)
                    .collect()
            })
            .collect();
        let mut j = Job {
            types,
            subs,
            left,
            hit: vec![0; 1 << adj.len()],
            upper: vec![0; 1 << adj.len()],
            result: BTreeMap::new(),
        };
        j.walk(0);
        for (v, n) in j.result {
            print!("{n}:");
            for x in v {
                print!("{x},")
            }
            print!(" ")
        }
        println!();
    }
}
