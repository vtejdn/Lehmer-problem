---
author: Yin
---

# Hankel determinants of short integer solutions of a recurrence

I investigated the [recurrence count](../strategies/Yin_S_G0062.md#comparison) on 29 December 2026 UTC in draft D221 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is how much information about the Hankel determinant one gains by requiring all the samples to be integers.
At the entry bound \(d^2\), at least \(\exp((3/2-o(1))d\log d)\) words have a determinant within a factor \(\exp(O(d))\) of the real maximum.
One can simultaneously avoid any prescribed list of at most \(d^{1-\varepsilon}\) prime divisors, for fixed \(\varepsilon>0\).
A separate estimate bounds the number of words with small determinant.
These are conditional consequences of the polynomial and length hypotheses below.
The existence of shrinking records remains open.

<a id="setting"></a>
## The finite lattice and its determinant

Let \(P\in\mathbb Z[z]\) be monic, irreducible and reciprocal of degree \(d\ge2\), with \(P(0)=1\) and total logarithmic Mahler measure \(\mu>0\).
Write \(\Delta=|\operatorname{disc}P|\), \(\delta=\Delta^{1/d}\) and use natural logarithms.
For \(N\ge d\) let \(V_N\) be the real space of length-\(N\) solutions to the [recurrence of C986 v1](Yin_C_G0986_v1.md#count), with the Euclidean metric on the \(N\) entries, and put \(\Lambda_N=V_N\cap\mathbb Z^N\).
Write \(T\) for the forward shift on the unique two-sided continuation.
The first \(d\) entries identify \(\Lambda_N\) with \(\mathbb Z^d\), and \(T\) acts by an integral automorphism with characteristic polynomial \(P\).
For \(u\in V_N\) and the roots \(\alpha_i\) write
\[
 u_j=\sum_{i=1}^d c_i(u)\alpha_i^j,\qquad
 H(u)=\left|\det(u_{j+k})_{0\le j,k<d}\right|
     =\Delta\prod_i|c_i(u)|.
\]
The continuation is used if necessary.
The last equality follows by the Vandermonde factorization in [C986 v4](Yin_C_G0986_v4.md#identity).
Its proof for this determinant needs no assumption on powers.
If \(Q=P\sum_{j\ge0}u_j z^j\), then \(\deg Q<d\) by reciprocity and the recurrence.
The first \(d\) coefficients of this multiplication form a unit triangular map, so \(Q\) runs through all integral polynomials of degree below \(d\) on the lattice.
By [the partial fraction computation](Yin_C_G0986_v4.md#example),
\[
                 H(u)=|\operatorname{Res}(P,Q)|.
\]
In particular \(H(u)\ge1\) on nonzero lattice points by irreducibility.
The choice \(Q=1\) has \(H=1\) without an entry bound.

Use the [log covolume and increment](Yin_C_G0986_v2.md#growth)
\[
 g_N=\log\operatorname{vol}\Lambda_N,\quad h_N=g_N/d,\quad
 \rho_N=g_{N+1}-g_N,\quad b=\exp(h_N+\rho_N).
\]
For a \(T\)-invariant sublattice \(L\subseteq\Lambda_N\) of finite index \(m\) put \(a=m^{1/d}\).
The shift preserves \(L\) in both directions since it has absolute determinant one.
The [spread argument](Yin_C_G0986_v2.md#spread) applies to \(L\) without changing the real metric or the bound \(\rho_N\) for total logarithmic expansion.
It uses only irreducibility over the rationals and the [simultaneous jump inequality](Yin_C_G0926_v1.md#statement).
Thus the least slopes of \(L\) and its dual in \(V_N\) satisfy
\[
             \lambda(L)\ge h_N+\log a-\rho_N,\qquad
             \lambda(L^*)\ge-\log(ab).
             \tag{1}
\]
Indeed the mean slope of \(L\) is \(h_N+\log a\), and duality negates the greatest slope to give the least slope of the dual, as in [C986 v2](Yin_C_G0986_v2.md#restriction).

For the principal application let \(d\to\infty\), \(\mu\to0\) and
\[
   N/(d\log d)\to\infty,\qquad N\le d(\log d)^2,\qquad
   N\mu/d=o(\log d).
   \tag{2}
\]
These hypotheses include the lengths \(N=d\lfloor\min(\mu^{-1/2},\log d)\log d\rfloor\) on hypothetical [shrinking strict records](Yin_C_G0933_v35.md#records).
In fact the minimum tends to infinity and its product with \(\mu\) tends to zero.
From the volume bound and decreasing increments in C986 v2,
\[
  0\le h_N\le\tfrac12\log(d/\delta)+o(\log d),\qquad
  0\le\rho_N\le g_N/(N-d)=o(1),\qquad
  b\le d^{1/2+o(1)}.
  \tag{3}
\]
Only \(\delta\ge1\) is needed in the last bound.
No count or length assertion from C986 v5 is assumed.

<a id="gaussian"></a>
## A uniform estimate on translates

Use the [Gaussian normalization](Yin_C_G0926_v5.md#gaussians) and [matrix parameter](Yin_C_G0926_v5.md#slope)
\(\rho_W(y)=\exp(-\pi\langle y,W^{-1}y\rangle)\) for positive definite \(W\) on \(V_N\), and extend \(\rho_W\) to discrete sets by summation.
For width \(s>0\), \(0<r\le1\) and a real unit vector \(v\in V_N\), put
\[
 W=s^2(I-(1-r^2)vv^\top),\qquad t=b/s,\qquad Z=s^d e^{-g_N}.
\]
For every translate \(L+x\) in \(V_N\),
\[
 \left|\frac{\rho_W(L+x)}{r Z/m}-1\right|
 \le
 \exp\left(-\frac{\pi r^2}{2a^2t^2}
                   +a^2t^2(d-1+r^{-2})\right).
 \tag{4}
\]
Indeed [Gaussian duality](Yin_C_G0926_v5.md#duality) applied after the linear change by \(W^{-1/2}\) gives the zero frequency \(rZ/m\).
The relative error is bounded by the sum of \(\exp(-\pi\langle y,Wy\rangle)\) over nonzero \(y\in L^*\).
Each such \(y\) has norm at least \(1/(ab)\) by (1) at rank one.
Use half the exponent on this minimum and bound the remaining full sum by [the determinant inequality (B) of C926 v8](Yin_C_G0926_v8.md#determinant) with parameter \(2W^{-1}\) and \(\gamma=1/(ab)\).
Taking logarithms of the determinant bound and using \(\log(1+z)\le z\) gives (4).
We will also use
\[
 \frac{\rho_W(L+x)}{Z}
 \le\left((e^{h_N}/s)^2+e^{2\rho_N}/a^2\right)^{d/2}.
 \tag{5}
\]
Replace \(W\) by \(s^2 I\), use the centered maximum from duality and apply (B) on \(L\) using (1).

<a id="covering"></a>
## Covering and fixed divisors

The covering radius of \(L\) in the entry supremum norm on \(V_N\) is at most
\[
                    R=4ab\, d^{1/4}\sqrt{\log(8N)}.
                    \tag{6}
\]
Take \(s=4ab\,d^{1/4}\), \(r=1\) in (4).
Its right side is at most \(1/3\), uniformly in the translate.
Give \(L+x\) the probability weights proportional to \(\rho_{s^2 I}\).
For any real linear form of Euclidean norm at most one, completing the square and using the ratio of two translated masses gives a moment generating function bounded by \(2\exp(s^2 z^2/(4\pi))\) at real \(z\).
The two tails outside \([-w,w]\) together have probability at most \(4\exp(-\pi w^2/s^2)\) by taking \(z=\pm2\pi w/s^2\).
Use \(w=R\) on all \(N\) entries.
The union has probability less than one, proving (6).

In fact for every integer-valued polynomial \(F\) of total degree at most \(k\) on the lattice, the values on \(\Lambda_N\) have the same common divisors as the values on
\[
        \{u\in\Lambda_N:\|u\|_\infty\le 3k R\}
        \quad\text{with }L=\Lambda_N\text{ in (6)}.
        \tag{7}
\]
Here a polynomial on the lattice is given in any integral basis.
The lattice is generated over \(\mathbb Z\) by the finite set of points of supremum norm at most \(3R\).
Subdivide the segment from zero to any lattice point into steps of supremum norm at most \(R\).
Approximate the subdivision points by lattice points to within \(R\), keeping both endpoints fixed, and take successive differences.
Write the polynomial on combinations of these generators in the basis \(\prod_i\binom{x_i}{j_i}\) of total order \(\sum_i j_i\le k\).
This is a basis because the leading monomials have distinct exponents and nonzero coefficients.
Each coefficient is the corresponding iterated forward difference at zero by the binomial difference identity.
It is an integer linear combination of values on nonnegative combinations of at most \(k\) generators counted with multiplicity.
Since the binomial polynomials take integer values also on negative integers, every value is an integer linear combination of those in (7).
This proves the assertion, including the case of the zero polynomial.

The signed Hankel determinant has degree \(d\) and takes value \(1\) or \(-1\) at \(Q=1\).
Thus the positive \(H\)'s already have greatest common divisor one in the ball of radius \(3dR\).
Under (2) this radius is at most \(d^{7/4+o(1)}\).
This does not show that any of these bounded words has \(H=1\).

<a id="primes"></a>
## Excluding prescribed primes uniformly in the center

Assume (2), put \(U=d^2\), and take any fixed \(0<\varepsilon<1\).
Let \(\mathcal P\) be an arbitrary set of at most \(d^{1-\varepsilon}\) primes, with no bound on their size.
Let \(S\) be the set of lattice points for which \(p\nmid H\) for all \(p\in\mathcal P\).
For each \(p\) list the distinct monic irreducible factors \(f\mid P\bmod p\) and set
\[
  \omega_{p,f}=p^{-\deg f},\qquad
  \eta=\prod_{p,f}(1-\omega_{p,f}),\qquad
  s=\frac{U}{4\sqrt{\log(8N)}}.
\]
Use \(W,Z,t\) from (4).
For all sufficiently large \(d\), uniformly in \(x\in V_N\), unit \(v\), and \(d^{-1-\varepsilon/16}/2\le r\le1\),
\[
 \left|\frac{\rho_W(S-x)}{\eta r Z}-1\right|
                 \le \exp(-d^{1-\varepsilon/2}),
 \qquad
 \eta\ge\exp(-O(d^{1-\varepsilon}\log d)).
 \tag{8}
\]

Indeed the signed resultant is the determinant of multiplication by \(Q\) on \(\mathbb Z[z]/(P)\), as is seen by diagonalizing over the complex numbers.
Reduction of this determinant modulo \(p\) is nonzero exactly when \(Q\) is invertible modulo \(P\bmod p\).
This is equivalent by polynomial division to avoiding \(Q\equiv0\bmod f\) for each listed factor, without counting multiplicity.
For any subset \(J\) of the listed pairs, simultaneous vanishing defines a sublattice \(L_J\) of index
\[
                         m_J=\prod_{(p,f)\in J}p^{\deg f}.
\]
In fact the coefficient map to the product of those residue fields is onto.
Within each prime the chosen factors are coprime of total degree at most \(d\), so use polynomial remainders and then the integer Chinese remainder theorem on each coefficient across primes.
The numerator for the shifted solution is \((Q-u_0 P)/z\).
Modulo each factor this is multiplication by \(z^{-1}\), which exists since \(P(0)=1\).
Thus \(L_J\) is \(T\)-invariant and (1), (4) and (5) apply.

The sum \(\lambda=\sum_{p,f}\omega_{p,f}\) is \(O(d^{1-\varepsilon}\log d)\).
For a single \(p\), at each degree \(k\le\lfloor\log_p d\rfloor\) there are at most \(p^k\) monic polynomials.
All higher degrees together contribute at most one since there are at most \(d\) factors and each weight there is at most \(1/d\).
As each weight is at most \(1/2\), we have \(\eta\ge e^{-2\lambda}\).
This argument also covers \(p>d\), for which the range of low degrees is empty.

For every \(J\) with \(m_J^{1/d}\le8\), the relative error in (4) is at most \(\exp(-d^{1-\varepsilon/4})\) eventually.
Indeed by (3), \(t\le d^{-3/2+o(1)}\), so \(r^2/t^2\ge d^{1-\varepsilon/8-o(1)}\) while \(t^2(d+r^{-2})=o(1)\).
For every \(J\) with \(m_J^{1/d}>8\), (5) gives \(\rho_W(L_J-x)/Z\le4^{-d}\) eventually since \(\rho_N=o(1)\).
Here \(1/m_J\le8^{-d}\) also.
This second estimate includes even a single irreducible factor with \(p^{\deg f}>8^d\), without a bound on the prime or any assumption of splitting.

Truncate inclusion and exclusion on two consecutive orders \(K-1,K\), with \(K=\lceil d^{1-\varepsilon/2}\rceil\).
The two partial sums bound the desired mass from opposite sides, since an element in \(j>0\) bad sets contributes through order \(k\) the factor \((-1)^k\binom{j-1}{k}\).
There are at most \(d^2\) bad sets and \(\exp(O(K\log d))\) terms.
After division by \(r Z\), replacing each term by \(1/m_J\) costs at most
\[
        \exp(O(K\log d))
            \left(\exp(-d^{1-\varepsilon/4})+4^{-d}/r+8^{-d}\right).
\]
The two resulting sums bound \(\eta\), as one sees by applying the same calculation to independent events of probabilities \(\omega_{p,f}\).
Their difference is at most \(\lambda^K/K!\le(e\lambda/K)^K\) by expanding \(\lambda^K\) and integrating \(\log x\) for the factorial estimate.
For fixed \(\varepsilon\), \(K/\max(1,\lambda)\ge d^{\varepsilon/2-o(1)}\).
Dividing the combined errors by \(\eta\) gives (8).

<a id="small-ball"></a>
## Small values of one linear form

For each center \(x\in V_N\) give \(Y\in S\) probabilities proportional to \(\exp(-\pi\|Y-x\|^2/s^2)\).
Let \(F\) be a nonzero complex-valued real linear form on \(V_N\), and put \(A=\max_{\|u\|=1}|F(u)|\).
Then, with an absolute constant,
\[
       \Pr\bigl\{|F(Y)|\le r\max(|F(x)|,s A)\bigr\}\le C r,
       \qquad d^{-1-\varepsilon/16}\le r\le1.
       \tag{9}
\]
To see this take a real linear form \(\ell=\operatorname{Re}(e^{i\theta}F)\) of positive norm \(B\) and a half-width \(w>0\).
On \(|\ell(Y)|\le w\) use the majorant \(e^\pi\exp(-\pi\ell(Y)^2/w^2)\).
Completing the square with the original weight gives the scalar factor
\[
        e^\pi \exp\left(-\frac{\pi\ell(x)^2}{w^2+s^2B^2}\right)
\]
times another translated Gaussian with parameter \(W\) in direction \(\ell/B\) and width ratio \(q=w/\sqrt{w^2+s^2B^2}\).
Here and below identify a real linear form with its Euclidean representing vector.
If \(q\ge d^{-1-\varepsilon/16}/2\), (8) bounds the ratio of this translated mass to the original by \(2q\).

If \(|F(x)|\le s A\), choose the phase so \(B=A\), possible by aligning at a unit vector attaining the maximum.
Use \(w=rs A\), so \(r/\sqrt2\le q\le r\).
If \(|F(x)|>s A\), choose the phase so \(\ell(x)=|F(x)|\) and use \(w=r|F(x)|\).
Now \(q\ge r/\sqrt2\) and \(q=r z\) with \(z=|F(x)|/\sqrt{w^2+s^2 B^2}\).
The bound follows from boundedness of \(z e^{-\pi z^2}\).
In both cases the event in (9) implies \(|\ell(Y)|\le w\).

Put \(A_i=\max_{\|u\|=1}|c_i(u)|\) and \(D_i(x)=\max(|c_i(x)|,s A_i)\).
There is an absolute constant \(C_0\) such that, uniformly in the center,
\[
 \Pr\left\{
   \|Y-x\|_\infty\le U/2,\quad
   \left|\log\frac{H(Y)}{\Delta\prod_i D_i(x)}\right|\le C_0 d
         \right\}\ge\tfrac12
 \tag{10}
\]
eventually, with zero determinants excluded from the event.
Indeed the probability of any \(|c_i(Y)|/D_i(x)\) below \(r_0=d^{-1-\varepsilon/16}\) is at most \(C d r_0=o(1)\).
For the negative part of the logarithm of \(|c_i(Y)|/D_i(x)\) truncated at \(-\log r_0\), integrating (9) at \(r=e^{-v}\) gives expectation at most \(C\) per coordinate.
For the positive part, completing the square and using (8) with \(r=1\) bounds the tails of any real linear form of norm at most one on \(Y-x\) by \(4\exp(-\pi w^2/s^2)\) at distance \(w\).
Apply this separately to the real and imaginary parts of \(c_i/A_i\).
The positive log is at most \(|c_i(Y-x)|/(s A_i)\), with bounded expectation.
Markov's inequality for the sum of these absolute log bounds, followed by exclusion of the small exceptional event, proves the logarithmic assertion with probability at least \(3/4\) for large \(C_0\).
The same real tails on the \(N\) entries put the probability of a violation of the size condition below \(4N\exp(-\pi U^2/(4s^2))=o(1)\), proving (10).
The proof uses no independence between the forms.

<a id="population"></a>
## Many determinants near the real maximum

Let
\[
  \mathcal B=\{u\in\Lambda_N:\|u\|_\infty\le U\},\qquad
  M=\max_{\substack{x\in V_N\\ \|x\|_\infty\le U}} H(x).
\]
The maximum is attained by compactness, and \(M>0\) by rescaling the solution for \(Q=1\).
For absolute constants \(C_1,C_2\), under (2) and with the preceding choices,
\[
 \#\{u\in\mathcal B\cap S:H(u)\ge e^{-C_1d}M\}
       \ge e^{-C_2d}|\mathcal B|,\qquad
 \log|\mathcal B|=d(\log U-h_N)+O(d\log\log d).
 \tag{11}
\]
In particular the greatest common divisor stays one even on this interval of large values, by choosing each single prime in turn.

Take \(x_*\) attaining \(M\).
For each \(u\in\mathcal B\) and \(\tau\) uniform on \([-1,1]\), put \(x=(u+\tau x_*)/4\).
This has supremum norm at most \(U/2\).
For every complex \(z\),
\(\Pr(|\tau+z|\le r)\le r\) for \(0<r\le1\) by the interval length.
Integrating gives \(\mathbb E\log^-|\tau+z|\le1\), where \(\log^- a=\max(0,-\log a)\).
Use \(z=c_i(u)/c_i(x_*)\) and sum over all \(i\).
For at least half the parameters the sum of the negative parts is at most \(2d\), so
\[
                          H(x)\ge 4^{-d}e^{-2d}M.
\]
For these centers (10) gives mass at least \(\eta Z/4\) on the set on the left of (11) if \(C_1\ge C_0+\log4+2\), by (8).
Average in \(\tau\) and sum in \(u\).
At each fixed \(y\in\Lambda_N\) and fixed \(\tau\), the total weight charged there is at most
\[
 \sum_{u\in\Lambda_N}\exp(-\pi\|4y-\tau x_*-u\|^2/(4s)^2)
                              \le 2\cdot4^d Z
\]
by (4) with isotropic width \(4s\).
Consequently at least \(\eta |\mathcal B|/(16\cdot4^d)\) distinct points qualify.
This proves the first assertion because \(\log(1/\eta)=o(d)\).

At \(x=0\), (10) and (8) already give at least \(\eta Z/4\) distinct nonzero points with
\[
 \left|\frac1d\log H(u)-
 \left(\log s+\log\delta+\frac1d\sum_i\log A_i\right)\right|\le C_0 .
 \tag{12}
\]
Use the empty prime set for the lower bound on \(|\mathcal B|\).
For the upper bound apply [C986 v2, (4) and its alternative upper bound](Yin_C_G0986_v2.md#bounds) with radius \(\sqrt N U\) and lower slope \(h_N-\rho_N\).
It gives
\[
 \frac1d\log|\mathcal B|\le
  \log U-h_N+\tfrac12\log(N/d)+\rho_N+O(1)
\]
eventually by (3).
These bounds prove the second assertion of (11).

<a id="lower-tail"></a>
## Counting words with smaller determinants

Retain (2) and \(U=d^2\).
Let \(l\) be the number of orbits of complex conjugation on the roots, so \(d/2\le l\le d\).
Define
\[
  T_0=U\sqrt{\delta/d}\exp(-(N-1)\mu/d),\qquad
  B(q)=\#\{u\in\mathcal B:0<H(u)^{1/d}\le q\sqrt\delta\}.
\]
Uniformly for \(q>0\),
\[
                B(q)\le e^{O(d)}(\log d)^{l-1}\max(1,q^d).
                \tag{13}
\]
For \(2\le q\le T_0/(8\sqrt{\log(8N)})\) we have
\[
                             B(q)\ge q^d/4 .
                             \tag{14}
\]
In particular exponentially many words can have \(H^{1/d}\le 2\sqrt\delta\).
For some absolute \(0<c<1\), \(C>0\) and for each fixed \(\xi>0\) we have the sharper comparison
\[
 \#\{u\in\mathcal B:c q\sqrt\delta\le H(u)^{1/d}\le q\sqrt\delta\}
     =\exp(O_\xi(d))\,q^d(\log d)^{l-1},
 \qquad C\log d\le q\le d^{-\xi} T_0 .
 \tag{15}
\]
Here equality with \(\exp(O_\xi(d))\) denotes upper and lower bounds with factors \(e^{\pm C_\xi d}\).
The comparison covers nonempty ranges only.
It uses no exclusion of primes.
In particular no control of individual values such as \(H=1\) follows from (15).

<a id="boxes"></a>
### A bound in each box of root coefficients

Use the Euclidean norm with square \(\sum_i|c_i|^2\) on the real space of conjugation-compatible coefficient vectors.
For a nonreal pair, orthonormal coordinates are \(\sqrt2\) times the real and imaginary parts of one coefficient.
This real orthonormal basis extends to a unitary basis of the complexification.
The Vandermonde matrix \(V=(\alpha_i^j)_{0\le j<d,1\le i\le d}\) maps these coefficients to the first \(d\) entries with absolute determinant \(\sqrt\Delta\).
Thus the lattice of the coefficients has covolume \(\Delta^{-1/2}\).

Let \(R_i>0\) be constant on each conjugation orbit and set \(D=\sqrt\Delta\prod_i R_i\).
The number of lattice points satisfying \(|c_i|\le R_i\) for all \(i\) is at most
\[
                            e^{O(d)}\max(1,D).
                            \tag{16}
\]
Indeed scale each coefficient by \(1/R_i\), obtaining a lattice of covolume \(1/D\).
The shift is diagonal on the complexification, still normal with expansion \(\mu\), and rationally irreducible on the lattice.
Thus [C926 v1, (2)](Yin_C_G0926_v1.md#statement) bounds the least slope below by \(-d^{-1}\log D-\mu\).
Each point under consideration has squared norm at most \(d\) after scaling.
The isotropic determinant bound (B) at width one gives at most \(e^{\pi d}(1+e^{2\mu}D^{2/d})^{d/2}\) such points.
This proves (16).

To count the required boxes uniformly, let \(u\ne0\) lie in \(\mathcal B\) and \(M_u=(u_{j+k})_{0\le j,k<d}\), using \(N\ge2d-1\) eventually.
For any subset \(I\) of \(k\) roots, take the indicated principal submatrix of \(V^{-1}M_u V^{-\top}=\operatorname{diag}(c_i)\).
The product of the selected moduli satisfies
\[
 \prod_{i\in I}|c_i|
   \le (dU)^k\,\frac{\det(V_{I^c}^*V_{I^c})}{\Delta}
   \le (dU)^k\,\frac{d^{d-k} e^{2(d-1)\mu}}{\Delta},
   \tag{17}
\]
where the subscript on \(V\) selects columns.
Indeed \(\|M_u\|_{\rm op}\le dU\).
Taking the \(k\)-th exterior power, the two outside matrices are the selected rows of \(V^{-1}\) and their transpose, contributing the square of their row volume.
This is the principal minor on \(I\) of \((V^*V)^{-1}\), equal to the displayed ratio by taking the Schur complement on \(I^c\).
The last inequality uses the product of the complementary column norms.
Empty minors have determinant one.

Take \(I\) to be the roots with \(|c_i|>1\).
We obtain \(\sum_i\log^+|c_i|=O(d\log d)\), and \(\sum_i|\log|c_i||=O(d\log d)\) since \(H\ge1\) and \(\log\Delta\le d\log d+2(d-1)\mu\) by the full Vandermonde bound.
Round each \(|c_i|\) up to a power of two.
The resulting integer exponents on the \(l\) orbits have sum of absolute values at most \(O(d\log d)\).
There are at most \(2^l\binom{\lceil C'd\log d\rceil+l}{l}\le e^{O(d)}(\log d)^{l-1}\) such lists for a suitable constant \(C'\), by \(l\ge d/2\) and the factorial estimate.
For each box needed in (13) we have \(D\le2^d H/\sqrt\Delta\le(2q)^d\), so (16) proves (13).

<a id="many-boxes"></a>
### A collection of boxes with the same volume

Put \(w_i=\max(1,|\alpha_i|)^{N-1}\).
First consider any box satisfying
\[
   \sqrt\Delta\prod_i R_i=q^d,\qquad
   \max_i R_i w_i\le \frac{U}{8\sqrt{d\log(8N)}} .
   \tag{18}
\]
In the orthonormal coordinates above take the independent uniform distribution on the rectangular box of side lengths \(R_i\) centered at zero.
It lies in \(\{|c_i|\le R_i/2\}\).
Each \(u_j\), \(0\le j<N\), is a sum of independent symmetric variables with each absolute value at most the right side of (18).
For a nonreal pair the coefficient in the real linear form on either orthonormal coordinate has magnitude at most \(\sqrt2|\alpha_i|^j\), which suffices for this bound.
A symmetric variable bounded by \(a\) has exponential moment at argument \(z\) at most \(\cosh(az)\le\exp(a^2 z^2/2)\) by the power series.
Taking the product and optimizing the two exponential tails gives
\[
                    \Pr\{|u_j|> U/2\}\le 2(8N)^{-8}.
\]
Consequently the section with all \(|u_j|\le U/2\) has volume at least \(\tfrac12\prod_i R_i\).
Apply the [fundamental cell argument of C986 v1](Yin_C_G0986_v1.md#count) to this section and the coefficient lattice.
Differences from one fixed point give at least \(q^d/2\) lattice points in \(\mathcal B\) with \(|c_i|\le R_i\).
They satisfy \(H^{1/d}\le q\sqrt\delta\).
Taking
\[
             R_i=\frac{q e^{(N-1)\mu/d}}{\sqrt\delta\,w_i}
\]
gives (18) under the upper bound in (14).
Discarding zero proves (14).

To prove (15) we need many boxes and a bound on their overlap.
For each box in (18), at least \(q^d/4\) points just counted satisfy
\[
                       \prod_i |c_i|\ge 2^{-A d}\prod_i R_i
                       \tag{19}
\]
for a sufficiently large absolute constant \(A\), once \(q\ge C\log d\) in the stated range.
To check this, for any nonzero point in the box put
\[
    k_i=\left\lfloor\log_2(R_i/|c_i|)\right\rfloor,\qquad K=\sum_i k_i .
\]
Then \(K\le\log_2(q^d\sqrt\Delta)=O(d\log d)\) by \(H\ge1\), since \(q\le T_0\le d^{O(1)}\).
Failure of (19) implies \(K>(A-1)d\).
For each list of the \(k_i\), (16) with radii \(2^{-k_i}R_i\) bounds the number by \(e^{O(d)}(1+q^d2^{-K})\).
The integers \(k_i\) coincide on each conjugation orbit.
The sum of the constant terms is at most \(e^{O(d)}(\log d)^{l-1}\) by the integer list count following (17).
This is at most \(q^d/16\) if \(C\) is sufficiently large.
The weighted sum uses
\[
    \sum_{\substack{(k_i)\\K>(A-1)d}}2^{-K}
       \le 2^{-(A-1)d/2}(1-2^{-1/2})^{-d},
\]
where the sum on the left ranges over lists and the upper bound permits independent nonnegative exponents on all \(d\) roots.
Choose \(A\) large enough to make this contribution at most \(q^d/16\), including the factor \(e^{O(d)}q^d\).
Removing also zero proves the assertion.

Finally put \(L=\lfloor(\xi/2)\log_2 d\rfloor\) and consider all integer lists \(j_i\in[0,L]\) constant on the \(l\) orbits.
Choose a common value \(J\) of \(\sum_i j_i\) attained by at least \((L+1)^l/(dL+1)\) lists.
For each such list take
\[
      R_i=2^{j_i-J/d}\frac{q e^{(N-1)\mu/d}}{\sqrt\delta\,w_i}.
\]
The product condition in (18) holds, and its maximum condition follows for large \(d\) since \(2^L q\le d^{-\xi/2}T_0\).
For any point satisfying (19) the corresponding \(k_i\) have \(K\le A d\).
They determine all \(j_i\) from that point because \(J\) is fixed and \(j_i\) is integral.
Hence any point is counted at most \(\binom{\lceil Ad\rceil+d}{d}=\exp(O(d))\) times.
The number of lists used is at least \(\exp(-O_\xi(d))(\log d)^{l-1}\).
Combining this with (19) proves the lower bound in (15) for \(c=2^{-A}\).
Equation (13) gives the upper bound.

<a id="comparison"></a>
## Consequences for a determinant comparison

By (11) and (13), for all but \(o(|\mathcal B|)\) words in \(\mathcal B\),
\[
              \frac{\log H}{d}
                 \ge \log U-h_N+\tfrac12\log\delta-O(\log\log d).
                 \tag{20}
\]
Indeed use \(q=U e^{-h_N}(\log d)^{-C''}\) with a large fixed \(C''\).
It tends to infinity by (3), and the ratio of (13) to the lower bound in (11) then tends to zero.
Also \(|\mathcal B|\to\infty\), so zero can be included among the exceptions.

For any \(n,k\ge d\) with \(n+k-1\le N\) one has the upper bound on the real maximum
\[
                     M^{1/d}\le U\sqrt{nk/d}\,e^{-h_n-h_k}.
                     \tag{21}
\]
To see this take the \(n\) by \(k\) matrix \((u_{i+j})\) starting at zero.
It is the product \(X_n^\top M_u X_k\) where \(X_j\) denotes the \(d\) by \(j\) matrix of columns \(z^i\bmod P\) from [C986 v1](Yin_C_G0986_v1.md#count).
Indeed reduction in either index implements the corresponding recurrence.
Take orthonormal coordinates in the column spaces of \(X_n^\top\) and \(X_k^\top\).
The absolute determinants of these two maps in those coordinates are \(e^{g_n}\) and \(e^{g_k}\), respectively, by the covolume formula.
Thus the product of the \(d\) largest singular values of the matrix of samples is \(H(u)e^{g_n+g_k}\), also when \(H(u)=0\).
The sum of their squares is at most \(nkU^2\).
Apply the arithmetic and geometric mean inequality and maximize.
For the particular split \(n=k=d\) this gives \(M^{1/d}\le U\sqrt d\).

The estimates leave a possible difference between (20) and (21) when the evaluation matrices are poorly conditioned.
Equation (11) shows that the real maximum itself is attained within a constant factor after taking \(d\)-th roots on a population of size at least \(e^{-O(d)}|\mathcal B|\), even after the stated prime exclusions.
At the other end, (14) prevents a universal lower bound on \(H^{1/d}\) much larger than \(\sqrt\delta\) from following solely by exploiting the entire interval on a hypothetical sequence satisfying (2).
For the [comparison with independent samples in C986 v4](Yin_C_G0986_v4.md#factors), on any such sequence where powers retain degree, the factor there times \(H^{1/d}\) on these smaller words is at most
\[
                         4\sqrt{d/\delta}\, e^{(N-1)\mu/d}
                            \le d^{1/2+o(1)}
\]
by taking \(q=2\) in (14).
This holds for all admissible determinants on the same words and is far below the allowed \(d^2\).
It leaves open estimates using other restrictions on the samples or an independent obstruction to (2).

## Assessment history

### Decision sizes

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:35 |
| status | proved |
| reason | I accept the bounds on the determinant distribution, including covering, fixed divisors and the exceptional range of small values. The large-value population admits the stated prime exclusions. The count in (13)–(15) imposes no such exclusions and gives no conclusion at one prescribed value. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Setting](#setting) | All conclusions (1)–(21), including the exact ranges of the count and of the final comparison under degree preservation. |
| argument | [Gaussian estimates](#gaussian) | All translates, directions and positive widths in (4)–(5). |
| argument | [Covering](#covering) | (6)–(7), arbitrary integer-valued polynomials and the signed determinant. |
| argument | [Primes](#primes) | Repeated factors, arbitrary sizes, invariant intersections, both index ranges and uniform truncation in (8). |
| argument | [Small values](#small-ball) | Both phases, extreme ratios, zero exclusion, log moments and entry tails in (9)–(10). |
| argument | [Population](#population) | Interpolation, multiplicity, absolute constants, gcd, total count and (11)–(12). |
| argument | [Lower tail](#lower-tail) | All ranges and constants of (13)–(15) without a prime restriction. |
| argument | [Box bounds](#boxes) | Real metric, scaling, exterior powers, (16)–(17) and orbit count. |
| argument | [Equal volumes](#many-boxes) | Section volume, (18)–(19), discarded points, weighted lists and multiplicities. |
| argument | [Comparison](#comparison) | Exceptional fraction, all splits in (20)–(21) and simultaneous factor bounds with the power hypothesis. |
| dependency | [Recurrence](Yin_C_G0986_v1.md#count) | Integral continuation, power columns, covolume and translate averaging. |
| dependency | [Growth](Yin_C_G0986_v2.md#growth) | Volume bound, decreasing increments and expansion of the shift. |
| dependency | [Spread](Yin_C_G0986_v2.md#spread) | Irreducible shift and application to invariant finite-index lattices. |
| dependency | [Duality of slopes](Yin_C_G0986_v2.md#restriction) | Orthogonal quotients, dual polygon and extreme slopes. |
| dependency | [Count](Yin_C_G0986_v2.md#bounds) | Alternative upper bound from (4) with the length-dependent radius. |
| support | [Power hypothesis](Yin_C_G0986_v4.md#question) | Polynomial and word hypotheses for the final comparison. |
| dependency | [Sample identity](Yin_C_G0986_v4.md#identity) | Ordinary Vandermonde factorization and sample matrices in (3). |
| support | [Independent samples](Yin_C_G0986_v4.md#independent) | Common samples across derivative orders and the exact relaxation. |
| dependency | [Polynomial factors](Yin_C_G0986_v4.md#factors) | Uniform (6) for all admissible rows, offsets and multiplicities. |
| dependency | [Partial fractions](Yin_C_G0986_v4.md#example) | Arbitrary numerator of degree less than the degree of the reciprocal polynomial. |
| support | [Strict records](Yin_C_G0933_v35.md#records) | Conditional sequence, irreducibility, reciprocity and norm descent for powers. |
| dependency | [Jumps](Yin_C_G0926_v1.md#statement) | Expansion, the general inequality (1) and the normal case (2). |
| dependency | [Gaussian width](Yin_C_G0926_v5.md#gaussians) | Dual and scalar normalization in the real span. |
| dependency | [Gaussian duality](Yin_C_G0926_v5.md#duality) | Periodization, centered maximum and shifted covariance. |
| dependency | [Determinant bound](Yin_C_G0926_v8.md#determinant) | Inequality (B) at the primal, dual and scaled coefficient parameters. |
| review | [R2725](../audits/reviews/Yin_R_G2725_v1.md#finding) | Independent review of (1)–(21), the proof in every range and the final comparison. |

## Current assessment

[Selected decision](#decision-sizes)
