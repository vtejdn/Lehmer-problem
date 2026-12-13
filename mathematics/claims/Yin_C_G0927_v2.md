---
author: Yin
---

# Rounding a powered orbit and lifting its phases through an integer recurrence

<a id="statement"></a>
## Two length regimes for the same powers

Let \(\alpha\) be an algebraic unit of degree \(d\) such that every positive power still has degree \(d\).
Write \(P_a\) for the minimum of \(\alpha^a\) and \(\mu=m(P_1)\) for its [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract).
Assume \(0<\mu\le1/16\) and use the [simultaneous powers](Yin_C_G0927_v1.md#separation)
\[
 \begin{gathered}
 k=\max\{2^j:j\ge0,\ 2^j\le\mu^{-1/4}\},\qquad q=2k,\qquad
 A=\{1,\ldots,k\},\qquad b=k^3,\\
 H=(X-1)\prod_{a\in A}P_a,\qquad D=\deg H=1+kd,\qquad
 \sigma=m(H)=\mu k(k+1)/2,\qquad \nu=m(P_b)=b\mu .
 \end{gathered}
\]
In particular \(k\ge2\), \((2k)^{-4}<\mu\le k^{-4}\), \(\sigma\asymp k^{-2}\) and \(\nu\asymp k^{-1}\).
We use the [recurrence tori](Yin_C_G0927_v1.md#torus) \(X_Q=\ker Q(S)\) on bilateral circle sequences, with \((Sx)_j=x_{j+1}\) and Haar probability.
Let \(\|t\|_{\mathbb T}\) denote distance to the nearest integer.

Take \(Y\) Haar on \(X_{P_b}\).
Write \(qY_j=K_j+U_j\) modulo \(q\), where \(K_j\in\mathbb Z/q\mathbb Z\) and \(-1/2\le U_j<1/2\).
This means multiplying any real representative of \(Y_j\) by \(q\) and rounding to the nearest integer with this half-open convention.
The two recurrences \(P_b,P_k\) have identical \(q\)-torsion sequences.
Define the defects \(D_j=(P_k(S)K)_j\bmod q\).
For \(1\le h\le\min(d,\lfloor k^{1/6}\rfloor)\), every \(w\in(\mathbb Z/q\mathbb Z)^h\) and every initial rounded block \(u\in(\mathbb Z/q\mathbb Z)^d\),
\[
 \Pr\big((D_0,\ldots,D_{h-1})=w\mid(K_0,\ldots,K_{d-1})=u\big)
           =q^{-h}(1+o(1)) .                                        \tag{9}
\]
The relative error tends to zero as \(k\to\infty\), uniformly in these choices and the degree.
The same estimate holds without conditioning.
Thus, although any initial rounded block extends uniquely to a common torsion sequence, the probability of agreement for the next \(h\) digits is \(q^{-h}(1+o(1))\).
For each fixed input the entropy rate of the defects in nats is at most \(\nu\).
The finite-window estimate gives no lower bound for that rate.

In the other regime we first fix the input and take \(N\to\infty\).
The [minimum mean squared error](#distortion) in correcting \(Y\) by an arbitrary point of \(X_H\) converges to a value at least \(1/12-O(k^{-1/2})\).
The [affine restriction](#affine) yields the exact limit \(1/12\) for any subexponential number of affine choices, even with adaptive selection.
The distinction matters for the [integer minimization and gap test](#lifting).

**Provenance.**
This candidate argument is a project deduction developed by Yin's research delegate on 2026-12-12 UTC.
It tests whether the [Frobenius congruences](Yin_C_G0911_v1.md#digits) can transfer the phase alignment of common torsion points to a typical orbit.
The distortion estimate uses [the first candidate's equation (8)](Yin_C_G0927_v1.md#coherence) with the powers above.
The grid calculation and affine restriction have separate proofs.
The new statements concern lattice lifts of the same phases and leave the [unrestricted question](../tasks/Yin_T_G0001_v1.md#contract) unresolved.

<a id="minimum"></a>
## A discrete lower bound for the integer relations

For \(a\) a power of two one has \(P_{2a}\equiv P_a\bmod 2a\).
Indeed the coefficient map sending a monic polynomial to the polynomial of its squared roots consists of integral polynomials congruent modulo two to the corresponding coordinate squares.
This follows by multiplying the polynomial at \(X\) and \(-X\), adjusting the leading sign and reading the coefficients of \(X^2\).
On integer inputs the first step fixes the coefficients modulo two.
Inputs congruent modulo \(2^l\) with \(l\ge1\) give outputs congruent modulo \(2^{l+1}\) by the difference of the squares and the even remainder terms.
Iteration gives the assertion, using preservation of degree to identify each full list with its minimum.
This is the dyadic case of [the power polynomial congruence](Yin_C_G0911_v1.md#digits).
In particular \(P_b\equiv P_k\bmod q\) and \(P_{2b}\equiv P_b\bmod 2b\).

Let \(T\) be the \(h\) by \(d+h\) matrix with rows the coefficient vectors of \(X^jP_b\), \(0\le j<h\), in ascending order.
For every \(1\le h\le d\),
\[
                \min_{0\ne v\in\mathbb Z^h}\|T^t v\|_2
                       \ge\sqrt{2b}\, e^{-2\nu}.                    \tag{10}
\]
Here and below the superscript \(t\) denotes transpose.
Indeed each nonzero integer combination of the rows represents a nonzero polynomial \(R\) of degree less than \(2d\).
Since \(P_{2b}\ne P_b\) by their different positive measures and both are irreducible of degree \(d\), \(R(\alpha^{2b})\ne0\).
It belongs to \(2b\mathbb Z[\alpha^{2b}]\) by the congruence.
Taking the absolute field norm and bounding each embedding by the coefficient length \(\ell(R)\) times the appropriate power of the exterior modulus gives
\[
             (2b)^d\le |N_{\mathbb Q(\alpha)/\mathbb Q} R(\alpha^{2b})|
             \le \ell(R)^d e^{4d\nu}.
\]
Each integer coefficient has absolute value at most its square, so \(\ell(R)\le\|R\|_2^2\) for the coefficient norm.
This last step is essential for (10).

<a id="sections"></a>
## Cube sections and probabilities of residues

We give the general calculation for any monic integral \(Q\) of degree \(d\ge1\) and constant term \(\pm1\), replacing \(P_b\) by \(Q\) in \(T\).
In this calculation take arbitrary integers \(h\ge1\), \(q\ge2\).
Put \(G=TT^t\) and \(\lambda=\min_{0\ne v\in\mathbb Z^h}\|T^t v\|_2\).
Let \(V\) have independent uniform coordinates in \([-1/2,1/2)\) in dimension \(d+h\).
The last \(h\) columns of \(T\) form a lower triangular matrix \(B\) with diagonal one.
Writing the first \(d\) columns as \(C\), a density for \(TV\) at \(s\) is
\[
 g(s)=\int_{[-1/2,1/2)^d}
       {\bf1}_{[-1/2,1/2)^h}(B^{-1}(s-Cv))\,dv .
\]
This follows by substitution in the last \(h\) variables, with Jacobian one.

For Haar \(Y\) on \(X_Q\), the centered errors \(U\) are the centered representatives of the Haar point obtained by multiplication by \(q\).
The entire error sequence is independent of the first \(d\) rounded digits.
Indeed each initial phase gives a uniform digit and an independent uniform remainder, the initial phases are independent, and the recurrence modulo one determines the later errors.
For every initial error vector \(v\) there is exactly one \(s\in\mathbb Z^h\) for which \(B^{-1}(s-Cv)\) is in the indicated cube, since \(B^{-1}\mathbb Z^h=\mathbb Z^h\).
These last coordinates are precisely the centered continuation.
Consequently \(TU\) on this window takes integral values with probabilities \(g(s)\), and \(TK=-TU\bmod q\).
This argument computes the sections directly without conditioning a continuous law on a null event.

Let \(f(x)=\sqrt{\det G}\,g(G^{1/2}x)\).
It is the density of \(W=G^{-1/2}TV\).
The rows of \(G^{-1/2}T\) are orthonormal, so this is a projection of the uniform cube after an isometry of its image.
The closed cube gives the same section volumes at every \(s\).
Indeed a change from the half-open cube concerns only faces, and no coordinate is constant on a fiber of \(T\).
The latter follows because the kernel consists of the real recurrence solutions on the window, in which any \(d\) consecutive coordinates are free by the two unit end coefficients.
Hence each face has section of \(d\)-dimensional volume zero.
It follows that \(f\) is even and log-concave, with maximum \(f(0)>0\).
For log-concavity apply the multiplicative Brunn–Minkowski inequality to two parallel cube sections translated into the common kernel and use inclusion of their weighted sum in the intermediate section.
See Bo'az Klartag, [Kla22, Lecture 2, p. 1, Corollary 1 and the preceding inequality](https://www.weizmann.ac.il/math/klartag/sites/math.klartag/files/uploads/minerva_lecture2.pdf#page=1).
The arbitrary-subspace statement on that page applies here, with density normalized by the cube volume, which is one.
Only that inequality is needed from the lecture.

<a id="covering"></a>
## Uniform estimates for the section sums

The set \(\mathcal K=\{x:f(x)\ge e^{-12h}f(0)\}\) contains a Euclidean ball of absolute radius about zero.
To see this, for any unit vector \(u\), the variable \(Z=u^tW\) is a sum of independent centered uniform variables with squared weights summing to one.
Thus \(\mathbb E Z^2=1/12\) and \(\mathbb E Z^4\le3/12^2\) by expansion, since the fourth moment of one coordinate is \(1/80\).
Cauchy–Schwarz applied to \(Z^2\) on \(\{|Z|\ge1/\sqrt{24}\}\) gives probability at least \(1/12\).
On the complement of \(\mathcal K\), log-concavity gives \(f(x)\le e^{-6h} f(x/2)\).
Its mass is at most \(2^h e^{-6h}<1/12\).
The convex symmetric set \(\mathcal K\) therefore has support at least \(1/\sqrt{24}\) in every direction.
It contains the ball of radius \(r_0=1/6\) by separation.

With the [lattice conventions of Ban95](../audits/literature/Ban95/Yin_U001.md#lattice-conventions), let
\[
 L=qG^{-1/2}\mathbb Z^h,\qquad L^*=q^{-1}G^{1/2}\mathbb Z^h .
\]
The dual Euclidean minimum is \(\lambda/q\), so its minimum in the sum norm is at least \(\lambda/q\).
The [cube covering estimate](../audits/literature/Ban95/Yin_U001.md#cube-covering) gives a Euclidean covering radius at most
\[
          \rho=4h^{3/2}\sqrt{\log(8h)/\pi}\,q/\lambda .
\]
Here the conversion from maximum norm to Euclidean norm costs \(\sqrt h\).
The external input is the indicated specialization of Wojciech Banaszczyk, [Ban95, Lemmas 1.5, 2.6 and 2.10, pp. 222, 225 and 226](https://link.springer.com/content/pdf/10.1007/BF02574039.pdf#page=6), at the recorded statement and substitution scope.

Suppose \(\rho\le r_0/2\) and set \(\delta=\rho/r_0\).
For a translate \(L+y\) partition space into nearest-point cells of volume \(\operatorname{vol} L\), ignoring their null boundaries.
For \(z\) in the cell centered at \(t\), \(\|z-t\|_2\le\rho\).
The identities
\[
 (1-\delta)z=(1-\delta)t+\delta\,\frac{(1-\delta)(z-t)}{\delta},
 \qquad
 t=(1-\delta)\frac z{1-\delta}+\delta\,\frac{t-z}{\delta}
\]
have their last points in \(\mathcal K\).
Since \(f\le f(0)\), log-concavity gives
\[
 f((1-\delta)z)\ge e^{-12h\delta}f(t),\qquad
 f(t)\ge e^{-12h\delta} f(z/(1-\delta)).
\]
Integration over the cells and summation prove
\[
 (1-\delta)^h e^{-12h\delta}
 \le \operatorname{vol}L\sum_{t\in L+y} f(t)
 \le (1-\delta)^{-h} e^{12h\delta}.
\]
As \(\operatorname{vol}L=q^h/\sqrt{\det G}\), the probability of \(TK=w\bmod q\) is \(q^{-h}\) times this normalized sum for \(y=-G^{-1/2}w\) using any lift of \(w\).
The same is true conditional on the initial rounded digits by the [section calculation](#sections).
Thus the log of the ratio to \(q^{-h}\) has absolute value \(O(h\rho)\) with an absolute constant.

For (9), take \(Q=P_b\) and use (10).
With the stated \(h\) and \(q=2k\), we have
\[
        h\rho\ll h^{5/2}\sqrt{\log(8h)}\,k^{-1/2}
                \ll k^{-1/12}\sqrt{\log(8k)}\longrightarrow0 .
\]
The two congruent recurrences produce the same residues \(TK\bmod q\).
The triangular last block makes vanishing of the residues equivalent to the claimed continuation of the initial digits.
This completes the proof of (9).

<a id="controls"></a>
## Asymptotic entropy and integer controls

For any fixed squarefree monic integral unit polynomial \(Q\) and any fixed grid size \(q\), the Shannon entropy rate of the rounded Haar sequence on \(X_Q\) is at most \(m(Q)\).
Indeed the [observation cover](Yin_C_G0927_v1.md#weights) gives an approximation to its first \(N\) phase coordinates within \(\epsilon<1/(4q)\) using at most \(C_{Q,\epsilon}e^{Nm(Q)}\) centers.
Select the first available center in a fixed ordering.
A rounded digit can disagree only if the actual phase is within \(\epsilon\) of a rounding boundary, of probability at most \(2q\epsilon\) since the phase is uniform.
Thus the block entropy is at most
\[
 Nm(Q)+\log C_{Q,\epsilon}
   +N\big(\mathcal H_2(2q\epsilon)+2q\epsilon\log q\big),
\]
where \(\mathcal H_2(p)=-p\log p-(1-p)\log(1-p)\).
Encode the center, the error indicators, then the erroneous digits.
Divide by \(N\), let \(N\to\infty\), then let \(\epsilon\to0\).
Stationarity follows from invariance of Haar probability under the shift automorphism, and subadditivity gives existence of the entropy rate.
In fact, for the defects \(D_j^Q=(Q(S)K)_j\bmod q\) and every \(h\ge1\),
\[
 \mathcal H(K_0,\ldots,K_{d+h-1})=d\log q+\mathcal H(D_0^Q,\ldots,D_{h-1}^Q).
\]
The triangular continuation identifies the digit block bijectively with the initial \(d\) digits and the defects, which are independent of those digits by the [section calculation](#sections).
Thus the two entropy rates agree, proving the assertion for \(P_b\) since \(P_k(S)\) gives the same defects modulo \(q\).

Even arbitrarily long nearly uniform defect blocks can coexist with a fixed positive total measure on genuine squarefree integer products.
Fix a Salem minimum \(P_0\), integers \(h\ge1\) and \(q\ge2\), and take an integer \(M\to\infty\).
Put
\[
       n_i=1+i h!M,\quad 1\le i\le h,\qquad
       Q=P_0\prod_{i=1}^h\frac{X^{n_i}-1}{X-1}.
\]
The \(n_i\) are pairwise coprime.
A common prime divisor would divide \((i-j)h!M\) and be coprime to \(h!M\), impossible for \(0<|i-j|<h\).
The added roots are simple nontrivial roots of unity and are disjoint from those of \(P_0\).
Hence \(Q\) is squarefree with \(m(Q)=m(P_0)\), as in the [cyclotomic padding test](Yin_C_G0147_v125.md#tests) but with the present choice of orders.

For \(0\ne R=QF\) with \(F\in\mathbb Z[X]\) and \(\deg F<h\), let \(l\) be the vanishing order of \(F\) at one.
The coefficient of \((X-1)^l\) in \(F\) is a nonzero integer, whence
\[
 |P_0(1)|\prod_i n_i\le|R^{(l)}(1)/l!|
       \le \|R\|_2^2\binom{\deg Q+h}{l}.
\]
As \(\deg Q=O_{P_0,h}(M)\) and \(l<h\), the squared minimum in the [section estimate](#covering) is at least \(c_{P_0,h}M\).
The defects \(Q(S)K\bmod q\) on \(X_Q\) therefore have the conditional probabilities \(q^{-h}(1+o_M(1))\) for every block of length \(h\).
One can choose \(M\) separately for each desired \(h,q\) and accuracy.
The entropy rate remains at most \(m(P_0)\).
This example concerns the inference from an initial block to a rate.
It supplies neither an irreducible shrinking family nor the distinct powered minima used in (10).

For the [one-denominator rational models](Yin_C_G0910_v6.md#range), a genuine denominator in the monic minimum prevents the integral companion automorphism on the power basis.
In fact no nonzero signed word of the type in [the first candidate](Yin_C_G0927_v1.md#statement) can vanish at that root.
After removing initial zeros and changing sign it would be a monic integer equation with constant term \(\pm1\), making the root an algebraic unit.
The same applies to every positive power, since integrality of a power would give a monic integer equation for the original root by substitution.
Clearing denominators changes the end coefficients, so neither the triangular unimodular continuation nor the integral norm divisibility in (10) follows from the archimedean measure of these models.

<a id="distortion"></a>
## Mean squared error of the best phase correction

**Definition.**
With \(H,Y\) as in the [statement](#statement) put
\[
 \Delta_N=\mathbb E_Y\min_{x\in X_H}
                 \frac1N\sum_{j=0}^{N-1}\|Y_j+x_j\|_{\mathbb T}^2 .
\]
The minimum exists by compactness, and its value is continuous in the observed coordinates.
The limit \(\Delta=\lim_N\Delta_N\) exists and satisfies
\[
                       \frac1{12}-Ck^{-1/2}\le\Delta\le\frac1{12} .    \tag{11}
\]
Indeed \(N\Delta_N\) is superadditive.
Allowing separate corrections on two adjacent blocks can only decrease the minimum, and the shifted observation has the original law.
Splitting an interval into blocks of any fixed length and a remainder shows that \(\liminf_N\Delta_N\ge\sup_n\Delta_n\).
The zero correction gives the upper bound since \(\int_{-1/2}^{1/2} t^2\,dt=1/12\).

For the lower bound use
\[
 \|t\|_{\mathbb T}^2=\frac1{12}
      +\frac1{\pi^2}\sum_{l\ge1}\frac{(-1)^l}{l^2}\cos(2\pi l t).
\]
Two integrations by parts on \([-1/2,1/2]\) give the coefficients.
The series converges uniformly by absolute summability and equals the continuous periodic function by uniqueness of Fourier coefficients.
Indeed convolution with \(n^{-1}|\sum_{j<n} e(jt)|^2\) recovers any such function uniformly in the limit, since the kernels have integral one and tend uniformly to zero off any neighborhood of zero.

For every \(l\ge1\), \(lx\) belongs to \(X_H\) and \(lY\) has Haar distribution on \(X_{P_b}\) by multiplication on the free initial coordinates.
Consequently
\[
 \Delta_N\ge\frac1{12}-\frac1{\pi^2}
       \sum_{l\ge1}\frac{\mathbb E\,c_N((e(lY_j))_{j<N})}{l^2}
\]
with \(e(t)=\exp(2\pi i t)\) and \(c_N\) the [maximum over \(X_H\)](Yin_C_G0927_v1.md#torus).
The expectations are identical for all \(l\).
[Equation (8)](Yin_C_G0927_v1.md#coherence) bounds their limit superior by \(C\sqrt{\sigma/\min(1,\nu)}\ll k^{-1/2}\), proving (11).
This is an asymptotic estimate at fixed input before varying \(k\).

<a id="lifting"></a>
## Exact integer minimization and the remaining gap test

For \(N>D\), let \(T_H\) be the matrix of all \(N-D\) shifts of \(H\) fitting in the interval, in ascending order.
For any real representatives \(y\) of the observations, the minimum before expectation equals
\[
 \frac1N\min_{n\in\mathbb Z^{N-D}}
          (T_Hy+n)^t(T_HT_H^t)^{-1}(T_Hy+n).
\]
Indeed the possible real lifts \(z\) of \(y+x\) are exactly those with \(T_H(z-y)\in\mathbb Z^{N-D}\).
The finite congruences extend to \(X_H\) by the unit end coefficients.
For a fixed \(n\), the least Euclidean norm solution of \(T_Hz=T_Hy+n\) is \(T_H^t(T_HT_H^t)^{-1}(T_Hy+n)\), orthogonal to the kernel.
Minimizing over \(n\) also allows every integral change of the coordinates of \(z\), giving the circle distance.
For \(N\le D\) the minimum is zero.

Modulo one the target vector \(T_HY\) has the distribution of the first \(N-D\) coordinates of a Haar point of \(X_{P_b}\).
Indeed \(H(S)\) on that torus is dual to multiplication by \(H(\alpha^b)\ne0\) on the order \(\mathbb Z[\alpha^b]\).
Its integer matrix is invertible over \(\mathbb R\) and hence surjective on the torus, preserving Haar probability.
In particular one cannot replace the target by independent uniform coordinates in arbitrarily long windows.

By the [reduction to units preserving degree under powers](Yin_C_G0927_v1.md#statement), it would suffice for the full positive gap to construct, on a subsequence of every hypothetical shrinking family, corrections with
\[
                  \sqrt{k}\,(1/12-\Delta)\longrightarrow+\infty .
\]
A fixed positive saving would suffice as well.
Such a construction must bound the large-\(N\) cost for each chosen input.
For example the free initial coordinates alone allow the first \(D\) errors to vanish, which has no rate consequence.
No construction attaining the required saving is given here.

<a id="affine"></a>
## Subexponentially many affine choices cannot give a saving

Fix the input.
For every \(N\) let \(\mathcal F_N\) be a nonempty finite collection of affine maps \(X_{P_b}\to X_H\), each the sum of a continuous group homomorphism and a constant translation in the target torus.
The family may depend on \(N\) and is specified before observing \(Y\).
If \(\log|\mathcal F_N|=o(N)\), then
\[
 \lim_{N\to\infty}
 \mathbb E_Y\max_{f\in\mathcal F_N}
 \left|\frac1N\sum_{j<N}\|Y_j+f(Y)_j\|_{\mathbb T}^2-\frac1{12}\right|=0 .
\]
This covers any measurable selection from the collection after observing \(Y\).
We prove it with constants depending on the fixed input and the desired accuracy.

<a id="span"></a>
### A uniform spanning bound at fixed input

Put \(Q=HP_b\), \(m=\deg Q\) and \(v_j=X^j\bmod Q\) in the power basis.
There exists \(K_Q\) such that any set of more than \(K_Q\) distinct nonnegative indices gives columns spanning \(\mathbb Q^m\).
We adapt the [hyperplane argument for one minimum](Yin_C_G0924_v1.md#congruences).
For the recurrence zero bound see A. J. van der Poorten and H. P. Schlickewei, [PS91, Theorem 1, p. 216 and Lemma 1, pp. 217–218](https://doi.org/10.1017/S0004972700029646), and the [inspection of the local zero count](../audits/literature/PS91/Yin_U001.md#ps91-u001).
We give the required argument for this reducible \(Q\).

For every positive \(r\), all the \(r\)-th powers of the roots of \(Q\) are distinct.
Within a single factor this follows from degree preservation, and across the factors it follows from the different measures \(ar\mu,br\mu,0\) of the corresponding minima.
Let \(C\) represent multiplication by \(X\) modulo \(Q\).
It is unimodular, so some \(r\ge1\) has \(C^r\equiv I\bmod3\).
For \(0\le a<r\), the determinant of \([v_a,v_{a+r},\ldots,v_{a+(m-1)r}]\) is nonzero by evaluation at the roots and the Vandermonde determinant on their \(r\)-th powers.
Denote its 3-adic valuation by \(s_a\).

For any primitive integral row \(w\ne0\) interpolate \(wv_{a+rn}\) by
\[
          w C^a\sum_{i\ge0}\binom{x}{i}(C^r-I)^i v_0 .
\]
The coefficients of the \(i\)-th summand have valuation at least \(i-v_3(i!)\ge i/2\), by summing the counts of multiples of \(3^j\).
The resulting power series converges on \(\mathbb Z_3\) and its coefficient of degree \(l\) has valuation at least \(l/2\).
By the adjugate identity at least one of the values at \(0,\ldots,m-1\) has valuation at most \(s_a\), since \(w\) is primitive.
The last index of a coefficient of maximum 3-adic absolute value is therefore at most \(2s_a\).
If a convergent series \(\sum c_l x^l\) has a root \(u\in\mathbb Z_3\), division by \(x-u\) gives coefficients \(\sum_{j>l}c_j u^{j-l-1}\).
The last maximum index decreases by one, by strict dominance of the last maximal term at the preceding index.
A series whose last maximum is at zero has no root in the disk.
Thus \(K_Q=\sum_{a<r}2s_a\) bounds the number of hits in any rational linear hyperplane through zero by using a primitive normal row.
This argument gives no bound independent of \(Q\).

<a id="subsets"></a>
### Dissociation in dense subsets of residual frequencies

Identify the character group of \(X_{P_b}\) with \(\mathbb Z[\beta]\), where \(\beta=\alpha^b\).
Indeed the first \(d\) coordinates identify the torus with \(\mathbb T^d\), whose characters are integer linear forms modulo one.
On a single coordinate circle this follows by lifting a continuous character near zero to a real additive function there, hence a linear one with integral slope by periodicity.
The coordinate characters correspond to \(1,\beta,\ldots,\beta^{d-1}\), and the recurrence gives \(\beta^j\) for the observation at \(j\).
For one affine map, write the character frequencies of its homomorphism part as \(g_j\in\mathbb Z[\beta]\).
Then \(H(S)g=0\) as an identity of characters, and the residual frequencies are \(w_j=\beta^j+g_j\).
Translation contributes fixed phases.
We show that for every \(0<\epsilon<1\), every subset \(J\subset[0,N)\cap\mathbb Z\) with \(|J|\ge\epsilon N\) has a subset of at least \(c_{Q,\epsilon}N\) indices dissociated for \(w_j\) once \(N\) is sufficiently large, uniformly over the map.

Choose an integer \(M>4(K_Q+1)/\epsilon\) and divide \([0,N)\) into full blocks of length \(M\) and one possible remainder.
The remainder and the full blocks containing at most \(K_Q\) chosen indices account for at most \(M+K_Q N/M\) members of \(J\).
For large \(N\) at least \(\epsilon N/(2M)\) full blocks contain more than \(K_Q\) chosen indices.
By pigeonholing among the at most \(2^M\) offset patterns, a positive fraction of the blocks have a common such pattern \(I\).

By the [spanning bound](#span) there is a polynomial \(R=\sum_{i\in I}r_i X^i\) with integer coefficients, congruent modulo \(Q\) to a nonzero integer multiple of \(H\).
Indeed express \(H\bmod Q\) in the rational span of the \(v_i\) and clear denominators.
Choose one such \(R\) for each possible pattern in advance.
It vanishes modulo \(H\) and \(R(\beta)\ne0\).
For each of the selected blocks starting at \(j\),
\[
                       \sum_{i\in I} r_i w_{j+i}
                       =R(\beta)\beta^j .
\]
Fix an embedding \(\iota\) with \(|\iota(\beta)|>1\) and an integer spacing \(s\) with \(|\iota(\beta)|^s\ge2\).
Retain starts in a most frequent residue class modulo \(s\).
Their number \(l\) is still at least a fixed positive multiple of \(N\).
The values on the right are dissociated, since the finite geometric sum of the moduli of all terms preceding a largest one is strictly smaller than its modulus.

Let \(\Sigma_J\) be the set of all binary subset sums of the list \((w_i)_{i\in J}\).
All \(2^l\) subset sums of the displayed combinations belong to \(\sum_{i\in I}r_i\Sigma_J\), with each summand here a scalar dilate of the set.
In fact for each fixed offset one takes the same subset of block starts and all the corresponding indices are in \(J\).
Consequently \(2^l\le|\Sigma_J|^{|I|}\).
The [binary shattering argument](Yin_C_G0927_v1.md#density) applied to the list on \(J\) supplies a dissociated subset of size at least \(c_{Q,\epsilon}N\).
It uses only the exponential count just obtained, and allows repeated or zero elements in the original list.

<a id="concentration"></a>
### Concentration uniform over the allowed choices

Successively remove such subsets until fewer than \(\epsilon N\) positions remain.
At most \(L=\lceil1/c_{Q,\epsilon}\rceil\) subsets are needed.
For any positive integer \(l\), multiplying the frequencies by \(l\) preserves dissociation because the order is torsion-free additively.
On the covered positions the [chord bound and Hölder argument](Yin_C_G0927_v1.md#moment) give an exponential moment at parameter \(s\in\mathbb R\) of at most \(\exp(s^2 LN/2)\) for the real sum with those frequencies and the translation phases raised to power \(l\).
Indeed each of the disjoint subsets has moment at \(Ls\) bounded by \(\exp((Ls)^2 |I|/2)\) for its own size \(|I|\), and we may pad by empty subsets.

For any \(t>0\) choose \(\epsilon<\min(1,t/2)\).
The omitted positions contribute at most \(\epsilon N\).
Applying the moment estimate with both signs of \(s=t/(2L)\), the probability for a given map that
\[
          \left|N^{-1}\sum_{j<N}\cos(2\pi l(Y_j+f(Y)_j))\right|\ge t
\]
is at most \(2\exp(-t^2N/(8L))\).
The union bound over the prescribed maps tends to zero, since \(L\) is fixed before \(N\to\infty\).
The maximum of the absolute averages is bounded by one, hence tends to zero in expectation for every \(l\).
Inserting these bounds in the absolutely summable Fourier series in [the distortion calculation](#distortion) proves the affine assertion.

The spanning and concentration constants can deteriorate with the input.
The argument excludes subexponential families of affine torus maps at each fixed input.
It leaves unrestricted nonlinear selections in the integer minimization problem undecided.

## Assessment history

### Decision rounded-orbit-distortion

| Field | Value |
| --- | --- |
| date | 2026-12-12T19:32 |
| status | proved |
| reason | The dual lattice minimum controls the initial defects, while the long-window distortion is governed by phase coherence. Spanning and dissociation rule out the required saving for subexponentially many predetermined affine choices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Defects and distortion](#statement) | Conditional finite blocks, entropy rate, integer minimization, long-window criterion and exclusion of prescribed affine families. |
| argument | [Minimum](#minimum) | Powered norm comparison, dimensions and coefficient energy. |
| argument | [Sections](#sections) | Cube projection, density and centered representatives. |
| argument | [Covering](#covering) | Dual minimum, translates, relative error and conditional probabilities. |
| argument | [Controls](#controls) | Added torsion, rate calculation and denominator obstruction. |
| argument | [Distortion](#distortion) | Limit, upper and lower bounds. |
| argument | [Lifting](#lifting) | Exact integer problem, distribution of the target and the sufficient gain. |
| argument | [Affine restriction](#affine) | Predetermined families with adaptive selection. |
| argument | [Spanning](#span) | Linear hyperplanes through zero in the direct sum. |
| argument | [Dense subsets](#subsets) | Common offsets and dissociation at fixed input. |
| argument | [Concentration](#concentration) | Covering the positions, family size and squared distance. |
| dependency | [Phase bound](Yin_C_G0927_v1.md#coherence) | The additional power and the actual measure budget. |
| dependency | [Congruence](Yin_C_G0911_v1.md#digits) | Dyadic precision, including the shared grid. |
| dependency | [Cube covering](../audits/literature/Ban95/Yin_U001.md#cube-covering) | Transference at the specified Euclidean scale. |
| dependency | [Local zeros](../audits/literature/PS91/Yin_U001.md#ps91-u001) | Local normalization and the zero-count argument. |
| review | [Independent review](../audits/reviews/Yin_R_G1507_v1.md#finding) | Full proof. The two qualifications are now explicit and the v1 assessment table has one statement relation. |

## Current assessment

[Selected decision](#decision-rounded-orbit-distortion)
