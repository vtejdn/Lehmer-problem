---
author: Yin
---

# Reconstruction of signed cyclic determinants from consecutive local tests

## Finding

I found no mathematical gap in the full argument of C931 v9 at SHA-256 `BFB9AFA2BC8ED9CA2CA712C0B3A15CA89BE1D2122A0E576032489198D5C3F697`.
The strict threshold gives one integral reciprocal polynomial for the entire tail, with the stated unique periodic correction.
The example at equality defeats even eventual rational linear recurrence.
The application proves a gap equivalence and leaves the existence of the gap open.

I reviewed this working file at 2027-01-01T05:35 UTC as an isolated Codex reviewer for Sheng Yin, with no role in developing the proof.
I read the statement, argument and necessary mathematical inputs first, withholding assessment histories and prior review conclusions until I had formed my findings.
I then compared the relevant fixed decisions, review passages and local source inspections with those uses.
I used no proposer dialogue or defense.
This intermediate review makes no Claim or Task decision.

### From variable windows to an integral recurrence

Frobenius permutes the entries, so each local product lies in the prime field.
Eventual nonvanishing over the integers gives \(\gamma\ge0\), hence \(\sigma>0\).
For \(D=2^d\), the rank bound counts all \(D\) subsets before grouping, even when some coefficients vanish in small characteristic.
For each common prime choose original rows whose reductions form a basis and subtract integral lifts of the corresponding combinations from the other rows.
At least \(r-D\) rows then have every entry divisible by that prime.
The resulting prime powers multiply by coprimality.
Every permutation in the determinant has total index \(rm+r(r-1)\).
Fixing \(\gamma<\beta<\sigma\) and then \(r>D\sigma/(\sigma-\beta)\) makes the lower exponential rate on any infinite nonzero subsequence strictly exceed the upper one.
Only the fixed window \(2r-1\) is needed here.

In (6) the middle block starts at index \(m+2\), and the two off-diagonal border signs cancel.
The perturbation proves the bordering identity for minors of the perturbed matrix before specialization restores the Hankel translates.
The empty middle block gives the same formula for \(l=1\).
On the tail where \(H_{l+1}=0\), a zero of \(H_l\) forces the next value to vanish, contradicting minimality by induction or eventual nonvanishing of \(B_m\) when \(l=1\).
The common rows at adjacent starts have determinant \(H_l(m+1)\), so the rational last-column relation is unique and persists.
The last \(l\) columns on the first \(l\) rows have this same determinant, forcing a nonzero coefficient on the first column of the relation.
For \(B_{m+l}=\sum_{i=0}^{l-1}c_i B_{m+i}\), the shift on \((B_m,\ldots,B_{m+l-1})^{\mathsf T}\) has characteristic polynomial \(X^l-\sum_{i=0}^{l-1}c_iX^i\).
The tail states span a full lattice by \(H_l(m_0)\ne0\).
Their forward images lie in it, which suffices for an integral matrix in a lattice basis and hence for \(f\in\mathbb Z[X]\).
Surjectivity on this lattice is unnecessary.

### A single lift and the splitting obstruction

For the window of length \(l+D\), the sum of the logarithms of the common primes tends to infinity by (2).
Thus infinitely many distinct primes remain after removing \(p\le D\) and the divisors of \(f(0)H_l(m_0)\).
For each one, the difference sequence is killed on the tail by \(ff_p^*\), with degree \(l+e\le l+D\) and both end coefficients nonzero.
A zero block therefore extends forward and backward to the same \(m_0\) even if its original start depends on the prime.
Rank at \(m_0\) gives \(e\ge l\).
Applying \(f\) to the local sequence gives a Vandermonde system on the distinct \(z_j\) with weights equal to their multiplicities times \(z_j^{m_0}\).
All weights survive since the multiplicities lie between \(1\) and \(D<p\).
This gives \(e\le l\), equality in (7) by monicity and a nonzero discriminant over \(\mathbb Q\).

The inclusion \(\mathbb Z\subset\mathcal O_K\) is injective and integral, so lying over gives a prime above each selected \(p\).
Its residue field embeds in \(\overline{\mathbb F}_p\) by algebraicity.
The roots of \(f\) are integral by monicity and reduce bijectively to the distinct products by (7).
There are finitely many maps from the labelled subsets to these roots and finitely many permutations pairing the entries with their inverses.
Fixing both on an infinite subsequence retains the empty product, every collision and all repeated singletons.
Each identity in (8), with inverses cleared, holds because a nonzero integral difference would force infinitely many prime divisors of the constant coefficient of its minimal polynomial.
The paired singletons are units and surjectivity makes every root of \(f\) a unit.
For each fixed \(m\ge m_0\) propagation supplies the same infinite set of primes for (9).
Thus the label multiplicities are positive and sum to \(D\).
An entry of even order \(2s\) would force a zero at every odd multiple of \(s\).

With the extra primewise tail hypothesis, every sufficiently large split prime admits the required block.
Equation (7) already places all singletons in \(\mathbb F_p^\times\) there, independently of the subsequence used to lift.
For \(x=y^h\) this gives \(y^{h(p-1)}=1\).
The field and the exceptional primes may depend on the data.

### Descent, torsion and growth

A consecutive Vandermonde system on the union of the distinct nonzero bases detects equality of finite power sums even on a tail.
The rational quotient by the span of relations kills precisely torsion, by clearing denominators.
Avoiding finitely many hyperplanes and clearing the functional's denominators gives the required integral grading.
Odd-order factors have inverses given by half the alternating sum in the proof.
After orienting each negative degree, the entire lowest component is a unit, including its monomial.
Removing it exposes the least positive degree, whose basis coefficients count exactly the individual factors of that degree.
A positive-degree binomial preserves the lowest component of every nonzero finite sum, so cancellation is injective even if the group contains even torsion.
Iteration also detects an empty list.
Inversion doubles each oriented multiplicity, since an infinite-order element differs from its inverse.
Applying this comparison to each Galois conjugate in the splitting field fixes the non-torsion multiset because the \(B_m\) are rational.
The coefficients of \(P\) are then rational algebraic integers, and each inverse pair gives a monic reciprocal quadratic with constant term one.

The polynomial product in (3) is a nonzero rational algebraic integer by symmetry and absence of torsion roots.
The torsion quotient is therefore rational.
For odd order \(r>1\), multiplying the proposed inverse by \(1+z\) gives \(\sum_{j=0}^{r}z^j=1\).
The factors with \(y_i^m\ne1\) thus have a rational unit as product, positive by inverse pairing, so this product is one.
The other entries contribute exactly two each.
Any order in the multiset contributes at arbitrarily large multiples, so an odd tail would force this multiset to be empty.
In fact, for \(d\ge1\) the lifted units reduce at a prime above two to elements of finite order, so common multiples force even terms.

For alternative decompositions take one common period and adjoin its primitive root of unity to the group.
The Fourier expansions of a positive periodic multiplier and its reciprocal multiply to the identity by the same injectivity of power sums.
Both have degree zero, so division by the lowest component removes the multiplier even for a proposed decomposition with no chosen torsion labels.
This recovers the non-torsion polynomial uniquely.
Equality of the remaining powers of two gives equality of the periodic counts on every residue class.
Subtracting the already recovered counts at proper divisors gives the multiplicity at each integer, including one.

For \(R=\max_j|\xi_j|\), the triangle inequality gives \(|B_m|\le D R^m\).
The fixed inverse Vandermonde matrix gives \(R^m\le C\max_{0\le i<l}|B_{m+i}|\) for a fixed \(C\), since a coefficient at maximum modulus is positive.
A bounded shift leaves the upper exponential rate unchanged, so cancellations cannot lower the limsup.
Selecting exactly the expanding entries attains the largest subset modulus.
The logarithm is the total measure of \(P\), including the empty polynomial product \(P=1\).
At rate zero inversion forces all entry moduli to be one.
The bounded integral states repeat and determinism gives a period on a tail.
Subtracting the corresponding translate in (9) forces every base to have that period by Vandermonde invertibility.
This leaves only the periodic powers of two.

### Equality and the unrestricted application

The trivial extension in the counting formula gives \(\pi(x)\sim x/\log x\).
The primes below \(x^{1-\varepsilon}\) are negligible in this count for fixed \(0<\varepsilon<1\), giving the stated logarithmic prime sum by squeezing.
A fixed finite Galois extension \(K/\mathbb Q\) gives split density \(1/[K:\mathbb Q]\) by the identity class.
These uses require no uniformity across fields.

At every odd prime the \(p+1\) distinct roots include at most two in the prime field and Frobenius acts by inversion.
The chosen pair at each odd prime and the pair \((1,1)\) at two satisfy both symmetries.
The interval of length \(M_m\) contains exactly one representative of the simultaneous residue class even for \(M_m=1\).
Thus the logarithms differ from the prime sum by less than \(\log 2\).
Every prime is tested eventually, and every odd prime violates the singleton conclusion.
A hypothetical rational recurrence gives a nonzero integral annihilator after clearing denominators.
Outside finitely many primes its leading coefficient survives and all roots reduce in the prime field at split primes of its splitting field.
The three distinct bases \(1,x_p,x_p^{-1}\) have weights \(2,1,1\) for \(p>4\).
The tail equations force the annihilator to vanish at each base, even for an annihilator with repeated or zero roots.
This contradicts \(x_p\notin\mathbb F_p\).
The example tests congruences alone and imposes no control on extra prime factors.

For \(N=hm>d\) and monic \(Q\) of degree \(d\), exchanging the two root products gives
\[
\prod_{t^N=-1}Q(t)=(-1)^{Nd}\prod_{Q(\alpha)=0}(1+\alpha^N).
\]
For even \(h\) and torsion-free roots the sign is positive, real factors are positive and nonreal conjugate pairs contribute positive squared moduli.
For \(h=1\), the reciprocal example \(X^2+3X+1\) has one root below \(-1\) and the other in \((-1,0)\), so odd lengths have negative signed product.
Absolute values could change the congruence.
In v6 the finite supremum for a primitive polynomial is \(N^{-1}\log R\) under its price assumptions, with \(R\) the absolute determinant there.
Those assumptions play no role in reconstruction.
For each fixed positive integer \(h\), powering preserves both local symmetries with multiplicity.
The progression gives \(\gamma\le h\lambda<ch\), and the cutoff supplies every fixed window at rate \(ch\).
Reconstruction concerns the powered labels only.
The order obstruction follows at split primes, while dyadic lengths alone supply no consecutive windows on a tail.

For the converse reduction, the ceiling \(M\le2\) bounds every coefficient of a degree \(j\) competitor by \(2\binom ji\) at index \(j-i\), including its leading coefficient.
The constant two guarantees attainment among positive measures at bounded degree.
Failure of the gap forces infinitely many strict drops tending to zero.
Below \(\log 2\) both content and absolute leading coefficient are one.
Removing a zero root would preserve measure in lower degree, so the constant coefficient is nonzero and has modulus at most \(M<2\).
Additivity and nonnegativity force irreducibility at a strict drop.
After sign normalization, Smyth's strict bound applies below \(\log\theta_0\) to a root other than zero or one.
This gives reciprocity, and irreducibility with positive measure excludes every torsion root.
At every prime the reduced roots are nonzero and satisfy both symmetries.
At every positive length the product is a nonzero integer by symmetry and absence of torsion, and its reduction gives (1) even when that residue vanishes.
Raising all roots to any fixed positive power \(h\) multiplies the sum of positive logarithms by \(h\) when repetitions are retained.
The same subset and Vandermonde calculation therefore gives that exponent even with collisions.
Taking \(h=2\) ensures positivity without a degree-preservation assumption.
In the other direction, a sequence of positive exponents tending to zero is eventually below one, where the primes through \(m\) suffice.
Each member has its own fixed finite \(d\), so the proof requires no common order of recurrence or common starting length.

### Source scope

I found the local source evidence adequate for these uses.
I accepted the recorded fixed-field counting theorem, lying over, centered Jensen formula and strict Smyth bound at the scopes below without a fresh audit of the original proofs.
The probability integral uses natural logarithms, and Jensen's interior correction after removing zero roots retains \(\log|a_d|\) and allows integrable boundary zeros.
The record reduction uses no normalized height.
The two Hillar references identify methods, with the positive signs, tail recurrence and torsion argument checked here directly.
The Perelli and Zannier comparison supplies no premise.
The v6 and v35 mathematical bodies before their assessment appends match the digests in the cited reviews.
My use of those reviews is confined to the indicated interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v9 context](../../claims/Yin_C_G0931_v9.md#origin) | I distinguished the conditional price motivation and the credited methods from the hypotheses of reconstruction. |
| [Finding](#finding) | [C931 v9 statement](../../claims/Yin_C_G0931_v9.md#statement) | I checked (1) through (4), variable windows, multiplicities, uniqueness, the split-prime quantifiers and sharpness. |
| [Finding](#finding) | [Consecutive determinants](../../claims/Yin_C_G0931_v9.md#rank) | I checked the rank, prime powers, fixed choice of size, growth comparison and prime cutoff. |
| [Finding](#finding) | [Tail recurrence](../../claims/Yin_C_G0931_v9.md#recurrence) | I checked (6), minimality, overlapping rows, both end coefficients and the integral characteristic polynomial. |
| [Finding](#finding) | [Common lift](../../claims/Yin_C_G0931_v9.md#lifting) | I checked propagation, (7) through (9), repeated labels, units and the separate argument for every eligible split prime. |
| [Finding](#finding) | [Rigidity](../../claims/Yin_C_G0931_v9.md#rigidity) | I checked the grading, cancellation with torsion, orientation, multiplicities and Galois descent. |
| [Finding](#finding) | [Growth and periodicity](../../claims/Yin_C_G0931_v9.md#growth) | I checked the rational unit, periodic inverse, uniqueness, (10), odd tails and zero growth. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0931_v9.md#threshold) | I checked the local pairs, integer intervals, exact exponent and failure of every eventual rational recurrence. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0931_v9.md#application) | I checked the signed grid, progression, order obstruction, both gap implications and positivity by squaring. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the equivalence with the full polynomial domain and total measure only. |
| [Finding](#finding) | [C931 v6 statement](../../claims/Yin_C_G0931_v6.md#statement) | I checked the negative grid, degree restriction, nonvanishing, content and the use of (3) and (4) under the stated assumptions. |
| [Finding](#finding) | [C931 v6 determinant](../../claims/Yin_C_G0931_v6.md#coordinates) | I checked the determinant of integral multiplication against the product over the grid. |
| [Finding](#finding) | [C931 v6 finite sum](../../claims/Yin_C_G0931_v6.md#controls) | I checked the finite sum of (3) for primitive input under the v6 hypotheses. |
| [Finding](#finding) | [C931 v6 decision](../../claims/Yin_C_G0931_v6.md#decision-rational-signed-grid-precision) | I checked the adopted price assumptions and the scope of the finite supremum. |
| [Finding](#finding) | [R3172](Yin_R_G3172_v1.md#finding) | I compared the v6 body digest and the reviewed determinant and finite supremum. |
| [Finding](#finding) | [R3173](Yin_R_G3173_v1.md#finding) | I checked the matching v6 digest, signed action and content correction. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the selection in (9) through irreducibility and reciprocity for shrinking records. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked adoption of the strict record reduction and its theorem input. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the v35 body digest and the review of attainment, strict drops and reciprocity. |
| [Finding](#finding) | [HL04 method](../literature/HL04/readme.md#recurrence) | I checked the recorded arXiv v4 Theorem 1.8, (2.8) and (4.1) conventions for consecutive determinants and signed subset products. |
| [Finding](#finding) | [Hil05 method](../literature/Hil05/readme.md#factors) | I checked the author manuscript comparison with Lemmas 2.6 through 2.8 for grading and the distinction between the two binomial signs. |
| [Finding](#finding) | [KW22 counting](../literature/KW22/Yin_U001.md#kw22-u001) | I used the author edition, Section 1, first display on page 1, for the trivial extension and the identity class in each fixed splitting field. |
| [Finding](#finding) | [The26b lying over](../literature/The26b/Yin_U002.md#the26b-u002) | I used Stacks Tag 00GQ as inspected on 15 October 2026 for the integral inclusion of the integers in the splitting field integer ring. |
| [Finding](#finding) | [The26b hypotheses](../literature/The26b/Yin_U002.md#statement-and-accepted-use) | I checked injectivity and integrality and allowed arbitrary residue degree. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm from the v1 preprint, Section 1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, multiplicities and removal of zero roots. |
| [Finding](#finding) | [Hay59 boundary](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, Section 1.2, (1.2) and the boundary argument on pages 3 and 4. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope of the published 1971 proof on pages 169 through 175. |
| [Finding](#finding) | [Smy71 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the coefficient lemma endpoint qualification and its absence from the strict theorem application. |
