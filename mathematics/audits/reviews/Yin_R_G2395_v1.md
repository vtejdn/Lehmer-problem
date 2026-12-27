---
author: Yin
---

# Independent review of root recovery from a high derivative

## Finding

I found no mathematical gap in [C947 v2](../../claims/Yin_C_G0947_v2.md#statement).
The transform limit (2) holds for every fixed $a\ge 0$ and every fixed $z>0$, and the count (5) holds even at $a=0$.
For every fixed $a>0$, integrality and (3) contradict (1) under the stated root restriction.
The divided derivative application therefore excludes completions for every fixed $C>0$, including $C=1/2$ and arbitrarily small positive constants.

I completed this review at 2026-12-27T21:38 UTC as an isolated AI reviewer for Sheng Yin with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0947_v2.md` with SHA-256 `B18859B5EC7F8534983F0E0D4D3CA9F3EC964F7605CA4FBCEB2057B478687D7F`.
I formed my initial findings from the mathematical bodies of v2 and the cited v1 before consulting the v1 decision, R2391 or the source audit.
I received no proof development discussion or author defense.

### Real recurrence and uniform estimates

Set $P_i(w)=S^{(i)}(-2-\delta^2w)$.
Interlacing with multiplicities keeps every scaled root parameter nonnegative, and $k<n$ eventually.
For $i<k$, both $P_i$ and $P_i'=-\delta^2 P_{i+1}$ are nonzero on $w>0$.
Taking the logarithmic derivative of $P_i'=kG_iP_i$ gives (4) with the same divisor $k$ at both levels.
For $d_\xi=(w+r(\xi))^{-1}$ the decrement is $\sum d_\xi^2/(k\sum d_\xi)$, between zero and $1/(kw)$.
Termwise differentiation gives $|G_i'|\le G_i/w$ and $0\le G_i''\le 2G_i/w^2$.

Fix $c>0$ and put $g=1/(2\sqrt{c+a})$.
Eventually $g/2\le G_k(c)\le 2g$.
For $w\ge c$, telescoping and $w/(w+r)\ge c/(c+r)$ give
$$
 \frac{cg}{2w}\le G_i(w)\le 2g+1/c .
$$
Each backward step increases the argument by a factor at most $1+2/(kcg)$, so all arguments lie in $[c,c\exp(2/(cg))]$.
This bounds both derivatives and the reciprocals of the transforms uniformly in the level.
For $\Delta_i=1/(kG_i(w_{i+1}))$, the linear Taylor term $G_i'(w_{i+1})\Delta_i$ is exactly $G_{i+1}(w_{i+1})-G_i(w_{i+1})$.
The remainder is $O_{a,c}(k^{-2})$, giving a total error $O_{a,c}(k^{-1})$ along any part of the path.
The derivative bound transfers this estimate to $G_i(w_{i+1})-G_k(c)$.
Taking reciprocals and summing yields $w_0=c+1/G_k(c)+O_{a,c}(k^{-1})$.
The same derivative control lets us replace $w_0$ by its limit $z=c+2\sqrt{c+a}$ in $G_0$ with error $o(1)$.
This map increases from $2\sqrt a$ to infinity, and $\sqrt{1+z+a}=1+\sqrt{c+a}$ gives (2) on that range.

### Weighted measures and endpoint counts

For $s=\sqrt{1+z+a}>1$, the continuous part of the proposed transform follows from
$$
 \frac{t^2}{(1+t^2)(s^2+t^2)}
 =\frac{1}{s^2-1}\left(\frac{s^2}{s^2+t^2}-\frac{1}{1+t^2}\right).
$$
Integration with $dt/\pi$ gives $1/(2(s+1))$, and the unit atom contributes $1/(s^2-1)$.
Their sum is $1/(2(s-1))$.

The original masses $n/k$ diverge.
For $b>2\sqrt a$, weighting by $u=(b+r)^{-1}$ gives masses $G_0(b)$ with a common bound $B$ also covering the proposed limit.
Every moment of order $j$ on $[0,1/b]$ is bounded by $B b^{-j}$.
For $|h|<b-2\sqrt a$, the series for the integral of $(1+hu)^{-1}$ has tail after order $J$ bounded by $B(|h|/b)^{J+1}/(1-|h|/b)$.
Thus every diagonal subsequential moment limit gives the same series as the proposed measure near zero, since the transforms already agree in the limit at $b+h$.
Successive coefficient extraction gives equality of all moments, including order zero, so every moment converges along the full sequence.

After rescaling, the binomial approximation error is bounded by the modulus of continuity at distance $\eta$ plus $2\|f\|_\infty/(4N\eta^2)$ by the stated variance.
Taking $N$ large and then $\eta$ small proves uniform approximation, and the mass bound gives convergence for every continuous test.
The denominator $1+(z-b)u$ is at least $\min(1,z/b)>0$ even for $0<z\le 2\sqrt a$.
This proves (2) throughout the required domain.

For compactly supported continuous $f$ on $[0,\infty)$, the test $f(1/u-b)/u$ vanishes near zero and recovers the unweighted integral.
A lower tent peaking at $a$ inside the given window and an upper plateau tapering to zero before distance one both integrate to one, since the continuous part starts at $a+1$.
Restricting both functions to the half-line also covers $a=0$ and windows crossing zero.
This proves (5) without identifying nearby roots with exact endpoint roots.

### Integrality and displacement

For each fixed $z>0$, the endpoint copies give $l/k\le zG_0(z)$.
Taking the upper limit in $n$ first gives
$$
 \limsup l/k\le\frac{z(\sqrt{1+z+a}+1)}{2(z+a)}.
$$
As $z\downarrow0$ this tends to zero for every fixed $a>0$ and to one for $a=0$.
The latter bound and (5) are compatible with the integer lower bound.
This argument gives no uniform exclusion for displacements tending to zero.

I checked the use of v1 even when $q(-2)=0$ is allowed in v2.
For $0\le j<k$, repeated interlacing puts the first $k-j$ roots of $S^{(j)}$ in $I$, since the corresponding ordered roots of $q$ lie there.
If $S^{(j)}(-2)\ne 0$, their monic product $W$ satisfies $W(-2)\ne 0$.
Subtracting $S^{(j)}(-2)W/W(-2)$ preserves the selected zero multiplicities and adds the endpoint.
After $k-j$ differentiations, Rolle's theorem gives a point $x\in I$ with
$$
 S^{(j)}(-2)/j!=\binom{k}{j}W(-2)Lq(x),\qquad L=\binom nk.
$$
The resulting absolute bound holds also for a zero coefficient.
With $h=\log(n/k)\to\infty$, the bounds $|W(-2)|\le(A\delta^2)^{k-j}$, $\log L\le k(h+1)$ and (3) give a logarithmic upper bound $-(k-2j)h+o(kh)$ uniformly in $j$.
For every fixed $0<\eta<1/2$ all coefficients through $\lfloor(1/2-\eta)k\rfloor$ of the integer polynomial $S(-2+t)$ therefore vanish eventually.
This proves $\liminf l/k\ge 1/2$ and supplies the contradiction for positive displacement without the inverse moment hypothesis of v1.

### The prescribed derivative

In v1 (1) the recurrence for $F_j$ and $D(0)=1$ give $q(X)=\rho^M(X-T)F(X/\rho)+\epsilon$ with $F$ monic of degree $M=n-k-1$.
The factors of $D$ have the form $1-z/\xi$ with $|\xi|>1$ and have positive real part on the circle.
Conjugate pairing and real coefficients give a continuous sum of arguments vanishing at both ends of the semicircle.
The logarithmic derivative bound and $M\sim n$ give phase derivative $M+o(n)$ uniformly.
The alternating signs place all $M$ roots of $F$ in $(-2,2)$.

For any fixed $C>0$, eventually $0<\rho=1-C\delta^2<1$ and $-M\log\rho=O_C(k^2/n)=o(k)$.
Since $T-2\ge(\log n)^{-4}$, $\log n=h+\log k=o(kh)$ and $\max_{|z|=1}\bigl|\log |D(z)|\bigr|=o(kh)$ on the circle, the sign margins are at least $2\rho^M(T-2)\min|D|\ge\exp(-o(kh))$.
They dominate $|\epsilon|\le 1/(2L)\le e^{-kh}/2$.
The factorization gives $F(2/\rho)\ge F(2)=2D(1)>0$, so $q(2)<0$.
Monicity and degree $M+1$ now give exactly one root above two and one per reflected angular cell.
The first $k$ cells span $(1+o(1))k\pi/M\le 2\pi\delta$ eventually.
The bound $2-2\rho\cos t\le 2C\delta^2+t^2$ gives the required count with $A=2C+4\pi^2$.
For the supremum, the Laurent exponents have absolute value at most $M$, the coefficients of $D$ are bounded by its circle maximum, and off the scaled interval $\log|z|\le\operatorname{arcosh}(1/\rho)=O_C(\delta)$ for the chosen $z$.
Thus the extra logarithmic cost is $O_C(k+\log n)=o(kh)$, proving (3).

For fixed $w>0$ the decreasing summand has total drop at most $1/(w+2C)$.
Multiplying the mesh error by $M/k$ costs $O_w(1/k)$, and positivity makes the error from replacing each width by $\pi/M$ relatively $o(1)$.
The half-angle substitution in v1 applies since $2+\delta^2w>2\rho$.
Its mean, multiplied by $M/k$, is
$$
 \frac{M/n}{\sqrt{4(w+2C)+\delta^2(w^2-4C^2)}}.
$$
The exterior root contributes at most $\delta^2/(4k)$.
This proves (1) with $a=2C$ on every hypothetical subsequence of completions, which proves eventual exclusion for each prescribed sequence.

### Evidence and scope

The v1 body through its final sentence with one terminating line feed has the SHA-256 recorded by R2391.
I checked the reused estimates directly and used the selected v1 decision and R2391 to confirm their original scope.
The earlier strict comparison for $C>1/2$ supplies historical context.
The present application imposes the full v1 prescription and bounds on $T,D,\epsilon$ and makes no assumption that a rounding procedure achieves them.

For the motivating trace calculation I checked the one-variable formula in the Den09 audit for the 2009 preprint v1, Section 1, pages 1–2.
Each factor $z^2-xz+1$ for $x\in[-2,2]$ has both roots on the unit circle, and a single $x>2$ contributes $\log((x+\sqrt{x^2-4})/2)$ to the total natural logarithmic measure.
This normalization has no degree divisor.
I used the recorded formula for context and did not recheck its source proof.
The transform argument uses no external inversion theorem.
The binomial polynomials give the classical Bernstein approximation, and the proof supplies the complete estimate.
The supplied texts give no checked bibliographic locator for that attribution, which remains for the responsible author to verify.
I found no unresolved mathematical premise in the argument.

The proof concerns actual polynomials with all roots in $[-2,\infty)$.
It gives no verdict for arbitrary positive moment weights or for the unrestricted question in G0002.
This finding covers the intermediate Claim only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C947 v2 statement](../../claims/Yin_C_G0947_v2.md#statement) | I checked the scaling, quantifiers, transform, multiplicity conclusion and two exclusions. |
| [Finding](#finding) | [C947 v2 comparison](../../claims/Yin_C_G0947_v2.md#origin) | I checked the range of the earlier comparison and the new use of actual real roots. |
| [Finding](#finding) | [Backward step](../../claims/Yin_C_G0947_v2.md#recursion) | I checked the sign and normalization in (4), compactness, accumulated error and the range of the inverse substitution. |
| [Finding](#finding) | [Displaced mass](../../claims/Yin_C_G0947_v2.md#limit) | I checked the atom, continuous part, weighted moment limits, continuous tests, count (5) and integer contradiction. |
| [Finding](#finding) | [Divided derivative](../../claims/Yin_C_G0947_v2.md#application) | I checked the extension to each positive constant, the interval estimates and the mean giving twice the displacement constant. |
| [Finding](#finding) | [Zero displacement](../../claims/Yin_C_G0947_v2.md#limits) | I checked the order of limits and the restrictions on conclusions for vanishing displacement and general weights. |
| [Finding](#finding) | [C947 v1 prescription](../../claims/Yin_C_G0947_v1.md#statement) | I checked the completion normalization, formula (1), the perturbation bound, both bounds in (3) and the earlier threshold. |
| [Finding](#finding) | [C947 v1 interpolation](../../claims/Yin_C_G0947_v1.md#lower) | I checked the factorials, repeated roots, possible endpoint zeros and uniform integer vanishing. |
| [Finding](#finding) | [C947 v1 phase](../../claims/Yin_C_G0947_v1.md#phase) | I checked monicity, phase endpoints, spacing, sign margins, the exterior root and the first reflected cells. |
| [Finding](#finding) | [C947 v1 size and integral](../../claims/Yin_C_G0947_v1.md#size) | I checked the Laurent bound on both parts of the interval and the shifted integral and mesh estimates. |
| [Finding](#finding) | [C947 v1 decision](../../claims/Yin_C_G0947_v1.md#decision-left-endpoint-multiplicity) | I checked the selected scope and evidence for the original estimates after forming my findings. |
| [Finding](#finding) | [R2391](Yin_R_G2391_v1.md#finding) | I compared the inspected v1 body and the recorded interpolation, phase and size coverage. |
| [Finding](#finding) | [C947 v1 trace context](../../claims/Yin_C_G0947_v1.md#origin) | I checked the quadratic factors explaining the relation to the original question. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded one-variable root formula and normalization for the trace context only. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope with the unrestricted total measure question solely to delimit this intermediate finding. |
