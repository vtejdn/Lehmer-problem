---
author: Yin
---

# Review of the denominator of a quadratic predictor

At 2026-12-10T14:07 UTC the reviewer examined all three sections submitted for G0912 physical version 10, including the earlier interpolation estimate and the variational formula cited for comparison.
The reviewer took no part in developing these assertions and received the submitted argument for independent examination.

<a id="finding"></a>
## The infimum, the support threshold and the precision bound

The real and rational infima agree, and both denominator bounds follow for a polynomial predictor normalized by its actual constant coefficient.
The precision assertion compares with the real optimum for the indicated Salem input.

Jensen and the constant coefficient one give the lower bound \(E(Q)\ge e^{2h\mu}\).
Reflecting each parameter outside the disk in the constant-one product for \(P\) leaves a real polynomial \(O\) since conjugate parameters are reflected together.
On the boundary the removed modulus is exactly \(e^\mu\).
For \(0<u<1\) the reciprocal of \(O(uz)^h\) is analytic in a disk of radius greater than one, so the Taylor truncations converge uniformly on the closed unit disk with the constant term unchanged.
Each ratio \(|1-wz|/|1-uwz|\) is at most two by the triangle inequality and \((1-u)|wz|\le1-u|wz|\).
Thus the finite product converges with a dominating constant for the fixed \(P,h\), even with roots of \(O\) on the boundary.
Approximation of the finitely many nonconstant real coefficients by rationals preserves the energy in the limit.
This gives an infimum without an assertion of attainment by a polynomial.

For \(H=DP^hQ\), the identity \(D^2(E(Q)-1)=\sum_{n\ge1}H_n^2\) uses \(H(0)=D\).
At the interior reciprocal of an exterior house root, the vanishing gives \(DR\le\sum_{n\ge1}|H_n|\le\sum_{n\ge1}H_n^2\) by integrality.
Rounding therefore gives the ceiling, with no least-denominator hypothesis.
The support bound below supplies at least \(2h\) nonconstant terms.
At \(D=1\), integer energy \(2h+1\) would force the support threshold with every coefficient of modulus one, which the positive-root test excludes.

For the support calculation the two distinct roots on a single ray have radii \(r,r^{-1}\), obtained by conjugation and inversion, with \(r>1\).
Removing a Laurent monomial does not affect their multiplicities.
After rotation a nonzero real or imaginary part of the coefficients gives a real polynomial with both prescribed positive roots of order at least \(h\).
Descartes' rule counts multiplicities, forcing at least \(2h+1\) terms.
At equality, deletion of any column of the real matrix of the two sets of derivative constraints leaves an injective square matrix by the same argument.
Thus the rotated complex coefficient vector is a single complex scalar times a real vector whose entries must alternate in sign.
For real original coefficients this forces \(e^{i(m_j-m_1)\theta}\in\{1,-1\}\) and hence \(e^{ig\theta}\in\{1,-1\}\).
The conclusion applies to each exterior conjugate and to its reciprocal partner.
In \(H=X^{m_1}H_0(X^g)\), every nonzero powered root retains multiplicity at least \(h\) in \(H_0\) since \(X\mapsto X^g\) has nonzero derivative at the original root.
Both signs of real exterior conjugates would force alternating coefficient signs for each of \(H_0(X),H_0(-X)\), hence equal parity of every exponent of \(H_0\), contrary to gcd one.
Two distinct exterior radii of the remaining sign would give four distinct positive roots after changing its sign argument, exceeding the same Descartes bound.
Extending embeddings gives precisely one exterior conjugate and its interior inverse for the powered algebraic unit, up to sign, with any remaining conjugates on the circle.
In the rational-coefficient case the earlier degree result has parameter \(2h+1-h-1=h\), giving the stated binomial coefficient.
Finally, at the equality threshold unit-modulus coefficients become an odd alternating list of real unit coefficients after a common scaling.
Pairing successive powers from the low end for \(x<1\) and from the high end for \(x>1\) gives strict positivity after the possible change of overall sign.
At one the alternating sum is one.
This contradicts its positive roots.

For \(h=1\) the one-zero constraint is continuous on square-summable coefficient tails since \(0<|\beta|<1\).
Its least-norm vector has entries \(-\bar\beta^n/\sum_{k\ge1}|\beta|^{2k}\); this vector satisfies the constraint even for complex \(\beta\).
The excess in squared norm is exactly the squared distance to this vector by orthogonality.
Its \(n\)-th modulus is \(2\sinh(b)e^{-b(n-1)}\), and \(D|[z^n]PQ|\) is an integer.
The reverse triangle inequality therefore gives the claimed sum of squared distances to integers.
Choosing the real reciprocal of the Salem root makes \(b=\mu\), the full reflected-factor optimum already verified above.

For \(b\le1/16,\delta\le1\), \(e^{2b}+\delta b-1\le4b\).
The house inequality consequently gives \(Db\ge e^b/4\) and \(A=2D\sinh b>1/2\).
On the geometric mesh \(Ae^{-bj}\), \(j\ge0\), an interval \([u,v]\subset(0,A]\) receives at least \(\log(v/u)/b-1\) points.
The first interval \([1/4,1/2]\) gives order \(1/b\) squared distance.
For \(1\le m\le\min(A/2,1/(16b))\) the intervals \([m+1/4,m+3/4]\) are disjoint and lie below \(A\).
Their logarithmic lengths are at least \(1/(4m)\), and the loss of one grid point leaves at least a constant times \(1/(bm)\).
All these mesh points have distance at least \(1/4\) from the integers.
The harmonic sum gives the logarithmic factor, with the first interval covering a bounded or empty set of positive \(m\); \(A\asymp Db\) uniformly here.
Combining with the assumed excess at most \(\delta b\) gives the full inequality, including \(D\gg(b\sqrt\delta)^{-1}\).
This argument imposes a necessary cost on an obtained approximation and does not require a universal upper bound on \(D\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Real and integral prediction](../../claims/Yin_C_G0912_v10.md#prediction) | Reflected factors, real and rational infimum, Parseval normalization, house bound and its stated consequences. |
| [Finding](#finding) | [Support at the threshold](../../claims/Yin_C_G0912_v10.md#critical) | Descartes with multiplicities, rank, phase and parity, powered conjugate classification and the unit-coefficient exclusion. |
| [Finding](#finding) | [Precision above the single-root optimum](../../claims/Yin_C_G0912_v10.md#precision) | Complex projection, discrete coefficient error, geometric interval count, logarithmic gain and denominator scaling. |
| [Finding](#finding) | [Rational interpolation bound](../../claims/Yin_C_G0903_v2.md#statement) | Applicability to a rational Laurent multiple with \(2h+1\) terms and two reciprocal zeros of multiplicity \(h\). |
| [Finding](#finding) | [Coefficient-length variational comparison](../../claims/Yin_C_G0912_v3.md#coefficient-test) | Different normalization by the unrestricted integer multiplier constant and its distinct coefficient functional. |
