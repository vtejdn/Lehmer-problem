---
author: Yin
---

# Independent review of rational reduction over a finite extension

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T12:45 UTC I found the full statement and proof of [C978 v4](../../claims/Yin_C_G0978_v4.md#statement) valid at SHA-256 `90915D8E6E428850CA2607B5F8EC33209527ECC4FBD03113390321B7E2ACF850`.
Sheng Yin is the record author.
I worked in a separate Codex context outside the development of the proof.
I received the fixed candidate and review instructions without development discussion, author defenses or prior verdicts.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting assessments, earlier reviews and source records.

The exact agreement conclusion holds at every sufficiently late index of infinite order.
From any infinite subsequence of finite orders one obtains a further subsequence with the two fixed presentations.
The eventual initial terms and one-variable conclusions for the reduced triple refer to this further subsequence.
The absolute bound counts the two supports in \(\Gamma\) before cancellation and is independent of the extension degree.
Every complex specialization in the conclusion has nonzero discriminant as in C978 v2, even though \(Z\) may vanish there.

### Comparing and lifting the coefficients

The trace denominator in C978 v2 makes evaluation a ring homomorphism on \(A\) and gives continuous complex evaluations on the indicated domain.
The characteristic equation gives integral actual values.
The norm of a fixed nonzero element lies in \(R\setminus\{0\}\), where reflection gives eventual nonvanishing.
This works for any fixed finite list, in particular \(a,b,c,Z\).
An embedding of the number field at one index extends along a countable algebraic tower by choosing successive roots.
Its restriction to \(E\), composition with \(\eta_i\) and image of \(u_i\) give an allowed triple with nonzero image of \(Z\).
These evaluations with trivial character on \(\Gamma\) act on every Taylor coefficient, since finite fibers and the constant one of \(Q\) make each coefficient a finite integral calculation.

The two linear identities make the second discrepancy equal to \(-b_i/c_i\) times the first.
At infinite order the Taylor identities persist at every embedding.
After division by the common factor of constant one, a root shared by two entries would be shared by all three.
Holomorphy thus excludes a denominator root in the disk and the omissions exclude nonzero interior roots of both numerators.
The initial coefficients remain one, giving zero logarithmic means by Jensen after monomial removal.

Testing any fixed exponent of \(H\) gives \(r_i=O(N_i)\).
At finite order, eventually \(J_i>2r_i\) and \(j_i=\lfloor J_i/2\rfloor\) satisfies \(j_i/N_i\to\infty\).
The rows have rank two since the first minor has order \(J_i\).
Their cross product is proportional to \((a_i,-b_i,-c_i)\), so all three minors have order \(J_i\) with nonzero algebraic integer leading coefficients.
Adjoining these coefficients and the scalars to the input field preserves \(M_i\) by equal embedding multiplicities.
The comparison in C978 v3 applies to the resulting finite family of analytic rows.
After removing the common monomials, the paired functions have unit constants and each difference has order greater than \(J_i/2\).
The disk estimates apply after dilation at each embedding, with average row zero cost at most \(M_i\).
For each leading coefficient its mean log modulus is nonnegative by the norm.
This supplies the averaged Jensen estimate for the common zeros and bounds each negative logarithmic part once the positive part is controlled.
Summing the three bounds permits the minimizing pair to vary with the embedding in the row estimate.
These are the only arithmetic uses of the second row, so later Taylor coefficients need no common number field.

At depth \(1/j_i\) the extra logarithmic term vanishes and the second row contains one.
The pair \(A_i,B_i\) therefore has bounded average height there with an absolute bound for late \(i\).
All finite-place maxima are one, and \(n=j_i+1\) costs exactly one in the dilation term of C975 v3.
Its normalized congruence transfers to the formal pair through \(j_i<J_i\) by the unit constants of \(A_i,Q_i\).

Stabilizing the position tests retains the denominator's constant term at zero, and separation makes the exponent of each retained position unique.
For fixed \(w\), nonnegative multiplier positions require \(e_i(v)\le e_i(w)=O_w(N_i)\) for any contributor \(v\).
The support hypothesis at this scale leaves a fixed finite set of candidates, even for infinite supports.
Testing each position against \(e_i(w-v)\) therefore recovers precisely the equation at \(w\), with no contributions for a negative index.
The actual retained coefficients solve each fixed finite subsystem eventually.
Vanishing minors remain zero, and a nonzero minor of each positive rank in \(A\) stays nonzero eventually.
The two ranks therefore agree over \(L\), giving consistency.
A finite basis of augmented rows suffices for all equations.
Since \(R[u]\subseteq A\subseteq L=F(u)\), clearing denominators in \(A\) preserves the support bound.
The prescribed constant makes \(Q_*\ne0\), and multiplication by \(H\) in the graded Laurent series domain forces \(P_*\ne0\).
In rank zero the original sums are all one and the reduced triple of ones suffices.

### The two norm calculations

In positive rank, cancellation over \(L[\Gamma]\) and a fixed minimizing denominator term give the normalized pair along the further subsequence.
For each sufficiently late grading the splitting \(\Gamma=\Lambda\oplus\mathbb Z w\) puts the original quotients in \(A[\Lambda][[x]]\).
Cancellation in \(L[\Lambda]((x))\) and the two linear relations give both product identities with \(T'=(aQ'-bP')/c\).
They give the required first monomials, including when \(r_i=0\).
A common factor of positive degree over \(\operatorname{Frac}(L[\Lambda])\) would give a primitive common divisor over \(L[\Lambda]\) by Gauss's lemma.
It survives inversion of \(x\) because \(Q'(0)=1\).
Thus Bézout applies over the fraction field, and clearing denominators gives \(D_0\ne0\) in \(A[\Lambda]\) and \(S=U+Vf\) with integral coefficients.

The \(s\) embeddings over \(F\) need no normality of \(L/F\).
Their product is invariant in a splitting field, coefficient by coefficient, since each series coefficient uses only finite sums and products.
For \(S,D_0\) every resulting scalar is integral over \(R\) and belongs to \(F\), hence belongs to \(R\) by normality.
The product of the images of \(D_0\) is nonzero in the Laurent domain.
This verifies (1) without assuming integrality of \(Q'\).

Only the two finite norm polynomials \(N(Q'),N(D_0)\) determine the choice of \(K,\Delta_0\).
The constant one of \(N(Q')\) puts every coefficient of \(N(S)\) in \(\operatorname{Frac}(K[W])\) by recursion, with \(W=\Delta_0\oplus\Lambda\).
Multiplying by a denominator in \(K[W]\) is injective on each coset component and then on each scalar basis component over \(K\).
Thus intersection with \(R[\Lambda]\) gives \(\mathcal O_K[W]\) even for a nonsaturated subgroup.
Taking the product over \(K/\mathbb Q\) now gives the integral series and nonzero constant required for descent in the factorial ring \(\mathbb Z[W]\).
Any irreducible dividing the constant of the primitive cleared polynomial leaves it nonzero of positive order modulo that prime.
Its product with the series can be constant only if the constant and series both vanish modulo the prime.
Iteration would force unbounded divisibility of a fixed nonzero constant.
The primitive factor argument over \(K[W]\) and the separating substitution of C978 v3 then recover \(N(Q')\) over \(\mathcal O_K[W]\).

A single late \(e_j\) separates every relative conjugate of \(Q'\) because embeddings preserve its support.
All these factors have constant one and positive remaining degrees after substitution.
Their product belongs to \(R[z]\), and reversal gives a monic polynomial over \(R\).
Reversing the chosen factor expresses its coefficients by symmetric functions of a sublist of integral roots, including the empty list for the constant factor.
Separation recovers each original scalar in \(L\), hence in \(A\).
The two product identities with the integral series give \(P',T'\in A[\Gamma]\) as well.

### Exceptional specializations

For each fixed late grading a nonzero coefficient of \(D_0\) and \(Z\) survive almost surely.
The resulting nonzero Laurent polynomial \(D_0\) vanishes on a null set of kernel characters by logarithmic integrability, including the trivial kernel case.
At each good pair the evaluated Bézout identity excludes common roots.
The Taylor identities hold on the disk by holomorphy with \(\rho(w)=1\).
Taking a \(d\)-th root of a punctured disk zero of \(Q'\) would produce a common root, and the two omissions exclude such zeros of \(P',T'\).

Full support in both variables gives a dense set of good pairs.
Every first coefficient in \(x\) has modulus one at all allowed pairs.
A nonzero interior root at an exceptional pair would persist by strict Rouché comparison on a small circle in the punctured disk, contradicting density.
Jensen after removing the initial monomial allows boundary zeros and gives zero mean for every kernel phase.
Logarithmic integrability permits integration over the kernel torus, and \(x=\rho(w)z^d\) preserves probability arclength in the mean.
This proves both conclusions for all phases, including actual evaluations at every embedding.

### Evidence and limits

I checked the selected decisions for the inputs below.
The texts before assessment with one final LF in C978 v1, v2 and v3, C972 v2 and C975 v3 match the digests in R2662, R2663, R2664, R2634 and R2645 respectively.
The cyclotomic input left conditional in R2663 has since been accepted at that text.
I used those reviews for the unchanged inputs and checked the interfaces and changes here.
I found no unresolved source issue at these uses.
I accepted the recorded source inspections at the scopes below without reopening the publications or rechecking their original proofs.
I did not re-audit the full ancestry of each input, derive the assumed agreement or omissions from small measure, or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C978 v4 statement](../../claims/Yin_C_G0978_v4.md#statement) | All inherited and modified hypotheses, both order cases, subsequences, support bound, identities, initial terms and measures. |
| [Finding](#finding) | [C978 v4 positions](../../claims/Yin_C_G0978_v4.md#positions) | Embeddings, integral leading coefficients, absolute estimates, congruences, lifting and clearing denominators. |
| [Finding](#finding) | [C978 v4 relative norm](../../claims/Yin_C_G0978_v4.md#relative) | Grading, cancellation, Bézout, (1), intersection, both products, prime descent and recovery of all integral coefficients. |
| [Finding](#finding) | [C978 v4 measure](../../claims/Yin_C_G0978_v4.md#measure) | Almost sure nonvanishing, all allowed phases, disk zeros, integration and actual embeddings. |
| [Finding](#finding) | [C978 v2 statement](../../claims/Yin_C_G0978_v2.md#statement) | Coefficient data, discriminant, actual and complex evaluations and probability. |
| [Finding](#finding) | [C978 v2 integral](../../claims/Yin_C_G0978_v2.md#integral) | Normality of the base ring, closure under integral operations and Laurent coefficients. |
| [Finding](#finding) | [C978 v2 evaluation](../../claims/Yin_C_G0978_v2.md#evaluation) | Trace denominator, integrality, nonvanishing, continuity and full support. |
| [Finding](#finding) | [C978 v3 statement](../../claims/Yin_C_G0978_v3.md#statement) | Quantifiers, grading and scale assumptions, order, omissions, normalization, support and measures. |
| [Finding](#finding) | [C978 v3 comparison](../../claims/Yin_C_G0978_v3.md#comparison) | Infinite agreement and finite family of embeddings, minors, heights and (4). |
| [Finding](#finding) | [C978 v3 lifting](../../claims/Yin_C_G0978_v3.md#lifting) | Position selection, (5), ranks over the fraction field and nonvanishing. |
| [Finding](#finding) | [C978 v3 grading](../../claims/Yin_C_G0978_v3.md#grading) | Normalization, (6), Laurent coprimality, Bézout and intersection (7). |
| [Finding](#finding) | [C978 v3 norm](../../claims/Yin_C_G0978_v3.md#norm) | Cyclotomic product, primitive polynomial, all primes, separating substitution and reversal. |
| [Finding](#finding) | [C978 v3 measure](../../claims/Yin_C_G0978_v3.md#measure) | Holomorphic identities, omissions, root persistence and circle means. |
| [Finding](#finding) | [C944 v15 embeddings](../../claims/Yin_C_G0944_v15.md#valuation) | Choice of roots in characteristic zero, equal multiplicities and norm. |
| [Finding](#finding) | [C975 v3 statement](../../claims/Yin_C_G0975_v3.md#statement) | Arbitrary number field, finite maxima, depth, contact, normalization and degree-independent support bound. |
| [Finding](#finding) | [C975 v3 pivots](../../claims/Yin_C_G0975_v3.md#pivots) | Dilation cost and field-independent determinant estimate. |
| [Finding](#finding) | [C975 v3 relation](../../claims/Yin_C_G0975_v3.md#relation) | Truncation, normalization at zero and count of positions. |
| [Finding](#finding) | [C345 v1026 logarithm](../../claims/Yin_C_G0345_v1026.md#least) | Integrability and the null zero set of a nonzero Laurent polynomial. |
| [Finding](#finding) | [C917 v20 means](../../claims/Yin_C_G0917_v20.md#determinant) | Radius, probability arclength and Jensen weights. |
| [Finding](#finding) | [C972 v2 statement](../../claims/Yin_C_G0972_v2.md#statement) | Absolute estimate (1) and the hypothesis of a common number field for the comparison series addressed in C978 v3. |
| [Finding](#finding) | [C972 v2 cross products](../../claims/Yin_C_G0972_v2.md#cross) | Dilation, leading coefficients and strict contraction in the averaged estimate. |
| [Finding](#finding) | [C972 v2 rows](../../claims/Yin_C_G0972_v2.md#rows) | Control of negative logarithms and the choice of pair at each embedding. |
| [Finding](#finding) | [C978 v1 orbits](../../claims/Yin_C_G0978_v1.md#orbits) | Diverging orders and joint phase law for finite tests. |
| [Finding](#finding) | [C978 v1 reflection](../../claims/Yin_C_G0978_v1.md#reflection) | Eventual nonvanishing for each fixed nonzero sum. |
| [Finding](#finding) | [C345 v1033 lifting](../../claims/Yin_C_G0345_v1033.md#lifting) | Diagonal position tests compared with stabilization of coefficients. |
| [Finding](#finding) | [C345 v1033 reduction](../../claims/Yin_C_G0345_v1033.md#reduction) | Repeated division of the constant and series with the polynomial fixed. |
| [Finding](#finding) | [C972 v4 grading](../../claims/Yin_C_G0972_v4.md#grading) | Choice of a minimizing term and grading after cancellation. |
| [Finding](#finding) | [C972 v4 norm](../../claims/Yin_C_G0972_v4.md#norm) | Comparison with the number field product and reversal of specialized factors. |
| [Finding](#finding) | [C972 v4 measure](../../claims/Yin_C_G0972_v4.md#measure) | Bézout exclusion and extension across exceptional phases. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.1 and IV.6.5 for the kernel and finitely generated torsion-free subgroups. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | III.6.11 for contents in factorial rings. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial example, III.3.9 and III.3.11 for Bézout over a field. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, (1.2) with monomials removed and circle zeros allowed. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality on a disk avoiding zero. |
| [Finding](#finding) | [R2662](Yin_R_G2662_v1.md#finding) | Independent evidence for joint phases and reflection used by C978 v2. |
| [Finding](#finding) | [R2663](Yin_R_G2663_v1.md#finding) | Independent evidence for normality and evaluation in C978 v2 with the cyclotomic premise checked above. |
| [Finding](#finding) | [R2664](Yin_R_G2664_v1.md#finding) | Independent evidence for both order cases, lifting, descent and exceptional phases in C978 v3. |
| [Finding](#finding) | [R2634](Yin_R_G2634_v1.md#finding) | Independent evidence for the unchanged analytic comparison in C972 v2. |
| [Finding](#finding) | [R2645](Yin_R_G2645_v1.md#finding) | Independent evidence for the uniform Taylor bound in C975 v3. |
