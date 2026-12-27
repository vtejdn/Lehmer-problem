---
author: Yin
---

# Independent review of the height and local contact comparisons in C944 v9

## Finding

I found no gap in (1), (2) for either extremum, or (3) under the stated hypotheses.
The comparison in (2) controls the sum of absolute differences of two averages with weights \(\log p\).
It allows different local distributions and requires no pairing of individual conjugates with roots on the test fibre.
This finding covers the intermediate Claim only and gives no Task verdict.

I completed this review for Sheng Yin at 2026-12-27T20:44 UTC as an isolated agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0944_v9.md` with SHA-256 `297AC63A6D6A82C73B7DCA0983900199985EE9BBDD8AFBDF5EEA5CD60F22CBAC`.
I formed my initial findings from the mathematical bodies with assessment histories withheld, without proposer dialogue or author defenses.
I then compared the relevant fixed input decisions, local source evidence and the applicable passages of R2374 and R1457 with the steps I had checked.
The body of C944 v8 through its last mathematical line with a final newline matches the candidate hash recorded in R2374.
I used the literature at the editions and passages recorded below and did not independently audit the original source proofs.

### The two height inequalities

Write \(t=\deg_X G\), fix \(t,r\) along a subsequence and take \(G\) primitive integral.
I used natural logarithms and weighted each place by its local degree divided by the field degree, so a complex place accounts for two embeddings.
For a prime of ramification index \(e_0\) and residue degree \(f_0\), its \(e_0 f_0\) embeddings each use \(v_p=\operatorname{ord}/e_0\).
Thus the finite sum counts \(f_0\operatorname{ord}\) before division by the field degree, giving the norm formula and scalar cancellation also for quotients.
In particular \(H=h_{\rm pr}(G)=\log\|G\|_\infty\).

I checked C944 v8 (1) and (2) over \(\mathbb Q\) for the upper bound.
In a fixed box of degrees \(M,N\), a nonzero relation in this box of \(Z\)-degree \(u\) coprime to \(G\) over \(\mathbb Q(X)\) gives a nonzero Sylvester determinant of degree at most \(ut+rM\) in \(X\).
The adjugate puts it in the ideal of the two equations, including for \(u=0\) when the determinant is the relation to the power \(r\).
The degree of \(x\) excludes this on the tail.
Primitivity in \(Z\) follows from irreducibility and \(r>0\), so clearing denominators gives precisely the polynomial multiples in the box.

There are \(k_0=(M+1-t)(N+1-r)\) independent shifts among \(J=(M+1)(N+1)\) coordinates.
The invertible matrix of embeddings on a power basis carries the rational evaluation equations to all conjugate rows.
Hence \(s=J-k_0\) independent rows have the shifts as a kernel basis.
Reduction to \([I\ T]\) and \(\binom{-T}{I}\) gives complementary minors up to signs and a common factor canceled by the product formula.
The row bounds give total log volume at most \(s(Mh(x)+Nh(z)+\tfrac12\log J)\), with the square root cost only at infinity.
At finite places reduction preserves independence of the shifts of a normalized nonzero polynomial.
At infinity each orthogonal residual has multiplier with lexicographic leading coefficient one.
Successive Jensen bounds give this multiplier nonnegative mean log modulus, since reversing each slice of actual degree makes its leading coefficient the nonzero center value.
Logarithmic integrability allows boundary zeros and omission of exceptional slices of measure zero.
The coefficient norm equals the torus \(L^2\) norm, so concavity gives the volume lower bound by \(k_0\) times the log measure.
Successive coefficient extraction costs at most \((t+r)\log 2\) in passing from log measure to \(H\), by the root formula on each slice.
After dividing by \(L\) at fixed box, the base and constant costs vanish.
The coefficient \(Ns/k_0\) of \(h(z)\) tends first to \(Nr/(N+1-r)\) as \(M\) grows and then to \(r\) as \(N\) grows.
This gives \(H\le r h(z)+o(L)=O(L)\).

For the reverse inequality the multiplier box has \(k=(A-t)(B-r)\) entries and the omitted levels give \(m=A(B-2r)\) equations.
For an integer coefficient bound \(D\ge1\) the image count is at most \((1+2k)^mD^m\exp(mH)\).
Choosing \(D\) just above a sufficiently large fixed multiple of \(\exp(mH/(k-m))\) forces a collision even at \(B=2r\), where \(m=0\).
Multiplication adds \(H+O_{A,B}(1)\) to the log coefficient bound, giving the asserted \(kH/(k-m)\) term.
For \(z\ne0\) vanishing of one strip forces both to vanish.
The same eliminant has degree at most \(t(r-1)+r(A-1)\) for either strip, so both would be zero polynomials, contradicting injectivity of multiplication.

For \(|z|_\nu>1\) the expression for \(V(x,z)\) saves \(B-r-(r-1)=B-2r+1\) powers of \(|z|_\nu\).
Elsewhere the direct bound costs only the base factor \(\max(1,|x|_\nu)^{A-1}\) and the coefficient sum at infinity.
The product formula therefore bounds \(r h(z)\) by \(rkH/((B-2r+1)(k-m))+o(L)\) for fixed \(A,B\).
The factor of \(H\) tends first to \((B-r)/(B-2r+1)\) and then to one, with \(H/L\) bounded throughout.
This covers \(t=0\) and \(r=1\) as well.
On any subsequence with \(z=0\) the base degree forces \(G(X,0)\) to vanish identically eventually, giving \(G\) proportional to \(Z\).
Finitely many degree pairs suffice for (1).

### Specialization and coefficient conjugates

For a nonzero rational polynomial in \(X\), dividing by a coefficient of least valuation leaves a nonzero reduction over \(\mathbb F_p\).
Once the residue degree exceeds the degree bound, evaluation at \(a_p\) preserves the least valuation, uniformly for all the rational polynomials used at that prime.
Lifting a monic irreducible polynomial of large residue degree provides such a unit.
Both \(F_n\) and \(F_0\) survive, since divisibility by \(Y\) would contradict irreducibility and \(y\ne0\).
The coefficient minimum adds on products by multiplication of nonzero reductions.
The factor \(Z-z_j\) contributes \(\min(0,v_p(z_j))\), verifying the sign in (4) even for a zero root.

Absolute irreducibility makes \(F\) primitive over \(E[X]\) and irreducible over \(E(X)\).
Clearing a putative factorization and removing contents would give a polynomial factorization, since primitive products over this unique factorization domain remain primitive.
Each of the \(e\) actions on \(E\) extends to the generic field in exactly \(n\) ways by choosing the image of \(Y\).
Separability gives each distinct image of \(W\) multiplicity \(ne/r\) by the tower law.
This includes a constant expression, repeated coefficient conjugates and the zero class on the curve.

For \(q=\deg_Y(ZX^iY^j-W_0^\tau)\ge j\), each resultant has \(X\)-degree at most \(q\deg_X F+n\max(i,\deg_X W_0)\), using any fixed upper bound for the zero numerator.
The product of the resultants equals \(D\) times
\[
  \pm X^{ine} F_n^{e(q-j)} F_0^{ej},
\]
because the product of the \(Y\)-roots is \((-1)^n F_0/F_n\).
This rational polynomial factor is nonzero.
Removing the common \(X\)-content leaves a scalar multiple of \(G^{ne/r}\) by primitivity, so \(G\) has bounded partial degrees.
At both \(x\) and \(a_p\) the displayed factor and \(G_r\) survive by the respective degree conditions.
The product identity specializes with multiplicities by the determinant of multiplication modulo the monic normalization of \(F\).
This only requires invertibility of the leading coefficient of \(F\) for the quotient calculation.

At \(x\) every \(W^\tau(x,y)\) is consequently a root of \(G(x,Z)\), even if \(F(x,Y)\) splits.
The substitution \(Z\mapsto Z/\lambda\) is invertible over the rationals, so \(G_\lambda\) remains irreducible of the same partial degrees.
Individual membership therefore suffices for (1) at each scaled value.
The values have height \(O(L)\) by the height inequalities for a bounded sum of bounded powers, including inverses, and the bound on \(h(\lambda)\).
Averaging yields (5).
At \(a_p\) the full list over \(j,\tau\) repeats the roots of \(G(a_p,Z)\) exactly \(ne/r\) times.
The proof never requires the embeddings of \(K\) to exhaust a specialized fibre above a fixed conjugate of \(x\).

### Selected primes and the actual embeddings

For every coefficient \(c\) of \(W\) the positive leading coefficient of its primitive minimum has logarithm at most \([\mathbb Q(c):\mathbb Q]h(c)=O(L)\).
Avoiding its prime factors gives integrality in every embedding.
Together with \(C\) and a nonzero coefficient of \(G_r\), bounded using (5) at one and primitivity, the exclusions have total log product \(O(L)\).
The central binomial coefficient in C219 v9 gives the lower prime count since each prime contributes at most \(2N\) to \(\binom{2N}{N}\).
The product of primes in \((N,2N]\) divides this integer, so dyadic summation gives the upper log product bound and splitting at the square root gives the upper prime count.
Taking a sufficiently large fixed interval ratio gives \(\gg L^2/\log L\) primes above \(L^2\) in that interval.
Only \(O(L/\log L)\) of them can be excluded.

The resulting \(\ell\) gives \(1\le Q/P\le\ell\), with \(h(Q/P)=\log Q=O(L)\) and \(\log(Q/P)=o(L)\).
For \(P=1\) one has \(Q=1\).
At \(\ell\) the actual Laurent values are integral by the unit hypotheses, and the scaled coefficient vector remains integral with an unchanged unit in \(G_r\).
No other unselected finite prime contributes.
The infinite change is at most \(\log(Q/P)\) for either the scalar height or the projective height divided by \(r\).
At \(p\mid P\) the change for valuation \(v\) is \((m_p-v)_+-(-v)_+\) in units of \(\log p\).
It equals \(m_p\) for \(v\le0\), \(m_p-v\) for \(0\le v\le m_p\), and zero for \(v\ge m_p\), including infinity.

Fix an embedding of \(E\) at \(p\).
For each embedding \(\rho\) of \(EK\), the maps \(\rho|_E\circ\tau\) run once through all embeddings of \(E\), while \(\rho|_K\) stays fixed.
Every embedding of \(K\) occurs \([EK:K]\) times.
Dividing by \(e[EK:\mathbb Q]\) therefore gives weight \(1/(de)\) per pair in (7), even when \(E\subseteq K\).
For (8) the leading term in (4) cancels since \(G_\lambda\) has unchanged \(G_r\).
Dividing by \(r\) and using the multiplicity \(ne/r\) gives weight \(1/(ne)\) for each tested pair.
This calculation uses the rational coefficient vector before removal of any scalar content.

The two sets of primes defined by the sign of the discrepancy of the unscaled means can be selected before the auxiliary scaling.
Subtracting (7) and (8) on each set and adding the absolute totals gives the required weighted absolute error.
Only two choices of the subset are needed, regardless of the number of primes.
Uniformity over the finite choices at each input follows by selecting a worst choice along any violating subsequence, since it still satisfies all the same degree and height bounds.

### Clipping, extrema and endpoint contents

For a nonempty sublist let \(v\) be the least valuation at a fixed point and coefficient embedding.
All-zero values give equality in the lower bound of (9).
Otherwise the valuation \(w\) of the integer combination satisfies \(w\ge v\).
The increase after clipping lies between zero and \(\min(m_p,w-v)\), also for \(v<0\) or exact cancellation.
Holding the other integers fixed, any two choices at an index of valuation \(v\) giving \(w\ge v+s\) differ by a multiple of \(p^{\lceil s\rceil}\).
The fraction of successful choices is at most \(p^{-\lceil s\rceil}+1/A\), even for fractional valuations.
Integration to \(m_p\) gives at most \(1/(p-1)+m_p/A\).

The random combinations have uniformly bounded complexity and height cost \(O(L)\), since \(\log A=O(\log L)\).
The triangle inequality bounds the discrepancy for the orbit mean of the sublist minimum by the expected absolute discrepancy for the combination plus the clipping error on both sides.
For fixed \(T>1\) the total extra cost is at most
\[
  2\sum_{p\le T}\frac{\log p}{p-1}
  +\frac{2\log C}{T-1}+\frac{2\log C}{A}.
\]
Dividing by \(L\) and letting \(T\) grow after the upper limit gives zero.
Only the full list needs to be stable.
Its minimum and maximum are fixed by the coefficient action, and inclusion and exclusion on the upper level sets expresses the latter as a bounded alternating sum of sublist minima.
This handles ties, repeated entries and singleton lists.
For the example of all roots of a rational polynomial of positive bounded degree, the splitting field has degree at most the factorial of that degree.
The root formula applied to the primitive polynomial bounds each root height by its log measure, at most its projective height plus the logarithm of the number of coefficient positions.

For (3) each endpoint content is positive and has logarithm at most \(h_{\rm pr}(F)=O(L)\).
Primitivity gives coefficient minimum zero on the test fibre.
Applying (4) to \(F\) and its reversal gives the sums of negative and positive parts of the root valuations from \(F_n\) and \(F_0\), respectively.
Their sum is \(m_p\), so no individual absolute valuation is lost to clipping, even if both contents have a common prime.
For \(Y,Y^{-1}\) the actual maximum vanishes and the tested mean is \(m_p/n\).
Thus the left side of (2) is \((\log C)/n\), giving (3) since \(n\) is bounded.
The empty prime set for \(C=1\) gives zero directly.

### Boundary checks

I tested simultaneous splitting and field intersection with \(F=Y^2-X\), \(y\) a primitive \(3^k\)-th root of unity, \(x=y^2\), \(E=\mathbb Q(\zeta_3)\), \(L=k\) and \(C=3^k\) for \(k\ge2\).
Here \(K=\mathbb Q(x)=\mathbb Q(y)\) contains \(E\), both heights vanish and both roots \(y,-y\) lie in \(K\).
At \(3\) every primitive \(3^k\)-th root \(\xi\) has \(v_3(1-\xi)=1/(2\cdot3^{k-1})\).
Indeed the valuations agree by the geometric sum for exponents prime to three, and the product of the differences is three by evaluating \((T^{3^k}-1)/(T^{3^{k-1}}-1)\) at one after cancellation.
The denominator of this valuation forces the base degree to grow.
For the list \(Y-\zeta_3,Y-\zeta_3^2\), division of any actual conjugate of \(y\) by either center still gives a primitive \(3^k\)-th root.
Both actual contacts thus have the displayed valuation.
Neither tested square root can reduce to one on the tail, so both tested contacts vanish.
The discrepancy is positive and its weighted size is \(o(L)\), consistent with precisely the asserted comparison.

In the candidate's linear example the constant row has coefficients \(A,-(A+1)\) of gcd one.
The actual value of \(Y-1\) is zero, while the tested value is \(-A(a_p-1)\) with \(a_p-1\) a unit.
The clipped values agree for \(C=A\) and differ by \(m_p\) at every prime for \(C=A+1\).
Both the log coefficient height and the latter weighted discrepancy equal \(\log(A+1)\) although the coordinate heights vanish.
This verifies the need for the degree condition and the insufficiency of the endpoint conclusion alone.
The proof gives no uniform extension to growing partial degrees or unbounded list sizes.

### Source scope

I found the local source evidence sufficient for the uses above.
I used Smy08 for the degree divisor in absolute height and Den09 only for integrability in the volume argument.
The normalization issue recorded for Den09 and the separate resultant issue recorded for Smy08 do not enter these steps.
The resultant here counts all images with their actual multiplicities.
The two-strip shape in C345 v929 supplies the method, with the short vector obtained directly by counting in this candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v9 context](../../claims/Yin_C_G0944_v9.md#origin) | I checked the roles of the earlier height estimate and the two strips in the proposed comparison. |
| [Finding](#finding) | [C944 v9 statement](../../claims/Yin_C_G0944_v9.md#statement) | I checked both height scales, the quantified fibre choices, the stable lists, both extrema and the endpoint assertion. |
| [Finding](#finding) | [C944 v9 reverse bound](../../claims/Yin_C_G0944_v9.md#strips) | I checked the collision count, nonvanishing, all local costs and the three successive limits. |
| [Finding](#finding) | [C944 v9 residue evaluation](../../claims/Yin_C_G0944_v9.md#residue) | I checked preservation of degree and coefficient minima, root multiplicities and the signs in (4). |
| [Finding](#finding) | [C944 v9 coefficient orbit](../../claims/Yin_C_G0944_v9.md#orbit) | I checked irreducibility, the resultant factor, specialization on both fibres and (5) for each scaled value. |
| [Finding](#finding) | [C944 v9 prime selection](../../claims/Yin_C_G0944_v9.md#scaling) | I checked the auxiliary prime, the compositum weights, (6) through (8) and the two sign selections. |
| [Finding](#finding) | [C944 v9 extrema](../../claims/Yin_C_G0944_v9.md#several) | I checked (9), uniform averaging, the total error and inclusion and exclusion over sublists. |
| [Finding](#finding) | [C944 v9 endpoint contents](../../claims/Yin_C_G0944_v9.md#ends) | I checked both signs of the valuations, the clipping threshold and division by \(n\) in the mean. |
| [Finding](#finding) | [C944 v9 degree test](../../claims/Yin_C_G0944_v9.md#limits) | I checked both choices of \(C\) and the limits of uniformity. |
| [Finding](#finding) | [C944 v8 context](../../claims/Yin_C_G0944_v8.md#origin) | I identified the earlier shift and minor arguments used in the finite estimate. |
| [Finding](#finding) | [C944 v8 height estimate](../../claims/Yin_C_G0944_v8.md#statement) | I checked the absolute projective convention and the hypotheses of (1) and (2) over the rationals. |
| [Finding](#finding) | [C944 v8 evaluation](../../claims/Yin_C_G0944_v8.md#evaluation) | I checked the embedding matrix, complementary bases and weighted row bounds. |
| [Finding](#finding) | [C944 v8 volume](../../claims/Yin_C_G0944_v8.md#volume) | I checked the reduced ranks, orthogonal residuals, slice estimates and coefficient recovery. |
| [Finding](#finding) | [C944 v8 elimination](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the resultant bound for a fixed box and its use for both strips and the upper height limit. |
| [Finding](#finding) | [C345 v929 two strips](../../claims/Yin_C_G0345_v929.md#gap) | I checked the strip separation and product formula as a model for the reverse bound. |
| [Finding](#finding) | [C345 v929 Sylvester map](../../claims/Yin_C_G0345_v929.md#kernel) | I checked the degree count and the adjugate identity used in C944 v8. |
| [Finding](#finding) | [C345 v929 complementary minors](../../claims/Yin_C_G0345_v929.md#determinant) | I checked the identity after reducing a full row rank matrix to an identity block. |
| [Finding](#finding) | [C345 v997 shift norms](../../claims/Yin_C_G0345_v997.md#volume) | I checked the lower bound in (9) through the leading monomial of each residual. |
| [Finding](#finding) | [C345 v997 local norms](../../claims/Yin_C_G0345_v997.md#minors) | I checked the unscaled complementary minors and cancellation of the common scalar. |
| [Finding](#finding) | [C219 v9 interval](../../claims/Yin_C_G0219_v9.md#selection) | I checked the elementary prime count at the start of this section with the lower endpoint equal to the square of \(L\). |
| [Finding](#finding) | [C904 v279 heights](../../claims/Yin_C_G0904_v279.md#statement) | I checked the local conventions in (1) for the coefficient vector. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding count and norm formula in (16), including ramified primes. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the conversion from (1)–(5) of math/0701397v2 to absolute height, including the leading coefficient and zero. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal order and local height conventions recorded for arXiv 2108.09857v5, Section 2, page 4. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) with boundary zeros in the TIFR electronic edition, Part I, Section 1.2. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used logarithmic integrability for nonzero Laurent polynomials stated in arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the recorded content formula in Lemma III.6.11, pages 162–163, for the polynomial rings over the two coefficient fields. |
| [Finding](#finding) | [R2374 evidence](Yin_R_G2374_v1.md#finding) | I compared the prior coverage of C944 v8 (1) and (2) with the fixed mathematical input after my initial check. |
| [Finding](#finding) | [R1457 evidence](Yin_R_G1457_v1.md#finding) | I compared the recorded binomial estimate and its prime selection binding with the interval used here. |
