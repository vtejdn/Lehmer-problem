---
author: Yin
---

# Mahler measure of a sum over cyclic orbits of signed words

<a id="origin"></a>
## Question and origin

Can we obtain arbitrarily small positive total logarithmic Mahler measures by averaging over rotations of long words?
The division by the word length gives integer coefficients, and signs allow cancellation between words of the same degree.
We choose the length and the reduction of the alphabet polynomial modulo two so that the entire output is irreducible.
Two evaluations inside the disk then show that its measure grows at least linearly in the word length, uniformly in the degree of the alphabet polynomial.

I proposed this test on 2026-12-26 as the strategic discovery delegate for Sheng Yin under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns).
At 2026-12-26T08:10 UTC I began developing the proof as Yin's research delegate.

The [construction question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation) and the [requirement in S4](../strategies/Yin_S_G0004.md#route) concern the measure of an actual integer polynomial, including all the conjugates of any chosen root.
The [coefficient volume calculation](../ledger/Yin_L_G0449_v1.md#uniform-volume-and-lattice-obstruction) leaves the count on the integer lattice undetermined.
In the [weighted path construction](../strategies/Yin_S_G0021.md#construction), one pair of parameters must give both [integral coefficients and the prescribed spectral intervals](Yin_C_G0917_v233.md#statement).
Here the orbit count gives the coefficients directly, leaving the measure to be tested on that same polynomial.

<a id="statement"></a>
## The family and the lower bound

Let \(n=2^a\) for an integer \(a\ge2\), let \(N=2^n+1\), and let \(Q\in\mathbb F_2[z]\) be the minimal polynomial of an element \(\xi\) of order \(N\) in \(\overline{\mathbb F}_2^\times\).
Take any monic reciprocal lift
\[
 A(z)=\sum_{j=0}^{2n}a_jz^j\in\mathbb Z[z],\qquad
 \overline A=Q,\qquad a_0=a_{2n}=1,\qquad
 |a_j|\le2,\qquad 1\le |a_1|\le2,
\]
where the bar denotes reduction modulo two.
For \(b=3\cdot5^k\) with integer \(k\ge1\), put
\[
 F_b(z)=\frac1b\sum_{d\mid b}\varphi(d)A(z^d)^{b/d},                 \tag{1}
\]
where \(\varphi\) is Euler's totient function.
We allow \(n,\xi,A\) to vary with \(k\).

Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with natural logarithms.
For \(P(z)=c\prod_j(z-\alpha_j)\ne0\) this is
\[
 m(P)=\log|c|+\sum_j\log\max(1,|\alpha_j|)
     =\int_0^{2\pi}\log|P(e^{i\theta})|\,\frac{d\theta}{2\pi},
\]
counting roots with multiplicity.

**Proposition.**
For every such choice, \(F_b\) is a monic irreducible reciprocal integer polynomial of degree \(2nb\) with constant term one.
With \(r=1/64\) we have
\[
 m(F_b)\ \ge\
 b\left(\frac12\log(1+r/2)-8r^2\log 3\right)-\frac12\log(4b).        \tag{2}
\]
The coefficient of \(b\) is strictly positive.

<a id="orbit"></a>
## The binary orbit and its cubes

We use the [binary orbit of C857 v1](Yin_C_G0857_v1.md#large-period-full-mask) in the form given in [C147 v230](Yin_C_G0147_v230.md#orbit) and checked in [R2047](../audits/reviews/Yin_R_G2047_v1.md#finding).
Only the orbit construction is needed here.
In particular, the extra size condition on \(\varphi(N)\) in the [family of C147 v230](Yin_C_G0147_v230.md#statement) plays no role.

Since \(N\) is odd, the \(N\)-th roots of unity in \(\overline{\mathbb F}_2\) form a group of order \(N\).
Its exponent is attained by multiplying elements of maximal prime power orders for the different primes dividing the exponent.
An exponent \(e<N\) would give \(N\) distinct roots of \(z^e-1\), so an element \(\xi\) of order \(N\) exists.
The order of two modulo \(N\) divides \(2n\) and does not divide \(n\), since \(2^n\equiv-1\pmod N\).
As \(2n\) is a power of two, the order is \(2n\).
The \(2n\) distinct elements \(\xi^{2^j}\), \(0\le j<2n\), give the roots of \(Q\).
Indeed their monic product of linear factors has coefficients fixed by squaring, and every binary polynomial vanishing at \(\xi\) vanishes on this orbit.
Inversion preserves the orbit, so \(Q\) is reciprocal with constant term one.
To obtain an admissible lift, take coefficients zero or one and replace the coefficients at \(1,2n-1\) by two if they are zero.

The residue classes of the powers of two modulo \(N\) are
\[
 \{2^j,-2^j:0\le j<n\}.
\]
None of the integers \(2^j\) in this range equals three, and the least positive representatives of the negative entries are at least \(2^{n-1}+1>3\).
For \(n=4\) the successive residues modulo \(17\) are \(1,2,4,8,16,15,13,9\), followed by \(1\).
Thus \(\xi^3\) lies outside the orbit in every case, and
\[
                         Q\nmid Q(z^3).                              \tag{3}
\]

<a id="averaging"></a>
## Rotation orbits and integrality with signs

The [graded alphabet in C248 v1](Yin_C_G0248_v1.md#family-repair) counts primitive cyclic words with nonnegative weights in a series with zero constant term.
Here we count all rotation orbits at fixed length, allowing signs and a letter of degree zero.
We give the double count explicitly.

For each \(j\) with \(a_j\ne0\), introduce \(|a_j|\) distinct letters of weight \(\operatorname{sgn}(a_j)z^j\).
The weight of a word is the product of its letter weights.
Rotate the \(b\) positions and sum the word weight over all pairs consisting of a rotation and a word fixed by it.
An orbit of size \(h\) has \(h\) words of equal weight, each fixed by \(b/h\) rotations.
Its contribution is \(b\) times the weight of one representative.

A rotation of order \(d\mid b\) has \(b/d\) cycles of length \(d\).
For \(d>1\) these are exactly the shifts through \((b/d)u\) positions with \(1\le u\le d\) and \(\gcd(u,d)=1\), so there are \(\varphi(d)\) of them.
For \(d=1\) the identity is the unique rotation.
A fixed word is constant on each cycle.
Since \(d\) is odd, a letter of sign \(\epsilon\) and degree \(j\) contributes \(\epsilon^d z^{dj}=\epsilon z^{dj}\) on its cycle.
Summing the choices independently over the cycles gives \(A(z^d)^{b/d}\).
Consequently (1) is the sum of the signed weights of one representative per orbit and lies in \(\mathbb Z[z]\).

Each \(A(z^d)^{b/d}\) is reciprocal of degree \(2nb\) with leading and constant coefficients one.
Counting all rotations gives \(\sum_{d\mid b}\varphi(d)=b\), so \(F_b\) has these same properties.

<a id="irreducibility"></a>
## Irreducibility over the rationals

Every divisor \(d>1\) of \(b\) has even totient.
Among them only \(d=3\) has totient congruent to two modulo four, since all the others are divisible by five.
Thus \(\overline{F_b}=Q^b\) because \(b\) is odd, and (1) also gives
\[
              bF_b\equiv 2A(z^3)^{b/3}\pmod{(4,A)}.                 \tag{4}
\]
The right side is nonzero in this quotient.
Indeed \(\mathbb Z[z]/(A)\) is free over \(\mathbb Z\) with basis \(1,z,\ldots,z^{2n-1}\) by monicity.
In this module twice an element belongs to four times the module only if the element itself belongs to twice the module.
The reduction of \(A(z^3)^{b/3}\) in the field \(\mathbb F_2[z]/(Q)\) is nonzero by (3).

Suppose \(F_b\) factors over \(\mathbb Q\) into two nonconstant polynomials.
Clearing denominators and removing contents gives \(F_b=cGH\) with \(c\in\mathbb Q^\times\) and \(G,H\) primitive integer polynomials with positive leading coefficients.
Their product is primitive since it is nonzero modulo every prime.
Thus integrality and monicity of \(F_b\) force \(c=1\) and both factors to be monic.
Their degrees survive reduction modulo two, so their reductions must both be positive powers of \(Q\).
Both factors would then belong to \((2,A)\), giving \(F_b\in(2,A)^2\subseteq(4,A)\), contrary to (4).
This proves irreducibility over \(\mathbb Q\).

<a id="values"></a>
## Two real evaluations

Choose \(s=r\operatorname{sgn}(a_1)\).
For \(|x|\le r\) on the real axis we have
\[
 A(x)\ge 1-\frac{2r}{1-r}>\frac12,\qquad
 A(s)\ge 1+r-\frac{2r^2}{1-r}\ge1+r/2 .
\]
All summands in (1) are therefore positive at \(s\) and \(-s\).
Keeping the identity rotation at \(s\) and the rotations of order \(b\) at \(-s\) gives
\[
 F_b(s)\ge\frac{(1+r/2)^b}{b},\qquad
 F_b(-s)\ge\frac{\varphi(b)}b A((-s)^b)>\frac{8}{15}\cdot\frac12>\frac14 . \tag{5}
\]
Here \(\varphi(b)/b=(1-1/3)(1-1/5)\).
The rotations with a single cycle prevent an exponentially small value at the opposite point.

<a id="measure"></a>
## Passing from the two values to the total measure

Set \(R=1/2\), \(g(\theta)=\log|F_b(Re^{i\theta})|\) and \(d\omega=d\theta/(2\pi)\).
For \(|w|\le R\) we have \(|A(w)|\le 1+2R/(1-R)=3\).
Thus (1) gives \(g\le b\log3\).
By [Jensen's formula, including boundary zeros](../audits/literature/Hay59/Yin_U001.md#hay59-u001), \(g\) is integrable and \(F_b(0)=1\) gives
\[
 0\le\int g\,d\omega
   =\sum_{F_b(\alpha)=0,\ |\alpha|<R}\log(R/|\alpha|)
   \le m(F_b).                                                       \tag{6}
\]
The last comparison uses the same formula at radius one.

For real \(|u|<1\) the Poisson bound used in [C147 v199](Yin_C_G0147_v199.md#separation) gives
\[
 \log|F_b(Ru)|\le\int P_u(\theta)g(\theta)\,d\omega,\qquad
 P_u(\theta)=\frac{1-u^2}{1-2u\cos\theta+u^2}.
\]
Indeed, when \(F_b(Ru)\ne0\), apply Jensen's formula to \(w\mapsto F_b(R(w+u)/(1+uw))\) on the unit disk and discard the nonnegative zero contributions.
The inverse boundary map \(z\mapsto(z-u)/(1-uz)\) has angular derivative \(P_u(\theta)\) at \(z=e^{i\theta}\).
This change of variables also gives \(\int P_u\,d\omega=1\).
At a zero the inequality is automatic.

Put \(t=r/R=2r\).
The average of the two kernels at \(t,-t\) satisfies
\[
 K(\theta)=\frac{P_t(\theta)+P_{-t}(\theta)}2
     =\frac{1-t^4}{1-2t^2\cos(2\theta)+t^4}
     \ge \lambda:=\frac{1-t^2}{1+t^2}.
\]
We use (6) for the integral against the constant \(\lambda\).
The remaining kernel is nonnegative and has mass \(1-\lambda=2t^2/(1+t^2)\le8r^2\).
Consequently
\[
 \begin{aligned}
 \frac12\log\big(F_b(s)F_b(-s)\big)
 &\le \lambda\int g\,d\omega+\int(K-\lambda)g\,d\omega\\
 &\le m(F_b)+8r^2 b\log3 .
 \end{aligned}
\]
Using (5) now yields (2).
For the sign of its coefficient, \(\log(1+x)\ge x/(1+x)\) for \(x\ge0\) gives \(\tfrac12\log(1+r/2)\ge1/258\).
Also \(\log3<3/2\), so \(8r^2\log3<3/1024<1/258\).

<a id="scope"></a>
## What the test excludes

The [binary construction in S19](../strategies/Yin_S_G0019.md#binary-window) uses \(A^b+2^{b-2}C\).
The [earlier power perturbation estimate](Yin_C_G0147_v230.md#pure-powers) treats \(C=B^b\).
Here (4) even precludes \(F_b=A^b+2^{b-2}C\) with integral \(C\), since \(b\ge15\).
The number of divisor terms in (1) is \(2(k+1)\), and integrality comes from rotating the positions of words.
This differs from the [four rotations of a given record](Yin_C_G0345_v953.md#rotations), which require a shrinking input to produce a shrinking product.
The estimate uses no decomposition of the trace polynomial as in the [monic](Yin_C_G0345_v952.md#statement) or [rational](Yin_C_G0345_v953.md#trace) composition tests.

For every sequence of the indicated choices with \(k\to\infty\), (2) forces \(m(F_b)\to\infty\), regardless of the growth of \(n\).
Irreducibility rules out recovering a smaller positive measure by selecting a proper factor.
Thus this construction with growing word length fails to supply the [arbitrarily small positive measures required by G0001](../tasks/Yin_T_G0001_v1.md#completion-criteria).
The bound need not be positive for small \(b\) and gives no general exclusion for bounded word length with varying \(n\).
The unrestricted [common question](../tasks/Yin_T_G0002_v1.md#contract) remains open.

## Assessment history

### Decision word-length

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:54 |
| status | proved |
| reason | I accept the proof after R2134. The cubing test leaves a single nonzero correction at the lifted prime. The two opposite evaluations and the averaged Poisson kernel give a positive coefficient of the word length uniformly in the alphabet. The source checks below identify the elementary principles used. No conclusion for bounded word length follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C937 v1](#statement) | Integrality, irreducibility and a uniform lower bound growing with the length of the signed cyclic words. |
| argument | [Binary orbit](#orbit) | Exact order and exclusion of the cube. |
| argument | [Cyclic averaging](#averaging) | Integrality for signed weights and the reciprocal endpoints. |
| argument | [Reduction modulo four](#irreducibility) | The first correction precludes any proper monic factors. |
| argument | [Real evaluations](#values) | The two values control the product without a uniform bound below for the alphabet. |
| argument | [Poisson estimate](#measure) | The linear terms of the two kernels cancel. |
| argument | [Limits](#scope) | The construction with growing length cannot supply shrinking positive measures. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total logarithmic measure convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula with boundary zeros. |
| dependency | [C147 v230](Yin_C_G0147_v230.md#orbit) | The orbit alone without the totient condition. |
| dependency | [C857](Yin_C_G0857_v1.md#large-period-full-mask) | The underlying binary construction. |
| dependency | [C147 v199](Yin_C_G0147_v199.md#separation) | The disk estimate, with the substitution given here. |
| support | [C248](Yin_C_G0248_v1.md#family-repair) | Contrast with a count of primitive words. |
| support | [Web16](../audits/literature/Web16/readme.md#orbit-count) | Finite orbit counting. |
| support | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitivity in the factorization step. |
| support | [GMN12](../audits/literature/GMN12/readme.md#criterion) | The one-sided criterion in degree one, without a historical priority claim. |
| review | [R2134](../audits/reviews/Yin_R_G2134_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-word-length)
