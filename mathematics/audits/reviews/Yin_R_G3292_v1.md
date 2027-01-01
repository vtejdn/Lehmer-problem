---
author: Yin
---

# Independent review of cancellation and the exact error in C1025 v9

## Finding

At 2027-01-01T11:36 UTC I found **no mathematical gap** in (2), (4) or (5) or in the stated qualifications of [C1025 v9](../../claims/Yin_C_G1025_v9.md#statement).
I reviewed the entire working file with SHA-256 `3A424CE77C30BB1E25CD36647DAD0877D371E5D1F761AE83CB11E5B3EE8DF4C0`.
The hash covers the candidate alone.
For the coefficients in $t$, each fixed error below $A$ forces both costs to diverge under the stated proportion and length assumptions, and error $A$ permits a fixed integer choice.
The measure $m(P)=\log\alpha$ stays positive and fixed.
This intermediate review makes no Task determination.

Sheng Yin is the record author under the key Yin.
I worked as a separate Codex reviewer in a fresh context with no role in developing the proof.
I received the fixed input, the mathematical objective, the requested checks and the delegation limits.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the source evidence, the fixed input decisions and the relevant portions of their adopted reviews.
I used no proposer dialogue, author defense or earlier finding to derive the conclusions below.

### Heights and the common subsequence

For $(F_l,1)$ the finite maximum is one at every prime.
For $F_l\ne0$ the argument of C904 v284 selects the first rows increasing rank over $K_l$ before analytic division.
At an embedding the divided columns have norm at most one, and division scales each maximal minor on the $q$ retained rows by $e^{-qI(F_l^\sigma)}$ through a triangular row operation.
The original minors are algebraic integers, so the column norm bound gives joint projective height at most $qT(F_l,1)$ for those minors.
For any one nonzero original minor the product formula bounds the mean log modulus after scaling below by $-qT(F_l,1)$.
Averaging the squared Taylor coefficients first gives one mass of total at most two.
The box argument of C147 v203 enlarges the box only after capturing disjoint mass greater than $\epsilon$, so the number of shifts is bounded independently of the field.
Under full column rank at least a quarter of the retained rows have mean squared norm at most $\epsilon$.
The resulting upper bound per row, $\frac18\log\epsilon+\frac12\log 2$, contradicts the lower bound for the choice in v284.
Taking the signed minors of a column basis and one extra column therefore gives a relation over $K_l$ with both required bounds.

For $F_l=0$ the choice $U=0,V=1$ suffices.
Otherwise shifting the denominator to order zero makes both orders nonnegative since $F_l$ is a polynomial.
Scaling the joint list to contain one preserves its projective height and bounds every scalar height.
The prime weights multiply by the relative ramification index times the residue degree, whose sum above a prime is the extension degree.
The number of extensions of each complex embedding also equals the extension degree, so neither the normalized heights nor the embedding means change.
The product formula controls reciprocals even for coefficients with denominators.

There are boundedly many ordered exponents, so successive extractions make each constant or divergent to infinity.
The minimum defining $M_l$ tends to infinity and discards all moving terms modulo $X^{M_l}$.
The retained denominator has constant term one, making every canceled common divisor a unit in the truncated ring.
A zero retained numerator forces the whole initial segment to vanish, including the case $F_l=0$.
In bounded degrees the Euclidean algorithm takes a bounded number of scalar operations, with inversion only at nonzero entries.
Thus the reduced coefficients have bounded absolute heights.
The mean positive logarithm of their maximum is bounded by the sum of those heights.
On the circle (6) bounds $I(H_l^\sigma)$ by $\log 2+I(F_l^\sigma)+I(V_l^\sigma)+I(U_l^\sigma)$, proving (7) without any degree bound on $H_l$.
All choices so far precede the choice of $\xi$.

### Vanishing and evaluation across embeddings

For (8) the disk substitution clears its denominator with a factor of mean logarithm zero.
The transformed polynomial has constant term $H(w)$, so the centered formula gives the required lower bound on its mean logarithm whenever $|H(w)|>1$.
Otherwise the left side of (8) vanishes.
The inverse boundary derivative is bounded by $(1-|w|^2)/(1-|w|)^2$ and the positive part can be integrated with that bound.

Identify the field by any offending embedding and adjoin $\xi$.
Coprimality gives $U_l(\xi)\ne0$, and bounded degree and height give $h(1/U_l(\xi))=O_\xi(1)$.
For $r=|\xi_0|$ and $D_\xi=[\mathbb Q(\xi):\mathbb Q]$, exactly $1/D_\xi$ of the enlarged field's embeddings send $\xi$ to $\xi_0$.
There (6) gives $\tau(U_l(\xi))=-\xi_0^{M_l}H_l^\tau(\xi_0)$, where $\tau$ acts on the entire value.
Nonnegativity at the other places and (8) give
$$
 h(1/U_l(\xi))\ge
 \frac{M_l}{D_\xi}\log(1/r)
 -\frac{1+r}{1-r}\mathbb E_\tau I(H_l^\tau).
$$
The last mean is bounded by (7), ruling out even one offending embedding on infinitely many indices for this fixed frequency.

Adjoining all conjugates $\xi'$ permits extension of a map sending any $\xi'$ to $\xi$, so each $V_l(\xi')$ is nonzero on this tail.
For every extended embedding the list of conjugates is permuted.
Hence the mean in (9) is bounded by $\sum_{\xi'}h(1/V_l(\xi'))=O_\xi(1)$ even when the fields intersect $\mathbb Q(\xi)$ nontrivially.
For $M_l>b$ the residual polynomial after truncation occupies at most $b$ positions starting at $M_l$.
Only the final $b$ retained coefficients enter there, each bounded by $C$ on the selected embeddings.
Together with the $b+1$ possible numerator terms this gives the factor $(b+1)(1+bC)$ in the displayed bound.
Conditioning increases the mean positive logarithm by at most a factor $1/\eta$.
Dividing by $\log(\epsilon M_l)$ for large $l$ proves (2).
The tail may depend on $\xi$, and every fixed finite list works on the same subsequence by a union bound.

### Root data and costs

I checked the trace quintic by expansion and recomputed all ten integer endpoint evaluations in C1025 v6.
They agree with the table and isolate four roots in $(-2,2)$ and one above two.
Modulo two there is no linear factor and the remainder modulo $x^2+x+1$ is $x$, so primitivity and degree five give irreducibility over the rationals.
The four negative images of $x_5^2-4$ force degree ten for $\alpha$, proving irreducibility of $P_0$ and giving the four neutral inverse pairs.
The derivative bound for the first pair has upper product $3986268960845268/10^{15}<41/10$.
Together with $|1+\beta_1|<338/1000$ this gives $A>10000/6929>1$.
In the finite partial fractions $H(-1)=-1$ occurs once, the exterior constant occurs twice, and the interior expansion starts at exponent $-1$.
These give the stated $g_0$, the signs of both sums for $j>0$ and $g_{-j}=g_j$.

The roots of $P$ are distinct units since $P_0$ has simple nonzero roots, substitution is unramified there and $P$ is monic with constant term one.
The identity $2pn+d=\ell$ gives the degree cap, and each prescribed value is the nonzero $s$th power of a root.
Their product has modulus one.
In C904 v343 the triangular multiplication factor has determinant $P(0)^N=1$.
The normalized row contraction gives $Q_N\le NH_2$ with $H_2$ the mean log Euclidean norm of the pair.
The complementary rows give the resultant by multiplication modulo $P$, including when the numerator degree drops.
Keeping all minors containing those rows in the Gram expansion gives a lower bound equal to the squared modulus of the resultant times the Gram determinant of $N-d-\ell=\ell$ full shifts.
At each embedding the squared distances are bounded below by the exponential of twice the local mean log Euclidean norm using the monic root formula.
Thus $Q_N\ge\ell H_2$, and the two norm comparisons yield (10).

### Simultaneous test on a growing interval

Failure of divergence of $T$ supplies a bounded subsequence.
Factoring $P$ out of the maximum almost everywhere and integrating gives $\mathbb E_\sigma I(Y^\sigma/P)=T(Y,P)-m(P)$.
The power substitution preserves probability arclength, and $I(1/P_0)$ is finite even at the neutral roots.
This bounds the height for $t^nG_*$, whose first coefficients on the selected embeddings are bounded by the fixed root sums plus $R$.
Restricting to $\min(m_p,\lfloor n/2\rfloor)$ still gives divergent lengths.
After (2) and the phase extraction the uniform error in replacing $g_{i-n}$ by $f(z_i)$ is bounded by
$$
 O(\alpha^{-n/2})+2\sum_a |b_{\beta_a}|\,|\beta_a^{-n-1}-w_a|.
$$
Indeed $n-i\ge n/2$ throughout and all the multiplying phases have modulus one.

For $k_a\ne0$ the automorphism sending $\beta_a$ to $\alpha^{-\operatorname{sgn}(k_a)}$ sends its omitted inverse to the other real root.
Every other chosen image stays on the circle, giving modulus $\alpha^{-|k_a|}$ for the conjugate of the character.
Thus each nonconstant character qualifies for (2), and its ordinary average tends to zero by the finite geometric sum.

Choose the phases so that $b_{\beta_a}w_a\zeta_a^\pm=\mp |b_{\beta_a}|$.
Expansion gives constant coefficient one in each normalized kernel and coefficient $\zeta_a^\pm m/(m+1)$ at exponent $-1$ in the corresponding factor.
For fixed $m$ the kernels are bounded, so the uniform error disappears from the averages.
The average of $g_{i-n}(K_+-K_-)(z_i)$ tends to $2mA/(m+1)$.
For complex replacement coefficients its modulus is at least $2mA/(m+1)-2R-o(1)$ on every selected embedding by nonnegativity of the two kernels.
One fixed $m$ makes this positive for $R<A$.
The difference has zero constant coefficient, so (2) for the finite character list forces convergence to zero in probability on those same embeddings.
This contradiction gives both divergences by (10).
Inversion preserves the integral and $t^nG_*(1/t)$ starts with the reversed coefficients, giving the last interval as well.

### Attainment at equality

Reciprocity at a simple neutral root gives $P_0'(r^{-1})=-r^{-8}P_0'(r)$ and $\overline{b_r}=-b_r/r$.
For $u=b_r r^{-j-1}$ and $J=2j+1$, squaring the normalized real part gives $(1-\operatorname{Re}r^J)/2=1-|1+r^J|^2/4$.
Consequently the loss from the bound $2|b_r|$ for a pair is at least $|b_r|\,|1+r^J|^2/4$.
The monic resultant with $1+t^J$ is integral and nonzero since a torsion root would force the exterior conjugate to be torsion.
The real factors contribute at most $4\alpha^J$.
At least one squared neutral factor is therefore at least $4^{-1/4}\alpha^{-j/2-1/4}$.
Taking the minimum of the four positive residue magnitudes gives a uniform loss of order at least $\alpha^{-j/2}$, dominating the real terms of order $\alpha^{-j}$.
This proves the exact bound $|g_j|\le A$ outside one fixed central interval on both sides.
Inside it the targets are independent of $p$ once present, and nearest integers give error at most $1/2<A$.
The resulting fixed Laurent polynomial gives a coefficient sum for $Y$ bounded by one plus the product of the coefficient sums of $P_0$ and $G_*$.
This bounds $T$ and then $Q_N/\ell$ by (10), proving (5) for every sufficiently large prime and every embedding.
The argument uses consecutive coefficients in $t$ and gives no general extraction rule for progressions of increasing step.

### Source evidence and scope

I found the local source evidence sufficient for the uses checked here.
Den09, arXiv 0905.0604v1, Section 1, pages 1–2, supplies the normalized logarithmic integral.
The root sum follows by removing the monomial at zero and using Hay59, TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2).
This retains $\log|b|$ and counts boundary zeros with zero correction.
The centered corollary and the recorded boundary argument suffice despite the reported display issue in the electronic theorem.
Mil22, Kea Books 2022, Theorem 3.10 and Remark 3.14, pages 44–46, apply to the splitting field of the irreducible polynomial in characteristic zero.
JT26, arXiv 2610.33631v1, Section 2, supplies the resultant convention.
Integrality here also follows from the integer matrix of multiplication modulo the monic polynomial.
I used the cited local inspections at their recorded depths and did not re-audit the original publications.

I confirmed the selected proved decisions for C904 [v284](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows), [v313](../../claims/Yin_C_G0904_v313.md#decision-whole-blocks) and [v343](../../claims/Yin_C_G0904_v343.md#decision-integral-taylor-completions) and [C1025 v6](../../claims/Yin_C_G1025_v6.md#decision-three-remainders-and-rounding).
I compared the relevant portions of [R2221](Yin_R_G2221_v1.md#finding), [R2875](Yin_R_G2875_v1.md#finding), [R2961](Yin_R_G2961_v1.md#finding), [R3283](Yin_R_G3283_v1.md#finding) and [R3285](Yin_R_G3285_v1.md#finding) for the scope of those inputs only.
The present finding covers v9 in full and the cited inputs at the uses below.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v9 statement](../../claims/Yin_C_G1025_v9.md#statement) | I checked (1)–(5), including the common subsequence, embedding proportion, both ends and the fixed integer witness. |
| [Finding](#finding) | [C1025 v9 context](../../claims/Yin_C_G1025_v9.md#origin) | I checked the identification of the second real construction and the role of the earlier rational argument. |
| [Finding](#finding) | [Initial relation](../../claims/Yin_C_G1025_v9.md#initial) | I checked the same-field bounds, truncation, cancellation and mean estimate in (6)–(7). |
| [Finding](#finding) | [Inward conjugate](../../claims/Yin_C_G1025_v9.md#inward) | I checked (8), the violating embedding and the contradiction after averaging over a fixed fraction. |
| [Finding](#finding) | [Circle truncation](../../claims/Yin_C_G1025_v9.md#averaging) | I checked (9), the final coefficient range and the conditional probability estimate. |
| [Finding](#finding) | [Two opposite phases](../../claims/Yin_C_G1025_v9.md#threshold) | I checked (10), both substitutions, the uniform phase approximation and the simultaneous character test. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G1025_v9.md#attainment) | I checked the reciprocal derivative, the resultant deficit, integer choices and both costs. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1025_v9.md#limits) | I checked the progression restriction and the fixed positive measure. |
| [Finding](#finding) | [C1025 v6 parameters](../../claims/Yin_C_G1025_v6.md#statement) | I checked (1), (3) and (4) for the embeddings, support and coefficient formulas. |
| [Finding](#finding) | [C1025 v6 partial fractions](../../claims/Yin_C_G1025_v6.md#symmetry) | I checked the residue signs, the single central constant and inversion symmetry. |
| [Finding](#finding) | [C1025 v6 comparison](../../claims/Yin_C_G1025_v6.md#periodicity) | I checked the use of primitive integer coefficients for the earlier finite alphabet solely as context. |
| [Finding](#finding) | [C1025 v6 roots](../../claims/Yin_C_G1025_v6.md#roots) | I checked the quintic, all isolation signs, irreducibility, root types and measure under substitution. |
| [Finding](#finding) | [C1025 v6 phases](../../claims/Yin_C_G1025_v6.md#oscillation) | I checked the neutral powers, the omitted inverses and the first pair estimate for the amplitude. |
| [Finding](#finding) | [C1025 v6 costs](../../claims/Yin_C_G1025_v6.md#costs) | I checked (9) for the monomial values and prescribed length. |
| [Finding](#finding) | [C904 v284 height](../../claims/Yin_C_G0904_v284.md#statement) | I checked the joint height (1) and the uniform term and projective height bounds in (2) for the pair with one. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked common row selection, triangular scaling and the two height inequalities. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the averaged mass, the rank contradiction and the cofactor relation over the given field. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, relative local weights and equal multiplicities of extensions. |
| [Finding](#finding) | [C904 v343 comparison](../../claims/Yin_C_G0904_v343.md#statement) | I checked (1)–(3) for the monic denominator of degree $d$, the numerator degree cap $\ell$ and the length $2\ell+d$. |
| [Finding](#finding) | [C904 v343 triangular matrices](../../claims/Yin_C_G0904_v343.md#graph) | I checked (11) and the adjoint convention in the Gram expansion. |
| [Finding](#finding) | [C904 v343 upper bound](../../claims/Yin_C_G0904_v343.md#upper) | I checked the restriction to the first coefficients and the determinant of the contraction. |
| [Finding](#finding) | [C904 v343 lower bound](../../claims/Yin_C_G0904_v343.md#complement) | I checked the complementary resultant and the number and distances of the full shifts. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and logarithmic integrability in arXiv 0905.0604v1, Section 1, through this inspection. |
| [Finding](#finding) | [Den09 local deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked removal of the monomial and retention of the leading coefficient in the one-variable formula. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of Part I, Section 1.2, (1.2) with multiplicities and boundary zeros. |
| [Finding](#finding) | [Mil22 orbits](../literature/Mil22/readme.md#finite-splitting-field) | I checked the inspected statements of Theorem 3.10 and Remark 3.14 for the splitting field in characteristic zero. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention with a monic first argument in both product evaluations. |
| [Finding](#finding) | [C147 v199 normalization](../../claims/Yin_C_G0147_v199.md#separation) | I checked the modulus and coefficient norm bounds used in the complex version of the row argument. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | I checked (2) for the averaged mass and the bound on the number of shifts. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked (16) and the cancellation of the ramification index in the norm formula. |
| [Finding](#finding) | [C904 v338 normalization](../../claims/Yin_C_G0904_v338.md#compression) | I checked the analytic contraction with scale one on a full initial interval. |
| [Finding](#finding) | [BGH21 valuations](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer order and ideal norm convention used through C904 v313. |
| [Finding](#finding) | [Hun74 contents](../literature/Hun74/readme.md#primitive-products) | I checked the application of Lemma III.6.11 to the monic quintic in C1025 v6. |
| [Finding](#finding) | [Kni14 minors](../literature/Kni14/readme.md#edition) | I checked conjugation of the first factor in the complex use of the minors identity in C904 v343. |
