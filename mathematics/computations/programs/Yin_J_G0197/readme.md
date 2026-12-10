---
author: Yin
---
# Exact cutoff at inverse degree for the degree-ten Lehmer seed

<a id="certificate"></a>
## The ten disks and their doubled pairs

Let \(F=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1\), with roots \(a_i\), and put \(r=1/1000\).
The program uses the following ten Gaussian rational centers, specified by their numerators over \(1000\):
\[
 850,\quad1176,\quad-943\pm332i,\quad-734\pm679i,\quad
 -292\pm956i,\quad457\pm890i.
\]
For each center \(c\) it verifies \(|F'(c)|>3\), \(|F(c)|<(3r/5)|F'(c)|\), and \(|c|\le1.176\).
On \(|z|\le6/5\), bounding the terms of \(F''\) separately gives \(|F''(z)|<900\).
Thus on \(|z-c|=r\), the constant and quadratic remainder in the linear approximation to \(F\) have combined modulus at most \(|F(c)|+450r^2<r|F'(c)|\).
Rouché's theorem puts exactly one root in each disk, and the ten disks are pairwise disjoint.

For the ordered center pairs the finite check gives
\[
 |c^2-c'|>\tfrac18\max(1,|c|)^2\max(1,|c'|).
\]
Passing to the corresponding roots changes the numerator by at most \(r(2\cdot1.176+r+1)<0.0034\).
The denominator increases by a factor of at most \((1+r)^3\), since each original maximum is at least one.
It follows that every normalized distance \(\delta(a_i^2,a_j)\) exceeds \((1/8-0.0034)/(1+r)^3>0.12\).
In particular the nonnegative correction in the [cutoff identity](../../../claims/Yin_C_G0905_v1.md#certificate) is zero at \(s=1/10\).
Every complex logarithm \(w\) of \(a_i^2/a_j\) also satisfies
\[
 e^{|w|}-1\ge |e^w-1|=|a_i^2-a_j|/|a_j|\ge\delta(a_i^2,a_j)>0.12.
\]
Since \(e^{1/10}\le10/9<1.12\), this gives \(|w|>1/10\).
The [complete-fiber formula](../../../claims/Yin_C_G0905_v1.md#lifts) therefore makes the same correction exactly zero for all sufficiently large \(n\) on \(F(X^n)\) with \(s=1/(10n)\).
By the [exact arithmetic floor and irreducibility argument](../../../claims/Yin_C_G0905_v1.md#lehmer-seed), inequality (1) there recovers the exact measure at this specified cutoff on the original seed and on its sufficiently large prime lifts.
The finite check in fact covers every complete lift.
During the [independent reproduction of the disk certificate](../../../audits/reviews/Yin_R_G1121_v1.md#finding), the reviewing agent derived the [power-map inequality](../../../audits/reviews/Yin_R_G1121_v1.md#power-map)
\[
 \delta(x^n,y^n)\le n\delta(x,y)
\]
for all complex \(x,y\) and integers \(n\ge1\).
Factor \(x^n-y^n\) and bound each of its \(n\) divided-difference summands by \((\max(1,|x|)\max(1,|y|))^{n-1}\).
For lifted roots \(z^n=a_i,\ w^n=a_j\), this gives \(n\delta(z^2,w)\ge\delta(a_i^2,a_j)>0.12\).
Consequently the cutoff \(1/(10n)\) removes no term for any \(n\), and \(|D_2(F(X^n))|=2^{10n}\).
The estimate recovers \(m(F)\) on every irreducible lift, including [all prime \(n>40\)](../../../claims/Yin_C_G0376_v2.md#irreducible-lehmer-radical-control).
These inputs all have the same positive measure.
In the notation of the cutoff identity, every such lift has
\[
 J_2(F(X^n);1/(10n))=\log 2-3m(F)-B_{10n}(1/(10n)).
\]
Its limit is \(\log2-1/\pi-3m(F)\), strictly below the necessary threshold for a vanishing-measure family by \(3m(F)\).

## Reproduction

Run python verify.py in this directory using Python 3 and SymPy.
The [verifier](verify.py) checks squared absolute values in rational arithmetic and bounds the second derivative by a rational sum.
It reads the displayed polynomial and centers from its source and prints the number of certified disks and ordered pairs.
No numerical root solver or generated data file is needed for reproduction.
