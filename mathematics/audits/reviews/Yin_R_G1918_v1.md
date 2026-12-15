---
author: Yin
---

# Independent review of the net loss on a path with one strengthened edge

<a id="finding"></a>
## Finding on C917 v211

At 2026-12-15T16:29 UTC I found a blocking error in the deduction after (16) for \(b=2,N-2\).
I support all assertions through (3) for every \(k\ge8\), the alternatives (7) under \(D=1,\ k\ge50\), and the contradiction in the interior case.
I withhold support for the complete proof of (4) and the corresponding exclusion in the scope paragraph.
The error concerns an upper bound and supplies no counterexample to (4).

I reviewed the entire [working candidate](../../claims/Yin_C_G0917_v211.md#statement) for Sheng Yin as a separate agent outside proof development, with no collaborator dialogue or proposed repair.
Before opening the file I verified SHA-256 `BF921CEABE54A8E22D015C43515AA67781B643E4ECD94BDC83C72B7326131E1D`.
The review covers that text before any later assessment.
I read the assignment, rules, Task and allocation, then checked v211 from its own hypotheses and formed my first findings before consulting earlier verdicts.
I derived the endpoint and coefficient calculations independently of v209, then compared the cited passages and consulted earlier reviews at the scopes below.
At 2026-12-15T16:33 UTC I also compared the newly available independent R1917 finding on the matching v209 input, limited to division, gcd propagation, full recovery and construction quantifiers.
That review supplies no justification for the endpoint estimate in v211.
I found no local erratum.
This is a mathematical review with exact rational arithmetic checks, without proof-assistant verification or a Task completion decision.

### The step that blocks acceptance

For either endpoint cut, (16) has \(6-L_b=4\), and \(1-4\delta\ge21/25\).
Substituting the stated \(Z\ge5W\) and \(2W^2\le1.02\delta W\) into the terms involving \(W,Z\) gives
\[
 4W-(1-4\delta)Z+2W^2+4\delta W
 \le \bigl(4-5+(20+1.02+4)\delta\bigr)W
 =(-1+25.02\delta)W.
\]
The factor \(4\delta\) multiplies all of \(5W\).
The claimed bound with \(9.02\delta\) removes an additional \(16\delta W>0\) without justification.
At the allowed upper endpoint \(k=50,\ \delta=1/25\), the coefficient obtained by this substitution is \(1/1250\), whereas the claimed coefficient is \(-799/1250\).
The other coefficient \(-2+5.16\delta\) is indeed at most \(-1.7936\).
The printed termwise sign argument therefore fails.
A positive coefficient of \(W\) alone says nothing conclusive about the sign of the sum.
Acceptance requires a justified strict bound \(C<0\) throughout the second alternative of (7) and independent review of the affected deduction.

### Exact integrality and both ends

Multiplying the path recurrence by \(q_iq_{i+1}\) replaces \(q_iq_{i+1}w_i\) by \(q_{i-1}q_{i+2}\).
The initial values give \(G_2=q_2x^2-q_0q_3\).
The recurrences at \(i-1,i-2\) give the two congruences, with \(q_0G_1=xq_0\) replacing the second recurrence at \(i=2\).
The numerator times \(q_{i-1}^2\) reduces to the negative dividend in (1) times \(G_{i-1}\), and adjacent coprimality permits cancellation through \(i=N-1\).
Since \(q_N=1\), monicity and odd parity give the integral \(H\) of degree \(r\).
The term \(u^r(2+u+u^{-1})^j\) has extreme powers \(r-j,r+j\) with coefficient one.
Descending from degree \(2r\) to \(r\) recovers all coefficients of \(H\), and division of \(R\) by \(1+u\) recovers \(P\).
Thus integrality concerns the full polynomial before the cubic test is selected.
Fixed vertices and disjoint edge transpositions are the only determinant contributions, giving \([u]R=N-\sum w_i=1+D\).

The two neighbor squares are units modulo \(q_i\), giving equal gcds with \(q_{i-2}\) and \(q_{i+2}\).
Propagation from \(q_1=1\) suffices on the odd subsequence without dividing any even entry.
An even index \(i\le c\) with \(h_i=1\) forces both odd neighbors to equal one.
Until the last even \(e\le c\), each next even ratio is a positive integer at most one.
The product \(w_ew_{e+1}\) then makes the integer \(h_{e+2}\) exceed one by at least \((100k^2-k-1)/(100k^3)>0\) while it is at most \(1+2/k<2\).
Reversing the list interchanges the summands in (1), sends a vertex \(i\) to \(N+1-i\) with reciprocal ratio, and sends an edge \(i\) to \(N-i\) with unchanged weight.
This preserves vertex parity, interchanges the distance conditions and covers every even index on the right.
Equality \(w_i=1\) forces mutual divisibility of \(q_i,q_{i+2}\) by adjacent coprimality and then equality of \(q_{i-1},q_{i+1}\).
One of the resulting unit ratios has even index.

In particular \(t=h_2\) and \(s=1/h_{N-1}\) are integers at least two.
At \(2,N-1\) the dividends in (1) are \(q_0t^2+q_4,\ q_{N-3}+s^2q_{N+1}\), giving the two integral sums and hence positive integral \(ty_L,sy_R\).
The product telescopes to \(h_{N-1}/h_2=1/(ts)\) before removing \(w_c\).
For \(D\le0\) the remaining product would be at least \(1-\delta\ge3/4\) and at most \(1/4\).
This verifies (3).

### Location of the cut

With \(D=1\), the losses sum to \(1+\delta\), where \(0<\delta\le1/25\).
If \(y_L\ge1\), then \(sy_R\ge1\) gives \(s\ge1/\delta\), and the product excluding edge 2 in (3) is at least \(1-\delta\).
This yields \(W\le625\delta/1248<0.51\delta\) and \(d_1=y_L-1+W\ge W\).
Reversal takes \(t,y_L,2,1\) to \(s,y_R,N-2,N-1\), including the equality case \(y_R=1\).

When \(y_L,y_R<1\), the numbers \(A,B\) are positive integers with \(t\ge A+1,\ s\ge B+1\).
In particular \(y_L\ge1/(A+1)\) and \(y_R\ge1/(B+1)\).
The lower bounds \(w_2\ge A/t,\ w_{N-2}\ge B/s\) leave loss \(1+\delta-Y\) in the other factors.
This gives (8) when \(Y\ge\delta\), and its left side is negative when \(Y<\delta\).
With one of \(A,B\) equal to one and the other at least two the lower bound is \(23/25+2/3>1\).
If both equal one, \(7/6>1+\delta\) forces \(t=s=2\).
Then \(h_3=1+2d_1\) and \(1/h_{N-2}=1+2d_{N-1}\).
The middle product includes \(w_c\) and is at least \(1-\delta^2\), giving \(1/2<1-\delta\le h_4=q_5/2\le625/624<3/2\), impossible by the even-index restriction.

For \(A,B\ge2\), \(Y\ge2\delta\) makes the left side of (8) at least \(4/3\).
Thus \(\Pi\le y_Ly_R\le Y^2/4<\delta^2\).
The chord of \(\log(1-v)\) on \([0,1/2]\) would give \(\Pi\ge4^{-(1+\delta)}>1/16\) if every loss there were at most \(1/2\).
A loss exceeding one half must be interior by \(Y<2\delta\).
Its complementary weight satisfies \(W(1-\delta-W)\le\Pi\), with \(1-\delta-W>23/50\).
Hence \(W<3\delta^2\), and using \(Y\le\delta+W\) gives the increasing upper factor \((1+3\delta)^2/[4(1-\delta-3\delta^2)]\le196/597<1/3\) on \(\delta^2\).
Both alternatives give \(W\le0.0204\), forcing \(\lvert b-c\rvert\ge4k\).

### Cubic comparison

With the comparison edge cut, the two unit paths give \(U_bU_{N-b}\) by the determinant recurrence.
There are four exponent pairs summing to three for \(3\le b\le N-3\) and three for \(b=2,N-2\).
Each selected edge contributes \(+ue_i\) in the expansion about the comparison, so the two negative perturbations are \(-W,-\delta\).
The remaining matching sum is exactly the product of the interval polynomials after deleting the selected vertices, even when the cut itself is selected.
Consequently (10) counts each term once and \(T=\delta+W,\ V=2T\le3.02\delta\le3.1\delta\).

Deleting the vertices of one edge gives the three length lists in (11) according to its position relative to the cut.
For \(p\) nonempty intervals and \(a\) of length at least two, the quadratic coefficient is \(a+\binom p2\).
Separation and the end distances give \(L_c=6\).
At \(b=3\) the two lengths after deleting \(b\) are \(2,N-4\), giving \(L_b=3\) as for every interior cut, while \(L_1=L_2=2\).
At \(b=2\) they are \(1,N-3\), giving \(L_b=2\) and \(L_1=1\).
Reversing interval order gives the stated values for the reflected cuts \(N-3,N-2\) and indices \(N-1,N-2\).
I obtain \(L=(6-L_b)W-Z\), with \(Z\ge5W\) at either second edge.

Two disjoint deletions give at most four nonempty components, with exactly three for \(b,c\) since the middle length is \(\lvert b-c\rvert-2\) and both outer lengths are positive.
For \(L_i=6\) and \(\lvert i-c\rvert\ge3\), vertices \(c-1\) through \(c+2\) remain connected before deleting \(c,c+1\), so \(n_{ic}=4\).
For \(b=3\) either short-side deletion leaves one vertex and \(n_{ic}=3\), while for \(b=2\) the short side vanishes and \(n_{1c}=2\).
Reflection gives the same counts at the other end.
Indices with \(L_i<6\) cost at most \(4Z\) in (13).
The four remaining possible exceptions have total loss at most \(0.04\delta^2\) by \(1/k\le\delta\), giving the additional \(0.16\delta^2\).
The positive pairs from \(I\) cost at most \(2T^2\), the \(b,I\) terms are nonpositive, and the \(b,c\) term is \(3W\delta\le4W\delta\).
Combining the \(c,I\) term with these bounds gives (14), including \(+4\delta Z\).
The triple terms use the constant coefficient one and are bounded in absolute value by \(V^3/6\le(29791/6000)\delta^3<5\delta^3\).

This verifies (16) with \(5.16\delta^3\).
In the interior case the upper factor on \(\delta^2\) is at most \(-4162/5625<-0.73\).
In both cases the absolute estimate at \(V=0.124\) is \(72662791/93750000<0.776\).
Since \(C\) is an integer, strict negativity gives the stated contradiction wherever established.
The absolute bound alone allows zero.

### Sources and limits

I checked the [Brouwer and Haemers manuscript](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=91) dated 1 February 2011, Proposition 5.1.1(viii), printed pp. 81–82 (PDF 91–92), including its reference to [§1.2.1](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=13), printed p. 3 (PDF 13).
The cycle expansion there gives the signed matching counts for the ordinary adjacency matrix of a tree.
This is accurate attribution, with the weighted formula derived in v211 itself.
The unit-path recurrence and single-edge change in C437 and C564 are precedents only.
Their selected findings are self-reviews.
The independent C910 review concerns the rank test, and v211 checks full recovery directly without assuming irreducibility or power-degree preservation.
I found no unresolved external proof input or attribution issue for this argument.

The conditions match v209 (1)–(5), since the end distances imply \(N\ge8k\) and positivity follows from the list.
The division and odd-index gcd propagation are proved again in v211.
No spectral, moment or asymptotic conclusion of v209 enters the proof.
The argument makes no exclusion of \(D=1\) for \(8\le k<50\) or of lists with \(D\ge2\) at arbitrarily large \(k\).
Negating the construction would require an integer \(K\ge8\) such that for every integer \(k\ge K\), every odd \(N\), every list of positive integers and every edge \(c\), at least one required condition fails.
Even that negation would leave both alternatives of the unrestricted total Mahler measure problem undecided by this route.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v211.md#statement) | All hypotheses and conclusions (1)–(4), with support through (3) and the endpoint gap for (4). |
| [Finding](#finding) | [Complete polynomial](../../claims/Yin_C_G0917_v211.md#proof) | Exact division, parity, (5), recovery of all coefficients and the linear coefficient of R. |
| [Finding](#finding) | [Ends](../../claims/Yin_C_G0917_v211.md#endpoints) | Odd gcd propagation, even ratios, reversal (6), strict losses, integrality, product and positivity in (3). |
| [Finding](#finding) | [Small weight](../../claims/Yin_C_G0917_v211.md#cut) | Dichotomy (7) under unit loss and separation from the strengthened edge. |
| [Finding](#finding) | [Large end loss](../../claims/Yin_C_G0917_v211.md#a-loss-of-at-least-one-on-an-end-pair) | Endpoint product bound and the adjacent loss in either orientation. |
| [Finding](#finding) | [Small end losses](../../claims/Yin_C_G0917_v211.md#when-both-end-pairs-lose-less-than-one) | Integer cases, chord estimate and the constant 196/597. |
| [Finding](#finding) | [Cut comparison](../../claims/Yin_C_G0917_v211.md#cubic) | Unit paths, cubic counts, variation (9) and the weighted expansion (10). |
| [Finding](#finding) | [Linear terms](../../claims/Yin_C_G0917_v211.md#linear) | Interval lengths, both reflections, coefficients in (11)–(12) and endpoint lower bound on Z. |
| [Finding](#finding) | [Pairs and triples](../../claims/Yin_C_G0917_v211.md#pairs) | All component counts, exceptions, signs, multiplicities and constants in (13)–(15). |
| [Finding](#finding) | [Sign and integrality](../../claims/Yin_C_G0917_v211.md#contradiction) | Valid (16), interior sign and absolute bound, unsupported endpoint inference for both orientations. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v211.md#limits) | Dependence of the claimed exclusion on the failed step, untested ranges and exact negation. |
| [Finding](#finding) | [Earlier setup](../../claims/Yin_C_G0917_v209.md#statement) | Comparison of (1)–(5), the net loss and the original size range only. |
| [Finding](#finding) | [Earlier division](../../claims/Yin_C_G0917_v209.md#proof) | Provenance of the recurrence, modular induction and recovery, checked directly in v211. |
| [Finding](#finding) | [Earlier parity argument](../../claims/Yin_C_G0917_v209.md#reciprocity) | Gcd propagation only, with no use of even normalization or cofactor results. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0917_v209.md#construction) | Quantifiers and negation only, without adopting its spectral implication. |
| [Finding](#finding) | [Earlier scope](../../claims/Yin_C_G0917_v209.md#scope) | Separation of the earlier spectral and moment dependencies from the local arithmetic. |
| [Finding](#finding) | [Earlier independent review](Yin_R_G1917_v1.md#finding) | Exact arithmetic and construction quantifiers in v209 only, consulted after the initial finding. |
| [Finding](#finding) | [Observation test](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the denominator warning and full recovery comparison. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Combined rational rank and distinction from a single coefficient. |
| [Finding](#finding) | [Rank assessment](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of R1668 for the observation comparison. |
| [Finding](#finding) | [Rank review](Yin_R_G1668_v1.md#finding) | Independent evidence on the observation interface only. |
| [Finding](#finding) | [Unit path](../../claims/Yin_C_G0437_v2.md#cycle-order-polynomial) | Path recurrence within the cycle determinant, for comparison. |
| [Finding](#finding) | [Cycle assessment](../../claims/Yin_C_G0437_v2.md#decision-complete-current-self-adoption) | Selection of R640 for the unit-path precedent. |
| [Finding](#finding) | [Cycle review](Yin_R_G0640_v1.md#current-cycle-surgery-whole-finding) | Self-review consulted for the unit-path passage. |
| [Finding](#finding) | [Single-edge variation](../../claims/Yin_C_G0564_v1.md#one-heavy-edge-complete-polynomial) | Matching contribution of the changed edge square only. |
| [Finding](#finding) | [Weighted cycle assessment](../../claims/Yin_C_G0564_v1.md#decision-complete-current-whole-self-adoption) | Selection of R750 for the single-edge precedent. |
| [Finding](#finding) | [Weighted cycle review](Yin_R_G0750_v1.md#weighted-cycle-whole-self) | Self-review consulted for the single-edge calculation. |
| [Finding](#finding) | [BH12 citation](../../claims/Yin_C_G0917_v211.md#cubic) | [Proposition 5.1.1(viii)](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=91) and [§1.2.1](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=13) in the cited author manuscript, unweighted attribution only. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual assignment and selected scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives for scope comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and total measure, without completion review. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the common question adopted by the individual Task. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 UTC requirement to retain the full arithmetic input, as context only. |
