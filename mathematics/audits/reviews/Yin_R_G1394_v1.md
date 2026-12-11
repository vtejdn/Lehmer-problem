---
author: Yin
---

# Independent review of the transfer of Pisot traces to Salem minima

<a id="finding"></a>
## Torsion classes, trace loss and simultaneous approximation

On 2026-12-11T05:40 UTC, a reviewer working for Yin independently inspected the statement and all three proof sections of G0147 v140.
The reviewer had no part in the development and received the fixed draft and its cited mathematical inputs without exploration notes, proof-generation discussion, author explanations or previous review findings.

The winding number \(n+D-2\) gives at least that many distinct inverse images of \(-1\) on the circle.
At each endpoint \(x=s,u\), the factor \((1+x\theta)((x+1)/(x-1))^{D-1}/\epsilon\) is bounded by the right side of (1), and \(x^n\ge s^n>s^N\).
The endpoint signs force a positive exterior root, whose inverse exhausts the remaining root count.
The norm of its irreducible factor requires both roots in that factor, and Kronecker's theorem applies to every remaining factor.
The integral quadratic trace condition excludes at most three delays because the trace is strictly increasing on \((s,u)\), its range has length less than two, and a fixed exterior value determines at most one delay.
The singleton conjugate of exterior modulus and Galois transitivity give degree preservation under every positive power.
For a compact seed interval and the stated fixed \(\epsilon\), taking logarithms in (1) gives a sufficient \(N=O_\epsilon(D+1)\) with dependence on the interval.

The three order classes give three squared-argument equations of degree at most \(4D\) each and two linear-argument equations of degree at most \(2D\) each after clearing denominators.
In each case the pole of \(R\) at \(\theta\) distinguishes the two rational functions, and no denominator vanishes at a torsion point.
The degree sum \(16D\) therefore bounds the number of distinct torsion points across all delays.
Differentiation excludes at most one delay per point for multiplicity, while the congruence for a chosen primitive root allows at most \(N/d+1\) delays for its order \(d\).
The harmonic sum and Markov's inequality discard at most \(N/4\) delays for the factor count, and \(16D+3\le N/4\) covers the other exclusions.
On the remaining delays simplicity gives total cyclotomic degree at most \(16D\), hence residual degree at least \(n-15D\).

The first altered coefficient can occur only at distance \(n\) from the leading term, so Newton's identities identify all the indicated parent and seed power sums.
The Möbius formula bounds each removed primitive-root sum by \(\sigma(j)\), giving the simultaneous error with the same choice of delay.
For a compact seed interval the Mahler logarithms of the selected Salem roots stay in a compact subset of \((0,\infty)\), and a finite cover by intervals \([v,2v]\) retains an unbounded subsequence in one of them.
At index one the doubling coefficient equals \(T_1-T_2\), and negating conjugates preserves degree under powers and the measure while changing the sign of \(T_1\).
These checks establish the claimed implications under their stated Pisot trace hypotheses.
Whether such seed sequences exist remains open in this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite delay theorem](../../claims/Yin_C_G0147_v140.md#statement) | Seed hypotheses, threshold, positive proportion, root interval, degree bounds, simultaneous trace error and preservation of all power degrees. |
| [Finding](#finding) | [Location and degree](../../claims/Yin_C_G0147_v140.md#roots) | Winding and sign counts, reciprocal pairing, Kronecker's theorem, quadratic exceptions and Galois transitivity. |
| [Finding](#finding) | [Torsion count](../../claims/Yin_C_G0147_v140.md#torsion) | Galois exponents, nonzero polynomial and degree bounds, repeated roots, residue classes and the harmonic expectation. |
| [Finding](#finding) | [Trace comparison and implications](../../claims/Yin_C_G0147_v140.md#comparison) | Newton identities, Ramanujan sums, comparison for the first two powers, finite interval cover and the sign alternative. |
| [Finding](#finding) | [Fixed Pisot construction](../../claims/Yin_C_G0147_v26.md#seed) | Positive-sign reciprocal parent for the same seed hypotheses and its three torsion-conjugation cases. |
| [Finding](#finding) | [Index-one doubling coefficient](../../claims/Yin_C_G0147_v118.md#coefficient) | Signed first traces and preservation of the reciprocal-unit, measure and all-power hypotheses under negation. |
