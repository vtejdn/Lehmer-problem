---
author: Yin
---

# Independent review of prescribed coefficients and cyclotomic values in C1038 v2

## Finding

I found no mathematical gap in the [statement](../../claims/Yin_C_G1038_v2.md#statement), its full construction, the simultaneous estimates or the two sharp coefficient thresholds under their stated hypotheses.
The real choice has measure $\mu$ and the rational choice has measure $\nu$ within $d^{-1000}$ of $\mu$.
Clearing its least denominator gives total logarithmic measure $J\log\ell+\nu$.
This finding concerns the intermediate Claim alone and gives no Task verdict.

I completed this review for Sheng Yin at 2027-01-01T19:37 UTC as an isolated agent with no part in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1038_v2.md` with SHA-256 `FC68E2D889F1203F60562881D505E48A4596C1A06BD39C2F7B847C415BBF6578`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then compared the relevant fixed input decisions, selected review passages and local source evidence at the interfaces below.
I received no development dialogue or author defense.
I compared R3404 and R3405 on radial integrability, R3412 and R3414 on distance conventions and prime counts, R3418 and R3419 on the v1 sampling and inversion, and R1663 and R1664 on the earlier trace and orbit arguments.
I checked the changes of scale, distribution, interpolation and arithmetic hypotheses directly.

### Prescriptions and Fourier coefficients

The trace map is injective on the half circle, with one preimage in the full circle at each endpoint and two elsewhere.
For orders above two the paired factorization of $\Phi_j$ gives the monic trace factor by descending integral triangular substitution.
The endpoint factors are $Y-2$ and $Y+2$.
Thus $V$ is integral and evaluation on the simple nodes proves (2) equivalent to (3) for the stated large degrees.
The first $K$ coefficients and the corresponding power sums determine each other by taking the formal logarithm of the reversed monic polynomial.
When $K=0$, adjoining $b_1=0$ is allowed in both constructions and keeps the trace sum available for rounding.

For $0<\rho<1$ the real part of $-\sum_{j\ge1}\rho^j e(jt)/j$ equals $\log|1-\rho e(t)|$ by integrating the geometric series.
The bound in C1036 v9 permits passage to the limit at fixed density, and cosine orthogonality gives both signs and factors in (8).
The linked section of v9 gives the integrable majorant, while the series itself follows from the preceding elementary calculation.
No additional theorem is required for (8).

The low coefficients give the required expectations since $2n=d-2$.
Each multiple $qm$ contributes $\Lambda/N$ to the scaled integral at each prescribed shift.
At power $k$ it contributes $\Lambda k/N$ exactly when $k/\gcd(k,q)$ divides $m$.
Bounding the floor error by $\Lambda\min(k/N,q)\le\Lambda\sqrt{kq/N}$ verifies (9) independently of the size of the fixed block.
Expanding the gcd in totients proves (10).

For each coprime ratio at most two masses reach an index $i$, each at most $BQ^\eta/(Z_\eta i^\eta)$ in the notation of v1.
Thus $A>2Q^2 BQ^\eta$ permits positive remaining masses.
The substitutions $i=kj$ and $t=gj$ give the two sums in v1 (11).
Their tails are bounded by $A+B$ before weighting, so a finite truncation suffices for error $\delta M^{3/4}/8$ by first discarding large $M$ in the weighted norm.
The binomial lower bound at $8P_0$ and dyadic upper bound at $P_0$ leave at least $(4\log 2-o(1))P_0$ in prime logarithmic weight.
The resulting number of primes dominates any fixed multiple of $H$ even after discarding one per residue modulo $q$.

All frequencies assigned to prime pairs are distinct since each has a unique prime factor above the fixed indices.
One pair gives zero in $\sum u_p/p$ and $2\lambda/H$ in $d\sum u_p^2/p$.
Congruence modulo $q$ makes the shift cosines identical at corresponding indices, including the second index with its reversed sign.
For each sign the entire group of at most four terms has multiplier $O(\sqrt{P_0/(dH)})$ in the density and $O(\sqrt{d/(HP_0)})$ in the scaled potential.
Hoeffding's two tails with squared widths summing to four times the squared multiplier sum give both grid probabilities in (12), choosing $\kappa$ small before the potential threshold constant.
The union costs $O(d^{-3})$, the derivative interpolation costs $O(d^{-1})$, and orthogonality gives squared $L^2$ error $O(P_0/d+d^{-2})$.

For small $M$ in (13) an unmatched large prime would survive in the reduced ratio.
For a matched prime the summation index is $pi/k$ on the diagonal or $pj$ at indices $rj,sj$, giving the prescribed weights including the negative mixed sign.
The fixed block costs $O(d^{-1})$ in $dT_{rs}$.
In the complementary range $M>\max(qN,T)$ eventually, so $M\mid pi$ forces $p\mid M$ and allows at most two positions.
The resulting $O(d^{3/8})$ is uniformly $o(M^{3/4})$ there.
Linear cancellation for $k<P_0$ uses $k\mid pi$ exactly when $k\mid i$.
Above this cutoff $d^{11/16}/P_0^{17/20}\to0$.

### Stratification and simultaneous events

The four signs for distinct strata give $2K_{rs}$ in the notation of v1, with product mean $-4T_{rs}$.
After subtracting the independent copies within each stratum one must add the actual same-index terms twice at $r+s$ and twice at $r-s$ when nonzero.
These latter means and the remaining radial means are $o(1)$ after normalization by Cauchy–Schwarz against $w-1$, using zero circle means and uniformly bounded second moments.
The real comparisons give $(2n(r+s)+2M)\mu/d=g_d(r,s)\mu$ up to the residual terms.
This counts both ordered distances in a discriminant and all cross distances in a resultant.

For the copies with $r\pm s\ne0$, multiplication by $M\ge n$ gives bounded density.
For $M<n$ the conditional probability of a distance below $u$ times the necessary location probability for the other point is $O(\min(1,un/M)(u+M/n))=O(u)$ on averaging.
This gives a uniform integrable tail and justifies coalescing the copies after truncation at fixed powers.
For $r=s=k$ the difference has mean $-\log^+(n/k)+O(1)$ by the same tail calculation at scale $k/n$ for $k<n$.
At fixed $k$, the average deviations of $2nl_i$ and of the rescaled densities in $L^1$ vanish.
The factors $2nl_i$ stay in $[2/3,2]$, and the densities are bounded by three.
Consequently the constant log scale averages to $\log(\pi k/n)+o(1)$, and the error in the remaining integral is controlled by the bounded integral of $\lvert\log\lvert v-v'\rvert\rvert$ in either variable.
The integral $2\int_0^1(1-x)\log x\,dx=-3/2$ and the subtraction factor $2n/d$ give precisely $c_*$ in (14).
A uniform $O(1+\log M)$ remainder together with convergence at each fixed pair suffices after division by $M^{3/4}$.

The sum of fourth moments of the doubly centered kernels is $O(n^2)$ by the bounded product average density.
A singleton index vanishes by conditioning, so each fixed ordered factor admits $O(n^2)$ completions in the fourth moment.
Bounding each product by the average of its fourth powers gives $O(n^4)$ before division by $d^4$.
At fixed powers continuous truncation on shrinking rectangles and the averaged $L^2$ tail make the sum of residual second moments $o(n^2)$.
Only identical or reversed pairs survive in the variance.
The omitted conditional means cost $O(\log(2n))$ each by integrating the tail $\min(1,Cne^{-u})$.
The two projection bounds follow from the harmonic denominator at least $P_0$ for the prime terms when $s<P_0$ and the two-position bound otherwise, also with $r,s$ reversed.
In particular $nd^{-22/16}\log^2 d=o(1)$ and $n^2d^{-20/16}=O(d^{3/4})$.
The single-coordinate terms have total individual fourth moments $O(n)$ after extracting the deterministic radii.
The $2M-1$ pairs at each maximum therefore cost a summable $O(M^{-2})$ below $P_0$ and a total $O(d^{3/4}/P_0)=o(1)$ above it.
Taking deviation allowance $\delta M^{3/4}/4$ leaves room for the truncation and the vanishing errors within $\delta M^{3/4}/2$.

For the single powers, the near intervals give bounded centered moments after subtracting $\log(k/n)$ for $k<n$, using the exponential lower tail at this scale.
There are $O(k)$ intervals per distance band and oscillation $O(1/l)$ in band $l\ge2$.
For $k\ge n$ the bounded average density suffices.
The fourth moment $O(k^2)$ thus gives a summable exceptional bound proportional to $k^{-6/5}$ at the stated threshold.
The analogous shifted estimate at each node has a bounded fourth moment even when the two shifted singularities coincide, by bounding the fourth power of the sum by eight times the sum of fourth powers.
The shift expectation in (16) uses one full reflected integral, giving $\Lambda$ plus the bounded low-frequency and exterior terms.
Each fixed power sum has variance $O_K(n^{-1})$, hence the finite prefix test fails with probability $O_K(n^{-1/3})$.
The joint event has probability at least $5/8-o(1)$ by addition of the failure bounds.
The constant in (15) may be fixed before $J_0,q,\Lambda,N$ since (9) costs at most $\sqrt k$ and the uniform little-oh in (13) eventually costs at most $k^{17/20}$.

### Interpolation, conditioning and independence

The three blocks are disjoint for large $n$ by the interval lengths, the spacing $4/n$ between successive choices at one node and the fixed separation of all other centers.
The recurrence for $C_i$ is monic triangular for $i\ge1$.
It converts the prefix errors to changes $O(n^{-1/3})$ in the first $K$ coefficients below the leading term of $H_0$ since all original block sums are bounded.
The remaining $h$ coefficients are determined by an invertible Vandermonde matrix.
The old node evaluations are nonzero and the target values in (17) yield the required signed evaluations after multiplication by $G$.
At a node the other factors are separated, so (16) and (17) bound both block values above and below in modulus by fixed multiples of $n^{-m_\theta}$.
The limiting block polynomial has $h+K$ distinct real zeros, with derivatives bounded away from zero nearby.
This yields one simple root near each center and the sharper two-sided displacement at each node by the mean value theorem.
The signs of $F_0(2)$ and $F_0(-2)$ are negative and $(-1)^D$ respectively.
The imposed signs preserve the interior side at a prescribed endpoint, where taking the square root of the trace displacement gives angular distance comparable to $1/n$.
Other nodes permit a side change.

The rescaled logarithmic derivative on the matching column is $m_\theta/(n(t-\theta))+O(n^{-1})$ even at an endpoint.
On one side it has constant sign and modulus bounded above and below, including along the whole segment between two admissible angles.
The remaining entries of the upper rows are $O(n^{-1})$.
The lower right determinant tends to a nonzero Vandermonde determinant times $\prod_\beta y'(\beta)$ and the leading coefficients of the $C_k'$.
The lower left block is bounded.
These facts give full rank $m=h+K$ and bounded inverses also for the matrices of separately averaged columns in each block.

With all original variables outside a spare block fixed, the constraint fixes $\Psi(Y_1)+\Psi(B)$.
On each of at most $2^h$ choices of sides, the two averaged matrices therefore bound image distances above and below by constant multiples of the original distances.
This comparison works even on disconnected parts of the event.
Each part has image diameter $O(1/n)$ and the inverse image of a cube of side $u$ fits in a cube of side $O(u)$.
The original product density bound $(3n)^m$ gives image density $O(n^m)$ for the restricted measure, without any division by the conditional probability of success.
Integration over the remaining coordinates gives $O(n)$ and $O(n^2)$ for the respective conditional marginals.
For two adjusted coordinates integration in the first costs length at most $2u$ for any nonzero integer frequency and the second costs $O(1/n)$ on each part.
A prescribed unchanged partner can be fixed using the other spare block.
Thus the failure probability in (19) is bounded by a constant times
$$
\sum_{M\ge1} n^2 M\cdot n\cdot n^{-5}(1+M)^{-4}=O(n^{-2})
$$
for both lists together, after combining repeated coordinates.

Simple roots and nonvanishing denominators in (17) give local $C^1$ branches by adjoining the polynomial value to the parameters.
The last diagonal derivative is the nonzero derivative at the selected root, and the cosine inverse is smooth at each adjusted interior angle.
Differentiating the constraint yields the stated negative inverse matrix times $f'(t_i)$.
For each free index $i$, integrating the spare-block estimate with $t_i$ held fixed gives absolute continuity of $(Y_1,t_i)$.
For fixed $Y_1$ and $u\ne0$, the row $u^t D\Psi(Y_1)^{-1}$ is nonzero.
A nonzero log coefficient has its own uncancelled pole, and a nonzero pure sine combination cannot be constant by orthogonality.
The derivative equation is therefore a nonconstant rational function of $e(t_i)$ set equal to a constant, with finitely many solutions away from the poles.
Its event has measure zero.
At points with nonzero derivative the level set is null by isolation on coordinate lines and integration, using local branches on a countable open cover.
For $u=0$ a nonzero free coefficient suffices directly.
Countably many integer vectors and rational levels exhaust the neutral torsion relations, and absolute values first remove the exterior exponent.

### Stability under moving the roots

For $k\le n^{1/12}$ a resonant node contributes twice the log displacement ratio up to $O(k^2/n^2)$, including the endpoint cases.
A nonresonant node stays a fixed distance from an integer after multiplication up to $O(k/n)$.
For the auxiliary centers the nonzero rational $k^2\beta^2-u^2$ has denominator bounded independently of $k$ for a nearest integer $u$.
Hence $\|k\beta\|\gg1/k$ and $k^2n^{-1/3}=o(1)$ protects the entire segment.
The change there is $O(k^2n^{-1/3})$.
Above this range (19) bounds every changed neutral logarithm by $O(\log(2k))$ and (18) bounds each $\gamma_\theta$.

For the double sums only $O(n)$ comparisons change.
Two moved indices or a repeated index cost $O((\log n+\log(2M))/d)$ together after division, using $r+s$ or the nonzero difference for repeated indices.
Real comparisons have a fixed extracted radius and a bounded residual.
For $M\le n^{1/12}$ a moved phase changes by $O(n^{-1/4})$.
The preimage of the $n^{-1/8}$ neighborhood has total length $O(n^{-1/8})$ in $O(M)$ intervals for either ordering.
At most $O(n^{7/8}+M)$ unchanged partners are exceptional by the minimum stratum length.
Their normalized cost is $O((n^{7/8}+M)\log n/d)=o(1)$ by (19), and all other changes are $O(n^{-1/8})$ per term.
For $M>n^{1/12}$ the normalized total is $O(\log(2M))=o(M^{3/4})$ uniformly.
This proves both uniform errors in (20) and leaves the stated room in (6) and (21).

### The rational polynomial

Clipping at $-E\log d$ gives variation $O_E(\log d)$ per turn, with integral loss $O(d^{-E})$ from the chord bound.
Stratum errors sum to at most the variation on the two halves, and changing a fixed number of roots costs another $O_E(\log d)$.
Together with (12) this proves both sides of (22), with equality of the clipped and actual sums at the separated points.

The trace lift, quotient by monic $V$ and expansion in $1,C_1,C_2,\ldots$ are integral triangular operations with diagonal one on the leading blocks.
They preserve the fixed common denominator bound, and $D>h+K$ leaves the quotient constant free.
Coprimality in characteristic zero supplies a prime $p\ne\ell$ with $\bar R$ a unit modulo $\bar V$.
In GS20 take the field size $p$, prefix length $K$, modulus $\bar V$ and degree $D$.
The principal contribution to the weighted count is $p^D/(p^K\Phi(\bar V))+O(1)$, where $\Phi$ counts residue units.
Induced characters lose Euler factors with reciprocal roots of modulus one, so the absolute nonprincipal estimate still applies.
Proper powers contribute at most $\sum_{i\le D/2}p^i\le2p^{D/2}$.
The main term dominates uniformly over changing prefixes, also for a nonsquarefree modulus.

The mesh has spacing $p\ell^{-b}$ and the final constant adjustment is zero modulo $p$.
The trace basis bound gives total error $O(d\ell^{-b}+\ell^{-J})=O(d^{-a-3})$.
The added coefficient at $Y^h$ has valuation $-J<-b$ and forces exact denominator $\ell^J$ in both variables.
The cleared leading coefficient and an $\ell$-unit coefficient give content one.
Fourier integration and $J=O(\log d)$ give the two polynomial bounds.
Outside $\mathcal E$ both differences at each node are nonzero.
A quotient reducing to one has pure $\ell$-power order by the geometric sum for orders prime to $\ell$.
At order $\ell^j>1$ the primitive powers have equal distance valuation by the same sum and total valuation one by $\Phi_{\ell^j}(1)=\ell$.
This bounds the valuation of $V$ at the trace by $2h/(\ell-1)$, counting repeated endpoint factors and allowing $\ell=2$.
The strict inequality $J-b>2h/(\ell-1)$ gives (25) at every place in question.

Equation (19) with the multiplier two also separates angles from both endpoints.
At angular offsets $d^{-2000}$ the chord separation required for $E=2001$ holds on both sides of every upper neutral root.
Choosing $a>C_{2001}+2$ preserves opposite signs in all $n$ intervals.
Removing one real zero per interval leaves a linear factor.
The unchanged trace sum puts its zero at $2\cosh\mu+O(d^{-1999})>2$, exhausting the degree with simple roots and giving the required error in $\nu$ since $2\sinh\mu>0$.
Minimum coefficient valuations at $p$ add by reduction after scaling, so any monic factorization would preserve both degrees modulo $p$.
Irreducibility of $\bar F$ excludes this.
A real embedding sending $y$ into $(-2,2)$ makes $y^2-4$ negative, so lifting doubles the degree.
Transitivity on the roots of $P$ sends any chosen representative to the exterior root and its inverse to the interior real root.
Every other representative then has modulus one, forcing the chosen exponent in a torsion relation to vanish.
This proves joint independence without a hypothesis on independent inversions.

### Finite and unbounded powers

Through $d^{100}$ the combined nonzero multipliers are at most $2d^{100}$.
The lower bound in (19) is then $\gg d^{-405}$, sufficient for the stated $d^{-410}$ chord bound.
A chord change $O(d^{-1900})$ gives $O(d^{-1490})$ log error even with the weaker bound.
The radial ratios stay at most $e^{-\mu/2}$ after extraction and the radial log errors are $O_\mu(d^{100-1999})$.
Even $O(d^2)$ terms and the change in the main terms cost $o(1)$.

For larger powers the primitive minimum gives absolute height $(J\log\ell+\nu)/d$.
The principal logarithmic form is nonzero since its exponential differs from one, also for inverse roots and for equal roots with distinct powers.
The integer $u$ used to reduce its imaginary part may vanish.
The argument $-1$ is allowed, and after combining repetitions there are at most three arguments of joint field degree at most $d^2$.
The modified argument heights are bounded and the primitive coefficient height is $O(\log(2M))$ since $|2u|\le r+s+1$.
The Wus02 constant is $O(d^{10}\log(2d))$.
The principal chord inequality therefore permits the stated $d^{18}\log(2M)$ bound, including the single power case.
For $r>s$ the real log radii extracted are $\nu$ times $r,r,s,-s$, with two terms totaling $2r\nu$ at equality.
Together with the mixed radial contributions this restores $g_d(r,s)\nu$ exactly.
The total error bound $O(d^{19}\log(2M))$ divided by $M^{3/4}$ tends uniformly to zero above $d^{100}$ by monotonicity there.
The single power exponent $17/20$ gives still more room.
The bounded corrections in (21) and logarithmic terms in (6) fit these margins, so the same $\gamma_\theta$ work throughout.

### Primitive orders and exact signs

The divisor estimates give $\tau(j)^2j^{17/20-1}\to0$.
This permits choosing $J_0$ before $q,\Lambda,N$ and then treating every smaller order by the positive gcd term.
The transform of each node indicator is supported at $j=h_\theta$ alone.
At these orders $W_j(1)$ is the sum of $\log|P(\zeta)|$ over the primitive class and equals the positive sum in (1) by (3).
The simple factors of $\Phi_j(X^r)$ have orders $b$ with $b/\gcd(b,r)=j$, including $rj$, which proves strict positivity at all powers.

Put $\alpha=\mu/2$ and apply the inversion estimates of v1 to $Z-(\nu-\alpha)g_d$.
The error costs at most $C_1\delta M\varphi(j)$ and the bonus at unequal powers loses at most $B\eta\log j$ for $j>1$.
Two distinct primes bound the diagonal loss by $8\eta\log^2 j$.
At $j=p^b$ the combined correction tends to $7\log p$ as $\eta$ decreases to zero for the finitely many exceptions to $\log p\le\alpha k\varphi(j)/2$.
At order one, $\log n$ absorbs $A$ and the bounded supremum of $\log k-\alpha k/2$.
For unequal powers the bonus is at least $B/2$ through $Q$, and $\log M\le\alpha M/2$ above $Q$.
Restoration adds $(\nu-\alpha)g_d(r,s)\varphi(j)\ge0$.
This verifies the three margins in the candidate.

The inverse partners contribute $W(a(r+s))$ and repeated indices contribute $W(a|r-s|)$ for unequal powers since the product of root moduli is one.
The discriminant already omits equal indices, giving the convention $W(0)=0$.
After inversion the leading subtraction is $2M\nu\varphi(j)/d$ and the error is $O(\tau(j)(2Mj)^{17/20}/d)$.
Together they are $O(M\varphi(j)/d)$ uniformly, leaving strict positivity and the mixed $\log M$ floor.
Summing the complete positive increments over nontrivial divisors proves strict increase under common powering.

I read $L$ as positive and even, as required for the finite divisor set and the polynomial $X^L-1$.
The choice $R=-2$ gives the required primitive products and forces odd $D$.
Even degree gives $P_{[a]}(z)=\prod_{t^a=z}P(t)$, and for $z^{L/a}=1$ this is $(-1)^{a+(a-1)D}2^a z^D=-2^a z^D$.
Putting $z=1$ and then $z=-1$ when $2a\mid L$ proves (7).
At $D\equiv1\bmod L$ the remainder is $-2X$, and substituting $W(L)=L\log 2$ gives both lower bounds on the error constants.

### Thresholds and source scope

For $0\le K<D$ and integral prescribed ends, an integral trace remainder suffices when $h>D$ directly or when $D-h\le K$ by monic division for $h\le D$.
Below the threshold an integral correction of degree less than $h$ realizes any integral trace remainder.
A nonintegral multiple of $V$ then changes the coefficient of degree $h$ without touching the prefix.
These examples have integral ordinary remainders too since $D>h$.

The class of $X$ is a unit over the integers modulo $Q_{\mathcal E}$ since the constant term is $\pm1$.
Given an integral ordinary remainder for $P$, removing the integral ends and dividing by $X^{K+1}$ therefore gives an integral remainder for $B_0$.
Since $\deg B_0\le m_0=2D-2K-2$, this proves sufficiency when $\deg Q_{\mathcal E}>m_0$.
If this fails with $h\ge D-K$, counting the two possible endpoint losses forces both endpoints and $h=D-K$.
Then $Q_{\mathcal E}$ is anti-reciprocal of degree $m_0$ with constant $-1$ and middle coefficient zero.
Comparing the extreme coefficients of $B_0=U_0+cQ_{\mathcal E}$ gives $2c=U_0(0)$.
Reflecting the upper half of $Q_{\mathcal E}/2$ with zero center leaves integral difference from $Q_{\mathcal E}/2$ below degree $m_0$ and leading coefficient $1/2$ in $B_0$.
This verifies sharpness over the specified coefficient constraints alone.
The separate rational criterion in C910 v15 uses integral individual values at every order through a growing cutoff.
For each denominator prime, the divisor bound on $\sum_{j\le T}j/\varphi(j)$ and Cauchy–Schwarz give $\gg T^2$ distinct reductions from orders prime to it in $(T/2,T]$.
This contradicts the degree bound for a nonzero reduced polynomial when $T$ is a sufficiently large multiple of the square root of the degree.

I found the local source evidence sufficient for the stated uses, subject to the locator clarification at (8).
I accept the statements at the recorded editions and passages in the bindings.
Den09 supplies Haar probability, and centered Jensen in Hay59 gives the root sum after removing zeros at zero, including integrable boundary zeros and the leading coefficient.
The absolute height conversion uses Smy08.
I used the recorded Taylor and Milne statements and checked the applications of Hoeffding, the GS20 counting deduction and the Wus02 modified heights.
I did not inspect the original publications anew or review the underlying primitive character theorem or the 1993 logarithmic forms proof.
All prescriptions are fixed before the degree grows.
A diagonal choice can decrease $\mu$ with the same finite prescriptions, with degree thresholds and constants allowed to vary.
The real examples allow an additional nonintegral coefficient and the rational examples have a genuine denominator.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prior constructions](../../claims/Yin_C_G1038_v2.md#origin) | I separated the comparisons with earlier constructions from the inputs used here. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1038_v2.md#statement) | I checked the quantifiers, signs, fields, normalization and all conclusions (1)–(6). |
| [Finding](#finding) | [Binomial tests](../../claims/Yin_C_G1038_v2.md#signs) | I checked the product sign, both divisibility conditions in (7) and the dependence on the fixed orders. |
| [Finding](#finding) | [Initial frequencies](../../claims/Yin_C_G1038_v2.md#linear) | I checked the prefix equations, shifted means, floor error and gcd transform. |
| [Finding](#finding) | [Prime pairs](../../claims/Yin_C_G1038_v2.md#primes) | I checked the mass identities, residue pairing, sign selection and uniform estimates (11)–(13). |
| [Finding](#finding) | [Stratified sampling](../../claims/Yin_C_G1038_v2.md#sample) | I checked (14), the diagonal constant, both moment ranges and the infinite union. |
| [Finding](#finding) | [Simultaneous event](../../claims/Yin_C_G1038_v2.md#events) | I checked the parameter dependence of (15) and the probability retained in (16). |
| [Finding](#finding) | [Root adjustment](../../claims/Yin_C_G1038_v2.md#solve) | I checked exact interpolation, existence of simple block roots and the two displacement scales. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_G1038_v2.md#density) | I checked averaged rank, restricted densities, the choice of spare block and all tests in (19). |
| [Finding](#finding) | [Arbitrary support](../../claims/Yin_C_G1038_v2.md#independence) | I checked differentiability, the joint law with each free angle and exclusion of all rational levels. |
| [Finding](#finding) | [Changes at every power](../../claims/Yin_C_G1038_v2.md#transfer) | I checked the resonant terms, exceptional partners, uniform errors in (20) and constant choices in (21). |
| [Finding](#finding) | [Circle bounds](../../claims/Yin_C_G1038_v2.md#circle) | I checked the upper and separated lower bounds of (22) after moving finitely many pairs. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G1038_v2.md#mesh) | I checked (23)–(25), including reduction, coefficient bounds and every extension of the valuation. |
| [Finding](#finding) | [Rational orbit](../../claims/Yin_C_G1038_v2.md#roots) | I checked the signature, irreducibility, joint independence, measures and transfer through the finite cutoff. |
| [Finding](#finding) | [Unbounded powers](../../claims/Yin_C_G1038_v2.md#large) | I checked nonvanishing, heights, chord conversion, radial terms and both uniform tails. |
| [Finding](#finding) | [Primitive orders](../../claims/Yin_C_G1038_v2.md#inversion) | I checked the primitive products, complete increments and margins after removing pairs. |
| [Finding](#finding) | [Integrality thresholds](../../claims/Yin_C_G1038_v2.md#threshold) | I checked (26) and (27), both sharpness arguments and the equality case. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1038_v2.md#limits) | I checked the fixed prescriptions, the diagonal sequence and the effect of clearing denominators. |
| [Finding](#finding) | [C1038 v1 products](../../claims/Yin_C_G1038_v1.md#statement) | I checked the definitions and the precise discriminant and resultant comparisons in (2)–(3). |
| [Finding](#finding) | [C1038 v1 parameters](../../claims/Yin_C_G1038_v1.md#plan) | I checked the divisor estimates, the comparison in (5) and the error hypotheses of (6) at half the prescribed measure. |
| [Finding](#finding) | [C1038 v1 inversion](../../claims/Yin_C_G1038_v1.md#inversion) | I checked (7)–(9), the finitely many prime power exceptions and the equal-power estimates. |
| [Finding](#finding) | [C1038 v1 masses](../../claims/Yin_C_G1038_v1.md#profiles) | I checked positivity, the ratio sums and the tighter truncation used in v2. |
| [Finding](#finding) | [C1038 v1 frequencies](../../claims/Yin_C_G1038_v1.md#density) | I checked the assignment and divisibility arguments with the new prime scale. |
| [Finding](#finding) | [C1038 v1 strata](../../claims/Yin_C_G1038_v1.md#sampling) | I checked reflection, the conditional laws and the linear expectation. |
| [Finding](#finding) | [C1038 v1 fourth moment](../../claims/Yin_C_G1038_v1.md#linear) | I checked the assumptions and summable tail in (15)–(16). |
| [Finding](#finding) | [C1038 v1 expectations](../../claims/Yin_C_G1038_v1.md#means) | I checked the product kernel, within-stratum subtraction and ordered multiplicities. |
| [Finding](#finding) | [C1038 v1 fluctuations](../../claims/Yin_C_G1038_v1.md#deviations) | I checked conditional centering, truncation and the projection expansion. |
| [Finding](#finding) | [C1038 v1 selection](../../claims/Yin_C_G1038_v1.md#simultaneous) | I checked the countable union with the revised high-frequency cost. |
| [Finding](#finding) | [C1036 v9 logarithms](../../claims/Yin_C_G1036_v9.md#average) | I checked the radial majorant and uniform integrable fourth power used for (8). |
| [Finding](#finding) | [C1036 v10 conventions](../../claims/Yin_C_G1036_v10.md#statement) | I checked the ordered distance conventions before dividing by the degree in v2. |
| [Finding](#finding) | [C1036 v10 primes](../../claims/Yin_C_G1036_v10.md#frequencies) | I checked the prime interval estimate at the new lower endpoint. |
| [Finding](#finding) | [C1036 v3 binomial bounds](../../claims/Yin_C_G1036_v3.md#primes) | I checked the prime-power error and the dyadic upper estimate behind the prime supply. |
| [Finding](#finding) | [C1036 v10 copies](../../claims/Yin_C_G1036_v10.md#means) | I checked the probability estimate (12) with all strata regular. |
| [Finding](#finding) | [C1036 v10 centering](../../claims/Yin_C_G1036_v10.md#large) | I checked the fourth moment count used in the argument of C1038 v1. |
| [Finding](#finding) | [C910 v14 trace coordinates](../../claims/Yin_C_G0910_v14.md#coordinates) | I checked the monic recurrence and the coordinates before rescaling the log rows. |
| [Finding](#finding) | [C910 v14 interpolation](../../claims/Yin_C_G0910_v14.md#interpolation) | I checked the earlier choice of a residue after sampling as context only. |
| [Finding](#finding) | [C910 v14 clipping](../../claims/Yin_C_G0910_v14.md#potential) | I checked the clipping method with the density and precision proved in v2. |
| [Finding](#finding) | [C910 v15 comparison](../../claims/Yin_C_G0910_v15.md#statement) | I checked the earlier protected orders and one-prime denominator as context. |
| [Finding](#finding) | [C910 v15 mesh](../../claims/Yin_C_G0910_v15.md#mesh) | I checked the basis and modular rounding with a general unit residue and a localized prefix. |
| [Finding](#finding) | [C910 v15 roots](../../claims/Yin_C_G0910_v15.md#roots) | I checked the sign argument, trace sum and quadratic lift in the new setting. |
| [Finding](#finding) | [C910 v15 valuation](../../claims/Yin_C_G0910_v15.md#valuation) | I checked the distance valuation at all omitted orders including powers of the denominator prime. |
| [Finding](#finding) | [C910 v15 logarithmic forms](../../claims/Yin_C_G0910_v15.md#large) | I checked the height and degree bounds for one and two neutral arguments. |
| [Finding](#finding) | [C910 v15 detection](../../claims/Yin_C_G0910_v15.md#detection) | I checked the distinct reductions and the growing cutoff for rational inputs. |
| [Finding](#finding) | [C147 v7 totient sum](../../claims/Yin_C_G0147_v7.md#sampling) | I checked the divisor expansion and convergent product used in the detection comparison. |
| [Finding](#finding) | [C984 v5 context](../../claims/Yin_C_G0984_v5.md#statement) | I checked the scope of the comparison with signed permutations and monomial norms only. |
| [Finding](#finding) | [Den09 v1 §1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm on pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 Part I](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the electronic edition’s centered formula (1.2) and the boundary-zero qualification on pages 3–4. |
| [Finding](#finding) | [Bel17 cyclotomic inputs](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked factorization, integrality and Theorem 9 at prime powers on pages 3 and 6–8. |
| [Finding](#finding) | [Hoe63 Theorem 2](../literature/Hoe63/Yin_U001.md#independent-sum) | I checked both tails of (2.6) on page 16 with a single independent sign for each prime pair. |
| [Finding](#finding) | [GS20 v2 characters](../literature/GS20/Yin_U001.md#hayes-characters) | I checked the hypotheses in §2.1, pages 7–9 and the absolute estimate for induced characters. |
| [Finding](#finding) | [GS20 counting deduction](../literature/GS20/Yin_U001.md#prescribed-irreducibles) | I checked uniform existence in every large degree for the selected field, prefix length and unit residue. |
| [Finding](#finding) | [Mil22 Remark 3.14](../literature/Mil22/readme.md#finite-splitting-field) | I checked transitivity on conjugates in a characteristic zero splitting field in the 2022 book on page 46. |
| [Finding](#finding) | [Smy08 v2 heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial and degree normalization on pages 322–327. |
| [Finding](#finding) | [Smy08 v2 §9](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the ordered absolute discriminant convention through C1036 v10. |
| [Finding](#finding) | [JT26 §2](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant convention as made explicit in the audit. |
| [Finding](#finding) | [Wus02 §5](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the theorem on pages 5–6 with both modified heights and the actual joint field degree bound. |
| [Finding](#finding) | [R1663 Taylor input](Yin_R_G1663_v1.md#source-findings-and-limits) | I checked the recorded TayInv Theorem 1 on page 1 for the augmented square map at each simple root. |
