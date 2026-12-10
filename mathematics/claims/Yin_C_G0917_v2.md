---
author: Yin
---

# Angular counting entropy and the positive logarithmic mean of cyclotomic multiples

<a id="entropy"></a>
## A two-sided bound for a nonnegative counting function

Use probability Lebesgue measure \(dt\) on \(\mathbb T=\mathbb R/\mathbb Z\).
Let \(\mathcal H\) denote the circle Hilbert transform with multiplier \(-i\,\operatorname{sgn}(k)\) and zero constant coefficient.
The relation between the conjugate function and \(L\log L\) is classical. [Essén, Shea and Stanton](https://doi.org/10.5802/aif.1896)
For a bounded nonnegative function \(U\) of mean \(a>0\), put
\[
                  E(U)=\int_{\mathbb T} U\log(U/a)\,dt ,
\]
with \(0\log0=0\), and put \(E(0)=0\).
Writing \(\kappa=\pi/2-1\), one has
\[
       \frac2\pi E(U)\le\|\mathcal HU\|_1
                 \le\frac{E(U)+a}{\kappa}.                         \tag{1}
\]
In particular every bounded real function \(F\) and every real \(c\) satisfy
\[
 \|\mathcal H F\|_1\le \kappa^{-1}
 \left\{E((F-c)_+)+E((F-c)_-)+\|F-c\|_1\right\}.                   \tag{2}
\]

Let \(G=u+iv\) be the analytic function in the disk whose real part is the Poisson extension of \(U\) and whose value at zero is \(a\).
Then \(u>0\) and the mean of \(G\log(G/a)\) on every concentric circle equals zero, using the logarithm on the right half-plane.
Hence, on each such circle with probability angular measure,
\[
                 \int v\arg G=\int u\log(|G|/a).
\]
The right side is at least \(\int u\log(u/a)\), whereas the left side is at most \((\pi/2)\int|v|\).
Conversely \(v\arg G\ge(\pi/2)|v|-u\), by \(\arctan x\le x\) for \(x\ge0\), and \(u\log(|G|/u)\le |v|\) by \(\log\sqrt{1+x^2}\le|x|\).
Together these give both estimates in (1) at radius \(r<1\).
As \(r\uparrow1\), \(u\to U\) almost everywhere with uniform upper bound \(\|U\|_\infty\), while \(v\to\mathcal HU\) in \(L^2\) by Fourier convergence.
This gives (1) on the circle.
Applying the upper bound to the two parts of \(F-c\) gives (2).
For example the step function \(U=B{\bf1}_{[0,1/(B\log B)]}\), \(B\ge3\), has bounded \(E(U)+a\) but \(\|U\|_2^2=B/\log B\).

<a id="angular"></a>
## The counting function for a given multiplier

Let \(P\) be a monic integer polynomial with unit constant coefficient.
Write \(m(P)=\int\log|P(e^{2\pi it})|\,dt\), and write \(A(Q)=\int\log^+|Q(e^{2\pi it})|\,dt\).
Let \(C\) be any monic cyclotomic product, including \(1\), let \(T=PC\) and put \(D=\deg T\ge1\).
Let \(\Pi_T\) be the monic polynomial with the same roots projected radially onto the unit circle, with multiplicities.
Let \(F(t)\), \(0\le t<1\), count the roots of \(\Pi_T\) in the arc \([0,t)\) in turns, minus the analogous count for \(X^D-1\), and extend it periodically.
Its additive constant can be chosen freely.
Then
\[
 A(T)\le m(P)+A(X-1)+\frac{\pi}{2\kappa}
       \inf_{c\in\mathbb R}
       \left\{E((F-c)_+)+E((F-c)_-)+\|F-c\|_1\right\}.              \tag{3}
\]

For a root \(r\omega\) with \(|\omega|=1\), one has
\[
        |z-r\omega|^2=r|z-\omega|^2+(1-r)^2\qquad(|z|=1).
\]
The product of the root moduli of \(T\) is one.
Thus the boundary logarithm of \(T\) exceeds that of \(\Pi_T\) almost everywhere by a nonnegative function of integral \(m(P)\).
The integrals of their positive parts differ by a number in \([0,m(P)]\).
The difference of the two circle-root counting measures is the distributional derivative of \(F\).
The nonzero Fourier coefficients of \(\log|1-e^{2\pi it}|\) are \(-1/(2|k|)\).
Consequently
\[
       \log|\Pi_T(e^{2\pi it})|-\log|e^{2\pi iDt}-1|
                             =\pi\,\mathcal H F(t)
\]
in \(L^2\) and almost everywhere.
The difference has mean zero, so its positive part has integral \((\pi/2)\|\mathcal H F\|_1\).
The grid has positive logarithmic mean \(A(X-1)\) by invariance of circle measure under multiplication of the angle by \(D\).
These facts and (2) prove (3).
If \(F-c\) is nonnegative, (1) also gives the lower bound \(2E(F-c)\) for the \(L^1\) norm of this **difference** of boundary logarithms.

For example, let \(H\) be an integral divisor of \(X^D-1\) of the same degree as \(P\), and take \(C=(X^D-1)/H\), with \(H\) monic.
The counting difference now compares just the phases of \(P\) with the roots of \(H\).
If the two lists alternate around the circle, its oscillation is at most one.
More generally an oscillation at most \(b\) gives \(A(PC)\le m(P)+A(X-1)+O(b)\), with an absolute constant, by taking \(c=\inf F\) in (1)–(3) and using \(a\log(b/a)\le b/e\).
In this example the estimate places no restriction on individual gaps between successive retained grid points.

<a id="transport"></a>
## Total angular displacement at a divisible exponent

Put \(w=\inf_{c\in\mathbb R}\int|F-c|\).
This is the total circular \(1\)-Wasserstein cost between the two lists with unit mass at each occurrence, in turns. [Rabin, Delon and Gousseau, Section 2.2.2](https://arxiv.org/abs/0906.5499)
Indeed, a matching along shortest arcs gives an oriented crossing count on the circle differing from \(F\), up to sign, by a constant.
Its absolute integral is at most the total length of those arcs.
Conversely the integer-valued \(F\) has an integer median \(c\).
On the cyclic graph of the finitely many distinct angles, assign the signed integer flow \(F-c\) to each intervening arc, choosing orientation consistently with its jumps.
Its net supplies are the differences of the two point counts.
Its cost is \(w\).
Cancel coincident pairs and decompose the remaining integral flow into unit paths from supplies to demands, discarding any directed cycles.
The corresponding matching has total circular distance at most \(w\).

For a minimizing median \(c\), \(\|F-c\|_\infty\le D\), since the difference of the two counts on any arc has absolute value at most \(D\).
If \(a_\pm=\int(F-c)_\pm\), then \(a_++a_-=w\) and each entropy is at most \(a_\pm\log(D/a_\pm)\).
It follows that
\[
              A(T)\le m(P)+\log2+
                          \frac{\pi}{2\kappa}w\log(2eD/w),             \tag{4}
\]
with zero last term when \(w=0\).

Now let \(P=P_a\) be the minimum of \(\alpha^a\), where \(\alpha\) is a reciprocal nontorsion algebraic unit of degree \(d\ge4\) and every positive power preserves degree.
Fix a prime \(p\) and constants \(v,\Lambda\) with \(m(P_a)\le v\), \(D\le\Lambda d\).
The [resultant bound at a divisible exponent](Yin_C_G0911_v6.md#powers), applied to this same \(C\), and (4) imply
\[
       J\ll_{p,v,\Lambda} 1+w\log(2eD/w),\qquad J=v_p(a)+1.            \tag{5}
\]
For sufficiently large \(J\) this gives
\[
                       w\gg_{p,v,\Lambda}\frac{J}{\log(2+D/J)}.        \tag{6}
\]
Indeed, (5) first gives \(J\ll D\) since \(w\le D\).
When \(w<J\), put \(y=J/w\).
Then \(y\ll\log(2eD/J)+\log y\) after absorbing the constant term in (5), and hence \(y\ll\log(2+D/J)\).
When \(w\ge J\) the claimed bound follows directly.
Both (5) and (6) hold for every permitted choice of \(C\) at that exponent.
They concern the sum of all transport distances, with no division by \(D\).

<a id="separation"></a>
## A separation on a family of reciprocal algebraic units

Let \(n=3^r\to\infty\), take the [irreducible reciprocal unit minimum](Yin_C_G0915_v1.md#counterexample)
\[
        P_n=(1+X+\cdots+X^{n-1})^2-3X^{n-1},
\]
put \(N=\lfloor\sqrt n\rfloor\), and choose \(C_N=\prod_{j=1}^{N}(X^j-1)\).
The positive powers of the roots of \(P_n\) preserve degree, the measures \(m(P_n)\) stay in a fixed positive compact interval for large \(n\), and \(\deg C_N=O(\deg P_n)\).
For this particular multiplier and \(D=\deg(P_n C_N)\), the right side of (3) is \(O(\log^3(2N))\), whereas the \(L^2\) norm of the same difference of boundary logarithms for \(\Pi_{P_n C_N}\) and \(X^D-1\) is \(\gg\sqrt N\).

The angular count of the roots of \(P_n\) on any interval differs from its length times \(2n-2\) by \(O(1)\).
Indeed \((1-X)^2P_n\) has five terms and the [sector bound for sparse polynomials](Yin_C_G0879_v1.md#angular-count) applies before subtracting the two roots at \(1\).
Away from the grid endpoints, the grid of order \(j\) has centered initial-arc count \(-B_1(jt)\) up to a constant, with \(B_1(t)=\{t\}-1/2\).
The reference grid of order \(D\) has discrepancy at most one.
After subtracting a constant, the counting function of the example is therefore
\[
               F_0(t)=-\sum_{j=1}^{N}B_1(jt)+O(1)
\]
almost everywhere, with an absolutely bounded remainder off the finite set of grid endpoints and with \(F_0\) of mean zero.
The covariance of \(B_1(jt)\) and \(B_1(kt)\) is \(\gcd(j,k)^2/(12jk)\), by summing their Fourier series over common multiples.
The diagonal and nonnegativity give \(\|F_0\|_2\ge\sqrt{N/12}-O(1)\).
The Hilbert transform preserves this norm because \(F_0\) has mean zero.

For the \(L^1\) bound, truncate the sine Fourier series of \(B_1(t)\) at \(M=N^2\).
Its \(L^2\) error is \(O(M^{-1/2})\), so the sum of the dilated errors costs \(O(N/\sqrt M)=O(1)\) in \(L^1\).
At each retained frequency \(h\), \(\sum_{j\le N}\sin(2\pi hjt)\) has \(L^1\) norm \(O(\log(2N))\), by integrating the geometric sum bound \(\min(N,1/|\sin\pi t|)\) and using invariance under dilation by \(h\).
The Fourier coefficients cost \(O(\sum_{h\le M}1/h)\).
Thus \(\|F_0\|_1=O(\log^2(2N))\) and \(\|F_0\|_\infty=O(N)\).
Using \(E((F_0)_\pm)\le a_\pm\log(\|F_0\|_\infty/a_\pm)\) as in (4) gives the claimed \(O(\log^3(2N))\) bound in (3).
This separates the two estimates for the same multiplier on actual minima.
The choice \(C=1\) already has bounded phase discrepancy on these minima, so the example establishes no separation after optimizing over multipliers and supplies no long power windows of bounded positive measure.

## Assessment history

### Decision angular-transport-cost

| Field | Value |
| --- | --- |
| date | 2026-12-10T10:16 |
| status | proved |
| reason | The endpoint statement and all integral, transport and fixed-multiplier conclusions have passed independent review in the corrected version. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Entropy bounds for the Hilbert transform](#entropy) | Entropy bounds for the Hilbert transform. |
| argument | [Projected angular count and boundary mean](#angular) | Projected angular count and boundary mean. |
| argument | [Total angular transport at divisible exponents](#transport) | Total angular transport at divisible exponents. |
| argument | [Separation of estimates on one integer family](#separation) | Separation of estimates on one integer family. |
| dependency | [Power-orbit lower bound including multipliers](Yin_C_G0911_v6.md#powers) | Power-orbit lower bound including multipliers. |
| dependency | [Eisenstein family of reciprocal units](Yin_C_G0915_v1.md#counterexample) | Eisenstein family of reciprocal units. |
| dependency | [Sector count for a sparse polynomial](Yin_C_G0879_v1.md#angular-count) | Sector count for a sparse polynomial. |
| review | [Independent review](../audits/reviews/Yin_R_G1143_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-angular-transport-cost)
