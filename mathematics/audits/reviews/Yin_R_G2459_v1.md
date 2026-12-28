---
author: Yin
---

# Independent review of large minors in one presentation

<a id="finding"></a>
## Scope and finding

At 2026-12-28T08:08 UTC I found no mathematical gap in the [orbit estimate](../../claims/Yin_C_G0958_v3.md#statement), its proof or the applications through (9).
I checked the entire candidate before assessment at SHA-256 `050D13A1EF1E6E30C6D3A12A14D141B5D09B7229C2DA1DD290A5FA16A282D204`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in an isolated context outside proof development.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before reading assessment histories, prior findings or source inspections.
I then checked the decisions, applicable review bindings, supporting arguments and source evidence.
This review covers the intermediate Claim, including the mathematical comparison in its introduction, and excludes development history, administrative authority and Task completion.

### Orbit volumes and lengths

For any selected times, remove the common power at the first time, whose action on the top exterior power has absolute determinant one.
Starting with the last vector, the step at index \(i\) advances all later columns by \(j_i-j_{i-1}\) and inserts the new column at time zero.
Its exterior degree before insertion is \(d-i+1\), so the total exponent is \((j_d-j_1)e\) by submultiplicativity.
The zeroth exterior power ensures \(e\ge0\), and for \(d=1\) there is no insertion.
The squared volume is the squared coordinate determinant times \(\det G\).
The characteristic recurrence identifies the column matrix with the first orbit block times \(R_s(P)\) even for a singular block or repeated factors.
Summing the squared minors therefore gives (1), including \(s=d\) and \(x=0\).
Transposition in the two orthonormal coordinate systems preserves all singular values.
For irreducible \(P\) the annihilator of a nonzero rational vector has monic generator \(P\), so every nonzero integer vector on either lattice has absolute orbit determinant at least one.
The earlier normal calculation uses a Vandermonde determinant after unitary diagonalization, an assumption absent here.

At \(s=2d\) the loss from \(d^{-1}\log D_{2d}\) to \(\log F_{2d}\) is at most \(\log 4+4e\).
This preserves both diverging lower bounds in C933 v197 for bounded \(e\).
The stronger one retains the count of at least \(c_0\mu^{-2/3}\) primes for fixed \(c_0>0\) in its specified interval with relative degree \(1\) or \(p-1\) after removing the maximal pure substitution.
The uniform estimate concerns the original polynomial and has no such condition.

In (3) the even degree, reciprocity, constant term one and preservation of degree under every positive power give precisely the hypotheses for the joint lower estimate of C933 v178.
The zero remainders of the shifts and their unit triangular bottom block identify both conventions for \(D_s\).
For \(h=s\) the finite comparison of C933 v181 applies eventually because \(s/d\to\infty\).
Its two nonnegative terms \(A_h-K_h(\log(h/d)-12)\) and \(K_h(\log(h/d)-12)\) come from the same partition even when the shorter length is below \(h\).
The logarithms of the two lengths contribute respectively \((1+o(1))\log k\) and \((2+o(1))\log k\) to \(\Lambda\), and \(\rho=O(\mu p_S)=o(1)\).
The maximum of the two coefficients tends to \(3/a\) for each fixed \(0<a\le2\), including equality of the limiting coefficients at \(a=2\).
Thus \(\log D_s/d\ge(a/2-o(1))\tau\) directly from the finite upper comparison and the joint lower bound.
The binomial loss is \(O(\log k)\) and the expansion loss is \(o(\tau)\) under exactly the stated hypothesis on \(e\).
Bounded \(e\) suffices for \(a=1\), and \(e=O(\mu)\) suffices for \(a=2\) since \(\mu k^3\to2\).

### Weights and both forms

For a finite list, repeated labels contribute zero to the sampled determinant and every subset of \(d\) distinct labels has \(d!\) orderings.
Applying Cauchy–Binet to the columns \(\sqrt{w_i}z_i\) gives the stated expectation.
Summing (1) gives \(F_s(P,e)\sum_i w_i I_A(z_i)^{2/d}\le\operatorname{tr}(GH)/(\det G)^{1/d}=d\kappa(\det H)^{1/d}\), giving (4) after division by \(W\) and the indicated normalization.
The eigenvalues of \(G^{1/2}HG^{1/2}\) give both bounds on \(\kappa\), and integrating \(\log t\) from \(1\) to \(d\) gives the factorial estimate.
In the irreducible case every nonzero orbit spans a full rank sublattice, so containment in a common invariant sublattice multiplies the lower bound on the absolute determinants by its index.
The integral characteristic recurrence with unit constant term also expresses the inverse as an integral polynomial in the matrix.

For \(H\) the rank one comparison in C958 v1 gives the required bound on every exterior power.
For \(K\), right composition with the \(K\)-isometry \(T\) preserves the norms and \(K^{-1}\le H^{-1}\) gives \(\|S^\top v\|_{K^{-1}}^2\le v^\top H^{-1}v\).
The squared singular values of \(S\) in \(K\) thus have at most one entry above one and none above \(1+h\).
The matrix \(P(A)\) is singular over the rationals because a root of \(P\) is an eigenvalue of \(A\).
Any nonzero rational vector in its kernel has annihilator generated by the irreducible \(P\), also when that factor occurs repeatedly in \(\chi_A\).
The intersection lattice is preserved in both directions and \(C\) is an isometry from its restricted metric into the ambient space.
The projected columns still represent \(C^\top M C\) after deletion of zeros, giving full rank and \(\kappa=1\) for the dual restriction.
Their root mean square determinant is at least \(J_0\exp(-d/2)F_s(P,c)^{d/2}\) whenever the common sublattice has index \(J_0\), with \(J_0=1\) always available.
This proves both rates in (5) for that statistic and the maximum, with no bound inferred on unprojected minors in the reducible case.
For irreducible \(\chi_A\) the dual estimate with the nonzero integer vector \(v\) also gives the stated determinant restriction on \(H\).

### Restriction and polynomial multiplication

In (6) the primitive intersection lattice extends to a unimodular basis, preserving all absolute full minors and the inverse Gram convention.
The complementary principal minor formula gives (7) before the inequality.
Each nonzero full minor contains a projected basis, each such basis admits at most \(\binom Nd\) completions, and the sum of squared integral projected minors dominates the number of these bases.
This includes the single empty basis when \(d=r\).
The matrix \(G^{1/2}Y\) has orthonormal rows, so \(G^{1/2}YL\) has at most \(d\) nonzero singular values, each at most \(\|L\|\).
Its squared Frobenius norm is therefore at most \(d\|L\|^2\).
Summing (1) in the restricted metric and using (7) now gives (6) for real combinations, including vanishing orbit determinants.
The last inequality uses \(\binom Nd\le(\exp(1)N/d)^d\).

The common list gives a cyclic power basis on the quotient.
It need not be a basis of the entire quotient lattice, but the companion matrix acts invertibly on the integral coordinate lattice and the fixed complementary determinant cancels in each quotient minor.
The shift of \(YY^\top\) replaces the first square by the final square.
Lifting quotient functionals bounds the final leverage by \(h\), so the dual exterior estimate gives \(E_G(B)\le c\).
Multiplication by \(D\) identifies the quotient by \(P\) with the subspace of multiples of \(D\) modulo \(PD\) by cancellation in the polynomial ring.
Division by the monic integral \(D\) gives the claimed saturated basis even if \(P\mid D\).
The orbit matrix represents multiplication by \(X^j U\) modulo \(P\), which has distinct roots in characteristic zero.
Evaluation at those roots gives absolute determinant \(J_P(U)>0\) because the product of the roots of \(P\) has modulus one.
All \(N-l\) shifts fit in length \(N\), so orthogonality of the monomials on the circle bounds the operator norm of the coefficient matrix by the circle supremum of \(f\).
Substitution in (6) proves (8) even at \(l=N-1\).

In (9) positive measure excludes every torsion root of the irreducible \(P\).
The product \(f\) of binomials has circle supremum at most \(2^t\), and \(U=f/D\) is integral with nonzero integral multiplication determinant.
Using \(N-l\ge\eta N\) in (8) gives the stated additive constant after taking half the logarithm.
For bounded \(\Delta\), the two growth estimates follow from (2) and from (3) with \(a=1\), respectively.
They constrain such divisibility certificates and supply no universal choice of \(f\) or contradiction for arbitrary involutions.

### Source checks and limits

I checked the selected decisions and the relevant findings for [the common list](Yin_R_G2452_v1.md#finding), [the joint lower bound](Yin_R_G2303_v1.md#finding), [the grid comparison](Yin_R_G2306_v1.md#finding) and [the uniform estimate](Yin_R_G2458_v1.md#finding).
Each recorded candidate hash matches its mathematical body before assessment with one final newline.
I used those results at their stated scopes, including the reviewed grid and sieve estimates, without a new audit of all their antecedents.
The corresponding body hash for C926 v1 differs from the original candidate hash in [R1491](Yin_R_G1491_v1.md#finding).
I checked the current singular value formula directly in singular vector bases and the comparison in the current normal case directly from the orbit matrix in the eigenbasis.
Neither use depends on the filtration or its source discussion.

I found no missing substantive source input for this argument.
The retained inspections give the total natural logarithm in [Den09](../literature/Den09/Yin_U001.md#mahler-measure), the rectangular determinant identity in [Kni14, (1)](../literature/Kni14/readme.md#edition) and the monic product convention in [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions).
The prime estimates use [Kedlaya, Theorem 4, printed page 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at statement depth, including modulus one and the uniform reduced residue class error in C933 v197.
The [grouping in Ford, page 16](../literature/For23/readme.md#sieve) supplies methodological attribution in that input.
I did not recheck original source proofs, derive an effective threshold or review any claim of novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0958_v3.md#origin) | Mathematical comparison with the earlier common list and the hypotheses needed to isolate a factor. |
| [Finding](#finding) | [Orbit estimate](../../claims/Yin_C_G0958_v3.md#statement) | All real vectors, positive definite metrics, integer lengths at least the degree, duality and irreducible minima. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_G0958_v3.md#wedge) | Interval exponent, repeated factors, singular blocks, Cauchy–Binet and comparison with normal maps. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0958_v3.md#scale) | Both rates at twice the degree and the fixed range of exponents through two in (3). |
| [Finding](#finding) | [Positive weights](../../claims/Yin_C_G0958_v3.md#weights) | Arbitrary finite spanning lists, independent sampling, distortion, factorial and sublattice factors in (4). |
| [Finding](#finding) | [Two forms](../../claims/Yin_C_G0958_v3.md#forms) | Both exterior norms, all irreducible factors, projection, both minor statistics in (5) and the dual test on the added vector. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0958_v3.md#subspace) | Real combinations in (6), the primitive lattice, projected basis count and full dimension in (7). |
| [Finding](#finding) | [Filter](../../claims/Yin_C_G0958_v3.md#filter) | All admissible real multipliers, repeated factors, leverage, saturation, multiplication determinant and norm in (8). |
| [Finding](#finding) | [Cyclotomic factors](../../claims/Yin_C_G0958_v3.md#consequences) | Degree margin, product supremum, both asymptotic consequences of (9) and the remaining obstruction. |
| [Finding](#finding) | [C926 v1 norms](../../claims/Yin_C_G0926_v1.md#statement) | Singular value products in every exterior degree, including zero. |
| [Finding](#finding) | [C926 v1 normal case](../../claims/Yin_C_G0926_v1.md#ranks) | Comparison with the Vandermonde orbit volume in an orthonormal eigenbasis. |
| [Finding](#finding) | [C933 v178 determinants](../../claims/Yin_C_G0933_v178.md#statement) | Remainder normalization, even parameters and the joint part of (A). |
| [Finding](#finding) | [C933 v178 identity](../../claims/Yin_C_G0933_v178.md#inputs) | Shift and remainder determinants agree for monic polynomials with multiplicities. |
| [Finding](#finding) | [C933 v178 primes](../../claims/Yin_C_G0933_v178.md#primes) | Prime sums and coefficients in the lower bound for the joint quantity. |
| [Finding](#finding) | [C933 v181 finite comparison](../../claims/Yin_C_G0933_v181.md#statement) | Equation (4) at all admissible grid lengths under the power degree hypothesis. |
| [Finding](#finding) | [C933 v181 joint estimate](../../claims/Yin_C_G0933_v181.md#joint) | Weighted decomposition in (15) with the same partition even below the grid length. |
| [Finding](#finding) | [C933 v181 parameters](../../claims/Yin_C_G0933_v181.md#scale) | Both contributions to (16) and the error tending to zero. |
| [Finding](#finding) | [C933 v197 estimates](../../claims/Yin_C_G0933_v197.md#statement) | Uniform bound for all shrinking irreducible units and the stronger conclusion with the additional prime count. |
| [Finding](#finding) | [C958 v1 setting](../../claims/Yin_C_G0958_v1.md#statement) | Integral isometries of the two forms and the normalization of the cost. |
| [Finding](#finding) | [C958 v1 expansion](../../claims/Yin_C_G0958_v1.md#bound) | Rank one bound for all exterior degrees in the first metric. |
| [Finding](#finding) | [C958 v1 quotient](../../claims/Yin_C_G0958_v1.md#columns) | Signed orbit, periodic complement, integral polynomial and power basis. |
| [Finding](#finding) | [C958 v1 leverage](../../claims/Yin_C_G0958_v1.md#length) | Lift of quotient functionals in the first inequality of (5). |
| [Finding](#finding) | [C958 v1 minors](../../claims/Yin_C_G0958_v1.md#minors) | Ratio of full determinants controlling every quotient minor. |
| [Finding](#finding) | [C958 v1 comparison](../../claims/Yin_C_G0958_v1.md#records) | Earlier bound on actual orbit columns of an irreducible quotient. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | Cauchy–Binet in the real transpose convention of (1) on page 1. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with multiplicity and the monic root formula. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Monic evaluation product and circle supremum conventions. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at statement depth for the prime estimates in the determinant inputs. |
| [Finding](#finding) | [For23](../literature/For23/readme.md#sieve) | Attribution of separate truncation by groups in C933 v197. |
