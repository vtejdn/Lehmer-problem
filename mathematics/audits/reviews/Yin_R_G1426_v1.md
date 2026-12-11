---
author: Yin
---

# Independent review of positive rational moment models on the full discrepancy scale

<a id="finding"></a>
## Cyclic cosets, positivity and equality on moving windows

At 2026-12-11 09:50 UTC an agent for Yin independently reviewed the complete proposed G0147 v172, including the half-mass normalization and the assertion about finite poles.
The reviewer received the fixed candidate and requested scope without proof-development discussion, author explanations or a previous finding on this argument, and took no part in its development.
The claimed exact models, their complexity and period bounds, the nonzero Haar part and the separation of discrepancy scales follow.

The positive restrictions in G0147 v164 have mass tending to \(M\), give errors tending uniformly to zero in every fixed multiple of the first-discrepancy scale, and have the stated integral approximants even at negative indices.
In a block of length \(n\), distinct occupied indices in one class modulo \(W+1\) have differences of magnitude between \(W+1\) and \(n-1\).
The corresponding off-diagonal Gram entries tend uniformly to zero because the integral approximants there are exactly zero.
For a purported list of \(M^2+1\) such indices, take a Gram limit with the constant function as test vector.
The limiting vectors are orthogonal with squared norm \(M\), while the test vector has squared norm \(M\) and each of its inner products with them has magnitude at least one.
Bessel's inequality would give \(M^2+1\le M^2\).
This bounds occupancy uniformly even when the block starts at a moving index in a fixed window.

The number of occupied positions in each of the countably many blocks can be stabilized successively and retained on a diagonal subsequence.
Their ordered labels and the constant sequence one have countably many finite integer combinations.
For each combination, equality to zero can be decided eventually along a subsequence, its ratio to \(n\) is bounded and has a convergent subsequence, and its moment is a bounded integer on the relevant fixed window.
A second diagonal choice preserves these three facts for every word, including differences of pairs of words.
Eventual equality makes the quotient torsion-free since an integer sequence killed eventually by a fixed nonzero integer vanishes eventually.
Weak compactness on the countable product of circles gives a joint measure of mass \(M\).
Each eventual relation imposes a closed character equality, and the countable intersection retains full measure, giving the compact dual of the quotient as the carrying group.
The approximation on each word's window identifies its moment with \(e(u)\).
In particular \(\|e\|_{B(\Gamma)}=M\).
If \(B+1\) distinct support words had slopes in an interval of length strictly less than one, eventual pairwise separation and convergence of their slopes would realize these \(B+1\) occupied indices in a single moving length-\(n\) block.

Section 12 of Sanders's published article and the retained arXiv v5, equation (12.2) and Corollary 12.4, cover arbitrary locally compact abelian groups, including the countable discrete \(\Gamma\).
The number of open subgroups and each integral coset coefficient sum are bounded in terms of \(M\).
Multiplying these bounds gives the required total number of signed summands.
For a nonzero membership cell inside \(a+H\), intersection of the excluded finite-index subgroups yields a finite-index \(L\le H\).
A translate \(x+L\) through a surviving point misses every finite-index exclusion.
The remaining exclusions there, when nonempty, have infinite index in \(L\), since finite index in \(L\) would imply finite index in \(H\).
To place a finite test set inside the cell one must avoid finitely many translated forbidden cosets in \(L\).
If there are \(h>0\) such cosets, an independent sum of choices from \(h+1\) distinct classes for each forbidden subgroup gives probability at most \(1/(h+1)\) for each forbidden event, including repeated subgroups.
The union bound proves existence.
This is the abelian instance of B. H. Neumann's finite-cover lemma, whose statement and attribution to Lemma 4.1 are given by Birch, Burns, Oates Macdonald and Neumann on p. 8 of their paper. [Neumann's article](https://doi.org/10.1112/jlms/s1-29.2.236) · [Statement and attribution](https://doi.org/10.1017/S0004972700024813)

A nonzero kernel element in \(L\) gives arbitrarily many distinct multiples of identical slope by torsion-freeness.
Likewise a nonzero image element of absolute value less than \(1/B\) gives \(B+1\) different slopes in an interval of length strictly less than one.
Translation preserves the length and forces both alternatives to contradict the block bound.
Thus \(\beta(L)\) is discrete and \(\beta|_L\) is injective.
Multiplication by \([H:L]\) maps \(H\) into \(L\), proving the same injectivity and discreteness on \(H\).
Hence \(H\) and each of its subgroups used in inclusion-exclusion are trivial or infinite cyclic, with nonzero slope on every generator in the latter case.
Expanding the original cell before any finite-index subdivision costs at most \(2^J\) terms per cell for at most \(2^J\) cells, each multiplied by an integer of magnitude at most \(M\).
This separates the term bound depending only on \(M\) from the block bound depending also on \(W\).
All occupied labels belong to the represented support, so the resulting offsets, periods and the constant label generate \(\Gamma\).

On its dual torus, full Haar and the Haar probabilities on connected components \(X^w=\omega\) from distinct rational directions are mutually singular, since intersections of distinct directions have smaller dimension.
Within a direction the distinct components are disjoint.
Each signed component density is consequently nonnegative and real almost everywhere, hence everywhere on its component by continuity.
For \(u=cw\), uniform probability on \(X^u=1\) assigns each admissible \(\omega\) mass \(1/|c|\).
After specialization, the map \(v\mapsto v^{w(i)}\) has equal-size fibers over these \(\omega\), giving exactly the same weights and evaluating each Laurent density on its proper component.
Thus overlapping supports from different directions after specialization cause no loss of positivity.
Inversion invariance on the torus follows from the even transform and uniqueness, and it interchanges component densities for conjugate \(\omega\), preserving symmetry on the circle.
The formula holds also in rank one with point components.

For every period, \(u(i)/n_i\to\beta(u)\ne0\), and all offsets are \(O(n_i)\).
In any fixed window the only potentially nonzero model entries therefore come from a finite list of word evaluations with bounded progression multipliers.
All genuine occupied entries in that window belong to the labels in a finite set of blocks.
For a word in either list, possible congruences with any listed progression again reduce to finitely many ordinary equalities of words, each eventually decided on the original diagonal subsequence.
Both the model value and the true value there equal the stabilized \(e(u)\), even when summands cancel.
Every index outside the two lists has value zero for both functions.
The same subsequence works for every fixed window, with only the starting index of agreement depending on the window.
This gives mass \(M\) at index zero and weak convergence from convergence on each fixed character and bounded mass.

If the full Haar component vanished, positive mass would require at least one torsion component.
The product of \(1-v^{|u(i)|}\) over the finitely many periods is a nonzero reciprocal polynomial up to sign, of positive degree \(O(n_i)\), bounded coefficient length and unit endpoint coefficients.
Its squared norm under \(\eta_i\) vanishes.
The integral under \(\lambda_i\) tends to zero because the coefficient length of the squared modulus is bounded and all its frequencies are in a fixed linear window.
Since the polynomial has no root at the genuine interior pole \(1/\tau_i\), the bilateral recurrence argument in G0147 v164 rules out this concentration.
A nonzero full Haar density has positive constant coefficient by positivity, and eventual separation of its finite frequency list preserves that mass after specialization.
Finally, the Herglotz transform of \((\eta_i+\gamma)/2\) has the actual constant term and positive Taylor coefficients \(\widehat\eta_i(j)+\widehat\gamma(j)\).
Its continuous part contributes a polynomial and its atoms contribute rational terms with finite poles at roots of unity.
It cannot equal the actual germ with its interior pole.
Exact agreement through every fixed multiple of \(n_i\) therefore proves \(N_i/n_i\to\infty\).
The review used Sanders's result at statement and applicability depth and checked the local coset-avoidance argument directly, without auditing the external proofs or performing formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Positive moment models](../../claims/Yin_C_G0147_v172.md#model) | Fixed density and mass, every fixed linear window on one subsequence, coefficient bounds depending only on the mass, comparable periods, nonzero Haar part, half-mass transform and first new discrepancy. |
| [Finding](#finding) | [Occupied frequencies](../../claims/Yin_C_G0147_v172.md#frequencies) | Uniform moving-block bound, countable diagonal choices, eventual relations, compact dual, positive measure and local bound on slopes. |
| [Finding](#finding) | [Cyclic cosets](../../claims/Yin_C_G0147_v172.md#cosets) | Quantitative integer Fourier–Stieltjes representation, finite-index and infinite-index exclusions, translation of finite sets, slope discreteness, complexity and finite rank. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0147_v172.md#specialization) | Haar decompositions, equal torsion weights, preservation of positivity and symmetry, all moment values including zeros, exclusion of purely atomic models and meromorphic pole comparison. |
| [Finding](#finding) | [First-discrepancy restrictions](../../claims/Yin_C_G0147_v164.md#window) | Residual integers, half-mass normalization, genuine interior pole, finite continuous support, positive restrictions and uniform approximation on each fixed linear window. |
| [Finding](#finding) | [Bilateral recurrence and pole exclusion](../../claims/Yin_C_G0147_v164.md#harmonic) | Positive-degree reciprocal annihilators of bounded coefficient length and linear degree, with nonvanishing at the actual interior pole, contradict concentration. |
| [Finding](#finding) | [Integer Fourier–Stieltjes theorem](../literature/San20/Yin_U001.md#fourier-stieltjes) | Section 12, equation (12.2) and Corollary 12.4, with discrete abelian group \(\Gamma\), integer-valued transform and norm \(M\). |
