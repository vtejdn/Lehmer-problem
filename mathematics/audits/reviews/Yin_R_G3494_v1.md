---
author: Yin
---

# Independent review of the two denominator estimates in C1039 v15

## Finding

At 2027-01-01T22:53 UTC I found no mathematical gap in (2) or (3) of [C1039 v15](../../claims/Yin_C_G1039_v15.md#statement), including the assertions on support, reciprocal weights and total positivity.
I reviewed the whole working candidate for Sheng Yin at SHA-256 `C86B6045DFB4A725A21B8CDED3BC69EE4721F4F3E0EBAA54A1B958BEF000E1AB`.
I worked as an isolated agent with no role in developing the proof.
The assignment identified the fixed inputs and their adoption.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the selected input decisions, the source records and the relevant remarks in R3480, R3481, R3484 and R3485 on grid recovery and the earlier lacunary estimate.
The checks below concern the present argument and its interfaces.
This finding makes no Task decision.

### Window and coefficient counts

The measure convention is $\log|a|+\sum_x\log\max(1,|x|)$ for leading coefficient $a$, with multiplicities and natural logarithms.
Here $a=1$, so $\mu>0$ supplies an exterior root.
The roots are simple and nonzero, and one torsion root would force all conjugates to be torsion by irreducibility.
Hence $P$ is coprime to every $X^M-1$ over $\mathbb Q$.

The smallest index in (4) is $N-L-d\ge1$ and the largest is $N+L$.
Reciprocity kills each original contribution by $D(1/x)=0$.
The prefix therefore gives zero for negative $j$, then $1,D_1+c$, and the prescribed denominator clears all $h_j$ in the window.
The torsion expression gives the uniform bound $A$ even for complex weights.
With $z_y=y^{-1}$ the coefficient at $j$ of $\mathcal F_{J+1}(z/z_y)$ contains $y^j$.
The negative coefficients cancel and the unit integrals give $\|U\|_1\le A$.

Write $r=\lfloor J/2\rfloor=\lfloor L/4\rfloor$.
The nonzero constant coefficient ensures $M\ge1$.
In the ordered list of all nonzero frequencies of $U$, precisely the first $M$ are at most $r$.
Their taper is at least $1/2$ and their untapered moduli are at least $1/B$.
JKS24 gives $A\ge(52B)^{-1}\sum_{k=1}^M(k+1)^{-1}$ by retaining these terms on the right of the inequality for the full polynomial.
This yields $\log(2M)\ll B$ without any restriction on later nonzero coefficients.

For $b$ exterior roots the equations at $N-i$, $0\le i<b$, bound the sums of $p_x x^N(1/x)^i$ over those roots by $1+V_0$.
The fixed inverse Vandermonde matrix bounds every $p_x x^N$, so their contributions through $J\le N/2$ are exponentially small.
This step of v10 needs only bounded variation.
On the closed disk the Poisson probabilities and boundary point masses have moments $x^j$.
Replacing weights by their moduli costs at most $\sqrt{2V(V-1)}$ by Cauchy–Schwarz, since $\sum_x\Re p_x=1$.
Reflecting the resulting measure makes the coefficient of order $j>0$ in its Fejér convolution equal to the tapered moment of order $j$.
The torsion terms in this nonnegative convolution dominate $|U|/\max_{\mathbb T}|D|$ by the triangle inequality.
The constant coefficient is at most $V_0$ and the remaining coefficients come in $J$ conjugate pairs with squared moduli $O(V-1+e^{-2\eta_P N})$.
Orthogonality bounds $\|U\|_2^2$ by $O(1+L(V-1))$, including $V=1$, while the first $M$ nonzero coefficients contribute at least $M/(4B^2)$.

### Isolated intervals and the number of scales

For a block of span $w$, nondivisibility makes $BH$ coprime to $D$ over $\mathbb Q$.
Multiplication modulo monic $D$ has nonzero integer determinant of modulus $B^d\prod_x|H(x)|$.
The product off the circle is at most $[A(w+1)]^{d-s}e^{\mu w}$.
Thus the maximum on the $s$ circle roots is at least $(B^d[A(w+1)]^{d-s}e^{\mu w})^{-1/s}$, which gives (6) also for a singleton.

In the shifted test the coefficient of $z^{-(a+t)}$ is $(1-t/m)\lambda^t$ for $0\le t\le w$.
All other paired indices lie in the stated isolation interval and vanish.
The total error is bounded by $Aw(w+1)\sum_m m^{-1}/2=O(1)$ since the dyadic range starts above $(w+1)^2$.
There are at least $\log_2 R_0-2\log_2(w+1)-1$ summands, hence at least a constant times $\log R_0$ under the stated fourth power condition.
At distance $u>0$ from $\lambda$, the factor $D$ changes the geometric sum bound to $O(\min(mu,1/(mu)))$ and the shift has modulus one.
Summing on both sides of $mu=1$ gives a uniform bound, with zero product at the root.
The torsion test in (4) now gives (7).

For the scales, $\log\log D_j=(M+1)\log 10+\log\log T_j<T_j^3$ since $T_j\ge100$ and $M\le T_j$.
Thus $D_j<T_{j+1}$ and every later threshold exceeds every earlier one.
The $M-1$ gaps leave an empty interval among the $M+1$ disjoint choices, even when a gap equals an endpoint.
A group has span at most $(M-1)u_j\le u_j^2$ and adjacent groups have gap strictly greater than $u_j^{10}$.
For $R_0=\lfloor u_j^{10}/2\rfloor$ this gives $R_0\ge16(w+2)^4$ once the fixed starting constant is large enough.

At the largest eligible even scale the first group starts at zero.
If its span is zero its polynomial is one.
Otherwise the zeros from $w+1$ through $R_0$ give v13 (6) with $K=w$ and $R=R_0\le r$.
Divisibility would imply $R_0\ll(w+1)^3=O(u_j^6)$, impossible for the chosen starting constant.
This is where $V_0<W(c)$ enters, including the branch $|c|=2$ of the earlier test.
For each descendant at a tested scale, $a\le D_{j_*}$ and $R_0\le D_{j_*}/2$, so $a+R_0\le 3r/8$ and $a-R_0\ge-L$.
This verifies isolation even when the test crosses zero.

If just one finer polynomial survived at the roots, the coarser one would have its modulus at every circle root because the shifts are monomials.
At least one must survive for a nondivisible parent.
The upper bound $2C_1\exp(-T_{j-1}^4)$ is smaller than the lower bound in (6) at some root since $B,D_{j-2}<T_{j-1}$.
Thus each such parent has at least two surviving children and $M\ge2^{j_*/2}$.
Maximality gives $L<16T_{j_*+3}+4$, with $T_1$ in place of $T_{j_*+3}$ if there is no eligible scale.
The increment in $\log^* T_j$ is at most three by $T_j^4\le e^{T_j}$.
The initial value costs $O(1+\log^* B+\log^* M)$, giving (8) even for $M=1$.
Substituting the two counts in (5) separately gives (2), with bounded $L$ absorbed by $B\ge1$ and $\log(2B)\ge\log 2$.
For $L(V-1)=O(1)$ the second estimate gives $B\gg\exp(\epsilon\log^*L)$ for some $\epsilon>0$.

### The strict bound and simultaneous returns

Let $C$ denote the real exterior sum in the interval condition and $E=e^\mu$.
For $t=(c-C)/(E-E^{-1})$ the strict condition gives $|t|<1$.
In v12 the reflected product has linear coefficient $D_1+C$ and circle modulus $|D|/E$.
The rational factor has derivative $c-C$ at zero and the difference of squared moduli in its strict bound is $(E^2-1)(1-t^2)>0$.
A sufficiently long Taylor truncation retains the margin and both initial coefficients, including when $t=0$.
The circle factors cancel in $f$.
When $\rho>1$ is the only exterior root, the reflected product is positive at $1/\rho$ and the rational factor there is $(1+t)/(1+t/\rho^2)>0$.
The same truncation can preserve this sign before the bands are chosen.
The geometric series for $yf(z)$ has real-part expression $(1-|f(z)|^2)/|1-yf(z)|^2$ after doubling its positive powers and adding one.
Its positive uniform minimum permits truncation at $m=m(P,c)$ and finite approximation of the higher bands over $\mathbb Z[1/p]$ as in (9).

Each circle root excludes at most one of the $s+1$ proposed grid orders if $2\delta_P<\min_{\lambda,1\le i\le s}|1-\lambda^i|$, by taking differences of exponents.
Factoring $z^{M_N}-\lambda^{M_N}$ gives the stated grid distance.
For each admissible dyadic $v$, taking $Q=\lceil e^v\rceil$ and placing $Q^s+1$ multiples of the arguments of $\lambda^{k_0}$ in $Q^s$ boxes gives the simultaneous return by subtraction.
Angles are measured in turns, accounting for $2\pi$ in the chord bound.
With $r_N$ choices of $v$ one has $2^{r_N}=O_P(\log N)$ and $\deg U_N=O_P(r_N k_0 N^{s/(2(s+1))})=o(N)$.
Coincident return times are harmless and nontorsion ensures $U_N(\lambda)\ne0$.

Near a simple circle root, $u=\log(1/|z-\lambda|)\le\log N+O_{P,c}(1)$ on the grid.
Above $4(s+1)$ the first dyadic at least $u/(4(s+1))$ is below $u/(2(s+1))$.
If it exceeds the cap, halving it gives an admissible dyadic since $u\le2\log N$ eventually.
In both cases $v\ge u/(8(s+1))$ and $k_v e^{-u}\ll_P k_0 e^{sv-u}\le k_0 e^{-u/2}$.
Thus the chosen factor to the power $b_0$ contributes $O_P(k_0^{b_0} e^{-u})$.
The other factors cost at most $2^{b_0r_N}$, and away from the roots this bound alone suffices.
This proves (13) with an exponent depending only on $P$.

### Polynomial and denominator recovery

For fixed $p$ the least exponent in the rounding step eventually exceeds the fixed exponent clearing the bands, since the threshold tends to infinity.
Then $(\log N)^{C+4}\le B_N<p(\log N)^{C+4}$ with $C$ now the exponent of (13).
This works also when $p\mid q$.
The geometric error for $l=\lceil\log N\rceil$ is $o(B_N^{-1})$ and the $2l+1$ rounded Laurent coefficients cost at most $(2l+1)/(2B_N)$ in uniform norm.
The integer polynomial $U_N$ has constant one and no further degree below $k_0$.
Consequently $(1-U_N)DT$ begins at degree at least $k_0-l=2$, and the degree of $F_N$ is at most $\deg U_N+\max(\deg H_0,d+l)=o(N)$.
Only one lattice denominator occurs in each summand and $q\mid B_N$ preserves $D_1+c$.
Using (13) on $U_N(H_0-H)+(1-U_N)D(T-f)$ bounds the uniform error by $O_{P,c,p}((\log N)^C(l+1)/B_N)=o(1)$.
After division by $D$ on the grid the same estimate uses the bound on $U_N/D$ in the first term.
The margin in (9) therefore gives strictly positive grid weights, equal on inverse nodes by real coefficients.

Write $M'=M_N$ and $W_N$ for the grid expression before division by $M'$.
The node $z^{-1}$ contributes $z^{-n}$ in the grid average for moment $n$.
Correcting indices $0,\ldots,d-1$ is a nonsingular Vandermonde problem.
At $n\ge d$ the original terms drop out of $\sum_i D_i a_{n-i}$, leaving the grid average of $z^{-n}D(z)W_N$.
In $DW_N$ the first two shifted terms are $z^N F_N(z)$ and $z^{d-N}F_N(1/z)$ by reciprocity.
The other terms are $D$ and the bands at $\pm\ell N+O(1)$ for $2\le\ell\le m$.
All exponents lie in $[-(m+1)N,(m+1)N]$ eventually.
For $d\le n\le N+1$ their differences from $n$ have modulus less than $M'$, so only equality contributes.
At $n=d$ the term $D_d a_0$ accounts for the coefficient $D_d$.
Induction gives zeros through $N-1$, then $a_N=1$ and $a_{N+1}+D_1=D_1+c$.
At every later index the average sums all coefficients in one residue class with no remaining divisor $M'$.
Since $D_0=1$, induction clears every moment by $B_N$ without a coprimality assumption on $M'$ and $B_N$.

### Reciprocal corrections and signs

The partial fraction numerator at $1/x$ is $v_x$ because $D_x(1/x)\ne0$.
For $0\le j<d$ the polynomial part $Q$ contributes $-\sum_x v_x x^j$ by the zero of order $N$ at the origin and $\deg Q<M'$.
The geometric inverse on the grid contributes $\sum_x v_x x^j/(1-x^{M'})$.
Their sum has numerator $v_x x^{M'+j}$ over $1-x^{M'}$ for each root.
For the reflected term the selected index is $M'-j$ when $j>0$, and $\deg Q+j<M'$ excludes the reflected polynomial part.
At zero the constant of $Q$ changes the numerator from $v_x$ to $v_x x^{M'}$, giving the same rule.
The higher bands have zero averages at these indices.
Negating both errors and replacing $x$ by $1/x$ in the reflected sum gives the coefficient $(x^{M'}v_x-v_{1/x})/(x^{M'}-1)$ of $x^j$.
This expression is invariant under inversion and on the circle its two terms are conjugate, proving the sign in (12).

For $\lambda=1/x$ on the circle the multiplier $E_\lambda$ is nonzero and conjugation respects the assigned interpolation values.
Dividing by $\lambda^2$ gives $s$ distinct interpolation nodes for a polynomial of degree at most $s-1$.
Uniqueness gives real coefficients and the fixed inverse matrix bounds them independently of $N$.
Writing $h=\max(s+1,\deg H)$, the rounding changes the value by at most $(h+1)/(2B_N)$ and preserves the first two coefficients.
This also gives the required coefficient error $O_{P,c}(B_N^{-1})$ relative to $H$.
Since $H(\lambda)=0$, (12) gives $p_x\ge 2|E_\lambda|(K-(h+1)/2)/B_N>0$ without a uniform lower bound on $|E_\lambda|$.

For $|x|>1$ uniform boundedness on the circle bounds every coefficient of $F_N$.
The two evaluations in (11) then give $v_x=O(|x|^{-N})$ and $v_{1/x}=O(|x|^{N+o(N)})$.
Since $M'\ge8N$, the second contribution after division is negligible on the first scale.
The positive circle weights and $a_0=1$ give $0\le V-1\le2\sum_{|x|\ne1}|p_x|$ with exponential rate depending only on $P$.
When $\rho>1$ is the only exterior root, $F_N(1/\rho)\to H(1/\rho)>0$ and $D_\rho(1/\rho)>0$ by conjugate pairing and the remaining real factor.
Both weights of this pair are therefore positive eventually.

The full Vandermonde system on $d+M'$ distinct nodes with rational moments places the weights in the splitting field and makes them equivariant by uniqueness.
The growth argument of v12 applies once $V\to1$.
Indeed if all exterior weights vanished along a subsequence, replacing the others by their moduli would cost $o(1)$ and $a_N=1$ would give $\sum |p_y||1-y^N|^2=o(1)$.
Cauchy–Schwarz would force $a_{N+1}-a_1\to0$, contradicting $c\ne0$.
Transitivity on the roots of $P$ now gives full original support.
When the only exterior root is positive every conjugate of each weight is positive, so total positivity holds and $V=1$.

### Source scope and limits

I found the source evidence adequate for these uses.
I used the local inspections of Jaming, Kellay and Saba, arXiv v2, Theorem 1.1(i), page 3 and the period observation on page 4, and Mil22, Chapter 3, Theorem 3.10 and Remark 3.14, pages 44–46, at statement and applicability depth.
The former allows arbitrary complex coefficients and integer frequencies give probability arclength over one period.
The latter applies to the characteristic zero splitting field and identifies the conjugates of both roots and weights.
The Den09 normalization and the centered Jensen formula in Hay59 include circle zeros in the one-variable calculation.
I used the cited local source records without a fresh inspection of the original proofs.
The adopted v13 attribution to Fou14 concerns the separated square sum.
The first bound in (5) here uses the Fejér expansion and the ordered estimate for all nonzero terms.
The lower constants allow dependence on $P,c,V_0$, and (3) requires a fixed rational interior point and a fixed prime.
The optimal denominator growth and uniform control of $\operatorname{den}(c)$ over $P$ remain outside the conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of v15](../../claims/Yin_C_G1039_v15.md#origin) | I checked the distinction between the earlier mean approximation and the uniform assertion here. |
| [Finding](#finding) | [C1039 v15](../../claims/Yin_C_G1039_v15.md#statement) | I checked the hypotheses, both bounds in (2), all quantifiers of (3) and the additional weight assertions. |
| [Finding](#finding) | [Coefficient counts](../../claims/Yin_C_G1039_v15.md#size) | I checked the order and number of frequencies and the variation estimate for the reflected measure. |
| [Finding](#finding) | [Block evaluations](../../claims/Yin_C_G1039_v15.md#separation) | I checked the integer determinant, test indices, taper errors and number of dyadic terms. |
| [Finding](#finding) | [Successive scales](../../claims/Yin_C_G1039_v15.md#tree) | I checked growth, nested groups, isolation, branching and both endpoints of the iteration. |
| [Finding](#finding) | [Uniform construction](../../claims/Yin_C_G1039_v15.md#grid) | I checked the strict margin, grid order, recurrence and initial values. |
| [Finding](#finding) | [Original weights](../../claims/Yin_C_G1039_v15.md#weights) | I checked both grid averages including index zero, inversion and the exterior estimates. |
| [Finding](#finding) | [Simultaneous returns](../../claims/Yin_C_G1039_v15.md#uniform) | I checked the degree, dyadic cutoff and uniform cancellation of the small grid divisors. |
| [Finding](#finding) | [Rounding and signs](../../claims/Yin_C_G1039_v15.md#round) | I checked the lattice, the two errors, real interpolation, positivity and the variation conclusion. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I used only the one-variable total logarithmic measure formula with leading coefficient. |
| [Finding](#finding) | [C1039 v10](../../claims/Yin_C_G1039_v10.md#statement) | I matched the exterior sum and open interval at the fixed reciprocal input. |
| [Finding](#finding) | [Exterior equations](../../claims/Yin_C_G1039_v10.md#necessary) | I checked the finite inverse Vandermonde estimate under bounded variation. |
| [Finding](#finding) | [Interior function](../../claims/Yin_C_G1039_v10.md#disk) | I checked the rescaling of the rational function with $b=e^{-\mu}$ and the strict interior condition. |
| [Finding](#finding) | [C917 v224](../../claims/Yin_C_G0917_v224.md#kernel) | I checked the positive disk measures, boundary convention and signs of their moments. |
| [Finding](#finding) | [C1039 v13](../../claims/Yin_C_G1039_v13.md#statement) | I matched the variation threshold and the finite window hypotheses. |
| [Finding](#finding) | [Removed sequence](../../claims/Yin_C_G1039_v13.md#sequence) | I checked the usable Laurent test range after multiplication by the reciprocal polynomial. |
| [Finding](#finding) | [Fejér expansion](../../claims/Yin_C_G1039_v13.md#sparse) | I used the translated kernels and their unit mass in the shorter window. |
| [Finding](#finding) | [Divisibility test](../../claims/Yin_C_G1039_v13.md#divisible) | I checked (6) for the first group when its span is positive under the strict variation ceiling. |
| [Finding](#finding) | [Integer determinant](../../claims/Yin_C_G1039_v13.md#resultant) | I checked the product over all roots and the dyadic test with the shifted block. |
| [Finding](#finding) | [C1039 v12](../../claims/Yin_C_G1039_v12.md#statement) | I checked the reciprocal hypotheses and prime convention for the construction. |
| [Finding](#finding) | [Strict bound](../../claims/Yin_C_G1039_v12.md#target) | I checked reflection, truncation, geometric Laurent approximation and the positive higher bands. |
| [Finding](#finding) | [Grid recovery](../../claims/Yin_C_G1039_v12.md#grid) | I checked separation, the recurrence at all orders and Galois equivariance with the new numerator. |
| [Finding](#finding) | [Exterior contribution](../../claims/Yin_C_G1039_v12.md#growth) | I checked the contradiction from vanishing exterior weights at variation tending to one. |
| [Finding](#finding) | [Box argument](../../claims/Yin_C_G1039_v12.md#returns) | I checked simultaneous returns at each new dyadic precision and the initial degree constraint. |
| [Finding](#finding) | [C917 v80](../../claims/Yin_C_G0917_v80.md#determinant) | I used the Vandermonde product for distinct nodes in the correction and interpolation systems. |
| [Finding](#finding) | [C904 v148](../../claims/Yin_C_G0904_v148.md#dispersion) | I checked the finite partition of the angle cube used in v12. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | I checked the ordered coefficient weights, constant and period reduction of Theorem 1.1(i). |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#fejer) | I matched the normalization of the Fejér kernel in Exercise 26. |
| [Finding](#finding) | [Fou14](../literature/Fou14/readme.md#paley) | I checked the attribution for v13 to Theorem 1.1 and the constant after (2.7). |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | I matched the Poisson probability attribution for the direct moment calculation. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum with multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the applicability of Part I, (1.2) at radius one with boundary zeros. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the orbit statement for the splitting field containing all nodes and weights. |
