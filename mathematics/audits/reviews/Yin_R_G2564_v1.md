---
author: Yin
---

# Independent review of the exterior root counts for integer divisors

<a id="finding"></a>
## The counts and arithmetic restrictions hold

At 2026-12-29T02:58 UTC I found the full [statement and argument of C964 v5](../../claims/Yin_C_G0964_v5.md#counts), including (1)–(11), valid for \(q=2^r,\ r\ge3\), every even \(k\ge16\), every \(1\le b\le q\) and every monic \(R\in\mathbb Z[X]\) of positive degree dividing \(F\).
I checked the working revision before assessment, with SHA-256 `46437202C49D80076E7CDE1FBE6BFFC67D6DE5E418CABCE80C8565C3E6D44710`.
I was a separate reviewing agent for Yin with no role in the development of the proof.
I formed and reported my initial findings from the fixed text and the necessary mathematical passages before consulting any assessments, prior reviews or source inspections.
I received no development discussion, author defenses or prior verdict on this proof.

### Separation and the circle count

The parameters imply \(4s\le2q(q+1)<d\), so the conventions of C964 v1 apply.
The drop in \(\exp((\log 2)/(qx))\) over consecutive positive integers up to \(q\) is at least \((\log 2)/q^3\), and adjacent roots of \(P_j\) are at least \(4/h_j\) apart.
Both bounds exceed \(2\delta\), and \(\exp((\log 2)/q^2)-\delta>1+1/(2q^2)\).
On each disk \(N\ge D/2\) gives the claimed exponential lower bound, while \(1+2^{1+h_j}\le 2^{3h_j}\) bounds each perturbing factor.
In (3), \(2\sqrt D\) and \(9q^4\) each fall below \(D/(16q^2)\) for \(D\ge q^{15}\).
The strict boundary comparison therefore preserves the single simple zero inside each disk.
Removing its central linear factor from the product leaves at least \(\delta^{qs-1}\) in modulus at the perturbed zero, proving (4) with \(D^{-2}<\delta\).

On the unit circle the numerator and denominator of the quotient are nonzero and have equal modulus.
Each ratio \(P_j(z)/(1-2z^{h_j})\) contributes \(-3h_j/(5-4\cos(h_j\theta))\) to the argument derivative and has winding number \(-h_j\).
The derivative is strictly positive after adding \(N\), so there are exactly \(N-qs=D-2qs\) distinct crossings of \(-1\) in a half-open turn.
Reciprocity supplies the interior roots, accounting for the whole degree.
Independently, \(X^D+1\) has simple roots in characteristic two because \(D\) is odd.

### Uniformity of the integer counts

At most \(2(2qs)e\) ordered discriminant factors involve a root off the circle, and each distance is at most four.
The remaining ordered logarithms thus sum to at least \(-4eqs\log 4\), even for a reducible divisor.
The logarithmic series converges absolutely for \(\rho=1-1/D\).
The diagonal contributes \(u\log D\), and the off-diagonal correction is at most \(u(u-1)/D\le e\).
This gives the asserted energy bound since \(4qs\log4+1\le7q^3\).
In (5) the subsequence of frequencies \(ha\) uses at most the full energy, and the other squared norm is at most \(h\log 2\le q^2\) since \(\rho^h\ge1/2\).
The argument includes empty sums when \(u=0\).

Multiplication by \(P_j\) on the quotient by \(R\) has integral determinant and no zero eigenvalue because \(B(\beta^q)\ne0\) at each zero of \(P_j\).
The complementary monic factor supplies an integer quotient, and reversing the resultant has sign \((-1)^{Dh_j}=1\).
These facts give both bounds in (6).
In the matching cluster the change from \(N\log|\alpha|\) to \(D(\log 2)/h_j\) costs at most \(D^{-1}+qs(\log 2)/h_j\).
The logarithm of the \(B\) product lies between zero and \(3qs\log2\), and the other \(P_i\) contribute between \(-6qs\log q\) and \(2qs\log2\) in total.
This proves (7), with room for the additional \(\log 2\) in the approximation off the circle.
An exterior root in any other cluster is at least \(\delta\) from each zero of \(P_j\), and for an interior root \(1<|P_j(\alpha)|<3\).
Thus all errors off the circle together cost at most \(24q^6\log q\).

After division by \(D(\log2)/h_j\), the deterministic terms fit the first summand of \(E_q\) since \(24/\log2+3/(q\log q)<50\).
The mean term fits the second by \(e\le D\).
At fixed \(q\), \((\log D+7q^3)/D\) decreases throughout the range.
At \(D=q^{15}\), multiplying the stated upper bound by \(q\) gives at most \(50q^{-5}+6q^{-2}<1/4\) already at \(q=8\).
Consequently \((1+j)E_q<1\) forces \(n_j=jt\) by integrality, uniformly even at \(b=q\).
Summing (4) for the exterior logarithms incurs error at most \(qs/D^2\), and each cluster contributes \(t(\log 2)/q\) to the main term of (2).

### Irreducible factors and signs

A divisor with \(t=0\) has no exterior root and its unit constant term forces every root onto the circle.
For each irreducible factor the full reduction divides \(X^D-1\) modulo two, so \(\alpha^{2D}-1\in4\mathbb Z[\alpha]\).
If \(\alpha^{2D}-1\ne0\), its absolute norm would be at least \(4^{\deg P}\) for the minimal polynomial \(P\) of \(\alpha\), whereas the circle bound gives at most \(2^{\deg P}\).
For an irreducible factor with \(t>0\), (1) gives degree greater than \(2qs\), ensuring a circle root.
Conjugation then provides an inverse root, so irreducibility and \(F(1)\ne0\) force reciprocity.
When \(e=d\), \(|t-1|\le E_q+(2q-1)/D<1\).
Additivity of \(t\) gives the unique noncyclotomic irreducible divisor in this case.
Only the two real centers in each cluster can give real roots by conjugation and disjointness.
Thus each factor with \(t=1\) uses one of just two real roots in the first cluster, and parity gives the stated alternatives in all other clusters.

At a real exterior root in cluster \(j\), exactly the \(j-1\) earlier \(P_i\) are negative among the other factors.
Since \(N\) is odd, the root equation gives the asserted sign \((-1)^{b-j}\operatorname{sgn}\alpha\) of \(P_j(\alpha)\).
For the norm, nonreal conjugate pairs contribute positively, and the number of positive real contributions has parity \(tj(j-1)/2+\eta_j\).
Inversion leaves only the possible simple root \(-1\) unpaired, accounting for \(a\).
In \(R_*(1)R_*(-1)\) each real exterior root and its inverse contribute \((\alpha^2-1)(\alpha^{-2}-1)<0\), giving the second sign in (8).
Since \(F(1)/2=(-1)^b\), \(R_*(1)=\pm1\).
Taylor expansion at one with increment \(-2\) and reciprocity give the congruence with factor \(1-e+a\equiv(-1)^{(e-a)/2}\pmod4\).
For degree \(d\), \(a=0\) and \(d/2\) is odd.

### Products, parity and rotations

Reciprocity and the even exponents give \(V_j(R)=\prod_\alpha(1-2\alpha^{qj})\) for each \(j\).
The root equation makes \(w(\alpha^{-1})=-\alpha w(\alpha)\), so the product of \((1-\alpha)w(\alpha)\) over the inverse pairs of \(R_*\) is independent of representatives and fixed by the Galois group.
It is integral because every root is a unit.
Its square is \(R_*(1)V(R_*)\), and restoring the possible factor \(X+1\) supplies \((-1)^{ab}\).
All the individual norms are odd, and expanding the product gives \(V_j(R)\equiv1-2T_{qj}(R)\pmod4\) because the higher elementary symmetric functions are integers.
Frobenius reduces \(T_{qj}\) to \(T_j\) modulo two, so the odd square determines the second sign in (9).
This includes \(R=X+1\), where the pair product is empty.

For \(m\mid q\), a collision of \(m\)-th powers would contradict \(F(\xi\alpha)=(1-\xi^{-1})B(\alpha^q)\ne0\) for a nonidentity \(q\)-th root of unity.
For \(2m\mid q\) this also excludes zero sums of distinct \(m\)-th powers, and factoring the differences of squares gives the discriminant ratio in (10).
Removing the diagonal factors in the rotated evaluations uses \(\prod_i\alpha_i=(-1)^e\).
Over \(\xi^m=-1\), the factors \((-1)^e\xi^{-e}\) multiply to one and the signs from the \(e(e-1)\) ordered pairs cancel.
The remaining product involving \(H\) is a symmetric integral polynomial in the two sets of roots, hence an integer, also when \(H=1\).
Thus \(W_m(R)^2\) divides \(V(R)^m\), giving the asserted divisibility by (9).
For (11), the \(i\)-th power map on the \(j\)-th roots of two has fibers of size \(g=\gcd(i,j)\), each repeated \(q\) times in the resultant.
The factor \(1-2^{(i+j)/g}\) therefore occurs with exponent \(qg\).
Every prime in a discriminant ratio is odd and has order of two dividing some \((i+j)/g\le2b\).

### Inputs and limits

I checked the source identification of Rouché's theorem against Sha23, Corollary 7.44, and verified the polynomial homotopy locally.
I used Smy08 only for the total measure convention and root product.
I reused the recorded source inspections without reopening either original.
The C877 comparison concerns averaging a logarithmic test, and the C390 comparison concerns the ordered discriminant and regularized series.
The present estimates are derived locally without any Gaussian orbit, Salem hypothesis or external discrepancy bound.
I checked the prior findings only at the cited interfaces and did not re-audit the other conclusions of those works or verify the development history.
These necessary conditions neither establish the existence of an integer divisor of degree \(d\) nor decide Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0964_v5.md#origin) | Separate norms, prior methods and the extension in the range of parameters. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0964_v5.md#counts) | All stated parameters and monic integral divisors of positive degree, (1)–(2) and the degree and multiplicity conclusions. |
| [Finding](#finding) | [Geometry](../../claims/Yin_C_G0964_v5.md#geometry) | Disjoint disks, (3)–(4), winding, reciprocity and all multiplicities. |
| [Finding](#finding) | [Means](../../claims/Yin_C_G0964_v5.md#means) | Ordered discriminant, regularization, diagonal terms, subsequence weights and (5). |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0964_v5.md#norms) | Each integer norm, (6)–(7), uniform error, integer counts and total measure. |
| [Finding](#finding) | [Real roots](../../claims/Yin_C_G0964_v5.md#real) | Irreducible factors, degree \(d\), real roots in every cluster, both signs in (8) and the two congruences. |
| [Finding](#finding) | [Squares](../../claims/Yin_C_G0964_v5.md#squares) | Integral inverse-pair product, possible root at minus one, oddness and both signs in (9). |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0964_v5.md#rotations) | Distinct powers for \(m\mid q\), both parts of (10) for \(2m\mid q\), (11) and prime support. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0964_v1.md#statement) | Parameter compatibility, degree, reversal and polynomial notation. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0964_v1.md#lift) | Monicity, reciprocity, unit constant term and simple reduction only. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0964_v1.md#torsion) | Full reduction at \(L=D\) and the norm contradiction for a factor on the circle. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0964_v1.md#upper) | Norm of the whole product and applicability to each separate multiplier. |
| [Finding](#finding) | [Period argument](../../claims/Yin_C_G0345_v874.md#norm) | Squaring the full congruence in characteristic two and the resulting norm bound. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G0877_v1.md#singular-test) | Comparison of a logarithmic mean with a norm only. |
| [Finding](#finding) | [Fourier series](../../claims/Yin_C_G0390_v1.md#argument) | Sections 1–2 on ordered distances and regularization, adapted to a general divisor. |
| [Finding](#finding) | [Measure convention](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and the distinction from a solution for unrestricted integer polynomials. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Recorded root product and natural logarithms on pp. 322–323. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Attribution of the strict disk comparison with multiplicities, Corollary 7.44 on pp. 83–84. |
| [Finding](#finding) | [Construction review](Yin_R_G2560_v1.md#finding) | Prior coverage of the reduction, norm and determinant in C964 v1. |
| [Finding](#finding) | [Localization review](Yin_R_G1102_v1.md#whole-proof) | Scope of the earlier logarithmic test only. |
| [Finding](#finding) | [Energy review](Yin_R_G0604_v1.md#g393v1-whole-isolated-powered-salem-finding) | Scope of the earlier ordered discriminant and Fourier argument only. |
