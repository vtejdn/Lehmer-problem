---
author: Yin
---

# Independent review of nonreal roots after changing a trace polynomial

## Finding

At 2027-01-01T02:50 UTC I found **no mathematical gap** in the full statement and argument of [C1019 v7](../../claims/Yin_C_G1019_v7.md#statement), including (2), the positive gap under (3), and (4) and (11) on shrinking strict records.
The entire working file of 1 January 2027 has SHA-256 `1BA6AFCD1D1B66E9CC199F7DD162A03C115D7770743766FCF115AA1782C19773`.
Sheng Yin is the record author under the key Yin.
I was the delegated Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I received the fixed locator, digest, scope and explicit requirements.
I formed my first findings from the candidate and the mathematical portions of its cited inputs with assessment histories withheld.
I then checked the applicable decisions, existing findings and source evidence.
I used no development dialogue or author defenses.

### From the two root lists to the quadratic estimate

The probability law of $2\cos t$ has the stated density by the two inverse branches on the open segment.
The centered Jensen formula after removal of any power of $z$ adds the interior corrections to $\log|a|+\sum_{\alpha_j\ne0}\log|\alpha_j|$.
This gives the total natural logarithm including $\log|a|$, with integrable boundary singularities.
Each trace occurrence contributes the quadratic $z^2-q_i z+1$ to the monic integral reciprocal lift.
Its two roots contribute exactly $\rho_i$ to $\mu$, including the doubled lift at either endpoint.
Thus at most $\mu L$ indices are marked, with repetitions counted.

The reversals of $F$ and $Q$ have constant term one and agree through order $N-b-1$.
Taking $z$ times their logarithmic derivatives gives equal positive power sums through that order, and both constant sums equal $N$.
This is a numerical identity in $\mathbb C$ for the two lists with multiplicities.
It extends by linearity to $qJ^2$ since $2L+2=32K+2<100K\le N-b$.
The same real $J$ can annihilate the marked traces on one side and all nonreal roots of $F$ on the other even for unrelated fields or transcendental coefficients of $B$.
There is no matching of individual roots or extension of a chosen embedding in this step.
Both required sets are closed under complex conjugation.
A real node imposes at most one condition and a nonreal pair at most two, regardless of multiplicity or overlap.

I checked the calculation in C1019 v5 (6) for the present hypotheses directly.
Put $D=2N$, $r=1-1/D$, $M_\beta=\max(1,|\beta|)$ and $w_\beta=\beta/M_\beta^2$.
Each layer of roots of multiplicity at least a given index, taken once, consists of whole irreducible orbits of the monic integral polynomial.
For distinct members of such a layer,
$$
 |1-rw_\beta\overline{w_\gamma}|
 \ge \sqrt r\,|1-w_\beta\overline{w_\gamma}|
 \ge \sqrt r\,\frac{|\beta-\gamma|}{M_\beta M_\gamma}.
$$
The first squared difference is $(1-r)(1-r|w_\beta\overline{w_\gamma}|^2)$.
The second comparison before multiplication by $\sqrt r$ is equality across the circle and has squared excess $(1-|w_\beta|^2)(1-|w_\gamma|^2)$ on the same side.
Expanding the negative logarithms at $r<1$ gives the sum of squared layer moments weighted by $r^j/j$.
The ordered off-diagonal distance product is the absolute value of a nonzero integral discriminant, and each diagonal costs at most $\log D$.
A layer of size $n$ therefore costs at most $n\log D+n(n-1)|\log r|/2+2n\mu$.
Since $\sum n=D$, $\sum n^2\le D^2$ and $r^D\ge1/4$, Cauchy–Schwarz across layers costs a single factor $l$ and gives $\sum_{j\le D}|p_j|^2/j\ll lD\log D$ uniformly.
This calculation needs neither the composition hypothesis of v5 nor a fixed multiplicity bound.

Write $M=2L+2<D$.
Deleting the marked folded pairs costs at most $2\mu L$ per positive mode.
For the remaining exterior lifts the total error is at most $2j e^{j/L}\sum_i\rho_i=O(\mu L)$ uniformly for $1\le j\le M$.
The constant count loses at most $\mu L$.
In the basis $1,C_1,\ldots,C_M$ each coefficient is a Fourier coefficient because $C_j(2\cos t)=e^{ijt}+e^{-ijt}$ for $j>0$.
Its modulus is bounded by $9\int J^2\,d\omega$ for all three choices of $q$.
Cauchy–Schwarz with $\sum_{j\le M}j=O(L^2)$ bounds the error relative to $N\int J^2\,d\omega$ for nonzero $J$ by
$$
 O\left(L\sqrt{l\log(2N)/N}+\mu L^2/N\right)=O(c+c^2).
$$
Thus a single small absolute $c\le1$ gives (5) on the entire growing space, including the trivial zero test.

### Real mass and the estimate on the whole segment

The integrals against $(4-x^2)d\omega$ of the squared normalized basis vectors are $2,1,2,\ldots,2$ by the cosine identities.
Orthogonal change preserves the pointwise sum of squares, bounded by $1+2L$, and hence its weighted integral.
After removal of at most $K+\mu L$ vectors, summing (5) gives a lower bound in units of $N$ of
$$
 2L+1-4(K+\mu L)-(L+1)/8\ge L .
$$
Each interior occurrence contributes at most $4(1+2L)$ and the rest contribute nonpositively, so one may use $c_1=1/9$.
In particular the count includes repetitions even when there are few distinct real roots.

The normalized product $T$ is real by conjugation and has $m\le K-1+\mu L<L$.
Each factor has modulus at most three on the segment.
For $|u|\le4$ the log mean before normalization is the measure of the monic quadratic lift and the normalization costs at most $\log4$.
For larger $|u|$ the normalized modulus is at least $1/2$.
Integrating the logarithm inequality of the candidate gives $\int T^2\,d\omega\ge4^{-2m}$, also for the empty product.
Since $9-x^2\ge5$ on the segment and is nonpositive outside $[-3,3]$, (5) gives (6) with $c_2=(5-1/8)/9=13/24$.

The logarithmic derivatives have only simple poles even at repeated zeros.
After multiplication by $T^2$, every term from $B$ and every nonreal pole from $F$ has zero residue.
The remaining residue per real occurrence is $T(y)^2$, which also vanishes at common roots.
Polynomial division leaves degree at most $2m-1$, with zero polynomial part for $m=0$.
For odd $p=2m+1$ the expression $-D_0^{(p)}$ in (7) has only nonnegative summands because $p+1$ is even.
The restriction in (6) gives the factor $(13/24)4^{-2m}5^{-p-1}\ge50^{-p}$ after removal of $p!N$.

For $0<\epsilon\le1/2$ the sublevel condition gives $|v|\le2\epsilon$.
The two level polynomials are monic of degree $N$, so their zeros together with those of $FB$ and the endpoints give $O(N)$ components.
Rolle's theorem bounds the zeros of $D_0$ in each by $p$.
On a sign interval $v'$ keeps its sign by continuity through any extra zeros of $T$, giving $\int |D_0|\le4\cdot9^m\epsilon$.
On a closed subinterval of length $u$ put $a=u/(p+1)$.
Integrating the absolute forward difference over its first step gives
$$
 p!N\,50^{-p}a^{p+1}\le 2^p\int |D_0|\le 2^p\,4\cdot9^m\epsilon .
$$
The lower bound uses the fixed sign on the whole integration cube, and the upper bound follows by summing the translated integrals with binomial weights.
Raising both sides to the power $1/(p+1)$ absorbs every exponential factor into an absolute constant because $2m=p-1$.
Exhausting the interval and allowing $p+1$ pieces gives the length bound in (8).
The endpoint density gives $\omega(A)\ll\sqrt{|A|}$ by cutting off endpoint strips of width $|A|$ and bounding the remaining density by $O(|A|^{-1/2})$ for positive length.
Here $p+1\le2K+2\mu L\ll K\le\sqrt N$, so the prefactor $O(\sqrt N(p+1))$ fits (8) and the exponent $1/(2(p+1))$ is at least $1/(C_4K)$.

### Curvature, exceptional mass and integration

For real $x$ off the excluded roots, each real zero of $F$ contributes $-1/(x-y)^2$ to $v''$ per occurrence.
Taking real parts for nonreal pairs and absolute bounds for the terms of $B$ gives exactly the upper error $D_2$ with combined multiplicities, even at shared zeros.
The real count gives $L(x)\ge c_1N/16$ by distances at most four.
On $E$ the sum of the truncated terms $\min(1,2m_u/(a_0N|x-u|^2))$ is at least one.
Replacing $u$ by its real part bounds each integral on the line by $4\sqrt{2m_u/(a_0N)}$.
This yields (9) with $W$ and the probability cap, including $E=\varnothing$ when $W=0$.

Clearing the quadratic denominators gives degree at most $2(K-1)$ for the threshold equation and a nonzero polynomial by the limit at infinity.
Every zero of $B$ on $[-2,2]$ lies in $E$ together with a relative neighborhood.
Consequently removing $E$ creates only $O(K)$ additional pieces in total, allowing isolated endpoints of zero measure.
Every positive length interval cut by real roots of $F$ has a root at one end, including the two possible outer intervals.
Off $E$ the inequality $v''\le-L(x)/2$ supplies both the $N$ and the inverse squared interval length bounds.
With $v''\le-\lambda$, the region $|v'|\le\sqrt{\lambda\epsilon}$ has length at most $2\sqrt{\epsilon/\lambda}$.
Each of the other two monotone parts contributes at most $4\sqrt{\epsilon/\lambda}$ to the length where $|v|\le2\epsilon$.
One piece per original interval therefore costs in total $O(\sqrt\epsilon)$ by summing the original lengths.
The additional cost is $O(K\sqrt{\epsilon/N})$, giving (10) after the density estimate.

Almost everywhere $1-F/B=-Q/B$.
The nonnegative indicator of $|1-F/B|<e^{-t}$ is product measurable off finitely many excluded points and can be set to zero there.
Tonelli applies to $\omega$ and Lebesgue measure on $[0,\infty)$.
The initial interval costs at most $\log 2$ and the integral of (10) thereafter is absolutely bounded.
Inside $E$, (9) up to $t_0=4C_4K\log(2N)$ costs at most a constant times $K\log(2N)\min(1,\sqrt{W/\sqrt N})$.
The rest costs $O(N^2 C_4 K e^{-t_0/(C_4K)})=O(K/N^2)$ by (8).
This proves (2) also for $\mu=0$.
The roots of $F$ and the locations of the sublevel sets can change with the scale of $B$.
Every constant is independent of the coefficients and root separations.

### Integral changes and strict records

Write $s=b+h$, $D_N=\log(2N)$ and $I=\int\log^+|B/Q|\,d\omega$.
Counting with repetitions gives $\sum m_u=s$, $K\le1+s$, $W\le s$ and $W^2\le(K-1)s$.
Under (3), $K/\sqrt{N/(lD_N)}=O_A(N^{-1/6}D_N^{1/2}+D_N^{-1/6})$ and $b+100K=o(N)$.
Also $K D_N\sqrt{W/\sqrt N}\le(1+s)\sqrt s\,D_N/N^{1/4}=O_A(1)$, including $s=0$.
Thus (2) gives $I=O_A(1)$ in the small measure range for sufficiently large $N$.

In C904 v309 take one variable over $\mathbb Q$, numerator $B^\sharp$ and denominator $P$.
Since both polynomials are integral and $P$ is monic, the coefficient maximum at each finite prime is one.
On the circle the monomial factors have modulus one, so the pair height is $H=\mu+I\ge0$.
A surviving root off the circle is nonzero and nontorsion.
All positive pole orders after cancellation are invariant under the coefficient embeddings and constant on rational orbits.
Selecting each nonempty positive order class once in (7) gives a nonconstant product of whole simple nontorsion classes.
It divides the monic $P$ integrally, since the selected orbits are monic integral factors and each occurs at least once.
Additivity and nonnegativity on the quotient give $\mu\gg(1+H)^3e^{-36H}$, uniformly positive for bounded $H$.
This use allows cancellation elsewhere and requires no bounded length factor theorem.
The range $\mu>1/4096$ supplies its own gap.
In bounded degree $j$, the coefficient bound $2\binom ji$ at measure at most $\log 2$ gives finiteness over all integer competitors, including their leading coefficients.

Strict decrease against every smaller degree forces irreducibility by additivity, and finiteness forces $d\to\infty$.
On the shrinking tail the roots are distinct nontorsion units.
The strict Smyth threshold $e^\mu<\theta_0$ applies to a nonzero algebraic integer different from one.
Reciprocity and absence of fixed points of inversion give $d=2N$ and the integral trace by expanding $z^{-N}P$ in $1,C_1,\ldots,C_N$.
For any positive integer $j$, let $A=\mathbb Q(\alpha)$, $D=\mathbb Q(\alpha^j)$ and $\gamma=\mathrm N_{A/D}\alpha$.
All extensions of an embedding $\tau$ of $D$ send $\alpha$ to numbers of the same modulus, so $\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau\gamma|$.
Thus $\mu=[D:\mathbb Q(\gamma)]m(\gamma)$ for the minimal polynomial measure.
If $D$ were a proper subfield of $A$, the norm would give an integral competitor of smaller degree and positive measure at most $\mu$.
This checks the full power hypothesis of both record estimates.

Here $l=1$ and the constant and leading coefficients of $B^\sharp$ both equal the nonzero leading coefficient of $B$.
Its span is $2b<d$ and irreducibility excludes cancellation at any root of $P$.
Use this numerator in C904 v333 in a finite Galois splitting field of $P$.
Every embedding fixes the numerator, the surviving fraction is one and the embedding average is exactly $I$.
In particular its (2) and (11) at penalty $R=3$ and $q=2b/d\le1$ give
$$
 4I\ge 2\mathcal E(h_3)+(3-q)\delta_3-(1+q)\mu
 \ge \tfrac23 X_3-2\mu ,
$$
since the dropped log resultant term is nonnegative by the nonzero integral resultant.
C933 v212 (7) gives $X_3\asymp G$.
The length $2d$ in C933 v226 has exactly $d$ shifts and subtraction $2d\mu$ before division by $d$.
Its (3) gives $G\gg k\asymp\mu^{-1/3}$ for even $k\sim(2/\mu)^{1/3}$.
This part of (3) is independent of the weight budget, which may be set to $t=\mu$.
All thresholds here are independent of $B$, including a nonzero constant.

### The upper bound and the two regimes

With simple roots, Mat96 Lemma 4 gives $|\det A_0|^2=|\operatorname{disc}P|\ge1$.
The bottom block of $V$ is upper triangular with unit diagonal, and $AV=0$ gives the stated factorization.
If the chosen rows of the stacked matrix have top indices $I_0$ and bottom indices $J_0$, expansion leaves $C_{I_0,J_0^c}$ up to sign.
The complementary columns of $(I,C)$ leave precisely that minor, including the empty minor.
Thus the normalization is division by $|\det A_0|$ in absolute value.
Taking Gram determinants uses $\det(I+C^*C)=\det(I+CC^*)$ and gives $\det(AA^*)/|\det A_0|^2$.
The product of squared row norms bounds the numerator by $(2d)^d e^{(4d-2)\mu}$.
Hence $G\le\log(2d)+(2-2/d)\mu=O(D_N)$.

Failure of (1) gives either $1+s\ge K>c\sqrt{N/D_N}$ or $N<b+100K\le101(1+s)$.
Either suffices for (4) by this upper bound.
Under (1), $I\gg G\to\infty$ absorbs the absolute additive constant in (2), giving (11).
Its left side is at most $(1+s)^{3/2}N^{-1/4}$, yielding $1+s\gg N^{1/6}(G/D_N)^{2/3}$.
The lower bound for $G$ gives the exponent $2/9$ of $\mu^{-1}$.
This works simultaneously for the integral changes on the same tail and gives the asserted count for $1+h$ at constant shifts.
The distinct point estimate (11) retains (1).
The argument supplies no existence assertion for changes with small $h$ and no verdict on the unrestricted Task.

### Evidence and limits

I found the source identifications and inspection evidence sufficient for the uses below.
Den09 supplies the convention and the local deduction uses the centered formula in Hay59, including its boundary justification.
The nonnegative theorem in Tao11 supplies both orders of integration, and the sole determinant input from Mat96 is its normalized Lemma 4 at multiplicity one.
The source qualifications concerning normalized height, the general Jensen display, the separate complex Fubini display and the torsion case of a different theorem do not affect these uses.
I used the recorded source inspections at statement and applicability depth without a fresh review of the original publications.

I checked the selected proved decisions and relevant independent bindings of C1019 v5 in [R3130](Yin_R_G3130_v1.md#finding) and [R3131](Yin_R_G3131_v1.md#finding), C933 v35 in [R1890](Yin_R_G1890_v1.md#finding) and C1019 v1 in [R3113](Yin_R_G3113_v1.md#finding) and [R3114](Yin_R_G3114_v1.md#finding).
For the pole classes, short numerator and determinant I checked the corresponding scopes in [R2861](Yin_R_G2861_v1.md#finding), [R2938](Yin_R_G2938_v1.md#finding) and [R2806](Yin_R_G2806_v1.md#finding).
The mathematical bodies of these six fixed inputs through their final prose newlines match the digests in those findings.
I used prior coverage only for the unchanged inputs and checked their application here independently.
I did not repeat the full upstream proofs or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1019 v7 context](../../claims/Yin_C_G1019_v7.md#origin) | I distinguished the comparison with simple real traces from the present arbitrary signature. |
| [Finding](#finding) | [C1019 v7 statement](../../claims/Yin_C_G1019_v7.md#statement) | I checked the normalization, both size conditions, (2), the gap under (3), the simultaneous bounds (4) and the scope of the distinct point assertion. |
| [Finding](#finding) | [Marked traces](../../claims/Yin_C_G1019_v7.md#moments) | I checked both root lists, the growing test space and every error in (5) with variable multiplicities. |
| [Finding](#finding) | [Real roots](../../claims/Yin_C_G1019_v7.md#real) | I checked the codimension, basis trace, root count, normalized product and (6). |
| [Finding](#finding) | [Small values](../../claims/Yin_C_G1019_v7.md#sublevel) | I checked the residues, (7), interval count, forward differences and uniform constants in (8). |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G1019_v7.md#curvature) | I checked the exceptional mass, extra pieces, endpoint losses, (9)–(10) and the integration proving (2). |
| [Finding](#finding) | [Integral changes](../../claims/Yin_C_G1019_v7.md#integrality) | I checked the height, pole selection, bounded degrees, uniform record application, both regimes of (4) and (11). |
| [Finding](#finding) | [Short determinant](../../claims/Yin_C_G1019_v7.md#gram) | I checked the complementary minors, the Gram quotient and the row norm bound. |
| [Finding](#finding) | [C917 v140](../../claims/Yin_C_G0917_v140.md#statement) | I checked the comparison with the two signs of extrema under simple real roots as context only. |
| [Finding](#finding) | [C1019 v5](../../claims/Yin_C_G1019_v5.md#coefficients) | I checked the first bound of (6) from the layer calculation for degree twice the trace degree. |
| [Finding](#finding) | [C1004 v5](../../claims/Yin_C_G1004_v5.md#moments) | I checked the reflected distance and damped expansion used inside the layer calculation. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the coefficient ceiling, strict minimum (9), irreducibility, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C1019 v1](../../claims/Yin_C_G1019_v1.md#records) | I checked only the conversion of a shrinking strict record to its monic integral trace. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the pair height over the rationals including the finite maxima. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#orders) | I checked (7) for a nonconstant product of complete positive pole classes after cancellation. |
| [Finding](#finding) | [Order comparison](../../claims/Yin_C_G0904_v309.md#minima) | I checked why invariant positive pole orders give equality in (9). |
| [Finding](#finding) | [Class selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the selection by whole order classes and the uniform dependence on the pair height. |
| [Finding](#finding) | [C904 v333](../../claims/Yin_C_G0904_v333.md#statement) | I checked the numerator, span, splitting field, full surviving fraction and the short numerator bound. |
| [Finding](#finding) | [Surviving products](../../claims/Yin_C_G0904_v333.md#products) | I checked (2) with the full set of embeddings and nonnegative log resultant. |
| [Finding](#finding) | [Fixed penalty](../../claims/Yin_C_G0904_v333.md#scale) | I checked (11) at penalty three with span at most the degree. |
| [Finding](#finding) | [C933 v212](../../claims/Yin_C_G0933_v212.md#records) | I checked the fixed penalty comparison in (7) under the record and power hypotheses. |
| [Finding](#finding) | [C933 v226](../../claims/Yin_C_G0933_v226.md#records) | I checked the exact Gram normalization and the growth of the first quantity in (3). |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_G0933_v226.md#lengths) | I traced the lower bound for the short determinant to the estimate at twice the degree. |
| [Finding](#finding) | [C933 v181](../../claims/Yin_C_G0933_v181.md#statement) | I checked the hypotheses, even parameter and conclusion of (7) used in C933 v226. |
| [Finding](#finding) | [Prediction bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked the deduction of the lower bound from (7) using the increment bounded by the mean. |
| [Finding](#finding) | [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in arXiv 0905.0604v1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, monomial removal and boundary roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered hypothesis and the sign of the interior terms in the TIFR electronic edition, Part I, §1.2, (1.2), pages 3–4. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | I checked the nonnegative product theorem for two sigma-finite measures in the preliminary edition, Theorem 1.7.15, pages 200–201. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the power rows in the Russian original, pages 416–417, Lemma 4, with all multiplicities one. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published theorem on page 169 at the strict multiplicative threshold used by the record reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope and endpoint qualification of the recorded inspection of pages 169–175. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product step over the integers in Lemma III.6.11, pages 162–163, for the factor and layer arguments. |
