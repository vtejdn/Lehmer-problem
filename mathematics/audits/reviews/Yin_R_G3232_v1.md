---
author: Yin
---

# Denominators of quadratic quotients over a prescribed field

## Finding

At 2027-01-01T08:28 UTC I found no mathematical gap in the full statement and proof of [C1022 v13](../../claims/Yin_C_G1022_v13.md#statement), including (1) through (9) and the two examples.
For each finite extension the simultaneous congruences in (9) describe exactly the additive group modulo \(\mathfrak D S\).
The ideal it generates determines the attained minimum when the field may vary.
This finding concerns the intermediate Claim alone and gives no Task verdict.

Sheng Yin is the human record author.
I worked as a separately assigned Codex reviewer in a fresh isolated context with no role in developing the proof.
I checked the entire working candidate with SHA-256 `C16CC7C3C1CEA5AAB5A24219BE78BEAFDB4A3E0F0995E1873BF11F62533DE5B4`.
The digest identifies v13 alone.
I received the objective, the requested checks, the input limits and notice of a spacing change in v10.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with decisions, selectors and earlier reviews withheld.
I then checked the applicable input decisions, local source evidence and the earlier findings at the interfaces used here.
I received no proof development discussion or author defense.

### Integral forms and the trace test

Homogenization at \(C=(1,c)^{\mathsf T}\) preserves the two values and the original partial derivatives.
The last coordinates of \((U-yV)C\) vanish by the gradient condition in (1), and its pairing with \(C\) is \(2(A(c)-yB(c))=0\).
The first coordinate therefore vanishes too.
Conversely the two even diagonals make the half quadratic forms integral, and (5) gives both values and the gradients at \(C\).
This direction permits an arbitrary column, which matters when scaling it by an integral scalar.
Block sums, simultaneous negation and zero matrices give the additive group, with zero used only for the group convention.
No rank assumption enters either implication.

For \(L=K\), distinct embeddings separate \(y\).
Moving \(U\) across the pairing and using (5) in both columns kills each mixed \(V\)-pairing, and hence each mixed \(U\)-pairing.
For \(z=2b\), the same expansion with one trace column gives \(C^{\mathsf T}VC_t=zt\) at the identity embedding.
Since \(C_t\) has integer entries by trace duality, this proves \(zR^\vee\subseteq R\), the different condition of the tensor argument in v11.
Using two copies of \(C_t\) leaves the traces of \(zt^2\) and \(zyt^2\), both even by the diagonal condition.

For sufficiency, \(zt_i^*\) and \(zyt_i^*\) belong to \(R\).
Pairing with \(t_j^*\) gives exactly their integral coordinates, giving the asserted rows of the two symmetric matrices.
The tests in (2) with \(t=t_i^*\) give even diagonal entries.
If \(W,W_*\) list the embeddings of the basis and its dual, then \(W^{\mathsf T}W_*=I\), hence \(W_*W^{\mathsf T}=I\).
The identity embedding gives \(\sum_i t_i^*t_i=1\).
Thus \(UT=yVT\) and \(T^{\mathsf T}VT=z\), proving (2).
This argument also proves \(z/2\in R\) from the tests on \(z\in\mathfrak D\) alone, since the half form is integral.
It includes degree one and \(y=0\).

### The extension in the group formula

The decomposition in v11 uses invertible fractional ideals.
For a summand \(J\), writing \(1=\sum_k a_k u_k\) with \(a_k\in J\) and \(u_k\in J^{-1}\) gives the integral coordinates \(u_k j\) for \(j\in J\).
The resulting maps on \(S\) are \(R\)-linear, so each column \(C_\ell\) satisfies the same equation with \(y\) even if \(S\) has no free basis over \(R\).
Expanding the half form gives the diagonal contributions \(s_\ell^2 b_\ell\) and each mixed contribution once.
For two columns the bilinear gradients are the matrix products on the opposite columns, and the value identity follows by pairing.
Bilinear divisibility therefore puts the full mixed pairing in \(\mathfrak D\), including the trivial zero case.
In reverse, the bilinear realization at \((bT^*,T)\) supplies every nonzero \(b\in\mathfrak D S\), and sums and square scalings supply the remaining terms of (3).
This proves equality over the given field without dividing by the extension degree or replacing \(\mathfrak D S\) by the absolute different of \(L\).

### Local reduction and parity

The inclusion \(\mathfrak D(R^\vee)^2\subseteq R^\vee\) makes both trace tests invariant under the stated changes of representatives.
The inverse trace matrix gives the completed trace dual and multiplication splits into blocks.
Consequently the trace is a sum, and reduction of the full lattices modulo two allows testing \(t\) in each factor separately and lifting arbitrary simultaneous classes of \(z\).
The integrality of \(z/2\) proved above applies to every such lift satisfying the tests.
At odd primes the full local different divides \(b\), and the bilinear construction already supplies the global ideal \(\mathfrak D\).

The local argument of v8 uses only the completed number field in its basis and trace calculation.
The unramified basis has unit trace determinant, and distinct valuations modulo \(e\) give the integral power basis over \(R_0\).
Interpolation extracts the top coefficient of \(h\) from \(\operatorname{Tr}_{M/M_0}(h/g'(\pi))\).
The relative dual is also the absolute dual by self-duality of \(R_0\).
Thus \(zt^2=vu^2/g'(\pi)\), and the second test inserts just the multiplier \(y\).
Reduction gives (6) in \(k[T]/(T^e)\) since \(g\) reduces to \(T^e\).
For \(\bar u=aT^j\) with \(0\le 2j\le e-1\), the coefficient at \(e-1-2j\) pairs with every \(a^2\in k\).
Surjectivity of squaring and nondegeneracy of the field trace force each such coefficient to vanish, even when the trace of one is zero.
Additivity of squaring proves sufficiency for every \(\bar u\).

The unramified coefficients have zero differential and the relation on \(d\pi\) is \(g'(\pi)d\pi=0\).
Differentiating a representative modulo \(g'(\pi)\) gives the inverse description of this cyclic module.
Hence \(\operatorname{ord}_w\mathfrak a=(\delta-\operatorname{ord}_w q'(\pi))_+\) at every prime, with value zero for \(q'(\pi)=0\).
This also gives \(\mathfrak D\subseteq\mathfrak a\).
At two it yields \(r=\min(e,\delta,\operatorname{ord}_w q'(\pi))\).

The first test leaves only powers of parity \(e\) in \(\bar v\).
The even part of \(\bar y\) preserves it, so the product of the odd part with \(\bar v\) must vanish.
If the first odd term of \(\bar y\) has degree \(\ell\), that part is \(T^\ell\) times a unit.
Divisibility by \(T^{e-\ell}\) and the parity restriction put the first possible index at \(e-\ell+1\).
The derivative has exact order \(\ell-1<e\) by reduction modulo two, and \(\delta\ge e-1\) gives \(r=\ell-1\).
In particular \(\ell=1\) leaves only zero.
With no odd term the derivative has order at least \(e\).
The leading term of \(g'\) has order \(e-1\) for odd \(e\) and at least \(2e-1\) for even \(e\), while the lower terms have order at least \(e\).
This gives \(r=e-1\) or \(e\), respectively, including \(r=0\) for \(e=1\).
In every case (7) has exactly \(r/2\) free coefficients.

Multiplication by \(2/g'(\pi)\) sends the modulus \(\mathfrak D\mathcal O_M\) to \(2\mathcal O_M\) and \(\lambda_w\) to \(\pi^{e-r}\).
Every permitted coefficient in (7) has a square root in \(k\), proving both directions of (8).
The order of \(\lambda_w\) is \(\delta-r=\max(\delta-e,\operatorname{ord}_w\mathfrak a)\), which is the exponent of \(H\) and is nonnegative even for \(r=e\).

### Simultaneous classes and indices

At \(W\) the exponent difference is \(m=e'r\) and \(2\lambda_w\in\mathfrak D S_W\) since \(m\le e'e_w\).
Consequently \(\lambda_w(u^2+v^2)\equiv\lambda_w(u+v)^2\bmod\mathfrak D S_W\).
The additive formula already proved in (3) and the base classes (8) therefore give the upper inclusion in (9).
For the reverse inclusion choose the residue \(T^{e-r}\) at every dyadic base place in (7), with zero when \(r=0\).
One global lift \(z\in\mathfrak D\) gives \(b_0=z/2\in\mathcal B_K\) with precisely the required residues \(\lambda_w\).
For each \(W\) with \(m>0\), it suffices to prescribe \(s\equiv u_W\bmod\mathfrak P_W^m\) because multiplication by \(\lambda_w\) takes this modulus to \(\mathfrak D S_W\).
Completion preserves these quotients, and the Chinese remainder theorem supplies one \(s\in S\) even for several places over the same \(w\).
Then \(s^2b_0\) realizes all chosen classes at once.
The components with \(m=0\) give zero quotients, and adding \(\mathfrak D S\) supplies every representative.

The choice \(u=1\) realizes the exponent of \(H S_W\) wherever \(m>0\), and the extended different supplies it elsewhere.
This proves \(\mathcal B_L S=HS\).
Under multiplication by \(\lambda_w\) the local additive quotient is identified with \(S_W/\mathfrak P_W^m\).
This ring is killed by two, and \(u^2=0\) there exactly for valuations at least \(m/2\).
The successive quotients have size \(2^{f_w f'}\), so the image has size \(2^{f_w f'm/2}\), including size one at \(m=0\).
Multiplication over all \(W\) and \(\sum_{W\mid w}e'f'=n\) give the two indices in (3).
For \(H\ne\mathfrak D\) the larger index is strictly greater than its square root, so for each prescribed \(L\) there is a nonzero element of \(HS\) outside \(\mathcal B_L\).
For \(H=\mathfrak D\) the bilinear construction gives every nonzero member of \(HS\).
An individual excluded element can still become admissible in a larger field.

### Attainment and comparisons

An expression \(b=\sum_j u_j b_j\) in the generated ideal is finite.
The square roots of the coefficients are integral in a common finite extension by transitivity, and the direct sum of the scaled homogeneous presentations gives the original \(b\).
For nonzero \(b\in\mathcal B_L\), containment \(bS\subseteq HS\) gives \(|N_{L/\mathbb Q}b|\ge [S:HS]=[R:H]^n\).
The argument in v10 applies to any nonzero integral ideal \(H\).
Its box count for powers \(H^k\) produces nonzero \(a_k\in H^k\) with \((a_k)H^{-k}\) of bounded index.
Repetition makes \(H^h\) principal for some \(h>0\), and adjoining an \(h\)-th root of its generator gives principality by cancellation of equal prime exponents after taking \(h\)-th powers.
A generator stays a generator through the further square root extension.
Thus equality holds there, and dividing by the full degree cancels the relative degree.
Factoring \([R:\mathfrak D]\) through \([R:H]\) gives (4) with the indicated minus sign.

For \(\pi=1+i\), \(g'(\pi)=2i\), so \(\delta=e=2\) and \(f=1\).
The derivatives for \(i\) and \(2i\) have orders zero and two.
The first gives the full different and minimum \(\log 2\).
For the second, \(\lambda_w=i\) and the squares modulo \(2R\) are \(0,1\), giving precisely \(0,i\) as denominator classes.
For \(A=X^2-1\) and \(B=X\) at \(i\) the numerator is \(-2\), the denominator is \(i\), and the derivative identity is \(2i=(2i)\cdot1\).
The unit gives cost zero over \(K\), and multiplication of the homogeneous column by \(\sqrt{-i}\) gives denominator one after extension.

The loss from the bilinear minimum is at most \(\log 2\) since \(\sum_{w\mid2}f_we_w=d\).
For the sequences in v11, the total natural logarithmic measure includes \(\log|a|\) for the leading coefficient and counts every root with multiplicity.
Below \(\log 2\) the leading coefficient has absolute value one, and the positive-measure minimal factors have unit constant term by the product bound.
Bounded conjugates and bounded degree would allow only finitely many such factors, so the degrees tend to infinity, also after replacing the chosen root by its trace \(z+z^{-1}\) since the relative degree is at most two.
The signature bound gives \(\operatorname{rd}(K)\ge(\pi/4)(d^d/d!)^{2/d}\), with limit \(\pi e^2/4\) for the right side.
Thus the lower limit for the quadratic cost is at least \(\log(\pi e^2/8)>0\).
For the comparison with cubics, multiplying an integral field generator by the odd part of \([R:\mathfrak D]\) preserves its field and kills its differential at all odd primes, since that integer belongs locally to the different there.
This verifies the possible loss of the whole odd part in v10.
No step gives an upper estimate forcing a small quadratic denominator on a sequence of shrinking positive measures.

### Input evidence and scope

I checked the selected decisions of v8, v10 and v11 and the corresponding finding relationships and bindings.
For v8 and v11 the bodies before assessment history, each ending in a single newline, reproduce the SHA-256 values recorded in the respective review pairs.
For v10 I reproduced the recorded digest after reversing in memory the single documented change from a line-ending TeX space to a thin space at the annihilator definition.
The change preserves the ideal and the reasoning.
I checked the mathematical interfaces directly and used the earlier findings to confirm the scope of the fixed inputs.

I found the local source evidence adequate for these uses.
I accept the recorded results on rings of integers, ideal factorization, local degrees, simple-root lifting, trace duality and Jensen's formula at the passages identified below.
I checked the derivative calculation against the source unit for JT26b, arXiv v1, page 7.
Converting its valuation to integral order multiplies by \(e_w/\log p\).
In (3) both \(\mathfrak D\) and \(H\) are extended from \(K\).
The comparison with the cubic minimum uses the unconditional part of v10.
I used no spectral height inequality.
I used the local edition and inspection records and did not independently audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v13 context](../../claims/Yin_C_G1022_v13.md#origin) | I checked the remaining dyadic question and the meaning of persistence for a prescribed field. |
| [Finding](#finding) | [C1022 v13 statement](../../claims/Yin_C_G1022_v13.md#statement) | I checked (1) through (4), the ideal inclusions, evenness, all field quantifiers and the criterion for sufficiency of ideal membership. |
| [Finding](#finding) | [C1022 v13 forms](../../claims/Yin_C_G1022_v13.md#forms) | I checked both directions of (5), the group operations and necessity and sufficiency of both trace tests in (2). |
| [Finding](#finding) | [C1022 v13 extension](../../claims/Yin_C_G1022_v13.md#extension) | I checked the splitting, the mixed bilinear terms and both inclusions in the additive equality of (3). |
| [Finding](#finding) | [C1022 v13 trace tests](../../claims/Yin_C_G1022_v13.md#local) | I checked integrality after division by two, independent reduction, interpolation and the coefficient tests of (6). |
| [Finding](#finding) | [C1022 v13 parity](../../claims/Yin_C_G1022_v13.md#parity) | I checked the derivative orders, the first allowed index, the cases with no odd power and both directions of (7) and (8). |
| [Finding](#finding) | [C1022 v13 classes](../../claims/Yin_C_G1022_v13.md#classes) | I checked (9), simultaneous lifting at every place, the generated ideal, the kernel of squaring and both indices in (3). |
| [Finding](#finding) | [C1022 v13 norm](../../claims/Yin_C_G1022_v13.md#norm) | I checked realization after further extension and the lower bound and attainment in (4) with the full degree. |
| [Finding](#finding) | [C1022 v13 examples](../../claims/Yin_C_G1022_v13.md#checks) | I checked the two Gaussian values, the change of field, the limiting obstruction and the comparison with cubics. |
| [Finding](#finding) | [C1022 v11 question](../../claims/Yin_C_G1022_v11.md#scope) | I compared the former ambiguity above two and the limit on the Mahler application. |
| [Finding](#finding) | [C1022 v11 definitions](../../claims/Yin_C_G1022_v11.md#statement) | I checked the full trace dual, the different, the root discriminant and the hypotheses on the presentations. |
| [Finding](#finding) | [C1022 v11 homogenization](../../claims/Yin_C_G1022_v11.md#quadratic) | I checked the missing first gradient coordinate, the doubled value and the Gaussian trace dual. |
| [Finding](#finding) | [C1022 v11 interpolation](../../claims/Yin_C_G1022_v11.md#tensor) | I checked the trace test giving divisibility by the different at the identity embedding. |
| [Finding](#finding) | [C1022 v11 two blocks](../../claims/Yin_C_G1022_v11.md#bilinear) | I checked both directions of bilinear realization, the dual basis and both identities in (8) of v11. |
| [Finding](#finding) | [C1022 v11 splitting](../../claims/Yin_C_G1022_v11.md#modules) | I checked integral linear coordinates on the extension using invertible fractional ideals in (5) of v11. |
| [Finding](#finding) | [C1022 v11 index](../../claims/Yin_C_G1022_v11.md#norm) | I checked the successive prime quotients, the exponent of the extended index and the absolute norm. |
| [Finding](#finding) | [C1022 v11 minimum](../../claims/Yin_C_G1022_v11.md#upper) | I checked principalization and the attained bilinear reference value. |
| [Finding](#finding) | [C1022 v11 shrinking measures](../../claims/Yin_C_G1022_v11.md#records) | I checked the root selection, degree growth, signature bound and limiting constant for both choices of value. |
| [Finding](#finding) | [C1022 v10 definitions](../../claims/Yin_C_G1022_v10.md#statement) | I checked the integral chart for the annihilator and the cubic minimum for an integral value. |
| [Finding](#finding) | [C1022 v10 ideals](../../claims/Yin_C_G1022_v10.md#local) | I checked the positive part of the exponent, the zero convention and the field normalization in the cubic comparison. |
| [Finding](#finding) | [C1022 v10 necessity](../../claims/Yin_C_G1022_v10.md#necessary) | I checked differentiation at an integral value in the cubic comparison. |
| [Finding](#finding) | [C1022 v10 relations](../../claims/Yin_C_G1022_v10.md#relations) | I checked how vanishing of the differential gives integral gradient relations for that comparison. |
| [Finding](#finding) | [C1022 v10 realization](../../claims/Yin_C_G1022_v10.md#point) | I checked the use of those relations in degrees at most three. |
| [Finding](#finding) | [C1022 v10 principalization](../../claims/Yin_C_G1022_v10.md#minimum) | I checked that the bounded index and root construction applies to the ideal \(H\). |
| [Finding](#finding) | [C1022 v8 local basis](../../claims/Yin_C_G1022_v8.md#local) | I checked (7) and (8) of v8 for completion, the unramified basis, the different and coefficient extraction in arbitrary number fields. |
| [Finding](#finding) | [C904 v296 basis](../../claims/Yin_C_G0904_v296.md#cross) | I checked the trace lattice and embedding determinant used in v11. |
| [Finding](#finding) | [C904 v296 discriminant](../../claims/Yin_C_G0904_v296.md#degree) | I checked the volume argument for (6) of that version for a general signature. |
| [Finding](#finding) | [JT26b local calculation](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked the differential module, the annihilator formula and the valuation conversion for the integral chart. |
| [Finding](#finding) | [JT26b field comparison](../literature/JT26b/Yin_U001.md#comparison) | I checked the scope of the invariant local charge used by v10 for cubics. |
| [Finding](#finding) | [JT26b normalization](../literature/JT26b/Yin_U001.md#global) | I checked the local degree weights in the cubic comparison. |
| [Finding](#finding) | [Sut21d](../literature/Sut21d/readme.md#edition) | I checked the use of Lecture 3, Corollary 3.13, for fractional ideal factorization, localization and cancellation. |
| [Finding](#finding) | [Sut21e](../literature/Sut21e/readme.md#edition) | I checked the Dedekind and degree hypotheses in Lecture 5, Corollary 5.27 and Theorem 5.35. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the sum over all primes for a finite separable extension in Tag 09E8. |
| [Finding](#finding) | [ND26 local sources](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the complete valuation ring and simple-root lifting used in the unramified basis calculation. |
| [Finding](#finding) | [Con26g](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the inverse dual, absolute index and different bounds in Definition 4.1, Theorem 4.8 and (4.12). |
| [Finding](#finding) | [Con26g edition](../literature/Con26g/readme.md#author-edition) | I matched the author edition with the trace basis and Gaussian computations in v11. |
| [Finding](#finding) | [Mil96](../literature/Mil96/Yin_U001.md#principalization) | I checked the attribution of the single ideal construction to Chapter V, Remark 3.20, and the bounded index argument. |
| [Finding](#finding) | [Sut18](../literature/Sut18/readme.md#discriminant) | I checked the signature exponent and the first inequality of Corollary 14.20. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including leading coefficient, multiplicity and zero roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the boundary convention in the centered Jensen formula (1.2). |
| [Finding](#finding) | [C1022 v8 decision](../../claims/Yin_C_G1022_v8.md#decision-critical-fibers-and-local-differents) | I checked the selection of the local basis calculation. |
| [Finding](#finding) | [C1022 v10 decision](../../claims/Yin_C_G1022_v10.md#decision-minimum-at-an-integral-point) | I checked the unconditional scope, attribution and recorded spacing change. |
| [Finding](#finding) | [C1022 v11 decision](../../claims/Yin_C_G1022_v11.md#decision-quadratic-and-bilinear-denominators) | I checked selection of the divisibility, realization and norm arguments. |
| [Finding](#finding) | [R3218](Yin_R_G3218_v1.md#finding) | I compared the local basis and interpolation checks for v8. |
| [Finding](#finding) | [R3219](Yin_R_G3219_v1.md#finding) | I compared the absolute trace dual and derivative bounds for v8. |
| [Finding](#finding) | [R3222](Yin_R_G3222_v1.md#finding) | I checked the reviewed v10 input and the principalization argument. |
| [Finding](#finding) | [R3223](Yin_R_G3223_v1.md#finding) | I checked the scope of the unconditional cubic minimum and equality case in v10. |
| [Finding](#finding) | [R3224](Yin_R_G3224_v1.md#finding) | I checked coverage of the v11 splitting, tensor, bilinear and index arguments. |
| [Finding](#finding) | [R3225](Yin_R_G3225_v1.md#finding) | I checked coverage of the v11 norm and limiting comparisons and the absolute determinant convention. |
