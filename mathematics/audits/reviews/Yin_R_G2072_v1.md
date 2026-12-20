---
author: Yin
---

# Independent review of integral multiples and dyadic quotients in C147 v252

## Finding

At 2026-12-20T20:04 UTC I found Theorems 1 and 2, the cofactor and remainder estimates, the squarefree equalities and the proposition on dyadic quotients in [C147 v252](../../claims/Yin_C_G0147_v252.md#statement) supported at their stated scope.
I found no mathematical gap or unresolved source dependency in this proof.
The last proposition bounds the strength of the particular lower estimate (13) on the specified examples.
It gives neither a small coefficient norm nor a conclusion about the existence of shrinking records.

I reviewed for Sheng Yin in a fresh isolated Codex context outside the development and repair of the proof.
I checked the entire working file through line 521 before any assessment append, with SHA-256 `BA69AF3F8A8895636A003B9AA768912A3A026A9B8967FEEBDBC12EB2B36B2354`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical inputs before inspecting prior decisions and review conclusions for the dependencies.
I then compared the relevant findings, relationships and bindings with the versions and uses below.
This is a key-step proof review with no Claim assessment or Task completion decision.

### Depths and the product bound

The degree hypothesis makes every powered conjugate list simple and complete.
If all original conjugates were in the closed disk, the bounded integral coefficient vectors of the power polynomials would put infinitely many distinct powers of the nontorsion unit in a finite set.
Thus total measure scales by \(p^i\) from a positive value, separating the minima.
In particular \(d\ge2\), and the prices allow extra copies of \(F\) in \(H\).

The finite Galois extension of \(\mathbb Q\) can include the required roots of unity, and its finite residue extension is separable.
A decomposition group lift preserves the chosen valuation and sends the unique prime-to-\(p\) lift of \(z\) to that of \(z^p\), also in the ramified case.
In the translated polynomial the unramified coefficient ring gives valuation at least one below index \(b_z\).
At a positive depth less than \(1/b_z\) the term at \(b_z\) would have valuation less than one and strictly below every higher term.
The binomial estimate increases each finite positive depth strictly, even when the two lower bounds tie.
The \(b_z^2\) terms in (2) include the diagonal because the summands are minima of depths.

After multiplication by \(b\), moving all multiplications ahead of additions minimizes each iteration with a fixed number of multiplications.
Each \(p^u+b(j-u)\) is at least \(j+1\), with equality in the minimum at \(b=1\).
For \(k=\lfloor j/2\rfloor\) and \(b\le p^k\), every term in the minimum for \(bH_k\) is at least \(b\).
The remaining steps add one to \(H\), and monotonicity of \(bH_j\) extends the truncated bound to larger \(b\).
For \(b\ge p^j\) the minimum is \(p^j\), giving the asserted mass bound.
These arguments include \(j=0\).
For (6) the inverse residue under Frobenius has the same initial depth multiset, and powering only increases the depths.
Subtracting the common lift bounds the valuation of each matching difference from below by the smaller depth, including when the evaluation vanishes.
Summing at the earlier roots gives (7).

The levels are disjoint by separation of the forward minima, and each parent has \(p\) distinct nonzero children with one common residue.
Evaluating their monic product at the lift of that residue gives the sum of child depths exactly.
Truncation at each fixed depth is subadditive, giving the direction of (8).
Pullback preserves the parent multiplicity at each child, so replacing the positive part by the signed difference and summing past the last occupied level leaves at least \(a_*dE\) in (9).
The forward positive differences in the other row sum to at least \(a_*\).
Selection is by entire levels and multiplicities of rational polynomials, independently of the local weights.
Thus the retained roots comprise full conjugacy classes, and their monic factors are integral even for split preimage polynomials.
Primitive cancellation preserves integrality, and each discarded resultant is a nonzero integer even with residual contents or nonmonic rows.
By (6) and (9) each retained forward copy contributes at least \(a_*dE\), giving the lower bound \(a_*^2dE\).

The positive forward multiplicity ensures positive degree sum.
Off the finitely many common circle zeros division subtracts the logarithm of the gcd modulus, with integrable singularities and nonnegative mean for this integral gcd.
The integrated Sylvester bound therefore costs at most \((p+1)adD\cdot ah\).
The squared maximum dominates \(\lambda Dh\) for each pair, so both infima in (1) preserve the bound without attainment.
At two the squared ratio in the divergence assertion is at least \((1+\lceil j/2\rceil)M_{2^{\lfloor j/2\rfloor}}\log 2/(3j)\) for \(j>0\), independently of \(\lambda\).

### Unequal powers and forced multiplicity

For \(q=u/v\), the numerator has signed excess \(va(qs_i-s_{i+1})\) before taking the positive part, and the denominator has the opposite excess.
The last occupied index gives positive numerator degree.
No diagonal pair survives on opposite sides.
The degree and integral bounds multiply to \((u+2v)\max(u,v)a^2dDh\), giving (3) after division by \(v^2a^2d\).
The fixed finite support of the two shifted lists justifies continuity for every real \(q>0\).

Additivity of total measure gives \(h\ge1\) and \(s_{j+L}\le h2^{-L}\le1/4\).
The forward weighted telescope thus leaves at least \(1/2-1/4\).
The earlier signed sum is \(js_j-\sum_{i<j}s_i+(1-q)\sum_{i<j}(i+1)s_i\).
All \(r_{il}\) are nonnegative because the distinct minima have nonzero integer resultants.
On the rectangle \(i<j\le l\), (7) gives \(r_{il}\ge(i+1)\log 2\), so the forward lower bound \(1/4\) and \(q+2\le3\) give the factor \(12/\log 2\).
Since \(1-q\ge1/(2L)\), \(L=O(\log(2h))\) and \(D\le Dh\), the first estimate in (4) follows.

Omission of \(P_i\) gives a nonzero integral cofactor resultant and forces \((i+1)\log 2\le h+Dm(P_i)\le h+D\).
This use of the root product needs no reciprocity.
Under the strict threshold at least \(\lfloor j/2\rfloor\) upper indices each contribute at least \(j/(2a)\) to the weighted sum for \(j\ge2\), and the threshold is impossible at \(j=1\).
This proves the second estimate, also giving the priced form by \(Dh\le b^2/\lambda\) and \(h\le b\).
For fixed \(K\) the threshold eventually holds under the cost hypothesis of (5), and dividing the weighted bound by \(j/2\) gives the upper sum while \(Dh\le K^2j\) gives the exponent bound.
The infimum permits arbitrarily large exponents.

### The tests at two and squarefree equality

Reduction of the resultant with monic \(Q=F(X^2)\) gives the square of the odd cofactor resultant modulo two, even if the degree of \(H\) drops on reduction.
The square map sends the full \(F\)-list bijectively to the next list, giving the absolute resultant in (10).
The upper cost is \(2d\log\ell(G)+(\deg G)m(F)\le2ad(h+D)\).
For \(j\ge1\) the predecessor \(P=P_{j-1}\) satisfies \(v_2(\operatorname{Res}(P,F))\ge jd\) by (7) and \(m(P)=m(F)/2<1\).
Oddness excludes \(P\) from \(H\), so the predecessor argument of v242 gives \(C_2\ge j\log2\) without a record assumption.

The competitor \(Q\) has degree \(2d\), measure \(m(F)\) and no common root with \(F\).
Consequently the simultaneous test in v242 implies the required ordinary resultant bound, with its score and zero prefix imposed as stated.
This comparison uses no existence assertion outside the hypotheses of v242.
An expanding irreducible \(Z\) cannot share an algebraic unit root with \(Q\), since the product of the moduli of all conjugates of a unit is one.
Evaluation of the modular divisibility gives the lower bound truncated at \(e\) for each child.
Subadditivity followed by (8) gives at least \(\min(e,tW(x))\) for each pair, including \(t=0\).
The upper cost is at most \(8w\le64de\log2/B\), proving (11) upon division by \(de\log2\).
The strict condition \(\eta B>64\) excludes saturation at \(T\), as required for the bound on \(t/e\).

With squarefree reduction each matching difference in (12) has valuation exactly the earlier depth.
At two the first squaring reaches depth at least two, after which the linear term in \(2u+u^2\) is uniquely smallest.
As a boundary check, the two positive reciprocal roots of \(X^2-5X+1\) stay distinct under powering and reduce to the two elements of order three.
For either root \(x\), the identity \(x^3=24x-5\) gives \(v_2(x^3-1)=1\) and \(v_2(x^3+1)=2\), hence depths one and three at the first two levels since cubing preserves distance to the matched lift.
For a proper preimage the unique matching \(F\)-root has strictly greater depth, so \(v_p(F(y))=W(y)=\tau(y)\).
The weights then add exactly, and nondecreasing exponents make every proper child multiplicity at most its parent's.
All roots of the product belong to the tree, leaving exactly \(F^a\) in the numerator and only proper preimages in the monic denominator.
This makes both the telescope and the final valuation exact.

### Arbitrary finite quotients

For (13) cancellation subtracts \(m(C_{\mathbf c})\) from a mean bounded above by \(L_{\mathbf c}\log\ell(G)\).
The reduced rows are coprime and monic, and positive degree sum suffices even with a constant row.
For the example the distinct valuations \(1/(M2^r)\) keep every \(Q_r\) on its original side, proving \(N_{\mathbf c}\ge MT>0\).
Their differences with unit roots have valuation zero, and for \(r>s\) each evaluation at a root of \(Q_s\) has valuation one, accounting for \(M2^s\) in (15).

Assigning each surviving root occurrence to a distinct available copy at that root counts every resultant pair once.
With \(r\ge s\) and \(i-r\ne k-s\), powering the list at index \(s\) gives every root of \(P_{k+r-s}\) exactly \(2^s\) times.
The two minima are distinct and the smaller index is at most \(J\le2j\), so (12) gives (16) with a constant depending only on \(K\).
All pair valuations are nonnegative, so the estimate holds for any selected subset.

For equal differences of indices the smaller list is contained in the larger one.
Every other copy meeting \(\mathcal D_y\) has the same index difference and dilation index at least \(r_0\).
Its multiplicity is constant throughout that fiber by simplicity and constancy of the powered argument.
Thus survival of \(y\) on the smaller side excludes the whole fiber on the other side, regardless of the other cancellations.
The two derivative products omit the same point \(y\), and squarefree reduction makes the derivative of \(P_i\) a unit at the powered root.
Their valuation difference \(r-r_0=\min(r,i)\) bounds all surviving contributions for that \(y\), including \(r_0=0\).
There are at most \(2^sd\) such points in the smaller copy, removing any dependence on the larger dilation beyond (17).

The \(j+J\le3j\) copies per dilate and \(2^{\min(r,s)}\le2^s\) give the factor \(dj^3ST\) up to a constant depending only on \(K\), including the \(Q\)-pairs since \(M\le j^2d+1\).
The nonunit roots of \(X^M+2\) leave the exact multiplicity \(j\).
The ceiling in \(M\) gives \(D\asymp\rho\), and \(2^{J-j}<2j\) gives \(m(G)=O(j)\).
The gcd contributes at most \(m(G)/j\) after normalization.
The valuation contributes \(O_K(dj^2/M)\) by \(S\le2L_{\mathbf c}\), which gives the upper estimate since \(1\le\rho\le j\).
The two adjacent dilates give the reverse bound \(E\log2/(3D)\gg j/\rho\).
Extra identical copies give the stated weighted average, with only the measure comparison left for complete cancellation.
Finally the reverse triangle inequality remains valid for overlapping coefficient supports, and (1) on \(A\) gives \(h\ge(j+1)\log2/9\).
This separates the bound in (13) from the actual lower cost when \(\rho\) grows, without constraining methods that remove the extra factor or use other primes.

### Source coverage and limits

I found the recorded sources adequate for the uses below.
I checked the cited source units and their inspection limits without re-auditing the original publications or their foundational references.
The circle formula uses probability arclength and total logarithmic measure, with powers of \(X\) removable and the boundary case covered by Hayman's centered formula despite the electronic display issue.
The resultant formula retains leading coefficients and multiplicities and applies over the local field by the same polynomial identity.
The unramified ring supplies the representatives, while the decomposition group statement supplies the lift for the possibly ramified splitting field.

I rechecked the analytic inequality of C345 v366 directly.
The exterior-root factor of the strictly positive Laurent polynomial has no zero on a disk centered at zero of radius greater than one, so its analytic \(k\)-th root \(w\) normalizes both rows to boundary modulus at most one.
Truncated multiplication by \(1/w\) has determinant \(w(0)^{-N}\), and Parseval and Hadamard bound the resulting determinant in modulus by one.
By the mean value property, \(\log|w(0)|\) differs from the mean logarithmic maximum by at most \(\log2/(2k)\), giving the exact degree coefficient as \(k\) tends to infinity.
The earlier C231 composition formula concerns substitutions in a common polynomial and has a self-reviewed finding.
I checked the mixed calculation here by the actual root lists.
The strategy reference is provenance only.
The estimates leave the universal divergence question on shrinking strict records unresolved and establish neither alternative for unrestricted total logarithmic measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive gap or arbitrarily small positive total measures and the separate review obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the question on powers and factors of a short multiple. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials with leading coefficient and multiplicities, without degree normalization or a restricted class. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v252.md#origin) | Mathematical comparisons with prior arguments and the limited aim of the example. |
| [Finding](#finding) | [Theorems and definitions](../../claims/Yin_C_G0147_v252.md#statement) | Degree preservation, unit and price hypotheses, depths, all constants and quantifiers in (1)–(5) and the uniform divergence implication. |
| [Finding](#finding) | [Local depths](../../claims/Yin_C_G0147_v252.md#proof) | Frobenius transport, initial depth, iteration, truncation, fiber mass and (6)–(7). |
| [Finding](#finding) | [Preimages](../../claims/Yin_C_G0147_v252.md#branches) | Disjoint levels, all branches in (8)–(9), integral cancellation, resultant and price infima in (1). |
| [Finding](#finding) | [Unequal powers](../../claims/Yin_C_G0147_v252.md#multiplicities) | Rational and real parameters, both telescopes, upper half, exponent and priced bounds including the small indices. |
| [Finding](#finding) | [Cofactors and remainders](../../claims/Yin_C_G0147_v252.md#remainders) | Oddness, squaring, predecessor, simultaneous test, truncation, constants and unsaturated implication in (10)–(11). |
| [Finding](#finding) | [Squarefree case](../../claims/Yin_C_G0147_v252.md#squarefree) | Exact (12), first dyadic step and equality in the valuation bound of (1) for nondecreasing exponents. |
| [Finding](#finding) | [Quotients and proposition](../../claims/Yin_C_G0147_v252.md#quotients) | General monic rows in (13), example hypotheses, ceiling parameters and uniform assertions in (14). |
| [Finding](#finding) | [Root pairs](../../claims/Yin_C_G0147_v252.md#nested) | Nonunit factors, occurrence assignment, disjoint and nested cases, signed fiber multiplicities and derivative subtraction in (15)–(17). |
| [Finding](#finding) | [Summation and limits](../../claims/Yin_C_G0147_v252.md#limits) | All finite sequences, gcd cost, both bounds on the supremum, common copies, actual coefficient lower bound and excluded conclusions. |
| [Finding](#finding) | [C147 v229 prices](../../claims/Yin_C_G0147_v229.md#statement) | Definition (1) only, including nonexact exponents and all positive degree prices. |
| [Finding](#finding) | [C147 v229 records](../../claims/Yin_C_G0147_v229.md#records) | Conditional first entry and record terminology only, with no existence premise. |
| [Finding](#finding) | [C147 v225](../../claims/Yin_C_G0147_v225.md#proof) | Positivity, primitive cancellation, forward degree accounting and comparison with the resultant bound of (9). |
| [Finding](#finding) | [C147 v230](../../claims/Yin_C_G0147_v230.md#multiplicities) | Comparison with two signed sums using irreducible backward levels in a different family only. |
| [Finding](#finding) | [C147 v246 multiplicities](../../claims/Yin_C_G0147_v246.md#multiplicity) | Earlier exclusion inequalities as context for the new weighted sum. |
| [Finding](#finding) | [C147 v246 predecessor test](../../claims/Yin_C_G0147_v246.md#tower) | Zero multiplicity case of (6), checked directly here without importing the reciprocal family. |
| [Finding](#finding) | [C901 v260](../../claims/Yin_C_G0901_v260.md#discriminant) | Initial individual depth bound, independently derived by translation in v252. |
| [Finding](#finding) | [C147 v121](../../claims/Yin_C_G0147_v121.md#local) | Dyadic recursion and common residue count, with the general prime calculation checked locally. |
| [Finding](#finding) | [C345 v366 inequality](../../claims/Yin_C_G0345_v366.md#statement) | Equation (1) for coprime complex rows with positive degree sum, including one constant, used in (1), (3) and (13). |
| [Finding](#finding) | [C345 v366 factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity, reciprocal conjugate pairing and analytic root, including the constant case. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncated columns, determinant exponent, norm and vanishing logarithmic error. |
| [Finding](#finding) | [C147 v242 prices](../../claims/Yin_C_G0147_v242.md#statement) | Reciprocal input and normalization of the unrestricted maximum and restricted sum. |
| [Finding](#finding) | [C147 v242 prefix](../../claims/Yin_C_G0147_v242.md#depth) | Expanding irreducible tests, score and meaning of divisibility by a power of \(F\) modulo \(2^e\). |
| [Finding](#finding) | [C147 v242 competitors](../../claims/Yin_C_G0147_v242.md#competitors) | The \(B/8\) score and (6) at \(Q\), with the stronger degree hypothesis retained for the source theorem. |
| [Finding](#finding) | [C147 v242 tower](../../claims/Yin_C_G0147_v242.md#tower) | The predecessor proof of \(C_2\ge j\log2\) with degree and measure supplied by the present hypotheses. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Composition identity (9) as comparison only, with unequal minima and the multiplicity in (16) verified directly. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total one-variable circle formula only, excluding the disputed height normalization. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, Section 1.2, proof and centered (1.2) for integrable boundary zeros after removing monomials. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Version 1, Section 2 conventions with the root product normalization made explicit in the unit, without any gap theorem. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | Section 1, page 246, finite unramified coefficient rings and canonical prime-to-\(p\) representatives, including odd order at two. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Tags 09EC and 09ED in the October 2026 snapshots for decomposition groups and residue surjectivity, without a recursive proof audit. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Page 322, Kronecker criterion for the nonzero irreducible case via v225, with local bounded-coefficient proof. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Author survey, Section 1, page 2, scalar Fejér–Riesz attribution in v366 only, with the strict case proved there. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 prices and the conditional record application. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the v225 tower and cancellation comparison. |
| [Finding](#finding) | [R2047](Yin_R_G2047_v1.md#finding) | Independent coverage of the special backward levels and cancellation in v230. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent coverage of the v246 preceding-level inequalities, including omission. |
| [Finding](#finding) | [R562 v1373](Yin_R_G0562_v1373.md#finding) | Independent check of the geometric multiplicity bound on local depth in C901 v260. |
| [Finding](#finding) | [R1374](Yin_R_G1374_v1.md#finding) | Independent check of the dyadic recursion and matching counts in v121. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent scope for v366 (1), the boundary factor and the exact Sylvester coefficient. |
| [Finding](#finding) | [R2061](Yin_R_G2061_v1.md#finding) | Independent scope for v242 prices, prefix, simultaneous competitor inequality and dyadic comparison. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 v1 including its composition formula, with no attributed independent coverage of (16). |
