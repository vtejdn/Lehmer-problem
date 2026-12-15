/*
---
author: Yin
---
Second calculation of C933 v29 by a direct scan of all seven half intervals.
No files, modules or generated tables from the block calculation are used.
*/

const cases = [
    [[17], 7, 3, 1, 0],
    [[257], 23, 11, 0, 1],
    [[17, 257], 47, 23, 0, 1],
    [[65537], 47, 23, 1, 0],
    [[17, 65537], 23, 11, 0, 1],
    [[257, 65537], 49, 21, 0, 1],
    [[17, 257, 65537], 73, 9, 1, 0],
];

function requireTrue(ok, detail) {
    if (!ok) throw new Error(detail);
}

function localBits(p) {
    // Enumerate every unit as a power of 3, checking the full cycle.
    const bits = new Uint8Array(p).fill(2);
    let x = 1;
    for (let n = 0; n < p - 1; n++) {
        requireTrue(x > 0 && bits[x] === 2, "short cycle at " + p);
        bits[x] = n % 2;
        x = (3 * x) % p;
    }
    requireTrue(x === 1 && bits[2] === 0 && bits[p - 1] === 0, "local bits at " + p);
    return bits;
}

function V(a, d) {
    const x = a % d;
    const half = x % 2 === 0 ? x / 2 : (x + d) / 2;
    return (half % 2) ^ (x % 2);
}

function scan([primes, t, order, expectedP, expectedQ]) {
    const d = primes.reduce((a, b) => a * b, 1);
    const tables = primes.map(localBits);
    requireTrue(d <= 286331153 && t <= 73 && t > 1 && t % 2 === 1, "bounds");
    requireTrue(primes.every(p => t % p !== 0), "common factor at " + d);
    let x = 1;
    for (let n = 1; n <= order; n++) {
        x = (2 * x) % t;
        requireTrue((x === 1) === (n === order), "order at " + t);
    }
    let S = 0, P = 0, Q = 0, P1 = 0, Q1 = 0, count = 0;
    for (let k = 1; 2 * k < d; k++) {
        S ^= V((2 * k - 1) * t, d);
        let label = 0, rootLabel = 0;
        for (const bits of tables) {
            const local = bits[k % bits.length];
            if (local === 2) {
                label = 2;
                break;
            }
            label ^= local;
            rootLabel ^= bits[(2 * k * t) % bits.length];
        }
        if (label === 2) continue;
        count++;
        const B = S ^ V(k * t, d);
        const C = (V(k, d) ^ V(2 * k, d)) & (((k * t) % d) % 2 ^ (k % 2));
        P ^= B & rootLabel;
        Q ^= C & label;
        P1 ^= B;
        Q1 ^= C;
    }
    requireTrue(2 * count === primes.reduce((a, p) => a * (p - 1), 1), "count at " + d);
    requireTrue(P === expectedP && Q === expectedQ && P !== Q && P1 === 0 && Q1 === 0,
                "witness at " + d);
    return [d, t, order, P, Q, P1, Q1];
}

const rows = cases.map(scan);
requireTrue(new Set(rows.map(row => row[0])).size === 7, "coverage");
console.log("d t ord_t(2) P Q P1 Q1");
for (const row of rows) console.log(row.join(" "));
