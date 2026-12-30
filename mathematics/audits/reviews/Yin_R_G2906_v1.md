---
author: Yin
---

# Periodic trace lifts at one rational prime and rectangular Hankel determinants

## Finding

At 2026-12-30T15:16 UTC I found no mathematical gap in the [full working candidate](../../claims/Yin_C_G0992_v14.md#statement) for (1)–(14), its examples or its conditional implications at the stated scopes.
I checked the entire working file at SHA-256 `45D3FFEB90B6E36D62334109B31FEE3147CA09F0652DA89FA68AF92E9959A23A`.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer with no role in proof development or repair.
I received the fixed input, the delegated scope, startup facts and review questions without the development dialogue or an author defense.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld.
I then checked the relevant decisions, earlier findings, source evidence and the proof of the general determinant identity following the assessment in C230 v1.
This is an intermediate proof review.
The rectangular lower estimate remains a question and I make no Task determination.

### The two levels of congruence

Every trace, including a negative power trace, is a rational algebraic integer because the roots are units and conjugation permutes them.
For an integer the order at \(v\mid p\) is \(e_v\) times its rational order at \(p\).
Thus the contraction of \((a)\) gives \(h=\max_{v\mid p}\lceil u_v/e_v\rceil\ge1\).
Factoring \((p)\) and \((a)\) gives \(\sum_v\lambda_v=1\) over \(p\) and \(b/W=\sum_{v\mid p}\lambda_v u_v/(he_v)\in(0,1]\).
The coefficient condition at all indices forces the rational period modulo \(p^h\), and a single period of the integer traces gives the converse since \(p^h\in(a)\).

Reduction in a splitting field gives the trace sum with coefficients \(m_z\bmod p\).
The first \(r\) period differences have Vandermonde unknowns \(m_z(z^T-1)\) on the visible roots, so each visible order divides \(T\).
The grid reduces bijectively and preserves orders because \(p\nmid T\).
Frobenius permutes the roots with each given multiplicity, so the residue field embedding causes no ambiguity.
The sum of \((\eta/\xi)^j\) over one period is \(T\) for \(\eta=\xi\) and zero otherwise.
This proves (2) by inversion and summation of the periodic series, and also gives \(u_\xi^t\bmod v=m_{\xi\bmod v}\).
Only at \(v\mid(a)\) do we need \(w_\xi-u_\xi^t\in a\mathcal O_{L,v}\), which makes the local unit set exactly \(S_v\).

In a Galois closure each local exponent and the corresponding ramification index acquire the same relative factor.
Primes above the same old prime give the same visible set, and extension preserves both normalized averages.
On a primitive orbit \(O_\ell\) the sum of \(\lambda_v\mathbf 1_{S_v}\) over all \(v\mid p\) is constant by equivariance and transitivity.
Its total is \(r_\ell\), so its value is \(r_\ell/\varphi(\ell)\).
Multiplying the individual weights by \(u_v/(he_v)\) can only decrease this function, restricts it to \(S_*\), and gives total \(r_\ell b/W\).
Cancellation for \(r_\ell>0\) gives (3) orbit by orbit without any invariance assumption on \((a)\).
For empty visibility the support bound is vacuous and \(Q=1\) gives resultant one.

At every \(v\mid p\) the rational period gives Fourier inversion for the traces modulo \(p^h\mathcal O_{L,v}\).
Applying the forward recurrence for \(P\) and inverting again gives \(P(\xi)u_\xi^t=0\) in this quotient.
At the \(r\) local unit frequencies this puts \(P(\xi)\) in \(p^h\mathcal O_{L,v}\).
They all occur in \(Q\), and every other factor in its monic resultant with \(P\) is integral.
The resultant is nonzero since an irreducible polynomial of positive measure here has no torsion root.
At frequencies where \(P(\xi)\) is a unit the same identity forces \(u_\xi^t\) to vanish to full precision.
There are at most \(r_0\) remaining frequencies, including possible invisible roots.
The sum of their matrices \(u_\xi^t(\xi^{i+j})_{0\le i,j<d}\) has entries in \(\mathcal O_{L,v}\) and rank at most \(r_0\) over \(L\).
The error in approximating the full trace Hankel matrix by this sum is entrywise divisible by \(p^h\) in the local ring.
Every nonzero term of the column expansion needs at least \(d-r_0\) error columns divisible by \(p^h\).
The exact matrix is a Vandermonde matrix times its ordinary transpose, so its determinant is the polynomial discriminant with its sign.
Dividing local orders by \(e_v\) gives both rational divisibilities in (3).

### Uniform estimates on records

At fixed degree the ceiling from the constant two bounds all coefficients by twice the corresponding binomial coefficients.
Thus \(d\to\infty\), and strict decrease below \(\log 2\) excludes a removable zero, while the root formula forces unit end coefficients and additivity excludes a proper factorization.
Smyth's strict threshold gives reciprocity eventually, and inversion pairs the roots without fixed points.
If \(K'=\mathbb Q(\alpha^j)\) were a proper subfield of \(\mathbb Q(\alpha)\), all extensions of a given embedding of \(K'\) would give \(\alpha\) equal modulus.
The relative norm \(\gamma\) would have smaller degree and measure \(\mu/[K':\mathbb Q(\gamma)]>0\), contradicting strictness.

Fix \(c>0\) and allow every choice \(p\ge cd\).
Write \(\delta=\log d-d^{-1}\log|\operatorname{disc}P|\) and \(y=r\log p/d\).
C933 v233 gives \(\delta\to\infty\).
Since \(r_0-r\le d/p\), (3) already at precision one gives \(\delta\le\log(d/p)+y+(\log p)/p\le y+O_c(1)\).
Thus \(y\to\infty\).
In C904 v302 choose just the visible roots at this prime with multiplicity index and precision one.
Every such root qualifies, and Cauchy–Schwarz over the primitive orders gives occupation at least \(yr/K\) with total weight \(y\).
Dividing its inequality by \(ty\) for each fixed positive integer \(t\) gives \(\limsup r/K\le 2C/t\).
Taking \(t\) arbitrarily large proves \(r/K\to0\).

For \(W\le2\log d\) this suffices for the first bound of (5), and \(y\ge1\) gives \(r\ge d/(2\log d)\).
For \(W>2\log d\) the full discriminant divisibility gives \(r_0>d/2\), whence \(r>d/2-1/c\) and \(x=K/d\to\infty\) in this range.
The nodes of \(P,Q\) are distinct within and across the two sets.
In C230 v1 the Taylor coefficients divide each derivative by its factorial, cancelling the within-group Vandermonde factors exactly.
With multiplicities \(q,1\) the squared modulus of the determinant is \(|\operatorname{disc}P|^{q^2}|\operatorname{disc}Q|\,|\operatorname{Res}(Q,P)|^{2q}\).
For \(n=K+qd\), each derivative column costs at most \(n^{2j+1}\max(1,|\alpha|)^{2n}\) in squared norm and each grid column costs \(n\).
The sum of \(2j+1\) is \(q^2\), so Hadamard gives \(2qrW\le(K+q^2d)\log n+2qn\mu\) for every \(q\ge1\).
Taking \(q=\lfloor\sqrt{x}\rfloor\) gives \(q\ge\sqrt{x}/2,\ q^2d\le K,\ n\le2K\).
Hence \(rW/K\le2\log(2K)/\sqrt{x}+2\mu=o(\log d)\) even for unbounded \(\log K/\log d\), since \(\log(2x)/\sqrt{x}\) is bounded.

Now \(s\ge r\ge d/(2\log d)\) eventually and \(r_0/r\to1\).
Using \(s\ge Kb/W\) gives \(r_0b/s\le r_0W/K=o(\log d)\).
A common visible set gives \(b\le rW/K\), and rational weights have the same unit test at every prime over \(p\).
The single-prime multiplicity example gives integral coefficients by inversion.
Unramified reduction in the cyclotomic subfield gives the congruence to order \(e_v\) after extension, sufficient for a denominator dividing \(p\) supported there.
For rational weights \(E_0\) is a rational integer in \(d+p^h\mathbb Z\), so \(p>2d\) gives \(|E_0|\ge d\).
Jensen at zero and \(m(G)=0\) give \(H_E\ge\log d-b\).

### Circle integrals and windows

Reciprocity gives \(Z=\sum_\alpha(1-\alpha X)^{-1}\), so multiplication of the integral series \((E/G-Z)/a\) by \(PG\) proves integrality of \(A\).
At a root \(\alpha\), the value \(\sigma(a)A^\sigma(\alpha)=G(\alpha)\alpha P'(\alpha)\) is nonzero for every embedding.
All these poles are simple and all other possible poles are torsion.
The finite coefficient maxima of \((A,PG)\) equal one since \(P(0)G(0)=1\).
Its joint height is \(H'=\mu+\mathcal J(A/(PG))\), even with common grid factors.
Logarithms of nonzero rational functions have only integrable logarithmic singularities on the circle, and the zero function has zero positive logarithm.

Differentiating reciprocity gives \(\Re(XP'/P)=g\) at regular circle points.
For \(|\alpha|\le1\) the summand \(X/(X-\alpha)\) is the conjugate of \(1/(1-\bar\alpha X)\) there.
For \(|\alpha|>1\) it equals \(1-1/(1-X/\alpha)\).
Thus \(\Im(XP'/P)=-g\Im K_P\), and \(\Re K_P\ge0\) gives the square root bound by \(|1+guK_P|\).
This last rational function inside the modulus has no zeros or poles in the disk and center value \(1+gu\).
Jensen applied to its reduced numerator and denominator gives mean logarithm \(\log(1+gu)\), including boundary zeros or poles.
Taking \(u=|\sigma a|^{-1}\), the derivative and constant terms each cost at most \(L_a\) after averaging.
The three-term maximum bound gives (4), and convexity in \(\log|\sigma a|\) gives its lower estimate for \(L_a\).

On the selection in C904 v310 all \(d/2\) inverse pairs occur, so either alternative gives \(\log d\ll e^{12H'}\) since \(2+d/2\ge\sqrt d\) and \(H'\ge0\).
Substitution gives \(H_E+2L_a\ge(\log\log d)/12-O(1)\).
Bounded \(L_a\) requires \(b\ge\log d-O(1)\), excluding common visibility in the range of (5).

The window uses exactly the integer interval \([k-T,k-1]\), with maximal absolute exponent \(\max(T-k,k-1)\).
The stated cut minimizes it, with a second minimizer one step later when \(T\) is even.
Periodicity gives (1), and multiplying the two partial sums by \(1-\alpha X\) gives \(G+X^k(\alpha^{k-T}-\alpha^k)\), including both empty-sum endpoints.
For an integer lift \(E^0\) the same series argument works with \(p^h\) in place of \(a\).
Evaluation at a root proves \(F\ne0\), hence \(m(F)\ge0\) including its leading coefficient.
The signed mean logarithm of \(p^h F/(aPG)\) is \(W-b+m(F)-\mu\) after averaging.
Comparison with (4) gives the first inequality of (7), and subtraction of \(J/G\) costs at most \(\mathcal J(J/G)+\log2\), giving the second.
When \(a=p^h\) the norm loss is zero.

### Integral pole weights and the field of the values

For nonempty \(I\) the reduced numerator satisfies \(U(\xi^{-1})=c_\xi D_\xi\ne0\) and \(\deg U\le l-1\).
Integrality and \(V(0)=1\) make all finite maxima one, and \(m(V^\sigma)=0\) gives joint height \(\mathcal J(f)\).
C904 v284 thus gives two nonzero Laurent rows with at most \(N(M)\) terms in total, uniformly in the field.
By C147 v126 their full torsion multiplicities are signed sums of translated group indicators.
Poles are exactly the points of positive denominator excess, so common factors cancel in the test.
Inversion preserves translated groups, and pulling the description back from one embedding uses at most \(B_0=2J_{N(M)}\) such sets.

Every occupied pattern includes a positive membership.
Intersecting its containing translates gives \(\xi\boldsymbol\mu_q\) by the gcd rule.
Every point of this intersection with the same pattern belongs to \(I\) by the excess test.
Deleting the other patterns removes a union of at most \(B_0\) translated subgroups missing \(\xi\).
Each nonempty one contributes a product \(1-(\eta_0/\xi)^j\ne0\) of normalized log norm at most \(\log2\).
All individual log norms are nonnegative by integrality, so overlaps preserve this upper bound on the deletion cost after summation.
The full product away from \(\xi\) is \(q\), and adjoining further roots of unity preserves the normalized log norms.
Thus \(n_L(D_\xi)\ge\log|I_\xi|-B_0\log2\).
Convexity over at most \(2^{B_0}\) parts costs at most another \(lB_0\log2\), giving (13).

C345 v366 applies to the original coprime \(V^\sigma,U^\sigma\) with degree sum in \([l,2l-1]\), including constant \(U\).
The leading factor of \(V^\sigma\) has modulus one, so the averaged log resultant is \(\sum_\xi n_L(c_\xi D_\xi)\).
It dominates the sum in (13) and is at most \((2l-1)\mathcal J(f)\).
This gives \(l\le\exp(2M+2B_0\log2)\).

In the Galois closure over \(k_0\), each automorphism fixes the grid, \(a\), the integer traces and \(B\).
The coefficient congruence gives divisibility of the value difference by \(a\), and the prescribed residues give divisibility by \(T\).
The two ideals are coprime even after extension, so division by \(aT\) gives integral weights.
The value at \(\xi^{-1}\) changes exactly when the difference fraction has a simple pole there.
Composition permutes the embeddings, bounding its integrated cost by \(M=2H_0+\log2\).
An identically zero difference moves no values.
Each value outside \(k_0\) has a proper stabilizer and therefore changes under at least half the group.
Summing these probabilities over grid points bounds the number of exceptional indices by \(2\exp(2M+2B_0\log2)\).
This proves (8) with zeros and repeated values allowed and no bound on the degree of \(k_0\).

### Rectangular compression and limits

Fix an embedding and allow arbitrary distinct torsion points and nonzero complex coefficients.
The reduced pair is coprime, so its boundary log maximum is continuous and has mean \(J=\int\log^+|f|\,d\nu\).
The analytic denominator in C904 v284 has center value \(e^J\) and makes both quotients contractions in supremum norm.
For either quotient \(y\) and any polynomial \(F\) of degree below \(n\), write \(yF=\sum_{j\ge0}b_j X^j\).
Orthogonality at radius \(0<\rho<1\) gives \(\sum_{j=0}^{n-1}|b_j|^2\rho^{2j}\le\int_{\mathbb T}|F(\rho z)|^2\,d\nu(z)\).
Letting \(\rho\uparrow1\) gives Euclidean contractions \(B,C\).
Multiplication modulo \(X^n\) gives \(BD=C\), and \(V(0)=1\) gives \(|\det B|=e^{-nJ}\).
Unitary completion of \(Y\) makes \([DZ_0,Y']\) block triangular in the new output basis with identity on the complement.
Multiplication by \(B\) then gives columns of norm at most one, proving (14) with exponent \(nJ\).

For \(n=2m-1\) the two coordinate inclusions are isometries with index difference \(i+j\) from zero through \(2m-2\).
Their overlap at \(m-1\) is allowed since (14) requires orthonormality within each frame separately.
The Hankel matrix factors as \(V_m\operatorname{diag}(c_\xi)V_m^{\mathsf T}\), and the first \(s\) rows give full column rank.
The second frame uses \(\overline{Z_1}\), so the compression has determinant of modulus \(|\det(Z_1^*V_m)|^2\prod_\xi|c_\xi|\).
Projection onto the column space identifies the squared factor with \(\det(V_m^*V_m)\).
This includes \(m=s=1\).
Averaging for coefficients in the common number field proves (9) without trace or integrality conditions.

For integral weights, negative orders of \(w_\xi/a\) occur only above \((a)\).
At such a prime \(v\), if \(P(\xi)\) is a unit then (12) gives \(u_\xi^t\in p^h\mathcal O_{L,v}\subseteq a\mathcal O_{L,v}\), so the lift condition gives \(w_\xi\in a\mathcal O_{L,v}\).
At most \(r_0\) exceptional indices per prime can each cost \(u_v\), giving total normalized loss at most \(r_0b\) in (10).
General weights can also lose at primes over divisors of \(T\).

For \(m=s\) the Gram determinant is the absolute discriminant.
For distinct prime orders every pairwise quotient has order the product of those primes, so Bel17 gives norm one for one minus that quotient.
The averaged logarithm is then zero for arbitrarily large square examples.
These examples impose no lift congruence.
If the proposed rectangular bound holds, (5) gives \(r_0b=o(s\log s)\) for \(p\ge cd\) and \(2\lceil Cs\rceil-1=2Cs+O(1)\) gives the claimed coefficient \(\eta/(2C)\) for integral weights.
Neither the uniform lower bound nor control of all other denominators follows from the compression.

### Evidence and scope

I checked the cited decisions at the fixed versions and the relevant prior evidence listed below.
For C933 v35 and v233, C904 v284, v302 and v310, and C992 v10, the mathematical bodies through the last prose line with one final newline match the digests in their respective findings.
I used these results only at the indicated interfaces.
The v12 Fourier estimate and v13 whole orbit calculation are comparisons.
I found no missing substantive source input at the uses checked.
I relied on the local inspections for the specified editions and statements and did not re-audit the original source proofs or the entire transitive proof chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0992_v14.md#origin) | I checked the full congruence and Fourier norm comparisons at their original scopes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v14.md#statement) | I checked the normalizations, all hypotheses and quantifiers, (1)–(10) and the scope of the question. |
| [Finding](#finding) | [Local exponents](../../claims/Yin_C_G0992_v14.md#places) | I checked the rational period, (11), the local unit test and the weighted primitive orbits. |
| [Finding](#finding) | [Precision](../../claims/Yin_C_G0992_v14.md#precision) | I checked (12), the resultant and the full trace determinant with all distinct residue roots. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G0992_v14.md#growth) | I checked both modulus ranges, the confluent determinant, rational weights and the single-prime example. |
| [Finding](#finding) | [Integral numerator](../../claims/Yin_C_G0992_v14.md#circle) | I checked integrality, every pole, the boundary logarithm and the consequence on selected records. |
| [Finding](#finding) | [Power windows](../../claims/Yin_C_G0992_v14.md#window) | I checked every cut, both endpoints and the cost of the rational lift and its correction. |
| [Finding](#finding) | [Integral weights](../../claims/Yin_C_G0992_v14.md#poles) | I checked the signed multiplicity test, pattern intersections, (13) and both resultant bounds. |
| [Finding](#finding) | [Field of values](../../claims/Yin_C_G0992_v14.md#field) | I checked coprime divisibility, embedding averages and the count by stabilizers. |
| [Finding](#finding) | [Rectangular matrices](../../claims/Yin_C_G0992_v14.md#rectangle) | I checked (14), both frames, the ordinary transpose, the Gram determinant and finite losses. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0992_v14.md#limits) | I checked the square examples and the conditional implication for integral weights. |
| [Finding](#finding) | [C992 v10](../../claims/Yin_C_G0992_v10.md#statement) | I matched the full congruence and the Fourier convention in (2). |
| [Finding](#finding) | [C992 v10 reduction](../../claims/Yin_C_G0992_v10.md#period) | I checked order preservation and the unramified calculation used for the single-prime example. |
| [Finding](#finding) | [C992 v10 values](../../claims/Yin_C_G0992_v10.md#values) | I checked the denominator restriction for general weights. |
| [Finding](#finding) | [C992 v10 norms](../../claims/Yin_C_G0992_v10.md#norm) | I checked (15) and invariance under extension of the field. |
| [Finding](#finding) | [C992 v10 estimates](../../claims/Yin_C_G0992_v10.md#loss) | I checked (17), the occupation argument and the normalization of (18). |
| [Finding](#finding) | [C992 v10 numerator](../../claims/Yin_C_G0992_v10.md#scope) | I checked the formal series and pole calculation extended to the new denominator. |
| [Finding](#finding) | [C992 v12 hypotheses](../../claims/Yin_C_G0992_v12.md#statement) | I checked the full grid assumption and the definition of the earlier Fourier cost. |
| [Finding](#finding) | [C992 v12 comparison](../../claims/Yin_C_G0992_v12.md#field) | I checked which cost controlled the earlier count of moved values. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minima over all integer competitors, reciprocity and the degree of every power. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I used (1) for divergence of the discriminant deficit of irreducible units. |
| [Finding](#finding) | [C904 v302](../../claims/Yin_C_G0904_v302.md#statement) | I checked the specialization of (1) to visible roots at one prime and precision one. |
| [Finding](#finding) | [C904 v302 collisions](../../claims/Yin_C_G0904_v302.md#comparison) | I checked admissibility of repeated reductions in the first layer. |
| [Finding](#finding) | [C904 v302 averaging](../../claims/Yin_C_G0904_v302.md#divisors) | I checked the absolute constant and the range of the auxiliary integer. |
| [Finding](#finding) | [C230 v1](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked (2) for arbitrary distinct nodes with normalized derivative columns. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the joint height (1) and the uniform sparse presentation (2)–(3) over the given field. |
| [Finding](#finding) | [C904 v284 analytic division](../../claims/Yin_C_G0904_v284.md#rows) | I checked the zero-free denominator and its value at zero for complex polynomial rows. |
| [Finding](#finding) | [C904 v284 term count](../../claims/Yin_C_G0904_v284.md#translates) | I checked uniformity of the one-variable relation under embedding averages. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected roots and the imaginary part calculation in (10). |
| [Finding](#finding) | [C992 v9](../../claims/Yin_C_G0992_v9.md#height) | I checked (9) at each positive scaling of the centered derivative. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) | I checked the selection in (1), the allowed poles and both height alternatives in (2). |
| [Finding](#finding) | [C992 v13](../../claims/Yin_C_G0992_v13.md#average) | I compared the earlier circle calculation for a full rational orbit. |
| [Finding](#finding) | [C147 v126](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the signed description with full torsion multiplicities for complex Laurent polynomials. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#statement) | I checked (1) for the coprime reduced pair with positive degree sum. |
| [Finding](#finding) | [C345 v366 boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | I checked positivity and the zero-free factor for the complex rows. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | I checked the degree sum factor and the constant numerator case. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and total logarithmic root formula in Section 1. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR centered formula (1.2) with boundary zeros and its use by subtraction. |
| [Finding](#finding) | [San20 v5](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the character conjugation and the factor of one over the period. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked integer ideal exponents, absolute residue norms and ramification. |
| [Finding](#finding) | [Mil22 Chapters 2–3](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field, orbit and fixed field statements. |
| [Finding](#finding) | [Mil22 Theorem 5.10](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked irreducibility over the rationals for each primitive orbit. |
| [Finding](#finding) | [JT26 v1](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant root product and the leading coefficient factor. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant normalization in Section 9. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic integer ring statement and Theorem 9 for orders with two distinct prime divisors. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope and endpoint qualification of the source evidence used in C933 v35. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the eventual monic minimizers. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the evidence for the strict record reduction in C933 v35. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked the uniform scope of the deficit estimate in C933 v233. |
| [Finding](#finding) | [R2790](Yin_R_G2790_v1.md#finding) | I checked coverage of the occupation inequality for all auxiliary integers in C904 v302. |
| [Finding](#finding) | [R2871](Yin_R_G2871_v1.md#finding) | I checked the earlier precision-one estimates in C992 v10. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-finite-confluent-finding) | I checked the scope of the self-review of the normalized Taylor determinant in C230 v1. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of the term bound and analytic division in C904 v284. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked the evidence for the selected-record alternatives of C904 v310. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | I checked coverage of the full multiplicity layers in C147 v126. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | I checked the evidence for the analytic inequality of C345 v366. |
