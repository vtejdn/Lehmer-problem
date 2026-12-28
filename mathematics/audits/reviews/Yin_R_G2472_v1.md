---
author: Yin
---

# Independent review of long Gram determinants and denominators of unitary comparisons

<a id="finding"></a>
## Finding on C933 v198

At 2026-12-28T09:22 UTC I found no mathematical gap in the [full argument of C933 v198](../../claims/Yin_C_G0933_v198.md#statement), including (1) through (12) and the stated limits.
I reviewed the entire working candidate before assessment at SHA-256 `DBB63A4447E3C16BEE848B3FB2F885EEB27717E85BA5138814D811405CD34865`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in an isolated context and took no part in proof development.
I formed and reported initial findings from the candidate and the necessary mathematical passages before checking recorded decisions, earlier findings and source evidence.
I received no development discussion, draft or author defense.
This review covers the intermediate Claim, including the mathematical comparisons in its origin, and leaves development history and Task completion outside its scope.

### Successive powers and the available lengths

I read \(b\ge1\) in the definitions of \(B_s(F)\) and \(\gamma_s(F)\), as in v197 and in every use here.
For \(R_s=[I\ C]\) the shift columns have the form \(\begin{pmatrix}-C\\ I\end{pmatrix}U\), where \(U\) is upper triangular with diagonal one.
Thus both Gram determinants equal \(\det(I+CC^*)\), including the empty shift list, and appending remainder columns proves monotonicity of \(B_s\).
Each embedding of the power field extends \(r_a\) times, giving \(m(F_a)=a\,m(F)/r_a>0\).
The \(r_a\) blocks in v197 (2) contribute \(r_a b_a=b\) to the normalization, giving exactly (4).
For a pure substitution the blocks cover every column and the basis change is a permutation, so stripping it preserves measure and the normalized logarithm of the determinant at every integer relative length.

There are \(T/(8\log 2)+O(1)\) disjoint intervals.
The relation \(\log y=(2/3)\log X+\log\log X\) gives \(\log X\asymp T\) throughout.
The count in v197 uses only \(X\) through \(y\) and the sieve cutoff, so its constants and threshold apply simultaneously as the smallest \(y\) tends to infinity.
Summing the lower bounds for the counts divided by \(2y\) proves (3).
After removal of the maximal pure substitution the relative degree \(r_p\) divides \(p-1\).
Since \(p-1\) has exactly one factor of two, a complementary divisor greater than two exceeds the corresponding cutoff, giving (5).

For \(r_p=(p-1)/2\) one has \(pN/b=(p/r_p)\lfloor L/3\rfloor\le L\).
The coefficient of \(\log p\) in (6) is at least \(1/2\), giving at least \(T/16\) before the loss.
Through \(j_*\) steps the measure is at most \(x^{-1+(\log 3)/100}\) and the relative length at least \(4^{-j_*}\lfloor\sqrt{x}\rfloor\).
Since \(1/2-(\log 4)/100>0.48\), each use of the floor estimate is valid by induction.
The loss is \(O(x^{1/4-0.98})\) per step even at \(b=1\).
Thus the successive differences telescope to a bound of order \(T^2\) if the iteration runs its full length, using \(d\lfloor\sqrt{x}\rfloor\le H\).

### The early stop and interpolation

If fewer than \(u\) primes have \(r_p=p-1\) at an early stop, they contribute at most \(u x^{-1/8}=o((\log T)^{-C})\) to (3).
The other primes then give weight \(\gg T^3/(\log T)^C>u\).
If at least \(u\) primes have \(r_p=p-1\), select \(u\) of them and let \(a\) be their product.
For each selected prime the \(r_p\) twists remain distinct after any exponent coprime to \(p\).
Adjoining one prime at a time gives \(r_a\ge\prod_{p\mid a}(p-1)\) independently of the intervals.
Together with \(r_a\le a\) this gives \(0\le\log(a/r_a)\ll u x^{-1/8}\).
All selected primes are odd and have \(1<r_p<p\), so v197 excludes a torsion quotient of order divisible by \(p^2\) for each one.
A collision on the new polynomial would require precisely this divisibility since \(a\) is squarefree.
The selected primes therefore have weight one each after powering.
Also \(a b_a\lfloor L/2\rfloor\le bL\) and \(\lfloor L/2\rfloor\ge x^{0.45}\) eventually, giving (7) with the required direction of comparison.

The first partial sum reaching \(u/2\) is at most \(u/2+1\le u\).
The simultaneous determinant allows unequal block sizes and needs only \(k\ge2\), \(k\mid u\) and \(W\le u\).
The sampling estimate uses \(bu\) points in \(bu/k\) groups and has error \(O(ku)\) after division by \(b\).
Both \(1+u/k\) and every \(p(k+u)\) are at most \(L\) eventually.
The left side is at least \(kuT/8\), while \(k^2+u=2u\), proving the same \(T^2\) bound in this case.
The correction to \(B_H\) is \(O(x^{-1/2})\).

A reciprocal irreducible unit of positive measure has no fixed point under inversion and has even degree and constant term one.
Only with the additional full power degrees did I use v181 (6), at an even \(k\sim(2x)^{1/3}\).
Its length \(d(1+k/2)\) is at most \(H\), so \(\gamma_H\gg ZT\) follows in both regimes.
The projected determinants allow repeated nodes.
At \(s/d\ge e^{24}\), the numerator \(\log(s/d)-12\) is at least \(\tfrac12\log(s/d)\), while \(\log(H/d)\sim T/2\).
The two projection errors used in the lower bound are at most \(2\mu\) and \(O(x^{-1/2})\).
The mean of the first \(s_0-d\) log shift ratios is at most that of the first \(d\), so \(B_{2d}\gg Z\) since \(s_0/d-1\le e^{24}\).
Monotonicity of \(B_s\) and the same uniform correction cover the entire remaining interval, including \(2d\).

### The density and the spectral comparison

For the polar choice, C950 (1) applies since \(|\det A|=1\).
Conjugating the circle variable changes the determinant moduli to characteristic polynomial moduli, and \(m(\chi_A)=\mu+m(C)\ge\mu\).
In the polar decomposition \(A=V|A|\), the operators \(|A|-I\) and \(|A|^2-I\) have identical kernels.
The two terms in \(A^*A-I\) each have rank at most \(\operatorname{rank}(U-A)\), giving the factor three.
Normality makes the singular values exactly the eigenvalue moduli.

For \(0\le a\le T/2\), the chosen length satisfies \(s/d\ge\max(2,e^a)\) and \(s/d\le 2e^a+1/d\) eventually.
Thus \(\log(s/d)\asymp 1+a\), including both endpoints.
The list and minimization in v180 depend only on \(P\) and \(t=200(s+n)\), giving the required independence from the comparator and the bound \(\|\phi\|_\infty\ll M\).
The numerator \(q\chi_U\) has span \(n\) since \(U\) is invertible.
Its resultant with \(P\) is an integer and a common root would force divisibility by \(P\), impossible because \(P\) has an exterior root.
Hence the normalized logarithm of the absolute resultant is nonnegative.
The coefficient of \(A_0\) in the lower bound is at least \(1-1/80\), and the factor multiplying \(A_0\) in the upper bound for \(\gamma_s\) is at most \(1+1/40\).
This retains the entire displacement cost even for unbounded \(n/d\).
The remaining losses satisfy \((1+n/d)\mu\le EM\) and \(2E\|\phi\|_\infty\ll EM\).

The number of nonidentity eigenline rotations of \(UV^*\), counted with multiplicity, is \(\operatorname{rank}(U-V)\).
For one rotation the determinant ratio is \(1-(\xi-1)zv^*W(I-zW)^{-1}v\) by expanding a rank-one change in columns.
In an orthonormal eigenbasis \(h\) is a convex combination of \((1+z\lambda)/(1-z\lambda)\) with \(|\lambda|=1\), so its principal square root is analytic with value one at zero.
On every inner circle \(|h|^{1/2}\le\sqrt2\operatorname{Re}\sqrt h\), whose right side has mean \(\sqrt2\) by analyticity.
Fatou's lemma applies to the nonnegative left side with radial limits off finitely many poles.
Equivalently, on compact arcs off the poles the convergence is uniform, and exhaustion by these arcs gives the bound.
Since the ratio has modulus at most \(2+|h|\), its half moment is uniformly bounded.
Conjugation preserves this unweighted moment, so one may apply the density bound even without any symmetry of the weight.
All logarithms are integrable since the polynomials are nonzero and the density bounded.
The inequality \(\log^+ u\le2\log(1+\sqrt u)\) and concavity give the asserted cost per rotation, including an empty sum for \(r=0\).

Powering preserves Haar probability, and \(|1-z|^{-1/2}\) is locally integrable at one.
Thus numerator and denominator factors in \(C\) each cost \(O(\log(2M))\), even with repetitions.
For bounded \(n/d\) and \(r+b\), one has \(Ee^a\le1\) and total error \(O(1+a)\), absorbed by \((1+a)Z\) as \(\mu\to0^+\).
When \(E\le\mu^\epsilon\), \(a\ge\min(1/2,\epsilon)T\).
The denominator always clears the characteristic polynomial, which is invariant under the change to orthonormal coordinates.

### A change of involution and the scope of the bounds

In \(H_0\)-orthonormal coordinates the two covectors become orthogonal eigenspace components \(w_\pm\).
For \(Sy=-y\), pairing with every vector fixed by \(S\) in the new metric gives the projection \(w_+(w_-^\top y)/(1+h_+)\).
The displayed change is twice this projection added to \(-y\), so \(S'\) is a rational involution in the original coordinates and preserves \(K\).
The product of the squared vector and dual norms, multiplied by \(4/(1+h_+)^2\), equals \(4h_+h_-/(1+h)\).
Right multiplication by \(T_0\) preserves the norm, and \(2\sqrt{h_+h_-}\le h\).
If either component vanishes then \(A=U\) and \(E=0\).
Otherwise \(S\) and \(S'\) have the same fixed space and hence the same determinant, so \(\det(AU^{-1})=1\) forces \(y^*x=0\) in the rank-one representation.
On the resulting plane the squared singular values sum to \(2+\sigma^2\) and have product one, while the orthogonal complement is fixed.
Thus \(2\sinh E=\sigma\).

Factoring out \(I-zU\) from \(I-zA\) gives the coefficients \(-\sigma y^*U^j x\) for \(j\ge1\), of modulus at most \(\sigma\).
Both constant coefficients are one, so at the first discrepancy the quotient coefficient equals the difference of the polynomial coefficients.
Positive total measure guarantees such a discrepancy, whose modulus is at least \(1/q\) without any irreducibility condition.
This proves (11) and excludes bounded \(q\) as \(h\to0\) with positive measure.
For (12) one has \(r\le3\), \(\sigma\ge2E\) and \(\log(1/E)\le2a\) because \(E\ge\mu\).
The resulting logarithmic loss is absorbed in (9).
In the irreducible case \(SAS=A^{-1}\) gives reciprocity, and \(h=O(\mu)\) gives \(\mu\le E\le h/2=O(\mu)\), hence \(a=T/2\) eventually.

I also checked the warning about unrestricted cyclotomic factors.
For fixed admissible \(P\), choose \(j\ge1\) with \(\operatorname{Re}\big((w_i/|w_i|)^j\big)>1/2\) for every reflected root \(w_i\), by placing successive vectors of powers in finitely many products of arcs of length less than \(\pi/3\) and taking a difference of exponents in one box.
The minimizing nodes \(b_i=e^{-s_i}w_i\) satisfy \(s_i\le0.04\) by v176 (2).
For \(C=(1+X^j)^N\) the weighted log integral is \(N d^{-1}\sum_i\log|1+b_i^j|\), with each summand bounded below by a positive constant depending on \(P,j\) uniformly in \(N\).
Indeed the Poisson formula for \(1+\rho X^j\) passes to \(\rho\uparrow1\) by \(|1+\rho z^j|^2\ge\rho|1+z^j|^2\) on the circle and integrability of the logarithm.
This example allows the density to vary with \(n=d+jN\).
One can take \(A\) diagonal with spectrum given by \(PC\), use its polar factor for \(V\) and replace only the entries corresponding to \(P\) in \(V\) by ones to obtain \(U\).
Then \(E=\mu\), \(q=1\) suffices and \(r\le d\) for every \(N\).
Finally, \(x^{1/3}T=o(x^{1/2})\), and the latter order in C960 concerns the log determinant of the path splitting, whose lattice index is identified by the difference coordinates.
The comparison identifies no such index for an arbitrary rational spectrum and supplies no positive lower bound for \(\mu\) alone.

### Evidence and limits

I checked the selected decisions and applicable finding bindings for [v197](Yin_R_G2458_v1.md#finding), [v181](Yin_R_G2306_v1.md#finding), [v180](Yin_R_G2305_v1.md#finding), [C950](Yin_R_G2428_v1.md#finding), [C957 v5](Yin_R_G2448_v1.md#finding), [C958](Yin_R_G2452_v1.md#finding) and [C960](Yin_R_G2467_v1.md#finding).
I also checked the supporting passages and applicable bindings for [v178](Yin_R_G2303_v1.md#finding), [v176](Yin_R_G2301_v1.md#finding) and [v172](Yin_R_G2297_v1.md#finding).
The mathematical bodies with one final newline match the digests in those findings, ending before the later attribution sections of C950 and C957 and before assessment in the other cases.
I used these established results at their recorded scopes without repeating the full earlier proof chains.
In particular, v180 (1) and (2) are independent of its later conditional arithmetic application.

The source records support the total measure, circle zeros, resultant convention and prime estimate used here.
I used Kedlaya's Theorem 4 at its recorded statement depth with ineffective constants.
Ford's grouping and the determinant lemma supply attribution, with the sieve estimate proved in v197 and the rank-one identity verified by column expansion.
The finite-dimensional diagonalization used here also follows from the recorded Schur triangularization since a unitary triangular matrix is diagonal by orthonormality of its columns.
I found no unresolved substantive source input at these interfaces.
I did not inspect the original source proofs anew or undertake a priority search.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v198.md#origin) | Mathematical comparisons with the short determinant and the density method. |
| [Finding](#finding) | [Long determinants](../../claims/Yin_C_G0933_v198.md#statement) | Quantifiers in (1) and (2), positive degree, normalization and the two sets of polynomial hypotheses. |
| [Finding](#finding) | [Prime ranges](../../claims/Yin_C_G0933_v198.md#primes) | Uniform count, inverse prime weight, arbitrary powers and the three alternatives in (3) through (5). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0933_v198.md#iteration) | Every intermediate step of (6), rounded lengths, measure growth and the full iteration. |
| [Finding](#finding) | [Early stop](../../claims/Yin_C_G0933_v198.md#weight) | Both cases of (7), simultaneous removal across intervals and all lengths in the weighted estimate. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0933_v198.md#interpolation) | Both growth rates, repeated projected nodes, correction terms and endpoints through twice the degree. |
| [Finding](#finding) | [Unitary comparison](../../claims/Yin_C_G0933_v198.md#comparison) | All hypotheses of (8) and (9), polar and normal choices, rank, factor costs and the fixed exponent consequence. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0933_v198.md#density) | Span and resultant, dependence of the weight, full displacement term, half moments and logarithmic costs. |
| [Finding](#finding) | [Involutions](../../claims/Yin_C_G0933_v198.md#involution) | The new form and operator, vanishing components, singular values and all three conclusions (10) through (12). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v198.md#scope) | Small cost, unbounded extra factors, comparison with path determinants and why a uniform gap remains open. |
| [Finding](#finding) | [Short bound](../../claims/Yin_C_G0933_v197.md#statement) | Positive degree, remainder identity and the uniform logarithmic conclusion for arbitrary power degrees. |
| [Finding](#finding) | [Power bases](../../claims/Yin_C_G0933_v197.md#powers) | Measure and relative degree in (2), every admissible length and equality under substitution. |
| [Finding](#finding) | [Sieve](../../claims/Yin_C_G0933_v197.md#sieve) | Independence of the count from the polynomial, dyadic scales, grouping and absolute error. |
| [Finding](#finding) | [Removal](../../claims/Yin_C_G0933_v197.md#stripping) | Degree divisors, exclusion of a second prime power in a torsion quotient and the tower argument in (11). |
| [Finding](#finding) | [Fiber volume](../../claims/Yin_C_G0933_v197.md#fibers) | Inequality (9) for every admissible length with the stated radial loss. |
| [Finding](#finding) | [Remainder blocks](../../claims/Yin_C_G0933_v197.md#arithmetic) | Unequal block sizes, weights, dimensions and the coprimality hypotheses of (4). |
| [Finding](#finding) | [Sampled lengths](../../claims/Yin_C_G0933_v197.md#lengths) | The sampling estimate (5) with a positive multiple of the group size. |
| [Finding](#finding) | [Angular projection](../../claims/Yin_C_G0933_v181.md#statement) | Finite estimates (1) and (3) with repetitions and the second asymptotic estimate of (6) at full power degrees. |
| [Finding](#finding) | [Shift ratios](../../claims/Yin_C_G0933_v181.md#shifts) | Nonincreasing ratios and normalization of the average in (9). |
| [Finding](#finding) | [Common density](../../claims/Yin_C_G0933_v180.md#statement) | The same density for every input in (1) and (2), arbitrary span and allowed determinant lengths. |
| [Finding](#finding) | [Polar comparison](../../claims/Yin_C_G0950_v1.md#polar) | Equation (1) at determinant modulus one and the lower bound on singular value cost. |
| [Finding](#finding) | [Rotation](../../claims/Yin_C_G0957_v5.md#rotation) | Factorization into eigenline rotations, determinant identity and positive real part for one step. |
| [Finding](#finding) | [Two forms](../../claims/Yin_C_G0958_v1.md#statement) | Integral involutions, positivity, definition of cost and the allowed identity case. |
| [Finding](#finding) | [Path estimate](../../claims/Yin_C_G0960_v1.md#pencil) | Comparison only with the index and determinant in (15) for the path symmetric part. |
| [Finding](#finding) | [Shift columns](../../claims/Yin_C_G0933_v178.md#inputs) | Complex remainder and shift determinants, including the empty determinant. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v178.md#sample) | The group selection and factorial estimate before specializing the relative length. |
| [Finding](#finding) | [Displaced nodes](../../claims/Yin_C_G0933_v176.md#statement) | Poisson density, allowed reflected lists and uniform individual displacements in (2). |
| [Finding](#finding) | [Poisson means](../../claims/Yin_C_G0933_v172.md#fibers) | Kernel expansion and evaluation for factors strictly inside the convergence range. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of v1, total natural logarithm, integrability and the one-variable formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with integrable boundary zeros for determinants with constant term one. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 and the monic product convention with multiplicities. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 on printed page 3 for the reduced classes in the sieve. |
| [Finding](#finding) | [For23](../literature/For23/readme.md#sieve) | Grouping on page 16 as method attribution. |
| [Finding](#finding) | [KS20](../literature/KS20/readme.md#rank-one) | Matrix determinant lemma on page 4 of arXiv v2 as attribution for the column expansion. |
| [Finding](#finding) | [Axl24](../literature/Axl24/readme.md#schur) | Theorem 6.38 in the fourth edition for finite-dimensional complex inner product spaces. |
