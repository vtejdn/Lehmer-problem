---
author: Yin
---

# Radial pairs and common residue classes of several powers

<a id="question"></a>
## A common input for three possible upper bounds

On 28 December 2026 UTC I tested the use of the sum of logarithmic radii in working draft D35 for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the common question](../tasks/Yin_T_G0002_v1.md#contract).
Suppose a sequence of [strict records](../claims/Yin_C_G0933_v35.md#records) has positive total logarithmic measures \(\mu\to0\).
Use the tail of reciprocal irreducible integer units \(P\) of degree \(d=2g\) with all positive powers preserving degree.
Write \(\alpha\) for a root, \(q\asymp1/\mu\) and \(\theta_j=\alpha^j+\alpha^{-j}\).

In [S37](../strategies/Yin_S_G0037.md#mechanisms) we seek a passage from \(\sum_{\{\beta,\beta^{-1}\}}|\log|\beta^q||=q\mu=O(1)\) to a low rank integral relation or a small real prediction determinant.
The first unproved step is how this upper estimate could select a short relation at a common input power or many sufficiently cheap moduli.
[The average degree](../claims/Yin_C_G0345_v1017.md#records) would suffice for a contradiction if it were less than \(d(1/4-\epsilon)\) on a subsequence.
The [full modulus test](../claims/Yin_C_G0345_v1016.md#records) would give a contradiction from a product exceeding \(l^{1+\epsilon}\) for a target with independent longer rows, at \(l\to\infty\), \(l=o(d)\).
The [reciprocal controls](../claims/Yin_C_G0948_v6.md#limits) and the [finite tests](../computations/programs/Yin_J_G0219/readme.md#results) now separate the two questions at the tested inputs.
For the alternative bidegree mechanism see the [comparison of sufficient ranges](Yin_L_G0498_v1.md#decision).

<a id="signed"></a>
## Can a sum of radial costs control the long trace matrix?

At length \(s\) take the integral Hermitian matrix \(T_s=(\operatorname{Tr}\alpha^{i-j})_{0\le i,j<s}\).
The [phase decomposition](Yin_L_G0462_v268.md#matrix) gives a positive part minus rank-one terms, one for each exterior conjugate of logarithmic radius \(a\).
The trace of such a term is at most \(2s\sinh^2((s-1)a/2)\).
The sum of the \(a\)'s is \(\mu\), but summing these upper bounds directly can introduce exponential loss.

Consider the sum of \(\operatorname{arsinh}\sqrt{\lambda/(2s)}\) over the absolute values \(\lambda\) of the negative eigenvalues.
The function is increasing and concave on the nonnegative axis.
The eigenvalues of the negative part, in descending order, are bounded by those of the matrix subtracted in the decomposition.
The diagonal entries of the Gram matrix of its rank-one vectors are convex combinations of its eigenvalues with a doubly stochastic coefficient matrix, after padding with zeros.
Thus the sum of the transformed negative eigenvalues is at most \((s-1)\mu/2\).
Indeed the sum is at most the sum of the same function on those diagonal entries by concavity, and each transformed entry is bounded by \((s-1)a/2\).
This controls only the negative eigenvalues.
Even one large pair can remain without supplying enough small singular values to offset a large discriminant deficit.
For \(s\ge d\) the rank is \(d\) and the product of nonzero absolute eigenvalues is \(|\operatorname{disc}P|D_s(P)\) by the power basis and the [definition of the finite determinant](../claims/Yin_C_G0933_v178.md#statement).
To see how much of the deficit can be removed, we now include the positive eigenvalues in the product.

<a id="comparison"></a>
## Which part of the discriminant deficit can pay for prediction?

A research delegate for Sheng Yin began this comparison in working draft D38 at 2026-12-28T04:39 UTC.
The question from [S37](../strategies/Yin_S_G0037.md#mechanisms) is whether the [radial estimate for the signed trace matrix](Yin_L_G0462_v268.md#matrix) can give a small determinant at the lengths in [C933 v178](../claims/Yin_C_G0933_v178.md#statement).
Keeping both signs removes a possible large contribution to the deficit from extremely shallow pairs.
The remaining comparison needs a bound on the residual deficit or a lower bound for the arithmetic contributions below.
These deductions have no independent review.

Use the hypotheses and notation of C933 v178 for a sequence of monic irreducible reciprocal \(P\in\mathbb Z[X]\) of degree \(d\), with \(P(0)=1\), all positive powers of a root preserving degree and \(\mu=m(P)>0\) tending to zero.
Write \(P_e\) for the minimal polynomial of \(\alpha^e\) for a root \(\alpha\) of \(P\).
Take even \(k\sim(2/\mu)^{1/3}\), the first \(S=k^2/2\) primes \(\mathcal P\), and put
\[
 b=d+dk/2,\qquad N=d(k+S),\qquad H=N\max\mathcal P,\qquad \tau=k\log k .
\]
Let \(a\) run over the positive logarithms of the moduli of the exterior roots, once for each such root.
Set
\[
 \delta=\log d-\frac{\log|\operatorname{disc}P|}{d},\qquad
 \delta_*=\delta+\frac2d\sum_a\log\min(1,da),\qquad
 J=\gamma_b(P)+\frac1{2S}\sum_{p\in\mathcal P}\gamma_N(P_p).
\]
Here \(\gamma_s(P_e)=(\log D_s(P_e)-2(s-d)e\mu)/d\), with \(D_s\) the row Gram determinant of the remainder matrix.
Write \(I_e=[\mathbb Z[\alpha]:\mathbb Z[\alpha^e]]\), \(R_{e,f}=|\operatorname{Res}(P_e,P_f)|\) for \(e\ne f\), and
\[
 U=\frac1{dS}\sum_{p\in\mathcal P}\log I_p,\qquad
 V=\frac1{dS}\left(k\sum_{p\in\mathcal P}\log\frac{R_{1,p}}{p^d}
                +\sum_{p,q\in\mathcal P,\ p<q}\log R_{p,q}\right).
\]
Thus \(2dS(U+V)\) is the logarithm of the [full arithmetic factor of C230 v1](../claims/Yin_C_G0230_v1.md#confluent-arithmetic-lower-bound).
Each contribution to \(U+V\) is nonnegative.
With the [residue class term of C933 v185](../claims/Yin_C_G0933_v185.md#classes) put
\[
 \Xi=\gamma_H(P)-\gamma_b(P)
     +\frac1{2S}\sum_{p\in\mathcal P}
             \big(\gamma_H(P)-\gamma_{pN}(P)+\eta_p(N)\big)\ge0 .
\]
Here we use [monotonicity in the length](../claims/Yin_C_G0933_v178.md#inputs) and the nonnegativity of \(\eta_p\).
At exactly the same lengths and primes,
\[
 \begin{aligned}
 (3/2-o(1))\tau+V&\le J\le \tfrac32\delta_*-U-\Xi+O(\log k),\\
 (1-o(1))\tau+\tfrac23(U+V+\Xi)&\le\gamma_H(P)\le\delta_*+O(\log k).
 \end{aligned}                                                    \tag{1}
\]

For \(s\ge d\), form the \(d\) evaluation rows \((\beta^{ej})_{0\le j<s}\) for the roots \(\beta\) of \(P\).
The product of the absolute nonzero eigenvalues of \((\operatorname{Tr}\alpha^{e(i-j)})_{0\le i,j<s}\) equals the squared row volume.
Indeed the trace matrix is \(W^*LW\) for the evaluation matrix \(W\) and the permutation \(L\) exchanging \(\beta\) with \(1/\bar\beta\).
Writing \(W\) as an invertible matrix times a matrix with orthonormal rows gives the assertion since \(|\det L|=1\).
By the [power basis factorization](Yin_L_G0494_v1.md#orders) and [order index](../claims/Yin_C_G0231_v1.md#powered-order-index), this volume squared is \(|\operatorname{disc}P| I_e^2 D_s(P_e)\).

Divide the exterior row in each pair by \(\exp((s-1)ea)\).
After removal of the common phases the two rows have entries \(\exp(-(s-1-j)ea)\) and \(\exp(-jea)\).
Their squared area divided by \(s^2\) is
\[
 F_s(ea)=\left(\frac1s\sum_{j=0}^{s-1}\exp(-2jea)\right)^2-\exp(-2(s-1)ea)
       \le \min(1,s e a)^2 .
\]
The bound follows by subtracting the rows as in [C933 v171](../claims/Yin_C_G0933_v171.md#pairs), since their entries differ by at most \(s e a\).
Projecting successive pairs off the preceding rows can only decrease each area.
Each circle row has norm \(\sqrt s\).
It follows that
\[
 \gamma_s(P_e)\le\delta+\log(s/d)+2(1-1/d)e\mu-\frac{2\log I_e}d
                  +\frac1d\sum_a\log F_s(ea)
 \le\delta_*+\log(s/d)+\log(se/d)+2e\mu-\frac{2\log I_e}d .
\]
The last step uses at most \(d/2\) pairs and \(\min(1,s e a)\le(se/d)\min(1,da)\).
At \((e,s)=(1,H),(1,b),(p,N)\), the [prime estimates](../claims/Yin_C_G0933_v178.md#primes) give \(se/d=O(k^4\log k)\) and \(e\mu=O(\log k/k)\).
This proves the upper bound for \(\gamma_H(P)\).
To retain \(\Xi\), group the first \(pN\) columns of the original remainder matrix at length \(H\) by their exponents modulo \(p\).
The [finite identity of C933 v185](../claims/Yin_C_G0933_v185.md#blocks) applies even for growing \(p\) and gives
\[
 J=\tfrac32\gamma_H(P)-U-\Xi
        -\frac1{2S}\sum_{p\in\mathcal P}\big(\log p-2(p-1)\mu\big).
\]
The last term is \(O(\log k)\), giving the asserted upper bound for \(J\).
In the [stacked remainder determinant](../claims/Yin_C_G0933_v178.md#powers), retain all the factors of (5) before taking the squared determinant.
This adds \(2dSV\) to \(2dk\sum_p\log p\) on the left of (C).
The [same sampling bound](../claims/Yin_C_G0933_v178.md#sample) and division by \(dk^2=2dS\) in the unnormalized logarithms give the lower bound for \(J\).
This proves (1).

<a id="residues"></a>
## A common count for every pair of prime exponents

Fix a rational prime \(\ell\).
Use the distinct geometric roots \(z\) of \(P\bmod\ell\) and their multiplicities \(m_z\).
For \(j\ge1\) and \(u\in\overline{\mathbb F}_\ell^\times\) put
\[
 n_j(u)=\#\{(p,z):p\in\mathcal P,\ m_z\ge j,\ z^p=u\},
 \qquad
 C_\ell(e,f)=\sum_{z^e=w^f}\min(m_z,m_w).
\]
The latter sum is over ordered pairs of residue roots.
Then
\[
 \begin{aligned}
 B_\ell={}&\sum_{j,u}\binom{n_j(u)}{2}
     + k\sum_{p\in\mathcal P,\ p\ne\ell} C_\ell(1,p)\\
 &+\frac{\mathbf1_{\ell\in\mathcal P}}2
               \sum_z(m_z-1)\min(m_z,\ell-1),\\
 U+V&\ge\frac1{dS}\sum_\ell B_\ell\log\ell .
 \end{aligned}                                                       \tag{2}
\]
The first term includes both coincidences between two prime exponents and those between two distinct residue roots at one exponent.

To see this, use \(v_\ell(\ell)=1\) on a splitting field over \(\mathbb Q_\ell\).
The [local depth bound of C901 v260](../claims/Yin_C_G0901_v260.md#discriminant) gives \(v_\ell(x-[z])\ge1/m_z\) for any root \(x\) reducing to \(z\), with \([z]\) its prime-to-\(\ell\) torsion lift.
Thus \(z^e=w^f\) gives \(m_zm_w\) pairs of lifts whose powered differences have valuation at least \(1/\max(m_z,m_w)\), since \([z]^e=[w]^f\).
For \(e\ne f\) this gives \(v_\ell(R_{e,f})\ge C_\ell(e,f)\).
When \(e=1,f=\ell\) the Frobenius permutation preserves multiplicities and \(C_\ell(1,\ell)=d\), exactly the amount removed in \(V\).

For distinct residues \(z,w\) with \(z^p=w^p\), the denominators \(x-y\) in the [index product](../claims/Yin_C_G0231_v1.md#powered-order-index) are units, giving the same estimate per unordered residue pair.
The sum over \(j\) in (2) counts each such pair and each residue pair at distinct prime exponents with weight \(\min(m_z,m_w)\).
For \(p=\ell\) and distinct lifts \(x,y\) of the same residue \(z\), the binomial expansion gives
\[
 v_\ell\left(\frac{x^\ell-y^\ell}{x-y}\right)
   \ge\min(1,(\ell-1)v_\ell(x-y))
   \ge\min(1,(\ell-1)/m_z).
\]
Summing over the \(\binom{m_z}{2}\) choices gives the last term of \(B_\ell\).
All remaining index factors have nonnegative valuation by the geometric sum.
This proves (2) without a squarefree reduction hypothesis.

For instance if \(\delta_*\le D\tau\) for a fixed \(D\ge1\), then (1) and (2) force
\[
 \binom{S}{2}^{-1}\sum_{p,q\in\mathcal P,\ p<q}
       \sum_\ell \frac{C_\ell(p,q)}d\log\ell
 \ \le\ (6(D-1)+o(1))\frac{\log k}{k} .                              \tag{3}
\]
Indeed the left side is at most \(2(U+V)/(S-1)\).
This restriction can also be applied to a subset of the places.

<a id="limits"></a>
## What a local test would have to detect

The [Salem polynomials in C162 v3](../claims/Yin_C_G0162_v3.md#statement) have positive logarithmic measures tending to the logarithm of the plastic number.
Their [reductions](../claims/Yin_C_G0162_v3.md#choice) at \(\ell\le T_d=c(\log d)^{1/5}\) are squarefree.
The [injectivity of the powers](../claims/Yin_C_G0162_v3.md#different-ratios) through \(T_d\) makes every \(I_p\) in this range an \(\ell\)-adic unit.
The [mixed valuations](../claims/Yin_C_G0162_v3.md#unit-depth) for the labels \(1\) and distinct primes through \(T_d\) are exactly \(d\) at the pair \(1,\ell\) and zero at all other pairs.
Consequently \(B_\ell=0\) and even the exact \(\ell\)-parts of \(U+V\) vanish simultaneously throughout this window whenever \(\max\mathcal P\le T_d\).
One can fit any prescribed finite sets of places and prime exponents by taking \(d\) sufficiently large in that family.
In this example \(k\) is free and the asymptotic relation on the records between \(k\) and \(\mu\) is unavailable.

Thus an upper bound \(\delta_*\le(1-\epsilon)\tau\) on a subsequence of every shrinking sequence of strict records would suffice.
Alternatively it would suffice to prove on such a subsequence that
\[
 \Xi+\frac1{dS}\sum_\ell B_\ell\log\ell
            \ge\tfrac32(\delta_*-\tau)+\epsilon\tau
\]
for a fixed \(\epsilon>0\), or the analogous lower bound on \(\Xi+U+V\) itself.
The radial sum \(\sum a=\mu\) supplies no estimate here for the remaining angular part of the deficit.
If there is just one exterior pair, then \(d a=d\mu\to\infty\) in the shrinking regime by the [degree bound used in C933 v178](../claims/Yin_C_G0933_v178.md#intervals), so the deduction from \(\delta\) is zero in this case.
The estimate \(\delta_*\le\log d\) still allows \(\delta_*/\tau\) to be unbounded.
A local lower bound would have to use shrinking measure or another hypothesis missing from the Salem example, or include places outside the tested window.
Neither required estimate has been obtained.
