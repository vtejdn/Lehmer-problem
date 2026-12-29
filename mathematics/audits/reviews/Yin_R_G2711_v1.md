---
author: Yin
---

# Independent review of reflection congruences and denominators of cyclic traces

<a id="finding"></a>
## Integrality, growth and the rational families

At 2026-12-29T17:21 UTC I completed the mathematical check for Sheng Yin of [the reflection criterion](../../claims/Yin_C_G0985_v2.md#local) and all four subsequent sections, including the introductory assertions and (1)–(8).
The candidate before assessment had SHA-256 `EDA9F178611DE314152C643DAC2160855AA0D4C46DD7A373D5D474F2B2E470D8`.
I worked as an isolated Codex reviewer outside proof development.
I formed and reported my first findings from the candidate and the mathematical text of version 1 before consulting its decision and review, the source records or the strategy and Task comparisons.
I received no development discussion or author defense.
I found the statements valid with the hypotheses of each section.
In particular, the strict asymptotic lower bound concerns nonzero parameters at growing odd prime lengths, whereas the exclusions for rational families allow zeros and arbitrary odd lengths at least three.

### Local conditions and the least denominator

The trace expansion has a factor \(z\) for each column bit equal to one, and every changed bit contributes the parameter on that edge.
It is affine in each entry, with rational coefficients after specialization by cyclic invariance in the field case.
At each denominator prime the terms independent of \(a_i\) are integral, so subtracting them gives the coefficientwise test on \(H_1\) in both directions.
Multiplication gives diagonal entries \(zs_j,z^2s_j\) and off-diagonal entries \(z^2c_j,zc_j\) in \(L(y_j,z)XL(x_j,z)\).
At \(z=0\) each nonempty matrix product \(P_{j+1}\) has first row \((1,0)\) and zero second column.
The empty product gives the same two constant traces \(1,0\).
Thus the coefficient of \(z\) in \(bH_j\) is \(bs_j\), and once it vanishes modulo the required power the entire first term vanishes.
Removing the shift by \(z\) leaves exactly \(bc_jH_{j+1}\), including when \(bc_j\) already vanishes.
This proves (1) through the last pair, also in residue characteristic two.

In the cyclic case any nonidentity automorphism fixing the prime would move the index of its denominator, contradicting pairwise coprimality.
The orbit therefore gives \(n\) distinct primes over \(p\).
For the finite separable extension over \(\mathbb Q\), the [degree sum](../literature/The26b/Yin_U001.md#the26b-u001) over \(\mathbb Z_{(p)}\) is \(n\), so these exhaust the primes and every ramification index and residue degree is one.
Conjugation preserves the unique negative valuation at the corresponding index, giving \(v_p(D)=e\) as in the rational case.
Each distance \(1\le j\le m\) lists unordered pairs without repetitions since \(2j\ne0\) in \(I\).
The only possible negative valuation in \(B_j\) comes from \(a_i s_j\), so its denominator exponent is \(\max(0,e-v(s_j))\).
For any even orbit, deletion of \(i\) from a set containing it leaves an odd set on fixed-point-free reflection pairs.
This pairs distinct sets with opposite reduced products modulo \(\mathfrak p^{e-r}\).
The argument works even at \(r=e\), and multiplication by stabilizer sizes then covers the sums with repetitions.
This proves minimality of \(R\) without trace integrality.

With (1), the recursion gives \(e_j=\max(0,e-\sum_{h<j}v(c_h))\), interpreted as zero after exhaustion.
Hence \(v(s_j)\ge e_j\ge e_{m+1}\), giving \(r\le e-e_{m+1}\).
The congruences \(c_j\equiv1-x_j^2\equiv1-y_j^2\) modulo the remaining power justify both truncated valuations.
Each of \(c_j\pm s_j\) supplies at least \(b_j\) powers separately, while \(D\) cancels the deficit at \(i\).
Since \(U+V\) is integral their reduced denominators agree and the common divisor in (2) is exactly \(D/q\).
For \(F(1)<0\) one has \(|U|\ge1+V\), so \(q\ge1/V\ge1/|UV|\), yielding (3).

I evaluated both examples with exact fractions, summing all 32 binary words in each degree-five trace by weight.
The coefficient lists in ascending order were \((1,-1,-1,-1,-1,1)\) and \((1,-2,-1,-1,-2,1)\).
Direct products and pair sums give all four displayed rational values in each example.
The first has \(D=72930=663\cdot110\) and nonintegral \(B_2\), excluding full reflection.
In the second the valuations of \(s_1,c_1,s_2\) at two are \(4,3,2\), respectively, leaving exactly one power in the denominator of \(B_2\).

### Prime lengths

I checked that the Fourier step of [version 1](../../claims/Yin_C_G0985_v1.md#prime) needs only simultaneous vanishing of the indicated sums once its field, length and nonvanishing hypotheses hold.
Division by the full product gives zero mean for the reciprocals and vanishing reflected triples at distinct indices.
The zero row sums and equality \(T(j,0)=T(j,j)\) for \(j\ne0\) give the missing entries by symmetry, including \(T(0,0)\).
The translated prime cyclotomic polynomial is monic with constant term \(n\) and reduces to \(X^{n-1}\) modulo \(n\).
[Conrad's Theorem 4.1](../literature/Con26d/Yin_U001.md#con26d-u001) and coprimality of \(n-1\) with the field degree give degree \(n-1\) over \(K\).
Consequently no nonzero frequency can vanish, since equal reciprocals would contradict the zero mean.
Transforming the two orientations yields opposite triple products, giving the character law for \(-B_s/B_{-s}\) when the two frequencies and their sum are nonzero.
The ratios at opposite frequencies are reciprocal, so assigning the value one at zero completes the character.
Inversion forces an antisymmetric reciprocal list with a zero at the fixed point, a contradiction.
The resulting nonzero sum has at most \(2n\) terms, each bounded by \(2\exp(-(\Delta-3)/2)\), proving (4) after multiplication by \(R\).

If \(R\le\exp(n/100)\) along an unbounded subsequence, (4) gives \(\delta\le n/40\) eventually.
For \(h\ge n/4\) one would have \(1\le |U|\le 2^{3n/4}(1/10)^{n/4}<1\).
Thus both choices of global sign leave at least \(k-h-1\ge\lfloor n/4\rfloor-1\) positive ordinary entries with a minus sign.
The logarithm of the uniform bound for \(|RW(x)|\), divided by \(n\), has upper limit at most \(1/100+\log(8/10)/4<0\).
The expansion over even subsets gives integrality after multiplication by \(R\), forcing vanishing for all vectors with exactly \(k\) minus signs.
Summation gives \(2n(C_k+C_{n-k})\) before scaling.
For either coefficient the ratio bound follows by counting at least \(j-h\) positive indices per monomial, with \(j-h\ge n/4-1\).
The bound \(1/5\) for large \(n\), the exceptional ratio at most \(-3\) and the negative prefactor make both coefficients positive.

Removing one prime from a multiple of \(Rq\) preserves divisibility by at least one of the two factors, even if they share that prime.
Since \(q\ge1/|UV|\ge1/(\varepsilon(2+\varepsilon))\) and \(1\le\varepsilon 2^{n-1}\), both lower bounds for the factors diverge when \(\varepsilon\to0\).
If \(D\le C^n\), the mean bound on \(n-4\) ordinary squares gives \(S_2\ge(n-4)(4nC^n)^{-2/(n-4)}\) for \(n\ge5\).
Then \(q\ge e^{S_2}/3\) proves exponential growth for fixed \(C\).

The two auxiliary products are rational by cyclic symmetry, with denominator exponents bounded locally by \(2e\) and \(4e\).
A zero would put \(\sqrt3\) or \(\sqrt5\) in a field of odd degree.
For (6) the difference of the squared unweighted factors at \(1/3\pm u\) is \(2u^3\) in favor of the right side.
On the right the logarithm is strictly concave and its derivative vanishes at \(\rho\) since \(6\lambda\rho(1-\rho)=\rho^4\).
The endpoint values vanish, so the maximum \(\rho^{1+2\lambda}\) is unique.
At most three omitted ordinary indices cost \(2^{3\lambda}\), the exceptional index costs at most \(2\cdot11^\lambda\), and there are \(2n\) summands, giving the constant in (5).
For the strict bound choose a neighborhood with \(|P|<\rho^4\) and use the fixed loss of the maximum of \(f\) on its compact complement.
Since \(|P|\le1\) there, a single sufficiently small \(\theta>0\) works independently of the sequence.
With \(d=1+2\lambda+4\theta\) the same estimate gives \(1\le12n\,88^\lambda5^\theta D^d H^{n-4}\).
Taking roots therefore gives the claimed strict inequality uniformly.

### Rational families

For each nonconstant index the chosen prime divides \(v_iM+d_i\) even if the displayed fraction has cancellations.
Cross multiplication at any other index gives \(N_{ij}\equiv a_jD_{ij}\) locally without division by \(D_{ij}\).
Through the first vanishing \(c_l\), all preceding factors in (1) are units, so (7) forces each cleared sum through that index to vanish over the integers.
At the stopping index the two congruences force a sign modulo the prime, including at two, and the strict bounds lift that sign at the pole.
Thus the recurrence kills the coefficient of the possible simple pole, also when the recursion reaches \(H_{m+1}=0\) without a stop.
Distinct poles and finite limits at infinity make every coefficient constant.
For the limiting entries in \([-1,1]\), multiplication by a common scalar in \((0,1)\) gives the strict disk inclusion from version 1.
The resulting monic polynomials have roots on the circle, and compactness of the tuples of roots preserves this property in the limit.
The two endpoint products are nonnegative.

In the interval example a zero contributes \(D_{ij}=1,N_{ij}=0\), within the bounds since \(W\ge1\).
For a nonzero entry one has \(D_{ij}=q_j-q_i\) and \(N_{ij}=\eta_j D_{ij}+t_j\), giving the two bounds in (7) from \(2W(T+W)\) and \(T+2W\).
Either size condition forces every nonzero entry to have denominator greater than one, hence \(t_j\ne0\).
Rank-one contraction across a gap of length \(d\) contributes \(1+ss'z^d\), including the wraparound and the single-sign-position case.
With no signs the diagonal product gives \(1+z^n\).
With both signs, vanishing at one gives an identity between the two nonzero rational products up to sign, and each matching vanishing factor at infinity has order exactly one.
This forces equal counts.
For (8) each cleared product is divisible by every full prime power in \(q_i\), with at most \(m-1\) preceding factors each bounded by \((T+W)^2+W^2\).
Its absolute value is therefore strictly below \(M\le q_i\), even for \(m=1\).
Its exact vanishing recovers the recurrence at the pole by division in \(\mathbb Q\).

I verified the applicability of the recorded source inspections and found no unresolved input for these uses.
I did not re-audit the original publications, the separate measure estimate in version 1 or the development history.
These results leave the existence of integral traces with negative value at one and arbitrarily small \(\varepsilon\) open and do not settle the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local criterion](../../claims/Yin_C_G0985_v2.md#local) | Introductory hypotheses, both coefficient fields, odd lengths at least three, pairwise coprime denominator ideals and both directions of (1) at every prime power. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0985_v2.md#budget) | Minimal denominator for distinct even orbit sums without integrality, repeated sums, local valuations, (2) for integral traces and (3) under the additional negative sign. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0985_v2.md#sharp) | Both rational lists, all coefficients and sums, equality in the denominator bound and the missing power of two. |
| [Finding](#finding) | [Prime lengths](../../claims/Yin_C_G0985_v2.md#growth) | Nonzero entries, integral trace and negative value at one, (4)–(6), large odd primes, removal of any one prime, growth for fixed exponential upper bound and the uniform strict limit inferior. |
| [Finding](#finding) | [Rational families](../../claims/Yin_C_G0985_v2.md#pencil) | Every odd length at least three, permitted constants and zeros, (7) at each variable index, interval specialization, factorization, sign counts and alternative (8). |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0985_v1.md#product) | Matrix and binary words, reciprocity, endpoint evaluation and the disk argument for entries in the open interval. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0985_v1.md#reflection) | Coefficient fields, normalized valuations, dihedral multiplicities and reflection pairing with reduced precision. |
| [Finding](#finding) | [Prime argument](../../claims/Yin_C_G0985_v1.md#prime) | Complementary sets, Fourier contradiction, product and endpoint bounds, sign sums and coefficient identities with the new scaling by R. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0985_v1.md#remaining) | Necessity and sufficiency of testing the formal derivative at each denominator prime. |
| [Finding](#finding) | [Prior decision](../../claims/Yin_C_G0985_v1.md#decision-prime) | Acceptance of the four preceding interfaces. |
| [Finding](#finding) | [Prior review](Yin_R_G2706_v1.md#finding) | Comparison after initial findings with the independent checks of those interfaces. |
| [Finding](#finding) | [Degree formula](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Project Tags 09EC and 09E8 for the stabilizer and degree sum over a localized rational integer ring. |
| [Finding](#finding) | [Irreducibility](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 for the monic translated prime cyclotomic polynomial. |
| [Finding](#finding) | [Cyclic construction](../../strategies/Yin_S_G0061.md#cycle) | Comparison with the stated trace and the question about singular factors. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the identified individual continuation only. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison with the full polynomial problem only. |
