---
author: Yin
---

# Independent review of the finite Gram bounds and integral forcing in C933 v178

## Finding

At 2026-12-27T11:30 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0933_v178.md#statement), its proof through (E), the separate identity (F) or the stated consequences.
I reviewed the entire working candidate at SHA-256 `EEFDC7F45247511A64CD709D9BE39318490CE226C860CC99201BC7BEB4D74E53`.
Sheng Yin is the human record author.
I worked as a fresh isolated review agent and took no part in proof development.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the selected input decisions, the two cited proof passages of C230 v1 that follow its history, the source evidence and the relevant parts of R2292, R2294 and R2297.
This finding covers the intermediate argument at that revision and makes no Task determination.

### Arithmetic and finite determinants

For strict records below $\log 2$, removing a zero root or selecting a positive-measure proper factor would contradict the strict degree drop.
The leading and nonzero constant coefficients have absolute value one by the root product.
Smyth's strict threshold applies eventually to the monic irreducible minimizer, since $e^\mu$ tends to one and a root of the minimizer lies outside $\{0,1\}$.
Reciprocity and exclusion of the two fixed points of inversion give $P(0)=1$ and $d=2g$.
For $L_0=\mathbb Q(\alpha^e)$ all extensions of a fixed embedding to $\mathbb Q(\alpha)$ have the same modulus on $\alpha$.
Consequently the sum of $\log^+$ of those moduli equals $\log^+$ of their product, the modulus of the norm image.
Summing over embeddings of $L_0$ and dividing by $[L_0:\mathbb Q(\beta)]$ gives the measure of the minimal polynomial of the relative norm $\beta$.
This lies in $(0,\mu]$ and rules out a proper $L_0$ by strictness.
Full degree makes each $P_e$ separable and irreducible with measure $e\mu$, so distinct exponents give coprime polynomials and $e>1$ precludes a record.
The coefficient bounds give $d\to\infty$ on every shrinking sequence in the statement.

For a complex monic modulus the bottom square block of the shift columns is unit upper triangular.
Their zero remainders give the factorization in the candidate, and the two determinants of identity plus a Gram matrix agree by block elimination.
This includes the empty determinant at $s=h$.
The new column distance squared minimizes the squared norm over monic multipliers of degree $s-h$.
Multiplication by $X$ preserves this norm, and the logarithmic mean bounds its square below by $e^{2m(Q)}$ since a monic multiplier has nonnegative measure.
Hence the ratios decrease weakly and $\gamma_s$ increases weakly from zero.

For every subset the first $b=d(k+|\mathcal I|)$ columns exist.
The successive monic basis has determinant one and makes the first remainder block an identity even at multiplicity $k$.
Each later diagonal determinant evaluates the preceding product on simple powered roots, yielding exactly (5) in absolute value.
Frobenius on the elementary symmetric functions gives $P_p\equiv P\bmod p$ also at $p=2$.
Each base resultant therefore equals $p^d$ times a nonzero integer, and each cross resultant has absolute value at least one.
The lower bound from the squared minor and the upper bound by successive block projections prove the first part of (C), including the empty subset.
Degree preservation gives $|\det M_p|\ge1$, and substitution selects columns through $p(N-1)$ inclusive.
Restoring omitted columns adds a positive semidefinite matrix, proving the second part of (C).

### Repeated roots and prime subsets

The unitary Fourier transform uses exactly $n=N-kd=k\ell$ shifts without wraparound.
Its squared minors give (6) with $N^{-n}$, and the number of terms leaves a factor at most $1/n!$.
Positive determinant ensures a positive maximizing summand, so all sampled logarithms are finite even if $P$ has circle zeros.
For (7) the orthonormal factor contracts each evaluation row to norm at most $\sqrt{d+\ell}$ and the triangular factor contributes $D_{d+\ell}(P)$ after squaring.
In (8) multiplication by $k^2$ restores the full weight of each cross-group pair and gives weight $k$ to each single-point logarithm of $|P|^2$.
The missing within-group logarithms enter the upper bound with a plus sign.
There are $k(k-1)$ logarithms of chord length per group counting the square, and the positive spans sum to at most $2\pi$.
Concavity gives the term $n(k-1)\log(2\pi/\ell)$.
Using $\log(n!)\ge n\log n-n$ cancels all $\log\ell$ terms and leaves at most
$$
 n\bigl(k\log(1+2/k)+(k-1)\log(2\pi)-\log k+1\bigr).
$$
Since $k\log(1+2/k)\le2$ and $n=dk^2/2$, the constant in (D) is absolute.

At modulus one the prime count gives $p_S\sim S\log S\sim k^2\log k$.
Partial summation subtracts $o(x)$ from $\pi(x)\log x$ and asymptotically $x^2/(2\log x)$ from $x\pi(x)$.
Thus the two sums in (9) have leading coefficients one and $1/4$ on the displayed scales.
With $\mu k^3\to2$, $H/d\sim k^4\log k/2\sim (2^{1/3}/3)B^{4/3}\log B$ and $\mu H/d\sim\tau$.

After division by $d$, the measure terms in (10) are $\mu k^3$ and $2\mu(k+S-1)\sum_{\mathcal I}p$.
On all primes the left side is asymptotic to $2k^3\log k$ and the second cost to $k^3\log k/2$.
The explicit additive errors in (10) are $O(k^3)$, so division by $k^2=2S$ gives the coefficient $3/2$ in (A).
The length change in (11) adds exactly $2\mu(p-1)(1-1/d)$ to the upper bound because $p(N-1)+1-d-p(N-d)=(p-1)(d-1)$.
Both $p(N-1)+1$ and $d+\ell$ are at most $H$, so the weighted sum is at most $3\gamma_H/2+O(\log k/k)$.

For $|\mathcal I|\ge\eta S$ with $0<\eta\le1$ fixed, the mean log prime lies between the mean on the first $\lceil\eta S\rceil$ primes and $\log p_S$.
Both are asymptotic to $2\log k$.
Under the short determinant hypothesis the term $k^2\gamma_{d+\ell}(P)$ and the $O(k^3)$ error contribute $o(\tau)$ per prime, as does $\mu k^3$.
The remaining cost per prime is at most $2\mu(k+S-1)p_S\sim2\tau$ against a left side asymptotic to $4\tau$.
This uniform lower bound on subset means contradicts any exceptional subsequence of fixed positive proportion in (1).

### Signed intervals and the Laurent polynomial

I checked the finite inequality of C933 v169 before substituting the two lengths.
A rational dependence among the columns of $K$ would annihilate $\xi$ by a nonzero polynomial of degree below $d$ on $d$ successive indices, hence everywhere by the bilateral recurrence.
Bézout with $P$ would then give $\xi=0$, so $|\det K|\ge1$.
For $t=L-r+1$ and $0\le j<r$ the shifted left and right lists end at $-r+j\le-1$ and $M+t-1+j\le M+L-1$.
With their unshifted observation Grams $G_\pm$ and $J=(G_-^{-1}+G_+^{-1})^{-1}$, the minimizers for difference $h$ are $-G_-^{-1}Jh$ and $G_+^{-1}Jh$.
Their weighted sum vanishes, cancelling both linear terms for any common change.
The minimum is $h^{\mathsf T}Jh$.
Summing at $h=Kv_j$ for the remainder columns and taking the arithmetic and geometric means of the eigenvalues gives the factor $d/r$ and determinant $|\det K|^2D_r\det J$ under the $d$-th root.
Translation preserves each determinant by unimodularity.
Filling the $M+r-1$ missing sites gives $\det J\ge D_t^2/D_{2t+M+r-1}$, also for $M=0$.

For $d\le u\le t$, the $t-u$ ratios up to $t$ are at least $c(t)=D_{t+1}/D_t$, and the $t+M+r-1$ subsequent ratios are at most $c(t)$.
The determinant quotient is thus bounded below by $D_rD_u c(t)^{-(u+M+r-1)}$.
The coefficient of $2\mu/d$ in its normalized logarithm is $(r-d)+(u-d)-(u+M+r-1)=1-2d-M$.
The ratio bound follows from $c(t)^{t+1-d}\le D_{t+1}\le(t+1)^d e^{2t\mu}$ by the nonzero integral discriminant and the evaluation row norms.
Subtracting $2\mu$ after division leaves $+2(d-1)\mu$ in the numerator.

Voutier applies to a nonzero nontorsion root of degree $d\ge2$ with $\mu=d\,h(\alpha)>2/\lambda^3$.
Thus $H/d=O(\lambda^4\log\lambda)$ and for every fixed $c_0>0$ and $L\ge c_0d\lambda^{10}$ one has $H=o(L)$.
Both $d\le r=H\le L-d+1$ and $d\le u=H\le t=L-H+1$ follow eventually.
Monotonicity of $\log(t+1)/t$ gives $0\le\delta_t\ll_{c_0}\lambda^{-9}=o(\mu)$ uniformly up to arbitrarily large $L$.
In (12) the two gains sum to $2\gamma_H$ and the losses independent of $M$ are $\log(H/d)+2\mu(2d-1)/d+(2H-1)\delta_t/d=o(\tau)$.
The full remaining term is $-(2+\delta_t/\mu)\mu M/d$, which proves the first bound of (2) uniformly in $M$.

Monomial shifts preserve both autocorrelations and $J(F)$, and multiplication by $F$ in the integral quotient has absolute determinant $J(F)\ge1$ by the unit constant term and irreducibility.
For support contained in $[-v,0]$, truncating $c$ leaves a unit impulse at zero since all earlier starts see only zeros and all later starts obey the recurrence.
For $i\le d-1$ every index of $c^+$ used in the correction is at most $d-1$, so $x^-_i=y_i$.
For $i\ge q=v+1$ the indices are at least one, so $c^+$ agrees with $c$ there and $x^+_i=y_i$.
The difference $x^+-x^-$ is $F(\mathsf S)c$.
The matrix with entries $c_{i+j+1}$ becomes unit triangular on reversing columns.
Applying $T^{-1}$ removes one shift and applying $F(T)$ then produces the columns of $K$, giving $|\det K|=J(F)$.

For $L\ge d\lambda^{10}$ we have $L'=\lfloor L/8\rfloor\ge d\lambda^{10}/9$ eventually, so the preceding estimate applies with $c_0=1/9$.
When $q\le L/2$, the starts $q+L'-L\le s\le-L'$ give $L-q-2L'+1\ge L/4$ windows, including $q=1$.
Subtracting each extended fit preserves the jump and leaves both observed intervals inside the residual.
Projection onto the shift rows gives the inverse Gram form, and $t=-s-i-j$ converts $f_{-s-i}f_{-s-j}$ to $f_{t+j}f_{t+i}$.
Only finitely many starts contribute.
Dividing by $L$ costs at most $\log4$ in the lower logarithmic bound, and replacing $q$ by $v$ costs $O(\mu/d)$.
For (B), $\log B=o(\tau)$ and the two arithmetic logarithms are nonnegative, so an upper bound $O(B)$ on either cost within its quantitative range forces the corresponding length to be at least $(1-o(1))H$.
If $q>L/2$, then $v>L/2-1$ suffices since $H=o(L)$.
The earlier $B^3$ lower bound in C933 v169 at energy $O(B)$ requires $M\ge(1-o(1))dB\log B$, consistent with the comparison to the new scale $H$.

### Boundary fibers and the quotient

In the absence of circle roots, conjugation preserves the interior list, $|b|=e^{-\mu}$ and $|P|=e^\mu|U|^2$ on the circle.
The nonzero leading coefficient $1-\bar b w$ gives full shift rank throughout the closed disk.
Parseval scales the Gram determinant at zero by $e^{-2(s-d)\mu}$ relative to $D_s(P)$.
The scalar polynomial obtained by projection on the unit vector along the minors at zero attains $\sqrt{Z(0)}$ there and has modulus at most $\sqrt{Z(w)}$.
The logarithm of its modulus is integrable even at boundary zeros, so the root formula gives (13).
The empty minor gives equality when $s=d$.

The argument derivative $g\phi>0$ and total change $2\pi g$ give exactly $g$ simple preimages on the circle.
The leading coefficient contributes $4(s-d)\log|1-\bar b w|$ to $\log Z(w)$, of mean zero.
Values and first derivatives factor through remainders modulo $Q_w^2$.
In the confluent determinant the divided derivatives have orders zero and one, so each pair contributes exponent four before squaring and eight afterwards.
The squared row norms per node are bounded by $s$ and $s^3$.
Writing $\Delta=\prod_{i<j}|\zeta_i-\zeta_j|^2$, the resulting upper bound is $s^{4g}/\Delta^4$.
Local inverse branches make the symmetric product continuous and positive on the compact parameter circle, including the empty product for $g=1$.
Averaging the logarithm of the derivative identity on the fibers gives $g^{-1}\int\log\Delta=\log g+E-A$ since the preimage weights are $1/g$ and $\int\phi\log|V|=-A$.
Division by $d=2g$ gives (E) with both factors two.

For a polynomial shifted to degree $v$, the reflected evaluation uses $|F^*(a_i)|=|a_i|^v|F(1/\bar a_i)|$.
The two Poisson majorants therefore give $\log J(F)\le v\mu+d\int\phi\log|F|$.
The logarithmic singularities of boundary zeros are integrable against the bounded kernels.
Since $\int\phi\log|P|=\mu-2A$, Jensen applied to $|F/P|^{1/2}/\phi$ under $\phi\,d\nu$ gives exactly the entropy loss $2E$ with the squared integral convention.
Hence the gain is $2(A-E)$ and the cost is $(1+v/d)\mu$.
Substitution of (E) at $H$ proves (3), and (A) gives the deficit bound since $\log(H/g)=o(\tau)$.
For $v\le(1-\epsilon)H$ the cost is at most $(1-\epsilon+o(1))\tau$, proving (4) uniformly.

### Mixed resultants and scope

Reordering the Galois image by inverse pairs makes the same sign act on both exponents of a diagonal term.
A fair marginal gives half the sum of the two logarithms on that pair and hence $\frac12\log C_{e+f}$ over the diagonal.
Off the diagonal pairwise independence gives four equally weighted factors with product $(x-y)^2(1-xy)^2/(x^2y^2)$, the square of the trace difference.
Thus each ordered pair contributes half the logarithm of the absolute trace difference.
Equality of traces would identify a powered root with the other powered root or its inverse, excluded by coprimality for distinct exponents and by simplicity for equal exponents.
Nontorsion excludes diagonal zeros.
The product of the off-diagonal differences before taking absolute values is fixed under simultaneous permutation of the inverse pairs and is an algebraic integer because every root is a unit.
It is therefore a nonzero rational integer, and $C_{e+f}$ is a positive integer by the integral resultant formula.
This proves (F) and the nonnegative average, while conjugation of the interior list gives $-gA$ at the original embedding for $e=f=1$.
In the cited first alternative, a flip of either specified coordinate together with an auxiliary coordinate in its block fixes the other specified coordinate when every block has size at least three.
Left composition preserves uniform measure and gives the four equal probabilities.
The sign law is an additional hypothesis confined to this calculation.

### Sources and limits

I found the local source evidence sufficient at the cited interfaces.
I used the recorded one-variable root formula, Smyth's 1971 threshold, Kedlaya's Spring 2007 Theorem 4 at modulus one and Voutier's Corollary 2 in the cited author edition at statement scope.
I checked the Matveev and resultant conventions against the cited units and verified the determinant arithmetic directly.
I did not reinspect original publications or independently audit their proofs.
The arbitrary-span divergence in C933 v167 applies with $\delta=1$ in its length specialization and serves as a comparison.
The explicit negative term in (2) can absorb the gain above the scale $H$.
A contradiction from (1) would require both indicated upper estimates on the same shrinking subsequence, with a fixed positive proportion of primes and a fixed deficit.
The candidate supplies no such simultaneous bounds and leaves the joint cost of the middle correction and both intervals unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v178.md#origin) | I checked the comparison with the earlier middle length at bounded scaled energy. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v178.md#statement) | I checked the hypotheses, finite and asymptotic quantifiers, normalizations and all stated consequences. |
| [Finding](#finding) | [Powers and lengths](../../claims/Yin_C_G0933_v178.md#inputs) | I checked strict records, degree preservation, measure scaling and the complex Gram identities. |
| [Finding](#finding) | [Prime remainders](../../claims/Yin_C_G0933_v178.md#powers) | I checked both inequalities of (C) and the repeated modulus in (5). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v178.md#sample) | I checked (6) through (8), the factorial cancellation and the absolute error in (D). |
| [Finding](#finding) | [Prime sets](../../claims/Yin_C_G0933_v178.md#primes) | I checked (9) through (11), both bounds in (A) and the uniform subset argument for (1). |
| [Finding](#finding) | [Intervals](../../claims/Yin_C_G0933_v178.md#intervals) | I checked both length constraints, all signed terms of (12) and uniformity for arbitrary middle lengths. |
| [Finding](#finding) | [Forcing](../../claims/Yin_C_G0933_v178.md#forcing) | I checked the impulse, determinant, fit, counting and the span restriction in (2) and its removal in (B). |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0933_v178.md#fibers) | I checked (13), the confluent bound, (E), the deficit and the half-exponent bounds (3) and (4). |
| [Finding](#finding) | [Sign average](../../claims/Yin_C_G0933_v178.md#signs) | I checked the conditional example, ordered pairs, diagonal terms, integrality and (F). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v178.md#limits) | I checked the divergence comparison and the simultaneous upper estimates still required. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum in (9), reciprocity and norm descent at every exponent. |
| [Finding](#finding) | [C933 v66 shifts](../../claims/Yin_C_G0933_v66.md#gram) | I checked the shift determinant and prediction ratios used for the complex extension. |
| [Finding](#finding) | [C933 v66 evaluation](../../claims/Yin_C_G0933_v66.md#taylor) | I checked preservation of the first two Taylor coefficients at double roots. |
| [Finding](#finding) | [C933 v167 cost](../../claims/Yin_C_G0933_v167.md#statement) | I checked the definition (1) and the length range for the comparison with the theorem on the line. |
| [Finding](#finding) | [C933 v167 residuals](../../claims/Yin_C_G0933_v167.md#scales) | I checked (5) and the reversed autocorrelation after summation over all starts. |
| [Finding](#finding) | [C933 v169 comparison](../../claims/Yin_C_G0933_v169.md#statement) | I checked the earlier necessary length following (2) at the same energy scale. |
| [Finding](#finding) | [C933 v169 ratios](../../claims/Yin_C_G0933_v169.md#gram) | I checked the normalization of the translated determinants and (4). |
| [Finding](#finding) | [C933 v169 jump](../../claims/Yin_C_G0933_v169.md#split) | I checked nonsingularity, the common quadratic minimum and the hull in (9). |
| [Finding](#finding) | [C933 v169 lengths](../../claims/Yin_C_G0933_v169.md#parameters) | I checked the exponents and admissible lengths in (10) at equal auxiliary lengths. |
| [Finding](#finding) | [C933 v169 impulse](../../claims/Yin_C_G0933_v169.md#forcing) | I checked the state orientation and preservation of the jump under a common fit. |
| [Finding](#finding) | [C933 v172 bounds](../../claims/Yin_C_G0933_v172.md#statement) | I checked the quantities in (2) and the first inequality of (3) at exponent one half. |
| [Finding](#finding) | [C933 v172 preimages](../../claims/Yin_C_G0933_v172.md#fibers) | I checked the weights in (7), the derivative product and its averaged logarithm. |
| [Finding](#finding) | [C933 v172 evaluations](../../claims/Yin_C_G0933_v172.md#evaluation) | I checked the factorization before (8), the reflected degree and the entropy penalty. |
| [Finding](#finding) | [C230 v1 arithmetic](../../claims/Yin_C_G0230_v1.md#confluent-arithmetic-lower-bound) | I checked the separate base and cross resultants used in the comparison. |
| [Finding](#finding) | [C230 v1 determinant](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked (2) for distinct nodes of multiplicity two, including the derivative normalization. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at base exponent one for the full power polynomial. |
| [Finding](#finding) | [C926 v19](../../claims/Yin_C_G0926_v19.md#sample) | I checked the source of the consecutive grouping method used in (8). |
| [Finding](#finding) | [C147 v268](../../claims/Yin_C_G0147_v268.md#primes) | I checked the modulus-one counting precedent for the prime sums. |
| [Finding](#finding) | [C345 v989](../../claims/Yin_C_G0345_v989.md#width) | I checked (9) at total length one greater than the prediction index. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | I checked sufficiency of the first alternative with blocks of size at least three. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded Haar probability, total logarithmic measure, integrability and root formula for pages 1–2 of the preprint. |
| [Finding](#finding) | [Height convention](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree factor in the conversion to absolute logarithmic height. |
| [Finding](#finding) | [Jha and Thangadurai](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention with multiplicity in Section 2. |
| [Finding](#finding) | [Matveev arithmetic](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | I checked the arithmetic factors on printed page 417 under degree preservation and nontorsion. |
| [Finding](#finding) | [Matveev derivatives](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the normalization on page 416 and Lemma 4 on page 417. |
| [Finding](#finding) | [Matveev hypotheses](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | I checked exclusion of the torsion degeneracy in the finite calculation. |
| [Finding](#finding) | [Kedlaya](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 on printed page 3 at modulus one for (9) and the positive proportion argument. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 on page 4 of arXiv:1211.3110v1 for the individual root degree and total measure. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 used through C933 v35. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the retained scope and endpoint qualification for the reciprocity input. |
| [Finding](#finding) | [R2292](Yin_R_G2292_v1.md#finding) | I compared the line estimate and the projection identity at the cited scope. |
| [Finding](#finding) | [R2294](Yin_R_G2294_v1.md#finding) | I compared the finite determinant quotient and the window argument at the cited scope. |
| [Finding](#finding) | [R2297](Yin_R_G2297_v1.md#finding) | I compared the fiber weights and reflected evaluations at the cited scope. |
