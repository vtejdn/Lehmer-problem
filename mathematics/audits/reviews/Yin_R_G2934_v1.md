---
author: Yin
---

# Independent review of the integral cyclic inverse and its two costs

## Finding

I found no mathematical gap in the full working [C992 v21](../../claims/Yin_C_G0992_v21.md#statement), including the assertions on enlarged periods and smaller supports.
I reviewed the entire file `mathematics/claims/Yin_C_G0992_v21.md` at SHA-256 `FAB2FA6017CA4AAECEE5CF29638227C2B7AF3CBABAAE450AB378BF98DB35B5C5`.
I performed this initial independent review for Sheng Yin at 2026-12-30T17:54 UTC as an isolated agent with no role in proof development.
The assignment included earlier adoption metadata.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld, then checked the applicable decisions, input findings and local source evidence.
I used no development dialogue or author defense.
This review covers the intermediate result only and gives no Task verdict.

### Simultaneous values and the inverse

The list $(a,\gamma_\xi)$ consists of integral pairs and $a\ne0$ makes every pair admissible in C992 v20 (1).
Equal values impose the same condition, and a zero value gives $(a\theta)=(a)$ since $\theta$ is a unit.
In the primitive point construction such a pair represents $(0:1)$, where the homogeneous form has value one.
The choice of a small height root preserves every ideal equality because each root satisfies all of them.
One extension and one scalar therefore suffice for the entire grid, even for $E=0$.
In that case $E^*=a\theta$ and $D=\theta^{-1}$ work for every $T$, including $T=1$.

At any finite prime of the extension each competing value has the form $\gamma_\xi+a u$ with $u$ integral.
Its order is at least the minimum of the two original orders, allowing infinite order for zero.
The prescribed ideal realizes exactly this minimum, stays nonzero and contains $a$.
Further extension multiplies both finite orders by the same relative ramification index.
Only the constant coefficient changes, by a multiple of $a$.

The equality of ideals implies $d_\xi=a/E^*(\xi^{-1})$ is integral.
Evaluation at $\eta^{-1}$ in the proposed Fourier sum uses $\sum_{j=0}^{T-1}(\xi/\eta)^j=T$ for $\xi=\eta$ and zero otherwise.
This gives the unique representative of degree below $T$ over the field and proves its integrality away from $T$.
At a prime dividing $T$, coprimality makes $a$ a unit, so all the value ideals are unit ideals there.
The local quotient by $X^T-1$ is free in the power basis and evaluation over the fraction field computes the multiplication determinant as the product of those units.
The adjugate applied to the constant $a$, divided by the unit determinant, gives the same representative over the local ring even when the reduced grid has collisions.
This proves global integrality for the stated general modulus.
Division of $E^*D-a$ by $1-X^T$ preserves integrality since the leading coefficient is $-1$, and the remainder vanishes at $T$ distinct points.
Conversely an integral solution gives $E^*(\xi^{-1})\mid a$ at every point, hence its principal ideal equals $(E^*(\xi^{-1}),a)=(\gamma_\xi,a)$.
Uniqueness concerns the reduced representative for the fixed lift.

### Trace congruences and reduced values

For $a=p$ the field $\mathbb Q(\boldsymbol\mu_T)$ is unramified at $p$ by the integral cyclotomic power basis and separability of $X^T-1$ modulo $p$.
Thus C992 v10 (12) gives $E(\xi^{-1})\equiv T m_{\xi\bmod\mathfrak P}$ modulo $p\mathcal O_{L,\mathfrak P}$ at each $\mathfrak P\mid p$, with the full exponent $\operatorname{ord}_{\mathfrak P}(p)$ after extension.
There are exactly $r$ local units at each such prime, and the other values vanish to at least that full exponent.
This includes $r=0$ and initially missing frequencies.

For a nonempty actual support $S$ of size $s$, the omitted factors divide $E$ because the corresponding values vanish.
Their product $G/Q_S$ has unit leading coefficient, giving integral $U$ of degree below $s$.
At retained points this product is a local unit above $p$ by distinct reduction.
The same visibility test therefore holds for $U$, and all $r$ visible points at a given prime belong to $S$.
Applying C992 v20 to the reduced values makes each new reduced value nonzero and attains precisely its ideal with $p$.
Multiplication back by $G/Q_S$ preserves the missing zeros, degree bound and coefficient congruences.
In the full grid construction the adjusted numerator is $E^*$ itself, even when the initial lift had zeros.

At each prime above $p$ the product of the $s$ attained reduced value ideals has exponent $(s-r)\operatorname{ord}_{\mathfrak P}(p)$ and elsewhere its exponent is zero.
The product is consequently $(p)^{s-r}$.
The leading coefficient of $Q_S$ has modulus one at every embedding, and division of the reduced numerator by $p$ subtracts $s\log p$ from the normalized log resultant.
The result is $(s-r)\log p-s\log p=-r\log p$, exactly C992 v10 (7)–(8).
A proper support leaves zeros on the full grid, so the smaller support conclusion concerns the reduced resultant and the stated circle cost.

### Cost estimates

For complex $u,v$ one has $\max(1,|u+v|)\le 2\max(1,|u|)\max(1,|v|)$.
Replacing $(u,v)$ by $(u+v,-v)$ gives the opposite comparison.
The change of the fraction at each embedding is $\sigma(\theta)/G$.
The polynomial $G$ is entire, equals one at the center and has only boundary zeros.
The centered Hay59 formula gives an integrable logarithm of mean zero, so $\int\log^+|1/G|\,d\nu=\int\log^+|G|\,d\nu\le\log 2$.
The triangle comparison contributes the other $\log 2$.
The embedding mean of $\log^+|\sigma(\theta)|$ is $h(\theta)$ since the finite contributions vanish.
This gives $2\log 2+\varepsilon$ for $H_T$ in both directions.
For a retained support the perturbation is $\sigma(\theta)/Q_S^\sigma$, which gives $\log 2+\varepsilon+\mathcal J(1/Q_S)$ with integrable logarithmic singularities.

For $V_T$ the two averages $A,B$ of the absolute normalized values at a fixed embedding satisfy $|A-B|\le|\sigma(\theta)|$ by the reverse triangle inequality and the factor $1/T$.
Both ratios of $1+A$ and $1+B$ are bounded by $1+|\sigma(\theta)|\le2\max(1,|\sigma(\theta)|)$.
Averaging logarithms gives just $\log 2+\varepsilon$.
Equal extension counts preserve both original costs.
For each cost separately, inclusion gives the lower comparison of infima and applying the construction to an arbitrarily close competitor with arbitrarily small tolerance gives the upper comparison.
The two estimates hold for the same adjustment of a given lift without requiring a joint minimizer.

### Periods and limits

For $T'=mT$ the repetition factor is $G'/G$ and takes the values $m$ on the old grid and zero on the new points.
Cancellation preserves $H$, and $m/T'=1/T$ preserves $V$ before adjustment.
The equalities $(a,T)=(a,m)=\mathcal O_K$ give $(a,T')=\mathcal O_K$.
Periodicity of the trace classes and the constant correction preserve every congruence modulo $(a)$, including the partial moduli of C992 v14.
Extending the field preserves these congruences and their rational precision because integrality of a quotient by $a$ is independent of the ambient field.
When $m>1$ there is a new point and at every such point the weight before division by $a$ has order $-\operatorname{ord}_{\mathfrak q}(T')<0$ at every $\mathfrak q\mid T'$.
Thus the hypothesis on all weights in C992 v18 (2) fails.

Write $B_j$ for the sum of the two initial costs at index $j$.
Arbitrarily large multipliers avoiding the finitely many rational primes below $(a)$ exist at each index.
With the indicated choice of $T'$ and $\varepsilon=1$, the new sum divided by $\log\log T'$ is bounded by $(B_j+3\log 2+2)/(j(1+B_j))$, which tends to zero uniformly in $B_j\ge0$.
This is existence along suitably enlarged periods chosen after the initial lifts.
It gives no estimate at the least period or in terms of record degree, no existence of shrinking records and no uniform control of extension degrees or inverse heights.

### Evidence and limits

For C992 v10, v12, v14, v18 and v20 the mathematical bodies before assessment history, with one final newline, match the respective digests in [R2871](Yin_R_G2871_v1.md#finding), [R2874](Yin_R_G2874_v1.md#finding), [R2906](Yin_R_G2906_v1.md#finding), [R2926](Yin_R_G2926_v1.md#finding) and [R2931](Yin_R_G2931_v1.md#finding).
I checked the selected findings at the interfaces used here.
I accepted the source statements and conventions below at the scope of the cited local inspections without independently reviewing the original source proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v21 context](../../claims/Yin_C_G0992_v21.md#origin) | I checked the comparison between individual choices and a single constant correction. |
| [Finding](#finding) | [C992 v21 statement](../../claims/Yin_C_G0992_v21.md#statement) | I checked the full quantifiers, ideal minima, inverse, costs and trace specializations. |
| [Finding](#finding) | [Finite conditions](../../claims/Yin_C_G0992_v21.md#finite) | I checked simultaneous attainment, both directions of the inverse criterion, integrality at every prime and the full resultant. |
| [Finding](#finding) | [Circle and grid costs](../../claims/Yin_C_G0992_v21.md#circle) | I checked both absolute differences and each additive constant. |
| [Finding](#finding) | [Enlarged periods](../../claims/Yin_C_G0992_v21.md#period) | I checked repetition, the new weights, both infimum comparisons and the order of asymptotic choices. |
| [Finding](#finding) | [Smaller support](../../claims/Yin_C_G0992_v21.md#support) | I checked common division, exact support, the reduced minimum and the dependent circle bound. |
| [Finding](#finding) | [C992 v20 statement](../../claims/Yin_C_G0992_v20.md#statement) | I checked (1) for both finite lists over the field containing all current data. |
| [Finding](#finding) | [C992 v20 primitive points](../../claims/Yin_C_G0992_v20.md#points) | I checked the coordinate point, repeated representatives and the unit product for every root. |
| [Finding](#finding) | [C992 v20 root choice](../../claims/Yin_C_G0992_v20.md#height) | I checked that a single root satisfies the height tolerance and all value conditions. |
| [Finding](#finding) | [C992 v10 statement](../../claims/Yin_C_G0992_v10.md#statement) | I checked (1), (2), (7) and (8) for the trace congruences, support and resultant normalization. |
| [Finding](#finding) | [C992 v10 period](../../claims/Yin_C_G0992_v10.md#period) | I checked the full local precision in (12) and the count of visible frequencies. |
| [Finding](#finding) | [C992 v10 values](../../claims/Yin_C_G0992_v10.md#values) | I checked the Fourier sign and the relation of reduced values to weights. |
| [Finding](#finding) | [C992 v10 norm](../../claims/Yin_C_G0992_v10.md#norm) | I checked the ideal product and the equality condition in (16). |
| [Finding](#finding) | [C992 v10 minimum](../../claims/Yin_C_G0992_v10.md#minimum) | I checked the comparison with the earlier separate choices of generators and residues. |
| [Finding](#finding) | [C992 v12 inverse](../../claims/Yin_C_G0992_v12.md#inverse) | I checked the local multiplication argument and its use for general coprime $a$. |
| [Finding](#finding) | [C992 v14 statement](../../claims/Yin_C_G0992_v14.md#statement) | I checked the embedding average and the partial modulus conditions in (1) and (2). |
| [Finding](#finding) | [C992 v18 statement](../../claims/Yin_C_G0992_v18.md#statement) | I checked the weight integrality required before division by the modulus in (2). |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary integrability in the TIFR electronic edition, Part I, Section 1.2, pages 1–4. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked absolute height, integer prime exponents and ideal norms in version 5, Section 2, page 4. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic integer ring used in C992 v10 through the audit of the 2017 notes, pages 6–7. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant convention used in C992 v10 through the audit of version 1, Section 2, pages 5–10. |
