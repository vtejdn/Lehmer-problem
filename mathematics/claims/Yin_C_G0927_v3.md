---
author: Yin
---

# Simultaneous phase correction and a finite integer test for long intervals

<a id="statement"></a>
## The saving and the finite test

Let \(\alpha\) be an algebraic unit of degree \(d\) such that \(\deg(\alpha^a)=d\) for every positive integer \(a\).
Let \(P_a\) be the monic minimal polynomial of \(\alpha^a\) and put \(\mu=m(P_1)\), with the [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) and natural logarithms.
Assume \(0<\mu\le 1/16\).
Use the [simultaneous powers](Yin_C_G0927_v1.md#separation)
\[
 \begin{gathered}
 k=\max\{2^j:j\ge0,\ 2^j\le\mu^{-1/4}\},\qquad A=\{1,\ldots,k\},\qquad b=k^3,\\
 F=\prod_{a\in A}P_a,\qquad H=(X-1)F,\qquad
 \sigma=\mu k(k+1)/2,\qquad \nu=b\mu .
 \end{gathered}
\]
The complete conjugate lists give \(m(P_a)=a\mu\).
These measures distinguish the irreducible factors, which are separable and have unit end coefficients.
Thus \(m(F)=m(H)=\sigma\), \(m(P_b)=\nu\), \(d\ge2\), \(k\ge2\) and \((2k)^{-4}<\mu\le k^{-4}\).

For \(\mathbb T=\mathbb R/\mathbb Z\), write \(e(t)=\exp(2\pi it)\) and let \(\|t\|_{\mathbb T}\) be the distance to the nearest integer.
On bilateral circle sequences use \(Sx=(x_{j+1})_{j\in\mathbb Z}\) and the [recurrence torus](Yin_C_G0927_v1.md#torus) \(X_Q=\ker Q(S)\).
The initial \(\deg Q\) coordinates are free for each polynomial used here.
All Haar measures are probabilities.
For \(y\in\mathbb T^N\) define
\[
 d_N(y)=\min_{x\in X_H}\frac1N\sum_{j<N}\|y_j+x_j\|_{\mathbb T}^2,\qquad
 U_N(y)=\max_{x\in X_H}\frac1N\sum_{j<N}\Re e(y_j+x_j),
\]
with indices starting at zero.
Constant shifts belong to \(X_H\), so \(U_N(y)=c_N((e(y_j))_{j<N})\) in the earlier notation.
For \(Y\) Haar on \(X_{P_b}\), set
\[
 \Delta=\lim_{N\to\infty}\mathbb E d_N(Y),\qquad
 r_\infty=\lim_{N\to\infty}\mathbb E U_N(Y).
\]
Here and below the unit and powers are fixed before taking either limit.

There is an absolute \(c_*>0\), [specified below](#correction), such that
\[
 d_N(y)\le \frac1{12}-c_*\sigma
       \qquad(N\ge1,\ y\in\mathbb T^N).                         \tag{A}
\]
The limits exist and satisfy
\[
 \frac{r_\infty}{2\pi^2}\le\frac1{12}-\Delta\le\frac{r_\infty}{6}. \tag{B}
\]
The [block estimate (C)](#blocks) keeps one constant phase for all blocks.
With the [explicit finite grids](#grids) and the [positive integer \(\mathcal I\)](#integer), it gives
\[
 \left|r_\infty-\frac{k}{2nJ}\log\frac{\mathcal I}{k^{2nJ}}\right|
       \le\frac{18}{k},\qquad
 \mathcal I\equiv(k^2+1)^{nJ}\pmod{Jk^{2k+2}}.                  \tag{D,E}
\]
The error and grid bounds are uniform over all the indicated units.
The [remaining lower bound](#limit) concerns the real logarithm of this integer.

**Provenance.**
Yin's research delegate developed this candidate argument on 2026-12-12 UTC for the [integer lifting question](Yin_C_G0927_v2.md#lifting).
The [earlier distortion estimate](Yin_C_G0927_v2.md#distortion) limits possible savings on long intervals.
Here a finite Riesz product produces a saving for arbitrary phases, and joining blocks with a common constant reduces the limiting comparison to a finite calculation.
The construction gives a smaller saving than the one required for the unrestricted question.

<a id="correction"></a>
## A correction for all coordinates at once

Use the absolute \(c_0\) in the [dissociation bound](Yin_C_G0927_v1.md#density), decreasing it to at most one if necessary.
One definite choice in that proof uses its function \(f(t)=h(t\xi+G)\), where \(h\) is differential entropy in nats, \(\xi\) is a fair bit and \(G\) an independent standard real Gaussian.
Take the least \(m\ge1\) for which \(\gamma=f(2^{1-m})-f(2^{-m})>0\), which exists by the limit and strict inequality there.
Take the least \(j\ge2\) for which \(\delta=2^{-j}\) has binary entropy in nats less than \(\gamma\), and set \(c_0=\delta/2\).
Put
\[
 t=\min\{1/2,(c_0/512)^{1/4}\},\qquad c_*=\frac{c_0t}{8\pi^2}.
\]
Since \(\sigma\le(k+1)/(2k^3)<1\), that bound supplies \(I\subset\{0,\ldots,N-1\}\) of size at least \(c_0\sigma N\) whose binary subset sums of \(X^i\bmod H\) are distinct.
Indeed the limiting maximal fraction in that result is the infimum of the finite maximal fractions.

For each observation \(y\), sample \(x\) on \(X_H\) with density
\[
                  f_y(x)=\prod_{i\in I}(1+t\Re e(y_i+x_i)).
\]
It is nonnegative, and its integral is one because every nonempty signed choice on \(I\) gives a nontrivial character.
This adapts the finite products of Ai Hua Fan, Klaus Schmidt and Evgeny Verbitskiy, [*Bohr chaoticity of principal algebraic actions and Riesz product measures*, §4.1, (4.1)–(4.3), and §5, proof of Theorem 5.1](https://arxiv.org/pdf/2103.04767v4#page=9), [journal edition](https://doi.org/10.1017/etds.2024.13).
Their dissociation condition ensures uniqueness of signed representations.
Here several representations may contribute to a Fourier coefficient, and we bound their total contribution directly.

We use the [power-sum argument](Yin_C_G0927_v1.md#separation) also for repeated terms.
If two lists of powers of \(\alpha\), each of length at most \(k\), have equal power sums of orders \(1,\ldots,k\), they agree as multisets.
In fact pad with zeros to length \(k\) and compare the degree-\(k\) truncations of
\(\log\prod_i(1-u_i z)=-\sum_{a\ge1}z^a\sum_i u_i^a/a\).
Exponentiation identifies the two products, of degree at most \(k\), and the original terms are nonzero.
This is the logarithmic form of [Newton's identities, Mas12, Problem 7(a), p. 2](../audits/literature/Mas12/readme.md#newton-identity-selected-attribution).
For a nonzero polynomial in \(\mathbb Z[X]\) divisible by \(F\), put each exponent's power of \(\alpha\) into the positive or negative list with the multiplicity given by the absolute coefficient.
The lists have equal power sums through \(k\) by evaluation at \(\alpha^a\) for \(a\in A\).
They cannot agree since the supports are disjoint and distinct exponents give distinct powers when \(\mu>0\).
Hence the sum of absolute coefficients is at least \(k+1\).
For a nonzero multiple of \(H\) the positive and negative lists also have equal lengths, so the norm is at least \(2k+2\).

In \(\int e(y_j+x_j) f_y(x)\,dx\), a surviving term has
\[
                  H\mid X^j+\sum_{i\in I}\epsilon_i X^i,
                \qquad \epsilon_i\in\{-1,0,1\}.
\]
The zero polynomial contributes \(t/2\) for \(j\in I\) and is unavailable otherwise.
Every other surviving term uses at least \(2k+1\) nonzero \(\epsilon_i\), even when the coefficient at \(j\) is two.
The sum of the weights \(2^{-|\operatorname{supp}\epsilon|}\) over all surviving terms is at most one.
It is the integral with \(t=1\) and all phases zero, a Fourier coefficient of a nonnegative function of integral one.
Thus
\[
 \int\frac1N\sum_{j<N}\Re e(y_j+x_j) f_y(x)\,dx
       \ge\frac{c_0t\sigma}{2}-t^{2k+1}\ge\frac{c_0t\sigma}{4}.
\]
Indeed \(k^2t^{2k}\) decreases for \(k\ge2\), and \(4t^4\le c_0/128\) while \(\sigma>1/(32k^2)\).

Independently add the same random \(u\in\mathbb T\) to every coordinate with density \(1+\Re e(u)\).
The [Fourier series for squared distance](Yin_C_G0927_v2.md#distortion) gives
\[
 \int_{\mathbb T}\|z+u\|_{\mathbb T}^2(1+\Re e(u))\,du
             =\frac1{12}-\frac{\Re e(z)}{2\pi^2}.
\]
The resulting point belongs to \(X_H\) and its expected cost proves (A).
The minimum exists by compactness, so one may also choose a deterministic correction with this bound.

<a id="comparison"></a>
## From the first harmonic to squared distance

The [superadditivity argument](Yin_C_G0927_v2.md#distortion) gives existence of \(\Delta\).
Similarly \(N\mathbb E U_N(Y)\) is subadditive by allowing separate maximizers on adjacent blocks and using stationarity.
Splitting into blocks of a fixed length and a remainder shows that \(r_\infty=\inf_N\mathbb E U_N(Y)\).
The continuous extrema are measurable since the optimizing torus is compact.
Adding the random constant above to a first-harmonic maximizer gives \(1/12-d_N(y)\ge U_N(y)/(2\pi^2)\).
In the other direction the absolutely convergent squared-distance series gives
\[
 \frac1{12}-d_N(y)\le \frac1{\pi^2}\sum_{\ell\ge1}
                                     \frac{U_N(\ell y)}{\ell^2}.
\]
Indeed \(\ell x\in X_H\) and a constant rotation realizes the absolute value of each complex average.
Multiplication by \(\ell\) preserves the Haar law of \(Y\) on its free initial coordinates.
Taking expectations and then limits proves (B).

<a id="lattice"></a>
## Covering in the coordinates of the roots

For one \(P_a\), represent real recurrence solutions as
\[
 x_j=\sum_{\gamma:P_a(\gamma)=0}v_\gamma\gamma^j,\qquad
 v_{\bar\gamma}=\overline{v_\gamma}.
\]
Use one real coordinate at each real root and the real and imaginary parts of \(v_\gamma\) at one member of each complex pair.
The linear map to the first \(d\) real observations is invertible by the Vandermonde determinant.
Its inverse image \(\Lambda\) of \(\mathbb Z^d\) is a full lattice, and reduction modulo \(\Lambda\) identifies the amplitude space with \(X_{P_a}\) by the unit end coefficients.
The dual lattice consists of the transposed images of the integer rows, hence of evaluations of \(R\in\mathbb Z[X]\) of degree below \(d\).
Its coordinates are \(R(\gamma)\) at a real root and \(2\Re R(\gamma),-2\Im R(\gamma)\) at a complex pair.

Let \(D_r\) multiply the coordinates at each root by \(r_\gamma>0\), equal on a conjugate pair.
In products and sums over roots count both members of each pair.
For any integer \(L\ge1\), the dual of \(D_r^{-1}L^{-1}\Lambda\) is \(LD_r\Lambda^*\).
For \(R\ne0\) its corresponding vector has sum norm at least
\[
 L\sum_\gamma r_\gamma |R(\gamma)|
 \ \ge\ Ld\left(\prod_\gamma r_\gamma\right)^{1/d}.
\]
Indeed the product of \(|R(\gamma)|\) is the absolute norm of a nonzero algebraic integer by irreducibility and the degree restriction.

Put
\[
                         C_d=4\sqrt2\,d\sqrt{\log(8d)/\pi}.
\]
We use the [cube covering estimate and conventions](../audits/literature/Ban95/Yin_U001.md#cube-covering) from Wojciech Banaszczyk, [Ban95, Lemmas 1.5, 2.6 and 2.10, pp. 222, 225 and 226](https://link.springer.com/content/pdf/10.1007/BF02574039.pdf#page=6).
The cited specialization bounds the product of the maximum-norm covering radius and the dual sum-norm minimum by \(4d\sqrt{\log(8d)/\pi}\).
This is an external input at the recorded statement and substitution scope.
Thus each amplitude vector differs from a point of \(L^{-1}\Lambda\) by a vector \(v\) satisfying
\[
                  |v_\gamma|\le
           \frac{C_d\,r_\gamma}{dL(\prod_\eta r_\eta)^{1/d}}.        \tag{1}
\]
The factor \(\sqrt2\) allows for the modulus of a complex coordinate.

<a id="gluing"></a>
## Joining two prescribed orbit segments

Consider a left block ending at or before time \(-g\) and a right block starting at time zero, where \(g\ge1\).
At the right start take the difference of the desired right and left orbits in \(X_{P_a}\).
In (1) use \(L=1\) and \(r_\gamma=\max(1,|\gamma|^g)\) to represent this difference by \(v\), since subtracting a lattice vector preserves it.
The product of weights is \(e^{ga\mu}\).
Add to the left orbit just the real solution with coordinates \(v_\gamma\) at \(|\gamma|>1\) and zero elsewhere.
At time \(j\le-g\) each added term has modulus at most \(C_de^{-ga\mu/d}/d\).
At \(j\ge0\) the difference from the right orbit modulo one consists of the omitted terms with \(|\gamma|\le1\), with the same bound on each term.
Thus the error in circle distance on either block is at most \(C_de^{-ga\mu/d}\), independently of both block lengths.

Every \(X_F\) orbit is a sum of \(X_{P_a}\) orbits.
Indeed, lift its first \(kd\) coordinates to the reals and solve for amplitudes on the \(kd\) distinct roots by the Vandermonde system.
Reduction of that real solution agrees everywhere by the recurrence.
The same reasoning adds one constant to give every \(X_H\) orbit.
Applying the preceding construction separately to the \(P_a\) components joins a pair of \(X_F\) segments with error at most
\[
             C_d\sum_{a=1}^k e^{-ga\mu/d}
                 \le 2C_d e^{-g\mu/d}\qquad(g\mu/d\ge\log2).       \tag{2}
\]
One common constant may be carried unchanged through every join.

For the qualitative distinction between orbit approximation and periodic approximation see D. A. Lind, [*Ergodic group automorphisms and specification*, §2, pp. 95–96](https://sites.math.washington.edu/~lind/Papers/ErgodicGroupAutomorphismsSpecification.pdf#page=3) and [§3, Theorem (i)–(ii), pp. 98–99](https://sites.math.washington.edu/~lind/Papers/ErgodicGroupAutomorphismsSpecification.pdf#page=6), Lecture Notes in Mathematics 729, pp. 93–104.
The scanned definition and theorem concern ergodic toral automorphisms, including the case of semisimple neutral eigenvalues in part (ii).
The constant factor in \(H\) prevents ergodicity on \(X_H\).
The estimate (2) is derived here on \(X_F\) and requires no periodic closing theorem.

<a id="blocks"></a>
## The finite block estimate with one constant phase

For arbitrary \(n\ge1\) set
\[
 V_n(y,c)=\max_{x\in X_F}\frac1n\sum_{j<n}\Re e(y_j+x_j+c),
 \qquad r_n=\max_{c\in\mathbb T}\mathbb E V_n(Y,c).
\]
Here \(r_n\) puts the choice of \(c\) outside the expectation, whereas \(U_n(y)=\max_c V_n(y,c)\).
For \(0<\epsilon\le1\) we claim
\[
 0\le r_n-r_\infty\le 2\pi\epsilon+\frac{2G}{n},\qquad
 G=1+\frac d\mu\log\frac{8C_d}{\epsilon}.                         \tag{C}
\]

First \(U_{mn}(Y)\) is at most \(\max_c m^{-1}\sum_{i<m}V_n(S^{in}Y,c)\) by allowing separate \(X_F\) corrections.
For fixed \(c\) the averages converge in \(L^1\) to \(\mathbb E V_n(Y,c)\).
In fact the nonzero frequencies on the source are nonzero elements of \(\mathbb Z[\alpha^b]\) and the shift by \(n\) multiplies them by \(\alpha^{bn}\).
Iterating gives distinct frequencies because \(\alpha\) is nontorsion.
Thus the average of each nontrivial character has squared \(L^2\) norm \(1/m\).
Approximate the continuous function on the initial \(d\)-torus by trigonometric polynomials, for example by convolution in each coordinate with the [kernels in the squared-distance proof](Yin_C_G0927_v2.md#distortion).
This gives the asserted convergence.
The averages and their expectations are \(2\pi\)-Lipschitz in \(c\).
Approximating \(c\) on a fixed finite mesh, then taking \(m\to\infty\) and shrinking the mesh, gives convergence of the maxima in \(L^1\).
It follows that \(r_\infty\le r_n\).

Fix a maximizing \(c\) for \(r_n\).
Arrange \(2^l\) blocks of length \(n\), joining adjacent pairs of already formed intervals at each level \(i=0,\ldots,l-1\) with
\[
             g_i=\left\lceil\frac d\mu
                         \log\frac{2^{i+2}C_d}{\epsilon}\right\rceil
\]
unused positions between them.
The left interval then ends \(g_i+1\) steps before the right start.
The total length is \(N_l=2^l(n+G_l)\), where
\[
 G_l=\sum_{i<l}2^{-i-1}g_i\le G
\]
by \(\sum_{i\ge0}2^{-i-1}(i+2)=3\).
For a given observation take block maximizers at this \(c\).
The successive joins (2) incur errors at most \(\epsilon 2^{-i-1}\), hence at most \(\epsilon\) in total at every retained position.
The real part loses at most \(2\pi\epsilon\) there and is at least \(-1\) on gaps.
All block starts are deterministic, so each original block optimum has expectation \(r_n\) by stationarity.
The pointwise comparison and \(r_n\le1\) give
\[
 \mathbb E U_{N_l}(Y)\ge
       \frac{n(r_n-2\pi\epsilon)-G_l}{n+G_l}
       \ge r_n-2\pi\epsilon-\frac{2G}{n}.
\]
Taking \(l\to\infty\) proves (C), including for inputs with neutral conjugates.

<a id="grids"></a>
## Grid sizes and approximation on the chosen block

From now on take
\[
 B=\log(8kC_d),\qquad n=\left\lceil\frac{kdB}{\mu}\right\rceil .
\]
With \(\epsilon=1/k\) in (C), \(G/n\le 1/n+1/k\le 2/k\).
For \(a\in A\cup\{b\}\) let \(L_a\) be the least power of two at least
\[
                       4k^2 C_dn\exp(a\mu n/d).
\]
Write \(X_Q[L]=\{x\in X_Q:Lx=0\}\).
Use the finite sets
\[
 \mathcal X=\prod_{a\in A} X_{P_a}[L_a],\qquad
 M=L_b,\qquad G_b=X_{P_b}[M],\qquad J=M^d,\qquad
 C=(4k)^{-1}\mathbb Z/\mathbb Z .
\]
The free initial coordinates give \(|G_b|=J\) and \(|\mathcal X|=\prod_{a\in A}L_a^d\).
All \(L_a\) divide \(M\), and \(4k\mid M\) since \(k\) is dyadic and \(M\ge4k\).
For \(\mathbf x=(x_a)_{a\in A}\in\mathcal X\) use the sum \(x=\sum_a x_a\), keeping the full multiplicity of the tuples.

Here are explicit size bounds.
For \(d\ge2\) we have \(d\le C_d\le16d^2\), so \(\log32\le B\le 6\log(kd)\).
In particular \(k^5d B\le n\le32 k^5d B\), whence \(\log n\le 7B\) by the upper bound.
Rounding up to powers of two gives
\[
 \begin{split}
 \log L_a &\le a\mu n/d+\log(8k^2C_dn)\le a\mu n/d+9B,\\
 \log M &\le (k^4+10)B,\qquad
 \frac{\log|\mathcal X|}{n}\le \sigma+9\mu\le\frac3{k^2}.
 \end{split}                                                     \tag{3}
\]
For \(M\) use \(n\le kdB/\mu+1\) and \(b\mu/d\le B\).
The last inequality follows from \((k+1)/(2k)+9/k^2\le3\).

For a single \(P_a\) take \(L=L_a\) and
\(r_\gamma=\max(1,|\gamma|^{n-1})^{-1}\) in (1).
The product of weights is \(e^{-(n-1)a\mu}\).
The image of \(L^{-1}\Lambda\) is exactly the \(L\)-torsion of the torus.
Thus any orbit can be approximated there with maximum circle error on the block at most
\[
                C_d e^{(n-1)a\mu/d}/L_a\le 1/(4k^2n).             \tag{4}
\]
For the source, choose the first closest grid point in a fixed ordering for each Haar point and translate both by an independent uniform grid point.
The resulting marginals are Haar and uniform on \(G_b\), respectively, with the same bound on their distance.
For the corrections use the decomposition into \(k\) summands and (4) on each.

Let \(V_n^*(y,c)\) restrict the maximum in \(V_n\) to sums from \(\mathcal X\), and put \(r^*=\max_{c\in C}J^{-1}\sum_{y\in G_b} V_n^*(y,c)\).
The mesh for \(c\) has covering radius \(1/(8k)\).
The two approximations and the Lipschitz bound give
\[
       |r^*-r_n|\le 2\pi\left(\frac{k+1}{4k^2n}+\frac1{8k}\right)
                      \le \frac{\pi}{k}.                          \tag{5}
\]

<a id="integer"></a>
## A positive integer from the signed words

Write \(R_\eta=\sum_{j<n}\eta_j X^j\) and \(w(\eta)=|\operatorname{supp}\eta|\).
For \(c\in C\) and \(y\in G_b\) define
\[
 \begin{split}
 Z_c(y)&=\sum_{\substack{\eta\in\{-1,0,1\}^n\\ F\mid R_\eta}}
      k^{w(\eta)}(k^2+1)^{n-w(\eta)}
         e\left(\sum_{j<n}\eta_j(y_j+c)\right),\\
 \mathcal I&=\frac1{4k}\sum_{c\in C}\prod_{y\in G_b} Z_c(y).
 \end{split}                                                     \tag{6}
\]
Here divisibility by \(F\) applies separately in each row.
The sum over constants imposes a condition on all the rows together.

The exact product formula is
\[
       Z_c(y)=\frac1{|\mathcal X|}
       \sum_{\mathbf x\in\mathcal X}\prod_{j<n}|k+e(y_j+x_j+c)|^2.   \tag{7}
\]
Indeed a factor expands as \(k^2+1+k e(u)+k e(-u)\) at phase \(u\).
Orthogonality on \(X_{P_a}[L_a]\) requires the coefficient vector of \(R_\eta\bmod P_a\) to vanish modulo \(L_a\), by the free initial coordinates.
Equivalently \(R_\eta(\alpha^a)\in L_a\mathbb Z[\alpha^a]\).
If nonzero its absolute norm is at least \(L_a^d\), whereas the embedding bound gives at most \(n^d e^{(n-1)a\mu}<L_a^d\).
Thus the condition is precisely \(P_a\mid R_\eta\).
The distinct monic irreducibles give the indicated product condition.
The same expansion with Haar measure on \(X_F\) gives the same value.
Every factor in (7) is strictly positive since \(k\ge2\).

To see integrality, expand the product over \(y\) in (6).
Averaging over \(C\) retains exactly the assignments \(y\mapsto\eta(y)\) for which \(4k\mid\sum_y R_{\eta(y)}(1)\), with coefficient one from that average.
The remaining phases are \(M\)-th roots of unity, so \(\mathcal I\) is an algebraic integer.
Every cyclotomic automorphism raises these roots to a power coprime to \(M\), which permutes the labels in \(G_b\) by multiplication and preserves the assignment condition.
Equivalently, averaging the unchanged sum over all odd powers modulo \(M\) replaces each root by an integer, since that average is zero except at \(1,-1\), which it fixes.
Consequently \(\mathcal I\in\mathbb Z_{>0}\).

<a id="estimate"></a>
## Recovering the limiting maximum

For every real \(u\), the logarithmic series at \(e(u)/k\) gives
\[
 \left|\log |k+e(u)|^2-2\log k-\frac{2}{k}\Re e(u)\right|
 \le 2\sum_{j\ge2}\frac{k^{-j}}j\le \frac{2}{k^2}.
\]
In (7) the log of the average of positive terms lies between the largest log and that log minus \(\log|\mathcal X|\).
By (3),
\[
 \left|\frac{k}{2n}\log\frac{Z_c(y)}{k^{2n}}-V_n^*(y,c)\right|
                 \le \frac1k+\frac{k}{2n}\log|\mathcal X|
                 \le \frac5{2k}.
\]
Average this estimate over \(y\) for each fixed \(c\).
Replacing the maximum of the resulting logarithms of products by the logarithm of their average costs at most \(k\log(4k)/(2nJ)\le1/k\) in the displayed normalization.
Together with (5) and (C) this yields
\[
        \boxed{\left|\frac{k}{2nJ}\log\frac{\mathcal I}{k^{2nJ}}
                            -r_\infty\right|\le \frac{18}{k}.}     \tag{D}
\]
Indeed \(5/2+1+\pi+2\pi+4<18\).
The product over observations is essential here because it computes the average of logarithms with a single common constant.

<a id="congruence"></a>
## Divisibility after translation of the observations

We claim
\[
             \boxed{\mathcal I\equiv(k^2+1)^{nJ}
                                      \pmod{Jk^{2k+2}}.}          \tag{E}
\]
In the expansion after averaging over \(C\), the all-zero assignment gives the displayed main term.
For any other surviving assignment let \(h\) count its nonzero rows and \(w\) the sum of their support sizes.
The [power-sum argument](#correction) gives \(w\ge h(k+1)\).

Translate the assignment by \(G_b\), so the word at \(y\) moves to \(y+\tau\).
This preserves \(w,h\) and the condition at \(1\), and multiplies the phase by the character
\[
                       e\left(\sum_y\sum_{j<n}\eta_j(y)\tau_j\right).
\]
This character is trivial on the stabilizer, whose size we denote by \(s\).
The orbit sum is zero for a nontrivial character, and otherwise equals \(J/s\) times a root of unity times \(k^w(k^2+1)^{nJ-w}\).
The stabilizer acts freely on the row labels and preserves the active rows, so \(s\mid h\).
Also \(s\) is a power of two since \(J\) is.

For \(h=1\), either \(w\ge4k\) or the constant-phase condition forces balance.
In both cases \(w\ge2k+2\) and \(s=1\).
For \(h=2\), a stabilizer of size two interchanges the two nonzero rows, which must then be identical.
If \(w=2k+2\), their common signed cardinality is divisible by \(2k\) and has modulus at most \(k+1<2k\).
This would force balance in each row, contradicting its support size.
Thus for \(s=2\) there is at least one extra power of the even integer \(k\).
For \(h\ge3\), \(w-2k-2\ge(h-2)(k+1)\ge h-1\ge\log_2 s\).
In all cases \(s\mid k^{w-2k-2}\).
After division by \(Jk^{2k+2}\) the sum of these orbit contributions is a rational algebraic integer, proving (E).

<a id="limit"></a>
## The missing real lower bound

Define
\[
                  \mathcal L=\frac1{nJ}
                      \log\frac{\mathcal I}{(k^2+1)^{nJ}}.
\]
By (D) and \(\log(1+k^{-2})\le k^{-2}\),
\[
           \left|r_\infty-\frac k2\mathcal L\right|\le\frac{19}{k}.
\]
On any hypothetical sequence of these units with \(\mu\to0\), along any one subsequence, (B) therefore gives
\[
       \sqrt{k}\,(1/12-\Delta)\longrightarrow+\infty
       \quad\Longleftrightarrow\quad
       k^{3/2}\mathcal L\longrightarrow+\infty .
\]
The [phase upper bound (8)](Yin_C_G0927_v1.md#coherence) gives \(r_\infty\le\sqrt{8\sigma/(c_0\nu)}\) since \(\nu\le1\).
Here \(\sigma/\nu=(k+1)/(2k^2)\).
Thus obtaining the right-hand divergence on a subsequence of every hypothetical shrinking family would give the contradiction required by the [unrestricted gap test](Yin_C_G0927_v2.md#lifting), using the [degree-preserving descent](Yin_C_G0927_v1.md#statement).
The integer is specified by finite data separately for each input.
Neither its congruence nor the saving of order \(\sigma\) in (A) proves that divergence or resolves [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision finite-phase-correction

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:29 |
| status | proved |
| reason | A dissociated set gives a uniform saving for every observation. Joining the orbit segments with one common constant controls the passage to a single finite positive integer. The two source slips are immaterial by the direct expansion and the strict cube bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Correction and finite test](#statement) | All admissible inputs and (A)–(E), with an absolute error in the finite approximation and a conditional final test. |
| argument | [Simultaneous correction](#correction) | Dissociated set, all undesignated terms with multiplicity and the constant rotation. |
| argument | [Comparison](#comparison) | Both limits at fixed input and the comparison of the savings. |
| argument | [Dual lattice](#lattice) | Real coordinates, dual sum norm and scale in (1). |
| argument | [Joining](#gluing) | Two pieces with the neutral roots and one common phase. |
| argument | [Longer intervals](#blocks) | Fixed constant, stationarity, gaps, limit and the error in (C). |
| argument | [Grids](#grids) | Torsion orders, size and approximation of the source and optimizing orbits. |
| argument | [Positive integer](#integer) | Collision conditions, Galois invariance and normalization. |
| argument | [Error](#estimate) | The absolute bound in (D). |
| argument | [Congruence](#congruence) | Translation orbits, stabilizers and small support cases. |
| argument | [Conditional comparison](#limit) | The exact scale required for a contradiction, without claiming that lower bound. |
| dependency | [Dissociation](Yin_C_G0927_v1.md#density) | The absolute fraction and its finite-interval interpretation. |
| dependency | [Phase bound](Yin_C_G0927_v1.md#coherence) | The upper bound for the limiting maximum. |
| dependency | [Distortion](Yin_C_G0927_v2.md#distortion) | Minimum and fixed-input normalization. |
| dependency | [Covering](../audits/literature/Ban95/Yin_U001.md#cube-covering) | The strict cube specialization and its sign qualification. |
| review | [Independent finding](../audits/reviews/Yin_R_G1518_v1.md#finding) | Whole proof, constants, arithmetic and source qualifications for the finite products and covering lemma. |

## Current assessment

[Selected decision](#decision-finite-phase-correction)
