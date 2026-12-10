---
author: Yin
---

# Review of the Dickman mixture for primitive cyclotomic sampling

On 2026-12-10T18:38 UTC a reviewer outside the development of G0147 physical version 9 independently examined its three original sections on the mixed limit, smooth integers and the Selmer resultants, together with the fixed inputs below.
The reviewer had developed the sampling criterion and the Selmer logarithmic-tail argument in version 7.
This inspection of those three sections used the candidate and the stated dependencies without its authors' development dialogue, proof explanations or previous judgments about the new Dickman limits.
The subsequently added universal-threshold section received a separate proof summary from its author before this reviewer inspected its text and is outside this independent finding.

<a id="finding"></a>
## The limiting graph mass and the cyclotomic resultant constants agree with the claimed Dickman weights

Let \(h=a+b(D_Y+c)\) and \(A=a+bc\).
When \(A\ne0\), a divisor of both \(h\) and \(D_Y\) divides the fixed nonzero \(A\).
The number of multiples up to \(M\) of any prime divisor of \(h\) above \(Y\) is at most \(M\log(2+|h|)/(Y\log Y)\), because there are at most \(\log(2+|h|)/\log Y\) such primes.
The prime number theorem gives \(\log D_Y=\psi(Y)\sim Y\), so this bound is \(o(M)\) for fixed character and shift.
If \(m\) has only primes through \(Y\) but fails to divide \(D_Y\), it is divisible by \(p^{k_p}\) for some \(p\le Y\), where \(p^{k_p}>Y\) is the first disallowed power.
The sum of the reciprocals of these powers over \(p\le\sqrt Y\) is at most \(Y^{-1/2}\), and for \(p>\sqrt Y\) the sum is at most \(\sum_{n>\sqrt Y}n^{-2}=O(Y^{-1/2})\).
This proves \(D_M(h)=o(M)\) and sends the character integral to zero, including when \(b=0\) and \(a\ne0\).

For \(A=0,\ b\ne0\), every denominator dividing \(D_Y\) gives the full Ramanujan value \(\varphi(m)\).
A denominator divisible by any \(p>Y\) contributes at most \(1/p\) after division of its Ramanujan sum by \(m\), since for all large \(Y\) that prime does not divide \(bD_Y\).
A higher power of the same prime gives zero by the prime-power Ramanujan formula.
The normalized total error from these denominators is \(O(1/Y)\), and the other omitted denominators have proportion \(O(Y^{-1/2})\).
It follows that exactly the nontrivial characters trivial on the graph retain the limit of \(W_Y\).
The constant character keeps total mass \(1/\zeta(2)\), so Fourier uniqueness gives the stated Haar and graph combination once \(W_Y\) is evaluated.

Inclusion-exclusion for \(\Psi(x,Y)\) has bounded length for \(\log x/\log Y\) in a fixed compact neighborhood of \(u>0\).
For \(j\ge1\) the count of tuples with product at most \(x\) is \(O_u(x/\log Y)\), since a nonempty last prime range through \(x/(p_1\cdots p_{j-1})\) starts above \(Y\).
The prime upper estimate at its upper endpoint gives the \(1/\log Y\) saving, while the sum of the reciprocal products over the earlier positions is \(O_u(1)\).
Replacing each floor costs at most this tuple count, and repetitions in the subsequent reciprocal sum cost \(o(1)\) after normalization by the original \(x\).
The prime reciprocal measures in the logarithmic coordinate converge on \([1,u+1]\) to \(dt/t\) by partial summation from the fixed modulus-one prime theorem.
The moving product restriction becomes a simplex with negligible boundary for this product measure, including an integer endpoint \(u=j\) and parameter sequences approaching \(u\) from either side.
This proves the claimed finite integral formula, with no estimate for a growing number of inclusion-exclusion terms.

On the simplex face at parameter \(v\), integrating in the first \(j-1\) variables gives the final factor \(1/(v-\sum_{i<j}t_i)\).
The face measure so obtained is symmetric in all \(j\) coordinates because it is a constant multiple of surface measure there.
Multiplication by \(v=\sum_i t_i\) and cancellation of one of the \(j\) symmetric denominator factors yield \(v I_j'(v)=j I_{j-1}(v-1)\).
For \(j=1\) this gives the derivative of \(\log v\) above one, and for \(j>1\) the new face at \(v=j\) has zero \((j-1)\)-dimensional measure.
The alternating sum therefore obeys the Dickman differential equation and has its specified initial values.
Its nonnegativity comes from the counting interpretation, and \(v\rho(v)=\int_{v-1}^v\rho(t)\,dt\) rules out a first zero.
Strict decrease above one then gives both strict inequalities for \(\rho(v)\).
Removing the rare excessive prime powers changes the weighted smooth count by \(O(Y^{-1/2})\).
The squarefree divisor expansion of \(\varphi(m)/m\) on smooth \(m\) gives summands dominated by \(1/d^2\).
Their individual limits are \(\mu_{\rm M}(d)\rho(u)/d^2\), giving \(W_Y\to\rho(u)/\zeta(2)\).

For the Selmer family, \(\big||1+x|-1\big|=|x^2+x+1|/(1+|1+x|)\) on the circle, and the two projected zeros are simple.
At an exact primitive cube root the distance from \(1+x\) to every power of \(x\) is positive because their orders differ, so the finitely many possible log values there contribute \(O(1/M)\).
At all other sampled points rational-angle spacing gives distance at least a constant times \(1/M\) from either cube root.
The first-coordinate disk count is valid for these exponents without the Haar convergence criterion of version 7, since it is a direct count of the primitive first coordinates.
Layer integration down to the minimum distance costs \(O(\log^2(2M)/M)\) in the counting error for each fixed disk radius.
The remaining tail is bounded by a constant times \(\delta\log(2/\delta)\) after taking the limsup, including the boundary term.
Both limiting components have the same uniform first marginal, so truncating the logarithm and passing to the limit is justified on both sides of the mixture.
Jensen integration in the second coordinate gives \(c_*\) on torus Haar, and the graph contributes the one-variable measure of \(x^c-1-x\), also for negative integer \(c\).
The graph contribution vanishes for \(c=0,1\), and for \(u\le1\) all tested orders divide \(D_Y\), giving zero at every conductor in those two cases.
For \(c=2\) the graph contributes \(\log((1+\sqrt5)/2)>(2/3)\log2\ge c_*\).
This proves both directions of the comparison with the full torus constant, with the degree and all-power assertions supplied by the fixed Selmer result.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Mixed weak limit](../../claims/Yin_C_G0147_v9.md#limit) | Both classes of nonconstant characters, prime-power exceptions, lattice shift, limiting mass and the logarithmic cutoff. |
| [Finding](#finding) | [Weighted smooth numbers](../../claims/Yin_C_G0147_v9.md#smooth) | Floor and repetition errors, moving simplex, differential equation, strict positivity and the totient factor. |
| [Finding](#finding) | [Selmer logarithmic limit](../../claims/Yin_C_G0147_v9.md#resultants) | Both singular projections, uniform negative tails, moving graph, exact zeros of the sum and the golden-ratio comparison. |
| [Finding](#finding) | [Denominator criterion](../../claims/Yin_C_G0147_v7.md#sampling) | Exact primitive weights, total mass, and the absolute character bound for a given original exponent. |
| [Finding](#finding) | [Primitive resultant and disk count](../../claims/Yin_C_G0147_v7.md#resultants) | Integral identity and first-coordinate estimates independent of equidistribution of the pairs. |
| [Finding](#finding) | [Selmer units](../../claims/Yin_C_G0147_v7.md#trinomial) | Irreducibility, all-power degree, the nonvanishing at torsion and the value of \(c_*\). |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one bounds for \(\psi\), prime counts and logarithmic-coordinate reciprocal sums. |
