---
author: Yin
---

# Independent review of the upper bound for a scaled slope with variable bidegree

## Finding

I found the full argument of [C944 v27](../../claims/Yin_C_G0944_v27.md#statement) sufficient for (1), (2), the prescribed divisor and the stated asymptotic saving, with the external inputs at the scope described below.
I reviewed this intermediate estimate for Sheng Yin at 2026-12-28T04:28 UTC as an isolated Codex agent with no role in its development.
I checked the mathematical text preceding the assessment history in the file with SHA-256 `70D47915EAAF483D5592F85630E416DDBD3A8711F4408FE17EA81A55C3207FC9`.
I formed my initial findings from that text and the necessary mathematical inputs, including the extracted statement of BB13, before consulting the decisions, the self-review in R2424 and previous independent findings.
I received no development discussion or defense of the proof.
This review makes no Task completion assessment.

### Degree and local orders

The conjugates of one normalized geometric factor account for the whole equation by rational irreducibility.
Their common support has affine rank two, since a line containing it would give a parallel line for the product.
On each component the derivative in \(Y\) survives after division by the other factors.
A constant slope would make the nonzero linear form with coefficients \(j,q-Z\) constant on the support.
This excludes constant slopes even when the curve has several geometric components.

In the eliminant for \(X\) the formal degrees \(n,n\) give degrees at most \(2nb,n\) in \(X,Z\).
The \(X\)-coordinate of a generic pair is transcendental over \(\mathbb Q\), so the specialized \(F\) still has degree \(n\) in \(Y\).
For \(k\) pairs above this coordinate the \(k\) evaluations are linearly independent by interpolation.
They annihilate the image of the Sylvester map, forcing at least \(k\) powers of the corresponding linear factor in its determinant.
This counts all \(s\) embeddings with \(s\le2b^2\).
Both coordinate determinants have logarithmic coefficient length \(O(bL)\), since \(b<q\).
Gauss's lemma gives integral cofactors, and the substitution in (3) separates monomials in every factor with resulting degrees \(O(b^3)\).
Multiplicativity of measure and the binomial coefficient bound give (3).

The analytic labeling in v17 applies to each separable projection, and \(s!\) kills both permutations.
Successive substitution into the monic equations after clearing poles gives algebraic coefficients.
Every projected root extends to a pair, and a stabilizer of order \(M/e\) restricts both series to powers of \(w^{M/e}\).
The logarithmic differential holds in the field of series even at a singular center.
A nonzero order vector would be a nonzero multiple of \((j,q)\), giving a unique extremal term because \(q>b\) and \(\gcd(j,q)=1\).
Thus all roots have order zero.
The factorization over the series then forces both end coefficients of each projection at zero to be nonzero, since a common factor \(Z\) is excluded.
A constant coordinate root would give a rational polynomial factor in that coordinate alone.
Consequently \(P(u^e,a)\ne0\) gives \(r\le eb\), and the first logarithmic derivative gives the coefficient \(r\lambda/(e+r)\).
Summing \(e+r\) uses \(\sum e=s\).
Coefficient conjugation permutes all \(s\) pairs, bounding each center degree by \(s\) and fixing the product of the \(s\) leading coefficients, including all rotations.

### Uniform radii and specialization

I checked BB13 against the text and rendered journal pages 167–168.
After normalization and substitution the equation is monic at zero and its resultant is nonzero.
The ratios to the first nonzero resultant coefficient are unchanged up to reindexing.
The determinant defining the resultant has size at most \(2s\) and entry lengths at most \((b+1)s\|P\|_\infty\), giving logarithmic size \(O(b^5L)\).
At finite places the normalization denominators cost at most \((s+1)\log |a_{\rm top}(0)|+\log|\gamma|\) in total for each projection with leading coefficient \(a_{\rm top}(Z)\).
For \(p\le s\) the extra power of \(p\) dominates \(np\) whenever the dependent degree \(n\) requires it in (4.5).
Its logarithm is at most \(2\log p+\log s\).
The reversed equations and the leading polynomials use only additional denominators of logarithmic size \(O(b^3L)\).
The archimedean factors of Corollary 4.6 also fit (5).
This use of the corollary is at statement scope.

For the complex circle in v27 the powered quotient has modulus at most \(((1+1/(8q))/(1-1/(8q)))^q<2\).
Cauchy's bound \(2(16qU_\infty^3)^k\le U_\infty^{6k}\) holds for every \(k\ge1\).
At finite places the integer powers, including the negative one, have integral binomial coefficients.
The rational product \(\Pi\ne0\) controls every inverse leading term by bounding the other factors.
The product formula costs at most another \(sH_*\sum_v\log W_v\) for the inverse of \(\Pi\), so the costs for \(V_v,T_v\) are \(O(b^{10}L)\) and for \(R_v\) are \(O(b^{12}L)\) after summation of their logarithms.
The finite factors are integer prime powers, and rounding at infinity costs at most \(\log 2\).
To see explicitly the asserted dependence of \(N\), use \(b_0=\max(2,\deg_X F,\deg_Y F)\) in the construction and enlarge the upper bounds to \(b\ge b_0\).
Both \(W\) and the polynomial factors on the right increase with \(b\).

For \(e\le2b^2\) the strict slope cutoff gives \(|u|_v<T_v^{-1}\).
At a finite place the divided difference tail relative to the first term is bounded termwise by \(V_vW_v^{h_0}(W_v\rho)^k\), below one from \(k=1\) and decreasing geometrically even for \(T_v=1\).
At infinity \(2\le W_\infty^{1/2}\) and \(3(h_0+k)/2\le2H_*k\) for \(k\ge1\) since \(H_*\ge24\).
This gives the stated majorant \(W_\infty^{-4k}\).
The divided difference of a constant vanishes, so there are at most \(h_0\) distinct parameters for each value.
The same estimates without the combinatorial factor give nonvanishing, and \(h_0-e\ge1\) gives the strict upper bounds in (6).

Inverting the two leading polynomials makes every conjugate coordinate integral.
The norm coefficients are rational functions integral over this localization of a polynomial ring in one variable, hence belong to it.
The normalized leading polynomials have tails of modulus less than one on the indicated disks by the geometric series bound.
Thus both the identity modulo \(F\) and the convergent product can be evaluated at the same nonzero slope since \(A(x,y)\ne0\).
After substitution the product vanishes in a polynomial ring in \(I\) over a field.
One factor vanishes identically, matching both coordinates even at repeated specialized roots.
Rotation transfers that pair to the chosen representative without any degree condition on \(z\).

### The different, phase orbits and the final bound

Subtracting \(d\log B\) at the finite places gives the claimed inequality by \((a+u)_+-a\le u_+\) for \(a\ge0\).
A positive fractional valuation below one can contribute only at primes away from \(J\).
The \(e'f'\) embeddings at its prime in \(K\) cost at most \(f'(e'-1)\log p\), covered by the different there, including wild ramification.
Every other positive summand lies strictly inside the disk because \(R_p\mid J\) and \(J/B\le1/R_\infty\).
At infinity \(|H|<|\tau z|/4<1/4\) gives \(|H/(1+H)|<|\tau z|/3\), and at finite places \(|1+H|_p=1\).
An exact equality of the center value and the phase is excluded by (6).

Each parameter determines the restriction of \(\tau\) to \(\mathbb Q(x,y)\), hence admits at most \(m\) extensions.
The phase action is free since each conjugate generates the same cyclotomic field.
For a fixed phase orbit the embeddings over one prime of \(E\) number at most \(e'f'\) for the local data of that field.
The order \(k\) of the difference satisfies \(k/e'>v_p(\tau z)\ge1\), so the cost per prime is at most \(2mh_0(k-1)\log\mathrm N\mathfrak p\).
The complex terms are bounded by the negative logarithmic parts, counting both embeddings of a complex pair.
The height of the reciprocal therefore gives (7), with the sum of field degrees per branch equal to \(t[\mathbb Q(a,c):\mathbb Q]\) before exclusions.
This includes the single phase when \(\omega=1\).

At \(Z=0\) the finite root bounds cost at most \(\log |a_{\rm top}(0)|\) in the absolute height, and the bound at infinity costs at most \(\log(2\|P\|_\infty/|a_{\rm top}(0)|)\).
Thus both center heights are \(O(b^3L)\).
The product formula bounds the support by twice their sum.
In the product basis each phase power has modulus one and the exponents on the center coordinates are at most \(s-1\).
The embedding determinant estimate, using the fractional ideal generated by the basis at finite places, gives \(\delta_E\le\log n_E+2(s-1)(h(a)+h(c))\).
Thus ND26 contributes \(O(b^5L(q/R+(RW)^{C_*}))\) per unit of weight, retaining \(R^{C_*}\) on the discriminant term.
For the chosen integer \(R\), \(q/R\le Wq^{1-\epsilon}\) and \(RW\le4W+q^\epsilon\), including the case \(R=4\).
The weight is at most \((b+1)s^2t\), yielding (2) with absolute constants.
The prescribed \(J,B\) satisfy both scale conditions.
After division by \(L\) the two errors in the stated limit are \(O(d^{10\lambda-\epsilon+o(1)}+d^{10\lambda-1+o(1)})\).
The strict condition \(10\lambda<\epsilon\) suffices.
The bound for \(\log N\) leaves the fixed \(O(L)\) scale in v22 unproved for general growing bidegree.

### Source limits

I found no missing source for the mathematical inputs used here.
I used BB13 without auditing its underlying convergence theorem.
For ND26 I checked the normalization, parameter range and applicability against U001 and the independent review in R2337.
The hashes of ND26 U001, Ser26 U001 and R2334 agree with those recorded in R2337.
Its covering argument suffices independently of the unverified original attribution of the sharper covering inequality.
I retain the recorded reliance on the two Witt steps, the reported build and kernel checks, their trusted foundations and the correspondence of the export to the release.
The intermediate declarations lie outside the direct challenge targets, and the reference traversal in J218 supplies no type check.
I performed no new formal verification or audit of the underlying Witt theorem.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0944_v27.md#origin) | Role of the fixed bidegree bound and of the common parameter. |
| [Finding](#finding) | [C944 v21](../../claims/Yin_C_G0944_v21.md#statement) | Earlier upper estimate and its sequence assumptions for comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0944_v27.md#statement) | All quantifiers, (1), (2) and the prescribed divisor. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0944_v27.md#projection) | Joint degree and coefficient bounds in (3). |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G0944_v27.md#parameters) | Rotation, zero orders, center degrees and (4). |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0944_v27.md#coefficients) | Place factors in (5), inverse leading coefficients and construction of the integer in (1). |
| [Finding](#finding) | [Local count](../../claims/Yin_C_G0944_v27.md#local) | Strict disk, convergence, (6) and maximum fiber size. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0944_v27.md#matching) | Localization, specialization and simultaneous matching. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0944_v27.md#cost) | Discriminant subtraction, embedding counts, phase orbits and (7). |
| [Finding](#finding) | [Asymmetric estimate](../../claims/Yin_C_G0944_v27.md#asymmetric) | Center field estimates, choice of integer parameter and total weight. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0944_v27.md#scope) | External evidence, asymptotic range and limits of the scale bound. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, measure and coefficient inequalities. |
| [Finding](#finding) | [C944 v17 components](../../claims/Yin_C_G0944_v17.md#components) | Conjugate factors and slope on each component. |
| [Finding](#finding) | [C944 v17 projection](../../claims/Yin_C_G0944_v17.md#projection) | Elimination and specialization of integral factors to one variable. |
| [Finding](#finding) | [Gauss's lemma](../literature/Hun74/readme.md#primitive-products) | Primitive products for the cofactor assertion. |
| [Finding](#finding) | [C944 v17 branches](../../claims/Yin_C_G0944_v17.md#branches) | Labeling simple roots and removing poles. |
| [Finding](#finding) | [C944 v17 series](../../claims/Yin_C_G0944_v17.md#series) | Successive algebraic coefficients only. |
| [Finding](#finding) | [C944 v17 orders](../../claims/Yin_C_G0944_v17.md#orders) | Logarithmic identity and first nonzero coefficient in (4) there. |
| [Finding](#finding) | [BB13 conventions](../literature/BB13/Yin_U001.md#conventions) | Absolute values, separability and normalization. |
| [Finding](#finding) | [BB13 ordinary series](../literature/BB13/Yin_U001.md#regular) | Corollary 4.6 and its applicability after substitution. |
| [Finding](#finding) | [BB13 p. 167](../../literature/pdf/BB13.pdf#page=10) | Journal text and rendering of (4.5)–(4.7). |
| [Finding](#finding) | [BB13 p. 168](../../literature/pdf/BB13.pdf#page=11) | Journal text and rendering of the statement of Corollary 4.6. |
| [Finding](#finding) | [C944 v17 count](../../claims/Yin_C_G0944_v17.md#count) | Divided difference formula and termwise application. |
| [Finding](#finding) | [C944 v21 first orders](../../claims/Yin_C_G0944_v21.md#different) | Height inequality and fractional valuations in the original field. |
| [Finding](#finding) | [C944 v17 first orders](../../claims/Yin_C_G0944_v17.md#different) | Local subtraction in (10). |
| [Finding](#finding) | [C944 v1 embeddings](../../claims/Yin_C_G0944_v1.md#line) | Local multiplicities and normalization. |
| [Finding](#finding) | [C901 v618](../../claims/Yin_C_G0901_v618.md#basis) | Trace dual argument and lower bound (3) for the different. |
| [Finding](#finding) | [Con26g](../literature/Con26g/Yin_U001.md#con26g-u001) | Primewise exponents and norm of the different. |
| [Finding](#finding) | [C944 v21 orbits](../../claims/Yin_C_G0944_v21.md#orbits) | Phase embeddings and weights in (6)–(8). |
| [Finding](#finding) | [C944 v17 excess](../../claims/Yin_C_G0944_v17.md#excess) | Identity from the height of the reciprocal. |
| [Finding](#finding) | [C944 v21 height](../../claims/Yin_C_G0944_v21.md#height) | Product basis, support and field discriminant. |
| [Finding](#finding) | [C944 v1 determinant](../../claims/Yin_C_G0944_v1.md#fields) | Fractional ideal and embedding bound (3). |
| [Finding](#finding) | [ND26 Theorem 2.1](../literature/ND26/Yin_U001.md#nd26-u001) | Absolute constant, field normalizations and dependence on the parameter. |
| [Finding](#finding) | [ND26 scope](../literature/ND26/Yin_U001.md#conclusion) | Uniform range and retained verification limits. |
| [Finding](#finding) | [C944 v21 evidence](../../claims/Yin_C_G0944_v21.md#scope) | External evidence used for the asymmetric estimate. |
| [Finding](#finding) | [ND26 Witt input](../literature/ND26/Yin_U001.md#witt) | Two steps used in the deduction of the asymmetric estimate. |
| [Finding](#finding) | [Ser26](../literature/Ser26/Yin_U001.md#verification) | Reported checks and boundaries of the formal evidence. |
| [Finding](#finding) | [R2337](Yin_R_G2337_v1.md#finding) | Prior independent coverage of ND26 §2 at its recorded inputs and limits. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | Scope of checks of the intermediate declarations, as used in R2337. |
| [Finding](#finding) | [C944 v22](../../claims/Yin_C_G0944_v22.md#statement) | Comparison with the fixed logarithmic size required by (2) there. |
| [Finding](#finding) | [R2424](Yin_R_G2424_v1.md#finding) | Comparison with the self-review after the initial findings. |
