---
author: Yin
---

# Independent review of separation by integer-valued polynomials in trace coefficients

## Finding

At 2026-12-31T04:04 UTC I found the full argument of [C1010 v2](../../claims/Yin_C_G1010_v2.md#statement) sound at its stated scope.
The supremum in (1) equals the total logarithmic measure and is never attained for a positive measure input.
One polynomial for each fixed $g,\delta,\tau$ works on the entire indicated integer set in (2).
The degree estimates (3)–(7) hold with their respective hypotheses.
The exponential lower bound in (7) uses the full integer-valued condition on the outer polynomial.
This finding concerns an intermediate result and makes no Claim adoption or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context with no role in developing or repairing the proof.
The main agent supplied the fixed locator, digest, review questions and project context including earlier adoption notices.
I reviewed all 417 lines of the 25,641-byte working file with SHA-256 `259C491896B7DA4973022C88932D0E0F696B01BD81B2CE7431F0EC4C6DE3A4E1`.
I formed my initial findings from the candidate and the relevant mathematical inputs with assessment histories and selectors withheld, without proposer dialogue or defenses.
I then checked the applicable input decisions, the attribution in C43 v2 placed after its assessment, the cited source evidence and the two earlier findings used for the applications.
The proof texts through their last lines before the assessment append in C1005 v2 and C933 v35 match the SHA-256 digests in R3020 and R1890 respectively.

### The strict upper bound

The map from the $g$ unit circles onto $K_g$ allows independent choices of all real traces in $[-2,2]$, with multiplicity.
The leading Laurent vector of $c^\alpha$ has entries $\lambda_i=\sum_{j\ge i}\alpha_j$ and coefficient $(-1)^{\sum j\alpha_j}$.
The leading term of $e_j$ selects the first $j$ traces and then the positive power in each corresponding Laurent variable.
Successive differences recover $\alpha$, so the largest leading vector survives and its first entry is the total degree $L$.
Each variable has Laurent exponents in $[-L,L]$.
Conversely the largest vector of a symmetric polynomial in the traces is decreasing in the weak sense.
Subtracting the signed matching monomial preserves the separate degree bound and integrality and decreases the vector in a finite box.
This gives the required ordinary degree bound in the coefficients.
Orthogonality on the product of circles bounds the supremum below by the modulus of any Laurent coefficient, proving the integer coefficient obstruction.

Each quadratic contributes $\log|z_i|$ for the representative with $|z_i|\ge1$, even for a nonreal trace.
For fixed other variables the polynomial $G(w)=w^L\widetilde H(\ldots,w^{-1},\ldots)$ has boundary supremum equal to that of the corresponding Laurent polynomial.
Its modulus at $1/z_i$ is $|z_i|^{-L}|H(c)|$ at the first step.
Choosing $|z_i|>1$ first is possible when $\mu(c)>0$.
Nonzero evaluation excludes the zero polynomial and $G(w)=w^{2L}G(1/w)$ excludes a nonzero constant for $L>0$.
The mean square on a small circle at an interior maximum would exceed the central squared modulus by the positive contribution of the higher Taylor coefficients.
The resulting strict inequality persists through the remaining boundary suprema, giving $1\le |H(c)|<e^{L\mu(c)}\|H\|_{K_g}$ for the tests in (1).

### Powers and the scalar interval

The recurrence gives $C_j(w+w^{-1})=w^j+w^{-j}$ and monicity for $j\ge1$.
Taking unit circle preimages under powering proves surjectivity on the trace interval.
For a root of $C_j(Y)+u$ with $u\in[-2,2]$, writing $Y=w+w^{-1}$ gives $|w^j|=1$, including at either endpoint.
The powered quadratics keep both members of every pair with their multiplicities.
Symmetry and separate degree at most $n$ give integral $a_{n,j}$ of ordinary degree at most $n$.
The coefficient $-\sum_i C_n(X_i)$ has separate degree $n$, forcing ordinary degree $n$ since each $c_j$ has degree at most one in each trace.
The top real squares cannot cancel, so $\deg A_n=2n$.

The full powered product has measure $n\mu(c)$ even when powers coincide.
Bounding each root product by $e^{n\mu(c)}$ and summing squared binomial coefficients gives the upper bound with $B=\binom{4g}{2g}$.
On the circle $|z-\beta|=|\beta|\,|z-1/\overline\beta|$ for an exterior root.
Reflecting all such roots gives leading coefficient $e^{n\mu(c)}$ and preserves the circle integral of the squared modulus, which equals $A_n(c)$ because the original coefficients are real.
Orthogonality gives the lower bound in (6).

The leading and constant terms give $A_n\ge2$ for real inputs.
The powered lift can realize both $z^{2g}+1$ and $(z-1)^{2g}$, giving $2$ and $B$.
Continuity on the connected trace box supplies the full interval for every $n\ge1$.
Thus a nonzero $h\in\mathcal I_1$ with composition norm below one has the $B-1$ distinct roots $2,\ldots,B$.
Multiplication of degrees under composition gives (7), with $B\ge16^g/(4g+1)$ by the central coefficient bound.
Surjectivity on $K_g$ supplies real preimages and gives no guarantee of integral preimages.
Integrality of $h$ only on $A_n(\mathbb Z^g)$ would leave the vanishing at other integers unjustified.

### The lattice, grid and common threshold

Ordering by total degree makes the binomial basis triangular with leading monomials $x^\beta/\beta!$.
The iterated forward difference at zero extracts exactly the indexed coefficient, and the negative integer binomial identity gives the converse on the full lattice.
The multinomial formula with slack $k-|\beta|$ shows $\beta!\mid k!$, proving (9).
Scaling monomial coefficients by $R^{|\beta|}$ therefore gives a full lattice of determinant $V=\prod_{|\beta|\le k}R^{|\beta|}/\beta!$.
The slack coordinate makes the mean of each coordinate $k/(r+1)$.
Averaging $\log(a!)\ge a\log a-a$ by convexity, including the continuous value at zero, gives
$$
D^{-1}\log V\le\frac{kr}{r+1}\log\frac{e(r+1)R}{k}.
$$
The cube of side $2V^{1/D}$ has mean translate count $2^D>1$ by integration over a fundamental cell.
Two distinct points in one translate give a nonzero lattice vector bounded coordinatewise by the side length.
The triangle inequality over the $D$ monomials proves (10) for every $R>0$.

For an integer $t\ge M$, equality of two digit sums forces the first digits to agree modulo $t$, hence exactly, even at $t=M$.
The second digits then agree.
There are $k+1=M^2$ choices independently in each coordinate, so successive univariate interpolation rules out vanishing of the nonzero $Q$ on this product.
A surviving value is an integer and the squares give $h(t)\ge1$ simultaneously for every such $t$.
All integer $t$, including negative ones, give integer values of $h$.
The largest degree $d$ of a nonzero restriction gives a positive coefficient of $t^{2d}$ by summing the corresponding leading squares.
Thus $L=4nd\le4nk$ even if some slopes annihilate the leading form.

On $K_g$ each argument of $Q$ lies in the box of radius $(M-1)(B+1)$.
Squaring (10), counting $M^{2r}$ summands and using $R/k=(B+1)/(M+1)$ gives (13).
The interval in (6) and nonzero $h$ ensure a positive norm.
Choose $r$ and then $A$ as in the candidate, independently of $g,\tau,c$.
For $n=\lceil Ag/\tau\rceil$ and $M=\lfloor e^{2n\tau}\rfloor$, we have $M\ge2$ and $\log M\le 2n\tau<\log(M+1)$.
Every eligible integral $c$ gives an integer $A_n(c)\ge e^{2n\tau}\ge M$, so the single choice of $Q$ suffices.

Dividing the negative logarithm of (13) by $4nk$ gives (14).
The loss inside the parentheses is at most $\tau(\log16+\log(2e(r+1)))/(2A)$ since $B+1\le 2\cdot16^g$ and $g\ge1$.
The bound $D\le M^{2r}$ makes the final loss at most $(3r+1)\tau/k$.
Both losses are at most $\delta\tau/3$ by the choice of $A$ and $n\tau\ge Ag$.
With $r/(r+1)\ge1-\delta/3$ this gives at least $((1-\delta/3)^2-\delta/3)\tau\ge(1-\delta)\tau$.
The norm is now below one, excluding $d=0$ since $h(M)\ge1$.
Since $0<L\le4nk$, division by the actual degree $L$ preserves the positive lower bound for the rate.

For $0<\tau\le1$ we have $n\le(A+1)g/\tau$ and $k<e^{4(A+1)g}$, giving (3) with $C_\delta=4(A+1)$.
For $\tau>1$, $n\tau\le Ag+\tau$ gives $L\le4\lceil Ag/\tau\rceil e^{4(Ag+\tau)}$, also when $n=1$.
Taking $\tau=\mu(c)$ and letting $\delta$ decrease to zero proves the lower half of (1) at every positive measure.

### Degree obstructions for arbitrary tests

A nonzero integer-valued test of norm below one vanishes on the integral points of $K_g$ and cannot be constant.
If $s_0\le g$, the splitting in (15) fits into degree $g$ and each point of the five-value grid gives an integral vector in $K_g$, including repeated factors and $s_0=g$.
A choice of $u_i$ loses exactly $j_i$ powers of $Y$, and any lower term of a remaining Chebyshev factor loses additional powers.
Thus the weight $l$ part of $c_l(u)$ uses only leading terms outside the chosen subset and has linear part $\sum_{j_i=l}u_i$.
Only monomials of maximal weight $q$ using full weight in every factor can reach $u^b$.
Each such factor contributes at least one variable.
Minimality of $|\alpha|=|b|$ forces every contributing factor to be linear, and counting the indices then forces $c^\alpha$.
The coefficient is $p_\alpha\prod_j\alpha_j!/\prod_i b_i!$.
The differences of orders $b_i\le4$ at the lower corner kill every monomial deficient in some coordinate.
Strict domination of $b$ would exceed weight $q$, so the difference equals $p_\alpha\prod_j\alpha_j!\ne0$, contradicting vanishing.
This proves $q\ge s_0>g$ and $L\ge2$.

For the orbit argument choose the lexicographically largest leading vector among all terms of weight $q$, independently of the earlier minimal degree choice.
Every Laurent exponent vector of a term of smaller weight has sum of absolute values less than $q$ and cannot cancel this mode.
The chosen mode has support size $s$ satisfying $sL\ge q>g$.
By (9) every nonzero mode has modulus at least $1/L!$.
Permuting the support and choosing the signs yields at least $2^s\binom gs$ distinct modes even with repeated entries.
Orthogonality and $\binom gs\ge(g/s)^s$ give $L!\|H\|_{K_g}\ge(2g/s)^{s/2}$.
Concavity of $x\log(2g/x)$ on $[g/L,g]$ and $2L\le2^L$ place a minimum at $g/L$, allowing equality of endpoint values for $L=2$.
This gives (5) since $g\ge2L^2$ would force $L!\|H\|_{K_g}\ge(2L)^L>L!$.

### Applications and source scope

For $T=-c_1$ the independent traces fill $[-2g,2g]$ after summation.
On $x=T+4g\in[j,j+1]$ the factors on the two sides of $x$ give $(j+1)!(8g-j)!$ as an upper bound for the absolute numerator.
Both $j+1$ and $8g-j$ are at least $2g$ throughout the stated covering.
Binomial symmetry and $\binom{8g+1}{2g}\ge((8g+1)/(2g))^{2g}$ give the claimed $4^{-2g}$ bound.
The test vanishes at every integer trace in that interval.

I used C1005 v2 (1) at the scope of R3020 for all sufficiently large multiples $N$ of six.
The uniform lower bound $\kappa$ there applies to the selected monic irreducible reciprocal factor itself.
Its positivity excludes the fixed points of inversion by irreducibility.
For degree $2g$, division by $z^g$ and pairing the integral coefficients gives a monic integral trace polynomial by the recurrence.
Thus $\tau=\min(1,\kappa)$ gives a common positive rate for fixed $\delta$, with a test allowed to depend on $g$.
The construction uses the known lower bound and leaves the proposed linear degree question open.

For C933 v35 (9) at the scope of R1890, the ceiling $M(P)\le2$ bounds each coefficient by twice the corresponding binomial coefficient, so minima exist through each degree among all integer competitors.
Failure of a gap forces infinitely many strict decreases with the positive minima tending to zero.
Below $\log 2$ a minimizer has leading coefficient of modulus one and can be made monic.
A zero root could be removed in violation of strictness, and the nonzero constant coefficient has modulus at most $M(P)<2$, hence modulus one.
Additivity rules out a proper factorization by giving a smaller degree positive competitor.
Below $\log\theta_0$ the strict Smy71 threshold then gives reciprocity, hence even degree and the same integral trace representation.
For any choice of nonvanishing tests with positive rates on these records, (8) bounds each rate by the corresponding measure tending to zero.
A prescribed fraction in (2) also shrinks with that measure.
The argument supplies no independent uniform positive threshold on records and leaves the optimal degree for general tests unresolved.

I found the local source evidence sufficient for the uses reviewed.
Smy08 supplies the total natural logarithm with leading coefficient and multiplicities.
I checked the Mil22 and Sha23 attributions for symmetric polynomials, complex factorization and the disk maximum principle, and the DLMF 18.5.1 normalization recorded in C43 v2.
The MV226 integer bounds agree with the locally proved real coefficient estimates.
The coordinate differences in C986 v7 and the strict volume argument in Fuk19 and C147 v227 are used only at the elementary steps reproduced above.
I relied on the two fixed application reviews at the stated interfaces and checked the Smy71 threshold against the retained source unit.
I did not re-audit the original external proofs or the full upstream chains of the two applications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1010 v2 context](../../claims/Yin_C_G1010_v2.md#origin) | I checked why small norm alone leaves nonvanishing unresolved. |
| [Finding](#finding) | [C1010 v2 statement](../../claims/Yin_C_G1010_v2.md#statement) | I checked the domains, quantifiers, degree conventions and conclusions (1)–(7). |
| [Finding](#finding) | [C1010 v2 Laurent expansion](../../claims/Yin_C_G1010_v2.md#roots) | I checked injectivity, the converse degree estimate, the integer obstruction and strictness in (8). |
| [Finding](#finding) | [C1010 v2 powered coefficients](../../claims/Yin_C_G1010_v2.md#powers) | I checked multiplicities, real coefficient bounds, the exact degree and image in (6) and the scope of (7). |
| [Finding](#finding) | [C1010 v2 binomial basis](../../claims/Yin_C_G1010_v2.md#binomial) | I checked (9), the determinant, the convexity estimate and the strict volume step in (10). |
| [Finding](#finding) | [C1010 v2 grid](../../claims/Yin_C_G1010_v2.md#grid) | I checked integer values, interpolation at every eligible scalar, actual restriction degrees and (11)–(13). |
| [Finding](#finding) | [C1010 v2 parameters](../../claims/Yin_C_G1010_v2.md#uniform) | I checked the order of choices, both rounding operations, all losses in (14) and (1)–(3) for the stated ranges. |
| [Finding](#finding) | [C1010 v2 interpolation](../../claims/Yin_C_G1010_v2.md#weights) | I checked (15), the coefficient isolation and the mixed difference proving (4). |
| [Finding](#finding) | [C1010 v2 orbit](../../claims/Yin_C_G1010_v2.md#orbit) | I checked mode survival, the orbit count, the endpoint comparison and the strict degree consequence in (5). |
| [Finding](#finding) | [C1010 v2 limits](../../claims/Yin_C_G1010_v2.md#limits) | I checked the trace example, scalar integrality requirement and both applications with their remaining limitations. |
| [Finding](#finding) | [C345 v952](../../claims/Yin_C_G0345_v952.md#statement) | I checked the reciprocal lift, larger root modulus and monic Chebyshev convention. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure convention in §§1–4 of arXiv:math/0701397v2. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | I checked the ring and leading monomial comparison with Theorem 5.36 on pp. 99–101. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#polynomials) | I checked Theorem 6.33 and Corollaries 6.34 and 7.52 on pp. 54 and 88 for factorization and the interior maximum. |
| [Finding](#finding) | [C43 v2](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | I checked the attribution of the first-kind cosine identity to DLMF 18.5.1 and its rescaling. |
| [Finding](#finding) | [MV226 U001](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the coefficient and Landau inequalities in version 1.0 at 25cfec7, §2, at their integer scope. |
| [Finding](#finding) | [C986 v7](../../claims/Yin_C_G0986_v7.md#covering) | I checked the finite difference step of (7) on the coordinate lattice. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | I checked the Spring 2019 attribution to §1.3, Theorems 1.3.1–1.3.2, pp. 10–11, for strict volume. |
| [Finding](#finding) | [C147 v227](../../claims/Yin_C_G0147_v227.md#lattice) | I checked the translated lattice count in the proof of (8). |
| [Finding](#finding) | [C1005 v2](../../claims/Yin_C_G1005_v2.md#statement) | I used the precise family, reciprocal integral form and positive uniform bound in (1). |
| [Finding](#finding) | [C1005 v2 root](../../claims/Yin_C_G1005_v2.md#root) | I checked the identification of the monic minimal polynomial of the exterior real root. |
| [Finding](#finding) | [C1005 v2 measure](../../claims/Yin_C_G1005_v2.md#measure) | I checked that the lower bound and eventual reciprocity apply to the selected factor. |
| [Finding](#finding) | [R3020](Yin_R_G3020_v1.md#finding) | I verified the prior independent coverage of C1005 v2 (1) for the selected factor. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment over all competitors and the reduction to shrinking reciprocal records under failure of a gap. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified the prior independent coverage of the record reduction in C933 v35. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed p. 169 used in the two applications. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure and unrestricted domain for comparison with the intermediate conclusion. |
