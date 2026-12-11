---
author: Yin
---

# Independent review of short trace rank and exterior Mahler measure

<a id="finding"></a>
## The two rank estimates and their consequences on finite sets and prime fibers

A separate agent acting for Sheng Yin examined the five sections prepared for G0147 v107 and their fixed inputs on 2026-12-11 at 03:00 UTC.
The reviewer had previously reviewed the signed comparison and trace matrix inputs in G0147 v95 and v100 and took no part in developing the present argument.
The reviewer received its fixed text and direct dependencies without development dialogue, author explanations or prior findings on this argument.
Both lower bounds in (1) hold for distinct positive integer indices, with constants uniform as the largest exterior share tends to zero.
The finite inverse estimates and the conditional density implications follow with their stated quantifiers.

The exterior shares sum to one by the monic Mahler measure formula with full multiplicities.
Thus \(0<A\le1\) and \(1\le H\le 64vW/(uA)\), since a maximal-share root is retained.
The trace matrix has integral entries for composite as well as prime indices, by the signed power sums of the integral factors.
An affine relation over the reals cancels the common base trace in every row \(1\le n\le n_*=\lceil ux\rceil-1\).
The reflected coefficient formula bounds the remaining reflected trace per column by \(2nK\), including boundary roots and poles.
For an omitted exterior root the difference has modulus \(2\sinh(n e k s_j/x)\), because its reflection has the same argument.
Summing over those roots and the row with absolute multiplicities gives \(2nvW\exp(nvW\sigma)\).
Here \(nvW\sigma\le u^2Ax/64\), and the reflections at retained roots cost at most \(WH\).
These estimates prove (2) uniformly in the degree and in the shared cyclotomic correction.

At most \(WH\) distinct retained rates can split the interval of length \(l\) in the threshold choice.
The longest gap has length at least \(l/(WH+1)\), and the distance from its midpoint to any rate outside the interval is at least half that gap length as well.
For large \(x\), the threshold exceeds \((E-1)A\), leaving a nonempty target with common signed weight \(c_E\) and at most \(H\) nodes counted with multiplicities.
Within a column the gap gives separation \(\gg A/(Hx)\) between target and nontarget moduli.
For \(k'<k\), the maximum log modulus in column \(k'\) falls below the minimum target log modulus by at least \((EA-A/4)/x\).
Exponentiation preserves these lower separations since all the log moduli involved are positive.

For a separated target, any point on the boundary of its disk union is at distance at least \(\rho\) from all target nodes and at least \(\rho\) from every nontarget node by the chosen separation.
At a listed node \(Z\) the contour integrand is \(1/(t-Z)\), giving the indicator of the target, including when the same node has higher multiplicity.
Only the values are used in shifting the power sums.
Bounded roots and the expansion of \((Z^j-t^j)/(Z-t)\) give coefficient length \(C^d\) for the divided difference on this contour.
The length bound \(2\pi h\rho\) and \(|\chi(t)|\ge\rho^d\) then give (4), since \(d\le WHr\), \(Ax\ge1\), and \(\rho\gg A/(Hx)\gg x^{-3}\).
The contribution from a whole omitted column is bounded by \(WHb_{k'}\) at every tested row, with \(b_{k'}\) evaluated at the common last row.

With \(N=n_*-\deg L-h+1\), the condition \(d+h\le n_*/2\) leaves all \(h\) forward-shifted tests inside rows \(1,\ldots,n_*\).
To check the loss from the phases, set \(F_i=\sum_j z_j^{N+h-1-i}\) and \(G(t)=\prod_j(1-t/z_j)\).
The numerator \(G(t)\sum_{i\ge0} F_i t^i\) has degree less than \(h\), also for repeated nodes.
If the initial block is bounded by \(V\), every numerator coefficient is at most \(2^h V\), since \(|z_j|>D_0>1\).
In recovering \(F_{N+h-1}=h\), each of the at most \(h\) terms uses a reciprocal-denominator coefficient of index between \(N\) and \(N+h-1\).
Each such coefficient is bounded by \(\binom{N+2h}{h}D_0^{-N}\), by the complete homogeneous expansion in \(1/z_j\).
This proves the stated block lower bound without separation inside the target.
The combinatorial logarithm costs \(O(H\log(2x))\).
Using \((EA-\theta)k/x\le A/(4x)\) and \(n_*-N\le d+h\) gives the claimed \(O(1+A(d+h))\) loss in replacing \(N\log D_0\) by \(EAk n_*/x\).
The common weight satisfies \(|c_E|\ge1\), so (5) follows, with the same \(M\) for every choice of omitted columns.

For a fixed retained rate \(b\ge\sigma\gg A\) and fixed \(k\), the two edge tests allow intervals of lengths \(4A/b\) and \(4A/(EA)\) for the integer \(k'\).
Each contains boundedly many indices, giving \(O(H)\) colors without a primality hypothesis.
Since the target satisfies \(|EAk-b_*k|\le A/4\), absence of an edge gives the separation needed to apply (5) with the whole same-color relation.
The normalized entry \(|a_k|=1\) yields the loss \(O(rH\log(2x))\) in (6).
For arbitrary columns, including exactly the indices at most \(k\) leaves every other included column radially below the target.
The recurrence in (5) bounds \(M+\sum_{k'\ge k} b_{k'}\) by \(1+D_1\) times \(M+\sum_{k'>k}b_{k'}\).
At most \(r\) steps give the loss \(O(r^2H\log(2x))\) in (7), even with coincident nontarget nodes.
Under the corresponding smallness condition with a sufficiently small constant, both \(d+h\le n_*/2\) and the absorption of the \(O(\log(2x))\) term hold, since \(rH\ge1\) and \(A\le1\).
The left exponential has logarithm at least \(u^2Ax-O_{u,W}(1)\), whereas the error \(M\) contributes at most \(u^2Ax/64+O(\log(2x))\).
This rules out the asserted relations, also after restricting to their nonzero support.
The largest color contains \(\gg |S|/H\) columns.
An affinely independent subset of size \(r\) gives rational rank at least \(r-1\) for this integral matrix, and \(R+1\ge1\) covers the bounded and rounding cases in (1).

For a relation of size \(r\), failure of the norm cap bounds \(Ax\) by a constant times \(\log(1+K)\), the case \(Ax<1\) fits in the second term of (8), and the remaining case uses the arbitrary-subset estimate.
Any \(R+2\) columns admit an affine relation because their differences lie in a space of dimension at most \(R\).
Under a fixed polynomial cap, \(\log(1+K)\le D\log(2x)\) is absorbed in the other term, giving the lower bound for \(H\) in (9).
Combining it with \(AH\ll1\) gives the upper bound for \(A\), and counting all the shares gives at least \(1/A\) exterior roots with multiplicity.
An identical pair of complete short output traces is itself a relation with coefficients \(1,-1\), independently of the other columns.
For primes the fixed profile count applies with \(N=n_*\), and its matrix differs from the matrix here by a global sign, preserving the rank.
The strict cardinality inequality forces a repeated profile, in particular under bounded \(K\), \(R=o(\log x)\) and a fixed positive power lower bound on \(|S|\).
The separate prime product estimate depends on \(Y_m\) and its prime-diameter hypothesis.
Neither is needed in deriving (8) for an observed relation.

For fixed \(0<\delta<\delta_a\), the smooth-number parameters at \(uX\) and \(vX\) both tend to \(1/\delta\) with threshold \(X^\delta\).
Their difference gives smooth proportion tending to \(\rho(1/\delta)<a\), so the lower density leaves \(\gg_{\delta,a,u,v} X\) selected integers having an eligible prime divisor.
Assigning just one factorization per integer avoids multiplicity, and two distinct assigned integers with the same \(m\) give distinct primes.
Some \(m\le vX^{1-\delta}\) thus has \(\gg X^\delta\) assigned columns with \(x=X/m\ge X^\delta/v\) and \(x\le X\).
The threshold is polynomial in \(2x\) with fixed exponent depending on \(D,\delta,v\).
Uniform \(R\le X^{o(1)}\) guarantees at least \(R+2\) columns in this fiber, and (9) gives (10).
Bounds for each separately fixed \(\delta<\delta_a\) give the endpoint after taking the upper limit of \(\log A/\log X\).
Alternatively the uniform \(o(X^\delta)\) count of distinct complete profiles forces a repeated pair in the same large fiber, yielding the displayed square-root bound with its logarithmic factor.
All asymptotic consequences are conditional on the indicated sequences and fiber hypotheses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Exterior share and trace rank](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Exterior share and trace rank](#finding) | [Variable house](../../claims/Yin_C_G0147_v107.md#rank) | Arbitrary positive indices, heavy-root count, two independence ranges, rank bound and rounding. |
| [Exterior share and trace rank](#finding) | [Isolating largest moduli](../../claims/Yin_C_G0147_v107.md#filter) | Reflection, threshold separation, contour indicator, backward power sums, row endpoints and omitted-column loss. |
| [Exterior share and trace rank](#finding) | [Coloring and ordering](../../claims/Yin_C_G0147_v107.md#ordering) | Integer neighbor count, same-color bound, descending recurrence, absorption of errors and conversion to rational rank. |
| [Exterior share and trace rank](#finding) | [Finite inverse bounds](../../claims/Yin_C_G0147_v107.md#inverse) | Uncapped relation, \(R+2\) hypothesis, exterior-root counts, repeated pairs and profile pigeonhole criterion. |
| [Exterior share and trace rank](#finding) | [Prime-divisor fibers](../../claims/Yin_C_G0147_v107.md#window) | Strict density margin, unique assignment, uniform rank or profile hypothesis and limiting exponent. |
| [Exterior share and trace rank](#finding) | [Signed comparison](../../claims/Yin_C_G0147_v95.md#primes) | Shared signed row and correction, full powering, normalized integral and centered output norm. |
| [Exterior share and trace rank](#finding) | [Integer trace matrix](../../claims/Yin_C_G0147_v100.md#jets) | Matrix entries and strict short-row range at prime indices. |
| [Exterior share and trace rank](#finding) | [Fixed positive share](../../claims/Yin_C_G0147_v104.md#rank) | Fixed positive exterior share and corresponding coloring result for primes. |
| [Exterior share and trace rank](#finding) | [Reflected linear factors](../../claims/Yin_C_G0917_v5.md#coefficient) | Reflection of exterior parameters and Fourier identity, including the circle boundary. |
| [Exterior share and trace rank](#finding) | [Exterior sum bound](../../claims/Yin_C_G0147_v104.md#filter) | Cancellation of the common base, signed multiplicities, and the bound by total share for smaller exterior roots. |
| [Exterior share and trace rank](#finding) | [Integral profile count](../../claims/Yin_C_G0147_v102.md#profiles) | Number of distinct complete prime-output vectors through the chosen cutoff, with no parent norm bound. |
| [Exterior share and trace rank](#finding) | [Prime product bound](../../claims/Yin_C_G0147_v102.md#discrepancy) | Distinct-prime product restriction with its separate dependence on the parent norm and the interval diameter. |
| [Exterior share and trace rank](#finding) | [Smooth-number density](../../claims/Yin_C_G0147_v9.md#smooth) | Fixed positive density at both moving window endpoints, Dickman monotonicity and subtraction of the smooth count. |
