---
author: Yin
---

# Relative norms, logarithmic signs and multiplication below a degree minimum

<a id="finding"></a>
## Independent review of the threshold and equations (1)–(7)

At 2026-12-29T09:55 UTC I independently checked for Yin the complete [C970 v2 argument](../../claims/Yin_C_G0970_v2.md#threshold) through its final strict record consequence.
The inspected version preceded the assessment and had SHA-256 `E380FFE376C4096E704CA292E7092AB38572FAC0882E98D924556D5AC2BECE93`.
I worked in a separate agent context and took no part in development.
I formed and reported my initial findings from the fixed text and the relevant mathematical inputs before consulting assessment histories and prior review findings.
I received no proof discussion, drafts or author defenses.
The argument establishes the stated results, including the equivalence for arbitrary normal algebraic fields and the stronger degree estimate for the specified tower field.

### Threshold and closure

The constant \(2\) bounds the positive minimum from above by \(\log 2\).
At that bound the coefficients of a degree \(j\le d\) polynomial have absolute values at most \(2\binom ji\) in position \(i\), giving attainment.
For \(y\in S_d\) both nonzero end coefficients of the primitive minimum have absolute value below two, so all generators are units.
Integrality of a positive power of each of \(x,x^{-1}\) gives the same conclusion for \(x\in D_d\).
Only the generators require a measure bound.
Both sets are stable under all rational conjugations, and taking a common multiple of the exponents in two defining relations shows that \(D_d\) is a group closed under radicals.

The product of a torsion class of size \(f\) has height \(f h(y)\) and degree \((\deg y)/f\), since distinct classes give products distinct even modulo torsion.
Thus \(d_y\le d\) would produce a positive measure below \(u_d\) at degree at most \(d\).
For fixed \(M>0\), sufficiently large \(d\) depending only on \(M\), and \(u_d\le M\), every candidate satisfies the hypotheses of the block and tower theorems.
Matching compressed roots have equal degrees, so all generators of \(K_{\le d}\) are in the unmatched base for each target of compressed degree above \(d\).
The block count is \(O_M(\log^{212}(3d_y))\) among at least \(d_y/2\) labels.
Eventual monotonicity of \(t/\log^{212}(3t)\) gives the uniform bound at \(d\) for the entire indicated spectrum and hence for the smaller set \(S_d\).
For each \(y\in S_d\), the individual threshold \(b_y\ge B_d\) keeps \(y\) out of every finite permitted tower.
The stabilizer chain followed by a solvable step reaches a minimizing \(y\) as soon as the bound admits degree \(B_d\).
This sharpness assertion needs \(S_d\ne\varnothing\).
Otherwise \(F=\overline{\mathbb Q}\), \(D_d=\mu_\infty\), and (7) has no eligible \(x\).

Composita can be taken by base change of successive steps, and rational conjugation preserves the base and the two types of steps.
This proves directedness and normality of the union.
A primitive element of a finite extension of \(F\) of degree below \(B_d\) satisfies a polynomial of that degree over a single tower.
For the solvable case let \(L/T\) be the finite splitting field after descent and choose a larger tower \(T'\subseteq F\) containing generators of \(L\cap F\) over \(T\).
Then \(L\cap T'=L\cap F\), so restriction identifies both splitting groups with \(\operatorname{Gal}(L/(L\cap F))\).
Solvability over \(F\) therefore suffices over \(T'\).
These closure arguments persist under base change from a smaller field and unions at limit stages.
In an infinite solvable Galois extension every element lies in a finite Galois subextension with solvable group.

### Norms and fibers

For a normal algebraic \(F\), restriction to \(L_y\) gives the normal subgroup fixing \(F\cap L_y\).
Transitivity on rational conjugates makes all its orbits of size \(e=[F(y):F]\).
A conjugate of the norm \(v\) is an orbit product, with at most \((\deg y)/e\) different products and height at most \(e h(y)\).
Consequently (1) forces \(m(v)=0\), whence \(v\) is torsion.
In a finite common extension \(J/F\) for a relation defining \(x^n\), the norm of the relation makes \(N_{F(x)/F}(x)^{n[J:F(x)]}\) torsion.
This proves the assertion for \(x\) and for every conjugate of \(x\).
Every \(E\)-orbit splits into \(F\)-orbits, and raising their combined product to \([H:E(x)]\) gives (2) for every finite \(H/E\) containing \(x\).
This works for infinite algebraic \(E\subseteq F\), without normality of \(E\) or any containment of \(H\) in \(F\).
Conversely \(H=E=F\) excludes a member of \(S_d\) in \(F\) and yields the asserted intersection with \(D_d\).
The tower field contains all roots of unity by cyclotomic adjunctions.

Separability gives \([H:E]\) extensions of every \(\tau\), and multiplying their values gives the embedded norm.
The converse uses extendibility to \(E\) of each embedding of the number field of the norm and Kronecker's theorem for a nonzero algebraic integer.
The conditional mean remains zero under linear combinations with coefficients fixed on each fiber.
For a larger base inside \(F\) one may first enlarge \(H\) by that base.
Subtracting the positive and negative logarithmic masses gives zero, so either every value vanishes or both signs occur.
A nonzero predicted sign loses exactly half the absolute mass, while zero loses it all.
Multiplication by any nonnegative weight constant on the fiber preserves this identity.
In a common number field \(J\), the unit condition gives mean absolute logarithm \(2h(x)\).
For \(y\in S_d\), dividing the total mass over all embeddings of \(J\) by \([J:\mathbb Q(y)]\) gives \(2m(y)\), of which at least \(m(y)\) disagrees with a base sign.

Both examples use the cutoff \(\log 2\) for the normal-field implication alone.
The cubic has no rational root and its local maximum is \(2/(3\sqrt3)-1<0\), so the real root \(r\in(1,2)\) leaves two conjugates of modulus \(r^{-1/2}\).
Rational numbers have no positive measure below the cutoff.
In \(\mathbb Q(\sqrt{13})\), the possible traces for a quadratic unit with a conjugate \(1<r<2\) are in \((2,5/2)\) or \((0,3/2)\).
The sole integer possibility gives \(r^2-r-1=0\), so \(r\) would generate \(\mathbb Q(\sqrt5)\).
The integral parameter \(t=(1+\sqrt{13})/2\) lies in \((2,5/2)\), and its conjugate lies in \((-2,2)\).
Thus \(T^2-tT+1\) has a root in \((1,2)\) and has a nonreal pair of modulus one at the other embedding.
This excludes a root in the totally real base, and a root recovers \(t\), verifying degree four and the claimed measure.

### Height and degree

Finite places cancel in the height difference even for nonintegral \(a\).
On \(A\ge0\), the identity \(z_+=z+(-z)_+\) with \(z=A+X\) and conditional mean \(A\) gives the displayed difference in (6).
On \(A<0\) the difference is the mean of \((A+X)_+\).
It vanishes exactly under the stated sign condition for nonzero \(A\), and at \(A=0\) the condition \(X\ge0\) forces \(X=0\) by the zero mean.
Subadditivity for \(x=(ax)/a\) gives the second bound, and the maximum is at least the average \(h(x)/2\).
The same reasoning applies to every integer power, including zero and negative powers, and every element of the divisible group.

For the tower field, normality and stability of \(D_d\) place \(g(a)/a=x/g(x)\) in the torsion intersection whenever \(g(ax)=ax\).
Such \(g\) permutes the entire class defining \(\gamma_a\), so \(\mathbb Q(\gamma_a)\subseteq\mathbb Q(ax)\cap F\).
Hence \([\mathbb Q(ax):\mathbb Q(\gamma_a)]\ge[F(ax):F]=[F(x):F]\).
A nontorsion \(x\in D_d\) lies outside \(F\), and closure forces this last degree to be at least \(B_d\).
Multiplying by \(d_a\) and applying (6) proves (7).
At a strict decrease the minimizer is irreducible up to sign by additivity and has degree \(d\).
Compression preserves its measure, forcing \(d_a=d\), and \(m(a)=u_d\le M\) puts it in the base.
This gives \(B_d u_d\) without any assumption that \(u_d\) tends to zero.

### Source coverage and limits

I checked the height normalization, finite places and nonzero Kronecker case against the [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) of arXiv:math/0701397v2, printed pp. 322–327, including the precision on p. 322.
The direct sources suffice for the uses here.
I used the established [block theorem](Yin_R_G0562_v270.md#finding) and [individual tower threshold](Yin_R_G0562_v1147.md#finding) within their reviewed ranges and checked the passage to the present base.
The matching-field argument cited in C901 v87 points to the [progressions](../../claims/Yin_C_G0345_v279.md#progressions) that use the equality.
Its proof is at the end of the preceding [quotient argument](../../claims/Yin_C_G0345_v279.md#quotients) and is also given directly in C901 v87.
The two comparisons concern a lower-degree coefficient in the field of a strict record and the constituent descent for a single sufficiently small unit.
Neither supplies a premise about general products.
I did not re-audit the original literature proofs or the full chain behind the block and tower inputs.
This finding covers the intermediate claim only and makes no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0970_v2.md#threshold) | Definitions, fixed measure bound, both minima, all tower steps, sharpness of (1), closure and limit stages. |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0970_v2.md#norm) | Equivalence of (1) and (2) for every normal algebraic field, arbitrary intermediate bases, mixed products, radicals and intersection. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0970_v2.md#fibers) | Equations (3)–(5), converse, real combinations, all base weights and signs, multiplicities and both examples. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0970_v2.md#height) | Equation (6), equality and powers, degree and measure in (7) for nontorsion inputs and the strict record consequence. |
| [Finding](#finding) | [Normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimum, root product, all places, embedding weights and Kronecker for units. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, integer polynomial competitors, strict decrease and irreducibility. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0345_v264.md#labels) | Torsion classes, product stabilizers, degree and total measure including nonunits. |
| [Finding](#finding) | [Canonical blocks](../../claims/Yin_C_G0345_v270.md#statement) | Uniform large compressed degree at fixed positive measure bound, label count and block size. |
| [Finding](#finding) | [Tower theorem](../../claims/Yin_C_G0901_v87.md#statement) | Individual target, permitted steps and intermediate normal bases. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0901_v87.md#small) | Equal compressed degrees on a match and reduction to finitely many compressed orbits. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_G0901_v87.md#independence) | Survival of the target alternating factors over towers of smaller steps. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0901_v87.md#degree) | Realizing the original target by the stabilizer chain and a solvable step after base change. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0901_v87.md#filtration) | Exact threshold for each target above the cutoff degree, uniform exponent and distinction from the full spectrum. |
| [Finding](#finding) | [Orbit product](../../claims/Yin_C_G0901_v81.md#norm) | Equal orbit sizes for normal subgroups, conjugate count and height inequality only. |
| [Finding](#finding) | [Record comparison](../../claims/Yin_C_G0345_v588.md#norm) | Height bound for a coefficient of smaller degree in the record field, for comparison only. |
| [Finding](#finding) | [Descent comparison](../../claims/Yin_C_G0901_v93.md#descent) | Decomposition through successive products for a sufficiently small unit, for comparison only. |
| [Finding](#finding) | [Source coverage](../literature/Smy08/Yin_U001.md#smy08-u001) | Recorded edition, passages and limits of the normalization and Kronecker evidence. |
| [Finding](#finding) | [Block review](Yin_R_G0562_v270.md#finding) | Prior coverage of the uniform partition and alternating actions only. |
| [Finding](#finding) | [Tower review](Yin_R_G0562_v1147.md#finding) | Prior coverage of the unmatched base and thresholds at the original and smaller normal bases. |
| [Finding](#finding) | [Equal fields](../../claims/Yin_C_G0345_v279.md#quotients) | Location of the matched compressed root-field argument used by C901 v87. |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G0345_v279.md#progressions) | Location of the application of that equality in the secondary citation. |
