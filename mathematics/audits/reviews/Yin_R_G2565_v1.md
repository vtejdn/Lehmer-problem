---
author: Yin
---

# Independent review of the common divisor bound for reciprocal sums

<a id="finding"></a>
## The proportions and factor bounds hold

At 2026-12-29T03:07 UTC I found the full [statement of C964 v6](../../claims/Yin_C_G0964_v6.md#statement) and its proof valid.
I checked the working text before assessment, with SHA-256 `C3C6BDB3A444F2907D45C1C4C77461B95C39D2982F64DAF90BE53B9529D20445`.
The conclusion holds with one absolute choice of \(C\) for every indicated squarefree product, including coincident radii, both signs, every \(D\) in (1) and every monic integer divisor of positive degree.
I was a separate AI reviewer for Yin and took no part in developing the proof.
I formed and reported my initial findings from the fixed argument and the mathematical passages it cites before consulting earlier assessments and review conclusions.
I received no development discussion or author defense.

### Separation and the complete root count

Each integer \(|A_i(0)|=\rho_i^{h_i}\) is at least two, so all seed roots have distance at least \((\log 2)/H\) from the unit circle.
The sum of positive log distances over unordered pairs is at most \(\binom H2\log 2+(H-1)L\).
The nonzero integral discriminant bounds the sum of the negative parts in absolute value by the same quantity.
This controls every subset of pairs, including the empty set for \(H=1\).
It gives the required separation at scale \(\delta\), and moving the center by at most \(\delta\) changes each log distance to another seed by at most \(\log 2\).
On each such disk \(c/H\le |1-\gamma z|\le 1+2e^{2L}\) for every seed \(\gamma\), so the logarithm of the modulus of \(A^*\) is bounded in absolute value by \(O(HK)\).

On the boundary \(z^{D-H}A(z)\) has log modulus at least \(c'D/H-O(HK)\).
It and \(\pm A^*(z)\) are entire, and the first has exactly one simple zero inside since the disk omits zero and all other seeds.
Condition (1) makes the comparison strict and the resulting displacement less than \(\delta/2\) and at most \(D^{-2}\).
Indeed, at \(D_0=CH^6K\log(2H)\), the ratios \(HK/(D_0/H)\) and \(\log D_0/(D_0/H)\) tend uniformly to zero as \(C\) increases, and both decrease thereafter.
Every other zero lies outside this disk, proving uniqueness of the nearest zero even when \(D^{-2}\) exceeds the separation scale.

Conjugation permutes the seeds, so the circle quotient splits into \(z^{D-H}\) and the factors \((z-\beta)/(1-\bar\beta z)\).
Each factor winds once clockwise and contributes \((1-|\beta|^2)/|z-\beta|^2\) to the angular derivative.
The total negative contribution has magnitude \(O(H^2)\), leaving a strictly increasing argument with increment \(2\pi(D-2H)\).
The resulting \(D-2H\) distinct circle roots, the \(H\) exterior roots and their \(H\) inverses exhaust the degree for either sign.

### Uniform bounds for every divisor

The exterior log moduli sum to at most \(L+HD^{-2}\) since the logarithm is 1-Lipschitz on \([1,\infty)\).
In the ordered discriminant product for \(R\), at most \(4eH\) pairs involve a root off the circle.
Each positive log modulus contributes to the upper bound for those log distances at most \(2(e-1)\) times.
The complementary sum over distinct circle roots is therefore at least \(-O(eK)\), by integrality and simplicity.
For \(0<\theta<1\) the logarithmic series converges absolutely, and \(|1-\theta z|^2=\theta|1-z|^2+(1-\theta)^2\) on the circle.
The diagonal costs \(v\log D\) and the off-diagonal correction is at most \(v(v-1)/D\le e\), proving (5) also when \(v=0\).
For each seed the second squared norm in Cauchy–Schwarz is \(-\log(1-1/(\theta|\beta|^2))=O(\log(2H))\) by (3) and \(D\gg H\) with sufficiently large constant.
Summing the errors for the \(h_i\) roots requires no separation between radii.

Multiplication by \(A_i\) on \(\mathbb Z[X]/(R)\) has integral determinant, with eigenvalues \(A_i(\alpha)\) over \(\mathbb C\).
The complementary monic divisor gives the divisibility, and taking absolute values removes both the resultant sign and the choice of sign in \(F(\beta)=\pm A^*(\beta)\).
The product \(V_i(F)\) is nonzero and \(\log|V_i(F)|\le h_i H\log 2+Hh_i\log\rho_i+h_iL=O(HK)\).
At a matching exterior root the replacement of \((D-H)\log|\alpha_\beta|\) by \(D\log\rho_i\) costs at most \(D^{-1}+H\log\rho_i\).
All other seed products there satisfy the subset bounds above.
At each interior root every distance to a seed is between \(c/H\) and \(1+e^L\).
Thus the total error off the circle, including the change from \(v\) to \(e\) in the mean, is \(O(H^2K)\).

Dividing by \(D\log\rho_i\) uses \(1/\log\rho_i\le H/\log 2\).
After multiplication by \(H\), the two terms in (6) at \(D_0\) are bounded up to absolute factors by
\[
 \frac{1}{CH^2\log(2H)}
 \quad\text{and}\quad
 \sqrt{\frac{\log D_0+K}{CK}}.
\]
Since \(\log D_0=O(\log C+K)\) and both terms decrease with \(D\), their sum can be made uniformly less than \(1/4\), including the implied constants.
The integer \(|h_jn_i-h_in_j|\) is then less than \((h_i+h_j)/(4H)\le 1/2\).
The common fraction has denominator dividing every \(h_i\), also for a single group, and lies in \([0,1]\).
Summing the log modulus errors proves (2), and \(HD^{-2}\le L/(2g)\) follows from \(g\le H\), \(L\ge\log 2\) and (1).

### Factorization and examples

Every monic divisor has constant term of modulus one, so absence of exterior roots forces all roots onto the circle.
The coefficients after powering are symmetric integral polynomials in the original roots and are bounded by the binomial coefficients.
Finiteness gives torsion for each root, and a product of cyclotomic factors conversely has zero count.
For a positive count, (6) implies \(e\ge3D/(4H)>2H\), forcing a circle root.
An irreducible such divisor shares that root with its reversal by conjugation and cannot vanish at \(1\), so the proportionality constant is \(+1\).
Summation over the irreducible factors gives \(\sum_R t_R=g\), proving both the bound and the assertion for \(g=1\).

For \(X^{h_i}-2\) the roots are simple, distinct degrees give disjoint radii, and \(L=u\log 2\le H\log 2\).
The stated degree threshold suffices and \(m(R)\ge u\log 2/(2g)\) for positive measure, which forces \(g/u\to\infty\) along any such sequence with measures tending to zero.
In the final example the first and last exponents satisfy \(\gcd(q,uq+1)=1\) for every \(u\ge2\).

### Sources and limits

The recorded Smy08 normalization on pp. 322–323 gives the total logarithmic root product and identifies Kronecker's criterion, proved here by the finite set of powered polynomials.
The Sha23 unit for the May 2023 notes supplies Corollary 7.44 on pp. 83–84 with the multiplicity convention of Theorem 7.43 on p. 81.
I checked the statements and their uses against the recorded source inspections and found no unresolved source issue at this scope.
I did not repeat the original source audits.
In v5 the identity \(n_j=jt\) for degrees \(qj\) permits the fraction \(1/q\) at the level of counts.
I checked the v5 decision and the relevant scope of R2564 after my initial findings.
The earlier estimates serve as comparisons only, and the present threshold need not include the whole v5 parameter range.
This review establishes no existence of factors realizing a prescribed intermediate fraction and gives no completion finding for the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0964_v6.md#origin) | The comparison with consecutive multiples and the generalization to arbitrary degrees under (1). |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0964_v6.md#statement) | All quantifiers, root locations, (1)–(2), factor bounds and examples. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0964_v6.md#separation) | Uniform disk and product bounds, (3)–(4), strict comparison, nearest roots and the complete simple root count. |
| [Finding](#finding) | [Circle means](../../claims/Yin_C_G0964_v6.md#means) | Ordered discriminant bound, regularization, (5) and the logarithmic mean at each group. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0964_v6.md#counts) | Integral norms, all errors, uniform rounding in (6), the common proportion and the measure bound. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0964_v6.md#consequences) | Torsion, reciprocity, addition of counts and the number of irreducible factors. |
| [Finding](#finding) | [Earlier proportions](../../claims/Yin_C_G0964_v5.md#counts) | Meaning of the possible fraction for degrees \(qj\). |
| [Finding](#finding) | [Earlier means](../../claims/Yin_C_G0964_v5.md#means) | Comparison of the ordered distance and power sum argument. |
| [Finding](#finding) | [Earlier norms](../../claims/Yin_C_G0964_v5.md#norms) | Comparison of the separate integral determinants and rounding. |
| [Finding](#finding) | [Earlier review](Yin_R_G2564_v1.md#finding) | Recorded independent coverage of the v5 counts, means and norms only. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic root product and attribution of the torsion criterion. |
| [Finding](#finding) | [Disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison on a disk with multiplicities. |
| [Finding](#finding) | [Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and the distinction between the special family and the unrestricted target. |
