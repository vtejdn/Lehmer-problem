---
author: Yin
---

# Integral positive weights and shortened approximation to a reciprocal square

## Finding

At 2026-12-27T09:38 UTC I found no mathematical gap in the entire working candidate [C345 v990](../../claims/Yin_C_G0345_v990.md#statement) at SHA-256 `F60E44A0F65BFB7FDA7DDD04CCF843E693DE435525E6373925DE0EA26C80572C`.
The obstruction holds for every fixed \(\delta>0\) in (2), and the positive construction works for every fixed \(L\) under the stated condition on complex fibers.
The short multiple converse controls \(B\) at \(r=0\), and the Salem example excludes strict positivity at bounded cost for every width.
Both example families have total logarithmic measures bounded away from zero.
This intermediate review gives no Task verdict.

Sheng Yin is the human record author.
I served as a separate Codex reviewer in a fresh context with no role in developing or repairing the proof.
I received the fixed candidate, review scope, human requirements and the main agent's startup facts.
I formed my initial findings from the candidate and the mathematical statements and arguments of its cited inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings, source evidence and the cited proofs lying after older decision tables.
I received no proposer discussion or author defense.
The digest identifies the entire working file, and this finding covers that revision alone.

### Reduction and the coefficient bound

Removing a Laurent monomial leaves absolute values unchanged on the circle.
The centered circle formula after this removal gives the leading coefficient and every root contribution with its multiplicity, including zero contribution and an integrable logarithm at a circle root.
It gives both nonnegativity on integral inputs and \(\mu(X)\ge\log|X(0)|\) when the constant term is nonzero.
The integrand defining \(B\) is nonnegative and positive off a finite set, and its mean is an integer by coefficient extraction.

In v988 the interval for \(h\) has length \(m/(n(n-1))>2\), so an odd choice exists and is coprime to the power of two \(m\).
The inequalities \(n-1<m/h<n\) and \(n^3\le m<2n^3\) give both growth estimates used here.
The translate of \(P\) reduces to \(z^{2m}\) modulo two and has constant term \(-14\), giving irreducibility.
In the root calculation the quadratic in \(\cos(h\phi)\) is strictly convex since \(\tanh(mu)>\tanh(hu)\) for \(u>0\).
The quadratic takes its larger endpoint value at \(1\), and the difference \(2\cosh(mu)-4-12\cosh(hu)\) increases through zero because \(m>6h\).
Equality at the largest modulus forces both phases \(h\phi,m\phi\) to vanish modulo \(2\pi\).
Transitivity then excludes collisions of distinct conjugates under every positive power.
The exterior root gives positive measure, the five term gap gives a uniform lower bound and the sum of the coefficient squares is \(90\).
For the comparison with v989, a denominator with zero constant term belongs to the span of \(z,\ldots,z^d\) and is orthogonal to that span for the weight \(|P|^2\).
Positive definiteness forces the denominator to vanish, and truncation forces the numerator to vanish as well.
The full order is \(4m+1\), and retaining a fraction \(1-\lambda\) for any fixed \(0\le\lambda<1/4\) leaves order at least \((3+\delta)m\) eventually for \(0<\delta<1-4\lambda\), even allowing integer rounding.

Failure of divergence gives a subsequence of actual pairs with bounded measure sum by choosing pairs with cost at most one above each finite infimum.
The equal nonzero constants make the common divisor invertible at zero over the rationals, and removing it reduces the sum by twice its nonnegative measure.
The degree cap gives \(e\le1\).
Removing \(P^e\) from both sides leaves \(X,Y\) coprime since \(P\nmid Y\) and the reduced \(D,A\) are coprime.
Primitivity of \(P\) preserves the joint content, and the measure sum changes from the reduced sum by \((2-2e)\mu(P)\).
The degree bound \(7m\) and contact fraction \(3/7\) are uniform.

For \(u=X(0)=Y(0)\), dividing both polynomials by \(u\) gives constant terms one and nonnegative bounded measures.
The actual degrees give a normalized resultant loss at most \((\deg X+\deg Y)\log|u|/(7m)\le2\log|u|\), including when \(Y\) is constant.
Thus v961 (1) with approximant \(1/1\) bounds the joint height, and restoring \(u\) adds only \(\log|u|\).
I checked the sign of the resultant in the energy bound, the lower mass estimate for the variable Poisson radius and the absorption in that comparison.
The two errors multiplying the unknown height can be made small in succession at the fixed fraction, independently of \(m\).

In v983 (6) the bounded presentation follows from C147 v199 for any nonzero integral pair of bounded joint height.
The descent of C934 v12 starts from that presentation.
A common primitive factor of positive measure gives a nontorsion root and a bounded character relation on a common zero set of codimension at least two after the lifted gcd is removed.
Factoring the exponent map through the quotient by that primitive relation preserves the images of both original lifted polynomials and decreases the rank with finite branching.
At termination integral coprimality of \(X,Y\) forces the same integral Laurent multiplier on both, even at integer primes.
Removing its content and signed monomial leaves a monic cyclotomic product \(C_0\).
These steps require no recurrence or volume hypothesis on the present pair.

Each root of unity excludes at most one scalar in \(X+\gamma Y\).
Choosing \(\gamma\) outside that countable set makes the full torsion divisor of \(C_0(X+\gamma Y)\) exactly \(C_0/C_0(0)\), including repeated factors.
C147 v126 applies to complex coefficients through its bordered minors, rational minimal vanishing blocks and multiplicity layers.
The signed binomials and their inverses cost at most \(7m+1\) each through degree \(7m\), irrespective of their exponents or rotations.
This controls the whole of \(X\), and its coefficients below \(m-h\) equal those of \(D\) because \(P^{2-e}\equiv1\bmod z^{m-h}\).

### The two rows and the return to the constant term

For \(1\le j\le T\) both tested degrees are at least \(2m+h\) and the larger is at most \(3m+\min(\delta,1)m/3<q\).
The index \(-m+jh+h\) is negative eventually, and \(d_{3m+jh}=0\).
Expanding the full square therefore gives the two displayed rows even after the initial cancellation.
Convolution with \(b\) and \(2a\) needs only rows \(j-2,\ldots,j+2\).
On \(3\le j\le T-2\) it cancels \(U\), and the surviving \(G\) indices are all positive.
The coefficient of \(E\) is \((a^2+2)^2-4a^2=a^4+4\).

The recurrence uses indices through \(T+2\), where \((T+2)h<m-h\) eventually.
Hence the two end intervals of \(gE^\circ\) have bounded cardinality and coefficients \(O(m^J)\).
The positive minimum of \(g\) on the circle gives a fixed closed annulus free of zeros, so the two coefficient contours give geometric decay of the inverse in both directions.
The eight indicated indices have distance at least \(T/2-9\) from the end intervals.
Since \(T/\log m\to\infty\), all eight coefficients have modulus less than one eventually and are integers.
For a zero block beginning at \(i\), row \(i+3\) uses exactly the range \(i-1,\ldots,i+7\) with coefficient \(6^4\) at \(i-1\).
These rows remain available down to \(i=1\), forcing \(E_0=D(0)=0\).
Removing an initial monomial from a different pair would consume its order of contact.

### Prescribed Fourier coefficients and positivity

For each \(\tau\ne0\) a row combination of the matrix in the candidate lists every coefficient of \((\sum c_jy^j)W(y^{-1},\tau)\).
The possible exponents lie in \([-L-p,L+p]\).
The Laurent ring over \(\mathbb C\) is a domain, so a nonzero fiber gives full row rank.
After clearing powers of \(t\), a common divisor of the maximal minors can have roots only at zero.
It is a unit up to scalar in the rational Laurent ring, and the Bézout combination of the inserted adjugates gives \(MJ=I\).
The columns \(k+p\) also give the stated triangular inverse when \(w_{-p}\) is a nonzero constant.
A zero fiber anywhere in \(\mathbb C^*\) would contradict the identity for \(j=0\).
The argument includes \(L=0\) and \(p=0\).

On the torus \(Q_N\ge1/C\) even at a zero of \(W\).
For each circle parameter the zero set in \(y\) is finite, so bounded convergence sends the continuous decreasing means \(u_N\) to zero.
Compactness gives uniform convergence by the nested open covers in the proof.
Nonnegativity bounds every prescribed Fourier coefficient of \(R_N\) by this same mean.
The fixed finite number of columns and the uniform bound on the Laurent entries of \(J\) give \(\|E_N\|_\infty=o(1)\).
Simultaneous inversion sends the prescribed row \(j\) to row \(-j\) evaluated at \(t^{-1}\), which preserves the identities by symmetry of \(W,R_N\).
Rational coefficients make this inversion conjugation on the torus.
Averaging therefore gives a real correction of norm below \(1/(2C)\) for a single sufficiently large \(N\).
Clearing denominators by one positive integer scales the central coefficient to that same integer \(B\) and preserves strict positivity.

Every remaining exponent after substitution has absolute value at least \((L+1)m-J_0h>Lm\) eventually.
Collisions outside the prescribed interval cannot enter it, and the fixed support of \(K\) gives linear width.
For the five term family the specialized square is \(z^{-2m}P^2=|P|^2\), and \((2+16)^2=324\) suffices.
The mixed integral against \(V-1\) vanishes by the specified coefficients, while the integral against \(|V-1|^2\) is positive for \(V\ne1\).

### The integral pair and the cost of a weight

The symmetric extreme coefficients of \(H\) give \(\deg D=2s\) and \(D(0)\ne0\), including \(s=0\).
With \(u=d+s\), reciprocity gives \(P^2D=z^u F\), so the truncation \(A\) has degree \(u\), leading coefficient \(B\) and constant coefficient \(D(0)\).
The next \(r\) coefficients vanish, giving contact of order at least \(u+r+1\).
Symmetry gives \(2\operatorname{Re}A^*=B+F\) on the circle.
The harmonic lower bound \(B/2\) on the disk excludes zeros of the reversal there, placing every root of \(A\) strictly inside.
The exterior root of \(P\) excludes divisibility.
The root formula now gives \(\mu(A)=\log B\), and logarithmic concavity applied to \(F\) gives \(2\mu(P)+\mu(D)\le\log B\) with boundary zeros allowed.
Taking \(L=2\) gives \(r=d\), so (2) rules out both degree bounds being below \(d+h\) infinitely often at this bounded cost.

For the \(v\) nonzero terms ordered by increasing integer frequency, JKS24 gives \(B=\|F\|_1\ge\sum_{j=1}^v |b_j|/(26(j+1))\).
Here the frequencies may include zero and negative integers, and each listed coefficient has modulus at least one.
Thus \(52B\ge\sum_{j=1}^v1/j\ge\log(v+1)\), while each coefficient is bounded by \(B\) by integration.
Shifting by \(d+s\) preserves length and puts the product in \(\mathbb Z[z]\) with degree at most \(2(d+s)\) and a factor \(P\).
Bounded cost would bound \(h(U,1)\) by the logarithm of the maximum of one and the length bound in (8).
In v985 (2) the multiplicities of \(P\) differ, \(P(0)\ne0\), and \(d/(2(d+s))\ge1/(2+2K_0)\) at the indicated widths.
This contradicts positive measures tending to zero on any bounded cost subsequence.
The record application uses only that a strict minimum below \(\log 2\) has unit content, nonzero constant term and no factor of lower degree carrying positive measure.

### The two converses and the Salem example

For \(R=PQ\) the weight \(|Q|^2\) gives width at most \(\deg Q\) and cost \(\sum_i|R_i|^2\le\ell(R)^2\) by orthogonality.
It is strictly positive exactly when \(Q\) has no circle zero.
The additional coefficients are the autocorrelations \(\sum_i R_iR_{i+j}\), and \(1-3z+z^2\) gives \(-6\) at lag one.

For a minimal rational dependence on \(l\) powers, nonvanishing of \(\alpha\) gives \(l\ge2\) and minimality gives rank \(l-1\).
The matrix of all conjugates has the same rank by invertibility of the Vandermonde change of basis.
The vector of signed maximal minors on independent rows spans its kernel and has algebraic integer entries by monicity.
An integral combination of the entries of the primitive vector \(c\) equals one, so the common scalar \(\gamma\) of the minors is a nonzero algebraic integer.
Every determinant term uses each selected row once with exponent at most \(K_1d\).
Averaging logarithms over embeddings drops a nonnegative norm contribution and each row contributes at most \(K_1d\,\mu(P)/d\).
This gives \(\max_i|c_i|\le(l-1)!\exp((l-1)K_1\mu(P))\).
Monic division gives an integral multiple on that sublist with the original degree cap and bounded length for bounded \(l,K_1,\mu(P)\).
This construction can change the coefficients and support of the given multiple.

For \(q=2\) the divisor bound in C147 v93 is \(64q^2=256\).
The multinacci comparison leaves at most one exterior root, and the signs at one and two and the limit at fixed \(1<x<2\) give that root and its convergence to two.
For a torsion root \(x\), the identity expressing \(x\) in \(y=x^m\) gives equal cyclotomic fields.
Equality of totients and even \(m\) make the order of \(y\) odd and the order of \(x\) at most twice as large.
Squaring \(y\) sends \(x\) to \(\pm x^2\), giving a nonzero equation of degree at most eight for \(y\).
For \(t=\operatorname{ord}(y)\) this gives \(t\le2\varphi(t)^2\le128\), so the order of \(x\) is at most \(256\).
The divisibility condition on \(m\) forces \(x^m=1\) and then \(x=1\), contradicting \(P(1)=4-2m\).
Reciprocity and the unit constant term place both off-circle roots in one factor, and Kronecker excludes every other factor.
The unique exterior conjugate retains its degree under powering.

Multiplication by \(z-1\) gives the displayed \(R(z^m,z)\) of length at most eight.
For bounded cost, (8) bounds \(F(1)=(4-2m)^2H(1)\) independently of width.
Integrality and nonnegativity force \(H(1)=0\) eventually.
The coefficients \(\tau-1,\tau-2\) cannot vanish together, also with \(\tau\) replaced by its inverse, so the product defining \(W\) has every required nonzero fiber.
The substitution \(L=2,h=1\) gives the central value and the whole gap through \(2m=d\).
The factor \(|z-1|^2\) adds at most one to the width and supplies the forced zero.

### Source scope

I found the local source evidence sufficient for the uses above.
Den09, Section 1, Hay59, Part I, Section 1.2, formula (1.2), and Smy08, Sections 1–2, support the stated conventions.
Only absolute height of an algebraic number introduces division by degree.
I used the monic criterion of Con26d, Theorem 4.1, and DS17, Theorem 2 at five terms, through the v988 input.
For the presentation and factor arguments I checked the hypotheses of BMZ07, Theorem 4.1 with trivial twists, and Bil97, Theorem 1.1 in dimension one.
For JKS24 I used arXiv:2303.10919v2, Theorem 1.1(i) on page 3 and the integer period identity on page 4 at statement and applicability depth.
I relied on the local source inspections and did not re-audit the original external proofs.
The prior findings below served to compare the precise input scopes after my initial checks.
The normalization issue recorded in R2282 concerns the forcing in v988 (5), which is absent from the present use of that family.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v990 origin](../../claims/Yin_C_G0345_v990.md#origin) | I checked how the two degree ranges relate to the earlier square system and five term family. |
| [Finding](#finding) | [C345 v990 statement](../../claims/Yin_C_G0345_v990.md#statement) | I checked all hypotheses, quantified conclusions, normalizations and degree ranges of (1) through (4) and the two cost assertions. |
| [Finding](#finding) | [C345 v990 coefficients](../../claims/Yin_C_G0345_v990.md#coefficients) | I checked cancellation, scalar normalization, joint height and the uniform polynomial bound in (5). |
| [Finding](#finding) | [C345 v990 rows](../../claims/Yin_C_G0345_v990.md#rows) | I checked the full square, available degrees, convolution signs and both endpoint margins in (6) and (7). |
| [Finding](#finding) | [C345 v990 decay](../../claims/Yin_C_G0345_v990.md#decay) | I checked the annulus, the two end intervals, the eight integer zeros and backward iteration to the constant term. |
| [Finding](#finding) | [C345 v990 inverse](../../claims/Yin_C_G0345_v990.md#inverse) | I checked the triangular case, necessity on complex fibers, full row rank and the Laurent right inverse. |
| [Finding](#finding) | [C345 v990 positive](../../claims/Yin_C_G0345_v990.md#positive) | I checked uniform decay of the means, exact correction, symmetry, strict positivity and the scaling integer. |
| [Finding](#finding) | [C345 v990 specialization](../../claims/Yin_C_G0345_v990.md#specialization) | I checked substitution, possible collisions, width, the five term symbol and uniqueness of the constant minimizer. |
| [Finding](#finding) | [C345 v990 pair](../../claims/Yin_C_G0345_v990.md#pair) | I checked the initial block, contact, reversal, divisibility, both measures and the comparison of degree caps. |
| [Finding](#finding) | [C345 v990 support](../../claims/Yin_C_G0345_v990.md#support) | I checked (8), the coefficient and term bounds, unequal multiplicities and divergence at linear width. |
| [Finding](#finding) | [C345 v990 converse](../../claims/Yin_C_G0345_v990.md#converse) | I checked the square weight, lag conditions, minimal dependence, determinant bounds, norm average and integral division. |
| [Finding](#finding) | [C345 v990 salem](../../claims/Yin_C_G0345_v990.md#salem) | I checked the family, evaluation at one, width independence, the two fibers and specialization through the full degree. |
| [Finding](#finding) | [C345 v990 limits](../../claims/Yin_C_G0345_v990.md#limits) | I checked the contact loss under a monomial shift and the limits of both examples for shrinking measures. |
| [Finding](#finding) | [C345 v988 statement](../../claims/Yin_C_G0345_v988.md#statement) | I used the precise sequence in (2), its five exponents and the bounds on total measure. |
| [Finding](#finding) | [C345 v988 choice](../../claims/Yin_C_G0345_v988.md#choice) | I checked the power of two, odd step and growth relative to the logarithm of the degree. |
| [Finding](#finding) | [C345 v988 roots](../../claims/Yin_C_G0345_v988.md#roots) | I checked irreducibility, maximal modulus, preservation of degree and the two measure bounds. |
| [Finding](#finding) | [C345 v989 statement](../../claims/Yin_C_G0345_v989.md#statement) | I compared the full square system at predictor degree equal to the input degree. |
| [Finding](#finding) | [C345 v989 equations](../../claims/Yin_C_G0345_v989.md#equations) | I checked the positive definite normal equations excluding a nonzero solution with zero constant terms. |
| [Finding](#finding) | [C934 v1 identity](../../claims/Yin_C_G0934_v1.md#identity) | I checked the Gauss lemma and localization step for common factors and integer content. |
| [Finding](#finding) | [C345 v985 contact](../../claims/Yin_C_G0345_v985.md#contact) | I checked agreement after cancellation and the nonunit constant in the resultant bound. |
| [Finding](#finding) | [C345 v961 statement](../../claims/Yin_C_G0345_v961.md#statement) | I applied (1) to the normalized pair with approximant one and fraction three sevenths. |
| [Finding](#finding) | [C345 v961 energy](../../claims/Yin_C_G0345_v961.md#energy) | I checked the reflected resultant contribution and integrated radial estimate for coprime inputs. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked the crossing estimate and the Lipschitz majorant at fixed contact fraction. |
| [Finding](#finding) | [C345 v961 transfer](../../claims/Yin_C_G0345_v961.md#transfer) | I checked the variable radius mass lower bound and the one-sided logarithmic error. |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#comparison) | I checked the two denominator terms and compact convergence of the normalized Poisson integrals. |
| [Finding](#finding) | [C345 v961 absorption](../../claims/Yin_C_G0345_v961.md#absorption) | I checked that the two small parameters are chosen independently of degree. |
| [Finding](#finding) | [C345 v983 length](../../claims/Yin_C_G0345_v983.md#length) | I checked the precise hypotheses needed for (6) and (7) starting with a reduced integral pair. |
| [Finding](#finding) | [C147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | I checked that bounded joint height yields a bounded length presentation without a degree restriction. |
| [Finding](#finding) | [C934 v12 proof](../../claims/Yin_C_G0934_v12.md#proof) | I checked the starting point of descent from a short presenting pair in the Laurent ring. |
| [Finding](#finding) | [C934 v12 relation](../../claims/Yin_C_G0934_v12.md#relation) | I checked the common zero set and the primitive relation in the univariate application. |
| [Finding](#finding) | [C345 v236 source](../../claims/Yin_C_G0345_v236.md#source) | I checked the recorded BMZ07 bounded character theorem at a nontorsion parameter. |
| [Finding](#finding) | [C934 v12 termination](../../claims/Yin_C_G0934_v12.md#termination) | I checked the rank decrease, finite branching and integral common multiplier after normalization. |
| [Finding](#finding) | [C147 v126 torsion](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the complex sparse divisor with all multiplicities and signed binomial factors. |
| [Finding](#finding) | [C262 v2 minimal vanishing order](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the minimal relation bound for the signed determinant terms, allowing repetitions. |
| [Finding](#finding) | [C345 v985 statement](../../claims/Yin_C_G0345_v985.md#statement) | I applied the alternative in (2) to the shifted product and one at degree bound twice the sum of degree and width. |
| [Finding](#finding) | [C345 v985 span](../../claims/Yin_C_G0345_v985.md#span) | I checked separation into disjoint product intervals and the bounded span of a multiple. |
| [Finding](#finding) | [C345 v985 evaluation](../../claims/Yin_C_G0345_v985.md#evaluation) | I checked the relative heights of the powers at the chosen irreducible factor. |
| [Finding](#finding) | [C345 v300 statement](../../claims/Yin_C_G0345_v300.md#statement) | I checked that the small height threshold depends only on the support bound. |
| [Finding](#finding) | [C345 v300 phase](../../claims/Yin_C_G0345_v300.md#phase) | I checked strictness of the ratios and the bounded phase test under uniform conjugate averaging. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum definition and the properties needed on a hypothetical shrinking sequence. |
| [Finding](#finding) | [C147 v93 family](../../claims/Yin_C_G0147_v93.md#family) | I checked (1) at parameter two, the root count, torsion exclusion, limit and degrees of powers. |
| [Finding](#finding) | [C21 v1 multinacci local roots irreducibility and measure](../../claims/Yin_C_G0021_v1.md#multinacci-local-roots-irreducibility-and-measure) | I checked the seed root count and the absence of circle zeros. |
| [Finding](#finding) | [C147 v26 seed](../../claims/Yin_C_G0147_v26.md#seed) | I checked only the strict boundary comparison for the varying seed. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, Haar probability and Laurent monomial invariance. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula with boundary zeros after stripping the initial monomial. |
| [Finding](#finding) | [Smy08 U001 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked multiplicities, leading coefficient, absolute height and the measure zero convention. |
| [Finding](#finding) | [Smy08 U001 Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the precise Kronecker statement used for the remaining monic unit factors. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | I checked the ordered coefficients, constant one over twenty-six and passage to the integral over one period. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic Eisenstein hypotheses at two for the translated polynomial. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | I checked the fixed support gap for the original polynomial of positive total measure. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked the one-dimensional strict sequence and bounded continuous test in the factor argument. |
| [Finding](#finding) | [R2282](Yin_R_G2282_v1.md#finding) | I compared the family and root checks and located the earlier normalization issue outside their use here. |
| [Finding](#finding) | [R2286](Yin_R_G2286_v1.md#finding) | I compared the normal equations and the zero constant term case for the full square. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | I compared the integral factorization and content evidence for C934 v1. |
| [Finding](#finding) | [R2279](Yin_R_G2279_v1.md#finding) | I compared the normalized contact estimate and the separate alternative for bounded joint height. |
| [Finding](#finding) | [R2167](Yin_R_G2167_v1.md#finding) | I compared the resultant and constant input checks for v961 (1). |
| [Finding](#finding) | [R2168](Yin_R_G2168_v1.md#finding) | I compared the moving radius and uniformity checks for v961 (1). |
| [Finding](#finding) | [R2277](Yin_R_G2277_v1.md#finding) | I compared the descent and division steps behind v983 (6) and (7). |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | I compared the complex torsion divisor and multiplicity argument. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict record properties needed for the application at linear width. |
| [Finding](#finding) | [R1346](Yin_R_G1346_v1.md#finding) | I compared the Salem root count, torsion exclusion and degree preservation. |
