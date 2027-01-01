---
author: Yin
---

# Simultaneous interlacing, finite moments and the last coefficient in C1039 v5

## Finding

At 2027-01-01T21:49 UTC I found no mathematical gap in (1) through (7) of [C1039 v5](../../claims/Yin_C_G1039_v5.md#statement) under the stated hypotheses.
The estimates are uniform in the coefficient field.
The minimum in the short grid range exists in each fixed field containing the input, and the same bounds hold for the infimum over fields.
I found no argument for attainment of an exact global minimum over extensions if that stronger meaning is intended.
The construction attains the claimed order of cost.
This finding concerns the intermediate proof alone and makes no Task decision.

Sheng Yin is the human author of this review.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1039_v5.md` dated 1 January 2027 at SHA-256 `A801F3BFBD9D0D166EC93C506ABC75D0D1E2A85549BB4E676E9AB5654FAF130B`.
I received the fixed input, objective, review questions, startup facts and applicable instructions.
I formed my initial findings from the candidate and the mathematical passages of its cited inputs with assessment histories and selectors withheld.
Those passages include links to decisions and earlier reviews.
I consulted the decisions, prior findings and inspection records for the interfaces below only after forming my findings.
I used no development discussion, author defense or later candidate.

### Cancellation and the integral case

The roots of the monic common divisor are integral, so its coefficients and those of the reduced denominator are integral.
Monic division and multiplication transfer numerator integrality in both directions.
A common factor cancels with the same multiplicities at every embedding by injectivity and the coprimality of the remaining pair.
Only simple surviving poles with strictly positive residues count in (1).
With one simple zero in each gap, the signs of the monic numerator at the ordered nodes agree with those of $D'$.
Conversely the interpolation formula with real residues makes the embedded numerator real, and the sign changes give all its zeros with multiplicity one.
For one node the numerator is the constant one.

Writing $D=X^n+d_1X^{n-1}+\cdots+d_n$, I get
$$
[X^{n-1-j}]H=c_j+\sum_{i=1}^{j}d_i c_{j-i}\qquad(0\le j<n).
$$
For $j\ge n$ the analogous sum through $i=n$ including $d_0=1$ vanishes.
Thus integrality through $n-1$ gives all moments, and through $n-2$ it controls exactly the nonconstant coefficients for $n\ge2$.
The expansion uses the reduced degree.

Taking the least of the three positive thresholds in v4 gives the one-sided point mass and the symmetric concentration of $x^2$.
Two distinct remaining nodes must be opposite with common square $r$.
The variance $r-c_1^2$ is integral and totally positive, so every image of its square root is real and nonzero.
The displayed matrix is connected, has square $rI$, and has integral diagonal entries in every power by the even and odd formulas.
Its largest embedded norm is the largest node modulus since each embedding extends to the enlarged field.
Equation (4) of v4 forces the diagonal to vanish, whence equal weights and $H=X$.
Both listed divisors give the asserted residues and lift by multiplication over the original field when defined there.

Reciprocity bounds every lift modulus between $e^{-\mu}$ and $e^\mu$.
A real trace with a lift off the circle has absolute value above two since the lift must be real.
Irreducibility therefore gives expansion at some embedding of every retained original trace.
A torsion trace has only torsion lifts, and opposite original traces would give a collision of distinct roots after squaring.
This excludes the second row in the setting of (3).
For Salem inputs, moving one conjugate to the unique exterior root excludes a collision after any positive power.
Exactly the inverse pairs have equal trace, giving $d=2m$ and exterior proportion $1/m$ even after field extension.

### Finite prefixes and the individual weight

At an expanding node equality of two squared $Q_j$ values would identify the $2j$ powers up to inversion.
Preservation of degree under powers excludes this between different original pairs, and the torsion values have modulus at most two.
For $n\ge2$ both variances are strictly positive there and hence at all embeddings.
Their integrality needs only indices through $4j$.
With $\epsilon=4\sinh^2(j\mu)$, the bound $Q_j^2\le4+\epsilon$ gives $\operatorname{Var}(Q_j^2)\le4\epsilon$ if $U=4$, and $\operatorname{Var}(Q_j)\le\epsilon$ if $b_j=\pm2$.
Each contradicts the nonzero integer norm as $j\mu\to0$.

For growing degree of $b$, the degree of $b^2-2$ is at least half as large and its images lie in $[-2,2+o(1)]$.
The two limits in v1 give exactly (9).
For the proposed splitting of $4-b^2$, the two mean moduli sum to $2+o(1)$ after adding twice the mean negative parts.
Each mean is at least one.
The ratio of $(u-1)^2$ to $u-1-\log u$ has limits zero at zero and two at one, so the nonnegative mean logarithms imply convergence of both moduli to one in mean square.
Boundedness times the vanishing mean negative parts controls the squared errors on changing back to signed values.
This would give $\mathbb E_\sigma(\sigma(b^2)-2)^2=o(1)$.
For (8) the variance and $4-U$ meet these conditions, with $4-U\ge-\epsilon$ at every embedding.
Failure of a uniform bound would permit $j\mu\le1/k$ with degree at least $k$ for arbitrarily large $k$.
The degree bound and bounded conjugates leave finitely many possible minimal polynomials, giving a single auxiliary field.

For (10), each restriction to $F$ has equal frequency and each relative image above it has the same number of extensions.
For $a=\alpha^{\pm l}$ one has $d/[F:\mathbb Q]\le[F(a):F]\le d$ and $h(a)=l\mu/d$.
The squared phase estimate in C904 v271 loses at most a factor $[F:\mathbb Q]$ on fixing a restriction.
The mean of $|\log|\sigma a||$ is $2h(a)$ by the unit norm, and its maximum is at most one.
The conditional cost of restoring the modulus is thus at most $6[F:\mathbb Q]/d$.
This proves the required estimate for both signs without any disjointness assumption.

For large $W$, the stated $r$ is comparable to $W$ and satisfies $8r\le L$ and $2r\mu\le\min(1,\eta)$.
All positive indices in (11) therefore satisfy (8), and $b_0=2$ is rational.
The identity $u^2+(u^2-2)^2=(u^2-3/2)^2+7/4$ and at most double counting give $S_r\gg r$.
The retained atom alone gives the left side of (11).
The product identity leaves only positive frequencies off the diagonal after conditioning, while each diagonal term is bounded.
The total mean is $O(r+r^2\sqrt{\log(2d)/d})$.
In C219 v10 the discriminant parameter $L$ is bounded by $\max(2,\log d)$ because the polynomial discriminant is a nonzero integer.
Hence $\mu^{-1}\le\exp(O(\sqrt{\log(2d)}))$, forcing $d\to\infty$ and making the second term $o(r)$.
For bounded $W$, including $L=0$, the mass bound and the nonzero integral norm of $D'(t)$ suffice.
The product formula at $H(t)\ne0$ gives the lower bound $-B_f(H)$ for its mean log modulus by integral evaluation.
Concavity applied to the strictly positive weight then gives the second inequality in (3) with the stated sign.

### Record selection and torsion nodes

The degree minima in C933 v35 include the constant two and all integer competitors, with coefficient bound $2\binom ji$ at that ceiling in degree $j$.
If $\mathbb Q(\alpha^k)$ were a proper subfield of $\mathbb Q(\alpha)$ for some $k\ge1$, the relative norm of $\alpha$ would be a unit of smaller degree.
Its total measure would be positive and at most $\mu$ since the extensions of each embedding of the subfield give $\alpha$ equal moduli.
Strict decrease excludes this even at equality.
The real-trace assumption and the extra comparison in (4) are required separately.

Both lifts have constant term one and coprimality survives away from zero by substitution.
The actual nontorsion pole pairs correspond bijectively to the retained original traces.
Monicity and integral substitution bound the finite maximum by the one defining $B_f(H)$.
At infinity the extra monomial in the quotient has modulus one, and the denominator uses a subset of the roots of $P$ together with torsion.
For positive residues of total mass one, comparison of the second coefficients at the simple level crossings gives length $1/s$ for each tail at threshold $s$.
The arcsine density gives angular mass $O(\sqrt a)$ for length $a$ even at the endpoints, so the logarithmic tail is integrable with an absolute bound.

The resulting height $B+O(1)$ meets C904 v310 (2) at sufficiently late selected records.
Its alternatives bound the pair count since it is at most $d/2$.
Other original nodes thus cost $O_B(1)$ in the mean logarithm of the derivative.
C904 v284 (2) gives $F_1V=GU$ with bounded term count and support in boundedly many sums of differences from $[0,2n]$.
Coprimality makes every torsion lift a zero of $V$.
The union before inclusion and exclusion in C147 v126 covers them by boundedly many full translated root groups, each of size at most the exponent span.
After adjoining all members, each difference from $\alpha$ has nonnegative mean logarithm by its norm.
The factor $\alpha^{-1}$ in $t-s$ costs zero, and each lift occurs at most twice, counting coincident endpoint lifts.
Overlaps can only increase the upper bound obtained by summing twice over the cover.
A complete group gives the mean logarithm of $|\alpha^a-\omega|$ over embeddings, at most $\log 2+a\mu/d$.
This also covers the empty torsion set with zero extra sum.
Combining with (3) gives (4), and $L\to\infty$ together with $\mu\to0$ lets $\log W$ absorb the additive constant.

### Grid construction and the degree-ten calculation

Differentiating $Q_N(2\cos\theta)$ gives the stated alternating derivative, and $(z^N-z^{-N})/(z-z^{-1})$ has initial values $1,X$ and the integral recurrence.
Thus $Q'_N/N$ is monic integral.
The sum over the $2N$ lifts vanishes at every frequency from one through $2N-1$.
This gives squared norms $1,2,\ldots,2$ for the asserted basis, so evaluation of the cardinal polynomials gives (12).
The bounds $2$ on the compact interval and $2\cosh 1<4$ on the short grid range give strictly positive residues $1/(4N)$ and $(1-L_i(T)/4)/N$.
Their sum is one by monicity.
No conjugate of $t$ is a torsion trace, so the added scalar is nonzero.
All its moduli are less than one for $N\ge2$ and $N\mu\le1$.
The norm excludes integrality and the integral translation at the constant term preserves its cost, at most $\log(4N)$.

A scalar change in the numerator first affects moment $N$ since the denominator has degree $N+1$.
Thus the prescribed grid moments fix every nonconstant coefficient.
For $2r\le N-1$ the integral in (11) has the uniform grid value $2S_r(T)$ by orthogonality.
For arbitrary integral prefixes through $N-1$, (3) bounds the mean weight at $t$ by $O(1/N)$ when $N\mu\le1$.
This mean can be arbitrarily small since dividing the added scalar in (5) by any positive integer preserves positivity.
Here $D'(t)=Q_N(t)$ has bounded conjugates, which gives the lower cost $\log N-O(1)$.
A fixed lower cutoff on $\mu$ in this range bounds $N$, so the absolute error covers those inputs too.

I recomputed the reciprocal lift, the residues of $S$ at zero and one modulo two and the remainder $X$ modulo the only irreducible quadratic over $\mathbb F_2$.
These exclude every proper factorization of the monic quintic.
The three evaluations at $-2,-1,2$ are $-1$, the remainder modulo $X^2+X-1$ is $X+2$, and $16^5 S(33/16)=1604529$.
The alternating signs give five disjoint intervals with one root each.
At a compact conjugate the quadratic discriminant is negative, so adjoining a lift doubles the degree.
The strict inequality $2\cosh(1/4)>2+(1/4)^2$ gives $4\mu<1$.
I expanded (13) to the constant one, reduced all five products $X^jQ_4$ modulo $S$ and obtained the displayed rows and determinant $+1$.
Thus the residue at $t$ of an integral numerator would be integral with every image strictly between zero and one.
The contradiction persists over any extension.
In (5) the scalar is a unit divided by sixteen, giving exactly $\log 16$.

### The last available index

A failure of a uniform absolute error in (6) for sufficiently small $\mu$ would allow $\mu\to0$ and deficits tending to infinity, forcing $N\to\infty$ by nonnegativity.
Then $m\to\infty$ by bounded-degree finiteness.
With $L=N-1$, each fixed positive index eventually satisfies (8).
Diagonal extraction fixes the corresponding algebraic integers before taking limits for each restriction to their common field.
The error at fixed $j$ is at most $2(\cosh(j\mu)-1)$.
Symmetry supplies the negative frequencies, and trigonometric approximation gives uniform weak convergence within each of the finitely many restrictions.

In v4 the geometric sum bound for an interval of length $M$ uses the kernel $\min(1,2/(M|z-w|))$ with diagonal value one.
For the atomless parts this gives vanishing mean square uniformly in the starting index.
Returns of a finite tuple of atoms within fixed tolerance have bounded gaps by a finite cover by balls centered at powers.
Deleting finitely many density-zero sets of bad shifted coefficients still gives arbitrarily large returns.
Diagonal selection and truncating the atomic tails thus recover twice the limiting atomic moments from the same finite set for every restriction.
For the zeroth such value $a_0$, the norm of $a_0-1$ and exclusion of two leave $a_0=0$ or $1$.
In the latter case the returned moments eventually equal one by finiteness, so all atoms map to one by a single exponent $l$.
This step takes returns in the limiting measures and needs no unbounded list of integral moments at any individual stage.

After powering, the atomless parts stay atomless by finite fibers.
Slowly shrinking symmetric arcs capture mass $w+o(1)$ uniformly, leaving remainders with atomless weak limits.
The same kernel bound at radius $M^{-1/2}$ gives v4 (9) for every growing interval length since shrinking balls of persistent mass would force an atom in a subsequential limit.

If the maximum in (14) exceeds $2a$, then at $\lfloor L/l\rfloor$ the maximum of $F_\sigma$ is at least $(2+2a)e^{-l\mu}-2>a$ eventually.
The first crossing $J$ therefore satisfies $lJ\le L$, tends to infinity and has overshoot $o(1)$.
The increments from the arc are bounded by twice its maximum distance from one.
The derivative bound for $F_\sigma$ gives uniformly small increments through $J$.
Intervals inside $[0,J]$ can grow slowly enough that length times the largest increment tends to zero, including intervals containing either endpoint.
Averaging the sum of the two squared errors gives one index good for both the designated embedding and the embedding mean.
At that index $|\sigma b_{lk}|\le2+a+o(1)$.
The maximum modulus of $X^3-X$ on $[-1,11/10]$ is $2/(3\sqrt3)<1/2$.
Its bounded derivative and the two error estimates justify first the norm argument and then approximation at the designated embedding.
All required $b_{lk}$ are integral.
The nearest value in $\{-1,0,1\}$ cannot change between consecutive indices, so it remains $2w$.
For $w=0$ this contradicts the crossing.
For $w=1/2$, rounding $J/2$ down loses at most one increment at the doubled index.
The double angle inequality gives $F(\lfloor J/2\rfloor)\le a/4+o(1)$.
Variance on the normalized arc gives $A(2\lfloor J/2\rfloor)\ge1-a+a^2/8-o(1)$ against $1-a+o(1)$.
This proves (14) without using an integral moment past $L$.

### Reflection and a common field

Monotonicity of the exterior error gives the bound $2+o(1)$ through $L$.
The three cases for $U_j$ use only this prefix, since $Q_N$ vanishes on the grid and $Q_{2N-k}=-Q_k$ there.
At compact embeddings the deviation from the second moment is at most $4\sigma w_t$.
The mean weight tends to zero by (3), and on the exterior fraction $1/m$ the algebraic expressions $v_j,h_j$ remain bounded by (14).
This controls both mean negative parts without requiring bounded exterior values of the reflected high powers.
At any compact image the nontorsion node keeps each positive-frequency average strictly inside $(-2,2)$, so $h_j\ne0$ also in the middle case where it equals two.

On a sequence with $\deg_{\mathbb Q} b_j\to\infty$, (9) forces $v_j=0$ eventually.
Below the midpoint this contradicts the true variance at the exterior embedding, and at equality $b_j^2=2$ bounds the degree.
The lower half thus has uniformly bounded degree.
Above it the equality $b_j^2=2-b_{2N-2j}$ forces $j<3N/4$ eventually, including exclusion of equality.
Then $k=|3j-2N|<N/2$ and $Q_{3j}=-Q_k$ on the grid even for $k=0$, where $Q_0=2$.
The derivative of $Q_3$ has modulus at most nine on the compact interval.
There the error in replacing the cubic of the mean by the mean cubic is at most $18\sqrt{\sigma w_t}$, with another $4\sigma w_t$ for the off-grid discrepancy.
At exterior embeddings the expression $Q_3(\sigma b_j)+\sigma b_k$ itself is bounded.
Cauchy–Schwarz and (3) give mean absolute error $o(1)$.
The integer norm forces exact equality to zero, bounding the degree by three times the lower-half bound.
This rules out every unbounded-degree sequence and gives a fixed finite set by bounded conjugates.

### The free integral coefficients on every grid

In $H=(X-t)A+c$, monic division gives integral $A$ and $H(0)=c-tA(0)$.
Adding an integral scalar preserves each finite maximum with one, proving $B_f(H)=B_f(H(0))=B_f(c)$, including a zero constant coefficient.
The prefix through $N-1$ agrees with that of $A/Q_N$, so the triangular polynomial changes put $A$ in the fixed field $F$ generated by the finite set.
This imposes no field restriction on $c$.

For each restriction $\tau$, (10) at one and two gives conditional mean square distance $2+s_i^2+o(1)$ from $s_i$ uniformly in $i$.
The exterior conditional proportion is at most $[F:\mathbb Q]/m$, and the distances are bounded.
Thus some compact extension has distance at least one.
This extension may depend on $i$.
Every extension permutes the same grid and $p_{\tau,i}$ depends only on the restriction and the numerical node.
At this extension $|\sigma c|\le2$ and $|Q'_N(s_i)|\ge N$, giving $p_{\tau,i}\ge-2/N$.
Their sum is one by monicity, giving total variation at most five.

The trace of $b_j$ supplies integer values on $0\le j<N$.
Vanishing at $N$, evenness and sign reversal after $2N$ cover all residues modulo $4N$.
The two lifts per node are distinct throughout the grid, so each Fourier coefficient at a lift is the sum of its $p_{\tau,i}$ over $\tau$.
The algebra norm is at most $10[F:\mathbb Q]$.
Sanders's Theorem 1.1 therefore gives a sum of at most a fixed number $C$ of signed coset indicators, allowing repetitions.
Each class modulo $q$ contributes magnitude $1/q$ on multiples of $4N/q$ only.
In a run of $J=2C+2$ nodes the odd frequencies span $2J-2$.
Each spacing above $2J$ removes at most one index, and each other contribution is at most $2J/(4N)$.
The individual lower bounds prevent cancellation from hiding a large positive $p_{\tau,i}$ at the remaining indices.

On a single side of any compact $T$ there are $J$ consecutive angles within $J\pi/N$ for $N\ge2J$.
Exactly $C+1$ corrections in (15) are negative by alternating signs and $c\ne0$.
At least one avoids all exceptions, so positivity bounds $|\sigma c|$ by a constant times $|s_i-T|/\sin\theta_i$.
Taylor's bound and $\sin\theta_i\ge1/N$ give $O(1/N)$ even near either endpoint.
At the exterior image the first $J$ angles at least $\mu$ have sines bounded below by a constant times $\mu+1/N$ and differences $T-s_i=O((\mu+1/N)^2)$.
The same sign count gives $O(\mu+1/N)$.
Averaging logarithms with exterior proportion $1/m$ and using the product formula gives (6) at every length for sufficiently small $\mu$, with bounded lengths absorbed by nonnegativity.
In this small range (2) also excludes a fully integral numerator since all $N+1$ nodes survive.

### Attainment and the length restriction

For fixed $K$, the finite cost is $\log(\mathrm N\mathfrak d)/[K:\mathbb Q]$ since each prime exponent of $\mathfrak d$ clears exactly the worst negative order.
Thus the nonempty set in the range $N\mu\le1$ has a least cost by well-ordering of positive integer norms.
Allowing all fields keeps the lower estimate and the explicit witness (5), which suffices for the uniform order of the infimum.

For each fixed Salem trace, $m\ge2$ and the $(R+1)^m$ sums are distinct by the degree of $t$.
At most $R^m$ boxes of side $O_t(R^{-1/(m-1)})$ in the compact coordinates give a nonzero integral difference with exterior size $O_t(R)$.
The finite cover of the tuple of circle powers has bounded center exponents independent of $R$.
Subtracting the appropriate exponent from $\lfloor2Y\rfloor$ gives $Y\le N\le2Y$ eventually and distance less than $1/2$ from one in every compact coordinate, hence $Q_N(t_i)>1$ there.
The same $R$ gives $\gamma_i=O_t(1/(C_tY))$ on compact images and $\gamma_1=O_t(1/C_t)$.
A single sufficiently large $C_t$ enforces both strict inequalities.
Formula (12) gives the compact threshold, and $2(1-\cos\theta)\ge\sin^2\theta$ together with $2(\cosh\mu-1)\ge\mu^2$ gives the exterior threshold.
These bounds ensure strict positivity simultaneously at every node and embedding.

In fact $1\le|\mathrm N_{\mathbb Q(t)/\mathbb Q}u|\ll_t1$ by multiplying the size bounds.
Thus the product formula and $qc=u^2$ give
$$
\log q-\frac{2}{m}\log|\mathrm N_{\mathbb Q(t)/\mathbb Q}u|
\le B_f(c)\le\log q.
$$
Since $Y=R^{2m/(m-1)}$, the examples have cost $(1-1/m)\log N+O_t(1)$ along unbounded lengths for every fixed input.
For small fixed $\mu$ this matches the leading term of (6).
The saving over $\log N$ can grow without bound even if one chooses the lengths separately along a hypothetical shrinking sequence.
The argument supplies no such sequence and gives no conclusion for general nonreal traces or unrestricted integer polynomials.

### Evidence and source limits

I checked the cited decisions against the relevant findings for v4 in [R3458](Yin_R_G3458_v1.md#finding) and [R3459](Yin_R_G3459_v1.md#finding), for v1 in [R3442](Yin_R_G3442_v1.md#finding) and [R3443](Yin_R_G3443_v1.md#finding), and for places and phases in [R2875](Yin_R_G2875_v1.md#finding) and [R2177](Yin_R_G2177_v1.md#finding).
I checked the discriminant and record interfaces against [R1463](Yin_R_G1463_v1.md#finding) and [R1890](Yin_R_G1890_v1.md#finding).
For the additional poles I used the fixed results at the scopes checked in [R0562 v1942](Yin_R_G0562_v1942.md#finding), [R2866](Yin_R_G2866_v1.md#finding), [R2221](Yin_R_G2221_v1.md#finding) and [R1379](Yin_R_G1379_v1.md#finding).
I compared the benchmark with [R0562 v291](Yin_R_G0562_v291.md#cyclotomic-comparison-encoding-review) and checked the arithmetic directly.
The pre-assessment mathematical bodies through their last prose newline match the recorded digests for C1039 v1 and v4, C904 v271, v284, v310 and v313, and C933 v35.
My checks concern the invoked interfaces and the full argument of v5.

I found the direct source evidence adequate at the cited editions and passages.
Den09 supplies probability arclength, and the centered Hay59 formula after removing zero roots gives the root sum with multiplicities, leading coefficient and integrable circle zeros.
Smy08 supplies the division by degree for height.
The integer orders in BGH21 weight each prime by its absolute ideal norm, and relative local degrees sum to the extension degree as required for invariance.
The height warning in Den09 and the resultant warning in Smy08 do not affect these uses.
AW15 uses the opposite kernel sign, which exchanges the equal tails proved locally.
I accepted Jensen's formula and the finite-group theorem of San20 from the recorded source inspections at statement and applicability depth.
I did not re-audit the original external proofs or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of comparison](../../claims/Yin_C_G1039_v5.md#origin) | I checked the distinction between an individual weight and the product on an orbit. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v5.md#statement) | I checked (1) through (7), the field and length quantifiers and the meaning of minimum cost. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G1039_v5.md#reduction) | I checked cancellation, simple poles, triangular integrality, both rows of (2) and power degrees. |
| [Finding](#finding) | [Short moments](../../claims/Yin_C_G1039_v5.md#short) | I checked both variances through index $4j$, the norm obstruction and (8) and (9). |
| [Finding](#finding) | [Individual weight](../../claims/Yin_C_G1039_v5.md#weight) | I checked conditioning, the square in (11), uniform summation and both bounds in (3). |
| [Finding](#finding) | [Record restriction](../../claims/Yin_C_G1039_v5.md#padding) | I checked height, pole pairs, full torsion groups and the growth assertion in (4). |
| [Finding](#finding) | [Grid insertion](../../claims/Yin_C_G1039_v5.md#grid) | I checked the derivative, interpolation, positivity, moment prefix and cost of (5). |
| [Finding](#finding) | [Lehmer example](../../claims/Yin_C_G1039_v5.md#example) | I checked irreducibility, signs, (13), the determinant and the exact denominator. |
| [Finding](#finding) | [Exterior mass](../../claims/Yin_C_G1039_v5.md#horizon) | I checked (14) with the full finite range, interval endpoints and the double angle contradiction. |
| [Finding](#finding) | [Reflected indices](../../claims/Yin_C_G1039_v5.md#reflection) | I checked both halves, the midpoint, the cubic identity at zero and the uniform degree bound. |
| [Finding](#finding) | [Arbitrary integral coefficients](../../claims/Yin_C_G1039_v5.md#slots) | I checked the common field, conditional distances, Fourier coefficients, sign count and (6). |
| [Finding](#finding) | [Long grids](../../claims/Yin_C_G1039_v5.md#length) | I checked simultaneous returns, strict positivity, the choice of denominator and the attained order in (7). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1039_v5.md#limits) | I checked the square substitution, the selection hypothesis and the limits of the grid conclusion. |
| [Finding](#finding) | [C1039 v4](../../claims/Yin_C_G1039_v4.md#statement) | I used the one-sided and symmetric conclusions and the connected matrix conclusion (4). |
| [Finding](#finding) | [Varying moments](../../claims/Yin_C_G1039_v4.md#short) | I compared the two integral variance tests with the available finite indices. |
| [Finding](#finding) | [Circle limits](../../claims/Yin_C_G1039_v4.md#limit) | I checked the diagonal extraction, lifting and uniform convergence for each restriction. |
| [Finding](#finding) | [Atomic mass](../../claims/Yin_C_G1039_v4.md#atoms) | I checked simultaneous returns, the norm at zero frequency and the common exponent. |
| [Finding](#finding) | [Moving intervals](../../claims/Yin_C_G1039_v4.md#windows) | I checked the uniform remainder estimate (9) for arbitrary starting indices. |
| [Finding](#finding) | [First increase](../../claims/Yin_C_G1039_v4.md#crossing) | I checked the simultaneous choice of a frequency and the adaptation to a crossing before the cutoff. |
| [Finding](#finding) | [Squared support](../../claims/Yin_C_G1039_v4.md#coordinate) | I checked the pushforward and the spectral meaning of the squared coordinate. |
| [Finding](#finding) | [Positive splitting](../../claims/Yin_C_G1039_v4.md#split) | I checked the exclusion of a nonzero diagonal entry for the two-node matrix. |
| [Finding](#finding) | [C1039 v1](../../claims/Yin_C_G1039_v1.md#means) | I applied (4) to the shifted square of growing degree for both moment tests. |
| [Finding](#finding) | [C904 v138](../../claims/Yin_C_G0904_v138.md#discriminant) | I checked the product of the residues as context for the individual estimate. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula for fractional scalars and invariance under extensions. |
| [Finding](#finding) | [C917 v221](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the integral recurrence and the two reciprocal powers, including index zero. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#phases) | I checked the averaged relative phase inequality (3) and its use over the fixed field. |
| [Finding](#finding) | [C219 v10](../../claims/Yin_C_G0219_v10.md#bound) | I checked the absolute lower estimate for the total measure of the nontorsion unit. |
| [Finding](#finding) | [Discriminant estimate](../../claims/Yin_C_G0219_v10.md#overshoot) | I compared the absolute estimate with the discriminant parameter used to control the number of frequencies. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima among all integer polynomials and the norm descent for powers. |
| [Finding](#finding) | [C904 v226](../../claims/Yin_C_G0904_v226.md#measure) | I checked the two atomic level sets and the angular logarithmic integral. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) | I checked selection, the absence of other nontorsion poles and the bound on distinct inverse pairs. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the joint height (1) and the uniform term count and support restriction in (2). |
| [Finding](#finding) | [C147 v126](../../claims/Yin_C_G0147_v126.md#torsion) | I used the exact finite union of translated root groups for a complex Laurent polynomial. |
| [Finding](#finding) | [C904 v288](../../claims/Yin_C_G0904_v288.md#torsion) | I checked the complete group product and positivity of the averaged differences independently of its decay hypotheses. |
| [Finding](#finding) | [C345 v291](../../claims/Yin_C_G0345_v291.md#benchmark-proof) | I compared the trace quintic and the intervals with the arithmetic in v5. |
| [Finding](#finding) | [C345 v79](../../claims/Yin_C_G0345_v79.md#product) | I compared the periodic Fourier construction with the integer trace used here. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and the natural logarithm in Section 1 on pages 1–2. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation after removal of monomials at zero and the treatment of boundary roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used Part I, Section 1.2, formula (1.2) on pages 3–4 in the centered disk. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum and absolute height in Sections 1–4 on pages 322–327. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime ideal orders and residue degrees in Section 2 on page 4. |
| [Finding](#finding) | [AW15 v2](../literature/AW15/readme.md#edition) | I checked the kernel convention for attribution of Proposition 2.6, (2.16), PDF page 7. |
| [Finding](#finding) | [San20 v5](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the averaging convention on the cyclic group and the sum over its dual. |
| [Finding](#finding) | [Sanders's theorem](../literature/San20/Yin_U001.md#san20-u001) | I checked Theorem 1.1 in Section 1 on pages 1–2 for integer values, uniform norm and signed coset multiplicities. |
