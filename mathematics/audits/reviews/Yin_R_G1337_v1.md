---
author: Yin
---

# Review of arithmetic prediction at a linear degree scale

On 11 December 2026 at 00:59 UTC an agent outside the development of G0147 v84 reviewed its complete fixed argument on behalf of Yin.
The reviewer received the fixed text and consulted its direct inputs, including the previously independently reviewed fixed-interval construction in v62.
No development discussion, author explanation or earlier verdict on v84 was supplied.

<a id="finding"></a>
## The linear section estimates and their necessity on the Salem family

Equations (1)–(4) hold under their stated hypotheses, including the real common predictor in (4).
On the family in (5), the relative prediction error has strictly positive lower limit whenever \(N_B/d\) stays bounded.
The separation may depend on the chosen upper bound for this ratio.

### Folding the two root lists

Reciprocity gives a common phase for the boundary values of \(F,G\) up to real sign, so \(W=2|P|^2\) and \(m(P)=L\).
The invertible coefficient change to \(P,P^\dagger\) has determinant \(-i\).
Applying it to all \(d\) pairs of shifts gives \(|\operatorname{Res}(P,P^\dagger)|=R\).
The reflected list consists of \(1/\bar\alpha_j\) with multiplicity and is disjoint from the original list by coprimality.
In particular there is no unit-circle root.
Taking one interior root per reflected pair gives the stated outer factor with constant one. [Spectral normalization](../../claims/Yin_C_G0147_v72.md#minimum) and [Sylvester change of coefficients](../../claims/Yin_C_G0147_v74.md#determinant)

For interior \(x,y\), the squared difference \(|1-\bar x y|^2-|x-y|^2\) is \((1-|x|^2)(1-|y|^2)\).
Reflecting both exterior arguments reduces to this identity, while reflecting exactly one gives equality in the displayed distance comparison.
In the product over all \(i,j\) each of the two root lists contributes \(e^{dL}\) to the normalizing denominator.
Expansion of \(-\log|1-\bar\beta_i\beta_j|\) and summation give the real series of squared power sums with no multiplicity correction.
These calculations prove (1).
For full square powers irreducibility and the different measures exclude a common root even when the powered minimum has smaller degree.
The coefficient congruence then gives the Gaussian integer assertion. [Square-power congruence](../../claims/Yin_C_G0911_v1.md#digits)

### Finite covariance and the common supremum predictor

For \(n=N+1\) the first \(n\) columns of the \((n+d)\)-dimensional convolution matrix contain all coefficients of the \(n\) shifts, including their last nonzero terms.
The complementary minor of \((A^*A)^{-1}=A^{-1}(A^{-1})^*\) is the Gram matrix of the last \(d\) rows of the inverse.
Reindexing the shared column by \(h=n-\text{column}\) gives exactly \(-d+1\le h\le n\).
Each added column with \(h>n\) contributes a positive semidefinite outer product.
The infinite sum converges since \(O\) has no zeros on the closed disk.
The completed matrix is the inverse-weight covariance matrix in reversed order, of determinant \(e^S\), also when the \(\beta_i\) repeat. [Covariance determinant](../../claims/Yin_C_G0147_v74.md#covariance)
The normalized product of prediction energies is \(\Delta_N/K^{2n}\), so monotonicity gives \((E_N/K^2)^n\le\Delta_N/K^{2n}\le e^S\).
Parseval gives the lower bound from \((OV)(0)=1\). [Finite prediction identity](../../claims/Yin_C_G0147_v77.md#determinant)
At \(n=d\), substitution of (1) gives (3) with exponent \(-1/d\) on \(R\).
Integrality ensures \(R\ge1\), yielding the equivalence of the two uniform boundedness conditions and the sufficient high-degree criterion in a fixed interval.
Here \(\Delta_{d-1}/\Delta_{d-2}\) is a ratio of integer determinants, equal to \(3444/62=1722/31\) in the cited quadratic example. [Dyadic prediction lower bound](../../claims/Yin_C_G0147_v77.md#powers) and [fixed-interval construction](../../claims/Yin_C_G0147_v62.md#depth)
The quadratic-scale comparison applies to general weights, including strictly positive rational perturbations of a repeated root. [General-weight example](../../claims/Yin_C_G0147_v77.md#sharp)

The leading coefficient of \(\phi_j\) is \(E_j^{-1/2}\) by reversal at degree \(j\), allowing the reversed predictor to have smaller degree.
The orthonormal list \(KO\phi_j\) lies in the unweighted polynomials of degree less than \(n+d\).
The evaluation kernel there has squared norm \(n+d\) on the circle, giving \(WH\le n+d\).
The strictly positive \(H\) has a zero-free normalized polynomial outer factor, real by the conjugation symmetry and uniqueness.
Applying pointwise arithmetic-geometric mean to the \(n\) summands in \(H\), followed by Jensen for each \(\phi_j\), gives \(Q(0)^2\ge n\Delta_N^{-1/n}\).
Normalization of this same \(Q\) therefore controls the supremum and its squared integral as claimed in (4). [Scalar Fejér–Riesz theorem](../literature/DR10/Yin_U001.md#dr10-u001) and [outer-factor normalization](../../claims/Yin_C_F0006_v1.md#scalar-capacity-normalization)
The external factorization theorem was used at statement level.

### Lower bound at every bounded ratio

The stated Salem minima have degree \(4B+2\), and the powered difference in the cited formula gives the two symbols \(A(z,z^B)\) and \(D(z,z^B)\) exactly. [Salem minima and their measure](../../claims/Yin_C_G0147_v70.md#minimum) and [full-square difference](../../claims/Yin_C_G0147_v70.md#collisions)
Since \(U\) has first-coordinate frequencies between \(-2\) and \(2\), each nonconstant second-coordinate frequency specializes outside the Toeplitz window when \(N_B\le B-3\).
For the geometric mean comparison, character convergence applies to \(\log\max(U,\epsilon)\) on the torus.
The coefficient of \(u^2\) in \(A\) has modulus one, so the degree-four coefficient estimate gives \(m(A(z,\cdot))\ge-\log6\) uniformly.
This controls the negative logarithmic part in the Haar integral, while \(U\) itself is uniformly bounded.
At \(z=1\) the fiber values \(2,82\) persist as unequal values on an open arc, yielding the strict Jensen gap for the short sections.

At \(z=1\), \(D-A=2u(u-1)^2\) and \(A=-(u^4-u^2+1)\), with \(A,D\) of full degree four and no common zero.
Consequently the \(u\)-resultant \(T(z)\) is a nonzero polynomial.
Its Sylvester identity supplies the pointwise bound \(|T|^2\le C_0 U\).
Reflecting the interior zeros and discarding a zero monomial gives \(|J|=|T|\) on the circle and \(m(J)=\log J(0)\).
This permits bounded \(L^2\) coefficient arrays for \(JV_B,AV_B,DV_B\) without requiring a uniform lower bound for \(U\).

Distinct pairs \((a,b)\) in each fixed finite set yield distinct indices \(a+bB\) eventually.
Diagonal subsequence extraction, followed by Parseval on such finite sets, bounds \(\|Y\|_2^2+\|Z\|_2^2\) by the lower limiting energy.
Convolution passes to the limits term by term because the two-variable symbols have finite support, giving \(JY=AH,\ JZ=DH\).
The degree bound cuts off \(b<0\) and \(b>h\) in \(H\) for any fixed integer \(h>4C+1\).
Its \(b=0\) part has no negative first-coordinate frequencies and has constant coefficient \(J(0)\).
These properties suffice even if some of the original coefficient mass escapes all the selected indices.

For almost every \(z\), division by \(J(z)\) now gives a fiber predictor of degree at most \(h\) with constant coefficient \(H_0(z)/J(z)\).
Homogeneity yields the lower estimate even when this coefficient vanishes.
Positive definite fiber Gram matrices vary continuously, so \(e_h\) is positive and continuous.
Radial \(L^2\) convergence controls the positive logarithmic part and Fatou's lemma bounds the negative part, giving the Hardy Jensen inequality \(\int\log|H_0|\ge\log J(0)\).
Hence the integral of \(e_h|H_0/J|^2\) is at least \(\exp\int\log e_h\), including when \(J\) has boundary zeros.
For a nonconstant fiber, equality between its finite prediction minimum and its geometric mean would make the product of its polynomial outer factor with a minimizing polynomial constant by Parseval.
The outer factor has positive degree there, ruling out equality.
The open arc of nonconstant fibers thus gives a strictly larger lower bound than the graph-measure upper bound for the limiting geometric means.
This proves (5).
Every sequence whose ratio \(N_B/d\) fails to tend to infinity has a subsequence with bounded ratio, completing the necessity assertion for optimal integral or supremum prediction on this family.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Root energy](../../claims/Yin_C_G0147_v84.md#energy) | Both reflected root lists, coefficient change, norm denominators and resultant inequality (1), including multiplicities. |
| [Finding](#finding) | [Finite sections](../../claims/Yin_C_G0147_v84.md#section) | Complementary covariance minor and its completion, (2)–(3), integrality and the conditional interval criterion. |
| [Finding](#finding) | [Supremum witness](../../claims/Yin_C_G0147_v84.md#supremum) | Evaluation kernel, real normalized outer factor, product of leading coefficients, and simultaneous inequality (4). |
| [Finding](#finding) | [Salem obstruction](../../claims/Yin_C_G0147_v84.md#salem) | Both degree regimes, graph limit, polynomial resultant multiplier, coefficient extraction, Hardy normalization and strict fiber gap in (5). |
| [Finding](#finding) | [Spectral normalization](../../claims/Yin_C_G0147_v72.md#minimum) | Roots in the disk with multiplicities and the boundary factorization of \(W\) with \(O(0)=1\). |
| [Finding](#finding) | [Phase determinant](../../claims/Yin_C_G0147_v74.md#determinant) | Effect of the two-by-two coefficient change on the Sylvester determinant. |
| [Finding](#finding) | [Dyadic congruence](../../claims/Yin_C_G0911_v1.md#digits) | Modulo-two equality of the full power coefficients. |
| [Finding](#finding) | [Prediction determinants](../../claims/Yin_C_G0147_v77.md#determinant) | Energy minimum for constant-one predictors and its exact Gram determinant ratio. |
| [Finding](#finding) | [Inverse-weight covariance](../../claims/Yin_C_G0147_v74.md#covariance) | Determinant \(e^S\) of the completed degree-\(d\) Gram matrix with repeated roots allowed. |
| [Finding](#finding) | [General-weight scale](../../claims/Yin_C_G0147_v77.md#sharp) | Comparison only with the quadratic scale of unrestricted rational weights. |
| [Finding](#finding) | [Fixed interval](../../claims/Yin_C_G0147_v62.md#depth) | Degree-preserving reciprocal minima at unbounded dyadic depth under gap failure in the prescribed interval. |
| [Finding](#finding) | [Powered prediction test](../../claims/Yin_C_G0147_v77.md#powers) | Dyadic lower bound holding for every choice of the predictor degree. |
| [Finding](#finding) | [Fejér–Riesz statement](../literature/DR10/Yin_U001.md#dr10-u001) | Degree-preserving bound for a scalar polynomial factor of nonnegative trigonometric weights. |
| [Finding](#finding) | [Outer normalization](../../claims/Yin_C_F0006_v1.md#scalar-capacity-normalization) | Zero-free factor, uniqueness and relation between value at zero and geometric mean. |
| [Finding](#finding) | [Golden-ratio family](../../claims/Yin_C_G0147_v70.md#minimum) | Arithmetic progression, irreducibility, all power degrees and the positive measure limit. |
| [Finding](#finding) | [Square-power symbol](../../claims/Yin_C_G0147_v70.md#collisions) | Exact bivariate polynomial specialization for the square-power partner. |
