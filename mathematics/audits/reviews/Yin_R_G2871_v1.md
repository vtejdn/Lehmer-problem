---
author: Yin
---

# Independent review of integral Fourier weights and the minimum resultant for trace lifts

## Finding

At 2026-12-30T11:41 UTC I found **no mathematical gap** in the complete working [C992 v10](../../claims/Yin_C_G0992_v10.md#statement) at SHA-256 `80F9B372CAFEC30875664E3F2BE44712DFF7D983BF21B642925B98A70097FC4C`.
This includes (1)–(18), the assertions for arbitrary permitted periods and supports, and the final quantitative implication.
Sheng Yin is the human author of this review.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed target, review questions, mathematical objective and startup facts without development dialogue or author defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of the cited Claims with decisions and earlier conclusions withheld.
I then checked the applicable decisions, proof findings and source evidence, including the detailed determinant proof following the history in C230 v1.
This finding covers intermediate mathematics only and gives no Task verdict.

### All periods and primes above the modulus

The roots are units, so the Galois invariant power sums are rational integers even at negative indices.
Reduction in a splitting field counts every residue with its full multiplicity.
In the differences for a putative period $h$, the first $r$ equations have the Vandermonde matrix of the distinct visible residues.
Its determinant is nonzero and each visible multiplicity is invertible modulo $p$, forcing $z^h=1$ separately.
The converse holds at every integer index.
Thus the least period is the stated least common multiple, and every multiple prime to $p$ works.
For $r=0$ the least period is one, the zero lift has $H_E=0$, and the resultant assertions still apply to every nonempty support.

The integral power basis and separability of $X^T-1$ modulo $p$ give unramified reduction in $F_0$ and identify the entire grid with distinct residues of unchanged orders.
Every root of $\bar P$ outside the grid is invisible and contributes zero modulo $p$.
The difference between $t_j$ and the sum of the lifted grid powers with the residue multiplicities lies in $\mathfrak p$ in $F_0$.
Locally above it, $\mathfrak p\mathcal O_{L,\mathfrak P}=p\mathcal O_{L,\mathfrak P}=\mathfrak P^{e_{\mathfrak P}}\mathcal O_{L,\mathfrak P}$.
The inverse Fourier matrix uses only powers of roots of unity and $1/T$, a local unit.
This proves both directions for integral coefficient lists with the full exponent, including in ramified extensions.
Integrality of the coefficients and of their differences from the traces divided by $p$ also descends to their field of definition.

Exactly $r$ weights are local units at each such prime.
For each order $a$ represented by a visible root, irreducibility of $\Phi_a$ and normality of $F_0$ carry one lift to any primitive root of that order.
Transporting the prime preserves the multiplicity because the residue field identifications differ by Frobenius powers.
Lying over then gives a prime of $L$ witnessing each compulsory weight.
This uses no Galois hypothesis on $L$.
For each frequency outside $\Omega$, (12) forces the weight to vanish modulo the full local power of $p$ at every prime above it.
The residues are idempotent for squarefree reduction and constant on each Frobenius orbit in general.
Choosing one integral representative per orbit by the Chinese remainder theorem and zero off $\Omega$ realizes exactly $\Omega$.

### Reduced numerator and the correction to the minimum

Fourier inversion and the periodic series give (2).
Multiplying the integral series by $Q_S$ proves integrality of $U$.
Each partial fraction gives a polynomial of degree at most $s-1$ after multiplication.
Evaluation leaves $D_\xi w_\xi$, where $D_\xi$ is the product of the other linear factors at $\xi^{-1}$.
Completing that product to the grid gives $-\xi^{-1}G'(\xi^{-1})=T$.
Thus $D_\xi$ divides $T$, is a unit above $p$, and the nonzero evaluations exclude common zeros.
The only possible denominators of the weights lie above divisors of $T$.

This proves (13) on $S$, with the omitted weights satisfying (12) automatically since $S$ contains $\Omega$.
The basis in (14) has diagonal evaluations $D_\xi$, giving unique interpolation.
Integrality of $U$ implies that of $E=(G/Q_S)U$ with degree below $T$, and the series gives the converse.
For the full grid $Q_S=G$, so the coefficient condition is exactly divisibility of each Fourier sum of the values by $T$, with all prime exponents.

The leading coefficient of $Q_S$ has modulus one at every embedding.
The resultant therefore contributes $\sum_{\xi\in S}n_L(\gamma_\xi)-s\log p$.
Counting conjugate embeddings separately gives (15) by the absolute norm of the principal fractional ideal and preserves the averages under extension.
At each $\mathfrak p$ above $p$, exactly $s-r$ prescribed values vanish locally modulo $p$, including absent and invisible residues.
Hence $\prod_{\xi\in S}\mathfrak a_\xi=(p)^{s-r}$ in $F_0$, and extending this identity includes all ramification indices.
By (13) every quotient ideal $\mathfrak b_\xi$ in (16) is integral.
The correction to $-r\log p$ is exactly the sum of their log norms divided by $[L:\mathbb Q]$.
It vanishes precisely when each quotient is the unit ideal, proving the equivalence with (8).

For each embedding the log maximum of $Q_S$ and $U/p$ integrates to its contribution to $H_E$ since $m(Q_S^\sigma)=0$.
The coprime row inequality gives the factor $s+\deg U\le 2s-1$, including a constant numerator.
For integral $w_\xi$, the full ideal of $D_\xi$ survives in the correction because it is prime to $p$.
Its same-order factors give the cyclotomic derivative up to a root of unity, with mean log modulus $\log\Delta(\Phi_a)/\varphi(a)$ by transitivity.
The other factors have nonnegative mean by integrality.
Retaining all ordered differences within $\Omega$ when every compulsory weight is integral gives $\log\Delta(Q)$, counting each unordered pair twice.
These arguments prove (3) and (4) also for singleton support and the empty compulsory set with $\Delta(1)=1$.

### Uniformity along strict records

The ceiling supplied by the constant two bounds all coefficients at fixed degree, so shrinking records have $d\to\infty$.
Below $\log 2$, strictness and additivity remove zero roots and proper factorizations and force unit end coefficients.
Smyth's strict threshold gives reciprocity eventually, and inversion has no fixed root.
If a power generates a proper subfield, all extensions of an embedding of that subfield give the same root modulus.
The relative norm then has positive total measure equal to $\mu$ divided by the index of its own field in that subfield, contradicting strictness in smaller degree.
This proves the power degree condition of C904 v302.
C933 v233 (1) gives $\delta\to\infty$ for the resulting irreducible units.

Multiplication modulo the monic $P$ has the stated resultant determinant, and its nullity after reduction equals the degree of the corresponding gcd.
Lifting independent kernel vectors as part of a basis modulo $p$ gives one factor of $p$ per such column.
With $P'$ this gives at least $d-r_0$ factors even when the derivative vanishes modulo $p$.
Each invisible root actually present has multiplicity at least $p$.
Consequently $\delta\le\log(d/p)+x+(\log p)/p$ and $x\to\infty$ uniformly for $p\ge cd$.
At precision and multiplicity index one, every selected visible root qualifies even if repeated.
The single-prime quantities are $W=x$ and $E\ge xr/K$ by weighted Cauchy–Schwarz.
With $\delta>0$ the truncated deficit equals $\delta$.
Dividing by $tx$ first gives $\limsup r/K\le 2C/t$ for every fixed positive integer $t$.
Thus $r/K\to0$ and $K\to\infty$ since $r\ge1$ eventually.

For $p\le d^2$, $K\ge r\ge d/(2\log d)$ eventually, giving $\log p=O(\log K)$.
For $p>d^2$ all present roots are visible and $(d-r)\log p<d\log d$, so $r>d/2$ and $K/d\to\infty$.
All $r$ visible residues are common zeros of the reductions of $P,Q$.
In characteristic zero the root sets are disjoint by irreducibility and positive measure.
The same nullity argument gives $p^r\mid\operatorname{Res}(P,Q)$.
The divided derivatives in C230 v1 give squared determinant $\Delta(P)^{h^2}\Delta(Q)|\operatorname{Res}(P,Q)|^{2h}$ without factorials.
The sum of $2j+1$ over $0\le j<h$ is $h^2$, and each of the $K$ simple unit-circle columns costs $n$ in squared norm.
The radial cost over the $h$ copies is at most $\exp(2hn\mu)$.
Both absolute discriminants are positive integers, so discarding them from the lower bound gives (18).
For fixed $h$, $n/K\to1$ and division by $2hK\log K$ gives $\limsup r\log p/(K\log K)\le 1/(2h)$.
Letting $h$ increase proves the little-oh estimate for the second range and hence for arbitrary choices of primes.

In the cyclotomic discriminant formula the primes above an integer cutoff $M$ cost at most $(\log a)/M$, uniformly in $a$, and the rest cost $O_M(1)$.
Only $o(K)$ points have order at most $\sqrt K/\log K$, including order one.
Every larger order contributes at least $(1/2-o(1))\log K$ per point and cross resultants contribute nonnegatively.
This proves (5).
With integral compulsory weights (4) gives $2sH_E\ge(1/2-o(1))K\log K$, yielding (6) and the asserted support growth at bounded height.
For $s=O(K)$ and bounded $H_E$, (3) allows only $o(K\log K)$ total derivative cost, so the large orders and then all orders have only $o(K)$ integral weights.

### Attainment with prescribed residues

Finiteness of the class group makes a positive power of each $\mathfrak a_\xi$ principal.
Adjoining the corresponding radicals gives integral $b_\xi$ generating the extended ideals since equality of the powers gives equality of every prime exponent.
At visible primes $D_\xi m_{\xi\bmod\mathfrak p}/b_\xi$ is a local unit.
At the other primes above $p$ the generator already supplies the full exponent, so a unit residue of one suffices.
At primes dividing $T$, both $B(\xi^{-1})$ and $b_\xi$ are units.
The moduli $p$ and $T$ are coprime, so the complete prime-power prescriptions give $u_\xi$ invertible modulo $pT$.

For $M=pT$ and each $u=u_\xi$, a positive multiple $n\ge2$ of its order modulo $M$ gives $(1-u^n)/M$ integral.
The mixed monomials generate $(u,M)^{n-1}=(1)$.
The roots of the resulting monic polynomial are algebraic integers, and the factors $u-M\beta_j$ multiply to one.
Thus each is a unit with the required congruence.
In a common finite extension the prescribed valuations and the orders of the rational moduli both scale by the relative ramification index.
The products $b_\xi\epsilon_\xi$ satisfy (8), (9) and (13) simultaneously.

Division of $B$ by $Q_S$ has integral remainder because the leading coefficient is a unit.
In (14) each difference from the remainder values is divisible by $T$ and hence by $D_\xi$.
This proves integrality even for a proper subset of the grid with no Galois stability.
All prescribed values are nonzero and the unused frequencies vanish, so the support is exact even at a longer period.
For $T=1$ the conditions at divisors of $T$ are empty and the same construction works.
Taking $B=1$ already attains the minimum for every allowed nonempty support, giving normalized absolute resultant $p^{-r}$, including one when $r=0$.

### Archimedean estimates

On the full grid $w_\xi=\gamma_\xi/T$.
At each embedding split the real and imaginary parts of $\sigma\gamma_\xi/(pT)$ into positive and negative parts.
Each of the four resulting kernel sums has nonnegative coefficients of total mass at most $\sum_\xi|\sigma\gamma_\xi|/(pT)$.
For each such sum $f$ the real part is nonnegative in the disk and on the regular boundary, including the zero sum.
Thus $|1+f|\ge\max(1,|f|)$ there and the reduced numerator and denominator of $1+f$ have no interior zeros.
Centered Jensen gives the logarithmic mean $\log(1+f(0))$ with integrable boundary singularities.
The triangle inequality followed by the product of the four maxima proves (10).

For $K>0$ each $z_\xi=\gamma_\xi-p\xi^{-b}$ on $\Omega$ is nonzero by a visible prime.
For each prime above $p$, exactly $K-r$ of these differences are forced to contain the full local factor of $p$.
All contain $T$ independently by (9), so summing (15) gives at least $K\log T+(K-r)\log p$.
Since $K\le T$, the triangle inequality absorbs the $K$ subtracted terms into the one in $V_E$.
The arithmetic-geometric mean inequality adds $\log(K/(pT))$ to the average of these log norms over $\Omega$, proving (11).
If $T\mid p-1$, the case $b=0$ includes $B=1$.
Complete splitting with squarefree reduction puts all visible orders in the divisors of $p-1$, which guarantees this for the least period.
A larger period needs its own divisibility check.
Along (5) the lower bound is $(1-o(1))\log K$, excluding bounded $V_E$ for these prescriptions.
This lower bound on $V_E$ and the upper estimate (10) leave the growth of $H_E$ undecided in this case.

### The trace identity and the quantitative implication

Reciprocity gives $P(X)=\prod_\alpha(1-\alpha X)$, so $-XP'/P$ has positive-index coefficients $t_j$ and the constant term of the trace series is $d$.
Periodicity extends (1) to the whole series, including index zero.
Multiplication by $PG$ gives the integral polynomial $A$ in the candidate even when coefficients overlap or $E=0$.
For each root $\alpha$ and each embedding, $pA^\sigma(\alpha)=G(\alpha)\alpha P'(\alpha)$ is nonzero by separability, the unit condition and exclusion of torsion.

Write $R=XP'/P-g$.
The reflected kernel $K_0$ of C992 v1 at regular boundary points satisfies $|R|=g|\Im K_0|$ and $\Re K_0\ge0$.
The comparison in the proof of C992 v1 (10) holds for every $q>0$.
With $q=g/p$ it gives $\max(1,|R|/p)\le\sqrt{1+q^2(\Im K_0)^2}\le |1+qK_0|$.
The kernel has positive real part in the disk and $K_0(0)=1$, so Jensen gives mean log modulus $\log(1+g/p)$ for the last term.
This step uses only the kernel estimate and imposes no size condition from the earlier pencil on $p$.

Since $d=2g$, the quotient is $A/(PG)=E/(pG)-g/p+R/p$.
The log maximum of the two rows is bounded almost everywhere by $\log|PG|+\log 3$ plus the sum of the positive parts of the logarithms of the three term moduli.
The first term integrates to $m(PG)=\mu$.
Integrality and $(PG)(0)=1$ give joint coefficient maximum one at every finite place.
Counting both members of complex pairs, the height in C904 v309 is therefore at most
$$
H=\mu+H_E+\log 3+2\log(1+g/p).
$$
Changing the denominator sign makes the cofactor $X^T-1$ cyclotomic without changing height or pole orders.
All nontorsion poles are the simple roots of $P$ at every embedding, including when $A$ cancels factors of $G$.
Thus C904 v309 (10) gives $\mu\ge c_0(1+H)^3 e^{-36H}$ with an absolute $c_0>0$.
Taking logarithms yields $\log(1/\mu)\le36H-3\log(1+H)-\log c_0\le36H_E+O_c(1)$ for $\mu\le1$ and $p\ge cd$.
A uniformly bounded $H_E$ would contradict a shrinking sequence.
Attainment at the finite places leaves simultaneous archimedean control of the units unresolved.

### Evidence and limits

I found the source identifications and applicability sufficient at the recorded scopes.
I used the cited local inspections for the conventions, centered Jensen including boundary zeros, the cyclotomic facts, the strict reciprocity threshold and class group finiteness.
The power basis identifies the field and polynomial discriminants in the Bell formula.
The class group input is Sutherland's Corollary 14.18 on page 8.
I accepted these established inputs at statement depth and did not re-audit the original source proofs.

The mathematical texts before assessment history, with one final newline, match the digests in [R2829](Yin_R_G2829_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding), [R2817](Yin_R_G2817_v1.md#finding), [R2790](Yin_R_G2790_v1.md#finding) and [R2861](Yin_R_G2861_v1.md#finding) for C992 v1, C933 v35, C933 v233, C904 v302 and C904 v309 respectively.
I used their selected decisions and independent findings at the specific interfaces recorded below.
I also checked the Sylvester argument against [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) and the normalized Taylor coefficient cancellation directly in C230 v1, whose [R515 finding](Yin_R_G0515_v1.md#current-finite-confluent-finding) is a self-review.
I did not repeat all upstream proofs or assess research history, strategy choices or completion of the original problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0992_v10.md#origin) | I checked the trace and support comparisons at their original scopes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v10.md#statement) | I checked all hypotheses, normalizations, quantifiers and conclusions (1)–(11). |
| [Finding](#finding) | [Periods](../../claims/Yin_C_G0992_v10.md#period) | I checked both directions of (12), empty visibility, longer periods, transported primes and integral orbit representatives. |
| [Finding](#finding) | [Numerator](../../claims/Yin_C_G0992_v10.md#values) | I checked (2), (13) and (14), exact support and divisibility for partial and full grids. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0992_v10.md#norm) | I checked (15)–(16), the exact correction, equality and both discriminant bounds. |
| [Finding](#finding) | [Prime ranges](../../claims/Yin_C_G0992_v10.md#loss) | I checked (17)–(18), invisible multiplicities, the single-prime selection and both fixed-parameter limits. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0992_v10.md#orders) | I checked the uniform discriminant estimate and all three consequences for integral weights. |
| [Finding](#finding) | [Units](../../claims/Yin_C_G0992_v10.md#units) | I checked the polynomial construction of a unit modulo the entire integer in a finite extension. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0992_v10.md#minimum) | I checked principalization, all prime powers, the common extension and attainment with prescribed residues. |
| [Finding](#finding) | [Circle estimates](../../claims/Yin_C_G0992_v10.md#circle) | I checked (10)–(11), the four component sums, the nonzero differences and the splitting case. |
| [Finding](#finding) | [Height application](../../claims/Yin_C_G0992_v10.md#scope) | I checked the trace identity, integral numerator, all embeddings, coefficient maxima and constant 36. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#period) | I checked the sign and constant coefficient of the trace series used in the correction. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the kernel inequality in the proof of (10) at arbitrary positive scale. |
| [Finding](#finding) | [C147 v192](../../claims/Yin_C_G0147_v192.md#cost) | I checked the comparison with ordinary divided traces at precision one and an odd prime of squarefree reduction. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#statement) | I used (1) for the coprime complex rows including a constant second row. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) | I checked the strictly positive boundary factor and its zero-free analytic root. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#sylvester) | I checked the truncated column norms and the exact sum of degrees in (1). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), bounded-degree finiteness, eventual reciprocity and the relative norm argument for every power. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I used (1) for the divergence of the logarithmic discriminant deficit. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#powers) | I checked the normalization of the determinant bound (7) used in the deficit estimate. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#weights) | I checked why full power degrees give the required weight in (8). |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#induction) | I checked the prime interval and uniform small-measure range in the full-degree case. |
| [Finding](#finding) | [C904 v2](../../claims/Yin_C_G0904_v2.md#modular) | I checked the gcd nullity and its determinant consequence for both multiplication maps. |
| [Finding](#finding) | [C904 v302](../../claims/Yin_C_G0904_v302.md#statement) | I used (1) at one prime and both indices one for every positive integer parameter. |
| [Finding](#finding) | [C904 v302](../../claims/Yin_C_G0904_v302.md#comparison) | I checked distinct power polynomials and the collision contributions for the selected residues. |
| [Finding](#finding) | [C904 v302](../../claims/Yin_C_G0904_v302.md#divisors) | I checked divisor cancellation and independence of the constant from the selected orders. |
| [Finding](#finding) | [C230 v1](../../claims/Yin_C_G0230_v1.md#statement) | I checked the arbitrary-node version of the normalized determinant. |
| [Finding](#finding) | [C230 v1](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked (2) for multiplicities $h$ and one, including cancellation of the within-group factors. |
| [Finding](#finding) | [C933 v221](../../claims/Yin_C_G0933_v221.md#effective) | I checked the comparison with adjoining a radical of a generator of a principal ideal power. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I checked the one-variable joint height and the weights for the finite places and embeddings. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#orders) | I checked the entire simple pole class in (7) at every embedding. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#descent) | I checked the conversion to rational rows and the length bound used for the quantitative estimate. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#box) | I checked how the common height controls the dimension and size of the box. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#minima) | I checked equality in (9) for invariant pole orders. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#shortening) | I checked (10), the cyclotomic cofactor, disjointness and the absolute exponential constant. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms, probability measure and the leading coefficient in the total measure. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used Part I, Section 1.2, (1.2) on polynomial numerators and denominators with boundary zeros allowed. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the normalized transform with the inverse character on the cyclic group. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient and scaling in the root product for the resultant. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the convention for the squared differences in the monic discriminant. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the integral power basis for reduction and the interpretation of the discriminant. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Theorem 5.10 for transitivity on primitive roots in the cyclotomic splitting field. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked absolute ideal norms and integer exponents including the ramification index. |
| [Finding](#finding) | [Bel17 U002](../literature/Bel17/Yin_U002.md#bel17-u002) | I used the absolute cyclotomic discriminant formula on page 7 for orders at least two. |
| [Finding](#finding) | [Sut18](../literature/Sut18/readme.md#discriminant) | I used only Corollary 14.18 on finiteness of the ideal class group. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the record argument of C933 v35. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope for the published reciprocity theorem used there. |
