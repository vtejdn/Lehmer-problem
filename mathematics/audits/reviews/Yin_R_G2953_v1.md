---
author: Yin
---

# Projective coefficient fields after changing the orders at record roots

## Finding

I find the complete implication (1)–(10) of C904 v340 valid on the stated tail of shrinking strict records.
The constants can be chosen independently of the multiplicities, the presentation, the auxiliary field and the numerator span.
The example in (5) attains the leading term of the lower bound for the logarithmic degree over the solvable base.
The result allows that degree to grow and leaves the existence of shrinking records unresolved.

At 2026-12-30T19:40 UTC I performed this independent mathematical review for Sheng Yin in a fresh isolated agent context.
I had no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0904_v340.md` with SHA-256 `75311D4B5C5B4B0297BA8E7959A2D4E32DD4FA472073818756832A5C115A07E0`.
The delegation identified earlier adoptions and the research context.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories and selectors excluded.
I then checked the relevant fixed decisions, review bindings, source evidence and context at the interfaces below.
No proposer dialogue or defense entered the review.
This finding covers the intermediate implication only and makes no Task decision.

### Record input and coefficient field

Finiteness at bounded degree and bounded measure forces \(d\to\infty\).
Strict decrease rules out a lower-degree factor of positive measure, and the small measure forces leading and constant coefficients of absolute value one after removing the possibility of a zero root.
Smyth's strict threshold gives reciprocity on this tail, with no fixed points of inversion.
For \(k\ge1\), \(K=\mathbb Q(\alpha)\) and \(K'=\mathbb Q(\alpha^k)\), the absolute values agree within each fiber above an embedding of \(K'\).
Thus the measure of the relative norm is \(\mu/[K':\mathbb Q(N_{K/K'}\alpha)]>0\), contradicting strict decrease if \(K'\ne K\).
Distinct roots therefore have nontorsion quotient and the compressed labels are exactly the inverse pairs.
The unrestricted block estimate at \(\mu\le1\) gives \(u\ll(\log(3d))^{36}\), so \(b=d/(2u)\ge d^{2/3}\) eventually.
The partition is invariant under the full Galois group.
The supported pure cycles act on both halves in parallel.
In the inversion case a fourth power localizes the lift and the available even flips remove its remaining signs.
In the oriented case the canonical choices give the pure cycles on the two halves.
These generators yield precisely the orbits used in \(W\).

Write the rational function \(A\) uniquely as \(aU/V\) with \(a\ne0\) and \(U,V\) coprime monic polynomials.
Clearing Laurent powers and canceling common factors gives this form even with negative orders, complete cancellation or a constant entry.
The two lists of normalized coefficients generate a finite field extension of \(\mathbb Q\).
For an automorphism \(\tau\), equality of \(A^\tau\) with a scalar multiple of \(A\) forces \(U^\tau=U\) and \(V^\tau=V\) by uniqueness, and these two equalities suffice.
In particular the scalar \(a\) need not be fixed.
For the restriction \(g\) of such a lift to \(L\), the identity in the rational function field is
\[
 \frac{f^{\sigma\tau}}{f^\sigma}
   =\sigma(\tau(a)/a)
      \prod_{\alpha\in\Omega}(X-\sigma\alpha)^{m_\alpha-m_{g^{-1}\alpha}} .
\]
This follows by reindexing the transformed product and requires no agreement between the prescribed integers and the actual orders of \(f\).

### Uniform angular estimate

For distinct roots the quotient has degree \(r\ge b-1\).
An inverse pair gives \(\alpha^2\) of degree \(d\), and otherwise the pure permutations fixing the second root give at least \(b-1\) choices for the first.
Every conjugate of the quotient occurs equally often.
The rational-base bound of v271 gives a squared phase mean at most \(12\mu/d+3\log(2r)/r=o(1)\) uniformly, since \(\log(2r)/r\) decreases in this range.
Only frequency one of the degree argument in v336 is needed.
The absolute norm one identity gives \(\mathbb E_\sigma\bigl|\log|\sigma\alpha|\bigr|=2\mu/d\).
Reflection therefore costs at most \(4\mu/d\) in each pair mean, and the diagonal differs from one by at most \(4\mu/d\).
In any six-coordinate restriction each row has at most five off-diagonal terms, so the least eigenvalue is eventually at least \(1/2\).
Cauchy–Schwarz gives the pointwise upper bound in (8).

For each half the ordered sum of squared differences is \(2b\) times its squared deviation sum.
The expected total change from disjoint triples is consequently \(6\lfloor b/3\rfloor W_0/(b-1)\ge W_0\).
Using the same permutation on both halves preserves this calculation by linearity.
In the oriented case this covers all of \(W\).
With flips the extra variance per block is \(b(\bar a-\bar b)^2/2\le\sum_i(a_i-b_i)^2/2\).
Leaving out the least costly label for odd \(b\) retains at least \(1-1/b\) of the latter sum of squares, and flipping doubles the retained sum.
Taking the larger of the two totals gives \(M_0\ge W/2\) in (9) while keeping supports disjoint and of size at most six.

For \(W>0\) and fixed \(\sigma\), put \(t_j=T_\sigma(v_j)\) and \(B_\sigma=\sum_j|t_j|^2\).
Complementary subsets cancel the common offset on subtraction, giving half the mean modulus of the random sign sum as a lower bound.
Its second moment is \(B_\sigma\) and its fourth is
\[
 2B_\sigma^2+\left|\sum_j t_j^2\right|^2-2\sum_j|t_j|^4\le3B_\sigma^2 .
\]
Hölder gives the first moment bound \(\sqrt{B_\sigma/3}\), also valid when \(B_\sigma=0\).
By (8), \(\mathbb E\sqrt{B_\sigma}\ge (M_0/2)/\sqrt{6M_0}\).
Each fixed product of the chosen permutations acts by right translation on the full embedding average.
This gives \(\mathbb E|T_\sigma(c)|\ge\sqrt{W(c)}/24\) in (7), with the zero variance case immediate.
The estimate uses no independence between the images of different roots and incurs no error growing with the number of changes.

### Heights and restriction of automorphisms

For each Laurent entry, shifting exponents to make its constant term nonzero preserves the circle modulus and all finite coefficient maxima.
The root formula bounds its mean logarithmic integral below by the embedding mean of the log modulus of its leading coefficient.
Each finite maximum dominates the modulus of that coefficient.
The product formula follows here by equating the absolute norm of a nonzero coefficient with the norm of its principal fractional ideal.
Extension replicates the embeddings uniformly, and the sum of the ramification indices times residue degrees above each prime equals the extension degree.
This proves invariance of the joint height under field extension.
Subtracting the single-entry totals for \(G\) and \(F\) separately bounds the two mean positive parts by \(H\) each.
This proves (10) even for a presentation with common factors, since the isolated logarithmic singularities are integrable.

Finite solvable Galois extensions are directed under compositum, so \(E\) is a normal algebraic field extension.
A basis puts \(L\cap E\) inside a single finite solvable Galois extension.
The intersection is Galois over \(\mathbb Q\), hence its group is a solvable quotient.
Since the restriction image from \(LE/E\) has fixed field \(L\cap E\) inside \(L\), it contains the perfect subgroup \(J\).
Perfection follows from the pure alternating factors and the commutator of \((i\,j\,k)\) with the double flip at \(i,l\), which flips \(i,j\).
With \(U=EK_A\), the index of the smaller restriction image is
\[
 \frac{[LE:E]}{[LU:U]}=\frac{[U:E]}{[LU:LE]}\le B .
\]
Intersecting both groups with \(J\) injects the resulting coset set into the original one.
This proves the index estimate without normality of \(U/E\).

Choose a finite Galois extension \(N/\mathbb Q\) containing \(L\) and the coefficients, hence also the reduced data.
The extension \(EN/U\) is finite Galois as a splitting extension, so an automorphism of \(LU/U\) inducing \(g\in J_A\) extends to \(EN\) and preserves \(N\) by normality over \(\mathbb Q\).
Averaging over the embeddings of \(N\) now permits both right translation by this lift and uniform restriction to \(L\).
With the positive Fourier index convention of v334 the coefficient of \(\log|X-x|\) is \(-\overline{z(x)}/2\) at index one, including \(|x|=1\) by the square-summable radial limit.
The scalar in the ratio identity contributes zero.
The harmonic thus has modulus \(|T_\sigma(m-gm)|/2\), with mean at most \(4H\) by (10).
The vector \(m-gm\) sums to zero on every \(J\)-orbit.
Applying (7) proves (1), for example with \(C_0=192^2\).

### Index and counting

If \(B<b\), a nontrivial coset action of a pure \(A_b\) would embed it into a group of order at most \((b-1)!<b!/2\).
The commutator above then kills every double flip in the action, so \(J_A=J\).
Orbitwise averaging in (1) gives \(2W(m)\), proving (2).
For an indicator with \(s\) selected out of \(h\) roots the variance is \(s(h-s)/h\ge\min(s,h-s)/2\).
This gives the stated edit bound, and an integer squared displacement below one vanishes for each allowed element even without \(B<b\).

Each occupied label sent outside the occupied set contributes at least one distinct root of \(gS\setminus S\).
The size of this difference set is half that of the symmetric difference, so at least \(l=\lceil(q-C_0H^2/2)_+\rceil\) labels remain in the occupied set for \(g\in J_A\).
Independent alternating factors project uniformly onto the block actions, and a transposition inside the target or its complement corrects parity for subsets of every size.
For fixed \(l_i\) chosen labels per block the probability is the product of \(\binom{q_i}{l_i}/\binom b{l_i}\), bounded by \((q/b)^l\) factor by factor.
The empty selection contributes one when \(l=0\).
The union bound over at most \(2^q\) choices and \(1/B\le[J:J_A]^{-1}\) give (3), including \(q=b\).
When \(q\to\infty\), \(q=o(b)\) and \(H=o(\sqrt q)\), the lost fraction tends to zero and \(\log(b/q)\to\infty\), yielding (4).

### Integral presentation and attainment

For (6) integrality and the monic denominator give joint finite maxima one.
Each chosen root contributes \(\mu/d\) on average by transitivity, and each torsion factor has zero measure at every embedding.
The pointwise maximum of the two moduli equals \(|DC|\max(1,|f|)\) almost everywhere.
Since \(E\) contains all roots of unity, normalizing \(Y\) by a nonzero coefficient and reducing \(Y/C\) over the resulting field proves the upper bound for \(B\), including cancellations and Laurent shifts.

For \(n=2q\) the derivative is integral and nonzero at every selected simple root.
For \(Q=D^\sigma\), grouping the inside and outside fractions of \(zQ'/(nQ)\) as in v337 bounds the integral of its square-root modulus by \(1+2\sqrt2\le4\) at every embedding.
Specifically the inside terms are \(1/(1-x\bar z)\), and the outside terms are \(1-1/(1-z/x)\) on the unit circle.
For each nonempty group the normalized average of the fractions \(1/(1-av)\) with \(|a|\le1\) has real part at least \(1/2\) and value one at zero, so its principal square root has real part at least its modulus divided by \(\sqrt2\).
Circle means and Fatou's lemma give the bound for each group, and the outside group also contributes a constant of modulus at most one.
Jensen's inequality applied to one plus the square root gives \(H\le n\mu/d+\log n+2\log5=o(\sqrt q)\).
Thus (4) applies even to the projective field of \(D'\).
The coefficients of \(D\) determine \(D'\), and the full Galois orbit of \(D\) has at most \(u\binom bq\) elements by invariance of the partition.
Consequently \(\log B\le\log u+q\log(b/q)+q\).
Eventually \(q\le b/e\), so \(q\log(b/q)\ge\log b\) and \(\log u=O(\log\log d)=o(q\log(b/q))\).
The two bounds give (5) without requiring recovery of the constant coefficient of \(D\) from \(D'\).

### Source qualifications

I accepted the cited inputs at the editions and inspection depths documented in the local source records.
Den09 v1 supports the total root formula, and its flagged normalized-height sentence is avoided by using \(h(\alpha)=\mu/d\).
Hay59's electronic Theorem 1 display has defects, and the proof on printed pages 2–4 and centered formula (1.2) support the real log modulus and the treatment of boundary zeros.
BGH21 v5 supplies the valuation and height conventions used in the norm calculation.
The Smy71 record supports the strict reciprocity threshold with its coefficient lemma endpoint qualification outside the application.
The Mil22 note records statement checks for finite splitting fields in characteristic zero.
I checked the local deductions and applicability of these inputs without a new inspection of the original publications, a recursive proof audit of the earlier Claims or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Research setting](../../claims/Yin_C_G0904_v340.md#origin) | I checked the proposed use for signed subsets with unrestricted span. |
| [Finding](#finding) | [Coefficient field](../../claims/Yin_C_G0904_v340.md#statement) | I checked the reduced field, both actions, all integer vectors and (1)–(2). |
| [Finding](#finding) | [Small subsets](../../claims/Yin_C_G0904_v340.md#degree) | I checked the quantifiers, degree bounds and integral presentation in (3)–(6). |
| [Finding](#finding) | [Angular means](../../claims/Yin_C_G0904_v340.md#harmonic) | I checked uniform separation, reflection and the six-coordinate bounds in (7)–(8). |
| [Finding](#finding) | [Disjoint changes](../../claims/Yin_C_G0904_v340.md#changes) | I checked (9) in both cases and the moment argument completing (7). |
| [Finding](#finding) | [First harmonic](../../claims/Yin_C_G0904_v340.md#height) | I checked (10), finite restriction over the solvable base, lifting, cancellation and (1). |
| [Finding](#finding) | [Cosets and labels](../../claims/Yin_C_G0904_v340.md#index) | I checked the small-index implication, (2), integrality, the label probabilities and (3)–(4). |
| [Finding](#finding) | [Derivative example](../../claims/Yin_C_G0904_v340.md#attainment) | I checked the field bound in (6) and both asymptotic bounds for (5). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict record convention, unit property, reciprocal tail and full power degrees. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#actions) | I checked the invariant partition, pure actions, flips, perfection and restriction indices. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint Laurent height and the normalization over field extensions. |
| [Finding](#finding) | [C904 v336](../../claims/Yin_C_G0904_v336.md#phases) | I checked the quotient orbit argument at power one without a subset hypothesis. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#phases) | I checked the rational specialization of (3) and its uniform error. |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the first coefficient of a reflected factor and the boundary limit. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#subset) | I checked the equal extension counts and the mean measure of a selected product. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment and the resulting uniform upper bound for the logarithmic derivative. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the leading coefficient, monomial shifts and integrability of the logarithm. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the required division by degree for absolute height. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and boundary zeros against the electronic display qualification. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal norm weights and absolute height conventions used in (10). |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the block partition and independent alternating factors used in C995. |
| [Finding](#finding) | [C901 v150](../../claims/Yin_C_G0901_v150.md#statement) | I checked that (2) applies to unrestricted compressed labels with two roots per label. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the sign alternatives and intrinsic halves underlying the actions. |
| [Finding](#finding) | [C904 v281](../../claims/Yin_C_G0904_v281.md#action) | I checked localization and sign removal for the supported pure cycles. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded edition and the endpoint qualification for the record input. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used by C933 v35. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the finite Galois and orbit statements used for embeddings. |
| [Finding](#finding) | [S48 context](../../strategies/Yin_S_G0048.md#signed-subsets) | I checked the signed subset setting and the distinction between span and field degree. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the scope of the resumed question as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the original unrestricted domain and total logarithmic normalization as context only. |
