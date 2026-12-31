---
author: Yin
---

# Independent review of the linear coefficient bound for power substitutions of strict records

## Finding

I found no mathematical gap in (2), (3) or (A) of [C1004 v9](../../claims/Yin_C_G1004_v9.md#statement), in the large dilation or in the six-term construction and (15).
The estimate is uniform over all finite orders and all positive substitution exponents with $h,\ell,A$ fixed.
The dilation is conditional on the record sequence, and the six-term family has strictly positive limiting measure.
This intermediate review gives no Task verdict.

I completed this review for Sheng Yin at 2026-12-30T23:22 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I checked the entire 21,199-byte working file `mathematics/claims/Yin_C_G1004_v9.md` at SHA-256 `9966708FD6CD8A59EB5B05B78FFE92CAC0F4A3083122F626BA8E89DB62845DFA`.
The assignment supplied the research scope, startup information, earlier adoption metadata and the checks requested for this version.
I formed my first findings from the candidate and the mathematical bodies of its cited inputs with assessment sections withheld.
I then checked the applicable input decisions, review findings and local source evidence.
I used no development discussion, author defense, v8 or other working Claim.

### The record and the length of agreement

At fixed degree the coefficient bounds at multiplicative measure at most two give finiteness, so $d\to\infty$.
Below $\log 2$ a zero root or a positive-measure proper factor contradicts strict decrease, and the nonzero constant coefficient has modulus one.
The reciprocity threshold in C933 v35 applies eventually, and inversion pairs the roots without fixed points, giving $P(0)=1$.
For any $j\ge1$ put $K=\mathbb Q(\alpha)$ and $F=\mathbb Q(\alpha^j)$ for a root $\alpha$.
All extensions of each embedding of $F$ send $\alpha$ to numbers of the same modulus, so the unit $\gamma=\mathrm N_{K/F}\alpha$ has total measure $\mu/[F:\mathbb Q(\gamma)]$.
If $F$ were proper, the minimal polynomial of $\gamma$ would be a lower-degree competitor of positive measure at most $\mu$.

At length $2d$ the $d$ columns have shifts zero through $d-1$, are independent, and give $\gamma_{2d}=G$ in C933 v183.
This verifies the hypotheses and centering of C933 v186 (1) on the original $P$, giving $G\to\infty$ and $G=O(\log d)$.
Each nonzero root contributes $q$ lifts with logarithmic radius divided by $q$, and the positive and negative logarithms of the original moduli each have total absolute mass $\mu$.
Cyclotomic padding adds only circle roots, preserves constant term one and gives leading coefficient of modulus one.
Thus $m(R)=\mu$, $g_R\le\mu/q$ and $qd\le N\le(1+A)qd$.
The multiplicity hypothesis covers all repetitions in the padding.
For the proposed example of $m$, the multiplier of $\log N$ tends to infinity, is at most $\log N$ and has product with $g_R$ at most $\sqrt\mu$.

With $D=\theta/N$ and $e=\max(1,3h)$ the coefficient norm and threshold $N^{-1/(12(e+1))}$ agree with C1004 v5.
Its (3) and (5) give the prefix, exponent budget and circle bound without a restriction on $r$.
Both $U$ and its inverse are integral series with constant term one.
An exterior zero of $R$ excludes $R=U$, whence $n\ge m-2e+1$ is finite and $n/\log N\to\infty$.
The sign in (6) follows from $\log(R/U)=\log P(z^q)-\log(U/C)$ and the factor $q$ in $t_{qj}(P(z^q))$.

A signed exponent $v_s$ of $\Psi_s$ in $U/C$ contributes $v_s\varphi(s)/(q\varphi(s'))$ at $s'=s/\gcd(s,q)$.
Indeed the $q$-th power of a generator generates the smaller group, and reduction of unit classes is onto with equal fibers, including $s'=1$.
Grouping terms can only decrease the absolute weighted degree, which is bounded by
$$
\frac{\deg C+O_{h,\ell}(\sqrt{N\log N})}{q}\le Ad+o(d).
$$
C933 v192 (4) applies to ordinary sums with parameters $(D,M,L)=(A+1,1,0)$, both auxiliary polynomials one and the comparison family empty, so $\Delta=0$.
There is no sign condition on the resultant sum.
At $J=\lceil Kd/G\rceil$ we have $2\le J\le d$ eventually and the lower bound is positive.
If $n\ge qJ$, every index $1\le j<J$ satisfies $qj<n$, contradicting that bound.
Thus $n<qJ\ll_A qd/G$ and $n=o(N)$ even for unbounded $q$.

### The residual for arbitrary order

The product rule in (8) differentiates only $U$ and $H$.
Since $1+H$ is a unit and $D$ preserves the vanishing order of series of positive order, $B$ vanishes below $n$.
In the truncated weighted norm the operator $D$ costs at most $T/N$, and $\rho^b/(1-\rho^b)\le1$ bounds $F_1$ by $\eta$.
Consequently the recurrence for $F_i$ gives (9) with $\beta=T/N+\eta=o(1)$ uniformly in the chosen radii.

For $E=1-z^L$ each $b\mid L$ gives $\deg(Ez^b/(1-z^b))=L$.
Writing $V=E^iF_i$, the next numerator $E DV-iV DE+(EF_1)V$ has degree at most $(i+1)L$.
For $k=\lfloor(n-h-1)/L\rfloor$ every term with $i\le k$ in $E^k B$ has degree at most $h+kL<n$.
Projection to degrees $n$ through $T$ removes these terms and preserves the full truncation of $E^k B$ because its lower coefficients already vanish.
The tail costs at most $\beta^{k+1}/(1-\beta)$ before multiplication, including zero cost for $r\le k$.
Multiplication by $E^k$ and division after projection together cost at most $3^k$.
For any fixed $s>0$ the logarithm of the resulting bound scaled by $N^s\rho^{-n}$ is at most
$$
s\log N+n\log4+k\log3-(k+1)\log(1/\beta)-\log(1-\beta).
$$
It tends to minus infinity since $k/n\to1/L$ and $\log N=o(n)$.
This proves the required uniform error in (10).

### Normalization, truncation and the multiplication bound

The nonzero integer $[z^n]H$ gives $|Y|_T\ge(n/N)\rho^n$ for $Y=DH$.
Also $|H|_T\le(N/n)|Y|_T$, so (10) with $s=2$ makes $|B(1+H)|_T=o(N^{-1})|Y|_T$.
The mixed terms with $1\le j<i$ cost at most $4\eta/(1-2\beta)$ times $|Y|_T$ eventually, by summing $2^i\eta\beta^{i-2}$.
For $j=i$ the operator on $Y$ is $D^{i-1}$.
Replacing its multipliers by $x^{i-1}$, $x=n/N$, costs at most $(w/N)(1-\beta)^{-2}|Y|_T$ after summing all orders.
Since $\eta=O_{h,\ell}(w/N)$, this gives (12) for $Q=\sum_{i=1}^r a_i x^{i-1}$, including $r=1$.

At $s_0=1-1/N$ the absolute series norm of $1/U$ is bounded by $N^{\sum |u_b|}$ for either sign of each exponent.
The circle bound on each coefficient of $R$ then gives $\log(1+|H|_{s_0})=O_{h,\ell}(\sqrt N(\log N)^{3/2})$ for the full series norm.
For $v\le T=o(N)$ we have $s_0^{-v}=O(1)$ and $v/N\le1$ eventually.
For $T-h<v\le T$ the weight is at most $\rho^n2^{-(w-h)}$.
After division by $|Y_T|_\rho$, the resulting upper bound gains at most $N/n$ beyond cancellation of $\rho^n$.
Since $w\ge\sqrt N\log^2 N$, the ratio is $o(N^{-1})$.
Only these last $h$ coefficients can contribute above $T$, and $\|Q\|\le(1-x)^{-1}\le2$ controls their contribution.
For $h=0$ there is no discarded product.

For $Q\ne0$ the forbidden radii have total length at most $2h/(16(h+1))<1/4$.
At a remaining radius the untruncated norm satisfies $|zV|_\rho=\rho|V|_\rho$.
The reverse triangle inequality therefore gives a factor at least $\big|\rho-|\lambda|\big|\gg_h(1+|\lambda|)$ for each linear factor, using $|\lambda|-\rho\ge|\lambda|/2$ when $|\lambda|\ge1$.
Iteration includes constant $Q$ and bounds the product below by a fixed multiple of $\|Q\||Y_T|_\rho$.
This proves (A), with zero $Q$ immediate.
The terms of $Q$ with $i\ge2$ cost at most $x/(1-x)=O_A(G^{-1})$.
Both $N^{-1/2}\log^2 N$ and the complementary threshold $N^{-\kappa}$ are $o(G^{-1})$ by (4) and $N\ge d$, proving (2).

### The dilation and the six terms

In the dilation the lifts are simple and $D$ acts at exponent $qj$ by $j/d$.
The support contains zero and $d$, so the normalized linear coefficient has modulus at least $d^{-d}2^{-d-1}$, eventually above $N^{-1/24}$ since $\log N\sim d^2$.
Here $r\le d+1=o(m)$ for $m=\lfloor\log^2 N\rfloor$, with $mg_R/\log N\le\mu\log N/q\to0$.
This permits the additional exact equation of v5.
As $m<q$ and $m-2e\ge L$ eventually, a smallest $b$ with $u_b\ne0$ would give an impossible coefficient $-u_b$ at $b$.
Thus $U=1$ and $Q=(V(n/N)-V(0))/(M_V n/N)=0$ at the first positive support index of $R$.
The measure remains $\mu$.

The two cubics are reversals and have no common root since their sum is $-X(X+1)$ and $g$ vanishes at neither candidate.
For torsion order $t$, the exponents $2$, $1+t/2$ and $2+t/2$ are units in their respective cases, including $t=1,2$.
For the even orders the exponent is odd and coprime to $t/2$.
Odd $a,b$ give the signs in all three conjugate equations of v9.
At zero the first equality would compare derivatives zero and two, and each other equality would compare one and minus one.
Hence the cleared equations yield finitely many possible $u$, and $v=f(u)$ is determined.
An even common multiple $M$ of the resulting torsion orders is independent of the exponents.
The congruences give $\gcd(a,b)=1$ and $v=v^a=u^b=u^{-1}$.
Dividing $u g(u)+B_0(u)$ by $u^2$ gives $y^2-y-4$ at $y=u+u^{-1}$.
Its discriminant is $17$ and one conjugate exceeds two, impossible for a torsion trace.

For $a=(\log X)^2+O(M)$ in the required class, $a=o(\sqrt{X/\log(2X)})$.
The progression of step $Ma$ supplies $X/M+O(1)$ primitive choices in $[aX,2aX]$.
C345 v401 with $s=3$ and slope parameter $X$ bounds the total number of exceptions among primitive choices by $O((\log X)^5)=o(X)$ before restriction to the progression.
There are no cyclotomic factors, so the irreducible core is the entire monic associate $W$.
Both stationary values of $g$ are negative, leaving one real root $\lambda>1$ and a conjugate pair of modulus $\lambda^{-1/2}$.
The reversed pair contributes $\log\lambda$ to $m(B_0)$, giving $m(W)=\log\lambda+O(e^{-cX})$.
For $x\ge3$ we have $x^3-2x^2-x-3>0$, verifying the ratio bound in (14) and excluding $|\xi|^a\ge3$.
Reciprocity gives the matching inner bound.

The fixed curve is absolutely irreducible by primitivity and linearity in $V$, and localization preserves it since neither coordinate divides it.
The two unit support differences give rank two and projected gcd one.
C345 v251 applies uniformly once $b$ is large, so all positive powers of every root generate its full field of degree $N$.

The six exponents are $0,a,3a,b,b+2a,b+3a$ and their successive gaps tend to infinity.
For fixed $h$ the six output intervals are disjoint, forcing all six polynomial evaluations to vanish and in particular $a_0=0$.
With $t=a/N$, the combination $3J(t)-J(3t)$ cancels $a_2$ and bounds $2\|a_1\|$ by $3t^2/(1-t)+9t^2/(1-3t)$ uniformly in $r$.
The degree-six annihilator gives the reverse bound since its unnormalized linear coefficient has modulus $3t^2(b/N)((b+2a)/N)$ and the normalization divisor is at most $64$.
Here $\log b\sim\log X$, $a\asymp(\log N)^2$ and $m=4a$ satisfies the length conditions since $mg_W=O(1)$, with $g_W$ the largest absolute logarithmic radius.
Thus the supremum is $N^{-2+o(1)}$, below the threshold for each fixed $h$.
These tests leave open how to force a contradiction for shrinking records.

### Source evidence and limits

I found the local source evidence sufficient for the direct uses in v9.
I accepted Den09, arXiv v1, §1, pp. 1–2, for total natural logarithmic measure including the leading coefficient and multiplicities.
The normalized height issue recorded there does not enter this proof.
Bel17, 12 April 2017, pp. 3 and 6, Theorem 7, supplies the primitive root products and integrality, with normalization at zero giving $1-z^b=\prod_{s\mid b}\Psi_s$.
Mil22, Kea Books edition, Chapter 5, Theorem 5.10, pp. 83–84, gives all primitive conjugates over $\mathbb Q$ for the torsion test.
I used the cited local inspections without independently reauditing the original publications.

I checked the selected proved decisions and the corresponding findings at the interfaces used here.
The mathematical bodies of C933 v35, v183, v186, v192 and C1004 v5 through the last mathematical line with one terminal LF reproduce the respective review digests.
For the three C345 inputs I compared the actual sections and review scopes without claiming historical byte identity.
I used the fixed results at their stated scopes and did not repeat the complete proofs of all earlier dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v9 origin](../../claims/Yin_C_G1004_v9.md#origin) | I distinguished the stated motivation from the mathematical premises. |
| [Finding](#finding) | [C1004 v9 statement](../../claims/Yin_C_G1004_v9.md#statement) | I checked the record class, padding, threshold, arbitrary order, length conditions, both bounds and the two tests. |
| [Finding](#finding) | [C1004 v9 traces](../../claims/Yin_C_G1004_v9.md#traces) | I checked the substitution, power sums, signed degree budget and strict cutoff for the first difference. |
| [Finding](#finding) | [C1004 v9 residual](../../claims/Yin_C_G1004_v9.md#residual) | I checked the product rule, numerator degrees, projection and uniform bound (10). |
| [Finding](#finding) | [C1004 v9 symbol](../../claims/Yin_C_G1004_v9.md#symbol) | I checked the normalization by the first derivative, both error sums, the top coefficients and the lower multiplication bound through (2). |
| [Finding](#finding) | [C1004 v9 dilation](../../claims/Yin_C_G1004_v9.md#dilation) | I checked the support equation, threshold, lengths, constant solution and vanishing evaluation. |
| [Finding](#finding) | [C1004 v9 family](../../claims/Yin_C_G1004_v9.md#family) | I checked the torsion exclusion, progression, irreducibility, limiting measure, root radii and simultaneous power degrees. |
| [Finding](#finding) | [C1004 v9 size](../../claims/Yin_C_G1004_v9.md#size) | I checked both bounds in (15) over all finite orders for fixed coefficient degree. |
| [Finding](#finding) | [C1004 v9 limits](../../claims/Yin_C_G1004_v9.md#limits) | I checked the length and threshold comparisons and the scope of both tests. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict decrease, reciprocity and the degree argument for every power. |
| [Finding](#finding) | [C933 v183 statement](../../claims/Yin_C_G0933_v183.md#statement) | I identified the shift determinant and its normalization at twice the degree. |
| [Finding](#finding) | [C933 v186 statement](../../claims/Yin_C_G0933_v186.md#statement) | I checked the hypotheses and both sides of (1) for the original record. |
| [Finding](#finding) | [C933 v192 statement](../../claims/Yin_C_G0933_v192.md#statement) | I checked (1), (3) and (4) for signed ordinary sums, constant auxiliaries and an empty comparison family. |
| [Finding](#finding) | [C1004 v5 statement](../../claims/Yin_C_G1004_v5.md#statement) | I checked the hypotheses and uniform scope of (3) and (5) and the extra order hypothesis for (4) in the dilation. |
| [Finding](#finding) | [C1004 v5 moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked the multiplicity layers and the circle estimate used in the tail bound. |
| [Finding](#finding) | [C1004 v5 solution](../../claims/Yin_C_G1004_v5.md#solution) | I checked the fixed denominator, numerator induction and scope of the exact rational equation. |
| [Finding](#finding) | [C345 v131 torsion](../../claims/Yin_C_G0345_v131.md#torsion) | I identified the three conjugate choices and checked their adaptation to two odd exponents directly. |
| [Finding](#finding) | [C345 v401 statement](../../claims/Yin_C_G0345_v401.md#statement) | I checked the cubic specialization, the allowed growth of the first exponent, the exception count and the measure of the irreducible core. |
| [Finding](#finding) | [C345 v251 statement](../../claims/Yin_C_G0345_v251.md#statement) | I checked (1) and the field consequence for the fixed rank-two curve and all large primitive directions used here. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable formula in arXiv v1, §1, pp. 1–2, including circle roots. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the factorization, degrees and integrality in the notes of 12 April 2017, pp. 3 and 6. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked rational irreducibility and the primitive conjugates in the Kea Books edition, Theorem 5.10, pp. 83–84. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the coverage of the strict-record and field norm arguments in C933 v35. |
| [Finding](#finding) | [R2307 v1](Yin_R_G2307_v1.md#finding) | I checked the scope of the finite comparison in C933 v183 used for the determinant convention. |
| [Finding](#finding) | [R2309 v1](Yin_R_G2309_v1.md#finding) | I checked the determinant scale and the hypotheses of C933 v186 (1). |
| [Finding](#finding) | [R2323 v1](Yin_R_G2323_v1.md#finding) | I checked the evidence for uniform signed weights and the ordinary sum cutoff in C933 v192. |
| [Finding](#finding) | [R2972 v1](Yin_R_G2972_v1.md#finding) | I checked the separate order requirements and the fixed exponent budget of C1004 v5. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | I checked the scope of the earlier primitive substitutions used as a model for the torsion argument. |
| [Finding](#finding) | [R562 v476](Yin_R_G0562_v476.md#finding) | I checked coverage of the uniform exception count and full core measure in C345 v401. |
| [Finding](#finding) | [R562 v251](Yin_R_G0562_v251.md#finding) | I checked coverage of the uniform direction threshold and the simultaneous field conclusion in C345 v251. |
