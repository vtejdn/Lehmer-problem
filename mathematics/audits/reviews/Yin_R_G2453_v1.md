---
author: Yin
---

# Finite places for isometries mixing classes of roots

<a id="finding"></a>
## Independent finding

At 2026-12-28T07:42 UTC I completed the mathematical check of [C957 v8](../../claims/Yin_C_G0957_v8.md#origin) through [its limits](../../claims/Yin_C_G0957_v8.md#limits), before any assessment was appended.
The SHA-256 of the reviewed file was `035535F0FC6A2D28F27C2475C215B0C5446476C77C1B8334CF3796587AB81EBD`.
I worked for Sheng Yin as an isolated agent with no role in the development of this proof.
I received the fixed object and scope, and I reported my first findings from the argument and its mathematical inputs before consulting their assessments, earlier reviews or source inspections.
I received no development discussion, draft or author defense.

I find the argument valid for (1) through (11) and the stated consequences.
The applications retain all the normal form hypotheses of C957 v4, including a nonreal trace conjugate, full degree under every positive power and failure of trace-field linearity.
They assume \(q=2u\), \(a\ne0\), \(0<\mu\le1/10\), sufficiently large \(d\) and integral \(Q\).
In (4) and (5) the local integrality of \(Q_S\) suffices for an arbitrary matrix on a nonempty subset of classes.
The mixed bound (6) concerns every similarity satisfying the balancing inequalities on the full set.

### Height and the local error

For (1) the relative degree \(m\) makes evaluation of both reduced polynomials nonzero, and polynomial coprimality implies Laurent coprimality.
The finite part of the joint height counts a prime of ramification index \(e\) and residue degree \(f\) with \(ef\) local embeddings, each contributing the negative minimum order times \(\log p/e\).
Thus the conventions in the two height inputs agree, and interchanging the pair preserves both heights.
For \(m\ge2\) one has \(2\ell s/m\le0.034\), so the box of C904 v279 is the power basis with \(m-\ell s>\ell s\).
Outside scalar monomials the lower bound is at least
\[
  0.966\,\tfrac12\log((1+\sqrt5)/2)-(1+0.2/\log4)/32>0.18.
\]
The same contradiction works for any exponent \(k\ge m\) with \(kh(x)\le1/10\).
For a scalar monomial the difference between \(k\) and its signed exponent is positive, which would put a positive power in the base field.

The class polynomial is the norm of \(1-\alpha z\) down to the class field and its roots are units of relative degree \(n\).
Differentiation at a root \(x\) gives \(x^{-1}J(f')(x^{-1})=-x^{1-n}f'(x)/f_n\), yielding the sign and factor \(f_n\) in (2).
If both \(C,H\) are nonzero, their values and the conjugate values in the quotient are nonzero by degree.
Clearing negative powers costs at most \(4r\) in degree, admissible in (1) since \(nh(x)=\mu/q\) and every positive power has absolute degree \(d>q\).
The cases \(H=0\) and \(C=0\) follow by degree and separability.

At every embedding the entries of the selected minor are bounded by \(n\) times the class coefficient bound or by one.
The factorial in the determinant expansion fits the stated logarithmic loss.
At \(p\) integrality of all images bounds the reciprocal modulus of the chosen image by the absolute integer norm.
The \(r+1\) translates of a normalized tuple remain independent modulo the maximal ideal by multiplication in a polynomial domain.
Lifting a basis completion gives a unit determinant, so each of those columns contributes one factor of the error to the determinant bound.
Dividing its logarithm by \(r+1\) proves (3) uniformly in the finite local extension.

### Separation and the mixed determinant

The unit leading coefficient of \(Q\) follows from the isometry determinant and the unit norm of \(\alpha\).
The block factors in (4) have constant term one, so their reciprocal roots inherit integrality from the reversed polynomial.
In the expansion by columns the chosen \(B_i\) give exactly the principal minor on those indices.
After collecting the first column the remaining factors cost at most \(q\) divisions by \(n\), and each degree outside the first class gains \(e^{-\lambda}\).
The same gain holds directly for \(Q_S(w/a_1)\).
The constant term of \(E\) survives truncation and the integral factors \(f_1,wf_1'\) cannot enlarge the discarded tail.
This proves (5) by (3).

For the mixed case the product \(b_i b_{Ji}=a_i a_{Ji}-1\) permits independent balancing on each pair.
Factoring the resolvent gives the second determinant with matrix \(I+(V-I)(I-R)\).
The recursion for \(C\) determines successive coefficients using two powers of \(w\) for each factor of \(\eta\) or \(\rho\), giving the asserted weighted bound also for its inverse.
All other pairs have zero constant term in \(zB\) and weighted bound at most one, so their inverse series are bounded coefficientwise.
On the exceptional pair the determinant factors as stated.
Substituting \(x=1/w\) in the adjugate gives a nonzero matrix of determinant zero.
After subtraction, division by \(1-wx\) in the numerator costs at most \(e^{\lambda/2}\), and in the difference of the other reciprocal factors it leaves numerator \(\eta w/x\).
Thus the regular part has bound \(e^\lambda\) before averaging.
The average of \((1-wx)^{-1}\) is \(1-wf_1'/(nf_1)\).
Two selected columns from the rank one term give zero determinant, and the remaining coefficients cost at most one additional division by \(n\) beyond the \(q\) averages.
This gives (6) by truncation, using only formal coefficients on the boundary of the weighted bound.

In every strict gap used here, the two valuations have denominators at most \(q\), hence \(\lambda\ge\log p/q^2\).
As \(q\ll(\log(3d))^{212}\), even \(q^3\sqrt d\log(3d)+q\lambda+qd^{9/10}=o((r+1)\lambda)\) uniformly.
This also verifies the entry bound consequences and the large degree requirements in the contradictions below.

### Rank one

At the indicated radii the large linear factors have inverses expanded in negative powers and the small ones have inverses expanded in nonnegative powers.
Their geometric series converge in the given Laurent norm even for a radius outside the value group.
In the multiplier case the constant and negative projections give \(|c_1|_p=1\) and (7).
For nonzero \(f_j\), (8) follows by the same norm argument as for the minor.
On \(n/2\le j<n\) the loss from \(1-j/n\) is at most \(\log n\), too small for (7).
Reciprocity removes the other intermediate terms and a binomial would contradict full degree under powers.

In the mixed case one can first clear \(f_1\) in the formal identity and then invert it at the smaller radius \(s=e^{\lambda/4}\).
All weighted regular series converge there, and \(Y\) has strictly negative powers with coefficient moduli at most \(|n|_p^{-1}\).
On the exceptional block I obtain
\[
 (1-\eta w^2)h=N_{11}+\gamma N_{12}
       +(\beta N_{21}+\eta N_{22})w^2-\rho w^2 C(N_{11}+N_{22}).
\]
Substituting \(C-1=(\rho-\eta)w^2 C_*\) leaves the three scalar coefficients controlled by degrees \(0,2,4\) because \(C_*(0)=1\).
The tail estimate follows by the weighted bound on \(C_*\) and geometric expansion.
In the nonnegative projection at degree \(j\) only coefficients of \(h\) of indices at least \(j+1\) occur.
If \(M<|n|_p\), both \(h(0)\) and \(L_+(0)\) have modulus less than one, contradicting the constant term estimate.
The product \(f_1L_-\) has no negative powers by the identity and no powers of degree at least \(n\) by support.
Its norm at \(s\) is at most one, while the retained \(-h/n\) has coefficient norm \(M/|n|_p\) for \(r\ge4\).
The two relative tail bounds therefore contradict (3) without any entry bound.

### Ties and cycles

For (9) the torsion hypothesis identifies the entire largest set with the embeddings over \(H_0=\mathbb Q(a^e)\).
Disjoint class roots separate these embeddings by the coefficients of \(f_1\), so they generate \(L\) over \(H_0\).
Stabilization of the spans of successive products would already give that whole algebra.
The resulting basis has invertible embedding matrix by separability.
Before rescaling, \(F^\circ\) is the norm of \(1-a\alpha z\) to \(H_0\), and the weighted sums are invariant over that field.
Rescaling acts by invertible row and column factors, and the rank of the unscaled matrix can be tested over \(H_0\).
At \(y=1/(a\alpha)\) only the term from the first class survives among the derivative terms, and the root is simple by the torsion ratio exclusion.
When \(C=0\), relative degree and the basis property force every \(H_l\) to vanish.
Otherwise \(J\) preserves \(H_0\) since \(J(a)=1/a\), giving the reciprocal identity for the norm.
Replacing \(y\) by \(x/a\) leaves degree at most \(4r\) over \(L\), and \(tnh(x)=t\mu/q\le1/10\) gives the height contradiction.

The scaled coefficients are integral in \(L\) since the ratios are torsion, and the basis products and polynomial convolutions cost \(O(t\sqrt d\log(3d))\) in the archimedean logarithm.
The column count introduces the other factor of \(t\) in the loss for (10).
Principal minors of \(V_0-I\) are signed sums of principal minors of \(V_0\).
The vanishing condition leaves at most one derivative in the largest set per term.
The error is estimated before changing basis and \(E(0)=1\) persists, so no inverse basis bound is required.
For rank at most one the constant projection makes the sum of the indicated diagonal entries a unit and the negative projection costs \(s^{-tn}\).
Multiplication by \(F\) cancels this cost, and truncating only the polynomial on the right contradicts the error bound for (10).

On a weighted cycle only the empty and full principal minors contribute.
At generic radii near one the large class gives \(\|\prod A_i\|_s>1\), so cancellation requires equality of both product norms and dominant degrees.
Locally the degree for \(B_i\) exceeds that for \(A_i\) unless their common norm exceeds that of \(G_i\), in which case the degrees coincide.
Additivity forces coincidence everywhere, hence \(|c|_p=1\), and the unit leading coefficient gives the product constraint.
Normalized reversal replaces the classes by their inverse classes, interchanges the two columns and gives a cycle coefficient \(c^{-1}\).
Thus (5) excludes each unique extreme, using a weighted cycle of determinant \(c^{-1}\) on the reversed set.
For a maximum \(M\), the strict excess of \(A_i\) over the degree \(n\) term persists down to \(1/M\) because its degree is smaller.
Just below that radius the same comparison at a minimum \(m\) gives \(1<|n|_p^{-1}(sm)^{j_0}<|n|_p^{-1}(m/M)^{j_0}\).
For unramified \(p\) this forces \(v_p(n)\ge2j_0+1\).
Thus denominators are excluded if every cycle has length at most three, or if \(n\) is cube-free and coprime to the discriminant of \(\mathbb Q(a)\).
The bounded integral coefficients of the minimal polynomials of powers then imply torsion.
The rank consequence from C957 v4 requires the further smallness of \(\mu\).

### Evidence and limits

I checked the selected proved decisions and the relevant bindings in [R2447](Yin_R_G2447_v1.md#finding), [R2213](Yin_R_G2213_v1.md#finding), [R2214](Yin_R_G2214_v1.md#finding), [R2218](Yin_R_G2218_v1.md#finding) and [R2219](Yin_R_G2219_v1.md#finding).
The three direct Claim bodies through their final prose newlines reproduce the corresponding pre-assessment digests.
I found the source evidence adequate for these uses, including the recorded height and prime conventions, the centered Jensen formula and the conjugation in the Gram determinant.
I used the established project inputs at their checked scopes without reopening the original editions, auditing their proofs or repeating every transitive review.
The opening draft, strategy and authorization references were outside the mathematical check.

For \(ab\ne0\) the strict archimedean bounds force some denominator by the norm of \(a\).
Neither repeated maximal values in general nor unrestricted cancellation among several classes is excluded.
Isometry alone allows large denominators in the strict gap case, since multiplication on \(L\) by powers of \(a/J(a)\) preserves the metric and its first entry grows at that place.
This observation imposes no integrality on the resulting output.
The finding concerns this intermediate Claim only and makes no Task completion judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C957 v8 setting](../../claims/Yin_C_G0957_v8.md#origin) | Normal form, degree and measure range, integrality, operators and class factors. |
| [Finding](#finding) | [Power values](../../claims/Yin_C_G0957_v8.md#value) | Full relative statement (1), scalar exception, height conventions and constants. |
| [Finding](#finding) | [Local error](../../claims/Yin_C_G0957_v8.md#rank) | Injectivity (2) and (3) over every indicated finite extension. |
| [Finding](#finding) | [Separated multiplier](../../claims/Yin_C_G0957_v8.md#separation) | Local hypothesis (4), block factors, determinant expansion, truncation and (5). |
| [Finding](#finding) | [Mixed case](../../claims/Yin_C_G0957_v8.md#mixed) | Every balanced similarity, the formal resolvent and (6) with its entry consequences. |
| [Finding](#finding) | [Multiplier of rank at most one](../../claims/Yin_C_G0957_v8.md#rank-one) | Laurent projections, (7), (8) and the binomial contradiction. |
| [Finding](#finding) | [Mixed change of rank one](../../claims/Yin_C_G0957_v8.md#mixed-one) | Convergence, control of the trace coefficients, projection and relative error. |
| [Finding](#finding) | [Tied classes](../../claims/Yin_C_G0957_v8.md#ties) | Torsion ratios, vanishing minors, descent, (9), (10) and the unrestricted rank one case. |
| [Finding](#finding) | [Weighted cycles](../../claims/Yin_C_G0957_v8.md#cycles) | Products, multiplicities of both extremes, strict spread (11), divisibility and torsion consequences. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0957_v8.md#limits) | Archimedean necessity, repeated embeddings and the role of denominator control. |
| [Finding](#finding) | [C957 v4 setting](../../claims/Yin_C_G0957_v4.md#statement) | Hypotheses, class field, growth of \(q\), projection, normal form and rank. |
| [Finding](#finding) | [C957 v4 alternatives](../../claims/Yin_C_G0957_v4.md#alternatives) | Pair determinant, action of \(J\) and archimedean bounds for \(a\ne0\). |
| [Finding](#finding) | [C957 v4 estimates](../../claims/Yin_C_G0957_v4.md#estimates) | Uniform bound (3) on every image of a class coefficient. |
| [Finding](#finding) | [C957 v4 denominators](../../claims/Yin_C_G0957_v4.md#denominators) | Reciprocal class identity and full determinant (5) for any multiplier action. |
| [Finding](#finding) | [C957 v4 torsion](../../claims/Yin_C_G0957_v4.md#torsion) | Rank conclusion (4) once torsion is obtained and the measure is sufficiently small. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | Height (1), independent box and inequality (4) for a pair over an arbitrary number field. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#statement) | Bound (2) for the same height outside all scalar Laurent monomials. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, primitive polynomial degree, local weights and the torsion criterion. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Prime ideal orders, ramification, residue degree and the ideal norm. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered log modulus formula for the reversed monic shifts, including boundary zeros. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | Cauchy–Binet with conjugation in the exterior volume used by C904 v279. |
