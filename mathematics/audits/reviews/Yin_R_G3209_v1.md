---
author: Yin
---

# Independent review of weighted counts in orders and the absolute Fourier estimate

## Finding

I found no mathematical gap in (1)–(8) or in the stated scope of the two comparisons.
The implication (2) requires a single pair \(s,B>0\) for the indicated strict records.
The argument leaves that bound on \(Z_s\) open.

At 2027-01-01T07:22 UTC I reviewed the entire working version of [C1023 v1](../../claims/Yin_C_G1023_v1.md#statement) for Sheng Yin in a fresh, isolated agent context.
The SHA-256 of the complete file was `291F69651F120D2023F390E4ECE7AA45ABEE2CA3DC181524C3480CDE270A760C`.
I had no role in developing the proof and received no development dialogue or author defense.
I formed my initial findings from the candidate and the cited mathematical passages preceding the assessment histories, including C231 part D and the embedding argument in C933 v35.
I then checked the retained proof of C231 following its history, the relevant input decisions, the source evidence and the corresponding prior findings at the interfaces below.
This finding concerns the fixed intermediate argument only and gives no Task verdict.

### The order, the powers and the record reduction

For each pair of distinct embeddings, at least one basis element distinguishes them.
Avoiding finitely many integer parameters separates all the images of \(z\), also when the set of pairs is empty in degree one.
The nonsingular Vandermonde matrix factors through the embedding matrix because the powers of \(z\) belong to the order.
The real and imaginary rows scaled by \(\sqrt2\) give a real basis and count each complex pair twice in both the squared norm and \(D\).
In particular \(h_2\) contributes the exponential of \(-2s(|\sigma x|^2-1)_+\).
A positive lower bound for the smallest singular value of the basis matrix at this fixed order gives summability of \(e^{-sE}\), and \(D\ge E\) gives the other convergence.

The roots of unity form a finite group on the lattice sphere of radius \(\sqrt d\).
Multiplying the group elements by any member and canceling their product shows that each member has order dividing \(w_R\).
An embedding therefore realizes all \(w_R\) distinct roots of \(X^{w_R}-1\), including a primitive one.
The degree bound \(\varphi(w_R)\le d\) applies even to a nonmaximal order.
In the product for \(\varphi(m)^2/m\), the least local factor at an odd prime \(p\) is \((p-1)^2/p\ge1\), and at two it is \(1/2\).
This gives \(w_R\le2d^2\).

Since \(\alpha\) generates the field, its positive logarithmic radii sum to \(\mu\) with all \(d\) embeddings counted.
For \(k\ge0\), summing \(e^{2ku_\sigma}-1\ge2ku_\sigma\) gives the lower bound in (1), and expanding the product of one plus each increment gives the upper bound by nonnegativity of the cross terms.
This works for \(k=0\) and for coincident images of a power.
An expanding embedding distinguishes different exponents even after multiplication by roots of unity.
Each orbit has exactly \(w_R\) members of equal cost, so its contribution after normalization is the weight of one member for either cost.

The constant two and the bound \(2\binom{\ell}{i}\) on coefficients at measure at most \(\log 2\) give attainment at every degree bound.
For \(0<m(f)<\log\theta_0\), the first index with \(\mathfrak m_j\le m(f)\) is positive since \(1<\theta_0<2\), and it forces a strict drop.
The leading coefficient and content have modulus one, removal of a zero root would preserve the measure, and the nonzero constant coefficient has modulus at most \(e^{\mathfrak m_j}<2\).
Additivity and nonnegativity on integer factors exclude reducibility since a factor of smaller degree and positive measure would contradict the drop.
A root of the monic representative is therefore a unit in the order it generates.
Smyth's theorem gives reciprocity since this algebraic integer is distinct from zero and one and satisfies \(e^\mu<\theta_0\).

If \(L=\mathbb Q(\alpha^n)\) were proper in \(K\), the extensions of each embedding of \(L\) would agree in modulus on \(\alpha\).
For \(\gamma=N_{K/L}\alpha\), multiplying over those extensions and counting each embedding of \(\mathbb Q(\gamma)\) gives \(\mu=[L:\mathbb Q(\gamma)]m(\gamma)\).
This lower degree unit contradicts strict minimality even at equality of the measures.
For (2) the original generating unit suffices.
Keeping \(0\le k\le1/\mu\) gives \(B\ge(1+\lfloor1/\mu\rfloor)e^{-s(e^2-1)}>e^{-s(e^2-1)}/\mu\).
Together with \(\mu=\mathfrak m_j\le m(f)\) and the complementary range \(m(f)\ge\log\theta_0\), this proves (2) for the full polynomial domain.

### The two families

For \(n=2^j\ge2\), the translate \(P_n(X+1)\) reduces to \(X^{2n}\) modulo two and has constant coefficient \(-2\), proving irreducibility.
Up to the first positive root \(r<2^{-1/(n-1)}\), both factors \(1-2x^{n\pm1}\) are positive and their product decreases to its intersection with \(3x^{2n}\).
The reverse triangle inequalities exclude smaller moduli and force both phases to vanish at equality on that circle.
The coprime exponents \(n-1,n+1\) give uniqueness, so reciprocity makes \(r^{-1}\) the unique largest conjugate in modulus.
Transitivity would carry any collision of positive powers to a collision involving that conjugate.
Dividing the root equation by \(\alpha_n^{n+1}\) gives \(\alpha_n^{n-1}<2(1+\alpha_n^{-2})<4\), and inversion bounds the inner radii.

For the limit in C147 v179, the circle factorization gives \(2|2\cos t-\cos(nt)|\).
The damped factors satisfy \(|1-\rho e^{iw}|^2\ge \rho|1-e^{iw}|^2\), and the undamped analytic factors have integrable logarithms.
Thus the integrals converge as \(\rho\uparrow1\), while at fixed \(0<\rho<1\) periodicity selects the frequencies \(k=n\ell\) in the absolutely convergent expansion.
For the phases \(\theta(u)\pm u/n\) there, the second derivative has magnitude bounded below near \(0,\pi\), and the first derivative stays away from zero elsewhere for large \(n\).
At frequency \(K=n\ell\) the intervals with derivative of magnitude at most \(K^{-1/2}\) have total length \(O(K^{-1/2})\).
Integration by parts on the remaining pieces gives the same order using monotonicity of the reciprocal derivative near the critical points and bounded second derivative elsewhere.
The correction to \(\log 2\) is therefore \(O(n^{-3/2}\sum_{\ell\ge1}\ell^{-3/2})\) uniformly in the damping in that series.
This proves the required limit without using a sign of approach.

Eventually \(\mu_n\ge(\log 2)/2\), so the radius bound forces at least \((n-1)/4\) expanding roots.
There are \(n\) inverse pairs since irreducibility excludes both fixed points of inversion.
Each contributes \(4\sinh^2(kt)\) to \(E\) at logarithmic radii \(t,-t\), including \(t=0\).
For the indicated range of \(k\), convexity bounds each contribution by \(4\sinh^2(1)/n\).
The number of included exponents exceeds \((n-1)/(\sqrt n\log4)\ge\sqrt n/(2\log4)\), including at \(n=2\).
The geometric bound from (1) tends to \(1/(1-4^{-s})\) and controls only the normalized contribution of the nonnegative power orbits to \(Z_s\).

For \(d=2^j\ge2\), the \(d\) odd powers of \(\zeta\) are the full conjugate set since \(\varphi(2d)=d\).
The geometric sum for \(l-k\) vanishes unless \(d\mid l-k\), which in the indicated basis means \(l=k\).
Thus the squared norm is \(d\sum_l m_l^2\), and the integral vectors on the sphere of squared radius \(d\) give exactly the \(2d\) signed powers.
Removing the zero vector before multiplying by \(e^{sd}/(2d)\) yields the numerator and denominator of (4).
With \(q=e^{-sd}\), bounding the one-dimensional sum by \(1+2q/(1-q)\) and using \(e^u-1\le ue^u\) at \(u=2dq/(1-q)\) gives the stated upper bound.
For fixed \(s>0\) it is \(1+O_s(dq)\), and the roots of unity give the lower bound one.

### Periodization and the Fourier comparison

For each fixed invertible \(L\), the Gaussian tail dominates the periodization uniformly on compact sets by a summable Gaussian in the integer index.
Unfolding the unit cube preserves the character under integral translation and gives \(V^{-1}\widehat F(L^{-\mathsf T}l)\).
Counting index differences gives the weights \((1-|k|/N)_+\) for Fejér index \(N-1\).
Their symmetry gives exactly the signs in (7) when integrating the periodization against the product kernel.
The kernel is nonnegative with mass one, and the geometric sum bounds its product mass outside the coordinate neighborhood by \(d/(N\sin^2(\pi\delta))\).
Choosing \(\delta\) by continuity and then taking \(N\to\infty\) proves (7) at fixed dimension.
Each finite weighted sum including \(1/V\) has modulus at most \(A_s\) under the stated domination on the dual lattice.
The argument allows \(A_s=+\infty\) and uses no absolute convergence of the unweighted Fourier series.
For \(W_s\) the zero term contributes one, yielding \(1+w_RZ_s\le A_s\).

For the translated factor, the multipliers of the two opposite shifts are conjugate phases.
Pairing them gives the cosine coefficients \(15a/4,-3a/2,a/4\) and constant \(1-5a/2\), exactly \(1-a(1-\cos t)^3\) in total.
Since \(8a<1\), this multiplier lies in \([0,1]\).
Expanding the squared norms in (8) gives the loss \(3b\) before replacing the two squared norms on the right by \(Q\).
At \(x=-3e\) the smaller loss \(2b\) would give \(0\ge2b/3\) for the plus sign.
With \(3b\le6\), division by \(f_0>0\) reduces the needed majorization to maximizing \(e^{6s}y^2-y^3/6\) for \(y=(f_{\pm3}/f_0)^{1/3}\ge0\).
Its maximum at \(y=4e^{6s}\) is \(16e^{18s}/3\).
After multiplication by \(3a/4\), the two signs together cost \(8ae^{18s}f_0\) and exactly \(a/8\) of each outer translate.
The remaining coefficient of \(f_0\) is \(a/2\), and the shifts by one are nonnegative.
At zero the four values by absolute shift are \(1,1,e^{-3bs},e^{-8bs}\).
The derivative \(18e^{-3t}-8e^{-8t}>0\) for \(t\ge0\) gives \(H_b(0)\ge1+c_s>1\) for both block sizes.

The product \(F\) is nonnegative and has a Gaussian bound by applying \(\|y+z\|^2\ge\|y\|^2/2-\|z\|^2\) to its finitely many translates.
Absolute integrability factors the Fourier integral into the block integrals independently of how the lattice meets those blocks.
The multiplier bound gives \(|\widehat F|\le|\widehat W_s|\) pointwise, so (7) bounds the lattice sum of \(F\) by \(A_s\).
Its origin alone contributes at least \((1+c_s)^{r_1+r_2}\).
Using \(r_1+r_2\ge d/2\) and \(w_R\le2d^2\) after subtracting one proves (5) and (6).
The exponential growth applies to the absolute Fourier estimate at fixed \(s\), even on the cyclotomic sequence where \(Z_s\to1\).
Cancellation remains unrestricted.

### Source coverage

I found the cited evidence sufficient for the mathematical uses and attributions checked here.
I used the local inspections of Den09 v1 and Hay59 for Haar probability and the centered Jensen formula.
Removing a power of \(X\) preserves the boundary modulus, and adding the interior corrections to the logarithm of the remaining constant term retains the leading coefficient and all multiplicities.
Boundary zeros have integrable logarithms and zero correction.
I accepted the cyclotomic degree formula over \(\mathbb Q\) from Mil22, Lemma 5.9 and Theorem 5.10, and the strict reciprocity theorem from Smy71, printed page 169, within the recorded scope.
The endpoint qualification in the Smy71 inspection does not affect that theorem.
DTU17 v3 identifies the one-dimensional kernel convention.
I checked the local deductions directly and did not re-audit the external proofs or use prior verdicts as mathematical premises.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1023_v1.md#statement) | I checked the total measure, block dimensions, quantifiers and all six estimates. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1023_v1.md#origin) | I checked the Gaussian comparison and the claim about cyclotomic counts. |
| [Finding](#finding) | [Order lattice](../../claims/Yin_C_G1023_v1.md#lattice) | I checked the full rank, convergence, torsion group and degree bound. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1023_v1.md#powers) | I checked the disjoint orbits, both costs and the first strict decrease giving (2). |
| [Finding](#finding) | [Shallow roots](../../claims/Yin_C_G1023_v1.md#shallow) | I checked the family, expanding root count, inverse pairs and both estimates in (3). |
| [Finding](#finding) | [Cyclotomic orders](../../claims/Yin_C_G1023_v1.md#cyclotomic) | I checked orthogonality, torsion, subtraction of zero and the error in (4). |
| [Finding](#finding) | [Periodization](../../claims/Yin_C_G1023_v1.md#period) | I checked the dual frequencies, covolume, finite weights, limit in (7) and the first bound of (6). |
| [Finding](#finding) | [Translated factor](../../claims/Yin_C_G1023_v1.md#factor) | I checked (8), both signs, the maximum, the residual coefficient and the gain at zero. |
| [Finding](#finding) | [Fourier bound](../../claims/Yin_C_G1023_v1.md#fourier) | I checked the product, decay, Fourier domination and uniformity of (5) and (6). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1023_v1.md#limits) | I checked which counts and which families the obstructions cover. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the domain and normalization of the conditional implication with the original question. |
| [Finding](#finding) | [Haar normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability integral in Den09 v1, pages 1–2. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and removal of zero roots. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of Part I, Section 1.2, pages 3–4, formula (1.2), including boundary zeros. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the degree formula over the rationals for both the torsion group and the primitive root in (4). |
| [Finding](#finding) | [Totient estimate](../../claims/Yin_C_G0901_v273.md#size) | I checked the prime power calculation used for the torsion bound. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, reduction to an irreducible unit and strictness under descent. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the excluded roots and the strict multiplicative threshold in the theorem on page 169. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope and the coefficient lemma qualification. |
| [Finding](#finding) | [Smyth applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the endpoint issue leaves the cited implication intact. |
| [Finding](#finding) | [Norm statement](../../claims/Yin_C_G0231_v1.md#statement) | I checked part D for a degree drop of a nontorsion unit. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the degree and embedding multiplicities in (17)–(18) and the contradiction for a record. |
| [Finding](#finding) | [Family statement](../../claims/Yin_C_G0147_v179.md#concentration) | I checked the exact polynomial, powers of two, power degrees, annulus and measure limit. |
| [Finding](#finding) | [Extremal roots](../../claims/Yin_C_G0147_v179.md#family) | I checked the translated Eisenstein argument, uniqueness on the extremal circle and the bound on all radii. |
| [Finding](#finding) | [Measure limit](../../claims/Yin_C_G0147_v179.md#measure) | I checked the factorization, damping and uniform estimate for (3) there up to the limit \(\mu_n\to\log 2\). |
| [Finding](#finding) | [Gaussian law](../../claims/Yin_C_G0926_v5.md#variation) | I checked the subject of the comparison in the opening paragraph. |
| [Finding](#finding) | [Lattice transform](../../claims/Yin_C_G0926_v5.md#duality) | I compared the character convention and the covolume factor. |
| [Finding](#finding) | [Kernel index](../literature/DTU17/readme.md#edition) | I checked index \(N-1\) at angle \(2\pi t\) in Section 2.1, page 15 of v3. |
| [Finding](#finding) | [Product approximation](../../claims/Yin_C_G0933_v77.md#proof) | I compared the mass estimate for products of circle kernels and its use for continuous functions. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the record reduction in v35. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | I compared the independent checks of (9), reciprocity and the degree drop. |
| [Finding](#finding) | [Norm decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | I checked the selection of the retained norm argument in v1. |
| [Finding](#finding) | [Norm review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I compared the self-review of the embedding product and degree calculation. |
| [Finding](#finding) | [Family decision](../../claims/Yin_C_G0147_v179.md#decision-trace-concentration) | I checked the selection of the reciprocal family and its measure estimate in v179. |
| [Finding](#finding) | [Family review](Yin_R_G1436_v1.md#finding) | I compared the independent checks of the extremal roots and the summable oscillatory bound. |
