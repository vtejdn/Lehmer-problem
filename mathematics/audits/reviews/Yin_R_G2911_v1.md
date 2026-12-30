---
author: Yin
---

# Independent review of the logarithmic discriminant bound in C933 v238

## Finding

I found no mathematical gap in (1) or either version of (2) for the stated polynomial class.
The factor \(d/N\) in (2) counts the nontorsion fraction, with no restriction on the orders or total degree of the cyclotomic factors.
The sum in (2) runs over the roots of \(T\).
I read “all poles” in the closing paragraph as all the poles at these roots, since a Laurent numerator can also give \(B/T\) a pole at zero.

I performed this review at 2026-12-30T15:44 UTC as an isolated Codex reviewer for Sheng Yin with no role in developing the proof.
I checked the entire working file [C933 v238](../../claims/Yin_C_G0933_v238.md#statement) with SHA-256 `0B8079CAADA7F36B62745220ECB3259EBCBA78BC3562E8F180F0B01727240CFE`.
The assignment identified the earlier adoption of v237 and R2910.
I formed my initial findings from v238 and the cited mathematical bodies with assessment histories withheld.
I then checked the relevant input decisions, the scope recorded in R2910 and the cited local source evidence.
I used the source statements and conventions at the scopes below without a fresh audit of the original works.
This finding covers the intermediate claim only and makes no Task assessment.

### Layers and completed products

Each root is a unit, and taking a positive power preserves the distinction between torsion and nontorsion.
Galois invariance gives monic integral factors and nested squarefree layers, including the empty products.
For measure zero the product of the moduli forces every modulus to be one, and the bounded integral coefficient lists for all powers then force torsion.
Thus \(d_j>0\) is equivalent to \(\mu_j>0\), even in the presence of purely cyclotomic layers.
Counting \(y=z^p\) once for each preimage gives all three sums in (3), and nesting gives \(\mu_1\ge p\mu/p=\mu\).

For each ordered pair of distinct images, completing the larger fiber produces the exponent \(\min(r_y,r_{y'})\), with the second fiber completed at equality.
This choice is equivariant, so the extra product on each invariant collection of ordered pairs is a nonzero rational integer.
Within the fibers the powers of the first entries multiply to a rational unit, and every primitive \(p\)-th root occurs equally often as a quotient.
The within-fiber term in \(\log\Delta(T)\) is consequently \(\sum_y r_y(r_y-1)\log p/(p-1)\).
Passing to \(A\) subtracts that term and adds \(\mathcal B\).
For either nonempty part the mixture of uniforms gives entropy at least the mean of \(\log r_y\) weighted by point count, which dominates the corresponding subtraction by the chord inequality.
Concavity for the mixture of the two parts gives (5), with equality in the first comparison when \(e=0\).
The squared Vandermonde row bound gives (7), with the degree one and empty conventions consistent.

### A single place and the two power maps

At the fixed place the relative inertia group for \(K/K_y\) is \(I\cap\operatorname{Gal}(K/K_y)\).
The inertia orders in the local tower are the ramification indices because the residue extensions are separable.
Taking their ratio gives \(|Iy|=e_y\) without normality of \(K_y/\mathbb Q\).
For an integer \(c\) of \(K_y\), reduction in its residue field gives \(v(c^{p^{fm}}-c)\ge1/e_y\), and the same bound holds after applying \(h\in I\).
From the positive depth of \(c-h(c)\), each finite step of simultaneous powering increases depth by at least the initial \(\min(1,(p-1)v(c-h(c)))\).
Equality of the two powers at any step suffices as well.
Comparing the two powered elements with the original ones proves (9) with the valuation denominator from \(K_y\), even if \(h(c)\) lies outside that field.

For \(r=r_y<p\) the stabilizer permutes the entire fiber, including roots from different irreducible factors.
The identity \((\prod_{z\in C_y}z)^p=y^r\) holds, so the common Bézout choice gives an equivariant unit \(\beta_y\) with \(\beta_y^p=y\).
Membership of \(\beta_y\) in the original fiber is unnecessary.
Excluding the trivial ratio leaves \(k=r-1\) factors if \(\beta_y\in C_y\) and \(k=r\) otherwise in the product fixed by the stabilizer.
The cyclotomic product and the unit quotients of \(1-\zeta^i\) by \(1-\zeta\) give its valuation \(k/(p-1)\).
For \(2\le r\le p/2\) this lies strictly between zero and one, forcing \(e_y>1\).

For \(y\) counted in (8), each of the \(e_y-1\) other elements \(hy\) of its inertia orbit gives \(r(p-r)\) extra differences with first image \(y\).
Writing each as \(\xi(\beta_y-h(\beta_y))+(\xi-\eta)h(\beta_y)\) gives depth at least \(1/\max(e_y,p-1)\) by (9) and (10), including equal twists.
Per original point the bound \((p-r)(e_y-1)/\max(e_y,p-1)\) is at least \(p/(2(p-1))\) for \(2\le e_y\le p-1\) and at least \((e_y-1)/e_y\) for \(e_y>p-1\).
Counting ordered occurrences gives disjoint contributions even when a reversed pair also occurs.
The chosen subset may depend on the place.
All remaining factors are integral there and \(Q\) is a nonzero rational integer, so \(\log|Q|\ge v(Q)\log p\) proves (8) at that one place.
If two distinct images fixed by this inertia group had equal \(p\)-th powers, their quotient \(\zeta\) would be a nontrivial \(p\)-th root fixed by inertia.
The orbit formula would give index one in \(\mathbb Q(\zeta)\), contradicting \(v(1-\zeta)=1/(p-1)\) for odd \(p\).

### The singleton estimate

On \(S\) the power map is injective and equivariant.
An orbit of size \(k\) therefore gives an irreducible \(W=V^{[p]}\) of degree \(k\) distinct from \(V\) by positive measure.
Frobenius on the full coefficient list gives \(W\equiv V\bmod p\), hence the nonzero integer product of \(W(x)/p\) gives \(R(V,W)\ge k\log p\).
For a return to \(S\), factoring \(x^p-y^p\) removes exactly the original factor in each ordered pair.
The remaining factors in (12) are nonzero by injectivity, and \(1-\zeta\) divides \(V(\zeta y)\) since \(p\) divides \(V(y)\).
The product over all nontrivial twists and all \(k\) points divided by \(p^k\) is a nonzero rational integer by integrality and Galois invariance.
Different starting orbits have disjoint image orbits, and a reversal would require a two-step cycle of positive measures multiplied by \(p\) at each step.
The reverse products have the same absolute value and the invariant remainder has nonnegative log modulus, giving (13) with the factor two.

For outside images the max and min identity keeps two disjoint supports in its cross term.
Each orbit pair contributes a nonnegative log resultant times its weights, and the selected pairs have coefficient at least \(2(1/2)^2=1/2\).
The proof of the radial estimate applies to both lists since their first and squared weights are constant on unit orbits, so both log moments vanish.
For each positive integer frequency \(n\), the kernel \(e^{-n|s-t|}\) on log radii is the Gram kernel of the functions \(u\mapsto\sqrt{2n}\,e^{-n(s-u)}\mathbf 1_{u\le s}\) in \(L^2(\mathbb R)\).
Multiplying the functions by the corresponding phases preserves positivity, and damping gives absolute convergence.
The inequality \(|1-e^{-2v}\xi|^2\ge e^{-2v}|1-\xi|^2\) for \(|\xi|\le1\) gives the off-diagonal error \(v=1/N\).
The diagonal is bounded by \(\log(2/v)\) per squared weight since \(1-e^{-2v}\ge v/2\) for \(0<v\le1\).
The combined mass is at most \(3N/2\), the sum of squared entries is \(N+N_1/4\), and the positive log moment is at most \((1+p/2)\mu\le p\mu\).
The absolute log moment is twice the positive one by the unit property.
These bounds give the errors \(9N/4\) and \(3Np\mu\), and \((5/4)\log 2+9/4+1/4<4\) absorbs the degree comparison.
Substituting \(A(F_1)\le A(T)+2Np\mu\) leaves the coefficient \(5/4\) on \(A(T)\) and error at most \(5N(1+p\mu)\), giving (15).
At most \((1-s)d\) images from \(S\) can land among the other nontorsion roots, and none can land on torsion.
Thus \(s>3/4\) forces one of the two counts to exceed \(d/4\), which gives (11) with the stated full-degree error.

### Logarithmic loss and induction

The large nontorsion fibers contribute at most \(2d/p\) images and all small nontorsion fibers are covered by \(a,b\).
The mixture entropy minus the mean of \(\log r_y\) is the mean relative entropy of the uniforms against \(\pi\).
The unramified singletons contribute \(a\log(1/\pi_1)\), and \(g_p(r)\ge(\tfrac12\log p-1)\log(p/r)\) covers \(D_{\rm large}\) for \(p\ge4096\).
For the upper bound on \(D\) the mean of \(\log(p/r_y)\) charges at most \((a+b)\log p\) on small fibers, proving the other half of (17).
The positive \(\pi_j\) sum to one and the corresponding \(\mu_j\) sum to \(p\mu\).
Jensen applied to \(\mu_j/(p\mu\pi_j)\) therefore gives \(\sum_j d_j L_j\ge d(L-D)\) over the positive indices with \(D=\log p-H(\pi)\).

For \(x=\exp(L/3)\) the modulus one prime count on \((x,2x]\) has main term at least \(x/\log(2x)\) and error \(O(x/\log^2 x)\).
This suffices for an absolute threshold with \(p\ge4096\) and \(p^2\mu\le4\exp(-L/3)\le1\).
The case \(d=0\) has measure zero and nonnegative deficit by (7).
The choice \(C=\max\{8,2+\lambda L_0\}\) covers \(L\le L_0\) by (7), and (11) gives \(dL/30-8N\) when \(s>3/4\) since \(\log p>L/3\) and \(p\mu\le1\).
For \(L>L_0\) and \(s\le3/4\), a nontorsion collision gives \(d_j\le d_1<d\), so induction applies for every torsion count on each positive layer since \(\mu_j\le p\mu\le1\).
Pure torsion contributes nonnegative deficit and \(\sum_j N_j=N\) charges the error only once.

When \(b\ge a/32\), the gain \(b/2\ge(a+b)/66\) suffices for \(\lambda=1/100\), including \(a=b=0\).
When \(b<a/32\) and \(a\le p^{-1/2}\), the bound \(\pi_1\le 2/\sqrt p\) gives the coefficient \(a/4\) on \(\log p\) in addition to \(b/2\).
In the remaining case the same prime separates the \(ad\) distinguished images under the next power map.
Every nonsingleton containing one needs another nontorsion point, so the fraction in nonsingletons is at most \(2(d_1-ad)/d_1<2(1/32+2/\sqrt p)<1/4\).
Applying (11) to \(F_1\) uses \(p\mu_1\le p^2\mu\) and gives \(d_1L/30-8N_1\).
Since \(L_1\le L\), \(2\lambda\le1/30\) and \(C\ge8\), replacing its induction bound adds at least \(\lambda d_1L\ge\lambda da\log p\).
Together with (16) and (17) this covers \(\lambda dD\) in every case, uniformly as \(d/N\) tends to zero.

### Laurent numerators and limits

For the simple roots of \(T\), the absolute derivative product is \(\Delta(T)\), so the arithmetic and geometric mean inequality gives the term \(E(T)\) and the mean log modulus of the numerator values.
All roots are units, making negative powers integral, and coprimality makes the product nonzero.
For integral coefficients Galois invariance makes it a rational integer.
For algebraic integer coefficients this product lies in the coefficient number field, and each embedding permutes the roots of \(T\) after extension to a normal closure.
The embedded product is therefore exactly the product for \(B^\sigma\), and the absolute integer norm gives a nonnegative average logarithm.
This controls the absolute sum on the full root set and leaves signed cancellation and selected subsets open.

For \(V(X^p)\) every layer is \(V\), giving the same normalized deficit and nontorsion fraction.
For \(U=X^M-1\), the absolute derivative product is \(M^M\), and discarding twice the nonnegative log resultant gives the stated upper bound.
Its numerator grows at most logarithmically in \(M\) for fixed \(P\), since \(M\log(1+d/M)\le d\).
Even at \(e=0\), comparison with \(E(T)\le\log N\) leaves a degree dependence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v238 statement](../../claims/Yin_C_G0933_v238.md#statement) | I checked the full polynomial class, normalization, uniform constant and both numerator assertions. |
| [Finding](#finding) | [Comparison with v237](../../claims/Yin_C_G0933_v238.md#origin) | I checked the scope of the earlier estimates and the changes needed for torsion. |
| [Finding](#finding) | [Layer distributions](../../claims/Yin_C_G0933_v238.md#layers) | I checked (3)–(5) for both point counts, including empty layers and zero measures. |
| [Finding](#finding) | [Completed products](../../claims/Yin_C_G0933_v238.md#completion) | I checked the ordered products, integer remainders, deficit identity and Vandermonde bound. |
| [Finding](#finding) | [One chosen place](../../claims/Yin_C_G0933_v238.md#inertia) | I checked (8)–(10), mixed fibers, arbitrary ramification and separation under the second power map. |
| [Finding](#finding) | [Returning singleton images](../../claims/Yin_C_G0933_v238.md#singletons) | I checked the nontorsion count, orbit congruence, divisibility and reversals in (11)–(13). |
| [Finding](#finding) | [Outside images](../../claims/Yin_C_G0933_v238.md#outside) | I checked (14)–(15), the kernel hypotheses, degree errors and the conclusion of (11). |
| [Finding](#finding) | [Entropy and measures](../../claims/Yin_C_G0933_v238.md#entropy) | I checked (16)–(18), including the separation of small and large fibers and the Jensen weights. |
| [Finding](#finding) | [Second use of the prime](../../claims/Yin_C_G0933_v238.md#iteration) | I checked the collision count on the first layer and the measure bound in (20). |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G0933_v238.md#induction) | I checked the prime interval, strict descent, constants and recovery of the loss in all cases. |
| [Finding](#finding) | [Residues and limits](../../claims/Yin_C_G0933_v238.md#limits) | I checked Laurent evaluation, embedding averages, full fibers and dilution by cyclotomic factors. |
| [Finding](#finding) | [C933 v237 statement](../../claims/Yin_C_G0933_v237.md#statement) | I checked the earlier nontorsion hypotheses and the square root bound used for comparison. |
| [Finding](#finding) | [C933 v237 layers](../../claims/Yin_C_G0933_v237.md#layers) | I checked the ordered completion identity (2) and the scope of its invariant remainders. |
| [Finding](#finding) | [C933 v237 returns](../../claims/Yin_C_G0933_v237.md#returns) | I checked (3) and (4) on the nontorsion factor and their use in the full product. |
| [Finding](#finding) | [C933 v237 outside images](../../claims/Yin_C_G0933_v237.md#outside) | I compared (9) with the new majority test and checked the changed normalization. |
| [Finding](#finding) | [C933 v237 adoption](../../claims/Yin_C_G0933_v237.md#decision-all-nontorsion) | I confirmed the adopted versions of the comparison and its argument sections. |
| [Finding](#finding) | [R2910 coverage](Yin_R_G2910_v1.md#finding) | I confirmed the relationship and bindings for the earlier statement and singleton argument as context. |
| [Finding](#finding) | [C933 v232 layers](../../claims/Yin_C_G0933_v232.md#statement) | I checked Galois stability and unit constant terms for the prime image layers. |
| [Finding](#finding) | [C933 v232 prime case](../../claims/Yin_C_G0933_v232.md#cases) | I checked the multiplicity of each primitive quotient in the within-fiber product. |
| [Finding](#finding) | [C345 v728 inertia count](../../claims/Yin_C_G0345_v728.md#weights) | I checked the local subgroup index for a possibly nonnormal intermediate field. |
| [Finding](#finding) | [C933 v234 local estimate](../../claims/Yin_C_G0933_v234.md#local) | I checked the depth amplification with trivial residue action at the chosen prime. |
| [Finding](#finding) | [C933 v233 product construction](../../claims/Yin_C_G0933_v233.md#completion) | I checked the Bézout construction and its extension to the entire fiber across irreducible factors. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | I checked the full list congruence (3) at exponent one for the singleton orbit. |
| [Finding](#finding) | [C933 v231 weights](../../claims/Yin_C_G0933_v231.md#weights) | I checked identity (5) with disjoint supports for the two differences. |
| [Finding](#finding) | [C933 v231 radial bound](../../claims/Yin_C_G0933_v231.md#radial) | I checked (7) for both orbit weights at depth equal to the reciprocal of the full degree. |
| [Finding](#finding) | [C933 v235 residues](../../claims/Yin_C_G0933_v235.md#records) | I checked the derivative product and norm argument of (4) for all simple unit roots. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of the first preprint for the total natural log measure of a monic polynomial. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the absolute polynomial discriminant and Section 9, (33) in the second preprint version. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Theorem 5.10 over the rationals for the cyclotomic factors and transitivity on primitive roots. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the inertia kernel, finite residue fields and normalized value groups in Tags 09EC, 09ED and 09E8. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic root evaluation and absolute resultant symmetry from Section 2 of the first preprint version. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used the recorded statement of Theorem 4 at modulus one with error exponent two and no effective threshold. |
