---
author: Yin
---

# Independent review of the Mahler gap for fixed differential order and coefficient degree

## Finding

I found no unresolved mathematical gap in (1)–(3) of [C1004 v13](../../claims/Yin_C_G1004_v13.md#statement).
This includes every fixed finite order, arbitrary complex equation coefficients of the prescribed degrees and the indicated rational sums whose value is a nonzero integer polynomial.
The conclusion gives no gap uniform in the two bounds and makes no decision on the unrestricted Task.

I conducted this review for Sheng Yin at 2026-12-30T23:52 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
The assignment identified earlier adoptions and the questions to check.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the selected input decisions, local source evidence and the applicable earlier review bindings.
I independently checked the full arguments of C1004 v10 through v12 and the passage to v13.
I used the previously reviewed short-interval theorem at its stated scope and checked the extraction below.
I used no concurrent assessment of v13.

### Reduction to bounded multiplicities

Failure for any fixed pair gives a sequence of positive measures tending to zero.
Taking the least order over all such pairs rules out lower orders on every infinite subsequence even with a larger fixed degree bound.
A nonzero multiplication cannot annihilate the input, so the actual order is eventually the chosen positive minimum.
Removing \(z^v\) preserves the measure and translates \(\theta\) by \(v\), leaving the top coefficient unchanged.
After removal both endpoint moduli are at most \(e^{m(P)}\), so both are eventually one.
The coefficient length bound follows from \(\prod_x(1+|x|)\le 2^{\deg P}\prod_x\max(1,|x|)\) with the absolute leading coefficient restored.
This also excludes bounded degrees along any shrinking positive subsequence, including constants.

At a nonzero root \(x\) of multiplicity \(a\ge r\), the first term of \(\theta^rP\) has coefficient \(x^r a!/(a-r)!\) times the nonvanishing cofactor at \(x\).
Its vanishing order is \(a-r\), strictly below the vanishing orders of all \(\theta^iP\) with \(i<r\).
Thus the top coefficient vanishes at every such point, of which there are at most \(h\).
Multiplicity is constant on conjugacy classes, and primitive factorization with unit endpoints gives integral factors with unit endpoints.
Each removed irreducible has degree at most \(h\) and measure between zero and \(m(P)\), hence eventually zero by bounded-degree finiteness.
This works for unbounded powers.

For \(V\) the removed product, \(D_0\theta V/V\) has degree at most \(h\) because \(D_0\) uses each removed point once.
Differentiating a coefficient \(B/D_0^i\) gives numerator \(D_0\theta B-iB\theta D_0\) over \(D_0^{i+1}\).
Clearing \(D_0^r\) therefore gives degree at most \((r+1)h\) with top coefficient \(D_0^r A_r\ne0\).
The remaining degree \(N\) tends to infinity and every multiplicity is at most \(r-1\), excluding \(r=1\).
The argument includes \(h=0\) and empty products.
No bound on the translated or conjugated coefficient sizes is needed.

### Bounds used at the moving first coefficient

I checked C1004 v5 (5) and the finite estimate behind (6) directly.
After sign normalization the reciprocal roots split by multiplicity into at most \(l=r-1\) layers, each the root set of a squarefree monic integer polynomial.
In each layer the off-diagonal distance product is the absolute discriminant and is at least one.
For reflected points \(w_i=\beta_i/\max(1,|\beta_i|)^2\) one has \(|1-w_i\bar w_j|\ge|\beta_i-\beta_j|/(\max(1,|\beta_i|)\max(1,|\beta_j|))\).
The two sides agree across opposite sides of the circle, and on the same side their squares differ by \((1-|w_i|^2)(1-|w_j|^2)\).
At \(\rho=1-1/N\) the extra loss per ordered pair is at most \(-\tfrac12\log\rho\), and each diagonal costs at most \(\log N\).
Expanding the smoothed logarithm and combining the layers by Cauchy–Schwarz bounds \(\sum_{j\ge1}\rho^j |s_j|^2/j\) by \(O_l(N\log N)\) for the reflected sums \(s_j\), already for \(m(P)\le1/4\).
The circle expansion then costs \(O_l(\sqrt N\log N)\) by a second Cauchy–Schwarz estimate with \(\sum\rho^j/j=\log N\).
Fourier extraction gives \(\log\|P\|_1=o(N)\).
For fixed \(j\) restoring exterior powers costs at most \(2j m(P)e^{jm(P)}\), giving the required \(O_{j,l}(\sqrt{N\log N})\) coefficients of \(\theta P/P\).
Neither calculation requires the linear coefficient hypothesis of the separate v5 test.

In v10 every \(\theta^iP\) retains degree \(N\).
Grouping the normalized logarithmic derivative by interior or boundary roots and exterior roots gives averages of \(1/(1-av)\) with \(|a|\le1\), and a constant from the exterior group.
Each nonempty average \(H\) has real part at least \(1/2\) in the disk and \(H(0)=1\).
The principal square root has mean one, so \(|H|^{1/2}\le\sqrt2\Re\sqrt H\) and Fatou's lemma give a total half moment at most \(1+2\sqrt2\le4\), including repeated roots and zeros at the origin.
Telescoping the ratios and using the coefficient bounds gives \(I(Y/P)=O_{r,h,C}(\log N)\).

For \(Z=z^{-q}Y\) the boundary modulus is unchanged.
The reflected Fourier series converges in square mean up to a boundary root and gives the Poisson formula with zero correction there.
Interior corrections are nonnegative in the boundary mean minus the central value.
On \(|w|\le1/2\) the denominator roots have distance at least \(e^{-1/4}-1/2\) since the total interior depth is \(m(P)\).
The squared difference following v10 (5) bounds their total correction by \(O(m(P))\).
Dropping the numerator correction and using Poisson density at most three gives a uniform polynomial bound for \(Z/P\) on this disk.
Coefficient extraction costs \(2^j\), independently of \(q\).
The unit constant of \(P\) gives integral series, and \(F_{i+1}=\theta F_i+(\theta P/P)F_i\) costs at most a fixed-window constant times \(\sqrt{N\log N}\) per step.
The initial exponent \(A\) is independent of every fixed window and derivative index.
At each elimination pivot the first-coefficient bound applies again to transformed integer operators with a new fixed growth exponent.
There are boundedly many invertible row operations, and increasing first indices ensure independence of the retained outputs.
The zero rows therefore give a full relation basis, supplying a polynomially bounded integer equation even when the given relation is complex.

### Minimality on initial segments

In v11 a fixed exponent violation survives on a subsequence of convergent logarithmic coefficient sizes.
Choosing \(\sigma\) just above \(1/2\) away from finitely many ties gives a unique dominant \(j<r\).
Every other normalized coefficient costs \(O(N^{-\delta})\) for some \(0<\delta<\sigma\).
Each differentiation of the dominant coefficient by \(N^{-\sigma}\theta\) also gains this factor.
The centered product rule preserves the excess vanishing order and removes exactly the pair \((j,0)\) in (5).
After \(p\) substitutions the terms of index at least \(j\) have gained \(p\) factors, with index at most \(j+p(r-j)\) and degree at most \(ph\).
The lower indices stay in the unchanged column groups.

For fixed \(p\), division by \(z^q P\) and scaling by \(N^{\sigma j}\) cost at most \(N^{A+r+o(1)}\) on each fixed window before that gain, since \((1/2-\sigma)i\le0\).
With \(d=2ph+1\), the \(t_0=d-ph+1\) shifts of \(a^p\) are independent by polynomial multiplication.
Expanding on the unchanged lower groups eliminates their possibly large coefficients from the change-of-columns determinant.
The best coordinate completion is uniformly bounded away from zero by compactness of \(\|a\|=1\), also for \(j=0\) or \(h=0\).
For \(b=(j+1)(d+1)\), the exponent \(b(A+r)-t_0p\delta\) is negative since \(t_0\ge(d+1)/2\) and \(p\delta>2(j+1)(A+r+2)\).
Thus the full integer minors eventually vanish for each fixed window.
Choosing one sufficiently late member per growing window gives a dependence by maximal minors of size at most \(b!N^{b(A+r+1)}\) in each coordinate, with a coordinate vector sufficient at rank zero.
Its nonzero operator has degree at most \(d\) and order at most \(j\).
Restoring \(z^qP\) gives vanishing through \(q+m\), contradicting minimality after fixing the order on a subsequence.
The resulting bound (3) makes the normalized lower powers decay by \(N^{-(r-i)/2+o(1)}\) when \(q/N\) is bounded, proving the limit used in v12.

### Exact factors, intersections and order drop

The global minimum \(t\) in v12 ranges over subsequences and all fixed bounds on degrees and polynomial growth.
Fixed-size operations, including rational differentiation and solving by minors, preserve bounded presentations.
Clearing on the left therefore excludes every smaller exact rational operator with these bounds and forces eventual proportionality of any two such order \(t\) annihilators by top cancellation.
Conjugation by \(J_N\) takes multiplication by \(a(z)\) to multiplication by \(a(1/z)\) and takes \(\theta\) to \(N-\theta\).
Clearing a bounded power of \(z\) preserves the bounds in both directions, so reversal has the same minimum.

At each step \(Y_i\) is the output of a bounded product on the original \(P\), with \(q_i\le N+O(1)\).
This permits shifting powers by \(q_i\) in either direction and applying v10 (2) with the original denominator.
The minimum \(t_i\) for increasing excess order supplies exactly the further-subsequence hypothesis in v11.
In \(L_i=F_iB_i+R_i\) each division step cancels the top power because derivatives hitting the leading coefficient have lower order.
A common left denominator makes both \(F_i\) and \(R_i\) polynomial operators.
A nonzero cleared remainder infinitely often would inherit the increasing excess order from \(B_iY_i\), contradicting \(t_i\).
Thus the quotient has order exactly \(\operatorname{ord}L_i-t_i\).
A nonzero next output requires a positive remaining order, and termination gives an annihilating product of order \(\sum_i t_i\le t\).
Global minimality forces equality at both ends.

In normalized products every derivative falling on a bounded-degree coefficient costs a power of \(N^{-1}\).
The limiting symbols thus multiply, also for bounded Laurent powers after reversal.
Proportionality passes through the vanishing two-row minors, and both limiting top coefficients are nonzero.
Dividing by them removes the reverse sign \((-1)^t\) and matches the indices with multiplicities under \(\alpha'\mapsto1-\alpha'\).
The two starting indices give distinct locations zero and one.

For a location of multiplicity \(s_j\), the prefix orders \(a,b\) from opposite ends sum to \(t-s_j\).
Distinct orders give independent spanning lists of dimensions \(t-a,t-b\) in the space of operator rows of order below \(t\).
Their intersection has dimension at least \(s_j\).
Each row in the intersection has a unique pair of representations because both lists are independent.
Solving for equal combinations by minors therefore gives \(s_j\) independent rows with bounded presentations.
A common left multiplier clears the row and both presentations, so the first lower cutoff persists and the reversed upper cutoff moves by at most \(O(1)\).
Each chosen nonzero row gives nonzero output eventually by minimality.

Any dependence across the chosen rows on infinitely many members admits bounded coefficients by minors after clearing denominators.
Separation by a positive fraction of \(N\) forces each participating group to vanish separately on \(P\).
Internal independence would then give a nonzero smaller annihilator.
The \(t\) rows form a basis, and clearing the identity expansion gives the asserted multiplier and contributions.
Both endpoint groups survive by the extreme exponents of \(DP\).
Reducing \(\theta T\) by a left multiple of \(L\) preserves its output, and the same separation argument excludes other groups in its basis expansion.
The product rule now expresses \(Z_j,\ldots,\theta^{s_j}Z_j\) on \(s_j\) outputs with bounded presentations.
A nonzero row dependence cleared by minors gives order at most \(s_j<t\le r\), including when some rows vanish.
This reasoning never requires independence of the evaluated functions over \(\mathbb Q(z)\).

### Primitive division and all places

The common divisor has bounded degree since it divides \(D\).
Additivity of degree and order at zero keeps the quotient supports within the indicated intervals up to bounded shifts.
Conjugating each smaller equation by the divisor preserves its top order, with bounded degree after clearing denominators even for a divisor containing \(z\).
The circle mean bounds the initial \(m(D)\) by \(\log\|D\|_1\) after removing any initial power of \(z\).
Integral division cannot increase that measure, so (4) preserves the logarithmic length bound.
Disjointness makes every common coefficient prime of the reduced \(D\) divide each reduced \(Z_j\), contradicting removal of the content.
The same reasoning at the constant term excludes \(z\mid D\).
Thus \(n_1=0\), the successive gaps are at least \(cN\) for some fixed \(c>0\), and \(\max_j\|B_j\|_1\le\|D\|_1\|P\|_1=\exp(o(N))\).

At each root \(\xi\ne0\) of \(D\) some \(B_j(\xi)\ne0\) by primitive minimal polynomial divisibility.
The sum at \(\xi\) forces at least two surviving terms.
The last surviving index \(j_*\) works at every place because embeddings preserve nonvanishing.
For \(|\xi|_v>1\) each earlier term divided by \(\xi^{n_{j_*}}\) gains at least \(cN\) powers against a loss of at most \(w\).
At \(|\xi|_v\le1\) the direct estimate suffices.
Integrality and the ultrametric inequality give unit cost at finite places, and the archimedean weights sum to one.
The product formula here also follows by subtracting the height formulas for a nonzero element and its inverse, whose primitive polynomials are reciprocal up to sign and have equal measure.
Applying it to \(B_{j_*}(\xi)\) gives
\[
 (cN-w)h_{\rm abs}(\xi)\le\log(k\max_j\|B_j\|_1)=o(N).
\]
The finite places account for the logarithm of the positive leading coefficient in \(\deg(F_\xi)h_{\rm abs}(\xi)=m(F_\xi)\).
Bounded degree makes this measure uniformly \(o(1)\), hence eventually zero by (4).
Primitivity now leaves only a sign outside the primitive factors, so \(m(D)=0\), including the constant case.

### Extraction and the two representations

I checked the reviewed (1) of C345 v335 for the integral, possibly reducible product \(DP\) of degree \(N+O(1)\) with nonzero constant term.
The v334 certificate applies to the primitive quotient of occupied rows before the separate irreducibility step in its application.
The lowest fast monomial has unit monomial coefficient, so restoring the row gcd recovers the first block up to sign and shift.
The finite cover and induction bound the total totient cost with repetitions independently of the width.
I reused R562 v335 for the factorization and R562 v334 for its certificate input, including the analytic estimates underlying the certificate.
I did not repeat the underlying analytic proof or compute its constants.

Here \(k\) is fixed on the subsequence, \(L=1\) and \(W=\max(1,w)=o(N)\).
Since \(m(DP)=m(P)\to0^+\), eventually \(m(DP)<\eta(k,1)\).
Thus \(\deg Q=O_k(W)\) and \(\sum_\nu\varphi(e_\nu)=O_k(1)\).
The number of factors is bounded and each \(b_\nu\le\deg(DP)\), allowing simultaneous limits of \(b_\nu/N\) after fixing the count.
Factors with zero limit add at most \(o(N)\) degree in total and preserve the measure.
Every remaining factor has unit constant and no positive exponent below a common \(c_0N\), where \(0<c_0<\lambda_2/2\) can also be chosen for an empty product.
Below this cutoff the product is the whole signed \(Q_0\) and the decomposition gives the whole \(Z_1\).
Hence \(m(Z_1)=m(P)>0\) tends to zero at strictly smaller order with a fixed coefficient degree bound.
This contradicts the original order minimum.

For ordinary derivatives the falling factorial identity after multiplication by \(z^r\) gives top coefficient \(z^{r-i}A_i\ne0\) at the highest present order \(i\), with degrees at most \(h+r\).
For a nonzero rational summand write \(Y=Cz^u\prod_x(z-x)^{a_x}\) with signed integer orders and \(C\ne0\).
The constant cancels from \(\theta Y/Y=u+\sum_x a_x z/(z-x)\), and the order at infinity is determined by these orders.
In the recurrence the terms \(V\theta M_{ij}\), \(-j(\theta V)M_{ij}\) and \(M_{i1}M_{ij}\) each add at most \(s\) to the degree bound, giving \(\deg M_{ij}\le sj\) by induction.
The rank is positive by column zero and at most \(t\), leaving an extra column.
Its cofactor is nonzero and the selected rows span all rows, so the dependence annihilates each summand after multiplication by \(Y_i\).
Restoring \(V^j\) adds the omitted column degree budget and gives at most \(s\sum_{j=0}^t j\le sr(r+1)/2\).
This includes constants, \(s=0\), repeated or proportional summands and cancellations of poles.
Finally \((r+1)(h+1)>N+h+1\) is exactly \(r(h+1)>N\), so the dimension comparison supplies no fixed pair for all degrees.

### Sources and inspected revisions

I found no missing source input at the stated scope.
I checked the local evidence for Den09 v1 Section 1, Hay59 Part I Section 1.2 including the boundary convention in (1.2), Hun74 Lemma III.6.11 over the integers and Smy08 arXiv v2 pp. 322–325 for the height and leading coefficient.
I used the real logarithmic modulus in the Hay59 proof and corollary and the degree normalization in Smy08.
I accepted these conventions and established inputs at the recorded passages without a fresh audit of the original works.

The following SHA-256 values identify the complete working files at inspection.
The bindings specify the portions used in each earlier file.

| Input | SHA-256 |
| --- | --- |
| C1004 v13 | `B0C9F82378C0E0BCFCE5497B338EA73552E221850F01EAA2D6A5E08AF3797A74` |
| C1004 v12 | `972F879F2C8DF56508DF7549B54B679A5F101A246B076C805D0AF683719B6423` |
| C1004 v11 | `1AFA6103C1823C084FF94F9365091094CC9E9886CF7D3137D918634F624AFF11` |
| C1004 v10 | `12518C46EA805110A5F0F73B2248104F216C49AF1FF1687BD972B5355664945C` |
| C1004 v5 | `F903EADEA116C1C6EE0879F1D397E1F71FDC15B30165393FEF99CE38D6A6A3A1` |
| C1004 v3 | `CF74860D1E3892B2FB86CFE9F73D58E06B9F6B99A4D8CADD66BBCCD491592D6F` |
| C1004 v7 | `3ACC56E51C3C652B37C07BE6F6ABA562DD34F4B5F96C1A6D71B44E9A83A10D93` |
| C345 v335 | `9DA59D8F8FA71007E78919A6534F9C53CBDE2AEABFB78EB6660C392A1568D3C8` |
| C345 v334 | `1B9C6FA37C3EE2A7560EB67D7759097ABD7A7EA66360F2A96E98615A94E34AA5` |
| C904 v337 | `49ABF7DD431BCA8B00379AC5881775A25ECD6E5B101E9864A138BD44C2935E9D` |
| C904 v334 | `7067D6CB21096FDBF75F11E418ACD8FFB8E99E226E39BD5F3BF3E4639DE8ADC3` |
| C904 v341 | `E4D81D54597F5673AEFA2629B1AD4DCBF75E2A413DB8B069F08039A50B9EA604` |
| C999 v11 | `3849FF5D60F2D74191E8AAB3690942ED4DC70F8BADFF15EF8576299E8DEB54C1` |
| R562 v335 | `1BDF6F425FAFA154B75EB1CF23A6A0D5DE77B8D1860C0A1CB44DCBECFC115C32` |
| R562 v334 | `B20E815C4BD1DAAB9976DBE4DC49CB83007C7E518563EBD8883CC7F422FFC75D` |

For C1004 v10 through v12 I also hashed the bytes preceding the assessment history with trailing whitespace replaced by one LF.
These digests match the working candidates identified by the earlier findings.

| Proof body | Earlier finding | SHA-256 |
| --- | --- | --- |
| C1004 v10 | R2985 v1 | `0A2929D860D2F536CF76F418A4D485439B289BDDFDD16102EF98AA517B84F331` |
| C1004 v11 | R2986 v1 | `B677FBCA1EB5D91590E218F5D424C62DC0E900550A946DAAA22EF76AD2828211` |
| C1004 v12 | R2987 v1 | `A5289768DCF081765CF35B0971D7BCF3DF2A195071E287F48EE1B9DFB03EDA14` |

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v13 statement](../../claims/Yin_C_G1004_v13.md#statement) | I checked the quantifiers, the total measure, both differential formulations and the rational-sum assertion. |
| [Finding](#finding) | [C1004 v13 origin](../../claims/Yin_C_G1004_v13.md#origin) | I distinguished the earlier reciprocal result from the hypotheses of this theorem. |
| [Finding](#finding) | [C1004 v13 reduction](../../claims/Yin_C_G1004_v13.md#reduction) | I checked the order minimum, zero powers, endpoints, full multiplicities, conjugation and subexponential length. |
| [Finding](#finding) | [C1004 v13 division](../../claims/Yin_C_G1004_v13.md#division) | I checked common content, the origin, the support gaps and preservation of the smaller equations. |
| [Finding](#finding) | [C1004 v13 places](../../claims/Yin_C_G1004_v13.md#places) | I checked nonvanishing, all local inequalities, normalization, uniformity and the constant multiplier. |
| [Finding](#finding) | [C1004 v13 first](../../claims/Yin_C_G1004_v13.md#first) | I checked eligibility for factorization, the subsequence of scales, the complete first interval and the contradiction. |
| [Finding](#finding) | [C1004 v13 ordinary](../../claims/Yin_C_G1004_v13.md#ordinary) | I checked the derivative conversion, signed divisors, rank defects, minor degrees and dimension comparison. |
| [Finding](#finding) | [C1004 v12 statement](../../claims/Yin_C_G1004_v12.md#statement) | I checked all hypotheses after multiplicity removal and the strict order bound for each surviving interval. |
| [Finding](#finding) | [C1004 v12 operators](../../claims/Yin_C_G1004_v12.md#operators) | I checked bounded presentations, exact minimality, proportionality and reversal. |
| [Finding](#finding) | [C1004 v12 factor](../../claims/Yin_C_G1004_v12.md#factor) | I checked both moving-index applications, right division, termination and exact total order. |
| [Finding](#finding) | [C1004 v12 symbols](../../claims/Yin_C_G1004_v12.md#symbols) | I checked composition, Laurent reversal and equality of the limiting multisets with multiplicities. |
| [Finding](#finding) | [C1004 v12 spaces](../../claims/Yin_C_G1004_v12.md#spaces) | I checked the row intersections, both support cutoffs, simultaneous clearing and nonvanishing. |
| [Finding](#finding) | [C1004 v12 basis](../../claims/Yin_C_G1004_v12.md#basis) | I checked basis independence, endpoint survival, differential closure and strict order reduction. |
| [Finding](#finding) | [C1004 v11 statement](../../claims/Yin_C_G1004_v11.md#statement) | I checked the common exponent, the minimum across further subsequences and the normalized limit. |
| [Finding](#finding) | [C1004 v11 scale](../../claims/Yin_C_G1004_v11.md#scale) | I checked the strict dominant index and the derivative gain. |
| [Finding](#finding) | [C1004 v11 iteration](../../claims/Yin_C_G1004_v11.md#iteration) | I checked the centered product rule, orders, degrees and repeated small factors. |
| [Finding](#finding) | [C1004 v11 minors](../../claims/Yin_C_G1004_v11.md#minors) | I checked the shifted columns, compact completion and strictly negative determinant exponent. |
| [Finding](#finding) | [C1004 v11 diagonal](../../claims/Yin_C_G1004_v11.md#diagonal) | I checked the fixed bounds and increasing vanishing of the integer competitor. |
| [Finding](#finding) | [C1004 v10 statement](../../claims/Yin_C_G1004_v10.md#statement) | I checked the moving output, integral centered coefficients and relation basis for complex inputs. |
| [Finding](#finding) | [C1004 v10 height](../../claims/Yin_C_G1004_v10.md#height) | I checked the half moment, Poisson signs, boundary terms and extraction at radius one half. |
| [Finding](#finding) | [C1004 v10 centered](../../claims/Yin_C_G1004_v10.md#centered) | I checked the fixed measure estimate and independence of the initial exponent from both fixed indices. |
| [Finding](#finding) | [C1004 v10 elimination](../../claims/Yin_C_G1004_v10.md#elimination) | I checked pivot growth and invertibility for the fixed list of operator outputs. |
| [Finding](#finding) | [C1004 v5 statement](../../claims/Yin_C_G1004_v5.md#statement) | I checked the polynomial hypotheses for the circle bound (5). |
| [Finding](#finding) | [C1004 v5 moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked the layer discriminants, (5) and the finite form of (6) used in v10. |
| [Finding](#finding) | [C1004 v5 minors](../../claims/Yin_C_G1004_v5.md#minors) | I compared the shifted column completion rederived in v11. |
| [Finding](#finding) | [C904 v337 derivative](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment for zero, repeated and boundary roots. |
| [Finding](#finding) | [C904 v334 smoothing](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected logarithm and the square mean boundary limit. |
| [Finding](#finding) | [C904 v341 arcs](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the reflected distance inequalities used within each layer. |
| [Finding](#finding) | [C999 v11 bounds](../../claims/Yin_C_G0999_v11.md#bounds) | I compared the circle smoothing step of (6) with the layer proof in v5. |
| [Finding](#finding) | [C345 v335 statement](../../claims/Yin_C_G0345_v335.md#statement) | I checked (1) with fixed interval count, variable width, nonzero constant and unrestricted factorization. |
| [Finding](#finding) | [C345 v335 input](../../claims/Yin_C_G0345_v335.md#input) | I checked the uniform threshold and the choice of the first occupied block. |
| [Finding](#finding) | [C345 v335 torsion](../../claims/Yin_C_G0345_v335.md#torsion) | I checked recovery of the common factor and the aggregate totient cost. |
| [Finding](#finding) | [C345 v335 induction](../../claims/Yin_C_G0345_v335.md#induction) | I checked interval reduction, positive exponents and the full measure retained by the extracted polynomial. |
| [Finding](#finding) | [C345 v334 certificate](../../claims/Yin_C_G0345_v334.md#certificate) | I checked the primitive quotient alternative used in v335. |
| [Finding](#finding) | [C345 v334 cover](../../claims/Yin_C_G0345_v334.md#cover) | I checked why the constants can be fixed independently of the centers. |
| [Finding](#finding) | [C345 v334 application](../../claims/Yin_C_G0345_v334.md#application) | I checked assignment before the irreducibility step and the bounded-degree alternative. |
| [Finding](#finding) | [C1004 v7 statement](../../claims/Yin_C_G1004_v7.md#statement) | I checked the scope of the historical comparison through order three. |
| [Finding](#finding) | [C1004 v7 sums](../../claims/Yin_C_G1004_v7.md#sums) | I checked the cofactor construction extended in v13. |
| [Finding](#finding) | [C1004 v3 width](../../claims/Yin_C_G1004_v3.md#width) | I checked the dimension count used only to delimit the conclusion. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability mean, logarithm, leading coefficient, multiplicities and monomial invariance. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked content multiplicativity and its use for integral factors and common divisibility. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the real boundary mean, interior sign and treatment of boundary zeros. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, local degrees, finite leading term and invariance under field extension. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the measure-one characterization with repetitions used in the v335 base case. |
| [Finding](#finding) | [C1004 v12 decision](../../claims/Yin_C_G1004_v12.md#decision-support-and-order) | I checked the selection of the decomposition with its exact subsequence and degree bounds. |
| [Finding](#finding) | [C1004 v11 decision](../../claims/Yin_C_G1004_v11.md#decision-minimal-initial-equation) | I checked the selected quantifier over smaller orders. |
| [Finding](#finding) | [C1004 v10 decision](../../claims/Yin_C_G1004_v10.md#decision-moving-initial-coefficients) | I checked the selection of both estimates and the equation basis. |
| [Finding](#finding) | [C345 v335 decision](../../claims/Yin_C_G0345_v335.md#decision-short-interval-factorization-reviewed) | I checked the selected scope for all integral inputs and the adopted review. |
| [Finding](#finding) | [R562 v335](Yin_R_G0562_v335.md#short-interval-factorization-review) | I checked the independent finding and bindings for the factorization used here. |
| [Finding](#finding) | [R562 v334](Yin_R_G0562_v334.md#effective-interval-mahler-gap-review) | I checked the prior coverage of the local certificate, its estimates and the finite cover. |
| [Finding](#finding) | [R2985 v1](Yin_R_G2985_v1.md#finding) | I compared the earlier digest and bindings for the v10 estimates and elimination. |
| [Finding](#finding) | [R2986 v1](Yin_R_G2986_v1.md#finding) | I compared the earlier digest and bindings for the v11 initial minimum and concentration. |
| [Finding](#finding) | [R2987 v1](Yin_R_G2987_v1.md#finding) | I compared the earlier digest and bindings for the v12 factorization and smaller equations. |
