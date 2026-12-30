---
author: Yin
---

# Independent review of the coefficient in the least joint height

<a id="finding"></a>
## The reflected product and the extension to primitive irreducible denominators

At 2026-12-30T01:39 UTC I found the full statement and argument of [C933 v228](../../claims/Yin_C_G0933_v228.md#statement) supported, including (1) through (17) at the stated scopes.
I reviewed the file before assessment at SHA-256 `521CE62C30D33EEFFD3E31BB379AD8CC94BF42ACF3651C328A0685C5658B3A9D`.
Sheng Yin is the human record author.
I worked as a separate AI reviewer outside proof development.
I formed and reported my first findings from the candidate alone before reading the cited arguments, their decisions, earlier findings and source evidence.
I received no development discussion, author defense or prior verdict on the candidate.

### Evaluation and the two bounds for the gap

I checked (1) for every \(R>0\) and every finite positive mass \(d\) with finitely many distinct atoms and a bounded residual density, without a symmetry assumption.
The bounded density \(p\) from v227 gives a continuous \(K*p\) and makes its pairing with \(\sigma\) absolutely integrable before the exchange of integrals.
The identity \(2\mathscr Lh_R=d-p\) permits pairing with \(h_R-\mu\) in \(L^2\).
Consequently
\[
 \int p(f-\mu)\,dx
   =d\delta_R-2d(X_R-R\delta_R)-b\delta_R
   =d(R\delta_R-2X_R).
\]
Adding \(d\delta_R\) gives the sign and factor of (10).

At \(x_i\) the identity \(\operatorname{arcosh}(1/t)=\log((1+\sqrt{1-t^2})/t)\) for \(0<t\le1\) gives (11) upon adding \(K\) and subtracting the square root.
Here \(A=b/m_i>1\), so v227 (12) applies even at small positive penalties.
The regular part \(f_i\) is continuous near this atom and one can approach it from the full measure set of comparison.
Testing against \(p_0\) retains the other half of the mixed interaction and the entire continuous interaction.
Only the self-pair at each atom is lost, giving precisely \(U\) in (1).
Without atoms, \(p_0\) meets the cap once \(b\ge M\), forcing equality with \(f\) and zero gap.
Thus \(-U/d-(a+1)\mu\) bounds \(F_R(a)\) above for every penalty and equals it eventually, proving the zero criterion including equality.

For positive \(S\), the count of centers gives \(d\le M+L\), also for one center with \(\eta=1\).
The two families of supports in (12) are each disjoint under the stated size condition.
In the upper construction at most one center contributes up to \(b'+L^2/b'\).
For the remaining centers, \(\sin(\pi\rho)\ge2\rho\) bounds the total in shell \(j\) by \(2L^2/(b'j^2)\).
Thus \(C_3>2(1+\pi^2/3)\) suffices once \(C_2\) ensures \(b'\ge b/2\) and the support restriction.
The modified density has the right mass since each atomic replacement has mass one before weighting.
This verifies the least majorant comparison with absolute constants.

The integrated remainder for parameter \(b'\) is \(O(\sum_i m_i^4/(b')^3)=O(SL^2/b^3)\).
Together with \(b/b'=1+O(e_b)\) this proves (13) on both sides.
At the atoms the summed error is at most \(S\log(b/b')\), and the continuous error is at most \(M\delta_R\).
These give the asserted one-sided defect \(O(Se_b/d)\).
Restoring \((R+1)\delta_R\) contributes \(S/(2d)\) to the constant in (2), and \(\log(1+R)-\log R=O(1/R)\).
In particular \(F_R(a)\to\infty\) for each fixed \(a\ge1\).
For the monic irreducible integer inputs with \(s>0\) in v227 (5), substituting this constant gives the same coefficient for \(J\).

### Optimization for real degree ratios

For \(a\ge1\) dropping \(-(a-1)\delta_R\) gives the upper envelope \(S(1+\log(b/b_0))_+/b\) for the quotient.
Its maximum over all positive \(b\) is \(S/b_0\), valid even when \(b_0\le d\).
Retaining the term instead gives (14).
The equation defining \(W\) has a unique nonnegative solution and \((a-1)d/b_*=W\).
For \(d<b\le b_*/4\) the monotone derivative is at least \(3S/(2b_*)\) by (13) at the upper endpoint.
The bound \(1-\log4-W/2<0\) for \(dF_R/S\) therefore excludes the entire interval, including when \(W=0\).
For larger \(b\), \(e_b\le16e_{b_*}\) and \((a-1)d/b\le4W\).
In (14) divided by \(b\), the derivative of the main term changes sign once at \(b_*\).
The error in \(F_R/(S(R+1))\) is \(O(e_{b_*}(1+W)/b_*)\) throughout this range, so its ratio to the main maximum is \(O(e_{b_*})\) since \((1+W)/(1+W/2)\le2\).
Taking the positive part is Lipschitz.
This proves the relative estimate (3) even for unbounded \(W\), and the sharper equivalence to \(S/b_0\) follows in the indicated small parameter limit.

### Reflection, separation and records

A boundary logarithm belongs to \(L^2\), and Poisson averaging an interior factor multiplies its Fourier coefficients by the corresponding radial powers.
Pairing the probabilities therefore gives (4), including every interior diagonal and every pair of copies of an interior point.
The product of two boundary atoms contributes only for different points.
For distinct roots on opposite sides, or with one on the boundary, the normalized distance is \(x_{ij}\).
On the same strict side the difference of the two squared distances is \((1-|w_i|^2)(1-|w_j|^2)\).
The ordered root product contributes \(\log\Delta-2(d-1)\log q\) and the radial normalization subtracts \(2(d-1)(\mu-\log q)\).
This proves (5) with complex coefficients, also for the empty off-diagonal sum in degree one.
With \(s>0\) simple boundary roots we have \(\omega=1\) and \(S=s\), giving (6).

For a primitive irreducible integer input a common root with its reversal implies association over the integers by primitivity.
Positive measure excludes a rational circle root, so \(s>0\) implies \(d\ge2\) and \(|P(0)|=q\).
The scaled Vandermonde determinant has modulus \(\sqrt\Delta e^{-(d-1)\mu}\).
Subtracting rows within disjoint pairs preserves this determinant and leaves each changed row of norm at most \(\sqrt d\,d x_{ij}\).
For reflected pairs this uses \(|r^j-r^{d-1-j}|\le d(1-r)\) with coincident phases.
Hadamard's inequality now yields (15).
Using one pair at a time bounds \(1/\eta\) and each Poisson maximum, and summing at most \(d\) such maxima still gives the stated bound on \(\log(M+L)\).
Using all reflected pairs and doubling the logarithm contributes \(d\log d+(d-s)\log d\) to the loss, giving (16).
Thus under (8) both \(\log(M+L)\) and \(\log(ad)\) are \(o(a\mu)\) while \(\log b_0\ge(1-o(1))a\mu d/s\).
This suffices for the equivalence in (6).

On a shrinking strict record sequence the hypotheses in v226 hold eventually by v35, including preservation of degree under positive powers.
Both \(R_0/2\) and \(R_0\) lie in the range of v226 (11) since \(G\gg k\) and \(R_0\to\infty\).
By concavity the cost of subtracting \((R_0+1)\delta_{R_0}\) is \(O(Z\log L_0/L_0)\), using the difference between the two estimates.
Multiplying (1) by \(d\) gives (9), even for \(s=0\).
This is a necessary restriction on such sequences.

### The arithmetic estimate

I checked (7) for every primitive irreducible integer polynomial \(P\) of positive degree and positive total logarithmic measure, every integer \(D\ge d\) and every integer \(n\ge1\).
A change of sign preserves the height and permits \(q>0\).
The zero root is excluded for \(P\) and contributes a uniform probability for \(Q\).
In the lower bound a boundary atom of \(\sigma_Q\) cannot be a logarithmic singularity of \(f\) since avoidance of \(P\) gives coprimality over the rationals by primitivity.
The reflected pair estimate contributes at least the logarithm of each original distance after the radial terms from both measures are restored.
The leading factors are \(q^l\) and \(|\operatorname{lc}Q|^d\), also for constant \(Q\).
The resultant is a nonzero integer so the weighted logarithm of \(Q\) is at least \(-lA_R/d\).
We have \(A_R>0\), \(l<nD\), \(\int\pi_R f=\mu-B_R\) and \(0\le\pi_R\le R+1\), giving the lower bound after taking the supremum.

In the upper bound \(\sigma/d\) has exactly the normalization of v213.
The identity for \(\beta(h_R)\) follows from (10) with the full \(\mu\), including \(\log q\).
When \(J=0\) the needed upward shift is at most \((a-1)\delta_R\), which tends to zero.
Otherwise the constant trial near zero and (2) at infinity ensure an interior maximizer.
For the secant, on strict separation \(2\mathscr Lg_{x,y}\le-dx+d(x+a)=D\), where \(x\) here denotes the smaller penalty.
On contact the nonnegative difference \(g_{x,y}-h_x\) vanishes and its Poisson difference quotients are nonpositive there.
The \(L^2\) limit preserves this sign since \(\mathscr Lh_x\) and \(\mathscr Lh_y\) are bounded.
Hence the density is admissible for each pair.
If \(u=(F_y-F_x)/(y-x)\) and \(E=\int(g_{x,y}-f)\), expansion yields
\[
 |u-E|\le\delta_x-\delta_y,\qquad
 \beta(g_{x,y})=F_x-(x+a)u+(a-1)E .
\]
For the adjacent intervals the convex combination of the slopes equals \(J\).
Replacing \(x\) by the maximizing \(R\) in the slope coefficient costs at most \(|F_y-F_x|\), which tends to zero.
Thus the combined excess tends to \(J\) and the combined functional to \(F_R-(R+1)J=0\), with no differentiability requirement on \(\delta_R\).

Poisson averaging at radius \(e^{-1/N}\) can lower the function by at most \(D/(2N)=1/(2n)\), so compensation preserves both inequalities.
The new probability density is at most \(1+2N\) and the gradient bound \(O(DN)\) on the disk follows by differentiating the regularized factors.
On a disk of radius \(1/(5N^2)\) about a boundary point \(z\), the logarithm of the polynomial modulus is therefore at most \(g(z)+O(1)\), using reversal and \(d\le N\) for the exterior.
The maximum principle for the divided polynomial gives the first bound of the rounding argument when the root lies within half this radius.
Outside that smaller radius direct division suffices.

For \(m>0\) the \(mD\) symmetric quantiles have count discrepancy at most one.
The radius \(e^{-1/(mDN)}\) gives variation at most \(2\log(4mDN)\) and an integrated radial error at most \(mD\|\xi\|_\infty/(mDN)\le3\).
The product has no zeros in the closed disk before reversal, giving the interior estimate by harmonicity and the exterior estimate after reversal to degree \(mD\).
Conjugate choices agree by symmetry.
For \(m=0\) the constant one works exactly.

The sum of the \(L_i\) is \(D(\mu-\log q)+\int g\,d\sigma\), giving (17).
The product of the widths divided by the covolume at \(h=kD\) is \(2^v q^{D-1}\ge1\), counting complex conjugates twice.
The index step in C147 v227 uses primitivity, and its volume argument produces a nonzero evaluation whose components are all nonzero by irreducibility.
Multiplication by powers of \(qz\) gives a real basis for rounding with a constant depending only on \(P\).
The allowed nonzero error when the target lies in the lattice is essential at \(S_n=0\).
This works in degree one even at equality of the two products.

The interpolation polynomial has degree at most \(mD+d-1<kD\), and each value makes the next division exact over the reals.
The invariant follows from \(N-(n-k)d-kD=(n-k)(D-d)\ge0\).
With \(D=d\) the final remainder vanishes.
Telescoping gives the two expressions for the same \(Q\), with integral coefficients and residues \(T_n(\alpha_i)\) not all zero.
In each summand the denominator cancels the scale \(e^{mL_i}\) up to an absolute power of \(2N\), leaving \(e^{m\beta}\le1\).
The final coefficient correction \(T\) has circle supremum at most \(n(D-d)/2\).
Summing and taking logarithms yields an absolute coefficient of \(\log(2N)\) and a finite additive constant depending only on \(P\).
The excess mean at most \(J+1/n\) gives (7), including \(n=1\).
The limit holds at fixed \(P,D\) for the nonzero resultant constraint.

### Evidence and limits

I found the source evidence adequate for these uses.
I used the recorded Den09 convention for total measure and JT26 product convention for the resultant, including the leading coefficients.
For Hadamard's inequality in (15), the singleton principal blocks of the positive definite row Gram matrix give the required product by Nay18, Theorem 1.1.
The record reduction uses the strict Smy71 threshold through v35.
The lattice argument proves the strict volume step directly, with Fuk19 identifying the result.
I used those source records without re-auditing the publications.

Each of the ten cited Claim versions selects a proved decision.
The SHA-256 digests of the texts preceding their assessment histories, with LF line endings and one final LF, agree with those in the respective independent reviews below.
I checked the cited arguments and the scope of those findings, relying on existing coverage of earlier inputs to the record and determinant results.
I did not recheck every transitive proof.
This review concerns the intermediate Claim alone and excludes strategy, authorization history, existence of shrinking records and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Contributions](../../claims/Yin_C_G0933_v228.md#origin) | Mathematical comparisons with the fixed constant, determinant, monic optimization and evaluation lattice. |
| [Finding](#finding) | [Measure estimates](../../claims/Yin_C_G0933_v228.md#statement) | All masses, penalties and degree ratios in (1) through (3), the atomless case and both limiting regimes. |
| [Finding](#finding) | [Polynomial statements](../../claims/Yin_C_G0933_v228.md#polynomials) | Multiplicities, distinct roots, arithmetic hypotheses, integer degrees, uniformity and (4) through (9). |
| [Finding](#finding) | [Testing at the atoms](../../claims/Yin_C_G0933_v228.md#evaluation) | Absolute integrability, both pairings, (10) and (11), the diagonal exclusion, zero criterion and unconditional maximum. |
| [Finding](#finding) | [Uniform estimate](../../claims/Yin_C_G0933_v228.md#error) | Disjoint supports, cap with absolute constants, (12), (13), both integrated errors, positivity and (2). |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0933_v228.md#optimization) | Localization, (14), unique maximum, relative error and limits including unbounded W. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0933_v228.md#disc) | Reflection for both kinds of pair, ordered product, leading coefficient and radial terms. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0933_v228.md#separation) | Reversal, (15), all disjoint reflected pairs, (16), and sufficiency of (8). |
| [Finding](#finding) | [Record restriction](../../claims/Yin_C_G0933_v228.md#records) | Two admissible penalties, concavity and error after multiplication by the degree in (9). |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0933_v228.md#integer) | Probability normalization, general numerator degree, zero roots, coprimality and the resultant including both leading factors. |
| [Finding](#finding) | [Nonmonic weight](../../claims/Yin_C_G0933_v228.md#majorant) | Contact, two secant slopes, limiting error, zero case, smoothing and (17). |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G0933_v228.md#rounding) | Divided polynomial, quantiles, evaluations, lattice widths, degrees, nonzero residue, telescoping and logarithmic loss. |
| [Finding](#finding) | [v227 normalization](../../claims/Yin_C_G0933_v227.md#statement) | Admissible functions, energy, real penalties and derivative. |
| [Finding](#finding) | [v227 coefficient](../../claims/Yin_C_G0933_v227.md#polynomials) | Comparison with the constant and fixed monic polynomial asymptotic in (5). |
| [Finding](#finding) | [v227 obstacle](../../claims/Yin_C_G0933_v227.md#obstacle) | Concavity, continuous derivative, density cap, contact and least majorant in (6) and (7). |
| [Finding](#finding) | [v227 atom](../../claims/Yin_C_G0933_v227.md#atom) | Support, mean error, singular coefficient, mass and exterior bound in (10) and (11). |
| [Finding](#finding) | [v227 comparison](../../claims/Yin_C_G0933_v227.md#limit) | Individual lower estimate (12) in the presence of the remaining positive measure. |
| [Finding](#finding) | [v226 parameters](../../claims/Yin_C_G0933_v226.md#records) | Shrinking hypotheses, Gram length, normalization, growth of G and definition of Z. |
| [Finding](#finding) | [v226 approximation](../../claims/Yin_C_G0933_v226.md#lengths) | Range of real penalties and uniform error in (11). |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, eventual reciprocity, parity and degree under positive powers. |
| [Finding](#finding) | [v210 linear factors](../../claims/Yin_C_G0933_v210.md#determinants) | Reflected probabilities, boundary factors and nonmonic mean. |
| [Finding](#finding) | [v182 reflection](../../claims/Yin_C_G0933_v182.md#disc) | Off-diagonal identity and ordered multiplicities in (18). |
| [Finding](#finding) | [C147 v225 product](../../claims/Yin_C_G0147_v225.md#discriminant) | Discriminant normalization, integrality, nonmonic scaling and degree one. |
| [Finding](#finding) | [v212 resultant](../../claims/Yin_C_G0933_v212.md#mixed) | Order zero in (5), adaptation from span to degree and leading coefficients. |
| [Finding](#finding) | [v213 monic bounds](../../claims/Yin_C_G0933_v213.md#statement) | Comparison of the limiting rate and weaker finite error here for nonzero resultants. |
| [Finding](#finding) | [v213 functional](../../claims/Yin_C_G0933_v213.md#dual) | Probability convention and the affine functional of (5). |
| [Finding](#finding) | [v213 weights](../../claims/Yin_C_G0933_v213.md#secant) | Both cases, the Poisson difference quotient and the identities and limits in (7). |
| [Finding](#finding) | [v213 regularization](../../claims/Yin_C_G0933_v213.md#smooth) | Compensation, gradient and divided polynomial bounds, degree and errors in (8) through (10). |
| [Finding](#finding) | [v211 quantiles](../../claims/Yin_C_G0933_v211.md#envelope) | Discrepancy, radial error, symmetry, nonvanishing, harmonic continuation and reversal. |
| [Finding](#finding) | [C147 v227 lattice](../../claims/Yin_C_G0147_v227.md#lattice) | Index, conjugate coordinates, volume, arbitrary translates and nonzero error in (7) and (8). |
| [Finding](#finding) | [Total logarithm](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable Jensen formula including boundary zeros and leading coefficient. |
| [Finding](#finding) | [Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions for degrees, multiplicity and leading factor. |
| [Finding](#finding) | [Hadamard inequality](../literature/Nay18/readme.md#edition) | Theorem 1.1 on page 2 applied to singleton blocks of the row Gram matrix. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold on printed page 169 as used by v35. |
| [Finding](#finding) | [Volume argument](../literature/Fuk19/readme.md#edition) | Attribution of the strict volume criterion in the lattice proof to section 1.3, Theorems 1.3.1 and 1.3.2. |
| [Finding](#finding) | [R2808](Yin_R_G2808_v1.md#finding) | v227 obstacle, single atom, comparison and fixed polynomial coefficient. |
| [Finding](#finding) | [R2806](Yin_R_G2806_v1.md#finding) | v226 hypotheses and comparison at the required determinant lengths. |
| [Finding](#finding) | [R2520](Yin_R_G2520_v1.md#finding) | v213 monic statement, affine functional, secants and regularization. |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | C147 v227 finite evaluation lattice at all admissible heights. |
| [Finding](#finding) | [R2515](Yin_R_G2515_v1.md#finding) | v210 representation by root probabilities and its normalization. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | v35 strict record reduction and power descent. |
| [Finding](#finding) | [R2308](Yin_R_G2308_v1.md#finding) | v182 scaled distances and ordered discriminant product. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | C147 v225 nonmonic discriminant calculation. |
| [Finding](#finding) | [R2517](Yin_R_G2517_v1.md#finding) | v212 weighted coprime resultant estimate. |
| [Finding](#finding) | [R2516](Yin_R_G2516_v1.md#finding) | v211 symmetric quantile approximation and reversal. |
