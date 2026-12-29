---
author: Yin
---

# Splitting a strict degree record by a matrix unitary on the circle

On 29 December 2026 UTC in draft D169 I investigated this question for Sheng Yin as a strategy delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
Can a matrix substitution preserve a known total logarithmic measure yet split it into enough integral factors to force a smaller positive measure?

<a id="window"></a>
## Allowing more degree for a competitor

Write \(u_d\) for the least positive total logarithmic measure through degree \(d\), and take [strict records as in C933 v35](Yin_C_G0933_v35.md#records).
If the gap fails, there is a sequence of strict records \(P\) of degrees \(d\to\infty\), with \(\mu=m(P)=u_d\to0\), such that simultaneously for all integers \(E\ge d\),
\[
                u_E\ \ge\ \mu\left(\frac{\log(3d)}{\log(3E)}\right)^4.       \tag{1}
\]
Indeed [Amoroso and David, Theorem 1.6](../audits/literature/AD99/Yin_U001.md#ad99-u001) in rank one has exponent three.
Applied to a nonzero nontorsion root of a minimizing irreducible factor of degree \(j\le n\), it gives \(u_n\gg(\log(3n))^{-3}\) once \(u_n<\log 2\).
Thus \(u_n\log^4(3n)\) tends to infinity.
For each sufficiently large strict record degree \(N\), take a minimizer \(d\) of this product over \(n\ge N\).
If \(d>N\), comparison with \(d-1\) forces \(u_d<u_{d-1}\).
Taking \(N\to\infty\) gives (1).
In particular \(u_E/\mu\to1\) uniformly through \(d\le E\le d\exp(o(\log d))\) for any prescribed nonnegative error function in the exponent.

The proposed test was to form \(D(z)=\det P(A(z))\) for an \(r\)-by-\(r\) matrix \(A\) over \(\mathbb Q[z,z^{-1}]\) unitary on the circle.
Suppose \(D\) is integral and \(m(D)=r\mu\).
If \(D\) has at least \((1+\delta)r\) irreducible factors of positive measure counting multiplicities, each of degree at most \(d^{1+o(1)}\) after removing monomials, (1) gives a contradiction for fixed \(\delta>0\).
Here \(r\) may grow.
The determinant would give one construction from the original polynomial, independent of [the three rational lines in S54](Yin_C_G0345_v1036.md#statement), [control of odd orders](../strategies/Yin_S_G0055.md#odd) and [the rank of simultaneous identities](Yin_C_G0969_v1.md#rank).
In [the scalar pullback](Yin_C_G0345_v920.md#selection) a rational map determines the source root from its preimage.
A matrix may have several distinct eigenvalues at a given point.
The [isometry in S39](../strategies/Yin_S_G0039.md#endpoints) acts in the original field and targets degree at most \(d\).
Here the output may have much larger degree and initially there is no restriction on its splitting field as in [the radical tower test in S46](../strategies/Yin_S_G0046.md#classes).
The input alone supplies the determinant, without the [second polynomial of controlled joint height in S48](../strategies/Yin_S_G0048.md#comparison).

<a id="signs"></a>
## How one root determines another

Fix any monic irreducible unit polynomial \(P\) that is a strict record, with \(0<\mu<\log2\).
Such polynomials suffice by the [record reduction](Yin_C_G0933_v35.md#records).
Let \(s(x)=\operatorname{sgn}\log|x|\) for \(x\ne0\).
Partition the roots of \(P\) by equality of the vectors \((s(\sigma x))_\sigma\) over the Galois group of a splitting field.
Every class is a singleton.
Indeed the group permutes the classes transitively.
The polynomial having one root \(\prod_{x\in B}x\) for each class \(B\), keeping repetitions, is monic integral by invariance and integrality.
At the identity embedding the logarithms in each product have the same sign, so its total logarithmic measure is exactly \(\mu\).
A nonsingleton class contradicts strictness in smaller degree.

Suppose \(y\ne0\) is algebraic and for a root \(x\) of \(P\) and a fixed \(\epsilon\in\{1,-1\}\) one has
\[
               s(\sigma y)=\epsilon s(\sigma x)
               \quad\text{for every common embedding }\sigma.             \tag{2}
\]
In a common normal closure, if \(\tau\) fixes \(y\), applying (2) to \(\sigma\tau\) and \(\sigma\) gives \(s(\sigma\tau x)=s(\sigma x)\) for every \(\sigma\).
The singleton property forces \(\tau x=x\).
Thus \(K=\mathbb Q(x)\subseteq H=\mathbb Q(y)\).
Write \(m(y)\) for the measure of the [primitive integer minimum](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
If \(m(y)<\mu\), its nonzero leading and constant coefficients have absolute value one, so \(y\) is a unit.
The unit \(v=N_{H/K}y\) has degree at most \(d\).
Above each embedding of \(K\) all terms in the logarithm of the norm have the same sign, so
\[
                [K:\mathbb Q(v)]m(v)=m(y)>0.
\]
Positivity follows from (2) since \(x\) has conjugates on both sides of the circle.
This contradicts minimality through degree \(d\), proving \(m(y)\ge\mu\) without any degree restriction on \(y\).
This argument uses signs where [the power descent](Yin_C_G0933_v35.md#records) uses equal moduli.

<a id="matrix"></a>
## Laurent substitutions with uniform eigenvalue distribution

Set \(F(T,z)=\det(TI-A(z))\).
Suppose that choosing \(z\) uniformly on the circle and then one of the \(r\) eigenvalues uniformly with multiplicity gives the uniform distribution on the circle.
This includes every polynomial matrix as above with \(A(0)=0\).
Indeed the positive Fourier moments are the circle means of \(\operatorname{tr} A(z)^k/r\), equal to zero by the constant coefficient, and the negative moments are their conjugates.
Trigonometric polynomial approximation gives the asserted equality of probability measures.
By [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including its integrable boundary case, for every complex \(t\)
\[
                     m_z F(t,z)=r\log^+|t|,\qquad m(D)=r\mu.               \tag{3}
\]
The second identity follows by multiplying \(F(x,z)\) over the roots of \(P\) up to sign.

Every nonzero root \(y\) of \(D\) satisfies (2) for some root \(x\) of \(P\).
To see this, take a real transcendental \(0<t_0<1\) and clear the smallest power of \(z\) from \(F(t_0,z)\).
There is no circle zero, by unitarity.
Its leading coefficient times the product of all exterior roots is real by conjugation and has modulus one by (3), hence is \(1\) or \(-1\).
The Galois group over \(\mathbb Q(t_0)\) therefore preserves that product.
The multiset of exterior roots is the unique submultiset maximizing the modulus of its product, since none of the factors has modulus one.
Thus each irreducible factor over \(\mathbb Q(t_0)\) has all roots on one side of the circle.

Consider a rational irreducible Laurent factor \(B(T,z)\) of \(F\) depending on \(z\) after monomial removal.
It depends on \(T\) since \(F\) is monic in \(T\).
After shifting to a polynomial in \(z\) with nonzero constant coefficient in \(\mathbb Q[T]\), it remains irreducible over \(\mathbb Q(T)\) by primitivity, hence over \(\mathbb Q(t_0)\) upon specialization.
The number of roots of \(B(t,z)\) inside the circle is constant on \(|t|<1\), by [Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) on the unit disk applied to sufficiently close parameter values.
Indeed the minimum modulus on the boundary is positive by unitarity, so it exceeds the supremum of the perturbation there for sufficiently small changes of \(t\).
No such specialization is identically zero by primitivity.
Since the degree in \(z\) is maximal at \(t_0\), all finite nonzero roots stay on the same side throughout this disk.

Each \(B\) is associated to \(B(1/T,1/z)\) in the Laurent ring.
In fact, for generic circle values of \(z\), every root \(T\) of \(B(T,z)\) lies on the circle by unitarity and gives a common zero of the two Laurent polynomials by complex conjugation.
If the factors were coprime over \(\mathbb Q(z)\) in \(T\), clearing denominators in a Bézout identity would permit only finitely many such \(z\).
Both factors are irreducible in the Laurent ring, proving association.
It follows that for \(|t|>1\) the nonzero roots lie on the opposite side.
At \(|t|=1\) any nonzero root off the circle would persist for \(t\) on both sides by Rouché on a small disk around that root, which is impossible.

There is no factor depending only on \(T\), since a fixed eigenvalue would give an atom.
Now take \(B(x,y)=0\) above a root of \(D\).
The side rule for \(B\) applies to every conjugate pair and gives (2).
Thus every nonzero root has \(m(y)\ge\mu\), even when \(D\) has denominators.
If \(D\) is integral, (3) allows at most \(r\) nonmonomial irreducible factors with multiplicity.
This is sharp for \(A(z)=zI\).
Neither unbounded matrix size nor a longer Laurent support rescues this construction.

<a id="finite"></a>
## Can a denominator disappear in the determinant?

For comparison, [C65](Yin_C_G0065_v1.md#statement) tests integrality in the original order under support restrictions, and [C430](Yin_C_G0430_v1.md#statement) tests prescribed unit residues of a particular quartic.
Retain the Laurent matrix and uniform distribution hypotheses, and require only \(D\in\mathbb Z[z,z^{-1}]\) for integrality.
Let \(q\) be the least positive denominator of the coefficients of \(F\).
If \(q=1\), then \(F\) has zero two-variable logarithmic measure by integrating first in \(T\), since for each circle value of \(z\) it is monic with all roots on the circle.
One can subtract the logarithm from an upper bound and apply Tonelli.
By [Boyd, §5, p. 459, as inspected in C917 v36](Yin_C_G0917_v36.md#half-plane), \(F\) is up to a Laurent unit a product of cyclotomic polynomials in monomials.
In particular every component in the torus has an equation \(T^a z^b=\xi\) with \(\xi\) torsion and \(a,b\ne0\), since there is no factor in just one variable.
This describes eigenvalues and does not require the entries of \(A\) to be integral.

Suppose \(q>1\) and \(p^h\Vert q\).
Use \(v_p(p)=1\) and extend the valuation to a splitting field.
Every \(F(x,z)\) for \(P(x)=0\) has Gauss norm at least one.
For a polynomial \(A\) with \(A(0)=0\), this follows from the unit constant term \(x^r\).
In general, factor \(F\) as a rational scalar times a power of \(z\) times the polynomial factors \(B\) above, keeping repetitions.
For each factor take its leading coefficient in \(z\) if its roots at \(t_0\) are interior, and its constant coefficient in \(z\) if they are exterior.
Multiplying all selected coefficients and the scalar gives a polynomial in \(T\) over \(\mathbb Q\) whose absolute value at \(t_0\) equals \(\exp m_z F(t_0,z)=1\) by the root formula.
It is identically \(1\) or \(-1\) since \(t_0\) is real transcendental.
Evaluating at \(x\) and bounding each selected coefficient by the Gauss norm of its factor proves the assertion by [Gauss norm multiplicativity](Yin_C_G0345_v919.md#content).
These norms over all \(x\) multiply to the Gauss norm of \(D\), which is at most one.
Thus each \(F(x,z)\) has Gauss norm one and is coefficientwise integral at \(p\).
It follows that \(\overline{p^h F}(T,z)\) is nonzero and vanishes identically in \(z\) at each distinct residue \(\bar x\).

Extend the Gauss norm on \(\mathbb Q_p(z)\) to an algebraic closure.
Some eigenvalues \(\lambda_j\) must have norm greater than one, since \(F\) has a coefficient of norm \(p^h\).
In the product \(F(x,z)=\prod_j(x-\lambda_j)\), the factors with \(|\lambda_j|_p>1\) have that same greater norm and those with \(|\lambda_j|_p<1\) have norm one.
For each \(x\) some unit eigenvalue must therefore have residue \(\bar x\).
Indeed the total positive valuation of the differences with unit eigenvalues equals \(h\) for each \(x\), by applying Gauss multiplicativity also in \(T\) to \(F\).

The constant term of \(F\) in \(T\) is a signed power of \(z\), since the Laurent polynomial identity \(A(z)A(1/z)^{\mathsf T}=I\) makes \(\det A\) a Laurent unit of modulus one on the circle.
Subtract this term and \(T^r\) from \(F\).
Some coefficient in \(z\) of the remainder, multiplied by \(p^h\) and divided by \(T\), is a polynomial \(f(T)\) of degree at most \(r-2\) with integral \(p\)-adic coefficients and Gauss norm one.
For each root \(x\) of \(P\) we have \(v_p(f(x))\ge h\).
Write \(W(T)\) for the monic product over all roots of \(f\) of norm at most one with multiplicities.
The discarded linear factors, together with the leading coefficient, have product of norm one at every unit by the Gauss norm of \(f\).
Hence \(v_p(W(x))\ge h\) and \(1\le k=\deg W\le r-2\).

Replace the columns \(T^i\), \(0\le i<d\), in the Vandermonde evaluation matrix on the roots of \(P\) by the evaluations of
\[
                    T^{i\bmod k}W(T)^{\lfloor i/k\rfloor}.
\]
The determinant is unchanged because each replacement is monic of degree \(i\).
Taking valuations column by column and squaring gives
\[
          v_p(\operatorname{disc}P)\ \ge\
             2h\sum_{i=0}^{d-1}\left\lfloor i/k\right\rfloor
             \ \ge\ h(d^2/k-d).
\]
The last inequality follows by writing \(d=ak+b\), \(0\le b<k\), for which the difference after dividing by \(h\) is \(b(1-b/k)\).
Summing over \(p\mid q\) and bounding each original Vandermonde row by \(\sqrt d\max(1,|x|)^{d-1}\) yields
\[
           (d^2/(r-2)-d)\log q
             \le \log|\operatorname{disc}P|
             \le d\log d+2(d-1)\mu.
\]
Thus any nonintegral characteristic polynomial concealed by an integral \(D\) requires \(r\gg d/\log(3d)\).
The argument does not assert existence above this threshold.

<a id="scope"></a>
## Consequence for the choice of a route

The obstruction is the matching of signs in every embedding, including the neutral conjugates.
Testing larger matrices in this class cannot yield descent, even if the finite place obstruction disappears.
The sign argument already works if \(m_z F(t_0,z)=0\) for a single real transcendental \(t_0\) in the disk and there are no constant eigenvalues.
The total cost in (3) used the full distribution assumption.
An estimate only for \(\sum_{P(x)=0}m_zF(x,z)\) need not supply that assumption by the argument here.
I would reconsider the construction for a specific substitution with both interior and exterior preimages on the same rational irreducible component over some interior value, with control of the primitive integral cost on the actual orbit and a reason for enough factors to violate (1).
No such substitution or sequence of small positive measures has been established.

## Assessment history

### Decision splitting

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:45 |
| status | proved |
| reason | I accept the record selection, the sign criterion and the matrix obstruction. At a real transcendental parameter the maximizing submultiset is preserved, imposing a single choice of side on each irreducible component. This supplies both the field containment for descent and the coefficient bound needed at each finite place. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [C970 v1, degree window](#window) | Conditional sequence, all later degrees, uniform cutoff and proposed contradiction. |
| argument | [C970 v1, signs](#signs) | Every strict record unit below the threshold and every algebraic nonzero partner satisfying (2). |
| statement | [C970 v1, matrix](#matrix) | All distribution and factor assertions, the degree window, the sign criterion, the finite place obstruction and the sharp count. |
| argument | [C970 v1, finite places](#finite) | Both denominator cases, residue and valuation assertions, discriminant and size bounds. |
| argument | [C970 v1, scope](#scope) | Single-parameter sign hypothesis and limits of the obstruction. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Attainment, strict record reduction and comparison with equal-modulus descent. |
| dependency | [AD99](../audits/literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 in rank one with the degree normalization. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive integer minimum, root product and total logarithmic measure. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary integrability. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary perturbation and multiplicities on both kinds of disks. |
| dependency | [C917 v36](Yin_C_G0917_v36.md#half-plane) | Boyd's integral measure-one characterization and Laurent shift only. |
| dependency | [C345 v919](Yin_C_G0345_v919.md#content) | Gauss multiplicativity by reduction over a residue field. |
| dependency | [C345 v1036](Yin_C_G0345_v1036.md#statement) | Comparison with three rational lines in a pencil. |
| dependency | [C969 v1](Yin_C_G0969_v1.md#rank) | Comparison with coefficient rank under simultaneous divisibility conditions. |
| dependency | [C345 v920](Yin_C_G0345_v920.md#selection) | A scalar preimage determines its image. |
| dependency | [C147 v290](Yin_C_G0147_v290.md#partners) | Joint height in that comparison only. |
| dependency | [C65 v1](Yin_C_G0065_v1.md#statement) | Original order and row width assumptions only. |
| dependency | [C430 v1](Yin_C_G0430_v1.md#statement) | Prescribed unit residues in the quartic example only. |
| review | [R2628](../audits/reviews/Yin_R_G2628_v1.md#finding) | Isolated independent review including the distribution, the reciprocal components, the prime denominators and the direct and comparison inputs. |

## Current assessment

[Selected decision](#decision-splitting)
