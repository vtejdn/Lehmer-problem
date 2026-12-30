---
author: Yin
---

# Simultaneous congruences and signed carries in C993 v4

## Finding

At 2026-12-30T11:01 UTC I found **no mathematical gap** in the [statement of C993 v4](../../claims/Yin_C_G0993_v4.md#statement), its full argument through (18), the examples and the conditional application.
The SHA-256 of the entire working file I reviewed was `6F01069201AC2695AD4BF3CC3E646BC795EA8ADCD2264F0914C6905FB7D52C4E`.
Sheng Yin is the human record author.
I served as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the research scope and the requested checks.
I formed my initial findings from the candidate and the relevant mathematical sections of its cited inputs with assessment histories and prior findings withheld.
I then compared the applicable decisions, review passages and local source records with those uses.
I used no development dialogue or author defense.

### The two estimates and the agreement bound

The measure includes the leading coefficient, all root multiplicities and probability arclength.
A zero at the origin can be removed before applying the centered Jensen formula since a monomial has modulus one on the circle.
The boundary logarithms are integrable.
Changing the sign of the first cyclotomic factor gives $1-z^m=\prod_{j\mid m}\Psi_j$, with each constant term one and each measure zero.
Formal division is integral, $P-AT$ is divisible by $z^{k+1}$, and $\deg(AT)\le D+k=d-1$.
The unit constant makes every finite coefficient maximum one, so the absolute height of $Q$ is $m(T)$ even for constant $T$.

A tuple fixes one centered residue modulo $M$ by coprimality of the primes.
The default indicator costs $1+h_p$ terms and the exceptional labels together cost $h_p$ terms in that coordinate.
Multiplying these counts gives at most $L$ terms over all tuples before discarding empty intersections.
A nonempty intersection is a translate of the multiples of the least common multiple of the selected periods, with step one for no restrictions.
Restricting to any interval preserves the progression description even when periods share factors.
The geometric sum has square root of its modulus bounded almost everywhere by $\sqrt{2}|1-z^q|^{-1/2}$, whose integral is $K$ by powering and local integrability at one.
Subadditivity charges the centered part at most $K\sqrt{M/2}\,L$.
Parseval and the probability normalization charge the other part at most $\sqrt M(\sum c_j^2)^{1/4}$.
Each first run uses its own interval in the same tuple expansion, and the $J$ further runs each cost at most $L$ terms with coefficient modulus at most $B$.
Taking the geometric mean proves both bounds in (3).
A change forces an error at one endpoint of any constant prediction for that group, and each error covers at most two changes.

For (4) the sequence has monic irreducible reciprocal inputs, constant one, positive total measures tending to zero and degree $d$ for every positive power of a root.
The determinant uses exactly $d$ shifts in length $2d$ and the subtraction is $2\mu$.
C933 v186 (1) gives $\mu^{-1/3}\ll G\ll\log(2d)$ on this tail.
Here $Q$ is rational of degree below $d$, so irreducibility gives $\gcd(P,Q)=1$ and the parameter $r$ in C993 v2 is $d$.
The first difference $N$ lies in $[k+1,d]$, and all lower logarithmic coefficients vanish.
Thus C993 v2 (3) gives $1+m(T)\gg_\eta G$ uniformly for $k\ge\eta d$.
The first upper bound in (3) is at most $(K/\sqrt2+1)\sqrt M\,L\sqrt{1+\|c\|_2}$.
Twice the logarithm of each upper bound gives (4) after absorbing constants since $G\to\infty$.
Since $B,L\ge1$, the hypothesis $\log(BL)=o(G)$ forces $\log(1+J)\gg_\eta G$ and hence the claimed exponential lower bound after decreasing the exponent.

The strict minima in C933 v35 include every integer competitor through degree $d$.
The ceiling $\log 2$ gives coefficient bounds $2\binom ji$ at each degree $j$, hence attainment and infinitely many strict drops if the gap fails.
Below that ceiling the extreme coefficients have modulus one after excluding removable zero roots, and a proper factorization would give a lower degree positive competitor.
After sign normalization Smyth's strict threshold gives reciprocity on a tail.
For any $a\ge1$, put $E=\mathbb Q(\alpha)$, $F=\mathbb Q(\alpha^a)$ and $\gamma=\mathrm N_{E/F}\alpha$.
All extensions of each embedding of $F$ give the same modulus on $\alpha$, so positive logarithms sum within that fiber to the positive logarithm for $\gamma$.
Thus $m(P)=[F:\mathbb Q(\gamma)]m(\gamma)$ with $m(\gamma)>0$ for the minimal polynomial of this unit.
A proper $F$ would violate the strict drop even at equal measure.
This proves the all-power condition individually for every such record.

### The simultaneous test and its degree restrictions

Reversal gives a monic polynomial for the full power congruence in C911 v1 at $a=1$.
Reversing back retains multiplicities, including collisions, and gives $F_{[p]}\equiv F\pmod p$ for every integral $F$ with constant one.
For the inputs of (4), inversion pairs the roots without fixed points and the degree is even.
The powered list is reciprocal with product one, and degree preservation makes its $d$ conjugates distinct.
Consequently $P_{[p]}$ is monic and minimal with total measure $p\mu$.
For torsion roots the order becomes $m/\gcd(m,p)$.
The series $R_p/(1-z^{q_p})$ repeats the prescribed block, and all denominators have constant one, proving the equivalence of (2) and (5) even for $p\mid q_p$.

Möbius inversion gives the stated signed $u_j$.
Successive division determines each digit uniquely from the negative of the next coefficient.
For $p\nmid i$ the order of $1-z^i$ in the truncated unit group is exactly $p^{s+1}$ since its $p^s$ power still contains $-z^{ip^s}$.
Frobenius thus converts any signed exponent sum to the digits in (6), and uniqueness over all disjoint chains proves both directions.
The prime power ratios in $\varphi(m)^2/m$ give the sole possible loss $1/2$ at $2^1$, yielding the stated finite cutoff even when $D=0$.

For $i>k/2$ every applicable chain starting at $i$ has length one, hence $w_i\le|u_i|$.
Complementary divisors are below $2m/k$, and $\sum_m m e_m\le\rho_D D$ gives the first bound of (7).
Divisibility increases the totient weakly, so the least common multiple condition charges each occupied order at most once in the second bound.
For primes in that half interval with $k=\lfloor d/4\rfloor$, the pairwise totients exceed $D$ eventually and $D/(k/2-1)\to6$ gives the integer bound six.
The strict centered test rejects every half-modulus tie, including $M=2$ at index zero.
Otherwise the centered list has constant one and is the only eligible list under $B<M/2$.
Integral successive division in (8) then gives necessary and sufficient equalities and both costs in (7) for $|u_i^*|$.

### Counting the possible lists

With earlier coefficients fixed, the coefficient $b_j$ equals a known integer plus $u_j$ since $P(0)=1$.
Thus $u_j\bmod M$ is determined, and two choices require $M\le2D/\varphi(j)$ by the cost of the occupied multiples of $j$.
The signed quotients $y_j$ recover the list inductively, and centering gives $M|y_j|\le2|u_j|$ even at a tie.
For $\omega(j)=\varphi(j)^2/j$ the local divisor sum divided by $\varphi(p^a)$ is $1+1/(p(p-1))$ at $a=1$ and $1-1/p^2$ at $a\ge2$.
The product is uniformly bounded, giving (8b).
The fourth moment sum through $Y$ is $O(Y)$ since the squarefree expansion costs $\prod_p(1+O(p^{-2}))$.
On $2^lX<j\le2^{l+1}X$ the condition $\omega(j)\le X$ forces $(j/\varphi(j))^4>2^{2l}$, giving $O(2^{-l}X)$ choices.
The sorted weights therefore dominate a constant times their ranks.
For $\sum_i i|y_{\pi(i)}|\le E\ll D/M$ the signed generating product bounds the logarithm of the count by $vE+2\sum_{a\ge1}1/(a(e^{va}-1))\le vE+O(1/v)$ for $v>0$.
Taking $v=E^{-1/2}$ for positive $E$ proves (8a), and zero budget permits at most one list.

For each sign there are $2^{r-1}$ divisors, each contributing degree $jt(M/t)=Mj$.
Pairing $t$ with $pt$ for $t\mid M/p$ makes the reductions identical by Frobenius.
Only the factor with $t=1$ contributes at degree $j$, with coefficient $-M$ on the positive side.
At the first changed choice division preserves the absolute difference $M$, hence changes the carry by one in absolute value.
The total cost is $2^{r-1}Ms(s+1)/2$ for $2^s$ distinct lists at one set of profiles.
For bounded $r$, $k=\lfloor d/4\rfloor$ and $D/M\to\infty$, a sufficiently small fixed multiple depending on $r$ of $\sqrt{D/M}$ rounded down fits both budgets.
This matches the exponent for unrestricted profiles with $q_p=k+1$.

### The two primes and the finite example

In (9) the normalized factors at orders prime to $p$ have disjoint simple root sets.
At the highest differing $p$ exponent $a$, the case $a=0$ is impossible and a positive difference would cost at least $(p-1)p^{a-1}$ against at most $(p-2)p^{a-1}$ from lower levels.
Every difference there is therefore nonpositive.
Each $\ell$ chain stays at that same $p$ exponent, so its positive weights force every difference there to vanish.
At the endpoint the two products reduce at $p$ to $\bar\Psi_1^{(p-1)(\ell-1)}\bar\Psi_\ell^{p-1}$ and at $\ell$ to the expression with the primes interchanged.
This verifies the need for strictness.

Cancellation of $P$ transfers truncated agreement to the products.
For $a=\deg A\le k$ this is full agreement since $s\le k$.
For $a>k\ge2s$ the reflected coefficient at $a-s>s$ is nonzero modulo both primes, forcing $a-s>k$.
The comparison binomial in (11) gives the correct leading sign and adds at most one to each multiplicity.
Reflection covers $[a-k,a]$, adjoining or overlapping $[0,k]$ even at $a=2k+1$.
Full agreement now gives (11) by $H+1<p-1$.
The integer prefix is unique even when the product can vary.

For $P_L$ the reciprocal of the binary trace quintic has no binary root and has remainder $X$ modulo $X^2+X+1$, proving irreducibility of the quintic.
The six real trace values $-1,3/32,-1,3,-1,-1$ in C926 v27 give four roots in $(-2,2)$ and a fifth above two by the sign at infinity.
A negative quadratic discriminant in an interior real embedding doubles the degree to ten.
For this and the Salem family below, each embedding fixing a positive power of the sole exterior root must fix that root by modulus.
Separability gives degree preservation for every positive exponent, and conjugation gives it for every root.
Multiplication of the two proposed truncations by their respective denominators gives the common initial coefficients $(1,1,0,-1,-1,-1,-1)$.
The two additive blocks give the first quotient list term by term.
The first list modulo three is $(1,2,1,1,2,0,0)$, with unequal pairs starting at $0,1,2,0,0,0$ for shifts one through six.
Modulo two it repeats after five and fails after two at index one.
The last pair $-3,3$ centers to $-3,-3$, hence carries $0,1$.
The second multiplication has tail $2z^7+z^8-z^9$ beyond degree six.
The periods four and six give the displayed residues, exception counts one and two, and zero carries since $B=2$.

### Salem inputs and the two cutoffs

For $N=60h+2$ the cubic has one real root $\theta>1$ and its conjugate pair has modulus $\theta^{-1/2}$.
The circle comparison for $z^Nf-tf^*$ with $0<t<1$ leaves at most one exterior root at $t=1$.
The derivative $7-N$ at one and the positive value at $\theta$ give that simple root, and anti-reciprocity gives its inverse.
They belong to the same monic unit factor, with all remaining factors cyclotomic by Kronecker's theorem.
I checked the three eliminant identities of C345 v131 by multiplication and the residues $1,2,4,6$ at orders $3,5,12,30$ by division.
Only orders one and five survive at this $N$.
The quotient values $1-12h$ and $1+12h(3\pm\sqrt5)/2$ after division by $z^5-1$ exclude further factors of orders one and five.
This gives the irreducible degree $60h$ quotient of C345 v286.
The exterior roots increase since the next completion is negative at the preceding root, and $f(\beta)=\beta^{-N}f^*(\beta)$ gives the limit $\theta$.
Their logarithmic measures stay bounded away from zero.

Through $d-1$ the numerator correction of order $d+2$ disappears, and division by $1-z^5$ supplies the second geometric factor in (12).
There are three nonzero positions per block for $p-1$ blocks modulo $p$, giving $h_p=3(p-1)$ and periods $5p$.
The product $A_0=1-z^5$ realizes these profiles at cost five whenever $D\ge5$.
At $k=20h$ we have $k\ge10$, $D=40h-1\le2k+1$ and $H+1=2<4$, proving uniqueness of the prefix for $p=5,\ell=3$.
There are $4h$ complete blocks and one final entry $4h+1$.
Odd centering gives $g(n)=\lfloor(n+7)/15\rfloor$ on the positive entries and its negative on their opposites.
Thus the squared norm is $3\sum_{n=1}^{4h}g(n)^2+g(4h+1)^2=(4h)^3/225+O(h^2)$.
The label at zero recurs exactly at $75u$, with carry $u$, proving the bound on $J$.
Indices $35,37$ have carries $1,-1$ once $h\ge2$.
The leading coefficient gives $m(T)\ge\log(4h+1)$, while the ten possible tail coefficients after multiplication by $(1-z^5)^2$ give the upper bound $\log(3+40B)$.
This establishes (13) and (14).
As a separate arithmetic check I obtained squared carry norms $0,4,16,28,169$ by direct division at $h=1,2,3,4,8$ respectively.

At $k=\lfloor d/4\rfloor=15h$ we have $D=45h-1>2k+1$.
The degree argument works separately for every $1\le n<60h$ and permits arbitrary degrees in the minimum.
The bound seven selects the unique centered quotient.
Its scalar sequence has first difference one with a correction $-15$ at $j\equiv7\bmod15$, giving $(1-t)S(t)=H(t)/(1-t^{15})$.
Cancellation of the unit series $1-z^2-z^3$ therefore gives (17) through $n$.
The triangle equality on the circle forces $t=1$, and the first two derivatives of $t^{-7}H(t)$ there are zero and $280$.
Reciprocity pairs the remaining twelve roots off the circle, giving the fixed $\lambda>1$.

The expression $-zW'/W$ gives the numerator term $75\mathbf{1}_{75\mid j}$ and subtracts the denominator power sums in (18).
Agreement through $n$ suffices for this operation since $z$ restores the degree lost by differentiation.
In the last $s_0$ positions the fixed Vandermonde inverse bounds the largest power sum from below by a constant times $\lambda^{n-s_0+1}$, using distinct bases with their multiplicities in the input vector.
The numerator is bounded, so some $j>n/2$ has $|x_j|\gg\lambda^n$ for large $n$.
Möbius inversion loses at most $O(\lambda^{j/2})$ from proper divisors and also gives $j|u_j^*|\ll\lambda^j$ for all $j$.
A cyclotomic product of degree $b$ contributes $b$ terms of modulus one to each such power sum, forcing $b\ge|x_j|$.
For negative exponents the geometric polynomial in C345 v138 has degree $j\lfloor n/j\rfloor$ and agrees with $(1-z^j)^{-1}$ through $n$.
Positive copies cost $j$, so the total cost is $O(n\lambda^{n/2}+\lambda^n)=O(\lambda^n)$.
This proves both estimates of (15) uniformly in $h$ and gives (16) by inversion, absorbing bounded $n$ into the additive constant.

### Scope and remaining question

I checked the cited project results at the interfaces below and used the recorded source evidence for the stated editions.
The mathematical bodies of C993 v2, C933 v35, C933 v186 and C926 v27 through the last line before assessment history match the respective review hashes with LF endings and one final newline.
The centered Hay59 corollary supplies the boundary convention, and the total measure avoids the separate height issue recorded for Den09.
I did not re-audit the full earlier proof chains or original literature proofs.

For the final proposed test any fixed $0<\eta<1/4$ works eventually.
Two primes comparable to $\mu^{-1/2}$ give powered minimal polynomials of degree $d$ and measure $O(\sqrt\mu)$.
The stipulated exceptional counts imply $\log M+2\log L=O_{C_1}(\log(1/\mu))=o(G)$.
Either proposed small cost along a subsequence of every shrinking record sequence would contradict (4).
Existence of such profiles and a single admissible product with the required lift control remains open.
This finding covers the intermediate claim only and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0993_v4.md#origin) | I distinguished the periodic trace comparison from the simultaneous coefficient conditions. |
| [Finding](#finding) | [C993 v4 statement](../../claims/Yin_C_G0993_v4.md#statement) | I checked the normalization, hypotheses, uniform estimates, record quantifiers and conditional sufficiency in (1) through (4). |
| [Finding](#finding) | [Carry estimates](../../claims/Yin_C_G0993_v4.md#estimate) | I checked both progression bounds, the height, the agreement estimate and the prediction error count. |
| [Finding](#finding) | [Common product](../../claims/Yin_C_G0993_v4.md#digits) | I checked full powering, the truncated identities, both directions of (6) and finiteness. |
| [Finding](#finding) | [High indices](../../claims/Yin_C_G0993_v4.md#high) | I checked both degree charges in (7), the prime bound and the exact centered test (8). |
| [Finding](#finding) | [Number of lists](../../claims/Yin_C_G0993_v4.md#count) | I checked the injection, the weighted cost, the signed count and the matching construction at fixed profiles. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0993_v4.md#example) | I checked both divisions, the periods, tie handling and the product coefficients. |
| [Finding](#finding) | [Two-prime rigidity](../../claims/Yin_C_G0993_v4.md#rigidity) | I checked the multiplicity threshold, endpoint pair, reflection and integer prefix in (9) through (11). |
| [Finding](#finding) | [Salem coefficients](../../claims/Yin_C_G0993_v4.md#salem) | I checked the family, every power degree, the cutoff and all assertions of (12) through (14). |
| [Finding](#finding) | [Minimum degree](../../claims/Yin_C_G0993_v4.md#degree) | I checked the centered series, both exponential estimates, the high indices and uniformity in (15) through (18). |
| [Finding](#finding) | [Remaining construction](../../claims/Yin_C_G0993_v4.md#limits) | I checked the two-prime scale and the conditional contradiction for shrinking records. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context for the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and the total logarithmic measure used for the conditional implication. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#statement) | I compared the single period for all power traces modulo one integer. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I used the arXiv v1 conventions in Section 1, pages 1–2, for total measure and the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition record for Part I, Section 1.2, formula (1.2) and boundary zeros. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the factorization, degree and integral coefficients from the 12 April 2017 notes, pages 3 and 6, including Theorem 7. |
| [Finding](#finding) | [R1833](Yin_R_G1833_v1.md#finding) | I used the recorded check of Hun74, III.2.25, page 131, for pairwise comaximal integer prime ideals. |
| [Finding](#finding) | [C993 v2](../../claims/Yin_C_G0993_v2.md#statement) | I matched the absolute height and the uniform first difference estimate (3) to the present input and comparator. |
| [Finding](#finding) | [C993 v2 division](../../claims/Yin_C_G0993_v2.md#resultant) | I checked the coprime specialization and the zero finite cost. |
| [Finding](#finding) | [C993 v2 transfer](../../claims/Yin_C_G0993_v2.md#transfer) | I checked the vanishing Taylor error at the first difference. |
| [Finding](#finding) | [R2835](Yin_R_G2835_v1.md#finding) | I checked the prior coverage of C993 v2 (1) through (3) and its uniform hypotheses. |
| [Finding](#finding) | [C933 v186](../../claims/Yin_C_G0933_v186.md#statement) | I checked both determinant bounds in (1), the centering and the all-power hypothesis. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | I checked the recorded determinant scale at length twice the degree. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, the reciprocal tail and the norm descent for every positive power. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked prior coverage of the record reduction and the equality case of the norm comparison. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the stated proof scope and the coefficient lemma qualification. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published strict threshold on page 169 for the monic irreducible minimizers. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at exponent one after reversal, keeping the full list. |
| [Finding](#finding) | [C345 v148](../../claims/Yin_C_G0345_v148.md#lower) | I checked the Euler exponents and the adaptation of the totient count to fourth powers. |
| [Finding](#finding) | [C345 v1021 class](../../claims/Yin_C_G0345_v1021.md#statement) | I checked the comparison with prescribed full reductions and squarefreeness. |
| [Finding](#finding) | [C345 v685](../../claims/Yin_C_G0345_v685.md#count) | I checked the signed partition bound after sorting the weights. |
| [Finding](#finding) | [C926 v27](../../claims/Yin_C_G0926_v27.md#lehmer) | I checked the polynomial, trace argument, signature and singleton fibers over powers. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | I checked its coverage of the degree-ten argument and power degrees. |
| [Finding](#finding) | [C345 v1021 uniqueness](../../claims/Yin_C_G0345_v1021.md#cyclotomic) | I compared the odd prime argument for squarefree products with (9). |
| [Finding](#finding) | [C938 v2](../../claims/Yin_C_G0938_v2.md#cyclotomic) | I checked the reduction exponents and the disjoint simple roots for orders prime to the characteristic. |
| [Finding](#finding) | [C345 v286 family](../../claims/Yin_C_G0345_v286.md#statement) | I checked (1), the range of the parameter, the degree and the positive limiting measure. |
| [Finding](#finding) | [C345 v286 factors](../../claims/Yin_C_G0345_v286.md#salem) | I checked the exact cofactor, multiplicities and irreducible Salem signature. |
| [Finding](#finding) | [R562 v286](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) | I checked its coverage of the root count and cyclotomic removal in the stated progression. |
| [Finding](#finding) | [C345 v131 roots](../../claims/Yin_C_G0345_v131.md#minus) | I checked the exterior count, factor argument and monotone limit used in C345 v286. |
| [Finding](#finding) | [C345 v131 torsion](../../claims/Yin_C_G0345_v131.md#torsion) | I checked the eliminants and the order classes for the even delays used here. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | I used the recorded Kronecker characterization on page 322 for the remaining monic unit factors. |
| [Finding](#finding) | [Smy08 convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the measure-one characterization with multiplicities in the cited survey record. |
| [Finding](#finding) | [C345 v138](../../claims/Yin_C_G0345_v138.md#packets) | I checked the degree and truncation of both signed constructions applied to the integral Euler exponents in (18). |
