---
author: Yin
---

# Independent review of the quadratic cofactor estimate in C904 v316

## Finding

At 2026-12-30T12:47 UTC I found **no mathematical gap** in the [statement of C904 v316](../../claims/Yin_C_G0904_v316.md#statement) or its proof through (16) and the concluding summation.
The equality for $M$ counts every multiplicity, and the bound for $H$ counts each distinct cofactor root once.
The coefficient of $\mathcal M_t(B)$ is one.
The constants are absolute under the stated hypotheses, including the bound on the nodes at every embedding.
This finding concerns the intermediate implication for a given integral interpolant.
Existence of such interpolants and resolution of the original Task lie outside its scope.

I performed this initial review as a separate Codex agent for Sheng Yin in a fresh context with no role in developing the proof.
The assigned working file Yin_C_G0904_v316.md had SHA-256 BFEB268C1679AFD71FBBF27A1C8C4684C61250FE763EDE909308E37CD3320D21.
I received the fixed target, the mathematical setting, review questions and scope limits.
I formed my findings from the candidate and the cited mathematical passages with Claim assessment histories excluded.
While locating the Mahler formula I also saw the heading of a separate Den09 source note on degree normalization.
I read its explanation, the relevant input decisions and the prior project review passages only after forming my findings.
I used no development dialogue, author defense or prior verdict on this candidate.

### Finite primes and multiplicities

Since $r>1$, the term $A^2$ alone contributes in degree $2r$, and monic division gives an integral quotient with leading coefficient $\gamma^2$.
Over any residue field an identity $\bar A\cdot(T+\bar a-\bar A)=1$ would force both factors to be constant and hence contradict the degree of their sum.
Thus $F$ has nonzero reduction and so does $C$.
Scaling each factor to coefficient maximum one before reducing proves multiplicativity even for factors with denominators.
Consequently the finite sum of $s_i\log^+|u_i|_{\mathfrak p}$ at each prime equals $-2\log|\gamma|_{\mathfrak p}$.
The product formula identifies its normalized total with $2\mathbb E_\sigma\log|\sigma\gamma|$.
The two inverse roots over a trace contribute exactly $R$ in the circle formula, including a double root over either endpoint.
This proves the equality in (2), gives $H\le M$ and makes $M=H=0$ when $e=0$, since then $\gamma^2$ is a unit.

For $e>0$ the first nonzero translated coefficient $C_s(u)$ exists for every distinct root with $s=s_i\le e<r$.
Multiplication by $B$ gives $F_j(u)=0$ for $j<s$ and $F_s(u)=B(u)C_s(u)$ even at a shared root.
If $|u|_{\mathfrak p}\le1$, integrality gives (4) directly.
For $U=|u|_{\mathfrak p}>1$, monicity gives $|B(u)|_{\mathfrak p}=U^b$.
The equation for $d_u^2$ gives $|d_u|_{\mathfrak p}=U$ even above two, since $|u+a|_{\mathfrak p}^2=U^2>|4|_{\mathfrak p}$.
The quadratic implies $|A(u)|_{\mathfrak p}\le U$ by dominance of the square for a larger value.
For $1\le j<s$ each product in (3) and the preceding coefficient have modulus at most $U^{2-j}$ by induction, so division gives $|A_j(u)|_{\mathfrak p}\le U^{1-j}$.
At $s$ the integral binomial expansion bounds $|A_s(u)|_{\mathfrak p}$ by $U^{r-s}$.
Thus $|C_s(u)|_{\mathfrak p}\le U^{r+1-s-b}\le U^{-(b-r)}$, including $s=1$.
These coefficients use no division by factorials.

### Reflection and transfer to the trace variable

The $2b$ roots of $X^bB(t)$ are simple because distinct nodes give disjoint inverse pairs and the endpoints are excluded.
Put $n=2b$ and $\rho=\exp(-2/b)$.
The damped series are absolutely convergent at every embedding.
The diagonal of the expanded energy costs at most $n\log(1/(1-\rho))$.
For unequal points the disk identity proves the comparison for two interior points, and reflection of both exterior points divides their distance by the product of their moduli.
For a mixed pair the comparison is an equality.
The damping inequality costs $1/b$ per ordered unequal pair.
Writing $\Delta$ for the discriminant, the resulting off-diagonal upper bound is
\[
  \frac{n(n-1)}b+2(n-1)\sum_\beta\log^+|\beta|-\log|\sigma\Delta|.
\]
The middle term is at most $2(n-1)$, and the mean of the last term is nonpositive by the nonzero integral norm.
This justifies (5) after Cauchy–Schwarz, without a lower bound for each individual conjugate of the discriminant.

For $|y|\ge1$, splitting the damping equally between the two factors in Cauchy–Schwarz gives (7), with the second squared norm at most $-\log(1-\rho)$.
On the circle reflection costs exactly the exterior logarithms and removing the damping costs at most $2b/b$ for the upper estimate.
The resulting bound holds at zeros by continuity of the modulus.
For the lower estimate put $\delta=b^{-1/2}$.
At most $\sqrt b$ points have $\log^+|\beta|>\delta$.
For the other near points $|1-\beta/y|\le\delta$ gives $|1-c_\beta/y|\ll\delta$ because $|\beta-c_\beta|\ll\log^+|\beta|$ on the allowed range.
With $h=2\delta$ the kernel then has numerator at least $1-\exp(-2h)\gg\delta$ and denominator $O(\delta^2)$.
Its positivity permits an upper bound using all points.
Since $h-1/b\ge3\delta/2$, the series $\sum_{k\ge1} k\exp(-2(h-1/b)k)$ is $O(b)$.
The kernel sum is therefore $O(b+\sqrt{bE_\sigma})$, which gives the claimed count even after restoring the discarded points.

Marking whole inverse pairs increases the number of marked points by at most a factor of two.
On unmarked pairs the total log loss is at most $\sqrt b\sum_\beta|\beta-\rho c_\beta|\ll\sqrt b$ by the exterior log budget and $2b(1-\rho)\le4$.
A marked pair forces $|y|\le\exp(1)/(1-\delta)\le2\exp(1)$.
Its two actual factors multiply in modulus to $|u-t_j|/|y|$, while the two comparison factors have product at most four.
Hence the loss is at most $\log(4|y|/|u-t_j|)$ when $B(u)\ne0$.
Above the cutoff $b^{-4}$ this costs $O(\log(2b))$, and below or at the cutoff it costs at most a constant plus one copy of $\log^-|u-t_j|$.
This proves both estimates in (6) with the stated $Z_\sigma$.

### Archimedean coefficients and branch values

In (8) both distances from $z$ to $y$ and $y^{-1}$ are at least $|z|-|y|$ in the stated order.
For $x=\log(|z|/|y|)$ the quotient $(|z|-|y|)/\sqrt{|z|}$ equals $2\sqrt{|y|}\sinh(x/2)\ge x$.
Fourier integration bounds each of the $2q+1$ possible Laurent coefficients by $N(D)$.
On the circle of radius $b^{-2}$ about $u$, (8) increases $qR$ by at most $q/b\le1$, which yields (9) with $b^{2s}$.
The factorization of $X^eC(t)$ costs at most $2e\log2$ beyond the log leading modulus and the weighted sum of $R$.
Solving the inequality $|A|^2\le |v+a||A|+|BC|+1$ then bounds $\log^+N(A)$ by $O(V_\sigma)$.
This establishes the norm inputs for (11) and (12).

When $d_u=0$, (3) gives $F_1(u)=-A(u)=\pm1$.
Thus $s=1$ and the root cannot be shared.
Otherwise $A(u)+A(u)^{-1}=u+a$ gives $|A(u)|\le1+|u+a|$.
For $s>1$ the first recursion gives $|A_1(u)|\le Y$.
For $2\le j<s$ each product has exponent $(2k-1)+(2j-2k-1)=2j-2$ in $Y$, and $j/|d_u|\le Y$ absorbs the number of terms and the division.
At $s$ only $d_u A_s(u)$ requires (9) for $A$, costing $rR(u)$ plus the stated errors.
The other terms cost $O(s\log Y)$ in the logarithmic upper bound, including $-A(u)$ when $s=1$.
Here $\log Y\ll\log(2b)+\log^+|a|+R(u)+D_{\sigma i}$.
For nonzero $d_u$, the product formula bounds the mean negative log by $h(d_u)$, and squaring gives $2h(d_u)\le 2h(u)+2h(a)+O(1)$.
This proves (13) with the finite places included, since $h(u)\le\mathfrak h(u)+\log2$.

### Simultaneous matching and summation

All zero-distance pairs are disjoint and processed first, so every shared root uses (11) and every unmatched root permits division by $B(u)$.
By (8) the transfer for any retained pair costs at most $b^{-2}$.
The node indices are distinct, giving (14) with coefficient one even when some $s_i>1$.
For a finally unmatched $i$, every adjacent node $j$ was taken earlier by an index $k$ at distance at most $|u_i-t_j|$, including ties.
The triangle inequality gives $|u_i-u_k|\le2|u_i-t_j|$.
Different such $j$ give different $k$ for this $i$, and changing $i$ changes the first coordinate of the ordered pair.
Thus the entire loss is bounded simultaneously by (15).
Averaging over the fixed list of ordered pairs costs at most $2(l-1)\sum_i h(u_i)+2l(l-1)\log2=O(eH+e^2)$.
This step allows the matching to depend on the embedding.

Write $Q=\mathbb E_\sigma\sum_i s_i R(\sigma u_i)$ and $W=\mathbb E_\sigma V_\sigma$.
Integrality of $a,\gamma$ and the signed leading term give
\[
  W=1+h(a)+h(\gamma)+e+Q+\mathbb E_\sigma Z_\sigma,\qquad
  0\le Q\le M=Q+2\mathbb E_\sigma\log|\sigma\gamma|
            \le Q+2h(\gamma)\le2W.
\]
This proves (10) using (5) and also supplies the reverse control needed in (16).
For a unit $\gamma$ the signed mean vanishes.
The term $\log^+|\sigma\gamma|$ in $J_\sigma$ covers large individual conjugates, and its average is exactly $h(\gamma)$.
The matched main terms of (11) cost at most $eH$ on average.
All repeated $O(V_\sigma)$ errors cost $O(eW)$, and (13) bounds the remaining multiplicity terms by $O(e\log(2b)+e h(a)+M)$ since $\sum_i s_i=e$.
Together with (15) these fit in $O(eW)$ because $W\ge e$, $W\ge\sqrt b\log(2b)$ and $H\le M\le2W$.
This absorption needs no smallness of $e/(b-r)$.

Apply the product formula once to $\prod_i C_{s_i}(u_i)\ne0$.
Let $H_f$ be the entire normalized finite part of $H$ and $H_u$ the mean unmatched archimedean sum.
By (4) and (16) the zero total is bounded above by $-(b-r)(H_f+H_u)+O(eW)$.
This charges finite contributions even for roots matched at every embedding.
Monicity identifies the mean full node sum with $\mathcal M_t(B)$.
Adding (14) after division by $b-r>0$ proves (2), since $eb^{-2}\le eW/(b-r)$.
No factor multiplies the node sum in this last step.

### Input coverage and source limits

I found the cited evidence sufficient for the mathematical inputs used here.
I checked the normalization in C904 v313 against the local degree count in v275 and the scalar convention in v279.
At a prime above $p$, multiplication of $-\operatorname{ord}_{\mathfrak p}(x)\log p/e_{\mathfrak p}$ by $e_{\mathfrak p}f_{\mathfrak p}$ gives the required log absolute value.
Relative local degrees sum to the extension degree, and every complex embedding has that many extensions.
This validates the field enlargement in (1), including zero arguments by the stated convention.

I accepted the recorded Den09 v1 circle formula and the centered Jensen formula in the Hay59 inspection for polynomials after removing any monomial at zero.
In particular $X^qD(t)$ has nonzero constant coefficient for $\deg D=q$.
The Den09 note about normalized Weil height leaves the total logarithmic measure used here unchanged.
I checked the BGH21 v5 valuation convention through the indicated unit.
I used these local source inspections without a new audit of the originals.

In the setting of C904 v314 the branch equations give divisibility by $B$ at the distinct nodes, and each embedded block contributes at most the full record measure on the indicated tail.
The present proof assumes its polynomial data directly.
C998 v2 supplies the reflection method.
The proof here justifies its own damping scale for $2b$ roots and its own averaged discriminant estimate.
I compared the prior findings only at these interfaces and checked the argument of v316 independently.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v316 statement](../../claims/Yin_C_G0904_v316.md#statement) | I checked the hypotheses, the two heights, multiplicities and both assertions of (2) with absolute constants. |
| [Finding](#finding) | [Finite primes](../../claims/Yin_C_G0904_v316.md#finite) | I checked primitivity, the leading term, the constant quotient and (3)–(4) at all roots and primes. |
| [Finding](#finding) | [Potential estimates](../../claims/Yin_C_G0904_v316.md#potential) | I checked reflection, ordered discriminant factors, damping, the kernel count and both bounds in (6). |
| [Finding](#finding) | [Archimedean coefficients](../../claims/Yin_C_G0904_v316.md#coefficients) | I checked (8)–(13) including the translated coefficients, the case $d_u=0$ and weighted height errors. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0904_v316.md#matching) | I checked ties, shared roots, distinct retained nodes and simultaneous charging in (14)–(15). |
| [Finding](#finding) | [Product formula](../../claims/Yin_C_G0904_v316.md#product) | I checked (16), the full finite sum and the final constant and coefficient in (2). |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0904_v316.md#origin) | I checked the interpretation of the quotient and the role of interpolation. |
| [Finding](#finding) | [C904 v314](../../claims/Yin_C_G0904_v314.md#statement) | I checked the motivating block, degree range and branch equations as context. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked extension invariance, the scalar product formula and multiplicativity of the finite norm. |
| [Finding](#finding) | [C904 v313 conventions](../../claims/Yin_C_G0904_v313.md#statement) | I checked the weights and both complex embeddings in (1) of that version. |
| [Finding](#finding) | [C998 v2](../../claims/Yin_C_G0998_v2.md#disk) | I checked the reflected factors and the squared damping inequality used in the adaptation. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Section 1 convention, the leading coefficient, Laurent shifts and zeros on the circle. |
| [Finding](#finding) | [Den09 height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the distinction between total measure and absolute height in the source note. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR inspection of Part I, Section 1.2, pages 1–4, for the centered formula and boundary zeros. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked the page 4 normalization of integer orders and ideal norms used in v313. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree multiplicities and norm identity (16) used in v313. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the scalar and field invariance convention in (1) used in v313. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I compared the prior check of the extension weights and finite norms in v313. |
| [Finding](#finding) | [R2878](Yin_R_G2878_v1.md#finding) | I compared the trace pair setup and the statement coverage for v314. |
| [Finding](#finding) | [R2854](Yin_R_G2854_v1.md#finding) | I compared the prior disk argument for C998 v2 with the new damping and averaging. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the context of the review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the total measure convention and the scope of the original question. |
