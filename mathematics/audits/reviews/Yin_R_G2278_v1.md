---
author: Yin
---

# Rational approximation at either end of the coefficient list

## Finding

At 2026-12-27T07:37 UTC I independently reviewed the entire working proof of [C345 v984](../../claims/Yin_C_G0345_v984.md#statement) for Sheng Yin and found no gap in the proof of (2)–(4) with the stated hypotheses.
The SHA-256 of the complete file was `DAE7716A97C4ADFB62B155CFB012BAA14496961401C197FA3E15696DAD323531`.
I worked in a separate context as the reviewing agent for Yin and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical statements and arguments before consulting the selected decisions, source evidence and earlier reviews of the inputs.
I received no proof-development discussion or author defense.

The gap is uniform for fixed \(K,\delta\) under (1), with no bound on rational coefficient heights.
The proof of (4) applies to any sequence of the stated monic irreducible units with positive total logarithmic measure tending to zero.
For each fixed \(K,\delta\), (2) excludes (1) eventually along such a sequence, while (4) leaves open whether the sequence itself can exist.
This review makes no Task decision.

### Dependence on the unknown measures

The rational gcd is a unit modulo \(z^n\) since it divides \(D\) and \(D(0)\ne0\).
Reduction and common rescaling preserve contact and can only lower the degree bound.
For large \(d\), irreducibility and \(\deg A<d\) give \(\gcd(A,PD)=1\) over \(\mathbb Q\).
Primitivity of \(P\) gives \(\operatorname{cont}(X)=\operatorname{cont}(D)\), so \(X,A\) are jointly primitive.
The difference \(X-A\) has degree \(\deg X\), hence \(B\ne0\) and \(n\le\deg X\).
At a root \(x\) of \(D\), both \(x\) and \(A(x)\) are nonzero, so \(B(x)\ne0\).

Put \(V=\deg X+\deg A\) and \(M=m(X/a)+m(A/a)\).
Both normalized measures are nonnegative by their constant terms, and \(M=m(P)+m(D)+m(A)-2\log|a|\le T\).
In C917 v94 (1) the approximant has zero height and degree, so the upper bound is at most
\[
 \tfrac12\log 2+\sqrt 2+M+
 \frac{32}{\delta}\bigl(1+M+5\log(1+4/\delta)\bigr).
\]
The two lengths can differ, and the reflected minimum agrees with C917 v87 under the positive normalization.
In v87 (2) the mean log Euclidean norm dominates \(h(X/a,A/a)\) with coefficient \(1-V/(2j)\ge3/4\) after division by \(j\).
The energy is nonnegative, the denominator contributes \(m(A/a)\) on the right, and the ordinary resultant contributes at worst \(-V\log|a|/(2j)\) on the left by homogeneity and integrality before scaling.
This includes constant \(A\).
Restoring \(\log|a|\le m(A)\) proves (5) with linear dependence on \(T\).
The small-measure hypothesis in the earlier contact estimate is unnecessary for this calculation.

### Outer energy and the two low degree polynomials

For \(e=\deg X\), the homogenized determinant has modulus \(|\operatorname{lc}(X)|^{e-\deg A}|\operatorname{Res}(X,A)|\ge1\).
The weight is strictly positive by coprimality.
The inverse weight determinant is \(J^{-2e}\exp S\) for the energy \(S\) of the outer parameters, and the weighted singular values are at most \(1/2\).
Thus \(S\le e\log(J^2/2)\le2e h(X,A)\).
The series at \(R=\exp(-1/d)\) converges absolutely and Cauchy–Schwarz costs \(\sqrt{-\log(1-R^2)}=O(\sqrt l)\).
Each factor gains at most \(-\tfrac12\log R\) in returning to the circle, even for parameters near its boundary.
Adding \(\log J\) and using \(|B|\le |X|+|A|\) there gives (6).

At each place \(v\) the estimate is \(\log|B(x)|_v+g\log^+|x|_v\le L_v\), with \(L_v=L\) at infinity and zero elsewhere.
Inside the disk use \(B\), and outside use \(B(x)=-x^{-n}A(x)\) and the reversed polynomial.
Integrality gives both finite bounds.
Summing with local degrees and dividing by the field degree cancels the first term by the product formula.
Every divisor of the content of \(D\) divides all coefficients of \(A\) since \(\deg A<n\), so \(D\) is primitive.
Each primitive irreducible factor of degree \(q\) contributes \(q h(x)\) per occurrence to \(m(D)\), including its leading coefficient.
This yields (7), with zero contribution for constant \(D=\pm1\).

Write \(u=e^{-t_0-1}(2d)^{-4}\).
The excluded radial length is at most \(2ru<e^{-t_0-1}/d\), strictly below the available length independently of \(t_0\).
The reverse triangle inequality and integral leading coefficient give \(|A|\ge u^{\deg A}\ge u^r\) on the chosen circle.
The definition of \(t_0\) gives \(e^{L-nt_0}=u^r/2\), so \(|A|\le2|X|\) there.
Under dilation each root contributes \(\log\max(e^{-t},|\alpha|)\) in addition to the unchanged leading coefficient term.
Hence \(m(A)\le m(P)+m(D)+\log 2+r(t_0+1/d)\).
Both \(g\) and \(n-r\) are at least \(3\delta d/4\), giving the displayed bound for \(T\) before substitution.
After (6), the coefficient of \(T\) on the right is \(O_\delta(r/d)=o(1)\), and \(r\sqrt{l/d}\le K\).
The resulting quadratic inequality in \(\sqrt T\) bounds \(T\) uniformly, including \(r=0\).

### Removing the multiplier and retaining the gap

The bounded height in (5) now permits C147 v199 (2) with a single length bound.
The separation in that proof uses the first nonzero integer coefficient divided by the outer constant, so a nonunit constant causes no loss beyond the height bound.
In v154 the finite list comes from bounded integral coefficient patterns and successive restrictions of both original forms at a node.
A common nontorsion root of the specialized residuals gives a point on a component of codimension at least two by geometric coprimality in codimension one.
The bounded character gives an exact relation on the exponents by infinite order.
The primitive relation lowers the lattice rank with finitely many choices, and specialization preserves the ratio and cannot increase either length.
This part precedes the monicity condition on the reduced member in v154.

For the resulting integral Laurent entries \(U,V'\) one has \(UA=V'X\).
Rational coprimality excludes shared primitive irreducible polynomial factors of \(X,A\), and joint primitivity excludes common prime integers.
Unique factorization therefore gives \(U=WX,\ V'=WA\) with the same integral Laurent polynomial \(W\).
All its nonzero roots are torsion.
Removing its lowest monomial and signed content leaves a primitive polynomial with positive leading coefficient whose irreducible factors are cyclotomic by Gauss's lemma.
This gives the monic \(C\) and divides both lengths by the same positive content, even when an individual reduced entry has content greater than one.

Coprimality excludes at most one \(\tau\) per root of unity, so a single choice avoids the countable exceptional set.
The unequal degrees ensure \(X+\tau A\ne0\).
Thus the full torsion divisor of \(C(X+\tau A)\), normalized at zero, is \(C/C(0)\) with every multiplicity.
The support has size at most \(2M_0\) by integrality of \(CX,CA\).
The determinant argument in C147 v126 applies to complex coefficients because the minimal rational relations arise among signed terms of the torsion evaluation minors.
The Euler derivative layers count each repeated root once per layer, giving at most \(J_{2M_0}\) signed binomials.
For either sign of a binomial exponent, the inverse series truncated modulo \(z^{2d+1}\) has coefficient length at most \(2d+1\).
Truncation preserves the required coefficients since all powers are nonnegative, and \(C(0)=\pm1\) preserves the length.
This proves the stated polynomial bound on both lengths and \(L=O_{K,\delta}(l)\).

By (7), \(m(D)=O_{K,\delta}(rl/d)=o(1)\) uniformly.
The nonzero integral \(CX\) has at most \(M_0\) terms and \(m(CX)=m(P)+m(D)\).
For \(m(P)>0\) the sum is positive, so eventually \(m(D)\) costs at most half the fixed DS17 gap.
The coefficient bound \(\binom{d}{j}\exp(1)\) gives finitely many remaining inputs of bounded degree with \(m(P)\le1\).
Taking the minimum over their positive measures, when present, the half gap and one gives (2).

### Both Hankel ranks

Bounded degree cannot recur infinitely often along a sequence of positive measures tending to zero.
Failure of (4) therefore supplies an unbounded sequence of degrees with a fixed rank bound factor \(K\) and a choice of length at each degree.
The monic reversal \(z^d P(1/z)/P(0)\) exchanges the ends up to a common sign, preserving the corresponding ranks, irreducibility and circle mean.
For either orientation \(s<k\) eventually, so the first \(s+1\) columns are dependent over \(\mathbb Q\).
A last used index \(t=0\) would force \(p_0=0\).
With \(t>0\), \(D(0)=e_t\ne0\) and \(A(0)=p_0e_t\ne0\).
The coefficient of \(z^{t+i}\) in \(PD\) is the stated row sum for every \(0\le i\le M-k\), with \(t+M-k\le M-1\).
Thus \(n=\lfloor M/2\rfloor+t+1\ge\delta d/2\) for either parity and \(\max(\deg D,\deg A)\le s\).
Applying (2) with \(\delta/2\) contradicts the subsequence, also when the minimizing lengths vary.

### Source evidence and limits

I found the source evidence adequate for these uses.
I checked the cited mathematical interfaces and then compared them with the fixed input decisions and the applicable parts of R2112, R1647, R1628, R1349, R2213, R1473, R1408, R1932 and R1379.
The Den09 root formula and Smy08 height normalization keep total measure distinct from height per degree.
I used the recorded scalar factorization in DR10, the character theorem in BMZ07 and the Laurent factorization input from Hun74 at their stated scopes.
For DS17 I used Theorem 2 on page 2 of arXiv:1606.04376v2 at the statement and applicability depth documented in U001.
I did not inspect private originals or independently reprove the external theorems.
The finding covers the fixed intermediate proof and the interfaces used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_G0345_v984.md#statement) | I checked (1)–(4) for fixed \(K,\delta\), arbitrary rational heights, reduced degrees and both coefficient orders. |
| [Finding](#finding) | [Method](../../claims/Yin_C_G0345_v984.md#origin) | I checked why approximation at an end supplies a numerator of low degree. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0345_v984.md#joint) | I checked reduction, contact, the scalar loss in the ordinary resultant and the linear estimate (5). |
| [Finding](#finding) | [Circle bound](../../claims/Yin_C_G0345_v984.md#size) | I checked the integral determinant, outer energy, radial series and return to the circle in (6). |
| [Finding](#finding) | [Two measures](../../claims/Yin_C_G0345_v984.md#cost) | I checked every place in (7), the root avoidance interval, the dilated mean and absorption of the linear term. |
| [Finding](#finding) | [Original factor](../../claims/Yin_C_G0345_v984.md#short) | I checked the common multiplier, its content and torsion divisor, the inverse series, (3) and the uniform gap (2). |
| [Finding](#finding) | [End ranks](../../claims/Yin_C_G0345_v984.md#ends) | I checked the column dependence, the exact contact length, reversal and the subsequence argument for (4). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable root formula for natural logarithms, including the leading coefficient, circle roots and radial dilation. |
| [Finding](#finding) | [C345 v953](../../claims/Yin_C_G0345_v953.md#contact) | I checked the earlier bounded-measure comparison only as context for the change in normalization. |
| [Finding](#finding) | [C917 v94](../../claims/Yin_C_G0917_v94.md#statement) | I checked (1) with \(b=\lambda=1\), constant approximant, order \(n\), length \(8d\) and unrestricted input measure. |
| [Finding](#finding) | [C917 v87](../../claims/Yin_C_G0917_v87.md#statement) | I checked the modulus and positive constant of each reflected polynomial. |
| [Finding](#finding) | [C917 v87 entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | I checked the unit weights, the allowed constant entry and the actual degrees in the resultant. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | I checked both inequalities needed from (2) with the denominator mean retained. |
| [Finding](#finding) | [C147 v96](../../claims/Yin_C_G0147_v96.md#projection) | I checked the weighted singular value bound and the leading coefficient in the homogenized determinant. |
| [Finding](#finding) | [C147 v96 energy](../../claims/Yin_C_G0147_v96.md#sections) | I checked (2) for the strictly positive weight and its normalized outer factor with zero padding. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I used the product formula and the place weights for the projective height of \((1,x)\). |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial formula with finite places for nonmonic factors of \(D\). |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | I checked that (2) supplies a simultaneous integral presentation with lengths controlled by the joint height alone. |
| [Finding](#finding) | [C147 v154](../../claims/Yin_C_G0147_v154.md#descent) | I checked the finite list of integral residual pairs up to the point where their only common nonzero roots are torsion. |
| [Finding](#finding) | [C934 v1](../../claims/Yin_C_G0934_v1.md#identity) | I used unique factorization over the integral Laurent ring and the description of its units. |
| [Finding](#finding) | [C147 v126](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the signed binomial representation of every multiplicity layer for a sparse polynomial with complex coefficients. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | I checked Theorem 2 for the complete support of the nonzero integer polynomial \(CX\) in one variable. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | I checked the scalar spectral factorization used in C147 v96 for a weight of degree at most \(e\). |
| [Finding](#finding) | [C147 v74](../../claims/Yin_C_G0147_v74.md#covariance) | I checked the inverse weight determinant used in C147 v96, including repeated parameters. |
| [Finding](#finding) | [C345 v236](../../claims/Yin_C_G0345_v236.md#source) | I checked the untwisted case of BMZ07, Theorem 4.1, used in the descent. |
| [Finding](#finding) | [C262 v2](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the rational relation bound for the signed determinant terms used in C147 v126. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | I checked the recorded source evidence for the dimension, field and character bound in BMZ07. |
| [Finding](#finding) | [R1932 v1](Yin_R_G1932_v1.md#finding) | I checked the recorded Hun74 factorization evidence for the Gauss lemma step. |
