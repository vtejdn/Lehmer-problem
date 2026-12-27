---
author: Yin
---

# Independent review of the inverse bound with variable source height

## Finding

At 2026-12-27T17:40 UTC I found the full argument of [C345 v1003](../../claims/Yin_C_G0345_v1003.md#statement) valid at its stated scope, including the two estimates in (1) without a size restriction on $B$, the simultaneous height and length bounds under the threshold, and (13) for prescribed images.
For shrinking strict records I also verified the reduction from divisibility to a prescribed image up to inversion.
The SHA-256 of the entire working file I reviewed was `BC624E491351F814360F071933CB0189D808900757FAAFAB80F0F6981FB1F69D`.
Sheng Yin is the human record author.
I worked as the delegated reviewing agent for Yin in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the original question and the requested checks without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, then compared the applicable decisions, source evidence and prior findings.
This is an intermediate proof review and makes no adoption or Task decision.

### Normalization and separation

The reduced integer rows are unique up to joint sign and have no common complex zero.
Interchanging them and reversing the source with the factor $1/P(0)$ preserves monicity, irreducibility and measure and multiplies $T$ by a unit sign.
At the end one can interchange the two short rows back without changing their joint length.
With $U_0\ne0$, irrationality gives $P_i(0)\ne0$ even when $V_0=0$, and their product is the nonzero integer $T(0)$.
The constant term of modulus one gives $\sum_i\log|y_i|=0$ and hence $\sum_i|\log|y_i||=2dY$.

In (2) I get the exact mean
$$
\frac1d\sum_i p_i=(1-1/d)(\log 2+2Y)-d^{-2}\log|\operatorname{disc}P|.
$$
The discriminant uses ordered distinct pairs and has modulus at least one.
For $|v|=1$ the ordinary difference of the two linear forms gives the separation estimate, and for $|u|=1$ the difference after multiplication by $y_j,y_i$ gives it.
Thus $l$ exceptional indices force $l(l-1)t\le d^2(\log 2+2Y)$, including the harmless cases $l=0,1$.
This gives (3) with the additive $1/d$.
At most $d/4$ rows exceed the good threshold.
For the minimizing good index $j$, the tie rule gives a measurable choice.
Every other good $i$ satisfies $a_i\ge e^{-p_{ij}}$, so $b_i\ge1$ and the row sum bound for $j$ give (4).

The positive continuous maximum gives continuity of $H$.
Averaging $\log|U-\xi V|$ over unit phases gives its logarithm, with bounded positive part and finite continuous average on each circle.
Exchanging the integrals and applying the radial formula gives $h\ge H(s)\ge\log\mathcal M(0)\ge0$ and monotonicity in the stated direction.
The product of the $P_i$ gives $M\le h+Y+\log2$ since $c\ge1$.
For (5) the signed mean of $\log(\mathcal M/|P_i|)$ is $H(s)-\mathfrak m_s(T)/d$ and $\mathfrak m_s(T)\le dM+\log c$.

### Local derivatives and the exceptional event

I checked the estimates before summation in v993 and the per-index argument of v995.
Choose a common depth $t\in[s/4,s/3]$ avoiding all zero radii.
The mean log maximum for $U,P_i$ there is at most $H(s/4)+\log(1+|y_i|)$ and dominates both initial logarithms.
Twice the maximum of two real logarithms minus their sum gives their absolute difference.
This identity and Jensen bound both the integral of $|\log|Z_i||$ there and the total interior zero depth of the two polynomials by $B_i$.
In particular $B_i\ge2$ and
$$
\frac1d\sum_i B_i
\le 2(1+H(s/4)+\log2+Y)
$$
by $|U_0|\ge1$ and the initial product.

After removing the disk factors, the differentiated analytic Poisson kernel has absolute angular mean $2u/(1-u^2)$ at $u=e^{t-x}$.
On $3s/4\le x\le5s/4$ one has $5s/12\le x-t\le s\le1$, so integration in $x$ costs an absolute constant.
For a scaled zero or pole of modulus $r<1/4$ both denominator distances in the disk factor are bounded below.
For $r\ge1/4$ rotate its argument to zero.
Outside $|\theta|<s$ the reciprocal product integrates to $O(s\int_s^\pi \theta^{-2}\,d\theta)=O(1)$.
Inside, one distance is at least $1-u\gg s$ and the integral of $((u-r)^2+\theta^2)^{-1/2}$ over the rectangle is $O(s)$, by splitting at distance $s$.
Since $du/dx=-u$ with $u\ge e^{-1}$ and $1-r^2\le2\log(1/r)$, the annular integral of $|\partial Z_i/Z_i|$ is $O(B_i)$.

A lift within $s/4$ costs at least $5s/12$ in the zero depth sum.
For $w>16$ the $O(B_i/s)$ possible zeros each cover angular measure $O(s/w)$ modulo a period in the event $s/h_i>w$.
The bound for smaller $w$ follows by enlarging the constant.
The angular multiplicity of each point in the disk integral is $O(s)$, canceling the division by $s$ in $W_i$.
Consequently $s/h_i$ and $W_i$ both have product probability tails bounded by $C(1+Y+H(s/4))/w$, using Markov for the latter.
Off finitely many angles, disks of radius $h_i$ about points within $h_i$ avoid all poles and lie inside the averaging disk.
The disk mean bound and Cauchy on successive radii decreasing by $h_i/k$ cost at most $(k/h_i+CsW_i/h_i^2)/J$ per application of $J^{-1}(\partial+\partial Z_i/Z_i)$.
Its iterates on the constant function $1$ give the normalized derivative ratios, and the majorant in v1003 is at least one since $Js\le1$.

For either logarithmic tail the integral of $\min(\eta,Ae^{-u})$ is $\eta(1+\log(A/\eta))$ when $A\ge1$.
This uses only the product probability bound on the event, even when its index varies with angle.
From (6) the signed inequalities are
$$
\log(\mathcal M/|P_i|)\le F-\log|y_i|+\log D_i,\qquad
-F\le\log2+|\log|y_i||+\log D_i.
$$
The lower bound on $\mathfrak m_s(W)$ bounds the mean of $F$ above by $k\log2+(k+1)(H(s)+\log L)+1$.
The second inequality at full probability bounds the negative part, giving the asserted estimate for the mean of $F_+$ since $k\le L$.
Only the common term $F_+$ is multiplied by the conditional probability bound at each angle.
The derivative term uses the restricted tail integral and the absolute radial logarithm costs at most $2Y$ on the whole space.
This proves (7) for arbitrary $Y$.

### Content, the first discrepancy and the two iterations

For each prime $\ell$, reduction after dividing every fiber by a coefficient of minimum valuation shows that these minima sum to $v_\ell(c)$.
Each minimum is bounded by $v_\ell(\Delta)$ by elimination at $0,b$.
A positive minimum forces a unit coefficient in $V$ by joint primitivity.
Subtraction there bounds the smaller of any two minima by the valuation of the corresponding root difference.
Integrating the count $n$ at each depth with weight $\log\ell$ gives $\log c$, while the integral of $n(n-1)$ is at most $\log|\operatorname{disc}P|$.
The intervals have total weighted length $\log|\Delta|$, so Cauchy–Schwarz applied to $n\le1+\sqrt{n(n-1)}$ gives the cited bound even for fractional valuations or $|\Delta|=1$.

The squared Vandermonde determinant is bounded in modulus by $d^d\prod_i b_i^{2(d-1)}$.
For $bs\le1$, the mean log modulus of $U_0V-V_0U$ is at least $\log|\Delta|-bs$ and at most $\log2+\log\mathcal M(0)+H(s)$.
Thus (8) follows by bounding $\log d/d$ by one, taking $d$ large enough for $2/d\le1/8$ and bounding the square root by $H(s)/8+O(1+Y)$.
No ceiling on the source measure enters this step.

With $t=4(\log2+2Y)/\eta_0^2$, (3) gives conditional probability at most $1/d+\eta_0/2\le\eta_0$.
The other indices cost at most $t$ in (5).
The leading term of $V/U-V_0/U_0$ is $\Delta z^b/U_0^2$.
Applying $U^2\partial/b$ gives initial coefficient $\Delta$ at order $b$, so $\mathfrak m_s(W)\ge-bs$.
The identity $Z_i=1-y_iV/U$ gives $W=-U P_i\partial Z_i/(b y_i Z_i)$, verifying (6) at $k=1,J=b,L=2$.
After absorbing $H(s)/4$, the coefficient of $H(s/4)$ is at most $(4/3)C_0\eta_0\le1/6$.
Iteration from $1/b$ has remainder bounded by $2^{-j}h$ for each fixed input and a convergent sum of $2^{-j}(B+j\log4)$.
This establishes (10) before any choice of a higher order.

The bad set is fixed in the index variable.
For such an index the full angular integral equals the mean log maximum of $\mathcal M,|P_i|$ minus $\mathfrak m_s(P_i)$.
Jensen gives the lower bound $\log|P_i(0)|$ for the subtracted term.
Even if some initial values are very small, the signed sum satisfies
$$
-\sum_{\rm bad}\log|P_i(0)|
\le\sum_{\rm good}\log|P_i(0)|
\le d(\log\mathcal M(0)+\log2+Y).
$$
Hence these rows cost at most $H(s)/4+O(B)$ after normalization, also at $s=0$.
Equation (4) pays for all but one good index, with conditional probability exactly $1/d$ for the remaining event.
Applying (7) at positive depth and absorbing the quarter gives (11).
For $\rho=C_6k/d\le1/2$ the same discrepancy works at every required smaller depth in the application below.
The extra depth cost is $\rho\log4\sum_{j\ge0}j\rho^j=O(k/d)$ and the remainder is at most $\rho^j h$.
This gives (12) with absolute constants independent of both degrees and all root moduli.

### Interpolation, rounding and the two outcomes of truncation

For $h\le K$ the two individual lengths from C147 v203 sum to at most twice its bound, absorbed by increasing $C_9$.
Otherwise $H(1/b)\le C_3B<K<h$ gives an interior $\sigma$ by continuity, without strict monotonicity.
The choice of $N$ gives $(N-1)\sigma\le1<N\sigma$.
The analytic denominator in v993 has real coefficients by symmetry, constant $e^K$ and boundary modulus equal to the maximum at this radius.
The maximum principle and Parseval bound the combined squared coefficient norm of the quotients by two.
The multipliers $e^{j\sigma-1}\le1$ for $j<N$ restore the common germ multiplying $V,U$ with constant $e^{-1-K}$.

I checked the quantitative collision argument with mesh $\tau=e^{-K-1}/4$ and digit bound $m_{\ast}=\lceil e^{C'(1+K)}\rceil$.
For squared weight $v\le2$, centering and the fourth moment expansion bound the rounded second moment by both $4(m_{\ast}/\tau)^2v$ and $48(m_{\ast}/\tau)^4v^2$.
Gaussian comparison at $(\tau/m_{\ast})^2$ and $\log(1+v^{-2})$ gives the two entropy bounds in v203 (3), using boundedness of $\sqrt v\log(1+v^{-2})$ and deterministic output at zero.
Choose $C'$ large enough for $\tfrac32(\log(m_{\ast}/\tau)+c_1)+1<2\log(2m_{\ast}+1)$.
Then $\epsilon=c(\tau/m_{\ast})^8$ with a sufficiently small absolute $c>0$ gives $2c_2(m_{\ast}/\tau)^4\sqrt\epsilon\le1$.

In the translation estimate each failed test adds disjoint mass greater than $\epsilon$ inside the enlarged box.
At most $\lceil2/\epsilon\rceil$ enlargements by factors $O(1/\epsilon)$ and the covering of each doubled box by at most two translates per coordinate give $\log l\ll\epsilon^{-2}\log(2/\epsilon)$ for the number of shifts.
At most $3l/2$ output positions exceed the small mass threshold and the squared weights sum to at most $2l$.
Subadditivity therefore gives entropy strictly below $2l\log(2m_{\ast}+1)$.
The colliding differences have joint length at most $4m_{\ast}l\le L$ since $\log(1/\epsilon)=O(1+K)$ and $K=O(B)$.
For the boundary version, square summability and finitely many inputs give a finite union of rounded supports, and the separation is $e^{-h}$ with mesh $e^{-h}/4$.

Dividing out the greatest common power of $z$ preserves every coefficient error, including when one entry is zero.
A first discrepancy below $N$ would give a coefficient of modulus at least $4\tau$ at the same order in the unrounded difference $A_1 f-A_2 g$ of v993 (14), exceeding the error $\tau$.
The constant equation then forces $A_1(0)\ne0$ since $U_0\ne0$ and at least one constant survives.
Truncation below $N$ preserves the congruence.
For consecutive gap endpoints $u<v$ with $v-u\ge N/L$, truncating again below $v$ keeps agreement modulo $z^v$.
Such a gap exists since the union begins at zero and integrality bounds its size by the joint length.

If a discrepancy remains, $J\ge v$ and $1-l/J\ge(v-u)/v\ge1/L$ for every retained exponent $l$.
Each Euler derivative increases the required denominator power by at most one.
Annihilating $A_2$ leaves the operator acting on $(A_1V-A_2U)/U$, giving the initial coefficient in v1003 of modulus at least $L^{-k}$.
The mean is at least $-k\log L-Js$.
Annihilating $A_1$ also allows the argument $-A_1 Z_i/y_i$.
Moving $z^a$ through the factors shifts them by $(a-l)/J$ of modulus at most one.
Expansion costs at most $2^k\ell(A_1)$ times $|Z_i|D_i/|y_i|$ before clearing the denominator, verifying (6) uniformly down to every smaller positive depth.

Choose $a$ after $C_9$ with $aC_9\le1/2$.
Then $\log L\le\sqrt{\log d}$ and $L\log(2L^2d)/d=o(1)$ uniformly, including when $Y$ grows within the threshold.
At $s=\min(\sigma,1/J)$ one has $Js\ge1/L$ and $H(s)\ge H(\sigma)$.
Since $k\le L$, (12) would give $K\le C_7B+o(1)$, impossible because $K-C_7B=(C_3+3)B\ge3$.

In the exact case $A_2\ne0$ and the common polynomial multiplier cancels away from a finite set.
The resulting ratio is at most $L/|A_1-y_iA_2|$.
A nonzero integral two-column minor survives subtracting $y_i$ times the second row, so expansion against that row gives a coefficient of modulus at least $1/(2L)$ in the difference.
Fourier extraction bounds its supremum below by the same amount.
For $n\ge2$ nonzero terms, the frequencies are purely imaginary and the normalized measure $p>0$ of the sublevel set at $(2L)^{-1}e^{-u}$ satisfies $1\le(C/p)^{n-1}e^{-u}$ by BS13.
Thus $p\le Ce^{-u/L}$ since $n\le L$, with the null and single-term cases immediate.
Averaging over the indices and intersecting with the chosen good index costs at most
$$
\frac{\log(2L^2)}d+\int_0^\infty\min(1/d,Ce^{-u/L})\,du
\ll \frac{\log(2L^2)+L\log(2d)}d=o(1).
$$
This avoids conditioning the sublevel estimate on the selected row.
Returning to (5) at zero gives $h\le h/4+O(B)+o(1)$ and hence the linear height bound.
The first inequality of (1) and eventual inclusion of bounded $B$ in the threshold give the stated equivalence for bounded $Y$.

### Powers and the selected conjugate

I used only the hypotheses of v999 (1) for the first part of (13).
Every positive power has $d$ distinct conjugates and is a unit, so $m(P_{\alpha^e})=e\mu$ for each positive integer $e$.
At $x=\alpha^q$ the reduced denominator is nonzero and the prescribed value forces $P_{\alpha^q}\mid T/c$ by monic division.
Removing one copy counts all remaining multiplicities and gives $M=b_j+q\mu/d$ and $Y=j\mu/d$.
Cross multiplication gives $A_1(x)=\alpha^j A_2(x)$ even at a common zero of the presentation.
For integers $1\le j<q$ the two exponent classes are disjoint, so the vanishing polynomial $A_1(z^q)-z^j A_2(z^q)$ is nonzero and its length equals the joint length.
The minimum $\lambda(\alpha)$ exists and exceeds two by nontorsion and $\alpha\ne0$.
Below or at the threshold $\log\log\lambda(\alpha)\le CB$, and above it $B>a\log\log d$.
Since $B\le1+b_j+2q\mu/d$, this proves (13) also for fixed $q$.
If $\lambda(\alpha)\to\infty$ the minimum diverges, giving the asserted uniform divergence for each fixed bound on $q\mu/d$.

For shrinking strict records put $K_0=\mathbb Q(\alpha)$, $F=\mathbb Q(\alpha^e)$ and $\gamma=N_{K_0/F}(\alpha)$.
The extensions of a given embedding of $F$ agree in modulus on $\alpha$, so the positive parts of their logarithmic moduli sum to the positive part of the logarithm of the modulus of the image of $\gamma$.
Thus $\mu=[F:\mathbb Q(\gamma)]m(P_\gamma)$.
A proper subfield $F$ would give a lower-degree unit of measure in $(0,\mu]$, contradicting strict decrease for any such $e$.
Eventual reciprocity follows from Smy71 since $e^\mu$ falls below the real root greater than one of $X^3-X-1$ and $\alpha$ is a nontorsion algebraic integer.

Under mere divisibility a pole at $x$ would give $T(x)=U(x)^d\ne0$.
Thus $R(x)=\beta^j$ for a conjugate $\beta$, and $\mathbb Q(\beta)=\mathbb Q(\beta^j)\subseteq\mathbb Q(x)=\mathbb Q(\alpha)$ is equality by degree.
A rational polynomial representing $\alpha$ in $\beta$ is nonconstant and after normalization selects $\beta$ in the pullback of the original record.
Part 1 of v920 applies with both ceilings one, relative degree one, $\beta$ in the splitting field and all its powers preserving degree.
Its selection of the prescribed inverse pair uses the independently supported alternating action on the inverse pairs.
In the matching argument a fourth power of a lifted three-cycle still induces that cycle and fixes both roots over each fixed label.
Distinct labels would thus give a nonsolvable permutation image on the remaining labels of the block, contrary to the solvable extension in v920.
The measure identity for $\beta=\xi\alpha^n$ forces $|n|=1$.
Raising to the order of $\xi$ cannot identify distinct conjugates, so $\beta=\alpha^{\pm1}$.
Reciprocity of $P_{\alpha^j}$ makes inversion preserve the primitive polynomial up to sign and the complement cost.
All thresholds here use the original orbit, independently of $q$ and $j$.

### Source evidence and limits

I found the local source evidence sufficient for these uses.
I used Den09 v1, §1, pp. 1–2 for the total measure and Smy08 v2, pp. 322–327 for the division by degree in absolute height.
I accept Hay59, TIFR electronic edition, Part I §1.2, (1.2), pp. 1–4 with integrable boundary zeros of zero radial weight and the contribution $-Js$ restored for an initial monomial.
I accept BS13, author-hosted journal edition, Theorem 2.1, p. 556 for complex coefficients and ordinary suprema on measurable subsets of $[0,2\pi]$, and Smy71, published p. 169 at the strict measure cutoff.
R1610 identifies Mil20b v3.08, Proposition 8.1 for extension of valuations to the finite separable splitting field, Mah64, Theorem 1 for the discriminant estimate and CGHR23, §4 for the differentiated Poisson method.
I accept the valuation extension at that scope and checked the discriminant and analytic estimates above.
I used the recorded source inspections without reopening the publications or auditing the original external proofs.

I compared the prior findings below at their indicated interfaces after my mathematical checks.
In particular the large-degree selection result of v920 is an accepted project input for the strict record clause.
I checked its specialization and the choice of conjugate without repeating the full group classification behind the block theorem.
Growth of $\lambda(\alpha)$ and existence of small-cost returns remain separate questions.
The inverse bound supplies no vanishing comparison error for general bounded positive $Y$ and leaves the unrestricted positive gap question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v1003 · origin](../../claims/Yin_C_G0345_v1003.md#origin) | I checked the comparison range for the height of a powered source. |
| [Finding](#finding) | [C345 v1003 · statement](../../claims/Yin_C_G0345_v1003.md#statement) | I checked both unconditional bounds, the threshold implication, simultaneous constants and the boundedness equivalence. |
| [Finding](#finding) | [C345 v1003 · distances](../../claims/Yin_C_G0345_v1003.md#distances) | I checked ordered pairs, normalization, both separation cases, ties and the exceptional counts in (2)–(4). |
| [Finding](#finding) | [C345 v1003 · local](../../claims/Yin_C_G0345_v1003.md#local) | I checked the circle comparison, the mean with variable source height, per-index tails and conditioning in (5)–(7). |
| [Finding](#finding) | [C345 v1003 · first](../../claims/Yin_C_G0345_v1003.md#first) | I checked the determinant, content absorption, signed first derivative and iteration in (8)–(10). |
| [Finding](#finding) | [C345 v1003 · rows](../../claims/Yin_C_G0345_v1003.md#rows) | I checked the fixed bad rows, initial product, moving good index and uniform recursion in (11)–(12). |
| [Finding](#finding) | [C345 v1003 · threshold](../../claims/Yin_C_G0345_v1003.md#threshold) | I checked both radii, length, gap truncation, the discrepancy operator, interpolation and the exact boundary estimate. |
| [Finding](#finding) | [C345 v1003 · range](../../claims/Yin_C_G0345_v1003.md#range) | I checked (13), the complement, fixed and varying exponents, uniform divergence and the strict record reduction. |
| [Finding](#finding) | [C345 v919 · pullback](../../claims/Yin_C_G0345_v919.md#pullback) | I checked the jointly primitive rows, factors, poles and behavior under reversal. |
| [Finding](#finding) | [C345 v919 · content](../../claims/Yin_C_G0345_v919.md#content) | I checked (2) for arbitrary source measure and signed powers. |
| [Finding](#finding) | [C345 v919 · first-determinant](../../claims/Yin_C_G0345_v919.md#first-determinant) | I checked the index, valuation minima and ordered pairs including the unit determinant case. |
| [Finding](#finding) | [C345 v919 · scale](../../claims/Yin_C_G0345_v919.md#scale) | I checked the Vandermonde estimate with the actual total source measure. |
| [Finding](#finding) | [C345 v993 · common](../../claims/Yin_C_G0345_v993.md#common) | I checked continuity, monotonicity and the center lower bound for the joint mean. |
| [Finding](#finding) | [C345 v993 · annulus](../../claims/Yin_C_G0345_v993.md#annulus) | I checked the kernel and disk factor integrals in (9)–(10) before summing over indices. |
| [Finding](#finding) | [C345 v993 · circle](../../claims/Yin_C_G0345_v993.md#circle) | I checked the local disk covering and Cauchy estimates separately for each root. |
| [Finding](#finding) | [C345 v993 · rounding](../../claims/Yin_C_G0345_v993.md#rounding) | I checked the common analytic germ, coefficient rescaling, shifts and integral congruence in (13)–(14). |
| [Finding](#finding) | [C345 v993 · orders](../../claims/Yin_C_G0345_v993.md#orders) | I checked the two orders, the retained gap and the differential operator calculation in (16). |
| [Finding](#finding) | [C345 v995 · statement](../../claims/Yin_C_G0345_v995.md#statement) | I compared the vanishing source height hypothesis of the earlier estimate. |
| [Finding](#finding) | [C345 v995 · local](../../claims/Yin_C_G0345_v995.md#local) | I checked the dependence of (10)–(11) on the mean of the individual bounds. |
| [Finding](#finding) | [C345 v995 · contact](../../claims/Yin_C_G0345_v995.md#contact) | I checked both signs of the logarithm and the restriction of the common term in (12)–(13). |
| [Finding](#finding) | [C345 v995 · threshold](../../claims/Yin_C_G0345_v995.md#threshold) | I checked the absolute digit choices, double exponential length in (15) and truncation. |
| [Finding](#finding) | [C345 v995 · boundary](../../claims/Yin_C_G0345_v995.md#boundary) | I checked cancellation, the minor and the measurable sublevel argument with event probability one over the degree. |
| [Finding](#finding) | [C147 v203 · estimate](../../claims/Yin_C_G0147_v203.md#estimate) | I used the two length bounds in (1) for nonzero integral rows and normalized arclength. |
| [Finding](#finding) | [C147 v203 · shifts](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the mass bound, growth of the boxes and the number of shifts in (2). |
| [Finding](#finding) | [C147 v203 · rounding](../../claims/Yin_C_G0147_v203.md#rounding) | I checked (3), the strict entropy inequality and the length of the exact pair. |
| [Finding](#finding) | [C147 v199 · separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked the analytic denominator and the first nonzero coefficient test. |
| [Finding](#finding) | [C147 v199 · entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the digit moments and Gaussian comparison used in the two estimates. |
| [Finding](#finding) | [C147 v199 · collision](../../claims/Yin_C_G0147_v199.md#collision) | I checked subadditivity for the finite rounded list and the consequence of a collision. |
| [Finding](#finding) | [C345 v999 · statement](../../claims/Yin_C_G0345_v999.md#statement) | I used only the unit, measure and field hypotheses of (1). |
| [Finding](#finding) | [C345 v996 · statement](../../claims/Yin_C_G0345_v996.md#statement) | I checked the strict record and return conventions, including the count of complementary factors. |
| [Finding](#finding) | [C345 v996 · orientation](../../claims/Yin_C_G0345_v996.md#orientation) | I checked the pole test, field equality and identification of the image independently of the size of the powers. |
| [Finding](#finding) | [C933 v35 · records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict decrease, eventual reciprocity and norm descent for all powers. |
| [Finding](#finding) | [C933 v178 · inputs](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the powered minimal polynomials and their total measures. |
| [Finding](#finding) | [C345 v920 · selection](../../claims/Yin_C_G0345_v920.md#selection) | I checked part 1 for the original record and a selected conjugate in its own root field. |
| [Finding](#finding) | [C345 v920 · solvable](../../claims/Yin_C_G0345_v920.md#solvable) | I checked the matching argument and exclusion of a distinct inverse pair. |
| [Finding](#finding) | [C345 v920 · powers](../../claims/Yin_C_G0345_v920.md#powers) | I checked the degree-preserving specialization and exact measure of the selected preimage. |
| [Finding](#finding) | [C345 v264 · labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked the inverse pairs when power preservation makes each torsion class a singleton. |
| [Finding](#finding) | [C345 v270 · statement](../../claims/Yin_C_G0345_v270.md#statement) | I checked the bounded measure and degree hypotheses for the independently supported actions in (1). |
| [Finding](#finding) | [C345 v270 · partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the block sizes and independence used by the lifted cycles at the accepted primitive action inputs. |
| [Finding](#finding) | [C901 v106 · statement](../../claims/Yin_C_G0901_v106.md#statement) | I compared the singleton matching interface in (1) used in v920. |
| [Finding](#finding) | [Den09 U001 · mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral, leading scalar and one-variable root formula. |
| [Finding](#finding) | [Hay59 U001 · hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula, multiplicities and treatment of boundary zeros. |
| [Finding](#finding) | [BS13 U001 · bs13-u001](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 with complex coefficients, imaginary frequencies and normalized measurable sets. |
| [Finding](#finding) | [Smy08 U001 · smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute logarithmic height convention for the original and powered minima. |
| [Finding](#finding) | [Smy71 U001 · smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative cutoff for reciprocity of the original record. |
| [Finding](#finding) | [R1610 · source-completeness-and-prior-coverage](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) | I used the source inspection for the valuation extension, discriminant attribution and analytic method. |
| [Finding](#finding) | [R1610 · finding](Yin_R_G1610_v1.md#finding) | I compared the normalization and finite valuation checks for v919 (2). |
| [Finding](#finding) | [R1480 · finding](Yin_R_G1480_v1.md#finding) | I compared the normalized arclength qualification and scope of the presentation result. |
| [Finding](#finding) | [R2330 · finding](Yin_R_G2330_v1.md#finding) | I compared the individual derivative, discrepancy, length and boundary checks at the former range. |
| [Finding](#finding) | [R2331 · finding](Yin_R_G2331_v1.md#finding) | I compared the original orbit and both orientations in the return test. |
| [Finding](#finding) | [R1611 · finding](Yin_R_G1611_v1.md#finding) | I checked the recorded coverage of the selected root, matching and degree in v920 part 1. |
| [Finding](#finding) | [R0562 v270 · finding](Yin_R_G0562_v270.md#finding) | I checked the recorded block action coverage and its reliance on the classical exclusion. |
