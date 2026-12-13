---
author: Yin
---

# Independent review of the section conjugacy criterion in G0917 v163

## Finding

At 2026-12-13T12:58 UTC I found **no mathematical gap** in the [statement and whole argument of Yin_C_G0917_v163](../../claims/Yin_C_G0917_v163.md#statement), SHA-256 `70A4B5D85692C0A0B6C6A33308321C5668C0B48E3748822F15110E7B106F8267`.
This finding supports adoption of the finite criterion and its stated consequences at their exact scope.
It makes no assessment decision.

I reviewed the fixed text as a separate Codex agent for Yin, with no role in its development and no proposer discussion.
I checked the argument, the required analytic input and the cited passages before consulting the prior project finding for v162 and the VG24 source inspection.
The estimates below distinguish what the section argument proves from what would be needed to identify a limiting conjugate.

### The minimal factor and the flip

Put \(m=\#I\ge2\).
We have \(S(0)=-1\), \(S(1)=m-1>0\) and \(S'(t)\ge1\) for \(t\ge0\), so \(x_S\) exists, is unique on this ray and is simple.
When \(d=n\), including \(n=d=3\), \(m=2\) and \(S(1)=1\) suffices.
Minimality gives \(S=CH\) over \(\mathbb Q\).
Clearing denominators in each monic factor to obtain primitive integral polynomials gives a primitive product by Gauss's lemma.
This product is a positive integer multiple of the monic \(S\), so the multiple is one and both factors were integral.
Their constant coefficients multiply to \(-1\).

Neither sign of \(C^*=\pm C\) is possible since it would supply the second positive root \(1/x_S>1\).
If \(C(\zeta)=0\) on the unit circle, real coefficients give \(C(1/\zeta)=0\).
Thus \(C\mid C^*\) by irreducibility over \(\mathbb Q\), and equal degree and the unit constant term give one of the excluded signs.
These two conclusions hold without (1).

Reversal is multiplicative and involutive here, including when \(H=1\).
In fact \(C(1)H^*(1)=C(1)H(1)=S(1)>0\), so the prescribed sign is available.
The degree of \(W\) is exactly \(d\) and the same sign gives \(W^*=\pm C^*H\), whence \(WW^*=SS^*\).
No coprimality or squarefreeness hypothesis enters.
The coefficients at \(0,d\) of the product are \(w_0w_d=-1\) and \(\sum w_j^2=m+1\).
Removing the two opposite unit endpoints leaves interior square sum \(m-1\) and interior sum \(W(1)=m-1\).
Since each integer \(u\) has \(u(u-1)\ge0\) with equality only at \(0,1\), all interior coefficients are binary.
The orientation \(w_0=1\) gives \(W(x_S)\ge1-x_S^d>0\) although \(C\mid W\).
Hence \(w_0=-1,\ w_d=1\).

### Short distances and the selected zeros

In \(WW^*\) a term of degree \(d+\ell\) pairs indices \(j+\ell,j\) of \(W\) for \(0\le j\le d-\ell\).
Only \(j=0\) can contribute negatively, giving exactly (3).
All positive pair distances in \(I\) are at least \(n-1\), since each is a sum of consecutive gaps.
Among \(1,\ldots,n-2\) only \(1\) belongs to \(I\).
Thus lag one forces the negative contribution in \(W\) and zero positive pairs, giving \(1\in J\) and excluding distance one.
This finishes \(n=3\).
For \(2\le\ell\le n-2\), membership of \(\ell\) in \(J\) would give the previously excluded distance \(\ell-1\) from \(1\).
With the negative contribution absent, the vanishing coefficient at lag \(\ell\) excludes every pair at distance \(\ell\).
This includes the single further step at \(n=4\) and proves the induction for all larger \(n\).
Equality of a gap to \(n-1\) is allowed, and the argument never needs \(n\in J\) or \(J=I\).

In increasing order the exponents \(d-j\) for \(j\in J\) start at zero and the \(k\)-th after zero is at least \(k(n-1)\).
Since \(1\in J\), the last positive exponent is \(d-1\), only one below the negative term at \(d\).
The estimate counts that negative term separately.
For \(t=|z|<1\) and \(q=t^{n-1}\), this gives
\[
 |W^*(z)-1|\le q/(1-q)+t^d.
\]
Since \(1-q>0\), the inequality \(q/(1-q)+t^d<1\) is equivalent to \(t^d<(1-2q)/(1-q)\).
The latter forces \(1-2q>0\), giving precisely (2).
Both equality in the bound of (1) and \(q=1/2\) are excluded.

Under (1), \(|W^*(z)|\ge1-|W^*(z)-1|>0\), which forces \(H(z)\ne0\).
At a zero of \(S\) this gives \(C(z)=0\), and \(C'\) is nonzero of lower degree in characteristic zero, so \(\gcd(C,C')=1\).
Thus \(S'(z)=C'(z)H(z)\ne0\), even allowing repetitions elsewhere in the factorization.
For \(u=x_S,z\), evaluation induces an isomorphism \(e_u:\mathbb Q[X]/(C)\to\mathbb Q(u)\) since its polynomial kernel is \((C)\) and its image is a field.
The embedding is \(e_z e_{x_S}^{-1}\) followed by inclusion into \(\mathbb C\).
It fixes \(\mathbb Q\), sends \(x_S\) to \(z\) and need not be an automorphism of the given real field.

### Numerical bound and disk input

For \(q\le0.2928=183/625\), \(t<1\) and \(d\ge n\) give \(t^d\le q\).
Monotonicity then bounds the sum in (1) by \(183/442+183/625=195261/276250<1\).
Every section of [v162](../../claims/Yin_C_G0917_v162.md#statement) through \(s\ge n\) has the prescribed initial terms and gaps, including the empty tail.
The degree for reversal and for \(t^d\) is the last retained exponent, which may be less than \(s\).
The only estimate needed for this corollary is the closed disk bound (2) of v162.

I checked the [branch](../../claims/Yin_C_G0917_v162.md#branch), [center estimates](../../claims/Yin_C_G0917_v162.md#bounds) and [disk argument](../../claims/Yin_C_G0917_v162.md#circle) directly.
The radial crossing and the positive real part of the logarithmic difference quotient isolate the first root \(w\) with \(3\pi/2<n\arg w<2\pi\).
I independently checked the numerical comparisons by rational arithmetic.
For \(n=32,33\) write \(u=A_0+iB_0,\ M=10^6\).
Binomial expansion of \(u^n+(u-M)M^{n-1}\) and \(M^{n-1}+nu^{n-1}\) over \(M^n,M^{n-1}\) gives the scaled squared-modulus floors \((3,350)\) and \((5,352)\) for the respective rows.
Both disks have slopes between \(0.156\) and \(0.162\), hence lie in the stated angular range.
The error \(3\cdot10^{-6}+528\cdot10^{-10}<5\cdot10^{-5}\) is strictly below the linear term on each circle.
The resulting bounds \(0.9453^{31}<0.175\) and \(0.9461^{32}<0.170\) control \(b=|w|^{n-1}\).
For \(n\ge34\), \(b\ge0.170\) would give \(1/|w|<1+1.9/n\), \(\tan A>1.87>\tan 1\) and hence \(n\arg w<2\pi-1\).
Substitution gives \(b^2<0.02863<0.170^2\), a contradiction.
The degree-eight exponential bounds verify \(0.5347<c<0.535\) and \(e^c<1.7072\).
Consequently \(b(1+c/n)^{n-1}\) is below \(0.29260\) at 32 and below \(0.170\cdot1.7072=0.290224\) thereafter.

For the limit illustration below I also checked the zero count and convergence.
In (7)–(8) of v162, \(\Delta\) ranges over \([0,2]\) and the estimates give \(D_n<0.283\), \(E>1.699\) and \((2-1/n)c/(1+c/n)^2>1\).
The affine lower bound at \(\Delta=0\) exceeds \(0.699+0.5347/32>0.704>B_{32}\) at 32 and \(0.699>0.6982>B_n\) thereafter.
At \(\Delta=2\) it exceeds \(0.133>0.704e^{-2}\), so convexity of \(B_ne^{-\Delta}\) gives strict domination throughout.
The normalized linear term dominates the higher terms since \(\Re a>0\) and \(e^c-1-c<c\).
The [disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) applies on neighborhoods of the closed disks and counts multiplicities.
Uniform convergence and boundary exclusion then force convergence to the unique interior zero.
I checked [Shapiro, May 2023](../../literature/pdf/Sha23.pdf#page=83), Corollary 7.44 and its proof on pp. 83–84, accepting Theorem 7.43 on p. 81 without reauditing the argument principle.

The [printed discrepancy in the maximum](../literature/VG24/Yin_U001.md#radius) leaves the maximizing \(e^c=1+1/\sqrt2\) unchanged.
The [selected v162 decision](../../claims/Yin_C_G0917_v162.md#decision-first-lacunary-disk) cites [R1758](Yin_R_G1758_v1.md#finding).
I verified that the SHA-256 of lines 1–229 before the appended assessment matches that finding.
Its independent coverage agrees with these checks.
The separate derivative estimate for general series in v162 is unnecessary for the finite simplicity conclusion.

### What passes to increasing degrees

With \(n\) fixed, take \(|\omega|<r<2^{-1/(n-1)}\).
Eventually \(q_s=|z_s|^{n-1}\le r^{n-1}\) and
\[
 |z_s|^{d_s}\le r^{d_s}\longrightarrow0,\qquad
 \frac{1-2q_s}{1-q_s}\ge\frac{1-2r^{n-1}}{1-r^{n-1}}>0.
\]
The inequality follows because the fraction decreases with its argument.
Thus all three conclusions hold section by section eventually, even if some consecutive sections coincide.
The proof assumes convergence of the chosen zeros and divergence of the actual degrees.
At \(n=12\) the exponent is eleven, with no disk or existence claim at that \(n\).

The warning about limits is substantive.
For instance, take \(n=32\) and supports \(\{1+31j:0\le j\le s\}\) for \(s\ge1\).
The positive roots \(x_s\) decrease strictly as terms are added and the disk zeros \(z_s\) converge to a nonreal point by v162.
Choose rationals \(a_s\) with \(|x_s-a_s|<1/s\).
Then \(x_s-a_s\to0\), while the images \(z_s-a_s\) have imaginary parts bounded away from zero.
Even distinct fields can be arranged along a subsequence.
All conjugates of \(x_s\) have modulus at most two by dominance of the leading term of the section outside that radius.
Bounded degrees would therefore give bounded integer coefficients of the minimal polynomials by the elementary symmetric sums, incompatible with infinitely many distinct \(x_s\).
There is no general continuity principle for these embeddings.

### Source completeness and scope

The passages cited in v163 match their stated roles.
I checked [VG24, arXiv:2401.05843v1](../../literature/pdf/VG24--arxiv-v1.pdf#page=19), (4.1)–(4.2) on p. 12, the disk on pp. 15–18 and the assertion immediately following Theorem 4.10 on pp. 19–20.
Here \(x_S=\gamma_s^{-1}\) and the disk zero corresponds to \(r_s\).
The local \(C\) is the minimal polynomial of that positive section root.
VG24 uses \(C\) for the entire nonreciprocal part.
Irreducibility of that part alone would still require excluding \(r_s\) from the reciprocal noncyclotomic part.
The strict estimate for \(W^*\) excludes every complementary factor at once.

In [Dutykh and Verger-Gaugry, arXiv:1902.09814v1](https://arxiv.org/pdf/1902.09814#page=20), §5.2, printed pp. 19–20, PDF pp. 20–21, I verified the Ljunggren flip in Lemma 4 and the coefficient comparisons in Proposition 6.
The sums and endpoint signs alone do not specify the positions of the positive coefficients.
The local argument uses the short lags and requires neither a distinct flipped polynomial nor the stronger factorization theorem.
For attribution, Proposition 5 on printed p. 19 also states the unit-circle exclusion proved locally here, since \(C\) is irreducible, nonreciprocal and \(C(1)\ne0\).
The candidate explicitly cites Lemma 4 and Proposition 6 for the method.
This additional locator identifies the familiar exclusion without adding a premise.

I checked the elementary algebra against [Hungerford, Algebra, III.6.10–11](../../literature/pdf/Hun74.pdf#page=187), pp. 161–163, and [V.1.6, V.1.8(ii) and V.1.9](../../literature/pdf/Hun74.pdf#page=260), pp. 234–236.
The primitive product uses \(\mathbb Z\), the derivative test uses \(\mathbb Q\subset\mathbb C\), and both evaluation maps use the same irreducible polynomial over \(\mathbb Q\).
These references supply the standard background at the stated scope.

I found no unresolved source premise for v163.
The proof uses no broader assertion of either paper.
The [later representation question](../literature/VG24/Yin_U001.md#vg24-u001), any inference \(P_\beta(\omega)=0\), downstream proofs and completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) remain outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v163.md#statement) | All admissible supports, \(n\ge3\), actual \(d\), minimal factor, strict conditions (1)–(2), simplicity and embedding. |
| [Finding](#finding) | [Flip](../../claims/Yin_C_G0917_v163.md#flip) | Integral factors, nonreciprocity, unit-circle exclusion, reversal, sign and all coefficient restrictions. |
| [Finding](#finding) | [Short lags](../../claims/Yin_C_G0917_v163.md#lags) | Formula (3), induction including the smallest cases, geometric estimate, complementary factor, multiplicity and field map. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0917_v163.md#limit) | Exact numerical margin, disk application, fixed-\(n\) eventual criterion including \(n=12\), and limitation on passage to limits. |
| [Finding](#finding) | [Disk statement](../../claims/Yin_C_G0917_v162.md#statement) | Section hypotheses and closed disk bound (2) for \(n\ge32\), with existence and convergence for the limit illustration. |
| [Finding](#finding) | [Disk proof](../../claims/Yin_C_G0917_v162.md#circle) | Radius bound from the branch and center estimates, strict comparison, counts and section convergence. |
| [Finding](#finding) | [Disk decision](../../claims/Yin_C_G0917_v162.md#decision-first-lacunary-disk) | Applicability of the selected analytic input at the unchanged proof text. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparisons counting multiplicities in the analytic input. |
