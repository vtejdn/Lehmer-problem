---
author: Yin
---

# A long agreement at zero and a rational approximation to the boundary logarithm

<a id="origin"></a>
## A test for the function left by a differential operator

I developed this argument on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
In the [differential equation test](../strategies/Yin_S_G0071.md#mechanism) a rational comparison function can have poles with large multiplicities on the unit circle.
A bound for the number of distinct zeros does not bound those multiplicities.
Here a long initial agreement bounds the low frequencies of the logarithm.
Integrality of a numerator controls repeated nontorsion points, and the full conjugacy classes of the torsion points limit cancellation with the poles.

<a id="statement"></a>
## A gap under an approximation in mean absolute value

Use natural logarithms, probability arclength \(\nu\) on the unit circle, \(\|f\|_1=\int |f|\,d\nu\) and \(\log^+ x=\log\max(1,x)\) for \(x\ge0\).
Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with multiplicities and the [circle integral](../audits/literature/Hay59/Yin_U001.md#hay59-u001)
\[
             m(F)=\int\log|F|\,d\nu
                 =\log|c|+\sum_j\log^+|x_j|,
               \qquad F=c\prod_j(z-x_j)\ne0 .
\]
This is Jensen's formula with the boundary convention of Hay59, Part I, Section 1.2.
Logarithms at isolated zeros or poles are understood almost everywhere.

Fix \(A\ge1\) and an integer \(L\ge1\).
Let \(P\in\mathbb Z[z]\) have degree \(N\ge3\) and \(P(0)=1\).
Assume
\[
 m(P)\le1,\qquad
 \log\max_{|z|=1}|P(z)|\le A\sqrt N\log N,\qquad
 U=\prod_{b\mid L}(1-z^b)^{e_b},\qquad
 \sum_{b\mid L} b|e_b|\le A\sqrt N\log N,                              \tag{1}
\]
where the \(e_b\) are integers.
Put \(H=P/U\) and suppose that \(H-1\) vanishes at zero to order at least \(N/A\), allowing \(H=1\).

Suppose there is a nonzero rational function
\[
 G=cW/V,\qquad
 W\in\mathbb Z[z],\qquad
 m(W)\le A\log N,\qquad
 \#\{x\ne0: W(x)=0\}\le\frac{\sqrt N}{(\log N)^9},                     \tag{2}
\]
where \(c\in\mathbb C^\times\), all the zeros of the nonzero polynomial \(V\) are \(L\)-th roots of unity and
\[
                \|\log|G|-\log|H|\|_1\le A .                          \tag{3}
\]
There are no restrictions on the degrees of \(W,V\) or any multiplicities apart from (2).
Then
\[
           \boxed{\quad \|\log|H|\|_1\ll_{A,L}1,\qquad
                   m(P)=0\quad\text{or}\quad m(P)\ge\delta(A,L)>0.\quad}     \tag{4}
\]
The bound and the alternative both hold.
There is no claim of optimality for the logarithmic power in (2).

<a id="kernels"></a>
## Elementary bounds for smoothing

Use the Fourier coefficient \(\widehat f(j)=\int z^{-j}f\,d\nu\).
Let
\[
 D_k(z)=\sum_{b=0}^{k-1}z^b,\qquad F_k=k^{-1}|D_k|^2
       =\sum_{|j|<k}(1-|j|/k)z^j,\qquad k\ge2.
\]
Let \(\mathcal D\) have multiplier \(|j|\) on trigonometric polynomials.
We use
\[
 \|\mathcal D F_k\|_1\ll k,\qquad
 \|(\partial_t)^n F_k(e^{it})\|_1\le(2k)^n\quad(n\ge0),\qquad
 F_k(e^{it})\ll\min(k,1/(kt^2))\quad(0<|t|\le\pi).                    \tag{5}
\]
For the first bound the coefficients \(|j|(1-|j|/k)_+\) sum to \(O(k^2)\).
Their second differences have absolute sum \(O(1)\), since they are \(O(1/k)\) except within one index of \(0,\pm k\), where they are \(O(1)\).
Multiplication by \((1-z)^2\) gives the bound \(O(\min(k^2,1/t^2))\) for the kernel, proving the integral estimate.
This uses the [second difference argument](Yin_C_G0917_v25.md#interpolation).
For the second bound use the product rule and Cauchy–Schwarz, since the norm in \(L^2(\nu)\) of the \(l\)-th angular derivative of \(D_k\) is at most \(k^l\sqrt k\).
The geometric sum gives the last bound.

Put \(\kappa(z)=\log|1-z|\).
Its Fourier coefficients are zero at zero and \(-1/(2|j|)\) for \(j\ne0\).
The series of \(\log|1-rz|\) for \(r<1\) gives this by convergence in square mean, as in [C904 v334](Yin_C_G0904_v334.md#smoothing).
For any \(x\ne0\), write \(l_x(z)=\log|z-x|-\log^+|x|\).
Then
\[
                 \|l_x-F_k*l_x\|_1\ll \frac{\log^2(2k)}{k}.          \tag{6}
\]
Indeed \(l_x\) is a rotation of \(\kappa\) or of its convolution with a Poisson probability, by the same Fourier formula.
It suffices to treat \(\kappa\).
Translation through an angle \(0<t\le1/4\) changes it in \(L^1\) by \(O(t\log(2/t))\).
On arcs within \(2t\) of either singularity this follows by integrating the absolute logarithms.
Outside, use the derivative \(\tfrac12\cot(u/2)\) at angle \(u\) and integrate the resulting bound by a constant times \(t\) divided by the distance to the singularity.
For other angles use \(2\|\kappa\|_1\).
Integrating against \(F_k\) with (5), split at \(1/k\) and at \(1/4\), proves (6).

<a id="low"></a>
## The frequencies controlled by agreement at zero

All subsequent estimates are for large \(N\) with constants depending at most on \(A,L\).
Set
\[
      K=\left\lfloor\frac{\sqrt N}{(\log N)^3}\right\rfloor,\qquad
      J=\left\lfloor\frac{\sqrt N}{(\log N)^5}\right\rfloor .
\]
There are no zeros of \(P\) of modulus less than \(\exp(-g)\) where
\[
                        g=C_A(\log N)^2/\sqrt N .                     \tag{7}
\]
Indeed on \(|z|=1-1/N\), (1) gives \(\log^+|H-1|\ll_A\sqrt N(\log N)^2\) by \(1/N\le|1-z^b|\le2\) and the maximum principle for \(P\).
Divide \(H-1\) by \(z^{\lceil N/A\rceil}\) and use the maximum principle on the same closed disk, where \(U\) has neither zeros nor poles.
On \(|z|\le e^{-g}\) this makes \(|H-1|<1\) once \(C_A\) is large enough, since \(-\log(1-1/N)=O(1/N)\).
This proves (7).

Put \(f=\log|H|\).
For \(1\le j\le K\) the formal logarithm of \(H\) at zero has coefficient zero at \(j\).
Comparing it with the circle logarithm gives, for the interior zeros \(x=\exp(-g_x+i t_x)\) of \(P\),
\[
         \widehat f(j)=\sum_{|x|<1}\frac{\sinh(jg_x)}{j}e^{-ijt_x},
         \qquad \widehat f(0)=m(P)=\sum_{|x|<1}g_x.                   \tag{8}
\]
In fact the analytic coefficient divided by two for a factor \(1-z/x\) is \(-x^{-j}/(2j)\).
The circle coefficient is the same when \(|x|\ge1\), and is \(-\bar x^j/(2j)\) for an interior root.
The factors of \(U\) are all on the boundary and \(P(0)=1\), giving both identities.

For \(k\le K\), \(k\ge2\), the contribution of one interior zero to \(F_k*f\), including its constant contribution \(g_x\), is the rotation by \(t_x\) of
\[
             \sum_{a\ge0}\frac{(-1)^a g_x^{2a+1}}{(2a+1)!}
                                    (\partial_t)^{2a} F_k(e^{it}).
\]
Its norm in \(L^1\) is \(O(g_x)\) by (5) and \(K g=o(1)\).
Thus
\[
           \|F_k*f\|_1\ll1,\qquad
           \|F_k*\log|G|\|_1\ll1 \quad (2\le k\le K),                \tag{9}
\]
using (3) and \(\|F_k\|_1=1\).

<a id="multiplicities"></a>
## Counting nontorsion points with repetitions

Among the nonzero roots of \(W\) let \(B\) count distinct roots and \(n_*\) count nontorsion roots with their multiplicities.
Then
\[
             n_*\ll B(\log N)^4\ll J.                                \tag{10}
\]
To see this take each primitive integral irreducible factor with a nontorsion root and positive leading coefficient.
We use the [primitive factor convention](../audits/literature/Hun74/readme.md#primitive-products).
If the leading coefficient or the absolute constant term exceeds one, its measure is at least \(\log 2\), using the reverse polynomial for the constant term.
For a monic unit factor of degree \(b\le B\), write \(v\) for its measure.
It is positive by the [unit-circle case of Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
For \(v\le1/3\), [C933 v246 (1)](Yin_C_G0933_v246.md#statement) with nontorsion fraction one gives
\[
                   \log b+4\ge c_* v^{-1/3}\log(1/v).
\]
Here the factor is squarefree, so its nonzero integral discriminant has modulus at least one.
Consequently \(v\gg(\log N)^{-3}\) in every case of a nontorsion irreducible factor.
Additivity and \(m(W)\le A\log N\) bound the multiplicity of each factor by \(O((\log N)^4)\), proving (10).

<a id="signed"></a>
## Cancellation at the permitted poles

On the circle let \(\sigma\) be the signed sum of point masses at the torsion points of \(G\), with coefficients their orders, positive at zeros and negative at poles.
Let \(s=\sigma(\mathbb T)\), where \(\mathbb T\) denotes the circle.
Let \(\tau\) be the sum of the Poisson probabilities for the nontorsion roots in (10), repeated with multiplicities, taking a point mass for a root on the circle.
The probability for \(x\) uses the reflected point \(x/\max(1,|x|)^2\) as in [C904 v334](Yin_C_G0904_v334.md#smoothing).
In particular \(\tau(\mathbb T)=n_*\).
On the boundary
\[
             \log|G|=\int\log|G|\,d\nu+\kappa*(\sigma+\tau).         \tag{11}
\]
A root at zero contributes zero to the logarithm.
At the fixed frequencies \(1\le j\le L\), (9) with \(k=K\) and (11) give
\[
                         |\widehat\sigma(j)|\ll 1+n_* .
\]

Let \(Z\) be the mass of \(\sigma\) outside the \(L\)-th roots of unity.
This restriction is positive and consists of complete rational conjugacy classes with constant multiplicity by integrality of \(W\) and [cyclotomic irreducibility](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree).
On each such class the mean of \(\Re z^L\) is at most \(1/2\).
Indeed the \(L\)-th power of a primitive root of order \(n\) has order \(d=n/\gcd(n,L)>1\).
Uniform choice from the primitive roots of order \(n\) induces uniform choice at order \(d\), by lifting reduced residue classes prime power by prime power.
The sum of primitive roots at order \(d\) is the Möbius function of \(d\), by inclusion and exclusion over the primes dividing \(d\), since the sum over \(\{z:z^u=1\}\) is zero for \(u>1\) and one for \(u=1\).
Thus the mean is \(-1\) at order two and at most \(1/\varphi(d)\le1/2\) for \(d>2\).
It follows that
\[
                 Z/2\le s-\Re\widehat\sigma(L)\le |s|+O(1+n_*).
\]
Each of the \(L\) signed masses at the permitted poles has modulus at most \(O_L(1+n_*+Z)\).
Indeed subtract the outside contributions at \(1,\ldots,L\), each bounded by \(Z\), and invert the matrix of the powers at the \(L\)-th roots of unity by orthogonality.
Writing \(\|\sigma\|\) for total variation gives
\[
                     \|\sigma\|\le C_{A,L}(1+n_*+|s|).               \tag{12}
\]

<a id="localization"></a>
## Bounding the missing constant coefficient

The convolution multiplier of \(2F_{2J}-F_J\) is one on \(|j|\le J\).
Since \(2J\le K\) eventually, (5), (9) and (11) give
\[
 \begin{split}
 \|F_J*(\sigma+\tau)-(s+n_*)\|_1
 &=2\|(\mathcal D F_J)*(2F_{2J}-F_J)*\log|G|\|_1\ll J,\\
                        \|F_J*\sigma-s\|_1&\ll J+n_*\ll J.            \tag{13}
 \end{split}
\]
In the first equality the constant coefficient vanishes on both sides before taking norms, and each other coefficient agrees up to the common sign from \(\kappa\).
The second bound uses positivity of \(F_J\) and \(\tau\).

For any fixed \(D>1\), outside arcs of angular radius \(D/J\) about the support of \(\sigma\), the integral of \(|F_J*\sigma|\) is at most \(C\|\sigma\|/D\) with an absolute constant \(C\), by (5).
The union of the arcs has normalized length \(O(D(B+L)/J)=o(1)\) by (2).
Integrating on its complement in (13) therefore gives
\[
                  |s|/2\le O(J)+C\|\sigma\|/D .
\]
Choose \(D\) sufficiently large depending on (12) and then let \(N\) be sufficiently large.
Equations (10) and (12) give
\[
                            |s|+\|\sigma\|\ll J .
\]
Thus (6) on every factor of (11) bounds
\[
          \|\log|G|-F_K*\log|G|\|_1
                     \ll (J+n_*)\frac{\log^2(2K)}{K}\ll1 .
\]
Together with (9) and (3), this proves the first bound of (4).

<a id="transfer"></a>
## Returning to the integral polynomial

Write \(U=U_+/U_-\) by separating the positive and negative exponents in (1).
The pair \((U_+,P U_-)\) has integral coefficients with constant terms one, so the finite coefficient maxima in [C904 v309 (1)–(3)](Yin_C_G0904_v309.md#statement) are all one.
Its joint torus height is
\[
    \int\log\max(|U_+|,|P U_-|)\,d\nu
               =m(U_+)+\int\log^+|H|\,d\nu\ll1 ,
\]
since \(m(U_+)=0\).
If \(m(P)>0\), take the product \(P_0\) of all nontorsion irreducible factors of \(P\) with multiplicities.
The content of \(P\) is one, \(P(0)=1\) and every omitted factor has measure zero.
The primitive \(P_0\) has measure \(m(P)\) and divides the denominator after common division, since \(U_+\) has only torsion zeros.
Apply (3) of that result with one variable, the rational field and one denominator to get the second assertion of (4).

For bounded \(N\), (1) leaves finitely many \(P,U\) by the coefficient bounds or by integration on the circle.
This gives both conclusions for the remaining degrees.
The test requires the same functions in (1)–(3).
Neither the initial agreement nor an approximation by an unrestricted rational function supplies the required control of the distinct roots in (2).

## Assessment history

### Decision few-distinct-zeros

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:56 |
| status | proved |
| reason | I adopt (1)–(13) after R2971. I checked the Fourier sign for the inside zeros, the derivative estimate at each smoothing length, the bound for repeated nontorsion points, and the control of the signed mass by the full torsion classes. The estimate uses the same long prefix, rational comparison and bound on distinct roots. It leaves their supply for general records unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1004 v4](#statement) | Bounded mean absolute logarithm and a uniform gap from a simultaneous initial agreement and boundary approximation. |
| argument | [Smoothing](#kernels) | Derivative, tail and translation estimates. |
| argument | [Low frequencies](#low) | Controlled length and interior zeros. |
| argument | [Nontorsion points](#multiplicities) | Multiplicity from the discriminant deficit. |
| argument | [Torsion classes](#signed) | Control at the allowed poles. |
| argument | [Mean mass](#localization) | Recovering the missing constant by the support bound. |
| argument | [Joint height](#transfer) | Returning to a rational divisor of the denominator. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [C917 v25](Yin_C_G0917_v25.md#interpolation) | Second differences of cutoff kernels. |
| dependency | [C904 v334](Yin_C_G0904_v334.md#smoothing) | Linear factor and Poisson probability. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive irreducible factors. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unit-circle criterion. |
| dependency | [C933 v246](Yin_C_G0933_v246.md#statement) | Individual unit factor bound. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Conjugacy of primitive roots. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | Joint height and primitive denominator gap. |
| review | [R2971](../audits/reviews/Yin_R_G2971_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-few-distinct-zeros)
