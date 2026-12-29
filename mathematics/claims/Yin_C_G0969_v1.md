---
author: Yin
---

# The rank cost of imposing polynomial identities by divisibility

<a id="question"></a>
## Can many simultaneous zero identities exhaust the coefficient space?

On 29 December 2026 UTC in draft D166 I investigated this question for Sheng Yin as a strategy delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
I use only the fourth and eighth powers of the roots of the input polynomial in the [face test](Yin_C_G0933_v37.md#faces).
The question is whether replacing the trace grid by whole polynomial identities, including many simultaneous monomial substitutions, can force the coefficient array to vanish.

The [strategy survey](../strategies/Yin_S_G0001.md) leads to two nearby tests.
The [three directions](../strategies/Yin_S_G0054.md#weights) require a relation among small polynomials, as in the [test for a third line](Yin_C_G0345_v1036.md#scope).
The [array selection](../strategies/Yin_S_G0051.md#pause) concerns exceptional cancellation and a nonzero value involving radicals.
Here the only inputs from a record are two of its power polynomials.
The proposed test uses the rank of the coefficient equations of whole identities, without a nonzero radical value or any new small polynomial.
The rank estimate below rules out this particular test.

<a id="rank"></a>
## How many independent equations can divisibility supply?

For a rational row space \(V\subseteq\mathbf Q^n\), let \(L\) have as rows a lattice basis of \(V\cap\mathbf Z^n\).
Write
\[
h(V)=\tfrac12\log\det(LL^{\mathsf T}),\qquad h(0)=0.
\]
The basis can be extended to an integral unimodular basis.
Indeed, take a nonzero integer vector of \(V\), divide by its coordinate gcd and use Euclidean column operations to put it in the first coordinate direction.
Subtracting multiples of this vector reduces the assertion to the remaining coordinates, and a change of lattice basis preserves the assertion.
Consequently the vector of maximal minors of \(L\) is primitive by Laplace expansion, and its Euclidean length is \(\exp h(V)\) by Cauchy–Binet.
In particular \(h(V)\ge0\).

Start with \(V_0\) and append nonzero rows \(R_j\) of length \(n\) with entries in integer Laurent polynomials, allowing a different finite tuple of variables at every step.
Let \(V_j\) be the sum of \(V_{j-1}\) and the rational span of all coefficient rows of \(R_j\).
Put
\[
k_j=\dim V_j-\dim V_{j-1},\qquad
H_j=\int\log\|R_j(x)\|_2\,d\nu(x)
\]
using [normalized Haar measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) on the corresponding torus and natural logarithms.
The norm is bounded above on the torus, and its logarithm is bounded below almost everywhere by the integrable log modulus of any nonzero entry.
Suppose that a positive integer \(Q_j\) divides every coefficient of \(R_j c\) for each integral column \(c\) annihilated by \(V_{j-1}\).
Then for every finite sequence,
\[
\boxed{\displaystyle
h(V_t)+\sum_{j=1}^t k_j(\log Q_j-H_j)\le h(V_0).}
\tag{1}
\]
The divisibility at a new step may therefore use all previous identities.

To prove (1), choose \(k_j\) coefficient rows at step \(j\) extending a basis of \(V_{j-1}\) to one of \(V_j\) over the rationals.
Start a matrix with a saturated lattice basis for \(V_0\) and append \(k_j\) copies of the entire row \(R_j\) in separate tuples of indeterminates, disjoint also across steps.
The vector \(W\) of maximal minors is nonzero.
Indeed the coefficient corresponding to the product of the selected monomials is the vector of minors for the selected basis, since each copy has its own variables.
The same argument for each prefix shows that its rows span the corresponding \(V_j\) over the rational function field.

In unimodular coordinates extending a saturated basis of \(V_{j-1}\), each coordinate of \(R_j\) outside that subspace is divisible by \(Q_j\).
The dual columns for those coordinates are integral and annihilated by \(V_{j-1}\).
Thus \(R_j=T_j+Q_j B_j\) with integral Laurent rows and all coefficients of \(T_j\) in \(V_{j-1}\).
Working from the last step backwards, subtract the corresponding copies of \(T_j\) from the matrix rows.
Earlier rows still span \(V_{j-1}\) at this point, so these subtractions preserve all maximal minors.
Hence \(W\) is divisible coefficientwise by \(\prod_j Q_j^{k_j}\).

The quotient is proportional to the fixed primitive vector of minors of a saturated basis of \(V_t\).
The scalar is a nonzero integer Laurent polynomial because an integral linear combination of the entries of the primitive vector is one.
Its logarithmic Mahler measure is nonnegative by applying Jensen's formula in one variable at a time down to a nonzero integer leading coefficient.
Thus \(\int\log\|W\|_2\ge h(V_t)+\sum_j k_j\log Q_j\).
On the other hand, successive orthogonal projection multiplies the initial volume by at most the length of each added row.
Integrating the logarithm gives the upper bound \(h(V_0)+\sum_j k_j H_j\), proving (1).
The [minor estimate for conjugate sums](Yin_C_G0933_v38.md#minor) also uses volume, but here independent variables permit selecting all coefficient directions of each row and keeping the final saturated height.

<a id="projection"></a>
## The cost of several directions in one row

For \(k_j>0\) one may replace \(H_j\) in (1) by
\[
\widehat H_j-\frac1{2k_j}\log\frac{k_j^{k_j}}{k_j!},
\qquad
\widehat H_j=\int\log\|\operatorname{proj}_{V_{j-1}^{\perp}} R_j(x)\|_2\,d\nu(x),
\tag{1a}
\]
where the projection is extended to complex rows.
Indeed, after removing the previous span, the new \(k=k_j\) rows lie in the \(k\)-dimensional orthogonal complement of \(V_{j-1}\) inside \(V_j\), with complex scalars.
Their lengths have integrable logarithms since the projected Laurent row is nonzero.
Divide by these lengths and write the resulting rows in a fixed orthonormal basis as a matrix \(U\).
The added volume factor is the product of those lengths times \(|\det U|\).
Under product Haar measure the rows are independent copies of one random unit row \(u\).
Expanding both determinants and taking expectations by rows gives
\[
\mathbf E|\det U|^2=k!\det\mathbf E(u^*u)\le k!/k^k .
\]
In fact, for each fixed permutation in the first determinant, the signed sum over the second permutation gives the same second moment determinant after reindexing.
The matrix \(\mathbf E(u^*u)\) is positive semidefinite of trace one, giving the inequality by the arithmetic and geometric means.
Taking logarithms by Jensen's inequality proves (1a) in the upper volume estimate.
In particular, when \(\widehat H_j\le\log Q_j\) at every step with \(k_j>0\), the total rank added by steps with \(k_j\ge2\) is at most \(6h(V_0)/\log2\).
Indeed at least \(\lfloor k/2\rfloor\ge k/3\) factors in \(k!/k^k\) are at most \(1/2\).
Single directions require separate control here, as the rows \(Q e_i\) for successive coordinate vectors have zero loss at equality.

<a id="fiber"></a>
## How many short arrays survive?

For \(V\) of dimension \(s>0\), the number of columns \(c\in\{-1,0,1\}^n\) annihilated by \(V\), including zero, is at least
\[
2^n\left(\frac{s}{2\pi e n}\right)^{s/2}\exp(-h(V)).
\tag{2}
\]
For \(s=0\) all columns survive.
Let \(A=(LL^{\mathsf T})^{-1/2}L\) and choose an invertible \(s\)-column submatrix \(C\) of \(L\), with corresponding submatrix \(B\) of \(A\).
Images under \(A\) of binary columns lie in at most \(|\det C|\) classes modulo \(B\mathbf Z^s\), since the corresponding integral images under \(L\) have that many possible classes modulo \(C\mathbf Z^s\) by integral triangularization.
For distinct images in one class the translates of \(B[-1/2,1/2)^s\) centered at those images are disjoint.
They lie in the ball of radius \((\sqrt n+\sqrt s)/2\le\sqrt n\) centered at the image of the cube center, since \(A\) and \(B\) have operator norm at most one.
The ball has volume at most \((2\pi e n/s)^{s/2}\), by integrating \(\exp((s/2)(1-\|x\|^2/n))\) over all of \(\mathbf R^s\) after centering.
Multiplying this bound by \(|\det C|/|\det B|=\exp h(V)\) bounds the number of distinct images.
Subtract one fixed binary column from all members of a largest fiber to get (2).
Neither the number of equations nor the heights of their individual coefficients enter this count.

<a id="identities"></a>
## Derivatives supplied by one record

Failure of the general gap would supply [strict records](Yin_C_G0933_v35.md#records) of positive logarithmic Mahler measure \(\mu\) tending to zero.
Fix one such monic polynomial \(P\) of degree \(d\) and let \(D\) grow with \(P\) fixed.
For its [power polynomials](Yin_C_G0933_v8.md#powers)
\[
F_e(X)=\prod_{P(\alpha)=0}(X-\alpha^e)
\]
we have \(m(F_e)=e\mu\) and the [power congruence](Yin_C_G0911_v1.md#digits) gives \(F_8\equiv F_4\bmod 8\).
These facts make no restriction on the number of roots outside the circle.

Take a nonempty support \(\mathcal B\subseteq\{0,1\}^D\) of size \(n\).
Index columns by its vertices \(z\) and take \(V_0\) spanned by the rows \((\prod_{i\in I}z_i)_z\) for \(|I|<r\), where \(1\le r\le D\).
If \(\ell=\dim V_0\), then \(h(V_0)\le(\ell/2)\log n\) by taking independent generating rows of length at most \(\sqrt n\), whose lattice has positive integral index in the saturated one.
An array \(c\) annihilated by \(V_0\) has
\[
G_c(Y)=\sum_{z\in\mathcal B} c_z Y^z
\]
vanishing to order at least \(r\) at the all-ones point.

For a tuple \(a=(a_i)_{i=1}^D\) of nonzero integer exponent vectors of any common dimension set
\[
A_i=F_4(X^{a_i}),\qquad B_i=F_8(X^{a_i}),\qquad
M_{a,z}=\prod_i A_i^{1-z_i}B_i^{z_i}.
\]
For \(J\subseteq\{1,\ldots,D\}\) use the row and integral
\[
R_{a,J}=\left((-1)^{\sum_{i\in J}z_i}M_{a,z}\right)_z,\qquad
H_a=\int\log\|R_{a,J}\|_2\,d\nu .
\]
The integral is independent of \(J\).
For every integral \(c\) annihilated by \(V_0\) and \(|J|\le r\),
\[
2^{3r-2|J|}\ \bigm|\ R_{a,J}c
\tag{3}
\]
coefficientwise.
Indeed expand \(\prod_i(A_i+z_i(B_i-A_i))\prod_{i\in J}(1-2z_i)\).
A term with \(u\) differences and \(v\) nonconstant sign factors has degree at most \(u+v\) on the cube, so survival requires \(u+v\ge r\).
Its valuation is at least \(3u+v\ge3r-2|J|\).
The identities \(R_{a,J}c=0\) for all \(|J|\le q\) are equivalent to vanishing of every mixed partial derivative through order \(q\), including the value of \(G_c\), at \(Y_i=B_i/A_i\) in the rational function field.
Indeed the sign products and squarefree monomials through degree \(q\) span the same space by triangular expansion, and the monomial indexed by \(I\) gives the corresponding derivative multiplied by \(\prod_i A_i\prod_{i\in I}Y_i\).

<a id="test"></a>
## A rank test and its failure

The proposed contradiction would require a family of substitutions whose coefficient rows together with \(V_0\) span \(\mathbf Q^n\) and for which small nonzero arrays annihilated by \(V_0\) can be forced to satisfy all the identities.
It would suffice to find one such record in every sequence of shrinking strict records.
For \(0\le q\le r\), try to force the identities through order \(q\) by requiring a common margin
\[
H_a\le (3r-2q)\log2-\varepsilon D,\qquad
\varepsilon>0,\qquad D\ell=o(n).
\tag{4}
\]
Here \(\varepsilon\) is fixed as \(D\) grows and may depend on \(P\).
In fact, for the joint row space \(V\) of dimension \(s\), (1) and (3) give
\[
h(V)+(s-\ell)\varepsilon D\le\tfrac{\ell}{2}\log n .
\]
Even for an infinite family a finite subfamily spans \(V\).
Since \(\log n\le D\log2\), we have \(s=O_\varepsilon(\ell)\) and \(h(V)=O(D\ell)\).
By (2) at least \(\exp(n\log2-o(n))\) ternary arrays survive all the identities.
The same obstruction applies to any sequence of Laurent rows with a fixed positive margin \(\log Q_j-\widehat H_j\ge g>0\) at steps of positive rank, even if later divisibility comes from earlier identities or uses other primes.
Indeed now \(s\le\ell+h(V_0)/g=o(n)\) and \(h(V)\le h(V_0)=o(n)\), which suffice in (2) since \(x\log(1/x)\to0\) as \(x\downarrow0\).
By (1a) the same conclusion holds with zero margin if only \(o(n)\) steps add exactly one direction.

For comparison a single substitution with \(a_i=(d+1)^{i-1}\) and \(J=\varnothing\) gives full rank.
The polynomials \(F_4,F_8\) are linearly independent since they are monic with distinct measures.
Their products in separate variables are independent by applying dual linear functionals in each variable, and base \(d+1\) preserves the distinct monomials of coordinate degrees at most \(d\).
Thus for \(k=n-\ell>0\), (1) and (1a) force
\[
H_a\ge 3r\log2+\frac1{2k}\log\frac{k^k}{k!}-\frac{\ell\log n}{2k} .
\]
Increasing the exponents until the coefficient directions become independent therefore has an explicit cost.

<a id="range"></a>
## A range where the identities are forced

The margin in (4) can actually hold for many substitutions at once.
Fix \(0<\delta<1/2-3\mu/\log2\) and put
\[
r=\lfloor D/2-D^{2/3}\rfloor,\qquad
q=\lfloor (1/2-3\mu/\log2-\delta)D\rfloor.
\]
Take any nonempty family \(\mathcal A_D\) of \(\exp(o(D))\) tuples of positive one-variable exponents bounded by \(\exp(o(D))\), for example the single tuple \(a_i=i\).
There is a common support of density \(1-o(1)\) with
\[
\sup_{a\in\mathcal A_D}H_a\le \tfrac D2\log2+6\mu D+o_P(D).
\tag{5}
\]
All limits here keep the family sequence fixed.

To see this, adapt the [simultaneous control of the logarithms](Yin_C_G0933_v37.md#tails) to the circle.
Write \(w(x)=\tfrac12\log|F_8(x)/F_4(x)|\) almost everywhere.
For fixed \(\eta>0\) approximate \(w\) within \(\eta\) in \(L^1\) by a bounded continuous real function \(u\) by truncating the two logarithms below.
For each tuple a circle net of \(O_{u,\eta}(\max_i a_i)\) points suffices to approximate every \(u(x^{a_i})\) within \(\eta\) at the same nearest net point by uniform continuity.
For a uniformly random vertex \(z\), [Hoeffding's inequality](../audits/literature/Hoe63/Yin_U001.md#independent-sum) bounds the probability that
\[
\left|\sum_i(2z_i-1)u(x^{a_i})\right|>\eta D
\]
at a fixed point by \(2\exp(-c_{u,\eta}D)\) for some positive constant.
Discard vertices failing at any net point for any tuple.
Their density is \(o(1)\) by the union bound.
On the remaining set the bound on the whole circle is \(2\eta D\).
Replacing \(u\) by \(w\) costs at most \(\eta D\) in the integral of the maximum over retained vertices for each tuple, by summing absolute errors and using Haar invariance under powering.
Taking \(\eta\) down to zero in successive sufficiently long ranges of \(D\) gives a support \(\mathcal B\) of density \(1-o(1)\) with
\[
\sup_a\int\max_{z\in\mathcal B}
\left|\sum_i(2z_i-1)w(x^{a_i})\right|\,d\nu=o(D).
\]
Adding \(\frac12\sum_i(\log|A_i|+\log|B_i|)\) to the signed sum gives \(\log|M_{a,z}|\).
This common term integrates to \(6\mu D\), and passing from a maximum to the Euclidean norm costs at most \(\tfrac12\log n\), proving (5).
Also \(\ell\le\sum_{j<r}\binom Dj\le 2^D\exp(-2D^{1/3})\) by the same concentration inequality.
Thus (4) holds for every fixed \(0<\varepsilon<2\delta\log2\) eventually.

One can see the forced vanishing directly before using any rank estimate.
Take independent uniform signs \(b_z\) and, for each row \(R=R_{a,J}\), form \(Z=|Rb|/\|R\|_2\) almost everywhere.
Applying the concentration inequality to the real and imaginary parts gives \(\Pr(Z>t)\le4\exp(-t^2/4)\) at each such point for \(t\ge0\).
Integrating this tail gives \(\mathbf E\int\exp(Z^2/8)\,d\nu\le5\).
There are at most \(\exp(O(D))\) rows, so Markov's inequality and a union bound give a proportion \(1-o(1)\) of sign columns with all these integrals bounded by \(\exp(CD)\) for some fixed \(C\).
Jensen's inequality gives \(\int Z^2\,d\nu\le8CD\) for each row on these columns.
Classify them by their evaluations on \(\ell\) independent generating rows of \(V_0\).
There are at most \((2n+1)^\ell=\exp(o(n))\) classes.
Subtract one fixed member of a largest class and divide by two to obtain distinct ternary columns \(c\) annihilated by \(V_0\), retaining the normalized \(L^2\) bound by the triangle inequality.
If \(Rc\) is nonzero, its logarithmic measure is at most \(H_a+\frac12\log(8CD)\) by Jensen's inequality, contradicting (3) and (4) for large \(D\).
For \(0<\mu<(\log2)/12\) and \(0<\delta<1/4\), the relative order exceeds the cutoff \(1/4-3\mu/\log2\) in the [trace-grid estimate](Yin_C_G0933_v37.md#vanishing).
Here the parity sign has been absorbed into \(c_z\), and the identities concern a different choice of arrays and substitutions.

<a id="boundary"></a>
## What remains open

The direct construction controls selected columns, while (1) limits the rank whenever the margin already holds for the entire row norm.
The rank argument does not bound savings in the archimedean estimate specific to a chosen column, or divisibility valid only on a nonlinear subset of the previous integer kernel.
An attempt to use strict minimality to obtain either saving would require a separate argument.
This calculation supplies neither such an argument nor a restriction on the existence of shrinking records.

## Assessment history

### Decision rank

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:27 |
| status | proved |
| reason | I accept the rank obstruction. Projecting on the successive kernels keeps the integral divisibility and charges each independent equation against the available lattice height. The surviving ternary arrays and the direct construction verify its relevance at positive margin. Savings confined to individual columns remain outside this obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#question) | Proposed simultaneous test and its distinction from the two comparisons. |
| statement | [Rank](#rank) | Saturation, every finite sequence, prefix ranks, integral quotient both bounds in (1) and the ensuing fiber, rank and order conclusions (2)–(5). |
| argument | [Projection](#projection) | Complex projection, independent rows, (1a), zero increments and the single direction exception. |
| argument | [Fibers](#fiber) | Index, cell radius, Gaussian bound, injectivity and both endpoint ranks in (2). |
| argument | [Identities](#identities) | Record input, initial height, cube moments, (3) and both directions through order \(q\). |
| argument | [Test](#test) | Quantifiers in (4), infinite families, projected margins and full rank cost. |
| argument | [Range](#range) | Common support, (5), floors, both concentration arguments, direct forcing and relative order. |
| argument | [Boundary](#boundary) | Scope of linear divisibility and remaining possibilities for selected columns. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Attainment, strict decreases and monicity below the ceiling. |
| dependency | [Power polynomials](Yin_C_G0933_v8.md#powers) | Root product and measure at exponents four and eight. |
| dependency | [Power congruence](Yin_C_G0911_v1.md#digits) | Formula (3) at \(p=2\) and \(a=4\). |
| dependency | [Coefficient map](Yin_C_G0904_v244.md#digits) | Integral symmetric coefficients and contraction under squaring. |
| dependency | [Haar measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of v1, probability normalization, Laurent integrability and Jensen's formula. |
| dependency | [Total measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed p. 322, root formula with multiplicity and circle zeros. |
| dependency | [Minors](../audits/literature/Kni14/readme.md#edition) | Equation (1) on p. 1 of v3, transpose and complex conjugation in Gram products. |
| dependency | [Jensen's inequality](../audits/literature/BV04/Yin_U002.md#jensen-probability) | Equation (3.5) on printed p. 77 for integrable logarithms and the exponential moment. |
| dependency | [Hoeffding's inequality](../audits/literature/Hoe63/Yin_U001.md#independent-sum) | Theorem 2, printed p. 16, (2.6), independent bounded summands, both tails and constant cases. |
| dependency | [Faces](Yin_C_G0933_v37.md#faces) | Comparison of sign expansion and parity cancellation. |
| dependency | [Truncation](Yin_C_G0933_v37.md#tails) | Clipping, union bound and diagonal choice compared with continuous integration. |
| dependency | [Trace cutoff](Yin_C_G0933_v37.md#vanishing) | Range of \(\mu,\gamma\) for (7) and (8) and the different array hypothesis. |
| dependency | [Conjugate sums](Yin_C_G0933_v38.md#minor) | Comparison with the nonzero ordered minor in (14) and (15). |
| dependency | [Gram volumes](Yin_C_G0933_v38.md#gram) | Role of translated minors in that volume comparison. |
| dependency | [Third line](Yin_C_G0345_v1036.md#scope) | Need for a third small primitive combination in that test. |
| dependency | [Radical sum](Yin_C_G0933_v37.md#norm) | Role of nonvanishing in the earlier norm argument. |
| review | [R2625](../audits/reviews/Yin_R_G2625_v1.md#finding) | Isolated independent review of the saturated lattice calculation, counting, divisibility and concentration, with the precise scope of comparison to the earlier trace and face tests. |

## Current assessment

[Selected decision](#decision-rank)
