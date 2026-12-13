---
author: Yin
---

# Independent review of angular sampling, crossing products and the identity graph

<a id="finding"></a>
## Whole-proof finding on C926 v19

At 2026-12-13T04:46 UTC I reviewed the whole [C926 v19 candidate](../../claims/Yin_C_G0926_v19.md#statement), lines 1–266, SHA-256 `FB238BAB732455E983F989B11EB3956DB2451A6A6EC68DA0523C0516A2D54290`, as an independent reviewing agent for Yin.
I took no part in development or repair and received no proposer discussion or defense.
I formed my findings from the fixed proof and its mathematical inputs before consulting the corresponding project reviews.
I also inspected the original source passages identified below.

**The argument supports (1)–(9), the equality and uniqueness assertions and the final cut formula at the stated scopes.**
I found no mathematical or source obstacle to adoption with the checked energy input.
This finding makes no Claim or Task decision.
The arbitrary complex comparison uses only the definitions from v13 and v18.
The two growth conclusions use [v18, (1)](../../claims/Yin_C_G0926_v18.md#statement) on the actual lists.
I checked that proof in lines 1–186 of v18, SHA-256 `FE6E6962A40148B96AB546BFF6513F5066D9EA6334D148DA2150C6D68DECCB68`, before the [smoothed-energy decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) was appended.
The selected decision uses R1642 and the same mathematical text, which I verified byte for byte.

### Sampling and the polynomial inequality

Write \(D_B=2\pi+2B\).
Reflection preserves the argument and gives \(|u_x|=\exp(-|\log|x||)\).
The sum of the negative parts of the individual log moduli is at most \(M\), since their signed sum is nonnegative.
Thus \(\sum_x(1-|u_x|)\le2M\).
In a group, going radially to the circle at both endpoints and along the intervening arc bounds the diameter by the angular span plus that group's radial deficits.
Taking arguments in one interval of length \(2\pi\) gives \(\sum_g\delta_g\le D_B\) even with ties, repeated reflections or a single group.

For a uniform choice \(X\) in a group, the variance \(\mathbb E|\rho^j u_X^j-\mathbb E(\rho^j u_X^j)|^2\) is at most the mean squared distance from any fixed value in the group.
Factoring the power difference and using the disk bound gives \(\rho^{2j}\min(4,j^2\delta_g^2)\).
Independence makes the cross terms against complex conjugates vanish after centering, and the sum of the means is \(\rho^j b_j/(2r)\).
No symmetry of the spectrum is needed.
The weight \(\rho^{-j}\) leaves one factor \(\rho^j\).
For a positive diameter \(\delta\), the part through \(1/\delta\) is at most one by summing \(j\delta^2\).
The remaining part through \(N\) costs at most \(4(1+\log^+(N\delta))\), and the rest costs at most \(4\int_1^\infty e^{-s}\,ds/s\le4/e\).
A zero diameter gives zero.
Nonnegativity permits summation in expectation.
Using \(\log^+ t\le\log(1+t)\) for \(t>0\), concavity and \(N/n=2r\), there is one realization for which the whole left side of (6) is at most
\[
 n\big(7+4\log(1+2rD_B)\big).
\]
This proves the claimed uniformity, including \(r=1\) and \(n=1\).

All \(n\) samples lie strictly inside the disk.
The monic \(B_0\) and its degree-\(n\) conjugate reversal \(A_0\) have no common root.
Monic division reduces the absolute Sylvester determinant to the absolute determinant of multiplication by \(A_0\) modulo \(B_0\).
At a root of multiplicity \(k\) this map is triangular with \(k\) copies of the evaluation on the diagonal in the local power basis.
Consequently
\[
 R_n(B_0,A_0)=\prod_{w,w'}|1-\overline{w'}w|=\exp(-S_c).
\]
This is the reciprocal of the covariance determinant in [C147 v74](../../claims/Yin_C_G0147_v74.md#covariance).
The logarithmic expansion is absolutely convergent since \(|w|\le\rho<1\), including at repeated samples.
In the closed disk the difference of squares \(|1-\bar w z|^2-|z-w|^2=(1-|w|^2)(1-|z|^2)\) is nonnegative.
Reversal outside gives exactly \(a_x^n|A_0(u_x)|\) for the maximum on both sides.
At \(z=\bar w u_x\) the damping difference is \((1-\rho)(1-\rho |z|^2)\ge0\), so the total loss is \(nM-(Nn/2)\log\rho=nM+n/2\).
The log series for \(-\sum_x\log|A_0(\rho u_x)|\) has numerator \(\Re(\rho^j b_j\bar c_j)\).
Completing the complex square against \(-r|c_j|^2\) gives (7) since \(\rho^{2j}=e^{-2j/N}\).
Dropping \(\rho^{-j}\ge1\) in the error bound and multiplying by \(r\) yields
\[
 \mathcal A_{r,n}(Z)\ge E/(4r)-d\,C_r(B),\qquad
 C_r(B)=7+4\log(1+2rD_B)+(B+1/2)/r.
\]
In particular the error in (1) is \(O_B(d\log(2r))\).

For every admissible pair the two values cannot vanish simultaneously at a node, since that evaluation would annihilate every Sylvester column.
On \(2n\) distinct nodes the evaluated determinant has modulus the full Vandermonde modulus times \(R_n\).
In its expansion by the two blocks, a choice of \(n\) rows contributes the two internal Vandermondes and one evaluation per row.
Dividing by the full Vandermonde leaves each crossing distance once in the denominator.
Replacing the evaluations by their maxima and summing gives \(\mathcal A_{1,d}\le\log H\) on the full list for \(r=1\).
Repeating on \(r\) disjoint blocks of \(2n\) gives finiteness for arbitrary \(r\), with the monomial pair \(z^n,1\) providing a finite lower value.
This checks [v13, (9)](../../claims/Yin_C_G0926_v13.md#partition) without invoking its displacement or Hankel results.

### Real volumes and the minimizing metrics

The two irreducibles are separable and coprime, and \(\prod_{x\in Z}|x|=|P(0)Q(0)|\ge1\).
In \(\prod_{x\in S}|F'(x)|\) every internal distance occurs twice and every crossing distance once.
This proves (8) and gives \(\det(L^*L)=H\) by Cauchy–Binet for the stacked rows \(L_x\).
For either entire orbit \(D(S)=\mathcal R\), so multiplying each row by \(\mathcal R^{1/(2d)}\) gives determinant modulus one on that order and multiplies each squared maximal minor by \(\mathcal R\).

The real plane \((z,\bar z)\) has squared norm \(2|z|^2\) and basis \((1,1)/\sqrt2,(i,-i)/\sqrt2\) unitary on complexification.
Consequently these determinants compute the real covolumes with no extra factor per complex pair.
Normality of each multiplication operator makes its distinct eigenlines orthogonal after complexification.
Real conjugation equates the two weights on conjugate lines, and every such positive scaling gives normality.
This part uses neither a unit hypothesis nor the trace lift of v10.
The identity has full integral domain and common monomial columns, so its squared graph volume at (4) is \(\mathcal R H\).
For any further admissible scaling, put \(T_S=\prod_{x\in S}t_x\).
The product on each whole orbit is one, so the two complementary terms sum to \(\mathcal R(T_S^2+T_S^{-2})/D(S)\).
All terms are positive, with equality in the minimum only if every \(T_S=1\).
Comparing subsets differing in one element equates any two scalings, and the product condition then forces each to be one, also for \(d=1\).
This gives uniqueness of the metrics, and (1) at \(r=1\) and (2) give \(2\log V\ge\log\mathcal R+E/4-dC_1(B)\).

### Crossing equality on the sphere

For each split both square blocks are invertible and have the same determinant modulus.
With \(W=VU^{-1}\) in the block notation, factoring \(U\) from the stacked Gram gives
\[
 H D(S)=\det(I+W^*W)=\prod_i(1+s_i^2)\ge 2^d\prod_i s_i=2^d.
\]
Equality for that split holds exactly when every \(s_i=1\), equivalently \(U^*U=V^*V\).
Taking a minimizing \(S\) gives the second part of (2).
Conversely equality for any split forces that split to minimize \(D\).

For \(d\ge2\) the interpolation entry in v19 is the Lagrange basis value at \(y\) with the input and output row normalizations.
It is nonzero and has form \(A_y B_x/(y-x)\).
The inverse entry has form \(C_x D_y/(x-y)\).
Thus under unitarity the quotient \(\overline{W_{yx}}/W_{yx}\) separates in \(x,y\), including the constant minus sign.
Cancellation in a two-by-two submatrix makes
\[
 \frac{W_{y_1x_1}W_{y_2x_2}}{W_{y_1x_2}W_{y_2x_1}}
 =\frac{(y_1-x_2)(y_2-x_1)}{(y_1-x_1)(y_2-x_2)}
\]
real.
The fractional linear map sending \(x_2,y_2,x_1\) to \(0,1,\infty\) takes \(y_1\) to this number.
The preimage of the extended real line is a circle or line.
Fixing \(x_1,x_2,y_2\) first puts all the \(y\)'s on it, then fixing \(y_1,y_2,x_1\) includes all the \(x\)'s by uniqueness through three distinct points.

For \(T(z)=(az+b)/(cz+e)\) with no pole on the nodes, the common multiplier of \(D(S)\) is
\[
 |ae-bc|^{d^2}\prod_x|cx+e|^{-d}.
\]
Thus \(H\) scales inversely and both equality and minimizers are preserved.
Mapping a generalized circle to the extended line with pole off the nodes changes the order at most by a cyclic shift and reversal, which preserve alternation on \(2d\) points.
The crossing calculation itself allows a transformed zero.
On the line the Gram difference uses exactly the powers \(0,\ldots,2d-2\).
The rectangular Vandermonde has rank \(2d-1\), and leading coefficients in interpolation give the null vector \((1/F'(x))_x\).
Thus the signs must agree up to global reversal with \(\operatorname{sgn} F'(x)\), which alternates.
Conversely these signs annihilate the Gram difference.
An alternating split therefore attains equality, and every other minimizing split must also alternate.
For two points \(H=2/D_*\) directly and there is only one unordered split.

### Reflection and the restricted minimum

Choose \(|\lambda|=1\) off \(Z\).
The map \(i(\lambda+z)/(\lambda-z)\) takes \(1/\bar z\) to the conjugate of the image of \(z\).
The transformed monic polynomial is real, with \(2(d-b)\) real roots and \(b\) nonreal pairs.
The real derivative signs alternate since the nonreal pairs contribute positive factors.
Either parity gives the same minimum by simultaneous complementation of all choices.

For the conjugate square-root choices of the candidate write the normalized nonreal rows as \(a\pm i b'\) and set \(A=\sum a^t a,\ B'=\sum (b')^t b'\).
These rows differ from \(L_x\) by unit scalars.
The **bilinear** interpolation identity in degrees through \(2d-2\) gives \(G_+-G_-+2A-2B'=0\).
The **Hermitian** Gram is \(G_++G_-+2A+2B'=2(G_++2A)\).
If \(T_0\) stacks the \(d-b\) positive rows and the \(b\) real parts, the determinant is \(2^d 2^b(\det T_0)^2\), with one \(\sqrt2\) per real part before squaring.
By multilinearity \(\det T_0\) is the equally weighted average of \(2^b\) complex determinants with a fixed row order.
Each selects precisely one root from each pair and has modulus at most \(D_{\rm alt}^{-1/2}\).
The triangle inequality gives the upper bound in (9).
The lower bounds use \(D_*\le D_{\rm alt}\) and (2).
Both arguments allow \(b=0\) and \(b=d\), and the scale cancels on returning to the original coordinates.

In the cut calculation each pair has the same internal crossing in either orientation.
Its neutral contribution is \(\frac{\prod_{z\in Z,\,|z|=1}|w_i-z|}{|w_i|^{d-b}}\), independent of orientation since the two neutral sides have equal size.
For two pairs, like choices give \(|1-w_i\bar w_j|^2/|w_iw_j|\) and unlike choices give \(|w_i-w_j|^2/|w_iw_j|\).
Dividing the second product by the first gives the subtraction in the formula, counting each cut edge once.
The difference of the numerators is \((1-|w_i|^2)(1-|w_j|^2)>0\).
Thus all weights are finite and positive for distinct pairs, and the cut is empty if \(b\le1\).
For \(b\ge2\) flipping one choice from the all-exterior selection strictly decreases the product.
Thus the average includes a determinant of modulus strictly below \(D_{\rm alt}^{-1/2}\), so the upper bound in (9) is strict in that case.

As a check of the limitation at line 265, take the inverse image of \(\{-2,2,-2i,2i\}\) under the displayed map with \(\lambda=1\).
It consists of four finite nonzero points with \(b=1\).
In transformed coordinates the split keeping the nonreal pair together gives \(D=64\), whereas both unordered restricted splits give \(128\).
Hence \(D_*<D_{\rm alt}\) even though \(H=2/64+4/128=8/128\) attains the upper bound of (9).
The cut solves exactly the restricted problem.

### Arithmetic inputs and constants

I checked [v18](../../claims/Yin_C_G0926_v18.md#statement) for both the single and double lists.
Full degree for every power gives distinct conjugates of each power and total logarithmic measure \(k\mu\) at exponent \(k\).
Different exponents have different irreducible minima by positivity, hence disjoint orbits.
Each list has product of moduli one.
For one orbit the degree in v18 is \(N=2d\) in v19 notation, and for two orbits it is \(d\).
In the latter case the two reflected sums are added before squaring.
Separate lower bounds for the two energies would not suffice.

The following checks give the quantitative dependence in this application.

* With \(A=1+E/N\), the Poisson kernel ratio at \(t\le s\) is largest at angle zero and bounded by \(s/t\) by concavity of \(\tanh\).
  The constant term in the kernel sum is \(N^2\), and \(L_{4/N}\le NE/(2e)\).
  Taking \(s=4/N\) gives \(L_t\le2NA/t\).
  Integration of \(-E_t'=L_t\) and monotonicity give \(E_t/N\le A-1+2A\log^+(2/(Nt))\) for \(0<t\le4/N\).
  The exponential cutoff justifies differentiation away from zero.
* Reflection bounds the normalized distance on each side by the disk identity, with equality across sides.
  Damping costs \(t/2\) per ordered pair.
  Thus the mixed bound in v18 (3) has radial term \(N(i+l)M\) and subtracts the full log resultant.
  In the rotation sum at depth \(t/p\), the identity rotation contributes \(E_{t/p}\).
  The other diagonal distances multiply to \(p^N|F(0)|^{p-1}\).
  The off-diagonal product is the squared modulus of the Vandermonde quotient, a nonzero integer square by monic reduction of \(z^{pj}\) modulo \(F\) and separability of the powered list.
  This works also for the product of two minima.
  It gives exactly the gain \(-N\log p\) and costs \(2N(p-1)M+(p-1)tN^2/(2p)\) in v18 (5).
* For distinct odd primes \(p,l\), the exponent blocks divided by the original power are subsets of \(\{1,2\},\{p,2p\},\{l,2l\}\), respectively, with different odd parts.
  The integer resultants are nonzero.
  For any monic integral polynomial, including the product, the coefficient map for \(p\)-th powering has entries \(c_i^p+pH_i(c)\) with integral \(H_i\) by symmetric polynomials and reduction in the formal roots.
  Hence \(F_{[p]}\equiv F\bmod p\) and the first resultant has modulus at least \(p^N\) by evaluating the integral quotient \((F_{[p]}-F)/p\) on all \(N\) roots.
  The prime-to-prime comparison needs only the floor one.
* I also checked the explicit choice in [R1642](Yin_R_G1642_v1.md#finding) after deriving the order of growth.
  For \(v\ge64\) the [central binomial argument](../../claims/Yin_C_G0219_v9.md#selection) gives \(v/2\le\pi(v)\log v\le7v\).
  Indeed each prime contributes at most \(2\lfloor v/2\rfloor\) to the central coefficient, giving the lower estimate from \((v-2)\log2-\log(v+1)\).
  Summing the upper log products on dyadic intervals gives \(\sum_{p\le v}\log p\le4v\log2\), and splitting at \(\sqrt v\) gives the upper estimate.
  With \(L=\log(1/M)\ge48,\ Y=M^{-2/3}L,\ \tau=M^{1/3}L,\ t=\tau/N\), there are \(K\ge9M^{-2/3}\) primes in \((Y,64Y]\) since \(\log(64Y)\le2\log Y\) and \(\log Y\le L\).
  Here \(pM\le64\tau,\ p/\tau\le64/M,\ \log p\ge2L/3,\ 129\tau\le L/6\).
  The depth and rotation estimates give squared norms at most \(NAL,4NAL\) for \(v_1,v_p\), respectively.
  The mixed real parts for \(1,p\) and \(p,l\) are at most \(-NL/2\) and \(129N\tau\), respectively.
  Cauchy–Schwarz against the prime average uses its squared norm bound \(N(4AL/K+129\tau)\).
  Thus \(1/4\le4X^2/9+129X\) for \(X=AM^{1/3}\), giving \(X\ge1/520\) and \(E/N\ge M^{-1/3}/1040\).
  No comparison between the primes and \(N\) entered.

Consequently on either list satisfying \(2rn=N\),
\[
 \mathcal A_{r,n}/d\ge M^{-1/3}/(2080r)-C_r(1)
 \qquad(0<M\le e^{-48}).
\]
This implies the claimed growth for each fixed \(r\).

For (5) take precisely the [v7 powered orders](../../claims/Yin_C_G0926_v7.md#powers) of a reciprocal nontorsion unit retaining all power degrees.
The coefficient map above gains one digit on inputs congruent modulo \(p^s\), \(s\ge1\), by the binomial expansion and the factor \(p\) on \(H_i\).
At two, the first digit followed by \(j\) gains gives \(P\equiv Q\bmod 2^{j+1}\) for \(a=2^j\), including \(j=0\) and repeated residue roots.
Then \(\mathcal R/q^d\) is the absolute product of \((Q-P)/q\) on the roots of \(P\), a nonzero integer.
Monic division gives the same quotient presentation modulo \(q\) in both orders, so the power-basis identity graph lies in \(\Gamma\).
Here \(M=3a\mu\) and \(N=2d\).
For \(0<M\le e^{-48}\),
\[
 \frac{\log(V_{\min}/q^{d/2})}{d}
 \ge \frac{\log(\mathcal R/q^d)}{2d}+\frac{E}{8d}-\frac{C_1(1)}2
 \ge \frac{M^{-1/3}}{8320},
\]
since \(C_1(1)<21\) and \(M^{-1/3}\ge e^{16}\).
All constants allow varying \(a\).
For a Salem number a collision of powered conjugates would, after a Galois permutation, equate a power of the unique exterior conjugate to a power of one of modulus at most one.
Hence the degree condition holds and each powered orbit has one exterior point, giving \(2^b=4\) for their union.

The volume estimate concerns a single rank-\(d\) lift.
The [affinity](../../claims/Yin_C_G0926_v7.md#statement) sums square roots of products of whole coset masses.
Graph membership gives no upper estimate on the omitted pairs of representatives.
Neither the [overlap condition](../../claims/Yin_C_G0926_v7.md#threshold) nor the [unrestricted gap](../../tasks/Yin_T_G0001_v1.md#contract) follows.
The growth conclusions are conditional on having such a shrinking family.

### Source completeness and prior evidence

I read the following original passages at the indicated scope.
I found no missing source premise.

* [Forrester and Rains, solv-int/9907008v2, p. 2](https://arxiv.org/pdf/solv-int/9907008v2#page=2) define the increasing-index Vandermonde.
  In [§4, Lemma 4.1, (4.1), p. 11](https://arxiv.org/pdf/solv-int/9907008v2#page=11) the sum includes both orientations.
  Exchanging indices two apart reverses the sign within a block or reverses the one intervening difference while permuting terms.
  The two parity Vandermondes exhaust the degree.
  I checked the constant independently of the source's leading-coefficient induction by specializing adjacent pairs to equal values.
  For distinct pair values exactly \(2^d\) choices survive, each contributing the same product as the parity split.
  On strictly increasing real points division by the full Vandermonde gives exactly \(H=2^d/D(S_{\rm alternating})\).
  This is attribution for the line identity only.
* [Ryzhik, Math 215, 25 November 2013, pp. 18–19, Lemmas 1.28–1.29, Definition 1.30 and Lemma 1.31](https://math.stanford.edu/~ryzhik/STANFORD/STANF215-13/stanf215-notes.pdf#page=18) includes lines through infinity and gives the three-point normalization and real cross-ratio criterion used above.
  I checked the statements and their arguments, with the reflection substitution computed directly.
* [Heinig and Rost, Bezoutians, pp. 11–12, (2.2)–(2.4)](../../literature/pdf/HR08.pdf#page=11) use the transpose of the grouped Sylvester columns.
  In [Proposition 3.3, pp. 23–24](../../literature/pdf/HR08.pdf#page=23) the outer determinant moduli cancel to one.
  For monic \(B_0\), [Theorem 6.2, (6.3), pp. 37–38](../../literature/pdf/HR08.pdf#page=37) has a factor with unit anti-diagonal and the factor \(A_0(C(B_0))\) on the companion matrix.
  These identities agree with the absolute product including multiplicities.
* [Stacks, 0F0K](https://stacks.math.columbia.edu/tag/0F0K) gives the full-size Cauchy–Binet formula with the two factors here \(L^*,L\).
  I also checked [Knill, arXiv:1306.0062v3, Theorem 7 and Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062#page=16) at the statement level.
  Taking the top coefficient for \(\bar L,L\) accounts for the transpose convention.
* [Smyth, Seventy years of Salem numbers, pp. 1–2, Lemma 2](../../literature/pdf/Smy15.pdf#page=1) gives the signature and the power argument above.
  I checked the definition, statement and proof.
  [Matveev, Lemma 2, p. 416 and application on p. 417](../../literature/pdf/Mat96.pdf#page=2) gives the single-minimum \(p^d\) divisibility.
  [Kedlaya, Spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) gives the qualitative prime count by subtraction at modulus one with error exponent two.
  I checked these last two comparisons at statement and use level only.
  The iterated congruence, product case, nonvanishing and effective prime estimates above have local proofs.

After the direct checks I compared [R1627](Yin_R_G1627_v1.md#finding) on the partition calculation, [R1327](Yin_R_G1327_v1.md#finding) on the reciprocal product and [R1620](Yin_R_G1620_v1.md#finding) on real volumes.
I compared [R1587](Yin_R_G1587_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding) on powered orders and coefficient digits, [R1457](Yin_R_G1457_v1.md#finding) on prime counts, [R1122](Yin_R_G1122_v1.md#finding) and [R1125](Yin_R_G1125_v1.md#finding) on reflection and rotations, and [R1642](Yin_R_G1642_v1.md#finding) on both energy estimates.
These checks agree at their indicated interfaces.
The review covers the fixed mathematics and its sources, excluding later consumers, unrelated theorems in the cited works and any priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v19](../../claims/Yin_C_G0926_v19.md#statement) | Whole fixed statement and proof, lines 1–266, including the domains of (1)–(9), both growth conclusions, equality, cut formula and limitations. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v19.md#crossing) | Subset convention, both bounds of (2), equality locus, minimizing splits and reciprocal restriction. |
| [Finding](#finding) | [Identity graph](../../claims/Yin_C_G0926_v19.md#identity) | Both orders and all admissible metrics, (3)–(5), full graph domain, dyadic powers and Salem specialization. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0926_v19.md#sample) | All of (6) for complex spectra, ties and coincidences, independent groups and the weighted infinite sum. |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G0926_v19.md#polynomials) | Resultant with repetitions, reversal, damping, (7), the uniform error in (1) and the first bound of (2). |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0926_v19.md#minimum) | Real embeddings, (8), scaling, complementary minors, uniqueness and the lower bound in (3). |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0926_v19.md#equality) | Singular values, both interpolation directions, generalized circles, alternation, two points and the source of the line identity. |
| [Finding](#finding) | [Reflected pairs](../../claims/Yin_C_G0926_v19.md#pairs) | Cayley change, signs, bilinear and Hermitian Grams, determinant averaging, all factors of two in (9) and both endpoints. |
| [Finding](#finding) | [Cut](../../claims/Yin_C_G0926_v19.md#cut) | Neutral distances, both pair products, edge counting, sign, restricted optimum and limits for the whole lattice. |
| [Finding](#finding) | [C926 v18 (1)](../../claims/Yin_C_G0926_v18.md#statement) | Both full-degree unit lists at arbitrary positive starting powers, absolute constants, actual size and total measure. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0926_v18.md#energy) | Disk reflection, power sums, diagonal and smoothing at twice the inverse list size. |
| [Finding](#finding) | [Depth](../../claims/Yin_C_G0926_v18.md#scales) | Kernel ratio and differentiated energy bound at both depths used in prime averaging. |
| [Finding](#finding) | [Mixed bounds](../../claims/Yin_C_G0926_v18.md#distances) | Reflected distances, damping and ordered-pair resultant inequality (3) for the actual lists. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0926_v18.md#rotations) | Equation (5) with the full polynomial, including the product of two distinct minima. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0926_v18.md#primes) | Disjoint exponents, integer floors (6), one prime interval, real parts, norm bounds and exponent in (1). |
| [Finding](#finding) | [C926 v13 determinant](../../claims/Yin_C_G0926_v13.md#comparison) | Padded degree convention and Sylvester columns only. |
| [Finding](#finding) | [Polynomial supremum](../../claims/Yin_C_G0926_v13.md#gain) | Complex admissible pairs, coefficient of the logarithm and finiteness. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0926_v13.md#partition) | Equation (9) on distinct nodes including its single-block case. |
| [Finding](#finding) | [C926 v10 metrics](../../claims/Yin_C_G0926_v10.md#metrics) | Orders, embedding convention and normal metrics for an arbitrary monic irreducible. |
| [Finding](#finding) | [Real volume](../../claims/Yin_C_G0926_v10.md#trace) | Complexification and diagonal scalings at (7) only. |
| [Finding](#finding) | [Distance](../../claims/Yin_C_G0926_v10.md#reflected) | Scalar disk and damping comparisons used with the depths of v18. |
| [Finding](#finding) | [C926 v7 lattice](../../claims/Yin_C_G0926_v7.md#statement) | Definition of the residue identification, congruence lattice and affinity. |
| [Finding](#finding) | [Power bases](../../claims/Yin_C_G0926_v7.md#powers) | Admissibility at two, reduction and intertwining for all nonnegative dyadic indices. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0926_v7.md#threshold) | Scope of the missing overlap condition only. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Formula (3) for full coefficient vectors and (4) at two, with nonvanishing and degree normalization. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | First digit and contraction for integral monic inputs including repeated residue roots. |
| [Finding](#finding) | [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) | Elementary prime count in the first paragraph only. |
| [Finding](#finding) | [C147 v74](../../claims/Yin_C_G0147_v74.md#covariance) | Identification of the inverse product and log series, including collisions, for comparison only. |
| [Finding](#finding) | [Salem powers](../literature/Smy15/Yin_U001.md#smy15-u001) | Lemma 2 only, with the original definition and preservation of degree and signature. |
| [Finding](#finding) | [C909 v1](../../claims/Yin_C_G0909_v1.md#transfer) | Scalar normalized distance on either side of the circle only. |
| [Finding](#finding) | [C909 v2](../../claims/Yin_C_G0909_v2.md#rotation) | Single-orbit product over nonidentity rotations, extended by direct monic reduction in v18. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#nonvanishing-and-simultaneous-arithmetic-divisibility) | Single-orbit divisibility in Lemma 2 only, as a comparison. |
