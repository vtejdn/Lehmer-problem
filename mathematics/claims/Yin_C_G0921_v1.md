---
author: Yin
---

# Rational reciprocal polynomials with one-sided escape of the boundary logarithm

<a id="models"></a>
## Two signs of escape and the integral normalization cost

Use probability Haar measure \(\nu\) on the circle in radians.
Fix a sign \(\sigma\in\{1,-1\}\) and any real levels \(H_j\to+\infty\).
There are monic reciprocal polynomials \(P_j\in\mathbb Q[z]\), irreducible over \(\mathbb Q\), of unbounded degree, with every positive power of a root retaining the full degree.
Their constant coefficients are one and their monic logarithmic Mahler measures satisfy \(e^{-j}/2<m(P_j)<2e^{-j}\) for large \(j\).
Writing \(f_j=\log|P_j(e^{it})|-m(P_j)\), one has \(\sup_j\|f_j\|_1<\infty\) and
\[
 f_j\,d\nu \ \rightharpoonup\ 0,\qquad
 (\sigma f_j)1_{\{\sigma f_j>H_j\}}\,d\nu\ \rightharpoonup\ A\,d\nu,
 \qquad A=100.                                                        \tag{1}
\]
The opposite parts \((-\sigma f_j)_+\) are uniformly integrable.
For \(\sigma=-1\) the positive parts are uniformly bounded pointwise.
For \(\sigma=1\) the polynomials have simple unit-circle roots, so the asserted control of their negative parts is uniform integrability.
After taking a subsequence, both \(f_j^+\,d\nu\) and \(f_j^-\,d\nu\) converge to the same constant multiple of \(\nu\).

At every sufficiently large index \(j\), these same \(f_j\) satisfy \(\|B_k f_j\|_1\ge1/8\) for every [mixed-prime test](Yin_C_G0909_v4.md#mixed) with \(4\le s\le j+4\), every set of \(s\) primes in \([s^2,2s^2]\), every divisor \(k\) of their product and every choice of primitive rotations.
This includes all tests used at the [optimized size](Yin_C_G0909_v4.md#truncation) for the actual measure \(m(P_j)\).
The polynomials can have a common-denominator prime \(q_j\to\infty\), with at least one numerator coefficient nonzero modulo \(q_j\).
Their primitive integral polynomials are then \(q_jP_j\) and have logarithmic Mahler measure \(\log q_j+m(P_j)\).
In particular the nonmonic integral normalization costs at least \(\log2\).

<a id="fejer"></a>
## All of the finite tests on a moving regular grid

For a positive integer \(N\) put
\[
 K_N(t)=N^{-1}\left|\sum_{h=0}^{N-1}e^{iht}\right|^2.
\]
Its mean is one, it is nonnegative and its measures tend weakly to \(\delta_0\).
Write \(T_bu(t)=b^{-1}\sum_{i=0}^{b-1}u((t+2\pi i)/b)\).
For a fixed squarefree prime product \(r\), \(s=\omega(r)\), \(k\mid r\), and primitive rotations \(\zeta_p\), the row operator is
\[
 B_k=\frac{1}{2^s}\prod_{p\mid r}(I-\mathcal R_{\zeta_p})
       \sum_{b\mid k}\mu_{\rm M}(k/b)\frac b k\,T_b ,
 \qquad \mathcal R_\zeta u(t)=u(t+\arg\zeta).
\]
Here \(\mu_{\rm M}\) is the Möbius function.
The measures of \(T_bK_N\) tend to \(\delta_0\), since \(T_b\) pushes measures forward under multiplication by \(b\) in angular coordinates.
The rotations kill the constant one, and \(\sum_{b\mid k}\mu_{\rm M}(k/b)b/k=\varphi(k)/k\).
Thus \(B_k(K_N-1)\,d\nu\) tends weakly to \(\varphi(k)/(2^sk)\) times the alternating sum of the \(2^s\) atoms at the negative arguments of the subset products of the \(\zeta_p\).
The atoms are distinct by their coordinates of pairwise coprime orders, so the limiting total variation is \(\varphi(k)/k\).
This is at least \(1-\sum_{p\mid k}1/p\ge3/4\) for the prime choices in the statement.
Lower semicontinuity therefore gives \(\|B_k(K_N-1)\|_1\ge1/2\) for sufficiently large \(N\) for each row.
The family of rows and primitive rotation choices at each index \(j\) is finite, so the bound holds for all of them at once by taking \(N=N_j\) large enough.

Choose \(m_j=1+(\lceil 2(j+4)^2\rceil)!\).
Then \(m_j\equiv1\bmod r\) for every prime product at index \(j\).
For \(b\mid r\), the \(b\) inverse branches give \(T_b(u(m_j\,\cdot))=(T_bu)(m_j\,\cdot)\) by \((m_j,b)=1\).
The selected rotations commute with this dilation since \(\zeta_p^{m_j}=\zeta_p\).
It follows that all the preceding \(L^1\) bounds hold also for \(K_{N_j}(m_jt)-1\).
Take \(N_j\) so large that \(N_j\to\infty\), \(H_j/\sqrt{N_j}\to0\), and \(j!\mid N_j\).
For \(E_j=\{t:\operatorname{dist}(m_jt,2\pi\mathbb Z)\le N_j^{-1/2}\}\), one has \(\nu(E_j)=O(N_j^{-1/2})\) and
\[
         \int_{E_j^c}K_{N_j}(m_jt)\,d\nu=O(N_j^{-1/2}).
\]
This follows from \(K_N(t)\ll (N t^2)^{-1}\) for \(0<|t|\le\pi\).
At the same time \(K_{N_j}(m_jt)\,d\nu\rightharpoonup\nu\), since its mean is one and it has no nonconstant Fourier coefficient below \(m_j\) in absolute index.

<a id="realization"></a>
## Circle roots, one largest root and irreducibility over the rationals

First work in one undilated variable \(y\).
Let \(v(t)=A\sigma(K_{N_j}(t)-1)\).
It is an even real trigonometric polynomial of mean zero.
The entire function
\[
       \exp\left(2\sum_{n=1}^{N_j-1}\widehat v(n)y^n\right)
\]
has constant term one, real Taylor coefficients and boundary log modulus \(v\).
Approximation by its Taylor polynomials uniformly on the closed disk gives a real polynomial \(O\) with constant coefficient one, no zeros on the closed disk and \(\|\log|O(e^{it})|-v\|_\infty<1/j\).
Indeed the entire function has a positive minimum modulus on this compact set, so one may prescribe a uniform relative error.
Write \(O^*(y)=y^{\deg O}O(1/y)\).
For an integer \(D\ge1\), \(Z(y)=y^D O^*(y)/O(y)\) is a finite Blaschke product up to a constant of modulus one.
Its boundary phase \(\beta(t)\) has derivative \(D\) plus a finite sum of positive Poisson kernels contributed by the reflected zeros.
Choose \(D\) with \(D+\deg O\) even and \(D\le\beta'(t)\le2D\) everywhere.
Then the monic polynomial \(S(y)=O(y)+y^D O^*(y)\) is reciprocal with constant coefficient one.
The phase winds \(D+\deg O\) times with nonzero speed, so all zeros of \(S\) are simple and on the circle.
On the circle
\[
            \log|S|=\log|O|+\log|1+e^{i\beta(t)}|.
\]
The pushforward of Haar measure under \(\beta\bmod2\pi\) has density at most \((D+\deg O)/D\le2\).
Thus the last term belongs to a uniformly integrable family as \(j\) varies, has upper bound \(\log2\), and has \(L^1\) norm at most \(4\log2\).
Here \(\int\log|1+e^{it}|\,d\nu=0\) and its positive part is bounded by \(\log2\).

Now set \(m=m_j\) and \(\eta=e^{-j}\).
Start with \(V_0(z)=z^{2m}-2\cosh(\eta)z^m+1\).
Its exterior roots are \(e^{\eta/m}\) times the \(m\)-th roots of unity, and its interior roots are their reciprocal conjugates.
Replace the positive reciprocal pair \(e^{\pm\eta/m}\) by \(e^{\pm2\eta/m}\), giving the real monic reciprocal polynomial
\[
     V(z)=V_0(z)\frac{z^2-2\cosh(2\eta/m)z+1}
                          {z^2-2\cosh(\eta/m)z+1}.
\]
Its largest-modulus root is unique, positive and simple, and \(m(V)=\eta+\eta/m\).
The notation \(m(V)\) here denotes the logarithmic Mahler measure.
On the circle the log of the last ratio is nonnegative, has mean \(\eta/m\), and is at most \(\log(4\cosh^2(\eta/(2m)))\le\log6\).
These claims follow by dividing \(\cosh(2\eta/m)-\cos t\) by \(\cosh(\eta/m)-\cos t\) and using the two root pairs for the mean.
Also
\[
      \log|V_0(e^{it})|=\log(2\cosh\eta-2\cos(mt)).
\]
This function is at most \(\log(2+2\cosh1)\) and its negative part is bounded by the negative part of \(2\log|1-e^{imt}|\), which has the same integrable distribution for every \(m\).
The centered log of \(V\) is consequently uniformly integrable and differs in \(L^1\) by at most \(2\eta/m\) from a centered function of \(mt\).

The real polynomial \(S(z^m)V(z)\) has even degree, constant coefficient one, simple circle roots and a unique simple positive root of largest modulus.
Preserve monicity, constant coefficient and reciprocity in a rational approximation of its coefficients.
We can require the approximating polynomial to reduce modulo two to an irreducible reciprocal polynomial of this degree \(2l\).
Indeed an element of order \(2^l+1\) in \(\mathbb F_{2^{2l}}\) has degree \(2l\), since the order of \(2\bmod(2^l+1)\) divides \(2l\) and no proper divisor, which would be at most \(l\), suffices.
Its \(2^l\)-th power is its inverse, so its minimum is reciprocal.
For the real approximation choose a common arbitrarily large odd prime denominator \(q_j\) and numerators of the prescribed parities at the free coefficient positions.
At one free position avoid multiples of \(q_j\), which is possible within \(O(1/q_j)\) of the desired coefficient.
Reflect the free entries to retain reciprocity.
The resulting \(P_j\) is irreducible over \(\mathbb Q\) by monic reduction over the localization at two and irreducibility of its reduction.
Its primitive integral normalization is exactly \(q_jP_j\).

Take the approximation close enough to preserve the unique simple positive largest root and the simplicity and location on the circle of each original circle root.
For a simple unit-circle root \(\xi\), exactly one perturbed root lies near \(\xi\); reciprocal conjugation maps it to another root near \(\xi\), hence fixes it.
The original off-circle roots stay away from the circle at this fixed index.
The largest root has a singleton fiber under every positive power, so transitivity of the irreducible conjugate list gives singleton fibers everywhere.
The measures can be kept in \((e^{-j}/2,2e^{-j})\) by continuity.
Require also that the sup norm of the polynomial perturbation on the circle be less than \(1/j\) and its change of boundary log less than \(1/j\) in \(L^1\).
The latter continuity follows by factoring into linear factors and moving each root continuously as a multiset.
At a circle root one can use the \(L^2\) Fourier series of the log of a single factor, whose nonconstant coefficient magnitudes are bounded by \(1/(2|n|)\), uniformly as the root approaches from either side.
This proves all approximation requirements at each finite index.

<a id="defects"></a>
## The escaping mass and its sign on the same polynomials

In the resulting sequence write
\[
                 f_j=A\sigma(K_{N_j}(m_jt)-1)+w_j .
\]
The preceding construction gives a uniformly integrable family \(w_j\) with \(\|w_j\|_1\le 10\) for all sufficiently large \(j\).
Indeed the phase term costs at most \(4\log2\), the log of \(V_0\) costs at most \(2\log(2+2\cosh1)\) before centering, and the small relative, radial-pair and final approximation errors tend to zero in \(L^1\).
The centering costs \(o(1)\), since the monic measures tend to zero.
By the [uniform row norm bound](Yin_C_G0909_v4.md#operators), \(\|B_k w_j\|_1\le10e\).
Thus the same perturbed rational polynomials give \(\|B_k f_j\|_1\ge A/2-10e>1/8\) in every indicated row.

Up to an error tending to zero in \(L^1\), \(f_j\) is a centered function of \(m_jt\) with uniformly bounded \(L^1\) norm.
The error consists of the radial-pair change and the final rational perturbation after centering.
Since \(m_j\to\infty\), testing low Fourier modes and then uniformly approximating continuous test functions gives the signed convergence in (1).
The positive and negative parts also differ in \(L^1\) by \(o(1)\) from functions of \(m_jt\) with bounded means.
Their means are equal by centering, so any convergent subsequence of these means gives the stated common constant multiple of Haar measure.

Set \(u_j=A K_{N_j}(m_jt)\) and \(b_j=\sigma w_j-A\), so \(\sigma f_j=u_j+b_j\), where \(u_j\ge0\) and \(b_j\) is uniformly integrable.
The opposite parts are bounded by \(|b_j|\) and are therefore uniformly integrable.
Put \(D_j=\{\sigma f_j>H_j\}\).
Since \(\|f_j\|_1\) is bounded, \(\nu(D_j)\to0\) and \(\int_{D_j}|b_j|\to0\).
The mass of \(u_j\) outside \(D_j\) is at most
\[
            \int_{E_j^c}u_j\,d\nu+H_j\nu(E_j)+\int_{E_j}|b_j|\,d\nu=o(1).
\]
It follows that \(\|(\sigma f_j)1_{D_j}-u_j\|_1\to0\), proving the tail limit in (1).
For \(\sigma=-1\), \(\log|O|\le A+1/j\), the phase term is at most \(\log2\), and \(\log|V|\le\log(2+2\cosh1)+\log6\).
The final absolute polynomial perturbation by less than \(1/j\) therefore leaves a uniform pointwise upper bound for \(f_j\).
For \(\sigma=1\) the simple circle roots survive the perturbation and give unbounded essential negative logarithms at each index.

For each fixed integer \(a\ge1\) the centered log of the full \(a\)-th power polynomial is \(aT_af_j\).
Eventually \((a,m_j)=1\) and \(a\mid N_j\), so \(T_a(K_{N_j}(m_j\,\cdot))=K_{N_j/a}(m_j\,\cdot)\) by the triangular Fourier coefficients of the Fejér kernel.
The functions \(T_aw_j\) stay uniformly integrable, by truncating \(w_j\) and applying the \(L^1\) and \(L^\infty\) contraction bounds.
Replacing \(N_j\) by \(N_j/a\) in the tail proof leaves \(H_j/\sqrt{N_j/a}\to0\).
Consequently the normalized transfer \(T_af_j\) has the same signed, one-sided and tail limits as in (1), and the centered log of the power polynomial has escaping mass \(aA\) at the levels \(aH_j\).

## Assessment history

### Decision rational-one-sided-escape

| Field | Value |
| --- | --- |
| date | 2026-12-10T13:07 |
| status | proved |
| reason | The Fejér model and rational approximation give irreducible rational polynomials with one-sided tail escape and identify the integral normalization cost. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One-sided rational models](#models) | One-sided rational models. |
| argument | [Concentration and mixed tests on the grid](#fejer) | Concentration and mixed tests on the grid. |
| argument | [Rational reciprocal realization](#realization) | Rational reciprocal realization. |
| argument | [Concentration after perturbation](#defects) | Concentration after perturbation. |
| dependency | [Mixed tests](Yin_C_G0909_v4.md#mixed) | Mixed tests. |
| dependency | [Uniform row norms](Yin_C_G0909_v4.md#operators) | Uniform row norms. |
| dependency | [Comparison with the actual measure scale](Yin_C_G0909_v4.md#truncation) | Comparison with the actual measure scale. |
| review | [Independent review](../audits/reviews/Yin_R_G1178_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-rational-one-sided-escape)
