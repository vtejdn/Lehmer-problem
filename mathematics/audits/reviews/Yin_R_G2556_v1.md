---
author: Yin
---

# Independent review of complete nontorsion fibers and the height of strict records

<a id="finding"></a>
## Finding on C147 v312

At 2026-12-29T02:21 UTC I found the full statement and argument of [C147 v312](../../claims/Yin_C_G0147_v312.md#statement) valid, including (1)–(7).
I checked the unassessed candidate with SHA-256 `5F3EF65C80A06F01E500E96710100EC11E7803AA32031108D0BCBF81F6A90341`.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my first findings from the candidate and the necessary mathematical passages of its inputs before consulting their assessments, prior reviews and source evidence.
I received no development discussion, draft or author defense.

### One model for all eligible rows

Shifting the joint minimum exponent to zero removes the only possible common monomial and leaves coprime ordinary polynomials.
Nonconstancy makes the coefficient matrix have rank two and every nonzero row gives a nonzero polynomial.
The real reduction and reduced basis give \(H\ge0\), \(k\ge1\) and \(h_I(EY)\le2H+O(1)\).
The multiplier in v310 retains the simultaneous bound (5) of v293.
Taking logarithms and adding the logarithm of the support size costs \(O(k^2+m(F))\) for each nonzero integral combination \(F\).
Thus the same \(J\) covers both entries of \(X\) and every \(C_0aY\) with \(m(aY)\le L\), regardless of the size of \(a\).

The rows \(aE^{-1}\) enter the finite list of v311 before the substitution.
The common choice of representatives and distinct resulting exponents preserve all coefficient lists up to position, including cancellations in combinations.
Taking the minimum valuation at each integer prime gives the content of either gcd from the two individual contents.
Multiplicativity of content therefore gives (2) for the contents after cancellation, including nonprimitive rows.
The inverse basis change preserves the reduced degree, coprimality and nonconstancy.
The original reduced height at \(ME^{-1}\) is \(H\le J\), and right multiplication by \(E^{-1}\) permutes the allowed determinant-one matrices for the unrestricted infimum.
Consequently one model gives both height estimates.

### Excluding all further factors

With the specified \(\delta\), the logarithmic cost from the power in v311 (1) is
\[
 O\!\left(n\log(2nRJ/\delta)\right)
 =O\!\left(Z+k\big(\log(1/\epsilon)+\log T+\log(1/c_0)\big)\right).
\]
Here \(n\ll k\), \(\log(2R)\ll k\) and \(k\log(2+L)\le Z\).
Using \(\log(3D)>1\), \(Z\ge k^2\) and the displayed product bound for \(T\) in v312 gives \(k\log T\ll Z+k(\log\log(3D)+\log(1/\epsilon))\).
This proves the claimed degree dependence for fixed \(c_0\) and also gives \(\log(3d')\ll (1+\log(1/c_0))T\) with an absolute constant before fixing \(c_0\).

For each eligible form all old nonzero nontorsion factors retain their exact orders by the pointwise assertion of v311.
Weighting each class by the corresponding order gives the total measure of the primitive nontorsion part, bounded on the old side by \(L\).
Thus all additional factors, with repetitions, cost at most \(2\delta L\le 2c_0/T^4\).
The degree of any one such factor is at most \(d'\) by the joint support span after a common shift.
Voutier gives \(m(p)>2/\log^3(3\deg p)\) in degree at least two, and a primitive nontorsion linear factor with nonzero constant term costs at least \(\log 2\).
Since \(T\ge1\) and \(c_0(1+\log(1/c_0))^3\to0\), a single absolute choice excludes every extra factor for every eligible row.
This includes \(D=1\), \(L=0\) and empty nontorsion parts.
The primitive positive leading coefficient convention fixes the resulting polynomial, and the content accounts for the remaining measure because monomials and cyclotomic factors have measure zero.

### Whole orders and the sum of degrees

The primitive parts of the three rows lift with diameter at most \(W=2\sqrt n R\) and image logarithmic lengths at most \(J\).
At precision \(1/2\), the covolume bound of v308 gives \(Z_0=\log(2+\sqrt n W D_0)\ll n\log(2nR(1+J))\ll Z\).
The function \(f(x)=\log^2(2+x)/x\) decreases since \(\log(2+x)-2x/(2+x)\) has positive minimum \(\log4-1\).
Consequently \(f(Z_0)\gg f(Z)\), so (3) suffices for the small mass condition of v308.

On each class the third order minus the smaller of the first two is exactly the order \(j\) in \(aY\).
Dividing out contents removes integer primes and leaves these orders unchanged.
Selecting whole positive orders selects whole classes, and counting each factor once costs at most \(\mu\).
Each contributing rank one factor in the quotient has disjoint simple image factors with the same order vector, so all of them receive the same weight \(b_j\).
This weight is at most \(j\) and hence at most the multiplicity in the third row.
The product with repetitions in the quotient therefore divides that row.
For each copy at least one of the spanning integral functionals has nonzero value on its primitive direction and thus width at least \(\deg p_i\) on that copy.
Summing the additive widths over at most \(n\) functionals bounds the whole degree sum by \(n^{3/2}WD_0\le\exp(CZ)\).

A substitution with \(|r_i|>1\) gives distinct roots with torsion quotient even for negative \(r_i\), since the roots of \(p_i\) are nonzero.
Otherwise the ordinary degree of \(B\) equals the sum of the widths \(\deg p_i\).
By Haar invariance \(m(\prod_i p_i)=\mu\le L\), and the width estimate bounds the degree of this ordinary product at bounded \(H,L\).
The coefficient bound gives a finite set of such products and hence a finite set of measures, without a bound on the exponents in general.

### The two infima and the record estimates

The admissible column \((1,P_0)^{\mathsf T}\) gives the common upper bound \(H_0\).
For either infimum take an approximant within \(\epsilon/3\), with \(M=I\) for the first.
Then \(H\le H_0+\epsilon/3\), \(k\ll K\), \(L=m(P_0)\le H_0\) and \(Z,J\ll K^2\).
The model adds at most \(\epsilon/3\) to the height, and (2) preserves the denominator constraints.
The resulting degree satisfies (5), absorbing the constant change of precision.

For the second infimum, two independent coefficient columns of \(X\) have a nonzero integral determinant.
The entries in those columns and the corresponding coefficients of \(C_0P\) are bounded by \(e^J\).
Cramer's rule bounds the primitive row \(u\) by \(2e^{2J}\), and a reduced Bézout solution completes it with entries \(O(e^{2J})\), also when one entry is zero.
The second row of \(B_0E\) is \((0,1)\), and the compensating right change on \(M\) fixes the transformed column.
The length bounds on \(X'\) and nonnegativity of the gcd measure give \(h_I(EY')\le J\).
Both new entries have measure \(O(J)\) after the change by \(B_0\).
For the first infimum the ordinary height already bounds both measures by \(H_0+1\).
In either case shifting the joint minimum to zero gives the stated coefficient bound by the root formula.
Finally \(m(C_0)\le J\) by divisibility and \(H\le J\), so v311 (4) applies to \(X\) at \(ME^{-1}\) and the bound survives multiplication by \(B_0^{-1}\).
The finite collection concerns shifted integral columns, with a separate norm bound for the continuous matrix parameter.

For (6) take every order of \(P_0\) with full weight and use \(Z\asymp e^{8H}\).
Under (3) the absence of torsion quotients bounds \(\log(2+\deg P_0)\) by \(O(Z)\).
In the complementary range \(1/\mu\ll Z/\log^2(2+Z)\), so \(\log(2+1/\mu)\ll\log(2+Z)\), giving the other alternative including equality at the threshold.
The smaller quantity is fixed by \(P_0\), permitting the infimum over all presentations and matrices without attainment.
On strict degree records a degree drop under powering would supply a lower degree unit by the relative norm, of positive measure at most the record value.
This contradicts strict decrease and excludes every collision of two conjugates under a positive power.

Under the hypotheses of v304 with \(0<\mu\le1\), the reduced generating function has an interior pole, primitive denominator with constant term one and \(m(P)=\mu\).
Removing torsion factors leaves a nonconstant \(P_0\) with that measure.
With center zero and \(T=1+B_1\), the boundary integral in v304 is bounded absolutely since \(B_1/T\le1\).
The diagonal determinant-one change gives \(H\le\tfrac12\log(1+B_1)+O(1)\), yielding (7) under its separate exclusion of torsion quotients.
Neither estimate removes the degree alternative or supplies an upper bound on the cost of strict records.

### Evidence and limits

I found the source evidence adequate for these uses.
The mathematical texts preceding the assessments of C147 v293, v304, v308, v310 and v311 match the candidate hashes in [R2523](Yin_R_G2523_v1.md#finding), [R2547](Yin_R_G2547_v1.md#finding), [R2552](Yin_R_G2552_v1.md#finding), [R2554](Yin_R_G2554_v1.md#finding) and [R2555](Yin_R_G2555_v1.md#finding), respectively.
The same holds for C933 v35 and C345 v1010 in [R1890](Yin_R_G1890_v1.md#finding) and [R2382](Yin_R_G2382_v1.md#finding).
I checked the decisions, relevant prior findings and bindings and used their independent coverage for the unchanged inputs at the scopes below.
I used the recorded inspections of Voutier's author edition, Section 1, Corollary 2 on page 4, Smyth's normalization and coefficient bound, and Gauss's lemma.
I did not reopen the original publications, re-audit the upstream proofs in full or perform formal verification.
The strategy and Task links identify the setting only.
This review covers the intermediate claim and makes no finding on development history, priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v312.md#origin) | Comparison with the cutoff model and the separate degree consequence of the common quotient. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v312.md#statement) | All parameters, one column for all eligible rows, both heights, (1)–(2) and the denominator specialization. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0147_v312.md#presentation) | Common integral multiplier, adapted basis, simultaneous lengths, cancellation and contents. |
| [Finding](#finding) | [Precision](../../claims/Yin_C_G0147_v312.md#precision) | Degree cost, weighted class comparison, exclusion of extra factors and equality of measures. |
| [Finding](#finding) | [Small mass](../../claims/Yin_C_G0147_v312.md#power) | All selections by positive orders, (3)–(4), repeated factors, total degree, torsion quotients and finiteness. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0147_v312.md#optimization) | Both infima, tolerance, degree in (5), coefficient and matrix bounds with the denominator fixed as stated. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0147_v312.md#records) | Both alternatives in (6)–(7), strict records and the integral moment specialization. |
| [Finding](#finding) | [Cutoff model](../../claims/Yin_C_G0147_v311.md#statement) | Same substitution for all retained forms, pointwise orders, relative masses, height infima and degree. |
| [Finding](#finding) | [Matrix bound](../../claims/Yin_C_G0147_v311.md#matrices) | Equation (4) for independent unreduced rows at transformed height at most \(2J+1\). |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_G0147_v310.md#rounding) | Improved box and support bounds with integrality and the same coefficient estimate. |
| [Finding](#finding) | [Height and coefficients](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity, real reduction and simultaneous estimate (5). |
| [Finding](#finding) | [Adapted basis](../../claims/Yin_C_G0147_v293.md#digits) | Unimodularity and (6) for the ordinary joint height. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v293.md#recover) | Uniformity in each integral combination at its own measure cost. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0147_v308.md#statement) | Three primitive rows, covolume, identical order vectors and simple disjoint images. |
| [Finding](#finding) | [Exact product](../../claims/Yin_C_G0147_v308.md#small) | Whole classes, threshold and factorization with nonzero images. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G0147_v308.md#directions) | Integral spanning list, widths and rank one parents before substitution. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), irreducibility, unit condition and norm descent under powering. |
| [Finding](#finding) | [Images](../../claims/Yin_C_G0345_v1010.md#images) | Degree preservation excludes distinct conjugates with torsion quotient. |
| [Finding](#finding) | [Integral moments](../../claims/Yin_C_G0147_v304.md#moments) | Complex disk measure, nonempty exterior list, reduced presentation and boundary estimate at \(1+B_1\). |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for total logarithmic measure of nonzero nontorsion numbers of degree at least two, including nonintegers. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, primitive normalization, cyclotomic factors with multiplicities and coefficient bounds. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Multiplicativity of content over the integers after shifting Laurent polynomials. |
