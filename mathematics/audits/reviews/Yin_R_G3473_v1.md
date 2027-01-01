---
author: Yin
---
# Independent review of simultaneous interlacing and the last coefficient in C1039 v5

## Finding

At 2027-01-01T21:52 UTC I found no mathematical gap in (2)–(7) of [C1039 v5](../../claims/Yin_C_G1039_v5.md#statement) under the stated hypotheses.
For $N\mu\le1$ the minimum over each fixed admissible coefficient field and the infimum over all such fields are both $\log N+O(1)$.
I found no argument for attainment across all fields.
This intermediate review makes no Claim or Task decision.

I reviewed for Sheng Yin as a delegated Codex agent in a fresh isolated context, with no role in proof development or repair.
I checked the entire working file dated 1 January 2027, with SHA-256 `A801F3BFBD9D0D166EC93C506ABC75D0D1E2A85549BB4E676E9AB5654FAF130B`.
The hash covers the candidate alone before any later assessment or edit.
I received the fixed input, scope, objective and review instructions without development dialogue or author defenses.
I formed my first findings from the candidate and the cited mathematical arguments with assessment sections withheld.
I then checked the selected decisions, the scope of their review findings and the cited local source evidence.
I used the supplied startup and coordination facts and consulted no project memories, profiles, drafts or navigation.

### Cancellation and the two possibilities

A common monic divisor of the original integral denominator has integral roots and hence integral coefficients, as does the complementary divisor.
Monic division in the numerator and multiplication back give both directions of the integrality assertion.
An embedding preserves coprimality by the Bézout identity and preserves the multiplicities of surviving poles.
All claims about the nodes use this reduced pair, so an original trace removed in full supplies no exterior mass.
The positive residues sum to one by the leading terms and give a real numerator at every embedding by interpolation.
Its alternating signs force a simple zero in each gap, and conversely monicity fixes the signs from those zeros, including the empty set of gaps in degree one.
With $D=X^n+d_1X^{n-1}+\cdots+d_n$, multiplication at infinity gives $c_j+\sum_{i=1}^{\min(j,n)}d_i c_{j-i}$ at degree $n-1-j$, zero for $j\ge n$.
This proves triangular recovery and the recurrence also when $n=1$.

The full moment hypothesis of v4 is therefore available for integral $H$.
Its one-sided theorem collapses the support, and its symmetric theorem applied to the square leaves at most the two signs.
For opposite nodes the variance $r-c_1^2$ is positive at every embedding.
Either image of its square root is real and nonzero, so the two-by-two matrix is connected with both diagonal moment sequences integral and maximum norm equal to the largest absolute node image.
Using the smallest of the three thresholds permits v4 (4) and forces $c_1=0$, hence equal weights.
The two displayed numerators give the required residues, and multiplying by the discarded divisor works over the original field exactly with the stated field conditions.
The lift in the quadratic case is $Z^4+(2-r)Z^2+1$.

For a reciprocal unit the root formula bounds every absolute logarithm of a root modulus by $\mu$.
A real trace has a unit circle lift or a real lift, so the absolute trace is at most $2\cosh\mu$.
Conjugacy takes each retained trace to an exterior one somewhere.
A torsion trace has only torsion lifts, and opposite original traces would identify distinct roots after squaring, up to first choosing the inverse representative.
This leaves the single original pole under the hypotheses after (3).
For a Salem minimum, conjugating a power collision to the unique exterior root proves power degree preservation.
The inverse pairs are precisely the fibers of the trace map.

### Finite moments and the weight estimate

At an expanding embedding distinct inverse pairs cannot agree in $Q_j^2$ because $Q_j^2=2+Q_{2j}$ and the $2j$-th powers remain distinct.
A torsion node also has a different square from the expanding value.
The second node and positive masses make both variances nonzero, and $4j\le L$ suffices for their integrality.
With $U=2+b_{2j}$ and $\epsilon=4\sinh^2(j\mu)$, the bound $Q_j^4\le(4+\epsilon)Q_j^2$ on the supports gives variance at most $4\epsilon$ for $Q_j^2$ if $U=4$.
An endpoint $b_j=\pm2$ gives variance at most $\epsilon$ for $Q_j$.
Both possibilities violate the integer norm for small $j\mu$.

The element $b^2-2$ has degree at least half the degree of $b$ and real conjugates in $[-2,2+o(1)]$, so the two limits in (9) follow from v1 (4).
For each nonzero summand of $4-b^2$ the arithmetic mean of the absolute values is at least one.
The sum of these means is $2+o(1)$ because the two negative parts have vanishing means.
The mean of $u-1-\log u$ for either modulus $u$ thus tends to zero by the norm.
On the bounded range this controls the squared deviation from one, and boundedness also converts the small negative parts to squared error.
This would give $b^2-2\to0$ in mean square, contradicting (9).
Failure of a common degree bound for every choice of $\eta>0$ in (8) would give degrees tending to infinity with $j\mu\to0$.
Finiteness then follows from the integer coefficient bounds, giving one fixed number field for the short moments.

For $a=\alpha^{\pm l}$ the relative degree over the fixed field $F$ is at least $d/[F:\mathbb Q]$ and $h(a)=l\mu/d\le1/d$.
Each conditional phase mean in (10) is bounded by the square root of the relative mean square bound times $[F:\mathbb Q]^{1/2}$.
The unit norm gives mean absolute logarithm $2h(a)$, and the same conditioning costs at most the fixed field degree.
The logarithms have modulus at most one, so replacing phases by images costs $O_F(1/d)$.
All extensions above any given embedding occur equally often.

With the stated $r$, every positive frequency in (11) satisfies (8) since $8r\le L$ and $2r\mu\le\eta$.
Pairing $j$ with $2j$ gives $S_r\gg r$ from the minimum $7/4$ of $x^2+(x^2-2)^2$.
The square in (11) is nonnegative and contains the retained mass times $S_r^2$.
Conditional averaging fixes the coefficients, including $b_0=2$, and the second product expansion has two positive frequencies off the diagonal.
The mean right side is $O(r+r^2\sqrt{\log(2d)/d})$.
The nonzero integer discriminant bounds the parameter of C219 v10 by $\max(2,\log d)$, so $r\le\mu^{-1}=\exp(O(\sqrt{\log(2d)}))$ and the second term is $o(r)$ along shrinking inputs.
Thus $r\asymp W$ gives the first bound of (3).
The product formula at $H(t)\ne0$ and concavity of the logarithm give $-B_f(H)\le\mathbb E\log|\sigma D'(t)|+\log\mathbb E(\sigma w_t)$.
For bounded $W$, including $L=0$, the weight bound by one and the integral nonzero derivative norm suffice.

### Selected records with torsion nodes

The minima include constants and nonmonic competitors.
The strict drop and the norm descent of C933 v35 preserve the full degree of every positive power on the shrinking tail.
Indeed a drop to $E=\mathbb Q(\alpha^k)$ would give the lower degree unit $\gamma=N_{\mathbb Q(\alpha)/E}\alpha$ of positive total measure $\mu/[E:\mathbb Q(\gamma)]$.
The real trace condition and the strict comparison at $\lfloor\sqrt d\rfloor$ are separate hypotheses.
Selection among unrestricted records gives no selection among a prescribed real trace subsequence.

The two lifts have constant term one, and a common nonzero root would give a common trace root.
Thus the actual nontorsion pole pairs are exactly the retained traces, even with endpoint torsion poles.
Integral substitution bounds the joint finite part by $B_f(H)$, and the nontorsion roots of each conjugate denominator occur once in the original orbit, giving $m(G^\sigma)\le\mu$.
For $H/D=s$ the monic level polynomial is $D-H/s$, so the sum of its roots exceeds the sum of the poles by $1/s$.
Strict decrease between poles identifies this difference with the length of the positive tail.
Reflection gives the other tail, including the kernel sign change from AW15.
The arcsine density converts the two lengths to an $O(e^{-u/2})$ tail at logarithmic level $u\ge0$.
This yields a uniform joint height bound, so C904 v310 (2) applies with fixed height ceiling on the specified selection and gives $O_B(1)$ original pairs.

C904 v284 (2) gives a nonzero sparse $V$ of width $O_B(n)$ because the two supports lie in $[0,2n]$.
Coprimality forces each torsion lift into its zero set.
The union in C147 v126 precedes inclusion–exclusion and works with complex coefficients.
Each complete set has size at most the width by clearing the least exponent.
After adjoining its points, each mean $\mathbb E\log|\sigma(\alpha-\xi)|$ is nonnegative by integrality and nonvanishing.
This permits overcounting overlaps, and doubling covers both coincident lifts at each endpoint.
The factor $\alpha^{-1}$ has mean log modulus zero.
A complete set contributes at most $\log 2+a\mu/d$ by multiplying to $\alpha^a-\omega$.
This estimate requires no smallness of $n\mu/d$.
The other original differences have bounded logarithmic means by their integral norms and bounded images.
Combining these estimates with (3) gives (4) also for empty torsion support, and $L\to\infty$ makes $\log W$ diverge so the additive constant is absorbed.

### Grid construction and the example

Differentiating $Q_N(2\cos\theta)$ gives the alternating derivative with magnitude $N/\sin\theta_i$.
The divided derivative is monic integral by its recurrence, and the sums over the $2N$ lifts vanish at frequencies $1$ through $2N-1$.
This gives squared norms $1,2,\ldots,2$ and the cardinal polynomial (12).
The bounds $2$ at compact images and $2\cosh 1<4$ when $N\mu\le1$ follow termwise.
No conjugate of $t$ is a torsion trace.
For $N\mu\le1$ the indicated residues of (5) are therefore positive and sum to one, and the nonzero perturbation has all conjugate moduli below one.
Adding the integral constant of the base polynomial preserves nonintegrality and the cost is at most $\log(4N)$.

A constant perturbation starts at $X^{-N-1}$ in the quotient and preserves all moments through $N-1$.
For the prescribed moments the square has degree at most $2r\le N-1$ and integral $2S_r(T)$ by orthogonality.
I read the comparison after (12) for general integral moments as the upper bound $O(1/N)$ on the mean weight when $N\mu\le1$.
There is no matching lower bound for each numerator, since dividing the perturbation in (5) by any positive integer preserves positivity and makes that weight arbitrarily small.
The particular choice (5) attains weight $1/(4N)$.
Here $W=N$ and the bounded images of $D'(t)=Q_N(t)$ give the short grid cost by (3), with bounded $N$ covered by nonnegativity.

I recomputed the degree-ten lift, polynomial remainders, identity (13) and all five multiplication rows by exact integer arithmetic.
Over the binary field the values at zero and one are one and the irreducible quadratic leaves remainder $X$, excluding every proper factorization of the monic quintic.
The three negative values, remainder $X+2$ at the two intervening roots and $16^5 S(33/16)=1604529$ give five disjoint sign changes.
At a compact conjugate the negative discriminant prevents a square in the totally real trace field, proving degree ten and the claimed Salem signature.
The strict inequality $2\cosh(1/4)>33/16$ permits $N=4$.
I obtained determinant $+1$ by signed permutation expansion.
Thus a fully integral numerator would give an integral weight strictly between zero and one at every embedding, contrary to its nonzero integer norm.
The unit divided by $16$ in (5) has denominator ideal $(16)$ in every extension, giving exactly $\log 16$.

### The last integral index and reflection

Failure of a uniform bound in (6) for arbitrarily small $\mu$ forces a sequence with $\mu\to0$ and $N\to\infty$.
Along it each fixed positive index eventually satisfies (8).
After diagonal selection the limiting moments belong to one finite set.
The exterior replacement error tends to zero uniformly at fixed indices, and uniqueness from trigonometric approximation gives uniform weak convergence within each embedding type.
The simultaneous returns in v4 concern the limiting atoms and finitely many shifts of the atomless parts at a time.
The resulting doubled atomic masses are images of one integral element in $[0,2]$ at every embedding.
The norm after subtracting one and the exclusion of two leave common mass zero or one half.
In the latter case finiteness turns convergence of the doubled atomic moments to one into equality at a common exponent $l$.

The image of the atomless part under the power map is atomless by finite fibers.
Choosing symmetric arcs that shrink sufficiently slowly leaves complementary measures converging uniformly within each type to the atomless remainder.
For these complementary measures, v4 (9) follows by bounding the geometric sum outside balls of radius $M^{-1/2}$ for intervals of length $M$.
A positive lower bound on the mass of shrinking balls would give an atom at a subsequential limit of their centers.
A failure of (14) gives an excess above $2a$ at $L/l$.
The bound on the logarithmic derivative of $F_\sigma+2$ keeps the excess above $a$ at $\lfloor L/l\rfloor$ eventually.
The first crossing $J$ therefore tends to infinity within the integral range, with overshoot $o(1)$.
Windows of diverging length and vanishing oscillation can be chosen inside $[0,J]$ even at either end.
Averaging the sum of the two squared errors selects one index $k$ for the designated embedding and the embedding mean together.
At that index $|\sigma b_{lk}|\le2+a+o(1)$ and the polynomial $x(x^2-1)$ has supremum in modulus below $1/2$ on $[-1,1.1]$.
Its bounded derivative controls the mean error, so the integer norm forces $b_{lk}$ to be zero or a signed one.
The nearest value remains $2w$ from index zero through $J$ because the three possibilities are separated and the steps are uniformly small.
Zero atomic mass is incompatible with the crossing.
For mass one half the lower bound $2(1-a/4)^2-1=1-a+a^2/8$ from the normalized arc variance strictly exceeds the required limit $1-a$.
This proves (14) using only integral indices through $L$.

The monotone exterior error now bounds every conjugate of every $b_j$ through $N-1$ by $2+o(1)$ in modulus.
For compact $T$ the reflected square differs from the true second moment by at most $4\sigma w_t$, including the middle index where $Q_N$ vanishes on the grid.
The mean weight tends to zero by (3), and bounded exceptional images have proportion $1/m\to0$.
Both negative parts in the splitting are therefore small in mean.
At a compact embedding the strict inequality $|Q_k(T)|<2$ for positive $k$ gives $h_j\ne0$, with $h_j=2$ at the middle index.
Along any sequence of diverging degrees (9) now forces $v_j=0$ eventually.
An exterior variance excludes the lower half and $b_j^2=2$ excludes the midpoint.
In the upper half $b_{2N-2j}$ must itself have diverging degree, forcing $j<3N/4$ eventually.
Then $k=|3j-2N|<N/2$ and $Q_{3j}=-Q_k$ on the grid, including the value $-2$ at $k=0$.
On compact images the derivative bound for $Q_3$ times the standard deviation controls the error by $O(\sqrt{\sigma w_t})$, with another $O(\sigma w_t)$ for the displaced node.
Averaging uses (3) and bounded exceptional images, so the norm gives $Q_3(b_j)=-b_k$.
The degree is at most three times the bounded lower-half degree, a contradiction.
This proves uniform finiteness by the coefficient bounds.

### The free coefficients and the dependence on length

Division gives $H=(X-t)A+c$ with $A$ integral and $c=H(t)\ne0$.
Since $c-H(0)=tA(0)$ is integral, each finite maximum with one agrees for $H,H(0),c$, also if $H(0)=0$.
Triangular recovery from $A/Q_N$ places $A$ in the fixed field generated by the bounded list of moment values.
The argument allows $t$ and individual grid nodes to lie outside this field.
For a fixed restriction $\tau$, each extension has the same numerical set of grid points because $Q_N$ is rational.
By (10) the conditional mean of $(T-s_i)^2$ is $2+s_i^2+o(1)$ uniformly, and the exterior contribution is $O([F:\mathbb Q]/m)$.
Thus a compact extension at distance at least one exists for each $\tau,i$ separately.
There $|\sigma c|\le2$, so (15) gives $p_{\tau,i}\ge-2/N$.
Since the residues sum to one and their negative parts sum to at most two, their moduli sum to at most five.

The trace gives integral values up to $N-1$, while vanishing at $N$, evenness and sign reversal after $2N$ cover the entire group of order $4N$.
The $2N$ distinct characters give Fourier algebra norm at most $10[F:\mathbb Q]$ with the normalized transform.
Sanders's theorem thus gives at most a fixed number $C$ of signed congruence indicators, counting repetitions.
For modulus $q$ the nonzero coefficients have magnitude $1/q$ on multiples of $4N/q$.
A spacing above $2J$ meets at most one odd frequency in the run of $J=2C+2$ indices.
The remaining coefficients are bounded by $2J/(4N)$ each.
Off at most $C$ exceptions the small sum over embeddings and the individual lower bounds give (16) for every embedding.

On one side of a compact angle there are $J$ consecutive points for large $N$, with $C+1$ adverse signs in (15).
At least one avoids the exceptions, and the cosine remainder divided by $\sin\theta_i\ge1/N$ gives (17) even near either endpoint.
At the exterior image the first $J$ angles at least $\mu$ have sine comparable to $\mu+1/N$ and trace distance $O((\mu+1/N)^2)$.
The same sign count gives $|\sigma c|\ll\mu+1/N$ there.
Its proportion is exactly $1/m$ even over enlarged fields.
Averaging the logarithms and using $B_f(c)\ge-\mathbb E\log|\sigma c|$ yields precisely (6).
In each fixed field containing the input, (5) makes the short grid class nonempty and the positive integer ideal norms have a least member.
Across fields the same uniform bounds give $\log N+O(1)$ for the infimum, since the upper example already lies over the trace field.

For (7) there are more distinct coefficient sums than the at most $R^m$ boxes, and the compact side lengths are $O_t(R^{-1/(m-1)})$.
Squaring the nonzero difference and dividing by $q$ gives positive images bounded by a constant times $1/C_t$ outside and $1/(C_t Y)$ inside, with constants depending on $t$.
The finitely many centers have bounded exponents, so subtraction from $\lfloor2Y\rfloor$ gives a simultaneous return in $[Y,2Y]$ with every compact $Q_N(t_i)>1$.
The compact margin exceeds $1/(2N)$ by (12), and the exterior margin is at least $2\mu$ by $\mu^2+\sin^2\theta_j\ge2\mu\sin\theta_j$.
Thus one sufficiently large $C_t$ gives strict positivity at all embeddings.
Only the constant changes, and $\log q=(1-1/m)\log N+O_t(1)$ bounds the cost from above.
For fixed $t$ in the range of (6) this matches its logarithmic slope along those lengths.
The construction allows arbitrarily large lengths for each fixed input and gives no uniform control of the error as $t$ varies.
It makes no assertion for every length.
Choosing the lengths separately also justifies the conditional observation about a shrinking Salem sequence.

### Evidence and limits

The fifteen cited physical Claim versions each select a proved decision with independent review coverage of the passages used.
I checked the precise interfaces and the comparison passages below, without recursively reviewing all proofs behind the accepted inputs.
I found no circular use of v5 or unresolved source issue affecting these deductions.
The Den09 unit supplies probability normalization and derives the root formula from the centered Hay59 formula after removing a monomial at zero.
This includes circle zeros, multiplicity and the leading coefficient.
Smy08 gives $h(\alpha)=\mu/d$ for the roots here and avoids the height discrepancy recorded in Den09.
The BGH21 integer valuations give exactly the negative minimum coefficient order truncated below at zero for each denominator exponent.
The relative ramification and residue degrees and the equal embedding counts preserve the normalization under extension.
AW15 identifies the level identity, whose finite case has a local proof.
I accepted San20 Theorem 1.1 at the recorded statement and applicability level.
I did not re-audit the original external proofs.
The grid obstruction and the selected record estimate leave open both alternatives for total natural logarithmic Mahler measure on all nonzero integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1039 v5 context](../../claims/Yin_C_G1039_v5.md#origin) | I checked the one-coordinate motivation and the comparison with a product over a full orbit. |
| [Finding](#finding) | [C1039 v5 statement](../../claims/Yin_C_G1039_v5.md#statement) | I checked (1)–(7), the field conventions, thresholds, uniformity, attainment scope and all quantifiers. |
| [Finding](#finding) | [C1039 v5 cancellation](../../claims/Yin_C_G1039_v5.md#reduction) | I checked monic division, residues, triangular recovery, the matrix argument and both converse cases. |
| [Finding](#finding) | [C1039 v5 short moments](../../claims/Yin_C_G1039_v5.md#short) | I checked (8)–(9), the two variances, the two excluded values and uniform finiteness. |
| [Finding](#finding) | [C1039 v5 retained weight](../../claims/Yin_C_G1039_v5.md#weight) | I checked conditioning in (10), the square in (11), bounded windows and both parts of (3). |
| [Finding](#finding) | [C1039 v5 torsion nodes](../../claims/Yin_C_G1039_v5.md#padding) | I checked the extra selection, actual poles, joint height, complete torsion sets and (4). |
| [Finding](#finding) | [C1039 v5 grid](../../claims/Yin_C_G1039_v5.md#grid) | I checked (5), (12), all conjugate signs, the perturbation, its cost and the weight upper bounds. |
| [Finding](#finding) | [C1039 v5 degree ten](../../claims/Yin_C_G1039_v5.md#example) | I checked the Salem minimum, the unit identity (13), the determinant sign and exact cost. |
| [Finding](#finding) | [C1039 v5 exterior term](../../claims/Yin_C_G1039_v5.md#horizon) | I checked the finite crossing through the last integral index and both contradictions proving (14). |
| [Finding](#finding) | [C1039 v5 reflected indices](../../claims/Yin_C_G1039_v5.md#reflection) | I checked all three cases of the reflected square and the cubic argument including index zero. |
| [Finding](#finding) | [C1039 v5 free coefficients](../../claims/Yin_C_G1039_v5.md#slots) | I checked (15)–(17), the common field, the exceptional fraction and the precise loss in (6). |
| [Finding](#finding) | [C1039 v5 large grids](../../claims/Yin_C_G1039_v5.md#length) | I checked the box count, simultaneous return, strict signs and the fixed-input slope in (7). |
| [Finding](#finding) | [C1039 v5 scope](../../claims/Yin_C_G1039_v5.md#limits) | I checked the lifted square substitution and limits on the implications for unrestricted inputs. |
| [Finding](#finding) | [C1039 v4 rigidity](../../claims/Yin_C_G1039_v4.md#statement) | I checked both interval hypotheses and the two-coordinate use of (4) with the common threshold. |
| [Finding](#finding) | [C1039 v4 squared support](../../claims/Yin_C_G1039_v4.md#coordinate) | The pushforward preserves integral moments and detects either sign of expansion. |
| [Finding](#finding) | [C1039 v4 diagonal](../../claims/Yin_C_G1039_v4.md#split) | The positive splitting obstruction applies to the variance and a nonzero squared first moment. |
| [Finding](#finding) | [C1039 v4 variances](../../claims/Yin_C_G1039_v4.md#short) | I checked which moments of the infinite sequence are needed through index four times the frequency. |
| [Finding](#finding) | [C1039 v4 circle limits](../../claims/Yin_C_G1039_v4.md#limit) | I checked (6), the fixed field, the diagonal selection and uniformity for each restriction. |
| [Finding](#finding) | [C1039 v4 atom masses](../../claims/Yin_C_G1039_v4.md#atoms) | I checked common returns, the norm after subtracting one and the exponent collapsing every atom. |
| [Finding](#finding) | [C1039 v4 intervals](../../claims/Yin_C_G1039_v4.md#windows) | I checked (9) for complementary measures and arbitrary starting indices. |
| [Finding](#finding) | [C1039 v4 crossing](../../claims/Yin_C_G1039_v4.md#crossing) | I checked the norm polynomial and arc variance with the new finite endpoint and threshold. |
| [Finding](#finding) | [C904 v138 orbit comparison](../../claims/Yin_C_G0904_v138.md#discriminant) | The product of residue weights over the full orbit is the resultant modulus divided by the discriminant modulus. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked extension factors, both complex embeddings and the product formula for the finite cost. |
| [Finding](#finding) | [C917 v221 trace recurrence](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the initial values and the reciprocal power identity by induction. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, the reciprocal tail and the norm descent for powers. |
| [Finding](#finding) | [C1039 v1 two moments](../../claims/Yin_C_G1039_v1.md#means) | I checked (4) for the integral element whose conjugates are the squared moments minus two. |
| [Finding](#finding) | [C904 v271 relative phases](../../claims/Yin_C_G0904_v271.md#phases) | I checked (3) for the two signed powers over a fixed field and the conditional error. |
| [Finding](#finding) | [C219 v10 discriminant](../../claims/Yin_C_G0219_v10.md#bound) | The first lower bound controls the window length for a nontorsion algebraic integer. |
| [Finding](#finding) | [C904 v284 sparse pair](../../claims/Yin_C_G0904_v284.md#statement) | I checked the height in (1) and the term count and support differences in (2) over a varying field. |
| [Finding](#finding) | [C904 v284 support](../../claims/Yin_C_G0904_v284.md#lifting) | I checked the connected component translation that controls the exponent span. |
| [Finding](#finding) | [C904 v226 level sets](../../claims/Yin_C_G0904_v226.md#measure) | I checked the positive atomic identity, both tails and the arcsine estimate. |
| [Finding](#finding) | [C904 v310 pole count](../../claims/Yin_C_G0904_v310.md#statement) | I checked (1)–(2) for the actual inverse pairs with unrestricted torsion and a fixed height ceiling. |
| [Finding](#finding) | [C904 v310 degree comparison](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the smaller-degree contradiction under the strict selection inequality. |
| [Finding](#finding) | [C147 v126 torsion zeros](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the exact union of translated root groups for a sparse complex Laurent polynomial. |
| [Finding](#finding) | [C904 v288 complete sets](../../claims/Yin_C_G0904_v288.md#torsion) | I checked the use of nonnegative means and distinguished the earlier small-height hypothesis. |
| [Finding](#finding) | [C345 v291 Lehmer comparison](../../claims/Yin_C_G0345_v291.md#benchmark-proof) | I checked the quintic, its lift and the isolating intervals as benchmark data. |
| [Finding](#finding) | [C345 v79 periodic comparison](../../claims/Yin_C_G0345_v79.md#product) | I checked the finite cyclic coset interpretation and the distinct use of a field trace in v5. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the logarithmic convention in arXiv v1, section 1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation including the monomial, boundary zeros and leading coefficient. |
| [Finding](#finding) | [Hay59 Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary convention in Part I, section 1.2. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by the degree of the primitive integer minimum in arXiv v2, pages 322–327. |
| [Finding](#finding) | [BGH21 valuations](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal exponent and absolute norm in arXiv v5, section 2. |
| [Finding](#finding) | [AW15 attribution](../literature/AW15/readme.md#edition) | I checked the kernel convention for Proposition 2.6, equation (2.16), on page 7 of arXiv v2. |
| [Finding](#finding) | [San20 Fourier transform](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the normalized average and the sum over characters in arXiv v5, section 1. |
| [Finding](#finding) | [San20 signed indicators](../literature/San20/Yin_U001.md#san20-u001) | I checked the integer-valued hypothesis and uniform signed sum in Theorem 1.1 at statement level. |
| [Finding](#finding) | [C1039 v4 decision](../../claims/Yin_C_G1039_v4.md#decision-one-coordinate-and-the-scalar-square-exception) | I checked the proved selection and the scope of R3458 v1 and R3459 v1 for both intervals and the diagonal conclusion. |
| [Finding](#finding) | [C904 v138 decision](../../claims/Yin_C_G0904_v138.md#decision-signed-unit-interlacer-supply-reviewed) | I checked the proved selection and the scope of R562 v1799 for the full orbit residue product. |
| [Finding](#finding) | [C904 v313 decision](../../claims/Yin_C_G0904_v313.md#decision-whole-blocks) | I checked the proved selection and the scope of R2875 v1 for the normalization at all places. |
| [Finding](#finding) | [C917 v221 decision](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | I checked the proved selection and the scope of R1927 v1 for the trace recurrence. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the proved selection and the scope of R1890 v1 for strict records. |
| [Finding](#finding) | [C1039 v1 decision](../../claims/Yin_C_G1039_v1.md#decision-connected-hermitian-matrices-over-varying-fields) | I checked the proved selection and the scope of R3442 v1 and R3443 v1 for the two limiting moments. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I checked the proved selection and the scope of R2177 v1 for relative phases. |
| [Finding](#finding) | [C219 v10 decision](../../claims/Yin_C_G0219_v10.md#decision-simultaneous-twists-and-overshoot) | I checked the proved selection and the scope of R1463 v1 for the discriminant bound. |
| [Finding](#finding) | [C904 v284 decision](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows) | I checked the proved selection and the scope of R2221 v1 for the sparse pair and its support. |
| [Finding](#finding) | [C904 v226 decision](../../claims/Yin_C_G0904_v226.md#decision-weak-pencil-record-drops-adopted) | I checked the proved selection and the scope of R562 v1942 for level sets. |
| [Finding](#finding) | [C904 v310 decision](../../claims/Yin_C_G0904_v310.md#decision-selected-poles) | I checked the proved selection and the scope of R2866 v1 for the pole count on selected records. |
| [Finding](#finding) | [C147 v126 decision](../../claims/Yin_C_G0147_v126.md#decision-cyclotomic-free-sparse-corrections) | I checked the proved selection and the scope of R1379 v1 for torsion zeros. |
| [Finding](#finding) | [C904 v288 decision](../../claims/Yin_C_G0904_v288.md#decision-cost-of-a-phase-on-a-subspace) | I checked the proved selection and the scope of R2226 v1 for summation over complete torsion sets. |
| [Finding](#finding) | [C345 v291 decision](../../claims/Yin_C_G0345_v291.md#decision-cyclotomic-comparison-encoding-reviewed) | I checked the proved selection and the scope of R562 v291 for the Lehmer comparison. |
| [Finding](#finding) | [C345 v79 decision](../../claims/Yin_C_G0345_v79.md#decision-bounded-field-torsion-interlacing-reviewed) | I checked the proved selection and the scope of R562 v79 for the comparison with periodic moments. |
