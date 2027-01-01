---
author: Yin
---

# Independent review of the uniform lower bound for signed power intervals

## Finding

At 2027-01-01T16:02 UTC I completed this review as an isolated independent reviewer for Sheng Yin (Yin).
I had no role in developing the proof.
I checked the entire working version of [C1031 v3](../../claims/Yin_C_G1031_v3.md#statement) at file SHA-256 `50DA11095E35BC9D29CDBEE816A55008F292A881E3922172DE04B78BFBE8D038`.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the applicable input decisions, source evidence and the scope of earlier reviews of v1 and v2.
I used no development dialogue or author defense.

I find the proof of (1) and its eventual consequence for $Z\to0$ complete under the stated rational hypothesis.
The only global spectral input is Ope26w, Theorem 2.1 over $\mathbb Q$ with equal total $dR$-mass on the two coordinate lines, zero flag weights, identity metric, order one on the support and the printed reflection signs.
The same absolute constant works for arbitrary allowed intervals and all independent choices of $\epsilon_n$ and $\tau_n$ at every index, with no restriction on the component masses.
This finding concerns an intermediate conditional estimate and makes no Task decision.

### Record hypotheses and the two forms

The total measure includes $\log|a_0|$ for the leading coefficient and every root contribution with multiplicity.
Removing powers of the variable preserves the integral, and Jensen's formula allows the remaining boundary zeros.
Strict minimality rules out a zero root and a factorization into lower degrees, since at least one factor would have positive measure at most the minimum.
Below $\log 2$ the leading and nonzero constant coefficients have absolute value one by the root formula, and positive measure excludes torsion.
Eventually $e^\mu$ is below the strict Smy71 threshold, so the monic irreducible polynomial is reciprocal.
If $L=\mathbb Q(\alpha^n)$ were proper in $K=\mathbb Q(\alpha)$, the extensions of any embedding of $L$ would give the same modulus for $\alpha$.
Thus $\gamma=N_{K/L}\alpha$ would have positive total measure $\mu/[L:\mathbb Q(\gamma)]$ in lower degree, contradicting the strict decrease even at equality.
This applies simultaneously to every $n\ge1$ and survives inversion and multiplication by a sign.

The absolute heights $nh$ with $h=\mu/d$ separate different indices under every conjugation.
Total reality would imply $0\le d^{-1}\log|N_{K/\mathbb Q}(\alpha^2-1)|\le \log(4h)+4h$ by the bound $2|t|e^{2|t|}$ at $t=\log|\alpha_i|$ and the mean $2h$ of $|t|$.
The right side is eventually negative independently of the interval data.
Since each mark generates $K$, no mark is then fixed by every complex conjugation.
Consequently reflection has sign $+1$ on the whole square, and each orbit distributes its mass over $d\ge2$ points.
The product formula for the unit $x_n$ and $1+|x_n|^2\ge2|x_n|$ imply $h_{I_2}(P_n)\ge b$ and $A\ge0$.

I checked the [14 December 2026 edition](../literature/Ope26w/readme.md#edition) of Ope26w on [pp. 7–11](../../literature/pdf/Ope26w.pdf#page=7), including the rendered signs and coefficients on [p. 9](../../literature/pdf/Ope26w.pdf#page=9).
The PDF has SHA-256 `CEB103A5340739235684658F612F1EEEBAE88FFA1BA492C72710CF0FD58598B1`.
In reciprocal coordinates the ordinary term counts each unordered distinct pair once with coefficient $-\epsilon_{IJ}/2$ against $ds\,dt/|s-t|$.
Different power indices therefore give positive cross terms.
Reflection uses the entire square with coefficient $\eta(s,t)/4$ against $ds\,dt/(s+t)$.
On $J=[l,r]$ the diagonal contribution to $D_+(a)$ is at least $(r-l)^2/(4(l+r))$ by convexity.
Summation gives $D_+(a)\ge R(T-1)/(4(T+1))$, hence $R/12$ for $T\ge2$.
For a singleton this term divided by $R$ tends to zero as $T\downarrow1$, since it is at most $(T-1)/8$.
This also checks the motivating limitation of the component estimate.

### Local comparison and error

At zero weights the column module is $\mathcal A^2$ and the order-one rows require only their evaluations.
Lemma 2.2 permits increasing slots for the weighted sum.
For $j<i$, the substitution $z=p^{s_i}u$ gives $dR(z)=p^{-s_i}dR(u)$ and $z/p^{s_i-s_j}=p^{s_j}u$.
This counts each contact once with weight $t_i$, including a mismatch with the same interval index at both slots.
Only prime powers at most $TN$ can contribute, and an isolated reading has pivot zero.

I checked the simultaneous estimate of v2 for signs independent of the place over $p$ and constant on classes of $n_i p^{-s_i}$.
Even at two the finite geometric tail satisfies $\sum_{l>i}t_l<t_i$.
The product of later kernel generators thus divides $p-\xi_{s_i}$ modulo $p$ in the tilt.
Lifting and evaluating at a later slot gives $\xi_{s_i}\equiv pU$ modulo that product with $U$ a unit by (2.5) and the unit criterion.
This replacement acts on all remaining evaluations at once.

In the inclusion (8) of v2, a current zero reading retains the same later evaluations in the next kernel.
In the notation of v2, adding a slot costs at most $k$ extra units of $t_i$ and leaves the generators of $L_{k+1}(X)$ on later slots.
For opposite lifts at two with equal signed exponent, $L_1(C)=L_1(X)$ when $k=1$.
For $k\ge2$ the two columns at removal give $pv_C$ and then $p^ke_1$, since $p^{k-1}U^{-1}$ is divisible by $p$ for $U=(X-C)/p$.
This bounds the extra cost by $t_i$.
In the other removals $pv_C$ and $p^kv_X$ supply $p^k(X-C)e_1$ and $p(X-C)v_C$, with the difference charged at the current and later slots.
Pending slots have equal signed exponent and hence equal auxiliary sign.
An opposite pair supplies exactly one future same-sign contact per slot.
A same-sign removal saves at least $t_i$, covering its entire possible future excess by the strict tail bound.
These savings belong to disjoint pairs.

In (11) of v2 the center contributes its own integer sign even when the removed pending index supplies its exponent.
Equal exponents in a charged difference give twice a unit at an odd prime.
Otherwise the valuation is that of $1-y$ for a nontorsion signed unit power with height at most $(T+1)qnh$ by the common interval ratio.
The local weights sum to one over $p$.
The $t=1$ coefficient in C345 v730 is one, with all other terms nonnegative.
Dividing the logarithmic Vandermonde bound $(j/2)\log j$ and the degree $j(j^2-1)/6$ by $j(j-1)/2$ gives $\log j/(j-1)$ and $(j+1)/3$ in $\omega$.
Thus the finite valuation sum bounds the required subsum at $p$ by $\omega((T+1)qnh)$.

At a fixed later frequency $z$ and fixed $p,q,n$, the lower slot is unique and can be removed only once.
Its support has mass at most $R'_n/q$ and $qn\le TN$.
For $0<x\le1$, taking $j=1+\lceil x^{-2/3}\rceil$ gives $\omega(x)\le5x^{1/3}$ using $x^{1/3}\log(1/x)\le3$.
For $x>1$ the choice $j=2$ gives $\log2+x$.
Summing with $\sum_{q\le Y}q^{-2/3}\le3Y^{1/3}$ at $Y=TN/n$ verifies $\mathcal E\le(15Z^{1/3}+Z)R$.
Substitution of $\mathcal L\ge W-\mathcal E$ into v2 (1) cancels $A$ in $X$ and gives v3 (2), including $2W$ and $2bR=R\log2$.

### Rational comparison and the first estimate

For each signed test $w$ the two nonzero sign sets have equal reciprocal length, so the two rational lines satisfy stability with equality for the support of that test.
Both heights vanish.
At order one and zero weights the two scalar columns contribute $C^0(w_+)+C^0(w_-)$, since each earlier request on the same column inserts one kernel generator with contact (2.5).
Subtracting $C^0(|w|)/2$ leaves $C^0(w)/2$.
The ordinary sign is $w(s)w(t)$ and the reflected sign is $-w(s)w(t)$ on this support.
This gives (3) by the assumed rational inequality, since $D_+(w)=\tfrac14\int_0^\infty\left(\int w(s)e^{-rs}\,ds\right)^2\,dr\ge0$.
Compact support bounded away from zero gives absolute integrability.
The first-slot signs serve only as local choices in (2) and require no mass balance.
They and the later full split are constant on exact classes and on finite partitions at each prime.

For the first choice, every mismatch involving the first slot is counted.
Since $s_i-s_1\ge i-1$, the omitted weight is bounded using $\sum_{j\ge2}(j-1)p^{-j}=1/(p-1)^2$.
The map $u\mapsto p^{s_1}u$ is injective on nonempty lists by uniqueness of the base frequency.
Its image has mass at most $R$, so the total omission is at most $B_*R$, with convergence by comparison to $\sum_{n\ge2}n^{-3/2}$ on the tail.
Empty and single-slot lists have no pairs, so this proves (4) in full.

The central-half test $g$ gives $E/2$ on exact contacts because $J_m=J_n/q$ there and the normalized interval coordinates agree.
This uses agreement of test positions and requires no equality of the algebraic marks.
Mismatched intervals have strictly ordered endpoints as distinct positive dilates.
Writing $L$ for their mean length and $D$ for center distance, opposite signs occupy at most $\min(D,(L/2-D)_+)$.
Splitting at $D=L/4$ bounds this by $(L-D)_+/3$, giving $2C^0(g)\ge E-2M/3$.

Integrating $1+\log s$ recovers the diagonal formula from $F(s)=s\log s$.
Subdivision into lengths $b',c'$ has kernel integral $F(b'+c')-F(b')-F(c')$, finite even at contact.
Changing the pair coefficient from $-1/2$ to $1/2$ thus costs $l\log2$ at the midpoint of a length $l$.
For $2C(g)$ the halved length and increase of at most one in the average logarithm cost at most $(1+\log2)R/2$ before this split.
If $Y$ is the positive separation of independent uniform points on distinct intervals, contraction replaces it by $(Y+\mathbb EY)/2$.
Convexity twice bounds the new mean reciprocal by $\mathbb E(1/Y)$, finite by the touching calculation.
The quarter area therefore absorbs the factor two on cross terms.
By (3) this gives $E-2M/3\le C_P(a)+(1/2+3\log2/2)R$.
In (4) the resulting cost is $(1/2+(\log2)/2+2B_*)R$, proving (5).

### Full split, deletion and uniformity

The full split $f$ takes a sign at every occupied slot and agrees on exact pairs by scaling, so $C^0(f)=E+M-2W$ for this fresh choice of $W$.
This yields (6) for the same $X$ as (4).
The midpoint cost and the positive unsigned cross bound give $C(f)\le C_P(a)+R\log2$, hence $X\ge D_+(a)$.
Both $g$ and the centrally deleted $f_\eta$ enter (3) on their own supports.
Division by $1-\eta$ takes place after applying (3) to $f_\eta$.
All three rational profiles have order one wherever present.

On exact contacts deletion multiplies the integral by $1-\eta$.
A mismatched overlap of length $H$ meeting a deletion reaches the corresponding outer endpoint, so that interval has length at most $2H/(1-\eta)$.
The union of lost pieces has length at most $4\eta H/(1-\eta)$.
Allowing either sign and normalizing therefore costs at most $H(\eta/(1-\eta)+4\eta/(1-\eta)^2)\le8\eta H$ for $\eta\le1/100$.
This verifies (7) even for a negative signed integral.

For the internal term, pairing positions at distance $x$ from the midpoint $m$ gives $\log(m^2-x^2)$, decreasing in $x$.
Deleting the middle therefore decreases the retained average logarithm.
Integrating the gap kernel twice gives $I_\eta=F(1)-2F((1+\eta)/2)+F(\eta)$ and scaling back contributes $LI_\eta/2$ to the form.
After normalization and subtraction of $C_J(1)$, the excess per unit length over $\log2+(\eta/2)\log\eta$ is at most $-\tfrac12\log(1-\eta)+\frac{\eta\log2}{1-\eta}\le\frac{(1/2+\log2)\eta}{1-\eta}\le2\eta$.
Here the discarded terms containing $\eta^2\log\eta$ and $-(1+\eta)\log(1+\eta)$ are nonpositive.

For distinct original intervals, $D\ge L+L'$ gives $K\le2LL'/D$.
In the remaining case with $T\le2$, the common length-to-center ratio is at most $2/3$, so the ratio of lengths in decreasing order is less than five.
Thus $(L+L')^2/(LL')<8$ and the touching bound $K\le(L+L')\log2$ proves (9).
Since every separation is at most $2D$, the same-sign retained area gives unsigned integral at least $(1-\eta)^2LL'/(4D)\ge(1-\eta)^2K/32$.
The signed pair term is at most $K/2$ minus this integral.
The inequality $(1-\eta)^2\ge16\eta$ absorbs normalization, proving (8) with no dependence on the number of pairs.

Equations (3), (6), (7) and (8) give (10).
With $\eta=e^{-200(1+B_*)}<1/100$, adding $30\eta$ times (5) gives coefficients at least $(68+40B_*)\eta$ for $R$ and $2\eta$ for $M$ when $1<T\le2$.
For $T\ge2$ the same addition to $X\ge R/12$ gives $10\eta$ for $M$ and at least $2\eta$ for $R$, since $(32+60x)e^{-200(1+x)}\le32e^{-200}<1/12$ for $x\ge0$.
Both estimates include $T=2$.
Dividing by $2(1+30\eta)$ gives (1) with $c=\eta/(1+30\eta)$.
If $Z\to0$, eventually $\mathcal E\le cR/2$, and $A,M\ge0$ give $\mathcal D\ge c(R+M)/2$ even for varying data with $T\downarrow1$.

### Source coverage and limits

The selected decisions for [C1031 v2](../../claims/Yin_C_G1031_v2.md#decision-simultaneous-pivots-and-components), [C1031 v1](../../claims/Yin_C_G1031_v1.md#decision-conditional-interval-comparison), [C933 v35](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) and [C345 v730](../../claims/Yin_C_G0345_v730.md#decision-simultaneous-cyclotomic-norms-reviewed) cover the stated input interfaces.
I found the source evidence adequate for these uses.
I used the cited inspections of the measure, height and reciprocity conventions and accepted the stated Fontaine ring properties without a new audit of their foundational proofs.
I checked the local value readings, the weighted order convention and the rational specialization of the printed statement.
The global proof of Ope26w through Parts II–IV remains unverified here.
The argument uses no global assertion on the algebraic powers and no second rational hypothesis involving flag weights.
The estimate gives no general positivity conclusion for large arithmetic error and no result for higher orders, shifted flags or other metrics.
It leaves the unrestricted Mahler measure problem open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1031_v3.md#origin) | I checked the singleton limit of the component bound. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1031_v3.md#statement) | I checked all data, quantifiers, the conditional bound and its small-error consequence. |
| [Finding](#finding) | [Local and rational forms](../../claims/Yin_C_G1031_v3.md#forms) | I verified (2) and (3), the signs, both kernels and their normalizations. |
| [Finding](#finding) | [First occupied slot](../../claims/Yin_C_G1031_v3.md#first) | I checked the omitted weight and its integral in (4). |
| [Finding](#finding) | [Central halves](../../claims/Yin_C_G1031_v3.md#half) | I verified the contact, contraction and subdivision estimates leading to (5). |
| [Finding](#finding) | [Full split and deletion](../../claims/Yin_C_G1031_v3.md#deletion) | I checked the local signs in (6) and the normalized contact error in (7). |
| [Finding](#finding) | [Internal and pair costs](../../claims/Yin_C_G1031_v3.md#saving) | I verified (8) and (9) through the touching endpoint and for unequal lengths. |
| [Finding](#finding) | [Combination](../../claims/Yin_C_G1031_v3.md#conclusion) | I checked (10), both width ranges and the absolute constant after rescaling. |
| [Finding](#finding) | [C1031 v2 data](../../claims/Yin_C_G1031_v2.md#data) | I checked the height, loss identity (1), zero weights and precise rational hypothesis. |
| [Finding](#finding) | [C1031 v2 estimates](../../claims/Yin_C_G1031_v2.md#statement) | I checked the admissible signs, error in (2) and diagonal lower bound in (3). |
| [Finding](#finding) | [C1031 v2 columns](../../claims/Yin_C_G1031_v2.md#columns) | I checked the common lift and the unit replacement (7) for all later slots. |
| [Finding](#finding) | [C1031 v2 pairing](../../claims/Yin_C_G1031_v2.md#pairing) | I checked the inclusion (8), removal rules and both dyadic cases. |
| [Finding](#finding) | [C1031 v2 counting](../../claims/Yin_C_G1031_v2.md#count) | I checked the same-sign count and disjoint charges in (9) and (10). |
| [Finding](#finding) | [C1031 v2 errors](../../claims/Yin_C_G1031_v2.md#errors) | I checked (11) and (12), the sign at the center, injectivity, scaling and the constants. |
| [Finding](#finding) | [C1031 v2 diagonal estimate](../../claims/Yin_C_G1031_v2.md#balance) | I checked the positive reciprocal squares and their sum in (3). |
| [Finding](#finding) | [C1031 v1 definitions](../../claims/Yin_C_G1031_v1.md#input) | I checked (1), stability and the first rational class at order one. |
| [Finding](#finding) | [C1031 v1 marks](../../claims/Yin_C_G1031_v1.md#marks) | I checked distinct orbits, the real norm obstruction and the reflection sign. |
| [Finding](#finding) | [C1031 v1 rational signs](../../claims/Yin_C_G1031_v1.md#signs) | I checked (9) for balanced coordinate indicators and the integral of squares. |
| [Finding](#finding) | [C1031 v1 subdivision](../../claims/Yin_C_G1031_v1.md#interval) | I checked the constant-cell formula and touching pieces used for step functions. |
| [Finding](#finding) | [C1031 v1 norm estimate](../../claims/Yin_C_G1031_v1.md#sum) | I checked (20) for the signed unit differences. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimality in (9), unit roots and all power degrees. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities in (17) and (18). |
| [Finding](#finding) | [C345 v730 finite places](../../claims/Yin_C_G0345_v730.md#statement) | I checked the unit specialization of (1) with the full field weights. |
| [Finding](#finding) | [C345 v730 auxiliary polynomial](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the degree, determinant bound and first cyclotomic coefficient. |
| [Finding](#finding) | [Den09 U001 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability on the circle. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derived formula with leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and the boundary-zero convention. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by the degree of the primitive minimal polynomial. |
| [Finding](#finding) | [BGH21 U001 absolute values](../literature/BGH21/Yin_U001.md#normalization) | I checked the local valuation and extension weights in the height calculation. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used for reciprocity. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded theorem inspection and its endpoint qualification. |
| [Finding](#finding) | [Ope26w edition](../literature/Ope26w/readme.md#edition) | I matched the dated edition and the printed page numbers. |
| [Finding](#finding) | [Ope26w U001 local and global data](../literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | I checked the height, Lemma 2.2 at order one, scalar contacts, stability and both printed signs of Theorem 2.1. |
| [Finding](#finding) | [Ope26w U001 scope](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the limits of the local inspection and retained the global comparison as a hypothesis. |
