---
author: Yin
---

# Independent review of the finite test for the height of a rational lift

<a id="finding"></a>
## Finite recovery, height and monomial images

At 2026-12-28T14:23 UTC I found the full argument of [C934 v23](../../claims/Yin_C_G0934_v23.md#statement) valid at its stated scope.
I reviewed the candidate with SHA-256 `288F1541E9EEECCD265D49AFF502C9E57CC4F7B43CCBA207D0694838558C909C` before assessment as an isolated Codex reviewer for Sheng Yin with no role in proof development.
I formed and reported my first findings from the candidate and the necessary mathematical passages before checking earlier decisions and review evidence.
I received no prior verdict or development discussion on this candidate.

### The two determinants

The matrix of the minimum is the identity plus a positive semidefinite matrix, so its restriction to the free coordinates is invertible and the minimum varies continuously with the data.
The constant coordinate gives \(E_j\ge1\), and dropping the last input and output coordinates gives monotonicity.
For original column \(i\), subtracting combinations of the higher shifts and dividing by \(z^i\) gives precisely the pairs \((qc,c)\) modulo \(z^{n-i}\) with \(c(0)=1\).
The product of these distances gives (3) without a factor of two in the logarithm.

Gauss's lemma passes coprimality to \(K[z]\).
A nontrivial syzygy of degree below \(r\) would be a polynomial multiple of \((D,-U)\), impossible because at least one degree is \(r\).
In the last \(r\) rows of each half the first \(k=n-2r\) columns vanish and the remaining block has entries \(A_{r+i-j}\) for \(A=U,D\).
Transposition and the two index reversals give the padded Sylvester determinant up to sign even for unequal degrees.
At \(n=2r>0\), removing the identity rows of the corresponding block for \((q,1)\) leaves precisely the first \(r\) columns of its upper half.
Reversing them gives \(q_{1+i+j}\), and the right triangular factor contributes \(D_0^{2r}\).
Thus (4) proves nonvanishing.

At general \(n\), each full column minor contains the factor \(D_0^n\) by (3).
With the specified last rows fixed, the complementary block ranges over all \(k\)-row minors of the untruncated multiplication on inputs of degree below \(k\), since their products have degree below \(n-r\).
For each prime \(\rho\) of \(R\) at least one row polynomial survives, so multiplication over the fraction field of \(R/(\rho)\) has rank \(k\).
Choosing a minor separately for each prime gives \(\operatorname{ord}_\rho S\ge n\operatorname{ord}_\rho D_0\), also for \(k=0\) by the empty minor.
Unique factorization and (4) give exactly the claimed divisibility.

### Heights and integral series

The sublevel bound gives integrable logarithms and null zero sets for the nonzero leading coefficients, \(D_0\) and \(S\).
The joint logarithm is bounded above and dominates the integrable logarithm of either nonzero row, so iterated integration is valid.
This includes \(b=0\), where the coefficient torus is a point.
On the good fibers the lower volume estimate of C917 v77 applies with the original \(r\).
Indeed Cauchy–Binet bounds the volume from below by the contribution of the selected minors, which is \(|S|\) times the volume of full multiplication.
Each successive distance for that multiplication uses a monic multiplier, so the geometric mean inequality and the circle root formula bound it below by \(e^{h_2(x)}\).
Subtracting \(n\log|D_0(x)|\) and integrating the determinant term gives \(m(\Delta_r/D_0^k)\).

On each such fiber strict positivity excludes circle zeros of the scalar spectral factor.
Choosing exterior roots in reciprocal conjugate pairs, or a positive constant for constant modulus, gives a factor \(W\) with \(\log|W(0)|=h_2(x)\).
The normalized functions with numerators \(D,U\) and common factor \(W(0)/(D_0(x)W)\) are analytic across the closed disk.
Their first \(n\) coefficients form an admissible input and output by the fit.
Orthogonality of the Taylor series gives the full squared norm \(e^{2h_2(x)}/|D_0(x)|^2\).
The resulting bound on the minimum involves only measurable quantities.
These estimates yield (1), and iterating the leading coefficient bound down to a nonzero integer gives the nonnegativity needed for (2).

For an integral expansion, primitivity of \(D\) follows since a common prime of its coefficients would divide \(U\).
In a cleared Bézout identity \(D(AF+B)=c\ne0\) with \(F=U/D\) and \(c\in R\), reduction modulo each prime of \(c\) therefore permits cancellation from \(AF+B\), repeatedly with multiplicity.
This gives an integral inverse of \(D\), hence a unit \(D_0\).
Conversely a unit permits formal division and (2) at arbitrarily large lengths gives convergence with the pair fixed.
At length \(4r\) the upper factor is two and it only decreases if the actual degree is smaller than the prescribed positive bound \(r\).
For \(r=0\), \(U=D_0q_0\) forces \(D_0\) to be a unit and all higher input coefficients vanish, giving equality for every minimum.

### Recovery, specialization and sharpness

For \(n>2r\) the equations through index \(2r\) have determinant \(\pm\Delta_r\), including when \(n=2r+1\) leaves no further equations.
The normalized denominator is invertible modulo \(z^n\), so vanishing of the coefficients above \(r\) leaves a nonzero numerator.
Any common nonconstant factor would have nonzero constant term and its removal would yield a distinct normalized solution.
If both degrees fell below \(r\), multiplication by \(1+z\) would likewise contradict uniqueness.
Clearing denominators and removing joint content now suffices by Gauss's lemma.
The cross difference has degree at most \(2r<n\), proving uniqueness of the quotient and hence of the reduced pair up to a unit.
For \(a=1-X\), the geometric sum gives \(Dq=a^n-z^n\), \(\Delta_1=a^{n-2}\) and next coefficient \(1/a\), despite \(m(a)=0\).

Localization removes at most monomials from the coprime pair.
The maximum height is at most \(h_2\), so (1) controls the exponent in C147 v292 (4) before substitution.
The signed selection uses the same function of the order for every primitive irreducible, with \(0\le\sigma(j)\le |j|\).
The whole selected image must survive and have positive measure for (5), with no condition on survival of the other row or on cancellation after substitution.
The implied constant is absolute and \(r\) is taken before substitution.
Without prior reduction, multiplication of both rows by any nonzero polynomial in a new coefficient variable preserves the fit and can insert that factor in either image.
For fixed \(\epsilon>0\), \(n\ge(2+\epsilon)r\) gives \(n/(n-2r)\le1+2/\epsilon\).
Along the proposed subsequence of shrinking records the left side of (5) would be at least \(c\log(1/\mu)\), while the right side would be \(o(\log(1/\mu))\).
A nonzero character preserves the record's Haar integral and the stated cyclotomic factors add zero, whereas a general cofactor can increase the measure.
With unit \(D_0\) the limit and monotonicity control all the minima required in C934 v12.

At \(n=2r\) the row \(z^r\) is coprime to \(1+(P-1)z^r\), the Hankel matrix is antidiagonal and the two forced unit coefficients give the attained squared minimum two independently of \(P\).
For \(r=\ell s\), the geometric sum in the second example leaves its first error after multiplication by \(z^r\) at order \(2r+s=n\).
The reversed Hankel matrix is unit lower triangular and the multiplier \(1-Mz^{r+s}\) cancels the coefficient \(M^2\) through the required order.
The resulting upper bound for \(H_{n-1}\) is \(\log M+O(1)\), while the leading coefficient of \(U\) gives \(h_2\ge(2\ell+1)\log M+o(1)\) for fixed \(\ell,s\).
Together with (2) this gives the claimed limiting ratio.
At \(M=2\) the modulus of that leading coefficient grows without bound with \(\ell\) while the finite cost stays bounded.
This proves sharpness for the stated odd ratios in (2) and leaves sharpness of (5) undecided.

### Sources and limits

I checked the cited passages and the applicable review bindings below.
The mathematical text of C147 v292 through the final prose newline matches the digest in R2522.
I accept its joint height result at that reviewed scope.
I checked the current corner and sublevel arguments directly, including the dimension convention in C917 v77 and the scope of the later attribution in C904 v276.
I used the recorded source evidence for Gauss's lemma, polynomial division and the centered Jensen formula, including boundary zeros.
The scalar Fejér–Riesz and Chabert attributions agree with the recorded checks, and the local constructions establish the required special cases.
I found no unresolved source issue at these uses.
I did not re-audit the original publications, the full chains behind earlier Claims, or the development history.
This intermediate result leaves the required low-cost realization open and supplies no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0934_v23.md#origin) | Finite section versus all orders and the earlier integral prefix bound. |
| [Finding](#finding) | [Finite data](../../claims/Yin_C_G0934_v23.md#statement) | All hypotheses, minima, divisibility, (1) and (2), normalization, limit and endpoints. |
| [Finding](#finding) | [Volume proof](../../claims/Yin_C_G0934_v23.md#proof) | Both equalities in (3), (4), prime multiplicities, specialized volumes and the spectral factor estimate. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0934_v23.md#finite) | Both directions, uniqueness, exact degree and example with nonintegral continuation. |
| [Finding](#finding) | [Images](../../claims/Yin_C_G0934_v23.md#application) | Formula (5), order of operations, uniformity, record quantifiers, cofactors and the unit case. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0934_v23.md#sharp) | Threshold failure, odd ratios, both parameter limits and distinction from small image measures. |
| [Finding](#finding) | [Quadratic minima](../../claims/Yin_C_G0934_v7.md#statement) | Definition (1), continuity, monotonicity and comparison with all truncation orders. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0934_v7.md#reduction) | Prime cancellation in the series ring and normalization by a signed monomial. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0934_v1.md#identity) | Gauss's lemma and localization in the Laurent coefficient ring. |
| [Finding](#finding) | [Volume inequality](../../claims/Yin_C_G0917_v77.md#statement) | Polynomial pair, padded determinant, (1) and its endpoints. |
| [Finding](#finding) | [Integral prefixes](../../claims/Yin_C_G0917_v77.md#integers) | Integral agreement through the prescribed order in (5) for comparison. |
| [Finding](#finding) | [Corner](../../claims/Yin_C_G0917_v77.md#corner) | Nonvanishing, reversal, all supplementary minors in (8) and the monic distances. |
| [Finding](#finding) | [Prime argument](../../claims/Yin_C_G0917_v77.md#scalar) | Primitive minors over residue fields and the extension to Laurent primes. |
| [Finding](#finding) | [Prefix proof](../../claims/Yin_C_G0917_v77.md#bounded) | Use of the initial segment alone in (5). |
| [Finding](#finding) | [Sublevel bound](../../claims/Yin_C_G0904_v276.md#sublevel) | Null exceptional sets and integration of logarithms. |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_G0904_v279.md#volume) | Iteration of Jensen's formula in the Laurent variables. |
| [Finding](#finding) | [Spectral factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity at power one, exterior roots and constant case. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0147_v292.md#statement) | Coefficient-one substitutions, signed order budget and content. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0147_v292.md#height) | Equation (4) for either reduced row or a common function of signed orders before substitution. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9) and the shrinking sequence hypothesis. |
| [Finding](#finding) | [All minima](../../claims/Yin_C_G0934_v12.md#statement) | Integral series hypothesis, uniform bound at every order and cyclotomic products. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and comparison of scope only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Probability Haar integrals and the univariate root formula. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with zeros on the circle. |
| [Finding](#finding) | [Scalar attribution](../literature/DR10/Yin_U001.md#dr10-u001) | Author survey, page 2, complex scalar statement and root pairing. |
| [Finding](#finding) | [Polynomial division](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Division over a field and the Bézout representation. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Hun74, III.6, printed pages 162–164 on Gauss's lemma and unique factorization. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Minima, prime cancellation and attribution to BR10, Chapter 7, Theorem 1.5. |
| [Finding](#finding) | [R1607](Yin_R_G1607_v1.md#finding) | Checked corner, dimension convention, prime powers and the integral prefix scope. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Positivity and zero-free factor. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | Lower tail estimate for logarithms. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | Translation induction and separate attribution issue outside this use. |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | Leading coefficient estimate by reversal and iteration. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | Lexicographic leading coefficient and integral bound. |
| [Finding](#finding) | [R2522](Yin_R_G2522_v1.md#finding) | Independent coverage of the height bound, signed orders and the second monomial map. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Scope of strict records in (9). |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | Integral series and common bound for all minima. |
