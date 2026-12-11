// Independent depth-four top-grade check. Read one (old support, missed-max mask)
// pair per line. Enumerate three supports sharing a maximum, their omitted slot,
// and every legal edge pattern incident to it. Divide by eligible omissions.
use std::io::{self, Read};
fn main() {
    let mut text = String::new();
    io::stdin().read_to_string(&mut text).unwrap();
    let vals: Vec<u32> = text
        .split_whitespace()
        .map(|s| s.parse().unwrap())
        .collect();
    let rows: Vec<_> = vals.chunks_exact(2).map(|p| (p[0], p[1])).collect();
    let good: Vec<_> = rows.iter().copied().filter(|p| p.1 != 0).collect();
    let mut acc = [[0i64; 5]; 3];
    for (i, &(x, a)) in good.iter().enumerate() {
        for (j, &(y, b)) in good[..=i].iter().enumerate() {
            if a & b == 0 {
                continue;
            }
            for (k, &(z, c)) in good[..=j].iter().enumerate() {
                if a & b & c == 0 {
                    continue;
                }
                let ord = if i == k {
                    1
                } else if i == j || j == k {
                    3
                } else {
                    6
                };
                for &(t, d) in &rows {
                    let safe = ((x & t == 0) as u32)
                        | (((y & t == 0) as u32) << 1)
                        | (((z & t == 0) as u32) << 2);
                    let mut e = safe;
                    loop {
                        if e != 0 || a & b & c & d == 0 {
                            let singles = 3 + (d != 0) as i64;
                            let pairs = 3
                                + ((e & 1 == 0 && a & d != 0) as i64)
                                + ((e & 2 == 0 && b & d != 0) as i64)
                                + ((e & 4 == 0 && c & d != 0) as i64);
                            let triples = 1
                                + ((e & 3 == 0 && a & b & d != 0) as i64)
                                + ((e & 5 == 0 && a & c & d != 0) as i64)
                                + ((e & 6 == 0 && b & c & d != 0) as i64);
                            let w = ord * 4 * 12 / triples;
                            let slot = e.count_ones().min(2) as usize;
                            for (j, val) in [1, singles, pairs, triples, 0].iter().enumerate() {
                                acc[slot][j] += w * val;
                            }
                        }
                        if e == 0 {
                            break;
                        }
                        e = (e - 1) & safe;
                    }
                }
            }
        }
    }
    for v in acc {
        let mut last = 0;
        for j in 0..5 {
            let den = 12 * [1, 4, 6, 4, 1][j];
            assert_eq!(v[j] % den, 0);
            let n = v[j] / den;
            if j > 0 {
                print!("{} ", last - n)
            }
            last = n;
        }
        println!();
    }
}
