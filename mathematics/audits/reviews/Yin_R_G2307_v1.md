---
author: Yin
---

# Independent review of the finite determinant comparison and Fourier separation in C933 v183

## Finding

At 2026-12-27T11:58 UTC I found no mathematical gap in (1) through (15) of [C933 v183](../../claims/Yin_C_G0933_v183.md#statement).
I also found that (16) through (18) follow under the stated shrinking sequence hypotheses conditional on [C933 v181, (7)](../../claims/Yin_C_G0933_v181.md#linear).
The weight in (17) works simultaneously for the full class with bounded mean span.

Sheng Yin is the record author.
I was the delegated agent in a fresh isolated context and took no part in developing the proof.
I read the entire candidate and the relevant mathematical arguments of its inputs with assessment histories withheld, including the direct norm argument in v35.
I formed my initial findings from the mathematics before consulting the supporting decisions, prior findings or assessments of the sources.
I then checked the applicable input decisions and the scope of their evidence, including the earlier norm formula cited by v35.
I used no development dialogue or author defense.
I checked the hypotheses, normalization and use of (7) in v181 and left its proof and separate review outside this inspection.
This finding concerns the intermediate argument only and gives no Task verdict.

I verified both SHA-256 digests against the complete working files at entry.
The digest of C933 v183 was `CD327F807C74DB7561D411F88413169068BF0DB25E2D032D4939F5599731C36D`.
The digest of C933 v181 was `1CB2EF23E96764466B526E2BB16BC5515FFD74F16271B5BD93B1CD3309959B2D`.
At closeout the entire v183 file still matched and the first 24016 bytes of the extended v181 file reproduced the exact original digest.
I excluded the appended material from the review.

### Displacements and the truncated model

Reality and reciprocity pair each exterior occurrence with its reflected interior occurrence, preserving multiplicities and allowing a matching under conjugation.
The constant term excludes zero roots and gives \(\sum_i\log|\beta_i|=0\), so the total depth of the folded list is \(2\mu\).
For an interior list the logarithmic series converges absolutely and gives \(dA=\sum_{j\ge1}|\sum_i b_i^j|^2/j\).
The finite affine costs therefore have nonnegative slopes and intercepts, and taking their infimum gives all three asserted properties of \(\mathcal B\).
Taking all displacements positive gives a finite competitor.
The linear penalty confines sublevel sets and a diagonal term diverges at the boundary, with every other term bounded below.
These facts justify existence even under the specified equalities.

The orthonormal functions in v177 have squared boundary values \(K_{b_i}\).
After cancelling the common factors of modulus one, orthogonality follows by evaluation at the earlier point, where the later function retains a vanishing factor.
This also covers repeated points.
The squared norm of evaluation is exactly their sum \(K(z)\), with equality attained in this finite dimensional space.
For \(\Theta=N_b/D_b\) and \(g=p/D_b\), the function \(h=\Theta\overline{zg}\) on the circle has numerator \(z^{d-1}\overline p\) over \(D_b\).
Differentiation in the angle gives
\[
  \sum_{j\ge0} j|h_j|^2+\sum_{j\ge0}(j+1)|g_j|^2
       =\int K|g|^2\,d\nu .
\]
Indeed the phase derivative of each Blaschke factor is its Poisson kernel, and the operator \(-i\,d/d\theta\) anticommutes with conjugation on \(zg\).
Both rational functions are analytic past the circle.
Dropping the first nonnegative sum bounds the squared tail from index \(L\) by \((M/L)\|g\|_2^2\), as required in (5).

For distinct points the geometric kernels belong to the model space and are independent by their first \(d\) coefficients.
With the first slot conjugate linear their truncated Gram entries are \(\sum_{r<L}b_i^r\bar b_j^r\), with \(r\) starting at zero.
Orthogonality of the tail gives the lower matrix factor \(1-\delta\) on every linear combination and hence the determinant factor \((1-\delta)^d\).
In the finite formula of v180 the shifts of \(N_b\) span the kernel of \(V_L\).
Adjoining the first \(d\) coordinate columns gives absolute determinant one, and their projections onto the orthogonal complement have Gram determinant \(|\det V_d|^2/\det(V_LV_L^*)\).
For the infinite Gram matrix the Cauchy determinant has denominator \(\prod_{i,j}(1-b_i\bar b_j)=e^{-dA}\) and numerator \(|\det V_d|^2\).
Thus the logarithmic lower bound has the sign \(dA+d\log(1-\delta)\).
One can perturb the real points on the real axis and the other points in conjugate pairs.
The maximum of the continuous kernel sum varies continuously on interior lists, so \(M<L\) persists and the divided determinant inequality passes to coincidences through the shift Gram determinant.

For \(0\le i<L-d\), pairing the reversed truncation with \(X^iD_b\) extracts the coefficient of degree \(L-1-i\ge d\) in \(D_bg=p\), up to conjugation.
Here \(D_b\) has real coefficients.
The first \(d\) coefficients recover \(p\), so these reversals exhaust the complement of dimension \(d\).
The numerator of \(X^{-L}(g-T_Lg)\) over \(D_b\) has degree at most \(d-1\) because the first \(L\) terms cancel before division.
For a unit vector \(g\), the shifted tail itself has norm at most \(\sqrt\delta\).
Using the exact evaluation norm at \(\bar z\) on both the extremizer and the shifted tail gives \(|T_Lg(\bar z)|\ge(1-\sqrt\delta)\sqrt{K(\bar z)}\).
The reversed vector has norm at most one and evaluates at \(z\) to \(z^{L-1}(T_Lg)(\bar z)\), preserving the absolute value.
Conjugation invariance now gives precisely (7).

### Signs in the Gram comparison and the stationary gain

Reflection contributes \(+\mu\) to \(\log|P|\).
For \(r=e^{-s_j}\) and \(v=\bar w_jz\), the identity
\[
 |1-rv|^2-r|1-v|^2=(1-r)(1-r|v|^2)\ge0
\]
gives \(R\ge0\), with mean \(\sigma/2\) by the zero means of the two product logarithms.
The circle zeros have integrable logarithms and the densities used in Jensen's inequality are bounded.
Both Gram forms are positive definite since multiplication by either nonzero polynomial is injective.
Removing \(e^{2\mu}\) from each of \(L-d\) squared norms gives \(d\gamma_L\) as the log determinant for \(D_w\).
The modulus of \(D_b\) equals that of \(N_b\), so diagonalizing relative to the \(D_b\) form gives the determinant difference as written.
The logarithm of the squared quotient is \(\sigma-2R\).
The sum of the probability densities is \(L-K_L^\perp\), and \(\int K_L^\perp\,d\nu=d\) by orthonormality.
Concavity gives a lower bound in (8) because each logarithm of an average dominates the average logarithm.
The contribution of \(L\) vanishes, leaving \(+2\int K_L^\perp R\,d\nu-d\sigma\).

Before tying coordinates the derivative of \(dA+t\sigma\) in coordinate \(j\) is \(d+t-\sum_i H_{ij}(s_j)\), counting both diagonal occurrences.
The derivatives in each tied group agree by equality or conjugation, so the sum of the kernels equals \(d+t\) for \(s_j>0\) and is at most \(d+t\) at zero.
The upper bound \((1+e^{-s_j})/(1-e^{-s_j})\) on each term for \(s_j>0\) gives \(e^{s_j}-1\le2d/t\).
Choosing a nearest \(b_j\) to \(z\) gives \(|1-\bar b_i b_j|\le2|z-b_i|\) and then \(K_{b_i}(z)\le4H_{ij}(s_j)\).
This verifies \(s_j\le0.04\) and \(M\le4(d+t)\le L/64\) in the stated range.

In (9) the Poisson mean evaluates each boundary factor at \(b_i\) even for a circle root.
Differentiating \(2\log|1-e^{-v}q|+v\) gives \(1+2\operatorname{Re}(e^{-v}q/(1-e^{-v}q))=H_{ij}(v)\) for \(q=\bar w_j b_i\).
Here \(0<|q|<1\).
For \(s_j>0\), concavity of \(1-e^{-2(x+v)}\) gives the factor \(v/s_j\) relative to its endpoint value.
The ratio of the hyperbolic sines gains the additional factor \(e^{v-s_j}\ge e^{-s_j}\), and the denominator is nondecreasing.
Integration gives at least \(e^{-s_j}s_jH_{ij}(s_j)/2\) per term.
Zero displacements contribute nothing.
Summation gives \(2\int KR\,d\nu\ge0.48(d+t)\sigma\).
Nonnegativity of \(R\) allows (7) inside the integral, and \(0.48(49/64)-1/100=0.3575>1/3\).
After subtracting \(d\sigma\) in (8), the gain is at least \(t\sigma/3\), so (6) and division by \(d\) give the lower half of (1), including \(\sigma=0\).

### Length and approximation

The upper comparison of squared boundary moduli costs \(2\mu+\sigma\) in each of \(L-d\) columns.
The infinite Gram upper bound in v180 therefore gives \(\gamma_L\le A+(L-d)\sigma/d\) for any interior displacement, without a condition on its stationarity or on \(M\).
Taking the infimum gives the asserted upper bound for every \(L>d\).
With \(t=L/512\), (1) gives (2) since \(t/3=L/1536\) and \(-\log(1-\delta)\le2\delta\le1/32\).

Adding one shift gives the minimum squared norm of \(PU\) for monic \(U\) of degree \(j-d\) as \(D_{j+1}/D_j\).
Multiplication by \(X\) preserves the norm and supplies the next competitor.
The root formula gives \(m(U)\ge0\), so Jensen gives a squared norm at least \(e^{2\mu}\).
The normalized increments are therefore nonincreasing and nonnegative.
Starting from the empty determinant, the \(51199d\) increments to \(51200d\) split into \(51199\) blocks whose first sum is \(G\) and whose later sums are at most \(G\).
Since \(51200d/1536\ge d\), monotonicity of \(\mathcal B\) gives the lower bound in (3).
At \(L=2d\) the upper bound uses the unrestricted comparison above.
If \(G=o(k)\), (3) gives \(\mathcal B(d)=o(k)\) as \(k\to\infty\).
Choosing a list with \(A+\sigma\le\mathcal B(d)+1\) gives \(A+\sigma=o(k)\), so nonnegativity and the series for \(dA\) give both parts of (4).
The same series and the upper bound in (3) give the converse.

With the stated Fourier convention, the coefficient of \(\log|1-\bar b z|\) at positive frequency \(j\) is \(-\bar b^j/(2j)\).
The interior series extends to \(|b|=1\) by square summability and almost everywhere radial convergence.
For \(v=\log|D_b|\) the quadratic cost in (10) is exactly \(A\).
The mean of \(u-v\) is zero and its positive part is at most \(\sigma/2\), giving the middle bound in (11).
For the opposite direction the weighted series in v180 gives \(t^2\sigma^2\le4dA(d+t)\sigma\).
Indeed the row identity pairs \(\sum_i b_i^j\) with \(\sum_i s_i b_i^j\), and summing the differentiated geometric series bounds \(\sum_{j\ge1}j|\sum_i s_i b_i^j|^2\) by \((d+t)\sigma\) using \(s_i\le1-e^{-2s_i}\).
At \(t=100d\) this gives \(\sigma\le A/20\), also valid at zero.
The Poisson mean of \(\log|D_b|\) against \(\phi=K/d\) is \(-A\), giving \(-\int\phi u\,d\nu\ge A-\sigma/2\).
The kernel coefficients are \(\sum_i\bar b_i^j/d\) for \(j>0\), so their inverse degree weighted square sum is \(A/d\).
Removing the mean uses \(\int u\,d\nu=0\) and \(\|\phi-1\|_\infty\le404\).
The two conjugate parts of the pairing with a real competitor contribute at most \(2\sqrt{(A/d)(dZ/4)}=\sqrt{AZ}\).
Absorbing \((A+Z)/2\) in (13) gives \(19A/40\le404\|u-v\|_1+Z/2\).
Since \(G\le21A/20\), the infimum gives the claimed absolute bound.

### Smoothing and the finite Fourier range

The fourth power kernel has integral \(m^2+2\sum_{j=1}^{m-1}j^2=(2m^3+m)/3\) before normalization.
The geometric sum bound gives a normalized kernel bounded by a constant times \(\min(m,m^{-3}|y|^{-4})\).
Splitting at \(1/m\) bounds its first absolute moment by \(O(1/m)\).
For the circle logarithm the product of the two shifted sines gives the second difference used to prove (14).
For \(r=|\sin(y/2)/\sin(x/2)|\), the positive part of the second difference is bounded by \(2\log^+ r\) since \(|1-r^2|\le\max(1,r^2)\).
The bound \(r\le\pi |y|/(2|x|)\) makes this positive integral \(O(|y|)\), and zero mean doubles it for the absolute integral.
Translations and Poisson convolution commute with differences and contract the \(L^1\) norm.
Removing a Laurent monomial and reflecting exterior roots leaves one constant and exactly \(n\) factors counted with multiplicity.
Evenness averages the two translations, giving (14) with the factor \(1/2\) on the second difference.
This includes monomials and \(m=1\).
The normalized kernel has Fourier multipliers of modulus at most one supported on \(|j|\le2m-2\).
Inserting \(J_m*u\) now gives (15) with the stated \(1/d\) and the folded power sums.

For a shrinking strict record the coefficient bound below \(\log 2\) gives finiteness at each bounded degree.
Strict decrease rules out a zero root and a lower degree positive measure factor.
The leading and constant coefficients have absolute value one, and Smyth's theorem below the logarithm of the real root of \(X^3-X-1\) gives reciprocity after choosing the monic sign.
Irreducibility and positive measure exclude the fixed points \(1,-1\) of inversion, giving even degree and constant term one.
If \(L_0=\mathbb Q(\alpha^e)\) were a proper subfield of \(\mathbb Q(\alpha)\), the relative norm \(\eta\) of \(\alpha\) would have smaller degree.
Over each embedding of \(L_0\) the extensions give the same modulus of \(\alpha\), so the total log measure of \(\eta\) is \(\mu/[L_0:\mathbb Q(\eta)]>0\).
This contradicts strict decrease, including when that index is one.

For the stated sequences, even degree also follows directly from irreducibility, reciprocity and \(\mu>0\).
The measure, shift normalization, even \(k\sim(2/\mu)^{1/3}\) and all positive power degrees match v181.
The next log ratio minus \(2\mu\) is \(q\), and the increment comparison gives \(0\le q\le G\).
Thus the assumed (7) of v181 gives \((1+(512+o(1))\log k)G\ge(1-o(1))k\log k\), yielding \(G\ge c_*k\) eventually with \(c_*=1/1024\).
The root is nonzero and nontorsion of degree \(d\ge2\).
Voutier's Corollary 2 gives \(\mu>2/(\log(3d))^3\), hence \(d\to\infty\), \(k=O(\log(3d))\) and \(d/k\to\infty\).

With \(m=\lceil C_2d/k\rceil\), we have \(d/m\le k/C_2\) and \(2m-2\le2C_2d/k\).
For a sufficiently large absolute \(C_2\), the error in (15) consumes at most half the lower bound for \(G\).
For angular points the factor comparison gives \(u^\circ-u\le\mu\) because the total displacement is \(2\mu\).
Both means vanish, so the extra absolute error is at most \(2\mu=o(k)\).
Using \(J_m*u^\circ\) in (10) and increasing \(C_2\) gives the same conclusion for angular sums, with common constants in (16).
The two sums concern folded points and arguments only.

### Uniform separation and scope of the inputs

For the common density of v180 the Laurent shift preserves \(J(F)\) by \(\prod_i|\beta_i|=1\).
For a shifted polynomial of degree \(n_j\), evaluation at \(w_i\) costs \(n_js_i/2\) above the Poisson mean at \(b_i\).
This follows by applying the Poisson majorant first to the dilation by \(e^{s_i/2}\) and then to the reversed polynomial at radius \(e^{-s_i/2}\).
The kernels compose by multiplication of their Fourier coefficients, with the direct interior majorant sufficient at \(s_i=0\).
Exterior evaluation uses the reversal and adds \(n_j\log|\beta_i|\) for that occurrence.
Averaging and subtracting the upper bound \(\mu+\sigma/2-A\) for the denominator gives the lower bound
\[
  \frac1d\sum_j\lambda_j\log J(F_j)
     -(1+n/d)\mu+A-\frac{1+n/d}{2}\sigma .
\]
This accounts for both negative signs and uses only the mean span \(n\).

At \(t=100(1+D)d\), v180 gives \(\sigma\le A/(20(1+D))\), \(G\le21A/20\) and \(\|\phi\|_\infty\le4(1+100(1+D))\).
Consequently \(A-(1+D)\sigma/2\ge39A/40\ge13G/14\).
The cost \((1+D)\mu=o(k)\) for fixed \(D\) leaves at least \(c_*k/2\) above the resultant term eventually.
Convolution preserves positivity and mean and cannot increase the supremum.
By evenness and integrability we can transfer it to each logarithm.
After integration the weighted errors including the contribution from \(P\) total at most \(C\|\phi\|_\infty(n+d)/m\).
Choosing \(m=\lceil C_3(D)d/k\rceil\) makes this at most \(c_*k/4\) independently of the family, its size and its individual spans.
The same \(C_D\) can dominate \(2C_3(D)\) and the displayed density bound, proving (17) with one weight and \(c_D=c_*/4\).

For an integral nonmultiple, clearing the Laurent monomial preserves nondivisibility since \(P(0)=1\).
Irreducibility and monicity give a nonzero integer resultant and hence \(\log J(F)\ge0\).
Bounding the weighted logarithm above by \(C_D\int\log^+|F/P|\,d\nu\) gives (18).
At \(F=1\) this bounds the negative logarithmic part of \(P\), and the positive part has integral larger by \(\mu\).

I used the local source inspections for the one variable root formula in Den09 v1, Section 1, the resultant convention in JT26 v1, Section 2, Smyth's published theorem on page 169 and Voutier's statement of Corollary 2 in the author manuscript.
I used total natural log measure throughout, with \(d\,h=\mu\) for the irreducible monic input.
The height wording flagged in Den09 supplies no premise here.
I checked the applicability of these statements without auditing the original source proofs anew.
The estimates supply necessary bounds on the indicated sequences and leave the proposed small approximation cost or violation of (17) open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v183 Method](../../claims/Yin_C_G0933_v183.md#origin) | I checked the roles of the two projections and the displacement equations as mathematical context. |
| [Finding](#finding) | [C933 v183 Finite comparison](../../claims/Yin_C_G0933_v183.md#statement) | I checked all hypotheses, the infimum, the length ranges and the equivalence in (1) through (4). |
| [Finding](#finding) | [C933 v183 Truncation](../../claims/Yin_C_G0933_v183.md#finite) | I checked the model norm, both Gram determinants, coincidences and the complementary evaluation bound in (5) through (7). |
| [Finding](#finding) | [C933 v183 Gram matrices](../../claims/Yin_C_G0933_v183.md#compare) | I checked the quotient, the signs of both logarithms, integrability and the two terms in (8). |
| [Finding](#finding) | [C933 v183 Stationary gain](../../claims/Yin_C_G0933_v183.md#stationary) | I checked (9), all tied derivatives, zero displacements, the Poisson comparison and the coefficient of the penalty. |
| [Finding](#finding) | [C933 v183 Twice the degree](../../claims/Yin_C_G0933_v183.md#length) | I checked the unrestricted upper comparison, the block count and both directions of (4). |
| [Finding](#finding) | [C933 v183 Approximation](../../claims/Yin_C_G0933_v183.md#approximation) | I checked the real competitors, zero modes, signs and Fourier constants in (10) through (13). |
| [Finding](#finding) | [C933 v183 Polynomial smoothing](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked the kernel moment, logarithmic second difference, arbitrary Laurent spans and the cutoff in (14) and (15). |
| [Finding](#finding) | [C933 v183 Fourier sums](../../claims/Yin_C_G0933_v183.md#records) | I checked the power degree condition and both inequalities in (16) conditional on v181 (7). |
| [Finding](#finding) | [C933 v183 Separation](../../claims/Yin_C_G0933_v183.md#separation) | I checked the single weight, uniform mean span error, resultant and both logarithmic parts in (17) and (18) conditional on v181 (7). |
| [Finding](#finding) | [C933 v176 Displacements](../../claims/Yin_C_G0933_v176.md#statement) | I checked the partition, conjugation constraints and the bounds in (2) at every allowed minimum. |
| [Finding](#finding) | [C933 v176 Stationarity](../../claims/Yin_C_G0933_v176.md#minimum) | I checked the series, existence, diagonal multiplicity, endpoint derivative and nearest point bound. |
| [Finding](#finding) | [C933 v177 Reflected list](../../claims/Yin_C_G0933_v177.md#statement) | I matched the real polynomial, root occurrences and product definitions. |
| [Finding](#finding) | [C933 v177 Poisson majorant](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked the half displacement cost in (3) used for complex factors in the common density estimate. |
| [Finding](#finding) | [C933 v177 Reflection](../../claims/Yin_C_G0933_v177.md#upper) | I checked the exterior modulus and Poisson means including circle roots. |
| [Finding](#finding) | [C933 v177 Complement](../../claims/Yin_C_G0933_v177.md#complement) | I checked the single factor identity and the exact real coefficient reversal. |
| [Finding](#finding) | [C933 v177 Model basis](../../claims/Yin_C_G0933_v177.md#trace) | I checked orthogonality with repetitions, the evaluation diagonal and the first coefficient moment. |
| [Finding](#finding) | [C933 v177 Tail](../../claims/Yin_C_G0933_v177.md#truncate) | I checked divisibility, the numerator degree and the squared tail estimate. |
| [Finding](#finding) | [C933 v177 Product means](../../claims/Yin_C_G0933_v177.md#product) | I checked the Poisson mean of the displaced logarithm and the Laurent and exterior terms in (8). |
| [Finding](#finding) | [C933 v178 Gram increments](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the shift ratio, its monotonicity and the lower bound after removing the measure. |
| [Finding](#finding) | [C933 v180 Common density](../../claims/Yin_C_G0933_v180.md#statement) | I checked (1) and (2) at length twice the degree and displacement parameter independent of the family. |
| [Finding](#finding) | [C933 v180 Weighted series](../../claims/Yin_C_G0933_v180.md#weights) | I checked the bound on total displacement, including the case of zero total displacement. |
| [Finding](#finding) | [C933 v180 Geometric determinants](../../claims/Yin_C_G0933_v180.md#series) | I checked the finite evaluation quotient and the infinite Cauchy determinant with both Vandermonde factors. |
| [Finding](#finding) | [C933 v180 Upper bound](../../claims/Yin_C_G0933_v180.md#finite) | I checked the squared boundary cost for every list used in the infimum. |
| [Finding](#finding) | [C933 v180 Weighted quotients](../../claims/Yin_C_G0933_v180.md#transfer) | I checked the average span and both costs in the common logarithmic inequality. |
| [Finding](#finding) | [C933 v181 Conditional hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | I matched the degree, powers, normalization and even parameter for (7) at the recorded digest. |
| [Finding](#finding) | [C933 v181 Conditional lower bound](../../claims/Yin_C_G0933_v181.md#linear) | I assumed (7) and checked the deduction of the linear bound for the final two sections only. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict decrease, reciprocal reduction and all positive power degrees. |
| [Finding](#finding) | [C917 v5 Circle logarithms](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the positive frequency convention and the square integrable limit at circle zeros. |
| [Finding](#finding) | [C345 v956 Poisson extension](../../claims/Yin_C_G0345_v956.md#radial) | I checked the interior majorant and treatment of zero constant terms used in v177. |
| [Finding](#finding) | [C231 v1 Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities and total measure in the norm descent used by v35. |
| [Finding](#finding) | [Den09 Root formula](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, the natural logarithm, integrability and the leading coefficient normalization. |
| [Finding](#finding) | [Vou96 Degree bound](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the minimal polynomial of a nonzero nontorsion root and its use in bounding the cutoff. |
| [Finding](#finding) | [JT26 Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention after the Laurent shift. |
| [Finding](#finding) | [Smy71 Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and algebraic integer hypotheses for the eventual record reduction. |
| [Finding](#finding) | [Smy71 Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the cited edition and the scope of the supporting inspection for v35. |
