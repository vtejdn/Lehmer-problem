---
author: Yin
---

# Independent review of bounded layers of positive twists in C1017 v4

## Finding

I found no mathematical gap in the full statement and proof of [C1017 v4](../../claims/Yin_C_G1017_v4.md#statement).
The construction gives the asserted absolute bounds, preserves the total measure on the quotient polynomial and preserves irreducibility on strict records.
Both gap equivalences follow.
The construction requires a prescribed input and leaves the existence of shrinking positive measures open.

I completed this intermediate review for Sheng Yin at 2026-12-31T12:25 UTC as a separate Codex agent with no role in proof development.
I checked the entire working file `mathematics/claims/Yin_C_G1017_v4.md` with SHA-256 `E529B382C0C7F516115B08B8BF496B5E8DA1D9D33479C6103E54BA824E0EA1D5`.
The assignment included the research objective, adoption metadata for earlier inputs and the points to test.
I received no prior finding on v4 or defense of this proof.
I formed my initial findings from the candidate and the mathematical statements and arguments of its relevant inputs, excluding assessment histories.
I then compared the fixed input decisions, review evidence and source inspection limits at the interfaces below.

### Quotient and positive words

At conductor six, \(t^2-t+1=0\) has discriminant \(-3\), so the two embeddings interchange \(t\) and \(u\).
The move preserves the coordinate sum and takes the two prefix differences \(p(1-a),pa(1-b)\) to \(p(1-b),pb(1-a)\), where \(p\) is the preceding product.
The generator of the invariant line thus has alternating partial sums \(u,0\) in the first embedding.
Setting \(s_{2G+1}=0\) determines a unique lift in the sum kernel, since \(u\ne0\).
The other odd sums are then \(ux_i\), and the even sums through \(2G\) are the successive sums of the \(y_i\).
This gives exactly \(2G\) coordinates.

A passage with last color \(b\) multiplies each crossed entry by \(b\) and puts \(bz_h+(1-b)\sum_j z_j\) first.
Iterating gives v2 (3), since the colors pass in reverse order.
For each allowed twist the color product is one, and telescoping gives the increment of each internal partial sum as the interval sum multiplied by \(1-\prod_{j\le k}a_j\) for the corresponding prefix of length \(k\).
An odd start therefore adds \(y_i\) to \(x_i\) or adds \(y_i+y_{i+1}\) to both affected \(x\) coordinates.
An even start changes \(s_{2i}\) by \(tu(x_{i+1}-x_i)=x_{i+1}-x_i\).
This adds opposite amounts to the two consecutive \(y\) coordinates, with only \(-x_G\) added to \(y_G\) at the end.
The three actions preserve the alternating form by symmetry of the shear parameters and are integral in either embedding.
Consequently the full product is \(F^2\), including coincident factors.

For \(v^\top b=1\) the upper and lower factors of v2 act on their symplectic plane with product \(\left(\begin{smallmatrix}0&1\\-1&1\end{smallmatrix}\right)\) and fix its orthogonal complement.
Cubing the displayed matrix gives \(-I\), so either inverse takes eleven positive twists.
For an upper twist on \(i,i+1\) the partner \(b_{i+1}\) reaches at most slot \(i+2\).
When \(i+1=G\) the partner is \(e_G\) and the twist at \(2G\) ends at color position \(2G+1\).
The same endpoint works for the inverse diagonal twist at \(G\).
Each inverse of a diagonal upper twist uses \(b_i\) at its own index, which reaches at most one neighboring slot.
A lower twist at \(2i\) can use \(e_i\) as its upper partner.

I checked the six twists of the exchange by substitution.
They swap \(y_i,y_{i+1}\) and leave excesses \(y_i,2y_i+y_{i+1}\) on the swapped \(x\) entries in terms of the original \(y\)'s.
Writing \(v=e_i+e_{i+1}\), the correction parameter is \(-vv^\top+E_i-E_{i+1}\).
It cancels both excesses in the new order and costs at most \(11+1+11\) twists.
Thus one exchange takes at most \(29\) twists, all within the two slots and at most one extra slot on the right.
The last rotation is the inverse of \(U(E_G)L(-E_G)U(E_G)\) and costs at most \(33\) twists.
These identities fix all unused quotient coordinates at the end of each word.

### Integer coefficients and the two determinants

For the commutator in v2 take \(C=S_{kl}\), \(b=e_l-e_h\), \(v=e_k\) on three distinct labels.
Then \(Cb=v\) and \(b^\top v=0\), so block multiplication gives zero below the diagonal, \(vv^\top\) above it and diagonal blocks \(I-vb^\top,I+bv^\top\).
Removing \(U(vv^\top)\) gives the needed \(D\) matrix and inversion changes the sign.
Here \(U(S_{kl})\) itself is the upper twist on the sum of the two vectors followed by two inverse diagonal shears.
All these operations belong to the abstract list (4) on the chosen labels.

For \(k=i\) and a fourth fixed label \(j\), the two plus signs in v2 give the block \(B=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\) on \(e_i,e_l\).
The action on \(e_h\) drops out since the two conjugations use only the images of \(e_i,e_j\).
The identity \(B^s+B^{-s}=\operatorname{tr}(B^s)I\) gives the stated multiple of \(S_{ij}\).
The weights \(1,3,7,\ldots\) have ratios in \([2,3]\) by the recursion, so the descending remainders give digits at most two and logarithmically many positions.
Successive conjugating powers cancel to single steps in each direction and the return costs at most the largest exponent in each direction.
Inversion handles negative coefficients and the zero list can be empty.
Conjugating \(U(qS_{ij})\) by the indicated \(D\) adds \(2qE_i\) to its parameter.
Subtracting the original parameter and using \(c=2q+\delta\), \(\delta\in\{0,1\}\), covers every signed diagonal coefficient.
Thus the bound \(C_0H\) counts operations on four labels before any physical placement, with no terminal lower twist needed at this stage.

For the cyclic map the negative sign in \(Xx_1=-y_r\) gives \(x_1=-X^{-r}y_1\).
Propagation to \(x_r\) gives the term \(-X^{1-2r}y_1\).
Each \(S_{jk}\) contributes \(-X^{j-r+1-k}S_{jk}y_1\) to the last equation, including \(j=r\).
The \(2r-1\) pivots multiply this coefficient by \(X^{2r-1}\), giving the lag \(r+j-k\) with the minus sign in (2).
The transposed entries give exponents \(9j,2r-9j\), and the sole central entry contributes exactly once at \(r\).
The last off-diagonal gap is nine, so the central index lies strictly between its endpoints.

Starting at copy zero the nontrivial lists occur in their original order, followed by the last rotation and the cyclic shift.
The product \(A_{m-1}\cdots A_0\) is therefore \(T\).
The block pivots contribute \(X^{2r(m-1)}\), cancelling the determinant factor from \(X^{1-m}I_{2r}\) in the last block equation.
Both Laurent eliminations give polynomial identities with the sign fixed by monicity.
In particular \(F=Q(X^{9m})\) includes all multiplicities, even for \(c_g=2\) and all other coefficients zero, when \(F=(X^{gb}-1)^2\).

### Locality and uniform bounds

The two increments \(i_j-i_{j-1}\) and \(k_{j-1}-k_j\) sum to nine.
Adding \(r\) to the first group and leaving eight labels in the center gives sizes \(10,9,\ldots,9,8\), including \(g=4\).
The group numbers run in increasing order on the left and decreasing order on the right, with both \(r\) and \(1\) in the first group.
This puts each prescribed entry inside one group and gives enough spare labels even at the minimum rank.
Since \(C_0H\ge1\), minimality of the power of nine gives \(4C_0H+1\le m<9(4C_0H+1)\).
Thus \(b=9m\le81(4C_0+1)H\) and \(G=mr=gb\).
The \(l\) times from \(l\) through \(2l-1\) suffice even for the longest list.

For any fixed label, each run has length \(l\) and visits each bin at most once.
Counting shared turning points twice still gives at most four visits per bin per label, hence at most forty slots per bin.
During the list calculation the bin number is exactly the time, independently of both boundary choices.
Successive times stay in adjacent bins.
If \(a\) and \(a+1\) belong to the same group, then \((4l,a)\) and \((0,a+1)\) both use its bin zero.
Across increasing groups the bins are \(2l,0\), and across decreasing groups they are \(0,2l\), consecutive in the temporary order in either case.
The wrap from \((4l,r)\) to \((0,1)\) uses bin zero of group one twice.
Placing the former first there and reversing the entire list gives the terminal slot needed for the rotation and preserves every distance.
Thus the permutation displaces each item by at most \(79\) slots even with the worst ordering of two full neighboring bins.

There are at most forty operations in a bin because distinct times use different copies and each operation occupies at least one slot.
Bringing two slots together inside the bin and undoing the exchanges takes at most \(2\cdot38\) exchanges.
The intervening operation costs at most \(29\) twists, so \(77\cdot29\) bounds the total for one list operation.
The inverse partners and exchange correction checked above fit even at a bin boundary.
Each complete implementation restores all temporarily borrowed slots outside its intended action.
After empty bins are removed, two bins seven indices apart have at least six intervening slots.
Enlarging each bin by two slots on either side therefore leaves disjoint color intervals within a class.
The extra color pair at the right end accommodates the terminal partner.
Serial execution inside a bin and padding shorter schedules by idle rounds gives at most \(7\cdot40\cdot77\cdot29\) layers for the lists.
The terminal rotation can run separately.

At width \(80\) an item crossing two boundaries would have to move at least \(81\) slots, since every intervening interval has full width.
Equality of the counts on the two sides of each cut before and after the permutation balances the two crossing directions.
Each item crosses at most one cut, so the matchings have disjoint endpoints across all cuts.
After processing alternating cuts the unmatched items are back at their original positions, so the second set of matchings still acts on the intended items.
This also covers a short final interval.
Ordering by successive adjacent exchanges on \(n\) slots costs at most \(\binom n2\) exchanges.
Together the two passes and the final ordering take at most \(2\binom{160}2+\binom{80}2\) parallel exchange steps.
Within a step the exchanges with first slots congruent modulo seven have disjoint enlarged intervals since each uses at most six successive slots including both margins.
Hence one may bound the total depth by
\[
  D=7\cdot40\cdot77\cdot29+33+
        7\cdot29\left(2\binom{160}2+\binom{80}2\right).
\]
Each twist takes \(h(h-1)\le12\) adjacent moves on its own interval, so disjoint twists fit into twelve rounds.

The even twists starting at \(2i\) and \(2i+2\) illustrate why disjoint colors alone do not ensure disjoint coordinate supports.
The words commute on the original entries because they use disjoint intervals and restore the colors, so they commute on the quotient.
Starts in one residue class modulo eight are separated by at least four pair slots and give disjoint coordinate supports.
Each such class and its inverse have maximum absolute row sum at most three and scalar bandwidth at most three in interleaved coordinates.
Multiplying at most \(8D\) classes in either direction gives row sum at most \(3^{8D}\) and bandwidth at most \(24D\).
An integer \(C\) dominating these bounds and \(81(4C_0+1)\) suffices for all the assertions.

### Records and the two restricted gaps

At multiplicative measure at most two, the coefficient bound \(2\binom ji\) in degree \(j\) includes the leading coefficient.
The constant two supplies a competitor at every bound, so the finite sets give positive minima and failure of the full gap forces strict decreases at unbounded degrees.
At a strict decrease the minimizer is primitive and monic up to sign, since larger content or leading modulus would cost at least \(\log 2\).
A zero root can be removed at the same measure, and a nonzero constant coefficient has modulus at most the multiplicative measure, hence equals one in modulus.
A proper factorization would yield a lower-degree integer factor of positive measure at most the minimum by additivity and nonnegativity.
For shrinking records the strict Smyth threshold eventually gives equality with the reverse polynomial.
Neither \(1\) nor \(-1\) can be a root of these irreducible positive-measure polynomials.
Inversion therefore pairs the roots without fixed points and the resulting degrees \(2g\) eventually have \(g\ge4\).

I also checked the degree descent for a root \(\alpha\) of an input record \(Q\).
If \(L=\mathbb Q(\alpha^n)\) were proper in \(K=\mathbb Q(\alpha)\), all extensions of a fixed embedding of \(L\) would give the same modulus on \(\alpha\).
Their positive log contributions add to the positive log contribution of \(\eta=N_{K/L}\alpha\).
Each embedding of \(\mathbb Q(\eta)\) is counted \([L:\mathbb Q(\eta)]\) times, giving a lower-degree unit with \(0<m(\eta)=m(Q)/[L:\mathbb Q(\eta)]\le m(Q)\), impossible even at equality.

For irreducibility the decisive comparison is at the same degree.
If \(\beta^3=\alpha\) in \(K\), then \(\beta\) is integral by monicity of \(Q(X^3)\) and \(K=\mathbb Q(\alpha)\subseteq\mathbb Q(\beta)\subseteq K\).
Summing over the same embeddings gives \(m(Q_\beta)=m(Q)/3>0\) for the minimal polynomial \(Q_\beta\) of degree \(2g\), contradicting (9).
A reducible cubic has a root, so \(X^3-\alpha\) is irreducible over \(K\).
The relative norm of a root is \((-1)^3(-\alpha)=\alpha\), and the norm of a cube would be a cube.
This preserves the noncube condition at each step.
The new generator recovers the old one by cubing, so absolute degrees triple to \(2g\,3^j\), the entire degree of \(Q(X^{3^j})\).
Taking \(3^j=b\) proves irreducibility for every exponent used in the construction.

The logarithm is integrable even at circle zeros, and the substitution \(X\mapsto X^b\) traverses the circle \(b\) times with the compensating factor \(1/b\).
Thus the two restricted classes receive positive measures \(2m(Q)\) and \(m(Q)\), respectively, tending to zero if the unrestricted gap fails.
In the reverse direction each polynomial belongs to the original integer domain.
The constants are fixed before varying the record.
Distinct roots above one input root merge under the \(b\)-th power, so the irreducible output loses the record property.

### Evidence and limits

I checked the selected decisions in C1017 v1 and v2, C933 v35 and C231 v1 and compared their listed reviews only at the indicated interfaces.
R515 is self-review.
The calculation here uses the four-label argument of v2 and has no dependence on its separate estimate for the total length of a word on shrinking records.

I accept the Haar normalization in Den09 v1, Section 1, pages 1–2, and the centered Jensen formula in Hay59, Part I, Section 1.2, pages 3–4, (1.2), at the recorded inspection scope.
After removing zero roots the center value supplies \(\log|a|+\sum_j\log|\alpha_j|\), and the interior corrections cancel precisely the negative root logarithms.
The resulting root sum is the deduction in the Den09 unit and agrees with Smy08, including constants.
No height normalization enters.
I accept the reciprocity theorem of Smy71, printed page 169, for nonzero algebraic integers other than one with \(M<\theta_0\), where \(\theta_0>1\) solves \(\theta_0^3-\theta_0-1=0\).
The recorded endpoint issue for its auxiliary coefficient lemma lies outside the application in the inspected proof.
I found the cited source evidence sufficient for these uses.
I used the local source inspections without a new audit of the original publications.
This finding covers the intermediate proof only and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1017 v4 statement](../../claims/Yin_C_G1017_v4.md#statement) | I checked all quantifiers, the two restricted classes and the meaning of a layer. |
| [Finding](#finding) | [Cyclic shift](../../claims/Yin_C_G1017_v4.md#cycle) | I checked the rotation, the Laurent determinant, every lag and the partition. |
| [Finding](#finding) | [Copies](../../claims/Yin_C_G1017_v4.md#time) | I checked the signed lists, the choice of the power of nine, the order in (5) and the block determinant. |
| [Finding](#finding) | [Linear order](../../claims/Yin_C_G1017_v4.md#line) | I checked both boundary choices, the last slot, the occupancy bound and all closing transitions. |
| [Finding](#finding) | [Parallel operations](../../claims/Yin_C_G1017_v4.md#parallel) | I checked positive words, simultaneous color intervals, permutation routing and both matrix bounds. |
| [Finding](#finding) | [Measure and irreducibility](../../claims/Yin_C_G1017_v4.md#power) | I checked the substitution, cubic tower, two gap equivalences and the loss of degree under powering. |
| [Finding](#finding) | [C1017 v2 statement](../../claims/Yin_C_G1017_v2.md#statement) | I used the precise color intervals, moves, quotient and product over both embeddings. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G1017_v2.md#coordinates) | I checked (3), the partial sums and the supports of the integral symplectic shears at rank G. |
| [Finding](#finding) | [Positive words](../../claims/Yin_C_G1017_v2.md#positive) | I checked all inverse partners, the corrected exchange and the terminal rotation. |
| [Finding](#finding) | [Integer parameters](../../claims/Yin_C_G1017_v2.md#integers) | I checked (4) and (5) as bounds on abstract operations on four labels, before converting to twists. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, degree and shape of shrinking records, and same-degree minimality. |
| [Finding](#finding) | [Circle integral](../literature/Den09/Yin_U001.md#mahler-measure) | I used Haar probability, the natural logarithm and integrability at circle zeros. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation with all multiplicities and the leading coefficient. |
| [Finding](#finding) | [C1017 v1 definitions](../../claims/Yin_C_G1017_v1.md#statement) | I specialized (1) and (2) to conductor six and retained equal factors. |
| [Finding](#finding) | [Invariant line](../../claims/Yin_C_G1017_v1.md#moves) | I checked transport of the prefix differences and the quotient of the sum kernel. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the degree and embeddings at conductor six. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the sign and the treatment of boundary zeros in (1.2). |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the convention for arbitrary integer competitors, including constants. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and the excluded roots. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published proof inspection. |
| [Finding](#finding) | [Smyth applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the endpoint qualification for the auxiliary lemma. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) through (19) only for the degree preservation assertion about input records. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1017_v4.md#origin) | I checked the scope of the comparison with v2. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the domain, normalization and alternatives for the equivalences only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the stated research context only. |
| [Finding](#finding) | [Full products](../../strategies/Yin_S_G0081.md#relative) | I checked the distinction between an individual embedding and the full product as context. |
| [Finding](#finding) | [R3106](Yin_R_G3106_v1.md#finding) | I compared the prior coverage of the v2 shears, positive words and four-label calculation. |
| [Finding](#finding) | [R3107](Yin_R_G3107_v1.md#finding) | I compared the independent v2 checks of the endpoints, signed entries and embeddings. |
| [Finding](#finding) | [R3105](Yin_R_G3105_v1.md#finding) | I compared the coverage of the flag and complete product in v1. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the earlier inspection of the reduction to (9). |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the scope of the self-review of the embedding product. |
