---
author: Yin
---

# Independent review of the cubic phase on three copies of a reciprocal order

## Finding

I found no mathematical gap in the statement or proof of [C926 v62](../../claims/Yin_C_G0926_v62.md#statement) at the cited input scopes.
The uniform upper estimates, dual identity, equal-weight nonvanishing and quantitative bounds hold with the stated restrictions.
The lower bound needed to contradict (5) remains open.

I reviewed the entire working file for Sheng Yin at 2027-01-01T18:38 UTC as an isolated agent with no role in developing the proof.
Its SHA-256 was `7A8E0D4D0C476E328B49BEF9696583D886C5A46CDE0FBA9D82DB4929D45A7492`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the applicable input decisions, the relevant portions of their selected reviews and the local source evidence.
I used no development dialogue or author defenses.
This finding concerns the intermediate Claim alone and makes no adoption or Task decision.

### The record and the lattice

With Haar probability and natural logarithms, removing a power of the variable preserves the integral.
The centered Jensen formula adds $\log(1/|z_i|)$ for each remaining interior zero to the logarithm of the absolute constant coefficient.
This leaves the full $\log|a|$ and the exterior contributions, with multiplicities and integrable circle zeros.
The constant polynomial two supplies a ceiling under which the coefficient of $X^{j-i}$ in degree $j$ has absolute value at most $2\binom ji$.
Finiteness at each bounded degree gives attainment and forces strict drops at unbounded degrees if the infimum is zero.
Below $\log\theta_0<\log 2$ a minimizer has unit leading coefficient up to sign, and removing a zero root or taking a positive-measure proper factor would contradict the strict drop.
Smy71 applies to the monic irreducible minimizer since its root differs from zero and one and $e^\mu<\theta_0$.
Reciprocity gives constant term one, the order involution and the pairing of the logarithms with their negatives.
Their positive and negative parts thus each sum to $\mu$, so $0<h\le\mu$ and $0<S\le2\mu h$.

A cube root of $\alpha$ in $K$ would be integral by the monic equation $P(X^3)=0$ and have length $d h_{\rm abs}=\mu/3$.
For any nonzero integral element of positive length the length equals its minimal polynomial measure times the field index, hence is at least $\mu$.
This excludes a root of the cubic over $K$, so adjoining a cube root has degree three over $K$ and degree $3d$ over the rationals.
Since $D^3$ acts by $\alpha$, the irreducible polynomial $P(X^3)$ annihilates $D$ and has the full dimension as its degree.
It is both the minimal and the characteristic polynomial of $D$, proving rational irreducibility.
The unit inverse makes $D$ a lattice automorphism.
Scaling slot $j$ by $|\sigma\alpha|^{j/3}$ leaves a common weighted metric in which the cyclic permutation with the wraparound phase is orthogonal and commutes with the dilation by $|\sigma\alpha|^{1/3}$.
This proves normality and gives three copies of each $\ell_\sigma/3$, counting both real dimensions at a complex place.
Each of the positive and negative parts of $H_D$ has trace $\mu$.

### Residue fields and the multiplier

The product of the selected distinct factors divides the reciprocal reduction even at repeated roots.
Reduction from the order onto the squarefree quotient is well defined, and inversion preserves the selected factors as a set.
Cubing is bijective on each field, giving a unique $c$ and $\tau c=c^{-1}$.
The trace polynomial is a sum of Frobenius powers, hence linear over the prime field.
Its values are fixed by cubing and it cannot vanish identically since its degree is less than the field size.
It is onto even when the degree is divisible by three, and multiplication by any nonzero element proves nondegeneracy of the trace pairing.

For distinct factors, evaluation at $\beta$ and $\beta^{-1}$ has coprime kernels and both images equal $F$ since either element generates $F$.
This gives the whole product, dimension $2\deg f$, with inversion interchanging coordinates.
For $c=(u,u^{-1})$ each cross term is invariant.
Their sum is symmetric and invariant under interchange, and testing either coordinate separately detects any nonzero vector since $2\operatorname{Tr}_F(a_0)=1$ forces $a_0\ne0$.
The same normalization gives $q((1,1))=1$.
For a linear self-reciprocal factor $c=\pm1$ and ordinary multiplication works.
In higher degree inversion is the unique order-two shift of the generating Frobenius orbit, forcing even degree and the half-turn action.
Averaging a trace-one element with its image under $\tau$ preserves trace one.
The resulting nonzero fixed coefficient makes the twisted trace form symmetric and nondegenerate, with both invariances and $q(1)=1$.

Lifting $y-z$ and $c^{-1}z$ with the last slot zero proves surjectivity of $p$.
Substitution gives $(cy,c(z+y))$ because the last coefficient in $z+y$ vanishes in characteristic three.
For any allowed form the exponent increases by the single sum $q_k(Y)$, equal to one throughout the support.
This gives exactly one multiplier $\omega$ for the simultaneous action, for every $k\ge1$.

### The contour and the denominator

The Gaussian log derivative is $-\operatorname{tr}(J C_r)$ with the normalized covariance taken after division by $s$.
The centered dual Hessian identity gives $0\preceq C_r\preceq I$, and the two traces against the parts of $H_D$ each lie in $[0,\mu]$.
This gives the derivative bound $\mu$.
The commuting orthogonal factor gives period one, so a maximum lies within half a period of zero and costs at most $e^{\mu/2}$ per triple.
For a symmetric positive contraction $C$ with positive determinant, integration against $\log C\preceq0$ bounds the log mass increase by $-\log\det C$.

With bilinear transpose the real part on a displaced line has eigenvalues $e^{2r\ell_\sigma/3}\cos(2a\ell_\sigma/3)$.
They have a positive lower bound on each compact subset of the open strip $|a|<3\pi/(4h)$, giving local uniform convergence.
The square root of the cosine operator therefore costs the product in (4) with exponent $-3k/2$ after division by $\Theta_{*,s}^k$.
Reindexing the sum at $\xi+1$ by $D\mathbf X$ puts $\omega^{-1}$ on $G(\xi)$.
The frequencies are $2\pi(n-1/3)$ and the coefficient integrands are periodic.
Moving positive frequencies down and negative frequencies up gives geometric series starting at $e^{-4\pi a/3}$ and $e^{-2\pi a/3}$ with common ratio $e^{-2\pi a}$.
Absolute convergence recovers $G(0)$ and restoring the original denominator multiplies the bound by $(\Theta_{*,s}/\Theta_s(\mathcal L))^k$.
For fixed $k$ and $a=A/h$ with $0<A<3\pi/4$, the log product times $h$ is $O_{A,k}(S/h)=O_{A,k}(\mu)$.
The other terms give $-2\pi A/3+o(1)$ independently of the weights, quotient, form and scale.
Taking the upper limit before sending $A$ to $3\pi/4$ gives (5) without using a boundary contour.

### Duality and the two scale estimates

The kernel $J$ has index $3^{2b}$ and $J^*/\mathcal L^*$ injects into the character group with this same cardinality.
Nondegeneracy gives all labels uniquely.
In the negative Fourier coefficient the $Z$ sum forces $Y=W$ and contributes $3^{bk}$ against $3^{-2bk}$, leaving the phase $\omega^{-B_k(U,W)}$ on $q_k(W)=1$.
Periodizing on $\mathcal L^*$ at width $1/s$ gives the common factor $s^{-3d}\operatorname{vol}(\mathcal L)$ at the shift and at zero.
It cancels in the ratio, and the cosets partition $\Gamma^k$ exactly once.
Thus the remaining scalar is $3^{-bk}(\Theta_{1/s}(\Gamma)/\Theta_{1/s}(\mathcal L^*))^k=R(s)^k$.

The induced map of $D$ on $V^2$ is invertible, so $DJ=J$.
Precomposition by $D^{-1}$ sends a label to $(c(u-v),cv)$ by the simultaneous $c$-invariance.
The negative pairing increases by $q_k(W)$, giving the same multiplier for the inverse transpose.
Its logarithmic singular values are negated and have the same multiset.
Both expectations obey the smaller of one and the contour estimate using their respective denominators.
Taking the smaller of the two resulting bounds on $|F_k|$ yields precisely the product of minima in (6).

In the slope estimate each nontrivial cut has crossing rank at least one by rational irreducibility.
The range bound and rank-weighted mean give least slope at least $\log v-\mu$, also for a single slope.
Using $W=r^2 I$ and $\gamma=v e^{-\mu}$ in (B) gives (13) with exponent $n/2$.
In the power basis the two real rows scaled by $\sqrt2$ preserve the absolute Vandermonde determinant at each complex pair.
The weight product and the absolute norm of $\alpha$ are one, so each slot has covolume $\mathcal D^{d/2}$.
The finite index defining $J$ gives $\operatorname{vol}\Gamma=3^{-2b}\mathcal D^{-3d/2}$.
The rational dual is unchanged by that finite index, and the annihilator of an invariant proper nonzero subspace would contradict irreducibility of $D$.
Thus (13) applies at rank $3d$ with $v^{-2}=3^{4b/(3d)}\mathcal D$ and $r=1/s$.
The denominator in $R(s)$ is at least one.
For $b=d$ the limiting coefficient $3^{4/3}$ is strictly below $9/2$, so $s^2\ge8\mathcal D$ eventually gives $R(s)\le(125/192)^d$.
Since $125/192<2/3$ and $\log(3/2)>2/5$, the required exponential follows for every $k$.

For a nonzero entry the geometric mean in (14) is at least one.
In each slot multiplication by $\alpha$ is irreducible and normal with expansion $\mu$.
Splitting off $e^{-\pi d/(2s^2)}$ and using (13) at width $\sqrt2s$ costs at most $(1+2s^2e^{2\mu}/\mathcal D)^{d/2}$.
The union over $3k$ slots proves (8) for every positive scale in the stated equal-weight case.

### Reflection, shortest vectors and neighboring powers

For equal weights, reindexing by $\sigma\circ\iota$ gives the reflected energy in slot $3-j$ for $j=1,2$ and preserves the energy in slot zero.
The two applications of the reflection cancel the factors $\alpha^{-1}$ and $\iota(\alpha^{-1})$.
In the quotient its first coordinate is $\tau y$ and the coefficients of $\tau\rho(x_1),\tau\rho(x_2)$ in the second are $2c^{-1},c^{-2}$, giving $-\tau z$.
This exchanges the two nonzero exponent classes and proves the real identity in (7).

Equality in (14) at energy $d$ forces all conjugate moduli of $x^3\alpha^j$ to be one, and its powers lie in a bounded part of the order lattice.
For $j=1,2$ the logarithms of $x$ would be $-j\ell_\sigma/3$, giving forbidden length $j\mu/3$.
For $j=0$ the equality cases are exactly the roots of unity in the order.
Only one entry can occur at energy $d$, and its second coordinate is zero.
The support selects exactly $k w_1$ such tuples, each with phase one, with both signs of one available.
At fixed input and $k$ a positive energy gap $\delta$ above these terms bounds the remaining absolute sum by a constant times $e^{-(t-t_0)(d+\delta)}$ for $t\ge t_0>0$.
This proves the asymptotic and eventual positivity.
Locally uniform convergence on $\Re t>0$ gives holomorphy of the mass difference, so its real zeros are isolated and the positive denominator and change of scale preserve that conclusion.

For $n=3l+j$ the sole entry has torsion multiplier $\zeta$ and power $\alpha^l$ in slot $j$.
Equality of two such tuples forces the same triple and slot, then the same power and multiplier since $\alpha$ is nontorsion.
Inverse pairing makes $\Delta_n$ even and $\cosh u-1\ge u^2/2$ gives $2n^2 S/9$.
The reverse quadratic estimate for $|n|\le2$ is uniform since $|u|\le4\log(\theta_0)/3$.
Both $1$ and $-2$ are congruent to one modulo three.
Their disjoint contributions give $M_1(t)\ge2k w_1 e^{-td-CtS}$, so strict domination by the shortest terms requires $tS>(\log 2)/C$.
Also $hd/S\ge d/(2\mu)\to\infty$.
This obstruction concerns the shortest terms alone.

### Uniform estimate and remaining range

For every nontorsion $x\in K^\times$ the primitive minimal polynomial has degree at most $d$ and positive total measure, including its leading coefficient.
Consequently the minimum field length is $\mu$, attained by $\alpha$.
In a dependence $x^a=\zeta\alpha^b$ with coprime exponents and $a>0$, choosing $br+at'=1$ gives $(x^r\alpha^{t'})^a=\zeta^r\alpha$.
Minimality forces $a=1$, and $\alpha^{-1}\in O$ places the torsion multiplier in $O$ whenever $x\in O$.
For an independent pair the simultaneous degree is $d$ since $\alpha$ generates $K$.
AD99, Theorem 1.6, gives the product of individual absolute heights with exponent $2(3(3!)^2-2)=212$.
Multiplication by $d^2$ gives $\mu\ell_K(x)\ge c_0^2 d/(\log(3d))^{212}$.
Including minimality gives exactly $L$, with equality allowed in the tail.

I checked the count in C1023 v2 using the projective distances.
The product formula contributes $e^{-(N-1)\sum_i\ell_K(x_i)}$ over unordered pairs and finite factors are at most one.
The normalized Vandermonde rows have norm at most $\sqrt N$.
At a place of weight $f'=1$ or $2$, a cell containing $N$ points of length at most $T$ would therefore require $\eta^{f'}\ge e^{-2T}N^{-(d-f')/(N-1)}\ge e^{-2T-1}$ for the specified $N$.
The two partitions of the unit ball after inversion use $\eta^{f'}=e^{-2T-2}$, giving $O(d\log(2d)e^{2T})$ points.
At zero this bounds $w_O$, and summing the shells from $L$ with exponent four gives $O(d\log(2d)e^{-2L})=o(1)$ since $L/\log(2d)\to\infty$.

Outside the torsion multiples of powers, integrality gives a nonnegative sum of the shifted logarithms, and their positive parts sum to at least $\ell_K(x)-j\mu/3\ge\ell_K(x)/2$ eventually.
The quadratic lower bound on the positive half-line and the tangent bound on the negative half-line give $E_j(x)-d\ge\ell_K(x)^2/(2d)$ by Cauchy–Schwarz.
Thus $t\ge8d/L$ gives the exponent $4\ell_K(x)$ needed for the tail.
For a single power the first coordinate equals $c^n\rho(\zeta)$, so exactly the same $w_1$ multipliers qualify at each $n$.
When $tS\ge10$, the total relative cost for $n\ne0$ is at most $2/(e^{20/9}-1)<1/3$.
All multipliers together give nonzero mass $O(w_O e^{-td})$ in each slot.
Since $t\ge10/S$ and $S\le2\mu^2$, the polynomial bound on $w_O$ makes the mass with at least two occupied slots $o_k(e^{-td})$ and the denominator $1+o_k(1)$.
Dividing by $k w_1 e^{-td}$ therefore leaves a real ratio between $2/3-o_k(1)$ and $4/3+o_k(1)$.
This proves (9) including both endpoints, uniformly in $f,B,t$ in its range for each fixed $k$.

For the original nontorsion unit, (SC17) in C855 v2 gives $\mathcal M_2(\alpha)^2=dS$ with zero finite-place contributions and both complex embeddings counted.
Equations (SC17) and (SC20) give $dS\ge1/10$, hence $dh\ge1/(20\mu)\to\infty$.
This makes the large-scale estimate for $b=d$ smaller than $e^{-C/h}$ for every fixed $C>0$ eventually.
The comparison retains the explicit $b$ dependence for smaller quotients.
In (9), $htd\ge10hd/S\ge5d/\mu$ dominates $h\log(2k w_1)$, so even the upper estimate there is too small for the proposed lower bound.
A lower bound $e^{-C/h}$ with fixed $k$ and $0<C<\pi^2/2$ on a subsequence of every shrinking sequence would contradict (5).
The record reduction justifies this conditional implication for the unrestricted question.

### Source evidence

I found the local evidence adequate for the cited statements and attributions.
I used Den09 for the integral, Hay59 for the centered formula, Smy08 and BGH21 for the height conventions, and Smy08 for the polynomial discriminant.
The strict Smy71 threshold applies within the recorded inspection, including its qualification about the constant case in the coefficient lemma.
Mil22 supplies the finite field conventions, and the proof constructs the forms locally.
The Gaussian arguments use the local covariance and determinant proofs with the provenance recorded in C926 v8.
The contour computation here checks the scalar phase directly.
I relied on the selected C855 v2 result at its raw unit bound and checked its use at the actual degree.
The count uses the local adaptation of the LM04 determinant method.
I accepted AD99 at the recorded statement and applicability scope for rank two.
I did not re-audit the original source proofs or the earlier capacity argument underlying C855 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v62 statement](../../claims/Yin_C_G0926_v62.md#statement) | I checked the hypotheses, all choices of weights and quotient, (1)–(9), the ranges and the order of limits. |
| [Finding](#finding) | [C926 v62 question](../../claims/Yin_C_G0926_v62.md#origin) | I checked the mathematical description of the construction and the distinction between nonvanishing and a sufficient lower bound. |
| [Finding](#finding) | [C926 v62 residue pairing](../../claims/Yin_C_G0926_v62.md#forms) | I checked the quotient and trace constructions for distinct, linear and higher self-reciprocal factors with arbitrary multiplicity. |
| [Finding](#finding) | [C926 v62 action](../../claims/Yin_C_G0926_v62.md#action) | I checked irreducibility, normality, the real multiplicities, surjectivity and the simultaneous multiplier in (10). |
| [Finding](#finding) | [C926 v62 contour](../../claims/Yin_C_G0926_v62.md#strip) | I checked (11), the open strip, frequency signs, denominator, geometric sums and the uniform limit in (5). |
| [Finding](#finding) | [C926 v62 duality](../../claims/Yin_C_G0926_v62.md#dual) | I checked the labels, (12), the reciprocal scale, the dual action and the first two lines of (6). |
| [Finding](#finding) | [C926 v62 covolumes](../../claims/Yin_C_G0926_v62.md#volumes) | I checked (13)–(14), the last bound in (6), the full-dimension large-scale estimate and (8). |
| [Finding](#finding) | [C926 v62 reflection](../../claims/Yin_C_G0926_v62.md#symmetry) | I checked the equal-weight involution, shortest support, fixed-input asymptotic and isolated zeros in (7). |
| [Finding](#finding) | [C926 v62 neighbors](../../claims/Yin_C_G0926_v62.md#cost) | I checked (15), distinctness for all powers, the two terms in the same class and the necessary scale. |
| [Finding](#finding) | [C926 v62 height estimate](../../claims/Yin_C_G0926_v62.md#height) | I checked the complement, all nonzero powers, multiple entries, normalization and both uniform thresholds in (9). |
| [Finding](#finding) | [C926 v62 limits](../../claims/Yin_C_G0926_v62.md#scope) | I checked the source uses, the comparisons at both ends and the quantifiers in the conditional contradiction. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, competitors through the same degree, irreducibility, reciprocity and the shrinking sequence. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I verified selection of the strict-record argument with the Smy71 input. |
| [Finding](#finding) | [C926 v1 slopes](../../claims/Yin_C_G0926_v1.md#statement) | I checked the expansion convention and the irreducibility hypothesis in (2). |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | I checked the least slope bound for all sublattices and addition of the graded log volumes. |
| [Finding](#finding) | [C926 v1 crossings](../../claims/Yin_C_G0926_v1.md#crossings) | I checked how the extremal exterior component bounds the full spread across noninvariant cuts. |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-current-lattice-argument) | I verified the selected filtration and crossing estimates. |
| [Finding](#finding) | [C926 v5 Gaussian laws](../../claims/Yin_C_G0926_v5.md#gaussians) | I checked the real dual, width, translated mass and covariance scales. |
| [Finding](#finding) | [C926 v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | I checked periodization, domination of derivatives, the centered Hessians and the shifted covariance used in (B). |
| [Finding](#finding) | [C926 v5 matrix convention](../../claims/Yin_C_G0926_v5.md#slope) | I checked the least slope and the matrix parameter corresponding to width $r$. |
| [Finding](#finding) | [C926 v5 attainment](../../claims/Yin_C_G0926_v5.md#optimization) | I checked the variational description of singular Gaussian weights used in v8. |
| [Finding](#finding) | [C926 v5 decision](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | I verified the selected Gaussian conventions and duality argument. |
| [Finding](#finding) | [C926 v8 determinant](../../claims/Yin_C_G0926_v8.md#determinant) | I checked the least slope hypothesis and the scalar matrix substitution in (B). |
| [Finding](#finding) | [C926 v8 proof of (B)](../../claims/Yin_C_G0926_v8.md#optimization) | I checked maximization on the support, the covariance comparison, integration and rescaling. |
| [Finding](#finding) | [C926 v8 provenance](../../claims/Yin_C_G0926_v8.md#scope) | I checked the stated roles of the RS17 and LRR26 arguments. |
| [Finding](#finding) | [C926 v8 decision](../../claims/Yin_C_G0926_v8.md#decision-determinant-and-affinity) | I verified the selection covering (B) and its proof. |
| [Finding](#finding) | [C926 v54 deformation](../../claims/Yin_C_G0926_v54.md#proof) | I checked the adaptation of log mass differentiation and bilinear holomorphic deformation. |
| [Finding](#finding) | [C926 v54 contour](../../claims/Yin_C_G0926_v54.md#contour) | I checked the two displacements and Laurent recovery as adapted to the scalar multiplier. |
| [Finding](#finding) | [C926 v54 shortest vectors](../../claims/Yin_C_G0926_v54.md#angles) | I checked the bounded-powers argument for torsion and the fixed-lattice gap. |
| [Finding](#finding) | [C926 v54 decision](../../claims/Yin_C_G0926_v54.md#decision-angular-moments-and-orbit-markings) | I verified the selected deformation, contour and torsion arguments. |
| [Finding](#finding) | [C1023 v2 threshold](../../claims/Yin_C_G1023_v2.md#statement) | I checked the minimum field length and the constant and maximum in (1). |
| [Finding](#finding) | [C1023 v2 orders](../../claims/Yin_C_G1023_v2.md#orders) | I checked that the strict record and its monogenic order allow the chosen minimizer. |
| [Finding](#finding) | [C1023 v2 separation](../../claims/Yin_C_G1023_v2.md#direction) | I checked the coprime exponent argument and the fixed-rank product inequality. |
| [Finding](#finding) | [C1023 v2 counting](../../claims/Yin_C_G1023_v2.md#count) | I checked (5) with projective distances and the bound at zero for torsion. |
| [Finding](#finding) | [C1023 v2 tails](../../claims/Yin_C_G1023_v2.md#tails) | I checked (6) at exponent four, endpoint inclusion and intersection with the order. |
| [Finding](#finding) | [C1023 v2 decision](../../claims/Yin_C_G1023_v2.md#decision-height-sum-and-one-group-of-powers) | I verified selection of the separation, count and tail bounds used for (9). |
| [Finding](#finding) | [C855 v2 part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the domain of the universal raw bound for nontorsion units. |
| [Finding](#finding) | [C855 v2 normalization](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17) with the actual degree and both embeddings at every complex place. |
| [Finding](#finding) | [C855 v2 unit bound](../../claims/Yin_C_G0855_v2.md#reciprocal-and-nonreciprocal-endpoints) | I checked the conclusion of (SC20) and its squared constant for the original unit. |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I verified that the selected bound includes every nontorsion unit. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and natural logarithms in arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and all roots. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the circle-zero convention in Part I, §1.2, pp. 3–4. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, finite contributions, extension factor and complex weights. |
| [Finding](#finding) | [Smy08 U003 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant in §9 used for the power basis. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and positive reciprocal sign on printed p. 169. |
| [Finding](#finding) | [Smy71 U001 evidence](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope on pp. 169–175 and the qualification in the coefficient lemma. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the Frobenius conventions on printed pp. 65–66 used for the trace and involution. |
| [Finding](#finding) | [BGH21 U001 height](../literature/BGH21/Yin_U001.md#normalization) | I checked the local degrees and the primitive polynomial convention used by C1023 v2. |
| [Finding](#finding) | [AD99 U001 evidence](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the published edition, pp. 145–148, and the limit of the original proof inspection. |
| [Finding](#finding) | [AD99 U001 conventions](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | I checked the coordinate heights and joint degree for the independent pair. |
| [Finding](#finding) | [AD99 U001 Theorem 1.6](../literature/AD99/Yin_U001.md#exact-selected-statement) | I checked independence, the fixed rank two constant and logarithmic exponent 212. |
| [Finding](#finding) | [LM04 U001 determinant](../literature/LM04/Yin_U001.md#vandermonde) | I checked the role of Lemma 1 on p. 285 in the local counting proof. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the coverage of strict decreases and the Smy71 invocation in C933 v35. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | I checked the coverage of the filtration and the spread in C926 v1. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | I checked the periodization and covariance evidence for C926 v5. |
| [Finding](#finding) | [R1605](Yin_R_G1605_v1.md#finding) | I checked the support and determinant comparison evidence for C926 v8. |
| [Finding](#finding) | [R1998](Yin_R_G1998_v1.md#finding) | I checked the deformation, contour and shortest-vector coverage for C926 v54. |
| [Finding](#finding) | [R3206](Yin_R_G3206_v1.md#finding) | I checked the count, fixed-rank separation and shell estimates in C1023 v2. |
| [Finding](#finding) | [R3207](Yin_R_G3207_v1.md#finding) | I checked the field length, exponent and source qualifications for C1023 v2. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the recorded coverage of the raw unit bound in C855 v2 and its degree normalization. |
