---
author: Yin
---

# Independent review of the uniform height comparison for a primitive pullback

## Finding

At 2026-12-27T14:59 UTC I found the full argument of [C345 v995](../../claims/Yin_C_G0345_v995.md#statement) valid under its stated hypotheses, including (1)–(3), the joint length bound and the consequence for a complementary factor.
The reviewed working file had SHA-256 `25FF002E2E10C64882FDC069AAAC2D5AA9C6595F8EB38C2E66D98D290F77A116`.
This hash covers the entire candidate at the time of review.
Sheng Yin is the human record author.
I was the separate reviewing agent for Yin in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the scope of the original question and the requested checks without proposer discussion or defenses.
I formed my initial findings from the candidate and the relevant mathematical passages before consulting the selected decisions, earlier findings and source assessments.
I checked the changes in hypotheses and estimates directly.
This finding concerns the intermediate comparison and makes no adoption or Task completion decision.

### Normalization and the orbit estimate

Coprimality excludes common complex zeros and leaves only a common rational scalar between reduced pairs.
Joint primitivity fixes its absolute value at one.
Every root is irrational and nonzero, so each constant $U_0-y_iV_0$ is nonzero and the product is the nonzero integer $T(0)$.
The root formula for integer polynomials gives $M\ge0$ and $h\ge m(U)\ge0$.
If $U_0=0$, then $V_0\ne0$ and reversing the source as specified preserves monicity, irreducibility and measure.
Swapping rows at the same time changes $T$ by the factor $1/P(0)$ and preserves both the content and the joint length.

The unit constant gives $\sum_i x_i=0$ and $\sum_i|x_i|=2m(P)\le d\delta^2$.
There is one squarefree layer of degree $d$ in v987.
Folding two exterior points divides their distance by the product of their moduli, and on opposite sides the normalized distance equals the reflected distance.
For two points in the disk the distance comparison follows from $|1-\bar x y|^2-|x-y|^2=(1-|x|^2)(1-|y|^2)$.
For $|q|\le1$, damping costs at most $1/d$ per ordered off-diagonal pair since $|1-\rho^2q|^2-\rho^2|1-q|^2=(1-\rho^2)(1-\rho^2|q|^2)$.
The absolutely convergent logarithm series therefore bounds the energy by
$$
2(d-1)m(P)+(d-1)+d\log(2d)-\log|\operatorname{disc}P|\le d^2\delta^2.
$$
Here the diagonal uses $(1-\rho^2)^{-1}\le 2d$, and the discriminant is a nonzero integer by separability and the monic resultant with $P'$.

For a phase $\zeta$, the first branch gives $|u-\zeta v|=|1-\zeta v/u|$.
The second gives $|u/v-\zeta|=|1-\overline{u/v}\,\zeta|$ since $|v|=1$.
The first branch includes ties, each divisor has modulus one, and either zero coordinate is allowed.
Both $w$ and the exceptional set are measurable.
For $\delta\le t\le1$, $e^{1/d}(1-t)\le1-t/2$ once $\delta$ is small, since $1/d\le\delta^2$.
Cauchy–Schwarz against (4) then costs $O(\delta\sqrt{\log(2/\delta)})$ in (5) and $O(\delta/t)$ for the nonconstant part of the disk kernel, using the series with weights $1/j$ and $j$, respectively.
When $b_i\le t\le1/2$, the triangle inequality gives $|1-(1-t)wv_i|\le b_i+t-\delta\le2t$.
The kernel numerator is at least $t$ and its denominator at most $4t^2$.
Positivity gives the count in (6), and each dyadic interval from $\delta$ to $2$ costs $O(d)$ in the reciprocal sum.

The radial cutoff loses at most $d\delta$ indices and the cutoff at $8\delta$ loses $O(d\delta)$ more at each pair.
For $|x_i|\le\delta$, the costs of replacing $y_i$ by its phase, moving that phase to $v_i$ and damping are at most $2|x_i|,|x_i|,\delta$ in order.
Off $I$ this gives $a_i\ge b_i/2$ and logarithmic error at most $8\delta/b_i$.
On $I$ the discarded $\log b_i$ cost at most $\log(2/\delta)$ each and the upper bound for $\log a_i$ costs at most $\log 2+|x_i|$.
The lower bound retains exactly the negative parts in (7), including possible zeros.

### Content and radial means

For each prime $\ell$ take one extending valuation with $v_\ell(\ell)=1$.
The minimum coefficient valuations $t_i$ of the fibers are nonnegative and sum to $v_\ell(c)$ by multiplying nonzero reductions after dividing each fiber by a minimizing coefficient.
Elimination with $V_b,V_0$ gives $t_i\le v_\ell(\Delta)$.
If some $t_i>0$, joint primitivity forces a unit coefficient in $V$, so subtraction there gives $v_\ell(y_i-y_j)\ge\min(t_i,t_j)$.
Integrating the count $n$ of minima above a depth over $[0,v_\ell(\Delta)]$ and summing with weights $\log\ell$ gives $\log c$.
The same integral of $n(n-1)$ is at most $\log|\operatorname{disc}P|$ by ordered pairs.
The total mass is $\log|\Delta|$, so $n\le1+\sqrt{n(n-1)}$ and Cauchy–Schwarz give v919 (2), including $|\Delta|=1$ and fractional depths.
Squaring the Vandermonde row bound gives $d\log d+2(d-1)m(P)\le d^2\delta^2$ as a bound for the log discriminant.

The continuous positive maximum gives continuous $H$.
Averaging $\log|U-\xi V|$ over unit phases $\xi$ gives $\log\mathcal M$.
On a fixed circle the positive part is bounded and the phase mean is continuous, so the negative part is integrable on the two circles.
Interchanging means and applying the root formula gives the asserted monotonicity in depth.
Centered Jensen on the larger initial row gives $H(s)\ge\log\mathcal M(0)$.
Removing $z^b$ from the determinant polynomial costs $bs$, giving $\log|\Delta|\le 2H(s)+\log 2+bs$.
Thus $(\log c)/d\le d^{-1}\log|\Delta|+\delta\sqrt{\log|\Delta|}\ll\delta(1+H(s))$ throughout $0\le bs\le1$.

The product formula gives $\mathfrak m_s(T)/d=H(s)+\mathbb E\log a_i$ on probability arclength times the uniform root list.
All logarithmic singularities on each circle are integrable.
At zero depth the upper inequality in (7) gives (1) after subtracting $(\log c)/d\ge0$.
At every depth the lower inequality and $\mathfrak m_s(T)\le m(T)$ give (9) with the content added back.

### Per-index derivative estimate

A common $t$ avoiding the finitely many zero radii exists.
At radius $e^{-t}$ the mean log maximum for $U,P_i$ is at most $H(s/4)+\log(1+|y_i|)$ and dominates both initial logarithms.
The identity $|p-q|=2\max(p,q)-p-q$ for real logarithms and the two Jensen sums give the two individual bounds by $B_i\ge2$.
The sum of the initial fiber logarithms is $\log|T(0)|\ge0$ and the average of $\log(1+|y_i|)$ is at most $\log 2+m(P)/d$.
These facts give (11) even for an arbitrarily small individual initial value.

After removal of the disk factors in v993 the remaining quotient has a holomorphic logarithm with unchanged real boundary data.
For $u=e^{t-x}$ in the indicated annulus, $5s/12\le x-t\le s\le1$, so $u\ge e^{-1}$ and $1-u\asymp s$.
The angular mean of the absolute differentiated kernel is $2u/(1-u^2)$, whose integral over the depth interval is bounded.
For a scaled zero or pole $\alpha$ with $|\alpha|<1/4$ both distances in the disk factor denominator are bounded below.
Otherwise, after rotation, the region $|\theta|\ge s$ costs $O(s\int_s^\pi\theta^{-2}\,d\theta)=O(1)$ for their reciprocal product.
On $|\theta|<s$ the second distance is at least $1-u$, and integrating $((u-|\alpha|)^2+\theta^2)^{-1/2}$ over the rectangle costs $O(s)$ by the disk integral and the area bound outside that disk.
The numerator contributes at most $2\log(1/|\alpha|)$, so the integral for each index is $O(B_i)$ including multiplicities.

For $0<v<1/16$, a lift within $4vs$ has Jensen weight at least $5s/12$.
There are $O(B_i/s)$ such zero locations and each covers angular probability $O(vs)$ modulo one period.
Each point of the strip occurs in the area averages for angular probability $O(s)$, canceling $1/s$ in $W_i$.
Tonelli and (11) give tails bounded by $C(1+H(s/4))/w$ for both $s/h_i$ and $W_i$ on the product space, using Markov for $W_i$ and the trivial bound for small $w$.

Away from finitely many angles, disks of radius $h_i$ about points within $h_i$ stay pole free and inside the averaging disk.
The disk mean bound gives $CsW_i/h_i^2$ there.
Conjugating $\partial=-d/dw$ by $Z_i$ and shrinking by $h_i/k$ costs at most $(k/h_i+CsW_i/h_i^2)/J$ per step.
The stated majorant is at least one since $Js\le1$, so its $k$th power covers every order through $k$.
For either tail constant $A\ge1$ the integral of $\min(\lambda,Ae^{-u})$ over $u\ge0$ equals $\lambda(1+\log(A/\lambda))$.
This proves (10) for arbitrary measurable events, with no independence assumption on the event and no maximum over the roots.

### The common polynomial and the recursion

From (12) one has $\log(\mathcal M/|P_i|)\le F-x_i+\log D_i$.
Also $-F\le\log(1+|y_i|)-x_i+\log D_i\le\log2+|x_i|+\log D_i$.
The nonzero polynomial $W$ makes $F$ integrable and common to all indices.
The lower bound for the mean in (12) gives $\mathbb E F\le k\log2+(k+1)(\log L+H(s))+1$.
For $\mathbb E F_-$, apply (10) at probability one and use $\mathbb E|x_i|\le\delta^2$.
Adding the estimates gives the claimed bound for $\mathbb E F_+$ since $k\le L$ and $\log(1+H)\le H$.

Only the common term requires the conditional estimate $\Pr(E_s\mid\theta)\ll\delta$, which gives $\mathbb E[\mathbf1_{E_s}F_+]\ll\delta\mathbb E F_+$.
The radial error costs at most $\delta^2$ on the whole space.
The derivative error uses (10) on $E_s$ itself, with $\lambda\log(2/\lambda)\ll\delta\log(2/\delta)$ for $0<\lambda\ll\delta$ and zero contribution at $\lambda=0$.
This gives (13) with the exceptional indices free to vary with the angle.

Monotonicity absorbs the content term using $H(s/4)$.
Writing $Q_s=\log(2L/\delta)+\log(1/(Js))$, iteration bounds $H(s)$ by
$$
\frac{M}{1-\eta}+\frac{\eta Q_s}{1-\eta}+\frac{\eta^2\log 4}{(1-\eta)^2}.
$$
Every smaller depth remains admissible for the same $W$, and $\eta^j h$ tends to zero separately for each input.
For $\eta\le1/2$ this gives (14) with an absolute constant.

### Integer presentations at the two depths

First take $J=b$, $k=1$ and $L=2$.
The leading term of $V/U-V_0/U_0$ is $\Delta z^b/U_0^2$.
Applying $U^2\partial/b$ gives the first $W$ with initial coefficient $\Delta$ at $b$ and mean at least $-bs$.
The identity $Z_i=1-y_iV/U$ gives the upper bound in (12) with the factor $1/|y_i|$ for each $i$.
At $s=1/b$ the error in (14) is $O(\delta(M+\log(4/\delta)))=o(1)$ uniformly for $M\le\log\log D$.

Put $K=M+2$.
For $h\le K$ the two individual lengths in v203 (1) sum to at most twice its bound, absorbed by increasing $C_3$.
For $h>K$ continuity gives $0<\sigma<1/b$ with $H(\sigma)=K$.
At either radius the even log maximum gives a zero-free analytic denominator with real coefficients by exponentiating its analytic Poisson integral.
Its modulus on the boundary of the disk equals the maximum, so the two quotients have modulus at most one by the maximum principle and combined squared coefficient norm at most two by Parseval.
At the interior radius $r=e^{-\sigma}$, rescaling the coefficients through $j<N_1$ by $e^{j\sigma-1}\le1$ preserves that bound and restores the common germ $e^{-1}/O(z/r)$ multiplying $V,U$.

I checked the quantitative rounding with mesh $q=e^{-K-1}/4$ and digit bound $m_*=\lceil e^{C_4(1+K)}\rceil$.
For squared weight $v\le2$, independence and the centered fourth moment expansion bound the rounded second moment by both $4(m_*/q)^2v$ and $48(m_*/q)^4v^2$.
Indeed a nonzero rounded digit requires unscaled modulus at least $q/2$.
Gaussian comparison at $(q/m_*)^2$ and $\log(1+v^{-2})$ gives the bounds $\log(m_*/q)+c_1$ and $c_2(m_*/q)^4v^{3/2}$ in v203 since $\sqrt v\log(1+v^{-2})$ is bounded, with deterministic output at $v=0$.
It suffices to take $\tfrac12\log m_*>\tfrac32(K+1+\log4+c_1)+1$ for the strict entropy inequality.
Then $m_*/q\le8e^{(C_4+1)(1+K)}$, so taking $C_5$ sufficiently large after $C_4$ ensures $\epsilon=e^{-C_5(1+K)}\le1/2$ and $2c_2(m_*/q)^4\sqrt\epsilon\le1$.

In v203 (2) a box with $n$ generators doubles into at most $2^n$ translates.
The successive size ratios thus include one at most $3/2$ in the stated range.
Each failed mass test adds a set of mass greater than $\epsilon$ disjoint from the preceding inner box, and the enlarged box contains all these sets.
At most $\lceil2/\epsilon\rceil$ enlargements by factors $O(1/\epsilon)$ give $\log l\ll\epsilon^{-2}\log(2/\epsilon)$ for the number $l$ of shifts.
The squared weight sums total at most $2l$, and each is at most $\epsilon$ except at a set of at most $3l/2$ positions.
Subadditivity bounds the joint entropy by $l(\tfrac32(\log(m_*/q)+c_1)+1)<2l\log(2m_*+1)$.
Two distinct inputs therefore have the same rounded output, giving differences of joint length at most $4m_*l$ and coefficient errors at most $q$.
Thus $\log(4m_*l)\le\exp(C_3(1+K))$ with an absolute $C_3$.
The boundary case uses the same estimates with mesh $e^{-h}/4$ and exact separation by $e^{-h}$, since square summability and finitely many inputs give a finite union of rounded supports.

Dividing out a common power of $z$ preserves every coefficient error even when one entry vanishes.
A first nonzero coefficient of $AV-BU$ below $N_1$ would give that same nonzero integer times $e^{-1-K}=4q$ in $Af-Bg$ by the common germ in v993 (14).
The resulting congruence and $U_0\ne0$ force $A(0)\ne0$ after division.
Truncation below $N_1$ preserves both facts.

The union of the supports starts at zero and integrality bounds the number of gaps after appending $N_1$ by $L=L_K$.
Thus a largest gap with endpoints $u<v$ satisfies $v-u\ge N_1/L$.
Truncation below $v$ keeps agreement modulo $z^v$.
A surviving discrepancy has $J\ge v$ and $1-l/J\ge(v-u)/v\ge1/L$ for each retained exponent $l$.
Each Euler derivative raises the required denominator power by at most one, so $U^{k+1}$ clears it.
Annihilation of $B$ leaves the operator acting on $(AV-BU)/U$, giving the displayed first coefficient in v995 and the mean lower bound $-k\log L-Js$.
Annihilation of $A$ allows the input $-AZ_i/y_i$.
Commuting past $z^a$ gives shifts of modulus $|a-l|/J\le1$, so expansion costs at most $2^k\ell(A)|Z_i|D_i/|y_i|$ before multiplication by $|U|^{k+1}$.
This proves (12) for the same polynomial at all indices, including the case $B=0$ before equality is forced.

Choose $0<a\le1$ with $aC_3<1/2$.
Then $\log L_K\le e^{3C_3}(\log D)^{aC_3}\le\sqrt{\log D}$ eventually, so $C_1L_K\delta\le1/2$ eventually.
At $s=\min(\sigma,1/J)$ both depth restrictions hold and $Js\ge1/L_K$ since $N_1\sigma\ge1$.
The error in (14) is $O(e^{\sqrt{\log D}}D^{-1/2}\log D)=o(1)$, contradicting $H(s)\ge K$.
Hence $AV=BU$ and $B\ne0$ since $A(0)\ne0$ and $V$ is nonzero.

### Boundary estimate and rates

Cross multiplication gives $(A,B)=C_0(U,V)$ over $\mathbb Q[z]$.
A prime dividing the least denominator of $C_0$ would make the product of its nonzero cleared reduction with a nonzero row reduction vanish, so $C_0$ is integral.
Thus $h+m(C_0)\le\log L$ and $h\le\log L$.
Cancellation is legitimate off finitely many angles, including when $C_0$ has circle zeros.

Nonconstancy gives a nonzero integral two-column minor.
Subtracting $y_iB$ from $A$ preserves it, so some coefficient of $A-y_iB$ has modulus at least $1/(2L)$ by expansion against the two coefficients of $B$.
Fourier extraction gives the same lower bound on the supremum.
There are $n\le L$ nonzero terms by the integral length bound on the pair.
For $n\ge2$ the frequencies on $[0,2\pi]$ are distinct and purely imaginary.
BS13, Theorem 2.1, applied on $|A-y_iB|<(2L)^{-1}e^{-u}$ when its relative measure $p$ is positive gives $1\le(C/p)^{n-1}e^{-u}$, hence $p\le Ce^{-u/L}$ because $n\le L$.
The bound holds for a null set and a single term gives the empty set.

At depth zero the ratio in (9) is at most $L/|A-y_iB|$ almost everywhere.
The constant part $\log(2L^2)$ therefore costs $O(\delta\log(2L^2))$ on $E_0$.
Averaging the tail over the roots and integrating its intersection with $E_0$ costs $O(L\delta\log(2/\delta))$ by splitting at $u=L\log(1/\delta)$.
Equations (8) and (9) at zero give $h-M\ll L\delta\log(2/\delta)$.
Together with (1) this proves (2) after enlarging $C$ to absorb $K=M+2$ and the absolute factors, then decreasing $a$ so $aC<1/2$.

Since $D^{-1}=(1+\log(2d))/d+2m(P)/d$, the condition $D\to\infty$ is equivalent to $d\to\infty$ and $m(P)/d\to0$, with no rate restriction on the latter.
All degree dependence is explicit, and the integrals and length bounds introduce no dependence on the degree of the map.
If the smaller quantity in (3) is $h$, (1) raises the bound on $M$ by at most $o(1)$.
In the growing range the multiplier in (2) is at most $\exp(e^C(\log D)^{aC})=D^{o(1)}$.
For $\min(M,h)\le H_0$ one has $M\le H_0+1$ for large $D$, hence $|M-h|\ll_{H_0}D^{-1/2}\log D$.
This gives both rates in (3), including $O_{H_0,m(P)}(d^{-1/2}(\log d)^{3/2})$ for bounded total source measure.
For $T_0=FQ$ the exact identity $M=m(F)/d+m(Q)/d$ counts every remaining copy in $Q$.
When $m(F)=o(d)$, a fixed bound on $m(Q)/d$ bounds $M$, and a fixed bound on $h$ also bounds $M$ by (1).
Thus (3) gives $h=m(Q)/d+o(1)$ in either case.
Existence of a map carrying a prescribed factor and the unrestricted absolute gap question remain outside the conclusion.

### Source evidence and review limits

I found the local source evidence sufficient at the stated uses.
I used the recorded edition and passage checks without reopening the publications or auditing the full external proofs.
Den09, arXiv:0905.0604v1, §1, pp. 1–2, supplies the total logarithmic measure with natural logarithms and Haar probability.
The absolute height here is $m(P)/d$, consistent with the qualification in its source unit.
I accept Hay59, TIFR electronic edition, Part I §1.2, pp. 1–4, at the centered corollary (1.2) with zero boundary weight and integrable logarithms.
The malformed general display is unused.
I accept BS13, author-hosted journal edition, Theorem 2.1, p. 556, for complex coefficients and ordinary suprema on measurable subsets, with an absolute constant.
The intersection estimate above is a deduction from that statement.

For v987 I checked the discriminant and resultant conventions in Smy08 v2, §9, and JT26 v1, §2, at the monic specialization.
The [source inspection in R1610](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) identifies Mah64, Theorem 1, p. 261, for the Vandermonde estimate and Mil20b v3.08, Proposition 8.1, pp. 135–136, for the valuation extension to a finite separable splitting field.
I accept that extension at this scope.
CGHR23, §4, pp. 154–155, supplies attribution for the differentiated Poisson–Jensen method.
The uniform bounds follow from the integrations checked above.

After forming my findings I compared the fixed decisions for C345 v919, v987 and v993 and C147 v199 and v203 with the relevant passages in [R1610](Yin_R_G1610_v1.md#finding), [R2283](Yin_R_G2283_v1.md#finding), [R2326](Yin_R_G2326_v1.md#finding), [R1473](Yin_R_G1473_v1.md#finding) and [R1480](Yin_R_G1480_v1.md#finding).
These comparisons cover content, single-layer energy, the annular calculation, the two operators and the presentation estimates for normalized arclength.
The bounds depending on a fixed maximum root modulus in v993 are unused.
I found no unresolved premise for this comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0345_v995.md#origin) | I checked the change from bounded total measure in v993 to vanishing absolute source height. |
| [Finding](#finding) | [C345 v995](../../claims/Yin_C_G0345_v995.md#statement) | I checked all hypotheses, the uniform constants, (1)–(3) and the permitted common factors. |
| [Finding](#finding) | [Exceptional indices](../../claims/Yin_C_G0345_v995.md#orbit) | I checked (4)–(7), both phase choices, the radial cutoff and the pointwise counts. |
| [Finding](#finding) | [Content and means](../../claims/Yin_C_G0345_v995.md#height) | I checked reversal, all finite places, Jensen and the signs of (8)–(9). |
| [Finding](#finding) | [Product space](../../claims/Yin_C_G0345_v995.md#local) | I checked (10)–(11) per index and for arbitrary measurable events on the product. |
| [Finding](#finding) | [Exceptional integrals](../../claims/Yin_C_G0345_v995.md#contact) | I checked (12)–(14), the common term, the two errors and the limit in the iteration. |
| [Finding](#finding) | [Integer presentations](../../claims/Yin_C_G0345_v995.md#threshold) | I checked the two choices of the common polynomial, digit thresholds, truncation and the uniform contradiction using (15). |
| [Finding](#finding) | [Original boundary](../../claims/Yin_C_G0345_v995.md#boundary) | I checked the minor, the sublevel inequality, integration and both rates. |
| [Finding](#finding) | [Factor scope](../../claims/Yin_C_G0345_v995.md#limits) | I checked additivity, the two sufficient boundedness hypotheses and the multiplicity convention. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I used (1) for one squarefree monic layer of full degree with the specified damping. |
| [Finding](#finding) | [C345 v919 normalization](../../claims/Yin_C_G0345_v919.md#pullback) | I checked joint primitivity, uniqueness and the complete product. |
| [Finding](#finding) | [C345 v919 content](../../claims/Yin_C_G0345_v919.md#content) | I checked (2) for the full range of source measures, including signed powers. |
| [Finding](#finding) | [C345 v919 determinant](../../claims/Yin_C_G0345_v919.md#first-determinant) | I used the first nonparallel coefficient in the valuation calculation. |
| [Finding](#finding) | [C345 v919 discriminant](../../claims/Yin_C_G0345_v919.md#scale) | I checked the Vandermonde bound with the actual total measure. |
| [Finding](#finding) | [C345 v993 statement](../../claims/Yin_C_G0345_v993.md#statement) | I checked the earlier bounded regime and integrality of the common multiplier. |
| [Finding](#finding) | [C345 v993 circles](../../claims/Yin_C_G0345_v993.md#common) | I checked positivity, continuity and monotonicity of the radial means. |
| [Finding](#finding) | [C345 v993 reversal](../../claims/Yin_C_G0345_v993.md#primitive) | I checked the row swap and the determinant estimate in (5) with the new discriminant bound. |
| [Finding](#finding) | [C345 v993 annulus](../../claims/Yin_C_G0345_v993.md#annulus) | I used the individual kernel and disk factor integrals in (9)–(10) before summing. |
| [Finding](#finding) | [C345 v993 local disks](../../claims/Yin_C_G0345_v993.md#circle) | I checked the covering and shrinking disk argument in (11)–(12) separately for each root. |
| [Finding](#finding) | [C345 v993 interior rounding](../../claims/Yin_C_G0345_v993.md#rounding) | I checked (13)–(14), the common germ, rescaling, shift and congruence. |
| [Finding](#finding) | [C345 v993 discrepancies](../../claims/Yin_C_G0345_v993.md#orders) | I checked the order at the first determinant and both bounds underlying (16). |
| [Finding](#finding) | [C147 v203 length](../../claims/Yin_C_G0147_v203.md#estimate) | I used the length conclusion of (1) on normalized arclength and summed both lengths. |
| [Finding](#finding) | [C147 v203 translates](../../claims/Yin_C_G0147_v203.md#shifts) | I checked (2) at mass at most two with quantitative dependence on the threshold. |
| [Finding](#finding) | [C147 v203 digits](../../claims/Yin_C_G0147_v203.md#rounding) | I checked both entropy estimates in (3) and the strict deficit for the two meshes. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked the analytic normalization, square sum and separation by the first coefficient. |
| [Finding](#finding) | [C147 v199 moments](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the Gaussian comparison, tie handling and the second and fourth moments. |
| [Finding](#finding) | [C147 v199 subadditivity](../../claims/Yin_C_G0147_v199.md#collision) | I checked entropy subadditivity by comparison with the product of the output marginals. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Haar probability, the leading coefficient and all roots counted with multiplicity. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the division by degree for the absolute logarithmic height. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used centered Jensen after removing initial powers, including circles containing zeros. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I used Theorem 2.1 with complex coefficients, imaginary frequencies and positive relative measure. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the ordered product and multiplicative measure in the discriminant bound. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant with the derivative at a monic polynomial. |
| [Finding](#finding) | [R1610 source inspection](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) | I used the recorded passages for Mah64, Mil20b and the method in CGHR23. |
| [Finding](#finding) | [R1610 comparison](Yin_R_G1610_v1.md#finding) | I compared the valuation argument and normalization after the initial review. |
| [Finding](#finding) | [R2283 comparison](Yin_R_G2283_v1.md#finding) | I compared the energy calculation for a single monic layer after the initial review. |
| [Finding](#finding) | [R2326 comparison](Yin_R_G2326_v1.md#finding) | I compared the annular bounds, rounding and both operator calculations after the initial review. |
| [Finding](#finding) | [R1473 comparison](Yin_R_G1473_v1.md#finding) | I compared analytic separation and the digit moments after the initial review. |
| [Finding](#finding) | [R1480 comparison](Yin_R_G1480_v1.md#finding) | I compared the arclength hypothesis, translates, entropy and the BS13 scope after the initial review. |
