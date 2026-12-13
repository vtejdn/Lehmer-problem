---
author: Yin
---

# Independent whole-proof review of relative logarithms and dyadic powers on one grid

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T23:37 UTC I found the [fixed C917 v42 candidate](../../claims/Yin_C_G0917_v42.md#statement) mathematically sound and recommend adoption of (1)–(4) with the stated hypotheses, both realization assertions and the stated extension to \(\mathbb Z_{(2)}\).
I checked lines 1–209, 11,659 bytes, SHA-256 `96D174EE833D96A7CB20C88B04E9C2EC1D04C83DE12070071BF2C88998E56E6F`.
The proof permits \(C=2\sqrt5\).
Line 25 needs the scope qualification below if read as a necessity claim.
I found no missing mathematical premise.

Sheng Yin is the human record author.
I am a separate Codex reviewer who took no part in development or repair and received no proposer discussion, defense or earlier verdict on this candidate.
I formed my findings from the fixed text, the mathematical passages it uses and the source statements before consulting the prior dependency findings.
This is a mathematical proof review without proof-assistant verification.
It makes no adoption decision and covers no successor or Task completion.

### Objects and scope (lines 10–74 and 208–209)

Write \(a=2^t\) and \(n=2^m\), so \(t\ge2,\ m\ge3,\ 2d<n\).
The [total logarithmic measure](../literature/Den09/Yin_U001.md#mahler-measure) uses natural logarithms and no degree divisor.
If one root were torsion, irreducibility would put every root on the unit circle, contradicting positivity.
No power of a root can therefore equal a signed grid point or its inverse.
All evaluations of \(F_j\) used here are nonzero.
The elementary symmetric polynomials in the powered roots are integral polynomials in the original coefficients, even after collisions.
Inversion preserves this multiset and \((-1)^d\prod_\beta\beta^j=1\), giving the stated reciprocal identity.
The factors \(z^{-d}\) cancel in \(u\) under inversion and the signs from \((-z)^{-d}\) agree since \(d\) is even.
Thus \(u,x\in K^\times\), and direct substitution gives \(T(-z)=1/T(z)\), \(x=(\tau u)/u\) and \(\tau x=x^{-1}\).

The [v33 exterior sums](../../claims/Yin_C_G0917_v33.md#statement) in (1) supply the data for its interpolation (13).
The [v32 products](../../claims/Yin_C_G0917_v32.md#statement) have exactly the indicated order of signs.
These are comparisons only.
Line 25 describes the degree-preserving application in v32 and [v22](../../claims/Yin_C_G0917_v22.md#criterion).
Writing \(\rho=\max_\beta|\beta|>1\), a base of largest modulus \(\rho^{2a}>\rho^a>1\) survives there because an opposite base at \(2a\) would give a collision at \(4a\).
Excluding all collisions is sufficient and is stronger than necessary for nonvanishing itself.
For example \(P(Z)=Z^4-4Z^2+1\) has root \((\sqrt6+\sqrt2)/2\) whose sum and difference with its inverse generate \(\mathbb Q(\sqrt6,\sqrt2)\), proving degree four.
All four roots are real, with opposite pairs colliding at even powers.
All powered bases at \(a,2a\) are positive, so a maximal base at \(2a\) still survives against the negated bases, smaller powers and torsion factors.
This qualification affects no grid assertion, even if \(X=Y\).

### Field, signs and units (lines 76–106)

The translate \((1+Z)^n+1\) reduces to \(Z^n\) modulo two and has constant term two.
At any prime over two, \(\pi=\zeta-1\) has positive valuation by this reduction.
In the translated equation the interior terms have valuation strictly above one, forcing \(n v_2(\pi)=1\).
Thus the ramification index is at least \(n\), already the upper bound on the degree.
Equality gives degree \(n\), one prime and residue field \(\mathbb F_2\).
Equivalently the product of \(1-\zeta^b\) for the odd classes is two, with the geometric sum for each positive odd \(b\) reducing to one.

The odd powers are exactly the roots and automorphic images.
Conjugation has fixed field \(K\) by the quadratic equation for the nonreal \(\zeta\), so \([K:\mathbb Q]=n/2\) and the embeddings are real.
The derivative \(nZ^{n-1}\) gives absolute discriminant \(n^n\) for the power basis, excluding odd index factors by the square of the index.
For a nonzero sum of \(q_j\pi^j\), \(q_j\in\mathbb Q_2,\ 0\le j<n\), the nonzero terms have distinct valuation fractions \(j/n\).
An integral sum forces every \(v_2(q_j)\ge0\), since a negative integral valuation plus \(j/n\) is negative.
Translation is unitriangular, excluding two from the index as well.
Hence \(\mathcal O_L=\mathbb Z[\zeta]\) and the separable reductions at odd primes give no odd ramification.
Multiplicativity of ramification indices in the tower gives total ramification at two in \(K\) and no other finite ramification.

Starting with \(v_2(5-1)=2\), each squaring adds one because the other factor is two modulo four.
Hence the order modulo \(2n\) is \(2^{m-1}=2r\), the number of classes equal to one modulo four, with exactly one representative per sign pair.
At \(r=2^{m-2}\) the valuation of \(5^r-1\) is \(m\), so \(5^r\equiv1+n\bmod 2n\) and \(s^r=\tau\).

Conjugation negates both \(i\) and \((1+\zeta^j)/(1-\zeta^j)\), while \(\tau\) fixes \(i=\zeta^{n/2}\) since \(n/2\) is even.
The factors \(1-\zeta^j\) and \(1-\zeta^{j+n}\) both have norm two and generate the same prime.
Thus \(w_j=i(1-\zeta^{j+n})/(1-\zeta^j)\) is a unit in \(L\) lying in \(K\), with inverse integral there too.
For the usual circular units \(\epsilon_b=\zeta^{(1-b)/2}(1-\zeta^b)/(1-\zeta)\), including \(\epsilon_1=1\), direct division gives \(w_j=-\epsilon_{n-j}/\epsilon_j\).
Both indices are odd and below \(n\).
The identities \(w_{-j}=-w_j,\ w_{j+n}=-w_j^{-1}\) reduce every odd class to \(I_n\) up to sign and inversion.
An automorphism of odd exponent \(b\) sends \(w_j\) to \(i^{b-1}w_{bj}\), with \(i^{b-1}=\pm1\).
This gives stability of \(W_n\), \(\tau w_j=-w_j^{-1}\) and equality of all finite valuations of \(x,y\) whenever \(x/y\in W_n\).

### Exact powers inside the subgroup (lines 108–147)

On \(V=W_n/W_n^2\), characteristic two gives \(N^r=s^r-1\).
Thus \(N^r[w_1]=[-w_1^{-2}]=[-1]\ne0\) by reality, and the next iterate vanishes.
Multiplying any nonempty sum of iterates through \(r\) by \(N^{r-j}\), where \(j\) is its smallest index, leaves \([-1]\).
This proves independence, exhausts the \(r+1\) generator bound and puts \([-1]\) in every nonzero \(s\)-stable subspace.

Reduction to unit square classes modulo \(4\mathcal O\) is well defined and equivariant because the dyadic prime is unique.
If \([-1]\) vanished under reduction, a lift \(c\in\mathcal O\) of the square root would satisfy \(c^2\equiv-1\bmod4\).
Conjugation extends continuously to \(L_2\) and fixes the completed \(K_2\) pointwise.
The polynomial with roots \((c\pm i)/2\) has coefficients \(1,-c,(c^2+1)/4\) in \(\mathcal O\), making both roots integral.
Conjugation must give them the same residue in \(\mathbb F_2\), impossible since their difference \(i\) is a unit.
The kernel is zero.
In particular \(v\equiv1\bmod4\) gives an actual square \(b^2=v\) in \(W_n\).

For \(k>1\), the two valuations of \(b\pm1\) sum to at least \(k+1\) and have minimum at most one by subtraction.
Their maximum is at least \(k\), allowing a sign change inside \(W_n\) without changing \(v\).
The case \(b=\pm1\) gives \(v=1\) directly.
Applying the preceding induction level to the signed root and squaring gives exactly (4).
This argument needs neither a description of all units nor a class number or signature theorem.

### Congruence and the local extension (lines 149–171)

For the integral input take the companion matrix \(A\) of \(P\).
The full polynomial \(F_j=\det(I-zA^j)\) reverses the characteristic polynomial with all multiplicities.
In [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) the prime is two and the exponent parameter is \(t+1\), giving precisely \(F_{2a}\equiv F_a\bmod 2^{t+1}\).
This checks [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) without importing its determinant hypotheses.
The [matrix proof](../../claims/Yin_C_G0345_v206.md#congruence) also works because all proper periods divide half the dyadic length, all remaining based walks occur in full orbits and exterior-power traces give the signed coefficients.

For [C911 (3)](../../claims/Yin_C_G0911_v1.md#digits) and the [coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits), write \(F_j=\sum_h f_h z^h\).
In \(F_j(z)F_j(-z)=F_{2j}(z^2)\), the coefficient at \(2h\) is
\[
 (-1)^h f_h^2+2\sum_{\ell<h}(-1)^\ell f_\ell f_{2h-\ell},
\]
with indices starting at zero and absent coefficients zero.
Over \(\mathbb Z_{(2)}\) this map fixes residues in \(\mathbb F_2\).
A change by \(2^q\) times a vector, \(q\ge1\), changes each square by a multiple of \(2^{q+1}\) and gains the same precision in the paired terms.
The comparison of \(F_1,F_2\) and \(t\) more iterations give the claimed \(2a\) divisibility.

Substituting \(F_a=F_{2a}+2aU\) gives the displayed difference with the indicated sign.
Negation fixes the argument modulo two, giving \(4a\mid X-Y\) coefficientwise.
After translation of a primitive polynomial of degree \(D<n\), the first odd coefficient at index \(h\) has term valuation \(h/n<1\).
Earlier terms have valuation at least one, later terms strictly exceed \(h/n\), and the invertible translation ensures such an \(h\) exists.
For \(Y(0)=1\) this yields \(v_2(Y(\zeta))\le2d/n\) and
\[
 v_2(x-1)\ge t+2-2d/n>t+1
\]
with infinity allowed.
No unit assumption on \(Y(\zeta)\) or oddness of \(P(1)\) enters.
With a full root multiset, reciprocity, the same monic and endpoint conditions and the exclusion of torsion roots, every step for (1) and (3) survives over \(\mathbb Z_{(2)}\), including repeated roots.

### Both cost directions and the parity test (lines 173–206)

The zero list and \(y=x\) witness nonemptiness.
For admissible \(y\), both \(x,y\) are dyadic units congruent to one modulo \(2a\), hence so is \(x/y\).
Apply (4) with \(k=t\) to \(x/y\).
Writing its root as \(\gamma=\pm\prod w_j^{-c_j}\) gives \(y=x/\gamma^a\), so the coefficient of \(L_j\) in the scaled logarithm is \(+c_j\).
The sign and the image of \(i\) have absolute value one.
Every grid point is primitive of order \(2n\), as is its \(j\)-th power for odd \(j\).
There are no singular samples, and the two conjugate extensions of each real embedding give identical values.
This proves exact equality of the two costs with the stated means.
Also \(\gamma\,\tau(\gamma)=\pm1\), so \(y\,\tau(y)=1\) since \(a\) is even.

For the converse, \(v_2(1-\zeta^2)=2/n\) by the two conjugate factors.
For \(u=\zeta^j,\ v=\zeta^\ell\), both \(u-v\) and \(1-uv\) have valuation at least \(2/n\) by evenness of \(j-\ell,j+\ell\), including zero factors.
The numerator in the difference of \(u/(1-u)^2\) and \(v/(1-v)^2\) is \((u-v)(1-uv)\), and the denominator has valuation \(4/n\).
Since \(w_j^2=-1-4u/(1-u)^2\), the squares differ by a multiple of four.
Division by the unit \(w_\ell^2\) preserves the congruence.
Moreover \(v_2(w_1^2+1)=2-2/n>1\), hence \(v_2(w_1^2-1)=1\) and \(v_2(w_1^4-1)=3-2/n>2\).

An even exponent sum leaves only ratios, a power of \(w_1^2\) and possibly a sign.
Their squares are one modulo four, including for negative powers.
Each of the next \(t-1\) squarings gains a digit, giving \(\gamma^a\equiv1\bmod 2a\).
As a check on the converse of (4), for \(t\ge2\) one has
\[
 v_2(w_1^{2^t}-1)=t+1-2/n.
\]
Indeed, once the difference from one has valuation above one, the sum with one has valuation exactly one.
An odd-sum product differs from \(w_1\) by an even-sum factor, so its \(a\)-th power has this same deficient depth.
For \(k=1\) the square already fails modulo four.
Thus an arbitrary exact power need not meet the congruence, and one parity change always suffices.
With the resulting list, \(y=x/\gamma^a\) is admissible and realizes its cost exactly.

For either endpoint the increasing angular distances at ranks \(2b-1,2b\) are \((2b-1)\pi/n\).
At rank \(h\) the chord is therefore between \(h/n\) and two by \(2\sin(\theta/2)\ge2\theta/\pi\) on \([0,\pi]\).
The mean square of either logarithm is bounded by
\[
 \frac1n\sum_{h=1}^n(1+\log(n/h))^2
 \le\int_0^1(1-\log u)^2\,du=5.
\]
The triangle inequality gives \(\|L_1\|_{2,n}\le2\sqrt5\), uniformly even for \(n=8\).
Changing \(c_1\) by one costs at most this much.
Taking infima needs no minimizer and gives both inequalities of (3).

### Source checks and limits

I checked the cited MP10 statement in the journal-layout copy and the local proofs above.
I read Den09, arXiv:0905.0604v1, §1, pp. 1–2 for the integral convention alone.
The [normalized-height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) does not affect the argument.
For the classical field assertions, v42 names Eisenstein and gives the field calculation without detailed source locators.
I checked the monic criterion in [Con26d, Theorem 4.1, pp. 3–4](../literature/Con26d/Yin_U001.md#con26d-u001) and the matching statements in J. S. Milne, *Algebraic Number Theory*, v3.08, [Proposition 3.53, p. 66](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=68) and [Proposition 6.2, p. 96](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=98), with prime two and conductor \(2n\).
These supply attribution for the independently checked calculations.
Milne's notes lack a corresponding entry in the local bibliography and their registration lies outside this review.

I checked [DDK19, §3, (1), p. 287](../../literature/pdf/DDK19.pdf#page=4) for the prime-power generator convention and [Proposition 3 and the next paragraph, p. 291](../../literature/pdf/DDK19.pdf#page=8) for the comparison with Weber's theorem.
The latter concerns archimedean signatures and mentions representations of a two-group over \(\mathbb F_2\).
It supplies no dyadic square test.
The [existing DDK19 unit](../literature/DDK19/Yin_U001.md#sine-signatures) treats odd conductor and was not extended to this case.
The cited passages match their uses.
I did not audit the original external proofs or conduct a priority search.

After the direct checks I compared the corresponding passages in [R1544](Yin_R_G1544_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) and [R562 v1967](Yin_R_G0562_v1967.md#finding) for integral powering, and [R1522](Yin_R_G1522_v1.md#finding), [R1551](Yin_R_G1551_v1.md#finding) and [R1552](Yin_R_G1552_v1.md#finding) for the surrounding determinant and interpolation conventions.
No prior verdict substitutes for a step here.
In particular the argument uses no analytic determinant bound or limit theorem and has no dependence on a later grid application.

The coset condition has real content even with the finite valuations and congruence prescribed.
For example \(\epsilon_3=1+\zeta+\zeta^{-1}\) is a unit by the same norm calculation and \(\epsilon_3\,\tau(\epsilon_3)=1-4\cos^2(\pi/n)<-1\).
Some positive power is one modulo \(2a\) by finiteness of the residue ring, but no positive power belongs to \(W_n\), whose relative norms are signs.
Multiplying \(x\) by such a congruent power preserves all finite valuations and the congruence but takes it outside the specified coset.

The comparison transfers bounds between two infima on the same orbit and supplies no uniform bound on either by itself.
It gives no answer to [Yin's G0001 contract](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) or the [common unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v42 statement](../../claims/Yin_C_G0917_v42.md#statement) | All hypotheses, powered lists, reciprocal and relative identities, (1)–(3), both exact cost assertions and the application qualification at line 25. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Degree, integral basis, discriminant, finite ramification, embeddings, cyclic action, circular units and signs. |
| [Finding](#finding) | [C917 v42 powers](../../claims/Yin_C_G0917_v42.md#powers) | All of (4), module argument, local injectivity, signed induction and direction of implication. |
| [Finding](#finding) | [C917 v42 congruence](../../claims/Yin_C_G0917_v42.md#congruence) | Full powering, rotation, primitive evaluation, denominator loss and the entire local coefficient extension of (1) and (3). |
| [Finding](#finding) | [C917 v42 comparison](../../claims/Yin_C_G0917_v42.md#comparison) | Both constructions, local parity, exact normalization, absolute constant, infima and uniformity limits. |
| [Finding](#finding) | [C917 v25 mixed powers](../../claims/Yin_C_G0917_v25.md#mixed) | Equation (16) with prime two and exponent input \(a\), including collisions and reversal. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at two on the full polynomial and its coefficient proof. |
| [Finding](#finding) | [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | First digit and gain of one digit under squaring, without simple residue roots. |
| [Finding](#finding) | [C345 v206 matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 specialization and trace argument at two for characteristic coefficients. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure only. |
| [Finding](#finding) | [Con26d criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein attribution for the translate only. |
| [Finding](#finding) | [C917 v32 products](../../claims/Yin_C_G0917_v32.md#statement) | Comparison of signs and scope of the nonvanishing hypothesis only. |
| [Finding](#finding) | [C917 v22 determinant](../../claims/Yin_C_G0917_v22.md#criterion) | Meaning of the degree-preserving application only. |
| [Finding](#finding) | [C917 v33 data](../../claims/Yin_C_G0917_v33.md#statement) | Identification of the signed exterior sums only. |
| [Finding](#finding) | [C917 v33 interpolation](../../claims/Yin_C_G0917_v33.md#interpolation) | Use of those sums in (13) for comparison only. |
