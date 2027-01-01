---
author: Yin
---

# Independent review of the uniform difference for narrow power intervals

## Finding

At 2027-01-01T15:52 UTC I found no mathematical gap in the full conditional proof of [C1031 v3](../../claims/Yin_C_G1031_v3.md#statement).
With the stated rational comparison, the proof gives $\mathcal D+\mathcal E\ge A+c(R+M)$ with $c=\eta/(1+30\eta)$ uniformly over the stated data on the record tail.
The conclusion concerns order one, zero finite weights and the identity metric.
The rational comparison remains a hypothesis, and this finding gives no Task verdict.

I reviewed the entire working file `mathematics/claims/Yin_C_G1031_v3.md` at SHA-256 `50DA11095E35BC9D29CDBEE816A55008F292A881E3922172DE04B78BFBE8D038` for Sheng Yin as a separate Codex agent in a fresh context.
I had no role in developing or repairing the proof.
I formed my first findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the relevant fixed decisions, review evidence and source passages with the uses below.
I received no proof dialogue or author defense.

### Records, heights and signs

The Haar probability mean uses natural logarithms.
After removing zeros at the origin, the centered Jensen formula adds the interior corrections to the logarithm of the constant term.
Boundary logarithms are integrable, so this gives the leading coefficient term and every root contribution with multiplicity.
Bounded degree and measure at most $\log 2$ give finitely many integer polynomials by the coefficient bounds.
A strict decrease below $\log 2$ forces full degree, unit extreme coefficients and irreducibility by removal of zero roots and additivity on factors.
Thus the positive shrinking records give nontorsion units with $h=\mu/d$ and $d\to\infty$.
The stated reciprocity on this tail also meets Smyth's strict threshold since $\exp\mu\to1$.

For $K=\mathbb Q(\alpha)$ and $F=\mathbb Q(\alpha^n)$, extensions of each embedding of $F$ give a common modulus on $\alpha$.
Taking the product in each fiber yields $\mu=[F:\mathbb Q(\gamma)]m(\gamma)$ for $\gamma=N_{K/F}\alpha$.
A proper subfield would give a lower degree competitor of positive total measure at most $\mu$, contradicting strict decrease even at equality.
Inversion and either scalar sign preserve the generated field, and the heights $nh$ separate the orbits for distinct labels.
Every line receives at most $R/d$.

If every complex conjugation fixed a mark, $K$ would be totally real.
For real conjugates with $t_i=\log|\alpha_i|$, the mean of $|t_i|$ is $2h$.
Applying the arithmetic and geometric mean inequality to $|\alpha_i^2-1|\le 2|t_i|e^{2|t_i|}$ bounds the normalized log norm by $\log(4h)+4h<0$ eventually, impossible for a nonzero algebraic integer.
Thus reflection has positive sign throughout the power data, including each diagonal block.
The unit product and $1+|x|^2\ge2|x|$ give the Euclidean height floor $b$ after averaging.
These tail conditions hold simultaneously for all choices of powers and signs.

### The two uses of local signs

At $z=p^{s_i}u$ one has $dR(z)=p^{-s_i}dR(u)$, so each earlier slot gives exactly $t_i$ against $dR(u)$.
Writing $q=p^{s_i-s_j}$ gives an exact pair precisely when $n_i=qn_j$.
For each fixed profile only finitely many prime powers contribute, and both choices of slot signs are constant on finite partitions and independent of the place over $p$.
The first choice is constant on every exact class by construction.
For the full midpoint split the normalized reciprocal coordinates coincide on every exact pair.
The balanced rational comparisons allow zero pieces, and neither slot sign choice uses zeros.

I checked the local estimate of v2 at these hypotheses.
The strict geometric bound $\sum_{l>i}t_l<t_i$ holds even at two for a finite list.
It gives divisibility in the tilt and hence one unit in the congruence replacing $\xi_{s_i}$ by $p$ on all remaining evaluations.
The simultaneous inclusion in v2 (8) preserves the later tuple when the current test vanishes.
For opposite lifts at two with equal normalized signed exponent, $L_1(C)=L_1(-C)$ permits the center change, and for $k\ge2$ the cancellation recovers $2^ke_1$ using $2v_C$.
Other removals propagate the difference factor using $v_X-v_C=-(X-C)e_1$.
Pending slots share an auxiliary sign, and an equal-sign removal saves at least $t_i$, paying for every possible later excess of that pair once.

The later difference uses the center's scalar sign and the removed slot's normalized exponent.
Equal exponents in a retained difference give twice a unit at an odd prime.
Otherwise the signed quotient is a nontorsion unit of height at most $(T+1)qnh$ for the lower label $n$ and the ratio $q$ to the evaluating slot.
In C345 v730 the order-one coefficient is one and all remaining finite deficits are nonnegative.
The determinant bound $\ell^{\ell/2}$ and degree $\ell(\ell^2-1)/6$ give $(\ell/2)\log\ell+\ell(\ell^2-1)h(y)/6$ for a signed unit quotient $y$ before division by $\ell(\ell-1)/2$.
This gives exactly the two terms defining $\omega$.
For a fixed evaluating slot each removed lower slot is charged at most once, and $z,q$ determine both slots, giving mass at most $R'_n/q$ even for repeated labels.
The choices $\ell=1+\lceil x^{-2/3}\rceil$ for $0<x\le1$ and $\ell=2$ for $x>1$ give $\omega(x)\le5x^{1/3}+x$.
Summation with weight $1/q$ uses $\sum_{q\le Y}q^{-2/3}\le3Y^{1/3}$ at $Y=TN/n$ and gives $(15Z^{1/3}+Z)R$.
Thus both choices use the same error.
Substitution of $\mathcal L\ge W-\mathcal E$ and $2b=\log2$ gives (2) with the full $+2W$.

### Rational comparison and subdivision

I checked the 14 December 2026 Ope26w preprint on pages 7–11.
Lemma 2.2 permits increasing slot order for the weighted sum.
At zero shift the coordinate columns are independent, and each earlier kernel factor contributes $p^{-\max(s_i,s_j)}\log p$ by (2.5) for distinct slots $s_i,s_j$.
The two scalar sums for the positive and negative supports less $C^0(|f|)/2$ therefore give $C^0(f)/2$.
Each of $g,f,f_\eta$ balances the lines exactly in reciprocal length, with order one wherever present and height zero.
Equality in stability is allowed.
For signs $\sigma,\sigma'$ the difference sign is $\sigma\sigma'$ and reflection has sign $-\sigma\sigma'$.
The assumed rational inequality gives (3) since $D_+(f)$ is one quarter of the integral of the squared Laplace transform, absolutely justified on compact support away from zero.
No weighted rational test or global comparison on the powers enters.

For $J=[l,h']$ of length $L$, integrating $1+\log s-\log L$ gives $h'\log h'-l\log l-L\log L$.
Splitting into lengths $b_1,b_2$ increases twice the diagonal form by $K=L\log L-\sum_i b_i\log b_i$.
This equals the kernel integral across the touching pieces by integration of $1/(x+y)$.
The unordered pair contributes $-K/2$ for equal signs and $+K/2$ for opposite signs, so the net midpoint cost in the latter case is $L\log2$.
For different original labels the power form already has the positive coefficient $1/2$.

### The first slot and central halves

A mismatched pair involving the first slot is counted in $W$.
All pairs omitting the first slot have total weight bounded by $p^{-s_1}\log p$ times $\sum_{j\ge2}(j-1)p^{-j}=1/(p-1)^2$.
The unique base representation bounds the integral of $p^{-s_1}$ on nonempty lists by $R$.
The convergent prime sum gives (4), including the factor two on $B_*$.

In reciprocal coordinates the product is $g(s)g(qs)$ on $J_m\cap(J_n/q)$ against $ds$, with the scale already in the second interval.
Exact pairs retain half their length.
Distinct positive dilates have ordered endpoints, also after central contraction.
With $L$ the half sum of lengths, opposite retained signs require a point between centers in the contracted overlap.
The bounds $D$ for $D\le L/4$ and $(L/2-D)_+$ otherwise give at most $(L-D)_+/3$, including zero overlap.
This proves $E/2-M/3\le C^0(g)$.

The log average on a central half rises by at most one by comparison with the average from zero to the right endpoint.
Including the shorter length and midpoint cost gives $(1/2+3\log2/2)R$ in $2C(g)$ above the original diagonal sum.
For a positive random distance $Y$ between independent uniform points in ordered disjoint intervals, contraction replaces $Y$ by $(Y+\mathbb E Y)/2$.
Convexity and Jensen bound its mean reciprocal by $\mathbb E(1/Y)$, finite even at contact.
The area factor is $1/4$, so doubling the contracted cross terms still fits the original bound.
In (4) the resulting coefficient of $M$ is $1-2/3$, and the other cost is at most $(1+2B_*)R$ as in (5).

### Removing the central interval

For the full split, $C^0(f)=E+M-2W$ gives (6) exactly.
The midpoint cost and (3) yield $X\ge D_+(a)$.
On each reciprocal square the mean of $s+t$ is the sum of the endpoints, giving $D_+(a)\ge R(T-1)/(4(T+1))$ by convexity and positivity of the other blocks.
This gives $R/12$ for $T\ge2$.

For $1<T\le2$, write $r=1-\eta$.
On exact pairs the two deletions coincide after scaling, so division by $r$ restores the full integral.
A mismatched overlap of length $H$ meeting a deleted middle reaches an endpoint of that interval, so $H\ge rL/2$ where $L$ is the length of that interval.
Each deletion therefore costs at most $2\eta H/r$.
Even for a signed integral the change after division is at most $(\eta/r+4\eta/r^2)H\le8\eta H$, giving (7).

The symmetric sum of logarithms at distance $x$ from midpoint $m$ is $\log(m^2-x^2)$, decreasing with $x$.
Deleting the middle therefore cannot raise the average on the retained pieces.
For the opposite retained pieces the positive kernel integral divided by $L$ is $F(1)-2F((1+\eta)/2)+F(\eta)$ with $F(t)=t\log t$, exactly $I_\eta$.
The normalized excess per length is bounded by $(\log2-\log r+I_\eta/r)/2$.
Since $\eta\log\eta/r\le\eta\log\eta$, the excess over $\log2+(\eta/2)\log\eta$ is at most $\eta(1/2+\log2)/r\le2\eta$.

For a pair of different original intervals with $D\ge L+L'$, the kernel bound $2/D$ gives $K\le2LL'/D$.
In the remaining range the common ratio of length to center is at most $2/3$, so the larger center and length are each less than five times the smaller.
Thus $(L+L')^2/(LL')<8$ and the touching bound $K\le(L+L')\log2$ proves (9).
The distance is at most $2D$ everywhere.
The same-sign retained area $r^2LL'/2$ consequently carries kernel integral at least $r^2K/32$.
Its sign changes the upper bound for twice the cross term by twice this integral, and deleted points contribute zero.
Since $r^2\ge16\eta$, the result is at most $rK$ before normalization.
This proves (8) even at touching endpoints.

### Uniformity and source limits

Combining (6)–(8) and (3) leaves the gain $(\eta/2)\log(1/\eta)-2\eta$ per unit of $R$ and the loss $8\eta M$ in (10).
For $\eta=\exp(-200(1+B_*))$, adding $30\eta$ times (5) gives coefficients at least $(68+40B_*)\eta$ on $R$ and $2\eta$ on $M$.
For $T\ge2$ the corresponding coefficients are at least $1/12-30\eta(1+2B_*)$ and $10\eta$.
The first exceeds $2\eta$ since $(32+60x)e^{-200(1+x)}$ decreases for $x\ge0$ from a value below $1/12$.
Division by $2(1+30\eta)$ gives the stated $c$.
No estimate requires bounded $M/R$, multiple components or separation of $T$ from one.
If $Z\to0$, eventually $\mathcal E\le cR/2$, which proves the asserted lower bound for $\mathcal D$ even as $R$ varies.
Large error can prevent that inference.

The cited source evidence is adequate at this conditional scope.
The bodies of C1031 v1, C1031 v2 and C933 v35 ending with one newline before their assessment histories match the digests in their selected reviews.
I checked the relevant decisions and findings at the record, sign, pivot and finite norm steps.
I used the existing source inspections for the Mahler and height conventions, Jensen's formula and the reciprocity threshold.
I accepted the stated Fontaine ring properties and checked the value reading, weighted order independence and scalar calculation against the printed preprint.
I did not re-audit the foundational source proofs or the global proof in Parts II through IV.
The argument supplies no unrestricted lower bound on total Mahler measure and no construction of shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1031 v3 context](../../claims/Yin_C_G1031_v3.md#origin) | I checked the loss of uniformity in the earlier component estimate. |
| [Finding](#finding) | [C1031 v3 statement](../../claims/Yin_C_G1031_v3.md#statement) | I checked the record tail, all interval and sign choices, the rational hypothesis and both conclusions. |
| [Finding](#finding) | [Local and rational forms](../../claims/Yin_C_G1031_v3.md#forms) | I checked (2) and (3), the height subtraction, both kernels and their coefficients. |
| [Finding](#finding) | [First occupied slot](../../claims/Yin_C_G1031_v3.md#first) | I checked the compatible class signs, geometric remainder and integral in (4). |
| [Finding](#finding) | [Central halves](../../claims/Yin_C_G1031_v3.md#half) | I checked the scaled overlaps, contractions and cost yielding (5). |
| [Finding](#finding) | [Full split and deletion](../../claims/Yin_C_G1031_v3.md#deletion) | I checked the exact signs in (6) and the normalized contact estimate (7). |
| [Finding](#finding) | [Internal and pair costs](../../claims/Yin_C_G1031_v3.md#saving) | I checked (8) and (9) for all allowed widths and separations including contact. |
| [Finding](#finding) | [Combination](../../claims/Yin_C_G1031_v3.md#conclusion) | I checked (10), both ranges of widths, the constant and the error limit. |
| [Finding](#finding) | [C1031 v2 data](../../claims/Yin_C_G1031_v2.md#data) | I checked the difference in (1), the place weights and the single rational class. |
| [Finding](#finding) | [C1031 v2 estimate](../../claims/Yin_C_G1031_v2.md#statement) | I checked the sign quantifiers, both bounds in (2) and the diagonal bound in (3). |
| [Finding](#finding) | [C1031 v2 columns](../../claims/Yin_C_G1031_v2.md#columns) | I checked the signed lifts and the simultaneous unit substitution in (5)–(7). |
| [Finding](#finding) | [C1031 v2 pairing](../../claims/Yin_C_G1031_v2.md#pairing) | I checked the kernel inclusion in (8) and its transitions, including opposite dyadic signs. |
| [Finding](#finding) | [C1031 v2 count](../../claims/Yin_C_G1031_v2.md#count) | I checked the weighted comparison with same-sign contacts in (9)–(10). |
| [Finding](#finding) | [C1031 v2 errors](../../claims/Yin_C_G1031_v2.md#errors) | I checked the sign, exponent, multiplicity and integrated bound in (11)–(12) and (2). |
| [Finding](#finding) | [C1031 v2 diagonal](../../claims/Yin_C_G1031_v2.md#balance) | I checked the subdivision cost and reciprocal square estimate used for wide intervals. |
| [Finding](#finding) | [C1031 v1 definitions](../../claims/Yin_C_G1031_v1.md#input) | I checked (1), the sign conventions and the first rational hypothesis. |
| [Finding](#finding) | [C1031 v1 contacts](../../claims/Yin_C_G1031_v1.md#statement) | I compared the mismatch sum with its order-one specialization. |
| [Finding](#finding) | [C1031 v1 marks](../../claims/Yin_C_G1031_v1.md#marks) | I checked the orbit sizes, heights and positive reflection sign on every block. |
| [Finding](#finding) | [C1031 v1 rational signs](../../claims/Yin_C_G1031_v1.md#signs) | I checked (9) for balanced signed indicators, including supports with gaps. |
| [Finding](#finding) | [C1031 v1 subdivision](../../claims/Yin_C_G1031_v1.md#interval) | I checked the constant-cell identity and the integrability of adjacent pairs. |
| [Finding](#finding) | [C1031 v1 norm bound](../../claims/Yin_C_G1031_v1.md#sum) | I checked (20) for the signed unit quotients in the local error. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, the unit property and full degree under every power. |
| [Finding](#finding) | [C345 v730 finite places](../../claims/Yin_C_G0345_v730.md#statement) | I checked the normalized first cyclotomic factor in (1) at a nontorsion unit. |
| [Finding](#finding) | [C345 v730 auxiliary polynomial](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the determinant bound, degree and product formula giving (1). |
| [Finding](#finding) | [Den09 U001 circle mean](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in the first preprint version. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, zero roots and multiplicities. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of boundary zeros. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division of the primitive minimal polynomial measure by its degree. |
| [Finding](#finding) | [BGH21 U001 places](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute height and the scaling of finite valuations. |
| [Finding](#finding) | [Smy71 U001 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on the shrinking record tail. |
| [Finding](#finding) | [Ope26w edition](../literature/Ope26w/readme.md#edition) | I matched the public preprint of 14 December 2026 to the cited pages. |
| [Finding](#finding) | [Ope26w U001 data](../literature/Ope26w/Yin_U001.md#layers-and-theorem-2-1) | I checked the local definitions, half-mass condition and the signs in Theorem 2.1. |
| [Finding](#finding) | [Ope26w U001 scope](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the coverage of Lemma 2.2 and the limit on the global proof. |
| [Finding](#finding) | [Ope26w page 7](../../literature/pdf/Ope26w.pdf#page=7) | I checked the height, place normalization and equality in stability. |
| [Finding](#finding) | [Ope26w page 8](../../literature/pdf/Ope26w.pdf#page=8) | I checked the lattice, value quotient and subtraction in (2.1)–(2.2). |
| [Finding](#finding) | [Ope26w page 9](../../literature/pdf/Ope26w.pdf#page=9) | I checked the printed coefficients and signs in (2.3)–(2.4), Theorem 2.1 and subdivision. |
| [Finding](#finding) | [Ope26w page 10](../../literature/pdf/Ope26w.pdf#page=10) | I checked the unit criterion, (2.5) and the pivot elimination in Lemma 2.2. |
| [Finding](#finding) | [Ope26w page 11](../../literature/pdf/Ope26w.pdf#page=11) | I checked the adjacent interchange and the integrated scalar sum. |
| [Finding](#finding) | [R3352 v1](Yin_R_G3352_v1.md#finding) | I compared the v2 simultaneous pivot and integrated error coverage. |
| [Finding](#finding) | [R3356 v1](Yin_R_G3356_v1.md#finding) | I compared the v2 sign conditions, norm charges and diagonal estimate. |
| [Finding](#finding) | [R3346 v1](Yin_R_G3346_v1.md#finding) | I compared the v1 rational signs and record hypotheses. |
| [Finding](#finding) | [R3347 v1](Yin_R_G3347_v1.md#finding) | I compared the v1 subdivision and power mark coverage. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the coverage of the v35 degree descent. |
| [Finding](#finding) | [R0562 v870](Yin_R_G0562_v870.md#finding) | I checked the coverage of the complete finite norm bound. |
