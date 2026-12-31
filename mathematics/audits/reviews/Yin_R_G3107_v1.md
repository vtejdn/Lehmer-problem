---
author: Yin
---

# Independent review of positive twists realizing reciprocal polynomials

## Finding

I found no mathematical gap in the full statement and proof of C1017 v2, including both length assertions.
I completed this intermediate review at 2026-12-31T12:14 UTC as a separate Codex agent for Sheng Yin.
I checked the working file `mathematics/claims/Yin_C_G1017_v2.md` with SHA-256 `C378BD90B295D958E5A8BBCF9BE1D39D9DF99393AB6E0E0306FFDC0A20DFF936`.
I had no role in developing the proof.
The assignment supplied the fixed candidate, questions to test and project status, including adoption information about earlier inputs.
I formed my first findings from the candidate and the relevant mathematical bodies before consulting the selected input decisions, source inspections and earlier review findings.
I received no prior finding on v2 or author defense.

### Quotient and complete product

I used \(N=6\) in C1017 v1, so \(t^2-t+1=0\) gives exactly two embeddings, interchanging \(t\) and \(u\).
The degree of the coefficient field determines how many factors enter the product.
The prefix differences in v1 telescope to zero and transform with the exchanged colors since
\[
 ((1-b)p(1-a)+pa(1-b),bp(1-a))=(p(1-b),pb(1-a))
\]
for a preceding product \(p\).
On this line the partial sums alternate between \(u\) and zero.
Subtracting the unique multiple that kills \(s_{2g+1}\) leaves the odd sums \(u x_i\) and the even sums \(\sum_{k\le i}y_k\), for \(1\le i\le g\), giving a bijection from the quotient to \(K^{2g}\).

The moving entry collects \(1-b\) times each crossed entry, so the single passage has the claimed rotation term and preserves the sum.
The contribution from color \(a_j\) undergoes exactly \(j-1\) further rotations and acquires the product of the preceding colors, giving (3).
The partial sums of the vector multiplying the interval sum in (3) are one minus the successive color products.
The odd pair therefore changes just \(x_i\) by \(y_i\), and the four positions change both indicated \(x\) coordinates by \(y_i+y_{i+1}\).
The even pair changes \(s_{2i}\) by \(tu(x_{i+1}-x_i)\), with opposite changes to the two consecutive differences defining \(y\).
At \(i=g\) only \(y_g\) changes, by \(-x_g\), since the terminal odd sum stays fixed.
Thus all three shears are integral and preserve the alternating form by symmetry of their parameters.

For every allowed word, conjugacy to the inverse transpose and determinant one give \(X^{2g}F(1/X)=F(X)\).
Both embeddings retain the same integral polynomial and count separately, giving \(P=F^2\).
This also covers the empty word, with \(F=(X-1)^{2g}\), and nonempty words acting trivially on the quotient.
The Haar integral doubles under squaring since the logarithmic singularities at the finitely many circle zeros are integrable.

### Positive moves and the cost of large entries

For \(v^\top b=1\) the displayed plane is nondegenerate, and the two factors fix every vector with \(b^\top x=v^\top y=0\).
Their plane product has square equal to itself minus the identity, so its cube is minus the identity.
Both cyclic orders have sixth power equal to the identity.
Deleting the desired first factor leaves its inverse in eleven positive twists, each costing at most twelve moves.
The pairings work through \(b_g=e_g\), including \(v=e_{g-1}+e_g\).
Every twist restores the labels before the next factor, so these replacements need only agree on the quotient.

For neighboring inputs \((a,b,c,d)=(x_i,x_{i+1},y_i,y_{i+1})\) I obtain \((b+c,a+2c+d,d,c)\) after the two triples.
The correction subtracts \((c,d+2c)\) from the first two entries and leaves the exact exchange.
The upper off-diagonal parameter is the four-position parameter minus both diagonal parameters.
These exchanges generate every permutation of four slots in at most six exchanges.
The terminal triple sends \((x_g,y_g)\) to \((y_g,-x_g)\), so moving the first pair to the end and back gives either first rotation at linear cost.

For \(C=S_{kl}\) and \(b=e_l-e_h\), the equalities \(Cb=e_k\) and \(b^\top Cb=0\) cancel the lower left block of the commutator.
The other blocks are \(I-e_kb^\top,E_k,I+be_k^\top\) in row order, and the first block fixes \(e_k\).
Removing \(U(E_k)\) gives the claimed \(D\) matrix, with the opposite sign available by exchanging \(l,h\).
At \(g=4\) the prescribed \(i,j\) leave exactly the two required indices \(l,h\).
The two factors of \(A\) fix \(e_j\) and send \(e_i,e_l\) under their product to \(2e_i+e_l,e_i+e_l\).
This restriction has determinant one, so its inverse also preserves the plane.
Adding the two powers on \(e_i\) and using the fixed \(e_j\) proves (5) without any condition on the image of \(e_h\).

The initial weight one is separate from \(\operatorname{tr} I_2=2\).
The first ratios are \(3,7/3\), and each subsequent ratio is \(3-1/r\) for the preceding ratio \(r\).
Thus the next weight is at most three times the current one and at least twice as large.
Before division the greedy remainder is strictly below that next weight, so each digit is at most two, also at the units place.
Zero needs no factors, and for \(|m|\ge1\) the top index is at most \(\log_2 |m|\).
For each sign the intervening powers reduce to single steps, with at most \(J\) additional steps to return even when digits vanish.
The two sums of conjugates add in the upper shear group.
Reversing the word and replacing each individual twist inverse costs at most an absolute factor.
For any signed \(m=2q+r\) with \(r\in\{0,1\}\), conjugation adds \(2qE_i\) to \(qS_{ij}\), so subtraction and \(r\) unit steps handle negative odd entries as well.

### Assembly and multiplicities

After the first \(i-1\) exchanges, the two slots used next carry the original labels \(1,i+1\).
Undoing only the exchanges leaves the sum of the shears on these original labels since all preserve \(y\).
Every adjacent pair lies in a four-slot interval, including at the ends.
The total cost is bounded by an absolute multiple of \(B(Q)\) after including the permutations, rotations and final diagonal.
Conjugation in the indicated order adds \(wx_1\) to \(x\) and subtracts \(e_1w^\top y\) from \(y\).
Since \(w^\top e_1=0\), these blocks give \(D(I+we_1^\top)\).
The left cycle then gives \(D(A^\top)\), and \(U(-c_gE_g)R_g^{-1}\) has last block \(\left(\begin{smallmatrix}c_g&1\\-1&0\end{smallmatrix}\right)\), as required by (7).

I obtained \(v_1=z_g\) and \(v_{i+1}=z_i-c_i z_g\) from \(A^\top v=z\).
In \(XI-M\) the rotation supplies \(z_g=x_g\) for the lower block and \(c_gx_g-y_g\) for the last input to \(A\).
Eliminating backwards in \(x\) and forwards in \(y\) leaves the scalar
\[
 X^g-\sum_{i<g}c_iX^{g-i}-c_g+X^{-g}-\sum_{i<g}c_iX^{i-g}.
\]
The pivots contribute \(X^g\) up to sign, and monicity fixes the sign.
This determinant calculation preserves multiplicities, including \(Q=(X^g\mp1)^2\) when only \(c_g=\pm2\) is nonzero.
The zero list yields \(X^{2g}+1\), and \(c_g=3\) alone gives a positive example.

As a separate finite check I expanded twists into forward moves, tracked the labels and computed over \(\mathbb Z[t]/(t^2-t+1)\) on lifts of the coordinate basis and the invariant vector.
I compared the resulting quotient matrices with \(M^\top\) and recovered the characteristic coefficients from traces of powers.
The comparisons agreed for all \(81\) lists in \(\{-1,0,1\}^4\), for \((7,-3,18,-15)\), \((2^{67}+1,0,0,-2)\), \((0,0,0,2^{25}+3)\) and for signed examples at \(g=5,9\).
I also checked the empty word and every generator followed by its positive inverse replacement at these three dimensions.
The general conclusions follow from the identities above.

### Unrestricted domain and source scope

For a degree \(j\) competitor with \(M\le2\), the root expansion bounds each coefficient by \(2\binom ji\), including the leading coefficient.
The constant two guarantees attainment of a positive minimum at every degree bound.
Failure of the gap forces infinitely many strict drops to zero.
Below \(\log 2\) a minimizer at a drop has unit content and leading coefficient up to sign.
A zero root could be removed at no cost, and additivity and nonnegativity on integer factors would give a lower-degree positive competitor in any proper factorization.
The nonzero constant coefficient has modulus at most \(M<2\).
After sign normalization the minimizer is monic irreducible, and its roots exclude \(0,1,-1\).
The strict Smy71 threshold \(M<\theta_0\) therefore gives positive reciprocity, hence constant coefficient one and even degree by fixed-point-free inverse pairing.
This uses C933 v35 only through the record properties just checked.

In C1004 v5 take \(N=2g\) and one squarefree layer, since the reverse is monic integral and separable.
The product of the root moduli is one, so inversion preserves total positive logarithmic mass \(\mu\).
For \(\rho=1-1/N\) and \(|z|\le1\) the smoothing difference is
\[
 |1-\rho z|^2-\rho|1-z|^2=(1-\rho)(1-\rho|z|^2).
\]
Reflection gives equality in the normalized distance comparison on opposite sides and squared excess \((1-|w_\beta|^2)(1-|w_\gamma|^2)\) on the same side.
The ordered product of distances between distinct original roots is the modulus of the nonzero integral discriminant, hence at least one even when reflected points coincide.
Thus the smoothed squared moment sum costs at most \(N\log N+N(N-1)|\log\rho|/2+2(N-1)\mu\).
Absolute convergence at \(\rho<1\) permits the logarithm expansion, and Cauchy–Schwarz contributes the further factor \(\sqrt{\log N}\) to the square root of this estimate.
For \(\mu\le1\) this gives \(\log\|Q\|_\infty=O(\sqrt N\log N)\) on the circle with an absolute constant, independently of any differential equation.
Fourier extraction bounds each \(\log(1+|c_i|)\) by \(\log 2+\log\|Q\|_\infty\), since the leading coefficient gives \(\|Q\|_\infty\ge1\).
Consequently one absolute \(C'\) works on the tail where \(g\ge4\), and \(2\mu\) remains positive and tends to zero.
In the reverse direction every output lies in the unrestricted domain, including under the length restriction.

I found the recorded source evidence sufficient for these uses.
Den09 supplies the normalization, and Hay59 gives the centered Jensen formula after removal of zero roots, retaining the leading coefficient.
I accepted Smyth's theorem at the recorded published statement and inspection scope, where the qualified constant endpoint of the coefficient lemma is unused.
I checked the selected input reviews at the interfaces listed below and relied on the local source inspections for the original publications.
The argument is independent of the degree obstruction in C1017 v1 and the power descent in C933 v35.
This equivalence leaves the existence of shrinking positive measures unresolved and carries no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1017 v2 statement](../../claims/Yin_C_G1017_v2.md#statement) | I checked both directions, the alphabet, the dimension, all integer lists and both length bounds. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G1017_v2.md#coordinates) | I checked (3), the quotient map, both endpoints, the three integral shears and the complete product. |
| [Finding](#finding) | [Positive words](../../claims/Yin_C_G1017_v2.md#positive) | I checked every inverse replacement, the corrected exchange and the two rotations. |
| [Finding](#finding) | [Integer entries](../../claims/Yin_C_G1017_v2.md#integers) | I checked (4) and (5), the four available indices, both signs, the trace digits and the cost of the returns. |
| [Finding](#finding) | [Prescribed column](../../claims/Yin_C_G1017_v2.md#row) | I checked the permutation order, (6), the conjugation and the cost of the cycle. |
| [Finding](#finding) | [Polynomial](../../claims/Yin_C_G1017_v2.md#polynomial) | I checked (7) and the Laurent elimination with multiplicities. |
| [Finding](#finding) | [Equivalence](../../claims/Yin_C_G1017_v2.md#equivalence) | I checked the unrestricted quantifiers, the single discriminant layer and the absolute length constant. |
| [Finding](#finding) | [C1017 v1 definitions](../../claims/Yin_C_G1017_v1.md#statement) | I used (1) and (2) at conductor six, with both embeddings counted. |
| [Finding](#finding) | [C1017 v1 flag](../../claims/Yin_C_G1017_v1.md#moves) | I checked preservation of the sum and transport of the invariant vector. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) through even degree, irreducibility and reciprocity for unrestricted minima. |
| [Finding](#finding) | [C1004 v5 hypotheses](../../claims/Yin_C_G1004_v5.md#statement) | I checked the polynomial hypotheses of (5) with multiplicity bound one. |
| [Finding](#finding) | [C1004 v5 moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked the single layer argument through (5), including coincident reflected points. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the domain, leading coefficient and positive infimum alternative. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention and integrability used in (2). |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for arbitrary leading coefficients and circle roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) and the treatment of boundary zeros. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the degree convention on pages 6–7 at conductor six. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and the sign of reciprocity on printed page 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection of pages 169–175 and the scope of the endpoint qualification. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked applicability to the monic irreducible minimizers. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content argument for integer factors over the rationals. |
| [Finding](#finding) | [C904 v341](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the two reflected distance comparisons used in C1004 v5. |
| [Finding](#finding) | [C999 v11](../../claims/Yin_C_G0999_v11.md#bounds) | I checked the smoothing and coefficient argument in (6) as used in C1004 v5. |
| [Finding](#finding) | [R3105](Yin_R_G3105_v1.md#finding) | I checked prior coverage of the flag, embeddings and measure in C1017 v1. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked prior coverage of the unrestricted minima in C933 v35. |
| [Finding](#finding) | [R2972](Yin_R_G2972_v1.md#finding) | I checked prior coverage of (5) independently of the differential equation in C1004 v5. |
| [Finding](#finding) | [R2954](Yin_R_G2954_v1.md#finding) | I checked prior coverage of reflection in C904 v341. |
| [Finding](#finding) | [R2868](Yin_R_G2868_v1.md#finding) | I checked prior coverage of smoothing in C999 v11. |
