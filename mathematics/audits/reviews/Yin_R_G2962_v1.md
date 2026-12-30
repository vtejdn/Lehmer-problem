---
author: Yin
---

# Independent review of the variance obstruction and the single-edge Mahler gap

## Finding

At `2026-12-30T21:17` UTC I found no mathematical gap in the full working text of [C1003 v1](../../claims/Yin_C_G1003_v1.md#statement), including the rational family and its denominator bound.
The SHA-256 of the entire reviewed file was `D0B9B4805CC8BDFCA37C8BB191B2DD1D4D293D4337B2ACD38BF68DD5D1866D95`.
I was the isolated reviewing agent for Sheng Yin in a fresh context and had no role in developing the proof.
The delegation supplied the scope and progress metadata for other claims.
I formed my initial findings from the candidate, the mathematical passages of C345 v952 and L460 v1 and the common contract before consulting the relevant decisions and source audits.
I used no development dialogue, author defense or prior proof verdict as evidence.

### Coefficients and divisibility

In MSS15, arXiv v2, Definition 1.1, p. 2, equation (1), put $d=n$ and absorb each alternating sign into the corresponding ordinary coefficient.
For $i+j\le n$ the weight becomes $(n-i)_j/(n)_j$, exactly the multiplier of $x^{n-i}$ under $D^j/(n)_j$ with the exponent lowered by $j$.
Larger derivatives vanish.
Thus the sum with coefficients $c_j$ applies even when the general kernel has nonreal roots.
Multiplying the weight by $\binom ni\binom nj$ gives $\binom n{i+j}\binom{i+j}i$, confirming the sufficient divisibility comparison in L460.

Differentiation selects ordered distinct labels, so repeated values cause no loss of terms.
The average product of two sampled roots is $(n\mu^2-s)/(n-1)$.
Adding the two square terms gives $2s+(n\mu^2-s)/(n-1)=3\mu^2+(2n-3)V/(n-1)$ in the fourth Laurent coefficient of $R_2$.
The next two derivatives contribute $3c_3\mu+c_4$ at this order, with absent terms zero for $n=2,3$.
This verifies (6) through the required order.

The reversal $x^{-n}p(x)$ has constant coefficient one and an inverse over $\mathbb Z[[x^{-1}]]$, so integral $F$ gives $u=2k\mu\in\mathbb Z$ at order three.
Here $k$ is integral by the hypothesis on $q$.
Since $ns=(n\mu)^2-2[x^{n-2}]p$ is integral, $W=4k^2V$ satisfies $nW=4k^2ns-nu^2\in\mathbb Z$.
At order four multiplication by $4k$ leaves the integer terms $4kc_4+6c_3u-3u^2$, forcing $(2n-3)W/(n-1)$ to be integral.
The gcd of $n(n-1)$ and $2n-3$ is $\gcd(n,3)$ since $2n-3$ is coprime to $n-1$.
An integer linear combination of these two multipliers therefore gives (1).

The stronger assertion (2) requires $p$ to be centered in addition to $q$.
Then the fourth coefficient works directly with $W=kV$ and $nW=2hk$.
The same gcd gives $n(n-1)\mid 2ghk$, hence divisibility of $6hk$ as $g\mid3$.
For nonscalar inputs $0<V\le4$, so the positive integers involving $V$ give $n-1\le48k^2$ and, with both inputs centered, $n-1\le12k$.

### The complete lift

Each edge determinant subtracts $k$ times the product omitting its two labels.
Each unordered pair occurs twice in $p''$, yielding (3) for every real $k>0$.
For real-rooted $H$ and real $c\ne0$, a root of multiplicity $r$ in $H$ retains exactly $r-1$ copies in $H+cH'$.
The logarithmic derivative has strictly negative derivative off the roots, crosses $-1/c$ once in every bounded gap and reaches it once on the left exterior interval for $c>0$ or the right one for $c<0$.
These counts exhaust the degree even for one distinct root.
Applying the argument to the two factors $1\pm\sqrt{k/(n(n-1))}D$ proves real-rootedness.

For $t>2$ the two pair terms at $t$ and $-t$ are positive and decrease to zero as $t$ increases.
Their geometric mean is at least $t^{-2}$ since each $t^2-a_i^2$ lies in $(0,t^2]$.
For $k>4$ one of the two averages at $t=\sqrt k$ therefore reaches or exceeds $1/k$.
Continuity gives a zero of $F$ on that side at or beyond this modulus, where $p$ is nonzero.

The powers $z^j(1+z^2)^{n-j}$ have lowest coefficient one at degree $j$, so successive coefficient recovery preserves integrality in both directions for every scalar multiple.
In particular integral $P$ forces integral $k$ by the coefficient of $x^{n-2}$ in $p-F$.
Each lifted quadratic has both roots on the unit circle for $|t|\le2$, including the double roots at the endpoints.
Otherwise the exterior modulus is $(|t|+\sqrt{t^2-4})/2$, proving (7) for real traces regardless of integrality.

For integral $P$ the range $k\ge5$ costs at least $\operatorname{arcosh}(\sqrt5/2)$.
For $1\le k\le4$ a nonscalar input has $n\le769$, and the bounds $\binom nj2^j$ give finitely many integer coefficient lists.
In the scalar case the common root is rational by the trace and integral by monicity.
Only the two traces $a\pm\sqrt k$ can contribute, leaving finitely many costs even with unbounded multiplicity.
Taking the minimum over positive costs and the explicit large-$k$ bound is uniform.
Monicity forces every nonzero integral rescaling to use an integer multiplier $d$.
The added cost $\log|d|$ is zero for $d=\pm1$ and at least $\log 2$ otherwise.

### Rational averages

The diagonal has $6+2+2(n/2-4)=n$ integer entries with sum zero and sum of squares $n$, and the edge has weight one.
For fixed $t>2$ the displayed logarithmic derivative satisfies $A_n/n\to t/(t^2-1)$ and $A_n'/n^2\to0$.
Thus $R_{2,n}(t)=(A_n^2+A_n')/(n(n-1))$ tends to $(t/(t^2-1))^2<1$.
The terms involving the entry $2$ diverge to $+\infty$ as $t\downarrow2$.
Each term in the pair average has negative derivative for $t>2$ and tends to zero at infinity.
The unique crossing is simple since $p_n(t_n)\ne0$.
Testing at each fixed $2+\varepsilon$ proves $t_n\to2$ without interchanging limits at the pole.
Evenness and real-rootedness leave exactly two exterior traces, giving the positive cost $2\operatorname{arcosh}(t_n/2)\to0$.

Here $V=1$, so the fourth coefficient of $1-F_n/p_n$ is $(2n-3)/(n-1)$ in lowest terms.
Any integral rescaling clears this coefficient by the same triangular recovery and formal inversion.
Hence $n-1\mid D_n$, and (3) supplies a finite clearing denominator.
At $n=10$ I obtain $9F_{10}=9x^{10}-54x^8+64x^6-12x^4$, so $D_{10}=9$.
The general conclusion is divisibility, with $m(D_nP_n)=\log D_n+m(P_n)\ge\log(n-1)+m(P_n)$.

### Sources and limits

The cited local audits support the source identifications and conventions used here.
MSS15-U001 records the symmetric additive weights and the statement of Theorem 1.3, whose real-root hypotheses hold for the edge kernel and $p$.
The local proof establishes that instance directly.
Den09-U001, arXiv v1, Section 1, pages 1 and 2, supplies the natural logarithm, the leading term and multiplicities including unit-circle zeros.
I reused these source inspections without reopening the original papers or auditing their proofs.
C345 v952 supplies the lift convention only, and the quadratic calculation justifies the extension of L460 (11) to rational outputs.

The uniform gap concerns the complete single-edge lift and its nonzero integral rescalings.
The argument leaves open a uniform gap for arbitrary kernels and for individual factors of the output.
The rational family loses its small total cost upon clearing denominators.
This intermediate review gives no verdict on the unrestricted Lehmer contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1003 v1 origin](../../claims/Yin_C_G1003_v1.md#origin) | I checked the construction question and the comparison with sufficient coefficient restrictions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1003_v1.md#statement) | I checked all three assertions with their distinct hypotheses on the kernel and the input. |
| [Finding](#finding) | [Four coefficients](../../claims/Yin_C_G1003_v1.md#coefficients) | I checked the signs, derivative weights, distinct labels and terms through order four, including degrees two and three. |
| [Finding](#finding) | [Variance](../../claims/Yin_C_G1003_v1.md#variance) | I checked the two gcd arguments, the centered trace identity and both degree bounds. |
| [Finding](#finding) | [Edge average](../../claims/Yin_C_G1003_v1.md#edge) | I checked the determinant average, the multiplicity count and the two exterior intervals. |
| [Finding](#finding) | [Uniform gap](../../claims/Yin_C_G1003_v1.md#gap) | I checked coefficient recovery, the quadratic costs, both ranges of the weight, scalar inputs and integral rescalings. |
| [Finding](#finding) | [Rational family](../../claims/Yin_C_G1003_v1.md#example) | I checked the diagonal, the two simple exterior roots and convergence along all even degrees from ten onward. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G1003_v1.md#denominator) | I checked the reduced fraction, the leading coefficient cost and equality at degree ten. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1003_v1.md#limits) | I checked the restriction to whole outputs and the limits of the general variance conditions. |
| [Finding](#finding) | [MSS15-U001 formula (A)](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I matched Definition 1.1 in arXiv v2 to the signed ordinary coefficients in dimension n. |
| [Finding](#finding) | [MSS15-U001 inspection](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked the edition and the statement-level attribution of Theorem 1.3 for real-rooted inputs. |
| [Finding](#finding) | [Den09-U001 edition](../literature/Den09/Yin_U001.md#source-and-inspection) | I checked the recorded edition and passage for Section 1 of arXiv v1. |
| [Finding](#finding) | [Den09-U001 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic root formula and the contribution of the leading coefficient. |
| [Finding](#finding) | [C345 v952](../../claims/Yin_C_G0345_v952.md#statement) | I checked the reciprocal lift definition and its factorization for monic inputs. |
| [Finding](#finding) | [L460 v1 coefficient classes](../../ledger/Yin_L_G0460_v1.md#binomial-coefficient-classes) | I checked the sufficient binomial restriction for the additive operation as context. |
| [Finding](#finding) | [L460 v1 equation (11)](../../ledger/Yin_L_G0460_v1.md#lehmer-use-and-missing-transfer) | I checked the sum over real traces and the scope of its extension here. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context for the unchanged objective. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the class and cost with the unrestricted question solely to delimit this finding. |
| [Finding](#finding) | [S41 route](../../strategies/Yin_S_G0041.md#route) | I checked the cited pause and construction condition as context only. |
