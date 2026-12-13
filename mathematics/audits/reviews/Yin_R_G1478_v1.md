---
author: Yin
---

# Independent review of one-grid heights, linear degree bounds and Frobenius resultants

<a id="finding"></a>
## The four bounds are equivalent on the stated families

At 2026-12-12T13:56 UTC I completed the independent mathematical examination for Yin of the [working candidate G0147 v202](../../claims/Yin_C_G0147_v202.md#grid), SHA-256 `1625D69A5422E54EA1F444F30CCC75EF8CB33485275D3A5A7CCDA97E72CEB73D`.
I was the separate reviewing agent and took no part in developing this proof.
I received the fixed input, scope and instructions, examined the four sections and their mathematical dependencies, and consulted existing source checks and reviews of those dependencies within the scopes below.
I saw no earlier finding on v202, development discussion or author defense.

I find no mathematical gap in (1)–(8), the equivalence of the four uniform bounds or the two applications to Frobenius rates.
The bounded additive error following (1) uses the integer hypothesis in the preceding sentence.
The reciprocal tests concern nontorsion unit minima throughout.
The result gives tests on a fixed window and bounds for the specified families.
It leaves the uniform bound on the whole window open and makes no completion finding for [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### The two directions of the grid comparison

For \(R=c\prod_{j=1}^s(z-\alpha_j)\ne0\), the absolute product over the grid is \(|c|^n\prod_j|1+\alpha_j^n|\).
Subtracting \(m(R)\) after taking the normalized logarithm leaves at most \(s\log(2)/n\), with a grid zero giving \(-\infty\).
This handles constant specializations and drops of degree.
At most one \(y\) makes \(P+yQ\) identically zero.
For fixed \(z\), the mean in \(y\) is the logarithm of the larger modulus by [Jensen's formula](../literature/Hay59/Yin_U001.md#hay59-u001), including equal nonzero moduli and hence a boundary zero.
A single zero coefficient gives the identity directly.
A common zero gives \(-\infty\) on a finite exceptional set of circle points disjoint from the grid.
The logarithm of the maximum is integrable since it is bounded above and dominates \(\log|P|\) almost everywhere.
Subtracting the pencil logarithm from a common upper bound gives a nonnegative function for both orders of integration, including the exceptional specializations.
Averaging therefore costs only \(d\log(2)/n\) once.

For the other direction, minimizing the distance to the ray gives \(\sin\Delta\) up to \(\pi/2\) and one thereafter, hence the lower bound \(\Delta/\pi\).
With \(b=2\pi/n\), each endpoint distance to \(\alpha\) is at most the distance at the evaluation point plus \(b\).
Applying the logarithm before interpolation bounds the near contribution to the positive error by
\[
  \frac b\pi\int_0^2\log(1+\pi/u)\,du.
\]
The possible singularity at \(\Delta=0\) is integrable.
For \(\Delta>2b\), the full cell stays at angular distance at least \(\Delta/2\), using circular distance even across the cut.
The stated derivative estimate gives \(\sup_{\rm cell}|f''|\le 6\pi^2/\Delta^2\).
The weighted linear terms at the endpoints cancel and the error is at most \(b^2\sup|f''|/8\).
Integration against \(d\Delta/\pi\) from \(2b\) to \(\pi\) costs at most \(3\pi b/8\) when the far region is nonempty.
These estimates include \(n=1\) by periodic interpolation and are independent of radius and separation.
The zero root contributes zero.

Each grid value has integrated interpolation weight \(1/n\).
Constants cancel and positive parts are subadditive over the roots with multiplicity.
In particular, for \(g=\log|P|\),
\[
 \int(g-I_ng)_+\,d\nu
 =m(P)-V_n(P)+\int(I_ng-g)_+\,d\nu .
\]
This sign is essential when a grid point lies very close to a root.
For \(k=\log|Q|\), subtracting \(I_n\max(g,k)\) from \(\max(g,k)\) gives at most \((g-I_ng)_++(k-I_nk)_+\) almost everywhere, by convexity of the maximum at the two endpoint pairs.
Adding the two estimates proves the second line of (1) with a single absolute \(C_0\) covering both root lists.
For integer inputs the nonzero resultants have modulus at least one, so \(V_n(P),V_n(Q)\ge0\).
The scope matters even at \(n=d=1\).
For \(P=Q=z+1-\epsilon\), \(0<\epsilon<1\), both measures and the circle height vanish while \(h_1=\log\epsilon\).

### From a single orbit to a short pair

For a power of two \(n\), the roots of \(z^n+1\) all have order \(2n\).
The translate \((z+1)^n+1\) reduces to \(z^n\) modulo two and has constant term two, so the polynomial is irreducible.
With the [absolute height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization), the integral value \(P(\zeta_{2n})\) has zero finite contributions and its conjugates occur with equal multiplicity in the \(n\) embeddings.
This gives precisely the [positive orbit mean](../../claims/Yin_C_G0147_v21.md#spectrum), even for a value in a proper subfield.
For a monomial \(c z^d\) it gives \(\log|c|\) directly.
Since no grid zero occurs, (1) yields
\[
 h(P,1)-m(P)-C_0d/n
 \ \le\ h_{\rm W}(P(\zeta_{2n}))
 \ \le\ h(P,1)+(d/n)\log 2 .
\]
The lower estimate uses \(V_n(P)\ge0\).
The uniform upper bound on \(m(P)\) and \(d/n\le1\) convert any one bounded choice per input into a circle bound, and the opposite direction works simultaneously for every admissible \(n\).

The [integer pair estimate](../../claims/Yin_C_G0147_v199.md#height) applies to \(P,1\) without restrictions on primitivity, zeros at zero or irreducibility.
I checked the construction through [the exact collision](../../claims/Yin_C_G0147_v199.md#collision) against its [review](Yin_R_G1473_v1.md#finding).
For \(h(P,1)\le H\), the common analytic denominator has value \(e^{h(P,1)}\) at zero and the two normalized series have combined squared coefficient sum at most two.
The first nonzero integer coefficient before division forces a coefficient of modulus at least \(c=e^{-H}\) afterwards.
The digit bound and small energy band are chosen so that the rounded list on the enlarged shift set and outside it has entropy strictly below the input entropy.
The enlarged set has at most \(3|S|/2\) coordinates and the remaining coordinates cost at most \(C_{c/4,M'}\epsilon |S|\) in entropy for digit bound \(M'\).
The thresholds are fixed using the sumset size bounds before the input determines the band.
Thus a collision costs at most \(c/4\) per coefficient plus a discarded tail smaller than \(c/2\).
Separation gives a genuine relation \(PX'+Y'=0\) with both differences nonzero.
Hence \(A=-Y', B=X'\) have lengths bounded by \(L(H)\) independently of the positions of their coefficients.

### Degree through compression and descent

In \(A-PB=0\) each occupied exponent \(a\) contributes only within \([a,a+d]\).
Disjoint components cannot cancel each other.
A nonempty component gives a nonzero pair, since a single nonzero side could not vanish by itself.
With \(k\le2L(H)\) terms in all, the ordered left endpoints in a component have successive gaps at most \(d\).
A common translation gives degrees at most \((k-1)d\) and increases neither length.
This uses only the first part of [the compression argument](../../claims/Yin_C_G0147_v158.md#linear) with \(H_{\rm den}=1\) and \(Q=P\) in its cross product.
The pole hypothesis for the later annihilator estimate is irrelevant to this step.

I checked the [common-factor construction](../../claims/Yin_C_G0147_v154.md#descent) through its terminal integral pair, including the [reviewed specialization](Yin_R_G1408_v1.md#finding).
At each node both original forms specialize nontrivially, as do their multivariate gcd and the residuals scaled jointly to integral coefficients.
The residual quotient stays \(P\).
A common geometric hypersurface of the residuals would give a rational common factor by multiplying distinct Galois conjugates of a normalized equation.
A shared nontorsion zero after specialization therefore gives an algebraic point \(\alpha^u\) on a component of codimension at least two.
The [bounded character theorem](../../claims/Yin_C_G0345_v236.md#source) supplies \(b\ne0\) bounded in terms of this component with \(\alpha^{b\cdot u}=1\).
Infinite order gives \(b\cdot u=0\), also after dividing out the content of \(b\).
Restricting both original forms to the free quotient lattice keeps their specializations.
In rank one a Laurent Bézout identity for the residuals survives substitution, including exponent zero, and rank zero gives constants.

In particular the large exponents of the input occur only in the initial vector \(u_0\).
The auxiliary linear forms have finitely many possible supports and integral coefficient lists for fixed \(L(H)\).
At a fixed node, the finitely many components give finitely many possible primitive relations.
If the columns of \(T\) are fixed lifts of a quotient basis, the next vector is \(T^{\mathsf t}u\), independent of adding multiples of \(b\) to the lifts.
Rank decreases, so the products of these matrices along branches form a finite list.
With fixed integral residuals at the leaves, every final exponent is a scalar product of \(u_0\) with one of finitely many integer vectors.
Consequently all exponents lie in \([-D_H d,D_H d]\) for a common \(D_H\).
Collisions can only decrease the coefficient length from that of the corresponding integral form.

Translate both terminal polynomials by the negative of the least denominator exponent.
The denominator \(B_1\) now has nonzero constant coefficient, and \(A_1=PB_1\) is a polynomial even if \(P(0)=0\).
Both degrees are at most \(2D_H d\).
Every denominator zero is common, hence torsion.
Rationality makes its multiplicity constant on each primitive orbit, so \(B_1=aC\) for its nonzero integral leading coefficient \(a\) and a monic cyclotomic product \(C\), possibly one.
It follows that \(A_1/a=CP\) is integral even for nonmonic \(P\).
Division by \(a\) cannot increase either length.
Enlarging a common \(K\) covers the two lengths and the degree ratio in (3).
This uses no estimate for dividing an arbitrary short univariate polynomial by its gcd.

### Both implications involving evaluation height

At every place \(v\) of a number field containing \(x\), the larger of \(|(CP)(x)|_v\) and \(|C(x)|_v\) is at most \(\max(1,|x|_v)^{Kd}\) times \(K\) at infinity and times one elsewhere.
Indeed \(\deg C\le\deg(CP)\), the archimedean triangle inequality uses the two separate lengths, and all coefficients are integral at finite places.
Since all zeros of \(C\) are torsion, \(C(x)\ne0\) and the logarithm of that maximum equals \(\log|C(x)|_v+\log^+|P(x)|_v\), also if \(P(x)=0\).
Weighting by local degree divided by global degree cancels the first term by the product formula and counts the archimedean constant exactly once.
This proves (4) for arbitrary allowed algebraic \(x\), including nonintegral ones.

Conversely \(x_j=2^{1/j}>1\) is admissible and \(X^j-2\) is monic Eisenstein at two.
Thus \(h_{\rm W}(x_j)=\log(2)/j\) and the \(j\) embeddings give the equally spaced points of radius \(2^{1/j}\).
The values of the integral polynomial are algebraic integers, with possible repetitions counted in that same field.
The function \(z\mapsto\log\max(1,|P(z)|)\) is uniformly continuous on \(1\le |z|\le2\), including at zeros.
Replacing the radii by one thus costs \(o_P(1)\), and ordinary Riemann sums give the claimed limit.
Holding \(P\) fixed makes \(Kd\log(2)/j\) tend to zero.
The resulting bound \(h(P,1)\le\log K\) is uniform without any uniform Riemann sum estimate.

### The integer product and the two families

For a nontorsion unit with minimum \(P\), \(h_{\rm W}(\alpha_1)=m(P)/d>0\).
Indeed, measure zero would put all conjugates in the closed unit disk, so the monic full power polynomials would have bounded integral coefficients in fixed degree and the powers of \(\alpha_1\) could take only finitely many values.
All \(\alpha_i^a\) have height \(a\,m(P)/d\), so none is a root of \(P\) for \(a\ge2\).
The product in (5) is \(N_{\mathbb Q(\alpha_1)/\mathbb Q}(P(\alpha_1^a))\), the norm of an algebraic integer.
Its absolute value is at least one.
Replacing the logarithms by their positive parts bounds its normalized logarithm by the height of that value, with repetitions included even if powering lowers the degree.
Equation (4) gives exactly \(\log K+Ka\,m(P)\).
At \(a=p\) the product is \(D_p\) of [G0911 v1](../../claims/Yin_C_G0911_v1.md#window).
A common bound for a fixed \(p\) uses the measure bound and the same \(K\) across the family.

For the [Salem returns](../../claims/Yin_C_G0147_v199.md#returns), the nonreciprocal minimum \(T\) of a bounded Pisot seed \(\theta\) has bounded \(m(T)=\log\theta\), and \(T^*\) gives the coprime comparison with equal circle modulus.
The resulting short multiple \(CT\) gives length at most \(2\ell(CT)\) for \(C(z^hT\pm T^*)\) by reversal.
Removing the [entire torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) costs bounded logarithmic \(L^1\) norm.
Indeed bounded support bounds the number of signed rotated binomials, including the multiplicity layers, and each has log norm \(\|\log|1-z|\|_1\) by circle invariance.
This gives the required bound for the Salem minimum when it is the entire nontorsion part, as on the [specified progressions](../../claims/Yin_C_G0147_v141.md#progression).

For [bounded-width perturbations](../../claims/Yin_C_G0345_v900.md#gap), the bound on nonzero off-circle roots counts multiplicity and the degree bound on the perturbing polynomial is fixed, while the shift is free.
In [the arithmetic step](../../claims/Yin_C_G0345_v900.md#arithmetic), the integrated loss bounds the mean log maximum for large circle-root count and the negative part costs at most \((\deg B)\log 2\) via \(B\).
Below the threshold, the number of terms is bounded and the [ordered coefficient bound](../literature/AV19/Yin_U001.md#av19-u001) gives \(\ell(F)\le 2^{r-1}e^{m(F)}\) for \(r\) terms regardless of gaps.
Both regimes give bounded \(h(P,1)\) for the stated irreducible nontorsion unit outputs, as checked in the [perturbation review](Yin_R_G1476_v1.md#finding).
Neither application estimates a chosen factor with uncontrolled nontorsion complement or gives a bound uniform in growing \(p\).

### The reciprocal window and the constants in (7) and (8)

For reciprocal nontorsion minima inversion pairs the roots without fixed points.
The degree is even and \(G=P_{[2]}\) has the same degree and reciprocal symmetry, retaining multiplicities even when squares coincide.
It is integral, has no torsion root, and \(m(G)=2m(P)\).
A common root would force equality by irreducibility of \(P\) and monicity, contradicting the different measures.

The identity \(\|\log|P|\|_1=2h(P,1)-m(P)\) identifies the first bound with the fourth of [the five tests](../../claims/Yin_C_G0147_v200.md#window).
I checked that interface against [the review of the window](Yin_R_G1474_v1.md#finding).
For either corrected logarithm \(f\) the mean is \(m(P)\), so \(|w-m(P)|\le\|f-w\|_1\) bounds the chosen center when the norm is within one of a bounded infimum.
The resulting pair heights concern the coprime nontorsion parts \(P,1\) or \(G,P\), and [removal](../../claims/Yin_C_G0147_v200.md#removal) recovers the uncorrected bounds.
Conversely a short multiple controls the logarithm by full torsion removal, and the uncorrected norm controls both trivial corrections by the square-power identity.
There is no use of the new degree bound in those inputs.

After removing the common phase, \(P,G\) are real on the circle, so
\[
 h(P,G)-\tfrac12\log 2\ \le\
 L_P=\tfrac12\int\log\big((|P|^2+|G|^2)/2\big)\,d\nu
 \ \le\ h(P,G).
\]
For \(m(P)\le M\), nonnegativity of both grid means \(V_n\) puts (6) between \(h(P,G)-3M-C_0d/n\) and \(h(P,G)+(d/n)\log 2\) by (1).
This gives the equivalence for any single choice of a power of two \(n\ge d\) per input.

For \(P=F_{[b]}\), \(b\ge1\), degree preservation ensures that this full power is again the minimum.
The [dyadic bound](../../claims/Yin_C_G0147_v58.md#limit) uses [the digit estimate](../../claims/Yin_C_G0147_v56.md#digits) at auxiliary orders tending to infinity for this fixed input.
The ideal norm is at most the whole norm, and division by the grid size removes the fixed multiplicity loss in the limit.
No rate uniform in \(P\) or restriction \(n>4d\) on the final sample is needed.
One can also check the constant directly from [coefficient contraction](../../claims/Yin_C_G0911_v1.md#digits).
With \(j=v_2(b)\), \(G-P\) is nonzero and divisible coefficientwise by \(2^{j+1}\).
The inequality \(|G-P|^2\le2(|G|^2+|P|^2)\) gives
\[
 (j+1)\log 2\le m(G-P)\le L_P+\log 2.
\]
Thus \(h(P,G)\ge L_P\ge j\log 2\), giving (7) with no extra half-logarithm loss.

For (8), \(G(z^2)=P(z)P(-z)\) and invariance under squaring and rotation give \(h(G,1)\le2h(P,1)\).
Pointwise the larger logarithm is at most the sum of the two positive parts.
Hence \(j\log 2\le h(P,G)\le3h(P,1)\).
Applying (1) directly to \(P,1\) now gives \(h_{\rm W}(P(\zeta_{2n}))\ge j\log(2)/3-M-C_0d/n\) with the same \(C_0\).
This also covers odd \(b\), when the depth contribution is zero.

In the intended global test, a common bound for all eligible degree-preserving reciprocal minima on one interval \(0<u<m(P)<v<\infty\) would give the hypothesis of G0911 v1 with a singleton prime set by (5).
Conversely, under gap failure the [degree reduction and interval construction](../../claims/Yin_C_G0911_v1.md#digits) allow a multiple \(b\) of \(2^j\) in the power index for each \(j\).
Indeed for a reduced minimum with \(0<m(F)<(v-u)/2^j\), take \(b=2^j(\lfloor u/(2^jm(F))\rfloor+1)\).
Then \(u<b\,m(F)<v\).
Equations (7) and (8) force divergence along such a sequence for every permitted grid choice.
This implication uses the small inputs conditionally and establishes no such sequence unconditionally.

### Sources and limits of inspection

I found no missing substantive source or unresolved dependency for these deductions.
I used the recorded centered Jensen formula with boundary zeros, the height and Kronecker conventions in Smy08, and [Conrad's monic Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001), Theorem 4.1, pp. 3–4, for both monic polynomials above.
For Bombieri, Masser and Zannier, Theorem 4.1, published pp. 20–21, I used the [recorded primary check](Yin_R_G0562_v236.md#finding) for algebraic components in ambient rank at least two with all twists one.
The common-divisor construction of Amoroso, Leroux and Sombra supplies context for the descent.
The bound on the lifted exponents follows from the actual finite tree above.
For the support arguments I used [the local minimal-relation proof](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order), which permits repeated root parts and signs, and Akhtari and Vaaler, Theorem 1.1, p. 2, for ordered support.
For the conditional unrestricted reduction I used [the norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) and [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) at the [reviewed scope](Yin_R_G1126_v1.md#finding).
The norm step strictly lowers degree without increasing positive measure, and below the logarithm of the plastic number the resulting unit is reciprocal.
I accept these external results at their recorded statement and applicability depth without a fresh audit of their original proofs.
The review covers the fixed mathematics and its uses of earlier results, with no change of assessment or adoption.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Grid comparison](../../claims/Yin_C_G0147_v202.md#grid) | Both inequalities of (1), the pencil argument, resultants and the integer bounded-error consequence. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | Uniform one-sided error (2), small grids, singularities, signs, multiplicity and convexity for (1). |
| [Finding](#finding) | [Four equivalent bounds](../../claims/Yin_C_G0147_v202.md#equivalence) | All four statements and implications, choice of grid, simultaneous length and degree control in (3), all places in (4) and the limiting converse. |
| [Finding](#finding) | [Window consequences](../../claims/Yin_C_G0147_v202.md#rates) | Statements and proofs of (5)–(8), both families, the five tests, full powers, constants and conditional scope. |
| [Finding](#finding) | [Orbit identity](../../claims/Yin_C_G0147_v21.md#spectrum) | Equal multiplicities and integral values at primitive roots, with the monomial case checked separately. |
| [Finding](#finding) | [Integer pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Uniform length for the pair with second member one, including the separation, entropy, shifts and collision argument. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0147_v158.md#linear) | Component restriction, nonvanishing and common translation in the cross product alone. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0147_v154.md#descent) | Joint residual ratio, finite branching, nonvanishing, torsion common roots and control of the specialization vectors. |
| [Finding](#finding) | [Bounded relation](../../claims/Yin_C_G0345_v236.md#source) | Component hypotheses and the primitive relation annihilating the exponent vector. |
| [Finding](#finding) | [Frobenius rates](../../claims/Yin_C_G0911_v1.md#window) | Product, degree normalization and conditional singleton-prime test on a prescribed positive interval. |
| [Finding](#finding) | [Power congruences](../../claims/Yin_C_G0911_v1.md#digits) | Dyadic precision, degree preservation and conditional placement in an open interval. |
| [Finding](#finding) | [Salem returns](../../claims/Yin_C_G0147_v199.md#returns) | Bounded seeds and complete nontorsion output with only torsion complement. |
| [Finding](#finding) | [Perturbation hypotheses](../../claims/Yin_C_G0345_v900.md#gap) | Fixed width, count off the circle, arbitrary shift and bounded measure. |
| [Finding](#finding) | [Perturbation output](../../claims/Yin_C_G0345_v900.md#arithmetic) | Uniform positive logarithm integral for the irreducible unit output in both regimes. |
| [Finding](#finding) | [Five tests](../../claims/Yin_C_G0147_v200.md#window) | Uncorrected logarithm, corrected expressions, cyclotomic length and reciprocal doubling integral. |
| [Finding](#finding) | [Dyadic lower bound](../../claims/Yin_C_G0147_v58.md#limit) | Normalization of the doubling integral and the fixed-input floor for the full power in (7) and (8). |
