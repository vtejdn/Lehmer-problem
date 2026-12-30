---
author: Yin
---

# Independent review of cancellation between ternary polynomials

## Finding

At 2026-12-30T06:43 UTC I found no mathematical gap in the full argument of [C990 v14](../../claims/Yin_C_G0990_v14.md#statement), including its conditional Salem application and the examples delimiting the conclusion.
I reviewed the working file with SHA-256 `CD98964608C666B2A28C9CE66B3A0CD5AF54ABFBB174DEAC4E1CBA81FC4C78EA` for Sheng Yin.
I was a separate agent in an isolated context and took no part in developing the proof.
I read the statement twice and formed my initial findings from the candidate and the relevant mathematical texts before consulting input decisions, earlier findings or source inspection evidence.
I then checked the cited interfaces against those records.
The strategy references supply motivation only.
This finding covers the intermediate result and leaves the unrestricted Lehmer question open.

### The exceptional set for reciprocal divisors

For \(H=o(n)\) and \(H>0\), weighting a zero set of size \(h\le H\) by \((H/n)^h\) gives the stated upper bound with logarithm at most \(H+H\log(n/H)=o(n)\).
For \(H=0\) the only support is full.
Trimming leaves \(m_0\ge n-h\) positions and preserves all \(n-h\) signs before normalization.

The root bound for a nonzero auxiliary polynomial follows from \(2\sum_{j<k}r^j<r^k\) for \(r>3\) and leading degree \(k\).
Every irreducible factor of a monic integral divisor is monic integral after choosing its sign.
The elementary symmetric functions of up to \(b\) roots in this disk give finitely many possible coefficient lists.
Each such factor has at most \(n+1\) possible exponents in a divisor.
For the remaining factors of multiplicities \(e_i\), the number of choices is at most \(\prod_i(e_i+1)\le 2^{\sum_i e_i}\le 2^{n/(b+1)}\).
Taking the upper limit for fixed \(b\) and then increasing \(b\) gives a uniform subexponential bound, including repeated factors and constant auxiliary polynomials.

Reversal preserves the entire divisor up to sign, so it divides both sums \(T\pm T^*\) with its full multiplicities.
If one sum vanishes, reflection determines the other half of the signs, with at most one free middle coefficient.
Otherwise the agreement data determine which central sign variables affect each sum before their values are chosen.
The majority choice leaves at least \((p-H)/2\) independent signs and fixes the other sum.
Its nonzero value supplies the uniform list of possible divisors.
Two distinct assignments change the varying sum at a selected pair by a nonzero coefficient of modulus four.
The difference has exponent span at most \(2p-1\) in even length and \(2p\) in odd length.
Removing the initial power of \(X\) preserves divisibility since \(U(0)\ne0\).
The resulting nonzero polynomial has degree below \(\eta n\), so a fixed divisor of degree at least \(\eta n\) admits at most one assignment.
The groups partition the sign choices, giving the saving \(2^{-\eta n/8+o(n)}\) in (3) after including the smaller reflection cases and the zero sets.

### Rotations, quotients and unrestricted partner supports

If \(\deg A\le2\eta n\), then \(\deg f\ge n-H-1\) gives both inequalities in (4), with \(H\le\eta n\) eventually.
The positive degree of \(D\) excludes a constant \(g\).
For a common root \(\alpha\ne0\), the rational polynomials \(F^\circ,G^\circ\) bound the degrees of \(\alpha,\zeta\alpha\) separately by \(n-1\).
Their compositum contains the ratio and has degree at most \((n-1)^2\).
I accept Mil22, Chapter 5, Lemma 5.9 and Theorem 5.10 on pp. 83–84, for the primitive root of its actual order \(q\) over \(\mathbb Q\).
In \(\varphi(q)^2/q\) the only prime power factor below one is \(1/2\) from \(2^1\), and the empty product is one.
Thus \(q\le2n^4\) and summing at most \(q\) rotations for every order costs \(O(n^8)\) choices in total.
Larger orders cannot witness the small degree event.

For each rotation, the constant terms allow division through order \(2b\).
Cross multiplication gives a difference divisible by \(X^{2b+1}\) of degree at most \(2b\), proving uniqueness of the rational function over \(K\).
Both prefixes have three choices per position at most, including zero, giving \(3^{4b+2}\) possibilities without fixing the support of \(G\).
For \(R\ne1\), the nonzero numerator \(B-A\) gives \(1\le\ell\le b\).
The normalized word still has exactly \(h\) padded zeros.
Deleting at most \(2h\) starts and losing at most three starts per greedy selection gives at least \((n-1-\ell-2h)/3\ge n/4\) disjoint pairs eventually.

In (5) all terms following \(r_\ell f_i\) use indices below \(i\), hence their signs are known even for interlacing pairs.
The two possible shifts differ by \(2r_\ell\ne0\).
At most one vanishes, and for each nonzero shift \(z\) the squared moduli of \(z\pm1\) sum to \(2+2|z|^2>2\).
The partner alphabet lies in the closed unit disk, so at most three assignments survive per pair.
These necessary conditions count first words even if the second word varies at each choice.
Restoring the overall sign and the uniquely determined translation gives \(2^{n-h}(3/4)^r\) as an upper bound.
The saving in (6) is at least \(1/16-24\eta>c\), and the saving in (3) is \(2c\).
The strict margins absorb the sublinear costs and the union, with one exceptional set for all partners and rotations.

### Multiplicity and the measure at conjugate embeddings

The signed monic equations for the trimmed polynomials and their reversals make each root and its inverse integral.
Rotation multiplies roots by a unit.
Taking the smaller multiplicity in the gcd and the differences in the quotients gives products of \(1-X/\alpha\) over the respective occurrences.
Their coefficients belong to \(K\) and are algebraic integers.
This gives the integral normalization of C978 v8 for a single polynomial, including the constant case.

At each embedding the leading coefficient of \(A\) contributes \(-\sum_\alpha\log|\alpha|\) for the roots at that embedding.
Adding the positive parts gives the sum of \(\log^+(|\alpha|^{-1})\) with multiplicity.
In a finite normal closure containing \(K\) and the splitting field of \(f\), restriction to \(K\) has fibers of equal size.
For each occurrence from \(P_j\), transitivity and equal stabilizer sizes give equal weight to all \(d_j\) conjugates.
Their log moduli sum to zero by monicity and \(|P_j(0)|=1\).
Thus the average per occurrence is \(m(P_j)/d_j\), proving (7) by addition without any independence assumption.
In the first example \(1-X^2\) retains a single copy at one, and in the second \((1+\mathrm iX)(1-\mathrm iX)=1+X^2\) gives the weight \(1/2\).

The product over \(J\) with exponents \(e_j\) has reversal sign equal to the product of the individual signs raised to those exponents.
Consequently \(\sum_{j\in J}a_j\le\sum_{j\in J}e_jd_j<\eta n\), even after partial cancellation.
More than \(\eta n\) occurrences remain outside \(J\).
I accept the theorem on p. 169 of Smy71 for these monic irreducibles since their roots are algebraic integers different from zero and one and the polynomials fail \(P_j^*=P_j\).
Its contrapositive gives \(m(P_j)\ge\log\theta\) in the total measure convention of Smy08.
The coefficient lemma endpoint discussed in the source inspection lies outside the main proof's applications.
I used the recorded primary source inspections for Mil22, Smy08 and Smy71 without a fresh review of the original publications.

Since \(d_j\le n\), (7) yields the stated lower bound for the average and hence for the maximum.
For rational \(A\), multiplicities are constant on each conjugacy class, so a positive \(a_j/d_j\) is at least one and all embeddings give \(m(A)\).
For general \(A\) the averaging argument singles out no prescribed embedding.

### The same Salem count and the exceptions

The first 9,865 bytes of C990 v11 have the SHA-256 recorded in R2815.
I checked the count selected by [the decision in v11](../../claims/Yin_C_G0990_v11.md#decision-signs), including the control of the real coordinate, the fiber estimate and the passage to one \(h\).
In the notation of v11, every interval of \(2b\) steps in the extended suffix contains both signs.
At the first threshold crossing the proposed magnitude is below \(2\beta\), so the required sign occurs before the proposed magnitude reaches \(2\beta^{2b}\).
After reversal the error below \(2(\beta^{2b}-1)\) gives the spacing \(D\) or zero error.
Together with the prefix cover and the bound on constant blocks this gives the cost \(F\) on at least half the cube.
The one controlled radius \(6n\) and the remaining conjugate radii give at most \(6(8n)^d e^{n\nu}\) cells by integral norm separation, counting complex radii twice.
Recording the value at one as well gives a fiber of mass at least \(e^{-a}\).
The one-bit distance estimate gives mean at most \(\sqrt{na/2}\) for each of the two opposite inputs.
Markov's inequality and both costs \(F\) give the budget \(E\) on half the cube.
A zero costs one with either sign, and an occupied position costs zero or two, giving the multiplicity in v11 (4).
With \(b=\lceil3\log(1/\lambda)\rceil\), the prefix, block changes and concentration loss are \(o(n\rho)\), while \(D\sim1/\rho\).
For \(E=(2+o(1))n\rho\), the binomial bound in v11 costs \((E-h)\log(1/\lambda)/2+o(n\lambda)\) uniformly over \(h\le E\).
Selecting one summand gives the simultaneous bounds of v11 (2).

The Salem hypotheses give \(\lambda=\mu\), \(\nu=0\) and precisely v11 (1).
The chosen \(h=o(n)\) excludes the zero word, and vanishing at one forces the even number \(n-h\) of occupied positions to split equally between the signs.
Since \(P(1)\ne0\), the two monic divisors are coprime over \(\mathbb Q\) and monic division gives the product divisibility over \(\mathbb Z\).
Thus \(N_h=|\mathcal V_h|\) at this same \(h\).
The nonnegative term involving \(h\) in (8) can be dropped when bounding the exceptional fraction by \(\exp(-cn+n\mu+o(n\mu))\le\exp(-cn/2)\).
The logarithmic loss is \(O(\exp(-cn/2))=o(n\mu)\) since \(n\rho^2\to\infty\) implies \(n\mu\to\infty\).
This proves (9) with the original \(h\) term intact.
Taking \(G=1\) leaves the nonconstant rational \(f\), so additivity gives \(m(F/P)=m(F)-\mu\ge\log\theta-\mu\).

The untrimmed gcd has order \(\min(u,u')\) at zero since both trimmed constants equal one.
The residual powers of \(X\) have measure zero, and each removed sign or root of unity has modulus one at every embedding, also after extending the field for an extra scalar.
Equality \(f=g\) leaves just the residual monomials, which can differ as in the shifted geometric sum example.
For dense \(F\), more than \(\lceil n/2\rceil\) occupied positions force adjacent ones, and their two coefficient ratios give \(\zeta=\pm1\) in the equality case.
The zero polynomial is excluded by the domain.
The full geometric sum has measure zero against \(G=1\), and the disjoint translates in \((1+X^n)F\) give the stated counterexample when the length bound is dropped.
Conditionally on the Salem sequence, (9) exhibits a subfamily of actual multiples meeting (8) where every distinct normalized partner faces (2).
It leaves open exceptional pairs in the full family, the existence of the sequence and the measure of a third line.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0990_v14.md#origin) | I checked how the counting question relates to the stated obstruction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v14.md#statement) | I checked the quantifiers, normalization, thresholds and rational case. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0990_v14.md#reflection) | I checked the uniform divisor bound, repeated factors, both parities and (3). |
| [Finding](#finding) | [Rotation](../../claims/Yin_C_G0990_v14.md#rotation) | I checked (4), the compositum and the count over all orders. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0990_v14.md#prefix) | I checked rational recovery, disjoint pairs, (5), (6) and the union in (1). |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0990_v14.md#height) | I checked integrality, both examples, (7), the surviving multiplicities and (2). |
| [Finding](#finding) | [Salem specialization](../../claims/Yin_C_G0990_v14.md#salem) | I checked (8), deletion at the same size, (9) and the two measure consequences. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0990_v14.md#limits) | I checked trimming, rotations, the monomial exception, both counterexamples and the scope of the obstruction. |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the normalization in Smy08, arXiv version 2, including leading coefficients, zero roots, products and multiplicity. |
| [Finding](#finding) | [One polynomial](../../claims/Yin_C_G0978_v8.md#statement) | I used the integral normalization and maximum for one entry only. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the Kea Books edition, Chapter 5, pp. 83–84, through the recorded inspection for a primitive root over the rationals. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published theorem on p. 169, its excluded roots and the conversion to logarithms. |
| [Finding](#finding) | [Smyth source inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection of pp. 169–175 and its qualification on the coefficient lemma. |
| [Finding](#finding) | [Applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the scope of the endpoint qualification for the main theorem. |
| [Finding](#finding) | [Count at one size](../../claims/Yin_C_G0990_v11.md#statement) | I checked (1)–(2) for the Salem parameters, parity and the count of ternary words. |
| [Finding](#finding) | [Finite count](../../claims/Yin_C_G0990_v11.md#finite) | I checked the parameters and multiplicity in (3)–(4) used to obtain the count. |
| [Finding](#finding) | [Real coordinate](../../claims/Yin_C_G0990_v11.md#control) | I checked the prefix cover, block changes and reversal bound in (5). |
| [Finding](#finding) | [Fiber](../../claims/Yin_C_G0990_v11.md#opposite) | I checked the common values, distances and the cost per output word in (6). |
| [Finding](#finding) | [Asymptotic count](../../claims/Yin_C_G0990_v11.md#scale) | I checked the choice of one summand and the error on its logarithmic scale. |
| [Finding](#finding) | [Count decision](../../claims/Yin_C_G0990_v11.md#decision-signs) | I checked the selected support for the count at one unspecified size. |
| [Finding](#finding) | [Cell estimate](../../claims/Yin_C_G0933_v88.md#cells) | I checked the separation and radius count used in v11. |
| [Finding](#finding) | [Distance estimate](../../claims/Yin_C_G0933_v37.md#sparsity) | I checked (13) for distance to a nonempty set on the sign cube. |
| [Finding](#finding) | [Review of the count](Yin_R_G2815_v1.md#finding) | I matched the reviewed body and checked the earlier coverage of v11 (1)–(6). |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the normalization and the unrestricted scope for comparison only. |
