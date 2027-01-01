---
author: Yin
---

# Sharp moment bounds with real exterior nodes in C1039 v14

## Finding

At 2027-01-01T22:48 UTC I found **no mathematical gap** in the full intermediate proof of [C1039 v14](../../claims/Yin_C_G1039_v14.md#statement).
I checked the entire working file `mathematics/claims/Yin_C_G1039_v14.md` with SHA-256 `3391735F1CCB5FCF5A591EA21584DAA9CC5887285CDAC157D22298EDE999D285`.
The two sharp intervals concern limits at fixed endpoints and fixed parity.
The exact realizations concern interior targets, and their grid constants may depend on the target and the fixed input.
The reciprocal examples have diverging total measure and separate the two denominator conditions.
This review gives no Task verdict on the uniform positive gap or arbitrarily small positive measures.

I was a separate Codex reviewer for Sheng Yin in a fresh context and took no part in developing the proof.
The assignment identified the two earlier input clarifications and supplied the mathematical scope.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld.
I then compared the relevant input decisions, review passages and local source evidence at the interfaces below.
I received no development dialogue, author defense or prior verdict on v14.

### Signs and the uniform error

Write \(1\le R,S\le M\) and use the candidate's list \(I\) with unit entries omitted.
A factor indexed by \(t\) has value \(|t|\) and logarithmic derivative \(t-1/t\) at zero.
Thus \(b\ge M^{-2}\) and \(C\) is \(L(R)\) for even \(N\) and \(L(R)-L(S)\) for odd \(N\), including empty lists.
On the circle each factor has modulus one, so \(\Re H=|z+b|^2=|T|\).
For \(1<x\le R\) we have \(1/x\ge r\), so the factor indexed by \(r\) is nonpositive and any factor indexed by \(-s\) is positive.
For \(-S\le x<-1\) and even \(N\), the product is positive and \(x^{N-1}<0\).
For the same interval and odd \(N\), \(1/x\le-s\) makes the factor indexed by \(-s\) nonpositive.
Any factor indexed by \(r\) stays positive and \(x^{N-1}>0\).
These give \(T(x)\ge0\) in all cases.
The even \(m\ge N-2\) makes \(A\) nonnegative in real part on the circle and offsets \(2b(|x|-1)\) on the negative interval by the binomial inequality.
Its degree is below \(N\) and its constant costs at most \(2/(N-2)\).

In \(B(1/z)\) the residue of the factor at \(t\) is \(\operatorname{sgn}(t)(t^2-1)\).
Any second factor there has modulus \((1+rs)/(r+s)\le M\).
Thus the real residues satisfy (5) with \(|t+b|^2\le4\), also when the pole cancels.
For \(u=|t|\), the real part of \(1/(z-u)\) on the circle is increasing in \(\Re z\), with minimum \(-1/(1+u)\) and upper bound \((1-u)/|z-u|^2\).
Reflection gives (6) for either sign.
The geometric numerator of \(K\) has modulus at least \(1-u^h\), while \(|1-u z^2|^2\le4|z-t|^2\) on the circle.
The Fourier coefficients of \(|K|^2\) are nonnegative and supported at even indices up to \(2h-2\) in absolute value.
Consequently \(J_t\) dominates the absolute real part required on the circle and on the real exterior has value at least \(J_t(\pm1)=1+4/(1-u)\).

The constant of \(|K|^2\) is \((1-u^{2h})/(1-u^2)\).
Multiplication of the resulting \(J_t(0)\) by (5) bounds the cost by a constant depending only on \(M\) times
\[
  (1-u^2)u^{N-1}+\frac{4(1-u)u^{N-1}(1+u^h)}{1-u^h}
  \le \frac{2}{N}+\frac{8u^{N-h}}{h}.
\]
Here \(1-u^h\ge h(1-u)u^{h-1}\), which keeps the estimate uniform even as a pole approaches the circle.
The constant \(A_t/t\) from subtracting the pole costs \(O_M(1/N)\) by \((1-u)u^{N-2}\le1/(N-1)\).
There are at most two poles, and \(T(0)=0\) since all retained \(t\) are nonzero.

After cancellation \(G\) is polynomial, so the Poisson probability reproduces its real part in the disk and point masses cover the boundary.
At infinity \(B(1/z)=b-bC/z+O(z^{-2})\) gives coefficients \(-b\) and \(bC-2b^2\) in degrees \(N+1\) and \(N\).
The lower degree corrections affect the real integral only through the constant.
Thus (1) gives \(0\le1-b^2+bC-bc+O_M(1/N)\), uniformly in the node count and without a reality assumption on \(a_{N+1}\).
Division by \(b\) gives \(2L(R)\) or \(U(R,S)\) as the upper endpoint.
For even \(N\) reflection preserves \(a_N\), negates \(c\) and exchanges \(R,S\).
For odd \(N\) the lower test uses \(\Re(2-2z)=|1-z|^2\) on the circle and \(x^{N-1}\ge0\) on the real line.
Its last term compensates \(2(x-1)\) for \(x>1\), and all three terms are nonnegative for \(x<-1\).
The real integral is \(2-2a_N+c+2/(N-1)=c+2/(N-1)\).
This proves both lower estimates, including the cases with an endpoint equal to one.

### Sharpness and the finite grid

After reflection for a negative even target, a positive interior target requires \(R>1\).
Then \(0<b<1\), and one can choose \(c'>c\) so close to \(C+1/b-b\) that \(r<w<1\).
On the circle the squared denominator modulus of \(p\) exceeds the squared numerator modulus by \((1-b^2)(1-w^2)>0\).
At infinity \(\Phi=z+c'+O(1/z)\).
The exterior poles come from the factors of \(B(1/z)\), and multiplication by \(-(1-tz)\) gives exactly the displayed coefficient \(\gamma'_t\) of v14.
Indeed \((1/t)(1/t-t)>0\) and every other factor evaluated at \(t\) is positive.
We have \(p(r)>0\), and when \(-s\) occurs its numerator is \(s(r-w)<0\) with positive denominator.
Hence \(\operatorname{sgn}(t)p(t)>0\) for each retained node.

Subtracting \(z+c'\) and adding \(\sum_t\gamma'_t/(1-tz)\) leaves only negative Fourier indices.
The Fourier coefficient of index \(i+j\) for \(i,j\ge0\) therefore gives the corner entry at \((i,j)\), with the minus sign on the rank terms.
Integration against \(f(1/z)g(1/z)\) bounds the bilinear norm by \(\|\Phi\|_\infty<1\), which also bounds the operator norm by conjugating the first test vector.
At zero target with zero coefficients the corner operator interchanges the first two coordinates and kills the rest, so its norm is one.
Giving the strict contraction weight \(c/c'\) in the convex combination preserves strictness and gives the required \(\gamma_t>0\).
The mass \(\gamma_t t^n\) is positive because a negative \(t\) occurs only for even \(n=N+1\).

The ideal residual at offset \(j>0\) is the corner coefficient of index \(n-j\).
Its tail beyond any fixed corner size has summable geometric decay, and the two disjoint opposite corners together have norm at most the strict contraction norm.
Each omitted partial diagonal has norm at most its coefficient modulus.
Choosing the corner size first and then \(n\) large gives a fixed positive margin, since the diagonal tends to one and the perturbation in v10 (6) costs at most twice its summed error.
Unused exterior nodes have zero corner coefficients.
The real residual mass is eventually positive, so the phase in v10 is one.

For grid parameter \(L=\lceil K n\rceil\), the off-diagonal change from dividing by \(1-j/L\) costs at most \(2n\sum_{j=1}^n|m_j|/(L-n)\) in the notation of v10.
The bounded sum allows any sufficiently large fixed \(K\), leaving room for a small positive rational diagonal subtraction.
The shift on the first \(n\) Gram vectors is isometric.
The two complementary projection errors have equal positive squared lengths because the full Gram determinant is divided by equal leading and trailing principal determinants of size \(n\).
Mapping one error to the other thus gives a unitary extension using only rational linear systems for rational data.
The \(L-j\) terms at frequency \(-j\) in the squared norm recover the factor \(1-j/L\), and the added constant restores the mass and makes the density strictly positive.
Sampling on the \(2L\)-th roots is exact through \(n\) since \(L-1+n<2L\).
This gives a positive grid also for real data and preserves the grid under reflection.

Equal masses on the \(N\)-th roots realize zero.
Conversely a probability on torsion alone with \(a_N=1\) requires \(z^N=1\) throughout its support, giving \(a_{N+1}=a_1=0\).
Interior approximation along increasing indices of either fixed parity supplies the endpoint limits, with zero covering degenerate intervals.
This argument needs no uniform grid constant as the target approaches an endpoint.

### Rationality and the two denominators

Irreducibility and positive measure exclude roots of unity, including the self-inverse roots.
Each real trace gives one distinct inverse pair, either real or on the circle, by \(X^2-tX+1=0\) for trace \(t\).
Negating the roots preserves these hypotheses and multiplies moment \(j\) by \((-1)^j\).
Interpolation at the distinct real traces after adding half the tolerance, followed by sufficiently accurate rational coefficient approximation, gives strict increases of less than the tolerance even at the zero prescriptions.
Every embedding permutes the traces, so every resulting value is totally positive.
The same rational polynomial on all pairs makes each weighted power sum on the original roots invariant in a finite splitting field over \(\mathbb Q\).

For \(d=\deg P\), \(A=\max(R,S)\) and \(B_0=2+2R+2S\), the total error through \(n\) is at most
\[
  d(n+1)(A/B_0^2)^n+(n+1)\sum_{t\in I}\gamma_t |t|^n.
\]
The second term allows for the extra member of each weighted pair.
Both terms decay exponentially for fixed input, as does the total mass on the original roots.
Thus the required perturbation is valid, and rational targets leave rational residuals.
The grid polynomial then has rational Laurent coefficients, so each conjugate grid weight is positive and the sum at every nonnegative power is rational by permutation of the grid.
For interior zero at even \(N\), rational targets of opposite signs admit positive rational mixing proportions and a common sufficiently large \(K\).
Both lists give positive mass to every original root, so their mixture does as well.

The fixed signed reciprocal must belong to both limiting intervals.
Writing \(u=\log R\) and \(v=\log S\) gives
\[
 U(R,S)-2L(R)=2\sinh u(\cosh v-1)+2\sinh v(\cosh u-1)\ge0.
\]
The intersection is \([0,2L(R)]\), ruling out a nonzero choice for \(R=1\).
For \(R>1\) necessity gives the lower bound in (3), and the reciprocal of \(\lfloor1/(2L(R))\rfloor+1\) is strictly inside both intervals.
Taking the larger threshold for the two parities gives the required single sign and denominator for every sufficiently large \(N\).
No equality case at the positive endpoint is needed.

### The rounded trace family

The recurrence with \(Q_0=2\) and \(Q_1=X\) gives the Laurent identity by induction, so \(T_j\) is monic for \(j\ge1\) and takes the values \(2\delta^j\cos(j\theta)\) at \(a+2\delta\cos\theta\).
Factoring the quadratic generating the logarithm gives the sum of two powers in the expansion of \(T_l\).
For \(1\le j\le k\) the term \(i=0\) in the coefficient of \(X^{l-j}\) contains \(\binom lj\).
For \(1\le i\le j/2\) the identity
\[
  \frac l{l-i}\binom{l-i}{i}=\frac l i\binom{l-i-1}{i-1}
\]
leaves an explicit factor \(l\) times a rational polynomial in \(l\) after the remaining binomial expansion.
Thus for fixed rational \(\varepsilon\) and fixed \(k\) all these coefficients are even integers on the stated progression with \(l>2k\).

In descending degree, adding a multiple of the monic \(T_j\) with multiplier of modulus at most one preserves the higher coefficients and makes the coefficient of degree \(j\) even.
A constant correction of modulus at most two gives residue two modulo four, so monic Eisenstein at two applies to \(S_l\).
The uniform change divided by \(2\delta^l\) is at most \(\delta^{-l}+\delta^{-k}/(\delta-1)<1\) for large \(l\).
Alternation at the \(l+1\) extrema gives \(l\) distinct interior roots in disjoint intervals and exhausts the degree.
There are \(l\arccos(1/\delta)/\pi+O(1)\) grid intervals wholly within \(0<\theta<\arccos(1/\delta)\).
Their roots exceed \(2+2\varepsilon\), and a fixed open angular subinterval also gives traces in \((-2,2)\) for each fixed \(\varepsilon\).

For a trace root \(t\), irreducibility gives an embedding of \(\mathbb Q(t)\) into \(\mathbb R\) taking \(t\) to an interior trace.
A root of \(X^2-tX+1\) in that field would then give a real root at the interior trace, which is impossible.
A lifted root generates a field containing its trace, so the extension degree over \(\mathbb Q\) is \(2l\) by the tower law.
Clearing the Laurent powers gives a monic integral reciprocal polynomial of that degree, proving irreducibility.
No trace is at or below \(-2\), and the larger lift is strictly increasing for traces above two.
There is a unique largest modulus, attained at a positive root.
Transitivity transports any equality of the same nonzero powers of distinct conjugates to one involving this maximum, contradicting uniqueness of its modulus.
The full orbit of each power therefore has size \(2l\).

The trace bound gives \(\log R\le\operatorname{arcosh}(1+2\varepsilon)\).
Each of the indicated large traces contributes more than \(\operatorname{arcosh}(1+\varepsilon)\) to the total root sum.
The positive proportion may shrink with \(\varepsilon\).
Choosing \(l\) on the progression after fixing each \(\varepsilon\) permits increasing degrees and \(m(P_l)>1/\varepsilon\).
Consequently (3) forces \(D_+(P_l)\to\infty\).
In v10 the full center is positive and at most \(2\sinh m(P_l)\) by superadditivity on nonnegative arguments.
The target \(+1\) therefore lies strictly inside that disk eventually, giving \(D(P_l)=1\) with variation tending to one as \(N\) grows for each such fixed polynomial.

### Input and source scope

I verified the clarified body digests recorded in the v10 and v11 decisions by taking the text before assessment history with one final newline.
The disk function at the center is constant \(b\), which preserves the strict norm estimate for \(0<b<1\).
All lists here are finite.
With rational moments, variation one forces nonnegative weights by equality in the triangle inequality, and the Vandermonde system on the conjugate closure permutes their values under Galois action.
The v11 comparison has nonreal traces since its single trace above two is below \(5/2\) and all remaining real traces would be at most \(-1\), contradicting the zero trace sum for \(n\ge4\).
The v187 comparison concerns rounding in a monic trace basis and alternation only.

I found the cited source evidence adequate for these uses.
I accepted the recorded Mil22 splitting field, fixed field and orbit statements for finite sets of algebraic numbers over \(\mathbb Q\), and the corrected monic form of Con26d Theorem 4.1.
Den09 supplies the natural logarithm and Haar probability normalization.
The root formula in its audit follows from Hay59 (1.2) after removing zero roots, with integrable circle zeros and cancellation of the interior logarithms against the center value.
It retains the leading coefficient term \(\log|a|\) and counts multiplicities without division by degree.
The Poisson, Blaschke, Hankel and Fejér conventions agree with the explicit calculations.
I used the local source inspections at their recorded depth and did not independently review the original literature proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Real exterior question](../../claims/Yin_C_G1039_v14.md#origin) | I checked the trace signatures and the two variation hypotheses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v14.md#statement) | I checked the support, moment normalization, both parity ranges, arithmetic quantifiers and family conclusions. |
| [Finding](#finding) | [Sign test](../../claims/Yin_C_G1039_v14.md#test) | I checked each factor, the omitted endpoints and the even correction on the negative interval. |
| [Finding](#finding) | [Pole subtraction](../../claims/Yin_C_G1039_v14.md#poles) | I checked (5) and (6), the majorants on both sets, uniform costs, disk extension and top coefficients. |
| [Finding](#finding) | [Lower endpoints](../../claims/Yin_C_G1039_v14.md#lower) | I checked the even reflection and the odd polynomial on the whole support. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G1039_v14.md#attain) | I checked both residue signs, strict contraction, positive masses, grids and boundary limits. |
| [Finding](#finding) | [Arithmetic realization](../../claims/Yin_C_G1039_v14.md#trace) | I checked trace interpolation, reciprocal errors, all embeddings, rational moments, interior zero and (3). |
| [Finding](#finding) | [Rounded family](../../claims/Yin_C_G1039_v14.md#example) | I checked the degree progression, corrections, root count, both irreducibility steps, powers, measures and denominators. |
| [Finding](#finding) | [C1039 v10 disk](../../claims/Yin_C_G1039_v10.md#statement) | I checked the fixed support and the exact interior and variation quantifiers for the unrestricted denominator. |
| [Finding](#finding) | [C1039 v10 matrices](../../claims/Yin_C_G1039_v10.md#toeplitz) | I checked the Hermitian offset convention and the bilinear corner operator. |
| [Finding](#finding) | [C1039 v10 norm](../../claims/Yin_C_G1039_v10.md#disk) | I checked the disk parameter, Laurent coefficients, pole signs and strict operator bound. |
| [Finding](#finding) | [C1039 v10 residual](../../claims/Yin_C_G1039_v10.md#residual) | I checked the two conditions in (6), the phase and the uniform finite lower bound in (7). |
| [Finding](#finding) | [C1039 v10 grid](../../claims/Yin_C_G1039_v10.md#grid) | I checked the shift extension, coefficient recovery, positivity, order and common grid choice. |
| [Finding](#finding) | [C1039 v10 rationality](../../claims/Yin_C_G1039_v10.md#rational) | I checked rational Gram data, all grid conjugates and the constant disk function at the center. |
| [Finding](#finding) | [C1039 v10 criterion](../../claims/Yin_C_G1039_v10.md#criterion) | I checked strict inclusion of the signed unit target and the fixed-polynomial variation limit. |
| [Finding](#finding) | [C1039 v10 decision](../../claims/Yin_C_G1039_v10.md#decision-attainable-disk-and-denominator-criterion) | I matched the clarified body and the adopted center qualification. |
| [Finding](#finding) | [C1039 v11 denominators](../../claims/Yin_C_G1039_v11.md#statement) | I checked finite sets, nonzero weights, one fixed signed reciprocal and both denominator conventions. |
| [Finding](#finding) | [C1039 v11 variation](../../claims/Yin_C_G1039_v11.md#averaging) | I checked the finite Vandermonde argument for total positivity under full rationality. |
| [Finding](#finding) | [C1039 v11 comparison](../../claims/Yin_C_G1039_v11.md#example) | I checked the trace sum obstruction to all traces being real in the earlier example. |
| [Finding](#finding) | [C1039 v11 decision](../../claims/Yin_C_G1039_v11.md#decision-positive-weights-and-dominant-roots) | I matched the clarified body and the adopted finite support scope. |
| [Finding](#finding) | [C1036 v9 measure](../../claims/Yin_C_G1036_v9.md#statement) | I checked the one-variable formula with leading scalar and circle zeros. |
| [Finding](#finding) | [C917 v224 kernel](../../claims/Yin_C_G0917_v224.md#kernel) | I checked polynomial reproduction from the geometric series and boundary point masses. |
| [Finding](#finding) | [C917 v221 recurrence](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the initial terms, integrality, monicity in positive degrees and the Laurent identity. |
| [Finding](#finding) | [C901 v187 comparison](../../claims/Yin_C_G0901_v187.md#round) | I compared the trace basis rounding and oscillation argument only. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the 2022 book statements in Propositions 2.7, 2.24 and 3.2, Theorem 3.10 and Remark 3.14 for the fields and conjugate orbits used here. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic hypotheses at two in Theorem 4.1 on pages 3–4 of the author notes. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalization in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with multiplicities and leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and boundary terms in the TIFR electronic edition, Part I, pages 3–4. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I compared the recorded unit disk probability and harmonic reproduction on pages 12–15 with the polynomial calculation. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-inner-products) | I checked the finite Blaschke factor convention in Section 3 up to unimodular constants. |
| [Finding](#finding) | [Par88 U001](../literature/Par88/Yin_U001.md#par88-u001) | I identified the unit cited for the matrix convention in v10. |
| [Finding](#finding) | [Par88 symbols](../literature/Par88/Yin_U001.md#hankel-symbol-conventions) | I checked index sums and linear reversal in Approach A of Chapter 3, pages 29–31. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I compared the Exercise 26 kernel with the triangular coefficients in the grid construction. |
| [Finding](#finding) | [R3476](Yin_R_G3476_v1.md#finding) | I compared the v10 bindings for the corner, grid, rationality and denominator arguments. |
| [Finding](#finding) | [R3477](Yin_R_G3477_v1.md#finding) | I checked the v10 center exception and the scope of the strict norm and grid findings. |
| [Finding](#finding) | [R3478](Yin_R_G3478_v1.md#finding) | I checked the finite support qualification, rationality and nonreal trace comparison in v11. |
| [Finding](#finding) | [R3479](Yin_R_G3479_v1.md#finding) | I checked the finite list convention and the scope of the v11 variation and reciprocal example findings. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | I checked the C1036 v9 source distinction between the integral and its root sum. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I checked the accompanying C1036 v9 normalization and boundary zero coverage. |
| [Finding](#finding) | [R1935](Yin_R_G1935_v1.md#finding) | I checked coverage of the Poisson calculation in C917 v224. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | I checked coverage of the trace recurrence in C917 v221. |
| [Finding](#finding) | [R562 v1266](Yin_R_G0562_v1266.md#finding) | I checked the comparison scope of the rounding argument in C901 v187. |
