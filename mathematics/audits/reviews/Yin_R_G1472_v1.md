---
author: Yin
---

# Independent proof review of small total measure and a bounded logarithmic quotient

## Finding

**Pass.**
At 2026-12-12T12:53 UTC I found no gap or counterexample in [the comparison theorem](../../claims/Yin_C_G0147_v198.md#gap), its full proof, the divergence in (7) or the reciprocal doubling consequence.
For each fixed finite \(H\ge0\), sufficiently small total logarithmic Mahler measure and the stated circle norm bound force a finite signed binomial quotient with bounded total absolute exponent.
The constants are qualitative.
The divergence is a necessary condition on a hypothetical shrinking sequence.
The argument supplies no upper bound that would exclude such a sequence or settle [Lehmer's problem](../../tasks/Yin_T_G0001_v1.md#contract).

Yin is the human author of this record.
I was the separate reviewing agent and took no part in developing the proof.
I received the fixed undecided candidate, its digest, the review scope and the governing instructions, without development dialogue, author defenses or prior findings on it.
I checked the statement, argument and necessary inputs and formed my findings before consulting the earlier reviews of the dependencies.
The SHA-256 of the entire reviewed v198 file was `0A28A57763BF53814C082163ECE9C86C05F04C17F7F1A6530A9058501328281A`.
This is a mathematical proof review of that version, with no Claim assessment or Task completion decision.

### Reduction and analytic pair

A series with integer coefficients and constant one has an integral inverse.
After division by the previously chosen factors, the coefficient at the first discrepancy \(n\) uniquely specifies \(-a_n\), including either sign.
If the process terminates, clearing denominators gives a polynomial identity, so every noncyclotomic multiplicity cancels.
Taking boundary logarithms gives precisely the finite sum in [v197 (1)](../../claims/Yin_C_G0147_v197.md#endpoint), even when the original polynomials have common factors.
Its bound works for every finite expansion, including the empty one.
Thus failure at a fixed \(H\) with this choice of \(C(H)\) gives infinite expansions with \(0\le\mu_i<1/i\).
This also covers \(H=0\).

For each linear factor \(1-\alpha z\) with \(|\alpha|>1\), the reflected factor \(1-z/\bar\alpha\) leaves a rational quotient of constant boundary modulus \(|\alpha|\) and value one at zero.
It is bounded by that modulus inside.
For each factor \(1-wz\) left after reflection, the log modulus is the Poisson extension of its boundary log modulus.
This includes \(|w|=1\) by the square-summable coefficients \(-w^k/k\) of the analytic logarithm.
This verifies the majorization and integrability used for both polynomials, with common boundary zeros ignored on a null set.
The mean of the larger logarithm is \((\mu_i+\|G_i\|_1)/2\).
The resulting analytic pair therefore has unit bounds and a common constant at least \(e^{-(1+H)/2}\).
For the preceding quotient \(U_i/V_i\), the first coefficient of \(R_iV_i-U_i\) is \(-a_{i,j}\) at \(n_{i,j}\).
Multiplication by \(B_i\) retains this coefficient times \(B_i(0)\).
The two cleared products have combined bound at most \(2^{1+\sum_{l<j}|a_{i,l}|}\), giving the required induction for each fixed rank.

### Ordered limits and removal of the denominators

Diagonal extraction fixes the integer exponents and the signs of all finite integer combinations, including zero.
The eventual relations cut out the compact dual \(K\) in the countable product of circles.
On every monomial the pushed circle probabilities converge to the Haar integral, which determines the limit by density.
The bounded analytic functions have bounded circle representatives by radial \(L^2\) convergence and subselection.
For their pushed measures, domination on continuous tests passes to the limit against Haar probability.
Thus the densities are bounded by one, their constants stay equal and positive, and eventual signs kill all negative frequencies.
Only finite convolutions with the stabilized prefix polynomials are needed for (2).

If \(\gamma_J\) is new modulo its predecessors, a character of its cyclic subgroup in the quotient can separate it from zero by distance at least one, also in finite order.
It extends by taking roots in the circle when adjoining generators.
These translations tend to the identity along the new indices.
At a fixed frequency, absolute convergence of the two-factor convolution follows from Cauchy–Schwarz.
With analytic spectra, multiplication preserves vanishing through a prescribed frequency.
Consequently the cleared cross product in the claim agrees through \(\gamma_J\) with \(B^yB(U_J^yV_J-U_JV_J^y)\).
The earlier factors are invariant under the chosen translation and have constant one.
Whether the last factor occurs in \(U_J\) or \(V_J\), the first coefficient of the difference is \(-a_J(\chi_{\gamma_J}(y)-1)\).

In a non-Archimedean order, ordinary coefficient recursion could run through infinitely many predecessors.
Here each regularized inverse has absolutely summable coefficients supported on nonnegative frequencies and constant one.
It preserves the vanishing below \(\gamma_J\) and the coefficient at \(\gamma_J\).
Each paired ratio is bounded by two and converges to one almost everywhere because a nonzero frequency has infinite order and hence uniform circle law.
For fixed \(J\), dominated convergence removes all the denominator factors before \(J\) varies.
The coefficient of \(A^yB-AB^y\) at \(\gamma_J\) thus has modulus at least \(\widehat B(0)^2\).
Its modulus is bounded above by
\[
  \|A^y-A\|_2\|B\|_2+\|A\|_2\|B^y-B\|_2,
\]
which tends to zero by translation continuity.
This proves finite generation, and the total order excludes torsion.

### The estimate on a fixed initial segment

In [the reflection identity](../../claims/Yin_C_G0917_v5.md#coefficient) take \(G=P\) and \(F=Q\) in that source's notation.
Both the factorization and logarithmic differentiation act separately on each polynomial.
They require neither the equal degrees of the matching problem there nor a global logarithm of \(R\).
The reflected logarithm \(g\) has real part \(G_i-m(P)+m(Q)\) on the circle, giving \(g_n=2\widehat G_i(n)\) for \(n>0\).
The germ calculation in (4) cancels both possible denominators and gives the displayed signs.

For a sampled symbol \(\psi(n/M)\) as in (5), integrating the change of \(\psi'\) over adjacent intervals gives a sum of absolute second differences at most \(\operatorname{Var}(\psi')/M\).
This includes the corner of \(u_+\eta(u)\) at zero.
Two summations by parts and the direct \(O(M)\) bound give a kernel of uniformly bounded integral in absolute value.
Analyticity puts every contributing index for \(n\le2M\) between zero and \(2M\).
Hence the low cutoffs change no needed coefficient.
If \(S\) is any of \(D_P,D_Q,D\), its boundary modulus is at most \(e\).
The multipliers \(\eta(u)\) and \(u\eta(u)\) applied to \(S\) therefore give uniform supremum bounds for the cutoff polynomial \(S_M\) and for \(zS_M'/M\), respectively.
The scaled derivative of \(g\) uses \(u_+\eta(u)\) on \(2G_i\), costing \(O(H)\) in \(L^1\).
The final multiplier \(\phi(u)/u\) converts \(1/M\) to \(1/n\), verifying (5).

For fixed \(J,L\), the absolute sum of the germ coefficients through \(N\) is at most \(\sum_{j\le J}|a_j|\sum_{h\le L}1/h\) after stabilization.
Writing \(D-1=\sum_{m\ge0}d_m z^m\) gives
\[
  c_n-\ell_n=\sum_{1\le k\le n}(k/n)\ell_k d_{n-k}.
\]
The triangle inequality in \(\ell^2\) costs at most the preceding absolute sum times \((e^{2\mu_i}-1)^{1/2}\), since \(D(0)=1\) and \(|D|=e^{\mu_i}\) on the circle.
No uniform error in a growing \(J\) is needed.
The dyadic symbols sum to \(\eta_0(n/(2^{\lceil\log_2 L\rceil}b))-\eta_0(2n/b)\), equal to one throughout \([b,N]\).
There are no coefficients below \(b\), and the correction through \(N\) costs \(o(1)\) by Parseval on the probability circle.

For \(n\le N\) every omitted dilation \(h>L\) would sample below \(b\).
In the negative Möbius sum the contribution from \(n_{i,j}\mid n\) is
\[
 a_j\frac{n_{i,j}}{n}\sum_{h\mid n/n_{i,j}}\mu_{\rm Mob}(h).
\]
Thus all unoccupied indices through \(N\) vanish and the occupied ones have exactly the first \(J\) ranks.
Dilation preserves the integral norm, costing at most a further harmonic sum.
The ordered Littlewood bound applies to the whole polynomial even if the later coefficients are small.
Discarding only later terms of its lower bound and then letting \(i\) tend to infinity proves (3) with an absolute constant.

### The tail, damping and Jensen's inequality

Each class is eventually a fixed combination of the first \(s\) generators.
Dividing by \(n_{i,s}\) thus gives bounded sequences and a simultaneous subsequential limit \(\lambda\), additive and order preserving in the weak sense.
Removing the first \(s-1\) factors costs at most \(\|f\|_1\sum_{j<s}|a_j|\) in the norm, where \(f(x)=\log|1-e^{2\pi ix}|\), and zero in total measure.
The new pair can still be pushed using all the original coordinates.

Since \(\lambda_s=1\) and the \(\lambda_j\) are nondecreasing, the indices \(j\ge s\) with \(\lambda_j\le L\) form an initial segment starting at \(s\) for each fixed \(L\ge2\).
For every fixed length \(q\) present in it, (3) with scale \(\lceil2L\rceil\) bounds \(\sum_{h=1}^q |a_{s+h-1}|/(h+1)\) by \(O_{H'}(\log^2(2L))\).
Since each modulus is at least one, this bounds \(\log(q+1)\) independently of the chosen segment.
Thus the segment is finite, and multiplication by its length plus one gives (6).

Every nonconstant step of the tail costs at least one in \(\lambda\).
Even with a kernel of \(\lambda\), only finitely many monomials of the tail or a prefix denominator inverse can contribute at a given frequency against an analytic factor.
Indeed the residual frequency must be nonnegative and therefore has nonnegative \(\lambda\).
Choosing \(\lambda_J\) strictly above the desired value puts that frequency below \(\gamma_J\) and excludes all later factors.
This justifies division in (2) and the coefficient identity \(A'=B'W\).
By (6), \(\sum_{j\ge s}|a_j|e^{-t\lambda_j}/(1-e^{-t})\) converges for each \(t>0\), by summing over unit intervals.
It majorizes the absolute Fourier sum of the logarithmic series.
Exponentiation therefore gives precisely the damped formal coefficients.
The translation averaging multiplier follows by Fourier inversion of \(e^{-t|u|}\), whose transform at \(v\) is \(2t/(t^2+v^2)\) in angular frequency.
It preserves constants and unit bounds, and the damping factors multiply on the ordered nonnegative cone.
This proves \(A'_t=B'_tW_t\) almost everywhere.

For each product Fejér mean \(p\) of \(B'_t\), a sufficiently late evaluation of representatives of a lattice basis defines an integer functional strictly positive on all nonzero frequencies of \(p\).
Each translated one-variable polynomial consequently has constant \(c=\widehat B'(0)>0\), even if some positive frequencies coincide.
Jensen and Haar invariance bound the integral of \(-\log|p|\ge0\) by \(-\log c\).
Fatou along an almost everywhere convergent subsequence of the \(L^2\) approximants gives the same bound for \(B'_t\).
Since \(\log|W_t|\) has mean zero and its positive part is at most \(-\log|B'_t|\), its \(L^1\) norm is at most \(-2\log c\).
The real measures with density \(-2\log|W_t|\) thus have uniformly bounded variation.
At \(v\ne0\) their coefficients are
\[
 e^{-t|\lambda(v)|}\sum_{h\ge1:\,v\in h\Gamma}a(v/h)/h .
\]
The two signs come from taking the real part, and the factor two removes the half in that operation.
Only divisors of the coordinate content occur.
A weak limit on the compact torus therefore has exactly the required coefficients and zero mean.

### Scope of the v197 input

I checked [the selected proof in v197](../../claims/Yin_C_G0147_v197.md#decision-bounded-signed-products) at the endpoint and the two lattice arguments used here.
Its mathematical text through the last sentence before the assessment, including the terminating newline, matches the SHA-256 recorded in [R1471](Yin_R_G1471_v1.md#finding).
The endpoint proof starts from finite sums.
The radial Fourier expansion in [v130](../../claims/Yin_C_G0147_v130.md#coordinates) bounds each fixed exponent recursively, so unbounded total absolute exponent forces unbounded length along the chosen sequence.
In its ordered limit the logarithm times the bounded denominator has harmonic tail bounded at any one coefficient by \(\sum_{j\le J}|a_j|(\sum_{h>D}h^{-2})^{1/2}\).
This permits the translation argument there.
After finite generation, a common order bound would put every fixed tail prefix within a fixed multiple of its first frequency.
The [first estimate of v134 (1)](../../claims/Yin_C_G0147_v134.md#scales) excludes this for finite sums by exact Möbius truncation through the cutoff and the same increasing-rank inequality.
Thus the divisor identity there holds on the full lattice independently of v198.

I checked that the only inputs needed from the preceding construction are the finite real measure and the symmetric integer array linked by the divisor formula.

* For \(k\ne0\), \(k b(k,\cdot)\) is integral since every divisor divides \(k\), and the representing weighted projection has variation at most \(|k|\|\sigma\|\).
  An infinite nonzero coset cell contains infinitely many points along a line, since multiples of a common period through a retained point avoid all excluded congruences and only finitely many singletons remain.
  Taking the primitive direction and dividing the nonzero transverse class by its content gives the basis used in [v197 (7)](../../claims/Yin_C_G0147_v197.md#slices).
  The scaled line sequences are integer Fourier–Stieltjes transforms, so they are periodic up to finite exceptions.
  The exceptions have polynomial densities, leaving exactly the torsion atoms for the periodic parts.
  Splitting the divisors containing \(p\nmid s\) gives the congruence in (7), extended past those exceptions by periodicity.
  Common domination by \(\eta\) makes the change under translation by \(R\) at most \(1/(4s)+2\|\eta\|/p<1/s\) for large primes.
  The difference is therefore \(R\)-periodic.
  For \(p\nmid R\), exactly one \(p\)-th root of each atom of \(\nu_s\) lies among the \(R\)-th roots of unity.
  If the atom has mass \(\alpha\), the other \(p-1\) preimages must each carry mass \(\alpha/p^2\) in \(\nu_{ps}\).
  These sets are disjoint for distinct primes coprime to \(R\), contradicting finiteness by divergence of \(\sum_p1/p\).
  Inversion transfers row finiteness to \(a\), and rank one needs no line argument.
* In [v197 (8)–(9)](../../claims/Yin_C_G0147_v197.md#hankel), finite rows and integer exponents make every Taylor coefficient of \(F\) an integral Laurent polynomial.
  Disintegration of the variation over the other coordinates gives real signed fibers after retaining the sign and multiplying by the density \(V\) of the absolutely continuous part of the projected variation.
  For \(l>0\) the weighted projection has density \(b_l\) by finite Fourier support.
  The contribution over the singular part remains singular and cannot change that density.
  This works simultaneously for the countably many positive \(l\).
  The analytic quotient has denominator constant at least \(e^{-V}\).
  The two triangular blocks contribute its \(2N\)-th power in the determinant, and the squared off-diagonal Hilbert–Schmidt norms divided by \(N\) tend to zero by the weights \(\min(j/N,1)\) on summable coefficient squares.
  Thus \(|D_N|^{1/N}\to0\) almost everywhere with the stated majorant \(2e^{2V}\).
  Successive Jensen inequalities give nonnegative mean logarithm for every nonzero integral Laurent determinant.
  Fatou applied to \(\log 2+2V-N^{-1}\log|D_N|\) excludes infinitely many such determinants using only \(V\in L^1\).
  A first recurrence discrepancy at \(M\) after the last nonzero size \(q\) would make the determinant of size \(M+1\) equal up to sign to \(D_q\) times that discrepancy to power \(M+1-q\), including \(D_0=1\).
  The resulting rational function has uniformly bounded degrees after specialization outside a null set.
  Absence of zeros and poles in the disk gives \(|b_l(x)|\le2D/l\), hence \(|a(l,w)|\le4D/\sqrt l\) by inversion.
  Integrality, symmetry and repetition in each coordinate force finite support.

This contradicts the infinitely many distinct retained indices of v198.
It requires no assumption that a bounded logarithm on the original sequence already has the desired lattice divisor coefficients.

### Powers and the doubling integral

The full power polynomials have integral coefficients by symmetry, unit constant up to sign and measure \(k\,m(F_i)\) at power \(k\), with collisions counted and the specified polynomial at zero.
Cyclotomic products contribute zero.
If the infima in (7) stayed bounded on a subsequence, choosing a value at most one above each infimum would give a common centered bound \(M\).
The mean of the uncentered logarithm is \((b_i-a_i)m(F_i)>0\), so \(|w|\le M+(b_i-a_i)m(F_i)\).
The uncentered norms are then bounded and the sum of measures is at most \(2b_i m(F_i)\to0\).
A finite binomial quotient from (1) would have zero mean, a contradiction.

For reciprocal inputs of even degree and constant one, the full square-power polynomial is again reciprocal with the same degree and constant one.
Removal of the common half-degree phase gives real values, so the modulus of the sum of squares is the sum of squared moduli.
Common circle zeros cause only integrable logarithmic singularities.
Integrating the maximum gives \((3m(F_i)+\|X-Y\|_1)/2\), and (7) with powers one and two, empty products and zero shift proves the claimed divergence after subtracting \((\log 2)/2\).
Only the expression for the integral is taken from v58.
Its zero separation and fixed-input resultant limit are unnecessary here.
The bounded exterior count result in G0917 v17 is a comparison only.

### Source completeness

I found no unresolved source or applicability issue at this scope.
I checked the following primary statements on the rendered pages and accepted them at statement and application depth, without auditing their original proofs.

* Theorem 1.1(i) of [Jaming, Kellay and Saba](../literature/JKS24/Yin_U001.md#jks24-u001), arXiv:2303.10919v2, pp. 3–4, gives weights \(1/(26(j+1))\) for arbitrary complex coefficients ordered by increasing distinct frequencies.
  Integer frequencies give exactly the integral over one period.
* [Sanders](../literature/San20/Yin_U001.md#fourier-stieltjes), arXiv:1610.07092v5, §12, pp. 50–52, (12.2) and Corollary 12.4, covers the discrete groups \(\mathbb Z^{r-1}\) and \(\mathbb Z\).
  Inverting the dual variable accommodates the Fourier sign convention.
  Summable integer coset weights have finite support.

For ordinary Jensen I used [Hayman's centered formula (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001), including its treatment of boundary zeros.
[Cantor's Theorem 1](../literature/Can63/Yin_U001.md#cantor-rationality) identifies the scalar determinant method.
The parameter argument above uses integrality before specialization and does not apply the scalar theorem to arbitrary specialized coefficients.
I used the existing source inspections for these last two references.

In addition to R1471, I compared the corresponding parts of [R1162](Yin_R_G1162_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding) and [R1387](Yin_R_G1387_v1.md#finding) for reflection, Fourier normalization and the initial frequency count.
The comparison with [R1311](Yin_R_G1311_v1.md#finding) and [R1461](Yin_R_G1461_v1.md#finding) concerned only the normalization and scope of the earlier results cited under powers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison theorem](../../claims/Yin_C_G0147_v198.md#gap) | All quantifiers of (1), formal uniqueness, finite products, multiplicities and reduction to infinite expansions. |
| [Finding](#finding) | [Analytic pair and lattice](../../claims/Yin_C_G0147_v198.md#pair) | Normalization, exponent bounds, ordered limit, (2), translation and regularized division through finite generation. |
| [Finding](#finding) | [First occupied indices](../../claims/Yin_C_G0147_v198.md#block) | Equations (3)–(5), cutoff norms, germ comparison, exact inversion, ranks and order of limits. |
| [Finding](#finding) | [Damping and measure](../../claims/Yin_C_G0147_v198.md#damping) | Tail deletion, (6), possible kernel of the scale map, formal and damped multiplication, Jensen, weak limit and finite support contradiction. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v198.md#powers) | Full statement and proof of (7) for all specified powers, products and shifts, and the reciprocal doubling lower bound and divergence. |
| [Finding](#finding) | [Signed products](../../claims/Yin_C_G0147_v197.md#endpoint) | Qualitative total exponent bound for finite signed integer products at the same circle norm bound. |
| [Finding](#finding) | [Earlier ordered limit](../../claims/Yin_C_G0147_v197.md#limit) | Character limits, bounded densities and the harmonic tail in the finite-product endpoint proof. |
| [Finding](#finding) | [Earlier generation argument](../../claims/Yin_C_G0147_v197.md#lattice) | Translation separation, cofinality in the endpoint proof and the lattice divisor formula. |
| [Finding](#finding) | [Noncentral slices](../../claims/Yin_C_G0147_v197.md#slices) | Integer rows, periodic atomic parts, prime divisibility and disjoint mass argument for the recovered measure. |
| [Finding](#finding) | [Hankel argument](../../claims/Yin_C_G0147_v197.md#hankel) | Disintegration, determinant decay and integrality, recurrence, uniform degree bound and finite support in all coordinates. |
| [Finding](#finding) | [Fourier normalization](../../claims/Yin_C_G0147_v130.md#coordinates) | Radial logarithm and divisor inversion in the finite-product input. |
| [Finding](#finding) | [Initial frequency count](../../claims/Yin_C_G0147_v134.md#scales) | First estimate in (1) after deletion in v197. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual factorization, boundary Fourier identity and germ derivative identity (2) without a matching assumption. |
| [Finding](#finding) | [Doubling quantity](../../claims/Yin_C_G0147_v58.md#limit) | Definition and normalization only. |
| [Finding](#finding) | [Comparison with bounded exterior count](../../claims/Yin_C_G0917_v17.md#separation) | Distinction between the earlier rate and matching claims and the present divergence. |
| [Finding](#finding) | [Ordered Littlewood bound](../literature/JKS24/Yin_U001.md#jks24-u001) | Increasing ranks, arbitrary coefficients and integer-frequency normalization in both scale estimates. |
| [Finding](#finding) | [Fourier–Stieltjes representations](../literature/San20/Yin_U001.md#fourier-stieltjes) | Integer transforms of the projected measures on lattice rows and lines. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered polynomial formula, boundary zeros and translated circles. |
| [Finding](#finding) | [Scalar rationality method](../literature/Can63/Yin_U001.md#cantor-rationality) | Attribution and scope of the method adapted in v197. |
