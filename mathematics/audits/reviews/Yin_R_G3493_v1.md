---
author: Yin
---

# Sharp positive moment bounds for real exterior nodes in C1039 v14

## Finding

At 2027-01-01T22:51 UTC I found **no mathematical gap** in the full intermediate statement and argument of [C1039 v14](../../claims/Yin_C_G1039_v14.md#statement).
I reviewed the entire working file with SHA-256 `3391735F1CCB5FCF5A591EA21584DAA9CC5887285CDAC157D22298EDE999D285`.
I was the isolated reviewing agent for Sheng Yin and had no role in developing the proof.
The assignment identified the fixed candidate, the two clarified input conventions and the scope of the common question.
I formed my initial findings from the candidate and the cited mathematical bodies before consulting the selected decisions, earlier findings or source inspections.
I used no development discussions or author defenses.
This review makes no Task decision.

### Uniform bounds and pole removal

Write \(1\le R,S\le M\).
The list contains at most two parameters, with opposite signs when both occur, and \(M^{-2}\le b\le1\).
Each retained factor contributes \(1/t-t\) to \(C\) and has unit modulus on the circle.
Omitted endpoints contribute zero to \(C\) and a factor of one to \(b\).
Thus \(C+b^{-1}-b\) equals \(2L(R)\) for even \(N\) and \(U(R,S)\) for odd \(N\), including the empty product.

On the circle \(\Re H=|z+b|^2=|T|\).
For \(1<x\le R\) the factor indexed by \(r\) is nonpositive at \(1/x\).
For \(-S\le x<-1\) either \(N-1\) is odd with positive product or \(N-1\) is even with nonpositive product.
The other factor, when present in either sign test, is positive.
This gives \(T(x)\ge0\), with equality at \(x=1/t\) for each retained \(t\).
The even \(m\ge N-2\) gives \(|x|^m\ge m(|x|-1)\), so \(A\) covers the possible deficit of \(H\) on the negative interval at cost \(2b/m\).

In \(B(1/z)\) the factor at \(t\) is \(\operatorname{sgn}(t)(tz-1)/(z-t)\), regular at zero.
The other denominator at \(t\) has modulus \(r+s\ge2/M\) when present.
Consequently \(A_t\) is real and \(|A_t|\ll_M u^{N-1}(1-u^2)\) for \(u=|t|\), also when the pole is removable.
Subtracting the indicated principal parts removes every finite pole.
On the circle put \(v=\Re(\operatorname{sgn}(t)z)\).
Multiplying the real part of \(1/(z-t)\) by \(\operatorname{sgn}(t)\) gives \((v-u)/(1+u^2-2uv)\).
This increases from \(-1/(1+u)\), and its numerator is at most \(1-u\).
Since \(|1-uz^2|^2\le4|z-t|^2\), the geometric numerator of \(K\) gives the claimed majorant of the absolute real part.
The Fourier coefficients of \(|K|^2\) are nonnegative sums of products and vanish at odd frequencies.
Thus \(J_t\) has degree \(2h-2<N\) and on the real exterior is at least \(J_t(1)=1+4/(1-u)\), sufficient for either sign of the residue.

The constant Fourier coefficient of \(|K|^2\) is \((1-u^{2h})/(1-u^2)\).
Using \(1-u^h\ge h(1-u)u^{h-1}\), I obtain
\[
 |A_t|J_t(0)\ll_M (1-u)u^{N-1}+u^{N-h}/h,\qquad
 |A_t/t|\ll_M(1-u)u^{N-2}.
\]
Both are \(O_M(1/N)\) uniformly up to a parameter approaching the unit circle.
The principal part subtraction contributes \(+A_t/t\) at zero and no polynomial term at infinity.
The expansion \(B(1/z)=b-bC/z+O(z^{-2})\) therefore leaves the coefficients \(-b\) and \(bC-2b^2\) at degrees \(N+1\) and \(N\).
Poisson averaging preserves the real part of this polynomial throughout the closed disk, with point masses at the boundary.
Integrating uses only the prescribed moments and gives \(0\le1-b^2+bC-bc+O_M(1/N)\).
Division by \(b\) is uniform and the estimate has no dependence on the number, locations or separation of the support points.

Negation for even \(N\) interchanges the endpoints, preserves \(a_N\) and negates \(a_{N+1}\).
For odd \(N\) the middle term of the lower test is nonnegative on the real line and has boundary modulus \(|1-z|^2\).
The last term covers the deficit for \(x>1\) since \(N-1\) is even.
Poisson averaging and integration give \(2-2a_N+c+2/(N-1)=c+2/(N-1)\) for the real part.
This proves both sides of (2) for the stated complex moments.

### Exact interior values and boundary limits

For a positive interior target \(R>1\), so \(b<1\).
Choose \(c'>c\) sufficiently close to the upper endpoint that \(0<w<1\) and, when \(-s\) occurs, \(w>r\).
The v10 symbol has polynomial part \(z+c'\) at infinity and boundary norm strictly below one since the difference of the squared denominator and numerator moduli of \(p\) is \((1-b^2)(1-w^2)\).
Multiplication by \(1-tz\) cancels the corresponding denominator in \(1/B(1/z)\) with a minus sign.
In \(\gamma'_t\) the factor \(t^{-1}(t^{-1}-t)\) is positive and each opposite-sign factor in the denominator is positive.
Also \(p(r)>0\) and \(b-ws=s(r-w)<0\) when the negative parameter occurs.
Hence every \(\gamma'_t>0\).

The function \(\Phi-(z+c')+\sum_t\gamma'_t/(1-tz)\) is regular outside and on the circle and vanishes at infinity.
It has only negative Fourier indices, so the coefficients of \(\Phi\) at indices \(j\ge0\) are \(c'\mathbf1_{j=0}+\mathbf1_{j=1}-\sum_t\gamma'_t t^j\).
Pairing with two reversed finite polynomials and applying Cauchy–Schwarz bounds the corner norm by the strict symbol bound.
Giving this matrix weight \(c/c'\) and the norm-one exchange on the first two coordinates weight \(1-c/c'\) preserves strictness and gives the proposed positive coefficients.
The masses \(\gamma_t t^n\) are positive because negative parameters occur only at even \(n=N+1\).
Additional exterior nodes with coefficient zero leave the operator unchanged.

For fixed endpoints and target the geometric tail of the corner entries is summable.
Taking a fixed large corner first makes twice the omitted tail smaller than the strict margin, and the summed errors of v10 (6) give an operator error \(o(1)\) by the shift bound.
This leaves a positive lower bound independent of large \(n\).
The residual mass tends to one through real values, so the phase in v10 is one.
The off-diagonal change in the grid construction costs at most \(2n\sum_{j=1}^n|m_j|/(L-n)\), small for any sufficiently large fixed ratio \(L/n\).
The two consecutive Gram submatrices have equal determinants, giving the same squared length for the two orthogonal residual vectors.
Mapping one residual vector to the other extends the shift using only field operations.
Counting \(L-j\) terms gives \(1-j/L\), canceling the division in \(d_j\).
Sampling at order \(2L\) gives no aliasing through \(n<L\) and retains strict positivity from the added constant.
Even grid order also permits the reflection for a negative even-index target.

On torsion support \(a_N=1\) forces \(z^N=1\) at each positive mass by equality in the real part bound, whence \(a_{N+1}=a_1=0\).
Equal masses on the \(N\)-th roots realize zero and cover every degenerate interval.
Interior approximation gives each closed endpoint as a limit along the prescribed parity.
The grid constant can depend on the interior target and exact attainment of a nonzero endpoint is left open.

### Arithmetic and the two denominators

The inverse pairs are distinct since a root at either sign of one would contradict irreducibility and positive measure.
A real trace gives real inverse roots or a pair on the circle.
Each trace specifies just one pair, so interpolation after the half-tolerance shift and sufficiently close rational approximation puts every value strictly above its assigned weight within the stated tolerance.
Every embedding permutes these trace values as a list, giving totally positive weights, and the weighted power sums are fixed by the rational splitting group.
For \(A_*=\max(R,S)\) and \(B_*=2+2R+2S\) the total error through \(n\) is bounded by
\[
 (n+1)\left((\deg P)(A_*/B_*^2)^n+\sum_t\gamma_t|t|^n\right).
\]
The second term allows for the duplicate intended masses on the reciprocal partners.
Both this error and the mass on the original roots decay exponentially for fixed input, as v10 requires.

Rational residual data and a rational positive grid offset give rational Laurent coefficients.
All conjugates of a sampled weight are positive grid values and every power sum is rational.
Reflection preserves the hypotheses on \(P\) and reverses the next moment at even \(N\).
At an interior zero, opposite rational targets admit a common sufficiently large even grid and rational positive mixing proportions, retaining every original root.

The identity \(L(x)=2\sinh(\log x)\) gives \(L(RS)\ge L(R)+L(S)\).
The common limiting interval is therefore \([0,2L(R)]\).
One fixed signed reciprocal must work for all sufficiently large indices of both parities, so it must be positive and cannot exist for \(R=1\).
For \(R>1\) the reciprocal of \(\lfloor1/(2L(R))\rfloor+1\) is strictly interior for both parities.
This proves (3) and leaves the possible equality at an integral lower bound undecided.

### The integer family

The trace recurrence gives \(Q_j(2\cos\theta)=2\cos(j\theta)\) and monicity for \(j\ge1\).
Factoring the quadratic in the formal logarithm gives the displayed power sum.
For degree \(l-j\) the \(i=0\) coefficient contains \(\binom lj\), and for \(i>0\) the identity \(\frac l{l-i}\binom{l-i}i=\frac li\binom{l-i-1}{i-1}\) exhibits a factor \(l\).
For \(1\le j\le k\) these rational polynomials have zero constant term, so a multiple of twice their common coefficient denominator gives even integers simultaneously.
Descending monic corrections preserve every higher coefficient.
The last correction gives constant term two modulo four, exactly the monic Eisenstein hypotheses at two.

The relative error against \(2\delta^l\) is at most \(\delta^{-l}+\delta^{-k}/(\delta-1)<1\) for sufficiently large \(l\).
Strict alternating signs give \(l\) distinct simple roots in the open subintervals.
At fixed \(\varepsilon\) the angular interval \(0<\theta<\arccos(1/\delta)\) supplies a positive proportion of traces above \(2+2\varepsilon\), and another open angular interval supplies interior traces in \((-2,2)\).
An interior embedding rules out a root of the lift quadratic in the degree \(l\) trace field, giving degree \(2l\) and irreducibility of the monic integral reciprocal lift.
The lower endpoint \(-2\) is excluded and all expanding roots are positive.
Transitivity would send any collision of equal nonzero powers of distinct conjugates to a collision involving the unique largest modulus, which is impossible.
The orbit thus retains the full degree.

Each high trace contributes more than \(\operatorname{arcosh}(1+\varepsilon)\), while \(\log R\le\operatorname{arcosh}(1+2\varepsilon)\).
Taking the degree sufficiently large at each rational \(\varepsilon\) before letting it decrease to zero permits \(m(P_l)>1/\varepsilon\).
The full v10 disk has positive center bounded by its radius \(2\sinh m(P_l)\), which tends to infinity.
Thus \(+1\) lies strictly inside eventually, giving \(D(P_l)=1\) with variation tending to one for each such fixed polynomial.
At the same time (3) forces \(D_+(P_l)\to\infty\).
This separates the two weight conditions at growing total measure and supplies no sequence of positive measures tending to zero.

### Source evidence and limits

I found the local source evidence sufficient at the interfaces used.
I matched the clarified v10 and v11 bodies before assessment history, with one final newline, to the hashes in their selected decisions.
At the disk center v10 gives the constant \(p=b\), and v11 expressly permits only finite lists at each index.
The earlier findings corroborate those conventions within their recorded scopes.
The nonreal example in v11 and the earlier trace rounding serve as comparisons only.

I accepted the recorded Mil22 splitting-field statements over \(\mathbb Q\) for fixed fields, conjugate orbits and degrees, and the corrected monic statement of Con26d Theorem 4.1.
Den09 supplies the normalized natural logarithmic integral.
After removing any monomial at zero, the centered formula in Hay59 cancels the interior root logarithms in \(\log|P(0)|\), retaining the leading coefficient and every exterior logarithm with multiplicity.
Circle zeros are integrable and contribute zero.
The Hankel, Blaschke and Fejér conventions agree with the explicit calculations.
I used the cited local inspections without a new audit of the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1039_v14.md#origin) | I checked the real exterior support restriction and the nonreal traces in the v11 comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v14.md#statement) | I checked finite support, the complex moments, both parities, the limiting sets, exact interior quantifiers and the denominator assertions. |
| [Finding](#finding) | [Real signs](../../claims/Yin_C_G1039_v14.md#test) | I checked the factors, omitted endpoints, boundary equality, exterior signs and the even correction. |
| [Finding](#finding) | [Pole removal](../../claims/Yin_C_G1039_v14.md#poles) | I checked (5) and (6), the majorant, all principal parts, the three relevant coefficients and uniformity in the nodes. |
| [Finding](#finding) | [Lower endpoints](../../claims/Yin_C_G1039_v14.md#lower) | I checked even reflection and the odd polynomial on the whole support. |
| [Finding](#finding) | [Attainability](../../claims/Yin_C_G1039_v14.md#attain) | I checked both residue signs, strict contraction, parity of the masses, the real grid and passage to the endpoints. |
| [Finding](#finding) | [Arithmetic realization](../../claims/Yin_C_G1039_v14.md#trace) | I checked paired weights, the summed errors, rationality at all orders, total positivity, interior zero and the intersection giving (3). |
| [Finding](#finding) | [Arithmetic family](../../claims/Yin_C_G1039_v14.md#example) | I checked the coefficient progression, rounding, root counts, field degree, powering, growth of measure and both denominators. |
| [Finding](#finding) | [C1039 v10 statement](../../claims/Yin_C_G1039_v10.md#statement) | I checked the finite union, moment normalization, total variation, signed reciprocal and interior scope. |
| [Finding](#finding) | [C1039 v10 matrices](../../claims/Yin_C_G1039_v10.md#toeplitz) | I checked the index sum, transpose and Hermitian convention for the residual moments. |
| [Finding](#finding) | [C1039 v10 disk](../../claims/Yin_C_G1039_v10.md#disk) | I checked the derivative, strict symbol bound, residue convention, Fourier pairing and constant center case. |
| [Finding](#finding) | [C1039 v10 finite matrix](../../claims/Yin_C_G1039_v10.md#residual) | I checked (6), the phase, the tail estimate and the margin in (7) with unused exterior coefficients zero. |
| [Finding](#finding) | [C1039 v10 grid](../../claims/Yin_C_G1039_v10.md#grid) | I checked the shift extension, coefficient recovery, positive sampling, linear size and free choice of a larger grid constant. |
| [Finding](#finding) | [C1039 v10 rationality](../../claims/Yin_C_G1039_v10.md#rational) | I checked rational field operations, grid conjugates and exact rational sums at all powers. |
| [Finding](#finding) | [C1039 v10 criterion](../../claims/Yin_C_G1039_v10.md#criterion) | I checked the strict signed unit test for an irreducible monic input of large measure. |
| [Finding](#finding) | [C1039 v11 conventions](../../claims/Yin_C_G1039_v11.md#statement) | I checked the finite additional support, nonzero totally positive weights, all rational moments and fixed denominator convention. |
| [Finding](#finding) | [C1039 v11 comparison](../../claims/Yin_C_G1039_v11.md#example) | I checked the trace sign and sum argument showing that this earlier family has nonreal traces. |
| [Finding](#finding) | [C1036 v9 measure](../../claims/Yin_C_G1036_v9.md#statement) | I checked the natural logarithmic root sum with leading coefficient and multiplicities. |
| [Finding](#finding) | [C917 v224 Poisson averages](../../claims/Yin_C_G0917_v224.md#kernel) | I checked the geometric series for each nonnegative power and the point mass at a boundary point. |
| [Finding](#finding) | [C917 v221 recurrence](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the integral initial values and the recurrence for the inverse pair. |
| [Finding](#finding) | [C917 v209 trace polynomials](../../claims/Yin_C_G0917_v209.md#moments) | I checked the same normalization underlying the recurrence cited in v221. |
| [Finding](#finding) | [C901 v187 comparison](../../claims/Yin_C_G0901_v187.md#round) | I checked the comparison with rounding in a monic trace basis and the distinct interval used there. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the 2022 book statements in Propositions 2.7, 2.24 and 3.2, Theorem 3.10 and Remark 3.14 for the rational splitting field. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the corrected monic Theorem 4.1 on pages 3–4 against divisibility by two and the constant term modulo four. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading term and allowing zeros on the circle. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary terms in the electronic edition, Part I, pages 3–4. |
| [Finding](#finding) | [Par88 U001](../literature/Par88/Yin_U001.md#par88-u001) | I identified the source unit cited for the matrix convention in v10. |
| [Finding](#finding) | [Par88 Fourier indices](../literature/Par88/Yin_U001.md#hankel-symbol-conventions) | I checked Chapter 3, pages 29–31, for linear reversal and the nonnegative Fourier indices of Approach A. |
| [Finding](#finding) | [Tao09 Fejér weights](../literature/Tao09/readme.md#fejer) | I checked the attribution to Exercise 26 and the normalization of the finite squared sum. |
| [Finding](#finding) | [Smy71 factors](../literature/Smy71/Yin_U001.md#smy71-inner-products) | I checked the Section 3 finite product convention up to unimodular constants. |
| [Finding](#finding) | [C1039 v10 decision](../../claims/Yin_C_G1039_v10.md#decision-attainable-disk-and-denominator-criterion) | I checked the selected scope and matched the clarified body digest after the initial review. |
| [Finding](#finding) | [C1039 v11 decision](../../claims/Yin_C_G1039_v11.md#decision-positive-weights-and-dominant-roots) | I checked the selected finite support scope and matched the clarified body digest after the initial review. |
| [Finding](#finding) | [R3476](Yin_R_G3476_v1.md#finding) | I checked the recorded coverage of the v10 corner, grid and arithmetic interfaces. |
| [Finding](#finding) | [R3477](Yin_R_G3477_v1.md#finding) | I compared the recorded constant case with the clarified center formula in v10. |
| [Finding](#finding) | [R3478](Yin_R_G3478_v1.md#finding) | I checked the finite support qualification in the earlier v11 finding. |
| [Finding](#finding) | [R3479](Yin_R_G3479_v1.md#finding) | I checked the recorded scope of the finite lists and denominator quantifiers in v11. |
