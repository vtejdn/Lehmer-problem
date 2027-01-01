---
author: Yin
---
# Totally positive weights and the exterior radii in C1039 v11

## Finding

At 2027-01-01T22:13 UTC I found the full argument of [C1039 v11](../../claims/Yin_C_G1039_v11.md#statement) correct for a finite set of additional roots of unity at each \(N\), as in [v10](../../claims/Yin_C_G1039_v10.md#statement).
Line 37 leaves finiteness implicit in the hypothesis of (1).
The distinction matters because (2) and (3) fail for countably many nonzero weights, as demonstrated below.
I recommend specifying a finite set there, with no bound on its size in the necessity assertion.
The linear size condition already gives finiteness for both denominator definitions.
I found no gap in (4) or (5).

I reviewed the entire working file `mathematics/claims/Yin_C_G1039_v11.md` with SHA-256 `D32A8AE82E3CD389A613390F605F052E0ACD272248F10312CD1FDEDBA811A7F1` for Sheng Yin.
I was a separate agent in an isolated context with no role in developing the proof.
The assignment identified the adoption of v10 and supplied the review scope.
I formed my findings from the candidate and the relevant mathematical bodies before consulting decision records, source inspections or earlier findings.
I received no development dialogue or author defense.
This review concerns the intermediate claim only.

### The field and the weights

The hypotheses exclude zero and roots of unity from \(\Omega\) by irreducibility and positive measure, and characteristic zero gives distinct roots.
Every embedding of an intermediate field extends to the larger number field by adjoining generators and choosing roots of their minimal polynomials.
Thus the elements real at all embeddings of \(L\) form a totally real field containing every totally real subfield.
Each fiber is nonempty and stable under ordinary conjugation, which fixes the image of \(F\) pointwise.
If the chosen root changes by an isomorphism \(\iota\) onto a conjugate field, its largest totally real subfield becomes \(\iota F\).
Precomposing embeddings with \(\iota^{-1}\) relabels the fibers by \(\tau\iota^{-1}\) and leaves their sets of complex root values unchanged.
This justifies computing the field at the positive root in the example.

For one finite list the splitting field can include all nodes, weights and their conjugates.
After zero padding, the averaged moment is the mean of \(g(a_j)\), equal to \(a_j\) at each prescribed index, including zero.
The rationality needed here ends at \(N+1\).
Every summand of \(q_y\) remains nonnegative at every embedding, and any nonzero summand stays strictly positive.
Changing the summation index gives \(gq_y=q_{gy}\).
The point stabilizer of \(x\) is the Galois group over \(L\), since fixing \(x\) fixes every element of \(L\).
The same field is a splitting field over \(L\), so the stabilizer has fixed field \(L\).
Consequently \(q_x\in F\) and \(q_{\sigma x}=\tau(q_x)\) for \(\sigma|_F=\tau\).
This conclusion applies to the averaged list and requires no size estimate on the completed torsion orbits.

For rational moments at every order, \(V=1=a_0\) forces \(\sum_y(|p_y|-\Re p_y)=0\), hence every weight is nonnegative real.
With \(s\) distinct nodes after padding, the equations of orders zero through \(s-1\) have a unique solution in the splitting field of the nodes by the Vandermonde determinant.
Every automorphism permutes that solution with the nodes.
Thus all conjugates of each nonzero weight are positive, and the converse follows by summing the weights.
The argument uses exact equality of variation in each realization.
The condition \(V\to1\) alone gives no such equality.

### The corner bound and its strict converse

Put \(m=N+1\) and let \(h\) count all exterior roots.
For large \(m\), subtracting the closed disk contributions of modulus at most one at \(m,m-1,\ldots,m-h+1\) leaves a bounded vector.
Its matrix on \(q_y y^m\) is the fixed Vandermonde matrix on \(1/y\).
The common weight in a fiber is therefore \(O_{P,c}(R_\tau^{-m})\) when \(R_\tau>1\).
At a smaller exterior modulus the scaled term decays as \(O_{P,c}((|y|/R_\tau)^m)\).
A single subsequence gives all remaining limits \(\gamma_y\).

The closed disk masses give a positive semidefinite Hermitian Toeplitz matrix by the Poisson moments in the interior and point masses on the circle.
On the first and reversed last \(k\) indices the diagonal blocks tend to \(I_k\) since all fixed low exterior moments vanish in the limit.
The cross entry uses moment \(m-u-v\) and tends to
\[
 c\mathbf1_{u+v=0}+\mathbf1_{u+v=1}
       -\sum_{y\in E}\gamma_y y^{-(u+v)} .
\]
For the resulting block \(T_k\), testing positivity on \((-T_k w,w)\) gives \(\|T_k w\|\le\|w\|\).
Taking all fixed \(k\) gives the contraction in v10 by density.
The Blaschke product on the reciprocals of \(E\) has \(b=B(0)=e^{-M_E}\in(0,1)\) and \(B'(0)/b=-C_E\).
Testing on \(B(z)(u+vz)\) kills exactly the required evaluation terms and preserves the coefficient norm.
The determinant condition is \((1-b^2)^2-b^2|c-C_E|^2\ge0\), giving (2).
For the single positive maximum in one fiber the center and radius both equal \(\lambda-\lambda^{-1}\).
Excluding zero gives (3) for fixed \(c\) along unbounded \(N\).

For \(0<c<4\sinh(\log\lambda)\) write \(r=1/\lambda\) and \(t=c/(\lambda-r)-1\).
Then \(-1<t<1\) and the coefficient \(\gamma=\lambda(1+t)(\lambda-r)/(\lambda+rt)\) is positive.
The v10 symbol has norm strictly below one on the circle since the squared denominator minus squared numerator for its disk factor is \((1-r^2)(1-t^2)>0\).
Adding zero coefficients at the other exterior roots leaves this operator unchanged.
With the same positive rational \(q\) within \((2\lambda)^{-2m}\) of \(\gamma\lambda^{-m}\) at every root, the summed error at \(\lambda\) is at most \((m+1)(4\lambda)^{-m}\).
The sum for each other root is \(O_{P,c}((m+1)(\max(1,|y|)/\lambda)^m)\), even for another expanding root.
All ratios are strictly below one for this fixed polynomial.
The original mass is \(O_{P,c}(\lambda^{-m})\), the residual mass is eventually positive and every residual target is rational by symmetry of the power sums.

The finite Toeplitz error has norm at most twice the sum of absolute moment errors.
Fixing the corner size first makes the omitted geometric tail smaller than the strict norm margin, so the residual matrix has a uniform positive lower bound \(\epsilon\).
Its moments have uniformly bounded absolute sum by the same geometric estimate.
For grid parameter \(L'=\lceil K'm\rceil\) with \(K'>2\) sufficiently large, correcting the Fejér factors changes the off-diagonal part by at most \(2m\sum_{j=1}^m|s_j|/(L'-m)<\epsilon/3\).
A rational \(0<\delta<\epsilon/3\) leaves a positive Gram matrix.
The two projection residuals have equal squared norms because each equals the full Gram determinant divided by the same principal Gram determinant.
Matching these vectors to extend the shift therefore requires only rational operations.
The Laurent polynomial in v10 has rational coefficients, lower bound \(\delta\) and coefficient \(s_j\) at \(-j\) for \(0\le j\le m\).
Its degree at most \(L'-1\) on either side prevents aliasing through \(m\) on the \(2L'\) grid.
Conjugation by any field embedding permutes grid points with their positive masses, giving rational moments at every later order too.
This works for all sufficiently large \(N\) with constants depending on \(P,c\).
Taking the smallest integer strictly above \(1/(4\sinh(\log\lambda))\) proves the upper bound in (4).
Necessity gives the weak lower bound, leaving exact endpoint attainment undecided when this reciprocal is integral.

### The reciprocal example and its fields

The trace recurrence gives the monic lift (6), and doubling gives \(Q_n\equiv T^n\pmod2\).
For \(4\mid n\), substitution of \(i\) gives \(S_n(0)=2-4=-2\), so the monic Eisenstein criterion applies.
The ratio in the positive trace equation starts at \(1/2\), tends to infinity and has strictly positive logarithmic derivative \(n\tanh(nh)-\tanh(h/2)\) for \(h>0\).
At \(\log 2\) already \(\cosh(4\log 2)=257/32>9/2\).
Thus \(0<h_n<\log 2\), \(nh_n<\operatorname{arcosh}(9/2)\), and the equation gives \(nh_n\to\operatorname{arcosh}4\).
For \(T\le-2\), evenness gives \(Q_n(T)=Q_n(-T)\ge2>2(T+2)\).
On \([-2,2]\) the estimate \(|Q_n|\le2\) forces any trace into \([-2,-1]\).
The values \(S_n(-2)=2\) and \(S_n(-1)=-3\) follow from \(Q_n(-2)=2\) and \(Q_n(-1)=2\cos(2\pi n/3)=-1\) since \(3\nmid n\).
An interior trace therefore exists.
If all traces were real their sum would be below \(5/2-(n-1)<0\) even at \(n=4\), contradicting the vanishing coefficient of \(T^{n-1}\).
The trace field \(K\) consequently has a nonreal embedding.
At the interior real embedding the quadratic has negative discriminant, so it is irreducible over \(K\).
The lift has degree \(2n\) and equals the minimal polynomial of \(\lambda\), a unit by its constant term.

Taking real and imaginary parts at \(e^{h+i\theta}\) and dividing by \(\cosh(nh)\) and \(\sinh(nh)\) respectively gives the asserted sum of squares for \(h>0\).
Its quadratic coefficient in \(\cos\theta\) is positive by \(\tanh(nh)>\tanh h\), and the endpoint at \(1\) strictly exceeds the endpoint at \(-1\).
The maximum is \(4(\cosh h+1)^2/\cosh^2(nh)\), equal to one at \(h_n\) and smaller thereafter.
Thus \(\lambda\) alone has largest modulus.
An automorphism sending either member of a pair of conjugates to \(\lambda\) preserves distinctness.
Equality at a common nonzero integer power would force the other image to have modulus \(\lambda\), so the \(2n\) images of every such power are distinct.
Even an equality with two positive exponents would force each exponent to be smaller than the other by transporting each root in turn.
The degree statement concerns a common exponent, since reciprocal pairs allow identities with opposite exponents.

Fix a prime over two in the splitting field and normalize \(v(2)=1\).
The monic reduction forces all trace roots to have positive valuation.
The nonconstant lower terms have valuation greater than one, giving \(v(t_i)=1/n\) and \(t_i^n/2\equiv1\) in the residue field.
Since \(X^n-1=(X-1)^n\) there, every ratio \(t_i/t_j\) reduces to one and \(v(t_i-t_j)>1/n\) for distinct roots.
Iterating \(Q'_{2j}=2Q_jQ'_j\) gives \(n\mid Q'_n\), hence \(v(Q'_n(t)-2)=1\) also at \(n=4\).

For a proper intermediate field \(E_0\) strictly above \(\mathbb Q\), \(m=[K:E_0]\) is even and \(m<n\).
The minimal polynomial over \(E_0\) has all lower coefficients of positive valuation or zero by symmetric sums.
The restriction to \(E_0\) has smallest positive value \(1/e\ge1/[E_0:\mathbb Q]=m/n\).
Thus every term of its derivative at \(t\) has valuation at least \(m/n\), with the leading term contributing at least \(1+(m-1)/n\).
The other \(n-m\) differences contribute strictly more than \((n-m)/n\), contradicting \(v(S'_n(t))=1\).
This rules out intermediate fields in \(K\).

The involution of \(L/K\) preserves \(F\) since composition permutes embeddings.
Its fixed elements in \(F\) form \(F\cap K=\mathbb Q\) by the preceding exclusion and the nonreal embedding of \(K\).
If the involution acts nontrivially on \(F\), all anti-invariant elements are rational multiples of any nonzero one by taking ratios.
Splitting into invariant and anti-invariant parts gives \([F:\mathbb Q]\le2\).
In the quadratic case \(F\) lies outside \(K\) and \(KF=L\) by the degree over \(K\).
An extension of the interior real embedding would map both fields into \(\mathbb R\), contradicting the quadratic there.
This proves \(F=\mathbb Q\).

### The two thresholds

Each trace contributes \(h_j\) to total logarithmic measure, including zero on the circle.
The trace identity gives \(|t_j+2|\le\cosh(nh_j)\), and the largest radius gives \(|t_j+2|\le2+2\cosh h_n<5\).
Concavity on \([1,5]\) and the nonpositive chord extension below one give \(nh_j\ge(\operatorname{arcosh}5)(|t_j+2|-1)/4\).
The trace sum gives \(\sum_j|t_j+2|\ge2n\).
Summation and \(h_j\le h_n\) prove both sides of (7).
Since \(\cosh(4\operatorname{arsinh}(1/2))=7/2<5\), the full disk has radius \(R=2\sinh m(P_n)>1\).
Its center is real with \(|C|\le R\) by the triangle inequality and superadditivity of \(\sinh\) on nonnegative arguments.
Choosing \(c\in\{-1,1\}\) with \(cC\ge0\) gives distance \(\bigl|\lvert C\rvert-1\bigr|<R\).
The unrestricted rational construction therefore gives \(D(P_n)=1\).
Here real interpolation on the full conjugation-stable set and rational coefficient approximation with error below \((2\lambda)^{-2m}\) at each node meet v10 (6), allowing complex weights with \(V\to1\).
In (4) the rounding error is at most one, so \(\sinh h_n\sim h_n\) gives \(D_+(P_n)/n\to1/(4\operatorname{arcosh}4)\).
The gap between these requirements occurs on measures bounded away from zero and leaves the general bounded denominator question open.

### Why finiteness matters in (1)

The first averaging step requires a finite normal field and finite summation.
Here is a counterexample to the reading that allows countably many nonzero torsion weights and requires rationality only through \(N+1\).

Take the verified \(n=4\) example with largest root \(\lambda\) and let \(P\) be the minimal polynomial of \(\xi=\lambda^d-2\) for one sufficiently large positive integer \(d\).
It is monic integral, and \(\mathbb Q(\xi)=\mathbb Q(\lambda)\) by the power degrees.
For every other conjugate \(y\) of \(\lambda\), we have \(\lambda^d-2>|y|^d+2\) for all sufficiently large \(d\).
Thus \(\xi>1\) is the unique largest root in modulus and \(F=\mathbb Q\).
A second root is \(-\beta=\lambda^{-d}-2\) with \(\beta>3/2\).

Since \(1<4\sinh(\log\beta)\), apply the strict single-node construction of v10 at \(\beta\) with next moment \(1\), using its positive rational approximation \(q\) at that node.
The residual zeroth moment \(1-q\) is positive and the grid construction gives strictly positive real masses even for irrational residual data.
Negate all nodes for even \(N\), so the next moment becomes \(-1\), and give every other root of \(P\) weight zero.
This works for all sufficiently large even \(N\).

For each such \(N\) let \(m=N+1\) and \(u(z)=(z,\ldots,z^m)\) in \(\mathbb C^m\) viewed as a real vector space.
The grid moment vector \(w\) normalized by \(1-q\) is interior to the convex hull of \(u\) on the circle.
Indeed the strictly positive grid masses use more than \(2m\) distinct points, which affinely span the space since a nonzero real trigonometric polynomial of degree at most \(m\) has at most \(2m\) zeros by multiplication by \(z^m\).
Starting at \(w_0=w\), approximate each interior \(w_{j-1}\) by a finite rational convex combination \(v_j\) of values at previously unused torsion points closely enough that \(w_j=2w_{j-1}-v_j\) remains interior.
Such approximations exist by density of torsion after deleting finitely many points and density of rational coefficients in each finite simplex.
Boundedness gives \(w=\sum_{j\ge1}2^{-j}v_j\).
Scaling these disjoint combinations by \((1-q)2^{-j}\) gives positive rational weights of total mass \(1-q\) with exactly the required grid moments.
All sums converge absolutely and \(c=-1\) violates (3), hence also (2).
This example concerns only the unrestricted cardinality reading of line 37.

### Source scope

I checked the statement and application of each required external input against the local source inspections linked below.
Mil22 applies to the finite splitting fields over both base fields, Con26d to the monic trace polynomial, and The26b Tag 00GQ to the integral inclusion of the integers in the splitting field's ring of integers.
The value group bound uses the degree sum at the restricted prime, independently of lying over.
The measure formula retains the leading coefficient and uses centered Jensen with integrable circle zeros.
I found adequate source evidence for these uses and did not independently audit the original source proofs.
I checked the clarified v10 body before its assessment history, with trailing whitespace normalized to one newline, against the selected decision's SHA-256 `B534FB89F4659623ACFB7FC59BFB390EDB7B9064B736119E71D0258EE8F75A05`.
At the disk center \(t=0\) the factor is constant and the contraction and rationality arguments still apply.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v11 context](../../claims/Yin_C_G1039_v11.md#origin) | I checked the roles of the positive list and trace comparisons. |
| [Finding](#finding) | [v11 statement](../../claims/Yin_C_G1039_v11.md#statement) | I checked the fiber definition, moment quantifiers, finite support qualification, thresholds and distinction between the two denominators. |
| [Finding](#finding) | [v11 averaging](../../claims/Yin_C_G1039_v11.md#averaging) | I checked equivariance, the stabilizer field, all conjugates of the weights and the exact variation equivalence. |
| [Finding](#finding) | [v11 surviving moduli](../../claims/Yin_C_G1039_v11.md#dominant) | I checked the simultaneous corner limit, restricted product, positive coefficient, perturbation errors, rational grid and rounding. |
| [Finding](#finding) | [v11 reciprocal lift](../../claims/Yin_C_G1039_v11.md#example) | I checked irreducibility, trace locations, the largest modulus, every power degree and the asymptotic scale. |
| [Finding](#finding) | [v11 intermediate fields](../../claims/Yin_C_G1039_v11.md#field) | I checked the valuation of each difference, the derivative contradiction and the involution on the totally real subfield. |
| [Finding](#finding) | [v11 total measure](../../claims/Yin_C_G1039_v11.md#size) | I checked the reciprocal contributions, concavity estimate and strict threshold in (7). |
| [Finding](#finding) | [v11 comparison](../../claims/Yin_C_G1039_v11.md#comparison) | I checked the interior sign for denominator one and the linear asymptotic for exact variation. |
| [Finding](#finding) | [C1039 v10 statement](../../claims/Yin_C_G1039_v10.md#statement) | I checked the finite union convention, closed disk of limits and arithmetic interior scope. |
| [Finding](#finding) | [C1039 v10 matrices](../../claims/Yin_C_G1039_v10.md#toeplitz) | I checked the Hermitian completion and the transpose in the limiting operator. |
| [Finding](#finding) | [C1039 v10 corners](../../claims/Yin_C_G1039_v10.md#necessary) | I checked bounded scaled weights and positivity for every fixed compression. |
| [Finding](#finding) | [C1039 v10 disk](../../claims/Yin_C_G1039_v10.md#disk) | I checked the derivative at zero, determinant test, symbol bound and residue signs. |
| [Finding](#finding) | [C1039 v10 residual](../../claims/Yin_C_G1039_v10.md#residual) | I checked the summed perturbation hypothesis and the uniform positive lower bound. |
| [Finding](#finding) | [C1039 v10 grid](../../claims/Yin_C_G1039_v10.md#grid) | I checked the Gram extension, positivity, moment correction and linear grid size for real and rational data. |
| [Finding](#finding) | [C1039 v10 rationality](../../claims/Yin_C_G1039_v10.md#rational) | I checked rational interpolation by approximation, the constant disk factor at the center and all grid conjugates. |
| [Finding](#finding) | [C1039 v10 single node](../../claims/Yin_C_G1039_v10.md#one) | I checked the strict coefficient at a positive node and the sign change for even indices used in the scope test. |
| [Finding](#finding) | [C1039 v10 denominator](../../claims/Yin_C_G1039_v10.md#criterion) | I checked the signed reciprocal target and the strict interior test at fixed positive measure. |
| [Finding](#finding) | [C1039 v10 decision](../../claims/Yin_C_G1039_v10.md#decision-attainable-disk-and-denominator-criterion) | I checked the selected scope and clarified body digest after the mathematical inspection. |
| [Finding](#finding) | [C1039 v8](../../claims/Yin_C_G1039_v8.md#statement) | I checked the contextual zero cost at variation one. |
| [Finding](#finding) | [C904 v31](../../claims/Yin_C_G0904_v31.md#statement) | I checked the contextual comparison with weights obtained from embeddings of a totally real subfield. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I checked the natural logarithmic root formula with leading coefficient and multiplicities. |
| [Finding](#finding) | [C917 v221](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the integral recurrence and the substitution for reciprocal pairs. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked the finite valuation normalization and the degree sum in the intermediate field. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used the 2022 book, Proposition 3.2, Theorem 3.10 and Remark 3.14 for splitting fields, fixed elements and orbits. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic hypotheses of Theorem 4.1 on pages 3–4 at the prime two. |
| [Finding](#finding) | [The26b lying over](../literature/The26b/Yin_U002.md#the26b-u002) | I checked the prime extension at two using the 2026 inspection of Lemma 10.36.17, Tag 00GQ. |
| [Finding](#finding) | [The26b degree sum](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the separate ramification bound in Remark 15.113.6, Tag 09E8, for a finite separable number field. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the normalized local degree calculation underlying the valuation step. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from integral orders to normalized valuations in arXiv v5, Section 2, page 4. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm from arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the one-variable formula from Jensen. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the role of boundary zeros in the electronic edition, Part I, (1.2), pages 3–4. |
| [Finding](#finding) | [C917 v224](../../claims/Yin_C_G0917_v224.md#kernel) | I checked the geometric series for interior Poisson moments and the boundary point mass convention. |
| [Finding](#finding) | [C917 v209](../../claims/Yin_C_G0917_v209.md#moments) | I compared the initial values and induction for the trace recurrence. |
| [Finding](#finding) | [Par88](../literature/Par88/Yin_U001.md#hankel-symbol-conventions) | I checked the sum of indices convention in Chapter 3, pages 29–31. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I checked the Fejér weights against Exercise 26 as attribution for the elementary grid calculation. |
| [Finding](#finding) | [R3476](Yin_R_G3476_v1.md#finding) | I compared the original v10 review scope for the corners and the single positive exterior case after my own checks. |
| [Finding](#finding) | [R3477](Yin_R_G3477_v1.md#finding) | I compared the recorded constant case with the clarified formula in v10 after my own checks. |
