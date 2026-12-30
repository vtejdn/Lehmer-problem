---
author: Yin
---

# Independent review of the joint height estimate in C999 v9

## Finding

At 2026-12-30T10:52 UTC I found no mathematical gap in (1) or (2) of [C999 v9](../../claims/Yin_C_G0999_v9.md#statement) under the stated hypotheses.
I reviewed the entire 10,743-byte working file at SHA-256 `708DCB9C0A449C5374CBE65EAB43280D6C6E9429D320B9549B2B9288A7F56CB0`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the mathematical scope, the requested checks and the main agent's startup information.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld, without proposer dialogue or defenses.
I then compared the relevant decisions, the selected reviews of v5 and v7 and the local source evidence.

The local error is linear in $W$ with an absolute constant for every permitted complex input.
The arithmetic bound holds uniformly for sufficiently small positive $\mu$ along the sequences in v7, including varying coefficient fields and independent kernel choices at each embedding.
This intermediate review makes no Task determination and gives no conclusion about which poles survive cancellation.

### Occupied positions and the two node ranges

Since $r_0\ne0$, the folded support contains zero and $1\le M\le n+1$.
At any occupied position division by $r_j$ gives v5 (2), and reciprocity of the kernels gives the same relation at $N-j$.
The two signs preserve monicity and reciprocity because $N$ is even, and either sign is admissible at zero linear coefficient.
After conjugate pairing the constant coefficient and even degree force even multiplicities at both real endpoints.
Each oriented pair contributes $(1+X)^2-tX$ with $0\le t\le4$, giving $\sum t=T_i$.
The choices $A=W$ and $\eta=e^{-W}$ satisfy v5 (1) since $W\ge1$, $T_i\le W$, and the negative logarithm of each of $T_i,\lambda,1-\lambda$ is at most $W$.
I checked the parameter dependence directly in the proof of v5.

The identity $N^2(y_j-y_l)=(j-l)(N-j-l)$ separates the nodes for $0\le l<j\le n$.
The normalized coefficient of $X^k(1+X)^{N-2k}$ at index $j\le n$ is $c_kp_k(y_j)$ by the binomial ratio, including zero for $k>j$.
The largest $2k$ factors of $N!$ have geometric mean at least $N/e$ for $k>0$, so $1\le c_k\le e^{2k}$ including $k=0$.
Consequently $|W_i(y)|\le H_i(-e^2(|y|+1/4))$ by coefficient signs.
Interpolation uses the occupied nodes, and coefficient extraction uses the consecutive nodes defining $p_k$.
The residue at a node in v5 (8) subtracts its Lagrange term.
In (9) higher basis terms leave polynomials and lower ones have zero total residue by quadratic decay at infinity.
This recovers the coefficient without a node spacing loss.
Since $U_i(0)=1$, we have $J_i(0)=1$, and $V_i=K_0J_i(s)$ is a reciprocal polynomial of degree $N$ because $\deg J_i\le M-1\le n$.
Factoring out $K_0$ almost everywhere gives v5 (7) since $m(K_0)=0$.

One admissible absolute choice is $C_0=20000$.
For $M\le C_0W$ the radius two growth bound is $B=\exp(9e^2W/4)$.
On $|y|=1$ the remainder in (8) is at most $2B(5/7)^M$, so (9) gives $|[s^l]J_i|\le3B(4/3)^{l+1}$.
Thus $\log^+|J_i|$ is bounded by $\log(3BM)+M\log(4/3)+(M-1)\log^+|s|$.
The last logarithm has a fixed finite mean since $|s|=|1+X|^{-2}$ on the circle away from $-1$.
The total is $O(W)$, including $M=1$.

For $M>C_0W$ the odd relation has constant term $2\lambda,-2,-2(1-\lambda)$ for the respective sign pairs $(+,-),(-,+),(-,-)$.
Its unit circle maximum is at most $2\exp(5e^2W/4)$.
Each odd occupied node contributes at least $\log4$ in Jensen's formula, so there are at most $(1+5e^2/4)W/\log4$ of them in these cases.
Consequently $D$ has at least $M/2$ distinct zeros among the nodes, including the case of two positive signs where all nodes work.

Each $\log H_i(-L)$ increases continuously from zero to infinity since $T_i>0$.
Their maximum is at most $WL$, so the selected $L$ satisfies $L\ge\kappa M/W>64e^2$.
Hence $r>32$, $S>1$ and $e^2(r+1/4)\le L$.
On $|y|\le r/4$ formula (8) costs a contour factor at most $4/3$ and at most $(r/4+1/4)/(r-1/4)\le1/2$ per node.
With $c=7\log(2)/16$ this gives $|D|\le(8/3)e^{-cM}$ and $|W_i-U_i|\le(4/3)e^{-cM}$, using growth at radius $r$.
On radius $a=r/4$ the extraction factor after division by $c_l$ is at most $a/(a-1/4)^{l+1}\le2(8/r)^l$.
Since $8S/r=1/4$, summing costs at most $4/3$ for values and $8/(1-1/4)^2$ for the derivative multiplied by $r$.
The entire left side of (4) is therefore at most $100e^{-cM}$, independently of $n/M$.

### The logarithmic cost and the cutoff

Differentiating $s=1/(4\cos^2(\theta/2))$ on the upper semicircle gives $ds/d\theta=s\sqrt{4s-1}$, and the two semicircles give the stated probability density.
The weights $t/T_i$ sum to one even for arbitrarily small $T_i$.
For $g=(1-X)G_i(s)/(1+X)$ the summand with parameter $t$ averages $(1-uX)/(1+uX)$ over two conjugate unit numbers with real part $1-t/2$.
Hence $g$ and $1/g$ have positive real part in the disk and value one at zero.
For either function $f$, the mean of $\Re\sqrt f$ is one and $|f|^{1/2}\le\sqrt2\Re\sqrt f$.
Fatou's inequality and Cauchy–Schwarz with the integrable half powers of the circle factor and its inverse give both quarter moments in (5).

Each $tS\ge1/2$ costs at least $\log(1+32e^2)$ in $\log H_i(-L)\le\kappa M$.
The corresponding logarithm has norm at most $4\|\log|1+X|\|_2$ by the two rotated linear factors and the denominator $(1+X)^2$, including $t=4$.
For $tS<1/2$ the negative logarithm on the interval is bounded by $2tS\le3\log(1+tL)$.
The triangle inequality gives the restricted $L^2$ bound $O(M)$.

The chosen $C_0$ gives $100e^{-cM}<e^{-W}/4$ and $100e^{-cM}<e^{-3W-cM/2}/4$ since $W\ge1$.
If $|H_i|\le e^{-W}/4$, the relation defining $E$ forces $|H_j|\ge e^{-W}/2$ for the other index $j=3-i$ in both cases, using $1-\lambda\ge e^{-W}$ and $\lambda\le1$.
Here $-E'=a_1H_1G_1-a_2H_2G_2$ with $e^{-2W}\le a_i\le W$.
Where $|G_j|>e^{-cM/2}$ the term for $j$ exceeds twice the error, so the reverse triangle inequality gives $|H_i|^{-1}\le4We^{3W}|G_i/G_j|$ off the finite singular sets.
Taking positive logarithms costs at most $\log(4W)+3W$ plus the integrals of $\log^+|G_i|$ and $\log^-|G_j|$, both bounded by the quarter moments.
The inverse moment gives exceptional probability $O(e^{-cM/8})$, hence cost $O(Me^{-cM/16})$ by Cauchy–Schwarz.
On the remaining region $|H_i|>e^{-W}/4$ the cost is at most $W+\log4$.
This proves (6).

Below $1/4$ the convex chord bound $(t/4)(-\log(1-4s))$ has integral $O(t)$ against $s^{-3/2}ds$ by linear decay at zero and the integrable endpoint logarithm.
Above $1/4$ the density is at least $1/(2\pi s^{3/2})$, giving total weighted negative part $O(W)$ through $S$.
For v3 (19) set $F(u)=(1+u)\log(1+u)+(1-u)\log|1-u|$.
The derivative of $F(u)/u$ is $-\log|1-u^2|/u^2$, with the quotient tending to zero at zero and continuous across one.
Substitution of $u=\sqrt{ts}$ for $t>0$ gives the negative of the integral as $2F(\sqrt{tS})/\sqrt S$.
The lower bounds $2u$ for $F'$ below one and $2/u$ above one dominate the derivative of $\log(1+u^2)$.
This verifies the inequality at and across $tS=1$, and $t=0$ gives equality.

After summation the weighted negative part minus the positive part is at least $2\log H_i(-S)/\sqrt S\ge0$.
This bounds the positive part by $O(W)$ and $\log H_i(-S)$ by $O(W\sqrt S)$.
Concavity for a maximizing index at $L$ gives the lower bound $\kappa M/(64e^2)$ at $S$, proving (7).
On $[1,S]$ the density is $O(s^{-3/2})$, and on $[1/4,1]$ one has $\log^+|H_i|\le T_i$.
The function $\log^+$ on nonnegative moduli is Lipschitz with constant one, so (4) transfers the integral to $J_i$.
Applying the maximum principle to $z^{M-1}J_i(S/z)$ bounds $|J_i(s)|$ for $s\ge S$ by $(e^{\kappa M}+100e^{-cM})(s/S)^{M-1}$ even if its degree drops.
The integral of $(1+\log(s/S))s^{-3/2}$ from $S$ to infinity equals $6/\sqrt S$, leaving cost $O(M/\sqrt S)=O(W)$.

### Phase averaging and sign removal

The interpolated values and $\sigma_i^{N-j}=\sigma_i^j$ give $R\star_N V_i=B_i(\sigma_i X)$ on the full support, including inputs of degree below $N$.
For a unit phase $\xi$ the multiplier $K_0+\xi V_i$ has constant coefficient $1+\xi$ and its output has constant coefficient $r_0(1+\xi)$.
Outside $\xi=-1$ both are nonzero and the complex degree bound in Pri08 applies.
Since $R\star_N K_0=R$, the output is $R+\xi B_i(\sigma_i X)$.
For each phase family $U+\xi V$ the linear root formula gives phase mean $\log\max(|U|,|V|)$ almost everywhere in $X$.
The positive part is bounded on the product of circles for each input and the mean dominates the integrable $\log|U|$, so Tonelli's theorem on the two parts justifies the interchange.
This gives (3) with the computed bound for $h(K_0,V_i)$.

If $\sigma_2=1$, convexity makes the triple maximum equal to the maximum for $R,B_2$.
If $\sigma_1=1$, solving for $B_2$ costs a factor at most $(2-\lambda)/\lambda$ over the maximum for $R,B_1$.
For two negative signs each of the two reflected maxima dominates $|R|$, so their product divided by $|R|$ dominates both reflected outputs wherever $R\ne0$.
Taking logarithms, using invariance under simultaneous reflection and subtracting $m(R)$ gives $h(B_1,B_2)\le m(R)+O(W)$.
Solving for $R$ now costs at most $(1+\lambda)/(1-\lambda)$ as a factor.
The logarithms of both reconstruction factors are at most $\log2+W$.
Thus (1) holds for the original polynomials for every admissible orientation.

### The arithmetic hypotheses and the average

I read the even coefficient condition in the sense required by v7, namely $r_l\ne0$ for an even index $0<l<N$.
The input is monic reciprocal in $\mathbb Z[X]$ of degree $2n$ with constant one and $\mu=m(R)\to0^+$.
The two outputs are in $\mathcal O_k[X]$, the three polynomials are pairwise distinct of joint rank two over $k$, and every embedding admits the prescribed real kernels.
The input may have arbitrary factors and multiplicities, and the kernels may vary independently with the embedding.

Every embedding preserves rank and distinctness.
The three real coefficient lists have constant one and lie on a real affine line, since an affine coordinate can be read from any varying real entry.
Equality in modulus for an interior normalized multiplier forces all subset products equal, so exchanging one slot gives identical unit parameters and reality leaves $(1\pm X)^N$.
The positive choice repeats $R$.
The negative choice agrees with $R$ at the occupied even position, forcing that coordinate to be constant along the line and leaving only the same two choices for the other kernel.
This contradicts distinctness, proving $T_{i,v}>0$ and strict interior modulus below one.

At the first occupied positive index $q$, which is interior, the differences $v(a_i)=r_q(1-\beta_q(K_{i,v}))$ in v7 have the same sign and distinct nonzero magnitudes.
Writing $u_v$ and $U_v$ for their smaller and larger magnitudes gives $\lambda_v=u_v/U_v$ and $1-\lambda_v=|v(Z)|/U_v$.
The affine relation with this coefficient holds for every entry by rank two.
The norm bounds in v7 concern the fixed algebraic integers $a_1,a_2,Z$ before any local permutation.
In v7 notation, (10) gives $0\le\mathbb E_v\log|v(Z)|\le\log(CA/H)-c\mathbb E_v\max_i T_{i,v}$, where $A/H$ is bounded above.
It also bounds the positive logarithm pointwise, so the norm controls the mean negative logarithm.
For each fixed $a_i$ the same norm argument bounds its mean negative logarithm by its mean positive logarithm as in v7.
In particular the separation cost is $2\log U_v-\log u_v-\log|v(Z)|$.
It is controlled in mean by the absolute coefficient logarithms and $\log^-|v(Z)|$ in v7 (1).
The same estimate bounds the means of both $T_{i,v}$ and $\log^- T_{i,v}$, so $\mathbb E_v W_v=O(1)$ for any allowed family of choices.

The triple maximum in (1) is unchanged by local permutation and contains the original outputs after sign removal.
With $D=[k:\mathbb Q]$, C904 v284 (1) counts all $D$ embeddings, including both members of each complex pair, with weight $1/D$.
Every finite coefficient maximum is one by integrality and $r_0=1$, including for either pair containing $R$.
Consequently $\mu\le T(B_i,R)\le T(R,B_1,B_2)\le\mu+O(\mathbb E_v W_v)=O(1)$ without cancelling common factors.
No pointwise separation uniform in the embeddings is needed.

### Evidence and limits

The v5 and v7 bodies through the last mathematical sentence with one final line feed reproduce the working hashes in R2855 and R2858 respectively.
Their selected decisions cover the exact interpolation and arithmetic statements used here.
I checked the estimates from v5 at variable $W$ and used the proved mean estimate of v7 at its stated scope.
I checked its hypotheses, ordering and use of integral norms without repeating the full chain of earlier arithmetic proofs.

I accept the one-variable formula in Den09, arXiv:0905.0604v1, Section 1, pages 1–2, at the scope of the local inspection.
It uses probability arclength, natural logarithms, the leading coefficient and multiplicities, with integrable circle zeros.
The questioned normalized Weil height sentence is unused.
I accept the de Bruijn–Springer inequality recorded for Pri08, printed pages 255–256, Theorem 1.1 and (1.1)–(1.2), with division by $\binom Nj$ and complex inputs of degree at most $N$.
That inspection used indexed text of the original PDF.
I checked applicability using the cited local source evidence without reopening the publications or auditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C999 v9 context](../../claims/Yin_C_G0999_v9.md#origin) | I checked how the fixed separation hypothesis in v5 relates to the average in v7. |
| [Finding](#finding) | [C999 v9 statement](../../claims/Yin_C_G0999_v9.md#statement) | I checked the quantifiers, both bounds and their uniformity in the degrees, support and field. |
| [Finding](#finding) | [C999 v9 interpolation](../../claims/Yin_C_G0999_v9.md#disk) | I checked both node ranges, the absolute threshold, the radius and the differentiated bound in (4). |
| [Finding](#finding) | [C999 v9 small values](../../claims/Yin_C_G0999_v9.md#values) | I checked both quarter moments, the restricted square norm, the two derivative comparisons and the exceptional cost. |
| [Finding](#finding) | [C999 v9 cutoff](../../claims/Yin_C_G0999_v9.md#tail) | I checked the weighted integral, (7), the exterior estimate and the phase transfer in (3). |
| [Finding](#finding) | [C999 v9 signs and places](../../claims/Yin_C_G0999_v9.md#signs) | I checked every sign choice, both local orders, the original triple and the full height including finite places. |
| [Finding](#finding) | [C917 v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | I checked the kernel definition and the single binomial divisor in (2). |
| [Finding](#finding) | [C904 v284 height](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) for the uncancelled list in one variable with all embeddings and finite coefficient maxima. |
| [Finding](#finding) | [C999 v5 hypotheses](../../claims/Yin_C_G0999_v5.md#statement) | I checked (1) and (2) for the folded support and the precise oriented output in (4). |
| [Finding](#finding) | [C999 v5 nodes](../../claims/Yin_C_G0999_v5.md#nodes) | I checked (5)–(7) for possibly missing indices and the reciprocal replacements. |
| [Finding](#finding) | [C999 v5 interpolation](../../claims/Yin_C_G0999_v5.md#interpolation) | I checked the contour formulas, parity count and constants in (8)–(12) with varying parameters. |
| [Finding](#finding) | [C999 v5 moments](../../claims/Yin_C_G0999_v5.md#values) | I checked the absolute estimates (13) and (15) and tracked the separation loss in (14). |
| [Finding](#finding) | [C999 v5 interval](../../claims/Yin_C_G0999_v5.md#length) | I checked the lower interval bound and the dependence on the weighted negative logarithm. |
| [Finding](#finding) | [C999 v5 tail](../../claims/Yin_C_G0999_v5.md#tail) | I checked the use of degree at most the node count minus one, coefficient matching and the averaged multiplier inequality. |
| [Finding](#finding) | [C999 v3 circle](../../claims/Yin_C_G0999_v3.md#circle) | I checked the density, positive real parts and integrability of both boundary powers. |
| [Finding](#finding) | [C999 v3 integral](../../claims/Yin_C_G0999_v3.md#tail) | I verified (19) for every nonnegative parameter and every positive endpoint. |
| [Finding](#finding) | [C999 v1 definitions](../../claims/Yin_C_G0999_v1.md#statement) | I checked the paired factors and the joint integral convention. |
| [Finding](#finding) | [C999 v1 averaging](../../claims/Yin_C_G0999_v1.md#height) | I checked the phase identity and its integrability for both families used here. |
| [Finding](#finding) | [C999 v7 theorem](../../claims/Yin_C_G0999_v7.md#statement) | I checked the even index requirement, positivity, local ordering and the uniform mean in (1). |
| [Finding](#finding) | [C999 v7 affine line](../../claims/Yin_C_G0999_v7.md#inputs) | I checked the equality obstruction, nonvanishing and the coefficient determining the local order. |
| [Finding](#finding) | [C999 v7 decay](../../claims/Yin_C_G0999_v7.md#decay) | I checked the passage from (10) to the mean controls in (12) using the fixed difference. |
| [Finding](#finding) | [C999 v7 logarithms](../../claims/Yin_C_G0999_v7.md#norms) | I checked the fixed coefficient norms and the mean cost of the locally ordered ratio. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic measure and Jensen formula with unit circle zeros. |
| [Finding](#finding) | [Pri08 multiplier](../literature/Pri08/readme.md#composition) | I checked the inspected statement of Theorem 1.1 for the complex phase family. |
| [Finding](#finding) | [C999 v5 decision](../../claims/Yin_C_G0999_v5.md#decision-arbitrary-support) | I confirmed the scope of the selected interpolation argument and its evidence. |
| [Finding](#finding) | [C999 v7 decision](../../claims/Yin_C_G0999_v7.md#decision-average-over-embeddings) | I confirmed the selected arithmetic estimate and its embedding convention. |
| [Finding](#finding) | [R2855](Yin_R_G2855_v1.md#finding) | I matched the reviewed v5 body and checked the coverage at fixed separation. |
| [Finding](#finding) | [R2858](Yin_R_G2858_v1.md#finding) | I matched the reviewed v7 body and checked the coverage of the arithmetic hypotheses and mean bound. |
