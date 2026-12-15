---
author: Yin
---

# Independent review of the two-unit loss bound for weighted paths

<a id="finding"></a>
## Whole-proof finding on C917 v215

At 2026-12-15T16:41 UTC I found that the [statement of C917 v215](../../claims/Yin_C_G0917_v215.md#statement) is supported in full.
Under (1)–(2) the strict inequalities and all of (3) hold for every integer \(k\ge8\).
For \(k\ge50\) each of the cut alternatives in (7) leads to \(-1<C<0\) for the integral cubic coefficient difference under \(D=1\).
This proves (4) uniformly in the length, the strengthened edge and all integer parameters, including the two unrestricted outer entries.

I reviewed this for Sheng Yin as a separate agent with no role in developing either proof or the correction and no collaborator dialogue.
Before inspecting v215 I verified the working file's SHA-256 `0391B2EA1CB9C94014D7CC7314A027547FA282EE6A2DB607C62A90494C02BDE9`, before any later decision append.
The assignment identified the replacement, and the candidate's own preamble described the earlier objection.
I checked the statement, entire derivation, corrected endpoint estimate and limits from the candidate and the cited mathematical passages before opening any review finding.
I then consulted R1918, the erratum and the relevant allocation entry, compared v211 with v215 and checked the selected evidence for the cited inputs, including the further reference to §1.2.1 in the graph source.
I used exact rational arithmetic to check the numerical bounds.
This is an independent mathematical review without proof-assistant verification or a decision on any Claim or Task.

### Arithmetic and the two ends

In the prefix determinant recurrence, multiplication by \(q_iq_{i+1}\) turns the weight factor into \(q_{i-1}q_{i+2}\).
This gives the stated recurrence for \(G_i\), with \(G_0=q_0\) and \(G_2=q_2x^2-q_0q_3\).
Reducing the two preceding recurrences modulo \(q_i\), with \(xG_0=q_0G_1\) at \(i=2\), gives
\[
 q_{i-1}^2(q_{i+1}xG_i-q_{i+2}G_{i-1})
 \equiv-(q_{i-2}q_{i+1}^2+q_{i-1}^2q_{i+2})G_{i-1}.
\]
Condition (1) and cancellation of the coprime multiplier justify each division through \(i=N-1\).
Thus \(q_N=1\), monicity and parity give \(f_N=xH(x^2)\) with \(H\) integral of degree \(r\).
In (5) the basis polynomial \(u^r(2+u+u^{-1})^j\) has extreme powers \(r-j\) and \(r+j\), both with coefficient one.
Descending to degree \(r\) therefore recovers every coefficient over the integers, and \(R/(1+u)=P\) exactly.
The argument establishes integrality of the full polynomial before using individual coefficients.
Fixed vertices contribute \(1+u\) and transpositions contribute \(-uw_i\), with no longer cycles on a path.
Hence \([u]R=N-\sum_iw_i=1+D\) proves integrality of \(D\).

Taking gcds modulo \(q_i\) cancels both adjacent squares in (1), propagating the odd subsequence gcd from \(\gcd(q_1,q_3)=1\) to \(\gcd(q_{N-2},q_N)=1\).
If \(h_i=1\) at an even \(i\le c\), both odd neighbors equal one.
Each subsequent even ratio through the last even \(e\le c\) is then a positive integer at most one by the intervening weights.
The next even ratio is the integer \(h_{e+2}=q_{e+3}=w_ew_{e+1}\), since \(q_{e+1}=h_e=1\).
For either parity of \(c\) the product lies between \((1+1/k)(1-1/(100k^2))>1\) and \(1+2/k<2\).
The distances in (2) ensure these indices exist.
Reversal interchanges the summands in (1), preserves parity of vertices, inverts the corresponding ratios and reverses the weights as in (6).
It therefore excludes equality for the remaining even indices.
If \(w_i=1\), adjacent coprimality forces mutual divisibility of \(q_i,q_{i+2}\), then equality of \(q_{i-1},q_{i+1}\), making one even ratio one.

It follows that \(t=h_2,\ s=1/h_{N-1}\) are integers at least two and every ordinary loss is positive.
At \(2,N-1\) the dividends in (1) are \(q_0t^2+q_4\) and \(q_{N-3}+s^2q_{N+1}\).
Division gives \(t(w_1+w_2)\) and \(s(w_{N-2}+w_{N-1})\), proving the endpoint integrality in (3).
The product from edge \(2\) to edge \(N-2\) telescopes to \(1/(ts)\).
After removal of \(w_c\) the product \(\Pi\) is at most \(1/4\), whereas \(D\le0\) would give \(\Pi\ge1-\delta\ge3/4\).
This verifies (3) without any even-index normalization.

### Exhaustion of the cuts under unit loss

For \(k\ge50,\ D=1\), the total ordinary loss is \(1+\delta\), with \(0<\delta\le1/25\).
If \(y_L\ge1\), then \(1/s\le y_R\le\delta\) and \(\Pi\ge w_2(1-\delta)\).
Thus \(W=w_2\le\delta/[2(1-\delta^2)]\le625\delta/1248<0.51\delta\) and \(d_1=y_L-1+W\ge W\).
Reversal covers \(y_R\ge1\), including equality.

Otherwise \(A,B\) are positive integers strictly below \(t,s\), giving \(y_L\ge1/(A+1),\ y_R\ge1/(B+1)\).
Removing \(w_2,w_{N-2}\) leaves loss \(1+\delta-Y\).
Their bounds \(A/t,B/s\) from below give (8) for \(Y\ge\delta\), and (8) is automatic for \(Y<\delta\).
With one of \(A,B\) equal to one and the other at least two, the left side of (8) is at least \(23/25+2/3>1\).
If both equal one, \(Y\le1+\delta<7/6\) forces \(t=s=2\).
Now \(h_3=1+2d_1\) and \(1/h_{N-2}=1+2d_{N-1}\).
Including \(w_c\) gives \(h_{N-2}/h_3\ge1-\delta^2\), while \(w_3\ge1-\delta\).
Consequently \(1/2<1-\delta\le h_4=q_5/2\le625/624<3/2\), forcing the excluded even ratio one.

For \(A,B\ge2\), \(Y\ge2\delta\) would give \(AB(Y-\delta)\ge ABY/2\ge4/3\).
Hence \(\Pi\le y_Ly_R\le Y^2/4<\delta^2\).
If all its losses were at most \(1/2\), concavity on that interval would give \(\log\Pi\ge-(1+\delta)\log4\), a contradiction.
Since \(Y<2\delta\), the edge \(b\) with loss greater than \(1/2\) lies outside both end pairs, so \(3\le b\le N-3\).
Its weight \(W\) satisfies \(W(1-\delta-W)\le\Pi\) with \(1-\delta-W>23/50\), so \(W<3\delta^2\).
Using \(Y\le\delta+W\) now bounds \(W/\delta^2\) by \((1+3\delta)^2/[4(1-\delta-3\delta^2)]\le196/597<1/3\).
In both alternatives \(W\le0.0204\) forces \(\lvert b-c\rvert\ge4k\), allowing equality in the distance.

### Cubic coefficient and the corrected endpoint estimate

The unit-path recurrence gives \(U_m\), including \(U_0=1\).
Thus the cut polynomial \(U_bU_{N-b}\) has cubic coefficient four when both lengths are at least three, and three when one length is two.
Expanding each selected transposition as \(-u\bar w_i+ue_i\) gives a unique set of perturbed edges in each term.
Deleting their vertices leaves precisely the unit intervals of (10), including when the cut edge itself was selected.
This checks the signs \(e_b=-W,\ e_c=-\delta\), the remaining loss \(T=\delta+W\) and \(V=2T\le3.02\delta\).

For a single deletion, removing vertices \(i,i+1\) splits just the corresponding side in (11), or shortens both sides by one if \(i=b\).
The \(a\) choices of one quadratic and \(\binom p2\) choices of two linear terms give \(L_i\le6\).
The distances force \(L_c=6\).
The lengths \(b-1,N-b-1\) give \(L_b=3\) in the interior and \(L_b=2\) at either second edge.
For \(b=3\), removing the vertices of edge \(1\) or \(2\) leaves positive lengths \(1,N-3\) and gives \(L_1=L_2=2\).
For \(b=2\), removing the vertices of edge \(1\) leaves just \(N-2\) vertices in one interval, giving \(L_1=1\).
Reflection gives the stated values at \(N-3,N-2\).
Thus \(L=(6-L_b)W-Z\), with the adjacent loss alone giving \(Z\ge5W\) in either endpoint case.

Adjacent edges cannot occur together.
For disjoint edges each deletion adds at most one component to the two initial intervals, giving \(n_{ij}\le4\).
The pair \(b,c\) leaves three positive lengths, with middle length \(\lvert b-c\rvert-2\).
When \(L_i=6\) and \(\lvert i-c\rvert\ge3\), the three surviving intervals after deleting \(i,i+1\) include the intact segment from \(c-1\) through \(c+2\).
Deleting \(c,c+1\) splits its interval, so \(n_{ic}=4\).
The deletions on the shorter side above leave respectively one vertex or none there, giving counts three and two with \(c\), also after reflection.
Indices with \(L_i<6\) cost at most \(4Z\) in (13).
The four possible remaining exceptions cost at most \(16/(100k^2)\le0.16\delta^2\).

Pairs inside \(I\) contribute at most \(2T^2\), and those joining \(b\) to \(I\) contribute nonpositively.
The pair \(b,c\) contributes \(3W\delta\).
Using \(4W\delta\) for the last bound and (13) for the pairs with \(c\) gives
\[
 Q\le2T^2+4W\delta-4\delta T+4\delta Z+0.16\delta^3
   =-2\delta^2+2W^2+4\delta W+4\delta Z+0.16\delta^3.
\]
Every residual constant term is one, and six orderings per triple give \(\lvert E\rvert\le V^3/6\le(29791/6000)\delta^3\).
These estimates yield (16) with the stated \(5.16\delta^3\).
In the interior \(3W\le\delta^2\) and the coefficient of \(Z\) is negative, giving \(C/\delta^2\le-4162/5625<-0.73\).

For \(b=2,N-2\), the factor \(1-4\delta\ge21/25\) multiplies the entire lower bound \(5W\).
Including \(2W^2\le1.02\delta W\) yields
\[
 4W-(1-4\delta)Z+2W^2+4\delta W
 \le(-1+25.02\delta)W
 \le0.02\delta W\le0.0102\delta^2 .
\]
The middle inequality uses \(25\delta\le1\) and \(W>0\), even at \(\delta=1/25\) where the coefficient is \(1/1250\).
The last uses the endpoint bound in (7).
This gives \(C/\delta^2\le0.0102-2+5.16/25=-8917/5000<0\).
In both cases \(V\le0.124\) gives \(\lvert C\rvert\le6V+2V^2+V^3/6\le72662791/93750000<0.776\).
Thus the difference between two integral cubic coefficients would lie strictly between \(-1\) and zero.
This rules out \(D=1\), so (3) gives \(D\ge2\) and the ordinary losses sum to at least \(2+\delta\).

### Earlier objection, sources and limits

I matched v211 to the digest in [R1918](Yin_R_G1918_v1.md#finding).
From the statement onward the only change is the endpoint calculation after (16).
The earlier coefficient \(9.02\delta-1\) omitted \(16\delta\) from the multiplier of \(W\).
The calculation above resolves the issue recorded under `mathematics/erratum.md#endpoint-sign-in-the-cubic-coefficient` for v215 and both reflected cases, including the use of the sign in (4) and the final scope paragraph.
The objection stands for the unselected v211.
I found no adopted consumer of that argument.

The pre-decision texts of C917 v209 and C910 v16 match the inputs identified by R1917 and R1668.
I consulted these independent findings for the arithmetic and construction quantifiers and for the observation criterion, respectively.
The distances imply \(N\ge8k\), and positivity of the list gives positive weights, so the hypotheses agree with v209.
The division and odd gcd argument are local in v215.
No spectral, moment or asymptotic result from v209 is needed.
Full recovery in (5) holds even for reducible \(P\), without imposing the hypotheses of the deficient-rank perturbation theorem or claiming that a cubic coefficient detects every denominator.

I verified the unweighted tree attribution against Brouwer and Haemers, *Spectra of Graphs*, author manuscript of 1 February 2011, [Proposition 5.1.1(viii)](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=91), printed pp. 81–82 (PDF 91–92), and the [determinant expansion in §1.2.1](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=13), printed p. 3 (PDF 13).
Each matched edge gives one negative cycle contribution for ordinary adjacency.
The weighted identity is derived directly in v215.
C437 and C564 supply precedents for the unit path and variation of a squared edge weight, with self-reviews at those passages.
I found no outstanding attribution or external mathematical premise at the scope used here.

The proof leaves \(D=1\) for \(8\le k<50\) undecided and leaves open the existence of lists with \(D\ge2\) for arbitrarily large \(k\).
Negating the v209 construction requires some integer \(K\ge8\) such that for every integer \(k\ge K\), every odd length \(N\), every positive integer list and every edge \(c\), at least one required condition fails.
The loss bound leaves that assertion open.
Even such an exclusion would decide neither alternative for the total logarithmic Mahler measure of unrestricted nonzero integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v215.md#statement) | All parameters, hypotheses, strict inequalities and conclusions (1)–(4) at both thresholds. |
| [Finding](#finding) | [Integral polynomial](../../claims/Yin_C_G0917_v215.md#proof) | Prefix division, parity, full recovery in (5), matchings and integrality of D. |
| [Finding](#finding) | [Both ends](../../claims/Yin_C_G0917_v215.md#endpoints) | Odd gcds, even ratios, reversal (6), strict loss, integral endpoint sums, product and positivity. |
| [Finding](#finding) | [Cut](../../claims/Yin_C_G0917_v215.md#cut) | Exhaustion in (7) for unit loss and separation from the strengthened edge. |
| [Finding](#finding) | [Large end loss](../../claims/Yin_C_G0917_v215.md#a-loss-of-at-least-one-on-an-end-pair) | Both endpoint weights and adjacent losses, including equality at one. |
| [Finding](#finding) | [Smaller end losses](../../claims/Yin_C_G0917_v215.md#when-both-end-pairs-lose-less-than-one) | All integer cases of (8), half-integer contradiction, logarithmic bound and interior constant. |
| [Finding](#finding) | [Cut polynomial](../../claims/Yin_C_G0917_v215.md#cubic) | Unit intervals, cubic counts, total variation and expansion (9)–(10) including a selected cut. |
| [Finding](#finding) | [Linear part](../../claims/Yin_C_G0917_v215.md#linear) | Lengths in (11), boundary values and reflections, identity (12) and endpoint bound on Z. |
| [Finding](#finding) | [Pairs and triples](../../claims/Yin_C_G0917_v215.md#pairs) | Component counts, exceptional indices, signs and constants in (13)–(15). |
| [Finding](#finding) | [Integer contradiction](../../claims/Yin_C_G0917_v215.md#contradiction) | Derivation of (16), both signs including the corrected endpoint estimate, absolute bound and (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v215.md#limits) | Uniformity, remaining ranges, exact negation and distinction from the full Task. |
| [Finding](#finding) | [Earlier statement](../../claims/Yin_C_G0917_v211.md#statement) | Comparison of unchanged mathematical text through (16) and the interior estimate only. |
| [Finding](#finding) | [Earlier endpoint step](../../claims/Yin_C_G0917_v211.md#contradiction) | Location and effect of the missing factor, with no reliance on the failed bound. |
| [Finding](#finding) | [Earlier limits](../../claims/Yin_C_G0917_v211.md#limits) | Dependence of the old exclusion on the failed estimate. |
| [Finding](#finding) | [Earlier finding](Yin_R_G1918_v1.md#finding) | Prior independent objection and its scope in the rolling endpoint erratum, compared after first findings. |
| [Finding](#finding) | [Path conditions](../../claims/Yin_C_G0917_v209.md#statement) | Original (1)–(5), net loss and domains. |
| [Finding](#finding) | [Path division](../../claims/Yin_C_G0917_v209.md#proof) | Recurrence, modular cancellation, parity and coefficient recovery rechecked in v215. |
| [Finding](#finding) | [Path gcds](../../claims/Yin_C_G0917_v209.md#reciprocity) | Propagation on odd indices before any normalization. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0917_v209.md#construction) | Required simultaneous conditions, unbounded parameter and exact negation. |
| [Finding](#finding) | [Earlier inputs](../../claims/Yin_C_G0917_v209.md#scope) | Separation of the arithmetic from spectral and measure inputs. |
| [Finding](#finding) | [Path assessment](../../claims/Yin_C_G0917_v209.md#decision-weighted-path) | Selection of R1917 and limits of the conditional assertion. |
| [Finding](#finding) | [Path review](Yin_R_G1917_v1.md#finding) | Independent evidence consulted for exact division, full recovery, odd gcds and construction scope. |
| [Finding](#finding) | [Rank criterion](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses of the denominator warning and scope of full identification. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational coordinates and combined rank compared with the triangular recovery. |
| [Finding](#finding) | [Rank assessment](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Evidence selected for the rank comparison. |
| [Finding](#finding) | [Rank review](Yin_R_G1668_v1.md#finding) | Independent finding consulted for the observation interface only. |
| [Finding](#finding) | [Unit path](../../claims/Yin_C_G0437_v2.md#cycle-order-polynomial) | Path recurrence within the cycle calculation as precedent. |
| [Finding](#finding) | [Cycle assessment](../../claims/Yin_C_G0437_v2.md#decision-complete-current-self-adoption) | Selected self-review of the precedent. |
| [Finding](#finding) | [Cycle review](Yin_R_G0640_v1.md#current-cycle-surgery-whole-finding) | Self-review consulted for the unit path only. |
| [Finding](#finding) | [Edge change](../../claims/Yin_C_G0564_v1.md#one-heavy-edge-complete-polynomial) | Single-edge matching variation as precedent. |
| [Finding](#finding) | [Weighted cycle assessment](../../claims/Yin_C_G0564_v1.md#decision-complete-current-whole-self-adoption) | Selected evidence for the changed edge square. |
| [Finding](#finding) | [Weighted cycle review](Yin_R_G0750_v1.md#weighted-cycle-whole-self) | Self-review consulted for the matching contribution only. |
| [Finding](#finding) | [BH12 attribution](../../claims/Yin_C_G0917_v215.md#cubic) | [Proposition 5.1.1(viii)](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=91) and [§1.2.1](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=13) in the cited manuscript, ordinary tree adjacency only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective for scope comparison. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure over all nonzero integer polynomials, without completion review. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope adopted by the participating Task. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation, simultaneous path conditions and unselected v211 on 2026-12-15 UTC. |
