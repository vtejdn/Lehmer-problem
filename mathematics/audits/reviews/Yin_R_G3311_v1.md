---
author: Yin
---

# Independent review of the order and height comparison in C1029 v4

## Finding

I found no mathematical gap in (1)–(5), their auxiliary estimates or the stated range of the obstruction under the given hypotheses.
The conclusion limits a simultaneous choice of the auxiliary polynomial and the differential coefficients.
Existence of such choices and the general Mahler measure problem lie outside this intermediate finding.

I conducted this review for Sheng Yin at 2027-01-01T12:32 UTC as an isolated agent with no role in developing the proof.
I checked the entire working version of [C1029 v4](../../claims/Yin_C_G1029_v4.md#statement) with SHA-256 `2687E9E4EF56BAE3813DA8B7F3737E634598FC36A72207D839231B44AC22BCB5`.
I formed my initial findings from the candidate and the cited mathematical passages of C904 v313 and C1028 v2 with assessment histories withheld.
I then checked the relevant input decisions, source evidence and the corresponding parts of R2875, R3290 and R3291.
I used no proposer discussion, defense or earlier verdict to establish the result.

### Hypotheses and local orders

The assumptions give $d=2g\ge2$, $1\le r\le n$, $0<\mu\le1$ and simple nonzero roots of $P$.
Nonconstancy of $W$ makes $v$ finite and the congruence gives $v\ge n$.
If the rational Laurent quotient $(W-1)/P^v$ vanished at any root, clearing powers of $X$ and dividing by the monic minimal polynomial would give another integral factor $P$.
Thus the same exact order holds at every root, even when $P$ splits over the coefficient field.
Multiplication by $X^{-N}$ preserves the stated congruence for a prescribed numerator.
On the circle $|p_c|=|P|$, so $nI_{\rm rad}=I(Z)$ expresses the normalization without a choice of branch.

At $\beta$ the lowest possible term after $j$ Euler derivatives of $t^b$ comes from taking $\beta\,d/dt$ at every step.
For $Z_0$ it has nonzero coefficient $a_\beta\beta^j(-n)_j$, and $W(\beta)=1$ preserves that coefficient for $Z$.
Only the top summand can give a pole of order $r$, which proves the claimed equivalence with $B_r(\beta)\ne0$.
In the numerator of (6) the two initial exponents before differentiation are $v-n$ and $-n$, with the second differentiated term then multiplied by $W-1$.
Division by $nWZ_0$ gives precisely the coefficient in (6), including when $v=n$ makes the first falling factorial zero.
At the selected root only $B_r(\alpha)$ times this coefficient can contribute at $v-r$.
For odd $r$ the signs preclude equality, and for even $r$ the positive product $n\cdots(n+r-1)$ occurs exactly at $v-n=n+r-1$ by strict increase past $r-1$.
The proof uses this cancellation only as a necessary condition for $D=0$.

The formula $\theta Z_0/Z_0=ng-n\theta P/P$ gives $Q_1$ and the product rule adds $-j\theta P$ to the multiplier of $Q_j$ in (7).
This proves integrality and $\deg Q_j\le jd$ for $j\ge1$, with nonvanishing supplied by the pole calculation.
The assumed integrality of $Y$ makes the right side of $P^rD=Y-\sum_j B_jP^{r-j}Q_j$ an element of $\mathcal O_K[X,X^{-1}]$.
After clearing negative powers the orders at the $d$ distinct roots force zero remainder in monic division by $P^v$ over $\mathcal O_K$.
This proves (1) even at $v=r$.
The two endpoint coefficients of $P^{v-r}$ survive multiplication by any nonzero Laurent quotient.
At zero and infinity the Euler operators in the respective local variables are $t\,d/dt$ and $-t\,d/dt$, so the derivative ratios are regular at both ends.
These facts give the lower span bound and confinement to the interval spanned by the nonzero $B_j$ supports.

### Uniform constants

For a degree $a$ polynomial the $a$ root terms in $\theta Q/Q$ count repetitions, and each zero root contributes one.
On the circle the inside terms are conjugate kernels and the outside terms are one minus a kernel as stated.
Each of the two normalized sums $H_i$ has nonnegative real part wherever regular on the closed disk and $0\le H_i(0)\le1$.
The inequality $|1+H_i|^2\ge1+|H_i|^2$ and the centered root formula for the reduced numerator and denominator give $I(H_i)\le\log 2$.
All boundary logarithmic singularities are integrable.
The constant term of modulus at most one and these two sums give (8) with $\log 3+2\log 2=\log 12$.
Increasing the positive normalizer can only decrease the integrand, and a constant polynomial contributes zero.

Write $\rho_j=G_{j+1}^0/G_j^0$ with $G_0^0=Q_0=1/n$.
For $0\le j<r$ the three terms of $\rho_j/(nd)$ are $\theta Q_j/(ndQ_j)$, $1/2$ and $-(1+j/n)\theta P/(dP)$.
Since $jd\le nd$ and $1+j/n\le2$, their sum gives
$$
 I(\rho_j)\le\log(nd)+\log 3+2\log 12+\log 2=\log(nd)+\log 864.
$$
Outside a finite set each partial product starting at $1/n$ is bounded by the same product $\prod_{j=0}^{r-1}\max(1,|\rho_j|)$.
Taking the maximum before integration therefore costs only one sum of $r$ bounds.
At each embedding the sum defining $R_0$ costs at most another $\log r$ and the joint coefficient term.
This proves (9) with error $r\log 864+\log r$ independently of the field and the degrees of $W$ and the $B_j$.

### The two comparisons

The finite coefficient maxima of $(Y,P^r)$ and $(1,B_1,\ldots,B_r)$ are one by integrality and the unit coefficients.
Factoring $|P|^r$ almost everywhere gives $H=r\mu+\mathbb E_\sigma I(R^\sigma)$ with both complex embeddings in each pair counted.
For $D\ne0$ the leading coefficient of $D/P^{v-r}$ has nonzero integral norm, so its mean logarithmic modulus is nonnegative.
All the root terms are nonnegative as well.
At every embedding the bound $|R-R_0|\le2\max(1,|R|)\max(1,|R_0|)$ holds off the finite pole set.
Integrating its logarithm, averaging and adding $r\mu$ gives (2) with error at most $\log 2+\log r+r\log 864$.

For $D=0$ we have even $r\ge2$ and $v=2n+r-1$.
Differentiation of $W-1$ gives $P^{v-1}\mid\theta W$ in the integral Laurent ring, and characteristic zero and nonconstancy ensure $\theta W\ne0$.
The lower bound $(v-1)\mu\le m(\theta W)$ now uses a nonzero integral quotient.
The identity
$$
 \frac{\theta W}{ndW}=\frac{G_1}{d}+\frac{\theta P}{dP}-\frac12
$$
bounds $m(\theta W)-m(W)$ above by $\log(nd)+I(G_1/d)+\log 36$ using (8) only on $P$.
The difference of measures is the integral of the log modulus of the unscaled ratio, also when $W$ has circle zeros.
Subtracting $n\mu$ gives $v-1-n=n+r-2$ as the coefficient of $\mu$ in (3).
Taking the positive part of the logarithm in the radical integral gives $m(W)-n\mu\le nI_{\rm rad}$.

Thus $v\ge n$ in the first case and $n+r-2\ge n$ in the second give (4) with absolute linear error.
For (5) the assumed bounds must hold uniformly along the sequence, including any variation of $r$.
At fixed $r$, integrating $z^{k-\ell}$ gives the Kronecker delta for all integers $k,\ell$.
The tangent bound for the logarithm then gives
$$
 H_B\le\frac12\mathbb E_\sigma\log\left(1+\sum_{j=1}^r\|B_j^\sigma\|_2^2\right).
$$
A common polynomial bound at all embeddings and $H\le r\mu+\log r+H_B+\sum_j I(G_j)$ give the asserted sufficient condition for the second line of (5).
No upper bound on the auxiliary degree or coefficient spans enters this argument.
At fixed $r$, divergence of $n\mu/\log(nd)$ precludes the joint hypotheses of (5).
In the indicated shrinking regime the ratio is at most $2\sqrt\mu\log(3d)/\log d$, which tends to zero since $d\ge2$ and $\mu\to0$.
Compatibility with this range leaves the simultaneous estimates to be established.

### Source scope

I found the cited evidence sufficient for the uses here.
Section 1 of Den09, arXiv 0905.0604v1, pages 1–2, supplies the probability integral with natural logarithms.
The root sum follows from Hay59, TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2), after removing powers of $X$ at zero.
Adding the interior corrections to the logarithm of the center value retains the leading coefficient and gives zero correction at boundary roots.
I used the centered formula with the real logarithmic modulus as documented in the Hay59 inspection.
The full period in Sha23, 14 May 2023, top of page 97 agrees with the finite calculation above, which avoids the conflicting limits below (8.1).
I used the recorded source inspections and checked these applications without a new inspection of the original proofs.
The height convention and the positive real part method require no record sequence, reciprocity or progression hypotheses from the two cited claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1029_v4.md#origin) | I checked the monomial substitution and the normalization of the radical cost. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1029_v4.md#statement) | I checked all hypotheses, both height definitions, the two span bounds and the alternatives in (1)–(3). |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G1029_v4.md#scale) | I checked (4) and (5) with variable order and the sufficient condition for fixed order. |
| [Finding](#finding) | [Local orders](../../claims/Yin_C_G1029_v4.md#orders) | I checked (6), the unique possible cancellation, (7), integral division and the two ends of the Laurent support. |
| [Finding](#finding) | [Integral estimate](../../claims/Yin_C_G1029_v4.md#derivative) | I checked (8) on the full circle and tracked the constants through every ratio and the maximum in (9). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1029_v4.md#comparison) | I checked the norm bound, the nonzero derivative in the equality case, the radical inequality and the coefficient norm test. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G1029_v4.md#limits) | I checked both limiting regimes and the scope of the obstruction. |
| [Finding](#finding) | [C904 v313, equation (1)](../../claims/Yin_C_G0904_v313.md#statement) | I checked the embedding weights and finite coefficient maxima for a given presentation. |
| [Finding](#finding) | [C904 v313, local heights](../../claims/Yin_C_G0904_v313.md#places) | I checked denominator extraction in (7) and the zero finite contributions for the integral entries. |
| [Finding](#finding) | [C1028 v2, kernels](../../claims/Yin_C_G1028_v2.md#derivative) | I checked the positive real part calculation used for (8) at unit scale. |
| [Finding](#finding) | [Den09, measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in Section 1 of the preprint. |
| [Finding](#finding) | [Den09, root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities after removing monomials. |
| [Finding](#finding) | [Hay59, centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses of (1.2) for the polynomial factors, including boundary zeros. |
| [Finding](#finding) | [Sha23, Fourier convention](../literature/Sha23/readme.md#fourier-scope) | I checked the full period at the top of page 97 for arbitrary integer frequencies. |
| [Finding](#finding) | [R1835, source evidence](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded distinction between the definition on page 97 and the limits below (8.1). |
| [Finding](#finding) | [R2875, height check](Yin_R_G2875_v1.md#finding) | I compared the prior check of the coefficient maximum and denominator identity with the use of C904 v313. |
| [Finding](#finding) | [R3290, kernel check](Yin_R_G3290_v1.md#finding) | I compared the recorded reduced numerator and denominator calculation for C1028 v2. |
| [Finding](#finding) | [R3291, kernel check](Yin_R_G3291_v1.md#finding) | I compared the recorded boundary inequality for the same nonnegative kernels. |
