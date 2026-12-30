---
author: Yin
---

# Independent review of sign changes on a common sparse set in C990 v13

## Finding

At 2026-12-30T06:38 UTC I found no mathematical gap in the full working text of [C990 v13](../../claims/Yin_C_G0990_v13.md#statement), including (1)–(8) and the application to nearly full multiples.
The SHA-256 of the entire reviewed file was `BE0E54AB7A187CE97FF98DB5C91B65132B4A2EC0612B6D94BEC8C5E1CBB8A69C`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed input, the mathematical scope, the roles of the cited results and notice of two later attribution lines in C933 v68.
I formed my initial findings from the candidate and the relevant mathematical arguments before consulting the selected decisions, source evidence or prior findings.
This finding concerns the intermediate claim only.

### One set of positions for the given collection

Fix the sequence of families and ideal collections in (1)–(3) and a fixed \(0<\delta<1\).
The full set of words with \(h\) holes has size \(2^{n-h}\binom nh\), so \(0\le D=o(n)\) by the binomial bound, also for \(h=0\).
The definition of \(r\) gives \(r\ge\mu^{-1/2}\), \(r\mu\le\sqrt{\max(\mu,D/n)}+\mu=o(1)\) and \(D/(rA)\le\sqrt{D/n}\).
In particular \(K,L,T\) and \(\log(n+1)\) are all \(o(A)\), uniformly over the collection and the words.

For any actual support \(E\), eventually \(n-h>0\) and \(0<\mu\le1/10\).
Monic division and irreducibility identify the quotient in C933 v68 with \(O\).
Converting bits to signs doubles and translates the sum injectively on its possible values.
For one class the sites in \(E\) are retained independently with probability \(1/r\).
Theorem 1 (1) bounds the expectation of the largest conditional mass by
\[
 \exp\big(-(n-h)\mu+C(n-h)\mu e^{-c/(r\mu)}\big).
\]
Thus the expected fraction of pairs failing the mass bound in (6) is at most \(1/32\), even with repeated supports among the inputs.
The size violations cost at most another \(1/32\) for every partition, so one partition has combined failure fraction at most \(1/16\).

For this partition and a fixed support, equality of the first signature component preserves the coefficient sum.
Writing \(S_0=0\) and \(S_j=1+\cdots+\alpha^{j-1}\) for \(j>0\), the evaluation change is \(2(\alpha-1)\sum_j(b'_j-b_j)S_j\).
Equality of the second components puts the sum in the specified ideal, proving (4) even for a change involving position zero.
For an ideal of index \(g\) there are at most \(H=(n+1)g\) groups, so groups below the threshold have combined probability at most \(e^{-K}\) under fair signs.
Taking the union over ideals gives a bound \(e^{-4D/r-16}\) per class.
With support fixed, these union events depend on disjoint signs under the uniform law on \(\mathcal U\).
Summing over subsets of at least \(\lceil r/4\rceil\) classes bounds the probability by \(2^r e^{-D-4r}\) on each support.
Averaging over supports first and then conditioning on membership in \(\mathcal F\) costs exactly the reciprocal density \(e^D\) in the upper bound.
Since \(2^r e^{-4r}<1/16\), the fraction of bad pairs is at most \(1/4+1/16\).
Including the failures of (6) leaves at least \(5/8\) of all pairs.
Some single class of size at most \(32n/r=o(n)\) therefore works for at least \(N/2\) inputs simultaneously for every ideal in the collection.
This argument imposes no distributional assumption on the supports or signs in \(\mathcal F\).

### Ideals, divisibility and the number of values

Positive measure excludes \(\alpha=1\) by irreducibility, so \(2(\alpha-1)t\) determines \(t\).
For equal \(t\) the difference vanishes at \(1\) and \(\alpha\), giving divisibility by the monic product \(W\) over the integers.
If these two outputs also have identical support, every coefficient of their difference is even and the same argument applies to the integral half-difference.
For \(MO\), division of \(Z\) by \(X-1\) is integral and its quotient evaluates to \(2t\in2MO\).
Lifting \(t/M\) to an integral polynomial and subtracting \(2M\) times that lift from the quotient gives a multiple of \(P\), proving (5).
The power basis gives index \(M^d\), including \(M=1\).
Bounded degree and bounded measure would bound all root moduli and hence all coefficients, precluding a sequence of positive measures tending to zero at bounded degree.
Thus \(d\to\infty\), and all moduli in the indicated range together have logarithmic count at most \(A/d=o(A)\).
The simultaneous assertion for a single output uses the least common multiple within that range.

Multiplication by any nonzero \(x\in\mathfrak a\) has determinant equal to the product over embeddings by the invertible evaluation matrix at the distinct roots.
Its image has finite index \([O:xO]\) equal to the absolute determinant and divisible by \(g\) since \(xO\subseteq\mathfrak a\).
This also proves finiteness of the index of any nonzero ideal in this order.
Every value in (4) lies in the ideal, and the product of the bounds on its conjugates is \(V=n^d e^{(n-1)\mu}\).
Consequently \(g>V\) forces \(t=0\) without (3).
For the box count, \(\lceil4/b\rceil\le6/b\) intervals suffice per real coordinate, with two coordinates at one embedding of each complex pair.
For values \(x,y\) in one box, each embedding \(\sigma\) with \(\sigma(\alpha)=\gamma\) satisfies \(|\sigma(x-y)|\le bR_\gamma/\sqrt2\).
A nonzero difference would therefore have absolute norm strictly below \(b^d V\le g\).
This gives at most \(6^d\max(1,V/g)\) values even without any support restriction.
Under (3), \(V/g=n^d e^{U-\mu}\) and \(U\ge\delta A\), proving (7).
C281 supplies the cell method, and the index argument here justifies its use for arbitrary ideals.

### Counting and matching separately at each value

Fix one ideal and retain all replacements in the corresponding group of each selected input.
Each allowed edge has weight \(2^{-k_i}\), and each input contributes at least \(e^{-K}/H\).
For a fixed \(t\), the input and target determine the required evaluation of the new signs on the class.
The incident weight is bounded by \(q=e^{-A+L}\) by (6), yielding at least \(e^{U-K-L}/(n+1)\) values per input including zero.
Conversely an output with any preimage fixes its support, \(k_i\) and its signs off the class.
All its preimages must cancel the same outside evaluation to give zero at \(\alpha\).
They therefore use one atom of the sign law on the same occupied sites, so their combined weight is also at most \(q\).

The total weight is at least \(Ne^{-K}/(2H)\).
By (7), values of weight below \(Ne^{-K}/(4He^{U+T})\) carry at most \(Ne^{-K}/(4H)\) altogether.
Each remaining value has weight at most \(Nq\), giving at least \(e^{U-K-L}/(4(n+1))\) such values.
At each one, selecting an edge and deleting all edges at its two endpoints removes at most \(2q\).
Dividing the threshold by \(2q\) and using \(ge^U=e^A\) gives at least \(Ne^{-K-L-T}/(8(n+1))\) pairs with distinct inputs and distinct outputs.
Both counts of values grow at least as \(e^{\delta A-o(A)}\), so deleting zero preserves their stated rates uniformly.
The class and subfamily are common to the given collection.
Lists of attainable values may vary with the input and ideal, and each matching is for one ideal and one value.
Each edge preserves its own support and all signs outside the class.

### Nearly full multiples and the Salem case

In C990 v11 (1), \(\nu\ge0\) gives \(\mu\sim\lambda\) and \(d\log(2n)/n=o(\rho^2)=o(\mu)\), hence \(n\mu\to\infty\).
The same \(h\) in v11 (2) satisfies \(h=O(A/\log(1/\mu))=o(n)\).
The ordered disjoint pairs correspond bijectively to ternary words by their positive and negative positions.
Each has the required two zero evaluations and even occupied size.
Since \(\mu\ge\lambda\), we have \(-n\mu\le -n\lambda\) and \(\tfrac h2\log(1/\mu)\le\tfrac h2\log(1/\lambda)\), with equality in both for \(\mu=\lambda\).
The error in v11 (2) is \(o(n\lambda)=o(A)\).
Together with \(\log|\mathcal U|=n\log2+o(n)\), this proves (8) and (2) for the full family counted by \(N_h\).

At each nonzero value from the matching assertion the logarithmic loss from \(\log N_h\) is \(o(A)\).
On any one support C933 v68 (1) with retention one bounds the count at the prescribed evaluation by \(2^{n-h}\exp(-A+o(A))\), since \(h\mu=o(A)\).
Subtracting this logarithmic upper bound from (8) leaves at least \(\tfrac h2\log(1/\mu)+h\log2-o(A)\) for the logarithm of the number of supports.
Every counted support occurs among the original zero words because the matched outputs are distinct and the replacements preserve support.
This remains valid for \(h=0\) without guaranteeing growth of the support count in that case.
For a hypothetical Salem sequence tending to one the real expanding root gives \(\nu=0\), and the length condition in v11 (1) still applies.
The argument supplies neither a shrinking sequence nor a uniform positive gap for the original problem.

### Input checks and source limits

I checked the second inequality of C933 v68, Theorem 1 (1), for the maximum taken before averaging over the mask.
In v66 the Gram determinant ratios are nonincreasing squared residual norms bounded below by \(e^{2\mu}\) by reflection, and the Taylor row bound makes the average logarithmic excess tend to zero.
Thus \(p_i\to1-e^{-2\mu}<1/2\).
The update at an omitted index has mass one.
Keeping the central Gaussian on the tails in v68 leaves a residual bounded by \(r(t+\theta)^2\) times the old density in the notation of (8) there.
This retains the factor \(r\) needed in (10).
The nonnegative measurable mixtures satisfy the hypotheses of Tao11, Theorem 1.7.15.
Averaging the absolute Fourier factors gives \(J_{\rho/2}\) as an upper bound, and \(k\) disjoint translated copies give a lower bound \((\mathbb E M_B)^k\) for the expected maximum on their union.
Taking the limit at fixed polynomial, retention and starting set removes the initial cost before any parameters vary.
This yields absolute constants for both applications, including arbitrary supports.

For v11 I checked the prefix cover using \(\beta^p\ge2\) and \(\beta<2\).
The next required sign occurs within \(2b\) sites, so a reversal leaves error below \(2(\beta^{2b}-1)\) and the stated spacing follows, with zero error persisting.
The real radius \(6n\) leaves only \(e^{n\nu}\) in the product of the exponential factors.
For distance to the common fiber each conditional increment has width at most one, so the exponential bound \(e^{nt^2/8}\) and fiber probability at least \(e^{-a}\) give mean distance at most \(\sqrt{na/2}\).
Negation preserves the cube law, and the cost \(h+2j\) in the two distances gives the multiplicity in (4) of v11.
With \(b=\lceil3\log(1/\lambda)\rceil\), the prefix, block changes and distance term are \(o(n\rho)\), and \(1/D\sim\rho\) in v11 notation.
Consequently \(E=(2+o(1))n\rho\), and the binomial estimate at a largest summand gives the simultaneous bounds of v11 (2).

The selected decisions for v68 and v11 and the independent findings R2010 and R2815 cover these uses.
The first 206 lines of v11 reproduce the SHA-256 recorded by R2815.
For v68 I took the text before the assessment and omitted the separating blank line and the two later attribution lines 277–278 in memory.
The resulting 20,143 bytes reproduce the SHA-256 recorded by R2010.
Those two lines concern the increment argument outside (1).
The parity construction in v12 serves only as context.
I checked the cited local source evidence for the total measure, positive mixtures, determinant bound and conditional exponential estimate, including the bounded differences attribution in R1663.
I found no unresolved source issue affecting these uses.
I relied on the recorded source inspections without a new examination of the original publications or an independent review of their full proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C990 v13 comparison](../../claims/Yin_C_G0990_v13.md#origin) | I checked the comparison with the parity construction and the role of the two uses of the random subset estimate. |
| [Finding](#finding) | [C990 v13 statement](../../claims/Yin_C_G0990_v13.md#statement) | I checked (1)–(4), all family and ideal quantifiers, both lower bounds, the unrestricted upper bound and uniformity. |
| [Finding](#finding) | [C990 v13 arithmetic](../../claims/Yin_C_G0990_v13.md#arithmetic) | I checked differences, the equal support condition for half-differences, (5), the range of moduli and simultaneous congruences. |
| [Finding](#finding) | [C990 v13 classes](../../claims/Yin_C_G0990_v13.md#classes) | I checked the scales of the losses and the choice of a partition in (6) with supports counted by input. |
| [Finding](#finding) | [C990 v13 signatures](../../claims/Yin_C_G0990_v13.md#signatures) | I checked both signature components, the union over ideals, conditioning and the common class and subfamily. |
| [Finding](#finding) | [C990 v13 cells](../../claims/Yin_C_G0990_v13.md#cells) | I checked the norm and index in the power order, complex coordinates, strict separation, the cutoff and (7). |
| [Finding](#finding) | [C990 v13 matching](../../claims/Yin_C_G0990_v13.md#matches) | I checked both incident weight bounds, the count above the threshold, greedy deletion and removal of zero. |
| [Finding](#finding) | [C990 v13 Salem application](../../claims/Yin_C_G0990_v13.md#salem) | I checked (8), the loss for matched outputs and the number of distinct original supports at each selected value. |
| [Finding](#finding) | [C933 v68 statement](../../claims/Yin_C_G0933_v68.md#statement) | I used only the expected maximum bound in Theorem 1 (1) at retention probabilities \(1/r\) and \(1\). |
| [Finding](#finding) | [C933 v68 proof](../../claims/Yin_C_G0933_v68.md#proof) | I checked the central density and the residual factor in (8). |
| [Finding](#finding) | [C933 v68 integrals](../../claims/Yin_C_G0933_v68.md#integrals) | I checked the updates across gaps and the absolute error estimate in (9)–(11). |
| [Finding](#finding) | [C933 v68 binary digits](../../claims/Yin_C_G0933_v68.md#random) | I checked the binary Fourier bound and disjoint replication for the expected maximum. |
| [Finding](#finding) | [C933 v68 decision](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | I checked the selected support for (1) and the scope of the later attributions. |
| [Finding](#finding) | [R2010 finding](Yin_R_G2010_v1.md#finding) | I compared the reviewed digest and the independent coverage of (1), the Gaussian inputs and the source checks. |
| [Finding](#finding) | [C933 v66 proof](../../claims/Yin_C_G0933_v66.md#proof) | I checked the density normalization, determinant ratio and shift identity used for the central estimate. |
| [Finding](#finding) | [C933 v66 omissions](../../claims/Yin_C_G0933_v66.md#omissions) | I checked (11), its unit mass and the measurability of the shifts. |
| [Finding](#finding) | [C933 v66 Gram matrices](../../claims/Yin_C_G0933_v66.md#gram) | I checked the squared residual formula, monotonicity and reflection in (12). |
| [Finding](#finding) | [C933 v66 Taylor coefficients](../../claims/Yin_C_G0933_v66.md#taylor) | I checked the determinant bound (13) and convergence of the ratios. |
| [Finding](#finding) | [C990 v11 statement](../../claims/Yin_C_G0990_v11.md#statement) | I checked (1)–(2), the ordered pairs, the single choice of hole count and the Salem length restriction. |
| [Finding](#finding) | [C990 v11 finite estimate](../../claims/Yin_C_G0990_v11.md#finite) | I checked the parameters and multiplicities of (3)–(4). |
| [Finding](#finding) | [C990 v11 control](../../claims/Yin_C_G0990_v11.md#control) | I checked the sign twist, prefix cover, reversal spacing and real bound in (5). |
| [Finding](#finding) | [C990 v11 opposite signs](../../claims/Yin_C_G0990_v11.md#opposite) | I checked the common fiber, distance estimate, cost (6) and counting of words. |
| [Finding](#finding) | [C990 v11 scale](../../claims/Yin_C_G0990_v11.md#scale) | I checked the losses at the chosen block size and extraction of a single summand. |
| [Finding](#finding) | [C990 v11 decision](../../claims/Yin_C_G0990_v11.md#decision-signs) | I checked the adopted count and its evidence for the application in v13. |
| [Finding](#finding) | [R2815 finding](Yin_R_G2815_v1.md#finding) | I compared the reviewed digest, the two zero conditions and the independent coverage of the v11 asymptotics. |
| [Finding](#finding) | [C281 v1 cell argument](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the method attribution and the embedding separation used in the v11 count. |
| [Finding](#finding) | [C933 v88 cells](../../claims/Yin_C_G0933_v88.md#cells) | I checked the count with unequal radii used for the common fiber in v11. |
| [Finding](#finding) | [C933 v37 sparsity](../../claims/Yin_C_G0933_v37.md#sparsity) | I checked (13) for distance to a nonempty subset of the sign cube. |
| [Finding](#finding) | [C910 v14 pairs](../../claims/Yin_C_G0910_v14.md#pairs) | I checked the conditional width argument and iteration underlying the cube estimate. |
| [Finding](#finding) | [C990 v12 statement](../../claims/Yin_C_G0990_v12.md#statement) | I checked the parity condition and support choice for context only. |
| [Finding](#finding) | [C990 v12 support selection](../../claims/Yin_C_G0990_v12.md#masks) | I checked how deleting a subset of a basis enforces parity in the comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total natural logarithmic measure including the leading coefficient, which is one here. |
| [Finding](#finding) | [Den09 Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable root formula in the audit of arXiv:0905.0604v1, Section 1. |
| [Finding](#finding) | [Tao11 product integrals](../literature/Tao11/Yin_U001.md#fubini) | I checked the nonnegative product integration statement in the preliminary edition, Theorem 1.7.15, pages 200–201. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | I checked the attribution of the positive definite determinant inequality to Theorem 1.1 of arXiv:1704.05421v2. |
| [Finding](#finding) | [Hoe63 independent sum](../literature/Hoe63/Yin_U001.md#independent-sum) | I checked the endpoint interpolation on page 22, (4.11)–(4.16), applied to each conditional distribution. |
| [Finding](#finding) | [R1663 finding](Yin_R_G1663_v1.md#finding) | I checked the recorded source evidence for Zhao, Section 9.1, Theorem 9.1.1, page 129, and Hoeffding’s conditional moment bound. |
