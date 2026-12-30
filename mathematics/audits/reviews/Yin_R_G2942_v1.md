---
author: Yin
---

# Independent review of weighted approximation on arbitrary subsets

## Finding

I found no mathematical gap in (1)–(11) or their stated consequences in [C904 v335](../../claims/Yin_C_G0904_v335.md#statement).
In particular, the common weight suffices for (6) without any restriction on the discriminant deficit.
The lower bound in (10) takes the moment over embeddings before the positive logarithm.
This finding concerns the intermediate estimates and field inclusions only.
It gives no construction of the required approximants and no Task verdict.

I completed this review at 2026-12-30T18:44 UTC for Sheng Yin, the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in proof development.
I checked the entire working file `Yin_C_G0904_v335.md` with SHA-256 `B6D14A62D96B1EEF82359EF600703F62DFBB0BE71E6D0ABE203E2982848D94D8`.
The brief included the scope, mathematical context and earlier adoption notices.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the fixed input decisions, their selected findings and bindings, and the relevant local source inspections.
I received no proof development dialogue or author defense.

### The two estimates at one family of densities

Irreducibility in characteristic zero gives distinct roots, and the constant term makes every root a unit.
Since $P\nmid F$, at least one root survives.
Writing $k=\operatorname{ord}_0 F$, the polynomial $X^{-k}F$ vanishes on the complement of $S$.
Division by the monic product $P/D$ therefore gives integral $Y$ of degree $s-d+n$, nonzero on $S$.
Both evaluation products are nonzero algebraic integers, so their normalized logarithms are nonnegative by the absolute field norm with divisor $n[K:\mathbb Q]$.
The removed monomial has modulus one on the circle and its product over $S$ is a unit.
The approximation error still uses the original $F/P$.

The cap and mass in C933 v212 give the hypotheses of C904 v334 at $p=p_R$.
The splitting there assigns the densities to all roots before choosing any subset.
Transitivity gives each root inclusion probability $n/d$ under the uniform embeddings, including both members of each complex pair.
Thus $p_\sigma$ has mass one, $np_\sigma\le dp_R$ and $\mathbb E_\sigma p_\sigma=p_R$.
The logarithms of the nonzero rational functions are integrable against these bounded densities, including at circle zeros and poles.

In the first bound of v334 (4), $-\int p_Ru_P\,d\nu=B_R-\mu$ and the degree charge is $qA_R$.
In the second, $l=d\ge n$ gives $2(d-n)+(s-d+n)+n=d+s$.
For $j=\lfloor d/n\rfloor$ complete blocks the lower bound per root before averaging is $\log j+(j-1)\log|\sigma(D(0))|$.
The last term averages to zero by the unit norm.
This gives $\log d$ for $n=1$ after averaging and zero for the empty shift determinant when $n=d$.
Both bounds apply to the same averaged integral.
Taking their maximum and using $A_R-\mu=\delta_R$ gives (7).

Put $e_\sigma=W(f^\sigma-a)$.
The inequality $W|f^\sigma|\le |a|+|e_\sigma|$ gives the pointwise upper bound with cost $\log 2$.
The two common terms average against $p_R$, costing at most $Mt$ and exactly $J_R(a)$.
This averaging uses the same $W$ and $a$ at every embedding.
Separate weights would leave the individual integrals against $p_\sigma$.
For finite $r$ and finite cost, each $\int |e_\sigma|^r\,d\nu$ is finite.
The inequality $r\log^+ y\le\log(1+y^r)$ and Jensen's inequality for $p_\sigma\,d\nu$ give the claimed bound because
\[
 1+\int p_\sigma |e_\sigma|^r\,d\nu
 \le M e^x\left(1+\int |e_\sigma|^r\,d\nu\right).
\]
At infinity the essential supremum bounds the integral of the positive logarithm directly.
This proves (8) and hence (1), with infinite cost immediate.
In the maximum, weighting the first term by $1-1/r$ and the second by $1/r$ cancels $x/r$ up to $(\log 2)/r$ since $j\ge e^x/2$.
This proves (2) also at both endpoints.

### The moving penalty and the span

The record minimum includes equal degree competitors.
Finiteness at each bounded degree below measure $\log 2$ gives $d\to\infty$.
Each root $\alpha$ is a nonzero algebraic integer distinct from one, so on the tail the strict Smy71 threshold applies to $e^\mu$ and gives reciprocity with constant term one.
Neither $1$ nor $-1$ is a root, so inverse pairing gives even degree.
If $L=\mathbb Q(\alpha^m)$ were proper in $H=\mathbb Q(\alpha)$ for some integer $m\ge1$, the extensions of each embedding of $L$ would have equal modulus on $\alpha$.
For $\gamma=N_{H/L}\alpha$ this gives $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$, contradicting strict decrease since the unit $\gamma$ has smaller degree.
This checks the record hypotheses for both determinant comparisons.

C933 v226 gives $G\gg\mu^{-1/3}$ and $G\le Z\ll G\Lambda$ with the stated dimension and subtraction in $\gamma_l$.
Thus $\Lambda=O(\log G)$ and $\varepsilon\le R/R_0\ll\varepsilon\Lambda$ for $R=\varepsilon Z/\mu$.
Since $\varepsilon\Lambda^2\to\infty$, both $R$ and $R/2$ are in the range of v226 (11).
Testing the minimum at $R/2$ with $h_R$ gives
\[
 0\le R\delta_R\le 2(X_R-X_{R/2})=O(\varepsilon^2 Z).
\]
The contact identity gives $B_R=2X_R-R\delta_R$, so $\delta_R=O(\varepsilon\mu)$ and $B_R+\delta_R=Z+O(\varepsilon^2 Z)$.
Here $\mu=o(\varepsilon Z)$ follows already from $\Lambda=O(\log G)$ and $Z\ge G$.
For $0\le q\le 2Z/\mu$ the excess charge $(1+q)\delta_R$ is $O(\varepsilon Z)$, and $Mt\le C(\mu+\varepsilon Z)$ includes $t=0$.
Only the determinant and obstacle estimates for $P$ enter from v226.
The restrictions on its separate minimization over integer numerators and positive budgets play no role here.

The half moment gives $J_R(a)\le 2\log(1+CM)$ by concavity, and $\log M=O(\Lambda)=o(\varepsilon Z)$.
For $XP'/(dP)$ the two root groups in v333 (9) give averages of analytic fractions with real part at least $1/2$ and value one at zero.
For each nonempty group the principal square root has mean real part one on inner circles, so Fatou's lemma bounds the half moment by $\sqrt2$ before including the exterior constant.
Subadditivity gives $1+2\sqrt2\le4$.
Replacing the two entries of the maximum by $Z+X_S$ and $x$ costs at most $O(\varepsilon^2 Z)+\log 2$.
This proves (3) after moving $(1+q)\mu$ to the left and taking the same convex combination.
The errors are uniform in $r$, the support and the field degree.

Dividing by $Z$ gives (4) for small cost since both normalized log norms are nonnegative and $\mu/Z\to0$.
For $q>2Z/\mu$ the span suffices directly.
When $x=o(Z)$ the first entry restores proportion one even at $r=1$.
The general proportion is one half at $r=2$, one at infinity and tends to zero as $r\downarrow1$.

### Simultaneous omission and the quotient

For $g$ fixing $K_I$, the difference $B=F^g-F$ is integral with support in $I$ and $WB^\sigma/P=e_{\sigma g}-e_\sigma$ almost everywhere.
Each error norm is at most $\exp(a_\tau)$ at its embedding $\tau$.
For finite $r$, $(1+y^r)^{1/r}\le1+y$ for $y\ge0$, and $\max(1,y)\le1+y$ at infinity.
The triangle inequality and nonnegativity of $a_\tau$ therefore bound the individual log cost of $B$ by $\log 3+a_{\sigma g}+a_\sigma$.
Right translation permutes all embeddings, giving (9) even for $B=0$.

If $P\nmid B$, its span $s_B$ is at most $\max I-\min I$.
Applying (3) at target zero gives the uniform inequality
\[
 \frac{s_B\mu}{dZ}
 \ge 1-\frac1r-O_C(\varepsilon)
     -\frac{\mu+\log 3+2L_r}{Z}.
\]
The interval bound ensures $s_B/d\le 2Z/\mu$ whenever such an interval exists.
The error tends to zero independently of $g$, the location of $I$ and the surviving roots of $B$.
It is eventually smaller than the fixed $\eta$, a contradiction.
This uses no moment bound on $a$ because the target cancels before applying (3).
Thus $P\mid B$, and uniqueness of the remainder gives $U^g=U$ coefficientwise.
The finite Galois extension $K/\mathbb Q$ remains normal and separable over $K_I$, so its fixed field under these automorphisms is $K_I$.
This proves (5) without requiring $K_I/\mathbb Q$ to be normal.

For $\eta<1-1/r_*$ the interval $[0,d-1]$ is admissible eventually since $Z/\mu\to\infty$.
Outside it every coefficient of $F$ comes from $PJ$, giving $K_I\subseteq\mathbb Q(J)$ even for $J=0$.
This proves (6) for arbitrary quotient degree.
With $r=2$, $W=\sqrt w$ and $a=XP'/(dP)$, both the cost and loss agree exactly with v333.
The contradiction applies to every nonempty surviving subset of a difference, eliminating the earlier hypothesis $E(P)\le(2-\eta)Z$ in v333 (7).

### Fixed penalty and the order of averaging

Set $\theta=1-1/r_*>0$ and fix $R>1$ with $\theta M\ge2(1+C)$.
For $q\le C$, nonnegativity of $X_S$, the energy and $\delta_R$ allows the replacement of $1-1/r$ by $\theta$ in (2).
Since $B_R+\delta_R=2\mathcal E(h_R)+M\delta_R$, the coefficient of $\delta_R$ after subtracting $(1+q)A_R$ is at least $\theta M/2$.
The energy coefficient is $2\theta$, so (1) gives
\[
 L_r+Mt\ge\mathcal R(Y)+\theta X_S+\tfrac{\theta}{2}X_R
             -(1+C)\mu-O_{C,r_*}(1).
\]
The bounded error includes $J_R(a)$ at this fixed cap.
By v212 (7), $X_R\gg_R G\to\infty$, absorbing the additive losses.
Since $M(t+L_r)\ge Mt+L_r$, division by the fixed $M$ proves (11).

For each finite extension $\log^+\max_\sigma |f^\sigma|$ is integrable since it is bounded by the finite sum of the individual positive logarithms.
The target half moment gives the same integrability for $|a|$.
Thus $b$ is finite almost everywhere and $W=1/\max(1,b)$ has finite loss $\int\log^+ b\,d\nu$.
For finite $r$ concavity over embeddings places their arithmetic mean inside the logarithm in the upper bound for $L_r$.
The integral there is exactly $\int(Wb)^r\,d\nu\le1$ by finite averaging.
For $r=\infty$ every weighted error has essential supremum at most one.
Hence the costs are at most $(\log2)/r$ and zero respectively, which proves (10) from (11) since $G$ diverges.
The pointwise moment precedes $\log^+$ and circle integration.
For boundedly many distinct conjugate functions the maximum of the positive logarithms of their error moduli is bounded by their sum, with equal multiplicities by the group action.
This comparison gives no uniform replacement by the mean of individual positive logarithms for unbounded orbit size.

Finally, $t+L_r=o(G)$ passes to $B$ at target zero by (9).
If $P\nmid B$ and $B$ is supported in an interval of span at most $Cd$, this contradicts (11) for $B$ with that fixed $C$.
The same fixed field argument gives both stated inclusions, with unrestricted original span.
If $\int\log^+ b\,d\nu=o(G)$, that assumption itself supplies finite loss on the tail, and the same weight gives bounded cost without any half moment hypothesis.

### Evidence and limits

I checked the selected proved decisions and the applicable independent findings listed below.
For each of the five earlier Claims, removing the assessment appendix and ending the preceding body with one newline reproduces the digest in its review.
I used these findings only at the indicated interfaces.
The strategy and Task references supply context.
I found the recorded source evidence sufficient for the uses here.
I used the retained inspections of Den09 v1, Hay59, Smy71 and Mil22 without a new review of the original source proofs or a full audit of earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v335 comparison](../../claims/Yin_C_G0904_v335.md#origin) | I matched the earlier support loss and the proposed improvement at a common weight. |
| [Finding](#finding) | [C904 v335 statement](../../claims/Yin_C_G0904_v335.md#statement) | I checked all finite hypotheses, cancellation, norm signs, density data, endpoints and bounds (1) and (2). |
| [Finding](#finding) | [C904 v335 records](../../claims/Yin_C_G0904_v335.md#records) | I checked the determinant lengths, uniform estimates in (3), arbitrary spans in (4) and limiting proportions. |
| [Finding](#finding) | [C904 v335 field inclusions](../../claims/Yin_C_G0904_v335.md#field) | I checked (5) and (6), the simultaneous interval quantifier and the weaker target assumption. |
| [Finding](#finding) | [C904 v335 finite proof](../../claims/Yin_C_G0904_v335.md#proof) | I checked the two applications at the same densities in (7), the common terms in (8) and the convex combination. |
| [Finding](#finding) | [C904 v335 moving penalty](../../claims/Yin_C_G0904_v335.md#scale) | I checked the two penalties, derivative estimate, error terms, half moment and span ranges. |
| [Finding](#finding) | [C904 v335 omission proof](../../claims/Yin_C_G0904_v335.md#omission) | I checked (9), uniformity for all automorphisms, the fixed field step and removal of the deficit condition. |
| [Finding](#finding) | [C904 v335 embedding moments](../../claims/Yin_C_G0904_v335.md#aggregate) | I checked the fixed penalty, (10) and (11), the order of the moment and logarithm, and the final field implications. |
| [Finding](#finding) | [C904 v334 simultaneous bounds](../../claims/Yin_C_G0904_v334.md#statement) | I checked the input hypotheses and normalization of (2)–(5) at the stripped numerator and length equal to the full degree. |
| [Finding](#finding) | [C904 v334 splitting](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked positivity, mass and the smoothed sum before taking the limit. |
| [Finding](#finding) | [C904 v334 common densities](../../claims/Yin_C_G0904_v334.md#limit) | I checked that the limiting decomposition precedes subset selection and yields the required embedding averages. |
| [Finding](#finding) | [C904 v334 first estimate](../../claims/Yin_C_G0904_v334.md#mixed) | I matched the full numerator product, complementary resultant and degree charge. |
| [Finding](#finding) | [C904 v334 second estimate](../../claims/Yin_C_G0904_v334.md#energy) | I checked the determinant normalization, sign of the energy term and degree coefficient for the reduced denominator. |
| [Finding](#finding) | [C904 v334 complete blocks](../../claims/Yin_C_G0904_v334.md#blocks) | I checked the floor, determinant factor, unit average and endpoint lengths. |
| [Finding](#finding) | [C904 v333 earlier comparison](../../claims/Yin_C_G0904_v333.md#statement) | I compared the weight, loss, target, support term and discriminant hypothesis in (3), (4) and (7). |
| [Finding](#finding) | [C904 v333 derivative target](../../claims/Yin_C_G0904_v333.md#weights) | I checked the analytic fractions, boundary limit and constant four in (9). |
| [Finding](#finding) | [C904 v333 penalty calculation](../../claims/Yin_C_G0904_v333.md#scale) | I checked the window and the small error estimates for the original polynomial down to zero span. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment through the current degree, reciprocity, units and the norm descent for every positive power. |
| [Finding](#finding) | [C933 v212 obstacle](../../claims/Yin_C_G0933_v212.md#statement) | I checked the energy normalization, signed pairing, density and penalty in (1)–(2). |
| [Finding](#finding) | [C933 v212 density cap](../../claims/Yin_C_G0933_v212.md#contact) | I checked the mass, continuous majorant and contact identity for the weighted integral. |
| [Finding](#finding) | [C933 v212 penalty slope](../../claims/Yin_C_G0933_v212.md#derivative) | I checked the excess mean and the direction of the secant estimate. |
| [Finding](#finding) | [C933 v212 fixed penalty](../../claims/Yin_C_G0933_v212.md#records) | I checked the record hypotheses and scale of (7) for a fixed penalty greater than one. |
| [Finding](#finding) | [C933 v226 normalization](../../claims/Yin_C_G0933_v226.md#statement) | I matched the objective and distinguished the separate restrictions on the integer minimum. |
| [Finding](#finding) | [C933 v226 determinant parameters](../../claims/Yin_C_G0933_v226.md#records) | I checked the ceiling, shift determinant, growth of the two scales and logarithmic parameter in (3). |
| [Finding](#finding) | [C933 v226 uniform comparison](../../claims/Yin_C_G0933_v226.md#lengths) | I checked the lengths, interval and relative error of (11) at both moving penalties. |
| [Finding](#finding) | [C933 v226 choice of penalty](../../claims/Yin_C_G0933_v226.md#rate) | I checked the concavity estimate and the range needed for the loss terms. |
| [Finding](#finding) | [Mil22 fixed field](../literature/Mil22/readme.md#finite-splitting-field) | I matched the fixed field and orbit assertions to the recorded Kea Books statements of Theorem 3.10 on pages 44–45 and Remark 3.14 on page 46. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded conventions of arXiv 0905.0604v1, Section 1, for probability normalization, the leading coefficient and monomial invariance. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded boundary convention for the TIFR edition, Part I, Section 1.2, formula (1.2), after removing any center zero. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 and the exclusions for the record root. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope on pages 169–175 and the inapplicability of the constant endpoint qualification. |
| [Finding](#finding) | [R2941 finding](Yin_R_G2941_v1.md#finding) | I checked the prior independent evidence and bindings for the simultaneous decomposition, both lower bounds and block average in C904 v334. |
| [Finding](#finding) | [R2938 finding](Yin_R_G2938_v1.md#finding) | I checked the prior independent evidence and bindings for the half moment, penalty scale and conditional field comparison in C904 v333. |
| [Finding](#finding) | [R1890 finding](Yin_R_G1890_v1.md#finding) | I checked the prior independent evidence and bindings for strict minima and power preservation in C933 v35. |
| [Finding](#finding) | [R2517 finding](Yin_R_G2517_v1.md#finding) | I checked the prior independent evidence and bindings for the density, penalty and fixed parameter growth in C933 v212. |
| [Finding](#finding) | [R2806 finding](Yin_R_G2806_v1.md#finding) | I checked the prior independent evidence and bindings for the length comparison and optimization in C933 v226. |
