---
author: Yin
---

# Independent review of coefficient extraction along growing progressions in C1025 v10

## Finding

At 2027-01-01T11:38 UTC I found no gap in (1)–(5) or in the stated scope of the example.
I reviewed the entire working file `mathematics/claims/Yin_C_G1025_v10.md` for Sheng Yin as an isolated agent with no role in developing the proof.
The SHA-256 digest `864C75DF7B798136A22678DDA63E863D46A2D799C3DBB17D2D1A2A14C0C9C991` covers all 14,214 bytes of that file alone.
I formed my initial findings from the candidate and the relevant mathematical arguments in C904 v284, C1025 v6 and C147 v199 and v203 before consulting decisions, source inspections or earlier review conclusions.
I then checked the selected input decisions, cited source passages as recorded in the local audits and earlier findings at the interfaces below.
I received no development dialogue or author defense.

### Joint height and the residue estimate

For the pair $(F,1)$ the constant member realizes the maximum one at each finite prime, including when $F=0$.
The factor $1/D$ averages over all embeddings with each complex pair counted twice.
The displayed definition extends the nonzero list convention of C904 v284 to the zero first member directly.

At a fixed embedding and point, distinct exponents among $0,\ldots,p-1$ give distinct characters even for composite $p$.
Their orthogonality gives $B=\sum_r |G_r^\sigma(z^p)|^2$.
There are at most $R$ contributing terms, hence $0\le B_\xi\le RB$.
For $B>0$ the chord of $\log(1+x)$ from zero to $RB$ gives the lower bound $\log(1+RB)/R$ on its mean because $\mathbb E B_\xi=B$.
For each section, $\max(1,|G_r^\sigma(z^p)|^2)\le 1+RB$, and $1+B_\xi\le 2\max(1,B_\xi)$.
Both circle substitutions preserve probability arclength, so division by two gives exactly the additive term $R\log(2)/2$ in (1).
If $B=0$ every section vanishes at that point, and if $R=0$ both sides of (1) vanish identically.
For $p=1$ the sole section is $F$ itself.

### Blocks and the positive measure example

A root of unity would have all its conjugates on the circle, so the chosen argument yields irrational $\theta$ for either sign.
In particular $p/\theta$ cannot be an odd integer, the nearest even integer is unique and $q\ge 2p$.
The repeated blocks have disjoint supports $[bq,(b+1)q-1]$ for $0\le b<p$.
Each has $h$ plus signs followed by $h$ minus signs.
Thus both degrees are $pq-1$, all residues occur, and $h\ge p\ge2$ puts index one in the first positive half and outside the multiples of $p$.

For leading coefficient $a$ the root formula includes $\log|a|$ and counts roots with multiplicity.
It gives zero for every $1-X^n$ used in the quotient, so integration of its logarithm gives $m(F_p)=0$.
Off the finitely many denominator zeros the ratio $8/(|1-z||1-z^q|)$ bounds both $1$ and $|F_p(z)|$ since the denominator is at most four.
Its logarithm integrates to $3\log 2$.
Changing the sign at index one adds at most $\log 3$ to the height by the triangle inequality.
The new polynomial takes values $1$ and $-2$ at zero and one, so it has a root strictly inside the circle.
Its constant and leading coefficients have modulus one, forcing a root strictly outside by the product of root moduli.
This proves strict positivity of its total measure while preserving every sampled coefficient.

### Moving strides, both signs and arbitrary prefixes

The last sampled index is $p(q-1)$, and the residue of $pj$ modulo $q$ chooses $s(ja_p)$ with the negative sign at the midpoint and the positive sign at zero.
This rule works even when $p$ and $q$ share a divisor.
Rounding gives $q|\delta_p|=|\theta q-p|\le\theta$ and $a_p\to\theta$.
For each fixed $k\ne0$, both frequencies $ka_p$ and $ka_p+\delta_p$ tend to $k\theta$ away from the integers.
The geometric sum divided by $M$ therefore tends to zero for every diverging length, however slowly $M$ grows.
For a fixed trigonometric polynomial only its constant mode survives in (7), with the mean of the weights retained.
Approximating a continuous function within $u$ in supremum norm costs at most $2u$ in the difference of the two sides, independently of $p,M$.

For fixed $\rho$ the joins across the two jumps lie in the closed unit disk.
The unweighted instance of (7) bounds the empirical mean of the continuous majorant $b_\rho$ by $8\rho+o(1)$, including visits exactly at a jump.
Since the pointwise replacement error is at most $2b_\rho$, the two sides together cost at most $32\rho+o(1)$.
Taking the upper limit before sending $\rho$ to zero justifies (7) for $W$ without a rate or a restriction on common divisors.

The two half integrals of $e(\varepsilon x)$ are $\varepsilon i/\pi$ and $-\varepsilon i/\pi$.
Their difference is $2\varepsilon i/\pi$, and the identity $\varepsilon a_p+\delta_p=\varepsilon\theta$ verifies the phase in the weighted sum.
Irrationality and the rounding bound give $0<M|\delta_p|\le\theta<1/2$ whenever $1\le M\le q$.
The numerator of the sine ratio is at least $2M|\delta_p|$ and its denominator is at most $\pi M|\delta_p|$.
The resulting lower bound $2/\pi$ times the modulus $2/\pi$ gives $\liminf_{p\to\infty}|A_p(M_p)|\ge4/\pi^2$ for either orientation.

For any $M_p\to\infty$ the lengths $L_p=\min(M_p,q)$ also diverge.
The moduli at $L_p$ are eventually bounded below by a positive constant by (4) and are at most one.
The exact factor $L_p/M_p=\min(1,q/M_p)$ therefore proves both directions of (5), even for ratios that oscillate.
At fixed complex weight the averages are identical on every embedding because all the coefficients are rational integers.
For any threshold strictly between zero and $4/\pi^2$, the probability of exceeding it in modulus is eventually one on every nonempty subset in (4).

### Sparse presentations and the limiting signs

The integral of $\log^+|G_p|$ is the same over every field in the statement, so a bounded subsequence supplies a fixed ceiling $H\ge0$ over $\mathbb Q$.
The pair $(G_p,1)$ consists of nonzero polynomials and $G_p(0)=1$.
I checked the one-variable argument for the term and height bounds in C904 v284 (2) directly.

For this pair the boundary maximum has continuous logarithm $g=\log^+|G_p|$ of mean $\lambda\le H$.
The exponential of the analytic Poisson integral has value $e^\lambda$ at zero and no zeros in the disk.
The harmonic extension of $g$ majorizes both $0$ and $\log|G_p|$ by the maximum principle, with logarithmic zeros allowed.
Consequently division by the exponential gives two bounded analytic functions of modulus at most one.
Orthogonality on circles of radius tending to one bounds their combined coefficient energy by two.

For this mass and $\epsilon=e^{-16(H+2)}$, the box argument in C147 v203 uses at most $d_0=\lceil 2/\epsilon\rceil$ enlargements.
With $\ell$ generators, the doubled box is covered by $2^\ell$ translates of the smaller box even if their images overlap.
Since $(3/2)^J>2^{d_0}$ for $J=2d_0+2$, one successive pair $S,T_0$ has $|T_0|\le 3|S|/2$.
Each failure captures mass greater than $\epsilon$ disjoint from the previous box because $S+B_b\subseteq T_0$.
The enlarged radius $(2J+1)b$ retains all captured sets, giving $|S|\le(4J(2J+1)^{d_0}+1)^{d_0}$ at termination.
A common translation makes the shifts nonnegative.

On the first $n$ rank-increasing rows, analytic division acts by a lower triangular matrix with diagonal $e^{-\lambda}$ because each earlier row lies in the span of the earlier selected rows.
Thus every nonzero maximal minor on these divided rows has modulus at least $e^{-nH}$ by integrality before division.
At full column rank $n=2|S|$, at least $n/4$ retained rows have squared norm at most $\epsilon$ and all have squared norm at most two.
The logarithm of the absolute determinant is then at most $n(\log(\epsilon)/8+\log(2)/2)<-nH$, a contradiction.
The signed minors of a basis and one extra column give a nonzero relation on all rows, with terms from both groups since shifts of either polynomial alone are independent.
The divided columns have norm at most one, so the original minors have modulus at most $e^{nH}$.
This checks the required uniform bounds for $G_pV_p=U_p$ independently of the increasing degrees.

The nonzero constant term of $G_p$ makes the least Laurent exponents equal, and the common shift gives $U_p(0)=V_p(0)\ne0$.
Joint primitive normalization makes every finite coefficient maximum one, hence the projective bound controls each integer coefficient.
After diagonal selection these coefficients stabilize at each fixed index.
Any excess of nonzero terms in a limit would already occur at finitely many fixed indices at some common finite stage.
Thus $U,V$ are polynomials with $U(0)=V(0)\ne0$.

For each fixed $j>0$, $j\theta$ avoids both jumps and eventually $j<q$, while the sign at zero is always one.
Each product coefficient involves only finitely many indices, giving $V\sum_{j\ge0}s(j\theta)t^j=U$ coefficientwise.
A constant denominator forces a zero tail, impossible for signs.
Otherwise the last $\deg V$ signs determine the next one past both degrees, so a repeated state forces eventual periodicity as in C1025 v6.
For period $b$, each tail residue contributes a geometric sum of modulus at most $2/|1-\beta^b|$ since $\beta$ has infinite order.
The entire weighted mean would tend to zero.
Every fixed finite prefix agrees eventually along the selected subsequence, so the longest matching lengths capped at $q$ diverge.
Applying (4) along this very subsequence contradicts that zero limit.
This excludes every bounded subsequence and proves divergence in (3).

### Source coverage and limits

I found the cited source evidence sufficient for each use.
Den09, arXiv 0905.0604v1, Section 1, pages 1–2, supplies the normalized logarithmic integral.
The root sum is the deduction in the Den09 audit from Hay59, TIFR electronic edition, Part I, Section 1.2, pages 3–4, formula (1.2).
Removing a monomial preserves the circle modulus and gives a nonzero center value.
Adding the interior corrections $\log(1/|\alpha|)$ to the logarithm of that value cancels precisely the interior root terms, and boundary zeros have integrable logarithms.
The electronic display issue recorded for Theorem 1 leaves the centered formula used here intact.
For Tao10, proof of Proposition 9, the recorded Fejér kernels are nonnegative trigonometric polynomials of mass one and are uniformly $O(1/R)$ outside each fixed neighborhood of zero as the kernel order $R$ grows.
Uniform continuity therefore gives the required approximation on the fixed circle.
The questioned Lipschitz error estimate plays no role.
I used the local source inspections at these passages and did not re-audit the external works.

I checked the selected proved decisions at the cited interfaces.
Through the final prose newline the C904 v284 body matches the digest in R2221 and the C1025 v6 body matches those in R3283 and R3285.
The corresponding C147 v199 and v203 bodies match the later digests in R2221 and differ from the original working digests in R1473 and R1480.
My checks above apply directly to the present denominator and translate arguments.
I have not assumed historical byte identity for those two inputs.

For fixed stride, $R\le p$ in (1).
For degree $d$ and coefficient bound $C$ there are at most $\lfloor d/p\rfloor+1$ nonzero sampled terms, giving the stated padding bound after multiplication by $C/M$.
For each fixed frequency the family varies with the stride and occupies all residues.
It disproves a bound on the extracted height uniform in the stride under the given height and coefficient bounds, even with positive total measure.
The construction establishes neither a prescribed remainder nor positive measures tending to zero.
This finding covers the intermediate claim alone and makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1025_v10.md#origin) | I checked the proposed extraction test and the dependence on the frequency. |
| [Finding](#finding) | [C1025 v10 statement](../../claims/Yin_C_G1025_v10.md#statement) | I checked all hypotheses, both families, the field convention and (1)–(5). |
| [Finding](#finding) | [Section bound](../../claims/Yin_C_G1025_v10.md#residues) | I checked the character average, chord inequality, normalization and zero cases. |
| [Finding](#finding) | [Two measures](../../claims/Yin_C_G1025_v10.md#blocks) | I checked both degrees, signs, height constants, total measures and the unchanged section. |
| [Finding](#finding) | [Sampled rotation](../../claims/Yin_C_G1025_v10.md#rotation) | I checked the changing frequencies, continuous approximation and the two jumps in (6)–(7). |
| [Finding](#finding) | [Prefix limits](../../claims/Yin_C_G1025_v10.md#prefix) | I checked both signs, the sine bound, zero padding and the embedding probabilities. |
| [Finding](#finding) | [Height divergence](../../claims/Yin_C_G1025_v10.md#height) | I checked the bounded subsequence contradiction through the longest agreeing prefixes. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1025_v10.md#limits) | I checked the fixed stride and padding bounds and the limits of the counterexample. |
| [Finding](#finding) | [C904 v284 (1)–(2)](../../claims/Yin_C_G0904_v284.md#statement) | I matched the joint normalization and the sparse pair bounds over the rationals. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked analytic division and the maximal minors in the integer case. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the rank contradiction and bounded signed minors. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | I verified the disk bounds and coefficient energy for the pair with constant member one. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the covering, disjoint mass increments, termination and size in (2). |
| [Finding](#finding) | [C1025 v6 periodicity](../../claims/Yin_C_G1025_v6.md#periodicity) | I checked the primitive lists, polynomial limits and recurrence used here. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the logarithm and Haar probability normalization. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity, interior signs and boundary zeros. |
| [Finding](#finding) | [Tao10 U001 kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | I checked qualitative approximation and the scope of the rate objection. |
| [Finding](#finding) | [R2221 v1](Yin_R_G2221_v1.md#finding) | I checked the sparse pair coverage and the later denominator and shift digests. |
| [Finding](#finding) | [R3283 v1](Yin_R_G3283_v1.md#finding) | I compared the C1025 v6 digest and the bounded presentation argument. |
| [Finding](#finding) | [R3285 v1](Yin_R_G3285_v1.md#finding) | I compared the C1025 v6 digest and the recurrence interface. |
| [Finding](#finding) | [R1473 v1](Yin_R_G1473_v1.md#finding) | I compared the historical digest and the analytic denominator check. |
| [Finding](#finding) | [R1480 v1](Yin_R_G1480_v1.md#finding) | I compared the historical digest and the translate check. |
