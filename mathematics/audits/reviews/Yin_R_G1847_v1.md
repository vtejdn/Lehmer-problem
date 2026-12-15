---
author: Yin
---

# Independent review of changes of sign at both ends of long gaps

<a id="finding"></a>
## The integral and matching estimates hold for the whole aligned difference

At 2026-12-15T10:21 UTC I found the full [G0345 v937 statement](../../claims/Yin_C_G0345_v937.md#statement) and argument supported, including (1)–(11), the uniformity assertions, the empty-interval example and the limits on all these conclusions.
The gap is uniform for each fixed \(C_0>0,\ A\ge0\) under \(J\le C_0(1+H)^A\).
The estimate outside \(\mathcal R_\kappa\) holds for each fixed \(0<\kappa<1/60\).
I found no blocking mathematical defect or outstanding source requirement at this scope.

Yin is the human record author.
I was a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, defense or preceding verdict on this candidate.
I received the fixed path and digest, Task context and review instructions.
Before inspection I verified the SHA-256 of the 33,422-byte working file before any decision append as `B2202F104F9ADD11FFCC86387BB084C916E9FFB1253D0C4BD688791FFEF61AC7`.
I read the applicable rules and Task materials, then the candidate, the needed mathematical arguments and source units.
I formed my own first findings before consulting the earlier Claim assessments and project review conclusions.
I then compared the relevant findings and bindings, followed the supporting arguments through the uses below and checked the specified primary passages.
There was no local `mathematics/erratum.md` or relevant pending objection in maintenance.
This is a proof review with no Claim adoption or Task completion decision.

### Reduced inputs and the empty-interval obstruction

The two multiplicities of \(z-1\) before reduction are even, so the monic gcd has constant term one and measure zero.
Removing it preserves the degree difference, shift and quotient.
The surviving degree \(D\) exceeds \(D-\ell\), so \(P\) is monic with constant term one.
The nonempty set \(S\) counts distinct poles, including order one when present, whereas \(b_\theta\) retains the full signed multiplicity.
The support of either sign is a union of whole primitive orbits.
Consecutive points in a backward list are consecutive in \(S\), also across zero.
Any positive gap at orders \(q,r\) is an integer multiple of \(1/[q,r]\), proving the edge threshold.
A matching uses distinct orders even if a pair has many witnesses.
The default \(J=1\) covers an empty graph, including \(Y=1\).

For (4), counting nonunits bounds the deficit in the sum of the \(n\) totient ratios by \(n\sum_{m\ge2}m^{-2}+O(\log(R+n))\).
The coefficient of \(n\) is strictly below one, giving \(N\asymp nR\) for \(R=n^3\).
Choosing the least even \(n\) as prescribed permits every sufficiently large real \(t\), with \(Na=t\) exactly and \(qa\le (R+n)/(32R)<1/8\).
On the indicated set the distance to an integer falls by at most \((q-R)x<1/8\) from \(\|Rx\|\ge1/4\).
The full periods alone give measure at least \(\lfloor R/(8n)\rfloor/(2R)\gg1/t\).

The first pair supplies a strictly positive even degree difference and every other pair adds a nonnegative even difference.
The factors have constant term one and the orders are disjoint between the two products.
Since \(2/(R+n-1)>1/R\), no larger numerator intervenes in the block of unit numerators.
For \(j=n/2-1\), \(Nj\le n^2R\le R^2\), so all \(j\) opposite-sign pairs give disjoint edges at that very threshold.
The upper bound \(n/2\) gives \(J\asymp t\).
Also \(K\gg n\), the interval meets at most two dyadic intervals, and \([R,R+1]=R(R+1)\) gives \(B\gg R/n\).
Dividing the variance by \(4t^2\) gives the quoted upper bound.
The example refutes a uniform \(o(1/t)\) bound, including any indicated logarithmic saving.
It leaves \(O(1/t)\) undecided and provides no small-measure conclusion.

### Uniform inputs for selected gaps

The first 49,554 bytes of v934 and 21,506 bytes of v935 reproduce the respective digests in R1836 and R1838, ending immediately before the assessment append in each case.
I checked the following uses of their arguments against those independent findings.

For v934 the small-radius count has mean \(2Na\) with disjoint numerator intervals at each denominator, including the two pieces at order one.
At larger radii the ordered pair calculation retains all lifts, with the zero lift contributing exactly \(2Na\).
For unequal prime valuations the difference numerator must be a unit at that prime.
At equal positive valuation \(i\) the local counts are \(p^{i-1}(p-1)\) or \(p^{i-1}(p-2)\) according as that numerator is divisible by \(p\) or not.
The triangular overlap and the four ranges of the weighted estimate give a summable excess over the independent main term even for widely separated orders.
In a band \(Y_0/2<a[q,r]\le Y_0\) the ordinary excess costs \(O_\eta(t^{1+\eta}Y_0^{-\eta/2})\).
The exceptional ranges gain \(b^{-2}\) or \(e^{-4Y_0}\) at \(b=4Y_0^2\), or the faster decay from moving the cutoff to \(be^{j/4}\) when the reciprocal sum is at least \(j\ge4\).
The exact diagonal is removed in the factorial moment.

Middle halves of the selected gaps have count zero at radius \(s/4\), and each ordered pair at distance at most \(v\) contributes at least \(v\) to the factorial moment at radius \(v\).
These facts give the first and last estimates of (5) involving \(\eta\).
For the largest orbit, division of the cyclic moment of order \(A+1\) by \(q^{A+1}\) gives \(O_A(\varphi(q)^{-A})\), also directly at \(q=1\).
Subdivision decreases this power sum and yields \(E_s\ll_A(K/T)^A\).

The Fourier coefficient of one translated circle logarithm at \(n\ne0\) is \(-e(-n\theta)/(2|n|)\), by radial convergence with an integrable logarithmic majorant.
The zero-mean kernel of v934 removes the constant mode, and the series with multiplier \(|n|\) has bound \(O(\min(v^{-2},\|x\|^{-2}))\) by the coefficient sum and second differences.
At \(v=c/N\) the close-pair loss on each integer level of \(|b_\theta|\) is \(O(\sqrt{2c}\,N_j)\), since every level is a union of complete orbits.
Small fixed \(c\) leaves at least half the total variation, giving \(D\ll NH\).
The positive-real-part sums in v934 give \(2G=U_X-U_Y\) and an exponential upper tail for \(V\), hence its uniform \(L^{16}\) bound.
For a gap of length at least \(1/2\), (5) bounds \(N\) unless it is already one.
The bounded-\(K\) application of v934 is valid there, also by Jensen at zero since \(G(0)=\ell\) and all its poles lie on the circle.

For (6) each orientation separately retains separation by \(s\) after arbitrary selection.
At \(v\le s/8\) the disjoint neighborhoods of the selected ends see the full count at \(2v\).
The factorial moment for \(Nv\le1\) and the variance for \(Nv>1\) give the fluctuation term \(\sqrt{E_sT}(Nv)^{\eta/2}\) after Cauchy–Schwarz, with mean cost \(O(E_sNv)\).
Summing dyadically in \(v\) pays the pole logarithms.
The first term in (6) sums with an absolute constant using \(Ds\ll HT\), \(E_s\le T\) below one and \(E_s\ll T^{-15/16}\) above.
The other terms cost \(O_\eta(T)\) below one and \(O_\eta(T^\eta)\) above, summing to \(O_\eta(U^\eta)\) up to \(U\ge1\).
If \(E_s\ll_\kappa T^{-1-\kappa}\), choosing \(\eta=\kappa/2\) instead gives the summable powers \(-\kappa,-\kappa/4\).

### The sign of each pole and coverage from a single end

The slit map sends the disk through the right half-plane and the slit plane to the stated complement on the sphere.
Both choices of \(\tau\) are holomorphic, with center derivative of modulus \(8A_0B_0/(A_0+B_0)\asymp b\).
The two signs of the imaginary boundary coordinate of \(\xi\) give the probability density \(W_{b,r}\) after the change \(y=\tan(\pi x)\).
The simple pole at the center has residue \(b_\theta e(\theta)\) in the original variable, so multiplication by \(w/D\) gives \(|\mathcal F(0)|=|b_\theta|/(D|Z_\tau'(0)|)\gg1/(Db)\).
Infinity causes no pole since \(G(\infty)=-\ell\).
All other interior poles come from \(0<v_i<b\).
In the preimage formula \(a(v)\) decreases from one to zero, so \(R_{b,r}(v)\) is strictly increasing.
Also \(R=(1-a^2)/(1+a)^2\gg v/b\) uniformly for \(b\le r\).

The real constant in \(G(e(x))\) vanishes because \(\sum b_\phi=-2\ell\).
Thus \(iG(e(x))\) is the stated real cotangent sum.
Reversing the traversal reverses both one-sided signs together.
Every equally signed consecutive pair therefore gives an intervening zero, also for the pair starting at the center.
The open intervals are disjoint, and the zeros lift away from \(w=0\).
For a zero at distance \(v<v_i\) the positive Jensen term \(\log(1/R_{b,r}(v))\) is at least the absolute value of the negative term from the simple farther pole.
No zero is used twice.
The remaining pole costs are bounded by the sign-change sum in (7).
A pole at \(v=b\) costs no interior term, and even at a slit tip a logarithm times the inverse square root of distance is integrable.
Decreasing \(b\) removes only a suffix of the list and decreases the retained costs.

In (8) the first piece extends to \(g\), and the subsequent pieces partition the omitted interval down to distance zero.
On each piece \(x<2s_l\) bounds the denominator of \(W\) by \(O(s_l^2)\), and its numerator is \(\gg\sqrt{b_l s_l}\).
Thus one multiplication by \(O(s_l\sqrt{s_l/b_l})\) suffices for that piece.
The near translates have bounded overlap and individual \(16/15\)-power integral \(O(b_l^{-1/15})\).
The far sum has supremum \(O(1/s_l)\) and integral at most \(M_s\).
Hölder with \(V\) thus costs \((s_lM_s)^{15/16}(s_l/b_l)^{1/16}\) after multiplying by \(s_l\).
The extra square root gives \(9/16\) in (8).
Since \(s_l/b_l\le s/d\) and \(s_l M_s=2^{-l}E_s\), both sums converge geometrically, with nonnegative integrals over disjoint pieces.
Splitting by the chosen orientation costs at most a fixed factor even when the choice varies with the gap.

### The two endpoint conditions and the count at small radius

The v935 bound applies to each fixed union of complete orders.
I checked the projections in its (5)–(7) with multiplicity \(\varphi(p^b)\) in valuation class \(b\), subtracting full periods for radii beyond half a turn.
For fixed \(j\) the differences lie in mutually orthogonal spaces \(L^2(\mathcal F_{b+j})\ominus L^2(\mathcal F_{b+j+1})\), and the residual norms tend to zero.
Within a parity the later compensated factors are measurable for \(\mathcal F_{b+1}\), which gives the conditional exponential bound without independence.
For the large class the unreduced difference numerator is unique at enlarged radius \(A_0<1/4\).
The local counts give \(c_{qr}(Mj)\le2^h c_{qr}(j)\) for the product of the distinct odd primes of a tuple, including when the right side is zero.
Rescaling the overlap contributes the factor \(M\) in the factorial estimate at \(A_0/M\).
Dilation preserves the order in class zero and gives pair weight at most \(1/p\).
For \(b>0\) the first image numerator determines the common shift modulo \(p\), giving at most \(1/(p-1)\) after averaging, even with multiple preimages.
The disjoint image classes and averaging over primes give the two separate savings in v935 (11) and its use.

For \(m\ge\max(2,3t)\), bounded \(m\) or \(t\le m^{-2/\varepsilon}\) permits the factorial estimate.
For large \(m\) and bounded \(Y=m^{1-3\xi}/t\) the variance suffices.
Otherwise \(m\le N\) ensures \(A_0\le2m^{-3\xi}\), and \(L_0/u=m^{2\xi}/2\) eventually exceeds four.
With \(\xi=\varepsilon/40,\ 1/h\le\xi\), the pair estimate costs \(O_\varepsilon(t^{2-\xi/h}m^{-3+12\xi})\).
The conditional estimate loses at most \(O((1+1/t)^\xi)\) against \(t^2m^{-3+4\xi-3\xi^2}\), apart from the negligible exponential term.
This checks the small-\(t\) loss in (9).
For the endpoint moment, the count at radius \(2v_j\) includes even the neighbor at distance exactly \(v_j\) throughout the open \(v_j\)-neighborhood.
The resulting powers of \(2^{-j}\) sum in the norm for \(2<p<3\).
Choosing \(p(2/3+\kappa)>2\) bounds the area with either endpoint above the upper threshold by \(O_\kappa(T^{1-p(2/3+\kappa)})\), as needed for v935 (3).

For the remaining selections, (5) with \(A=3/\kappa\) gives \(E_s\ll_\kappa T^{-3}\) when \(K<T^{1-\kappa}\).
An endpoint within \(T^{-6}/N\) of another pole gives at most \(O(NT^{-3})\) affected gaps by the pair count at exponent \(1/2\), hence \(E_s\ll T^{-2}\).
After these exclusions each retained cost summand is \(O(\log T)\) for large \(T\).
The first term of (8) has exponent at most \(3/4-15(1-\kappa/2)/16<0\) and \(Dd\ll H\).
At the end failing a count threshold, the square root costs \(O(T^{1/2})\) or \(O(T^{2/3})\), respectively.
The two resulting bounds are both \(O_\kappa(T^{-\kappa/2}\log T)\) using (5).
Thus the lower thresholds must hold at both ends off collections of summable cost.
Disjoint intervening intervals exclude at most \(d_1Nj_T\le L/8\) long changes, leaving at least \(L/2\) short ones.
Each change uses a distinct farther point of weight at least one for the lower bound on \(Z\).

### Two matching sizes

For a nonempty \(\mathcal A\), (9) uses \(t_{\mathcal A}=\rho_{\mathcal A}/(4T^{1/3})\le1/4\), half the mean.
Every real \(m_0\ge2\) is admissible.
At every center in the open \(d_1\)-neighborhood of an endpoint, the count at radius \(2d_1\) includes all points of its list whose orders lie in \(\mathcal A\).
The neighborhoods for one orientation are disjoint, so (10) has factor \(s/(2d_1)=4T^{4/3}\).
The union entering the probability is fixed for the application, even if determined from the entire configuration.

At \(m_0=T^{1/4}\) summing over single orders costs \(\sum_q\rho_q^{2-\kappa}\le K^{-1+\kappa}\).
For \(K\ge T^{1-\kappa}\) the resulting exponent is
\[
  4/3-(2-\kappa)/3-(3-\kappa)/4-(1-\kappa)^2
    =-13/12+31\kappa/12-\kappa^2<-1-\kappa .
\]
This holds throughout \(0<\kappa<1/60\).
Off these exceptional gaps, selecting a change excludes at most \(4m_0\) changes in either list.
Before each choice the number excluded is strictly less than \(8h_Tm_0\le L/2\), so the greedy choices give \(4h_T\) distinct orders on one gap.
The condition is vacuous at \(h_T=0\).

For the pooled graphs, two matchings of size \(3j_T\) suffice since the first \(j_T\) chosen edges meet at most \(2j_T\) edges of the second matching.
If the scale fails, a maximum matching of fewer than \(3j_T\) edges in one orientation supplies a cover by its incident orders.
For nonempty \(\mathcal C_s\) this gives one nonempty set of relative mass at most \(6T^{-1/3-5\kappa}\).
Every list in that orientation for the full collection has at least \(L/4\) points from this set, since a point meets at most two changes.
Using (10) at \(L/4\ge2\) gives exponent
\[
  4/3-(2/3+5\kappa)(2-\kappa)-(1/3-\kappa)(3-\kappa)
    =-1-6\kappa+4\kappa^2<-1-\kappa .
\]
This proves (11) in the remaining range.
Empty collections cost zero, and (6) already covers bounded \(T\) in terms of \(\kappa\).
The union of the discarded families covers every gap outside \(\mathcal R_\kappa\), which proves (3) by nonnegativity.

### From the retained scales to the integer problem

At a kept scale, one matching gives \(J\ge j_T\) at its own length threshold.
The length threshold used for the two disjoint matchings is \(1/(Nj_T)\), and no implication at \(2j_T\) is used.
With \(\kappa=1/120\) and \(\alpha=2/3-6\kappa\), the floor gives \(T^\alpha<J+1\).
Thus the variable part of the sum of (6) costs \(O_\varepsilon((J+1)^{\eta/\alpha})=O_\varepsilon(J^\varepsilon)\) for \(\eta=\min(1/16,\alpha\varepsilon)\).
The logarithmic coefficient stays absolute because (3) is now at fixed \(\kappa\) and the first term of (6) was summed separately.

For \(F=P/X=1-R_0\), the identities for \(A\) and \(A-G\) give the logarithm of the maximum as \(\log|G|+\log^+|R_0|-\log|F|\) almost everywhere.
Each term is integrable even at coincident singularities.
The integrals of the last two terms before subtraction are \(H\) and \(m(P)\) since both cyclotomic products have measure zero.
In v901 (10) interior roots give the conjugated positive-real-part sum on the boundary and circle roots belong to the outside sum.
The normalized logarithmic cost is at most \(\log 6\) for each of \(P,X,Y\), including constant \(Y\).
Hence the maximum costs at most \(\log D+\log 3+3\log 6\).
Cancelling \(\log D\) in the integral of \(\log|G|\) and dropping \(\int V\) gives \(m(P)\ge H-\int u_- -O(1)\).
The triangle inequality gives the upper estimate.

I checked the current G0147 v204 argument through (1) against its inputs and the scopes in R1481, R1836 and R1838.
As noted in R1838, the current 16,373-byte mathematical prefix with one final line feed does not reproduce the working digest in R1481.
I used the argument as it stands, without assuming historical byte identity.

In v204 the monic reversals justify integral factor removal.
An order discrepancy moves inside the disk by Kronecker applied to the inverse algebraic integer.
Conjugating the fiber averages by \(I-V_p/p\) removes the common powers supported on \(\Pi\) at cost at most \(\prod_{p\in\Pi}(p+1)/(p-1)=O(1)\), retaining integral binomial corrections.
For a putative presentation of support size at most \(N\) per side in that proof, the measurable-set inequality gives centered logarithmic norm \(O(N)\) in \(L^2\).
The proposed small support gives \(s(2N)^4=o(Y/\log Y)\) and \(2^{s+1}N/Y=o(1)\).
The distinguishing blocks therefore preserve all required partitions, and Meshulam's bound applies below the least prime divisor even for the prime powers.
The resulting mixed difference survives on the maximal discrepant circle.
For each proper divisor \(k\) of the prime product \(r\), a missing prime kills the higher powered fibers by invariance at strictly larger interior radii.
The first power survives with coefficient \(\pm1\), without an assumption about quotients of roots.

Integral binomial cancellation gives an integral first coprime logarithmic coefficient, divisible by \(k\) by the Frobenius congruences.
After reselection of the rotations the unreduced pair has equal degrees and total measure sum below \(\log 2\).
The reflection and Fejér bounds of G0917 v5 give normalized row norm at least \(3/16-1/(2^{s+1}k)\ge1/8\).
The input frequencies \(bn\) with \((n,r)=1\) have gcd \(b\) with \(r\).
The disjoint projections and divisor weights give the joint squared norm factor at most \(e^{2s/Y}\), so all \(2^s-1\) rows force \(N\gg 2^{s/2}\), contradicting the assumed support.
For the reverse size comparison, v199 separates the first surviving integer coefficient after division by the common analytic denominator at scale \(e^{-h(P,X)}\).
In v203 each failed box adds disjoint mass above the threshold, and the final box has at most \(3/2\) times as many exceptional outputs as shifts.
The second and fourth moment bounds give a strict entropy deficit for the finite rounded output at one quarter of the separation scale.
The collision gives an exact integral presentation of double exponential length in \(1+h(P,X)\).
Under Haar probability \(2h(P,X)=m(P)+\|\log|P/X|\|_1\), so taking two logarithms gives the required separation.

For v937, positive measure and monicity give an exterior zero that survives division by \(X\).
The integral pair is \(P,1\), the correcting products are \(1,X\), the center is zero and \(\mu=m(P)\).
Thus \(c\log\log(1/m(P))\le2\int\log^+|F|-m(P)\le2(H+\log 2)\) for sufficiently small positive measure.
Consequently \(H\to\infty\), and (3) leaves at least \(H-m(P)-O_\kappa(\log(2+H))=(1-o(1))H\) on the retained gaps for each fixed allowed \(\kappa\).
Failure of any of the ratio limits in (2) gives a subsequence with \(J\le C_0(1+H)^A\) for fixed \(C_0,A\).
Choosing \(\varepsilon=1/(2(A+1))\) makes the loss in (1) sublinear in \(H\), a contradiction.
Failure of the stated uniform gap would provide precisely such a sequence.

The exact \(X,F\) recover all coefficients of \(P=XF\).
The comparison with G0910 v16 uses no assertion of irreducibility for the difference and assigns no such recovery property to \(J\).
An uncontrolled nontorsion complement prevents passage to an individual factor.
Neither the empty arcs nor the necessary matchings establish cancellation on the retained gaps.
Both alternatives of the unrestricted joint contract remain open here.

### Source completeness and limits of inspection

I checked the cited finite variance, weights, thresholds and graph restriction in the August 2024 author manuscript of KMY25.
Its Theorem 2 allows small means and the extension by \(1/2\) beyond the maximum order supplies divergence.
In the remainder on p. 11 the tail starts at \(D(q,r)\ge1\), so for \(\Psi<1\) its defining sum is at most \(\Psi^2\le\Psi^{1+\eta}\).
Propositions 7.1–7.3 allow the larger nonnegative weights, giving \(D(q,r)=a[q,r]\) and weight \(a\varphi(q)\) per vertex.
I retain the restriction to positive support on both sides and R1836's interpretation of the valuation constraints on the retained vertices.
Deleting zero masses preserves the weighted sums.
After deleting a failing vertex of relative mass \(0<x<1\), the retained proportion of edge mass strictly exceeds \(1-\gamma x\ge(1-x)^\gamma\) with \(\gamma=(1+\tau)/(2+\tau)\), which gives the required strict increase in quality.
The source unit's reference back to v934 supplies no independent argument.

I checked MV86, Corollary 1 and its deduction in §8.
The sum includes the closing gap and the factor \(\varphi(q)\) in \(\varphi(q)(\varphi(q)/q)^{-\gamma}\).
For \(\gamma=A+1\) any sufficiently large fixed even moment with \(k/2+1>\gamma\) suffices.
I also checked Ked07, Theorem 4, with modulus one and error exponent three, which gives \(\gg Y/\log Y\) primes by subtraction.
I accept those source results at the indicated scope without a full audit of the graph iteration, the high moment theorem or the prime number theorem.

I checked the centered formula (1.2) and boundary treatment in Hay59, independently of the defective opening display, and the total root product in Smy08, printed p. 322.
I used Den09 for the Haar integral, Bel17 for complete primitive factors and integrality, and the recorded source inspections below for the other established inputs at statement and applicability depth.
The earlier single-gap example and the equal-sign pole comparison provide context only.
I found no missing substantive attribution, unresolved dependency or circular use of the candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0345 v937](../../claims/Yin_C_G0345_v937.md#statement) | Full statement including (1)–(3), both signs, reduced multiplicities, constant terms, degree, total measure, distinct poles, uniform gap and necessary limits. |
| [Finding](#finding) | [Order matching](../../claims/Yin_C_G0345_v937.md#matching) | Adjacency, least common multiple, default, finiteness, (1)–(2), uniform constants and the conditional gap. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G0345_v937.md#localization) | Dyadic assignment, singleton, allowed exponents and the scale parameters in the two windows. |
| [Finding](#finding) | [Endpoint lists](../../claims/Yin_C_G0345_v937.md#windows) | Orientation, strict width, both sign conditions, distinct orders on one gap and across gaps, retained set and (3). |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0345_v937.md#provenance) | Earlier comparisons, the role of the zero terms and the distinction from a single-gap bound. |
| [Finding](#finding) | [Empty intervals](../../claims/Yin_C_G0345_v937.md#empty) | All large real parameters in (4), totient sum, period count, both signs, order pairing, three diverging parameters and exact excluded rate. |
| [Finding](#finding) | [Integral inputs](../../claims/Yin_C_G0345_v937.md#proof) | Every part of (5)–(6), large gaps, selection, degree, positive part, summed ranges and source qualifications. |
| [Finding](#finding) | [Zeros and poles](../../claims/Yin_C_G0345_v937.md#zeros) | Both maps, density, center, preimage monotonicity, distinct intervening zeros, boundary poles and (7). |
| [Finding](#finding) | [One endpoint](../../claims/Yin_C_G0345_v937.md#one-end) | Full gap coverage, density bounds, separation at smaller scales, geometric sums and variable orientation in (8). |
| [Finding](#finding) | [Both endpoints](../../claims/Yin_C_G0345_v937.md#both-ends) | Large weighted counts, exclusion for small K, close pairs, both widths, long changes and first two conditions. |
| [Finding](#finding) | [Selected orders](../../claims/Yin_C_G0345_v937.md#small-area) | Half-mean parameter, small-radius loss, admissible real thresholds, fixed unions and disjoint neighborhoods in (9)–(10). |
| [Finding](#finding) | [Single-gap matching](../../claims/Yin_C_G0345_v937.md#individual) | Singleton summation, exponent range, two lists, strict greedy bounds and the zero-size case. |
| [Finding](#finding) | [Pooled matchings](../../claims/Yin_C_G0345_v937.md#cover) | Simultaneous choices, a common cover in one orientation, mass, list counts, (11) and completion of (3). |
| [Finding](#finding) | [Integral and measure](../../claims/Yin_C_G0345_v937.md#summation) | Floor and cutoff, absolute logarithmic coefficient, signed identities, separation, retained mass, subsequence argument and uniform gap. |
| [Finding](#finding) | [Integer scope](../../claims/Yin_C_G0345_v937.md#limits) | Full coefficient recovery, uncontrolled factors, the failed probability improvement and both unresolved Task alternatives. |
| [Finding](#finding) | [G0345 v934](../../claims/Yin_C_G0345_v934.md#statement) | Aligned products, common-factor reduction, rational measure and the bounded pole case. |
| [Finding](#finding) | [Primitive orders](../../claims/Yin_C_G0345_v934.md#orders) | Distinct orbits, order one, parameters B, K and w and the derivative estimate (1) for bounded K. |
| [Finding](#finding) | [Arc count](../../claims/Yin_C_G0345_v934.md#variance) | Both bounds in (3), all finite order sets, all permitted radii and exact diagonal. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G0345_v934.md#kmy) | Small radii, divergence extension, weighted sums, parameter ranges and interpolation in (4). |
| [Finding](#finding) | [Positive support](../../claims/Yin_C_G0345_v934.md#positive-support) | Zero masses, subgraphs, strict quality increase and unchanged finite weights. |
| [Finding](#finding) | [Numerator counts](../../claims/Yin_C_G0345_v934.md#large-radii) | Local factors, signed lifts, diagonal, divisor expansion and generic and exceptional excess bounds in (5)–(11). |
| [Finding](#finding) | [Comparable orders](../../claims/Yin_C_G0345_v934.md#one-interval) | Special range of the scaled overlap argument, for comparison only. |
| [Finding](#finding) | [Arbitrary orders](../../claims/Yin_C_G0345_v934.md#all-orders) | Four ranges and summable excess independent of the spread of orders. |
| [Finding](#finding) | [Gaps and pairs](../../claims/Yin_C_G0345_v934.md#gaps) | Middle halves in (12), singleton case and ordered distinct pairs at small radius in (14). |
| [Finding](#finding) | [Cyclic moment](../../claims/Yin_C_G0345_v934.md#totatives) | MV86 normalization, closing gap, order one and subdivision for every fixed positive exponent in (15). |
| [Finding](#finding) | [Degree bound](../../claims/Yin_C_G0345_v934.md#degree) | Fourier normalization, zero mode, kernel size and integral levels of signed multiplicities in (16)–(18). |
| [Finding](#finding) | [Rational derivative](../../claims/Yin_C_G0345_v934.md#derivative) | Residues, values at zero and infinity, positive-real-part sums and (19)–(20) at exponent sixteen. |
| [Finding](#finding) | [Slit map](../../claims/Yin_C_G0345_v934.md#slit) | Large gaps, conformal image, center and derivative in (21)–(22). |
| [Finding](#finding) | [Boundary density](../../claims/Yin_C_G0345_v934.md#harmonic-measure) | Both boundary preimages, Jacobian, normalization and (23)–(24). |
| [Finding](#finding) | [Pole charges](../../claims/Yin_C_G0345_v934.md#poles) | Preimage bound (25), Jensen signs and boundary terms, orientations and costs (26)–(27). |
| [Finding](#finding) | [Translated densities](../../claims/Yin_C_G0345_v934.md#density-sum) | Near and far bounds, spacing and Hölder exponents in (28)–(30). |
| [Finding](#finding) | [Logarithmic weights](../../claims/Yin_C_G0345_v934.md#near-pairs) | Full counting moments on selected neighborhoods and dyadic sum (31)–(32). |
| [Finding](#finding) | [Equal widths](../../claims/Yin_C_G0345_v934.md#cutoffs) | Separate absolute and variable exponents below and above unit scale. |
| [Finding](#finding) | [Cutoff by K](../../claims/Yin_C_G0345_v934.md#largest-orbit) | Use of (15) and bounded-K integral bound in (33). |
| [Finding](#finding) | [Whole difference](../../claims/Yin_C_G0345_v934.md#cancellation) | Identity (38), integrability, boundary estimate, cancellation of the degree and both signs. |
| [Finding](#finding) | [Separation application](../../claims/Yin_C_G0345_v934.md#gap) | Original pair, cyclotomic correction, vanishing measure and growth of H only. |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0345_v934.md#limits) | Exact quotient and denominator, uncontrolled complement and limitation to the whole difference. |
| [Finding](#finding) | [Selected v934 evidence](../../claims/Yin_C_G0345_v934.md#decision-primitive-orders-and-slits) | Adopted argument, qualifications and R1836 at the indicated uses. |
| [Finding](#finding) | [G0345 v935](../../claims/Yin_C_G0345_v935.md#statement) | Tail (1) for arbitrary nonempty unions, real thresholds and the full small-mean loss. |
| [Finding](#finding) | [Weighted endpoints](../../claims/Yin_C_G0345_v935.md#endpoints) | Inclusive radius, separated selections, both signs, moment (2) and upper exclusion of (3). |
| [Finding](#finding) | [Counting inputs](../../claims/Yin_C_G0345_v935.md#inputs) | Variance and factorial moment for all radii and the ordered pair formula. |
| [Finding](#finding) | [Conditional means](../../claims/Yin_C_G0345_v935.md#conditional) | Translation, multiplicities, extended counts and orthogonal projection differences in (5)–(7). |
| [Finding](#finding) | [Parity estimate](../../claims/Yin_C_G0345_v935.md#diffuse) | Measurability and both alternatives for the conditional sum in (8). |
| [Finding](#finding) | [Pair moments](../../claims/Yin_C_G0345_v935.md#pair-moments) | Unreduced signed difference, local ratios, repetitions and rescaled overlap in (9)–(10). |
| [Finding](#finding) | [Dilation](../../claims/Yin_C_G0345_v935.md#amplify) | Both valuation cases, images of primitive fractions and averaging weights in (11). |
| [Finding](#finding) | [Tail proof](../../claims/Yin_C_G0345_v935.md#upper) | Threshold and mean ranges, prime count, enlarged arc, Hölder exponents and both losses. |
| [Finding](#finding) | [Earlier consecutive orders](../../claims/Yin_C_G0345_v935.md#scale-example) | Unit scale cluster and starting order for comparison with the new example. |
| [Finding](#finding) | [Separated moments](../../claims/Yin_C_G0345_v935.md#local-moment) | Neighborhoods, exact endpoint distances, sums over counts and dyadic levels. |
| [Finding](#finding) | [Selected gaps](../../claims/Yin_C_G0345_v935.md#gap-proof) | Both terms in (12)–(13) for subsets and summation for either endpoint above the upper threshold. |
| [Finding](#finding) | [Earlier scope](../../claims/Yin_C_G0345_v935.md#limits) | Whole difference, separation substitution and factor limitation. |
| [Finding](#finding) | [Selected v935 evidence](../../claims/Yin_C_G0345_v935.md#decision-primitive-cubic-tail) | Adopted argument, input scopes and R1838 for the count and selected gaps. |
| [Finding](#finding) | [Rational identities](../../claims/Yin_C_G0345_v901.md#identity) | Equation (3) at radius one and logarithmic singularities. |
| [Finding](#finding) | [Boundary cost](../../claims/Yin_C_G0345_v901.md#boundary) | Inside, outside and circle roots and (10) for every nonzero polynomial of degree at most D, including constants. |
| [Finding](#finding) | [Selected v901 evidence](../../claims/Yin_C_G0345_v901.md#decision-aligned-cyclotomic-products) | Identity and boundary cost in the proof reviewed by R1490. |
| [Finding](#finding) | [G0147 v204](../../claims/Yin_C_G0147_v204.md#separation) | Equation (1) for the integral pair P and 1, correcting products 1 and X, center zero and probability arclength. |
| [Finding](#finding) | [Removing substitutions](../../claims/Yin_C_G0147_v204.md#periods) | Monic reversals, interior discrepancies, integer binomial weights and bounded removal operators. |
| [Finding](#finding) | [Prime blocks](../../claims/Yin_C_G0147_v204.md#blocks) | Logarithmic sublevel estimate, deletion bound and distinguishing exponents on every nonempty union. |
| [Finding](#finding) | [Interior orders](../../claims/Yin_C_G0147_v204.md#rotations) | Taylor characters, prime powers, mixed differences at the chosen radius and invariance above it. |
| [Finding](#finding) | [Proper divisors](../../claims/Yin_C_G0147_v204.md#powers) | Fiber orders, missing prime, surviving first power, congruences and integral first coprime coefficient. |
| [Finding](#finding) | [Frequency rows](../../claims/Yin_C_G0147_v204.md#rows) | Reselected rotations, measure budget, coefficient lower bound, disjoint supports and contradiction to sparsity. |
| [Finding](#finding) | [Passage to (1)](../../claims/Yin_C_G0147_v204.md#consequences) | Integer presentations, height and support comparison through (1) alone. |
| [Finding](#finding) | [Selected v204 evidence](../../claims/Yin_C_G0147_v204.md#decision-quantitative-separation) | Selected proof and R1481 compared with the current argument for (1), excluding the separate doubling and sample applications. |
| [Finding](#finding) | [Reduced inputs](../../claims/Yin_C_G0345_v932.md#statement) | Alignment and common-factor removal only. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0345_v932.md#fourier) | Single-root translation and finite signed sums in (4). |
| [Finding](#finding) | [Radial limit](../../claims/Yin_C_G0345_v91.md#fourier) | Domination and nonconstant coefficients of one circle logarithm only. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1) for complex pairs of equal degree and constant term one, including common circle zeros. |
| [Finding](#finding) | [Mixed quotient](../../claims/Yin_C_G0909_v4.md#mixed) | Congruences and coefficient normalization with existence supplied by v204. |
| [Finding](#finding) | [Joint estimate](../../claims/Yin_C_G0909_v4.md#operators) | Disjoint input frequencies and divisor weights for row-dependent rotations. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Equation (1) with the unnormalized polynomial measures for the actual pair P and X. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant, reality, energy and the first nonzero integer coefficient. |
| [Finding](#finding) | [Digit moments](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison and second and fourth moment estimates. |
| [Finding](#finding) | [Integer presentation](../../claims/Yin_C_G0147_v203.md#estimate) | Length in (1) for nonzero integral pairs with normalized arclength. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_G0147_v203.md#shifts) | Box covers, disjoint increments, termination and exceptional set in (2). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Entropy bounds, finite output, exact relation and length with absolute constants. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses on the reciprocal input for scope comparison only. |
| [Finding](#finding) | [Linear observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank obstruction versus exact recovery from the polynomial and quotient data. |
| [Finding](#finding) | [Equal-sign comparison](../../claims/Yin_C_G0904_v27.md#poles) | Opposite infinite limits for consecutive poles of equal residue sign, as a comparison only. |
| [Finding](#finding) | [Earlier local example](../../claims/Yin_C_G0345_v936.md#statement) | Scale, average and parameters of the single-gap comparison. |
| [Finding](#finding) | [Earlier contribution](../../claims/Yin_C_G0345_v936.md#limits) | Vanishing integral despite the large average, with no premise for v937. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar integral, integrable logarithms and additivity, excluding the height convention. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root product, multiplicities and leading coefficient. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive factorization and integrality on pp. 3 and 6–7 and the cyclotomic inversion used in separation. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula for the numerator and denominator with possible boundary zeros. |
| [Finding](#finding) | [Hay59 edition](../literature/Hay59/readme.md#edition) | TIFR electronic text and printed page correspondence. |
| [Finding](#finding) | [KMY25 support](../literature/KMY25/Yin_U001.md#defect) | Zero-mass obstruction and scope of the positive-support restriction, excluding the link back as evidence. |
| [Finding](#finding) | [KMY25 edition](../literature/KMY25/readme.md#author-version) | August author manuscript and its pagination. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for both prime intervals. |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture and page location. |
| [Finding](#finding) | [Gauss's lemma](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic rational factors of monic integer polynomials in Theorem 2.1, applied after reversal. |
| [Finding](#finding) | [Kronecker source](../literature/MV226/Yin_U001.md#mv226-u001) | Section 3 of version 1.0 at 25cfec7. |
| [Finding](#finding) | [Kronecker criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Closed disk criterion for the minimal polynomial of a nonzero inverse algebraic integer. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 on p. 556 for imaginary frequencies and measurable sublevel sets. |
| [Finding](#finding) | [Meshulam](../literature/Mes06/Yin_U001.md#mes06-u001) | Theorem 1.2 for character sums below the least prime divisor, including prime powers. |
| [Finding](#finding) | [Smy08 p. 322](../../literature/pdf/Smy08.pdf#page=1) | Equations (1)–(2) and the one-root Jensen identity in arXiv v2. |
| [Finding](#finding) | [Hay59 pp. 1–3](../../literature/pdf/Hay59--tifr17.pdf#page=5) | Part I, §1.2, opening display qualification, real-part computation, disk factors and boundary treatment. |
| [Finding](#finding) | [Hay59 p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) | Boundary indentation and signs of both sums in (1.2). |
| [Finding](#finding) | [Ked07 p. 3](../../literature/pdf/Ked07.pdf#page=3) | Counting convention and the absolute prime count error in Theorem 4. |
| [Finding](#finding) | [MV86 p. 311](../../literature/pdf/MV86.pdf#page=2) | Full period, moment convention and density. |
| [Finding](#finding) | [MV86 p. 312](../../literature/pdf/MV86.pdf#page=3) | Corollary 1, the closing gap, unaveraged sum and totient factor. |
| [Finding](#finding) | [MV86 pp. 331–332](../../literature/pdf/MV86.pdf#page=22) | Section 8, (34)–(36) and summation for fixed exponent using a sufficiently large even moment. |
| [Finding](#finding) | [KMY25 p. 1](../../literature/pdf/KMY25--author-2024.pdf#page=1) | Title, authors and manuscript date. |
| [Finding](#finding) | [KMY25 p. 2](../../literature/pdf/KMY25--author-2024.pdf#page=2) | Factor two in (1.3). |
| [Finding](#finding) | [KMY25 p. 3](../../literature/pdf/KMY25--author-2024.pdf#page=3) | Divergence convention, disjoint events, mean, Theorem 2 and its small-mean remark. |
| [Finding](#finding) | [KMY25 p. 7](../../literature/pdf/KMY25--author-2024.pdf#page=7) | Parameters of (5.1)–(5.2) and the generic overlap setting. |
| [Finding](#finding) | [KMY25 p. 10](../../literature/pdf/KMY25--author-2024.pdf#page=10) | Propositions 7.1–7.3, permitted weights, ordered sums, exponents and exceptional thresholds. |
| [Finding](#finding) | [KMY25 p. 11](../../literature/pdf/KMY25--author-2024.pdf#page=11) | Lower cutoff in the remainder for the generic pairs. |
| [Finding](#finding) | [KMY25 pp. 13–14](../../literature/pdf/KMY25--author-2024.pdf#page=13) | Definition of the measure, subgraph scope, density, quality and fixed-data maximality. |
| [Finding](#finding) | [KMY25 p. 16](../../literature/pdf/KMY25--author-2024.pdf#page=16) | Lemma 8.6, initial weights and the exponent from (9.1). |
| [Finding](#finding) | [KMY25 pp. 22–23](../../literature/pdf/KMY25--author-2024.pdf#page=22) | Lemma 10.1, strict deletion inequality and deduction of Lemma 8.6. |
| [Finding](#finding) | [R1836](Yin_R_G1836_v1.md#finding) | Independent evidence for the unchanged v934 inputs, retained vertex qualification, MV86 normalization, slit calculation and separation application. |
| [Finding](#finding) | [R1838](Yin_R_G1838_v1.md#finding) | Independent evidence for unchanged v935, especially the small-mean tail, selected gaps and current separation argument. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | Boundary decomposition and normalized cost of v901 (10). |
| [Finding](#finding) | [R1831](Yin_R_G1831_v1.md#finding) | Reduced alignment, translated Fourier coefficients, root product attribution and the separation substitution. |
| [Finding](#finding) | [R562 v91](Yin_R_G0562_v91.md#cyclotomic-monomial-growth) | Single-root radial limit and Fourier coefficient only. |
| [Finding](#finding) | [R1481](Yin_R_G1481_v1.md#finding) | Reasoning and bindings through the separation estimate of v204 (1), with the historical digest qualification above. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | First coefficient bound, reflection and Fejér normalization for complex polynomials. |
| [Finding](#finding) | [R1171](Yin_R_G1171_v1.md#finding) | Congruences and joint frequency estimate, excluding the older noncancellation assumption. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Pair height, analytic denominator and rounding moments. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Integer length, entropy and the restriction to normalized arclength. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Scope of the rank obstruction only. |
| [Finding](#finding) | [R562 v1647](Yin_R_G0562_v1647.md#signed-node-descent) | Comparison with the sign argument between simple poles only. |
| [Finding](#finding) | [R1841](Yin_R_G1841_v1.md#finding) | Comparison with the negligible contribution of one gap in v936. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question, normalization and completion criteria for comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active Task and scope of this assignment. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both unrestricted alternatives for total Mahler measure, for scope comparison only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common objective and separate individual execution. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 allocation, full arithmetic observation and scope of long-gap tests. |
| [Finding](#finding) | [Construction scope](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Whole aligned differences and the separate question of a factor with a nontorsion complement. |
