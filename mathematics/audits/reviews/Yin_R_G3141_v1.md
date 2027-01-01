---
author: Yin
---

# Independent review of the nonreal root estimates in C1019 v7

## Finding

At 2027-01-01T02:51 UTC I found no mathematical gap in the full [working candidate](../../claims/Yin_C_G1019_v7.md#statement) for Sheng Yin.
The SHA-256 of the entire file was 1BA6AFCD1D1B66E9CC199F7DD162A03C115D7770743766FCF115AA1782C19773.
Estimate (2) holds uniformly for the real perturbations satisfying (1), including zero measure for the input lift.
The deduction of the positive gap under (3) uses the surviving root hypothesis, and (4) holds simultaneously for the stated integral perturbations on a tail of any shrinking strict record sequence.
The distinct point estimate (11) has the additional hypotheses (1).

I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I read the fixed candidate and the relevant mathematical bodies of its dependencies with assessment histories and selectors withheld.
I formed my initial findings before consulting the selected decisions, source evidence and earlier reviews at the interfaces below.
I received no proposer discussion or defense.
This finding concerns the intermediate claim only.

### Moments with multiplicities

Write $D=2N$ and $L=16K$.
The lift is monic reciprocal with constant coefficient one, and the two lifts at each trace contribute precisely $\rho_i$ to the total logarithmic measure.
A trace at either endpoint gives a double lift per occurrence and contributes zero.
The bound on the number of marked indices follows by summing $\rho_i>1/L$ with multiplicities.
Conjugation preserves this selection.

I checked the calculation in C1019 v5 (6) independently of the composition hypotheses there.
At level $a$ retain each root of multiplicity at least $a$ once.
This is a union of complete sets of conjugates, with a squarefree monic integral polynomial of degree $d_a$ and absolute discriminant at least one.
For $r=1-1/D$, $M_\beta=\max(1,|\beta|)$ and $w_\beta=\beta/M_\beta^2$, put $v=w_\beta\overline{w_\gamma}$.
The difference $|1-rv|^2-r|1-v|^2=(1-r)(1-r|v|^2)$ is nonnegative.
Across the circle $|1-v|=|\beta-\gamma|/(M_\beta M_\gamma)$, and on the same side the squared excess is $(1-|w_\beta|^2)(1-|w_\gamma|^2)$.
Expanding the negative logarithms at $r<1$ gives the squared layer moments with weights $r^j/j$ by absolute convergence.
The diagonal costs at most $d_a\log D$, and the ordered off-diagonal product bounds the remaining cost by $d_a(d_a-1)|\log r|/2+2d_a\mu$.
Since $\sum_a d_a=D$, $|\log r|\le 1/(D-1)$ and $r^D\ge1/4$, Cauchy–Schwarz across at most $l$ layers gives $\sum_{j\le D}|p_j|^2/j\ll lD\log D$ with an absolute constant.

The reversed polynomials agree modulo $z^{N-b}$ and are units at zero, so applying $z\,d/dz$ and dividing gives equality of the positive power sums through $N-b-1$.
Both constant sums are $N$, including any zero roots.
The test degree $2L+2\le34K<N-b$ leaves the full margin needed for (5).
The prescribed vanishing removes the nonreal roots on one side and the marked traces on the other, regardless of their orders.
Each removed pair of lifts costs at most two in the folded sum.
Each retained exterior lift costs at most $e^{j\rho_i}-e^{-j\rho_i}\le2j\rho_i e^{j/L}$, and $j/L\le 2+2/L$.
Thus every nonconstant mode has error $O(\mu L)$ relative to $p_j$, and the constant mode loses at most $\mu L$.

Because $C_j(2\cos t)=2\cos jt$, the coefficient of $C_j$ in $qJ^2$ for $j>0$ equals the complex Fourier coefficient at $j$.
Each coefficient of $qJ^2$, including the mean, is bounded by $9\int J^2\,d\omega$.
Cauchy–Schwarz with $\sum_{j\le2L+2}j=O(L^2)$ gives an error multiplier $O(L\sqrt{lN\log(2N)}+\mu L^2)$.
Under (1) this is $O((c+c^2)N)$, so a single absolute choice of $c$ suffices for all three tests.

### Real mass and exceptional points

A conjugate pair imposes at most two real conditions, so at most $K+\mu L$ orthonormal vectors are lost.
For $4-x^2=2-2\cos(2t)$ the integrals of the weighted basis squares are two except for $j=1$, where the integral is one.
In units of $N$ the lower bound after projection and (5) is
$$
2L+1-4(K+\mu L)-(L+1)/8\ge L.
$$
The sum of squared evaluations on the segment is at most $1+2L$, and all real roots outside it make nonpositive contributions.
This gives at least $N/12$ roots in the segment counted with multiplicity.

For the polynomial $T$ one has $m\le K-1+\mu L$ and $|T|\le 3^m$ on the segment.
The lift $z^2-uz+1$ shows that the mean logarithm of $|x-u|$ is nonnegative even for complex $u$ or an endpoint.
Division by $\max(1,|u|)$ loses at most $\log 4$ when $|u|\le4$, and otherwise the normalized distance is at least $1/2$.
The logarithmic mean inequality gives $\int T^2\,d\omega\ge4^{-2m}$ without a separation factor.
Using $9-x^2$ in (5) gives (6) with $c_2=(5-1/8)/9=13/24$.
This forces positive weighted mass even if many real roots of $F$ are shared with $B$ or arbitrarily close to zeros of $T$.

### Sublevels on the whole segment

At a root the residue of $v'$ is the signed difference of multiplicities in $F$ and $B$.
Multiplication by $T^2$ removes every pole due to $B$ and every nonreal pole, including coincidences with any signed difference.
Polynomial division leaves the real residues $T(y)^2$ per occurrence and a polynomial of degree at most $2m-1$, zero when $m=0$.
For $p=2m+1$ the derivative of order $p$ of $(x-y)^{-1}$ is $-p!/(x-y)^{p+1}$ on both sides.
Consequently (6) gives
$$
-D_0^{(p)}(x)\ge p!N(13/24)4^{-2m}5^{-(p+1)}\ge p!N\,50^{-p}.
$$
The sign is uniform on every interval used for differencing.

Either sign of $1-F/B$ in the sublevel set gives $1-\epsilon<F/B<1+\epsilon$ and $|v|\le2\epsilon$.
The boundary polynomials $Q\mp\epsilon B$ both have degree $N$ even under arbitrary rescaling of $B$.
Together with the excluded zeros and the endpoints they leave $O(N)$ components.
Repeated Rolle gives at most $p$ distinct zeros of $D_0$ in each.
On each sign interval $v'$ has that weak sign by continuity through any extra zeros of $T$.
Even for decreasing $v$, the integral of $|D_0|$ over a closed subinterval is at most $9^m$ times the absolute endpoint difference of $v$.

For length $u$ set $a=u/(p+1)$.
The forward difference integrates $D_0^{(p)}$ over a cube of side $a$.
Integrating also over the first interval of starting positions and using the binomial coefficients gives
$$
p!N\,50^{-p}a^{p+1}\le 2^p\int |D_0|\,dx\le 2^p\,4\cdot9^m\epsilon.
$$
Here $9^m=3^{p-1}$, so taking the $(p+1)$-st root costs an absolute factor after dropping $p!N$.
Taking the supremum over closed subintervals and summing at most $p+1$ pieces per component gives the length estimate in (8).

For a set of length $s>0$ the two endpoint strips of width $s$ have mass $O(\sqrt s)$, and the remaining density is $O(s^{-1/2})$.
Absolute continuity handles zero length.
Thus the angular estimate has prefactor $O(\sqrt N(p+1))$ and exponent $1/(2(p+1))$ before weakening.
Since $p+1=2(m+1)\le2(1+16\mu)K$ and $K\le\sqrt N$, (8) follows even at the singular endpoints.

### Curvature and integration

For real $x$ off the excluded roots, a nonreal pair contributes the negative real parts of inverse squares to the second derivative of $\log|F|$.
Every term from $-\log|B|$ is bounded above by its absolute value.
This gives $v''\le-L(x)+D_2(x)$ even at points close to a common root.
At a common real root the multiplicity in $F$ enters $L(x)$ and that in $B$ enters $D_2(x)$, while at a common nonreal root both enter $D_2(x)$.
Each real root in the segment contributes at least $1/16$ to $L(x)$, so $L(x)\ge a_0N$.

Put $r_u=\sqrt{2m_u/(a_0N)}$.
On $E$ the sum of the terms $\min(1,r_u^2/|x-u|^2)$ is at least one.
Each integral is at most $4r_u$ by projection onto $\Re u$ and integration on the two sides of distance $r_u$.
This proves (9) with the endpoint loss just checked, even when imaginary parts go to zero or many poles cluster at an endpoint.
Clearing the quadratic denominators at the positive threshold gives a nonzero polynomial of degree at most $2(K-1)$ by decay at infinity.
The empty list gives $E=\varnothing$.
Every real zero of $B$ in the segment lies in $E$, and the boundary count limits the number of additional pieces to $O(K)$ in total, with isolated points harmless.

Off $E$ one has $v''\le-L(x)/2$.
Each interval of length $\ell$ cut out by distinct real roots of $F$ has a root at one end, including the two possible outer intervals.
Thus the curvature bound uses $\lambda=\tfrac12\max(a_0N,\ell^{-2})$ on each remaining piece.
A decreasing derivative with slope at most $-\lambda$ spends length at most $2\sqrt{\epsilon/\lambda}$ in the central band $|v'|\le\sqrt{\lambda\epsilon}$.
On either side the band $|v|\le2\epsilon$ costs at most $4\sqrt{\epsilon/\lambda}$, including on the branch with negative derivative.
Summing once per original interval costs $O(\sqrt\epsilon\sum\ell)$, and the extra pieces cost $O(K\sqrt{\epsilon/N})$.
Since $\sum\ell\le4$, the endpoint estimate gives the exponent $1/4$ in (10).

The identity $1-F/B=-Q/B$ gives the required logarithmic integral almost everywhere.
The sublevel indicator is Borel on the product of the segment with the nonnegative half-line after the finite exclusions.
Both measures are $\sigma$-finite, so nonnegative integration applies before finiteness is known.
The cost through $\log 2$ is bounded, and (10) gives an integrable tail off $E$.
On $E$ the cost through $4C_4K\log(2N)$ is at most this cutoff times (9).
Beyond it the integral of $N^2e^{-t/(C_4K)}$ is $C_4K/(16N^2)$.
This proves (2) with absolute constants.

### Tests of the range

For $Q=C_N$ and $B=M>2$, the quotient integral is $\log M$ because $|Q|\le2$ on the segment and $Q^\sharp=z^{2N}+1$.
All $N-1$ critical points of $C_N$ are interior with values $\pm2$ by the cosine formula, so $F$ has simple roots and at most two real roots.
Thus $K\ge N-1$ excludes this unbounded example from (1).
For $N=2$ the required degree margin is already impossible.
In general (1) forces $N\ge100$.
At the other extreme $Q=(X-2)^N$ gives $l=2N$ and fails the first restriction for small absolute $c$.

For $Q=C_n^2$ and $B=-4$, the lift is $(z^{2n}+1)^2$.
The shifted polynomial has roots at both endpoints and double roots at the $n-1$ interior extrema of $C_n$, accounting for all $2n$ roots.
Here $K=1$, $W=0$ and $T=1$, and (1) holds for large $n$.
The quotient integral equals $\log4$ since $|Q|\le4$ and the lift has measure zero.
For an exceptional root of multiplicity $r$ at an endpoint, (9) allows angular cost of order $(r/N)^{1/4}$ up to saturation.
The proof keeps this loss and needs no lower bound for distances between poles.

### The arithmetic gap

Write $s=1+b+h$ and $D_N=\log(2N)$.
Then $K\le s$ and $W\le s-1$ with repetitions included.
Under (3), the ratio of $s$ to $\sqrt{N/(lD_N)}$ is $O_A(D_N^{-1/6})$ for large $N$, and $b+100K=o(N)$.
The nonconstant term on the right of (2) is bounded up to an absolute factor by $s^{3/2}D_N N^{-1/4}=O_A(1)$.
For integral $B$ the finite coefficient maxima of the pair are one by monicity of $P$.
On the circle the monomial factors in the lifts have modulus one, so the pair height is $H=\mu+\int\log^+|B/Q|\,d\omega$ even with common roots.

In C904 v309 take the coefficient field $\mathbb Q$, numerator $B^\sharp$ and denominator $P$.
The signed order is $\operatorname{ord}_\alpha P-\operatorname{ord}_\alpha B^\sharp$ and its positive part is constant on each rational orbit.
The surviving root is nonzero since $P(0)=1$, and its modulus excludes torsion.
Taking each nonempty positive order class once gives a nonconstant monic integral divisor of $P$ because the classes are disjoint unions of whole conjugacy orbits of algebraic integers.
I checked the selection in (7) through the common shifts, the row relation and the minima of orders.
For rational coefficients the nonzero relation $B^\sharp V=PU$ preserves the difference of the two orders even with a common multiplier.
Clearing scalar denominators preserves each order, and the positive part of the difference selects full order vectors and vanishes on the zero vector.
The common box and row bounds give $Z\ll e^{12H}$ in C147 v303 (2), hence the lower bound $\gg(1+H)^3 e^{-36H}$ by monotonicity of $\log(2+Z)/Z$.
This use of C904 v309 is independent of its separate bounded length theorem.

Additivity and nonnegativity on the integral quotient transfer the gap to $P$ when $H=O_A(1)$.
Measures above $1/4096$ already have an absolute lower bound.
For bounded $N$, the coefficient at distance $i$ from the leading term has modulus at most $2\binom{2N}{i}$ at the ceiling $\log2$, so only finitely many positive measures below the ceiling occur.

### Strict records and the short Gram determinant

The strict drop excludes a lower degree positive factor and a removable zero.
On a shrinking sequence the bounded degree argument forces $d\to\infty$.
Irreducibility gives simple nontorsion roots, and below the strict Smyth threshold reciprocity gives inverse pairs without fixed points.
The basis $1,C_1,\ldots,C_N$ recovers the monic integral trace of degree $N=d/2$.
For any positive integer $j$, if $L_0=\mathbb Q(\alpha^j)$ were proper in $\mathbb Q(\alpha)$, all extensions of a given embedding of $L_0$ would have the same modulus on $\alpha$.
The norm $\gamma$ down to $L_0$ would have total logarithmic measure $\mu/[L_0:\mathbb Q(\gamma)]>0$ in smaller degree, contradicting the strict drop.
This checks the full power hypothesis.

The numerator in C904 v333 is $B^\sharp$, of span $2b<d$ since both extreme coefficients are the leading coefficient of $B$.
It cannot vanish at any root of the irreducible $P$.
Over a splitting field its surviving fraction is one and every embedding gives the same circle integral $I$ as in (2) of the candidate.
The mixed estimate uses a nonzero integral resultant here, so its normalized logarithm is nonnegative.
In C904 v333 (2) and (11), take $R=3$ and $q=2b/d$.
The signed contribution $2\mathcal E(h_R)+(3-q)\delta_R-(1+q)\mu$ is at least $(2/3)X_R-2\mu$.
The fixed penalty estimate gives $X_R\asymp G$, and C933 v226 (3) gives $G\gg k\asymp\mu^{-1/3}$ for $k\sim(2/\mu)^{1/3}$ even.
Its $\gamma_{2d}$ subtracts exactly $2\mu$ after division of the log determinant by $d$.
Thus $4I\ge (2/3)X_R-2\mu$ implies $I\gg G$ on one tail independent of the numerator, including constants.

For the upper bound $AV=0$ is ordinary evaluation, and the last $d$ rows $V_1$ are upper triangular with diagonal one.
The simple-root Vandermonde gives $|\det A_0|^2=|\operatorname{disc}P|\ge1$.
Writing $A_0^{-1}A=(I,C)$ gives top block $-CV_1$.
For upper row set $J$ and lower row set $S$ with $|J|+|S|=d$, both complementary expansions reduce up to sign to $\det C_{J,S^c}$ after removing the two block determinants.
Consequently
$$
\det(V^*V)=\det(I+C^*C)=\det(I+CC^*)=\det(AA^*)/|\det A_0|^2.
$$
The middle equality follows from the singular values, including zeros.
The product of squared row norms bounds the last quotient by $(2d)^d e^{(4d-2)\mu}$, whence $G\le\log(2d)+(2-2/d)\mu$.

If (1) fails, $l=1$ gives either $s\gg\sqrt{N/D_N}$ or $N\le b+100K\le101s$.
Either suffices since $G=O(D_N)$.
Otherwise $G\to\infty$ absorbs the absolute additive constant in (2), giving (11).
Cauchy–Schwarz gives $W^2\le(K-1)(b+h)$.
Also $G/D_N\ll K\min(1,\sqrt{W/\sqrt N})\le s^{3/2}N^{-1/4}$.
Raising to the power $2/3$ gives $N^{1/6}$ and the second lower bound in (4) has factor $\mu^{-2/9}$.
The case $W=0$ would contradict (11) on this tail.
There is no assertion that a shift with few nonreal roots exists.

### Evidence and limits

All six directly used fixed claims select proved decisions covering the steps used here.
For C1019 v5, C933 v35, C1019 v1, C904 v309, C904 v333 and C933 v226 respectively, the byte prefixes through the final mathematical newline have lengths 16944, 27255, 40795, 18067, 27384 and 17267.
Their SHA-256 values match the working inputs identified in the eight earlier findings bound below.
I checked the relevant reasoning and binding scopes and found no unresolved dependency at these interfaces.

I found the source evidence adequate at the cited scope.
Den09, arXiv 0905.0604v1, Section 1, pages 1–2 supplies the probability convention.
The one-variable sum follows by removing the monomial at zero and using Hay59, TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2), including boundary zeros and $\log|a|$.
Tao11, preliminary edition, Theorem 1.7.15 on pages 200–201 supplies both integration orders.
Mat96, Russian original, pages 416–417, Lemma 4 gives ordinary powers at multiplicity one.
Smy71, published edition, page 169 applies to the monic irreducible minimizer with $e^\mu<\theta_0$ and root different from zero and one.
I used the retained source inspections and the established upstream estimates at the specified interfaces.
I did not re-audit the original publications or the complete proofs of all earlier claims.
This review makes no Task determination and supplies no construction of shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1019_v7.md#origin) | I checked which restrictions on the original trace are absent from this argument. |
| [Finding](#finding) | [C1019 v7](../../claims/Yin_C_G1019_v7.md#statement) | I checked the full hypotheses, measure convention, uniformity and conclusions (1) through (4). |
| [Finding](#finding) | [Trace moments](../../claims/Yin_C_G1019_v7.md#moments) | I checked the power sums, folded layers, multiplicity cost and the quadratic form bound in (5). |
| [Finding](#finding) | [Real roots](../../claims/Yin_C_G1019_v7.md#real) | I checked the loss of dimension, the real count and the normalized product lower bound in (6). |
| [Finding](#finding) | [Small values](../../claims/Yin_C_G1019_v7.md#sublevel) | I checked all residues, the odd derivative, the difference integral and both exponents in (8). |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G1019_v7.md#curvature) | I checked (9), (10), both endpoint intervals and the integrated bound (2). |
| [Finding](#finding) | [Integral changes](../../claims/Yin_C_G1019_v7.md#integrality) | I checked the pair height, surviving pole classes, record substitutions, (11) and both degree bounds. |
| [Finding](#finding) | [Short determinant](../../claims/Yin_C_G1019_v7.md#gram) | I checked the block identity, complementary minors, discriminant and exact upper loss. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm with Haar probability. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen at radius one and logarithmic integrability at boundary zeros. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorem 1.7.15 for the nonnegative distribution integral on two sigma-finite spaces. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the specialization of Lemma 4 with all multiplicities one. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the record reduction. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published proof inspection and the coefficient lemma qualification. |
| [Finding](#finding) | [C1019 v5 conventions](../../claims/Yin_C_G1019_v5.md#statement) | I checked the degree and multiplicity conventions for the layer calculation. |
| [Finding](#finding) | [C1019 v5 (6)](../../claims/Yin_C_G1019_v5.md#coefficients) | I checked the first inequality directly for the current lift with variable multiplicities. |
| [Finding](#finding) | [C1004 v5](../../claims/Yin_C_G1004_v5.md#moments) | I checked the reflected distance and the diagonal and off-diagonal costs layer by layer. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked finiteness at fixed degree, strict decrease, irreducibility, reciprocity and the norm descent for every power. |
| [Finding](#finding) | [C1019 v1](../../claims/Yin_C_G1019_v1.md#records) | I checked the conversion to a unique monic integral trace of half the degree. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the normalized pair for one variable over the rationals. |
| [Finding](#finding) | [C904 v309 (7)](../../claims/Yin_C_G0904_v309.md#orders) | I checked the invariant positive orders and the product of all nonempty classes taken once. |
| [Finding](#finding) | [Common shifts](../../claims/Yin_C_G0904_v309.md#box) | I checked the row norm contradiction and the height cost of the presentation. |
| [Finding](#finding) | [Integer rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked (6) for the rational presentation after scalar normalization. |
| [Finding](#finding) | [Signed orders](../../claims/Yin_C_G0904_v309.md#minima) | I checked preservation of the order difference through a common factor. |
| [Finding](#finding) | [Whole classes](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the order vector selection and the exponential dependence on the height. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the mass bound and determinant normalization used for the common shifts. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#translates) | I checked the nonzero relation from the retained rows and its height. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked the shift estimate for mass at most two and at most twice the support size in selected rows. |
| [Finding](#finding) | [C147 v303 (2)](../../claims/Yin_C_G0147_v303.md#statement) | I checked the common specialization and the nonempty selection of complete nontorsion order classes. |
| [Finding](#finding) | [C904 v333](../../claims/Yin_C_G0904_v333.md#statement) | I checked the short numerator estimate with surviving fraction one and span below the degree. |
| [Finding](#finding) | [Mixed estimate](../../claims/Yin_C_G0904_v333.md#mixed) | I checked the degree cost and the nonzero resultant in this integral case. |
| [Finding](#finding) | [Surviving embeddings](../../claims/Yin_C_G0904_v333.md#products) | I checked (2) with every conjugate active and the same numerator at all embeddings. |
| [Finding](#finding) | [Fixed penalty](../../claims/Yin_C_G0904_v333.md#scale) | I checked (11) at penalty three with the signed measure loss retained. |
| [Finding](#finding) | [C933 v212 majorant](../../claims/Yin_C_G0933_v212.md#statement) | I checked the density cap and the energy and mean terms in the signed estimate. |
| [Finding](#finding) | [C933 v212 (7)](../../claims/Yin_C_G0933_v212.md#records) | I checked the fixed penalty comparison to the same short Gram determinant. |
| [Finding](#finding) | [C933 v226 (3)](../../claims/Yin_C_G0933_v226.md#records) | I checked the record assumptions, the coefficient columns and the scale of the lower bound for the determinant. |
| [Finding](#finding) | [C933 v226 comparison](../../claims/Yin_C_G0933_v226.md#lengths) | I checked the invocation of C933 v181 for the lower bound at twice the degree. |
| [Finding](#finding) | [C933 v181 (7)](../../claims/Yin_C_G0933_v181.md#statement) | I checked the full power hypotheses and the implication for the even integer parameter. |
| [Finding](#finding) | [Gram increments](../../claims/Yin_C_G0933_v181.md#shifts) | I checked nonnegativity and nesting of the prediction losses. |
| [Finding](#finding) | [Prediction bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked the deduction of the linear lower bound from (7). |
| [Finding](#finding) | [C1019 v5 decision](../../claims/Yin_C_G1019_v5.md#decision-outer-denominator) | I checked selection of the coefficient argument including the multiplicity estimate. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked coverage of the record definition and power descent. |
| [Finding](#finding) | [C1019 v1 decision](../../claims/Yin_C_G1019_v1.md#decision-fixed-point-gap) | I checked the selected record section containing the trace conversion. |
| [Finding](#finding) | [C904 v309 decision](../../claims/Yin_C_G0904_v309.md#decision-rational-divisors) | I checked selection of the quantitative pole class proof. |
| [Finding](#finding) | [C904 v333 decision](../../claims/Yin_C_G0904_v333.md#decision-conditional-products) | I checked selection of the short span consequence. |
| [Finding](#finding) | [C933 v226 decision](../../claims/Yin_C_G0933_v226.md#decision-budget) | I checked the adopted normalization and lower estimate in (3). |
| [Finding](#finding) | [R3130](Yin_R_G3130_v1.md#finding) | I matched the reviewed C1019 v5 input and checked the variable layer argument. |
| [Finding](#finding) | [R3131](Yin_R_G3131_v1.md#finding) | I matched the same input and checked the reflected discriminant estimate. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the C933 v35 input and checked the record and norm descent coverage. |
| [Finding](#finding) | [R3113](Yin_R_G3113_v1.md#finding) | I matched the C1019 v1 input and checked the trace basis argument. |
| [Finding](#finding) | [R3114](Yin_R_G3114_v1.md#finding) | I matched the same input and checked the reciprocal pairing and trace degree. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I matched the C904 v309 input and checked the order selection and its separate source scope. |
| [Finding](#finding) | [R2938](Yin_R_G2938_v1.md#finding) | I matched the C904 v333 input and checked the positive logarithm and fixed penalty deductions. |
| [Finding](#finding) | [R2806](Yin_R_G2806_v1.md#finding) | I matched the C933 v226 input and checked the hypotheses and determinant comparison. |
| [Finding](#finding) | [C917 v140](../../claims/Yin_C_G0917_v140.md#statement) | I checked the simple real root and endpoint hypotheses for comparison only. |
| [Finding](#finding) | [Critical levels](../../strategies/Yin_S_G0083.md#inverse) | I checked the repeated root motivation as context only. |
| [Finding](#finding) | [Individual scope](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation solely to identify the scope of the comparison. |
| [Finding](#finding) | [Joint objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted quantifiers with the intermediate conclusions. |
