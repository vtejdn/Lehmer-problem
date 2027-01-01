---
author: Yin
---

# Independent review of small height quotients and approximation at inverse pairs

## Finding

I found no mathematical gap in the full argument of [C904 v344](../../claims/Yin_C_G0904_v344.md#statement), including (1)–(16), the three examples and the conditional implication in the final section.
In both support regimes, height at most $C\mu$ forces the original Laurent polynomials to differ by a signed monomial factor.
The exact infimum allows one common nonzero trace field multiplier, and the two stated limiting values follow under the respective hypotheses on the proportions of conjugates.
The existence of a sufficiently accurate approximation on shrinking strict records remains open in this argument.
This review concerns the intermediate claim alone and gives no Task verdict.

At 2027-01-01T08:23 UTC I reviewed the working file for Sheng Yin (Yin) as a delegated Codex reviewer in a fresh isolated context.
The SHA-256 of the entire file was `983159B6B7693B23F345D88E2A4FC395D59D54F12A683F698A9162E4347150ED`.
I took no part in developing or repairing the proof and received no development dialogue or author defense.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories and prior findings withheld.
I then checked the relevant fixed decisions, their review evidence and the cited local source inspections at the interfaces used below.

### Measures, degrees and frequencies

For a degree $j$ competitor with $m\le\log 2$, the absolute coefficient bounds $2\binom ji$ follow by including the leading coefficient in every term of the root expansion.
The constant two supplies this ceiling, so the positive minimum through each degree exists and convergence of these minima to zero forces strict drops at unbounded degrees.
At a drop below the ceiling, content and leading coefficient have absolute value one, removal of a zero root is impossible and the nonzero constant coefficient has absolute value at most $e^\mu<2$.
A proper factorization would give a lower degree factor of positive measure at most $\mu$.
For the real root $\theta_0>1$ of $X^3-X-1$, eventually $e^\mu<\theta_0$, so Smyth's theorem applies to the monic irreducible polynomial whose roots are distinct from zero and one.
The inverse pairs have no fixed points, giving even degree and constant term one.

For $L=\mathbb Q(\alpha^q)$ with $q\ne0$, all extensions of a given embedding of $L$ agree on the modulus of $\alpha$.
Thus the unit $b=N_{K/L}\alpha$ satisfies $\mu=[L:\mathbb Q(b)]m(P_b)$ by summing positive logarithms over each fiber.
A proper $L$ contradicts strict minimality even if $m(P_b)=\mu$.
This verifies the full power degree assertion for both signs of $q$.

The height formulas count the leading coefficient of a primitive minimum and both embeddings of a complex pair.
Reversal preserves height, and the two archimedean positive parts bound the mean absolute logarithmic radius by $2h(t)$.
The local formula gives subadditivity for products and homogeneity for powers, including elements with denominators.
In C345 v987 the primitive minimum of nonzero $t$ has nonzero constant term, degree $D$ and a single squarefree layer.
The ordered off-diagonal distances give the leading coefficient contribution $2(D-1)\log |a|$ through the nonzero integral discriminant.
Damping costs at most $1/D$ per such pair, and the diagonal costs at most $D\log(2D)$.
Keeping the first harmonic in (1) there and dividing by $D^2e^{-2/D}$ gives the displayed squared bound before (6).
Replacing the folded modulus $e^{-|\log|\sigma t||}$ by one costs at most $2h(t)$ in the mean.

Voutier gives $1/\mu=O(\log^3(3d))$, hence $\log(2d)/\sqrt d=o(\mu)$.
For $|q|\le(2C+1)d$, the heights of $\alpha^q$ and $y\alpha^q$ are at most $(2C+1)\mu$ and $(3C+1)\mu$, respectively.
This gives (7) for the stated degrees since averaging in $K$ repeats every conjugate equally often.
Two mixed degrees strictly below $\sqrt d$ would give a compositum of degree below $d$ containing a power with nonzero exponent and full degree.
This argument includes zero among the possible exceptional frequencies.
For a nontorsion exception, Voutier in the individual degree and the rational lower bound $\log 2$ force that degree to infinity uniformly, so (6) gives $o(1)$.
For torsion, excluding signed powers removes orders one and two.
Inclusion and exclusion leaves only the possible order-one sum among the sums over all roots of divisor orders.
The absolute primitive sum is at most one, giving (8) even at orders three and six.

### Arc estimates and radial errors

With $l=\lfloor d^{1/6}\rfloor$, summing (6) for the small powers costs $O(l\sqrt{(l\mu+\log(2d))/d})=O(d^{-1/4})$.
The Fejér mass outside angular distance $\delta=d^{-1/12}$ is $O(1/(l\delta))$.
The enlarged arc captures mass at least $1-O(1/(l\delta))$ from the kernel centered at each atom in the original arc.
Applying the same argument to the complement gives (9) for all endpoint conventions.

A bounded quotient extends analytically in the angle through each denominator zero by comparing orders of vanishing.
Each real component has derivative numerator of degree at most $4W$ after rationalization, giving at most $8W$ zeros unless it vanishes identically.
Splitting also at the denominator zeros gives variation $O(W)$.
For $l=\lfloor M/2\rfloor+1$, the normalized square has degree $2(l-1)\le M$ and is bounded by a constant times $\min(l,l^{-3}|t|^{-4})$.
Integration on either side of $1/l$ yields first absolute moment $O(1/M)$.
Translation then gives the Haar error, and integration against cumulative mass differences costs at most $2\Delta\operatorname{Var}(H)$ since $|H-H_M|$ is absolutely continuous.
The kernel is nonnegative with mass one, so each coefficient is bounded by $\int |H|\,d\nu$ and orthogonality gives the squared bound in (10).

The mean of the quantity compared with $\mu^{1/3}$ in the proof of (12) is at most $2(1+C)\mu$.
There are at most $2RW$ roots to exclude, and the disk arcs have length $O(d^{-1/4})$.
Using $|U_\sigma|^2\le2R$, the combined loss is $O_C(R\mu^{2/3}+R^2 Wd^{-1/12})=o(1)$, even at $R=O_C(\mu^{-1/2})$ and $W=O(1/\mu)$.
The two terms are bounded in order by $\mu^{1/6}$ and $d^{-1/12}\log^6(3d)$.
Elsewhere every root factor changes relatively by at most $2\mu^{1/3}d^{-3/4}$, so multiplication costs $O(W\mu^{1/3}d^{-3/4})$ independently of the coefficients.
The remaining radial factors differ from one by $O_C(\mu^{1/3})$ since $n_i\le2Cd$.
The rational coefficients are fixed by every embedding, so subtracting the embedded relation and dividing by $\sqrt L$ leaves $O_C(\sqrt R\,\mu^{1/3})$.
This also handles zero entries and nonzero constants, with all zeros of $L$ already covered by the exclusion.

### The mixed term and the two support regimes

The products $D_i\overline{E_j}$ have frequencies between $-W$ and $W$.
Dividing by $L$ gives a matrix of trace one and sum of squared moduli one, including the removable values by continuity.
At a zero of $L$ the extension of (13) costs at most $2R$ with $v_\sigma$ fixed, so its contribution to the error is $O(R^2Wd^{-1/12})$.
The mixed term in (13) takes minus twice the real part of the sum of $v_\sigma z^{n_i-n_j}B_i\overline{A_j}/L$.
Equation (10) costs $O(R^2W/M+R^2W\Delta)$ with an absolute constant.
The squared coefficient sum over all entries is at most one, so the absolute sum is at most $2R\sqrt{2M+1}$ before the factor two.
Each frequency $q=n_i-n_j+k$ lies in the range of (7) for $M\le d$, and separation excludes zero from the unmixed off-diagonal terms.

For each pair contributing at $q_*$, the only eligible $k$ is $q_*-n_i+n_j$.
Repetition of either index would put two distinct centers at distance at most $2M$.
Consequently twice the sum of $|B_i||A_j|$ over eligible pairs is bounded by $L$ pointwise.
After division and integration, (10) bounds the exceptional coefficient mass by $1/2$.
The loss including the factor two is at most $2(1/2)(1/2+o(1))=1/2+o(1)$.
The other terms cost $O_C(R\sqrt{M\mu})$, proving (14) with leading constant one when all $B_i$ vanish.

Each greedy group exhausts the remaining positions of a covering interval.
There are at most $R-1$ successive gaps for $R$ disjoint ranges $(T_j,T_{j+1}]$, including the case of one group.
Merging at the lower endpoint of an empty range gives span at most $w+(R-1)T_j\le RT_j$ and strict separation above $T_{j+1}$.
Since $T_{j+1}\ge8$, the floor gives $T_{j+1}/4\le M\le T_{j+1}/2$.
Condition (2) ensures $R\le\mu^{-1/2}$, $W=RT_j\le T_R\le1/\mu$ and $2\le M\le d$ eventually.
Thus $R^2W/M\le4/a$ and $R\sqrt{M\mu}\le\sqrt{\eta_C/2}$.
Choosing the absolute integer $a$ first and then $\eta_C\le1$ makes the two errors at most $1/8$ each.
The resulting lower bound $1/4-o(1)$ contradicts (12) uniformly.

Shifting all exponents together preserves the relation since $\alpha\ne0$.
The single polynomial argument works up to span $2Cd$ with $R=r$, so both evaluations in the quotient are nonzero.
The mixed argument excludes every value outside the signed powers.
For $y=\epsilon\alpha^k$ the height is $|k|\mu/d$, forcing $|k|\le Cd$.
The difference $F-\epsilon X^kG$ has span at most $2Cd$ when nonzero and uses at most $2r$ intervals, so the single polynomial argument forces the Laurent identity without any cancellation assumption.
For fixed $r$, taking $w=\lfloor c/\mu\rfloor$ retains all integer spans and gives $w\ge1$ eventually.
For fixed $w$ and $H=\log(1/\mu)$, the logarithm of $R^2w(aR^3)^R$ is at most $(6b+o(1))H$ when $R=2r\le2bH/\log H$, proving the claim for $b<1/6$.

For the cardinality bound the constant entries make $L>0$ constant and the exact frequency difference replaces the interval of eligible frequencies.
Distinct positions alone give the same matching, including at $q_*=0$.
With $R=2|S|$ the absolute coefficient sum is at most $2R$ before the factor two.
The ordinary error is $O_C(R\sqrt\mu)$, so a fixed sufficiently small $b_C\le1/2$ leaves a positive margin in every case of $|S|\le b_C/\sqrt\mu$.
This includes the difference after a signed shift, which uses at most $2|S|$ positions.

### Phases and the infimum over one trace field element

Reciprocity gives a nonidentity involution over $K_0$, and the quadratic equation for $\alpha$ gives $[K:K_0]=2$.
The traces distinguish the $d/2$ inverse pairs because each trace determines its quadratic.
The half coefficient at the center gives $A(\beta^{-1})=-\beta^{-d}A(\beta)$.
The constant term of $A$ is one and its degree is below $d$, as are the degrees of the nonzero $U,V$ eventually.
Thus $r_\beta/r_{\beta^{-1}}=v_\beta=-\beta^{-d}B(\beta)/B(\beta^{-1})$ for every allowed multiplier.

The radial estimates for the individual entries apply to $U,V$ without the vanishing relation.
Inversion permutes the embeddings, so discarding both exceptional sets costs $o(1)$.
On the remainder, $|\beta|^{-d}=1+O(\mu^{1/3})$ and the circle numerator and denominator of $H_j$ are conjugates up to the sign.
Their Laurent degrees after taking powers are at most $jw$.
This proves convergence of $|v_\beta|$ to one in probability and permits replacing its phase power by $z^{-jd}H_j(z)$ in the mean.
For fixed $j$ and $M=\lfloor\sqrt{w/\mu}\rfloor$, both $jw/M$ and $\mu M$ are $O_j(\sqrt{w\mu})$, while $jw\Delta=o(1)$ and $M=o(d)$.
All shifted frequencies are nonzero and of size $O_j(d)$.
The squared coefficient bound in (10) gives mean $O_j(\sqrt{M\mu})$ after smoothing.
This proves (15) uniformly for the given width sequence and gives (3) by taking the real part at $j=1$.

Negative moments follow by conjugation and each continuous test can first be approximated uniformly by a fixed Fejér mean.
The factor $2|v_\beta|/(1+|v_\beta|^2)$ is bounded by one and tends to one in probability, hence also in mean.
Taking the real part and its negative part gives (16), since integrating $-\cos t$ on $[\pi/2,3\pi/2]$ with probability arclength gives $1/\pi$.

Completing the square for a pair $p,q$ gives the unconstrained optimizer $\overline{p+q}/(|p|^2+|q|^2)$ and sum $1-g_\beta$.
For a real trace this optimizer is real, since the two extensions are real or conjugate.
On the circle the two errors coincide for real $t$, and truncation of the sum at two preserves the minimum, even for $p=-q$.
Off the circle a real trace forces $\beta$ real, since the imaginary part of the trace is $(|\beta|-|\beta|^{-1})\Im\operatorname{ph}(\beta)$.
Thus $t=1/p$ is allowed locally in either off-circle case and costs at most one.
Any clipped term costs one and pairs without clipping cost at least $1-g_\beta$, so the minimum is exactly $\min(1,1-g_\beta)$.

Minimizers can be chosen conjugately at conjugate nonreal traces even if the pair order reverses.
Uniqueness of interpolation at the $d/2$ distinct traces then gives a real polynomial of degree below $d/2$.
Approximating its coefficients by nonzero rational coefficient vectors gives nonzero field elements by the degree of the trace, even when every limiting coordinate is zero.
Continuity for this fixed record proves simultaneous approximation of the local minima with no height bound on the multiplier.
This establishes the infimum even when the minimizing data cannot be attained.
Both $g_\beta$ and the off-circle indicator are invariant under inversion, so averaging the pair sums introduces the factor $1/2$ in (4).
The restricted negative part lies between zero and the full mean $1/\pi+o(1)$, yielding (5).
It tends to zero for $o(d)$ off-circle conjugates and to $1/\pi$ for $o(d)$ on-circle conjugates by boundedness.
Inversion of the multiplier is a bijection of $K_0^\times$.

### Cyclotomic and nonmaximal orders

For $d=2^k\ge2$, the odd powers of $\zeta$ give the $d$ conjugates.
Orthogonality makes the sum of squared embedding moduli equal to $d$ times the squared coefficient norm in the power basis.
Hence the order has exactly $2d$ roots of unity.
Here $\zeta^d=-1$ accounts for the two-term relation, degree drop and mean at frequency $d$, while $A=B=u=1$ gives zero error.

For the product of the first several odd primes, $N/d$ dominates the odd harmonic sum through the largest prime used.
Every $m(q)$ is odd and squarefree, so $\varphi(m(q))\ge\sqrt{m(q)}$, also for $m(q)=1$.
Equal multiplicities give the primitive average, bounded by $\sqrt{|q|/N}$ for nonzero $q$.
Summation up to $l=\lfloor d^{1/6}\rfloor$ costs $O(l\sqrt{l/N})=O(d^{-1/4})$, sufficient for (9).
Two different frequencies of order below $d^{1/3}$ in the window of radius $M=\lfloor d^{1/12}\rfloor$ would give a quotient of order below $d^{2/3}$ and at least $N/(2M)>d^{2/3}$.
The ordinary cost is $O(\sqrt M\,d^{-1/6})$ and the one possible exception costs at most $\sqrt{(jd+M)/N}=o(1)$.
For $w=o(d^{1/12})$ both approximation errors in (10) vanish and the radial identity is exact.
All pairs lie on the circle, giving the asserted infimum limit $1/2$.

For $n=2^k\ge2$, translation of $P_n$ by one gives constant term $-2$ and reduction $X^{2n}$ modulo two.
Equality in both reverse triangle inequalities on the circle of the smallest positive root requires the powers with exponents $n-1,n+1$ to be positive real.
Coprimality of the exponents and reciprocity give a unique root of largest modulus, so transitivity rules out coincidence of distinct conjugates raised to the same positive power.
In the measure calculation the two damped logarithms have integrable lower bounds at fixed $n$, and periodicity leaves $k=nl$.
A uniform lower bound on the absolute second derivative near the two critical points and integration by parts away from them give $|A(nl,l)|=O((nl)^{-1/2})$.
The correction to $\log 2$ is therefore $O(n^{-3/2}\sum_{l\ge1}l^{-3/2})$, sufficient for the limit used here.

For $\beta=\gamma^2$, substituting $\gamma^{n-1}=\gamma\beta^{n/2-1}$ gives the displayed quotient and squaring gives the monic minimum of degree $2n$.
The positions $0,n$ and the adjacent pair $n/2-1,n/2$ fit three width-one intervals, including $n=2$.
The height of the quotient is $\mu_n/d$, and $\gamma>1$ excludes a signed integral power of $\beta$.
The excess bound applies in $R'=\mathbb Z[\gamma]$, where $\gamma$ is a generating unit.
Modulo $2R'$, the independent basis monomials of even degree below $2n$ span the image of $R=\mathbb Z[\beta]$ because $X^{2n}=1$.
They omit $X$ and leave an additive quotient of dimension $n$ over $\mathbb F_2$.
The surjection from the finite additive group $R'/R$ gives $2^n\mid[R':R]$.
The coefficients at zero and $n$ in the power basis of $R$ prove $\beta^n+1\notin2R$, while the original relation puts it in $2R'$.
Full degree gives $m(P_\beta)=2\mu_n\to2\log 2$, outside the shrinking regime.

### Scope of the implications and source evidence

The positive logarithmic radii sum to $\mu$, so multiplying the exponentials shows $D(\alpha^j)\le e^{2j\mu}-1$ for $j\ge0$, uniformly bounded through $c/\mu$ before translation.
For a nonzero order element the finite contributions vanish and $e^{2a}-1\ge2a$ for $a\ge0$ gives $D(y)\ge2dh(y)$.
Thus $D(y)\le T$ gives $h(y)\le T/(2d)=o(\mu)$ for fixed $T$.
The context in C1023 v2 counts each power with its torsion multiples in the order since $\alpha^{-1}\in\mathbb Z[\alpha]$.
In C1023 v4, (2) at $a=1$ compares $C_s(d^{-2})$, with the smoothed origin removed, to $S_s=w_R Z_s(R)$ for fixed $s\ge s_*$.
These comparisons leave the uniform bound on the contribution of the powers unresolved.
By the strict drops in C933 v35, forcing a fixed improvement below $1/2-1/(2\pi)$ along a subsequence of every shrinking record sequence would contradict (5).
The half identity alone supplies no such approximation with $w\mu\to0$.

I found adequate source evidence for the uses in this proof.
Den09 v1 supplies probability arclength, and the recorded deduction from Hay59 removes zero roots before using the centered formula with integrable boundary zeros.
BGH21 v5 supplies the division by degree and the local formula.
I accepted the recorded statements of Smy71, Vou96 and Mil22 at the hypotheses checked above.
DTU17 v3 identifies the kernel at index $l-1$ after the change to radians.
The estimates for its square follow directly from the sine quotient.
I used the cited local source inspections and did not re-audit the original publications.

I checked the selected decisions and the corresponding review passages for the [record reduction](Yin_R_G1890_v1.md#finding), [energy](Yin_R_G2283_v1.md#finding), [kernel](Yin_R_G0562_v877.md#finding), [odd prime products](Yin_R_G3203_v1.md#finding) and [reciprocal family](Yin_R_G1436_v1.md#finding).
For the order comparisons I checked the [powers and torsion](Yin_R_G3209_v1.md#finding), [height sums](Yin_R_G3207_v1.md#finding) and [smoothing at the stated time](Yin_R_G3217_v1.md#finding) at their recorded scopes.
I used the established count and smoothing comparisons only for the introductory context and the final implications.
The earlier approaches mentioned in the introduction supply no premise for (1)–(16).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim and quantifiers](../../claims/Yin_C_G0904_v344.md#statement) | I checked (1)–(5) for arbitrary rational coefficients, both support regimes and rational functions of the allowed degrees. |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0904_v344.md#origin) | I distinguished the order count and earlier comparisons from the premises of the proof. |
| [Finding](#finding) | [Phase averages](../../claims/Yin_C_G0904_v344.md#harmonics) | I checked (6)–(8), the full degree range, the unique possible exception and its torsion bound. |
| [Finding](#finding) | [Arc discrepancy](../../claims/Yin_C_G0904_v344.md#arcs) | I checked (9)–(10), removable zeros, variation and both coefficient estimates. |
| [Finding](#finding) | [Radial replacement](../../claims/Yin_C_G0904_v344.md#radii) | I checked (11)–(12), including the loss at small denominators and uniformity in all coefficients. |
| [Finding](#finding) | [Exceptional frequency](../../claims/Yin_C_G0904_v344.md#matching) | I checked the mixed sign in (13), the matching and all errors in (14). |
| [Finding](#finding) | [Separation and counting](../../claims/Yin_C_G0904_v344.md#count) | I checked the gap endpoints, both constants, the signed shift, fixed and growing covers and the separate cardinality argument. |
| [Finding](#finding) | [Inverse pairs](../../claims/Yin_C_G0904_v344.md#phase) | I checked the field involution, degree restrictions, shifted frequencies and limits (15)–(16). |
| [Finding](#finding) | [Trace field optimization](../../claims/Yin_C_G0904_v344.md#clip) | I checked the local minima, conjugacy constraints, simultaneous interpolation, averaging and conditional limits. |
| [Finding](#finding) | [Cyclotomic controls](../../claims/Yin_C_G0904_v344.md#torsion) | I checked the two orders, including the possible exceptional frequency in each moving window for odd squarefree orders. |
| [Finding](#finding) | [Order generated by a square](../../claims/Yin_C_G0904_v344.md#order) | I checked the quotient, minimal polynomial, height, index divisibility, reduction modulo two and measure limit. |
| [Finding](#finding) | [Implications](../../claims/Yin_C_G0904_v344.md#limits) | I checked the excess and smoothing comparisons and the quantifiers in the sufficient condition. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment over all integer polynomials, strict descent, reciprocity and the norm argument preserving every power degree. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) for the primitive minimum with multiplicity one, including the leading coefficient when the polynomial is nonmonic. |
| [Finding](#finding) | [C345 v737](../../claims/Yin_C_G0345_v737.md#transfer) | I checked the normalized squared kernel and its first absolute moment. |
| [Finding](#finding) | [C1023 v1 conventions](../../claims/Yin_C_G1023_v1.md#statement) | I checked the embedding weights and the assumptions on the generating unit in (1). |
| [Finding](#finding) | [C1023 v1 powers](../../claims/Yin_C_G1023_v1.md#powers) | I checked the upper bound on the excess for record powers and for the generating unit in the larger order. |
| [Finding](#finding) | [C1023 v1 cyclotomic order](../../claims/Yin_C_G1023_v1.md#cyclotomic) | I checked the orthogonal power basis and the count of roots of unity. |
| [Finding](#finding) | [C931 v14](../../claims/Yin_C_G0931_v14.md#binary) | I checked the odd squarefree family and divergence of the ratio of order to degree. |
| [Finding](#finding) | [C147 v179 family](../../claims/Yin_C_G0147_v179.md#family) | I checked irreducibility, uniqueness of the conjugate of largest modulus and preservation of degree. |
| [Finding](#finding) | [C147 v179 measure](../../claims/Yin_C_G0147_v179.md#measure) | I checked the logarithmic integral through the summable estimate proving convergence to the logarithm of two. |
| [Finding](#finding) | [C1023 v2 orders](../../claims/Yin_C_G1023_v2.md#orders) | I checked the context of (3) for the normalized power contribution in orders containing the record root. |
| [Finding](#finding) | [C1023 v2 excess](../../claims/Yin_C_G1023_v2.md#tails) | I checked the integral height inequality and the torsion intersection in every such order. |
| [Finding](#finding) | [C1023 v4 comparison](../../claims/Yin_C_G1023_v4.md#statement) | I checked the fixed weight, time and normalization in (2). |
| [Finding](#finding) | [C1023 v4 spatial expression](../../claims/Yin_C_G1023_v4.md#heat) | I checked which sum in (5) omits the origin. |
| [Finding](#finding) | [C1023 v4 critical time](../../claims/Yin_C_G1023_v4.md#scales) | I checked the comparison at inverse square degree and the retained fraction in the lower bound. |
| [Finding](#finding) | [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization. |
| [Finding](#finding) | [Den09, local deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked how the root sum retains the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59, Part I, §1.2, pp. 3–4](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) at radius one after removing the monomial, including boundary zeros. |
| [Finding](#finding) | [BGH21 v5, §2, p. 4](../literature/BGH21/Yin_U001.md#normalization) | I checked both height formulas, the local degrees and the use of nonintegral inputs. |
| [Finding](#finding) | [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the multiplicative threshold in the strict record reduction. |
| [Finding](#finding) | [Vou96 author v1, Corollary 2, p. 4](../literature/Vou96/Yin_U001.md#height) | I checked the individual degree, nontorsion hypothesis and explicit logarithmic bound. |
| [Finding](#finding) | [Mil22, Kea Books, pp. 83–84](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 for the complete primitive orbit over the rationals. |
| [Finding](#finding) | [DTU17 v3, §2.1, p. 15](../literature/DTU17/readme.md#edition) | I checked the Fejér kernel index and angular normalization. |
