---
author: Yin
---

# Independent review of conditional recovery on a primitive dyadic grid

<a id="finding"></a>
## The numerical implication and its limits

At 2026-12-15T06:44 UTC I found the full [C0917 v185 argument](../../claims/Yin_C_G0917_v185.md#statement) supported under its stated hypotheses, including (1)–(7) and the final fixed-tower assertion.
The human record author is Sheng Yin.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, proposer discussion, author defense or a prior verdict on this candidate.
Before inspection I verified the working file's SHA-256 as `C26AE8C1C54307C0A5F38637EFDA3AE02B775EA0AEA4E8A773AFAECDCA999311`.
This finding covers lines 1–294 of that 19,270-byte file before any assessment append.

I read the assignment, current rules, contracts and allocation, then the candidate, the required mathematical arguments and the source passages for the hypothesis.
I formed my first findings before consulting the dependency decisions and earlier project reviews.
I then compared the relevant findings and bindings with the arguments used here and checked the external inputs at the scopes below.
There was no `mathematics/erratum.md` in the working tree.
This review makes no Claim or Task decision.

### What is assumed

The [triple hypothesis](../../claims/Yin_C_G0917_v185.md#hypothesis) is a numerical premise throughout.
It gives one constant for each fixed pair \((\varepsilon,u)\) before choosing the field or the triple.
ZY26 §2 counts the complex embeddings with the required total weight and takes the finite contribution to height from the minimum ideal exponent with a minus sign.
Its radical counts each finite place with unequal exponents once, with weight \(\log N\mathfrak q/D\).
The proof of Proposition 6.2 in §6.4 uses equal fields, relative degree bound one and zero relative ramification, with coefficient two, arbitrary positive \(u\) and a polynomial nonvanishing condition.
As a separate comparison, PM26 §3.1 uses three coordinates, exceptional polynomial one and arbitrary positive \(\varepsilon\) in (3.1), with degree exponent **one**.
These two specializations alone do not supply all the simultaneous choices in (H).
In particular the proof of (5) uses small \(\varepsilon\) at \(u=1/2\).
I found the source description accurate at its stated depth.
At 2026-12-15T06:46 UTC I also compared the mathematical displays (1)–(2) in Ope26u-U001 with the numerical hypothesis.
At \(r=2\) the displayed exceptional polynomial is one and the formulas agree with (H) after enlarging the constant to be nonnegative if necessary.
This comparison uses only the written specialization.
I treated Sut26 as motivation only and made no assessment of (H), Lean code, correspondence with a formal statement or formal verification.

### Splitting, weights and the height bounds

Inversion permutes the \(d\) roots and their product is one, so the two product descriptions of \(F_e\) agree.
Full degree makes each powered list a complete irreducible orbit, and its total log measure is \(e\mu\).
The two distinct measures force coprimality.
Neither polynomial vanishes at a grid point, and the same reversal factor for both makes \(x\) real under every embedding.
Thus the three coordinates in (H) are nonzero and \(x^M+1\ne0\).

Translation by one gives a monic Eisenstein polynomial at two for \(z^n+1\).
The norm of \(1-\zeta\) is two and its odd conjugates generate the same ideal, since the corresponding geometric sums reduce to one there.
This gives \((2)=\mathfrak t^n\).
The derivative gives absolute power-basis discriminant \(n^n\), excluding odd index factors.
In the translated basis the nonzero rational terms have distinct valuation classes modulo \(n\) at \(\mathfrak t\), so no dyadic denominator in a coefficient is possible for an integral element.
Hence \(\mathcal O_L=\mathbb Z[\zeta]\), \(D=n\) and \(\delta_L=\log n\).

At a pole the valuation of \(x^M+1\) is \(M v_{\mathfrak p}(x)\), and a positive valuation of \(x\) gives a unit sum.
At an odd supporting prime the local unit \(x\) has order \(2M\) after reduction, since its order divides \(2M\) but not the power of two \(M\).
The reduction of \(\zeta\) has order \(2n\) by the same argument.
The odd powers are distinct and exactly one factor in (4) has positive valuation, equal to that of the product.

For the least \(f>0\) with \(p^f\equiv\pm1\bmod 2n\), the corresponding automorphism fixes \(x\) and reduces to the \(p^f\)-power map even on locally integral fractions.
Thus \(2M\mid p^f-1\).
If \(f>1\), it is even by the order of the group modulo signs.
One of \(p^{f/2}\pm1\) has 2-adic valuation one, forcing the other to be divisible by \(M\), hence by \(2n\), contrary to minimality.
So \(p\equiv1\bmod 2M\).
The integral basis and the distinct linear factors give precisely the primes \((p,\zeta-a)\) of ramification index and residue degree one over \(p\), each of norm \(p\).

Off \(2A(\zeta)B(\zeta)\) the first two valuations of the triple are zero, so unequal valuations are equivalent to a positive third valuation.
At such a prime the quotient reduces to \(A(a)/B(a)\), and its \(T\)-th power has order \(2n\), giving the unique odd label for every counted pair.
Conversely each qualifying reduction gives such a valuation.
This proves finiteness and the exact contribution \(W/n\), with distinct roots counted separately over a single prime.
The excluded support includes all possible simultaneous zeros of the two evaluations, even after cancellation in \(x\).
It contributes at most
\[
 \frac{\log2+\log|N_{L/\mathbb Q}(A(\zeta)B(\zeta))|}{n}
 \le V+\frac{2d+1}{n}\log2.
\]
Indeed the dyadic prime has norm two and each integral grid norm of \(Q=A,B\) is bounded by \(2^d\exp(nm(Q))\) by the root product.
The first two coordinates already give \(h(x^M)=Mh(x)\), and including the last coordinate can only increase each local maximum.
Dividing (H) by \((1+\varepsilon)M\) now gives exactly the left side of (1).

At a dyadic unit \(x^T-1\) vanishes modulo \(\mathfrak t^2\) by squaring, whereas \(1-\zeta^k\) has valuation one for every odd \(k\).
This gives dyadic numerator exponent \(n\epsilon_2\) and denominator \(\mathfrak b(x)^M\) for the full product.
The archimedean error after subtracting \(M\log^+|\sigma x|\) from \(\log(1+|\sigma x|^M)\) lies in \([0,\log2]\).
The denominator accounts for the finite height term, leaving these \(n\) errors minus \(n\epsilon_2\log2\).
Their difference has absolute value at most \(n\log2\).
Each counted exponent \(e\ge1\) satisfies \(2-e\le\mathbf1_{\{e=1\}}\), and uncounted positive exponents only enlarge \(\log R\).
This verifies the rest of (1) and (2), even with empty support.

For the common ideal \(\mathfrak g=(A(\zeta),B(\zeta))\), the centered denominator contributes the norm of \((B(\zeta))/\mathfrak g\).
Consequently \(h(x)=H_n(A,B)-n^{-1}\log N\mathfrak g\), with \(H_n\) the grid average and the correction between zero and \(m(B)+(d/n)\log2\).
In C0147 v202 the pencil average gives \(H_n-H\le(d/n)\log2\).
The reverse bound uses the integrated positive interpolation error \(O(1/n)\) per root, from the near logarithmic singularity and the far second derivative bound, and adds the individual differences between integral and grid means.
Both signed grid means are nonnegative by integral nonvanishing.
Together these yield \(|H-h(x)|\ll1+V\) uniformly.
With \((\varepsilon,u)=(1/3,1/2)\), \(M\ge4n\) absorbs \(n^{1/2}(1+\log n)/M\) into a bounded error, giving (3) without a relation between \(d\) and \(j\).

### Shrinking inputs and the residual estimate

Under gap failure, factor a sequence after removing content and zero roots.
Below \(\log2\), the leading and nonzero constant coefficients of a positive-measure irreducible factor have absolute value one.
For any degree-lowering power, take the norm to the power subfield.
Each embedding of that subfield has extensions giving equal moduli on the original unit.
Thus the new positive logarithmic measure is the old one divided by the index of the field generated by the norm in the power subfield.
This preserves units and decreases degree until every power preserves degree.
Below the strict Smy71 threshold the endpoint has positive reversal symmetry, and inversion has no fixed root, giving even degree.
Finiteness at bounded degree follows from the coefficient bounds \(\binom d k e^\mu\), so \(d\to\infty\).

Maximality gives \(M_0/3<j\mu\le2M_0/3\), hence eventually even \(j\to\infty\).
I checked the first limit in C0917 v111 (2) at prime two with no corrections.
In its notation \(b=j/2\), the selected subset is empty and the omitted harmonic term vanishes.
The integral Euler list is \(2f^{(j)}-D_2 f^{(j)}\), where \(D_2\) inserts zeros at odd indices.
Logarithmic differentiation keeps precisely the odd complementary divisors in the trace difference, yielding the list in v111 (7).
Each exterior base with negative weight squares to one with positive weight, and the total unsigned depth is \(3j\mu/2\le M_0<(\log2)/8\).
Signed depth \(j\mu/2>0\) leaves a pole inside the disk in \(\sum_{m\ge1}m r_m z^m\), with \(r_m\) the exterior term in v111 (7).
Finite Euler support would bound \(r_m\) by the divisor sum and integrability of the reflected logarithm, making that series converge throughout the open disk.

If \(m(A-B)/b\) stayed bounded on a subsequence, at the \(s\)-th occupied index \(N\) the actual Euler exponents are \(b\) times the integral list.
The radial and reflection estimates give a single real even interpolant through \(2N\) of cost
\[
 \ll \frac{m(A-B)+(1+M_0)(1+s)^2+M_0}{b}.
\]
One common bound works eventually for each fixed \(s\).
Choose \(s\) larger than the mass bound of v110 (2) for that cost and prime set \(\{2\}\), then take \(b\) sufficiently large for the trimmed endpoint to include \(N\).
This contradicts integer mass at least \(s\).
The fixed factor \(j/b=2\) preserves divergence.
Since \(A-B\ne0\) and \(m(A-B)\le H(A,B)+\log2\), the pair comparison gives \(h(x)/j\to\infty\) uniformly over all allowed grids.
Equivalently the single-shift estimate of v183 changes its normalized limit (8) by at most \(\log2/(Tj)\).

For fixed \(\varepsilon>0\) and \(u=1/2\) the error in (1) is \(O_{M_0,\varepsilon}((1+\log n)/\sqrt n)\), uniformly vanishing since \(n>2d\).
The lower limit of \(W/(nMh(x))\) is at least \(1/(1+\varepsilon)\).
Only now let \(\varepsilon\) decrease.
The upper bound and (2) give the same limit one for \(\log R/(nMh(x))\), \(W/(nMh(x))\) and \(W_1/(nMh(x))\).
All denominators in (5) are eventually positive, proving also the last ratio there.

At \(T=4\), \(2M=8n\) and \(nM=4n^2\).
A bounded quotient \(W/(n^2j)\) on the specified subsequence would imply \(H(A,B)=O(j)\) by (3), a contradiction.
For fixed \(M_0\) the exact negation of the proposed universal subsequence property is existence of a shrinking sequence with
\[
 \inf_{\substack{n>2d\\ n\ \mathrm{a\ power\ of\ two}}}
            \frac{W(P,j,n,4)}{n^2j}\longrightarrow+\infty .
\]
Indeed, on a bounded subsequence of the infima one could choose each quotient less than its infimum plus one.
Under (H) the divergence follows on any such sequence, but no such sequence is constructed.
Neither (6) nor either alternative of the unrestricted Task follows from the review.

### What the labels determine

For a competing \(y\ne\pm x\) reality and even \(T\) ensure \(z=x^T-y^T\ne0\).
Local integrality and agreement at the distinct labelled primes force their product to divide the numerator ideal of \(z\).
Its log norm is bounded by \(nh(1/z)=nh(z)\).
At finite places the denominator exponent of the difference is bounded by \(T\) times the sum of the two denominator exponents.
At the embeddings the triangle inequality adds at most \(n\log2\) to \(nT(h(x)+h(y))\).
This contradicts the strict inequality (7) for \(h(y)\le h(x)\).
Both signs give the same congruences since \(T\) is even.
The threshold divided by \(nMh(x)\) is \(2/n+\log2/(Mh(x))\to0\), so either set of labels in (5) suffices eventually.

Evaluation at \(\zeta\) is injective on the full rational coefficient space of degree at most \(d<n\), including the \(d/2\) reciprocal directions.
For a competing pair, clearing the signed equality gives a polynomial of degree at most \(2d<n\) vanishing at \(\zeta\), hence the zero polynomial.
Monicity forces the positive sign, and coprimality with the given degrees determines both polynomials.
This uses (7) for the nonlinear data.
It gives no injectivity of one reduction modulo \(p\), of the scalar \(W\), or of even powering on the original inputs.
The weight \(W\) uses only residue fields, while \(W_1\) requires a valuation test.

### A fixed finite tower

In family (II), \(x_i\ne\pm1\) by the degree cutoff and unequal measures.
Height zero would force integrality with all conjugates of modulus one by the norm, impossible for these real values.
For every fixed level, take \(M\to\infty\) first at fixed \(\varepsilon,u\) in (1), with error \(O(1/M)\), then let \(\varepsilon\) decrease.
Equations (1)–(2) give \(\log R_i-W_{1,i}=o(M)\).
This counts the full loss from uncounted and nonsimple ideals over both signs, bounding that loss on the representatives as well.

I checked the simultaneous selection in v184 (3).
The involution \(\zeta_i\mapsto-\zeta_i\) cannot send \(x_i\) to a signed inverse, since its norm to the next level is \(x_{i+1}\ne\pm1\) even at the last auxiliary step where \(n_{i+1}>d\).
A signed equality with \(x_i\) itself would force an even denominator polynomial by clearing denominators, the degree cutoff and coprimality, contradicting separation under squaring.
Equal positive heights reduce a dependence of distinct real conjugates at one level to these signed possibilities, since the nontrivial cyclic subgroup contains the unique involution.
Between levels the earlier involution fixes the later value, so division by the translated relation excludes dependence.
For coincident real embeddings at one level, distinct representative triples give distinct shifts even modulo odd primes.

In the other cases CZ05 Proposition 2 applies to the independent pair \((-y_\lambda^M,-y_{\lambda'}^M)\) in one fixed top field, with one finite set of places containing infinity and the supports of the bases.
Positive heights grow linearly and avoid the finite exceptions, while independence excludes the exceptional subgroups.
The finite contribution after reversing the sign of the sum in (2.8) is the minimum of the two positive valuation parts times \(\log N\mathfrak P/n_0\).
It dominates the corresponding shifted minimum with the same weight by (4) at local units.
Letting the tolerance decrease after the limit gives \(o(M)\) for every pair.
At a split top prime the inverse automorphisms enumerate all primes at each level once, with no ramification factor.
Each discarded exponent is its minimum with a largest one, so finitely many pairwise sums bound the simultaneous loss by \(o(M)\).

After discarding nonsimple or uncounted survivors, each remaining simple occurrence whose rational prime appeared twice or more in the original representative list costs at most the weight of an already discarded copy at that prime.
These charges are distinct for distinct surviving primes.
Thus deleting them still costs \(o(M)\), yielding uniqueness in the original representative list.
For one shift, the bounds on \(|s-e^{i\theta}|\) for \(s>0\) are \(\max(1,s)|\sin\theta|\) and \(2\max(1,s)\).
The product of the absolute sines is \(2^{2-n_i}\) by evaluating the grid polynomial at both signs of one.
Including the single dyadic correction therefore gives initial log norm \(Mh(x_i)+O(n_i)\) for every representative, so the loss is relatively negligible for each.
This includes a single level and excludes any inference of a uniform threshold for moving towers or rational-prime separation at prescribed \(T=4\).

### Evidence and limits

I found the external statements and attributions sufficient for the uses above.
I checked the indicated source passages and accepted the established inputs at statement and applicability depth, without a new full review of their proofs.
For the deeper radial, reflection and interpolation estimates I used the fixed independent coverage below.
With LF endings and one final newline, the pre-assessment proofs of v24, v26, v110 and v111 match the respective digests in R1543, R1545, R1693 for the selected v110, and R1763 for v111.
R1693's earlier-mass qualification concerns a term identically zero here.
Restoring only the old proof heading in memory reproduces the v184 digest in R1803.
I checked the present field, grid and v183 passages directly where the earlier reviewed texts differ.
R0515 records self-review of norm descent, which I also checked directly.
No prior finding is extended to new mathematics by a matching locator.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v185 candidate](../../claims/Yin_C_G0917_v185.md) | Entire pre-decision working file, lines 1–294, including the introductory scope and provenance. |
| [Finding](#finding) | [C0917 v185 hypothesis](../../claims/Yin_C_G0917_v185.md#hypothesis) | Definitions of height, radical and discriminant, uniform quantifiers, assumed absence of exceptions and source qualifications. |
| [Finding](#finding) | [C0917 v185 statement](../../claims/Yin_C_G0917_v185.md#statement) | All hypotheses, powers, dyadic parameters, labelled reductions, simple weights, numerator and assertions (1)–(3). |
| [Finding](#finding) | [C0917 v185 proof](../../claims/Yin_C_G0917_v185.md#proof) | Complete argument for (1)–(4), including the powered polynomials, field degree, basis, discriminant and splitting hypotheses. |
| [Finding](#finding) | [C0917 v185 valuations](../../claims/Yin_C_G0917_v185.md#valuations) | All factors of (4), poles, cancellation, exact orders, labels, finiteness and the multiplicity inequalities. |
| [Finding](#finding) | [C0917 v185 mass](../../claims/Yin_C_G0917_v185.md#mass) | Full norm, positive numerator parts, dyadic contribution, denominator and both bounds on the error. |
| [Finding](#finding) | [C0917 v185 radical](../../claims/Yin_C_G0917_v185.md#radical) | Projective comparison, exceptional support, both grid bounds, constants in (1) and the uniform estimate (3). |
| [Finding](#finding) | [C0917 v185 residual](../../claims/Yin_C_G0917_v185.md#residual) | Shrinking sequences, all choices of grid and shift, order of limits in (5), extraction and the quantifiers of (6). |
| [Finding](#finding) | [C0917 v185 recovery](../../claims/Yin_C_G0917_v185.md#recovery) | Strict criterion (7), labelled subsets, height cap, sign, polynomial recovery and exclusions. |
| [Finding](#finding) | [C0917 v185 tower](../../claims/Yin_C_G0917_v185.md#tower) | Entire assertion and proof for fixed family (II), original representatives, multiplicities and order of limits. |
| [Finding](#finding) | [C0917 v183 statement](../../claims/Yin_C_G0917_v183.md#statement) | Dyadic domain, real nonzero ratio, denominator, shifted ideal and estimate (1). |
| [Finding](#finding) | [C0917 v183 valuations](../../claims/Yin_C_G0917_v183.md#valuations) | Unit and pole valuations, (4), local Frobenius on fractions and complete splitting. |
| [Finding](#finding) | [C0917 v183 height](../../claims/Yin_C_G0917_v183.md#height) | Single-shift error via the product of absolute sines and the dyadic correction. |
| [Finding](#finding) | [C0917 v183 pair](../../claims/Yin_C_G0917_v183.md#pair) | Equal phases, common ideal, (7) and the full-exponent divergence in (8) only. |
| [Finding](#finding) | [C0917 v183 decision-reconstruction-at-split-primes](../../claims/Yin_C_G0917_v183.md#decision-reconstruction-at-split-primes) | Selection of these arguments and scope of R1801 after clarifications. |
| [Finding](#finding) | [C0917 v184 statement](../../claims/Yin_C_G0917_v184.md#statement) | Family (II), fixed finite tower, positive heights and assertions (1) and (3). |
| [Finding](#finding) | [C0917 v184 labels](../../claims/Yin_C_G0917_v184.md#labels) | Odd ideals after cancellation, common power, opposite shifts and representative list. |
| [Finding](#finding) | [C0917 v184 proof](../../claims/Yin_C_G0917_v184.md#proof) | Structure of the family (II) argument for separation and simultaneous selection. |
| [Finding](#finding) | [C0917 v184 norms](../../claims/Yin_C_G0917_v184.md#norms) | Full powered polynomials, measure, coprimality, relative norm and involution exclusions. |
| [Finding](#finding) | [C0917 v184 independence](../../claims/Yin_C_G0917_v184.md#independence) | Positive height and independence modulo torsion within and across levels. |
| [Finding](#finding) | [C0917 v184 mass](../../claims/Yin_C_G0917_v184.md#mass) | Fractional ideal factorization, single shifts, full product and both estimates in (1). |
| [Finding](#finding) | [C0917 v184 intersection](../../claims/Yin_C_G0917_v184.md#intersection) | Distinct conjugate triples, exceptional cases, fixed set of places and (8) for fractional inputs. |
| [Finding](#finding) | [C0917 v184 rational](../../claims/Yin_C_G0917_v184.md#rational) | Enumeration above one split prime and the charged loss in (3). |
| [Finding](#finding) | [C0917 v184 recovery](../../claims/Yin_C_G0917_v184.md#recovery) | Polynomial part of the proof after equality up to sign and the limitation on even powers. |
| [Finding](#finding) | [C0917 v184 decision-tower-intersections](../../claims/Yin_C_G0917_v184.md#decision-tower-intersections) | Selection of the fixed-tower estimates and the heading change after R1803. |
| [Finding](#finding) | [C0917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Dyadic irreducibility, integral basis, discriminant, ramification, real subfield and cyclic action. |
| [Finding](#finding) | [C0917 v42 decision-relative-logarithms](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field calculation and source clarification associated with R1565. |
| [Finding](#finding) | [C0147 v202 grid](../../claims/Yin_C_G0147_v202.md#grid) | Individual norm bound, nonnegative signed means and both directions of (1). |
| [Finding](#finding) | [C0147 v202 interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | Near and far integrated errors, signed difference and convexity. |
| [Finding](#finding) | [C0147 v202 decision-single-grid](../../claims/Yin_C_G0147_v202.md#decision-single-grid) | Selection of the sampling proof and R1478. |
| [Finding](#finding) | [C0917 v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | Condition (1) and first assertion of (2) at prime two with no corrections. |
| [Finding](#finding) | [C0917 v111 data](../../claims/Yin_C_G0917_v111.md#data) | First assertion of (5) for one fixed prime, empty selected subset and half-exponent normalization. |
| [Finding](#finding) | [C0917 v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Integral list, trace sieving, signed depth, squaring and the surviving pole. |
| [Finding](#finding) | [C0917 v111 missing](../../claims/Yin_C_G0917_v111.md#missing) | Vanishing omitted term for the empty subset. |
| [Finding](#finding) | [C0917 v111 radial](../../claims/Yin_C_G0917_v111.md#radial) | Bound through twice a fixed occupied index and contradiction from the single-measure estimate. |
| [Finding](#finding) | [C0917 v111 prime](../../claims/Yin_C_G0917_v111.md#prime) | Fixed-prime rescaling from half to all of the exponent. |
| [Finding](#finding) | [C0917 v111 decision-full-prime-normalization](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selection of R1693 and the scope of the earlier-mass qualification. |
| [Finding](#finding) | [C0917 v22 euler](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral coordinates from successive coefficients of a constant-one series. |
| [Finding](#finding) | [C0917 v22 decision-compatible-changes](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Selection of the recursion and R1522. |
| [Finding](#finding) | [C0917 v24 statement](../../claims/Yin_C_G0917_v24.md#statement) | Integer form of (1) with the actual occupied count and no degree bound. |
| [Finding](#finding) | [C0917 v24 decision-radial-gaps](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Selection of the radial estimate and R1543. |
| [Finding](#finding) | [C0917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed exterior correction and the real even interpolation estimate (2)–(4). |
| [Finding](#finding) | [C0917 v26 decision-concentrated-powers](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | Selection of the reflection argument and R1545. |
| [Finding](#finding) | [C0917 v110 statement](../../claims/Yin_C_G0917_v110.md#statement) | Single-measure implication (2), strict depth bound, signs and constant dependence. |
| [Finding](#finding) | [C0917 v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Squaring at the single prime two and the logarithmic budget. |
| [Finding](#finding) | [C0917 v110 single](../../claims/Yin_C_G0917_v110.md#single) | Uniform bound on absolute mass and the trimmed endpoint using the reviewed single-measure proof. |
| [Finding](#finding) | [C0917 v110 decision-variable-prime-steps](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selection of R1692 and scope of the separate-measure clarification. |
| [Finding](#finding) | [C0911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Unit extraction, descent, strict reciprocity threshold and measures under full powers. |
| [Finding](#finding) | [C0911 v1 decision-prescribed-window](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of the extraction argument and R1126. |
| [Finding](#finding) | [C0231 v1 all-positive-power-existence-descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Degree decrease, unit preservation and norm identity (17)–(19) in existence scope. |
| [Finding](#finding) | [C0231 v1 decision-complete-retained-proof-adoption](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | The norm descent portion of the self-reviewed selection. |
| [Finding](#finding) | [C0910 v16 statement](../../claims/Yin_C_G0910_v16.md#statement) | Positive reversal convention and separation of powered roots. |
| [Finding](#finding) | [C0910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank, field coordinates and dimension of the reciprocal perturbations, for comparison. |
| [Finding](#finding) | [C0910 v16 decision-rank-at-an-integral-minimum](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank comparison and R1668. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family and revision identification only. |
| [Finding](#finding) | [Ope26u written inequality](../literature/Ope26u/Yin_U001.md#equal-field) | Numerical comparison of (1) at length parameter two, with constant polynomial one and equal fields. |
| [Finding](#finding) | [Ope26u conventions](../literature/Ope26u/Yin_U001.md#normalization) | Displayed formula (2) for the height and radical only. |
| [Finding](#finding) | [Ope26u comparisons](../literature/Ope26u/Yin_U001.md#comparisons) | Parameter choices in the two written preprint specializations only. |
| [Finding](#finding) | [ZY26 edition](../literature/ZY26/readme.md#edition) | Zhang and Yang, Hexagon 2612.01709v1 and page correspondence. |
| [Finding](#finding) | [ZY26 §2](../../literature/pdf/ZY26.pdf#page=2) | Pages 2–3, embedding multiplicities, single degree division, unequal valuations and the bounded-degree context. |
| [Finding](#finding) | [ZY26 §6.4](../../literature/pdf/ZY26.pdf#page=11) | Page 11, proof of Proposition 6.2, equal fields, discriminant, coefficient two and nonvanishing condition. |
| [Finding](#finding) | [PM26 edition](../literature/PM26/readme.md#edition) | Pineda Montoya, Hexagon 2612.02055v1 and page correspondence. |
| [Finding](#finding) | [PM26 §3.1](../../literature/pdf/PM26.pdf#page=12) | Pages 12–13, three-coordinate conventions and equal-field specialization for comparison only. |
| [Finding](#finding) | [PM26 (3.1)](../../literature/pdf/PM26.pdf#page=13) | Constant exceptional polynomial, arbitrary positive epsilon and degree exponent one. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicities, irreducible unit case, absolute height and bounded-degree finiteness. |
| [Finding](#finding) | [Smy08 §§1–2](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, printed pp. 322–323, formulas (1)–(5) and finiteness at bounded degree and measure. |
| [Finding](#finding) | [Smy08 survey scope](../literature/Smy08/Yin_U002.md#smy08-u002) | The cited nonreciprocal threshold used in C0911 v1. |
| [Finding](#finding) | [Smy08 §5.1](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Reciprocity conventions and (15) at the unit endpoint. |
| [Finding](#finding) | [Smy08 (15)](../../literature/pdf/Smy08.pdf#page=7) | Printed p. 328, nonreciprocal estimate. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold and positive reversal after excluding zero and one. |
| [Finding](#finding) | [Smy71 p. 169](../../literature/pdf/Smy71.pdf#page=1) | Original theorem for a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) | Probability integral convention only. |
| [Finding](#finding) | [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary roots, after removing any initial monomial. |
| [Finding](#finding) | [BGH21 height](../literature/BGH21/Yin_U001.md#normalization) | Integer ideal orders, absolute norms and field-independent height. |
| [Finding](#finding) | [BGH21 v5 §2](../../literature/pdf/BGH21.pdf#page=4) | Page 4, denominator and inverse formulas in any containing field. |
| [Finding](#finding) | [Conrad Theorem 4.1](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion for the translate by one at two. |
| [Finding](#finding) | [Sut21c monogenic theorem](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Integral power basis, lifted factor ideals, ramification indices and residue degrees. |
| [Finding](#finding) | [Sut21c Lecture 6](../../literature/pdf/Sut21c.pdf#page=9) | Fall 2021, §6.5 setup on p. 8 and Theorem 6.14 on p. 9 for distinct linear factors. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | Corvaja and Zannier, arXiv v2 and pagination. |
| [Finding](#finding) | [CZ05 Proposition 2](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Fixed-field S-unit theorem with all places and finite exceptions, applied with positive parts for fractions. |
| [Finding](#finding) | [CZ05 conventions](../../literature/pdf/CZ05.pdf#page=2) | Pages 2–3, (1.3), negative logarithms and absolute heights. |
| [Finding](#finding) | [CZ05 (2.8)](../../literature/pdf/CZ05.pdf#page=7) | Page 7, Proposition 2, fixed set of places and exceptional subgroups. |
| [Finding](#finding) | [CZ05 exceptional groups](../../literature/pdf/CZ05.pdf#page=13) | Page 13, end of the proof of Proposition 2 on connected subgroups through the identity. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the continued assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure and unrestricted alternatives for assessing the scope of (6). |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the positive gap or shrinking sequence, without a completion review. |
| [Finding](#finding) | [Allocation of 15 December 2026](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation requirement and the boundary of the proposed test. |
| [Finding](#finding) | [S8 pair](../../strategies/Yin_S_G0008.md#signed-frobenius) | Identification of the powered pair and the earlier upper estimate for comparison only. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Splitting, single-shift estimate, grid comparison, reciprocity qualification and fixed-prime test. |
| [Finding](#finding) | [R1803](Yin_R_G1803_v1.md#finding) | Family (II), conjugate independence, intersection estimate, simultaneous selection, recovery and limits. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Dyadic field argument and attribution to Mil20b, Propositions 3.53 and 6.2, only. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Both directions of the sampling comparison and the integer qualification. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Difference proof, fixed-prime specialization, earlier-mass qualification and selected v110 proof digest. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Current v111 text and its fixed-prime difference argument specialized to trivial corrections. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Integral Euler recursion only. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Integer radial estimate with uniform control by the occupied count. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reflection and single-measure interpolation through twice the endpoint. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure estimate and dependence of its constants and trimmed endpoint. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Extraction, all-power endpoint and strict reciprocity threshold. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed direct norm-product formula and degree descent only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rational observation space, rank and common kernel only. |
