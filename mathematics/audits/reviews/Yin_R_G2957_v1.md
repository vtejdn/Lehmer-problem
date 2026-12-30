---
author: Yin
---

# Least trace periods and the cost of integral representatives

## Finding

At 2026-12-30T20:43 UTC I found **no mathematical gap** in the [statement and complete argument of C992 v27](../../claims/Yin_C_G0992_v27.md#statement) for the stated periods prime to $p$.
I reviewed the entire working file at SHA-256 `5C778DD14F74605F5D1B476FA8152F53921D0F77AB2BA91C2CD7B7AA476B636E`.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer with no role in developing the proof.
The assignment supplied the fixed candidate, review questions and round metadata including earlier adoption notices.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and selectors withheld.
I then compared the fixed decisions, relevant earlier findings and source evidence.
I received no proof development dialogue or author defense.

### Traces and the least grid

The convention includes the logarithm of the absolute leading coefficient and counts all roots with multiplicity.
Removing powers of $X$ leaves the circle modulus unchanged, and centered Jensen gives zero radial weight to boundary zeros.
At bounded degree the coefficient bounds at measure at most $\log 2$ give finitely many integer polynomials, so shrinking positive records require $d\to\infty$.
Strict decrease excludes zero roots and proper factorizations by comparison with a smaller positive competitor.
Below $\log 2$ the two end coefficients are units, and Smyth's strict threshold gives reciprocity on the tail.
Irreducibility and positive measure exclude torsion roots, so inverse pairs are distinct and $d$ is even.
If $L=\mathbb Q(\alpha^N)$ were proper in $K_0=\mathbb Q(\alpha)$, the conjugates over each embedding of $L$ would have equal moduli.
Thus $\gamma=\mathrm N_{K_0/L}\alpha$ would be an integral unit with $[L:\mathbb Q(\gamma)]m(\gamma)=\mu$, giving a forbidden lower degree competitor even at equality.
This works for every positive $N$ at the same record.

Reciprocity gives $P=\prod_\alpha(1-\alpha X)$ and $t_{-j}=t_j$.
Logarithmic differentiation gives the trace series $R/P$, integral since $P(0)=1$.
Multiplication by $PG$ clears the series congruence in the full ideal $p\mathcal O_K$.
The degree $d$ terms of $R$ cancel, and $pY(\alpha)=G(\alpha)\alpha P'(\alpha)\ne0$.
Since $m(G)=0$ and $|G|\le2$, both $I(G)$ and $I(1/G)$ are at most $\log 2$.
Applying subadditivity to $Y/P=Gf$ and $f=(Y/P)/G$ proves $|I(f)-I(Y/P)|\le\log 2$.
All the rational functions used in the circle integrals have at most integrable logarithmic singularities.

Extension of the coefficient field repeats every embedding equally often.
Modulo a prime above $p$, the first $r$ trace differences at step $h$ give the invertible Vandermonde system on the distinct residues with unknowns $m_z(z^h-1)$.
Every $m_z$ on $\Lambda$ is nonzero modulo $p$ because $p>d$.
This proves the least common multiple formula in both directions, including $p\nmid T_0$ and $r\le T_0$.
The local order $m_z-1$ of $\bar R$ follows from the nonzero factor $-zm_z$ in the derivative term, giving the radical criterion even with repeated factors.
At $\xi^{T_0}=1$ we first have $p(Y/P)(\xi)=E(\xi)$ in characteristic zero.
Reducing the integral value on the right and summing the geometric series of length $T$ gives $T m_{\bar\xi^{-1}}$.
Inversion preserves multiplicities and $p\nmid T$, so the support is exactly $\Lambda$ even for a longer period.
This uses no inversion of a possibly nonunit $P(\xi)$ in the residue field.

### Discriminants and equal powers

The kernel of multiplication by $\bar P'$ has dimension $\deg\gcd(\bar P,\bar P')=d-r$.
Lifting a basis adapted to this kernel costs a determinant prime to $p$, hence $p^{d-r}$ divides the determinant $\prod_\alpha P'(\alpha)$.
The squared Vandermonde row bound supplies the other side of (8).
Consequently $\Delta\le x$ since $\log(d/p)\le0$.
The deficit in C933 v233 (1) is positive and tends to infinity for these irreducible units, independently of $p$.
For $\log p\le2\log d$, eventually $x\ge1$ gives $r\ge d/(2\log d)$.
For $\log p>2\log d$, (8) gives $r\ge d/2-(d-1)\mu/\log d$.
This covers arbitrarily large primes with the same eventual lower bound.

Degree preservation gives $d$ distinct powered conjugates and $m(P_N)=N\mu$.
Both power bases span the same field, and their change of basis determinant gives the index and its square in (10), even for two proper orders.
The row bound at $P_N$ gives $2\log J_N\le d\Delta+2N(d-1)\mu$.
In the residue field of the complete unramified ring the factors $(X-z)^{m_z}$ are pairwise coprime for distinct $z$.
Hensel lifting applies successively, and the leading coefficients multiply to one, so monic normalization preserves the degrees and reductions.
For two distinct blocks the denominator product is a unit.
The numerator product is separately symmetric in the two root lists, belongs to the base ring and reduces up to sign to $(z^N-(z')^N)^{m_zm_{z'}}$.
A collision therefore contributes at least one full factor of $p$ in that ring, even if individual root differences have fractional valuation in a ramified splitting field.
The unordered block pairs use disjoint root pairs.
All unused ratios are integral geometric sums, and their product belongs to the base fraction field by (10), hence to the integrally closed base ring.
Thus $2v_p(J_N)\ge\sum_y b_y(b_y-1)$ with $v_p(p)=1$, giving (9) for every positive $N$ under the power hypothesis.

### The common exponents and cancellation on a coset

The coefficient maximum of the pair at every finite prime is one by integrality and $P(0)=1$.
The mean of the archimedean log maxima is exactly $H$ with both complex embeddings counted in each pair.
The common analytic denominator in C904 v284 bounds each divided series by one in the disk, so the averaged squared coefficient mass is at most two.
The shift estimate in C147 v310 applies to this mass and every choice of at most $2s_0$ row indices after $S_0$ has been fixed.
With full column rank, selecting rank increases before division makes division triangular on the retained rows with diagonal $e^{-L_\sigma}$.
The original nonzero determinant is integral, so its absolute norm gives the lower mean log bound $-2s_0H$ after division.
At least $s_0$ indices lie outside $S_0$.
For exactly $s_0$ of them the sum of mean squared norms is at most $C_0\tau s_0$, and each remaining mean squared norm is at most two by distinctness of the shifts.
Hadamard and concavity give the upper bound $-2s_0H+(s_0/2)\log(2C_0c_0)$, strictly smaller for one absolute $c_0\le1/2$ with $2C_0c_0<1$.
Each individual list is independent, so the relation over $K$ gives two nonzero entries.
Subtracting the common translation preserves the identity, and counting the box gives $\log(2|S|)\ll e^{8H}$ with $n,\log(2L)\ll e^{4H}$ independently of the field degree.

At a nonzero point the first nonvanishing Euler derivative of $V$ has index equal to its order there in characteristic zero.
The minimum $j$ over the whole coset makes every derivative of lower order vanish at every point.
Since $Y/P$ is regular there, Leibniz gives $p\partial^jU(\xi)=E(\xi)\partial^jV(\xi)$ everywhere, including at points of higher order.
The argument also covers $j=0$ and $j\ge p$.
Dividing both lists by a value of $\partial^jV$ of least finite valuation makes the second list locally integral with a unit entry and the first locally integral by the identity.
This reasoning allows ramification and requires no division by a derivative in the residue field.
Euler differentiation preserves the support inclusion.
After substituting $\omega Z^a$, geometric orthogonality recovers each collected coefficient from the normalized values by averaging against $Z^{-e}$.
The roots are units and $N$ is invertible locally.
The collected coefficients therefore reduce, the second function stays nonzero and (12) holds on every point of the reduced coset.

### Counting the collisions and columns

Assume $B^n<T_0/2$.
The cube argument gives a positive difference $q\le B^n$, so $c=\gcd(q,T_0)$ gives $N=T_0/c\ge3$ and $\gcd(q/c,N)=1$.
Dividing the generator errors by $c$ bounds the span of representatives for all exponents by $\eta N$, with $\eta=2nL/B\le r/(8T_0)\le1/8$.
Since $\gcd(q/c,N)=1$, the map $Z\mapsto\omega Z^{q/c}$ takes $\boldsymbol\mu_N$ bijectively onto each chosen coset.
If $A_1=0$, the nonzero shifted $B_1$ has every occupied point as a zero, giving $b\le\eta N$.
Otherwise the shifted $A_1$ vanishes at all unoccupied points, giving $b\ge(1-\eta)N$.
These counts use distinct points.
The first kind accounts for at most $\eta T_0\le r/8$ points in total.
Each coset is a fiber of the $N$-th power map on the grid, so the contribution of the heavily occupied cosets to the ordered pair count is at least $(7r/8)(7N/8-1)$.
Using (9) and $\Delta\le x$, then dividing by $N$, gives
$$
  \frac{9}{64}x\le\left(\frac{49}{64}-\frac{15}{8N}\right)x\le2\mu .
$$
The lower coefficient is attained at $N=3$.
This contradicts $x\to\infty$ and $\mu\to0$, uniformly even when $N$ depends on the lift.

Hence $T_0\le2B^n$ eventually, and $B\le17nLT_0/r$ gives (2) since $n\log(2nL)\ll e^{8H}$.
The lower bound $\log T_0\ge\log d-\log\log d-O(1)$ rules out bounded $H$ along any subsequence with $T_0\le d^{1+o(1)}$.
In (3) the extra $\log\log d+O(1)$ in the bound for $\log(T_0/r)$ is absorbed by $(\log d)^{1-\epsilon}$.
One of the two terms in (2) must account for at least a constant times $\log d$, giving the stated minimum of $1/8$ and $\epsilon/4$.
When $H=o(\log\log d)$ the first term is $o(\log d)$ and the coefficient of $\log(T_0/r)$ is at most $(\log d)^{o(1)}$, giving the claimed lower bound for each fixed $\epsilon$.

On the whole least grid a nonzero $A_1$ has support of size at most $r$.
Its translates span at most $s=|S|$ dimensions because translation scales each monomial.
A basis of translates covers the grid by transitivity, so $T_0\le sr$ in this case.
Choose the same absolute $C$ in the threshold and support bound to dominate $\log s$ by $Ce^{8H}$.
Above the strict threshold $A_1$ vanishes everywhere, forcing $B_1$ to vanish on $\Lambda$ while retaining a nonzero value elsewhere.
Its coefficient vector gives a dependence by summing $m_z z^i B_1(z)$ over $z\in\Lambda$.
Minors preserve the rank of the submatrix on those columns under field extension, so descent to $\mathbb F_p$ uses at most the same columns.
Conversely the first $r$ rows detect vanishing by the invertible weighted Vandermonde system.
This finite argument uses no record hypothesis and includes $T_0=1$, where the strict threshold cannot hold.
For (6) even the choice $\epsilon=1/2$ in the lower bound for $\log(T_0/r)$ eventually beats $Ce^{8H}=(\log d)^{o(1)}$.

### Cyclic differences and the example

Oddness of $p$ and trace symmetry give $\delta_{1-j}=-\delta_j$ with zero at any fixed point.
Thus the partial sums close exactly, starting and ending at $[t_{T_0-1}]_p$, and preserve the trace congruences by induction.
The endpoint terms give $(1-X)E/p=D+uG$ with $|u|\le1/2$, also when $T_0=1$ and $D=0$.
The addition of $uG$ costs at most $\log 2$ since $|uG|\le1$, and division by $1-X$ costs at most $\log 2$ since $m(1-X)=0$.

On the regular circle reciprocity gives $\Re(XP'/P)=g$.
Reflecting each exterior root $\alpha$ to $1/\bar\alpha$ and keeping the other roots gives the kernel in C992 v1 with $\Im(XP'/P)=-g\Im K_P$.
The kernel has positive real part in the disk and nonnegative real part at regular boundary points.
Hence $|1+gvK_P|$ dominates both one and $v|XP'/P-g|$.
Applying centered Jensen to the reduced numerator and denominator gives mean logarithm $\log(1+gv)$, including boundary singularities.
With $v=2/p$ and $|gG/p|\le d/p<1$, the three summands in $Y/P$ cost at most $I(D)+2\log 2+\log 3+\log(1+d/p)\le I(D)+\log 24$.
Concavity applied to $\log(1+|D|^2)$ and orthogonality give $2I(D)\le\log A$.
For $\mu\le1$ this gives $e^{8H}\ll A^4$ and $e^{4H}\ll A^2$, proving (5).

For the quartic the two values $(1\pm\sqrt{13})/2$ put one conjugate of $y^2-4$ below zero and the other above zero.
This proves the degree four assertion and leaves exactly one exterior root.
I recomputed the square modulo $13$, the successive powers using $z^2=7z-1$, and the trace coefficients by division of $R$ by $P$.
The two distinct residues have order seven and multiplicity two, so the radical divides the separable $1-X^7$ and the square cannot divide it.
The traces $4,1,3,7,7,16,27$ give the cyclic differences $3,-3,2,4,0,-4,-2$ and the lift $4,1,3,7,7,3,1$.
Direct multiplication gives $PE-GR=-13X^5(1+X)$, confirming the sign and the entry outside the centered interval.

### Source evidence and limits

I found the cited evidence sufficient for the uses below.
I used the retained source inspections for the Mahler convention, centered Jensen, Smyth's threshold, the discriminant estimate, the unramified ring, symmetric polynomials and the Gaussian translate inequalities at their recorded depths.
I checked the cited pages of Sut19 and GGI05 directly, including the basis arguments, and the two Hensel statements in the retained The26b HTML.
I accepted the complete ring and lifting results at statement and applicability level.
I did not re-audit the construction of the ring, the referenced algebra chapter or the full upstream proof chains.

I checked the selected decisions and the relevant earlier findings for the versions below.
With the assessment sections excluded and one final LF, the eleven mathematical bodies with recorded review hashes matched those hashes.
For C904 v55 and v10 I checked the actual index and approximation arguments against the versioned bindings in [R562 v1685](Yin_R_G0562_v1685.md#finding) and [R562 v1309](Yin_R_G0562_v1309.md#finding).
The record and deficit inputs have the coverage recorded in [R1890](Yin_R_G1890_v1.md#finding) and [R2817](Yin_R_G2817_v1.md#finding).
The common shifts and initial rows use the scopes of [R2554](Yin_R_G2554_v1.md#finding), [R2221](Yin_R_G2221_v1.md#finding) and [R2861](Yin_R_G2861_v1.md#finding).
For the trace, circle and contextual comparisons I checked the relevant bindings in [R2871](Yin_R_G2871_v1.md#finding), [R2829](Yin_R_G2829_v1.md#finding), [R2906](Yin_R_G2906_v1.md#finding), [R2950](Yin_R_G2950_v1.md#finding), [R2951](Yin_R_G2951_v1.md#finding) and [R2866](Yin_R_G2866_v1.md#finding).

If $p\mid T$, the final sum in (7) vanishes everywhere and $T\ge pT_0\gg d^2/\log d$ on the records.
For the separate selection of C904 v310, all $d/2$ inverse pairs survive in $Y/P$, so either alternative there gives $\log d\ll e^{12H}$ on that selection.
Equation (2) alone permits slower growth when $\log(T_0/r)$ is sufficiently large.
The dependence in (6) is necessary in the indicated regime and supplies no converse lift or choice of prime.
This finding covers C992 v27 alone and gives no Task verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v27.md#statement) | I checked the finite hypotheses, joint cost, record quantifiers, uniformity and conclusions (1)–(6). |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0992_v27.md#origin) | I checked the two earlier comparisons and the change to unrestricted numerator support. |
| [Finding](#finding) | [Least grid](../../claims/Yin_C_G0992_v27.md#grid) | I checked the bilateral traces, full ideal, surviving poles, period criterion and (7) for every allowed multiple. |
| [Finding](#finding) | [Power collisions](../../claims/Yin_C_G0992_v27.md#collisions) | I checked both prime ranges, the power basis, ramification and the ordered count in (8)–(10). |
| [Finding](#finding) | [Common exponents](../../claims/Yin_C_G0992_v27.md#box) | I checked the height, shift set, determinant contradiction and simultaneous bounds in (11). |
| [Finding](#finding) | [Coset values](../../claims/Yin_C_G0992_v27.md#values) | I checked cancellation at every point, the common local scalar and inversion in (12). |
| [Finding](#finding) | [Period estimate](../../claims/Yin_C_G0992_v27.md#period) | I checked the common multiplier, density alternatives, constants and all asymptotic implications. |
| [Finding](#finding) | [Cyclic lift](../../claims/Yin_C_G0992_v27.md#differences) | I checked cyclic closure, the endpoints, the circle majorant and the constants in (4)–(5). |
| [Finding](#finding) | [Trace columns](../../claims/Yin_C_G0992_v27.md#columns) | I checked the translate dimension, strict threshold, support after descent and (6). |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0992_v27.md#example) | I checked irreducibility, repeated reduction, order seven, the traces, the lift and the signed numerator. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0992_v27.md#limits) | I checked the failure of (7) to detect support for multiples of the prime, the selection and the one-way implication. |
| [Finding](#finding) | [C992 v25 remainders](../../claims/Yin_C_G0992_v25.md#remainder) | I checked the integer remainder characterization used for context. |
| [Finding](#finding) | [C992 v26 intervals](../../claims/Yin_C_G0992_v26.md#statement) | I checked the support, modulus height and cost restrictions in the earlier implication (4). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima through the degree, reciprocity and the relative norm argument for every power. |
| [Finding](#finding) | [C992 v25 traces](../../claims/Yin_C_G0992_v25.md#trace) | I checked the series expansion, integrality, pole identity (6) and the two height conventions. |
| [Finding](#finding) | [C992 v10 periods](../../claims/Yin_C_G0992_v10.md#period) | I checked visibility of every distinct residue and the least period formula. |
| [Finding](#finding) | [C992 v10 discriminant](../../claims/Yin_C_G0992_v10.md#loss) | I checked the determinant step in (17) with all multiplicities less than the prime. |
| [Finding](#finding) | [C933 v233 deficit](../../claims/Yin_C_G0933_v233.md#statement) | I checked the absolute small-measure range in (1) and the sign of the polynomial discriminant deficit. |
| [Finding](#finding) | [C904 v55 index](../../claims/Yin_C_G0904_v55.md#index) | I checked (4)–(5) for arbitrary positive exponents and repeated residue classes. |
| [Finding](#finding) | [C904 v284 height](../../claims/Yin_C_G0904_v284.md#statement) | I checked the normalization in (1) for the integral pair before any cancellation. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the analytic division, prefix ranks and mean determinant lower bound (5). |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common one-variable relation and the dependence of both size estimates on the height. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for mass at most two and arbitrary retained indices. |
| [Finding](#finding) | [C147 v310 overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked the Gaussian normalization, inclusion of lattices and the change of scale. |
| [Finding](#finding) | [C147 v310 stages](../../claims/Yin_C_G0147_v310.md#stages) | I checked the mass budget and the choice of a single scale. |
| [Finding](#finding) | [C147 v310 excess](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the integrated excess for the early masses and the two classes of later pairs. |
| [Finding](#finding) | [C147 v310 cutoff](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked the finite truncation, averaging and translation of the shifts. |
| [Finding](#finding) | [C904 v10 approximation](../../claims/Yin_C_G0904_v10.md#cosets) | I checked the cube difference and division by the common divisor on the generators. |
| [Finding](#finding) | [C992 v1 kernel](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected roots, boundary imaginary part and Jensen step in (10). |
| [Finding](#finding) | [C992 v14 circle estimate](../../claims/Yin_C_G0992_v14.md#circle) | I checked the positive logarithm form for every positive scale, used here at twice the reciprocal prime. |
| [Finding](#finding) | [C904 v310 selection](../../claims/Yin_C_G0904_v310.md#statement) | I checked the selection in (1) and both alternatives of (2) for all inverse pairs. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure and leading term in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the electronic edition, Part I, §1.2, pp. 1–4. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on p. 169 used through C933 v35. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded extent of the inspection on pp. 169–175 and the endpoint qualification. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the Vandermonde estimate (33) of arXiv v2, §9, for both monic polynomials. |
| [Finding](#finding) | [Sut19 Lecture 12](../../literature/pdf/Sut19--lecture12.pdf#page=8) | I checked the order and squared index formulas in §12.4 of the lecture dated 16 October 2019. |
| [Finding](#finding) | [Bui15 U001](../literature/Bui15/Yin_U001.md#bui15-u001) | I checked the complete unramified ring, residue field and uniformizer on journal p. 246. |
| [Finding](#finding) | [The26b Theorem 59.32.3](../../literature/pdf/The26b/03QD--20261117.html#03QG) | I checked henselianity for the complete local ring in the retained 17 November 2026 text. |
| [Finding](#finding) | [The26b Theorem 59.32.4](../../literature/pdf/The26b/03QD--20261117.html#03QH) | I checked the implication from (1) to (2) for coprime blocks with repeated roots. |
| [Finding](#finding) | [Mil22 symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 in the Kea Books edition, pp. 99–101, with integer coefficients and two lists. |
| [Finding](#finding) | [RS17 Gaussian translates](../literature/RS17/readme.md#edition) | I checked the recorded uses of arXiv v3, Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3 on pp. 3–4 and 8. |
| [Finding](#finding) | [GGI05 Theorem B](../../literature/pdf/GGI05--arxiv-v1.pdf#page=3) | I checked the statement and basis proof for a transitive right action over an arbitrary field in arXiv v1. |
