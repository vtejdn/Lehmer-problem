---
author: Yin
---

# Independent review of simultaneous determinant heights in C926 v60

## Finding

I found no mathematical gap in (1) through (12) or in the stated consequences at their respective scopes.
The additive term in (1) is sharp for every allowed codimension, and the coefficient of the scaling cost is sharp at codimension zero.
The example for (2) establishes the order at zero and leaves the optimal numerical coefficient in that estimate undetermined.
The arithmetic implications require the specified integral spectral data and give no construction of them.
This review concerns an intermediate Claim and gives no Task verdict.

I completed the mathematical assessment at `2027-01-01T02:05` UTC for Sheng Yin, the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0926_v60.md` of 21,278 bytes at SHA-256 `39310AA905384C176A771DC0446EB75FF5014A14D92DDE14E899367BE0FFBB02`.
I received the fixed target, the requested checks and the main agent's scope and startup information.
I formed my initial findings from the candidate and the mathematical passages of its direct inputs with assessment histories withheld.
I then checked the relevant decisions, source evidence and prior reviews of the inputs.
I used no development dialogue, author defense or earlier verdict on this candidate.

### Common scaling and logarithmic means

For $|z|=1$ the factor $z^d$ in $F_A(z)=z^d\chi_A(1/z)$ has modulus one.
For any contraction $C$ and every $0\le R\le1$, the mean of $\log|F_C(R\zeta)|$ is $\sum_i\log^+(R|\lambda_i(C)|)=0$, counting algebraic multiplicities.
Zero eigenvalues give constant factors, and a zero on the integration circle contributes an integrable logarithm.
Subtracting the radial log modulus from $d\log 2$ gives nonnegative functions with a common integral.
Their minima with the limiting function converge almost everywhere and are dominated by that integrable limit.
The absolute difference identity in the proof gives convergence in $L^1$, which passes to finite maxima by the sum of the individual absolute differences.

For the proposed $L^2$, the $j$-th excess dominates $A_jA_j^*-I$, and all the other excesses are positive semidefinite.
Factoring $I+R$ and reversing the two factors involving $S^{1/2}$ bounds the determinant ratio by $\det(I+S)$ since $(I+R)^{-1}\le I$.
The eigenvalues of $I+(A_jA_j^*-I)_+$ are $\max(1,s_i(A_j)^2)$, giving the asserted cost after taking the square root.

For an arbitrary admissible $L$, a simultaneous unitary change of coordinates diagonalizes $L$ and transports the common domain of agreement isometrically.
The matrices $A_j$ need no diagonal or commutation hypothesis.
The inequality $L^{-1}A_jA_j^*L^{-1}\le I$ makes every $B_j=L^{-1}A_j$ a contraction.
In each diagonal coordinate $w<1$, clearing the denominator of $p((w+u)/(1+wu))$ adds a multiple of $\log|1+wu|$ of mean zero.
The inverse circle map has angular derivative of modulus $(1-w^2)/|1-w\xi|^2$.
Jensen applies whenever $p(w)\ne0$, and the extended inequality holds immediately at a zero, including the identically zero slice.
At $w=1$ the point mass gives equality.
Each averaged logarithm is bounded above by the average of the maximum, so the same coordinate measures work for all matrices.
Subtracting from a common upper bound permits successive integrations even at singular slices.
On the distinguished boundary, factoring out the diagonal phases gives the common unitary left multiplier in (8).
The resulting circle means are finite by the contraction calculation.
Left multiplication preserves agreement, and the singular value minimum over subspaces gives $s_i(U_\xi L^{-1}(A-B))\le s_i(A-B)$ since $\|L^{-1}\|\le1$.

### Transfer and the sharp constant

In (9), $A_jTT^*A_j^*=A_jA_j^*-CC^*\le W^2$ puts the range of $A_jT$ inside the range of $W$.
Inverting $W$ there and setting the inverse to zero on its kernel yields $WX_j=A_jT$ and $X_jX_j^*$ bounded by the orthogonal projection onto that range.
For $|z|<1$, factoring $I-zC$ and reversing the rectangular factors leaves the determinant of size $r$ with the stated minus sign.
For $y=(I-\bar zC^*)^{-1}Tv$, the vector $Tv$ lies in $\operatorname{ran}T$ and $C^*y$ lies in its orthogonal complement by $CT=0$.
Consequently
$$
\|H(z)^*v\|^2
=|z|^2\|Wy\|^2
=|z|^2\bigl(\|v\|^2-(1-|z|^2)\|C^*y\|^2\bigr)
\le |z|^2\|v\|^2 .
$$
This includes $r=d$ with $C=0$, and $r=0$ gives a single common contraction after scaling.

At radius $R<1$ all eigenvalues of $H(z)X_j$ lie in the closed disk of radius $R$.
The positive excess of $\log|\det(I_r-H(z)X_j)|$ above $rb$ is at most the sum of the scalar positive excesses, each bounded by the Poisson extension of $g_b$.
In the absolutely and uniformly convergent expansion of the Poisson kernel, every positive power sum is a trace of an analytic matrix power vanishing at zero.
Its circle mean is zero, even for defective matrices.
This gives the exact mean $r\int g_b\,d\nu$ for the sum of majorants without any labeling of moving eigenvalues.
Removing the common log of mean zero and summing the $m$ excess bounds proves the radial inequality, and the preceding $L^1$ argument gives its boundary value.

For the stated $b$ the active arc has angular half-width $\pi/m$ about $-1$.
Its probability $1/m$ cancels the threshold term and leaves exactly $c_m$.
The rotated arcs for the $m$ roots of unity partition the circle up to endpoints, and the common block contributes zero mean, giving equality for every $r$.
Taking all matrices equal to $aI=L$ with $a>1$ gives $H=d\log a=\log\det L$ at $r=0$.

### Singular values of the difference

With $B-A=U\Delta V^*$, reversing the rectangular factors in the determinant quotient gives $F_B/F_A=\det(I-zD)$, where $D$ is the lower left block of $K$.
In singular coordinates the expansion in the diagonal entries of $-z\Sigma$ has complementary unitary minors as coefficients up to a common phase.
Each such minor has modulus at most one by the contraction bound on its submatrix.
Hence $\log^+|F_B/F_A|$ is bounded above by $\sum_j\log(1+s_j(D))$.
Intersecting a minimizing subspace with the column subspace gives relative codimension at most the original codimension, and row projection decreases norms.
This gives $s_j(D)\le s_j(K)$.

The middle factor $2I-zA-\bar z A^*$ in the resolvent identity dominates $2(1-|z|)I$, so $K+K^*\ge0$.
For every $t>0$, $(I+tK)^*(I+tK)\ge I+t^2K^*K$ and $I+tK$ is invertible throughout the disk.
On every radius $0<R_0<1$ the mean of $\log|\det(I+tK)|$ is therefore $\log\det(I+tS^*S)$ by the zero-free formula on that closed subdisk.
The two diagonal blocks at the center are $I+t\Delta$, and the positive Schur complement is bounded above by the second block.
The squared modulus of the determinant and the two blocks give the factor four in (10).

For $x>0$ the derivative of the scalar integral with prefactor $1/\pi$ is
$$
\frac{2x}{\pi}\int_0^\infty\frac{t^2\,dt}{(1+t^2)(1+x^2t^2)}
=\frac{x}{x^2-1}(1-1/x)=\frac{1}{1+x}
$$
for $x\ne1$, with the same value at one by continuity.
On compact positive $x$ intervals the derivative integrand is bounded by a constant times $(1+t^2)^{-1}$.
For $0\le x\le1$ the integrand is dominated by its integrable value at $x=1$, so the integral tends to zero as $x\downarrow0$.
Nonnegativity permits integration of (10) in either order.
Adding the zero mean of $\log|F_A|$ at the same radius and passing to the boundary proves (2) for contractions.
Equation (8) gives the scaled version, and monotonicity of $\Phi$ gives the unscaled one.

Below $1/u$ the linear contribution to $\Phi$ is $u\log(1+u^{-2})/(2\pi)$ and the integrated quadratic error is $O(u)$.
The tail is at most $(u/\pi)\int_1^\infty v^{-2}\log(1+v)\,dv$.
Continuity away from zero extends the stated upper estimate through $u=2$.
For $h\le\theta\le1$ the interval of the cotangent integral lies in $[\theta,2\theta]\subset(0,2]$, where $s\cot(s/2)$ has a positive lower bound.
Integration of the positive log ratio gives the required lower bound of order $h\log(1/h)$ with scalar difference of size asymptotic to $h$.

### Arithmetic implications

A zero root could be removed without cost, and a proper factorization over the integers would supply a factor of lower degree with positive measure at most $\mu$.
Both possibilities contradict the strict drop.
For degree $j$ and measure at most $\log 2$, the coefficient of degree $j-i$ has modulus at most $2\binom ji$, so shrinking records require $d\to\infty$.
Irreducibility and positive measure exclude torsion.
On the tail $e^\mu$ is below the real root greater than one of $x^3-x-1$, so Smyth's theorem gives reciprocity, constant one and inverse pairs without fixed points.
If a power of a root $\alpha$ generated a proper subfield $L$ of $\mathbb Q(\alpha)$, all extensions of an embedding of $L$ would give $\alpha$ equal modulus.
The relative norm $\gamma$ would then have smaller degree and positive total measure $\mu/[L:\mathbb Q(\gamma)]\le\mu$, contradicting strict decrease.
The $d$ independent shifts in length $2d$ give $\gamma_{2d}=d^{-1}\log\det(V^*V)-2\mu$ exactly.
In C933 v181 (7) the next increment is at most $G$, so $G\ge(1/512-o(1))k$ with $k\sim(2/\mu)^{1/3}$ as used in v226.

Both finite coefficient maxima are one by integrality and the constant terms.
Every embedding extends equally often to a common finite Galois field, so repeating the numerical matrices preserves the average including both members of a complex pair.
Using $\ker(A-B)$ as the common domain gives the rank term at each size and embedding, so the minimum in (3) is taken before averaging.
For $F=Y$ in C904 v333 the original span is $\deg Y\le d$ and the active set has size $\rho d$.
Each root survives at exactly $\rho|\Gamma|$ elements of the Galois group $\Gamma$ by transitivity and double counting.
Each conditional mean is thus bounded above by the full mean of the positive parts divided by $\rho$, even for a moving subset.
At penalty $R=3$, writing $a=\deg Y/d$, the expression $2\mathcal E(h_R)+(3-a)\delta_R-(1+a)\mu$ is at least $(2/3)X_R-2\mu$.
The fixed penalty estimate gives $X_3\asymp G$.
Thus (2) of v333 gives $I(Y/P)\gg\rho G$ with an absolute constant.
The joint height is $\mu+I(Y/P)\le\mathcal B$, proving (4).

For rational integral $Y$ any shared root forces divisibility by $P$, and the degree and constant terms then force equality.
For $Y\ne P$ a single complex realization suffices over $\mathbb Q$.
The expansion hypothesis supplies a scaling of cost $o(G)$, and for every such scaling both terms in the minimum must be $\gg G$.
The scaled singular values lie in $[0,2]$, so the bound for $\Phi$ gives (5).
Their sum $\tau$ is positive and at most the original trace norm.
At size $d$ concavity gives the upper bound $\tau\log(2\mathrm e d/\tau)$, which is $o(G)$ under the proposed trace norm condition since $\tau\log(1/\tau)\le1/\mathrm e$ and $G\to\infty$.

For arbitrary degrees the torsion factor $D^\sigma$ adds no nontorsion poles.
Full survival persists at every embedding by invariance of the root set of $P$.
All the nontorsion poles are then simple and form the single class $P_1=P$ in C904 v309 (7), with exponent one and height bound $\mathcal B$.
This gives (6) including the cubic factor and exponent $-36\mathcal B$.
With partial survival a simple pole remains exactly at each surviving root, so counting represented inverse pairs gives precisely $q$ of C904 v310.
Its disjunction with exponents $8\mathcal B$ and $12\mathcal B$ holds pointwise on the sufficiently late records satisfying its (1).
If the gap fails, eventual failure of that selection would allow descent through successive square-root degree bounds with total logarithmic penalty at most $2/\log d_0$ above a fixed cutoff $d_0$.
The positive minimum at the cutoff would contradict shrinking measures.

### Compression and source scope

For a rank $r$ idempotent choose a basis $U$ of its range and take $V^*$ to give the coordinates of the idempotent's output in that basis.
Then $V^*U=I_r$, and the complementary minor expansion in C1019 v3 makes $W$ monic of degree $n-r$ for $n=\deg Q$, including $W=1$ at $r=n$.
The two lifts over each $t_i$ give the factor $1-t_i z+z^2$ for $Z$.
The averaged scalar fractions for $ZJ$ contribute $(1-z^2)/(1-t_i z+z^2)$ in each coordinate of the compressed resolvent.
Reversing the products and clearing denominators yields $F_{ZJ}=(1-z^2)^rW^\sharp$ as a polynomial identity, including repeated parameters and endpoints.
The isometry in the reflection and invertibility of $Z$ give $\operatorname{rank}(Z-ZJ)=r$.

Each reciprocal pair gives its larger log modulus to $E(Z)=m(Q^\sharp)$.
For a singular value $\gamma$ of the off-diagonal block of the idempotent, $s_i=\sqrt{1+\gamma^2}$ and the expanding factor of the reflection is $s_i+\gamma$.
Its log is $\operatorname{arcosh}s_i$, and all remaining unit singular values cost zero.
Writing $S=(JJ^*-I)_+$, the proposed $L^2=B_0+ZSZ^*$ dominates all three required matrices.
Since $B_0^{-1/2}Z$ is a contraction, the determinant ratio is $\det(I+S^{1/2}Z^*B_0^{-1}ZS^{1/2})\le\det(I+S)$.
Subtracting the common mean $m(Q^\sharp)$ from (1) now gives (11).

When $Q^\sharp=P$, the trace roots are distinct and avoid both endpoints because $P$ has simple roots and excludes $\pm1$.
Every surviving trace gives two surviving lifts, preserving $\rho$.
The polynomial $(1-z^2)^rW^\sharp$ has algebraic integer coefficients, degree $2r+2(n-r)=d$ and constant term one, so averaging (11) and using the lower bound for $I(Y/P)$ gives (12).
For $Q^\sharp=PD$, the conjugate lifts have mean $\mu$ since the conjugate torsion factors have constant term one and measure zero.
Over a common coefficient field the displayed replacement for $\mathcal B$ thus bounds the joint height directly, which suffices for (6) and (7) with their separate survival conditions.
The idempotents may have arbitrary complex entries at each embedding.

I used the recorded source inspections at statement and applicability depth.
Den09, arXiv 0905.0604v1, Section 1, pages 1–2, supplies the natural logarithm and Haar probability convention.
The root sum in its audit follows from Hay59, TIFR electronic edition, Part I, Section 1.2, printed pages 3–4, formula (1.2).
Removing a power of the variable preserves the boundary modulus, and adding the interior corrections to the logarithm of the remaining constant term retains the full log modulus of the leading coefficient.
The centered formula and boundary argument suffice despite the recorded display issue in the electronic theorem.
Smy71, printed page 169, applies to the monic irreducible record at the strict multiplicative threshold.
I found no outstanding source issue at these interfaces.
I checked the selected proved decisions of the six direct Claim inputs and of C933 v181 and v212 against the relevant independent findings listed below.
For each of those eight Claims, the SHA-256 digest of the bytes through the final prose newline matches the corresponding review evidence.
I relied on the earlier evidence within those scopes without a new audit of the original publications or of every upstream proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0926_v60.md#origin) | I checked the role of the earlier exterior bound and the question about small differences. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v60.md#statement) | I checked the dimensions, codimensions, scaling, both inequalities and all sharpness claims in (1) and (2). |
| [Finding](#finding) | [Arithmetic statements](../../claims/Yin_C_G0926_v60.md#arithmetic) | I checked the quantifiers for (3) through (7), the varying realizations and both survival conditions. |
| [Finding](#finding) | [Common metric](../../claims/Yin_C_G0926_v60.md#scaling) | I checked the determinant budget, unrestricted positive scaling, coordinate means and invariances in (8). |
| [Finding](#finding) | [Contraction transfer](../../claims/Yin_C_G0926_v60.md#transfer) | I checked the range condition, the determinant factorization and the adjoint estimate in (9). |
| [Finding](#finding) | [Sharp constant](../../claims/Yin_C_G0926_v60.md#constant) | I checked the trace averages, the radial limit, the arc integral and both equality examples. |
| [Finding](#finding) | [Singular values](../../claims/Yin_C_G0926_v60.md#size) | I checked (10), the integral identity, the order at zero and the scalar lower bound. |
| [Finding](#finding) | [Arithmetic proof](../../claims/Yin_C_G0926_v60.md#records) | I checked the field extension, the survival hypotheses, the selected disjunction and the trace norm consequence. |
| [Finding](#finding) | [Trace compression](../../claims/Yin_C_G0926_v60.md#compression) | I checked both lifts, the common determinant cost, (11), (12) and the version with torsion factors. |
| [Finding](#finding) | [C926 v53 comparison](../../claims/Yin_C_G0926_v53.md#unrestricted) | I checked (27) as the bounded rank and expansion comparison used for context only. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability convention of Section 1 of the preprint. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, monomial removal and boundary zeros. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) for disk maps, contraction factors and rational functions on closed subdisks. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked finite attainment, strict decrease, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published theorem inspection used through C933 v35. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality and the exclusions of zero and one. |
| [Finding](#finding) | [C933 v226 determinant](../../claims/Yin_C_G0933_v226.md#records) | I checked the length, shift count, normalization and growth in (3). |
| [Finding](#finding) | [C933 v226 comparison](../../claims/Yin_C_G0933_v226.md#lengths) | I traced the lower estimate for the determinant to C933 v181 (7). |
| [Finding](#finding) | [C933 v181 growth](../../claims/Yin_C_G0933_v181.md#statement) | I checked the reciprocal hypothesis, powers, choice of even integer and estimate at twice the degree. |
| [Finding](#finding) | [C933 v181 increment](../../claims/Yin_C_G0933_v181.md#linear) | I checked how the next prediction increment gives the lower bound for the determinant. |
| [Finding](#finding) | [C904 v333 span](../../claims/Yin_C_G0904_v333.md#statement) | I checked the integral numerator, original span, surviving roots, Galois field and uniform lower bound. |
| [Finding](#finding) | [C904 v333 survival](../../claims/Yin_C_G0904_v333.md#products) | I checked the incidence normalization and the factor from taking positive parts in (2). |
| [Finding](#finding) | [C904 v333 penalty](../../claims/Yin_C_G0904_v333.md#scale) | I checked the specialization of (11) at penalty three and span ratio at most one. |
| [Finding](#finding) | [C933 v212 majorant](../../claims/Yin_C_G0933_v212.md#statement) | I checked the energy normalization, the probability density and the sign of the penalty terms. |
| [Finding](#finding) | [C933 v212 growth](../../claims/Yin_C_G0933_v212.md#records) | I checked (7) for a fixed penalty greater than one on the same record sequence. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the counting of complex pairs, all finite terms and the joint torus height convention. |
| [Finding](#finding) | [C904 v309 pole orders](../../claims/Yin_C_G0904_v309.md#orders) | I checked the invariance required for (7) and the primitive class of simple poles. |
| [Finding](#finding) | [C904 v309 bound](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the selection of the whole class and the cubic factor with exponent minus thirty-six times the height bound. |
| [Finding](#finding) | [C904 v310 poles](../../claims/Yin_C_G0904_v310.md#statement) | I checked (1) and (2) for actual inverse pairs after cancellation, arbitrary degrees and variable height. |
| [Finding](#finding) | [C904 v310 selection](../../claims/Yin_C_G0904_v310.md#selection) | I checked the degree descent and the bounded sum of losses under failure of the gap. |
| [Finding](#finding) | [C904 v310 disjunction](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the comparison with the earlier minimum on sufficiently late selected records. |
| [Finding](#finding) | [C1019 v3 output](../../claims/Yin_C_G1019_v3.md#statement) | I checked the hypotheses for a complex idempotent and the definition and degree of the monic output in (1). |
| [Finding](#finding) | [C1019 v3 lifts](../../claims/Yin_C_G1019_v3.md#reflection) | I checked the determinant identity (7), repeated parameters, invertibility of the lift and the rank of the change. |
| [Finding](#finding) | [C1019 v3 blocks](../../claims/Yin_C_G1019_v3.md#volumes) | I checked the singular values of the reflection and the sum of inverse hyperbolic cosines. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I verified the independent coverage of strict records and the norm descent in C933 v35. |
| [Finding](#finding) | [R2806](Yin_R_G2806_v1.md#finding) | I verified the coverage of the determinant and its growth inputs in C933 v226. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I checked the binding for (7) and the increment argument of C933 v181. |
| [Finding](#finding) | [R2517](Yin_R_G2517_v1.md#finding) | I checked the binding for the fixed penalty comparison in C933 v212. |
| [Finding](#finding) | [R2938](Yin_R_G2938_v1.md#finding) | I checked the evidence for the moving surviving set and the span bound of C904 v333. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the scope of the independent finding on whole pole classes in C904 v309. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked the evidence for the selection and uniform alternatives in C904 v310. |
| [Finding](#finding) | [R3125](Yin_R_G3125_v1.md#finding) | I checked the coverage of the compression formula and determinant identity in C1019 v3. |
| [Finding](#finding) | [R3126](Yin_R_G3126_v1.md#finding) | I checked the coverage of multiplicities and singular blocks for the same C1019 v3 input. |
