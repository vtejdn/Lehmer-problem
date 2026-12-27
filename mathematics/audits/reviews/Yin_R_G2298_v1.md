---
author: Yin
---

# Independent review of isolated autocorrelation blocks in C933 v173

## Finding

At 2026-12-27T10:51 UTC I found no mathematical gap in the full [statement and argument of C933 v173](../../claims/Yin_C_G0933_v173.md#statement).
The block estimate (4) and the necessary length (5) hold with the stated uniformity under (2) and (3).
For a fixed polynomial the complementary pair test gives a necessary norm condition, with a converse for the equation modulo $P$ only.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked all 499 lines and 26,560 bytes of `mathematics/claims/Yin_C_G0933_v173.md` at SHA-256 `F5EDB721E9A4B9342F72BEA8E579B18E8B9CB1F8B0019F2453268220CFA4DEFD`.
I received the fixed input, original objective, review questions and the main agent's startup and allocation facts.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories and selectors withheld.
I then checked the applicable input decisions, earlier findings, bindings and local source evidence.
I used no development dialogue or author defense.

### Gram domination and the two zero intervals

A linear combination of shifts of a nonzero Laurent polynomial vanishes only when its multiplier vanishes.
Thus every Gram matrix to be inverted is positive definite.
Reindexing the common coefficient position by $v+i+j$ in the two shifts gives $A_{v+j}A_{v+i}$, so the resulting autocorrelation is even.
Expanding the trace in (1) gives the sum in v167 with exactly the divisor $L$.
Equality in (2) specifies precisely the lags from $1-p$ through $p-1$ and gives $\mathcal Q_L(F)=Cp/L$.
The coefficient of $PP^\star$ at $d$ is the product of the two end coefficients, so equality forces integral $C$ when $p>d$.

For the two different lists in (8) the common position $\ell+h+i$ gives the product $F_\ell(HF)_{\ell+h+i-j}$.
Summing gives the coefficient at $h+i-j$ of $(HF)F^\star$, with the filter on the second list.
The minimum and maximum indices are $h-t-r+1$ and $h+g+t+r-2$.
Each zero interval in (3) extends one position beyond the required outer endpoint.
The product $WZ$ has support in $[0,g+r-2]=[0,M-1]$, so the $n$ entries of $Rz$ include it in full with $t$ zero positions on each side.
This count includes $g=1$ and blocks with zero end coefficients.

Translation removes $h-t$ from the first list, and $r\le n\le p$ allows (2) on both principal sections.
Parseval with Haar probability gives $\|HFZ\|_2\le\|H\|_\infty\|FZ\|_2$ for arbitrary finite Laurent supports.
Consequently Cauchy–Schwarz costs one factor $C$ in each squared norm and one factor $\|H\|_\infty^2$ overall.
With $x=T_n(P)^{-1}Rz$ the common quadratic form is positive unless $Rz=0$, in which case (9) holds directly.
This proves (9) for every real $z$.
A scaled trace bound alone controls the sum of the eigenvalues after multiplication by $L$ and does not supply (2) at the same scale.

### The impulse and a single window

The two unit ends determine the bilateral solution $c$ integrally with $c_0=-1$.
After truncation the only nonzero error is $c_d=1$ at start zero.
The forward shift sends the unit mass at zero to the mass at $-1$, so $S^{-a-j}$ places it at $a+j$.
This verifies the two stars in (10), the equation $P(S)y=w$ and the homogeneous equation for $b$.
The entries of $y$ vanish through $d-1$, and $i-a-j\ge1$ for $i\ge M$, giving the claimed right continuation.

Since $P(0)=1$, the polynomial $-(P(X)-1)/X$ represents $X^{-1}$ and $A$ is unimodular.
The recurrence propagates the evaluation rule $v_i^{\mathsf T}\xi$ from the power basis and advances the initial column by $A^{\mathsf T}$.
Row $i$ of $K_W$ applied to $v_{-j}$ therefore gives $k_{i-j}$.
This gives $K_WV_-z$ even for nonintegral $z$.
Reversing the columns of $A^{\mathsf T}K_c$ gives entries $c_{d+i-j}$, zero above the diagonal and one on it.
Hence $|\det K_c|=1$.
The roots are distinct in characteristic zero and inversion permutes them.
Evaluation of $W^\star(A^{\mathsf T})$ on the spectrum gives (11), and irreducibility and $P\nmid W$ make this integral determinant nonzero in absolute value.

The last equation in $D$ ends at $M+t+d-1$, so the window has length $n+d$ and $DD^{\mathsf T}=T_n(P)$.
The orthogonal projection $D^{\mathsf T}(DD^{\mathsf T})^{-1}D$ gives (13) with coefficient one.
The normalization by $L$ belongs to the sum over starts in (1).
Every fit in $\ker D$ extends in both directions.
For its extension $a$, the residuals on the disjoint intervals are $-a$ and $b-a$, with initial column difference $u=K_WV_-z$.
Translation acts on each observation matrix by congruence with a power of $A$, preserving its determinant and full rank for $t\ge d$.
The columns $-G_-^{-1}\Pi u$ and $G_+^{-1}\Pi u$ have difference $u$ and weighted sum zero.
A common increment adds its quadratic cost for $G_-+G_+$, proving (14) also for zero difference.
Factoring the inverse sum in the stated order gives the numerator $D_t^2$ in (15).
The hull contains exactly $M$ additional sites between the observations, so adding their positive semidefinite contributions gives the denominator bound $D_{2t+M}$.

### Compression and determinant

Substitution of $T_r(P)^{-1/2}v$ in (9) and (14) bounds every squared singular value of $E$ by $C^2\|H\|_\infty^2$.
Taking the product in $EE^{\mathsf T}$ uses dimension $d$ and contributes $|\det K_W|^2$, proving (16).
Column $j$ of $A^{1-r}V_r B_r$ is $v_{-j}$.
Reversal preserves the symmetric Toeplitz form and its inverse, and congruence by $A^{1-r}$ has determinant multiplier one.

For $s=r-d>0$ the last nonzero entry in column $j$ of $N$ is one at row $d+j$.
Thus $Q$ is unit upper triangular and $V_r=[I_d\ 0]Q^{-1}$.
Writing $T=T_r(P)$, the leading block of $Q^{-1}T^{-1}Q^{-\mathsf T}$ is exactly $V_rT^{-1}V_r^{\mathsf T}$.
In $Q^{\mathsf T}TQ$ the trailing block $N^{\mathsf T}TN$ measures the squared norm of $P^2X_0$ and equals $T_s(P^2)$.
The inverse of the Schur complement has determinant $\det T_s(P^2)/\det T_r(P)$.
Reciprocity identifies coefficients $d$ through $d+s-1=r-1$ of $P^2X_0$ with $T_s(P)x$.
Discarding the other squares yields $T_s(P^2)\succeq T_s(P)^2$.

For the current v66 calculation, write the remainder matrix as $[I_d\ C']$.
The graph columns with blocks $-C',I_{l-d}$ and the consecutive shifts of $P$ are integral bases of its kernel by monic division.
Their Gram determinants coincide, giving $D_l=\det T_{l-d}(P)$ by the rectangular determinant identity, including $D_d=1$.
Hence the lower bound in (17) is $D_r^2/D_{r+d}$.
Appending one shift gives the squared minimum norm of $P$ times a monic multiplier of degree $l-d$ as $c(l)$.
Shifting that multiplier preserves the norm and proves nonincrease.

### The uniform estimate

Nonincrease bounds the average of $\log c(l)$ over the first $r$ ratios starting at $d$ by that over the first $r-d$ ratios.
Thus $D_{r+d}\le D_r^{r/(r-d)}$.
The $t-r$ factors up to $t$ are at least $c(t)$ and the $t+M$ succeeding factors are at most $c(t)$.
Together (15) and (17) supply $D_r^{3-r/(r-d)}c(t)^{-(r+M)}$ in (16).
The exponent $\theta=2-1/(q-1)$ satisfies $\theta(r-d)-(r+M)=1-3d-g$, verifying both terms of (19).

The roots are nonzero and nontorsion since a torsion root of this irreducible polynomial would imply zero measure.
The normalization is $\mu=d h(\alpha)$, so Voutier's Corollary 2 gives $B<\lambda^3/2$.
Hence $d$ tends to infinity, $\log(2t)\sim\lambda$ and $q\sim B^2$ despite rounding.
In particular $\mu\le1$, $q\ge\max(2,B)$ and $d<r\le t$ eventually.
At prediction width $t-d$ in C345 v989 the determinant ratio is $c(t)$.
Reflection of exterior factors preserves the circle norm and gives leading coefficient of modulus $e^\mu$ in the monic minimization, proving $c(t)\ge e^{2\mu}$.
Monotonicity gives $c(t)^{t+1-d}\le D_{t+1}$.
Evaluation at the roots bounds $D_{t+1}$ by $(t+1)^d e^{2t\mu}/|\operatorname{disc}P|$ using the product of squared row norms.
The absolute discriminant is at least one, so subtracting $2\mu$ after division of the logarithm by $t+1-d$ gives precisely the upper bound $2\mu\varepsilon(d,\mu)$ for $\delta_t$.
This is $O(B^{-2})$, giving $\varepsilon=O(B^{-1})$ and $r\delta_t/d=O(1)$.

I checked the gain in v169 (5) with the exterior root $\alpha$ immediately preceding $\beta=1/\bar\alpha$.
Multiplication by $H(X^d)$ preserves the earlier zero constraints and multiplies coefficient norms by disjointness of the blocks.
For $u=d\log|\alpha|$, the two powered evaluation rows have inner product $q$ and normalized inner product at most $(1+q^2u^2/8)^{-1}$ by pairing opposite exponents.
Restoring the exterior zero on the long multiplier retains a fraction $\gg\min(1,q^2u^2)$ of the interior squared evaluation norm.
For $u\le1$ division by $X-\alpha$ at the short length costs at most $d$ in norm by the truncated reciprocal series, and $d|\alpha-\beta|\le4u$.
This gives the extra squared factor $w^2$ for $w=\max(1,\min(q,1/u))$.
For $u>1$ the unconstrained bound suffices since $w=1$.
The geometric sum $\sum_{j=0}^{q-1}e^{-2ju}$ is $\gg w$, giving $\gg e^{2(q-1)u}w^4$ per pair and a factor at least $q$ for each circle root.
Since the exterior $u$ sum to $d\mu$, the exponential cancels in $\Gamma_r$.
The geometric mean of the $w$ is at least $(2\mu/f+1/q)^{-1}\ge f/(3\mu)$ over the $fd/2$ pairs.
The factor $(f/3)^{2f}$ stays bounded away from zero even as $f$ tends to zero.
Thus $\Gamma_r\gg q^{1-f}B^{2f}\gg B^2$ uniformly, and $B^{2/(q-1)}\to1$ gives $\Gamma_r^\theta\gg B^4$.

After taking the square root, the losses independent of $g$ in the exponent are $\mu(3d-1)/d$ and $(2r-1)\delta_t/(2d)$, both absolutely bounded.
The remaining exponent is exactly $-(1+\delta_t/(2\mu))g/(dB)$.
Using its stated lower bound keeps the entire error proportional to $g$, even when $g$ is arbitrarily large subject to (3).
This proves (4).
For $C=O(B)$ and bounded filter norm, $J(W)\ge1$ forces $(1+\varepsilon)g/(dB)\ge\log B-O(1)$, giving (5).

### Exact products, filters and pairs

Clearing a monomial and using monic division identifies the kernel of evaluation at any root with $(P)$ over the integral Laurent ring.
This ideal is prime and stable under inversion.
For $P\nmid F$, equality in (2) with $p>d$ leaves a nonzero class after subtracting the central $CPP^\star$ from $FF^\star$.
Translation is a unit operation, so some remaining block must represent a nonzero class.
The required separations and size bound give (3) for that block, hence $C\gg B^2$ for a common bound $g=O(dB)$.
A difference filter subtracts the coefficient at $k-a$ from that at $k$, giving zero when both positions lie in the stated periodic portion.
Nontorsion makes each filter nonzero modulo $P$, and the norm bounds two and four follow by the triangle inequality and multiplication.
The filtered product is therefore nonzero modulo $P$ under $P\nmid F$, and (3) still requires both zero intervals and a selected block outside the ideal.
Expanding the real coefficient sum in v171 (1) gives the same trace, invariant under translation to ordinary polynomial support.
Clearing denominators by $b$ multiplies both the Gram matrix and the cost by $b^2$ and has the same effect on an exact multiplier.

In (6) the coefficient at $d$ forces $C$ to be a positive integer.
The inversion automorphism fixes $\tau=\alpha+\alpha^{-1}$ and is nontrivial because $\alpha\ne\pm1$.
Together with the quadratic equation this proves $[K:K_0]=2$.
Equation (20) is the sum of two field norms, so either both values vanish or their ratio has norm $-1$.
A norm solution gives $(u,1)$ and clearing a common denominator in the power basis preserves the zero sum of norms and both nonzero values.
This proves divisibility by $P$ and leaves the full identity (6) to be established separately.

Injectivity rules out $\tau\mapsto\pm2$.
At a real image $s$ with $|s|<2$ nonzero norms are positive, and direct evaluation at a circle root forces both members into $(P)$.
For $|s|>2$ the two real extensions give a product of real values, with norm $4-s^2$ for $\alpha-\alpha^{-1}$ at this place.
At a real root the two nonzero endpoint products have opposite signs.
Exactly one member has opposite signs at the reciprocal endpoints, which lie on the same side of zero, so continuity gives the asserted interior zero even for Laurent support.
The norm equation applies without any real root.

For members outside $(P)$, divisibility of $U+X^N V$ would give ratio $-\alpha^N$ of norm one for any integer $N$.
Under the support separation the two displacements are $N+j-i$ and its negative, of absolute value at least $p$.
The boundary lag $p$ is already excluded from $T_p$, proving equality and cost $Cp/L$.
If either member belongs to $(P)$, both do, and all sums belong to the ideal.

### Line criterion and source evidence

For fixed $\eta>0$ the line threshold gives $t/L\ll1/(\lambda^2B^\eta)$ and $p/L\to1$.
For the second range $0<\eta<\delta/3$ suffices by the bound on $B$.
Thus $r\le t=o(p)$ and $dB\log B=o(p)$, which ensures the size condition only.
In the equality case bounded scaled cost is equivalent to $C=O(B)$.
On a shrinking sequence of pairs outside the ideal one may choose the separating shift after choosing each allowed length.
The integral sums meet v167 (2) without a span restriction, so $\mu Cp/L\to\infty$ and hence $\mu C\to\infty$.
This last implication uses the line theorem separately from (4).
Neither a dense autocorrelation nor a solution of (20) supplies the missing block or the full pair identity.

For shrinking strict records the ceiling $\log 2$ gives finiteness at each bounded degree by the coefficient bounds.
Strict decrease excludes zero roots and a factor of smaller degree with positive measure at most the minimum.
Below $\log 2$ the extreme coefficients have absolute value one, and below $\log\theta_0$ Smyth's theorem gives reciprocity for the monic irreducible minimizer.
This checks the use of v35 without a condition on powers.
The review establishes no construction of bounded scaled cost and gives no verdict on the unrestricted gap.

I checked the selected proved decisions and the relevant findings for the inputs below.
The mathematical texts before the appended histories, ending with one line feed, matched the working digests in R2292, R2294, R2296, R1890 and R2286 for v167, v169, v171, v35 and C345 v989 respectively.
The current v66 body differs from the earlier digest in R2008.
I checked the present kernel and ratio argument directly above.
I relied on R2292 for the established line theorem and checked its application here.
I did not repeat the complete transitive proof reviews.

I found the local source evidence sufficient at the stated scope.
I used the normalization in Smy08, arXiv math/0701397v2, and accepted Vou96, author manuscript Section 1, Corollary 2, at the statement scope of the recorded inspection.
For the record application I accepted the strict threshold on printed page 169 of Smy71 at the scope of its retained inspection.
I did not reopen the original papers or independently review their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v173 question](../../claims/Yin_C_G0933_v173.md#origin) | I checked the proposed use of displaced inner products with unrestricted supports. |
| [Finding](#finding) | [C933 v173 statement](../../claims/Yin_C_G0933_v173.md#statement) | I checked the hypotheses, quantifiers, normalization and conclusions of (1) through (7). |
| [Finding](#finding) | [C933 v173 cross terms](../../claims/Yin_C_G0933_v173.md#cross) | I checked the sign in (8), both extreme indices, the principal sections and (9) for every real input. |
| [Finding](#finding) | [C933 v173 jump](../../claims/Yin_C_G0933_v173.md#jump) | I checked (10) and (11), the negative powers, the impulse and the integral determinant. |
| [Finding](#finding) | [C933 v173 intervals](../../claims/Yin_C_G0933_v173.md#intervals) | I checked (12) through (15), the projection, the two residuals, the minimum and the length of the hull. |
| [Finding](#finding) | [C933 v173 compression](../../claims/Yin_C_G0933_v173.md#quotient) | I checked (16) and (17), the dimension, reversal, Schur complement and retained coefficients. |
| [Finding](#finding) | [C933 v173 lengths](../../claims/Yin_C_G0933_v173.md#scales) | I checked (18) and (19), rounding, uniformity in the root fraction and the full exponent for (4) and (5). |
| [Finding](#finding) | [C933 v173 exact correlations](../../claims/Yin_C_G0933_v173.md#blocks) | I checked the remaining class, separated blocks, difference filters and clearing of denominators. |
| [Finding](#finding) | [C933 v173 norm](../../claims/Yin_C_G0933_v173.md#norm) | I checked the quadratic extension, (20), the converse modulo the ideal and each real place test. |
| [Finding](#finding) | [C933 v173 separation](../../claims/Yin_C_G0933_v173.md#shift) | I checked indivisibility at every shift, the two displacement ranges and the divisible case. |
| [Finding](#finding) | [C933 v173 scope](../../claims/Yin_C_G0933_v173.md#limits) | I checked both length ranges, the trace comparison, the application to pairs and the restriction to shrinking records. |
| [Finding](#finding) | [C933 v167 line theorem](../../claims/Yin_C_G0933_v167.md#statement) | I checked the cost in (1) and the uniform hypotheses of (2) for the separated integral sums. |
| [Finding](#finding) | [C933 v167 projection](../../claims/Yin_C_G0933_v167.md#scales) | I checked (5) at window length $n+d$ for real data and the normalization when summing over starts. |
| [Finding](#finding) | [C933 v169 conventions](../../claims/Yin_C_G0933_v169.md#statement) | I checked the reciprocal hypotheses, shift direction and fraction of roots off the circle. |
| [Finding](#finding) | [C933 v169 observations](../../claims/Yin_C_G0933_v169.md#gram) | I checked translated matrices, the ratio bound (4) and the conditions on the multiple in (5). |
| [Finding](#finding) | [C933 v169 row distances](../../claims/Yin_C_G0933_v169.md#rows) | I checked the constrained evaluation estimate and the additional factor for the reflected root in (6) through (8). |
| [Finding](#finding) | [C933 v169 product](../../claims/Yin_C_G0933_v169.md#product) | I checked the pair contributions, exponential cancellation and uniform constants in (5). |
| [Finding](#finding) | [C933 v169 quadratic minimum](../../claims/Yin_C_G0933_v169.md#split) | I checked the minimum at fixed difference and the determinant comparison for the intervals actually used in v173. |
| [Finding](#finding) | [C933 v169 impulse](../../claims/Yin_C_G0933_v169.md#forcing) | I checked truncation, shift direction and the determinant argument with the positive coefficient indexing of v173. |
| [Finding](#finding) | [C933 v66 Gram identity](../../claims/Yin_C_G0933_v66.md#gram) | I checked the current integral bases, empty determinant and nonincrease of the squared prediction errors directly. |
| [Finding](#finding) | [C933 v171 real cost](../../claims/Yin_C_G0933_v171.md#statement) | I checked formula (1) for the unscaled rational coefficients and its homogeneity. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the consequences of (9) needed for the algebraic hypotheses along a shrinking sequence. |
| [Finding](#finding) | [C345 v989 prediction](../../claims/Yin_C_G0345_v989.md#statement) | I checked the ratio convention and (4) at width $t-d$ as used in v169. |
| [Finding](#finding) | [C345 v989 volume](../../claims/Yin_C_G0345_v989.md#width) | I checked the row norm bound in (9) with $t+1$ evaluation columns. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the monic product, natural logarithm and conversion from absolute height to total measure. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the degree, nontorsion hypothesis and constant of Corollary 2 using the recorded inspection of pages 1 and 3–4 of the author manuscript. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 and its application in v35. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the retained extent and limits of the inspection of pages 169–175 used for reciprocity. |
| [Finding](#finding) | [C933 v167 decision](../../claims/Yin_C_G0933_v167.md#decision-one-annihilator) | I checked the selected status and evidence for the line theorem, arbitrary span and the single window formula. |
| [Finding](#finding) | [R2292 finding](Yin_R_G2292_v1.md#finding) | I checked the scope of the independent finding for the line theorem, arbitrary span and the single window formula. |
| [Finding](#finding) | [C933 v169 decision](../../claims/Yin_C_G0933_v169.md#decision-signed-tails) | I checked the selected status and evidence for the prediction and product estimates, the two observations and the impulse. |
| [Finding](#finding) | [R2294 finding](Yin_R_G2294_v1.md#finding) | I checked the scope of the independent finding for the prediction and product estimates, the two observations and the impulse. |
| [Finding](#finding) | [C933 v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | I checked the selected status and evidence for the recorded Gram calculation, subject to the digest distinction above. |
| [Finding](#finding) | [R2008 finding](Yin_R_G2008_v1.md#finding) | I checked the scope of the independent finding for the recorded Gram calculation, subject to the digest distinction above. |
| [Finding](#finding) | [C933 v171 decision](../../claims/Yin_C_G0933_v171.md#decision-two-tails-and-rounding) | I checked the selected status and evidence for the normalization of the real quadratic form. |
| [Finding](#finding) | [R2296 finding](Yin_R_G2296_v1.md#finding) | I checked the scope of the independent finding for the normalization of the real quadratic form. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selected status and evidence for the algebraic hypotheses obtained at shrinking strict records. |
| [Finding](#finding) | [R1890 finding](Yin_R_G1890_v1.md#finding) | I checked the scope of the independent finding for the algebraic hypotheses obtained at shrinking strict records. |
| [Finding](#finding) | [C345 v989 decision](../../claims/Yin_C_G0345_v989.md#decision-prediction-and-clearing) | I checked the selected status and evidence for the volume estimate used in the prediction bound. |
| [Finding](#finding) | [R2286 finding](Yin_R_G2286_v1.md#finding) | I checked the scope of the independent finding for the volume estimate used in the prediction bound. |
