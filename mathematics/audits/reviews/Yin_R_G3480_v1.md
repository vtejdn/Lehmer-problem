---
author: Yin
---

# Independent review of rational moments after a long zero interval

## Finding

I found no mathematical gap in (1)–(6) of C1039 v12 at the stated quantifiers.
In (4) the starting index $K$ is fixed, the endpoint can vary arbitrarily with $L_N\to\infty$, and the effective length is $R_N=\min(L_N,N-d-1)$.
For $s>0$ the power $s/d$ is sharp in the sense of (6), with a necessary divergent factor that can grow arbitrarily slowly.
This finding covers the entire intermediate argument and gives no Task verdict.

I conducted this review at 2027-01-01T22:30 UTC as an isolated Codex reviewer for Sheng Yin in a fresh context, with no role in developing the proof.
I reviewed the working file [C1039 v12](../../claims/Yin_C_G1039_v12.md#statement) with full-file SHA-256 `4D8F63E94C833A7455A721DF39C7C19249E8F9B1F6561C90CAE0C6801A77C0DE`.
The assignment identified the adoption of v10 and its clarification at the disk center.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the applicable decisions, the cited source evidence and the earlier findings on the input interfaces.
I used no development dialogue or author defenses.

### Growth and individual denominators

A common multiple $M$ of the added orders gives the annihilator $P(X)(X^M-1)$ even for repeated roots, overlaps and a zero node with $0^0=1$.
Its monic recurrence propagates any common denominator of the initial block.
The root formula includes the logarithm of the absolute leading coefficient and counts multiplicities, so the distinct occupied exterior roots cost at most $\mu$.

At indices $N-j$ for $0\le j<b$, the closed disk contributes at most $V$ in modulus.
The exterior matrix has entries $x_i^{-j}$ and a fixed inverse, so the numbers $\gamma_i=w_{x_i}x_i^N$ are bounded.
Summing $\lvert w_y-\lvert w_y\rvert\rvert^2/\lvert w_y\rvert$ over occupied nodes gives $2(V-1)$, yielding the variation error in the proof.
If all $\gamma_i$ tend to zero on a subsequence, the closed disk has limiting absolute mass one and its absolute weights have $N$th moment tending to one.
The weighted mean square deviation tends to zero by $|1-y^N|^2\le2(1-\Re y^N)$ on the closed disk.
The closed disk contributions at $N+1$ and $1$ then differ by $o(1)$, contradicting $c\ne0$.
Hence $\max_i|\gamma_i|$ stays bounded away from zero eventually.
The forward Vandermonde inverse therefore allows a fixed $J$ with an exterior sum exceeding three in modulus among indices $N+J,\ldots,N+J+b-1$.
Eventually $V<2$ and this block ends before $2N$.

The germ $Q_*/D_*$ has constant one and first change $z^N$, so dividing $(Q_*/D_*-1)/z^N$ by that germ preserves all coefficients below order $N$.
For the v8 phase identity, an occupied zero contributes a factor one and leaves $Q_*$ nonzero at every root of $D_*$.
The rank-one expansion only inverts $I-zX$ near zero.
For phase $Y=e^{i\theta}$ the nonunit singular values of the oblique factor, when present, are reciprocal with difference $2\sqrt{V^2-1}|\sin(\theta/2)|$ in decreasing order.
If there are $j$ expanding eigenvalues, their product is an eigenvalue on the $j$th exterior power.
Its modulus is bounded by multiplying the $j$ largest singular values of each factor.
A zero singular value of $X$ adds no cost, and the empty exterior power gives one.
The determinant has constant one in $z$, so its circle log mean is nonnegative and has the displayed finite upper bound in v8.
Tonelli applied to a constant upper bound minus the joint logarithm permits the other order, giving $0\le J_*\le\mu+\mathcal A(V)$.

The common analytic exponential has no zeros and value $e^{J_*}$ at zero.
Reflection of interior zeros gives the Poisson majorization, with the boundary logarithm obtained in $L^2$ from the radial series by square summability of $1/n$.
Both normalized functions have modulus at most one and constant term $e^{-J_*}$.
Averaging either function over the $j$th roots of unity and applying the disk derivative bound in the variable $z^j$ bounds the modulus of its coefficient of order $j>0$ by $1-e^{-2J_*}$.
Integration on increasing radii gives the same bound on the sum of the squared moduli of the coefficients of $A$ of positive order.
The distinct differences $j_k-j_i$ use each of those squares at most once for this $k$.
After multiplication by $e^{J_*}$ the two individual terms cost at most $4\sinh J_*$ and the convolution costs at most $\sqrt{e^{2J_*}-1}\sqrt{S_{k-1}}$.

The squared inequality uses factors $1+\eta^{-1}$ and $1+\eta$ on the two squares.
Substitution of the geometric bound for $S_{k-1}$ gives $|u_k|\le U\rho^{k-1}$ even for $k=1$.
With $x=\log(1/\mu)$ and $\mu\le L\le\mu+\mu^2$, I get $a=x-\tfrac12\log(1+x)-\log4+O(\mu)$ and $b_0=\mu(1+O(1/x+\mu))$ uniformly.
For $n=\lceil a/b_0\rceil$ the strict inequality $(n-1)b_0<a$ covers the integer endpoint as well.
The large observation forces more than $n$ nonzero terms.
Each of the first $n$ is nonintegral and costs at least $a-(k-1)b_0$ in log denominator since its reduced numerator has modulus at least one.
Their sum is at least $na/2\ge a^2/(2b_0)$.
The errors depend only on $\mu$ once the large observation occurs and $\mathcal A(V)\le\mu^2$.
Failure of thresholds at fixed $P,c$ would give violating lists with $N\ge l$ and $V\le1+1/l$ for arbitrarily large $l$, contrary to this sequence argument.

### Limits and recurrence windows

At $k=d-N$ the term $D_da_0$ survives.
For $d-N<k<0$ every index lies in the zero interval, and at $k=0,1$ the results are $1,D_1+c$.
In (8) the factor is $D(\zeta^{-1})$ and each original root contributes zero.
The Poisson mixture at $\bar y$ dominates $\sigma_N$ because the added nodes are disjoint from the nontorsion roots.
Its mass tends to one and its fixed positive moments tend to zero by conjugating the moments with absolute weights and discarding the exponentially small exterior contribution at fixed orders.
The squared geometric sum in (10) gives the Fejér kernel of mass one and the stated bound away from its center, hence uniform approximation of continuous functions.
This proves (9) for fixed nonnegative tests.

For each fixed finite set of indices, (8) is eventually defined on the entire set.
The oscillatory factor $z^{-N}$ has modulus one, so taking the limit against $T$ uses (9) with $|DT|$ and gives (11).
Testing with $\bar h_k$ on a finite initial segment bounds its squared sum by $\|D\|_2$ times the square root of that sum.
For finite support the translated nonnegative kernels converge against both $H$ and $|D|$, giving (12) even at a zero of $D$.
If $D$ divided $H$, continuity would bound the polynomial quotient by one everywhere on the circle.
Its first two coefficients would give squared norm at least $1+|c|^2$, a contradiction.

Failure of a common window in (3) permits simultaneous choices with all denominators at indices $N+2,\ldots,N+l$ bounded by $Q$, $N\ge l$ and $V-1\le1/l$.
For each fixed $k$, the convolution then eventually lies in the same lattice of spacing $1/(q\operatorname{lcm}(1,\ldots,Q))$, where $q=\operatorname{den}(c)$.
The square bound forces finite support of the limit in this lattice.
At one neutral root (12) now forces rational divisibility by the irreducible $D$, which contradicts the quotient test.

For (4), a converging subsequence of the first $K+1$ coefficients has all higher fixed limiting coefficients zero by $L_N\to\infty$.
Divisibility is closed in this fixed degree range by taking remainders, so $D\nmid H_N$ eventually.
For $\sqrt{R_N}\le m\le R_N$ the frequencies $|k|\le m-1$ stay strictly above $d-N$ and at most $L_N$.
Eventually $m>K$, and the coefficient at $z^{-k}$ for $0\le k\le K$ is $(1-k/m)\lambda^k$.
Replacing the triangular factors by one in the dyadic sum costs $O_{P,K}(R_N^{-1/2})$ by (8).
For $u=|z-\lambda|>0$ the sum of $\min(mu,4/(mu))$ is bounded independently of both endpoints by geometric summation about $mu=1$.
At $u=0$ the product with $|D|$ vanishes.
Off any fixed arc about the root the sum tends uniformly to zero, and (9) bounds the limiting upper mass of the arc by testing a fixed continuous majorant before shrinking the arc.
This justifies the moving tests in (13) and gives $o(1/\log R_N)$ at each neutral root since there are $(\log R_N)/(2\log 2)+O(1)$ scales.

The cleared block through $N+K$ suffices for $B_NH_N$ since earlier needed observations vanish.
The multiplication determinant in the integral power basis is a nonzero integer by irreducibility and separability.
All $d-s$ remaining evaluations of $H_N$ are bounded at fixed $K$, giving $1\le B_N^d\,o((\log R_N)^{-s})$.
This works for arbitrarily slow growth of $L_N$ and also when it exceeds $N$.
The coefficient error and nonneutral evaluations depend on $K$, so the argument gives no uniform estimate for an unbounded starting window.

### The target, the grid and rational recovery

Reflecting an exterior root multiplies the modulus of its factor on the circle by $|x|^{-1}$ and changes the linear coefficient by $x-1/\bar x$.
Thus $A_*$ has linear coefficient $D_1+C$ and modulus $e^{-\mu}|D|$ there.
The strict bound $\|g\|_\infty<E$ follows from $(E^2-1)(1-t^2)>0$ after clearing the denominator.
At $c=C$ the function is constant one and truncation through order one still gives the prescribed derivative.
Uniform truncation preserves the margin, and cancellation of all neutral factors gives a continuous quotient with norm strictly below one.
For $s=0$ the positive minimum of $|D|$ allows the fixed rounding of $H$ with at least half the margin left for any prime.
The geometric Poisson series has lower bound $(1-\|f\|_\infty)/(1+\|f\|_\infty)$.
Truncation can thus fix $m$ independently of $p$.
Expanding each pole off the circle in the appropriate direction gives an exponentially summable Laurent series, a property preserved under multiplication.
Conjugate pairing and finite rounding in $\mathbb Z[1/p]$ therefore leave a positive minimum in (15).

The $s+1$ candidate grid sizes suffice because two exclusions by the same root would give $|1-\lambda^i|<2\kappa_P$ for some $1\le i\le s$.
Factoring the difference of the $M$th powers gives the separation $\kappa_P/M$.
The variation error is bounded by twice the mean in (17).
For the positive comparison weights each fixed Laurent approximation moves the nonconstant harmonics to $\pm\ell N+O(1)$, away from multiples of $M$ even after any fixed shift.
Taking the approximation error to zero proves the required fixed moment limits, including mass one.
The fixed Vandermonde inverse corrects orders zero through $d-1$ with $o(1)$ total added variation.

Reciprocity gives $D(1/z)=z^{-d}D(z)$, so the conjugate first harmonic contributes $z^{d-N}F_N(1/z)$ in (18).
A grid average selects a sum of coefficients in one residue class with no remaining factor $1/M$.
All are cleared by $B_N$ since $e_N\ge e_{\rm grid}$.
As $D_0=1$, induction from the corrected block clears every moment.
For $d\le n\le N+\lfloor N/2\rfloor$ each exponent differs from $n$ by at most $(m+5/2)N<M$ eventually.
The reflected term is negative in degree and the higher harmonics miss the interval.
At $n=d$ the term $D_da_0$ accounts for the entire right side, and induction gives the prescribed zeros up to $N-1$.
At $n=N+k$ the coefficient $[z^k]F_N$ is exactly $h_{N,k}$ for $0\le k\le\lfloor N/2\rfloor$, giving both remaining observations.

All $M+d$ nodes are distinct and the first $M+d$ moments are rational.
The full Vandermonde inverse places the weights in the splitting field, and uniqueness gives equivariance.
The growth argument forces at least one exterior weight to be nonzero eventually.
Transitivity on the roots of $P$ then proves nonvanishing at every original root.

### Simultaneous returns and the common denominator

For $s=0$ the rounded polynomial itself has zero approximation error relative to the chosen $f$.
For $s>0$ the chosen $B_N$ is at least $4^r$ and the Laurent approximation of order $l=O_{P,c}(r+1)$ costs $O_{P,c}((r+1)4^{-r})$ including rounding.
The $Q_i^s+1$ multiples of the angle vector for $\lambda^{K_0}$ give a positive difference at most $Q_i^s$ by partition into half-open boxes.
Multiplying this index by $K_0$ gives the asserted return at all neutral roots even with dependent angles or repeated returns.
The first possible exponent of $(1-U_N)DT$ is at least $K_0-l=2$.
Thus $F_N$ is an ordinary polynomial with its first two coefficients exact and a single clearing factor $B_N$.
The bound $t_{i+1}\le t_i/2$ gives $r=O(1+\log\log N)$ and $\sum k_i\le rK_0\lceil\log N\rceil^s=o(N)$.

For a simple neutral zero, a dyadic shell beginning at distance $v\ge\kappa_P/M$ has $O(1+Mv)$ grid points and contributes $O_P(1)$ to the mean reciprocal distance.
The first return interval starts at $\kappa_P/M$ and ends at $\tau_1$ since $K_0Q_1^{s+1}=o(N)$.
Its logarithmic length is $O_{P,c}(t_1)$.
Each successive interval has logarithmic length $(s+1)\log(Q_{i-1}/Q_i)=O_P(t_i)$.
On each interval the corresponding factor costs at most $(2\pi+1)/Q_i$ and the others at most $2^{r-1}$ together.
The part above $\tau_r$ costs $O_{P,c}(2^r(1+\log(r+1)))$ since $2\le t_r<e^2$.
Summing over intervals and the fixed set of roots gives (20).
In the error identity the first term thus costs $O_{P,c}(2^r(r+1)/B_N)$ in mean and the second costs $O_{P,c}((1+2^r)(r+1)4^{-r})$.
Both vanish even across changes of $r$, since $r\to\infty$.
The count $r+1=\log^*N$ eventually gives the nondecreasing choice $e_N=O_{P,c,p}(1+\log^*N)$.

### Lattice rounding, support and sharpness

For (6) the real evaluation map in degrees $2,\ldots,d+1$ is invertible because removing $z^2$ leaves degree below $d$ and all nodes are nonzero.
Scaling a conjugate pair scales two real coordinates, giving covolume $L^s|\det V_0|$ for $L=\log N$.
For a nonzero integer vector the multiplication determinant gives a product of absolute values at least one before scaling, since the reduced polynomial cannot share any root with $D$.
Each scaled modulus is bounded by the Euclidean norm, counting a conjugate pair twice in the product.
Thus every nonzero scaled vector has length at least $L^{s/d}$.
The Euclidean ball contains the cube of side $2/\sqrt d$, giving the product bound $d^{d/2}L^s|\det V_0|$ from Hen02.
Division by the lower bound for the first $d-1$ minima leaves $d$ independent vectors of length $O_P(L^{s/d})$.
Rounding coordinates in their real basis suffices since every integer combination lies in the lattice.

The minus sign in $B_NS_L(V_0b-v(E_0))$ compensates for the already rounded higher terms.
Dividing the distance bound by $B_N$ gives scaled evaluation error $O_P(L^{s/d}/B_N)$.
Undoing the scaling and applying the fixed inverse with $v(E_0)=O_{P,c}(1/B_N)$ bounds each coefficient error by $O_{P,c}(L^{s/d}/B_N)$.
At neutral roots the value bound gains $1/L$.
Fixed degree gives the stated Lipschitz bound around each such root, and the reciprocal distance mean is $O_P(1+\log M)$.
Since $\log M=L+O_{P,c}(1)$, the resulting error is $O_{P,c}(1/\omega_0(N))$.
The tail infimum tends monotonically to infinity even for oscillating $\omega$.
Eventually $\omega_0(N)L^{s/d}>q p^{e_{\rm grid}}$, so minimality of the integer exponent gives $B_N<p\,\omega_0(N)L^{s/d}\le p\,\omega(N)L^{s/d}$ even when $p$ divides $q$.
The degree bound gives the exact recurrence for $K<k\le\lfloor N/2\rfloor$ by (19).

I also checked possible zeros of the grid weights in the explicit constructions.
The proof of nonvanishing in the grid section explicitly concerns the original roots of $P$.
Here $\|F_N-H\|_\infty=o(1)$ on the circle by fixed rounding with $F_N=H$ for $s=0$, by the coefficient estimates for (6), and for (5) with $s>0$ by

$$
 \|F_N-H\|_\infty\le 2^r\|H_0-H\|_\infty+(1+2^r)\|D\|_\infty\|T-f\|_\infty.
$$

The monic minimal polynomial of a grid point divides $X^M-1$ over the integers and is coprime to $D$.
The same multiplication determinant gives a nonzero integer for the product of $D$ over its conjugates, so each orbit contains a point with $|D(z)|\ge1$.
At such a point $W_N$ differs from $W$ by $o(1)$ uniformly, so the weight is positive there eventually.
Equivariance therefore excludes a zero weight at any member of the orbit.
This additional support check gives no sign condition at the other embeddings.

For (6) one has $\log R_N\sim\log N$.
Applying (4) to the least clearing integer and using (6) proves sharpness up to the prescribed divergent factor.
The degree used in (5) for $s>0$ need only be $o(N)$ and supplies no fixed starting window.
The sum in (2) counts occurrences, and (5) restricts all denominator primes to those dividing $q$ and the single chosen $p$.
Superadditivity of $\sinh$ on nonnegative arguments gives $|C|\le2\sinh\mu$, so the stated sign and strict floor choice place $c$ inside the disk even at zero center.
The resulting $q$ depends on $P$.

### Source evidence and scope

I found the recorded source evidence sufficient at the interfaces below.
I used the local passage inspections and did not reopen the original publications or independently audit their proofs.
I accepted the centered Jensen formula including circle zeros, Tonelli for nonnegative functions, the characteristic zero splitting-field orbit statement and the successive minima bound at their recorded scopes.
The local arguments establish the coefficient estimate, Poisson moments, Fejér approximation and determinant identity with the cited attributions.
I checked the current phase and boundary calculations directly without assuming identity with older review digests.
For the closing comparison, the coefficient bound $2\binom ji$ gives attainment under the ceiling $\log 2$ and strict drops exclude lower-degree positive factors by additivity.
The recorded Smyth threshold applies to those monic irreducible minimizers once $e^\mu<\theta_0$.
This yields a sequence of reciprocal records if the unrestricted gap fails.
The reduction supplies no neutral-root assumption.
The denominator constructions require the strict interior hypothesis and allow signed grid weights and complex weights on the original roots.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1039_v12.md#origin) | I checked the roles of the two earlier comparisons and the scope of the new estimates. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v12.md#statement) | I checked the normalization, allowed nodes, rationality, quantifier order and all assertions (1)–(6). |
| [Finding](#finding) | [Exterior contributions](../../claims/Yin_C_G1039_v12.md#growth) | I checked the two Vandermonde bounds, variation error and fixed block before twice the prescribed index. |
| [Finding](#finding) | [Individual costs](../../claims/Yin_C_G1039_v12.md#count) | I checked (7), the zero node, the phase estimate, the coefficient recursion and both leading constants in (2). |
| [Finding](#finding) | [Limiting convolution](../../claims/Yin_C_G1039_v12.md#limit) | I checked the lower endpoint, domination, diagonal limit, square bound and polynomial quotient test in (8)–(12). |
| [Finding](#finding) | [Windows](../../claims/Yin_C_G1039_v12.md#window) | I checked (3) by discreteness and (4) by dyadic tests with varying endpoints, decay in (14) and the multiplication determinant. |
| [Finding](#finding) | [Strict target](../../claims/Yin_C_G1039_v12.md#target) | I checked reflection, truncation, fixed rounding, Laurent approximation and the positive margin in (15). |
| [Finding](#finding) | [Grid recovery](../../claims/Yin_C_G1039_v12.md#grid) | I checked (16)–(19), variation, all moments, support and the splitting-field action. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G1039_v12.md#returns) | I checked the constant exponent case, simultaneous boxes, clearing factor, initial terms and degree. |
| [Finding](#finding) | [Grid means](../../claims/Yin_C_G1039_v12.md#scales) | I checked (20), every distance range, changes of the logarithm count and convergence in (5). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G1039_v12.md#rounding) | I checked the scaled lattice, inhomogeneous approximation, value errors, grid mean and sharpness in (6). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1039_v12.md#limits) | I checked the record comparison, prime support, dependence on the input and the recurrence restriction. |
| [Finding](#finding) | [C1039 v8 series](../../claims/Yin_C_G1039_v8.md#series) | I used the generating germ and its first difference for the occupied list. |
| [Finding](#finding) | [C1039 v8 phase](../../claims/Yin_C_G1039_v8.md#phase) | I checked the determinant (8) and averaged estimate (9) including a singular diagonal. |
| [Finding](#finding) | [C1039 v8 normalization](../../claims/Yin_C_G1039_v8.md#coefficients) | I used the common exponential with both constants equal to one before division. |
| [Finding](#finding) | [C1039 v8 decision](../../claims/Yin_C_G1039_v8.md#decision-first-term-and-first-departure) | I checked the adopted phase and disk arguments and the clarified integration locator. |
| [Finding](#finding) | [C1039 v10 exterior bound](../../claims/Yin_C_G1039_v10.md#necessary) | I checked the fixed backward matrix for the scaled exterior weights. |
| [Finding](#finding) | [C1039 v10 disk](../../claims/Yin_C_G1039_v10.md#disk) | I checked the rational function rescaled by the exponential of the measure. |
| [Finding](#finding) | [C1039 v10 center](../../claims/Yin_C_G1039_v10.md#rational) | I checked the constant case in the adopted clarification. |
| [Finding](#finding) | [C1039 v10 criterion](../../claims/Yin_C_G1039_v10.md#criterion) | I checked the sign, the real extent of the disk and the scope of the one-denominator question. |
| [Finding](#finding) | [C1039 v10 decision](../../claims/Yin_C_G1039_v10.md#decision-attainable-disk-and-denominator-criterion) | I checked the selection and scope of the center clarification. |
| [Finding](#finding) | [C917 v80](../../claims/Yin_C_G0917_v80.md#determinant) | I used the square Vandermonde identity on distinct nodes in both directions. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#slice) | I checked the common analytic denominator and the modulus bound for every Taylor coefficient of positive order. |
| [Finding](#finding) | [C917 v224](../../claims/Yin_C_G0917_v224.md#kernel) | I used the Poisson probability at the conjugate node and the boundary point mass. |
| [Finding](#finding) | [C904 v148](../../claims/Yin_C_G0904_v148.md#dispersion) | I checked the simultaneous box argument at the angles multiplied by the prescribed spacing. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked only the strict record reduction through irreducibility and reciprocity. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient after removing monomials. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [ABS17](../literature/ABS17/readme.md#edition) | I checked the attribution of Wiener’s estimate in the journal edition, §2, (2.11), p. 159. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the recorded disk kernel and harmonic reproduction on pp. 12–15. |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I checked the unit mass and continuous approximation in Exercise 26 of 6 April 2009. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention recorded for arXiv v1, §2. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used the Kea Books edition, Chapter 3, Theorem 3.10 and Remark 3.14, pp. 44–46, for conjugate orbits. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | I used Theorem 1.3, p. 2 of math/0204158v1, for the full rank lattice and Euclidean ball. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | I used Theorem 1.7.15, pp. 200–201 of the preliminary edition, for both orders in the v8 phase integral. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product argument in Lemma III.6.11 for monic integral factors. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope for the published 1971 edition, pp. 169–175. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on p. 169 for the degree records. |
| [Finding](#finding) | [C934 v9](../../claims/Yin_C_G0934_v9.md#plane) | I checked the exterior norm argument used in the phase comparison. |
| [Finding](#finding) | [C904 v288](../../claims/Yin_C_G0904_v288.md#phase) | I compared the unitary case with the additional singular value cost in v8. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked the boundary logarithm and the Poisson majorization in the common normalization. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#gap) | I checked the averaging in the power variable for each index. |
| [Finding](#finding) | [R3470](Yin_R_G3470_v1.md#finding) | I compared the phase interchange and boundary series checks for v8. |
| [Finding](#finding) | [R3471](Yin_R_G3471_v1.md#finding) | I checked the scope of the earlier locator issue and the separate Tonelli argument. |
| [Finding](#finding) | [R3476](Yin_R_G3476_v1.md#finding) | I compared the fixed exterior matrix and disk normalization for v10. |
| [Finding](#finding) | [R3477](Yin_R_G3477_v1.md#finding) | I checked the constant case identified at the disk center. |
| [Finding](#finding) | [R2218](Yin_R_G2218_v1.md#finding) | I checked the scope of the earlier digest qualification on the boundary argument. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | I checked which circle calculation was inspected despite the earlier digest difference. |
