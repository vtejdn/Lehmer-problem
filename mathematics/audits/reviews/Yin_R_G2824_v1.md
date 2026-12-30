---
author: Yin
---

# Independent review of the cost of a rotated difference

## Finding

At 2026-12-30T06:51 UTC I found the full [C979 v6 argument](../../claims/Yin_C_G0979_v6.md#statement) valid at its stated scope.
The entire working file had SHA-256 `0A14D673C5E20447D621B306F1423E57D7CDC43B0868A7A03230C7BBBCF67966`.
This finding covers the absolute bound (1) before and after division, the case of identical products, the eighth-root construction, the finite calculation and the rational perturbation.
It gives no Task verdict.

Sheng Yin is the human record author.
I worked in a separate Codex context with no role in proof development or repair.
I received the fixed input, scope and startup facts without proposer dialogue, defenses or prior verdicts.
I formed my initial findings from the candidate and the relevant mathematical texts with assessment histories withheld, including inspection and execution of J223.
I then compared the fixed input decisions, applicable review findings and retained source evidence.

### Survival and normalization

The strict minimum in C933 v35 includes same-degree competitors.
Below the fixed thresholds there, factorization would give a lower-degree positive competitor, reciprocity pairs the roots without fixed points and the constant is one.
If a power lost degree, the relative norm to the power field would have smaller degree and positive measure at most \(\mu\), since all extensions of a given embedding have the same modulus on the root.
Thus distinct roots cannot acquire equal powers, and every nonidentity torsion rotation of \(P\) is coprime to \(P\).
Additivity for the integer cofactors gives \(\eta\ge2\mu\).

If division removed all the record roots on both sides, simplicity and disjointness would give \(P_{\zeta^{-1}}\mid Q_2\) by inverse rotation and \(P_\zeta\mid Q_1\) directly.
Complex conjugation of the latter contradicts the Bézout identity for the rational cofactors.
A surviving root gives a genuine zero or pole of the reduced ratio, since the two quotients are coprime even over \(\mathbb C\).
In particular the generators are independent.
The coefficients \(1,-u,-(1-u)\) are all nonzero, and \(C(0)=1\), so the three lines are distinct and have common divisor exactly \(R\) up to scalars.

Reversing a constant-one integral polynomial gives a monic polynomial over \(\mathcal O_K\).
Every normalized factor consequently has integral coefficients, and uniqueness of the normalized gcd and polynomial division put \(R\) and all quotients in \(K[X]\).
At each embedding Jensen gives nonnegative measures for these factors, so the change from \(C/R\) to \(C\) costs at most \(m(F)\le\eta\).
The reduced triple meets C978 v8 at relative degree one, and its surviving nontorsion root excludes zero cost.
This gives the stated gap for the maximum since the two reduced input measures sum to at most \(\eta\) at each embedding.
For \(J=\infty\), cancellation of \(PP_\zeta\) and coprimality give both cross-divisibilities of the cofactors.
Equality of degrees and constants gives \(Q_1=Q_{2,\zeta}\) and \(Q_2=Q_{1,\zeta}\), hence \(R=Q_1\) and exactly the three stated quotients.

### The averaged estimate

For finite \(J\), the common constant vector has no zero coordinate and the minors in order \(12,13,23\) are \(\Delta,\Delta,-\Delta\).
The first nonzero coefficient at order \(J\ge1\) remains nonzero in every embedding.
The identity \(N_3=-uH^c(\zeta X)\) follows from \(\bar u=u^{-1}\) and \(\bar\zeta=\zeta^{-1}\).
Composition with conjugation permutes the embeddings, and rotation preserves each circle mean.
Thus the two third entries have equal averaged cost and \(\log|1-\sigma(u)|\le\log2\) gives (2).

For each pair \((L_iN_j,L_jN_i)\), the constants agree and are nonzero, the difference has order \(J\), and all denominator zeros occur among row zeros.
Each row entry occurs twice across the six products, giving cost \(2M\).
The mean of each log maximum dominates the logarithm of its first product's constant modulus, whose embedding average is nonnegative by the integral norm.
The pairs in (9) of C917 v20 thus satisfy the first alternative of (10).
Cancellation in the meromorphic ratios can only remove preimages from the product and difference counts.
Common zeros in the log norm are charged with multiplicity to row costs.
The local choice of one pair free of a determinant count leaves coefficient two in (11).

I checked the full range of (12) in v20 for these pairs.
For a positive integer \(a\), the substitution \(z\mapsto z^a\) preserves the row identities and costs, multiplies \(J\) by \(a\) and gives \(a\) distinct lifts of each nonzero zero with weights divided by \(a\) at depth \(s/a\).
This keeps \(Js\) and the half-depth count unchanged and allows simultaneous control at the center for the finitely many embeddings of each input.
The disk weights in (15)–(16) have ratio \(1+O(\rho)\) for the determinant count.
The large enlargement charges row zeros only.
The shallow constant costs \(O_\rho(1+\log(1/(Js)))\).
For deeper disks the averaged exceptional fraction is at most \(\min(1,16W(s)/(Jt))\) by the nonnegative losses and the integral norms of the constants.
Its integral against \(dt/t\) from \(16/J\) costs \(O(1+\log(2+W(s)))\) when the interval is nonempty.
The good disks contribute integrable decay \(O(e^{-Jt/2})\) in the area bound.
This proves the applicability of (3) for every \(0<s\le1/J\) with an absolute error coefficient on the determinant term.

Jensen after removing \(X^J\) adds \(Js/2\) to the half-depth mean and subtracts the nonnegative average logarithm of the initial coefficient's modulus.
Counting with multiplicities dominates the distinct count.
Each minor costs at most its pair height plus \(\log2\), so averaging gives \(Z(s/2)\le W(s/2)/3+\log2+1/2\).
The resulting coefficient tends to \(2/3\), and choosing it below \(3/4\) before absorbing \(W(s)/8\) gives a contraction below \(6/7\).
For each fixed input the remainder is bounded by \(\theta^r W(0)\to0\).
The geometric sum and its first moment control the additional \(i\log2\) at depth \(s/2^i\), uniformly giving (4).

The sum relation supplies a second index of size at least \(A_N/2\) distinct from an index attaining \(A_L\).
The other two pairs each dominate \(|\Delta|/2\), giving the factor \(1/8\) pointwise.
The second row maximum dominates \(|G|\), and the averaged determinant mean is at least \(-Js\).
These facts give the stated upper bound for the first row height with loss \(2Js+\log8\).
All isolated zeros have integrable logarithms.
For the phase integral the positive part is bounded and the phase mean dominates the integrable logarithm of the nonzero polynomial \(A\), so the negative part is integrable as well.
At most one phase is identically zero.
Each other phase gives a nondecreasing mean in the radius, with increase at most \(Ds\) by the root formula for degree at most \(D\).
This proves the monotonicity used above with the appropriate product degrees and gives (5) at \(s=1/\max(D,J)\), including \(J>D\).

### Separation over primitive rotations

The maximum identity gives \(2h_0(F,G_\xi)=\eta+B(\xi)\) by rotation invariance.
For \(k=2\) the integer pair \(F,G_{-1}\) has constant terms one and the required surviving divisor.
C147 v211 (1) with empty corrections and zero shift gives the stronger exponent \(1/4\).

For \(k>2\), invariance of both nontorsion multisets under \(\zeta^2\) forces the same nonconstant factor \(P_{\zeta^2}\) in both cofactors, since it is coprime to \(P\).
A single choice of \(T\) therefore fails invariance under the group of order \(q=k/\gcd(k,2)>1\), hence under every generator.
Inverting the roots preserves this test on bases.
For \(T=F\), insertion of \(G_\xi\) and rotation by \(\xi^{-2}\) in the second term give \(B(\xi)+B(\xi^{-1})\) as an upper bound.
For \(T=G\), rotation by \(\xi^{-1}\) gives the pair \(G_{\xi^{-1}},G_\xi\) with intermediate polynomial \(F\).

The two roots of unity generate the group of order \(l\) given by the least common multiple of their orders.
The cyclotomic degree and lifting units modulo divisors of \(l\) give uniform primitive images at orders \(k\) and \(q\), with no independence assumption on the images of \(u,\zeta\).
Inversion preserves this distribution.
For \(T/1\) the changed multiplicities meet the stabilizer hypothesis of C979 v5.
Its median argument gives positive reduced average \(M_q\) because a surviving nontorsion integral base has a conjugate outside the unit circle.
Cancellation preserves the boundary difference almost everywhere and gives \(M_q\le2m(T)\le2\eta\).
Thus (8) there bounds \(2\mathbb E B\) from below by a constant times \(\Psi(\log(1/M_q))\).
Eventual monotonicity and the fixed shift \(-\log2\) give the claimed rate in \(\log(1/\eta)\).
Together with (5) and the bounded cost of \(R\), this proves (1) with absolute constants.

### Eighth roots and the exact calculation

Both choices of \(n\) make \(h\) odd and exclude \(\zeta^n=-1\).
Thus \(u\) is primitive, so \(1-u\) divides \(2\) and every \(1-u\zeta^j\).
The term \(F-G=-4X^nP\) gives the other required divisibility.
The normalized leading coefficient in degree \(2h\) is \(-\zeta^h\), a unit, and the constant is one.
The torsion factors have disjoint roots, and none meets either record factor.
The record factors are coprime, giving \(R=1\).
With \(x=X^n,\ y=\zeta^nx\), the difference of the two squared products is \(-4(x+y)(1+xy)\) after removing \(PP_\zeta\).
Hence \(J=n,\ D/J=4+2d/n\le6\) and \(\eta=2\mu\).

The displayed coefficients agree with C933 v16, where the unique exterior conjugate precludes any collision of powers by transitivity.
Here \(h=15\) gives \(u=\zeta\).
Pairing the numerator at \(Y,-Y\) gives \((A_0+Y^2 A_2)^2-Y^2(A_1+Y^2 A_3)^2=U+Y^2V\) modulo \(Y^4+1\).
The second pair changes the sign of \(Y^2\), and the denominator norm is \(2\).
Consequently \(K_0=(U^2+V^2)/2\) is the norm of the integral polynomial, monic of degree \(120\) with constant one.

I inspected and ran `python -X utf8 -B mathematics/computations/programs/Yin_J_G0223/verify.py` from the repository root with output to the screen.
The program had SHA-256 `A0FC593AB00B3262559BA37C8FE5E0479BB2B3554DB5BE2E3D9E15AB01C3FDB8`.
It uses the eleven displayed input coefficients and the two shifts \(10,20\).
Its normalized coefficient is \((F_j-G_j)(1+Y+Y^2+Y^3)/2+G_j\sum_{b=0}^jY^b\), since \(Y^4=-1\).
The four odd substitutions and signed reduction compute the same norm, with no residual \(Y\) term.
The even and odd convolutions compute \(E^2-XO^2\), exactly the displayed signed convolution at every even index \(2j\).
All eleven endpoint checks passed and the output gave \(B_0=3932\) and widths \(12,20,28,58,105,205,412,794,1561,3116,6220\).

Each squaring preserves the even degree and doubles the log measure.
The symmetric function bound gives \(B_{10}\le2^{120}e^{m(K_{10})}\), and the circle supremum gives \(e^{m(K_{10})}\le121B_{10}\).
The last width gives \(2^{6219}\le B_{10}<2^{6220}\), so \(m(K_{10})=4096\overline m(C)\) gives both stated endpoints with the strict upper inequality.
The computation covers only this degree-ten input.

### Rational perturbation and limits

For \(b\ge2g\) we have \(2a\le2t^2<t\), so the centered polynomial is strictly negative on the circle.
Reciprocity then gives positive measure, and the larger root for \(2+t+2a\) tends to one, proving convergence to zero by the stated upper envelope.
At a root, \(B\ne0\) since its only zeros are on the circle.
The leading term \((g-1)X^g\) in \(A'B-AB'\) leaves finitely many repeated-root parameters.
For rational \(a\) the degree bound \(4g^2\) and the coefficient bounds for cyclotomic minimal polynomials leave finitely many possible torsion ratios at fixed \(g\).
For \(\omega^g=1,\ \omega\ne1\), equality of the two \(B\) values forces \(x^2=\omega^{-1}\).
For \(\omega^g\ne1\), a zero of \(A\) has \(x^g\) of a modulus unique among the two possible values, so \(A(\omega x)B(x)\ne0\).
The eliminant is therefore nonzero and each possible common root fixes \(a\).
Thus infinitely many integers \(b\ge2g\) remain for each fixed \(g\).

The same root separation gives coprimality, and the eighth-root divisibility works over \(\mathbb Z[1/3,\zeta]\).
The coefficient at \(g<n\) carries the factor \(-2-t\) of valuation \(-g\) at three with the rational normalization.
Its multiplier is integral of norm \(4/2=2\), hence a unit above three.
The centered cofactor signs are opposite and \(u\zeta^h=1\) at every embedding, giving the sum of absolute values in the numerator.
The geometric mean lower bound integrates to \(\log2+m(P_{\mathbb R})\) despite isolated cofactor zeros.
The coefficient sums give the upper bound \(8(4+t+2a)\) on the modulus, and the mean log denominator is \((\log2)/4\).
For either input the absolute logarithmic moment equals twice the positive part integral minus its nonnegative mean, so the uniform supremum bound controls the ratio as claimed.
This example tests divisibility at two with a surviving denominator at three and falls outside the integral separation hypothesis.

For finite \(J\), a bounded reduced mean forces the stated lower bound on \(\log^+(D/J)\) since \(\Psi\) diverges.
An early difference supplies no upper estimate.
The family gcd and coefficient bounds in C986 v16 do not give the needed pair of small measures, and the ternary polynomials counted by C990 v11 all vanish at one.
For a record \(P(1)\ne0\), their unmodified cofactors therefore share \(X-1\).
The asserted obstruction leaves the general supply question open.

### Evidence and source limits

I found the direct source coverage adequate for these uses.
Den09 §1 supplies the total measure including the leading coefficient, and its separate height normalization issue does not enter.
Hay59 (1.2) applies with nonzero center after removing the initial monomial and allows boundary zeros.
Mil22 Lemma 5.9 and Theorem 5.10 apply over \(\mathbb Q\) at each positive order.
The Leh33 edition note and [R1861](Yin_R_G1861_v1.md#finding) identify the polynomial on printed page 477.
I used the retained source inspections without a new audit of the originals.

I checked the cited fixed mathematical interfaces against the selected decisions and their review coverage.
The qualification in [R2671](Yin_R_G2671_v1.md#finding) concerns C978 v7, whose mathematical text matches the digest accepted through [R2670](Yin_R_G2670_v1.md#finding).
The relevant mathematical texts also match the reviewed inputs in [R1890](Yin_R_G1890_v1.md#finding), [R1514](Yin_R_G1514_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R2606](Yin_R_G2606_v1.md#finding), [R1527](Yin_R_G1527_v1.md#finding) and [R2681](Yin_R_G2681_v1.md#finding) after normalizing line endings and the final newline before assessment.
I used these results at the scopes below without re-auditing all transitive proofs or performing formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0979_v6.md#origin) | The two prescribed lines and the surviving-root condition delimit the question. |
| [Finding](#finding) | [C979 v6 statement](../../claims/Yin_C_G0979_v6.md#statement) | I checked all hypotheses, the uniform bound (1), its reduced form, divergence and the infinite-order case. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0979_v6.md#division) | I checked survival, distinctness, integral normalization, the maximum gap and identical products. |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G0979_v6.md#rows) | I checked conjugation, the joint embeddings, (2), constants and all three minors. |
| [Finding](#finding) | [Variable radius](../../claims/Yin_C_G0979_v6.md#radial) | I checked (3)–(5), their uniformity, contraction, row recovery and the phase integral. |
| [Finding](#finding) | [Primitive rotations](../../claims/Yin_C_G0979_v6.md#rotation) | I checked both order cases, the fixed choice of polynomial, reduction and uniform separation. |
| [Finding](#finding) | [Eighth-root construction](../../claims/Yin_C_G0979_v6.md#eighth) | I checked (6), the unit leading coefficient, coprimality and the determinant order. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0979_v6.md#example) | I checked the norm, ten squarings, all reported sizes and both measure bounds. |
| [Finding](#finding) | [Rational perturbation](../../claims/Yin_C_G0979_v6.md#real) | I checked root exclusions, local divisibility, the denominator and both logarithmic estimates. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0979_v6.md#limits) | I checked the necessary order condition and the scope of the proposed sources of multiples. |
| [Finding](#finding) | [C345 v1036](../../claims/Yin_C_G0345_v1036.md#statement) | The rational comparison uses primitive representatives, full support and the zero case. |
| [Finding](#finding) | [C979 v3](../../claims/Yin_C_G0979_v3.md#rotations) | The earlier comparison prescribes three separately padded rotations. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum (9), unit and reciprocal properties and degree preservation under powers. |
| [Finding](#finding) | [C978 v8 factors](../../claims/Yin_C_G0978_v8.md#scope) | Reversal and uniqueness justify the normalized gcd and quotients over the joint field. |
| [Finding](#finding) | [C978 v8 gap](../../claims/Yin_C_G0978_v8.md#statement) | The reduced triple meets the relative degree one hypotheses and excludes the zero case for the maximum. |
| [Finding](#finding) | [C917 v20 costs](../../claims/Yin_C_G0917_v20.md#statement) | The average counts every embedding once and agrees with the cost in (2). |
| [Finding](#finding) | [C917 v20 comparison](../../claims/Yin_C_G0917_v20.md#determinant) | I checked the Jensen signs, row assumptions and the endpoint in (4)–(5). |
| [Finding](#finding) | [C917 v20 area](../../claims/Yin_C_G0917_v20.md#ahlfors) | The common zero mass and distinct count have the normalizations of (6)–(7). |
| [Finding](#finding) | [C917 v20 local estimate](../../claims/Yin_C_G0917_v20.md#local) | The sum relations allow the one-pair bound and coefficient two in (9). |
| [Finding](#finding) | [C917 v20 integration](../../claims/Yin_C_G0917_v20.md#radial) | I checked the first alternative of (10), (11) and the uniform averaged range of (12). |
| [Finding](#finding) | [C917 v20 center](../../claims/Yin_C_G0917_v20.md#center) | Common zeros and the power substitution in (13)–(14) preserve the required depth estimates. |
| [Finding](#finding) | [C917 v20 weights](../../claims/Yin_C_G0917_v20.md#averaging) | The factors in (15)–(16) tend to one for the determinant comparison. |
| [Finding](#finding) | [C917 v20 deep disks](../../claims/Yin_C_G0917_v20.md#deep) | I checked the averaged loss bound and decay with (17) on the required range. |
| [Finding](#finding) | [C917 v20 orders](../../claims/Yin_C_G0917_v20.md#orders) | All row orders are zero here and (18) applies with the full determinant order. |
| [Finding](#finding) | [C917 v25](../../claims/Yin_C_G0917_v25.md#targets) | I checked the variable starting depth and geometric summation in (19) as adapted using v20. |
| [Finding](#finding) | [C917 v64](../../claims/Yin_C_G0917_v64.md#separate) | The pointwise product bound uses only the row sums and the minors. |
| [Finding](#finding) | [C147 v211](../../claims/Yin_C_G0147_v211.md#statement) | The order-two pair meets (1) with empty corrections and zero shift. |
| [Finding](#finding) | [C979 v5 hypotheses](../../claims/Yin_C_G0979_v5.md#statement) | The quotient with denominator one has nonzero signed support and fails invariance at order q. |
| [Finding](#finding) | [C979 v5 reduction](../../claims/Yin_C_G0979_v5.md#primitive) | I checked preservation of the ratio and positivity and size of the reduced average. |
| [Finding](#finding) | [C979 v5 separation](../../claims/Yin_C_G0979_v5.md#projection) | I checked the use of (8) with the uniform primitive average and its exact rate. |
| [Finding](#finding) | [C933 v16](../../claims/Yin_C_G0933_v16.md#arithmetic) | The polynomial and its unique exterior conjugate give the required power degrees. |
| [Finding](#finding) | [C986 v16](../../claims/Yin_C_G0986_v16.md#statement) | The comparison concerns a family gcd and polynomial coefficient bounds under the stated sequence conditions. |
| [Finding](#finding) | [C990 v11](../../claims/Yin_C_G0990_v11.md#statement) | The count requires the real root and size conditions in (1) and includes vanishing at one. |
| [Finding](#finding) | [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, natural logarithms, integrability and the leading term. |
| [Finding](#finding) | [Hay59 Part I §1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula (1.2) permits the boundary zeros and gives the required multiplicity count. |
| [Finding](#finding) | [Mil22 Chapter 5](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Lemma 5.9 and Theorem 5.10 give the full primitive orbit over the rationals. |
| [Finding](#finding) | [Leh33 §13](../literature/Leh33/readme.md#yin) | I checked the recorded location of the example on printed page 477. |
| [Finding](#finding) | [J171 identity](../../computations/programs/Yin_J_G0171/readme.md#graeffe) | I checked only the even-degree squaring identity and coefficient bound. |
| [Finding](#finding) | [J223 input](../../computations/programs/Yin_J_G0223/readme.md#statement) | The degree-ten input and the four embeddings match (6). |
| [Finding](#finding) | [J223 result](../../computations/programs/Yin_J_G0223/readme.md#result) | I reproduced the initial maximum and all eleven bit lengths. |
| [Finding](#finding) | [J223 program](../../computations/programs/Yin_J_G0223/verify.py) | I inspected and ran the exact conjugate products, signed reduction, endpoint checks and ten integer squarings. |
