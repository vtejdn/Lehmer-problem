---
author: Yin
---

# Independent review of the bordered tensor square in C994 v2

## Finding

At 2026-12-30T14:40 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0994_v2.md#statement) or any argument of the fixed working candidate Yin_C_G0994_v2.
The SHA-256 of the entire file was `823DB586AE14D8B35D4C032D71CE82BB1C0791DC67951C44C2FD05D83C442D62`.
Sheng Yin is the human record author.
I worked as a separately assigned Codex reviewer in a fresh context and took no part in developing the proof.
I received the fixed input, the scope of the research and the review instructions.
I formed my initial findings from the candidate and the cited mathematical passages with assessments withheld, without proof-development dialogue, author defenses or a prior verdict on this candidate.
I then checked the relevant input decisions, review evidence and cited local source passages.

The conclusion includes cancellation at every mixed product other than one, survival of the squares, the uniform phase test and the obstruction for ordinary traces.
The quartic demonstrates that other zeros can remain.
The argument leaves open the simultaneous upper bound for the three residual factors on shrinking records.
This is an intermediate proof review and gives no Task verdict.

### Hypotheses on the record

I used the monic strict record convention in (9) of C933 v35.
Bounded measure and bounded degree give finitely many integer coefficient vectors, so the degrees of shrinking records tend to infinity.
The strict decrease excludes a lower-degree positive factor and a removable zero.
The record reduction gives reciprocal irreducible units eventually.
In its degree descent each embedding of the power field has extensions taking the original root to numbers of the same modulus.
Writing \(F=\mathbb Q(a^n)\) and \(z=N_{\mathbb Q(a)/F}a\), this gives \(\log^+|\tau z|=\sum_{\sigma\mid\tau}\log^+|\sigma a|\) for each embedding \(\tau\) of \(F\).
Summing and counting restrictions to \(\mathbb Q(z)\) gives \(\mu=[F:\mathbb Q(z)]m(z)\), so a degree drop would yield a lower-degree positive competitor at most as costly.

Reciprocity identifies the depth in C345 v958 (2) with the least positive exponent \(q\) here and its coefficient with \(p\).
Thus \(q/d\le q|p|/d=o(1)\), which gives both \(2q<d\) and \(0<|qp|<d\) eventually.
Over \(E=\mathbb Q(\mu_\infty)\) the supported alternating group in C995 v1 moves each actual root through at least \(b\) distinct images, with \(b\to\infty\).
The equality \(\mathbb Q(a^q)=\mathbb Q(a)\) makes these images distinct on \(a^q\) as well.
This excludes \(-p-s\in E\) as a value of \(a^q\) simultaneously for every phase.
Equality of two products gives a relation on at most four inverse-pair labels.
Independence in the inversion case and constancy on each block of size \(b>4\) in the oriented case force every signed difference to be zero.
A nonzero formal sum of two signed coordinate vectors specifies both summands up to order, including a repeated one, and cancellation gives precisely the inverse pairs.
For arbitrary admissible inputs a torsion quotient of distinct roots would identify two embeddings on a degree-preserving power.

### The two borders and the common divisor

The cyclic basis gives characteristic polynomial \(P\) and determinant one for \(A\).
The recurrence from \(P(A)=0\) agrees with coefficient division by \(P\) from degree \(d\) onward by reciprocity and is invertible over the integers.
The residues in the partial fractions are nonzero by simplicity and \(a^q\ne-c\).
Expansion at zero gives \(f_0=1\), the intervening zeros and \(f_q=c-p=s\).
At infinity each fraction contributes \(-w_a\sum_{j\ge1}a^{-j}Z^j\), so the negative coefficients are precisely those in (6).
In particular \(d-q>q\) kills all the terms of index below \(q\) in the lower left entry.
Shifting \(j\) by \(q\) in its remaining terms gives \(X^qT\), while the two opposite shifts cancel in the lower right entry.

The adjugate gives integral entries after multiplication by \(D\).
Over \(K(X)\) elimination of \(U\) adds \(UM^{-1}J\) to the zero block because the other border is \(-J\).
The single borders consequently give \(L,N,X^qN,L\) in row order, and multiplying the double border determinant by \(D\) gives \(L^2-X^qN^2\).
This also checks the condensation sign without any assumption that a particular minor is invertible.

Since \(L(0)=1\) and \(N(0)=s\), the factor \(X^q\) contributes nothing to the common gcd.
At every other irreducible factor the minimum order of the three products is twice the smaller order in \(L,N\).
Both \(L\) and \(N/s\) are integral with constant one since \(s\) is a unit.
Their reversals are monic, so every reciprocal root is integral and every constant-one subproduct has integral coefficients.
Uniqueness of the normalized gcd over \(K\) and division there put \(G,V,W\) in \(\mathcal O_K[X]\) without any assumption on ideal classes.
Removing \(G\) makes \(V,W\) coprime, and their Bézout identity persists over a splitting field.
Since \(X\nmid V\), the polynomials \(V^2\) and \(X^qW^2\) are coprime.
Their orders \(0,q\) at zero give linear independence.
The relation with both coefficients nonzero gives the third distinct line and pairwise coprimality.
All three first nonzero coefficients are one, so for \(s=\pm1\) the entries are primitive integer polynomials.

### Local multiplicities

Summing the ordered pairs in the two products of moments gives (7), with the shift on the first factor for \(T\).
Writing \(D=z^{m_\lambda}\delta\) with \(\delta(0)\ne0\) gives \((L,N)=z^{m_\lambda-1}\delta(u,v_1)\) in vector notation.
The common order is \(m_\lambda-1+k\), and subtraction before division gives exactly the last order in (8) since \(X^q=\lambda^{-q}(1-z)^q\).
The orders of \(u,v_1,H_\lambda\) are finite because none of the three products vanishes identically.

At a mixed product other than one, summing both orders of the pair gives \(2w_aw_b\) and \((a^q+b^q)w_aw_b\).
Substitution gives \(H_\lambda(0)=-(a^q-b^q)^2w_a^2w_b^2/(ab)^q\).
Neither equality nor opposition of \(a^q,b^q\) is possible, so \(G\) removes one copy and its square removes exactly two from each product.
At \(a^2\) the single ordered pair gives ratio \(v_1(0)/u(0)=a^q\) and \(k=0\).
The third entry vanishes there, and differentiation gives \(H'_\lambda(0)=q w_a^4+2w_a^2(u'(0)-a^{-q}v_1'(0))\), leaving higher multiplicity possible.
The distinct squares give the integral factor \(\det(I-XA^2)\), disjoint from \(B_0B_1\) and of measure \(2\mu\) by inversion symmetry.

At one the \(d\) ordered inverse pairs give the two stated sums and at least \(d-1\) common copies.
For any other product \(\rho\), the coefficient of \(z^j\) in \(z/(1-\rho+\rho z)\) is \((-\rho)^{j-1}/(1-\rho)^j\) for \(j\ge1\).
This verifies the rule for additional cancellation even if both sums vanish.
Each remaining factor \(1-X\) has zero measure.
Away from \(D=0\) the shared order is exactly the minimum for \(S,T\).

### Leading coefficients, heights and exceptional phases

At infinity the ordered sums in (7) contribute \(-f_{-j}^2\) and \(-f_{-j}f_{q-j}\) at \(Z^j\).
Inversion of the product list and its product one make \(D\) monic reciprocal of degree \(d^2\).
For \(c\ne0\), equation (6) gives \(f_{-(d-q)}=-c\) and \(f_{-d}=-e\).
Vanishing of \(e\) would make \(1/p\) a rational algebraic integer and then force \(s=0\).
For \(d-q\le j<d\), the index \(j-q\) is strictly between zero and \(d-q\).
Thus the first terms are \(-c^2Z^{d-q}\) and \(-ceZ^d\), giving degrees \(d^2-d+q,d^2-d\) for \(L,N\).
Division by the same \(G\) preserves the degree difference, and scaling by \(1/s\) gives leading ratio \(\gamma\) for \(W,V\).
Hence \(B_1\) has degree \(2\deg V-q\), with leading ratio \(\gamma^2\) to \(B_0\), and the top term of \(B_2\) is unchanged from \(B_0\).

Removing any initial monomial leaves constant one at each embedding, so the measure dominates both zero and the log modulus of the leading coefficient.
For these integral leading coefficients the embedding means of the positive logarithms are their absolute heights.
Subadditivity and invariance under inversion then give \(2h(\gamma)\le\mathcal M\), including all finite contributions for the quotient.
Expanding \(c=p+s\) gives (10), and \(|c|=1\) gives \(1/c=p+s^{-1}\) and \(\gamma=s^{-2}\).
For \(|p|=1\) the equation \(|1+s/p|=1\) is equivalent to \((s/p)^2+s/p+1=0\).
For \(|p|=2\) equality in the reverse triangle inequality requires exactly \(s=-\operatorname{sgn}p\).
For \(|p|\ge3\) one has \(|\sigma\gamma|\ge |p|-1/(|p|-1)\ge5/2\) at every embedding.
When the test fails for the two smaller magnitudes, \(x=p+s+s^{-1}\) has nonzero integer norm, so its mean absolute value is at least one.
The numerator multipliers in (10) have magnitudes one and four, and the respective bounds on \(|1-p\,\sigma c|\) are one and five since \(1-pc=1-p^2-ps\).
The denominators in the absolute logarithm bound are at most \(5,34\), so both ratios are at least \(2/17\).
Averaging \(|\tanh(\log t)|\le|\log t|\) at \(t=|\sigma\gamma|\) gives the claimed cost since the mean absolute logarithm is at most \(h(\gamma)+h(\gamma^{-1})\).

For \(c=0\) one has \(s=-p=\pm1\), and \(f_{-d-i}=-f_i\) for \(i\ge0\) with zero coefficients at indices \(-1,\ldots,-(d-1)\).
The second sum starts at \(d+q\) and has coefficient \(-s\) there, while the first starts at \(d\) with coefficient \(-1\).
The shifts give the two exact reversed series and hence \(L^*=-L,N^*=-N\) in degrees \(d^2-d,d^2-d-q\).
Inversion preserves minimum multiplicities, so \(G^*=\pm G\).
The positive sign would force a common zero of \(V,W\) at one.
The negative sign gives reciprocal monic quotients and reversal of all entries in degree \(2\deg V\), including the missing \(q\) positions at each end of \(B_1\).

### The quartic and the ordinary trace

For the quartic the trace discriminant is \(13\) and the negative image of \(u^2-4\) forces the quadratic extension over the trace field.
The root \(b\) on the circle has infinite order since its conjugate \(a>1\) precludes torsion.
Taking moduli and then using this infinite order proves independence modulo torsion, which also separates all powers of the four roots.
I obtained \(J_1+J_2=-3\) and \(J_1J_2=3\), giving \(Q\), and checked the even product \(P(Y)P(-Y)=F_2(Y^2)\).
The nine distinct products give a common denominator \(H\) of degree nine with numerator degrees at most eight.
I recomputed the ten coefficients of \(1/P\) by integer recurrence and convolved the squares and adjacent products with \(H\) through degree eight.
The coefficient lists were \((1,0,0,0,0,1,0,0,0)\) and \((1,1,3,1,1,0,0,0,0)\).
The second polynomial divided by \(X^2\) is \(y^2+y+1>0\) for real \(y=X+X^{-1}\), excluding common roots with \(1+X^5\).
This gives \(G=D/H\), and multiplication verifies \(B_2=F_2\Phi_3\Phi_5\).
Any proposed rational power relation for a zero of \(W\) extends under an embedding sending the indicated conjugate to \(b\).
It would put an image zero of this rational polynomial on the unit circle, also when the power exponent \(m\) is zero.
The example tests only this fixed positive measure.

For ordinary traces the logarithmic derivative gives the first nonzero trace \(r=-qp\) after \(t_0=d\).
Reciprocity keeps the extra term \(dr\) in \(U_t\), giving the stated positive constants of all three \(Z_i\).
At a square the pole coefficients \(1,a^q,a^{-q}\) and the simple zero of \(D\) give \(Z_0\ne0\) and ratio \(Z_1/Z_0=1\).
The ratio at zero is \(r^2/d^2<1\), so all three lines are distinct and the square factor survives in \(Z_2\).
Gauss's lemma over \(\mathbb Z\) separates the integer contents from the primitive polynomial gcd.
At a polynomial prime the minimum order in the first two products persists in the triple because the third is their difference.
The full gcd is therefore \(nG_t\), and removing each remaining content gives primitive entries and primitive relation vector \((h_0,-h_1,-h_2)\).
A factor of two entries would divide the third over \(\mathbb Q\), proving pairwise coprimality after division.
The sign choice on \(G_t(0)\) makes all constants positive, and primitivity makes constant-one scaling integral precisely at constant one.

Evaluation gives \(\lambda=r^2/d^2\), so \(1/\lambda\le H_t e^{m(A_0)}\) since \(h_1A_1(0)\ge1\).
The relation bound C345 v1032 (1) gives \(2\log(d/|r|)\le2M_t+\log(1+M_t)+O(1)\).
Equation (5) bounds the left side below by \(\log(1/\mu)-4\log\log(2/\mu)-O(1)\).
For \(M_t\le\log(1/\mu)\) the extra logarithm is of order at most \(\log\log(3/\mu)\), and larger \(M_t\) already gives the claimed lower bound with coefficient \(1/2\).

### Scope of the cost and evidence

The monic integral divisor \(F_2\) gives \(C\) integral with constant one.
At each single embedding additivity gives \(2\mu+2m(V^\sigma)+2m(W^\sigma)+m(C^\sigma)\), with every summand nonnegative.
The maximum is at least the mean, so any sequence with cost tending to zero must eventually use \(c=0\) or the listed torsion phases.
The coefficients lie in \(E\), and the three normalized coprime directions satisfy the full relation required by C978 v8 with relative degree one.
Its positive gap applies because \(2\mu>0\), and for \(s=\pm1\) primitivity gives the integer gcd hypothesis in C345 v1036 as well.
In the proposed special factorization, multiplicities in \(V^2W^2C\) give exactly the additional cost \(\mu\sum_j j m_j\) by the full power formula for \(j\ge1\).
Neither cancellation nor the endpoint test establishes the required upper estimate on a subsequence of every shrinking record sequence.

I checked the selected input decisions and used the reviewed record reduction in [R1890](Yin_R_G1890_v1.md#finding), the coefficient estimate in [R2165](Yin_R_G2165_v1.md#finding) and the supported actions and relations in [R2840](Yin_R_G2840_v1.md#finding) at the scopes above.
Omitting the single later clarification of the hypotheses of (3) and (4) from the mathematical body of C345 v958 reproduces the hash in R2165, leaving (2) unchanged.
I checked the applicable relation and gap findings in [R2615](Yin_R_G2615_v1.md#finding), [R2619](Yin_R_G2619_v1.md#finding) and [R2671](Yin_R_G2671_v1.md#finding).
The extraction condition in R2671 is met by the selected C978 v7 decision and [R2670](Yin_R_G2670_v1.md#finding), whose statement and cone bindings cover the same pre-assessment revision with SHA-256 `684A2FEB2EABA3C1E74BB39DC1C30FF564AD6815173388797D24638A903C94D9`.
I accepted the recorded source evidence for the total measure, absolute height and integer content formula at the passages bound below.
I did not re-audit the original source proofs or the entire transitive proofs of the established project inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0994_v2.md#origin) | I checked the distinction between the earlier content calculation and the present cancellation question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0994_v2.md#statement) | I checked all input conditions, the three normalized entries, (1)–(4), the phase list and both tests. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0994_v2.md#records) | I checked (5), the quantifiers in the choice of phase and uniqueness of products including repetitions. |
| [Finding](#finding) | [Borders](../../claims/Yin_C_G0994_v2.md#matrix) | I checked both recurrences, the partial fractions, the four minors, the determinant sign and integral common division. |
| [Finding](#finding) | [Product multiplicities](../../claims/Yin_C_G0994_v2.md#poles) | I checked (7)–(8), mixed and diagonal evaluations, the derivative, inverse partners and further common zeros. |
| [Finding](#finding) | [Leading coefficients](../../claims/Yin_C_G0994_v2.md#ends) | I checked (9), nonvanishing of the first terms, both degree drops and the height inequality with denominators. |
| [Finding](#finding) | [Phase test](../../claims/Yin_C_G0994_v2.md#phases) | I checked (10), both signs of each exceptional coefficient, torsion sufficiency and the uniform lower bound. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0994_v2.md#reverse) | I checked the two negative shifts, the gcd sign and the common reversal degree when the numerator is one. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0994_v2.md#quartic) | I checked irreducibility, the product list, exact recurrences, factorization and exclusion by extension of embeddings. |
| [Finding](#finding) | [Ordinary traces](../../claims/Yin_C_G0994_v2.md#traces) | I checked the extra constant, diagonal ratio, all contents, (11), the primitive scaling and divergence rate. |
| [Finding](#finding) | [Remaining cost](../../claims/Yin_C_G0994_v2.md#limits) | I checked the simultaneous maximum, the two gap applications and the conditional weighted multiplicity estimate. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I used (9) with all integer competitors and checked the strict decrease and degree descent for every positive power. |
| [Finding](#finding) | [C345 v958](../../claims/Yin_C_G0345_v958.md#statement) | I applied (2) to the minimal polynomial of a nontorsion unit at the depth identified by reciprocity. |
| [Finding](#finding) | [First occupied depth](../../claims/Yin_C_G0345_v958.md#first) | I checked the sign and factor of the unnormalized first power sum in the proof of (2). |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#statement) | I matched the strict record assumptions and the choice of the full cyclotomic base with relative degree one. |
| [Finding](#finding) | [Supported actions](../../claims/Yin_C_G0995_v1.md#actions) | I used the eventual block size and pure alternating permutations over the cyclotomic base on the actual roots. |
| [Finding](#finding) | [Relations on inverse pairs](../../claims/Yin_C_G0995_v1.md#classes) | I checked the exclusion of nonzero relations on four labels in both orientation cases. |
| [Finding](#finding) | [C933 v65](../../claims/Yin_C_G0933_v65.md#condensation) | I compared the sign in (21) with direct block elimination here. |
| [Finding](#finding) | [C978 v8](../../claims/Yin_C_G0978_v8.md#statement) | I checked the integral normalization, joint field, nonproportionality, common divisor, full relation and maximum over embeddings. |
| [Finding](#finding) | [Common division](../../claims/Yin_C_G0978_v8.md#scope) | I checked integrality of normalized subproducts and descent to the coefficient field. |
| [Finding](#finding) | [C995 v2](../../claims/Yin_C_G0995_v2.md#boundary) | I checked the particular quartic and its two real trace values used in the example. |
| [Finding](#finding) | [C345 v1032](../../claims/Yin_C_G0345_v1032.md#statement) | I applied (1) to the primitive signed relation among the three integer trace representatives. |
| [Finding](#finding) | [C345 v1036](../../claims/Yin_C_G0345_v1036.md#statement) | I checked the integer gcd and rational coefficients for the two real phases. |
| [Finding](#finding) | [C994 v1](../../claims/Yin_C_G0994_v1.md#statement) | I checked the earlier role of unequal contents after common division as context. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0994_v1.md#powers) | I checked the formula for the measure of the complete list of positive powers with multiplicity. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used arXiv v1, §1, pp. 1–2 for the natural logarithm, probability normalization, leading coefficient and circle zeros. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I used arXiv v5, §2, p. 4 for the local degrees and normalized absolute logarithmic height over a containing number field. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I used Lemma III.6.11 on pp. 162–163 with positive contents over the integers for the trace products and primitive gcd. |
