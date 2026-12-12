---
author: Yin
---

# Review of the first residue of normalized prime-power traces

<a id="finding"></a>
## Minimum support and period at arbitrary primes

An agent for Yin independently reviewed all five mathematical sections of G0147 v193 on 2026-12-11T14:17 UTC.
The reviewer took no part in developing the proof and received the candidate and review questions without development dialogue, author explanations or prior findings on this version.

The universal polynomial sending the coefficient vector to that of the powered roots reduces in each coordinate to the corresponding \(p\)-th power, including the signs at \(p=2\).
Its linear increment at precision \(p^a\) therefore gains a factor \(p\), and the higher terms are divisible by \(p^{2a}\), as required for \(a\ge1\).
This recovers the contraction for all residue multiplicities from G0904 v244.
Expanding the logarithmic derivative of the product over the eigenvalues gives the trace series, with integral coefficients because \(F_{e-1}(0)=1\).
Using \(A^{-1}\) gives the negative indices, and the order of \(A\) modulo \(p^{e+1}\) gives a bilateral period after division by \(p^e\).

At a node \(u\) the term \(c_{u,k}(1-uX)^{-k}\) contributes \(-k c_{u,k}\) to the coefficient of \((1-uX)^{-k-1}\).
Thus the largest index prime to \(p\) with nonzero coefficient gives the exact pole order after differentiation and multiplication by \(-X\).
The polynomial part of \(V_e\) is constant, each differentiated fraction is strictly proper, and the factor \(X\) gives the required zeroth coefficient.
Multiplication by the reversed recurrence polynomial now has degree below its order precisely when it clears the reduced denominator.
Periodicity extends this test to every integer index and includes the zero sequence.

For the one-sided condition on a complex measure, the atomic argument in G0147 v190 uses relative density of almost periods and mean-square decay of the continuous part to recover the bilateral congruence for the atoms.
The discrete moment lattice then gives an exact period, and Galois invariance gives full primitive orbits.
The monic cyclotomic recurrence with unit constant term lifts a permitted residue sequence in both directions.
At each prime-to-\(p\) order \(H\) the levels contribute the same multiplicities \(w_a\) at every primitive residue root, so the largest required multiplicity \(R_H\) controls feasibility.
A lift on a minimum selection uses every orbit because omission would lower the cost.
For \(p^{j-1}<R_H\le p^j\), with \(j>0\), all levels below \(j\) together are insufficient, all levels through \(j\) suffice, and any later single level costs at least \(p^j\) in weight.
Hence a cost minimum lies within levels through \(j\) and includes \(j\), while every feasible period is divisible by \(Hp^j\).
These choices combine over \(H\), including the empty selection with period one.
At odd primes each weight exceeds all earlier weights together, so the minimizing subset is unique.
For reciprocal input the even lift modulo odd \(p\) and the integer Ramanujan sums give positive reciprocal weights.
At two the subset sums fill the entire interval, and for \(Y^2-Y-1\) both simple poles survive, requiring two units of weight at order three.
The selections of orders \(\{3,6\}\) and \(\{12\}\) both use four atoms and have periods six and twelve.

The coefficient of \(X^n\) in the divided logarithm is \(-g_{e,n}/n\), so decimating it gives the next divided logarithm exactly.
In the logarithm expansion the only nonlinear term of valuation zero occurs at \(p=2,e=1,k=2\).
Its decimation reduces to \(V_1\) because the series has coefficients in the prime field.
For \(k-1=pt+s\) with \(0\le s<p\), reduction of the binomial coefficient at index \(pn\) gives \(\binom{n+t}{t}\), hence pole order \(\lceil k/p\rceil\) at \(u^p\).
Iteration gives the stated bounds, starting at \(V_2\) at two.
Once only simple poles remain, Frobenius permutes the possible nodes injectively and preserves each node's order, so the active orders stabilize.

For the Salem construction the shift \(T(X+1)\) meets both divisibility hypotheses of Conrad's Theorem 4.1 as recorded in Con26d-U001.
Signs in \(m-1\) disjoint subintervals of \((-2,2)\) locate that many trace roots, and their bounded sum leaves one real root tending to \(+\infty\) by Vieta's formula.
Lifting the roots through \(X+X^{-1}\) gives the required conjugate configuration.
The fixed polynomial \((1-X)^d\) and the coefficient contraction determine \(F_1\) modulo \(p^2\).
The sole pole of \(V_1\) has order \(N-1\) prime to \(p\), forcing all \(N\)-th roots in the unique minimum support.
The two classes \(\pm m\) are prime to \(p\), giving zero at every later decimation.
The undifferenced trace has constant residue \(-1\) and requires one atom.
For the first difference the two nonzero residues in \(-XV'_1\) both equal \(c=(p-1)/2\).
Character orthogonality gives the displayed cosine weights, each at least \(1/(Np)\), with mass one and the required moments.
The zeroth congruence makes every positive nonzero correcting mass an integer.
These calculations establish the two minima and their joint attainment at this precision, while leaving the unrestricted Mahler measure gap open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [First-residue statement](../../claims/Yin_C_G0147_v193.md#support) | Arbitrary primes and reduction, minimum support and period, joint attainment, uniqueness at odd primes and positivity for reciprocal input. |
| [Finding](#finding) | [Trace series](../../claims/Yin_C_G0147_v193.md#generating) | Coefficient contraction, integrality, logarithmic derivative, exact reduced denominator and bilateral recurrence. |
| [Finding](#finding) | [Choice of primitive orbits](../../claims/Yin_C_G0147_v193.md#orbits) | Reduced multiplicities, subset sums, period divisibility, positivity and the two supports at \(p=2\). |
| [Finding](#finding) | [Decimation](../../claims/Yin_C_G0147_v193.md#decimation) | Divided logarithm, the dyadic exception, action on poles and stable active orders. |
| [Finding](#finding) | [Salem examples](../../claims/Yin_C_G0147_v193.md#salem) | Existence, irreducibility, all support and period assertions, vanishing later residues and least positive mass. |
| [Finding](#finding) | [Atomic reduction and lift](../../claims/Yin_C_G0147_v190.md#atomic) | Bilateral atomic part for a one-sided condition, full orbits, integral lifting at arbitrary modulus and positivity at odd modulus. |
| [Finding](#finding) | [Earlier coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | The powering map raises the precision of coefficient congruences by one for every residue multiplicity. |
| [Finding](#finding) | [Monic Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | The recorded statement and its hypotheses for \(T(X+1)\). |
| [Finding](#finding) | [Odd irreducible-reduction formula](../../claims/Yin_C_G0147_v191.md#support) | The comparison concerns odd inert primes and all denominator powers. |
