---
author: Yin
---

# Independent review of integral corrections on a slit disk

## Finding

I found no mathematical gap in the full [statement and proof of C1032 v6](../../claims/Yin_C_G1032_v6.md#statement) under the stated hypotheses.
The result gives necessary conditions for univalence on the specified slit domains and the asserted existence on each smaller centered disk.
This is an intermediate proof review with no Task verdict.

I completed this review at 2027-01-01T17:36 UTC as an isolated Codex reviewer for Sheng Yin with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1032_v6.md` at SHA-256 `1ACBE6270509ED1B7499DBE601D6B57AA6AD3711AF065D207B914DB9C114FE80`.
I first read the candidate and the relevant mathematical bodies with assessment histories withheld and formed my findings before consulting prior decisions, source inspections or review findings.
I then checked the cited versions and the specific interfaces below, including the norm calculation located after the historical decisions in C231 v1.
The earlier reviews supply context for those inputs.
I checked the v6 reasoning independently.

### The germ and the two domains

The root formula gives $0<B\le\mu$.
Irreducibility and positive measure exclude the fixed points of inversion, so inverse pairs give even degree and leading coefficient one for the powered products.
Full degree makes each power orbit simple, and the respective measures $2\mu$ and $4\mu$ separate the two irreducibles.
Every zero remains simple and nonzero under $X\mapsto X^N$.
Thus $X^{2k}D(X^N)$ cannot be a polynomial square, ensuring a first remaining coefficient $a_m$ for every polynomial subtraction.

The identity $P_{2j}(X^2)=P_j(X)P_j(-X)$ first gives $P_2=P_1+2F$ with integral $F$ by reduction modulo two.
The two cross terms inside the factor $2$ in the next product agree modulo two, giving $P_4-P_2=4C$ with $C(0)=0$.
The binomial difference in C1032 v1 gives integral $4^j\binom{1/2}{j}$, and $C/P_2$ has integral coefficients and positive order.
This checks the product independently of the separate hypotheses on the trace in that version.

A lift of a removed ray under the power map is removed in $U_N$, and the smallest initial modulus is $e^{-4B/N}$.
Radial contraction permits the logarithm on $U_1$.
Local continuation at every regular boundary point, the bound $|H|=|D|^{1/2}$ and conjugation symmetry give the asserted radial convergence and real Fourier coefficients.
On the inner disk each of the $2d$ factors has modulus at most two.
The derivative estimate uses a circle of radius $\rho-r$ strictly inside that disk at every center of modulus less than $r$.
For fixed $r<\rho$, the resulting derivative bound tends to zero with $k$.
The pole separates distinct nonzero points in the smaller disk by $|X-Z|/|XZ|>r^{-2}|X-Z|$, and only zero maps to infinity.
The delay can depend on $r$.

### Area, radial limits and constants

The simple pole at zero exhausts the preimages of infinity.
For $0<v<\rho$ the argument principle gives winding number zero or $-1$ off the image curve and exactly $-1$ on the entire image of the outer annulus with the slits removed.
In the signed integral of C1032 v5 the kernel $1/|w-z|$ is locally area integrable with a uniform bound on its integral over the bounded disks used there.
Angular averaging gives the inner integral $\pi\bar w$ for $1/(w-z)$.
Laurent orthogonality then gives signed area $\pi(-v^{-2}+\sum_{j\ge1}j|a_j|^2v^{2j})$.
Injectivity and the Jacobian $|f'|^2$ count the outer image once, even if the annulus has several components.
Consequently $J+\sum_{j\ge1}j|a_j|^2v^{2j}\le v^{-2}$ with the same $J$ for every $v$.
Monotone convergence gives (7).

I use every field embedding into $\mathbb C$, including the real ones, on the same slit domain.
The first nonzero index $m$ is unchanged by each embedding.
For a field of degree $s$, multiplication gives $(m\rho^{2m+2})^s|\mathrm N(a_m)|^2\le1$.
The nonzero integral norm gives the first bound of (3) without requiring an individual lower bound on each conjugate.

In polar coordinates the mean of $\int_\rho^1 |f'(r\zeta)|^2r\,dr$ is $J/2$ because $d\nu=d\theta/(2\pi)$.
For almost every direction the energy on the entire radial segment from $\rho$ to the unit circle is finite.
Cauchy–Schwarz with the reciprocal weight gives the logarithm in (8) and the Cauchy criterion at one.
At $\rho$ the interior series and Fatou's inequality give $\|h(\rho\,\cdot)\|_2^2\le T/m$ despite missing directions.
The pole and linear differences cost $\rho^{-1}-1$ and $|a_1|(1-\rho)$.
Writing $u=|a_1|\rho^2$, the latter cost is $\rho^{-1}u(\rho^{-1}-1)$.
Combining $\sqrt{T/m}+\sqrt{tJ/2}$ by Cauchy–Schwarz and using $T+J\le\rho^{-2}(1-u^2)$ gives the scalar product in (3) with the unit vector $(\sqrt{1-u^2},u)$.

The logarithmic inequality yields $1/m\le3t/\log 2<(9/2)t$.
For $t\le1/100$ the radicand divided by $t$ is at most $5+100/99^2<81/16$, and $(100/99)(1/10+9/4)=235/99<5/2$.
For $t\le1/18$ the function $\log x-(x+1)/9$ is concave and positive at $2$ and $27$ using the stated integral lower bounds for $\log 2$ and $\log 3$.
Thus $m\ge28$.
I obtain $49/729-(1/28+1/36+1/289)=388/1474767>0$, which gives the strict upper bound $1/3$.

### Rational powers and the first two coefficients

Clearing the denominator extends the power identity from the germ throughout the connected slit domain.
Almost everywhere the radial identity gives the difference of two integrable polynomial log moduli divided by $q$.
The mean of $\log|h^*|$ is bounded above by $\log\|h^*\|_2$ by concavity applied to the square, and $A(0)=1$ gives $\mathrm m(A)\ge0$.
Thus (9) gives $\|h^*\|_2\ge\exp(-\mathrm m(C)/q)$, incompatible with (4) as $t\to0$ for bounded $\mathrm m(C)/q$ even with varying $q$.

The application to C1029 uses its corrected v5 assembly with the choices of v1, (1)–(2).
The v1 assessment is open over a uniform estimate on a regular term at a moving root.
The germ at zero uses only the retained congruence $A=L^n+2nP^nJ_*$ with $J_*(0)=0$ and $L(0)=P(0)=1$.
For the chosen power of two $n$, the scalar $(2n)^j\binom{1/n}{j}$ has valuation $j-v_2(j!)\ge1$ at two for $j>0$, and the root recursion divides by a unit at every odd prime.
Substitution is coefficientwise finite, and division by $P$ preserves integrality.
The new delay gives order $m$ and the denominator $P^n$ costs exactly $\mu$ after division by $n$.
This exclusion presupposes a continuation to a domain satisfying the radial hypotheses.

For $L=0$ and $k\ge2$ the power identity gives mean log modulus $3\mu$ by invariance of probability arclength under the power map.
This forces $\|h^*\|_2\ge e^{3\mu}>1$, contradicting (4) for $t\le1/100$.
For $L=0$ and $k=0,1$, (10) retains exactly the constant and linear Taylor terms, including $H'(0)$ when $k=0$ and $N=1$.
The bound $|a_1|\le e^{2t}<2$ gives $\|Q\|_2\le\sqrt2$ in this range at $t\le1/100$.
The nonzero integral polynomial $X^{2k}D(X^N)-Q^2$ has circle $L^1$ norm at least one by coefficient extraction.
Its factorization $h^*(h^*+2Q)$ gives an upper bound $1/16+\sqrt2/2<1$.
A free constant in $L$ translates the image, and its linear term can change $a_1$.

### Fourier comparison and finiteness

Bessel's inequality bounds the squared distance sum by $\|H^*\|_2^2$.
If all $b_j$ were integers, only finitely many could be nonzero.
The normalized kernel in the candidate has mass one and tends uniformly to zero off any neighborhood of one.
Convolution therefore recovers the bounded difference $H^*-V$ at every regular point, where its zero Fourier coefficients force it to vanish.
The resulting Laurent identity $V^2=D$ contradicts the odd multiplicity at a nonzero root.

Summing the $N$ rotations selects precisely $i=k+Nj$ for every integer $j$, including negative $j$, with coefficient $b_j$.
For integral $Q$ the sum of squared distances is unchanged by subtraction and bounded by $\|h^*\|_2^2$.
Squaring (4) gives $N\Delta(P)^2\le25B$.
Strict norm below $1/2$ places each coefficient within that distance of its prescribed center.
Square summability makes the rounded support finite, and a polynomial requires zero entries at negative indices and the two Taylor values of (10) at indices zero and one.

For algebraic integer corrections the branch is common to all embeddings because $P$ is rational and the germ is fixed.
Every conjugate of a coefficient of $Q$ is therefore in the same open disk of radius $1/2$ when the norm condition holds at every embedding.
In the normal closure every conjugate of a difference of two such values has modulus less than one.
Its integral norm forces equality, so $Q$ is rational integral.
One embedding would not justify this step.
Both ranges in (4) give the simultaneous strict bound needed here.

For fixed $P$, either $N<400B$ or $N\le25B/\Delta(P)^2$.
For fixed $N$ choose a nonintegral $b_j$ and let $k$ tend to infinity through hypothetical admissible delays.
Eventually $i_k=k+Nj\ge2$ and $r_k=e^{-1/k}>\rho$.
The selected inner coefficient of $Y$ is $e^{-1}b_j(r_k^N)$, and the pole contributes zero at this frequency.
After division in (12) the disk for every conjugate of $\ell_{i_k}$ has center tending to $b_j$ by bounded convergence and radius at most $\rho^{-1}/(\sqrt{2k}(1-r_k^{i_k}))$ tending to zero since $r_k^{i_k}\to e^{-1}$.
The difference argument applies separately in each field, so eventually these are rational integers converging to a noninteger.
Finally for fixed $P,N,k$, taking $r=e^{-1/i}$ in (13) leaves $1-e^{-1}$ on the coefficient side and a bound tending to zero uniformly in $L$.
A fixed intermediate radius bounds the remaining positive indices.
This proves finiteness modulo constants for $L\in\mathbb Z[X]$.

### The interval and the degree-ten example

For a single exterior root $\alpha>1$ the remaining factor $E$ has a positive square root along $[0,1)$.
On the upper lip of $(a,b)$ the first linear factor approaches the negative axis from below, giving $H_+=-{\rm i}\sqrt{-D}$ and $H_-={\rm i}\sqrt{-D}$.
Beyond $b$ both signs change, and the equal limits select the same local analytic branch.
In the punctured annulus the upper edge runs from $a$ to $b$, so the outer integral minus the inner one equals the negative of the upper minus lower jump integral.
The end arcs contribute $O(\varepsilon^{3/2})$ for each fixed $j$ since $a>0$, and bounded convergence applies on the straight edges.
The inner coefficient is zero for $j<0$ and $u_j$ otherwise.
The outer term $R^{-j}b_j(R)$ tends to $b_j$ even with circle zeros.
This gives the positive sign and factor $1/\pi$ in (14).

Averaging $1/x$ places successive ratios in $[e^{2B},M]$ with $M=e^{4B}$.
Growth in one direction and decay in the other give a first crossing of $1/(1+M)$ at an integer index.
The value is strictly below $M/(1+M)$ there, proving (6) by integrality of $u_j$.
Since $t\le4\mu$, (5) would force $\Delta(P)\to0$ uniformly in admissible $N$ on shrinking inputs, contradicting the lower bound tending to $1/2$ in (6).

For the degree-ten polynomial I checked the trace identity and the quintic values $-1,3/32,-1,3,-1,159$ in the stated order.
Modulo two there is no linear factor and the remainder modulo $u^2+u+1$ is $u$, proving irreducibility.
Four trace roots are interior to $(-2,2)$ and one exceeds two.
The discriminant has a negative conjugate in the totally real field, so the quadratic lift doubles the degree.
Moving either root in a proposed power collision to the unique exterior root rules out the collision by modulus.

Exact substitution gives $P(1.1)=-10741979489/10^{10}$ and $P(1.1763)>0$.
Also $85/72-1.1763=383/90000>0$, so $B<1/6$ and $e^{4B}<2$.
For $N\ge12$ the strict upper bound $1/3$ contradicts (6), and simultaneous rounding is available in this range.
For $L=0$, $k\ge2$ and $N\ge2$, using $u=0$ before the last scalar product bound gives $\alpha\le\sqrt{1/2+B}+1-\alpha^{-2}$.
The right side is below $0.82+0.28=1.1$ since $1.1763^2<25/18$.
Both exclusions follow.

### Source evidence and scope

I accept the cited external inputs at the scope of the local inspections listed below.
I made no fresh audit of the original source proofs.
Den09 supplies the natural logarithm and probability normalization.
Hay59, Part I, Section 1.2, (1.2), applies after removing the monomial at zero.
For the remaining polynomial $G$, adding the interior corrections to $\log|G(0)|$ gives the root sum including the leading coefficient, with logarithmically integrable circle zeros.
The recorded proof and centered formula resolve the electronic display issue for this use.
Gro14, printed pages 74–75 and the correction on page 138, supplies the classical attribution left open in the two area reviews.
The project calculation above supplies the signed integral.
DTU17, Section 2.1, page 15, uses index $q-1$ for the kernel with $q$ summands.

For the conditional record application, the ceiling $\log 2$ bounds each coefficient of index $i$ from the leading end in degree $d$ by $2\binom di$, giving attainment.
A strict decrease below that ceiling eliminates nontrivial content, nonunit leading or constant coefficients and zero roots, and additivity eliminates a proper factorization.
Below the strict Smy71 threshold the resulting monic irreducible polynomial is reciprocal with constant term one, since its root is an algebraic integer distinct from zero and one.
If a power lowered degree, all extensions of a fixed embedding of the power field $L$ would have equal modulus on the root.
The product of these root images is the corresponding image of the relative norm $\gamma$.
Counting each embedding of $\mathbb Q(\gamma)$ exactly $[L:\mathbb Q(\gamma)]$ times gives total logarithmic measure $\mu/[L:\mathbb Q(\gamma)]>0$ in smaller degree.
This contradicts strict minimality even at equality of measures.
The argument supplies exactly the polynomial hypotheses on sufficiently late shrinking records.
The positive jump calculation requires the single interval, and no general lower bound of the required size for $\Delta(P)$ follows for multiple exterior directions.
The test gives no sufficiency of rounding or conclusion on the unrestricted gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1032 v6 context](../../claims/Yin_C_G1032_v6.md#origin) | I distinguished the motivating single inverse test from the construction studied here. |
| [Finding](#finding) | [C1032 v6 statement](../../claims/Yin_C_G1032_v6.md#statement) | I checked all hypotheses, conclusions, coefficient fields and quantifiers in (1)–(6). |
| [Finding](#finding) | [Branch and disk](../../claims/Yin_C_G1032_v6.md#disk) | I checked squarefreeness, integrality, continuation and the dependence of the delay on the radius. |
| [Finding](#finding) | [Available area](../../claims/Yin_C_G1032_v6.md#area) | I checked winding, the image of the outer annulus, (7) and the norm over all embeddings. |
| [Finding](#finding) | [Radial limits](../../claims/Yin_C_G1032_v6.md#boundary) | I checked (8), the inner trace, the factor of one half and the two scalar product estimates. |
| [Finding](#finding) | [Numerical ranges](../../claims/Yin_C_G1032_v6.md#constants) | I checked both endpoint estimates and the lower bound on the first index. |
| [Finding](#finding) | [Rational powers](../../claims/Yin_C_G1032_v6.md#powers) | I checked (9), circle singularities, varying exponents and both applications. |
| [Finding](#finding) | [Low coefficients](../../claims/Yin_C_G1032_v6.md#normalization) | I checked (10) and the integral polynomial contradiction for delays zero and one. |
| [Finding](#finding) | [Fourier comparison](../../claims/Yin_C_G1032_v6.md#rounding) | I checked positivity, all frequencies in (11), strict rounding and conjugate differences. |
| [Finding](#finding) | [Finiteness](../../claims/Yin_C_G1032_v6.md#finite) | I checked (12) across varying fields and (13) for rational integer corrections. |
| [Finding](#finding) | [Real interval](../../claims/Yin_C_G1032_v6.md#interval) | I checked the branch signs, contour limits for every integer index and the first crossing in (14). |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G1032_v6.md#example) | I checked the two exclusions with their different restrictions on the correction and delay. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1032_v6.md#limits) | I checked the conditional use of strict records and the restriction on the positive jump argument. |
| [Finding](#finding) | [C1032 v5 single sheet](../../claims/Yin_C_G1032_v5.md#single) | I checked the context of the bounded index on one inverse sheet. |
| [Finding](#finding) | [C1032 v5 slits](../../claims/Yin_C_G1032_v5.md#slits) | I checked the inverted radial segments and the common inner radius. |
| [Finding](#finding) | [C1032 v5 signed integral](../../claims/Yin_C_G1032_v5.md#area) | I checked the finite radius formula for one simple pole and its winding proof. |
| [Finding](#finding) | [C1032 v1 integral product](../../claims/Yin_C_G1032_v1.md#trace) | I checked the product congruence and the integral binomial identity. |
| [Finding](#finding) | [C860 v2 depth](../../claims/Yin_C_G0860_v2.md#statement) | I checked the modulus four consequence under the full degree hypotheses. |
| [Finding](#finding) | [C1029 v5 correction](../../claims/Yin_C_G1029_v5.md#statement) | I checked the corrected convention and the scope retained from v1. |
| [Finding](#finding) | [C1029 v5 assembly](../../claims/Yin_C_G1029_v5.md#assembly) | I checked that the integral construction precedes the corrected pole calculation. |
| [Finding](#finding) | [C1029 v1 parameters](../../claims/Yin_C_G1029_v1.md#statement) | I checked the assumptions and choices in (1)–(2) as retained in v5. |
| [Finding](#finding) | [C1029 v1 lift](../../claims/Yin_C_G1029_v1.md#lift) | I checked the congruence and zero endpoint in (8) used at the origin. |
| [Finding](#finding) | [C1029 v1 circle](../../claims/Yin_C_G1029_v1.md#circle) | I checked the positivity condition in (2) for the retained lift. |
| [Finding](#finding) | [C1029 v1 expansion](../../claims/Yin_C_G1029_v1.md#branches) | I checked (11) at zero and the integral quotient by the constant-one denominator. |
| [Finding](#finding) | [C858 v4 root test](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the power of two witness and the local valuation argument with the recorded PS24 attribution. |
| [Finding](#finding) | [C858 v20 input](../../claims/Yin_C_G0858_v20.md#input) | I checked the trace lift, signature and degree of every positive power. |
| [Finding](#finding) | [C1032 v4 example](../../claims/Yin_C_G1032_v4.md#example) | I checked the rational comparisons isolating the exterior root. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, reciprocity and the degree obstruction with total logarithmic measure. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the multiplicities and measure identity in (17)–(19) at a degree drop. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Den09 root formula scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded TIFR formula (1.2), pages 3–4, including boundary zeros. |
| [Finding](#finding) | [Gro14 area correction](../literature/Gro14/readme.md#area) | I checked the classical normalization and the correction to page 75, line 10. |
| [Finding](#finding) | [DTU17 kernel](../literature/DTU17/readme.md#edition) | I checked the kernel normalization in arXiv 1601.03978v3, Section 2.1. |
| [Finding](#finding) | [Erd32 prime interval](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked that the large integer in the C1029 parameters permits the strict upper endpoint. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published pages 169–175 and the endpoint qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality and the root exclusions on page 169. |
| [Finding](#finding) | [Smy71 use](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the passage to the monic irreducible input in the record argument. |
| [Finding](#finding) | [R3374 context](Yin_R_G3374_v1.md#finding) | I checked the area binding and the earlier attribution question. |
| [Finding](#finding) | [R3375 context](Yin_R_G3375_v1.md#finding) | I checked the signed integral coverage and the scope of the attribution question. |
| [Finding](#finding) | [R3357 context](Yin_R_G3357_v1.md#finding) | I compared the integral product check with the use of the binomial series here. |
| [Finding](#finding) | [R3360 context](Yin_R_G3360_v1.md#finding) | I verified that the product and congruence checks cover the relevant v1 inputs. |
| [Finding](#finding) | [R3304 context](Yin_R_G3304_v1.md#finding) | I checked the integral expansion at zero in the earlier v1 review. |
| [Finding](#finding) | [R3305 context](Yin_R_G3305_v1.md#finding) | I checked the scope of the scalar integrality and substitution checks. |
| [Finding](#finding) | [R3312 context](Yin_R_G3312_v1.md#finding) | I checked the v5 assembly binding and the retained expansion at zero. |
| [Finding](#finding) | [R3313 context](Yin_R_G3313_v1.md#finding) | I checked how the v5 review treats the lift and the unchanged integral radical. |
| [Finding](#finding) | [R1556 context](Yin_R_G1556_v1.md#finding) | I checked the recorded coverage of the trace polynomial and its powers. |
| [Finding](#finding) | [R3376 context](Yin_R_G3376_v1.md#finding) | I compared the exact v4 root isolation calculations. |
| [Finding](#finding) | [R3379 context](Yin_R_G3379_v1.md#finding) | I checked the scope of the rational bounds for the degree-ten example. |
| [Finding](#finding) | [R1890 context](Yin_R_G1890_v1.md#finding) | I checked the stated coverage of strict decreases and degree descent. |
| [Finding](#finding) | [R515 context](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review of the embedding product used for (18). |
