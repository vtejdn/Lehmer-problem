---
author: Yin
---

# Independent review of splitting a logarithmic majorant among roots

## Finding

I found no gap in the proof of (2)–(5) under the assumptions of [C904 v334](../../claims/Yin_C_G0904_v334.md#statement).
For every bounded probability density satisfying (1), a single splitting works for all subsets and all lengths in the arithmetic setting.
The two estimates in (4) give the displayed maximum.
This intermediate result leaves open the search for an integral numerator with the desired bounds on a growing subset and the unrestricted Mahler measure problem.

I completed this review at 2026-12-30T18:37 UTC for Sheng Yin as a delegated agent in a fresh isolated context.
I took no part in developing the proof.
I checked the entire working file `Yin_C_G0904_v334.md` with SHA-256 `F857158E5872E85160032B17B2B8621BFCCA21595C1231313727BD6461A4A249`.
The brief supplied the scope, research context and earlier adoption notices.
I formed my initial findings from the candidate and the relevant mathematical texts before consulting the cited inputs' decision records, source inspection details or prior project findings.
I used no development dialogue or author defense.
I then compared the input findings below with the precise interfaces I had checked.

### Splitting and passage to the limit

With probability arclength the interior logarithm $\log|1-rz|$ has mean zero and coefficients $-r^{|j|}/(2|j|)$ for $j\ne0$.
Square summability gives the $L^2$ limit, identified off $1$ by the radial limit.
For $a_i=\alpha_i/\max(1,|\alpha_i|)^2$, the modulus on the circle is $|z-\alpha_i|=\max(1,|\alpha_i|)|1-\bar a_i z|$.
Thus the reflected Poisson measure gives each factor, including the uniform measure at $a_i=0$ and the atom at $|a_i|=1$.
This also gives $m(P)=\sum_i\log^+|\alpha_i|\le A$.
Translations of $\kappa$ are continuous in $L^2$, so $h$ is continuous and almost everywhere domination extends off the finite zero set.

For fixed $0<r<1$, the added $1-r$ gives $g>0$ even in the equality case, and the strictly positive kernel gives $p^*>0$ from unit mass alone.
Consequently $c=dp^*/g$ has a positive minimum and finite maximum.
At $j\ne0$, multiplication by $2|j|$ sends $\widehat g(j)$ to $\sum_i\widehat w_i(j)-d\widehat{p^*}(j)$.
At zero the masses cancel and $cg=dp^*$ has mean $d$, as required in (6).
For $a=\max c$, integration of the Poisson multipliers gives $(a+2|j|)^{-1}$ even at zero.
The integral defining $U_a$ converges in the uniform norm by the bound $e^{-at}\|v\|_\infty$.
The positive map $v\mapsto U_a((a-c)v)$ has norm at most $1-\min c/a<1$.
The convergent series for the inverse gives positivity, linearity and uniqueness on continuous functions by uniqueness of Fourier coefficients.
The argument needs this contraction only at fixed $r$.

It follows that $\sum_i y_i=g$, $q_i=cy_i\ge0$ and $\sum_i q_i=dp^*$.
The constant coefficient of each equation gives $\int q_i\,d\nu=\int w_i\,d\nu=1$.
Off zero the coefficient of $P_r*u_i+y_i$ is
\[
 \frac{-\widehat w_i(j)+\widehat w_i(j)-\widehat q_i(j)}{2|j|}
 =-\frac{\widehat q_i(j)}{2|j|}.
\]
Its mean is $A_{i,r}$, and the sum of the means is $m(P)+\int g\,d\nu=A+1-r$.
This checks all modes in (7).

The bounds $0\le q_i\le dp^*\le dM$ and $\log^+|\alpha_i|\le A_{i,r}\le A+1$ hold uniformly.
For finitely many indexed roots, including repetitions, one subsequence suffices for the scalars and all Fourier coefficients.
Finite sums of squares bound the limiting coefficients in $\ell^2$, and the uniform norm bound in $L^2$ extends convergence from trigonometric polynomials to every $L^2$ test.
Indicator tests preserve reality, positivity, the bound and mass one.
The multipliers give $p^*\to p$ in $L^2$, so $\sum_i p_i=dp$ almost everywhere.
Taking limits of the scalar sums gives $\sum_i A_i=A$.
The same weak convergence tests against $w\mapsto\kappa(z\bar w)$ for every $z$ without another subsequence.
The resulting potentials are continuous, and $P_r*u_i$ tends to $u_i$ off its possible circle zero.
Positivity of $y_i$ gives the inequality there and the value $-\infty$ gives it at that zero.
Summation proves the pointwise identity for $h$ and fixes the choices in (2) before any subset, numerator or length is selected.

### Embeddings and the mixed integral

In the arithmetic part $P$ is separable, its roots are units and the Galois group of the splitting field acts transitively on the roots.
Each embedding of that field extends to the given number field with the same multiplicity by separability, counting both members of each complex pair.
Every root therefore has inclusion probability $n/d$.
Summing the fixed inequalities over $\sigma S$ gives $h_\sigma\ge u_{D^\sigma}$, while $np_\sigma\le dp$ gives the stated cap.
Each $p_\sigma$ has mass one, and the inclusion probabilities give $\mathbb E_\sigma p_\sigma=p$ and $\mathbb E_\sigma A_\sigma=nA/d$.
This uses irreducibility only for the full orbit of $P$.

For (8) the absolute double integral for the kernel is bounded by $j\|q\|_\infty\|\kappa\|_1$ before multiplication by $n$.
Since $\kappa(z\bar w)=\kappa(w\bar z)$, Fubini gives exactly
\[
 n\int q u_B\,d\nu=n m(B)+\int H\,d\omega_B-ja.
\]
No reflection symmetry of $q$ enters.
The Poisson mean of the factor at $x$ against the measure at $y$ is $\log M_x+\log|1-\bar v_xv_y|$.
For interior evaluation the Poisson kernel is bounded, and a boundary atom avoids every zero of $Q$ by hypothesis.
On the closed disk the squared distance comparison has slack $(1-|x|^2)(1-|y|^2)$.
Reflecting both exterior points divides their distance by $|xy|$, and the mixed case gives equality.
With $H\ge u_Q$, the $n\log M_y$ terms and $n\log|\operatorname{lc}(B)|$ from $n m(B)$ therefore give the product bound with multiplicities, including constant $B$.

Write $J(B)=\prod_{\alpha\in S}B(\alpha)$.
The complement has no common root with $D$, so $F^\sigma$ avoids the roots of $Q=D^\sigma$ and its evaluation product is $\sigma(J(Y)J(P/D))$.
Using $F^\sigma=P f^\sigma$ almost everywhere and dividing (8) by $n$, I obtain after averaging
\[
 \mathcal R(Y)+X_S-\int p\,u_P\,d\nu-\frac{s}{d}A
\]
as the first lower bound.
All weighted logarithms are integrable by boundedness of the densities and integrability of the individual logarithms.
The product $J(P/D)$ is a nonzero algebraic integer, equal to one for $S$ the full set, and $J(Y)$ is a nonzero algebraic integer when $Y$ is integral.
Their absolute norms yield the claimed signs under these hypotheses.
Multiplying by $X^k$ for any integer $k$ changes the evaluation product by a unit and preserves circle moduli, so the original $b,s$ apply.

### Determinant estimate and complete blocks

Set $E=\sum_{j\ne0}|j||\widehat h_\sigma(j)|^2$.
The coefficient formula in (9) gives $E=(n^2/4)\sum_{j\ne0}|\widehat p_\sigma(j)|^2/|j|<\infty$.
Pairing the real functions by Parseval gives $\int p_\sigma h_\sigma\,d\nu=A_\sigma-2E/n$.
This bounds $\int p_\sigma u_Q\,d\nu$ from above because $p_\sigma\ge0$.

For $t=l-n$ let $T$ have first the $n$ low monomials and then the $t$ shifts of $Q$ as coefficient columns.
It is unit triangular by monicity, and division by $Q$ gives the first $n$ rows of $T^{-1}$ as $R$.
Thus $RR^*$ is the leading block of $(T^*T)^{-1}$.
The Schur complement and $\det(T^*T)=1$ give $D_l(Q)$ as the determinant of the complementary Gram block of $T^*T$.
Parseval identifies this block with the size $t$ Gram matrix in weight $|Q|^2$.
For $t>0$ the shifts are independent and increasing the weight to $e^{2h_\sigma}$ increases the Gram matrix in positive semidefinite order, hence increases its determinant weakly.

I checked the finite estimate (13) of C933 v210 with energy summed over both signs.
For a real trigonometric polynomial $h$, removing the mean gives the analytic factor $\exp(2\sum_{j>0}\widehat h(j)z^j)$ with constant one.
In the local polynomial proof, the complementary minor for a zero-free polynomial factor $O$ on the closed disk with $O(0)=1$ is bounded above by completing the inverse convolution rows.
The added columns contribute positive semidefinite outer products.
For $O=\prod_i(1-\bar\beta_i z)$ the completed determinant is $\prod_{i,j}(1-\bar\beta_i\beta_j)^{-1}$ by cancellation of the squared Vandermonde in the Cauchy Gram determinant, with repeated nodes covered by continuity.
Its logarithm is $\sum_{j>0}j|[z^j]\log O|^2$ by absolute convergence, also zero for $O=1$.
Taylor approximation of the exponential on a larger disk preserves nonvanishing eventually and gives uniform convergence of the logarithms normalized at zero.
Cauchy estimates then justify the weighted coefficient limit.
The log determinant contribution is at most $4\sum_{j>0}j|\widehat h(j)|^2$, twice the energy over both signs.
Fejér means converge uniformly for continuous real $h$ and do not increase that energy.
Passing in each fixed positive definite Gram matrix and restoring the mean gives $\log D_l(Q)\le2tA_\sigma+2E$.
At $l=n$ the empty determinant is one and (10) follows from $E\ge0$.

Writing $I_\sigma=\int p_\sigma\log|f^\sigma|\,d\nu$, I obtain
\[
 \begin{aligned}
 n I_\sigma
 &\ge \log|\sigma(J(Y))|-(b+n)A_\sigma+2E\\
 &\ge \log|\sigma(J(Y))|+\log D_l(Q)-(2t+b+n)A_\sigma .
 \end{aligned}
\]
The first line subtracts $n$ times the upper bound (9) from (8) for $Y^\sigma$.
The second uses (10) as a lower bound for $2E$.
Averaging and dividing by $n$ gives $\mathcal R(Y)+B_l-(2t+b+n)A/d$.
Both calculations bound the same integral from below, so they justify taking the larger bound for every $l$ and give no additive gain.

For $k=\lfloor l/n\rfloor\ge1$ the columns with exponents $jn,\ldots,jn+n-1$ form $C_Q^{jn}$ for $0\le j<k$.
Each such block is invertible since $Q(0)\ne0$.
Dropping the remaining columns decreases $RR^*$ weakly.
Applying concavity of log determinant to the average of the block products with their adjoints and restoring the factor $k$ gives
\[
 \frac{\log D_l(Q)}n\ge\log k+\frac{1}{kn}\sum_{j=0}^{k-1}2jn\log|Q(0)|
 =\log k+(k-1)\log|Q(0)|.
\]
This uses $|\det C_Q|=|Q(0)|$ and the scalar concavity of the logarithm after conjugating one endpoint to the identity.
Since $D(0)$ is a unit, the mean of $\log|\sigma(D(0))|$ vanishes by the absolute field norm.
This proves (5) without any irreducibility condition on $Q$ or any assumption of unit modulus at an individual embedding.

### Source scope

Den09 v1, Section 1, gives the total natural logarithm with the leading coefficient retained.
Hay59, Part I, Section 1.2, supports the boundary convention through the proof and centered formula (1.2) with the display issue documented in the source unit.
Any zero at the center can first be removed as a power of $X$.
Mil22, Remark 3.14, identifies the orbit with the conjugates.
The finite determinant proof above uses the local arguments identified in C933 v210 and C926 v12.
C926 v12 and R1625 identify the strong Szegő theorem in Simon, Sim05b, arXiv math/0402110v1, Theorem 1.1, p. 3, (1.5), with determinant size $n+1$ in that source.
I found the recorded source evidence adequate for these uses and did not independently audit the original publications.
The earlier project findings served to check the scope of the inputs after my initial mathematical review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v334 statement](../../claims/Yin_C_G0904_v334.md#statement) | I checked the hypotheses, simultaneous quantifiers, two separate bounds, norm signs and Laurent convention. |
| [Finding](#finding) | [Positive splitting](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected factors, all Fourier modes of (6) and (7), the positive inverse and the masses. |
| [Finding](#finding) | [Common limit](../../claims/Yin_C_G0904_v334.md#limit) | I checked simultaneous weak convergence, positivity, pointwise potentials and the embedding averages in (3). |
| [Finding](#finding) | [First bound](../../claims/Yin_C_G0904_v334.md#mixed) | I checked the pairing in (8), the pair distances and evaluation of the full numerator. |
| [Finding](#finding) | [Second bound](../../claims/Yin_C_G0904_v334.md#energy) | I checked (9), the complementary Gram minor, (10) and the sign and factor of each term after subtraction. |
| [Finding](#finding) | [Power blocks](../../claims/Yin_C_G0904_v334.md#blocks) | I checked the normalized block determinants, the partial block and the unit norm average in (5). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the circle probability, the leading coefficient, singularities and monomial invariance. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen convention and the treatment of boundary zeros. |
| [Finding](#finding) | [C904 v331 conventions](../../claims/Yin_C_G0904_v331.md#statement) | I checked the remainder columns, conjugate transpose and unnormalized determinant. |
| [Finding](#finding) | [C904 v331 subset](../../claims/Yin_C_G0904_v331.md#subset) | I checked the evaluation norms and inclusion probability for the full embedding average. |
| [Finding](#finding) | [C933 v212 factor convention](../../claims/Yin_C_G0933_v212.md#contact) | I checked the reflected Poisson probabilities and boundary atoms. |
| [Finding](#finding) | [C933 v212 mixed estimate](../../claims/Yin_C_G0933_v212.md#mixed) | I checked the factor pairing used as a model for the direct proof with arbitrary bounded densities. |
| [Finding](#finding) | [C933 v210 energy](../../claims/Yin_C_G0933_v210.md#statement) | I checked the Fourier convention and the energy over both signs. |
| [Finding](#finding) | [C933 v210 formula (13)](../../claims/Yin_C_G0933_v210.md#determinants) | I checked the finite upper bound for continuous real functions of finite energy and fixed matrix size. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero orbit statement used in the subset calculation. |
| [Finding](#finding) | [C904 v313 embeddings](../../claims/Yin_C_G0904_v313.md#places) | I checked equal extension counts and the field norm convention. |
| [Finding](#finding) | [C926 v12 analytic factor](../../claims/Yin_C_G0926_v12.md#analytic-factor) | I checked the determinant bound before taking a square root and the Taylor limit in the proof of (8). |
| [Finding](#finding) | [C147 v84 finite sections](../../claims/Yin_C_G0147_v84.md#section) | I checked completion of the inverse rows in the polynomial determinant estimate. |
| [Finding](#finding) | [C147 v74 covariance](../../claims/Yin_C_G0147_v74.md#covariance) | I checked the Cauchy determinant and change of basis through repeated nodes. |
| [Finding](#finding) | [R2913](Yin_R_G2913_v1.md#finding) | I compared the embedding and norm checks for C904 v331. |
| [Finding](#finding) | [R2517](Yin_R_G2517_v1.md#finding) | I compared the Poisson pairing and the distance inequality for C933 v212. |
| [Finding](#finding) | [R2515](Yin_R_G2515_v1.md#finding) | I compared the energy factor and approximation checks for (13) of C933 v210. |
| [Finding](#finding) | [R1625](Yin_R_G1625_v1.md#finding) | I compared the finite proof and the statement check for the Simon attribution. |
| [Finding](#finding) | [R1337](Yin_R_G1337_v1.md#finding) | I compared the complementary minor and inverse covariance computation. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I compared the multiplicity of extensions of complex embeddings. |
| [Finding](#finding) | [R1327](Yin_R_G1327_v1.md#finding) | I compared the Vandermonde cancellation and continuity at coincident nodes. |
| [Finding](#finding) | [C904 v334 context](../../claims/Yin_C_G0904_v334.md#origin) | I distinguished the common weight for changing supports from the construction of a numerator. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I located the decision cited for the scope of this intermediate claim. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total measure that delimit the scope of this finding. |
| [Finding](#finding) | [S48 subset problem](../../strategies/Yin_S_G0048.md#residue-sums) | I checked the motivating role of an integral numerator on the selected poles. |
