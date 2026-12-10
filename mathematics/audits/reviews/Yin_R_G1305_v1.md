---
author: Yin
---

# Review of the prime-power cutoff examples

On 2026-12-10 at 21:59 UTC I independently checked the completed four-section G0147 version 53 candidate.
I had reviewed the separate positive plastic completion and worked with related Salem families and power-degree conditions.
I did not develop these substitutions, select their local places, or derive the examples and cutoff quantifiers for this candidate.
The review assignment identified its scope and supplied the completed proof without the authors' development discussion.
I checked the orbit interface in the completed version 52 candidate and used the registered positive plastic factor table.

<a id="finding"></a>
## The two directional prime-power examples and the two-prime prefix have the asserted irreducibility and scale

The positive plastic table supplies the one Salem factor with exterior root approaching the plastic number and only a squarefree subproduct of the five listed cyclotomic factors for sufficiently large \(n\).
Consequently \(\deg S_n=n+O(1)\) and the finitely many cofactors have uniformly bounded integrals of their negative logarithmic parts.
Since \(|A_n|\le6\) on the circle and \(m(S_n)\ge0\), this bounds the Haar absolute log mean of \(S_n\).
The two-preimage factorization gives the same bound up to a factor two for its full square-power polynomial.

On \(n=14+5418k\), the step is divisible by \(18,42,43\).
The table includes \(\Phi_{18}\) simply and excludes \(\Phi_9\).
At the primitive ninth roots \(A_n\) has a fixed nonzero value for each root and cofactor division is uniformly bounded above and below.
At the primitive eighteenth roots the leading derivative term \(n w^{n-1}f(w)\) dominates the bounded remaining terms, and the simple cyclotomic cofactor derivatives vary over a finite set of nonzero numbers.
Thus \(|S_n|\asymp n\) at those roots.
The two square preimages of each primitive ninth root have respective orders nine and eighteen, and its own evaluation is of constant size.
This proves the pointwise \(\log n+O(1)\) quotient in (2) with a uniform constant.

I recomputed the residues at 43: \(15^3,15^7,15^{14},15^{21}\) reduce to \(21,36,6,1\), respectively.
The first two powers exclude proper order dividing 21.
Substitution of \(n\equiv14\bmod42\) in the powers and \(n\equiv14\bmod43\) in the derivative gives \(A_n(15)=0\) and \(A_n'(15)=13\) in the residue field.
Roots of the possible cofactors retain their orders modulo 43, so this gives a simple root of the Salem factor and hence the required embedding by Hensel lifting.
For a root of \(X^{3^j}-15\) in residual degree \(v\), the order of its \(3^j\)-th power forces \(3^{j+1}\mid43^v-1\).
Since \(43=1+42\), raising to an exponent prime to three preserves the initial valuation one of \(43-1\), and each subsequent cubing adds exactly one.
Hence \(3^j\mid v\), which forces the binomial of degree \(3^j\) to be irreducible modulo 43.
Monic reduction then proves irreducibility over \(\mathbb Q_{43}\) and the embedded field \(K\); adjoining a root gives \(K\) by its \(3^j\)-th power, so the total degree over \(\mathbb Q\) is exactly \(3^j\deg S_n\).

On \(n=15+880k\) the exponent is seven modulo eight, fifteen modulo sixteen, odd, and never \(21\bmod30\), so \(C_n=\Phi_8\).
The explicit identity \(XA_n=(X^{n+1}-1)f-\Phi_8\) gives \(S_n(w)=-w^{-1}\) at every primitive sixteenth root, while the primitive eighth evaluations have size comparable to \(n\) by the simple-root derivative estimate.
At 11, \(7^5=-1\) proves the residue is a nonsquare.
Using the step divisible by 10 and 11 gives \(A_n(7)=0\), \(A_n'(7)=6\), and \(\Phi_8(7)=4\) modulo 11, again providing a simple unit root of \(S_n\).
The lifted unit \(\alpha_n\) cannot be a square in \(K\) by reduction, and \(-\alpha_n\) cannot be a square by the positive real embedding of \(\alpha_n\).
At every already irreducible even stage the norm of a root of \(X^{2^k}-\alpha_n\) is its constant coefficient \(-\alpha_n\).
It follows that the root is a nonsquare in the intermediate field and adjoining its square root doubles the degree at each step.
This proves the second irreducibility assertion for every \(j\).

A coincidence of \(a\)-th powers among the \(h\)-preimages would first give a coincidence on taking \(h\)-th powers in the original Salem list.
All powers of that list have distinct conjugates by its singleton largest-modulus fiber, so the two preimages must lie over the same original root.
Within such a fiber powering is injective exactly for \((h,a)=1\).
Thus all the stated coprime exponents preserve degree, and in the cubic family the full square polynomial is \(S_{n,[2]}(X^h)\) and is itself minimal.
At the dyadic substitution the full square polynomial is \(S_n(X^{h/2})^2\) with multiplicity two.
At \(q=9h\) the \(h\)-th power has primitive order nine, and at \(q=8h\) the exponents \(h/2,h\) give orders sixteen and eight.
The pointwise signed quotient is therefore respectively \(\log n+O(1)\) or \(-\log n+O(1)\), whereas dilation preserves the bounded Haar absolute estimates.
All the substitutions are reciprocal monic integer units, remain torsion-free and have unchanged logarithmic measure.

For fixed \(n\), in the final prime substitution a possible \(h\)-th root of \(\alpha_n\) inside \(K\) is an algebraic integer unit of bounded degree and bounded house, with bounds permitted to depend on that \(n\).
There are only finitely many such elements, and each satisfies the power equation for at most one exponent since \(\alpha_n\) is nontorsion.
For prime \(h\) outside the finite failure set, a reducible binomial would give a root in some degree \(k<h\) and hence \(\alpha_n^k\in K^{\times h}\) by the norm.
Since \(h\) is prime, a Bézout identity gives \(\alpha_n\in K^{\times h}\), a contradiction.
Thus this last \(S_n(X^h)\) is irreducible for each sufficiently large prime \(h\) at the chosen \(n\).
Here the conductor \(9h\) has exactly two prime factors, so the cited general orbit estimate has degree term \(O(d/q)\).

For each successive \(n\), the divergence of the prescribed \(b(d)\) allows the required \(h\) to be arbitrarily large with \(b(h\deg S_n)\ge\deg S_n\), strictly greater where the prefix is asserted.
One may impose \(h\to\infty\) along the diagonal, so \(q\to\infty\), \(q\ge d/b(d)\) and \(d/q=\deg S_n/9\) or \(\deg S_n/8\) tends to infinity with \(n\).
The logarithmic growth on the orbit is exactly of order \(\log(d/q)\) with bounded additive remainder.
In the two-prime case \(d/b(d)<h\) ensures every exponent in the asserted initial interval is coprime to the prime \(h\).
This proves the obstruction to bounded error below every such cutoff under the stated input hypotheses, while the optimal dependence between \(\log(d/q)\) and the upper bound \(O(d/q)\) remains undetermined.
I found no gap in the four sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scale and limits](../../claims/Yin_C_G0147_v53.md#scale) | Quantified cutoff, fixed positive limiting measure, true minimal inputs, full powered lists and the strength of the obstruction. |
| [Finding](#finding) | [Cubic substitutions](../../claims/Yin_C_G0147_v53.md#cubic) | Positive ninth-order discrepancy, modular calculations, Hensel lifting, residual degrees and all coprime powers. |
| [Finding](#finding) | [Dyadic substitutions](../../claims/Yin_C_G0147_v53.md#dyadic) | The two primitive evaluations, local nonsquare, induction by norm, multiplicity two and the negative part. |
| [Finding](#finding) | [Two-prime cutoff](../../claims/Yin_C_G0147_v53.md#twoprimes) | Finiteness at fixed seed, prime-degree irreducibility, diagonal choice, initial interval of power degrees and general orbit comparison. |
| [Finding](#finding) | [Positive plastic completion](../../claims/Yin_C_G0147_v26.md#plastic) | Entire eventually squarefree cofactor table, the plastic root, and the polynomial identity at the dyadic sample. |
| [Finding](#finding) | [Power fiber relation](../../claims/Yin_C_G0917_v7.md#transfer) | Multiplicity-aware power factorization and absolute Haar estimates. |
| [Finding](#finding) | [Single-orbit estimate](../../claims/Yin_C_G0147_v52.md#orbit) | Prime-power upper cost and the two-prime Möbius extension with bounded conductor ratio. |
