---
author: Yin
---

# Changing a polar spectrum by nonnormal cyclotomic padding

<a id="question"></a>
## Can padding bring the polar spectrum close to a prescribed integral one?

On 28 December 2026 UTC a strategy delegate for Sheng Yin tested in working draft D39 whether a change of metric or auxiliary spectrum could bring the polar spectrum of a small record close to a full integral unitary spectrum.
This is an exploratory test in [S37](../strategies/Yin_S_G0037.md#mechanisms) for [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [polar determinant comparison](../claims/Yin_C_G0950_v1.md#polar) and the [first unequal coefficient estimate](../claims/Yin_C_G0950_v1.md#distance) would then give a contradiction.
The [independent review of C950 v1](../audits/reviews/Yin_R_G2428_v1.md#finding) covers the input.
The following deductions have no independent review.
The test below isolates the spectral movement required even before invoking integrality.
The same nonnormal block gives two completions that separate this movement from the requirement of full conjugate orbits.

<a id="cost"></a>
## Concentration required for a gain in total chord length

Let \(A=US\) be the polar decomposition of an invertible complex matrix with \(|\det A|\ge1\).
Write \(E=\sum_j\log^+s_j(A)\) for its total singular expansion as in [C926 v1](../claims/Yin_C_G0926_v1.md#statement).
Let \(X\) be the multiset of directions of its eigenvalues and \(W\) the spectrum of \(U\).
Let \(V\) be any multiset on the circle of the same size, and suppose \(X,V\) are each closed under complex conjugation.
No symmetry of \(W\) is required.
Write \(D\) for minimum total chord length in a matching with multiplicities.

For a multiset \(Z\) on the circle use the counting measure \(\nu_Z\) of the angles of its complex conjugates.
Let \(g\) be the mean zero periodic step function with distributional derivative \(\nu_X-\nu_V\).
In particular \(g\) is odd up to a null set.
Use radians and unnormalized length for \(|H|\), and put
\[
  B_g(a)=\sup_{|H|\le a}\int_H |g(t)|\,dt,\qquad
  K=\sup_I|\nu_X(I)-\nu_V(I)|
\]
over measurable sets \(H\) and half-open arcs \(I\), respectively.
The oscillation of \(g\) is at most \(K\), so \(B_g(a)\le aK\).
For every integer \(k\ge1\) the estimate is
\[
 D(X,V)\le \bigl(1+2(32E/k)^{2/3}\bigr)D(W,V)
       +16E\sum_{j=1}^{k-1}\frac1j+B_g(32E/k).                    \tag{1}
\]
It applies to changing the metric on the whole stabilized space.
Common padding of \(X,V\) leaves \(g,K,D(X,V)\) unchanged, even if the padded subspaces are coupled in \(A\).
For the last equality a common atom can be matched to itself by shortcutting two edges using the triangle inequality.

Suppose \(E\to0\), \(D(W,V)\) stays bounded and \(D(X,V)-D(W,V)\ge\gamma>0\).
Taking \(k=\lfloor\exp(\gamma/(64E))\rfloor\) in (1) gives eventually
\[
 B_g\bigl(64E\exp(-\gamma/(64E))\bigr)\ge\gamma/2,\qquad
 K\ge\frac{\gamma}{128E}\exp(\gamma/(64E)).                       \tag{2}
\]
Indeed the harmonic sum costs at most \(\gamma/4+16E\), the additional multiple of \(D(W,V)\) tends to zero and \(E=0\) would make \(A\) unitary.
This requires a fixed amount of the original discrepancy on a set of exponentially small length.
The [rank comparison](../claims/Yin_C_G0904_v185.md#cayley) and its [inverse on Salem inputs](../claims/Yin_C_G0904_v187.md#statement) use counts in arcs.
Here even allowing arbitrary rank, the size and concentration of the discrepancy constrain how much the polar movement can improve a specified matching.

For an integral characteristic polynomial of positive logarithmic measure \(\mu_A\le E\) and an integral unitary comparison, [C917 v15](../claims/Yin_C_G0917_v15.md#comparison) gives \(D(X,V)\ge1-5\mu_A\) once \(E<\log 2\), since then \(1\le|\det A|\le e^E<2\) and the determinant is integral.
The comparison is cyclotomic because taking all positive powers of its eigenvalues gives monic integral polynomials with coefficients bounded at fixed degree, so each eigenvalue has only finitely many distinct powers.
Thus the proposed \(D(W,V)\le1-\delta\) would require (2) with \(\gamma=\delta/2\) for small \(E\).
This use of the angular estimate does not need the first unequal coefficient bound for nonnormal matrices.

<a id="proof"></a>
## From logarithmic moduli to chord lengths

Put \(F_Z(z)=\prod_{\zeta\in Z}(1-z\zeta)\) and let \(h=\log(F_W/F_X)\) on the open disk with \(h(0)=0\).
Use probability measure \(d\omega=dt/(2\pi)\) in this paragraph.
Apply [the polar determinant estimate (1)](../claims/Yin_C_G0950_v1.md#polar) to \(A\) and to the diagonal matrix of its eigenvalues.
The diagonal realization has expansion \(\mu_A=\sum_j\log^+|\lambda_j(A)|\).
The common characteristic polynomial cancels in the logarithmic difference, giving
\[
                  \int|\Re h|\,d\omega\le (2E-\mu_A)+\mu_A=2E.
\]
The boundary real part has mean zero since both spectra lie on the circle.
Write \(p_+,p_-\) for its positive and negative parts, each of integral at most \(E\).
Define
\[
 h_\pm(z)=\int\frac{e^{it}+z}{e^{it}-z}p_\pm(t)\,d\omega(t).
\]
Their real parts are nonnegative and \(h=h_+-h_-\) by the [logarithmic Fourier expansion](../claims/Yin_C_G0917_v5.md#coefficient) and normalization at zero.
For \(a>0\) the real part of \(w/(w+a)\) is nonnegative on the closed right half-plane and at least \(1/2\) for \(|w|\ge a\) there.
Taking circular means at any radius \(0<r<1\) therefore gives
\[
 \omega\{t:|h_\pm(re^{it})|\ge a\}\le 2E/a .
\]
If \(|\Im h|>s\), at least one of the two moduli exceeds \(s/2\).
Pass to radial limits away from the finite singular set and then increase \(s\) to \(\pi j\) from below.
For \(f(t)=\Im h(e^{it})/\pi\) this gives
\[
                 |\{t:|f(t)|\ge j\}|\le16E/j\qquad (j\ge1)       \tag{3}
\]
in radians.

On \(0<t<2\pi\) the argument of \(1-e^{it}\) is \((t-\pi)/2\).
Thus the slopes cancel in \(f\), and its derivative is \(\nu_X-\nu_W\).
Also \(\prod W=\det A/|\det A|=\prod X\), so the constant angle difference divided by \(2\pi\) is integral modulo the jumps.
In particular \(f\) is integer valued.

There is an even function \(\phi\) of Lipschitz constant at most one for chord distance with
\[
                    \int\phi\,d(\nu_X-\nu_V)=D(X,V).
\]
Indeed on the union of the two supports put directed edges of chord length in both directions and add edges from each source to its optimally matched target of weight minus their chord length.
A simple negative cycle would reroute the matched targets to the next sources on the cycle at smaller total cost by the triangle inequality.
Thus shortest path distances from an extra vertex with zero weight edges to all points are finite, satisfy the Lipschitz inequalities and attain equality on every matched pair.
Extend by the minimum over support points of the assigned value plus distance to the point.
Averaging with the reflection in \(t=0\) preserves the integral.

Delete from \(\phi'\) the set \(H\) where \(|f(t)|\ge k\) or \(|f(-t)|\ge k\), of length \(a\le32E/k\).
The derivative \(\psi'=\phi'1_{H^c}\) is odd and integrates to a periodic absolutely continuous function \(\psi\).
On an arc of length \(\ell\le\pi\) the endpoint difference of \(\psi\) is at most \(\min(\ell,2\sin(\ell/2)+a)\).
Consequently its chord Lipschitz constant is at most \(1+2a^{2/3}\).
For \(0<a\le1\) and \(\ell\le a^{1/3}\) use \(2\sin(\ell/2)\ge\ell-\ell^3/24\).
For longer arcs use \(2\sin(\ell/2)\ge2\ell/\pi\), and \(a>1\) follows from the same bound on all arcs.
The case \(a=0\) is immediate.

Replacing \(\phi\) by \(\psi\) in the integral costs at most \(\int_H|g|\,dt\) by integration by parts.
The contribution of \(\nu_W-\nu_V\) is at most \((1+2a^{2/3})D(W,V)\) by matching.
The absolute contribution of \(\nu_X-\nu_W\) is at most \(\int_{H^c}|f|\,dt\) by integration by parts again.
Summing (3) from \(1\) to \(k-1\) bounds this last integral because \(f\) is integer valued.
This proves (1).

<a id="completion"></a>
## Two completions of the same block

Take \(n\ge2\), \(0<\varepsilon\le1\) and a power of two \(L\ge n^2/\varepsilon\).
Let \(\Lambda\) be the roots of \(x^L+1\), and take the \(n\) upper half-plane roots nearest to \(1\) as \(Z_+\).
Write \(Z=Z_+\cup\overline{Z_+}\), let \(D_Y\) denote a diagonal matrix with entries from \(Y\), and put
\[
 N_{ij}=n^{-1}1_{\{i<j\}},\qquad B=D_{Z_+}+2\varepsilon N,\qquad
 C=B\oplus\overline B .
\]
Write \(Q\) for the polar spectrum of \(C\).
All implied constants below are absolute.
Then
\[
                E(C)=O(\varepsilon),\qquad
 D(Z,Q)=\frac4\pi\varepsilon\log n+O(\varepsilon).                \tag{4}
\]

In trace norm \(\|D_{Z_+}-I\|_1\le\pi n^2/L\).
The matrix \(N+N^*\) has trace norm at most two and \(\operatorname{tr}N^*N\le1/2\).
Expanding \(B^*B-I\) first with \(D_{Z_+}=I\) and then bounding the two additional cross terms by \(4\varepsilon\|D_{Z_+}-I\|_1\|N\|_{\rm op}\) gives \(\|B^*B-I\|_1=O(\varepsilon)\).
Hence for the polar unitary \(U_B\),
\[
 E(B)\le\|B-U_B\|_1=\sum_j|s_j(B)-1|\le\|B^*B-I\|_1=O(\varepsilon).
\]
Since \(2N=(N+N^*)+(N-N^*)\), it follows that
\(\|U_B-I\|_1=\varepsilon\|N-N^*\|_1+O(\varepsilon)\).

For \(r^n=-1\) the vector \((1,r,\ldots,r^{n-1})\) is an eigenvector of \(n(N-N^*)\) with eigenvalue \((1+r)/(1-r)\) by summing the geometric series.
The skew Hermitian matrix thus satisfies
\[
 \|N-N^*\|_1=\frac1n\sum_{j=0}^{n-1}
       \left|\cot\frac{(2j+1)\pi}{2n}\right|
       =\frac2\pi\log n+O(1).
\]
Indeed pair the two ends of the sum and use \(\cot u=1/u+O(1)\) on \(0<u\le\pi/2\) and the harmonic sum over the odd integers.
The total chord cost from \(2n\) copies of one to \(Q\) is \(2\|U_B-I\|_1\), and replacing those copies by \(Z\) costs \(O(\varepsilon)\).
This proves (4).

* **Completing the original orbits.**
  For \(A_1=C\oplus D_{\Lambda\setminus Z}\) the characteristic polynomial is \(x^L+1\), with simple roots, and \(A_1^L=-I\).
  The total distance between its eigenvalue directions and its polar spectrum is exactly \(D(Z,Q)\) by cancellation of common atoms.
  In particular one may take \(\varepsilon=\pi/(2\log n)\) for sufficiently large \(n\), obtaining distance tending to two at vanishing expansion.
  Adjoining the normal realization of a [strict record](../claims/Yin_C_G0933_v35.md#records) adds its measure to the expansion and leaves this distance unchanged.
  For a fixed original comparison and the same grid \(\Lambda\) on both sides, (2) excludes a fixed gain as \(\varepsilon\to0\) if the original cost stays bounded.
  Indeed one can replace the normal block by its directions for this estimate, leaving both angular lists unchanged and charging only \(E(C)\).

* **Completing the polar spectrum.**
  Let \(\Xi\) be the roots of \(x^{2L}+1\).
  Choose \(n\) distinct conjugate pairs \(Y\subset\Xi\) with \(D(Q,Y)=O(n^2/L)\).
  Indeed each eigenvalue of \(U_B\) can be matched successively to a grid point from an unused conjugate pair within angle \(2\pi n/L\), since the spacing is \(\pi/L\) and at most \(2n-2\) points are unavailable.
  Match its conjugate to the conjugate grid point.
  For \(A_2=C\oplus D_{\Xi\setminus Y}\) the polar cost to \(\Xi\) is \(O(\varepsilon)\), while the original cost is \(D(Z,Y)=\frac4\pi\varepsilon\log n+O(\varepsilon)\).
  Both costs follow by cancellation and (4).
  All eigenvalues are simple, the determinant is one and the characteristic polynomial is real and reciprocal.
  For \(2n<L\) it cannot be integral, since it includes a proper nonempty subset of the roots of \(x^L+1\), which is irreducible by [Eisenstein's criterion](../audits/literature/Hun74/readme.md#eisenstein) at two after translation by one.
  Adjoining \(\operatorname{diag}(e^\varepsilon,e^{-\varepsilon})\) and two copies of \(1\) on the comparison side preserves the two costs, gives positive logarithmic measure \(\varepsilon\) and leaves the same failure of integrality.

The first completion shows that the total polar movement need not tend to zero uniformly in dimension even with a simple integral spectrum.
The second realizes a fixed gain toward an integral unitary spectrum at small total expansion when the original spectrum can omit Galois conjugates.
The missing construction would have to realize the concentration in (2) for the actual signed comparison of a record and complete the prescribed orbits while retaining the gain.
Neither the large movement of a common auxiliary block nor a finite order comparison by itself supplies that construction.
I would reopen this test with a mechanism forcing the missing conjugates into the same low cost comparison.

<a id="attribution"></a>
## Comparison with known results

The proofs above derive the finite matching duality, the weak estimate for harmonic conjugates and the cotangent spectrum directly.
I checked the following parallels when retaining the test.

* For matching with multiplicities and cancellation see [Bubenik and Elchesen](../audits/literature/BE22/readme.md#edition), Definitions 4.1 and 4.2 and Corollary 4.6, pp. 12–13, with exponent one and empty distinguished set.
  Their Theorem 5.3 and Proposition 5.24 on pp. 16 and 21 connect Kantorovich–Rubinstein duality to this finite problem.
* [Strzelecki](../audits/literature/Str16/readme.md#edition) attributes the two-sided weak estimate to Kolmogorov on p. 1.
  Theorem 1.1, (1.2) on p. 2 with \(c=1\) applied to both signs of \(\Re h\) gives the bound \(8E/j\) in radians in place of \(16E/j\) in (3).
  Indeed the threshold for the conjugate is \(\pi j\), the input norm for probability arclength is at most \(2E\), and the passage to radians multiplies probability by \(2\pi\).
* In [Ejsmont and Lehner](../audits/literature/EL21/readme.md#edition), Lemma 2.1, p. 4, take \(\alpha=\pi/2\).
  The matrix in (2.1) is \(\mathrm i n(N-N^*)\).
  Its eigenvalues after (2.3) agree with the displayed spectrum after reversal of the index and multiplication of our skew matrix by \(\mathrm i\).
