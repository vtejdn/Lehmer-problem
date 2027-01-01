---
author: Yin
---

# Integral polynomial corrections on a slit disk

## Finding

At 2027-01-01T17:31 UTC I found **no mathematical gap** in the [statement and complete argument of C1032 v6](../../claims/Yin_C_G1032_v6.md#statement) under the stated hypotheses.
The finding covers the working file `mathematics/claims/Yin_C_G1032_v6.md` with whole-file SHA-256 `1ACBE6270509ED1B7499DBE601D6B57AA6AD3711AF065D207B914DB9C114FE80`.
Sheng Yin is the human record author.
I worked as a delegated AI reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments of its cited inputs with assessment histories withheld.
I then checked the applicable fixed decisions, the older norm calculation, the local literature inspections and the relevant portions of earlier findings.
I used no proposer discussion or defense.
This review concerns an intermediate claim in G0001 and gives no Task verdict.

### Normalization, integrality and the centered disks

I used natural logarithms and probability arclength throughout.
For a polynomial with its factors at zero removed, the centered formula adds $\sum_{0<|z_i|<1}\log(1/|z_i|)$ to the logarithm of the absolute constant coefficient of the remaining polynomial.
This gives $\log|c|+\sum_i\log\max(1,|z_i|)$ with the original leading coefficient $c$ and all multiplicities, without division by the degree.
Monomials have modulus one on the circle, and a circle zero gives an integrable logarithmic singularity.
In particular $\mathrm m(A)\ge0$ for any polynomial with $A(0)=1$.

Reciprocity pairs the roots without fixed points since irreducibility and positive measure exclude $\pm1$.
Thus $d$ is even, the product of the roots is one, and inversion identifies the zeros of $P_\ell$ with the powers $x^\ell$.
Full degree makes each powered polynomial monic irreducible of degree $d$ with distinct roots and measure $\ell\mu$.
The different positive measures separate $P_2$ and $P_4$.
Every zero of $D(X^N)$ is simple because its image is simple and the power map is unramified there.
Consequently $Y^2$ has simple zeros away from zero and $Y$ cannot agree with any polynomial germ, so $m$ in (2) exists for every correction.

I checked the product calculation in C1032 v1 directly.
The integral coefficients follow by symmetry in the algebraic integers, and $P_{2\ell}(X^2)=P_\ell(X)P_\ell(-X)$ first gives $P_2\equiv P_1$ modulo two.
Writing $P_2=P_1+2F$ makes the two cross terms in the product at $X,-X$ cancel modulo four, giving $P_4=P_2+4C$ with $C(0)=0$.
The coefficients $4^j\binom{1/2}{j}$ for $j\ge1$ are twice signed Catalan numbers, so $P_2(1+4C/P_2)^{1/2}$ has integral coefficients.
Only this product calculation is needed from the dyadic argument.

The removed rays are precisely the pullback of the cuts for $H$ and their smallest starting modulus is $e^{-4B/N}$.
Radial contraction and absence of zeros give the logarithm normalized at zero.
The bound $|H|=|D|^{1/2}$ and local extension off finitely many directions give bounded radial values with convergence in $L^2$.
Conjugation fixes the germ and preserves the domain, so every $b_j$ is real.
On $\mathbb D_\rho$ the $2d$ linear factors before extracting the root are bounded by two in modulus.
For $|X|<r<\rho$ the closed disk about $X$ of radius $\rho-r$ stays inside $\mathbb D_\rho$.
The derivative bound for $Y$ is therefore $2^d(kr^{k-1}+r^k/(\rho-r))$, which tends to zero for each fixed $P,N,r$.
For sufficiently large $k$ the derivative bound is below $r^{-2}$, so the segment estimate gives $|Y(X)-Y(Z)|<|X-Z|/|XZ|$ for distinct nonzero points and zero alone maps to infinity.
The delay can depend on the chosen radius.

### Area, radial limits and constants

Injectivity excludes a second pole.
For $0<v<\rho$ the winding number is the number of preimages inside the circle minus one, so it equals $-1$ on the whole image of the portion of the domain with $|X|>\rho$.
For the signed integral in C1032 v5 the kernel $1/(w-z)$ is absolutely integrable against area on a bounded disk and arclength on the image curve.
On a disk centered at zero containing the curve, the angular average in $z$ is $1/w$ for radii below $|w|$ and zero for radii above $|w|$.
Integration against area gives $\pi\bar w$, including the value zero at $w=0$ by symmetry.
The Laurent modes in $(2\mathrm i)^{-1}\int\bar w\,dw$ therefore contribute $-\pi v^{-2}$ and $\pi j|a_j|^2v^{2j}$, with zero constant contribution.
The negative signed integral bounds the image area $\pi J$ by change of variables, even when the annulus has cuts.
Monotone convergence of the nonnegative series as $v\uparrow\rho$ gives (7).
At the common first index $m$, multiplying $m|\sigma(a_m)|^2\rho^{2m+2}\le1$ over every embedding introduces the squared absolute norm, at least one.
Taking the geometric mean proves the first inequality of (3) without requiring an individual lower bound on each conjugate.

Off the finitely many cut directions, Fubini gives finite radial energy for almost every direction.
Weighted Cauchy–Schwarz bounds the squared increment by the radial energy times $\log(R/r)$, which tends uniformly to zero in $R\in(r,1)$ for each such direction as $r\uparrow1$.
This proves existence of a finite limit before integration.
The angular mean of the full radial energy is $\pi J/(2\pi)=J/2$, giving (8) after passage to the limit.
Orthogonality on circles below $\rho$ and Fatou's inequality at regular directions give $\|h(\rho\,\cdot)\|_2^2\le T/m$.
This step requires no Taylor expansion on a circle crossing a cut.

The pole and linear increments cost $\rho^{-1}-1$ and $|a_1|(1-\rho)$.
Writing $u=|a_1|\rho^2$ gives $T+J\le\rho^{-2}(1-u^2)$ and $|a_1|(1-\rho)=\rho^{-1}u(\rho^{-1}-1)$.
Cauchy–Schwarz first on $(\sqrt T,\sqrt J)$ and then on $(\sqrt{1-u^2},u)$ gives exactly $W(t,m)$.
I checked the strict numerical margins in (4) by rational arithmetic.
The integral bounds for $\log 2$ and $\log 3$ give $2/3$ and $13/12$ as strict lower bounds.
For $t\le1/100$ we have $1/m\le3t/\log2<9t/2$ and $(e^t-1)^2\le100t/99^2$.
Thus the radicand is bounded by $(5+100/99^2)t<(9/4)^2t$, and $(100/99)(1/10+9/4)<5/2$.
For $t\le1/18$ the function $\log x-(x+1)/9$ is concave and positive at both $2$ and $27$, forcing $m\ge28$.
The difference $49/729-(1/28+1/36+1/289)$ is $388/1474767>0$, so $(1+18\sqrt{1/28+1/36+1/289})/17<1/3$.

### Rational powers and polynomial normalization

Clearing the denominator in the germ identity gives an analytic identity on the connected slit domain.
Off the finite zero sets and the exceptional radial directions we obtain $q\log|h^*|=\log|A|-\log|C|$ almost everywhere.
Both logarithms are integrable, so concavity applied to $|h^*|^2$ gives (9), including the factor $1/q$.
A uniform upper bound for $\mathrm m(C)/q$ gives a fixed positive lower bound on the norm as $t\to0$.
For $L=0$ and $k\ge2$ the substitution preserves the circle mean, so the lower bound is $e^{3\mu}$.

I checked the separate application with the parameters and choices of C1029 v1 (1)–(2) as retained in C1029 v5.
There $n$ is a power of two and $A=L^n+2nP^nJ_*$ in the notation of that construction, with $J_*(0)=0$ and $L(0)=P(0)=1$.
For $s>0$ the valuation at two of $(2n)^s\binom{1/n}{s}$ is $s-v_2(s!)\ge1$, and the root recursion at every odd prime divides by a unit.
Thus the constant-one root divided by $P$ is integral at zero.
The new delay $m$ is free and the denominator $P^n$ gives $\mathrm m(C)/n=\mu$.
The open qualification in v1 concerns the regular term at a moving root of $P$.
I compared the correction and retained expansion with the corresponding findings in R3312 and R3313.
The germ at zero is independent of the estimate at a moving root, and the construction leaves the locations of extra cuts open.

For $c_i=[X^i]Y$ and $\ell_i=[X^i]L$ the two cancellations leave $Q=c_0+c_1X+\sum_{i\ge2}\ell_iX^i$.
The first pair is $(1,H'(0))$ for $k=0,N=1$, $(1,0)$ for $k=0,N>1$, $(0,1)$ for $k=1$ and $(0,0)$ thereafter.
When $L=0$, $k\le1$ and $t\le1/100$, integrality and $|a_1|\le e^{2t}<2$ give $\|Q\|_2\le\sqrt2$.
The nonzero integer polynomial $X^{2k}D(X^N)-Q^2$ has a coefficient of modulus at least one.
Its boundary factorization $h^*(h^*+2Q)$ gives an $L^1$ bound of at most $(1/4)(1/4+2\sqrt2)<1$, excluding both remaining cases.

### Rounding and the two finiteness assertions

Bessel's inequality bounds the squared distance sum by $\|H^*\|_2^2$.
If every $b_j$ were integral, square summability would leave a finite Laurent polynomial $V$.
The kernel of index $q-1$ has mass one and is bounded by $4/(q|1-\zeta|^2)$ off one.
Its convolution with $H^*-V$ vanishes and converges to that difference at every regular point by splitting off a small arc.
Thus $V^2=D$ as Laurent polynomials, which is impossible at a simple nonzero zero of $D$.

The sum of rotation factors vanishes exactly outside $k+N\mathbb Z$, giving the coefficient $b_j$ at $k+Nj$ after angular averaging.
All indices, including negative ones, contribute to the comparison with the integral coefficients of $Q$ extended by zeros.
Bessel's inequality now yields $\Delta(P)^2\le\|h^*\|_2^2$, and $(25/4)t=25B/N$ gives (5).
A norm strictly below $1/2$ forces the unique nearest integer at each index, with finite support by square summability and the required values at zero and one.
Over a number field all embeddings see the same center at each frequency.
Every conjugate of a difference of two conjugate coefficients then has modulus less than one in a common normal closure.
Its integral norm forces equality, so $Q$ is rational integral under the simultaneous bound.
This reasoning needs all embeddings and allows their number to vary.

For fixed $P$, the alternatives $N<400B$ and $N\le25B/\Delta(P)^2$ bound $N$ in both coefficient settings.
For fixed $N$ choose $b_j\notin\mathbb Z$ and take $i_k=k+Nj$ and $r_k=e^{-1/k}$ as $k\to\infty$.
Eventually $i_k\ge2$ and $r_k>\rho$, so the pole contributes nothing at that index.
The inner coefficient of $Y$ is $e^{-1}b_j(r_k^N)$, and (8) bounds the error in (12) by $\rho^{-1}/\sqrt{2k}$ independently of $L$.
Bounded convergence gives $b_j(r_k^N)\to b_j$, while $1-r_k^{i_k}\to1-e^{-1}>0$.
After division all conjugates lie in a disk of vanishing radius centered at a number tending to $b_j$.
The norm argument makes the coefficient an integer eventually, contradicting this limit.
For fixed $P,N,k$, (13) with $r=e^{-1/i}$ makes the right side tend to zero independently of $L$ while the multiplier stays $1-e^{-1}$.
One fixed radius strictly between $\rho$ and one bounds each coefficient at the remaining positive indices.
This last finiteness statement concerns rational integer polynomials modulo constant translations.

### The single interval and the degree-ten example

For the sole exterior root $\alpha>1$ the interior zeros are $a=\alpha^{-4}$ and $b=\alpha^{-2}$.
The remaining factor $E$ is zero-free in $\mathbb D$ and its chosen square root is positive on $[0,1)$.
On $(a,b)$ the upper approach sends $1-X/a$ below the negative axis, giving $H_+=-\mathrm i\sqrt{-D}$ and $H_-=\mathrm i\sqrt{-D}$.
On $(b,1)$ both square roots change sign and the product has the common value $-\sqrt D$.
The common local analytic branch across this last interval permits the outer circle to pass through the positive ray at $R>b$.

With the region on the left the upper edge runs from $a$ to $b$ and the lower edge returns.
For each fixed integer $j$ the factor $X^{-j-1}$ stays bounded near the cut since $a>0$.
The square root vanishes to order one half at each endpoint, so the end arcs contribute $O(\varepsilon^{3/2})$ and the straight portions admit a bounded majorant.
Dividing the difference of the outer and inner integrals by $2\pi\mathrm i$ therefore gives $-\int_a^b(H_+-H_-)x^{-j-1}\,dx/(2\pi\mathrm i)=I_j>0$.
The inner term is zero for $j<0$ and the Taylor coefficient otherwise.
The outer term is $R^{-j}b_j(R)$ and tends to $b_j$ by bounded convergence even with circle zeros.
This proves the sign and range in (14) for every integer index.
The ratio is a positive weighted average of $1/x$ between $e^{2B}>1$ and $M=e^{4B}$.
The first crossing of $1/(1+M)$ exists in the two-sided sequence and lies below $M/(1+M)$.
Adding the integer $u_j$ gives (6), and $t\le4\mu$ ensures uniform exclusion for shrinking inputs with this signature.

I checked the trace identity $P(X)=X^5 f(X+X^{-1})$ of C858 v20 and obtained the values $-1,3/32,-1,3,-1,159$ at its six test points.
Modulo two neither linear factor divides $f$ and division by $u^2+u+1$ leaves $u$, proving irreducibility of the quintic.
Four trace roots are in $(-2,2)$ and one is above two.
A negative real conjugate of $u^2-4$ excludes a square in the totally real trace field.
The lift has degree ten and the unique exterior root prevents collisions of positive powers by transitivity.
I verified $P(1.1)<0<P(1.1763)$ exactly and checked the rational comparisons in C1032 v4 with $w=(X-1)^2/X$.
At $1.1763$ one has $w>0.02642$, and the first three positive terms in $f(2+0.02642)$ sum to more than one.
Thus $1.1<\alpha<1.1763<85/72<e^{1/6}$.
Since $B=\mu=\log\alpha$, we have $e^{4B}<2$ and $\Delta(P)>1/3$.
For $N\ge12$ we have $t<1/18$ and the strict norm bound gives the opposite inequality, with simultaneous rounding available over number fields.
For $L=0$, $k\ge2$ and $N\ge2$, using $u=0$, $m=k$ and $t\le2B$ gives $\alpha^3\le\alpha^2\sqrt{1/2+B}+\alpha^2-1$.
After division the upper bound for $\alpha$ is strictly below $0.82+0.28=1.1$ because $2/3<0.82^2$ and $1.1763^2<25/18$.

### Input evidence and scope

In C933 v35 a ceiling of $\log2$ bounds each coefficient at distance $i$ from the leading term by $2\binom di$ at degree $d$.
This yields attainment, and a strict decrease below that ceiling forces exact degree and forbids a zero root since its removal would preserve measure.
The leading and constant coefficients have modulus at most $e^\mu<2$, and additivity on integral factors forces irreducibility.
Eventually $e^\mu$ is below the strict Smy71 threshold, giving reciprocity and constant coefficient one after monic normalization.
If $L=\mathbb Q(\alpha^n)$ is properly contained in $K=\mathbb Q(\alpha)$, each embedding of $L$ has extensions giving the same modulus of $\alpha$.
Thus $\gamma=\mathrm N_{K/L}\alpha$ has smaller degree and positive total measure $\mu/[L:\mathbb Q(\gamma)]\le\mu$.
Even equality contradicts the strict record, proving applicability of the power hypothesis.

The local source evidence supports the Den09 normalization, the deduction from Hay59 with circle zeros, the corrected Gro14 attribution and the DTU17 kernel with its index shift.
I used the recorded Smy71 theorem at its strict threshold and checked the auxiliary prime interval at the stated Erd32 scope.
I checked the signed integral, kernel approximation and dyadic expansions directly.
I found no outstanding source issue affecting these uses and made no new inspection of the original publications or independent review of their full proofs.

The boundary estimates require the specified radial access.
The positive jump argument uses a single real interval and supplies no common sign for several exterior directions.
The proof gives neither sufficiency of rounding nor a construction of simultaneous inverse branches or a bound for unrestricted Lehmer inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Slit disk restrictions](../../claims/Yin_C_G1032_v6.md#statement) | I checked all hypotheses, quantifiers, normalizations and conclusions (1)–(6), including the coefficient fields. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1032_v6.md#origin) | I checked the distinction between the single inverse test and the delayed germ on smaller disks. |
| [Finding](#finding) | [Branch and delay](../../claims/Yin_C_G1032_v6.md#disk) | I checked the powered polynomials, integral germ, cut geometry and disk estimate. |
| [Finding](#finding) | [Signed area](../../claims/Yin_C_G1032_v6.md#area) | I checked the winding sign, Jacobian, coefficient weights and norm in (7). |
| [Finding](#finding) | [Radial estimates](../../claims/Yin_C_G1032_v6.md#boundary) | I checked existence of the limits, the factor in (8), the inner trace and the optimization in (3). |
| [Finding](#finding) | [Two ranges](../../claims/Yin_C_G1032_v6.md#constants) | I checked the logarithm bounds, the integer cutoff and both constants in (4). |
| [Finding](#finding) | [Rational powers](../../claims/Yin_C_G1032_v6.md#powers) | I checked (9), the uncorrected germ for every delay of at least two and the corrected C1029 application. |
| [Finding](#finding) | [Low coefficients](../../claims/Yin_C_G1032_v6.md#normalization) | I checked (10) and the polynomial norm contradiction for delays zero and one. |
| [Finding](#finding) | [Fourier comparison](../../claims/Yin_C_G1032_v6.md#rounding) | I checked strict positivity, all frequencies in (11), uniqueness and descent across embeddings. |
| [Finding](#finding) | [Finiteness](../../claims/Yin_C_G1032_v6.md#finite) | I checked uniformity in (12), the varying fields and the integer coefficient bounds in (13). |
| [Finding](#finding) | [Real cut](../../claims/Yin_C_G1032_v6.md#interval) | I checked gluing, orientation, both limits, all indices in (14) and the first crossing. |
| [Finding](#finding) | [Lehmer polynomial](../../claims/Yin_C_G1032_v6.md#example) | I checked the degree-ten input and the exclusions for substitutions of degree at least twelve and at least two in their respective ranges. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1032_v6.md#limits) | I checked the record hypotheses and the limits of radial access and jump positivity. |
| [Finding](#finding) | [C1032 v1](../../claims/Yin_C_G1032_v1.md#trace) | I verified the congruence and integral product independently of the block hypotheses. |
| [Finding](#finding) | [C860 v2](../../claims/Yin_C_G0860_v2.md#statement) | I checked the original powered polynomial hypotheses and divisibility by four used in the product. |
| [Finding](#finding) | [C1032 v5 single inverse](../../claims/Yin_C_G1032_v5.md#single) | I checked the earlier coefficient restriction as motivation and kept its inverse map hypotheses separate. |
| [Finding](#finding) | [C1032 v5 domains](../../claims/Yin_C_G1032_v5.md#slits) | I checked inversion of the radial segments and the common inner radius. |
| [Finding](#finding) | [C1032 v5 integral](../../claims/Yin_C_G1032_v5.md#area) | I checked the finite radius signed integral with unit pole before passing to any limiting disk inequality. |
| [Finding](#finding) | [C1029 v5 correction](../../claims/Yin_C_G1029_v5.md#statement) | I checked the scope of the regular term correction and the retained choices in (1)–(2). |
| [Finding](#finding) | [C1029 v5 assembly](../../claims/Yin_C_G1029_v5.md#assembly) | I checked the retained construction and expansion used in the separate application of (9). |
| [Finding](#finding) | [C1029 v1 parameters](../../claims/Yin_C_G1029_v1.md#statement) | I checked the reciprocal input, dyadic exponent, allowed lifts, constant terms and integral expansion in (1)–(2). |
| [Finding](#finding) | [C1029 v1 lift](../../claims/Yin_C_G1029_v1.md#lift) | I checked the congruence, endpoints and squarefree choice in (8). |
| [Finding](#finding) | [C1029 v1 positivity](../../claims/Yin_C_G1029_v1.md#circle) | I checked strict positivity in (2) from (9) at and away from the circle roots. |
| [Finding](#finding) | [C1029 v1 germ](../../claims/Yin_C_G1029_v1.md#branches) | I checked (11) at zero and the division by the constant-one denominator. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | I checked the dyadic witness modulo twice the root order and the recorded PS24 v1 statement attribution. |
| [Finding](#finding) | [C858 v20 polynomial](../../claims/Yin_C_G0858_v20.md#statement) | I matched the displayed polynomial to the input of the trace calculation. |
| [Finding](#finding) | [C858 v20 root calculation](../../claims/Yin_C_G0858_v20.md#input) | I checked the trace lift, signature, irreducibility and preservation of degree under all powers. |
| [Finding](#finding) | [C1032 v4 comparisons](../../claims/Yin_C_G1032_v4.md#example) | I checked the rational trace expansion and the bounds on the positive exterior root. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, strict degree minimality, reciprocity and the full degree of every power for (9). |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities and equality case in the norm descent (17)–(19). |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Gro14](../literature/Gro14/readme.md#area) | I checked the attribution on pages 74–75 and the printed correction on page 138 to the finite radius term. |
| [Finding](#finding) | [DTU17](../literature/DTU17/readme.md#edition) | I checked the kernel of index one less than the number of terms in arXiv 1601.03978v3, Section 2.1, page 15. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope on pages 169–175 and the inapplicable constant endpoint. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the monic irreducible record. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the open prime interval for the auxiliary parameters against the statement inspection on pages 197–198. |
| [Finding](#finding) | [R3312](Yin_R_G3312_v1.md#finding) | I compared the scopes of the corrected assembly and the retained expansion at zero. |
| [Finding](#finding) | [R3313](Yin_R_G3313_v1.md#finding) | I checked the coverage of the original lift and dyadic coefficient argument in the corrected proof. |
