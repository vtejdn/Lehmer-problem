---
author: Yin
---

# Independent review of rational returns at multiples of one exponent

## Finding

I found no mathematical gap in (1)–(8) of [C345 v1015](../../claims/Yin_C_G0345_v1015.md#statement) or in the example with quadratic total measure at the input scopes below.
The divisor classification is exact for the strict inequality in (2).
The comparison for divisors in (6) allows the original cost itself to be large.
This finding covers the intermediate claim only and makes no adoption or Task decision.

I completed this review at 2026-12-27T23:23 UTC as a delegated Codex reviewer for Sheng Yin (Yin), the human record author.
I worked in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire 10,635-byte working file `mathematics/claims/Yin_C_G0345_v1015.md` at SHA-256 `F0D8DBB8FF78C5C270B876217AE0314C3751BD75AB3B24F0BB0F953806D646BD`.
I received the fixed input, the original question and the requested checks without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories withheld.
I then compared the selected decisions, fixed findings and local source evidence at the interfaces used here.

### Records and the two classes of maps

I read the minimum in the definition of a strict record as the least positive measure through degree $d$, as in C933 v35 (9) and C345 v1010 (1).
The constant polynomial $1$ already has measure zero.
For measure at most $\log 2$, the root formula bounds the coefficient of $Z^{k-i}$ in absolute value by $2\binom{k}{i}$ in degree $k$.
Finiteness in bounded degree therefore gives $d\to\infty$ as $\mu\to0$.
Removing a zero root or taking a positive measure factor of a proper factorization would contradict the strict decrease.
The nonzero constant coefficient has modulus at most $e^\mu<2$, and the irreducible monic polynomial is reciprocal by Smy71 at $e^\mu<\theta_0$, where $\theta_0>1$ solves $\theta_0^3-\theta_0-1=0$.
Positive measure excludes torsion and inverse pairing gives even $d$.

For $K=\mathbb Q(\alpha)$, $E=\mathbb Q(\alpha^s)$ and $\gamma=\mathrm N_{K/E}\alpha$, all extensions of an embedding of $E$ give the same modulus on $\alpha$.
Hence for each embedding $\tau$ of $E$ we have $\sum_{\sigma|_E=\tau}\log^+|\sigma\alpha|=\log^+|\tau\gamma|$.
Thus $\mu=[E:\mathbb Q(\gamma)]m(P_\gamma)$ for the minimal polynomial of this unit.
If $E$ were proper, $\gamma$ would give a positive measure at most $\mu$ in smaller degree.
This proves degree preservation for every positive $s$, including all dilations chosen from the record.
Consequently $P_s$ has the $d$ distinct powered conjugates, $m(P_s)=s\mu$ and $h(\alpha^s)=s\mu/d$.

Put $x_s=\alpha^s$ and $y=\alpha^j$.
A reduced pair has no common zero, so a pole at $x_s$ would leave the nonzero term $U(x_s)^d$ in the full pullback.
Dividing by the positive content preserves its zeros.
Thus $P_s\mid T_R$ is equivalent to a defined value conjugate to $y$, using monic division for the converse.
Distinct conjugates of $\alpha$ have nontorsion quotient by degree preservation.
The image result of C345 v1005 used in v1010 therefore restricts these values to $y$ and $y^{-1}$ uniformly.
For the latter value, exchanging the two polynomials gives a defined return to $y$ since $y\ne0$.
Reciprocity gives $U^dP_j(V/U)=V^dP_j(U/V)$.
The exchange therefore preserves the full pullback, its content, the cost and the map degree.
All comparisons of maps in (1), (2) and (7) use the specified value $y$.

### Equality as rational functions and all multiples

Evaluation at $x_s$ is injective through degree $d-1$ over $\mathbb Q$.
The spans of $1,x_s,\ldots,x_s^{d/2}$ and their products with $y$ each have dimension $d/2+1$ in $K$.
Their nonzero intersection supplies $U(x_s)=yV(x_s)\ne0$, and cancellation preserves the defined value.
Since $y$ has degree $d>1$, the attained minimum lies in $[1,d/2]$.
For any two maps defined at a common input of degree $d$ with the same value, the cross difference vanishes there.
Its degree is at most the sum of the map degrees, so a sum below $d$ forces equality in $\mathbb Q(Z)$.
This gives uniqueness when $2n<d$.

Substitution of $Z^h$ in a polynomial Bézout identity preserves coprimality for every positive integer $h$, so the map degree is multiplied by $h$.
At $x_q$ the denominator of $R_{m_0q}(Z^{m_0})$ evaluates to the original nonzero denominator value at $x_{m_0q}$.
Minimality gives (7) for every $m_0$, including when $n=d/2$, which makes the set in (2) empty in that case.

For $n<d/2$ the union of the supports contains $n>0$, so $A$ is positive and divides $n$ even if one polynomial is constant.
Reduced pairs representing the same map differ by a common scalar.
A reduced pair in the variable $Z^h$ therefore has both supports in $h\mathbb Z$ after substitution, and conversely divisibility of the exponents gives such a pair by division.
Any common nonconstant factor after division would give a common factor before division.
For $m_0\mid A$ the resulting map has degree $n/m_0$ and its denominator at $x_{m_0q}$ equals $V(x_q)\ne0$.
Equation (7) gives minimality, and twice this degree is below $d$, proving uniqueness and the asserted identity of functions.

For $m_0\nmid A$ put $g=\gcd(m_0,A)$ and write $R_q(Z)=F(Z^g)$.
At $x_{qg}$ the denominators of $F(Z)$ and $R_{m_0q}(Z^{m_0/g})$ are nonzero by the evaluations at $x_q$ and $x_{m_0q}$ respectively.
Both values equal $y$.
A functional identity would put $R_q$ in $\mathbb Q(Z^{m_0})$ by substitution of $Z^g$, forcing $m_0\mid A$.
The nonzero cross difference thus has degree at least $d$ and at most $n/g+(m_0/g)n_{m_0q}$.
This gives the second line of (1), with $gd-n>d/2$.
Together with the divisor equality this proves both directions of (2) for the full range of multiples.

### Doubling, row independence and the original length

For $n\ge d/3$ the choice $r=1$ includes both endpoints $n=d/3$ and $n=d/2$ whenever integral.
Otherwise take the largest power of two $g$ dividing $A$.
Then $r=2g\le2A\le2n<d$, $\gcd(r,A)=g$ and $r\nmid A$.
Equation (1) gives $n_{rq}\ge d/2-n/r>d/3$ since $r\ge2$.
This proves (3), including odd $A$.
For $t=\lceil d/3\rceil-1$ a dependence in (5) would give $B(x_{rq})=yD(x_{rq})$ with both degrees at most $t<d/3$.
If either value vanishes, injectivity forces both polynomials to be zero.
Otherwise $B/D$ contradicts (3).
Thus all $2(t+1)$ entries are jointly independent over $\mathbb Q$ at the selected dilation for each pair $q,j$.

C948 v5 (1) uses the least sum of absolute integer coefficients on distinct integer exponents of the original $\alpha$, allowing a separate root of unity at each exponent.
Its bound $L_*\le\log\log d_a+o(1)$ follows from the binary collision in C345 v1009 at an ordinary degree $\ll D(\log D)^4$, where $D$ is the minimum power degree over the abelian closure.
Multiplying the exponents by the compression power preserves distinctness and the coefficient length.
The bound $\lambda_*\ll D(\log D)^5$ then gives the upper comparison since $D\to\infty$ and $D\le d_a$.
C948 v5 also gives $L_*\to\infty$.

The lower estimate for the return degree in C948 v5 is uniform in $a,b$ with $1\le b<a$.
For a defined return to a conjugate of $\alpha^b$ at $\alpha^a$, write $d_i=\deg P_i$ and $T=\operatorname{pp}(V^{d_b}P_b(U/V))$ as in C948 v5.
For the joint height $\mathcal H(R)=\int\log\max(|U|,|V|)\,d\nu$ with probability arclength $\nu$, C345 v1009 (1) gives $L_*\ll m(T/P_a)/d_b\le\mathcal H(R)+\log 2$.
Thus $\mathcal H(R)\gg L_*$ for sufficiently small $\mu$.
For $1\le u=\deg R\le d_a/8$, the choice $l=\lfloor d_a/(4u)\rfloor\ge d_a/(8u)$ gives $2lu\le d_a/2$.
C904 v279 (4) applies to the jointly primitive coprime pair over $\mathbb Q$ with the first $d_a$ powers independent.
The finite coefficient term vanishes, the output height is $b h(\alpha)<a h(\alpha)$, and the inequality gives $\mathcal H(R)\ll u(a h(\alpha)+\log(2d_a)/d_a)$.
For $u>d_a/8$ the logarithmic term alone suffices.
This argument needs no lower threshold on $a\mu$.

When $A$ exists, apply that result with $a=Aq$, $b=j$, $d_a=d$ and $u=n_{Aq}=n/A$.
The minimizing map is defined there and $y$ is among the permitted images.
The smallness hypothesis concerns $\mu=m(P_1)$, and the length continues to refer to $\alpha$.
With $c_1$ as in C948 v5 (1), the substitution in (8) gives
$$
  2c_1L_*\le\frac nA\left(\frac{Aq\mu}{d}+\frac{\log(2d)}d\right)
  =\frac nd\left(q\mu+\frac{\log(2d)}A\right)
  \le\frac12\left(q\mu+\frac{\log(2d)}A\right).
$$
Hence $q\mu\le c_1 L_*$ gives $3c_1 L_*\le\log(2d)/A$, including equality at the threshold.
This proves (4) for $r=2g\le2A$.
For $r=1$ the same conclusion follows from $0<L_*=o(\log(2d))$ even when $A$ is undefined.

### Cost thresholds and one multiple for every return

Take a common cutoff for $\mu$ in the input results and $C_0=2C_A$ from C345 v1010.
If $q\mu\ge C_0\log(2d)$, then every $s=m_0q$ meets the same inclusive threshold with $j<s$.
In v1010 the threshold absorbs the error $C_A\log(2d)/d$ into half of $s\mu/d$.
Its (4) compares $1+b_s^*$ with $1+n_s s\mu/d$ using absolute constants.
The infimum uses the primitive pullback with one copy of $P_s$ removed, retaining every additional copy.
It may use a different rational function at each $s$ and need not be attained.

For divisors of $A$ the product $n_s s$ equals $nq$, giving the first line of (6) by comparison at $s$ and $q$.
For nondivisors, $m_0 n_s\ge gd-n\ge gd/2$ gives $n_s s\mu/d\ge gq\mu/2$.
For $n=d/2$, (7) gives $n_s s\mu/d\ge q\mu/2$ at every multiple.
Both lower bounds are at least $q\mu/2$, which tends uniformly to infinity since $q\mu\ge C_0\log(2d)$.
Subtracting one thus preserves a uniform positive lower constant in both cases.
These are exactly the remaining bounds in (6).

For $H=\lceil4\log(2d)\rceil$ and each prime $p$, the contribution of $p^k$ to the factorial difference for $\binom Ht$ is zero or one and vanishes for $p^k>H$.
Thus every coefficient divides $\operatorname{lcm}(1,\ldots,H)$, which is at least their average $2^H/(H+1)$.
This exceeds $d$ eventually since $4\log 2>1$.
If $n<d/2$, divisibility of $A$ by every integer through $H$ would contradict $A\le n$.
Select any $m_0\le H$ that fails to divide $A$ and use the nondivisor estimate.
For $n=d/2$ select $m_0=1$.
At $j=1$ and $q=\lceil d/\mu\rceil$ we have $q\mu\ge d$, so the threshold holds eventually.
The same $s=m_0q=O(q\log(2d))$ then works for every return, since $m(T_R/P_s)\ge d b_s^*\gg d q\mu\ge d^2$.

### Input evidence and limits

The selected proved decisions of C345 v1010 and C948 v5 cover the comparisons used above.
Their mathematical texts before the appended assessments match the reviewed byte counts and SHA-256 digests in R2382 and R2418 respectively.
For C345 v1009 I reproduced the R2373 digest in memory by restoring the recorded line break and twelve spaces before the relation sum.
The line join preserves the admissible coefficient lists.
The composition inequality in v1010 concerns exponents differing by $j$, and C345 v1014 concerns simultaneous constraints on a single map.
Both serve as comparisons only.

I found the local source evidence sufficient for the uses here.
Den09 v1 §1, pp. 1–2 supplies the probability integral, and Smy08 v2, pp. 322–323 supplies the root formula with leading coefficient and the division by degree for absolute height.
Equation (8) uses $h(\alpha)=\mu/d$, consistent with the normalization warning in Den09 U001.
Smy71, p. 169 supplies the strict reciprocal threshold.
The inherited Ope26u Jacobian evidence covers its statement and applicability, with the reported challenge comparison concerning the final higher abc theorem.
For the two Ser26 Witt steps I retain the reported external kernel checks and the assumed correspondence between the pinned source and the solution export.
The reference traversal in J218 supplies no type check.
I used the earlier results within their recorded scopes and did not reopen external originals, reprove the full antecedent chain or perform formal verification.
The argument supplies neither a low cost construction nor the existence of modular tests on arbitrary shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v1015 context](../../claims/Yin_C_G0345_v1015.md#origin) | I checked the distinction between changing the map and changing the input. |
| [Finding](#finding) | [C345 v1015 statement](../../claims/Yin_C_G0345_v1015.md#statement) | I checked the strict record hypothesis, all positive multiples, the endpoints and the quantifiers in (1)–(5). |
| [Finding](#finding) | [Cost statement](../../claims/Yin_C_G0345_v1015.md#cost) | I checked (6), the infimum over conjugate images, the small multiple and the quadratic example. |
| [Finding](#finding) | [Comparison of maps](../../claims/Yin_C_G0345_v1015.md#identity) | I checked defined values, reduction, degrees under substitution, uniqueness, (7) and both directions of (2). |
| [Finding](#finding) | [Doubling](../../claims/Yin_C_G0345_v1015.md#dyadic) | I checked the power of two, joint independence, the original length in (8) and the threshold in (4). |
| [Finding](#finding) | [Cost proof](../../claims/Yin_C_G0345_v1015.md#scale) | I checked both normalizations, uniform absorption, prime valuations and the bound for every return. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v1015.md#limits) | I checked the separate choices of maps and the remaining construction and detection questions. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral, natural logarithm, leading coefficient and multiplicities. |
| [Finding](#finding) | [Den09 U001 height warning](../literature/Den09/Yin_U001.md#finding-p2-the-normalized-weil-height-needs-division-by-degree) | I checked the distinction between total measure and absolute height in (8). |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by the minimal polynomial degree and the height of each power. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the monic irreducible input, excluded roots and strict multiplicative threshold. |
| [Finding](#finding) | [C345 v1010 statement](../../claims/Yin_C_G0345_v1010.md#statement) | I checked the two extrema, the uniform constants and the threshold in (4). |
| [Finding](#finding) | [C345 v1010 images](../../claims/Yin_C_G0345_v1010.md#images) | I checked the common field, the two image possibilities, inversion and the minimum for a specified image. |
| [Finding](#finding) | [C345 v1010 extrema](../../claims/Yin_C_G0345_v1010.md#minimum) | I checked the absorption of the logarithmic error, the degree truncation and the two upper bound ranges. |
| [Finding](#finding) | [C345 v1010 scope](../../claims/Yin_C_G0345_v1010.md#limits) | I checked the single deletion, unrestricted map degree and inherited evidence limits. |
| [Finding](#finding) | [C345 v1010 comparison](../../claims/Yin_C_G0345_v1010.md#composition) | I checked the exponent pair and the product inequality cited for context. |
| [Finding](#finding) | [C345 v1010 decision](../../claims/Yin_C_G0345_v1010.md#decision-degree-and-cost-of-returns) | I checked the selection of (4) and its reviewed interfaces. |
| [Finding](#finding) | [C948 v5 statement](../../claims/Yin_C_G0948_v5.md#statement) | I checked the allowed phases, distinct exponents and uniform bound (1) for conjugate targets. |
| [Finding](#finding) | [C948 v5 degree estimate](../../claims/Yin_C_G0948_v5.md#degree) | I checked the actual power degree, both degree ranges, length upper bound and the substitution in (8). |
| [Finding](#finding) | [C948 v5 scope](../../claims/Yin_C_G0948_v5.md#limits) | I checked the inherited cost qualifications and the absence of a detection assertion. |
| [Finding](#finding) | [C948 v5 decision](../../claims/Yin_C_G0948_v5.md#decision-two-growing-rows) | I checked adoption of (1) with R2418 and the limits on modular conclusions. |
| [Finding](#finding) | [C345 v1014 comparison](../../claims/Yin_C_G0345_v1014.md#statement) | I checked the requirement of one map across the inputs for the comparison only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the least positive value, strict drop, irreducibility and relative norm for every positive power. |
| [Finding](#finding) | [C345 v919 pullback](../../claims/Yin_C_G0345_v919.md#pullback) | I checked joint primitivity, positive content and the zero set of the full pullback. |
| [Finding](#finding) | [C345 v1005 statement](../../claims/Yin_C_G0345_v1005.md#statement) | I checked uniformity in the exponents and the condition for trivial phase. |
| [Finding](#finding) | [C345 v1005 images](../../claims/Yin_C_G0345_v1005.md#labels) | I checked the singleton torsion classes and the two possible images under power preservation. |
| [Finding](#finding) | [C345 v1009 cost](../../claims/Yin_C_G0345_v1009.md#statement) | I checked both bounds in (1) for the primitive quotient at the actual degrees. |
| [Finding](#finding) | [C345 v1009 relative charge](../../claims/Yin_C_G0345_v1009.md#relative) | I checked the uniform relative bound used before threshold absorption in v1010. |
| [Finding](#finding) | [C345 v1009 length](../../claims/Yin_C_G0345_v1009.md#length) | I checked the binary count, distinct dilated exponents and the double logarithm comparison. |
| [Finding](#finding) | [C345 v1009 upper bound](../../claims/Yin_C_G0345_v1009.md#inverse) | I checked subtraction of the selected measure in the bound by the joint height. |
| [Finding](#finding) | [C345 v1009 scope](../../claims/Yin_C_G0345_v1009.md#limits) | I checked the single factor restriction and the inherited source evidence. |
| [Finding](#finding) | [C345 v1009 decision](../../claims/Yin_C_G0345_v1009.md#decision-uniform-cost-outside-one-power) | I checked the selected scope and the recorded line join against R2373. |
| [Finding](#finding) | [C904 v279 height](../../claims/Yin_C_G0904_v279.md#statement) | I checked inequality (4) for a coprime pair and the input and output heights. |
| [Finding](#finding) | [C904 v279 specialization](../../claims/Yin_C_G0904_v279.md#one) | I checked the independent power basis and both coefficients in the one variable bound. |
| [Finding](#finding) | [R2382](Yin_R_G2382_v1.md#finding) | I matched the reviewed text and checked coverage of the images, degree minimum and cost threshold. |
| [Finding](#finding) | [R2418](Yin_R_G2418_v1.md#finding) | I matched the reviewed text and checked coverage of the length and degree estimates for varying powers. |
| [Finding](#finding) | [R2373](Yin_R_G2373_v1.md#finding) | I checked coverage of the relative charge, binary collision and evidence limits. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the scope of the Jacobian input and of the external challenge comparison. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the limits of the reported kernel evidence and the source correspondence assumption. |
