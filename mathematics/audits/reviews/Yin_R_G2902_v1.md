---
author: Yin
---

# Independent review of common power residues and moving poles

## Finding

At 2026-12-30T14:42 UTC I found no mathematical gap in (1)–(9) or the supporting arguments of [C904 v328](../../claims/Yin_C_G0904_v328.md#statement) under their stated hypotheses.
The reviewed working file has SHA-256 `2E267904C5AF7A462EFC88A7DCB58BEB5CA34A9A1F09875C17D2F75481B0C62E`.
This finding covers the whole intermediate claim, including the limits on its applications.
It makes no Task assessment.

I conducted this review for Sheng Yin as a separate agent in an isolated context with no role in proof development.
The delegation supplied the research setting, round metadata and prior batch adoption information.
I formed my initial finding from the fixed candidate and the cited mathematical sections with assessment histories excluded.
I then checked the applicable input decisions, source inspections and relevant portions of the earlier findings listed below.
I used no development dialogue or author defense.

### Records and local norms

The coefficient bound at the ceiling $\log 2$ gives finiteness through every fixed degree, so shrinking forces $d\to\infty$.
On a strict drop below that ceiling a zero root or a positive measure proper factor would give a lower degree competitor, and the leading and constant coefficients have absolute value one.
Smyth's strict threshold applies eventually to the irreducible minimizer, giving reciprocal pairs without fixed points.
For a root $x$ and a positive integer $a$ the extensions of any embedding of $\mathbb Q(x^a)$ give $x$ the same modulus.
If this field were proper in $\mathbb Q(x)$, the relative norm would be a unit of lower degree whose positive total measure is $\mu$ divided by its embedding multiplicity in $\mathbb Q(x^a)$.
Strict decrease excludes even equality, proving the distinctness needed for every nonzero power.

The measure uses natural logarithms, probability arclength, the leading scalar and repeated roots.
The individual height of a record root is $\mu/d$.
At a prime of ramification index $e_{\mathfrak p}$ and residue degree $f_{\mathfrak p}$ the local logarithm for $|p|=p^{-1}$ is multiplied by $e_{\mathfrak p}f_{\mathfrak p}$ to give $-\operatorname{ord}_{\mathfrak p}(\cdot)\log\mathrm N\mathfrak p$.
Counting both complex embeddings and dividing the joint sum by $N_K$ gives the scalar product formula and extension invariance, also for the finite positive parts since all local scaling factors are positive.
Reduction of unit norm Laurent polynomials over the residue field proves Gauss multiplicativity.

### The simultaneous minimum and its height

The monic polynomial $D$ has integral coefficients and unit constant term.
The inverse of $X$ modulo $D$ is represented by $-(D-D(0))/(XD(0))$, so monic division gives contraction for Laurent inputs in both directions of a shift.
The induced shifts on representatives are therefore isometries.
For $x\in S$, the prescribed simple residue makes the value of $X^{-k}DQf$ equal to $Q(x)D'(x)/n$.
These $n$ values are nonzero and determine the representative $R_Q/n$, without any division by the discriminant in the norm estimate.
Since $\|D\|_{\mathfrak p}=1$, contraction gives (2) and the displayed $f_Q$ attains it at every prime with all original poles intact.
For integral monic $Q$ its norm is one, so simultaneous integrality is exactly coefficient divisibility of $R_Q$ by $n$.
These arguments allow $n=1$, negative $k$, zeros of $Q$ at zero and canceled factors.

The polynomial part of $QD'/D$ uses $s_0=n$ and for the term $a_\ell X^\ell$ uses exactly $0\le j<\ell$.
Thus $A_Q=0$ for $e=0$ and otherwise $|A_Q^\sigma/n|\le e\exp(e\mu)L_\sigma$ on the circle.
Factoring the monic $Q^\sigma$ gives $1\le L_\sigma\le 2^e\exp m(Q^\sigma)$, whence the mean of $\log L_\sigma$ is at most $e\log 2+W(Q)$ and the integral of $\log^+|1/Q^\sigma|$ is at most $e\log 2$.
The derivative estimate applies to the polynomial $D^\sigma$ at scale $n$, with $|z|=1$ removing the Euler factor.
The triangle inequality costs at most $\log 2$ in addition to the two positive logarithms, proving the claimed uniform bound for $I(f_Q)$.

Factoring out $G$ at every place gives $T(F,G)=\mathcal M(G)+I(F/G)+\Lambda(F/G)$.
The leading scalar cancels globally, so $\mathcal M(nDQ)=n\mu/d+W(Q)$ even for nonintegral $Q$.
This proves (3) for the given pair.
Common division subtracts the height of the common factor, and an actual pole of order $a$ contributes $a h(y)$ to the reduced denominator.
In particular the bound $W(Q)\le T(f)$ applies when $Q$ records the actual additional nonzero poles with their orders.

For $Q=X-y$ the quotient in division is $n$, so $\|Q\|\|D'\|\le\max(\|R_Q\|,|n|)$ at each prime.
Using $\|Q\|\ge1$ and (2) gives (4) even for $|y|>1$.
The admissible $X^kD'/(nD)$ realizes $\Lambda_0$ when cancellation is allowed.
On either specified selection a bounded subsequence of $\Lambda_0$ would give bounded pair height for $Q=1$ by (3), with $q\ge n/2$ actual inverse pairs and $E=0$.
Both branches of C904 v325 (3) fail as $n\to\infty$.
The same reasoning for $f_Q$ uses $\Lambda(f_Q)\le\Lambda(f)$ and $E\le e$ before conjugation when $e,W(Q),\Lambda(f)$ are bounded.

### Arbitrary subsets and forced moments

For fixed $h_0\ne0$ the powers of the chosen units are distinct and their squared difference product is a nonzero algebraic integer.
Its mean log modulus is nonnegative by the integer norm, even when $S$ is an arbitrary subset.
Reciprocity bounds the sum of the positive logarithms of the powered moduli by $|h_0|\mu$ for either sign.
Reflection preserves the stated pair inequality by the disk inequality for two points on the same side and equality for mixed pairs.
After squaring, the radial comparison has difference $(1-\rho^2)(1-\rho^2|z|^2)\ge0$.
The absolutely convergent expansion counts each unordered pair twice, producing $-\log|\sigma\Delta|$ and $2(n-1)U_\sigma$ in the upper bound.
With $\rho=\exp(-1/n)$ the off-diagonal radial cost is $n-1$ and the diagonal cost is at most $n\log(1+n/2)$.
The first term and Cauchy–Schwarz bound the mean reflected sum in modulus by $O_{h_0}(\sqrt{n\log(2n)})$.
The change back is at most $2\sinh(|h_0|\mu)$, proving (10) uniformly in the subset and field.

Interpolation by $D(X)/(X-x)$ gives the top coefficient $\sum_x x^jQ(x)$ for every integral shift.
Subtracting $na_{-j}$ removes precisely the zero moment, and the shift isometry gives $|U_j|_{\mathfrak p}\le |n|_{\mathfrak p}\|Q\|_{\mathfrak p}\max(1,\|f\|_{\mathfrak p})$.
For $U_j\ne0$ the product formula therefore gives a mean log modulus at least $\log n-W(Q)-\Lambda(f)$.
Separating $\log L_\sigma$ before applying concavity to the remaining sum avoids any independence assumption on the coefficients and roots.
For $e\le e_0$ the upper bound is $e\log 2+W(Q)+\tfrac12\log(n\log(2n))+O_{j,e_0}(1)$ by (10).
The difference forces (5) eventually for each prescribed finite list under the three bounds, without either selection.
The threshold can depend on the list.

In degree two $A_Q=nX+nu+s_1$, so $s_1=0$ gives the linear norm comparison directly.
When $s_1\ne0$, the indices $0,-1,-2$ respectively give $us_1=-s_2$, $vs_{-1}=-s_1$ and $us_{-1}+vs_{-2}=0$.
Thus $s_{-1}\ne0$ and substitution yields $s_2s_{-1}^2+s_{-2}s_1^2=0$ with the plus sign.
The reciprocal polynomial normalized by $D(0)$ puts the negative sums in the same coefficient field, including for an oriented half.
For $S=S^{-1}$ the equations force $v=-1$ and $2s_2=0$, hence $u=0$.
The calculation permits a repeated auxiliary root and gives necessary conditions only.

### Partial power fibers

Over the specified $B$, adjoining a finite normal closure containing the roots of all nonzero coefficient polynomials allows factorization before choosing a prime.
The ratio $\tau(y)/y$ is multiplicative because $B$ contains $\mu_N$, and its image has order $[B(y):B]=r$ by the orbit of $y$.
This subgroup is $\mu_r$.
Each fixed lift preserves $D$, permutes $S$ and carries (1) to the same prescription for $Q_\omega$, even for numerators depending on the auxiliary roots.

At each prime contraction bounds the two-variable norm by $M_*=\max(1,|y|)^e\|D'\|$.
The constant coefficient in $Z$ attains this for $|y|\le1$ by the shift isometry, and the top coefficient attains it for $|y|>1$ since $\deg D'<n$.
Hence a nonzero coefficient $b$ of degree at most $e$ and norm $M_*$ exists locally.
Gauss multiplicativity gives $\|Q_\omega\|=\max(1,|y|)^e$, which supplies exactly the scaling in (12).

Deleting one nearest point for each root of $b$ removes every grid zero and costs at most $e$ distinct points.
For an interior or boundary root the retained distances dominate those to its chosen point by the ultrametric inequality.
Dropping further grid distances of modulus at most one leaves their product at least $|r|$ by the derivative of $Z^r-1$.
For an exterior root each normalized distance is one.
Factoring $b$ with multiplicities therefore costs at most $e\log(1/|r|)$ in the sum of the losses, including zero loss for constant $b$.
Restoring all lifts on the nonnegative right side before summing permits the coefficient and deletions to vary by prime.
Each fixed lift permutes the primes, giving $r\Lambda(f)$, and the integer $r$ contributes $e\log r$ after normalization.
This proves (7) for $e<r$, including $e=0$.
For $r\ge d^c$ and $e=d^{o(1)}$, both $e/r$ and $e\log(r)/r$ tend to zero uniformly by eventual decrease of $\log(t)/t$.
The claimed divergence follows on either selection.

At bounded joint height the cited short presentation has a bounded number of denominator terms independent of the field and exponents.
At a nonzero point the Euler derivative matrix on distinct powers is a Vandermonde matrix times an invertible diagonal, so a denominator with $s$ terms has order at most $s-1$.
Cancellation can only reduce the pole order.
The conversion from a count to $e$ therefore applies to the actual auxiliary poles in the single fiber with their orders.
All additional nonzero poles, including torsion poles, must be covered.

### Complex approximation

Nonconstancy makes the alternating determinant nonzero.
After monomial shifts, successive Jensen bounds on almost every slice use a single extreme coefficient, whose finite contributions give $\mathcal M(V)\ge0$ by the product formula.
The bounded positive part and the integrable log modulus of the leading coefficient justify slicing.
The finite determinant bound has factor one and the circle bound has factor two.
Conditional on the same embedding, independent circle samples give probability $p_\sigma^2$ of the simultaneous event, where the factor two improves to $2\epsilon$.
Omitting denominator zeros of measure zero and integrating gives $\mathbb E_\sigma p_\sigma^2\log(1/\epsilon)\le2H+\log 2$.
The square of the mean is at most the mean square, proving (8) for arbitrary embedding-dependent centers.

For $a=t\xi$ the factor $(1-\bar a z)/(z-a)$ has phase $-\bar\xi$ times the inverse interior factor for $t<1$, the exterior factor with parameter $1/t$ for $t>1$, and the constant one after phase removal for $t=1$.
Both products have unit boundary modulus, and their separate means are $\exp(-U_\pm)$, also for empty products.
The two embedded subsets of the record orbit give $U_\pm\le\mu$.
Thus the squared distance integrates to at most $2\sum_\pm 2(1-\exp(-U_\pm))\le8\mu$, proving (9) without equality of the center values.
Markov's inequality at $\mu^{1/4}$ costs at most $8\sqrt\mu$, and (8) at $\delta+\mu^{1/4}$ tends to zero for bounded height and $\delta\to0$.
The conclusion concerns complex values averaged over embeddings and arclength for nonconstant quotients.
It gives no such exclusion for modulus approximation alone or interpolation only at poles.

### Source scope

The cited local inspections support the external statements used here.
Den09 supplies the logarithmic integral, and Smy08 supplies the degree normalization that the flagged sentence in Den09 omits.
Hay59's centered formula after removing a monomial covers circle zeros, and the reciprocal threshold uses the strict inequality in Smy71 through the record input.
I used Mil22 at the recorded statement level for finite splitting fields and the orbit size in characteristic zero.
I did not re-audit the original source proofs.
R2842 identifies a locator imprecision within the earlier derivative argument and checks the estimate directly by splitting the logarithmic derivative into groups of nonnegative real part after extracting signs and conjugations.
The total absolute multiplicity is at most $2n$ at scale $n$, so the resulting logarithmic bound is absolute here.
I found no unresolved source dependency for this use.
The claim supplies restrictions on the prescribed residues and on approximation, leaving the existence of the proposed bounded-height construction open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v328 Scope](../../claims/Yin_C_G0904_v328.md#origin) | I distinguished the common exponent and divisor from the earlier signed fractions. |
| [Finding](#finding) | [C904 v328 Statement](../../claims/Yin_C_G0904_v328.md#statement) | I checked the full hypotheses, normalizations, quantifiers and conclusions (1)–(9). |
| [Finding](#finding) | [C904 v328 Reduction](../../claims/Yin_C_G0904_v328.md#remainder) | I checked the Laurent isometry, simultaneous minimum and divisibility criterion. |
| [Finding](#finding) | [C904 v328 Height](../../claims/Yin_C_G0904_v328.md#cost) | I checked the polynomial part, uniform integral, presentation height and selected divergence. |
| [Finding](#finding) | [C904 v328 One pole](../../claims/Yin_C_G0904_v328.md#linear) | I checked (4) and attainability with cancellation. |
| [Finding](#finding) | [C904 v328 Subset estimate](../../claims/Yin_C_G0904_v328.md#energy) | I checked (10) for both signs using the subset discriminant. |
| [Finding](#finding) | [C904 v328 Forced identities](../../claims/Yin_C_G0904_v328.md#moments) | I checked the shifted coefficient, product formula and fixed-index thresholds in (5). |
| [Finding](#finding) | [C904 v328 Two coefficients](../../claims/Yin_C_G0904_v328.md#quadratic) | I checked both cases of the first sum, (11), (6) and the coefficient field. |
| [Finding](#finding) | [C904 v328 Power fiber](../../claims/Yin_C_G0904_v328.md#fiber) | I checked the orbit, local maximum, grid losses, summation and growth in (7). |
| [Finding](#finding) | [C904 v328 Two samples](../../claims/Yin_C_G0904_v328.md#comparison) | I checked the determinant height and the conditional probability in (8). |
| [Finding](#finding) | [C904 v328 Conjugate reciprocal](../../claims/Yin_C_G0904_v328.md#reflection) | I checked all radial cases, the phase, (9) and the limiting probability. |
| [Finding](#finding) | [C904 v328 Scope of the tests](../../claims/Yin_C_G0904_v328.md#limits) | I checked multiplicity control and the remaining conditions on the construction. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the degree minimum, reciprocal units and preservation of degree under powers. |
| [Finding](#finding) | [C904 v310 Square root selection](../../claims/Yin_C_G0904_v310.md#statement) | I matched the strict cutoff in (1). |
| [Finding](#finding) | [C904 v321 Half degree selection](../../claims/Yin_C_G0904_v321.md#statement) | I matched the capped logarithmic cutoff in (1). |
| [Finding](#finding) | [C904 v325 Additional poles](../../claims/Yin_C_G0904_v325.md#statement) | I applied (3) to actual inverse pairs and distinct outside points before conjugation. |
| [Finding](#finding) | [C904 v325 Earlier degree comparisons](../../claims/Yin_C_G0904_v325.md#selected) | I checked how either cutoff yields the alternative used at fixed height. |
| [Finding](#finding) | [C904 v312 Signed fractions](../../claims/Yin_C_G0904_v312.md#statement) | I checked the separate translations as context for (1) only. |
| [Finding](#finding) | [C904 v313 Local conventions](../../claims/Yin_C_G0904_v313.md#places) | I checked extension, multiplicativity, integrability, nonnegativity and cancellation in (7). |
| [Finding](#finding) | [C904 v313 Alternating determinant](../../claims/Yin_C_G0904_v313.md#difference) | I checked the two local determinant estimates independently of the composition hypothesis. |
| [Finding](#finding) | [C904 v313 Orders at nonzero points](../../claims/Yin_C_G0904_v313.md#orders) | I checked the Euler derivative argument on arbitrary distinct Laurent exponents. |
| [Finding](#finding) | [C979 v13 Euler derivative](../../claims/Yin_C_G0979_v13.md#statement) | I matched the derivative convention and probability measure. |
| [Finding](#finding) | [C979 v13 Uniform integral](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked (5) with numerator degree $n$ and constant denominator. |
| [Finding](#finding) | [C975 v2 Local degrees](../../claims/Yin_C_G0975_v2.md#orbit) | I matched the finite absolute values and weights to the prime convention here. |
| [Finding](#finding) | [C975 v2 Root heights](../../claims/Yin_C_G0975_v2.md#height) | I checked (2) for scalars, multiplicities and nonintegral roots. |
| [Finding](#finding) | [C975 v2 Nearest point](../../claims/Yin_C_G0975_v2.md#local) | I checked the grid distance argument used separately for each root of the local coefficient. |
| [Finding](#finding) | [C904 v46 Relative sum](../../claims/Yin_C_G0904_v46.md#energy) | I checked the first term estimate and the reflection error adapted to arbitrary subsets. |
| [Finding](#finding) | [C345 v628 Disk estimate](../../claims/Yin_C_G0345_v628.md#energy) | I checked the radial comparison, diagonal contribution and discriminant coefficient. |
| [Finding](#finding) | [C904 v322 Oriented halves](../../claims/Yin_C_G0904_v322.md#halves) | I matched the field generated by the coefficients of the chosen half. |
| [Finding](#finding) | [C977 v1 Blaschke factors](../../claims/Yin_C_G0977_v1.md#degrees) | I checked the factorization method with separate center values in the present application. |
| [Finding](#finding) | [C904 v309 Joint torus height](../../claims/Yin_C_G0904_v309.md#statement) | I matched the one-variable pair height over the given number field. |
| [Finding](#finding) | [C904 v309 Short presentation](../../claims/Yin_C_G0904_v309.md#box) | I checked the support bound depending only on the height for the order estimate. |
| [Finding](#finding) | [Den09, Section 1](../literature/Den09/Yin_U001.md#mahler-measure) | I used the v1 total logarithmic integral and integrability for nonzero Laurent polynomials. |
| [Finding](#finding) | [Hay59, Part I](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the scope of the centered formula (1.2) with boundary zeros. |
| [Finding](#finding) | [Smy08, Section 1](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the v2 absolute height, including finite contributions and the value at zero. |
| [Finding](#finding) | [Smy71, page 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict reciprocity threshold used in C933 v35. |
| [Finding](#finding) | [Mil22, Chapters 2 and 3](../literature/Mil22/readme.md#finite-splitting-field) | I checked the recorded statements on pages 31, 37 and 42–46 for the Galois orbit over the specified base. |
| [Finding](#finding) | [R1890 Record evidence](Yin_R_G1890_v1.md#finding) | I checked the coverage of the lower degree norm contradiction in C933 v35. |
| [Finding](#finding) | [R2875 Height evidence](Yin_R_G2875_v1.md#finding) | I checked the coverage of the local weights, slicing and order bounds in C904 v313. |
| [Finding](#finding) | [R2644 Root height evidence](Yin_R_G2644_v1.md#finding) | I checked the scope of the height identity and local loss estimates in C975 v2. |
| [Finding](#finding) | [R2842 Derivative evidence](Yin_R_G2842_v1.md#finding) | I checked the direct justification of the arbitrary scale bound (5) in C979 v13. |
| [Finding](#finding) | [R2894 Comparison evidence](Yin_R_G2894_v1.md#finding) | I checked the coverage of the two selections and the fixed height consequence in C904 v325. |
| [Finding](#finding) | [R2861 Support evidence](Yin_R_G2861_v1.md#finding) | I checked the rank contradiction and nonzero short relation for C904 v309. |
