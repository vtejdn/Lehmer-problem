---
author: Yin
---

# Independent review of integral coefficient blocks and simultaneous monomial inequalities

## Finding

I find the statement and full argument of [C1038 v3](../../claims/Yin_C_G1038_v3.md#statement) valid at the stated intermediate scope.
For fixed $\mu,p,\xi$ the degree threshold works for every allowed modulus and prescribed reciprocal reduction.
For each such choice a single polynomial satisfies (1) through (3) for all the indicated integer parameters.
Its primitive integer measure is $d^9\log p+\sigma$.
The construction leaves the question about small positive measures of integer polynomials open.

I conducted this isolated review for Sheng Yin at 2027-01-01T19:22 UTC as a separate agent with no role in proof development.
I checked the entire working file `mathematics/claims/Yin_C_G1038_v3.md` with SHA-256 `CF389A0D36CD46D038A911E3B17505272C77931FDAD13FF74816A6D4EEC1CFD8`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories and prior findings withheld.
I then checked the relevant input decisions, review scopes and local source inspections.
I received no development discussion or author defense.
This finding makes no Task decision.

### Prescribing the coefficients

The coefficient of $X^{2b-i}$ in $X^bF(X+X^{-1})$ contains the coefficient of $Z^{b-i}$ with multiplier one and otherwise involves only higher coefficients of $F$.
Reciprocity determines the lower half, so the procedure works over a composite residue ring and preserves a prefix in either direction.
The central binomial lower bound at $8x$ and the dyadic upper bound at $x$ leave at least $(4\log 2-o(1))x$ of prime logarithmic weight.
At $x=\log^2 d$ this gives more than the $O_p(\log d)$ forbidden primes plus four.
The four selected primes have product $O(\log^8 d)$, so $m_1\le d^{\xi/16}$ eventually, including when $m_0=1$.

For degree $k\ge2$ the union of the first $k-1$ Frobenius fixed sets in the field of size $q^k$ has size at most $\sum_{i<k,\ i\ge1}q^i<q^k$.
Thus every required long factor and the quadratic exist.
The third specification leaves odd lengths $b-2$ or $1,b-3$ beside the quadratic.
At the fourth prime the two branch traces are excluded and the counts $(q-3)/2$ and $(q-1)/2$ supply both types of linear factor.
The remaining degree is $b-1$ for even $b$ and $b-2$ for odd $b$.
For an element of this odd degree $h$, its degree over its trace field divides $h$ and is at most two.
The trace therefore has degree $h$ and the associated quadratic splits over the field of size $q^h$.

In (4) the weight of $T_{kh}$ in the transformed sum for $kh\le R$ is $h^{-1}\sum_{l\mid h}\mu_{\rm M}(l)$.
Newton's identity (5) leaves an arithmetic progression of step $im_1$ for $s_i$ once the earlier terms are fixed.
The rounding error bound is independent of the size of the real power sum.
Each changed multiple $kj$ contributes at most $km_1/2$ to the error at $k$, giving at most $Km_1/2$ in total.
This proves compatibility of the trace targets with all local choices.
Since $R^{2\epsilon}\le d^{\xi/200}$ and $Km_1/L\le d^{-\xi/16}$, (6) follows even with the logarithmic factor and $RC_d=o(1)$.

### Means and fluctuations before correction

The fixed instructions of v1 have sufficient diagonal mass because $8/\eta$ can exceed $2Q^2 BQ^\eta$.
The weighted truncation error can be taken below $\delta/8$ by boundedness of the profiles and convergence on each finite set.
At $P_0$ the available prime count dominates any fixed multiple of $H_0$.
Each prime pair contributes zero to the linear sum in (7) and $2\lambda/H_0$ to its scaled square sum.
The sign multipliers have squared sum $O(P_0/d)$, so pairing the signs bounds the twenty-fourth moment of their signed sum by $O(d^{-4})$.
The threshold $d^{-1/24}$ on $d^2$ points costs $O(d^{-1})$ in probability and the $O(d)$ derivative suffices between points.

For $M<P_0$ an unmatched large prime survives reduction of the ratio.
A common prime gives exactly the prescribed terms, and the low part costs $O(dC_d^2\log(2R))=o(1)$.
For $M\ge P_0$ any contributing $M$ contains the unique large prime of an assigned frequency and that prime occurs at most twice.
The resulting $O(\log^2 d)$ scaled quadratic error and $O(\sqrt d\log d)$ scaled linear error are negligible at their respective powers $3/4$ and $17/20$.
Below $P_0$ the absolute high frequency sum in (8) costs $O(H_0d^{-1/2}\log d/P_0)$.
The cancellation without absolute values is exact.

In the mean of $Z_{rs}$ the real contributions have leading coefficient $(2n(r+s)+2M)/d=g_d(r,s)$ multiplying $\mu$.
The four signs on different circle labels give twice the kernel of v1 and the independent product contributes $-4n^2T_{rs}/d$.
For the subtracted copies in one interval, a nonzero combined multiplier gives small distance probability $O(u)$ on average.
For $M<n$ this follows from $\min(1,un/M)(u+M/n)\ll u$, and for $M\ge n$ the multiplied density is bounded.
At equal powers the rescaled conditional densities converge uniformly to one, so the limiting mean log distance between the two rescaled coordinates is $2\int_0^1(1-t)\log t\,dt=-3/2$.
The chord scale $\pi k/n$ and subtraction therefore give $\log n-\log k+3/2-\log\pi$ up to $o(1)$ at fixed $k$.
The global remainder $O_\mu(1+\log M)$ suffices for the weighted limit.

After double centering, a surviving fourth moment term has at most four labels, and fixing one ordered factor leaves $O(n^2)$ choices.
The sum of the individual fourth moments is $O(n^2)$ by the bounded average product density, giving $O(n^4)$ for the fourth moment of the sum before normalization.
Continuous lower truncation gives vanishing average second moment at fixed powers by the integrable squared logarithm and shrinking intervals.
Only identical or reversed pairs contribute to the variance.
For the independent projections (8) gives $n\|J_{rs}\|_\infty^2=o(1)$ at fixed powers and the fourth moment bounds $O(1)$ and $O(\log^4 d)$ after normalization.
The omitted conditional means cost $O(\log n)$ per label before division.
Thus the pair probabilities sum against $M^{-2}$ below $P_0$ with convergence at each fixed pair, and the upper tail costs $O_\delta(\log^4 d/P_0)$.
The two $\delta/8$ allowances leave room for the uniform remainders in the claimed $\delta/2$.

For the single sum, the near intervals have bounded centered moments after subtracting $\log(k/n)$ for $k<n$.
The other intervals cost $O(k\sum_{l\ge2}l^{-2})$ in the variance and fourth moment sums, and the bounded average density handles $k\ge n$.
The fourth moment of the centered sum is $O(k^2)$, giving a summable $k^{-6/5}$ probability bound at a sufficiently large multiple of $k^{4/5}$.
This proves the probability used in (9).
The centered cosine tail in (10) is exponentially small in $\log^2 d$, sufficient for all $d^{1000}$ frequencies.

### Solving the exact equations

The expectation in component $m$ multiplied by $m$ equals $(d-2)c_m$.
Adding the real pair gives $s_m$, so solving (11) imposes all the desired coefficients by the same triangular identities.
The derivative bound for each $f_m$ gives $\mathbb E\|E\|^2=O(K/d)$ by independence.
The reserved points are separated by order $d/K$ strata and their original vector is $O(\sqrt K/d)$ from $y$.
The sine matrix has squared singular values $8\pi^2(K+1)$ by summing the products over one full period and halving.
The bound $\sup_t\|f''(t)\|=O(K^{3/2})$ gives (12) in the Frobenius norm and hence in operator norm.
Consequently replacing the original reserved vector by $y$ costs $O(K/d)$ in the equations.

If any point of a rectangle of two free strata admits $\mathcal E$, the entire rectangle adds at most $O(\sqrt K/d)$ to the initial residual bound.
Multiplication by the inverse derivative at $y$ therefore gives displacement $O(d^{-1/2})$ uniformly.
On a ball of a sufficiently large fixed multiple of this radius the iteration has derivative $O(K/\sqrt d)=o(1)$.
It maps the ball strictly inside itself, with an invertible derivative of $\Psi$ throughout and inverse norm $O(K^{-1/2})$.
Uniqueness there and differentiation of (11) give a single smooth branch on the rectangle.
The radius is $o(1/K)$, keeping the reserved coordinates in the open half circle and mutually distinct.

### Curvature and simultaneous separation

If $v_I=0$, a free coordinate with nonzero coefficient gives the $O(d\lambda)$ bound directly by the original density.
For $v_I\ne0$, orthogonality in $G'$ bounds $\|w_*\|$ by a constant times $B_*$, while $\|D\Psi\|=O(\sqrt K)$ gives $B_*\gg K^{-1/2}$.
Cauchy–Schwarz on the differentiated cosine series gives $\|G''\|_\infty\ll K^{3/2}B_*$.
A maximum of $|G'|$ on the half circle has two consecutive free strata within $O(1/d)$, even at a boundary or inside a reserved interval.
At most one of any fixed number of consecutive strata is reserved for sufficiently large $d$.
The relative oscillation bound $O(K^{3/2}/d)=o(1)$ works for their actual unequal lengths.

Fix one possible pair and all other original samples.
On any slice of constant $u+v'$ containing a point where this pair works, the branch exists throughout by the rectangle estimate.
Differentiating in direction $(1,-1)$ gives $D\Psi\,\dot z=f'(v')-f'(u)$.
Adjacency gives $\|\dot z\|\ll K/d$ and hence $\|z-z_0\|\ll K/d^2$ along the slice.
Subtracting the two transposed systems gives
$$
\|w_*-w_{*,0}\|\ll K^{-1/2}K^{3/2}(K/d^2)\|w_{*,0}\|.
$$
Thus the change in $G'$ is $O(K^{7/2}B_{*,0}/d^2)=o(B_{*,0})$, independently of the size of the coefficients.
Differentiating the constraint twice before multiplying by the current $w_*^{\mathsf T}$ gives exactly (16).
The free linear terms of $V$ have zero second derivative and this operation introduces no derivative of $w_*$.
Both free terms in (16) have the same sign and the final sum has magnitude at most $O(B_{*,0}K^2/d^2)$.
This proves the curvature bound on the full slice, including points outside $\mathcal E$.

With curvature at least $\beta$ in magnitude and fixed sign, cutting at $|\dot V|=\sqrt{\beta\lambda}$ bounds the length for each integer by $O(\sqrt{\lambda/\beta})$.
There are $O(dA)$ integers, the sum coordinate ranges over $O(1/d)$ with unit Jacobian, and the original joint density is $O(d^2)$.
Taking the union over $O(d)$ possible pairs accommodates their dependence on the sample.
Summing at $\lambda=(dA)^{-10r}$ gives $O(K^{1/4}d^{-1}\sum_{A\ge1}A^{-3})=o(1)$.
The original list needs only the one-coordinate estimate.
The events in (9) and the correction step leave mass at least $3/4+7/8-1=5/8$ before the vanishing losses.

### Stability and inversion

For fixed old or new reserved $t$, the truncation in the candidate agrees with the sampled terms by (13).
For each $t$ the sample sum approximates the integral against the full original average law by a deterministic variation bound.
It requires no independence of a corrected $t$ from the unreserved samples.
The truncation tail is exponentially small in the cutoff by the bounded multiplied density.
Summing oscillations over the original intervals and charging the omitted intervals separately bounds the normalized error per reserved point by $O((\min(1,M/d)+K/d)\log(2dM))$ plus the tail.
After division by $M^{3/4}$ the total error, including the integrals and the terms with two reserved labels, is
$$
O\big((Kd^{-3/4}+K^2/d+K/\sqrt d)\log d\big)=o(1).
$$
Here the supremum for the first term follows by splitting at $M=d$, and removing the real moduli leaves bounded logarithms.

For $j\le R$ the divisor transform of $T$ is $Lj^\epsilon$ and $(Km_1+K\log(2dR))/L=o(1)$.
The term $\tau(j)j^{17/20}$ is $o(\varphi(j))$ as $j$ grows, and the bounded orders are covered by $L$.
For $j>R$ the worst truncated profile relative to $\varphi(j)$ costs $O(LR^{-1+4\epsilon})=o(1)$, with $\log d\ll_\xi\log(2j)$ for the remaining errors.
This yields (18) since the simple preimages of primitive roots have total degree $r\varphi(j)$.

In the pair inversion the error is at most $\delta\tau(j)(Mj)^{3/4}$.
One factor $1-q^{-\eta}\le\eta\log q$ controls the mixed correction for $j>1$ and two such factors control the diagonal correction when two primes divide $j$.
At $j=q^h$ the diagonal loss $\log q$ is affordable except for finitely many $(k,j)$ at fixed $\mu$, where the combined term tends to $7\log q$.
At $j=1$ the diagonal uses boundedness above of $\log k-\mu k/2$, and the mixed bonus for $M\le Q$ is at least $B/2$.
For $M>Q$ the linear margin covers $\log M$.
The removed logarithms have multipliers $r+s$ and $|r-s|$, omitting zero at equality.
Their transformed main term divided by $d$ is $2M\mu\varphi(j)/d$ and their remaining cost is $O((1+L)M\varphi(j)/d)$.
This proves (19) with room for transfer.
Adding back the positive single products gives the full primitive comparisons and summing over divisors gives strict increase under proper common powers.

### Rational realization and signed action

In (13) the product and quotient of distinct points give a trace gap at least $d^{-40}$, and the square of a single point bounds its distances to both branch points.
Together with $2\cosh\mu>2$ this suffices for $d^{-60}$.
The exact integral prefix of $F_0$ already has the required residues.
For every remaining coefficient the numerator has step $pm_1$ by coprimality, so the approximation preserves every local condition.
The sign test works since $p^{-d^9}b m_1 5^b=o(e^{-d^7}d^{-61(b-1)})$.
The $b$ disjoint intervals exhaust the degree and the inverse trace derivative costs at most $O_\mu(d^{30})$, giving the stated $e^{-d^6}$ perturbation.

I accept the residue surjectivity of The26b, Stacks tags 09EC and 09ED, at the recorded scope for the finite Galois splitting field over $\mathbb Q$ and the discrete valuation ring $\mathbb Z_{(q_i)}$.
The residue extensions are finite separable and squarefreeness identifies every lifted root by its reduction.
On pairs the first two primes give transitivity and a transitive point stabilizer on the complement.
Raising the third Frobenius to an odd common multiple of the other cycle lengths isolates a transposition on pairs.
Double transitivity gives every transposition.
At the fourth prime the odd power $h$ fixes both members above each long trace and the optional split linear trace, while swapping the nonsplit pair.
Conjugation supplies all individual inversions, so the kernel and projection give the entire signed group.
Transitivity implies irreducibility and excludes torsion roots.
Dividing by a single inverted image excludes torsion monomials and hence collisions under a common positive power, preserving degree $d$.

The reduction $p^JP\equiv X^b$ makes the central numerator a unit at $p$.
The leading coefficient $p^J$ then gives primitivity, and every root of unity is a unit at every place over $p$, yielding valuation $-J$ for $P(\zeta)$.

### Uniform monomial bounds and sources

Changing $K$ angles costs at most $2K$ in each cosine sum.
Independent signs bound the imaginary parts with the same exponential tail, and the mesh costs $O(d^{1001}e^{-d^6})$ in (20).
For $A\le e^{d^4}$ the bound $\log(2\pi r A e^{-d^6}(dA)^{10r})\le -d^6+O(d^5)$ gives the first separation estimate of C984 v4.

For larger $A$ the principal logarithms with the even multiple of $\log(-1)$ subtracted give a nonzero form with imaginary part in $[-\pi,\pi]$.
I accept Wus02, Section 5, printed pages 5–6, at the inspected statement and modified height scope.
All arguments differ from zero and one, including the allowed $-1$.
There are at most $b$ arguments and their field degree $D$ is at most $d!$.
Smy08 v2 gives absolute height $(J\log p+\sigma)/d$ for each root, including the primitive leading coefficient.
The modified argument heights are $O_p(d^8)$ and the primitive coefficient height costs $O(\log(dA))$ since the correcting coefficient is $O(dA)$.
The logarithm of the product of the theorem constant and all modified argument heights is $O_p(d\log D+d\log d)=O_p(d^2\log d)$.
The chord bound $|1-e^{i\theta}|\ge2|\theta|/\pi$ on this interval therefore leaves the factor $\exp(d^3)$ available in the second separation bound.

In C984 v4 set $s=\mu$, write $N$ for support size and $Q'=j\|v\|_\infty$.
For $Q'>d^{40}$ one has $H/\tau(j)\gg_\mu (Q')^{9/10}/d$.
Up to $e^{d^4}$ this dominates $O(d\log(dQ'))$ and beyond it dominates $O(e^{d^3}\log(dQ'))$ uniformly.
For $Q'\le d^{40}$ and $N\ge3$, conditioning on the real position leaves the radius fixed.
For $N\le200\log d$ with the real label at a zero exponent, leaving three occupied labels unassigned gives a normalized cosine product mean $O(d^{-3/2}\log^6 d)$ by subtracting coincidences.
When the real label is occupied in this range, leaving two occupied circle labels gives $O(d^{-1}\log^4 d)$ weighted by $N/b=O(\log d/d)$.
For $N>200\log d$ the first $\lfloor100\log d\rfloor$ occupied circle draws each have conditional mean absolute cosine at most $4/5$ by the doubled frequency bound, giving a product estimate $O(d^{-20})$.
All frequencies needed are at most $2d^{140}$.
The radial cutoff $1-d^{-12}$ leaves a negligible series tail beyond $d^{100}$.
The normalized square of the sum of $\lfloor d^6/4\rfloor$ consecutive powers bounds the exceptional arc probability by $O(d^{-3/2}\log^6 d)$.
There the unregularized logarithm costs $O(N\log d)$ on the circle by separation.
The total relative error is $O_\mu(d^{-1/2}\log^7 d)$ since $\tau(j)/\varphi(j)$ is bounded.

Every embedding of $\mathbb Q(Y)$ has the same number of extensions, even for repeated exponents.
Inversion cancels the extracted second modulus and $4b(b-1)/d=d-2$ converts the two-label mean into $B_j$.
For $Mj\le d^{40}$ the original circle distances at divisors are at least $d^{-820}$ and change by $O(d^{40}e^{-d^6})$.
The real terms after removing the larger modulus have distance at least $1-e^{-\mu/2}$.
Even $d^2j$ such errors give $o(1)$, also covering $W_j(1)$ for $j\le d^{40}$.
The large range follows from the uniform mean, with $M\to\infty$ when $j=1$ there.
Factoring $\Phi_j(X^r)$ restores every single power.
Dividing (2) by $d$ or $d-2$ as appropriate and using $r+s\le2M$ and $\sigma<2\mu$ gives at least $H/16$ in both small supports.

I found the cited source evidence sufficient for these uses.
I used Den09 v1 for normalized Haar measure and the deduction from Hay59, Part I, (1.2), for the root formula with boundary zeros and multiplicities.
I checked the primitive factorization in Bel17 and the ordered product conventions in Smy08 v2 and JT26 v1.
I used the local source inspections without rereading the originals or auditing the proofs behind the accepted statements, including the 1993 logarithmic form theorem.
The earlier reviews below served to check scope after my own findings.
The present proof supplies its own list and its own joint independence by the signed action.
No clustering assumption or general joint independence assertion for integer polynomials enters this conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1038 v3 origin](../../claims/Yin_C_G1038_v3.md#origin) | I checked which features of the two earlier constructions motivate the growing block. |
| [Finding](#finding) | [C1038 v3 statement](../../claims/Yin_C_G1038_v3.md#statement) | I checked all quantifiers, (1) through (3), the asymptotic range, power degrees, valuation and total measure. |
| [Finding](#finding) | [C1038 v3 local](../../claims/Yin_C_G1038_v3.md#local) | I checked the triangular map, available primes, both parities, splitting conditions and simultaneous prescriptions. |
| [Finding](#finding) | [C1038 v3 density](../../claims/Yin_C_G1038_v3.md#density) | I checked (4) through (8), progression errors, positive density and uniform linear and quadratic sums. |
| [Finding](#finding) | [C1038 v3 sampling](../../claims/Yin_C_G1038_v3.md#sampling) | I checked the mean, centered moments, tails and simultaneous events in (9) and (10). |
| [Finding](#finding) | [C1038 v3 correction](../../claims/Yin_C_G1038_v3.md#correction) | I checked the exact equations, derivative estimates, contraction and smoothness across each admissible rectangle. |
| [Finding](#finding) | [C1038 v3 separation](../../claims/Yin_C_G1038_v3.md#separation) | I checked (13) through (16), endpoint choices, slice curvature, conditioning and summation over all vectors. |
| [Finding](#finding) | [C1038 v3 stability](../../claims/Yin_C_G1038_v3.md#stability) | I checked the variation estimate, both order ranges, pair exclusions, inversion margins and common sign choice. |
| [Finding](#finding) | [C1038 v3 mesh](../../claims/Yin_C_G1038_v3.md#mesh) | I checked the fixed prefix, numerator congruences, trace gaps, root perturbation and full signed Galois action. |
| [Finding](#finding) | [C1038 v3 transfer](../../claims/Yin_C_G1038_v3.md#transfer) | I checked both separation regimes, the uniform mean, finite transfer, embedding multiplicities and all product consequences. |
| [Finding](#finding) | [C1038 v3 limits](../../claims/Yin_C_G1038_v3.md#limits) | I checked the diagonal choice of degrees and the denominator obstruction at every root of unity. |
| [Finding](#finding) | [C1038 v1 statement](../../claims/Yin_C_G1038_v1.md#statement) | I checked the definitions of the two products and the precise complete comparisons (1) through (3). |
| [Finding](#finding) | [C1038 v1 plan](../../claims/Yin_C_G1038_v1.md#plan) | I checked (4) and (6), the weighted tolerance and the divisor argument at the changed exponent. |
| [Finding](#finding) | [C1038 v1 inversion](../../claims/Yin_C_G1038_v1.md#inversion) | I checked the parameter choices, prime powers, removed pairs, primitive increments and single power factorization. |
| [Finding](#finding) | [C1038 v1 profiles](../../claims/Yin_C_G1038_v1.md#profiles) | I checked the mass budget and uniform finite approximation at the reduced ratios. |
| [Finding](#finding) | [C1038 v1 density](../../claims/Yin_C_G1038_v1.md#density) | I checked the paired amplitudes, signs and frequency calculation with the changed counts and cutoff. |
| [Finding](#finding) | [C1038 v1 sampling](../../claims/Yin_C_G1038_v1.md#sampling) | I checked the conditional laws and the Fourier formula for the mean of the single sum. |
| [Finding](#finding) | [C1038 v1 linear](../../claims/Yin_C_G1038_v1.md#linear) | I checked the density dependence of (15) and (16). |
| [Finding](#finding) | [C1038 v1 means](../../claims/Yin_C_G1038_v1.md#means) | I checked the product mean, copy subtraction, diagonal constant and weighted remainder in (19) and (20). |
| [Finding](#finding) | [C1038 v1 deviations](../../claims/Yin_C_G1038_v1.md#deviations) | I checked the centered kernel and both projections with the new Fourier bounds. |
| [Finding](#finding) | [C1038 v1 simultaneous](../../claims/Yin_C_G1038_v1.md#simultaneous) | I checked the countable union and the modified upper tail. |
| [Finding](#finding) | [C1036 v9 statement](../../claims/Yin_C_G1036_v9.md#statement) | I checked the total logarithmic normalization including the leading coefficient. |
| [Finding](#finding) | [C1036 v9 average](../../claims/Yin_C_G1036_v9.md#average) | I checked radial domination, logarithmic moments and the zero circle mean. |
| [Finding](#finding) | [C1036 v10 frequencies](../../claims/Yin_C_G1036_v10.md#frequencies) | I checked the prime interval argument at both scales used here. |
| [Finding](#finding) | [C1036 v10 statement](../../claims/Yin_C_G1036_v10.md#statement) | I checked the conventions for ordered distances and the diagonal omission. |
| [Finding](#finding) | [C1036 v10 means](../../claims/Yin_C_G1036_v10.md#means) | I checked the same-interval tail with no exceptional intervals. |
| [Finding](#finding) | [C1036 v10 large](../../claims/Yin_C_G1036_v10.md#large) | I checked the count of surviving terms under conditional centering. |
| [Finding](#finding) | [C1036 v3 primes](../../claims/Yin_C_G1036_v3.md#primes) | I checked the binomial inequalities and the contribution of higher prime powers. |
| [Finding](#finding) | [C984 v4 statement](../../claims/Yin_C_G0984_v4.md#statement) | I checked the hypotheses for the new list and the full support and order ranges of (3). |
| [Finding](#finding) | [C984 v4 large](../../claims/Yin_C_G0984_v4.md#large) | I checked the divisor expansion and domination on both sides of the exponential threshold. |
| [Finding](#finding) | [C984 v4 moments](../../claims/Yin_C_G0984_v4.md#moments) | I checked the conditional sampling and frequency bounds for short and long supports. |
| [Finding](#finding) | [C984 v4 singularity](../../claims/Yin_C_G0984_v4.md#singularity) | I checked radial regularization, the short arc and the relative error after the divisor sum. |
| [Finding](#finding) | [C984 v5 statement](../../claims/Yin_C_G0984_v5.md#statement) | I checked the earlier rational orbit and monomial comparison as context. |
| [Finding](#finding) | [C984 v5 approximation](../../claims/Yin_C_G0984_v5.md#approximation) | I checked existence of finite field factors and the trace interval argument with the new prescriptions. |
| [Finding](#finding) | [C984 v5 group](../../claims/Yin_C_G0984_v5.md#group) | I checked the reduction argument and the consequences of individual inversions. |
| [Finding](#finding) | [C984 v5 separation](../../claims/Yin_C_G0984_v5.md#separation) | I checked both perturbation scales and the logarithmic form with growing dimension. |
| [Finding](#finding) | [C984 v5 norms](../../claims/Yin_C_G0984_v5.md#norms) | I checked equal extension counts, the homogeneous factor and ordered multiplicities. |
| [Finding](#finding) | [C984 v5 transfer](../../claims/Yin_C_G0984_v5.md#transfer) | I checked the divisor formula, finite perturbation and normalization at small support. |
| [Finding](#finding) | [C910 v15 statement](../../claims/Yin_C_G0910_v15.md#statement) | I checked the earlier fixed trace and specialization lengths for comparison only. |
| [Finding](#finding) | [C910 v15 mesh](../../claims/Yin_C_G0910_v15.md#mesh) | I checked the trace variable convention underlying the approximation. |
| [Finding](#finding) | [C910 v15 large](../../claims/Yin_C_G0910_v15.md#large) | I checked the principal angle correction and chord conversion used through C984 v5. |
| [Finding](#finding) | [C910 v13 notation](../../claims/Yin_C_G0910_v13.md#notation) | I checked exact orders and Möbius indexing at nonsingular points. |
| [Finding](#finding) | [C910 v13 identities](../../claims/Yin_C_G0910_v13.md#identities) | I checked the radial series and elementary divisor estimates used in C984 v4. |
| [Finding](#finding) | [C975 v2 integer](../../claims/Yin_C_G0975_v2.md#integer) | I checked only the homogeneous definition specialized at second argument one. |
| [Finding](#finding) | [C147 v225 proof](../../claims/Yin_C_G0147_v225.md#proof) | I checked that the mixed logarithmic bound for powers with indices $i<l$ dominates (9) because $l\ge i+1$. |
| [Finding](#finding) | [The26b U001 the26b-u001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the lifting hypotheses for tags 09EC and 09ED in the splitting field. |
| [Finding](#finding) | [Smy08 U001 smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height from the primitive polynomial in Sections 1 through 4 of v2. |
| [Finding](#finding) | [Wus02 U001 logarithmic-form](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked Section 5, pages 5–6, for admissible arguments, field, heights, nonvanishing and dimension dependence. |
| [Finding](#finding) | [Den09 U001 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention of v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root-formula-scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the one variable root sum and its attribution. |
| [Finding](#finding) | [Hay59 U001 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) on pages 3–4 including zeros on the boundary. |
| [Finding](#finding) | [Bel17 U001 bel17-u001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the exact order factorization and monicity on pages 3 and 6–7. |
| [Finding](#finding) | [Smy08 U003 smy08-discriminant-separation](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the absolute discriminant convention in v2, Section 9. |
| [Finding](#finding) | [JT26 U001 polynomial-conventions](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the absolute resultant product in the v1 Section 2 convention. |
| [Finding](#finding) | [R3418](Yin_R_G3418_v1.md#finding) | I compared the checked v1 mean and concentration scope with the modified sampling estimates. |
| [Finding](#finding) | [R3419](Yin_R_G3419_v1.md#finding) | I checked the v1 inversion scope and the pairwise limit of its integer comparison. |
| [Finding](#finding) | [R2709](Yin_R_G2709_v1.md#finding) | I checked coverage of the abstract monomial estimate under its two assumptions. |
| [Finding](#finding) | [R2710](Yin_R_G2710_v1.md#finding) | I checked the conditions on the former list and the scope of the separation and averaging arguments. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | I checked the earlier attribution and boundary zero calculation. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I checked the monic measure convention for a single exterior root. |
| [Finding](#finding) | [R3412](Yin_R_G3412_v1.md#finding) | I checked the earlier product conventions and the prime interval count. |
| [Finding](#finding) | [R3414](Yin_R_G3414_v1.md#finding) | I checked the binomial estimate and normalization scope. |
