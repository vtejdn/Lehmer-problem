---
author: Yin
---

# Independent review of the change in Mahler measure at one crossing

## Finding

At 2026-12-31T12:51 UTC I found no mathematical gap in (1)–(5) or the accompanying assertions of [C1017 v5](../../claims/Yin_C_G1017_v5.md#statement) at their stated scope.
I reviewed the entire working candidate for Sheng Yin as a separate agent with no role in developing the proof.
The SHA-256 of the reviewed file was `C32E299B134C138B617E80A868B5C50E233B0CE28D2051603DD88FC966CC9E59`.
The delegation identified earlier adoptions and the questions to check.
I formed my initial findings from the candidate and the relevant mathematical arguments of C1017 v4, C1017 v2 and C933 v35 before opening assessment histories, source audits or prior review findings.
I then checked the decisions in [v4](../../claims/Yin_C_G1017_v4.md#decision-uniform-depth), [v2](../../claims/Yin_C_G1017_v2.md#decision-positive-words) and [C933 v35](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer), compared their cited reviews at the interfaces below and checked the source evidence.
This finding covers the intermediate claim only.

### The circuit and the determinant

On each copy the extra term in the alternating form under the upper shear is a sum of \(S_{jk}\,dy_k\wedge dy_j\), which cancels by symmetry.
The lower shear adds a multiple of \(dx\wedge dx\), the rotation sends \(dx\wedge dy\) to \(-dy\wedge dx\), and the permutation preserves the sum.
In the two placements the chosen factors are integral and symplectic, so this holds for the entire matrix whenever \(t\) is an integer.

The closing map on the copies is \(L\Pi R\).
All factors producing \(U(S)\) act on earlier transitions.
For every \(1\le a<r\), even \(a=r-1\), the output at \((0,a+1)\) comes from the unrotated pair \((q-1,a)\).
The new forward entry is \(t\) in row \(y_{0,a+1}\), column \(x_{q-1,a}\).
In reverse, \(L^{-1}\) acts first, then \(\Pi^{-1}\) returns that pair to \(a\), where \(R^{-1}\) fixes it.
The new inverse entry is \(-t\) in row \(y_{q-1,a}\), column \(x_{0,a+1}\).
Both positions originally contain zero, and every other entry stays fixed.
The distinction matters because the compressed return map adds \(t(x_a+(Sy)_a)\) in the corresponding row.

Over Laurent polynomials the \(q-1\) blocks \(XI_{2r}\) contribute \(X^{2r(q-1)}\), cancelled by the scalar \(X^{1-q}\) on the last block of size \(2r\).
This gives the return determinant with \(u=X^q\), also for \(q=2\).
The row multipliers \(u^{j-1}\) on each pair cancel the column factors \(u^{1-j}\).
At the crossing, subtracting \(t\) times the first equation in residual form gives \(\eta_{a+1}-\eta_a-t\xi_{a+1}=0\).
The rotation gives \(Z\xi_1=-\eta_r\) and \(Z\eta_1=\xi_r+\sum_k W_{rk}\eta_k\), with \(Z=u^r\).
The unit pivots give the two constant stretches \(y,v\) of the \(\eta\)'s, including a stretch of length one at either extreme.
The zero leading block gives \(\xi_{a+1}=x+Av\), and summing through row \(r\) gives \(x+Cy+(A+E)v\).

In the resulting three by three matrix the cofactors in positions \((3,1)\) and \((3,3)\) are \(-(Z-C)\) and \(Z(Z-C)\).
The row changes \(-t,-tA\) in those columns therefore contribute \(t(Z-C)(1-ZA)\).
The constant part in \(t\) is \(Z^2+1-Z(A+C+E)\).
Since \(C(u)=A(u^{-1})\), the two factors are \(ZP_a(u^{-1})\) and \(P_a(u)\).
Each nonconstant exponent of \(P_a\) lies between \(1\) and \(r-1\), so the correction is supported in degrees \(1\) through \(2r-1\), as is the sum involving \(S\).
This fixes the elimination sign by monicity, preserves constant term one and gives reciprocity by transposition and reversal.
The polynomial identity retains multiplicities at every specialization.

### The measures and the irreducible family

The difference \(k_j-i_j=r-9j\) gives exponents \(9j,2r-9j\), with the central diagonal counted once at \(r\).
All \(k_j\) and the diagonal index exceed \(i_h\), so the crossing sum takes exactly \(j\le h\).
This proves (1) with \(z=u^9=X^b\).

I checked (3) using natural logarithms and Haar probability.
Monicity ensures integrability of the logarithm on the two-dimensional torus by the cited Laurent polynomial input.
For \(d+et\) with \((d,e)\ne(0,0)\) the one-variable formula gives \(\log\max(|d|,|e|)\), including \(e=0\) for \(d\ne0\).
The exceptional zeros of \(f_S(X^q)\) form a finite set.
Real coefficients give \(|e|=|P_a(u)|^2\), and both power changes of variable preserve the probability measure.
Subtracting the integrable \(\log|f_S|\) gives the stated positive part almost everywhere.
Keeping \(\log|e|\) gives \(2m(P_a)\) since \(P_a(0)=1\).
Every one-variable root calculation includes the log absolute leading coefficient and counts roots with multiplicity.

For \(n=3^s\ge9\), the signs at \(-1,0\) and reciprocity give a root outside the circle.
The bound \(4+3\cdot4=16\) after multiplication by \((1-z)^2\) costs zero additional logarithmic measure.
The coefficients below \(g=n-1\) give \(p_h=\sum_{j=0}^h(j+1)z^j\).
Writing \(K=(h+1)(h+2)\), I obtain \(\sqrt{1+K|1-z|^2}-1\) as a lower bound for \(|(1-z)^2p_h|\).
Rationalizing gives a denominator at most \(2h+4\), hence \(|p_h|\ge(h+1)/2\) by continuity also at one.
On the circle \(z^{-g}S_n(z)^2=|S_n(z)|^2\), so the shifted modulus is at least \(9(h+1)^2/4-3\), positive even at \(h=1\).
The leading coefficient \(h+1\) gives \(m(p_h)\ge\log(h+1)\), so (3) yields the average bound \(m_{X,t}(F_{i_h,t})\ge2\log(h+1)\).
Both increases diverge uniformly in the stated range since \(h\ge\varepsilon g\) and the original measure is at most \(\log16\).

For \(t=0,9\), reduction modulo three removes the correction and gives \(S_n(z)=(z-1)^g\) in the residue ring.
Since \(b\) is a power of three, the translate \(F_{i_h,t}(1+X)\) reduces to \(X^{2gb}\).
Its constant coefficient \(n^2-3+t p_h(1)^2\) is \(-3\) modulo nine.
Both translates meet the monic Eisenstein hypotheses, and translation is invertible over \(\mathbb Q\).
Thus the unbounded change at \(t=9\) occurs with two irreducible characteristic polynomials.

### The second placement and the two bandwidths

The added entries are distinct from the original entries and from those for other indices because successive endpoints on each arm differ by four or five.
Their common difference \(r-9j+2\) cancels both reciprocal contributions to \(f_S\).
At \(a=i_h-1\) every larger index exceeds the cut, and the leading square block is zero.
For \(j<h\) the two additions cancel in the prefix, for \(j=h\) only \(D\) enters, and for \(j>h\) both stay out.
The old terms contribute through \(h-1\), including the empty sum at \(h=1\).
Since \(9h-2>9(h-1)\), the leading term is \(-Du^{9h-2}\), and (3) gives \(m_{X,t}(F_{a,t})\ge2\log D\).
For every \(|t|=1\) the reverse triangle inequality gives \(|F_{a,t}(X)|\ge(D-B)^2-2B\) on the circle since \(|Q|\le2B\) and \(|P_a|\ge D-B\).
Here \(D\ge16B\ge16\) gives \(D-B\ge15D/16\) and \(2B\le D/8\), so the modulus is at least \(D^2/4\) and integration gives \(m_X(F_{a,t})\ge2\log(D/2)\).
The unchanged determinant is \(Q(X^b)\) for every \(h\) in the same placement.

Moving the last label of each left interval and the first and third of each right interval simultaneously changes the group sizes from \(10,9,\ldots,9,8\) to \(7,9,\ldots,9,11\).
Group \(j<g\) retains the pair \(i_j-1,k_j+1\) carrying \(D\).
Each group after the first receives the two terms sharing the previous \(i_j\), with partners \(k_j,k_j+2\).
In particular \(k_{g-1}=i_{g-1}+9\) leaves eight central labels, and group \(g\) holds the two incoming terms and the diagonal at \(i_{g-1}+1\).
Each group has at most three terms and enough labels even at \(g=4\).

On the left the moved endpoint joins its successor.
On the right the first four labels have group numbers \(j+1,j,j+1,j\), and the fifth, when present, stays in \(j\).
The next interval starts at \(k_{j-1}\) in group \(j\) for \(j>1\).
The central interval meets \(k_{g-1}\) in group \(g\), and the last transition through \(r\) to \(1\) stays in group one.
These checks cover both endpoints of every interval and the cut \(i_h-1,i_h\).

I checked the four-label calculation using the abstract operations in v4.
The commutator in v2 has zero lower left block because \(b^\top Cb=0\) in its notation.
Removing \(U(e_ke_k^\top)\) gives the indicated block diagonal factor, whose inverse gives the other sign.
The matrix \(A\) fixes \(e_j\) and restricts on \(e_i,e_l\) to a determinant-one block of trace three.
Adding the positive and negative conjugations gives the trace weights with successive ratios in \([2,3]\), so digits at most two and cancellation of consecutive powers give logarithmic length.
Subtracting the original off-diagonal shear after the indicated conjugation gives twice the diagonal coefficient, with one unit step sufficient for odd coefficients of either sign.
These lists can be relabeled within a group.
Their completed upper shears add even at shared indices.
The longest list thus has the stated bounds, and the least eligible power of nine is at most nine times \(4\max(1,N)+1\) for the second placement.
For \(D=4gB\), the bound \(B\le g(1+\max_j|c_j|)\) gives \(q=O(H+\log g)\).

Along each of the four monotone runs one label visits any bin at most once.
The resulting occupancy bound is \(44\), with all labels of one group at time \(j\) in bin \(j\) during the active times.
Closing endpoints meet in bin zero of one group or in facing bins of consecutive groups.
In both placements \((4\ell,r)\) can go first in bin zero of group one and becomes the last pair on reversal.
Pair indices within a bin differ by at most \(43\), and the permutation displaces a pair by at most \(88\) places.
For the inverse the permutation is undone first and each inverse operation stays in its original bin.
The two displacements add to at most \(131\) in either order, giving scalar bandwidth \(2\cdot131+1=263\).
The changed entries use just the closing displacement.
Within each time copy the active groups are disjoint and every elementary matrix and its inverse have entries in \(\{0,1,-1\}\).
Signed row or column permutations preserve this bound, so inserting \(t\) or \(-t\) in the identified zero positions gives precisely the claimed bound.

### Scope and source evidence

The strict record condition in C933 v35 (9) includes all competitors of the same degree.
A positive-measure factor of smaller degree would contradict strict decrease, so \(Q\) is irreducible.
If \(\alpha\) is a root and \(\beta^3=\alpha\) inside \(\mathbb Q(\alpha)\), then \(\beta\) is integral by \(Q(X^3)\) and generates the same field.
Its minimal polynomial has positive measure \(m(Q)/3\) by summing over the same embeddings, contradicting minimality.
Each successive cubic is irreducible in the absence of a root, and the norm of the new root equals the old one.
A cube upstairs would give a cube downstairs, so the absolute degrees triple at each step.
This proves irreducibility for the unchanged determinant in both placements.
Powering by \(b\) merges each fiber, and this reasoning gives neither minimality in degree \(2gb\) nor irreducibility after the change in (5).

The primitive sixth roots satisfy \(T^2-T+1=0\) with discriminant \(-3\), so the two embeddings exchange the colors \(a,d\) with \(d=1-a=a^{-1}\).
In the quotient coordinates of v2 the factor \(d\) cancels in the odd sums and \(ad=1\) in the even increment, including the terminal increment \(-x_G\).
Thus the original word gives the same integral action at both embeddings.
For an integer shear parameter the characteristic polynomial again has integer coefficients, so the product over both coefficient embeddings is its square and has twice its total measure.
The average in (3) counts the polynomial once.
The claim gives no positive twist realization of the added shear, and (5) starts with a prescribed input.
It supplies no sequence of shrinking positive measures.

I found the source evidence sufficient for the uses here.
Den09 v1, Section 1, pp. 1–2 supplies the probability normalization and states logarithmic integrability for nonzero Laurent polynomials.
The root formula is derived in the Den09 unit from Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2), after removing any monomial at zero.
This accounts for integrable boundary zeros and the constant case.
The eight-page author edition of Con26d, Theorem 4.1, pp. 3–4 gives precisely the monic criterion used above.
I relied on the indicated local source inspections and did not independently audit the original publications.
The mathematical checks use no numerical experiments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1017 v5 statement](../../claims/Yin_C_G1017_v5.md#statement) | I checked all parameters, (1)–(5), the two placements and all quantifiers on entries and bandwidth. |
| [Finding](#finding) | [C1017 v5 question](../../claims/Yin_C_G1017_v5.md#origin) | I checked the scope of the unbounded change relative to the original construction. |
| [Finding](#finding) | [C1017 v5 time copies](../../claims/Yin_C_G1017_v5.md#copies) | I checked symplecticity, the ordered return, block pivots and both changed matrix entries. |
| [Finding](#finding) | [C1017 v5 determinant](../../claims/Yin_C_G1017_v5.md#lag) | I checked the wrap signs, unit pivots, two cofactors, reciprocity and multiplicities. |
| [Finding](#finding) | [C1017 v5 original cut](../../claims/Yin_C_G1017_v5.md#prefix) | I checked the exponents and the prefix through the last off-diagonal pair. |
| [Finding](#finding) | [C1017 v5 parameter average](../../claims/Yin_C_G1017_v5.md#average) | I checked integrability, exceptional values of the circle variable, the maximum and both substitutions. |
| [Finding](#finding) | [C1017 v5 example](../../claims/Yin_C_G1017_v5.md#irreducible) | I checked the bounds, uniform divergence and the two Eisenstein translates. |
| [Finding](#finding) | [C1017 v5 added entries](../../claims/Yin_C_G1017_v5.md#placement) | I checked cancellation at both exponents, the leading term and the uniform bound on the circle. |
| [Finding](#finding) | [C1017 v5 groups](../../claims/Yin_C_G1017_v5.md#groups) | I checked simultaneous membership changes, all boundary transitions and the final three terms. |
| [Finding](#finding) | [C1017 v5 locality](../../claims/Yin_C_G1017_v5.md#bounds) | I checked list lengths, scheduling, the last slot and the bounds on entries and scalar bandwidth in both directions. |
| [Finding](#finding) | [C1017 v5 limits](../../claims/Yin_C_G1017_v5.md#scope) | I checked irreducibility under the record hypothesis, both embeddings and the scope of the obstruction. |
| [Finding](#finding) | [C1017 v4 construction](../../claims/Yin_C_G1017_v4.md#statement) | I checked the original quotient dimension, the word and the power substitution. |
| [Finding](#finding) | [C1017 v4 cycle](../../claims/Yin_C_G1017_v4.md#cycle) | I checked the rotation, positions, diagonal and original partition. |
| [Finding](#finding) | [C1017 v4 copies](../../claims/Yin_C_G1017_v4.md#time) | I checked (4) and (5), the elementary alphabet, padding and order of composition. |
| [Finding](#finding) | [C1017 v4 ordering](../../claims/Yin_C_G1017_v4.md#line) | I checked the four runs, facing bins and placement of the rotating pair. |
| [Finding](#finding) | [C1017 v4 original word](../../claims/Yin_C_G1017_v4.md#parallel) | I checked the interpretation of the original permutation and rotation on the quotient. |
| [Finding](#finding) | [C1017 v4 cubic tower](../../claims/Yin_C_G1017_v4.md#power) | I checked the equal-degree competitor and the propagation of the noncube condition. |
| [Finding](#finding) | [C1017 v2 product](../../claims/Yin_C_G1017_v2.md#statement) | I checked the two allowed colors and both factors of the complete product. |
| [Finding](#finding) | [C1017 v2 quotient](../../claims/Yin_C_G1017_v2.md#coordinates) | I checked the cancellation of the color factors in the two conjugate coordinate systems. |
| [Finding](#finding) | [C1017 v2 four labels](../../claims/Yin_C_G1017_v2.md#integers) | I checked (4) and (5), the signed conjugations, trace digits and cost for a diagonal term. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked minimality through the given degree in (9) and the irreducibility consequence. |
| [Finding](#finding) | [Den09 torus integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalization and the stated integrability input in Section 1 of v1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, multiplicity and circle zeros. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis and the treatment of boundary zeros in (1.2). |
| [Finding](#finding) | [Con26d Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the scope of Theorem 4.1 and the prime and constant term conditions for both translates. |
| [Finding](#finding) | [R3109 input review](Yin_R_G3109_v1.md#finding) | I compared the prior coverage of the v4 construction, ordering and strict-record argument. |
| [Finding](#finding) | [R3110 input review](Yin_R_G3110_v1.md#finding) | I compared the prior coverage of the v4 quotient, closing map and cubic tower. |
| [Finding](#finding) | [R3106 input review](Yin_R_G3106_v1.md#finding) | I compared the v2 review of both quotient actions and the signed integer construction. |
| [Finding](#finding) | [R3107 input review](Yin_R_G3107_v1.md#finding) | I compared the v2 review of the complete product and the logarithmic length estimate. |
| [Finding](#finding) | [R1890 input review](Yin_R_G1890_v1.md#finding) | I compared the prior check of the record definition and lower-degree factor exclusion. |
