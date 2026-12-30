---
author: Yin
---

# Four determinant rows, common division and the two Graeffe sections

## Finding

At 2026-12-30T08:52 UTC I found the full statement and argument of [C994 v1](../../claims/Yin_C_G0994_v1.md#statement) valid under the stated hypotheses.
The reviewed working file comprises all 467 lines with SHA-256 `A5D03471907B71F7B09FA91B16C995C822B9A5F406CA89AD5BCDA97E8188C3FE`.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical passages of its fixed inputs before consulting their selected decisions, source evidence and review findings.
I received no proof discussion, defense or earlier verdict on this candidate.
This finding covers the intermediate claim, its examples and the assertions surrounding the open question.
It makes no Task assessment.

### Determinants and full common division

Expanding \(T_1-T_2\) cancels the terms containing \(f_1f_2\) or \(g_1g_2\) and leaves \((f_1g_2-f_2g_1)(f_3g_4-f_4g_3)\).
If a minor vanishes, its product vanishes, so the other two agree up to sign and vanish together if either vanishes.
Assume henceforth in the reduction that all three products are nonzero.

For each rational prime divide the relation by its smallest common prime power and reduce in \(\mathbb F_p[z]\).
A unique minimum would leave exactly one nonzero term.
The same argument for a primitive irreducible \(\pi\) uses \(\mathbb Q[z]/(\pi)\).
Thus the three residual exponents at either kind of prime are \(0,0,d_w\) in some order, including three zeros.
Positive contents multiply by Gauss's lemma, so the full gcd is \(gG\) up to sign and \(T_i/(gG)=r_iA_i\) with \(A_i\) primitive.
The integers \(r_i\) are pairwise coprime, and each pair of the \(A_i\) has a rational polynomial Bézout identity that remains valid over \(\mathbb C\).
The residual exponents sum to \(d_w\) and have finite support.
They give \(\mathcal D=\log(r_0r_1r_2)\) between \(\log H\) and \(3\log H\), and additivity on the primitive product gives both formulas for \(S\) in (2), including the subtraction of \(3m(G)\).

Two proportional products have rational ratio and force the third onto the same line.
Coprimality and primitivity then leave three signs.
I get \((n-1,-1,-n)\) in the constant example, confirming that \(H=n\) can grow at \(S=0\).
For three distinct directions common division and separate nonzero rescalings preserve distinctness.
The rank is two and \((-r_0,r_1,-r_2)\) generates the integral kernel, so C345 v1032 (1) gives \(H\le C_0(1+S)e^S\) with the reduced measures.
Taking logarithms and using \(\mathcal D\le3\log H\) gives the second bound in (3).
For \(S<\log H\) one may replace \(\log(1+S)\) by its upper bound \(\log(1+\log H)\) in the logarithmic inequality.
For \(S\ge\log H\) equation (11) follows from \(H,C_0\ge1\).
In the example with primitive \(W\) I obtain \(W^2(q^2z^2,1,1-q^2z^2)\), so removing \(W^2\) and the first content leaves \(H=q^2\) and \(S=2\log q\) from the last leading coefficient.

### Signed powers and the two levels

Irreducibility and positive measure exclude torsion roots, and the constant term excludes zero.
Inverse pairs give even degree and root product one.
Degree preservation for every positive exponent gives \(d\) distinct conjugates of \(\alpha^j\), closed under inversion.
Thus \(F_j\) is their monic integral minimal polynomial, has constant one and has measure \(j\mu\).
A shared signed root at indices \(i,j\) would give a shared root after squaring, hence \(F_{2i}=F_{2j}\) and \(2i\mu=2j\mu\).
At equal indices opposite signs would contradict injectivity of squaring on the powered roots by degree preservation at \(2i\).
Both divisor signs occur even for a prime power.
At each fixed level the distinct indices and signs therefore give four pairwise coprime factors and two nonconstant coprime products \(X,Y\) with constant one and equal degree.
This uses no disjointness between levels, where the index \(q\) recurs for even \(q\).

For \(p\mid q\) pair \(\ell\mid R/p\) with \(p\ell\).
The signs are opposite and \(j=aq/(p\ell)\) gives \(1+v_p(j)=v_p(q)+v_p(a)\).
The full-list congruence applies in either orientation, also for \(p=2\).
Equivalently, writing \(j=p^h j_0\) with \(p\nmid j_0\), the integral companion matrix raised to \(j_0\) and exponent parameter \(h+1\) give the two characteristic polynomials in MP10.
Reversal preserves this coefficientwise congruence.
Multiplying once over the pairs and then combining coprime moduli gives \(Q_1=q\) and \(Q_2=q\gcd(2,q)\).
For odd \(q\) the divisor set stays that of \(R\) even at \(a=2\).
The full sum of measures at one level is \(aq\mu\sum_{\ell\mid R}1/\ell=a\eta\) before including the signed copies.
Reflection preserves the mean and multiplication by \(z\) costs zero, yielding \(M_a=2a\eta\) and total \(6\eta\).

### Sections and surviving contents

Suppress the level index and use subscripts \(0,1\) for the even and odd sections of a factor.
Multiplication gives \(L=U_0V_0-tU_1V_1\) and \(K=U_1V_0-U_0V_1\).
Thus \(X+Y=2L(z^2)\) and \(X-Y=2zK(z^2)\), with \(L(0)=1\) and \(K\ne0\) by distinctness.
In particular \(J=1+2\operatorname{ord}_0 K\) is positive and odd even when the linear coefficient vanishes.
Each root contributes \((1-\beta^jz)(1+\beta^jz)=1-\beta^{2j}z^2\), with positive Graeffe sign in even degree.
Every divisor contributes once to \(XY=N(z^2)\), and \(F_1=P\).
Injectivity of substitution and invariance of probability arclength under squaring give (7) and \(m(N)=M\).

A common zero of \(L^2,tK^2\) would be nonzero and either square root would annihilate \(X,Y\).
Thus \(N=L^2-tK^2\) is coprime to both \(L^2\) and \(tK^2\).
The latter two have different constant terms, one and zero, so their independence and the relation give three distinct directions.
The primitive representatives \(L^2,t(\operatorname{pp}K)^2,N\) have relation coefficients \(1,-n^2,-1\), height \(n^2\) and total measure \(2m(L)+2m(\operatorname{pp}K)+M\).
Writing \(U=V+QW\) yields \(X-Y=Q(D(z)-D(-z))\) for \(D=WV_-\).
The odd coefficients on the right are twice integer multiples of \(Q\), so comparison with \(2zK(z^2)\) gives \(Q\mid n\) without losing a factor at two.
Inserting zeros between coefficients preserves content, giving contents \(2,2n\) for the sum and difference respectively and \(2n\mid|\delta|\).

The internal minors are \(X_1-Y_1\) and \(z(X_2-Y_2)\), so \(T_0=4z^3K_1(z^2)K_2(z^2)\) and \(c_0=4n_1n_2\).
Each cross minor at zero equals \(-1\) in the specified order.
Hence \(T_1(0)=T_2(0)=1\), \(c_1=c_2=g=1\) and \(G(0)\) can be chosen equal to one.
The nonzero \(T_0\) vanishes there, and (1) excludes proportionality also between \(T_1,T_2\).
After all common division \(A_1(0)=A_2(0)=1\) and \(A_1-A_2=4n_1n_2 A_0\).
The order of \(A_0\) is \(J_1+J_2+1\) with coefficient \(\delta_1\delta_2/(4n_1n_2)\).
Thus \(H=4n_1n_2\) is divisible by \(4q^2\) for odd \(q\) and \(8q^2\) for even \(q\), including \(q=2\).
Using \(H\ge4q^2\) in (11) is legitimate since \(x-\log(1+x)\) has derivative \(x/(1+x)\ge0\) for \(x\ge0\).
This gives (6) uniformly in \(P\).

### Primitive costs and normalization over a field

C917 v22 (3) takes the rows \((X,Y),(1,1)\) with clearing integers one and multipliers \(1,\varepsilon\) of zero cost over \(\mathbb Q\).
The discrepancy has absolute norm \(|\delta|\), and the four entry costs sum to \(M\).
The first sum is nonzero for both signs.
The second costs \(\log 2\) for the plus sign and is identically zero for the minus sign, when the estimate omits it.
For \(x=|\delta|e^{-M}\) this gives \(m(X+\varepsilon Y)\ge b_0x-1-M-\log 2\).
Passing to \(L\) or \(\operatorname{pp}K\) subtracts respectively \(\log 2\) or \(\log(2n)\), each at most \(\log x+M\).
The maximum of \(\log x-b_0x/2\) occurs at \(2/b_0\), so both costs satisfy (9) with absolute constants.

For the quadratic example the positive inverse conjugates remain distinct under every positive power.
The trace recurrence gives \(s_2=7,s_5=123,s_{10}=15127\).
I get ascending coefficient lists \((1,-15130,45383,-15130,1)\) and \((1,130,863,130,1)\) for \(U_1,V_1(-z)\).
The odd coefficients of their product are \((-15000,-7172400,-7172400,-15000)\).
Their gcd is \(600\), and \(\delta_1=-30000\).
The primitive coefficients begin with \(-25,-11954\), so normalization to first coefficient one introduces a denominator.

At radius \(e^{-1/J}\) the ordered pair \(Y,X\) in C917 v5 (1) has first difference \(\delta/e\).
Both constants are one, so Jensen bounds the sum of the dilated measures between zero and \(M\), including circle zeros.
Dropping the nonpositive correction and enlarging the exponential gives (12).

For every allowed \(k\), integrality is required of \(Z\), and the relation coefficients need only be nonzero in \(k\).
The first nonzero coefficient remains one at every embedding, so removal of any initial monomial gives a nonnegative individual measure.
The two nonzero scalars and independence of \(X,Y\) give a third distinct direction.
If \(Z(0)\ne0\), normalization gives \(u+v=1\).
For \(x=(X,Y,Z)\) the relation \(uX=-vY+Z\) also holds on \(y=(1,1,1)\).
The comparison series are integral and zero-free, \(r=0\), and \(AF-B=X-Y\) has finite order \(J>2r\).
C972 v2 (1) at \(s=1/J\) has zero comparison height and zero logarithmic penalty.
If \(Z(0)=0\), then \(u=-v\) and \(u\delta=1\).
The row \((X,Z,Y)\) has \(X=\delta Z+Y\) and \(Z=z^J+O(z^{J+1})\), so C972 v2 (3) applies with \(r=J>0\) and \(rs=1\) whenever this normalization is integral.

In both cases the row maximum dominates the fixed pair at every embedding.
Consequently \(h_{1/J}(X,Y)\ll1+M+\mathbb E_\sigma m(Z^\sigma)\).
Combining this with (12) proves (10) with constants independent of the field degree.
Taking the smaller positive coefficient and larger error constant gives common constants in (9) and (10).
The maximum dominates the mean, and the argument gives no such conclusion for a prescribed embedding.

### Growth, records and consecutive powers

The divisor sum is at most \(1+\log q\), so \(q\to\infty\) and \(q\mu\to0\) imply \(M_a=o(\log q)\) uniformly over both levels.
Then \(qe^{-M_a}=q^{1-o(1)}\) dominates \(1+M_a\), and \(|\delta_a|\ge2q\) gives both growth assertions.
Nonnegativity and the exact sum \(6\eta\) give the equivalence with \(\eta\to0\) for simultaneous smallness of all eight entries.
For prime \(q\) the sum over divisors gives \(\eta=(q+1)\mu\).

The record implication uses the minimum over all nonzero integer polynomials through each degree.
The coefficient bound at \(m\le\log 2\) gives attainment, so failure of the unrestricted gap forces infinitely many strict decreases to zero.
Below \(\log 2\) a minimizer at a decrease is monic up to sign, has no removable zero and has unit constant term in absolute value.
A proper factorization would give a lower-degree positive competitor.
Smyth's strict threshold eventually gives reciprocity with constant one.
For a degree drop to \(L=\mathbb Q(\alpha^n)\), all extensions of an embedding of \(L\) have the same modulus on \(\alpha\).
Thus the unit \(\gamma=\operatorname{N}_{\mathbb Q(\alpha)/L}\alpha\) satisfies \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\), contradicting strict decrease even at equality of measures.

The reduced full-support rational relation meets the unit gcd condition of C345 v1036.
A contradiction via that test requires three distinct directions with \(0<S\to0\).
The zero classification allows signs, monomials and repeated cyclotomic factors.
If all nonzero roots of a primitive entry are torsion, a common multiple of their orders and a sufficiently large exponent give divisibility into a power of \(z(z^m-1)\) over \(\mathbb Q\), hence over \(\mathbb Z\) by primitivity.
This includes monomials and constants and forces measure zero.
Thus (6) forces a nonzero nontorsion root in a reduced entry for large \(q\).

For consecutive exponents the total is \(2(4q+6)\mu\).
At a zero of a first column entry the other term of its minor is nonzero by signed disjointness.
Each minor has the form \(D(z)-D(-z)\), so the common \(4z^2\) in the three products shifts valuations equally and cancels in (2).
For distinct indices the indicated absent factor has minimum exponent zero in the products, and the matching containing \(\Delta_{ij}\) gives maximum exponent at least \(\operatorname{ord}_\pi\Delta_{ij}\).
Its contribution has the stated lower bound, which can be zero when \(m(\pi)=0\).
Pairwise nonproportionality is a hypothesis of the divergence question.
The consecutive calculation leaves divergence of \(\mathcal D\) open and gives no choice of indices with small surviving measure.
On a bounded-discrepancy subsequence the rational test still bounds \(S\) away from zero whenever \(S>0\).
The unrestricted gap remains open.

### Source evidence and scope

I found the recorded sources adequate for the stated uses.
The bindings distinguish the fixed mathematical inputs, the literature passages and the earlier evidence for those inputs.
I checked the selected decisions and their review coverage at the indicated interfaces.
For C345 v1032 and v1036, C917 v22 and v25, C972 v2 and C933 v35 the mathematical texts before assessment, with LF endings and one final LF, match the digests in their selected findings.
I used the retained source inspections and the established input results at these scopes without reopening the original publications or repeating every underlying proof.
The determinant expansion and the specialized root products are direct calculations.
This is a mathematical review without proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0994_v1.md#origin) | I checked the mathematical description of the shift and its role in the height estimate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0994_v1.md#statement) | I checked all three parts, equations (1)–(10), the exceptional cases, uniform constants and sequence quantifiers. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0994_v1.md#division) | I checked the signs, both types of valuation, full cancellation, (11) and both examples. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0994_v1.md#powers) | I checked the signed lists, all prime powers, both levels and the measure totals. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0994_v1.md#sections) | I checked both parities, the Graeffe sign, coprimality, the primitive relation and divisibility at two. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0994_v1.md#height) | I checked all six minors, the first coefficient after division, the exact height and the lower bound. |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0994_v1.md#cost) | I checked both sums, zero cost, content removal, absorption and the quadratic example. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0994_v1.md#fields) | I checked (12), both initial orders, the comparison hypotheses and uniformity of the average and maximum. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0994_v1.md#limits) | I checked both growth regimes, strict records, the rational test and the surviving nontorsion root. |
| [Finding](#finding) | [Consecutive powers](../../claims/Yin_C_G0994_v1.md#open) | I checked the total, common divisibility, the conditional factor estimate and the open quantifiers. |
| [Finding](#finding) | [Relation height](../../claims/Yin_C_G0345_v1032.md#statement) | Equation (1) applies to the distinct reduced directions and their primitive signed relation. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) supplies the full coefficient congruence with one extra digit at every prime. |
| [Finding](#finding) | [Matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 Theorem 1.1(ii) on printed page 184 applies to the indicated integral matrix power. |
| [Finding](#finding) | [Divisor pairing](../../claims/Yin_C_G0917_v25.md#mixed) | The pairing after (16) gives the uncanceled divisor sum and opposite signs for each prime of the fixed radical. |
| [Finding](#finding) | [Cost convention](../../claims/Yin_C_G0917_v22.md#statement) | An identically zero form contributes zero cost and requires no logarithmic integral. |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G0917_v22.md#comparison) | Equation (3) permits both unit multipliers, unit clearing factors and a vanishing second sum. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | The first inequality of (1) applies to the equal-degree pair with unit constants at the smaller radius. |
| [Finding](#finding) | [Field bounds](../../claims/Yin_C_G0972_v2.md#statement) | Equations (1) and (3) apply respectively to the constant comparison and the positive initial order over arbitrary number fields. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9) includes all competitors of the same degree and the norm descent handles equality. |
| [Finding](#finding) | [Rational lines](../../claims/Yin_C_G0345_v1036.md#statement) | The gap concerns the unweighted sum after removal of the common gcd and permits the zero case. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | The total natural logarithm uses Haar probability, the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 gives multiplicativity for positive integer contents and the primitive product rule. |
| [Finding](#finding) | [Hun74 ideals](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 give a polynomial combination equal to one over the rationals. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | The root-squaring convention contributes positive sign in every degree used here. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, formula (1.2) applies after monomial removal and includes boundary zeros. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict threshold on page 169 applies to the eventual monic irreducible minimizers in C933. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | The inspection of pages 169–175 supports the reciprocity input with its endpoint qualification. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | The page 322 qualification includes repeated factors in the zero case of C345 v1036. |
| [Finding](#finding) | [R2615](Yin_R_G2615_v1.md#finding) | The selected review covers the primitive kernel and uniform height estimate of C345 v1032. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | The selected review covers the coefficient contraction in C911 including the prime two. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | The matrix argument and the MP10 attribution were checked for C345 v206. |
| [Finding](#finding) | [R1544](Yin_R_G1544_v1.md#finding) | The mixed-product check covers the local valuations and uncanceled total of C917 v25. |
| [Finding](#finding) | [R2518](Yin_R_G2518_v1.md#finding) | The current C917 v22 comparison is covered through the case of a zero form. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | The first inequality of C917 v5 is covered through the boundary logarithms and coefficient weights. |
| [Finding](#finding) | [R2634](Yin_R_G2634_v1.md#finding) | Both order cases of C972 v2 have coverage for the uniform embedding estimates. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | The C933 v35 record argument is covered through descent by the relative norm. |
| [Finding](#finding) | [R2619](Yin_R_G2619_v1.md#finding) | The review of C345 v1036 covers full support, common factors and the zero alternative. |
