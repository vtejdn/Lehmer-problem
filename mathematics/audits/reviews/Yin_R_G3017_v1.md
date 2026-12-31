---
author: Yin
---

# Independent review of the resultant threshold in C1004 v29

## Finding

I found no mathematical gap in the full proof of [C1004 v29](../../claims/Yin_C_G1004_v29.md#statement) at the stated scope.
The sharp threshold concerns this rational family and the size of its absolute resultants.
When $n/a$ tends to two, the examples establish both possible outcomes for their integrality.
The primitive integer normalization has growing total logarithmic Mahler measure at every fixed finite limiting ratio greater than one.
This finding leaves the integral block question and the unrestricted Lehmer problem open.

At 2026-12-31T02:38 UTC I completed this review as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in developing or repairing the proof.
I checked the entire 26,468-byte working file `mathematics/claims/Yin_C_G1004_v29.md` with SHA-256 `ACE9888BD237CC2617DE55392243AF86A1198AB31B51A7E5AB8207D5D428B6CE`.
The assignment supplied the fixed candidate, the research scope and earlier adoption identifiers.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories and selectors excluded.
I then checked the relevant input decisions, the four local source records and the scope of R1628 for the energy estimate.
I received no proposer discussion or defense and used no earlier verdict on this candidate.
This is an intermediate proof review with no Task decision.

### Interpolation, multiplicities and measures

The two sets of exponents are disjoint even at $n=a+1$.
At $j$ in the first block, the within-block derivative ratio is $(-1)^j\binom aj$ and the other block contributes $(n+a)\cdots(n+a-j+1)/((n-1)\cdots(n-j))$, with empty products at zero.
Reflection negates all $2a+1$ differences, giving the required opposite coefficient at $d-j$.
Lagrange interpolation against $\binom vk$ therefore gives zero through order $2a$ at one and exactly $P_E'(0)/(2a+1)!$ at the next order.
All nodes are distinct, so the latter coefficient is nonzero.
The coefficient rewrite in the proof follows by canceling factorials, and taking degree $a$ in $(1+w)^{-a-1}$ gives the stated signed $U(1)$.

For distinct indices the sine product has difference and sum frequencies that are nonzero integers for both values of $\lambda$.
The recurrence gives a monic basis, so $S$ is orthogonal to every polynomial of degree below $q$.
At $\theta=0$ the sine removes one order and the change to $x-2$ divides the remaining order by two.
This gives exact order $a$ at $x=2$.
The weight for $W$ is positive on every interior subinterval, and multiplying by its sign-change factors forces $q$ distinct interior roots.
The count $2q+2a+1=2m_0+1$ exhausts odd $d$ and leaves exactly the root at $-1$ supplied by the sine for even $d$.
This also covers $q=0$ in both parities.
The map $z\mapsto-z^2$ has two distinct unramified preimages over each root, giving multiplicity $2a+1$ at each of $i,-i$ and simplicity elsewhere.
In particular the discriminant of $X$ vanishes.

Reversing $A$ introduces $(-1)^a$, so $B=(-1)^{d+1}A^{\ast}$ and $X^{\ast}=(-1)^{d+1}X$ with leading coefficient $(-1)^{d+1}$ for $X$.
The support endpoints give the stated gap.
The two block moduli agree on the circle, and the substitution preserves probability length.
The total measure formula includes the leading coefficient and permits the boundary zeros here.
Each factor in $|U_a|$ is at least $(n+a)/(n-1)$, and the sum of absolute coefficients is at most $2^a2^d$ by the two binomial numerators.
These checks give all of (2).

### Signed determinants and coprimality

I used the product convention of JT26 and increasing coefficient order.
For input columns ordered first by $L$ and then by $M$, reconstructing the output from quotient followed by remainder has determinant $(-1)^{a^2}U_a^a$.
The sign moves the $a$ remainder columns ahead of the $a$ quotient columns.
The other diagonal blocks are the identity and multiplication by $U^{\ast}$ modulo $U$, whose determinant counts each value $U^{\ast}(\alpha)$ with its full multiplicity.
Thus the signed determinant of the original map is $(-1)^{a^2}\operatorname{Res}(U,U^{\ast})$.

Translation to Taylor coefficients is unitriangular.
Modulo $(z-1)^{2a}$ the congruence in the candidate extracts multiplication by $U^{\ast}$ with determinant $U(1)^{2a}$.
Ordering the remaining exponents increasingly puts $M$ before $L$, giving the same block sign.
The binomial rows contribute $\prod_{k=0}^{2a-1}(k!)^{-1}$ times the Vandermonde.
The determinant at consecutive nodes equals one, so taking the ratio cancels the two internal Vandermonde products and leaves precisely $T_{n,a}$.
The ordered matrix has integer entries and positive determinant.
Hence the signed resultant $\operatorname{Res}(U,U^{\ast})$ in this order equals $U(1)^{2a}T_{n,a}>0$.

The two lifts of each root square the root product, and the scalar signs in $A,B$ occur to even powers.
Evaluation of $X$ at the roots of $A$ contributes the extra factor $A(0)^{2n}$ after cancellation of the leading coefficients.
Evaluation at the roots of $B$ contributes $\operatorname{lc}(B)^{2n}$.
Both factors are one and swapping the even degrees preserves the sign.
This verifies the three squares in (3) and excludes common roots.
Writing $U(1)$ in lowest terms shows that its denominator to power $2a$ must divide $T_{n,a}$ for integrality, and that this suffices even before squaring.

### Uniform expansion and threshold

The factorial remainder has summable successive differences of order $k^{-2}$, giving the claimed constant and $O(1/k)$ tail.
The factor $(s-1)/s$ in the second binomial changes the logarithmic correction to $\tfrac12\log((s-1)/(sa))$.
Subtracting the corrections and multiplying by $2a$ gives $a\log(2s/(s-1))$ with bounded error on each specified compact interval.
The smooth midpoint errors sum to $O(1)$.
For the singular logarithm, the cells with $k\ge2$ contribute at most a constant times $\sum_{k=2}^{2a-1}\min(k,2a-k)/k^2$.
At $k=1$ the term $-\log a$ cancels between average and midpoint, leaving the integrable $\log(u+v)$.
This establishes the uniform $O(\log(2a))$ error in (4).

The second difference of the displayed antiderivative gives $H(1)=2\log2-3/2$ and the formula for $F$ in (8).
Differentiation cancels the nonlogarithmic terms and yields $(t+1)\log(1-t^{-2})<0$.
I verified $2^{24}>3^{15}$ and $5^{25}3^{21}<2^{92}$ by integer comparison.
For the finer bounds I summed the 32 odd powers directly with exact rational arithmetic.
At $335841369/10^8$ and $335841370/10^8$ the floors of $10^{15}F_{32}$ were respectively $2248834$ and $-1797522$.
The absolute coefficient sum is at most $49$ and the geometric tail bound $98(2/3)^{65}/(65(1-4/9))$ is strictly below $10^{-11}$.
Both signs survive this error.
The floors of $10^{12}(t-1)/(t+1)$ at those endpoints were $541117447251$ and $541117448304$.
Monotonicity now gives both strict enclosures in (5).

For bounded $\Delta$, the quadratic Taylor remainder in $a^2F$ and the variation of the linear correction are both bounded.
Writing $y=2/(t_0-1)<1$, the coefficient in (9) for $0\le\Delta\le2$ exceeds $\log(2+y)-y\ge\log3-1>0$.
The first allowed parity choice has $\Delta<2$, and the shifted choice has $C<\Delta\le C+2$ with a uniformly negative coefficient for the stated $C$.
These give the two different limits at the critical ratio.
For fixed $a$, telescoping gives the stated ratio of consecutive resultants since every product factor is strictly below $n/(n-a)$.
Comparison at $\lceil t_1a\rceil$ thus gives uniform decay for $r\ge\rho>r_0$ even when $n/a$ is unbounded.

### Coefficient and resultant denominators

The disjoint supports make $D$ the least common multiple of the reduced coefficient denominators, and the interpolation formula gives $D\mid\binom{n-1}{a}$.
A common prime factor after clearing would divide the constant coefficient $D$ and allow a smaller multiplier.
Thus the primitive normalization costs exactly $\log D$.
Every prime in (10) occurs once in the denominator product for $|U_a|$, since it lies between $n-a$ and $n-1$ and its double exceeds $n+a$.
The prime interval has length $\min(a,(n-a)/2-1)$ for large $a$ at each stated limiting ratio.
Ked07 at modulus one gives $\psi(x)=x+o(x)$, and deleting higher powers costs $O(\sqrt{x}\log^2(2x))$.
Subtracting the endpoint estimates proves (6), and $D\le2^{n-1}$ supplies the matching linear order for $\log D$.
For the exact rational ratio, $Pa=Qn$ gives $P^2a(a+1)\equiv Q(P+Q)\pmod{n-1}$, proving the claimed bound on the gcd.
The parity condition follows from $d=(P+Q)k$.

For $t\ne2$, the proposed $k$ satisfies both strict inequalities even when $1/(t-1)$ is an integer greater than one.
They place both lower endpoints strictly below both upper endpoints in the construction of $[u,v]$.
In particular $tx=x+(t-1)x<k+3/2$, and the compact interval gives uniform margins under the perturbations from $n/a-t$ and $1/p$.
The four floors are therefore $k,2k,k+1,0$ in the stated order, with $p^2>n+a$ eventually.
They give $v_p(U(1))=-1$.
For each row of $T_{n,a}$ the two runs of $a$ consecutive integers differ in their counts of multiples of $p$ by at most one.
Thus $v_p(T_{n,a})\le a$ and $v_p(R_{n,a})\le-a$ even after cancellation.
The prime weight is $(1/u-1/v+o(1))a$, with a possible endpoint contributing only $O(\log a)$.
This gives a positive quadratic lower bound, and the binomial divisibility gives the upper bound.
Squaring doubles the logarithm of the reduced denominator.

For $n/a\to2$ I checked both factorial cancellations according to the sign of $h=n-1-2a$.
The denominator bound is $\binom{2a+h}{h}$ for $h\ge0$ and $\binom a{-h}$ for $h<0$.
Its logarithm is $o(a)$ by $x\log(1/x)\to0$ as $x\downarrow0$, with denominator one at $h=0$.
The power $2a$ thus gives $o(a^2)$ in this case.

### Examples and input limits

At $n=2a$ the central binomial ratio is two in modulus, and $3a/(2a-1)>3/2$ gives the strict block bound.
For primes $p\equiv3\bmod4$, the proposed $a=(p-1)/2$ is odd and $n-1=p>2a$ with $p^2>n+a$.
The same valuation count gives a nonintegral resultant.
For the product $P$ of any finite list of these primes, $4P-1$ has a prime divisor congruent to three modulo four outside the list.
At $n=3a+1$, the gap exceeds one half and $F(3)>0$ gives quadratic logarithmic growth of the absolute block resultant alongside a quadratic logarithmic denominator.
At the critical parity choice the lower bound in (2) grows linearly and $r\ge r_0$.

I checked the application of C917 v87 (3) against its selected decision and R1628.
The three coprime pairs have nonzero constant terms and allow repeated roots within an entry.
For the two blocks with unit weights, the sum of degrees is $4a$, the resultant term is $2\log R_{n,a}$ and the energy counts both Fourier signs.
This gives the displayed inequality, with nonnegative resultant term precisely when $R_{n,a}\ge1$.
The other project comparisons supply conventions or calculations checked directly above.
I relied on the cited local source inspections for their stated editions and interfaces.
I did not re-audit the external proofs or the full proof of C917 v87.
The prime estimate supplies no effective cutoff here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G1004_v29.md#origin) | I checked the scope of the rational test against the cited block question. |
| [Finding](#finding) | [C1004 v29 statement](../../claims/Yin_C_G1004_v29.md#statement) | I checked every assertion in (1)–(7), including parities and limiting quantifiers. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1004_v29.md#interpolation) | I checked the reflected weights, first nonzero Taylor coefficient and signed value at one. |
| [Finding](#finding) | [Root count](../../claims/Yin_C_G1004_v29.md#zeros) | I checked both orthogonal bases, endpoint multiplicities, reciprocity, the gap and (2). |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G1004_v29.md#resultant) | I checked the two determinant signs, integrality of the product of cross differences, all three lifted resultants and divisibility in (3). |
| [Finding](#finding) | [Asymptotic expansion](../../claims/Yin_C_G1004_v29.md#expansion) | I checked the uniform factorial errors, midpoint sum and singular corner in (4). |
| [Finding](#finding) | [Critical ratio](../../claims/Yin_C_G1004_v29.md#threshold) | I checked (8), uniqueness and both strict intervals in (5) with exact rational arithmetic. |
| [Finding](#finding) | [Integer rounding](../../claims/Yin_C_G1004_v29.md#rounding) | I checked (9), both critical sequences, strict finite monotonicity and the uniform upper range. |
| [Finding](#finding) | [Primitive normalization](../../claims/Yin_C_G1004_v29.md#clearing) | I checked the least denominator, the primes in (10), (6) and the rational ratio calculation. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G1004_v29.md#places) | I checked the prime interval, all four floors, cancellation bounds, (7) and the limit at two. |
| [Finding](#finding) | [Examples and scope](../../claims/Yin_C_G1004_v29.md#examples) | I checked all three specializations, the energy inequality, the repeated roots and the restrictions on the conclusion. |
| [Finding](#finding) | [C917 v87 conventions](../../claims/Yin_C_G0917_v87.md#statement) | I checked the measure and multiplicity conventions for complex polynomials. |
| [Finding](#finding) | [C917 v87 inputs](../../claims/Yin_C_G0917_v87.md#weighted-entries) | I checked unit weights, the nonzero constants, cross coprimality and the actual degree sum. |
| [Finding](#finding) | [C917 v87 (3)](../../claims/Yin_C_G0917_v87.md#energy) | I checked the Fourier normalization and the signed logarithmic contribution for each pair. |
| [Finding](#finding) | [C917 v87 decision](../../claims/Yin_C_G0917_v87.md#decision-weighted-length) | I checked selection of the estimate including (3) at this version. |
| [Finding](#finding) | [R1628 evidence](Yin_R_G1628_v1.md#finding) | I checked coverage of the repeated roots, boundary zeros and both Fourier signs in (3). |
| [Finding](#finding) | [C345 v963 comparison](../../claims/Yin_C_G0345_v963.md#statement) | I checked the earlier rational example as context only. |
| [Finding](#finding) | [C345 v963 interpolation](../../claims/Yin_C_G0345_v963.md#coefficient) | I checked the leading coefficient identity with the candidate’s distinct exponent nodes. |
| [Finding](#finding) | [C345 v963 sign changes](../../claims/Yin_C_G0345_v963.md#trace) | I checked the sign argument for the modified positive measure. |
| [Finding](#finding) | [C147 v199 pair height](../../claims/Yin_C_G0147_v199.md#height) | I checked only the circle integral extended to rational coefficients. |
| [Finding](#finding) | [C1004 v20 division](../../claims/Yin_C_G1004_v20.md#energy) | I checked the quotient and remainder calculation over the complex numbers. |
| [Finding](#finding) | [C901 v624 binomial rows](../../claims/Yin_C_G0901_v624.md#characters) | I checked the triangular change of basis for the present matrix size. |
| [Finding](#finding) | [C147 v117 prime weight](../../claims/Yin_C_G0147_v117.md#levels) | I checked the cost of higher powers and endpoint conventions. |
| [Finding](#finding) | [Den09 source record](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the record for arXiv v1, §1, pp. 1–2 to the use of natural logarithms, probability measure and the leading coefficient. |
| [Finding](#finding) | [Hay59 source record](../literature/Hay59/Yin_U001.md#hay59-u001) | The recorded centered formula (1.2) in the TIFR electronic edition, Part I, §1.2 applies at the nonzero centers with boundary zeros. |
| [Finding](#finding) | [JT26 source record](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the recorded product convention for arXiv v1, §2 with actual degrees and multiplicities. |
| [Finding](#finding) | [Ked07 source record](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used the recorded spring 2007 Theorem 4, p. 3 at statement scope for modulus one in (6) and (7). |
| [Finding](#finding) | [S71 block question](../../strategies/Yin_S_G0071.md#one-end) | I checked the stated role of proportional separation as context only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited resumption as context for the individual work. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the distinction between this test and a gap for all integer polynomials. |
