---
author: Yin
---

# Initial blocks, reflected evaluations and volumes of polynomial shifts

## Finding

At 2026-12-31T01:14 UTC I found no mathematical gap in (1) through (4) or their stated consequences in [C1004 v20](../../claims/Yin_C_G1004_v20.md#statement).
I reviewed the entire working candidate with SHA-256 `9E8B2F88A097A6D3D6E37184FA36D9759909F15815C2D162E7B5098C3A9F56DE`.
Sheng Yin is the human record author.
I worked as a delegated agent in a fresh isolated context and took no part in developing the proof.
I received the fixed input, the scope of the intermediate review and the points to challenge.
I formed my first findings from the candidate and the mathematical passages of its cited inputs with assessment histories withheld.
Only then did I compare the selected input decisions, relevant earlier review passages and local source evidence.
I received no proof development dialogue or defense and used no earlier verdict to establish a new step.

### Boundary logarithms and the mutual pairing

I used probability arclength and total natural logarithmic measure throughout.
A root $x$ contributes a scalar $\log\max(1,|x|)$ and Fourier coefficients $-\overline{w(x)}^k/(2k)$ for $k>0$ to its boundary logarithm.
At a circle root the radial series converges in $L^2$ by square summability, and a zero root contributes only the nonpositive interior term $\log|z|$.
Pairing the two frequency signs with the smoothed multiplier gives (5) with the minus sign and factor two.
The squared geometric sum at frequency $k$ has mean $|k|$, so polarization of the chord integral introduces no additional factor.
The reflected factor inequality loses $y/2$ per root.
The convex function $(a,b)\mapsto\tfrac12\log(e^{2a}+e^{2b})$ increases by the common shift of its arguments, so Poisson averaging gives (6) with the larger degree $N$.
Coprimality makes $F$ smooth and allows the limit of $(F-P_yF)/y$ before further positive smoothing.

With the notation of the energy argument, $p-F_y$ and $a-F_y$ vary in opposite directions with $p-a$.
Thus every product of differences in their mutual pairing is nonpositive.
In the expansion, $2[p,a]=N m(A)-S_X a$, and the two terms involving one copy of $F_y$ give $-(N+q)\overline{F_y}+S_X F_y+S_A F_y$.
The remaining sums dominate $S_A p$ by positivity.
Each pair of roots has two factors of damping and loses at most $y$ in the logarithm.
The normalized distance comparison follows from the disk identity after reflection for roots on the same side, with equality before damping for roots on opposite sides.
Adding $q m(X)$ restores the leading coefficient of $X$ to power $q$ and leaves exactly $-N m(A)$ beside the log resultant and $-yNq$.
The integral coefficient determinant has the block of $q$ leading coefficients of $X$ and the multiplication block modulo $X$.
Its local triangular diagonals count every repetition, and for constant $A$ the product is $A^N$.
The determinant is a nonzero integer.
Uniform convergence of the two reflected moduli and the positive minimum of their joint norm give uniform convergence of $F_y$.
Lower semicontinuity of the Fourier sum at fixed degrees now gives (7).

### Uniformity at a variable radius

For (8), failure of every dyadic mass test would bound the crossing integral by $\lambda\sum_{j\ge0}(j+1)^{-2}/4<\lambda$.
At fixed $j$ no positive radius can survive indefinitely among disjoint choices at least half the remaining supremum.
Using closed balls prevents double counting atoms, and threefold enlargement covers the discarded centers even for balls covering the circle.
The integrated cost at that level is $O(2^{-j}(j+1)^2\sigma(\mathbb T)/\lambda)$.
The squared triangle inequality bounds each positive cone in (9) by the crossing at threshold $\lambda/3$.
The floor adds at most $1/d$ to the mean and also handles zero mass.

When $l>2T$, the maximum of the two logarithms gives $l\le |m(X)-m(A)|+2N\log 2$, hence $l\le4N\log 2$.
Thus $N\le(1+K)d$ suffices for $S=O_K(\kappa^{-1/2})$ at small $\kappa$.
The factor $\kappa(1+S)$ can be made small enough for (11) before choosing $\epsilon$.
For (12) one needs a lower bound on kernel mass integrated in the output angle.
On the arc of radius $\sqrt\epsilon\,s(u)$ the relative change from $\epsilon s(u)$ is at most $\sqrt\epsilon$, and the tail of the fixed kernel has mass $O(\sqrt\epsilon)$.
The bounded logarithmic derivative on that arc gives the required lower bound uniformly down to the floor.
Applied to $F-L_U\ge0$, it bounds the signed mean of $P_{y(t)}L_U-L_U$ from above after adding the change of $F$.
The latter costs at most $(\epsilon\bar s\,\mathcal D(F)/2)^{1/2}$ by radial integration.
Here (7) gives $\mathcal D(F)\ll_K dl$ before (10) is available.
Twice the integrated negative part costs at most $N\epsilon\bar s$, so $d\bar s\ll_\kappa l$ closes the absolute estimate.

The measure of interior depths for each $U$ has total mass $m(U)-\log|U(0)|\le m(U)$ for the integer inputs.
In (13) the possibly singular range has $x<s$ and $s/2\le\alpha\le4s$.
There $s\alpha/(s^2+x^2)\ge1/4$ and the translated logarithmic singularity has bounded integral even at either endpoint.
Outside that range the denominator controls $s^2+x^2$ for bounded depth, and for $\alpha>4S+1$ the bounded logarithmic derivative gives $O(s)$.
In a sequence violating (14), the two normalized Green terms therefore vanish in measure.
The error for $X/A-1$ has the positive correction $G_A$ and the decay $-nsv$, so (11) forces the quotient to tend to one in measure.
Consequently $P_{sv}L/(ds)$ tends to zero in measure on $[1,2]$.
For complex $v$ on a compact subset of the right half-plane, the real part of $sv$ controls the two hyperbolic sine factors for $|x|=O(s)$.
At larger distances the angular separation controls both factors for small $s$, and compactness suffices for $s$ bounded below.
The resulting bound by a constant times $I_\sigma(t,s)/d$ gives local uniform boundedness.
The disk of center $3/2$ and radius $3/2-\epsilon/2$ contains the segment and $\epsilon$, so any subsequential holomorphic limit vanishes on the segment by continuity and at $\epsilon$ by uniqueness.
The exceptional integrals cost $O_\epsilon(R+T/\beta)$ by (8).
Choosing $\epsilon$ and then $\theta$ absorbs the two terms involving $l$ with constants depending only on $\delta,K$.

### Displacement and averaging of the envelopes

For (15) the new crossing uses $f\,d\nu$ and threshold $c_0 n$.
The kernel bound for $s_1(t)\le y\le1$ permits $Cc_0\le1/2$.
If $y<s_1(t)$ and $y\le1$, the arc of radius $(y+1/d)/4$ supplies a fixed fraction of $s_1(t)$ to its Poisson extension, excluding this case after rescaling.
The added constant $2C_1\bar f/n$ handles $y\ge1$.
This gives a Lipschitz bound independent of $b,d,T$ and a mean $O_{\delta,K}(T/d)$ even for large $T/d$.

Where $v>0$ the exponent satisfies $P_yf-ny\le-ny/2<-b$.
The distributional Laplacian of $\chi_\epsilon(v)$ divided by $2\pi$ equals a probability on the transition region minus the unit mass at zero.
The logarithmic singularities of the two functions occur at disjoint points since $A(0)\ne0$.
The flux identity gives the interior sum bounded by $\log(1+e^{-b})-u(0)$, including roots in the transition region by local integrability.
The error per root in taking the positive part is at most $\epsilon$ for each fixed input.
Restoring depths costs at most $2b/n$ per interior root plus its Poisson evaluation, yielding (16) with all repeated roots.

Each positive cap has slope bounded by $2\lambda$.
A witness above level $a$ enlarges its component of $\{s>a/2\}$ by at most $2L_0/\lambda$ times the component length on each side.
Integrating the level lengths gives the stated mean bound, including the full circle.
Using a maximizing lift at the center gives lower bounds at both displaced points even across the angular cut.
The upper second difference is bounded by $2\min(c,\lambda^2v^2/c)$.
Splitting its kernel integral at $c/\lambda$ costs $O(\lambda)$ uniformly in $c$.
Convolution at fixed $\xi<1$ preserves this upper bound and permits passage to the derivative by absolute domination.

Write $H^{(j)}=h_{2^{-j}}$ within this paragraph.
For $i\le j$ the nonnegative test $H^{(i)}$ has mean $O(2^i\bar s)$ and $\Lambda_\xi H^{(j)}\le C2^{-j}$.
Passing to the limit bounds the mutual pairing from above by $C'2^{i-j}\bar s$ without any assumption on its sign.
Symmetry gives an upper sum $O(M\bar s)$ before division by $M^2$.
In (19) the integral with $F-L_A\ge0$ has coefficient $+2$, so the one-sided derivative bound in (18) bounds this term from above by $CT/M$.
The term with $F$ costs $O(\sqrt{dT\,\bar s/M})$, and the mean costs $O(2^M qT/(Md))$.
These estimates prove (2) with no multiplicity restriction.

A gcd including content divides $B$ because $G(0)\ne0$ excludes $z$ and multiplication by $z^n$ preserves content.
When $B\ne0$, the quotient has degree $N-\deg G=n+\deg(B/G)$ between $n$ and $(1+K)d$.
Keeping the same $d,n$ preserves every bound above, while $q$ decreases weakly and $T$ decreases by $2m(G)\ge0$.
Additivity cancels the common measure on restoration.
The case $B=0$ is equality of the polynomials, and $q=0$ gives $m(A)=\log|X(0)|\le m(X)$.
For (1) with $q>0$ take $K=1$, $x=d/q\ge2$, $M=\lfloor\log_2 x\rfloor$ and $b=\log x$.
Then $2^M/x\le1$, $M$ is comparable to $\log(2x)$ and the displacement errors sum to at most $(1+2\log x/\delta)/x$.
For $\Delta=m(A)-m(X)$ the resulting bound is $\Delta\le a(1+2m(X)+\Delta)$ with $a=C_\delta/\sqrt{\log(2x)}$.
Choosing $c_\delta$ so that $a\le1/2$ gives (1) and the one-sided little-oh conclusion with no fixed $\log 2$ loss.

### The leading coefficient and the determinant

Agreement and joint primitivity force $D$ primitive because $q<n$.
Irreducibility, $P\nmid A$ and coprimality with $D$ give $\gcd(PD,A)=1$ over the rationals and $B\ne0$.
At every root of $V$ the identity $x^nB(x)=-A(x)\ne0$ holds.
For $|x|>1$ it converts the left side of the complex estimate into $\log|A(x)|-q\log|x|$, the logarithm of the modulus of the reversed conjugate polynomial at $1/\bar x$.
For $|x|\le1$ the bound for $B$ gives the cost $\tfrac12\log 2$, also valid on the circle.
Averaging (6) at $w(x)$ costs $N/(2d)$ per root.

For $g=n-q$ and $0\le i<g+r$, the negative powers of $z^{i-n}W$ multiplied by $V$ reach at most degree $r-1$, and $i-g\le r-1$.
Thus for $j<r$ the integral columns $E_j$ represent $z^jB$ modulo $V$ in degrees below $r$, also for nonmonic $V$.
Their determinant is the nonzero product of $B(x)$ with multiplicities.
Since $\deg Q_j<g$ for a nonzero quotient, reversal in length $g+r$ puts each reversed column in the kernel of reduction modulo $(t^g,V^*)$.
Multiplication by $V^*$ modulo $t^g$ has diagonal $a=\operatorname{lc}V$, giving quotient order $|a|^g$.
Modulo each prime primitivity supplies a first surviving exponent $k\le r$ that leaves precisely $\min(k,g)$ basis powers, including when $V^*$ vanishes modulo $t^g$ over that field.
The first $r$ powers therefore surject integrally since a nontrivial finite cokernel has a prime order quotient.
The column index is divisible by $|a|^g$, giving (20) and adding exactly the required $g\log|a|$ lower bound.
For a unit the empty product is one and both sides of the first estimate in (4) vanish.

### Transport, density and absorption

The Gram identity uses weight $|V|^2$ and $d!$ copies of the determinant in the permutation integral.
The columns are independent by injectivity of polynomial multiplication.
For $d\ge2$ the two remaining frequencies after integration give the ordered density $d^2-|S_d|^2$, of total mass $d(d-1)$.
For $d=1$ the density is zero.
The squared Vandermonde counts ordered pairs once before halving the logarithm.
The inverse distribution map has mean increment $v$ for each $0<v<2\pi$ and keeps the increment inside that interval.
Since $k''(v)=-1/(4\sin^2(v/2))$, the mean kernel change is nonpositive and the contribution multiplied by $-|S_d(v)|^2$ is nonnegative.
The smooth density has positive minimum for fixed data, so the change of variables preserves logarithmic integrability even at circle zeros and the Jacobian contributes $-d\int\varphi\log\varphi\,d\nu/2$.
This proves (21), including $J_d(V)\ge0$ from the constant density.

In (4), $N\le(1+K)d$ ensures $\varphi\ge1-\tau N/d\ge1/2$.
The negative sign in the density converts the linear term after centering to $+\tau(\Sigma_V F-r\bar F)$ by (5).
Both frequency signs with kernel coefficients $-1/(2|j|)$ give the cost $\tau^2\mathcal D(G)$.
The entropy cost is at most $2\tau^2\mathcal D(F)$ since $|j|e^{-2|j|/d}\le d$.
Thus $C=3$ suffices independently of all degrees.
Neither estimate in (4) needs the small degree cutoffs.

Eliminating the same $\Sigma_V F$ and dividing by $g\ge\delta d$ bounds $m(V)$ by $C_1(J_d(V)/(\tau d)+(\tau+r/d)T)$ using (10).
Inserting (2) at $b=0$ costs at most $3+\log 2$ in the constant term because $m(P)\le1$.
Choosing $M$, then $\tau$, then $c$ as stated bounds the total coefficient of $T$ by $1/8+1/8+1/4$ since $r\le\deg D$.
This proves (3) uniformly for each permitted factor.
Taking all positive-measure factors with multiplicities leaves $m(D/V)=0$.

### Scope and source evidence

The earlier discriminant estimate gives context only.
The candidate derives the contact comparison with the original integer coefficients, preserving the integral resultant even when $|X(0)|>1$.
I checked the cited local source passages for the conventions and attributions below.
Hay59's centered corollary supplies the signs despite the display issue documented in the electronic edition.
The candidate also derives the circle average, resultant determinant, content argument and integration identity locally.
I found no missing source input for these uses.
I did not inspect the external originals anew or reassess unrelated conclusions in the earlier claims.

For a proposed sequence under the denominator hypotheses with $q,\deg D=o(d)$ and $T\to\infty$, (3) forces $J_d(V)\gg_{\delta,K}dT$ whenever $m(D/V)=o(T)$.
A simultaneous upper estimate $J_d(V)=o(dT)$ for such a factor even on a subsequence would contradict this.
The proof gives neither that selection and upper estimate nor existence of approximations of the required degrees and order on unrestricted inputs.
This review concerns only the intermediate result and makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v20 origin](../../claims/Yin_C_G1004_v20.md#origin) | I checked the comparison with the earlier variable region and discriminant cost. |
| [Finding](#finding) | [C1004 v20 statement](../../claims/Yin_C_G1004_v20.md#statement) | I checked the normalizations, degree parameters, all four inequalities and their sequence consequences. |
| [Finding](#finding) | [C1004 v20 roots](../../claims/Yin_C_G1004_v20.md#roots) | I checked the reflected logarithms, mutual pairing, smoothing and signs in (5) and (6). |
| [Finding](#finding) | [C1004 v20 energy](../../claims/Yin_C_G1004_v20.md#energy) | I checked the nonpositive pairing, actual degrees in the resultant and limiting argument in (7). |
| [Finding](#finding) | [C1004 v20 radii](../../claims/Yin_C_G1004_v20.md#radii) | I checked the disjoint covering and the Lipschitz majorant in (8) and (9). |
| [Finding](#finding) | [C1004 v20 mean](../../claims/Yin_C_G1004_v20.md#mean) | I checked the signed boundary transfer, Green terms, complex continuation and uniform constants in (10) through (14). |
| [Finding](#finding) | [C1004 v20 barrier](../../claims/Yin_C_G1004_v20.md#barrier) | I checked every range of the radius in (15) and the displaced Jensen estimate (16). |
| [Finding](#finding) | [C1004 v20 envelopes](../../claims/Yin_C_G1004_v20.md#envelopes) | I checked the level sets, lifted second difference and sum of signed pairings in (17) and (18). |
| [Finding](#finding) | [C1004 v20 sampling](../../claims/Yin_C_G1004_v20.md#sampling) | I checked the positive defect, both energy factors and all multiplicities in (19). |
| [Finding](#finding) | [C1004 v20 block](../../claims/Yin_C_G1004_v20.md#block) | I checked content removal, unchanged degree parameter, endpoint cases and absorption without a constant loss. |
| [Finding](#finding) | [C1004 v20 places](../../claims/Yin_C_G1004_v20.md#places) | I checked the complex evaluations, integral representatives, reversal, surjection and determinant index in (20). |
| [Finding](#finding) | [C1004 v20 transport](../../claims/Yin_C_G1004_v20.md#transport) | I checked the permutation integral, ordered pairs, change of variables, concavity and half logarithm in (21). |
| [Finding](#finding) | [C1004 v20 density](../../claims/Yin_C_G1004_v20.md#density) | I checked positivity, mean, both Fourier signs and the absolute quadratic cost in (4). |
| [Finding](#finding) | [C1004 v20 absorb](../../claims/Yin_C_G1004_v20.md#absorb) | I checked the common evaluation sum and order of choices for (3). |
| [Finding](#finding) | [C1004 v20 scope](../../claims/Yin_C_G1004_v20.md#scope) | I checked the sufficient subsequence contradiction and the remaining existence and volume questions. |
| [Finding](#finding) | [C345 v987 statement](../../claims/Yin_C_G0345_v987.md#statement) | I checked precisely the pair hypotheses in (2) and the primitive denominator consequence. |
| [Finding](#finding) | [C345 v987 layers](../../claims/Yin_C_G0345_v987.md#layers) | I checked how multiplicity and the degree logarithm enter the earlier comparison. |
| [Finding](#finding) | [C345 v983 statement](../../claims/Yin_C_G0345_v983.md#statement) | I checked the padded coefficient columns and square root of the Gram determinant. |
| [Finding](#finding) | [C917 v87 weighted-entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | I checked the two single entries of weight one and the actual degrees. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | I checked the two-sided Fourier normalization. |
| [Finding](#finding) | [C917 v87 arithmetic](../../claims/Yin_C_G0917_v87.md#arithmetic) | I checked (9) through (11) for the reflected evaluations, cross distances and resultant loss. |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | I checked (3) for arbitrary finite positive measures, including atoms. |
| [Finding](#finding) | [C345 v956 radial](../../claims/Yin_C_G0345_v956.md#radial) | I checked the interior root terms in (5) and (6) and the boundary inequality (7). |
| [Finding](#finding) | [C345 v961 statement](../../claims/Yin_C_G0345_v961.md#statement) | I checked the constant approximant case of (1) and the distinction in constant terms. |
| [Finding](#finding) | [C345 v961 energy](../../claims/Yin_C_G0345_v961.md#energy) | I checked the radial integral of the derivative of the Poisson extension. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked the crossing majorant and dependence on the upper radius. |
| [Finding](#finding) | [C345 v961 transfer](../../claims/Yin_C_G0345_v961.md#transfer) | I checked the mass bound in the output angle and the treatment of the negative part. |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#comparison) | I checked the sign of the pole term and the compactness argument for the signed difference. |
| [Finding](#finding) | [C345 v961 absorption](../../claims/Yin_C_G0345_v961.md#absorption) | I checked the exceptional integrals and order of choices controlling the mean. |
| [Finding](#finding) | [C345 v986 statement](../../claims/Yin_C_G0345_v986.md#statement) | I checked the normalization of the earlier variable region and its root cost. |
| [Finding](#finding) | [C345 v986 barrier](../../claims/Yin_C_G0345_v986.md#barrier) | I checked the three radius ranges and the strengthening of the Poisson bound to half the available decay. |
| [Finding](#finding) | [C345 v986 jensen](../../claims/Yin_C_G0345_v986.md#jensen) | I checked the logarithmic masses and the effect of the additional constant displacement. |
| [Finding](#finding) | [C345 v986 denominator](../../claims/Yin_C_G0345_v986.md#denominator) | I checked the complex inequality (7) for interior, circle and exterior roots. |
| [Finding](#finding) | [C933 v230 transport](../../claims/Yin_C_G0933_v230.md#transport) | I checked (7) with logarithmic weight twice the boundary logarithm, probability arclength and a smooth positive density. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the preprint v1 Section 1 convention including the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, corollary (1.2), for the centered formula with boundary zeros. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention for the resultant of polynomials of their actual degrees. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for contents over the integers. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | I checked the attribution of the conjugate determinant integral to preprint v1, page 2, (1.7). |
