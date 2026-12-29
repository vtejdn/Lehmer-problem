---
author: Yin
---

# Typical logarithms and the odd part of the norm in C933 v220

<a id="finding"></a>
## Independent review of the full argument

At 2026-12-29T03:58 UTC I found [C933 v220](../../claims/Yin_C_G0933_v220.md#statement) mathematically supported throughout, including (1)–(6), the transfer to distinct ternary outputs and the logarithmic gap.
The rate in (1) depends only on the fixed \(0<\eta<1\).
The onset can also depend on the fixed polynomial \(P\) with \(0<\mu\le1\), the diameter bound and the bound on the number of singleton sets.
The limits in (2) count prime factors with multiplicity and hold in probability on the specified family.
They leave open the selection of individual exceptions along shrinking records.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair.
I received the assignment, startup facts and fixed candidate and verified the 15,424 bytes before assessment, SHA-256 `D98E8E13B8D075145DF5D7B65F439362B047C8B97171B6AFEF2E476AEC19B793`.
I first read the candidate and the necessary mathematical passages of C933 v37, v38, v85 and v217 and C960 v1.
I formed and reported my initial findings before reading input assessments, reviews and supporting source evidence.
I checked the strategy and Task links for their destinations only and used no development discussions, drafts or defenses.
This review makes no Claim or Task decision.

### Moderately small values

Independence gives every sign extension and a basis indexed by \(z\), so a nonzero integral array has no zero conjugate.
Above a real embedding of \(K_N\) the square of each radical is real and nonzero.
Thus each \(p_{bz}\) lies on one coordinate axis and has modulus \(e^{Y_b(z)/2}\).

In a set of size \(j>1\) a two-stage draw selects each member with probability \((j-1)/(2\binom j2)=1/j\).
After freezing the singletons there are still \(n-o(n)\) varying coordinates in \(B_N\).
Their step moduli after multiplication by \(p_{bz}/2\) lie between \(e^{-\eta_ND/2}/2\) and \(L_De^{\eta_ND/2}/2\).
Thus the two axes together need \(o(D)+O(1)\) dyadic intervals, and the chosen class has \(m\ge n/(2D)\).
The threshold divided by \(a\sqrt{m/n}\) is \(e^{-\eta D/4+o(D)}\), eventually below \(u=c_0\rho\).
Offsets contribute only a phase in the conditional expectation.

For the triangular density the characteristic function is a squared modulus and is at least \(\cos 1>1/2\) on \([-1,1]\).
The frequency arguments are bounded by \(2/(u\sqrt m)=o(1)\).
The row norm bound gives an integrand at most \(e^{-x^2/(2u^2)}\), so \(\mathbb E G\le\sqrt{2\pi}\,nu\).
For small enough \(c_0\), \(G\) exceeds its mean by at least \(\rho n/4\) on the event in (3).

Walsh orthogonality bounds the squared gradient by \(4n^2/(mu^2)\).
The error after the linear term in one flip is at most \(8n/(mu^2)\), since the second derivative estimate holds on the full segment.
Squaring and summing yields \(V_0=O(n^2/(mu^4))\) with \(V_0\ge n\).
The entropy deficit on the conditioned \(m\)-cube is exactly \(\log(1/p)\) when \(p>0\).
With \(D_0=V_0\) and \(C_0=1\), (7) of C960 v1 applies at a small absolute multiple of \(\rho n/V_0\).
The resulting exponent is at least a constant times \(\rho^6m\gg_\eta n/D^{13}\), uniformly in the frozen coordinates.
A union over \(D\) embeddings preserves the rate.

### Very small values and real volume

Outside that union the truncated contribution is at most \(\eta D/4+\rho D^3=3\eta D/8\).
For a nonzero exception the sum of the floors above the cutoff is at least \(5\eta n/(16D)\), sufficient for (4).
The logarithm of the number of profiles is \(O_\eta(n\log D/D)\).
Freezing the binary choices outside \(B_N\) costs \(o(n)\) more in the logarithm.
In a family of the proposed size, a nonsingular coordinate projection of the difference lattice gives \(\log_2|\mathcal A|\le k\) and \(h\le\delta n\).

An embedding followed by sign translation keeps the chosen minor nonsingular.
Expansion by real and imaginary parts selects a real determinant losing at most \(k\log 2\) in the logarithm.
The scaled map \(T\) is injective on the real span.
On marked rows the scaled differences are bounded by two, and on the others Parseval bounds their squared norm by \(nL_D^2 e^{\eta_N D}\).
This argument needs small values only on the given generators.
The \(D\)-digit sums distinguish all ordered tuples by restoring the common offsets at varying coordinates.
Both the sums and the parallelepiped of \(k\) independent generators fit in balls of radius \(n\sqrt n\,e^{o(D)}\).

If the parallelepiped has volume \(H\), its translates have disjoint interiors within each of the \(H/|\det TC|\) cosets.
Summing the volume bounds cancels \(H\).
Since \(k\ge n/2\), the unit ball bound absorbs the factor \(\sqrt n\) up to an absolute factor per dimension.
The logarithmic cost is \(k\log n-D\log|\mathcal A|+o(nD)\), uniformly even for unbounded offsets and large individual marks.
Undoing the scaling and row projections gives (5).

### The determinant lower bound

Factoring \(W\operatorname{diag}(U^z)\) after adjoining the missing standard columns contributes \(n^{n/2-h}\prod_z U^z\) up to sign.
Pairing the two copies of each inverse column against one \(B_a\) per label leaves \(B_a,B_a/U_a\) or \(A_a\), all integral.
This also covers \(h=0\) with \(J=\det C\).
In the squared normalized minor the powers of \(n\) have exponent \(n-2h-k=-h\), while the weight contributes \((n-k)w_*=hw_*\) to the logarithm.
In the norm of the cleared \(J^2\), the archimedean contribution per inverse column is \(D\ell_8\) and its dyadic cost is \(D\lambda\log 2\).
Subtracting \(w_*\) leaves precisely \(DT_N\).
Restoring the prefactor on the dyadic side and the normalization on the complex side gives \((n-2h+h)\log n=k\log n\).

The expansion by multilinear monomials has locally integral coefficients after removal of \(2^{|J'|}\) in each term.
Repeated monomials give proportional columns, so the loss below \(kD/2\) is at most \(n\mathbb E|X-D/2|\le n\sqrt D/2\) for \(X\) binomial with parameters \(D,1/2\).
This cancels the leading \(k\log n\) in the norm inequality and proves (6).
Every row belongs to a uniform translate of \(I\) with probability \(k/n\), giving the mean mark sum \(kM/(nD)\).
After division by \(nD\) the resulting loss is \((k/n)\eta/4+O(D/n)\).
The available upper bound is \(\delta(\log 2+3)+o(1)\), strictly smaller for \(\delta=\eta/100\).
Hence all groups together contain at most \(2^{(1-\delta)n+o(n)}\) arrays in a box of size \(2^{n-o(n)}\).
Together with (3) and averaging over pairs this proves (1).

### Distinct outputs and both limits

The relevant denominator before imposing the fiber is \(2^{|B_N|}\).
The base-two logarithmic loss from the fiber, deletion of zero and at most \(n\) preimages is \(O(nD e^{-2D^{1/3}}+D)=o(n/D^{13})\).
This comparison needs only \(|B_N|=n-o(n)\).
Modulation permutes all rows at each embedding even when the character varies with the input.
Consequently (1) controls the negative logarithms for the uniform law on distinct outputs.
The positive parts are bounded in mean by \(\tfrac12\log(1+e^{\eta_ND})\).
Jensen bounds the gap below by zero and above by \(\eta_ND-2\mathbb E_{b,s}\log|f_{bs}|\), which is \(o_P(D)\) in probability.

The equality \(|\iota_b\tau_s V|^2=n e^{w_*}|f_{bs}|^2\) gives the term \(D\log 2\) and changes \(D\ell_4\) into \(D(\ell_4+\ell_8)/2\).
The trace limits then give \(\log 2+6\mu\) after normalization by \(nD^2\).
At two, each of the \(n\) places contributes with degree \(D\), and \(D\lambda\le g\) is bounded at fixed \(P\).
The v217 mean order on this same family divided by \(D\) tends to \(1/2\) in probability.
The dyadic part therefore removes exactly \(\log 2\) in the limit, giving \(6\mu\) for the odd part.

### Input evidence and limits

I checked the selected decisions and applicable prior findings for the inputs below.
The powered roots at exponents \(4,8,16\) retain degree \(2g\), and the size conditions in v9 hold eventually at fixed \(P\).
In v33 the two levels give disjoint pairs of independent classes for the ratios.
The strict dyadic lifting condition follows from \(\theta-\lambda>2\).
I retain the accepted equal-field triple of Ope26u relative Theorem B, family 383 at `0a7d702ba75db81ba09de7600adeefcd637588c1`, for the grid limit and square-class independence.
Its ratio degree is one, with no exceptional restriction or relative ramification charge and a single normalization by the field degree.
The recorded RV08 and BBLM05 checks identify the interval and entropy methods, whose particular estimates follow from the displayed arguments here and in the cited Claims.
I found no unresolved source issue for these uses.
I did not re-audit the external proofs, replay formal verification, assess priority or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v220 Question](../../claims/Yin_C_G0933_v220.md#origin) | Comparison of conjugate logarithms with the weighted arithmetic mean and the v217 count. |
| [Finding](#finding) | [v220 Product sets](../../claims/Yin_C_G0933_v220.md#statement) | All hypotheses, normalizations, offsets, singletons, tail dependence, (1)–(2) and the scope of the gap. |
| [Finding](#finding) | [v220 Moderate losses](../../claims/Yin_C_G0933_v220.md#density) | Pair sampling, complex projections, smoothing, pointwise flip bounds and uniform rate in (3). |
| [Finding](#finding) | [v220 Large losses](../../claims/Yin_C_G0933_v220.md#sparse) | Cutoff, integer budget, (4), profile count, support and rank. |
| [Finding](#finding) | [v220 Real determinant](../../claims/Yin_C_G0933_v220.md#volume) | All translated minors, real projections, row scaling, digit sums, lattice index and (5). |
| [Finding](#finding) | [v220 Arithmetic estimate](../../claims/Yin_C_G0933_v220.md#minor) | Integral clearing, normalizations, pointwise valuation, (6), averaging and conclusion of (1). |
| [Finding](#finding) | [v220 Application](../../claims/Yin_C_G0933_v220.md#norm) | Distinct outputs, rate comparison, Jensen gap, both limits in (2) and order of limits. |
| [Finding](#finding) | [v37 Trace data](../../claims/Yin_C_G0933_v37.md#statement) | Polynomial, degree, fields, labels, orders, weights and Walsh convention. |
| [Finding](#finding) | [v37 Orthogonality](../../claims/Yin_C_G0933_v37.md#degree) | Unnormalized transform, cancellation by pairing and the corresponding complex isometry. |
| [Finding](#finding) | [v37 Local splitting](../../claims/Yin_C_G0933_v37.md#orders) | Independence of the quotients, nonzero sums, sign action and strict lifting. |
| [Finding](#finding) | [v37 Norm comparison](../../claims/Yin_C_G0933_v37.md#norm) | Integral square, multiplicities and arithmetic mean at each real embedding. |
| [Finding](#finding) | [v37 Retained set](../../claims/Yin_C_G0933_v37.md#tails) | Trace limits for four and eight, truncation and simultaneous control with a vanishing error. |
| [Finding](#finding) | [v37 Binary fiber](../../claims/Yin_C_G0933_v37.md#count) | Equation count, largest fiber, fixed subtraction, zero deletion, support and modulation multiplicity. |
| [Finding](#finding) | [v37 Ternary arrays](../../claims/Yin_C_G0933_v37.md#abundance) | Family and uniform bounds in (3). |
| [Finding](#finding) | [v37 Records](../../claims/Yin_C_G0933_v37.md#criterion) | Single-array selection and separate conductor limit for each fixed record. |
| [Finding](#finding) | [v37 Scope](../../claims/Yin_C_G0933_v37.md#inputs) | External dependence of the trace limits and independence. |
| [Finding](#finding) | [v38 Places and volume](../../claims/Yin_C_G0933_v38.md#lattice) | Local degrees, valuation normalization and the unit ball bound of (7). |
| [Finding](#finding) | [v38 Trace cost](../../claims/Yin_C_G0933_v38.md#maximal) | Upper estimate in (4) with measure at most one. |
| [Finding](#finding) | [v38 Radicals](../../claims/Yin_C_G0933_v38.md#places) | Basis, full sign action, nonvanishing, splitting and (13). |
| [Finding](#finding) | [v38 Trace calculation](../../claims/Yin_C_G0933_v38.md#trace) | Common local orders and the root product upper estimate. |
| [Finding](#finding) | [v38 Ball volume](../../claims/Yin_C_G0933_v38.md#volume) | Gaussian integral for the second bound of (7). |
| [Finding](#finding) | [v217 Prescribed sets](../../claims/Yin_C_G0933_v217.md#statement) | Scope of (1), uniform pair mixture and binary form (2). |
| [Finding](#finding) | [v217 Inverse columns](../../claims/Yin_C_G0933_v217.md#complement) | Complementary identity, clearing, local degrees and valuation bound for unmarked minors. |
| [Finding](#finding) | [v217 Binary digits](../../claims/Yin_C_G0933_v217.md#few) | Projection, rank, injectivity and counting by lattice cosets. |
| [Finding](#finding) | [v217 Orders on outputs](../../claims/Yin_C_G0933_v217.md#scope) | Mean order for distinct outputs and fixed polynomial before the conductor limit. |
| [Finding](#finding) | [v85 Interval](../../claims/Yin_C_G0933_v85.md#interval-mass) | Squared characteristic function and the triangular density method only. |
| [Finding](#finding) | [C960 v1 Cube estimate](../../claims/Yin_C_G0960_v1.md#entropy) | Arbitrary conditional laws, entropy deficit and (4)–(7) with a uniform bound on squared flips. |
| [Finding](#finding) | [v9 Individual weights](../../claims/Yin_C_G0933_v9.md#weights) | Total weights for four and eight, odd weight for four and degree hypotheses. |
| [Finding](#finding) | [v33 Common base](../../claims/Yin_C_G0933_v33.md#independence) | New prime and largest participating level for levels zero and one. |
| [Finding](#finding) | [v33 Ratio](../../claims/Yin_C_G0933_v33.md#representatives) | First square-class identity for these two levels. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | v9 weight limits and external scope. |
| [Finding](#finding) | [R1879](Yin_R_G1879_v1.md#finding) | v33 independence and the ratio identity. |
| [Finding](#finding) | [R1896](Yin_R_G1896_v1.md#finding) | v37 norms, retained set, ternary construction and external input scope. |
| [Finding](#finding) | [R1902](Yin_R_G1902_v1.md#finding) | v38 lifting, independent signs, trace cost and ball estimate. |
| [Finding](#finding) | [R2570](Yin_R_G2570_v1.md#finding) | v217 determinant, count and the distinct-output conclusion. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | v85 smoothing convention and RV08 attribution. |
| [Finding](#finding) | [R2467](Yin_R_G2467_v1.md#finding) | C960 v1 entropy estimate and tensorization attribution. |
| [Finding](#finding) | [Ope26u revision](../literature/Ope26u/readme.md#edition) | Relative Theorem B and distinction between specification and solution. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Three terms with the identity extension and varying degree. |
| [Finding](#finding) | [Unit triples](../literature/Ope26u/Yin_U001.md#normalization) | Height and distinct-prime normalization. |
| [Finding](#finding) | [Verification limits](../literature/Ope26u/Yin_U001.md#evidence) | Recorded external evidence and accepted scope only. |
| [Finding](#finding) | [RV08](../literature/RV08/readme.md#edition) | Section 4.2, Lemma 4.2, convention and attribution for the interval method. |
| [Finding](#finding) | [BBLM05](../literature/BBLM05/readme.md#edition) | Section 3.1 of arXiv v1 for entropy tensorization. |
