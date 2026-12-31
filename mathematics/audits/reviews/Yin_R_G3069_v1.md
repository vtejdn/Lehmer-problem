---
author: Yin
---

# Independent review of the two concentrated inputs in C1011 v10

## Finding

At 2026-12-31T07:36 UTC I found no unresolved mathematical gap in the [statement](../../claims/Yin_C_G1011_v10.md#statement), the full argument through (17) or the stated limits of C1011 v10.
I reviewed the working file with whole-file SHA-256 `0C431AA3AF1D5D1441E2D07FD647B318DAC62FC6FC38523B37CC5387E29E1571` for Sheng Yin as an isolated Codex reviewer with no role in proof development.
The delegation supplied the fixed target, the objective and administrative information including the adoption of earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment history withheld.
I then checked the applicable input decisions, review evidence and local source records.
No prior verdict on this candidate or author defense entered the review.

The hypotheses include both concentrations, bounded nonnegative input lists, the integrality of both monic inputs and every output coefficient, and the bound on the largest root.
The conclusion consists of necessary conditions on such sequences.
Only (3) needs the additional limit on the total exterior cost.
The evidence supports an intermediate result and carries no Task verdict.

### Coefficients and dimension

The positive ranks are at least $n-k$ and $n-m$, respectively, so both are eventually positive even with exceptional zeros.
The permutation average has coefficient $(-1)^j e_j(A)e_j(B)/\binom nj$ by uniformity of the image of a fixed subset.
The specialization argument in v4 applies to either ordering of these ranks and permits zero entries.
The signs at negative arguments exclude negative roots.
Expanding the $A$ entries about $a$ and subtracting the integral term $a^j e_j(B)$ gives (4).

The variance $V$ is strictly positive eventually because both a copy of $b$ and an exception occur.
For $y=B-\mu$ the third and fourth power sums have modulus at most a fixed multiple of $nV$ by boundedness.
The centered fourth elementary sum divided by $\binom n4$ is $O(V^2/n^2+V/n^3)$.
Together with the centered second and third sums this verifies the error in (5) uniformly even as $V$ tends to zero.
If $k$ is bounded, $u_1(\mu-b)$ is a vanishing integer.
When $u_1=0$, the bounded nonzero integer $u_2=-S_2/2$ forces $M_2=b^2$ eventually.
Then $n(\mu-b)(\mu+b)=nV/(n-1)$ lies strictly between zero and one, impossible since $n(\mu-b)$ is integral and $\mu+b\ge1$.
When $u_1\ne0$, one has $\mu=b$ eventually and $|D_2(n)|\asymp n$ since $a\ge1$ and $u_2$ is bounded.
The nonzero integer $D_2(n)V/(n-1)$ tends to zero.
These cases also exclude a bounded subsequence alternating between them.

For each prime the sum of the valuations in the factors $\gcd(d_j,n-t)$ is at least the valuation of $d_j$ because $d_j\mid(n)_j$.
Each factor divides $j!D_j(t)$ by polynomial congruence, proving (6) at the nonvanishing indices.
The three gaps used in order have leading terms $V/(n-1)$, $3\mu V/(n-1)$ and $4\mu^2 V/(n-1)$ with error $O(V/n^2)$.
They are strictly positive eventually since $\mu$ stays bounded away from zero.
Their respective lower bounds are the reciprocals of $d_1^2d_2$, $d_1^3d_3$ and $d_2^2d_4$ by clearing denominators.

* For $u_1\ne0$ and $u_2\notin\{0,au_1\}$, both evaluations of $D_2$ are nonzero and $O(k^2)$, so $d_1^2d_2=O(k^6)$.
* For $u_1\ne0$ and $u_2\in\{0,au_1\}$, the bound $k\le S_2=O(k)$ follows from the nonzero integral product of deviations and the uniform root bound.
  The identity $u_1^2=S_2+2u_2$ gives $|u_1|\asymp\sqrt{k}$ in either case, including either sign.
  The term $-u_1^3/3$ dominates the $O(k)$ remainder in $u_3$ and all lower terms at $t=0,1,2$ in $D_3$.
  Hence $d_1^3d_3=O(k^{3/2+9/2})$.
* For $u_1=0$, (4) gives $d_2\le |u_2|=O(k)$ directly.
  At all four test points $D_4(t)=S_2^2/8+O(k)$ because $S_3,S_4=O(k)$.
  Thus $d_4=O(k^8)$ and $d_2^2d_4=O(k^{10})$.

Each gap is $O(1/n)$, so the common exponent ten holds on the full sequence.

### Forced roots and scalar values

Exactly $n-k-m+s$ ordinary pairs occur with $s$ exceptional matches.
At $ab$ the quotient by the forced power thus receives only the disjoint configurations, of probability $\binom{n-m}k/\binom nk$.
Their remaining factors are $-b(A_i-a)$ and $-a(B_j-b)$ over the two exceptional sets.
This verifies the sign, nonvanishing and exact multiplicity in (7).
The additional powers $(\nu_\beta-k)_+$ are forced simultaneously, including at zero, and $a\beta\ne ab$.
Their multiplicities are constant on conjugate sets.
Gauss's lemma and integer scaling give monic integral divisors, so evaluation after division shows the reduced denominator divides the remaining nonzero integer of size at most $C_0^{k+h}$.

For $m=O(k)$ the two length $k$ blocks are disjoint even at $m=k$.
A common prime is at most $m+k$, and the factorial valuation bound gives a total common logarithm $O(\pi(m+k)\log n)=O(k)$.
This contradicts (8) since $h\le m$ and $q\to\infty$.
For $k=o(m)$ the long separation and short length in v6 (4) are $m$ and $k$ respectively.
Both polynomial bounds follow from $n=O(k^{10})$.
Every fixed nontrivial integer combination of $n,n-m$ has magnitude at least of order $m$ eventually, so its ratio to $k$ diverges.
The fixed interval calculation in v6 first gives $\log B-1+1/B$ as a lower bound for the limit inferior of $\log D/k$ for each fixed $B>1$.
Letting $B$ grow gives $h/k\to\infty$ by (8), independently of any derivative condition.

The one-entry comparisons with the opposite mean give the two bounds in the candidate since $\bar A=a+o(1)$ and $\bar B=b+o(1)$.
For $a\ge2$ the cubic has modulus uniformly below one on the eventual range of $B$.
Its integral norm on each irreducible factor must vanish, leaving at most three values and hence $h\le3k$, a contradiction.
Thus $a=1$ eventually, and for $b\ge2$ the cubic applies to $A$.
If two is absent, all $k$ exceptions are zeros.
Dividing $F$ by $x^k$ then gives exactly the integral normalized derivative in v6 (1) with input $P_B$, of bounded real root range and order $k\to\infty$, $k=o(n)$.
In that proof the variance test supplies polynomial growth, and consecutive coefficient zeros are excluded by Rolle's theorem at the required indices.
For at least as many nonzero translated roots as the order, the common logarithmic loss per order is at most $2\log 2-3/4+o(1)<\log 2$, below the saving from the radius $2j/n$.
For fewer such roots the last nonzero coefficient contradicts the comparable or separated block bound according to their ratio to the order.
The exclusion there forces a scalar input, impossible for $1\le m<n$.
This also rules out $b\ge3$ since $4/b+o(1)<2$ there.

### Reduction and the two rank estimates

In (9) the term with $i=k$ gives the leading coefficient $u_k$ and the falling factorial vanishes at $j<i$.
For $p>k$ with $t_p<k$ and $p\nmid ab u_k$, the factor $(n)_k$ vanishes modulo $p$ and $a$ is a unit even when $j>k$.
Thus every surviving coefficient index is a root of a degree $k$ polynomial over the field.
Passing to exponents $n-j$ preserves the number of classes.
Removing the common power of $Y-b^p$ from the coefficient polynomials in $Y=x^p$ removes precisely the maximal multiple of $p$ from the order at $b$.
An order at least the number of surviving classes would annihilate all their remaining values by the invertible falling factorial matrix, since $b$ is a unit and the classes are distinct.
For $r_p\ge k$ the next allowed residue therefore costs at least $p-r_p$ additional copies.
This is the positive residue of $m-t_p$ and is at most $m$ even for the primes excluded from the matrix argument.
For $p>m+k$ the cost is at least $m-t_p$.

The distinct irreducible factors in $W_A^*$ give precisely the same prime support at $a$ as the full exceptional product.
Bounded degree gives bounded logarithm.
Along any subsequence with degree tending to infinity the translated squarefree limit in v7 applies because $\max A_i\le4+o(1)$.
The increasing degree argument uses distinct lifted roots, their integral discriminant and the reflected distance inequality, while bounded degree factors have vanishing total proportion by squarefreeness.
At the eventual $a=1$, the two boundary factors of the quadratic each have logarithmic mean zero.
Using the continuous majorant $\log\max(\epsilon,|a-x|)$ and then letting $\epsilon\downarrow0$ gives the required upper limit, with integrability supplied by the circle formula.
Integrality gives the opposite bound zero for the normalized logarithm.
Since $d\le k$ and $a,b$ are bounded, the two subsequence cases prove (11).

For a layer with order $w>0$ the evaluation supplies one power of $p$ and the derivative cokernel supplies at least $w-1$ further powers in the discriminant.
This works also when the derivative vanishes modulo $p$, and a linear layer has discriminant one.
The layers are squarefree in characteristic zero and avoid $b$, so all integers used in the logarithms are nonzero.
The monic change of basis bounds each squared Vandermonde determinant by $(4d_i)^{d_i}\exp(2(d_i-1)\mathcal E(R_i))$.
Summing gives (12) because the degrees add to $m$ and the costs add with multiplicity.

For $d_*<2k$ the bound $\mathcal E(W_B)\le m\epsilon_B=o(m)$ and $\log m=O(\log k)$ make (12) $o(mk)$.
Division by $m-k\sim m$ suffices for the large primes.
For $d_*\ge2k$ the degree $<2k$ polynomial test gives positive definiteness even at equality.
Companion traces include repeated roots and the zeroth power also after reduction.
Over the algebraic closure at most $1+t_p\le k$ distinct points remain, so the rank is at most $k$ even if multiplicity weights vanish.
The same rank bound holds over the base field by minors.
Lifting independent left null vectors gives $p^k\mid\det H$.
The monic basis starting with the constant polynomial one preserves the determinant and its diagonal bounds give $2k\log(4m)+2k(2k-1)\epsilon_B=o(k^2)$.
Both cases yield the prime sum in (2) on adding (11).

### Total exterior cost

The monic lift has a quadratic for each root, including the double circle roots at $x=0,4$.
Its total natural logarithmic measure is $\mathcal E(F)$ by the root formula with leading coefficient one.
Positive cost tending to zero forces $L>4$ and $0<e(L)\le\mathcal E(F)\to0$.
With $B$ fixed, the length $n$ polarization of v7 allows every zero coordinate and restores any common zero factors.
Each increase of a coordinate moves one copy at each pole into the next gap or the last ray, leaving all other copies fixed.
At most one moved copy crosses a given strict threshold, including when a root equals it, and decreasing a coordinate reverses this comparison.
Replacing all $k$ exceptions gives $P_B$, so integrating the count above $2+2\cosh s$ over $0\le s\le\epsilon_B$ gives $\mathcal E(W_B)\le\mathcal E(F)+k\epsilon_B=o(k)$.
Consequently (12) is $o(mk)$ even at $d_*=m$.
The omitted prime weight costs at most $m$ times (11), proving (3) also for zero cost.

### Uniformity at shrinking intervals

Subtracting the two endpoint estimates for $\psi$ and discarding prime powers at cost $O(\sqrt X\log^2 X)$ gives (14) for every fixed logarithmic exponent.
If $q\le(\log n)^C$, the error on $(n-k,n]$ is $o(k)$ on choosing $D_0>C+1$.
Every prime there exceeds $m+k$ eventually and has residue $n-p<k$ since $k=o(n)$.
The contradiction for each fixed exponent, applied also at $C+1$, yields the claimed divergence of the ratio.

I checked the saving in v6 (5) with fixed $K=120$.
Above the first derivative range the shift count satisfies $j_0\le239$ and $1/4\le v/j_0\le1/2$.
Outside the discarded fraction $O(Y^{-1/(4j_0)})$ of tuples, the final monotone derivative has magnitude between constant multiples of $Y^{-3/4}$ and $Y^{-1/2}$.
The normalized first derivative bound and the $2^{j_0}$-th root therefore give an absolute positive $c$, uniformly on subintervals.

With both convolution cutoffs $X^{1/10}$, the two short products have $d\le X^{1/5}$ and $R=\ell T/2\le n/2$.
Thus $Y\ge2X^{4/5}$ suffices for (16), and the harmonic sum, coefficient and partial summation cost at most three logarithms.
In a bilinear box the second moment costs $O(M\log^3 X)$ by the common divisor decomposition.
The near pairs cost $O(M(N^2T^{-1/2}+N))$ inside the expanded sum, including the diagonal when $NT^{-1/2}<1$.
For every other pair the scale is comparable to $\ell T|j-j'|/N$, at least a constant times $\sqrt T$ and at most $O(X^{10})$.
This lies below $M^{120}$ eventually since $M\ge X^{1/10}$, and the two product restrictions cut out a single interval.
The two Mangoldt factors cost two more logarithms before taking square roots.
Summing at most $O(\log^2 X)$ boxes then costs at most $(\log X)^{9/2}$ overall.
The diagonal saving $N^{-1/2}\le X^{-1/20}$ and the discarded prime powers fit (15) with $\gamma=c/20$ for $0<c\le1$.

For $X=kq^\eta$ the two errors relative to $w=k/(3X)$ are bounded up to constant and logarithmic factors by $q^{-(1-5\eta)/4}$ and $X^{9\eta-\gamma}$ since $q=O(X^9)$.
The growth of $q$ absorbs the logarithms for the first term, and $9\eta<\gamma$ handles the second.
The triangular function has constant coefficient $w/2$ and the phase of each Fourier coefficient cancels at $w/2$, giving absolute sum one.
The kernel approximation is used separately for each fixed $w$.
Uniform control comes from the explicit tail $O(1/(wX))=o(w)$ because $Xw^2\gg X^{1-18\eta}\to\infty$.
Consequently (17) has main term $Xw/2=k/6$ and error $o(k)$.
Positive terms satisfy $0<t_p<pw\le k$, and $p>2X\ge m+k$ whenever $m\le X$.
This contradicts (2) along any such subsequence and gives an absolute choice of $\eta$.

### Source evidence and limits

I checked the source statements, conventions and applicability through the cited local records.
I accept JY22 v2, Theorem 1.1 (1.3), for real $x\ge2$ at the recorded statement level.
I did not audit its proof or numerical inputs or perform a new inspection of the original publications.
The convolution identity follows coefficientwise with the signs of Hel12 v4, and the quantitative estimates for the reciprocal phases are project deductions.
The diagonal determinant bound applies to positive definite Gram matrices.
Den09 supplies the Haar probability convention and the local one-variable deduction uses Hay59 (1.2) with integrable boundary zeros.
I found adequate source evidence for these uses.
After the initial check I confirmed the relevant bindings in [R3050](Yin_R_G3050_v1.md#finding), [R3056](Yin_R_G3056_v1.md#finding), [R3057](Yin_R_G3057_v1.md#finding), [R3054](Yin_R_G3054_v1.md#finding), [R3055](Yin_R_G3055_v1.md#finding), [R3062](Yin_R_G3062_v1.md#finding) and [R3063](Yin_R_G3063_v1.md#finding).
I also checked the supporting passages on integral limits and elementary coefficient estimates against [R2963](Yin_R_G2963_v1.md#finding) and [R2966](Yin_R_G2966_v1.md#finding).

The remaining numerical tests concern $kq^\eta<m=o(n)$ under the polynomial dimension bound and the growth of $q$ faster than every fixed power of $\log n$.
The primes in (17) may lie below $m+k$, and fixed interval convergence alone gives no error relative to $k/m$.
A uniform lower bound of order $k$ for the sum in (2), or of order $mk$ for the sum in (3) under the additional cost hypothesis, remains unproved here.
Failure of a proposed numerical bound would still leave the realization of integral lists and output open.
The argument assumes concentration of both inputs and needs divisibility for the entire convolution.
It leaves open the case of only one concentrated input, extraction of an integral factor from a rational output and the unrestricted gap for all nonzero integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [The two inputs](../../claims/Yin_C_G1011_v10.md#origin) | I distinguished the one-list antecedent from the two concentration assumptions. |
| [Finding](#finding) | [C1011 v10](../../claims/Yin_C_G1011_v10.md#statement) | I checked all hypotheses, eventual assertions, the absolute exponent and the separate cost condition. |
| [Finding](#finding) | [Symmetric means](../../claims/Yin_C_G1011_v10.md#means) | I checked (4), the centered expansion (5) and both cases for bounded counts. |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_G1011_v10.md#degree) | I checked (6), the three positive rational differences and the exceptional evaluations through order four. |
| [Finding](#finding) | [Forced multiplicities](../../claims/Yin_C_G1011_v10.md#product) | I checked the disjoint probability, integral quotient, denominator and both block comparisons. |
| [Finding](#finding) | [Repeated integers](../../claims/Yin_C_G1011_v10.md#values) | I checked the cubic norm, the two rank bounds and the derivative exclusion. |
| [Finding](#finding) | [Exponent classes](../../claims/Yin_C_G1011_v10.md#residues) | I checked (9), maximal removal at a nonzero residue and both conclusions of (10). |
| [Finding](#finding) | [Exceptional primes](../../claims/Yin_C_G1011_v10.md#exceptions) | I checked the prime support, degree subsequences and truncated logarithms for (11). |
| [Finding](#finding) | [Squarefree layers](../../claims/Yin_C_G1011_v10.md#layers) | I checked the local orders, discriminant divisibility and total cost in (12). |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G1011_v10.md#moments) | I checked both support sizes, reduction with multiplicities and the two bounds in (13). |
| [Finding](#finding) | [Exterior cost](../../claims/Yin_C_G1011_v10.md#cost) | I checked the lift, strict threshold counts and the weighted sum including excluded primes. |
| [Finding](#finding) | [Endpoint estimates](../../claims/Yin_C_G1011_v10.md#intervals) | I checked the error in (14) and the growth of the ratio for every fixed exponent. |
| [Finding](#finding) | [Reciprocal phases](../../claims/Yin_C_G1011_v10.md#phases) | I checked the cutoffs, both types of sums, the near pairs and the uniform saving through frequency X. |
| [Finding](#finding) | [Shrinking interval](../../claims/Yin_C_G1011_v10.md#window) | I checked the two exponent restrictions, the Fourier tail and the contradiction from (17). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1011_v10.md#limits) | I checked the ranges of the two proposed lower bounds and the need for whole output integrality. |
| [Finding](#finding) | [C1011 v2 layers](../../claims/Yin_C_G1011_v2.md#atoms) | I checked the determinant divisibility argument and the individual discriminant bound (8). |
| [Finding](#finding) | [C1011 v4 concentration](../../claims/Yin_C_G1011_v4.md#statement) | I checked the one-input conclusion as context for the stronger hypothesis here. |
| [Finding](#finding) | [C1011 v4 root bounds](../../claims/Yin_C_G1011_v4.md#bounds) | I checked the permutation formula, specialization with zeros and both inequalities in (5). |
| [Finding](#finding) | [C1011 v6 derivative](../../claims/Yin_C_G1011_v6.md#statement) | I checked the normalization, the nonscalar exclusion and the independent hypotheses of (4). |
| [Finding](#finding) | [C1011 v6 short sums](../../claims/Yin_C_G1011_v6.md#sums) | I checked (5) with reciprocal exponent one and fixed upper exponent 120. |
| [Finding](#finding) | [C1011 v6 prime sums](../../claims/Yin_C_G1011_v6.md#primes) | I checked the prime weight decomposition and the changes needed for varying frequency. |
| [Finding](#finding) | [C1011 v6 distribution](../../claims/Yin_C_G1011_v6.md#distribution) | I checked the qualitative kernel limit, fixed intervals and the higher power exception. |
| [Finding](#finding) | [C1011 v6 common factors](../../claims/Yin_C_G1011_v6.md#common) | I checked the factorial valuation count, prime bound and the strict margin in (3) used for derivatives. |
| [Finding](#finding) | [C1011 v6 separated blocks](../../claims/Yin_C_G1011_v6.md#separated) | I checked the interchange of count names, independence of the two phases and the fixed endpoint limit. |
| [Finding](#finding) | [C1011 v6 coefficient tests](../../claims/Yin_C_G1011_v6.md#variance) | I checked the polynomial ranges and nonzero indices used in the derivative exclusion. |
| [Finding](#finding) | [C1011 v6 final comparison](../../claims/Yin_C_G1011_v6.md#finish) | I checked the circle bound and the three possible count regimes in that exclusion. |
| [Finding](#finding) | [C1011 v7 polarization](../../claims/Yin_C_G1011_v7.md#slots) | I checked the arbitrary nonnegative opposite list and padding with zeros in (6). |
| [Finding](#finding) | [C1011 v7 coordinate motion](../../claims/Yin_C_G1011_v7.md#interlace) | I checked simple poles with positive residues, residual copies and threshold counts from (7). |
| [Finding](#finding) | [C1011 v7 squarefree limit](../../claims/Yin_C_G1011_v7.md#arcsine) | I checked the growing factor limit, bounded degree cutoff and translation by two. |
| [Finding](#finding) | [C1003 v2 integral limits](../../claims/Yin_C_G1003_v2.md#integer) | I checked the lifted discriminant and the vanishing moments supporting the squarefree limit. |
| [Finding](#finding) | [C904 v341 reflected distances](../../claims/Yin_C_G0904_v341.md#arcs) | I checked only the pairwise reflection inequality and its damped form. |
| [Finding](#finding) | [C1003 v4 prime count](../../claims/Yin_C_G1003_v4.md#large) | I checked the dyadic binomial estimate used in the valuation bound. |
| [Finding](#finding) | [C1003 v4 consecutive zeros](../../claims/Yin_C_G1003_v4.md#mean) | I checked the Rolle argument for the derivative coefficient test. |
| [Finding](#finding) | [MSS15 U001](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I matched Definition 1.4 (4) at dimension n with the signed elementary coefficients. |
| [Finding](#finding) | [MSS15 U001 divisibility](../literature/MSS15/Yin_U001.md#rationality-divisibility-and-denominators) | I checked (3) for the full multiplicative output. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 over the integers for monic rational factors. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with zeros on the unit circle for both logarithmic uses. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic squared Vandermonde convention in Section 9. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked Theorem 1.1 at singleton blocks for the positive definite matrices. |
| [Finding](#finding) | [Den09 U001 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in Section 1. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local root sum, boundary zeros and the leading coefficient. |
| [Finding](#finding) | [JY22](../literature/JY22/readme.md#error) | I checked the statement of Theorem 1.1 (1.3) and its interval consequence with varying endpoints. |
| [Finding](#finding) | [Hel12](../literature/Hel12/readme.md#identity) | I checked the signs of (2.20)–(2.21) and real cutoffs for the coefficient identity. |
| [Finding](#finding) | [Enc26](../literature/Enc26/readme.md#uniform) | I checked compact interval approximation in the passage from moments to weak convergence. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the disk perturbation used for the real pencil in v4. |
| [Finding](#finding) | [Ari20](../literature/Ari20/readme.md#increments) | I checked the first difference range for the derivative estimate in v6. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#tao10-u001) | I checked the distinction between fixed shifts and the uniform local differencing proof. |
| [Finding](#finding) | [Tao10 U001 kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | I checked the qualitative kernel argument and the limit on its quantitative use. |
| [Finding](#finding) | [S75 construction](../../strategies/Yin_S_G0075.md#mechanism) | I checked only the positive spectrum and zero factor convention as context. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the identity of the cited continuation as context. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the stated scope with the original unrestricted question. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and the scope of both alternatives. |
