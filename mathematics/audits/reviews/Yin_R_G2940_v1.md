---
author: Yin
---

# Independent review of the Fourier cost of trace lifts in C992 v23

## Finding

I found no mathematical gap in (1)–(13) of [C992 v23](../../claims/Yin_C_G0992_v23.md#statement), including the exceptional family and its full support variant.
For each admissible polynomial the exceptional set in (3) covers all choices of period, number field and lift together.
The constants are absolute and the exceptional set may vary with the polynomial.

I performed this initial independent review for Sheng Yin at 2026-12-30T18:29 UTC as an isolated agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0992_v23.md` at SHA-256 `7968E9EF84E19CF8C27D7C6C906265B4EFF09C52D08BFDB8E77C353A67DB1E92`.
The delegation identified earlier adoptions and the scope of the individual continuation.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs before consulting the selected decisions and review texts for those inputs.
I received no proof development dialogue or author defense.

### Traces and normalization

Monicity and the unit constant coefficient make every root and its inverse integral, and the full root sum at each integer exponent is fixed by the Galois group of the splitting field.
The finite quotient by the monic polynomial has a unit as the image of \(Z\), so a positive power equals one and the resulting congruence holds also after multiplication by any negative power.
Evaluation at all roots and summation give the required integer congruence since a rational algebraic integer belongs to \(\mathbb Z\).
Taking integer representatives on one period already gives a lift for every \(a\ge2\).

For \(E(Z)=\sum_{j=0}^{T-1}E_j Z^j\), the Fourier coefficient at \(j\mapsto\xi^j\) is \(E^\sigma(\xi^{-1})/(aT)\).
Extending the embeddings permutes the grid and repeats each embedding equally often, including both members of complex pairs.
This gives (2) with zeros included and agrees with the full grid expression of C992 v10 on its domain.
The identity uses neither a reduction of the grid nor coprimality.

### Simultaneous control of the traces

The hypotheses imply \(d\ge2\).
Squarefreeness and monicity give \(\prod_i |P'(\alpha_i)|=|\operatorname{disc}P|\ge1\) by pairing the two orientations of each root difference.
The other \(d-1\) derivatives cost at most \((2e)^{(d-1)^2}\).
Thus the coefficient sum of the interpolating polynomial is at most \((2e)^{d(d-1)}\le e^{5d^2}\).
Its pairing with the block of normalized traces isolates \(z_1^n\) of modulus one even with ties, proving (5).

Since \(0<\rho\le1\), the number of sampled multiples before partitioning is at least \(\epsilon m/s\ge(11/90)\epsilon L\).
With half-open arcs the largest box contains at least \((11/90)L\epsilon^{d+1}8^{-d}\) times.
The logarithmic loss is \(O(d^3)\) since \(-\log\epsilon=5d^2+\log(100d)\).
Subtracting the earliest time in that box preserves distinctness and controls every phase simultaneously by the arc length.
This proves (6) with at least \(M\) choices after increasing the absolute threshold.

For each pair the phase errors add to at most \(2\epsilon\) per root.
The geometric sum gives \((m+1)r^m(1-r)\le1\) on the entire closed unit interval.
Hence the radial error is at most \(2\epsilon m/(m+1)\), and \(4d\epsilon=\omega/25\) suffices in (7).
These estimates are uniform as \(\rho\) decreases to zero and as any normalized modulus approaches one.

### Separation and the integer count

The smaller nonzero columns in decreasing order have relative contributions bounded in sum by \(5/(4(e^8-1))<1/4\) in units of \(Y\).
Together with (7) this proves (8) for either leading sign.
The same leading column applies in every row, giving ratios at least \(e^8/4>64\).
The lower and upper bounds on \(\log q_h\) are respectively \(L/10-5d^2-\log 2\) and \((1+2\epsilon)(11L/10+d)-L+\log(2d)\).
They imply (9) at the same type of absolute threshold, since \(\epsilon\le1/100\) and \(L\ge\exp(Cd^3)\).

The restrictions are on \(|S_h|/a=q_h y\) with \(y=X/a\).
An interval of length \(w\) meets at most \(qw+2\) strips of width \(1/(8q)\) about the points \(j/q\), by counting integers in an interval of length \(qw+1/8\).
The initial count is at most \(q_1\) since \(q_1\ge4\).
For \(R=q_{i+1}/q_i>64\), the next count per interval is at most \(R/8+2\le R/6\).
The ratios telescope to \(q_{4k}6^{1-4k}\) intervals.
The inverse derivative bound gives at most \(X/(2q_{4k})+1\le X/q_{4k}\) integers per interval, including endpoint rounding.
This proves the count for (10) with real frequencies, and \(3^k6^{-4k}=432^{-k}\) gives (11).

### The sampled event and the order of choices

Fix \(P,X,m,\mathcal A\) before considering any modulus.
For a fixed size the success event uses the sampled integer labels, distinct within each list, and (12) alone.
Averaging (11) over the independent lists with replacement bounds the sum of success probabilities by \(6X\,432^{-k}\), since a list with an internal collision contributes zero.
Thus the set with probability at least \(1/2\) has size at most \(12X\,432^{-k}\).

For a witness to low cost, put \(f(l)=E_l/a\) and choose \(r(l)=t_l/a\) using one representative of each period class.
Then \(f-r\) is integral and changing representatives adds integers to \(r\), which preserves every signed distance.
The two uniform samples of labels map to \(m+h\) and \(b\) modulo \(T\).
Fourier inversion factors the entry at their sum with both vector lengths equal to \(\sqrt{\|\sigma f\|_A}\) by splitting each coefficient modulus equally between the vectors.
Thus C939 v4 applies with \(V=V_E\) even if many labels map to one position.

There are at least \(\log L/(12\log 2)-1\) dyadic sizes, exceeding \(1+e^{C_1}\sqrt{\log L}\) for sufficiently large absolute \(C\).
Taking \(cC_1\le1/2\) therefore supplies the required collection before sampling.
At one size the raw relation has probability at least \(9/10\).
The probability of an internal collision is at most \((\binom{4k}{2}+\binom{k}{2})/M\le10k^2/M=O(L^{-1/6})\).
Subtracting this bound leaves probability greater than \(1/2\) without conditioning the sampling law.
The chosen size may vary with the witness, but the counted sets depend only on the trace data and size.
Their union costs at most \(12X\,432^{-\lceil L^{1/12}\rceil}/(1-1/432)\le X\exp(-L^{1/12})\) for large \(L\).
This proves (3) with no union over lifts.

### Primes and the exceptional sequence

Iterated ceiling halves have sum at most \(2n+O(\log n)\) down to one, giving the stated upper bound for \(\vartheta\).
In the central binomial coefficient each small prime contributes at most \(\log(2n)\) to the logarithm because each prime power contributes at most one to the exponent.
Above \(\sqrt{2n}\) only the first power contributes, and its floor difference vanishes on \((2n/3,n]\).
Subtracting the bound for \(\vartheta(\lfloor2n/3\rfloor)\) from \(2n\log2\) leaves the main term \((2/3)n\log2\) with error \(O(\sqrt n\log n)\).
For \(n=\lfloor X\rfloor\) every integer in \((n,2n]\) belongs to \([X,2X]\).
The exceptional prime fraction is \(O(L\exp(-L^{1/12}))=o(1)\).
Outside it every lift obeys the lower bound, so the infimum in (4) does too.

The two distinct reciprocal roots in the example have larger root \((3+\sqrt5)/2<8/3<e\).
Doubling preserves oddness of \(t_N\), and \(t_N\ge\lambda^N\) diverges while \(4N\) is a power of two.
The trace identity gives the negative shift modulo \(a=t_N\) for every integer index, including the endpoints of the defining half-period.
The sum of absolute input values over a period after division by \(a\) is at most \(8\sum_{j=0}^N\lambda^{j-N}\).
It bounds the sum of the \(T\) normalized Fourier moduli, proving (13).

After adjoining \(\boldsymbol\mu_T\), the positive integer \(a>1\) is a nonunit coprime to \(T\).
Use the representative of degree below \(T\) and take tolerance one in C992 v21.
The change by \(a\theta\) preserves the classes and raises \(V_E\) by at most \(\log 2+1\).
Every new grid value generates a nonzero ideal containing \(a\), so the inverse values scaled by \(a\) are integral.
At primes dividing \(T\) the multiplication determinant is a unit, giving integral inverse coefficients there as well as by Fourier inversion away from \(T\).
This gives full support and \(E^*D\equiv a\bmod(1-Z^T)\) over the allowed extension.

### Source evidence and limits

I checked the Fourier normalization in San20, arXiv v5, Section 1, and the discriminant convention in Smy08, arXiv v2, Section 9, through the cited local source units.
These are the only external conventions used directly here.
I used no coset theorem or quantitative root separation theorem and did not audit the original source proofs.
I checked the classical dyadic prime estimate by the local binomial argument.
A separate bibliographic attribution for that estimate was outside the supplied citations and remains unverified.

The mathematical bodies preceding assessment history, normalized to one final newline, match the reviewed hashes for C939 v4, C939 v3, C992 v21 and C992 v20.
I checked their selected decisions and the applicable findings in [R2937](Yin_R_G2937_v1.md#finding), [R2936](Yin_R_G2936_v1.md#finding), [R2934](Yin_R_G2934_v1.md#finding) and [R2931](Yin_R_G2931_v1.md#finding), respectively.
I relied on that existing coverage for the underlying signed relation and common unit theorem at their stated scopes.

The [continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples), [contract](../../tasks/Yin_T_G0002_v1.md#contract) and [representative question](../../strategies/Yin_S_G0068.md#full-grid) give context only.
The estimate concerns the Fourier norm at the stated large threshold.
It gives no lower bound for the signed circle integral or for moduli near the degree.
The example has fixed positive measure and establishes neither infinitely many exceptional primes nor exceptional moduli for shrinking records.
This review makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v23 context](../../claims/Yin_C_G0992_v23.md#origin) | I checked how the fixed list of times differs in scope from the earlier period test. |
| [Finding](#finding) | [C992 v23 statement](../../claims/Yin_C_G0992_v23.md#statement) | I checked integrality, periods, the embedding average and the quantifiers in (1)–(4). |
| [Finding](#finding) | [C992 v23 alignment](../../claims/Yin_C_G0992_v23.md#alignment) | I checked (5)–(7) with ties, simultaneous phases and uniform radial errors. |
| [Finding](#finding) | [C992 v23 spacing](../../claims/Yin_C_G0992_v23.md#spacing) | I checked signed domination, row ratios and both uniform bounds in (8)–(9). |
| [Finding](#finding) | [C992 v23 intervals](../../claims/Yin_C_G0992_v23.md#intervals) | I checked the strip count, inverse image rounding and union over ternary vectors in (10)–(11). |
| [Finding](#finding) | [C992 v23 sampling](../../claims/Yin_C_G0992_v23.md#sampling) | I checked (12), the probability bounds before choosing a witness and the sum over sizes proving (3). |
| [Finding](#finding) | [C992 v23 primes](../../claims/Yin_C_G0992_v23.md#primes) | I checked the binomial estimates, real interval endpoints and the infimum in (4). |
| [Finding](#finding) | [C992 v23 exception](../../claims/Yin_C_G0992_v23.md#exception) | I checked the unbounded odd moduli, periodic lift, (13) and the bounded cost of full support. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the normalized transform and the unweighted sum on the dual group. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic discriminant product used to isolate one root. |
| [Finding](#finding) | [C992 v10 statement](../../claims/Yin_C_G0992_v10.md#statement) | I compared the definition of the full grid sum with (2) on the common domain. |
| [Finding](#finding) | [C992 v10 grid](../../claims/Yin_C_G0992_v10.md#circle) | I checked the factor \(1/(pT)\) in the grid convention. |
| [Finding](#finding) | [C992 v11 statement](../../claims/Yin_C_G0992_v11.md#statement) | I checked the least period comparison as context only. |
| [Finding](#finding) | [C939 v4 statement](../../claims/Yin_C_G0939_v4.md#statement) | I checked the collection of sizes, arbitrary field degree, independent laws and strict event in (4). |
| [Finding](#finding) | [C939 v4 scales](../../claims/Yin_C_G0939_v4.md#scales) | I checked the sampled minor weights and the dyadic sum uniform in the dimensions. |
| [Finding](#finding) | [C939 v4 embeddings](../../claims/Yin_C_G0939_v4.md#exceptional) | I checked how the conjugate differences control the contribution of large embedding norms. |
| [Finding](#finding) | [C939 v4 sampling](../../claims/Yin_C_G0939_v4.md#sampling) | I checked that one size works with probability at least \(9/10\) for the unconditioned sample. |
| [Finding](#finding) | [C939 v4 periodic lists](../../claims/Yin_C_G0939_v4.md#periodic) | I checked the factorization for repeated positions with the precise logarithmic cost in (2). |
| [Finding](#finding) | [C939 v3 statement](../../claims/Yin_C_G0939_v3.md#statement) | I checked the signed relation at the endpoint of four rows per column used in C939 v4. |
| [Finding](#finding) | [C939 v3 graphs](../../claims/Yin_C_G0939_v3.md#graphs) | I checked the minor and rank bounds used in the sampled estimate. |
| [Finding](#finding) | [C992 v21 statement](../../claims/Yin_C_G0992_v21.md#statement) | I checked the coprime modulus, extension, full support and additive bound for \(V_T\). |
| [Finding](#finding) | [C992 v21 finite conditions](../../claims/Yin_C_G0992_v21.md#finite) | I checked the integral cyclic inverse including primes above \(T\). |
| [Finding](#finding) | [C992 v21 costs](../../claims/Yin_C_G0992_v21.md#circle) | I checked the change in the mean logarithm of the grid norm. |
| [Finding](#finding) | [C992 v20 statement](../../claims/Yin_C_G0992_v20.md#statement) | I checked the simultaneous unit input for the finite list of linear forms in C992 v21. |
