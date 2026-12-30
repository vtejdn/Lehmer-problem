---
author: Yin
---

# Independent review of the quadratic interpolation bound from circles around denominator roots

## Finding

At 2026-12-30T14:05 UTC I found **no mathematical gap** in the full statement and argument of [C904 v327](../../claims/Yin_C_G0904_v327.md#statement), including (2), (3) and the separate example.
I reviewed the entire working file `mathematics/claims/Yin_C_G0904_v327.md` with SHA-256 `E8849A12BC1A42FEA343C646B1BA5052E27EA636EEA5419565730AB449755B7C`.
Sheng Yin is the human author of this review.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, review questions, Task context and startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories and selectors withheld.
I then checked the applicable decisions, earlier findings and local source evidence at the interfaces below.
I used no development dialogue or author defenses.
This review concerns an intermediate Claim and makes no Task assessment.

### Normalizations and the Wronskian

The strict drop concerns total natural logarithmic measure including the leading coefficient over all integer competitors through the stated degree.
On the prescribed tail the inverse pairs give distinct traces, and the conjugate blocks partition them with equal frequency under the embeddings.
The block stabilizer fixes $E$ and contains the stabilizer of each of its nodes, giving $[\mathbb Q(t_i):E]=b$.
Thus $t_i+a\ne\pm2$, so both choices are units with $d_i=\lambda_i-\lambda_i^{-1}\ne0$.
The product of the substituted block polynomials is $X^{-d/2}P(X)$, giving $\bar m(D(t))=\mu/u$.

Counting both complex embeddings and weighting the integer prime orders by $\log\mathrm N v$ gives the scalar product formula after division by $N$.
Local degrees sum to the extension degree above each prime, so enlargement of the field and the common scaling preserve the joint height.
The triangular recovery from $t^j$ preserves the finite coefficient maximum, which multiplies by reduction after local normalization.
After dividing $A,B$ locally by a coefficient of modulus $p_v$, a zero reduced norm with nonzero second entry would give a rational solution of $Z(w-Z)=1$.
A reduced denominator divides the numerator squared, forcing a polynomial solution and then two constant polynomial units with sum $w$ of degree one.
This is impossible also in characteristic two, and a zero second entry leaves a nonzero square.
Hence $\|F\|_v=\|C\|_v=p_v^2$, and the product formula for the leading coefficient gives (4).

The monic reciprocal $V$ has constant term one and degree $n=2k$.
Each quadratic $X^2-yX+1$ contributes $R(y)$ on the circle and $\log^+|y|_v$ to the finite log norm.
Factoring also into linear factors proves (5) with multiplicity, and the identity $\prod_\beta |\beta|=1$ gives (6) at each embedding.
Monicity yields $0\le L_f\le H$ since the archimedean mean of $\log M_*$ dominates $m(V^\sigma)\ge0$.

At a node the derivative of $F$ gives $d_i F'(t_i)=\Delta(t_i)(BA'-AB')(t_i)-\lambda_i d_i B(t_i)^2=W(t_i)$.
Since $e<b$ and $D$ is squarefree, at least one such value is nonzero.
Also $U(t_i)=d_iB(t_i)\ne0$.
Using $BU'-UB'=2(BA'-AB')-B^2$, $\Delta'=2w$ and $\partial t=X-X^{-1}$ gives the factor $4$ in (7).
The exponents of $G$ have modulus at most $2b+4$, and both this bound and the comparison degree $v_0\le b+1$ are $O_c(n)$.
Equation (17) of v320 applies to these coefficients after common denominator clearing because the scaling terms balance.
Substitution of $\bar m(W(t))=L-L_f+\log n-\log4$ cancels both copies of $L_f$ against (4) and leaves $\log(3v_0/n)$ bounded above in terms of $c$.
This gives (8) even at $r=k+1$, where the leading term used in v320 can disappear.

Clearing negative powers in $U(t),B(t),\Delta(t)$ gives numerator and denominator degrees at most $p=2b+4$.
The positive logarithm estimate of C979 v13 applies at scale $p$, and rescaling costs at most $\log^+(p/n)$.
The negative part of $\log M_*$ is bounded by that of $\log|V|$, of mean at most $K$ over the circle and embeddings.
The product $UB\Delta$ costs at most $2\log^+ M_*+3\log(1+|\sigma a|)+O(1)$ in the positive logarithm.
Thus the mean of $g_\sigma^+$ is at most $2H+O_{K,c}(1+h(a))$.
Twice this mean minus $L-L_f$ gives (9).

### Sparse presentations and the two Poisson estimates

For the pair $V,1$ the support differences lie in $[-n,n]$.
C904 v284 gives a common bound $s_0$ depending only on $K$ for the term count and the support multiplier.
In $N_1=VN_2$ the least exponents coincide and the leading coefficients agree.
The common shift and scaling preserve projective height and give two monic polynomials with nonzero constants and degrees at most $2s_0n$.
Finite maxima are at least one, so $\mathbb E_\sigma\log M_\sigma\ll_K1$.
All roots of $V$ occur in $N_1$ with at least their original multiplicity.
The sector estimate on intervals of length $2/n$ therefore bounds the overlap of the arcs $I_\beta$, including their endpoints, independently of any common factors.

For each shifted sparse entry the frequencies are purely imaginary, so the exponential factor in BS13 is one on every finite interval.
For $m_0\ge2$ the relative sublevel bound integrates to at most $(m_0-1)(1+\log A_0)$ for $A_0\ge1$.
One term has constant modulus.
Changing the reference from the log supremum to the mean costs at most a factor two.
Subtracting the two log moduli almost everywhere proves (10) even at shifts for which the presentation has common zeros on the circle.

The polynomial $e^z V(e^{-z/n}X)$ is monic with roots $b_\beta$.
The reflected radius of a nonzero root $y$ is $e^{-|\log|y||}$.
At radius one the lower bound by a constant times the angular distance gives integrable domination for the radial limit of each logarithm.
Applying the damped multiplier to the negative cosine coefficients gives exactly $n-2\Lambda\mathcal P_s\phi_z$ in (11).
The numerator of $\partial_sP_s$ in the hyperbolic form is $1-\cosh s\cos\theta$, giving the stated bound near zero.
Subtracting the mean on the central arc costs nothing since the derivative has mean zero.
The length ratios at most two and (10) bound successive mean changes uniformly, giving annular costs $O_K((1+j)2^{-j}/s)$ up to the whole circle.
For $s\ge1$ the differentiated Fourier series gives the stronger exponential decay.

For (13) opposite radial signs give equality in the normalized distance formula.
For equal signs reflection and the nonnegative product $(1-|u|^2)(1-|w|^2)$ give the required upper bound.
In the smoothing step the square of the right side minus the square of the left side is $(e^s-1)(1-e^{-s}|y|^2)\ge0$.
Each factor therefore costs at most $\max(\tau,0)+s/2$ above its convolved boundary logarithm, including a zero root whose actual contribution is $\tau$.
At most $2p$ factors and the subtraction of $p\tau$ give $p(|\tau|+s)$.
The average of $p|\tau|$ is at most $p(2K+1)/n$ by (6).
Evenness of the kernels and (11) give a relative kernel error $O_K(1/R_0)$ at $s=R_0/n$, hence an additive error bounded by $\epsilon Z$ for fixed sufficiently large $R_0$.
For the positive part, replacing $g_\sigma$ by $g_\sigma^+$ gives a nonnegative majorant at $s=1/n$.
This proves both bounds in (12) with $C_1$ independent of $\delta$ and $\epsilon$.

The composed entire function is nonzero as a function, so it has only finitely many zeros in the closed unit disk.
Factoring those zeros gives the Poisson majorization, including equality for the log modulus of each boundary factor.
For $|z|\le\delta\le1/4$ the disk kernel minus $1-2\delta$ lies between zero and $2\delta+2\delta/(1-\delta)\le5\delta$.
This proves (14) with the signed mean preserved.

### Branch points, root clusters and the choice of radius

The two monic quadratics for the branch points have integral coefficients and constant term one.
The trace equation gives $|\sigma\eta_j|\le3+|\sigma a|$ and hence $h(\eta_j)\le h(a)+\log4$.
For each distinct point the product defining $\rho_\beta$ is positive and gives $\rho_\beta\le\delta n|\beta-\eta_j|/(4|\beta|)$.
The displacement on the disk is at most $2|\beta|\rho_\beta/n$, so at least half the original distance survives.
At coincidence the lower bound $|e^v-1|\ge |v|/2$ for $|v|\le1/4$ excludes all other preimages in this disk and gives the annular distance $|\beta|\rho_\beta/(4n)$.
The central multiplicity is preserved since $X_\beta'(0)=\beta/n\ne0$.
The two quadratics have disjoint roots and a double root can occur only at $1$ or $-1$.

For $\beta\ne\eta_j$ the product formula bounds the embedding mean of $\log^-|\beta-\eta_j|$ by $h(\beta)+h(\eta_j)+\log2$.
This pays for each clipped factor in $\rho_\beta$ together with $\log4+\log^+|\beta|$.
The same separation bounds the negative log distances on the annulus, and the positive log distances follow from the triangle inequality.
The factor $X^{-2}$ costs at most $2|\log|\beta||+2/n$.
At coincidences the extra terms are $\log(4n)$, $\log(1/\rho_\beta)$ and $\log^-|\beta|$ per occurrence.
The sector estimate bounds the number of such pairs per embedding by $O_K(1)$ even for repeated roots.
Thus the first term costs $O_K(\log(4n)/n)$ after averaging, and (5) and (6) control the others as required in (15).

The padded companion systems have fixed order $s_0$ and uniformly bounded entries since all characteristic roots lie in $[0,2s_0]$.
Their nonzero solutions have $D_j>0$, and differentiating the exponential sums gives the claimed upper bound for $\log^+D_j$.
For the reverse bound the lifted arc has $|z|\le h_\beta+1$, so the matrix exponential bounds $\log^-D_j$ by $O_K(1+h_\beta)$ plus the arc mean of $\log^-|N_j|$.
The arc mass $1/(\pi n)$ cancels the averaging scale up to $\pi$.
Bounded overlap and monicity bound the remaining integral by a constant times $\log(s_0 M_\sigma)$, proving (17).

The rescaled initial norm lies between $\rho_\beta^{s_0-1}D_j$ and $D_j$.
After division by that norm the initial vector has maximum norm one even as frequencies coalesce.
The limiting companion systems retain the prescribed derivatives, so no limit function vanishes identically.
For each pair the finitely many zero radii leave a common circle in $[1/2,1]$.
The maximum over radii of the minimum of both moduli on the circle changes by at most the uniform perturbation of the pair.
Compactness therefore gives a uniform positive lower bound, including for clusters and common zeros at the center.
Returning to $B=X^{-k}Y_1/Y_2$ costs at most $(h_\beta+1)/2$ for the monomial, proving (16) with a single circle for both entries at each root.

### Contour integration and the product formula

The change of variable gives $d/dz=\partial/n$, so differentiating $U/(B\sqrt\Delta)$ gives exactly $G/(2nB^2\Delta^{3/2})$.
For even central order a compatible square root extends holomorphically past the closed disk after removing the even power.
The holomorphic difference $U-y_0B\sqrt\Delta$ has central value $2A(t(\beta))$ regardless of other zeros of $B$ inside the circle.
Its boundary estimate uses the path length $2\pi r_\beta$.
For odd order the terminal value of $Y$ is $-y_0$, so $|y_0|\le\pi r_\beta\sup|Y'|$ and $\sup|Y|\le3\pi r_\beta\sup|Y'|$ along the circuit.
The maximum modulus principle now applies to $U$.
The two modulus losses in either case multiply to at most $e^{3S_\beta}$, and $r_\beta\le\delta$ permits (14) on the chosen circle.
This proves (19) without any separation between distinct denominator roots.

Coprimality ensures each central evaluation of $A$ is nonzero.
The Laurent exponents in $[-r,r]$ give the finite upper bound $p_v\max(|\beta|_v,|\beta|_v^{-1})^r$, and inversion pairs the negative and positive logarithms of root moduli at each prime.
Applying the product formula separately to the evaluations therefore gives a lower bound of $-L_f-2rK/n$ with $2r/n\le1/c$.
Combining with (12) and (19) leaves $-2\delta L_f$ on the right of the lower bound for $(1-2\delta)L$.
Substitution of (9) moves $\xi L$ to the left.
The specified choices give $\delta\le1/500$ and $\xi\le1/50$, hence $(2\delta+5\xi)/(1-2\delta-\xi)\le0.104/0.976<1/4$.
Equation (8) now absorbs $H/4$ and proves (2) with dependence only on $K,c$.

### Selected records and the pointwise example

When $e=0$, a common factor squared would divide the squarefree scalar multiple of $D$.
The two preimages of each node are distinct, with $1-X^{-2}\ne0$ there and $B(t_i)\ne0$.
Thus $B(t)^2/F(t)$ has precisely $b$ actual nonzero pole pairs, all in the original orbit, and no other nonzero finite poles.
The finite maximum is $p_v^2$, and the archimedean maximum is at most $(4+|\sigma a|)M_*^2$.
The numerator has extreme coefficient one and gives $H_1\ge0$, and the upper bound is $2H+h(a)+\log5$.
For the specified selection either alternative in v310 gives $\log(2+b)\ll e^{12H_1}$ since $b\le d/2$ eventually.
This yields the factor $1/24$ in the lower bound for $H$.
On a subsequence with bounded $T(1,V)$, (2) gives $H=o(\log\log d)$ because $\mathcal R(C)=0$ and $h(a)=o(\log\log d)$.
The lower bound contradicts this since $b\ge d^{2/3}$, proving (3).

The four factors of $V_m$ give degree $4m+6$, length at most $6^4$, boundary modulus at least $2^4$ and a monic reciprocal polynomial with constant term one.
The derivative of $f_j$ leaves $4j/(j+1)$ as the only possible nonzero repeated root, and monicity and the constant term exclude this rational number greater than one.
Consecutive factors have no common root since $f_{m+1}-Xf_m=1-X$ and $f_m(1)=-2$.
Each unreversed root has modulus above three or in $(5^{-1/j},1)$ with $5^{-1/j}>1/3$.
The inverse ranges are disjoint from both unreversed ranges, proving squarefreeness.
The signs at three and four give $\alpha\in(1/4,1/3)$ after inversion.
At this simple root $f_{m+1}^*(\alpha)=(\alpha-1)\alpha^{m+1}$ and the other factors in the derivative are uniformly bounded, giving $O(3^{-m})$.

Multiplying $|f_j'|$ over the roots removes the powers of their moduli and gives $|(j+1)^{j+1}-4^{j+1}j^j|$.
The bound $(1+1/j)^j\le e$ and $4^{j+1}-e(j+1)\ge j$ for $j\ge2$ give at least $j^{j+1}$.
Inversion preserves each absolute discriminant by the unit root product, and the pairwise resultants are nonzero integers.
Consequently $|\operatorname{disc}V_m|\ge m^{2m+2}(m+1)^{2m+4}\ge m^{d_m}$.
This refutes the proposed uniform pointwise lower bound while leaving the geometric mean question open.
The deficit in C933 v233 bounds that mean from above for small positive measure in its irreducible unit setting.
For monic $V$ the finite terms of $T(1,V)$ and $\mathcal R(B)$ agree, so their difference is precisely the embedding mean of the integrated negative logarithm.
Divergence of $\mathcal R(B)$ remains unproved here.

### Source evidence and scope

I found the recorded source evidence sufficient for the uses in this proof.
I used Den09 for total measure and divided by $d$ to obtain the absolute height of a record root, as required by the qualification in the source audit.
Hay59 gives the centered circle formula after removal of monomial factors and covers logarithmic singularities on the boundary.
I accepted BS13 Theorem 2.1 at its inspected statement and applicability scope for arbitrary measurable subsets of positive measure.
I checked the local deductions and reused the fixed project inputs at their indicated scopes.
The mathematical texts through the last prose newline of C904 v284, v310, v313, v314, v320 and C979 v13 match the hashes in R2221, R2866, R2875, R2878, R2888 and R2842 respectively.
R2842 verifies the arbitrary rational estimate directly despite the upstream locator imprecision it records.
I did not re-audit the original publications or the full upstream chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v327 statement](../../claims/Yin_C_G0904_v327.md#statement) | I checked all quantifiers, the normalization after scaling, the hypotheses in (1), uniformity in (2) and the additional selection and growth conditions for (3). |
| [Finding](#finding) | [Derivative scale](../../claims/Yin_C_G0904_v327.md#origin) | I checked the motivation from the vanishing extreme coefficient at the boundary degree. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0904_v327.md#scale) | I checked the height identities, the node evaluations, the logarithmic derivative scales and the cancellations in (4)–(9). |
| [Finding](#finding) | [Local oscillation](../../claims/Yin_C_G0904_v327.md#sparse) | I checked the common normalization, angular multiplicities and the interval estimate (10) with common factors. |
| [Finding](#finding) | [Kernel sum](../../claims/Yin_C_G0904_v327.md#kernels) | I checked the radial limit, sign and factor of two, the zero mean derivative and the annular estimate for every positive scale in (11). |
| [Finding](#finding) | [Local means](../../claims/Yin_C_G0904_v327.md#means) | I checked (12)–(14) for signed and positive logarithms, both signs of radial displacement, zero roots and boundary zeros. |
| [Finding](#finding) | [Discriminant zeros](../../claims/Yin_C_G0904_v327.md#branches) | I checked isolation, the multiplicity at the center, the annular lower bounds and every averaged cost in (15). |
| [Finding](#finding) | [Common circle](../../claims/Yin_C_G0904_v327.md#circles) | I checked the arc overlap, the two initial norms, compactness under frequency collisions and the simultaneous radius in (16)–(17). |
| [Finding](#finding) | [Central evaluation](../../claims/Yin_C_G0904_v327.md#integral) | I checked differentiation, both continuations of the square root, interior clusters and the normalized finite sum in (18)–(20). |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0904_v327.md#absorb) | I checked the order of the choices, the absorption coefficient, the pole count and the subsequence contradiction. |
| [Finding](#finding) | [Reciprocal example](../../claims/Yin_C_G0904_v327.md#example) | I checked the coefficient and boundary bounds, squarefreeness, exponential decay at a simple root and the discriminant lower bound. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v327.md#limits) | I checked the geometric mean comparison and the exact missing negative logarithm for the denominator root sum. |
| [Finding](#finding) | [C904 v320 hypotheses](../../claims/Yin_C_G0904_v320.md#statement) | I matched (1), including arbitrary shifts in the block integer ring, branch choices, degrees and repeated cofactor roots. |
| [Finding](#finding) | [C904 v320 local norms](../../claims/Yin_C_G0904_v320.md#norm) | I checked (5)–(6) for the scaled pair, including residue characteristic two. |
| [Finding](#finding) | [C904 v320 derivative comparison](../../claims/Yin_C_G0904_v320.md#derivative) | I checked the substitution into (14)–(17), the factors of four and the degree cost. |
| [Finding](#finding) | [C904 v320 leading coefficient](../../claims/Yin_C_G0904_v320.md#lower) | I checked the factor at degree $r+k+1$ in the earlier monic numerator normalization as context. |
| [Finding](#finding) | [C904 v314 trace blocks](../../claims/Yin_C_G0904_v314.md#statement) | I matched the shrinking record hypotheses, the number and size of blocks and the allowed integral shift. |
| [Finding](#finding) | [C904 v314 node fields](../../claims/Yin_C_G0904_v314.md#fields) | I checked the stabilizers, the relative degree and the distinct branches at each node. |
| [Finding](#finding) | [C904 v314 block average](../../claims/Yin_C_G0904_v314.md#height) | I checked the trace factorization and the mean contribution of one conjugate block. |
| [Finding](#finding) | [C904 v313 pair height](../../claims/Yin_C_G0904_v313.md#statement) | I matched the height of the given pair with both complex embeddings counted. |
| [Finding](#finding) | [C904 v313 product formula](../../claims/Yin_C_G0904_v313.md#places) | I checked extension invariance, the prime weights and the multiplicative Laurent coefficient norm. |
| [Finding](#finding) | [C904 v316 trace height](../../claims/Yin_C_G0904_v316.md#statement) | I used definition (1) for each trace root with its actual multiplicity. |
| [Finding](#finding) | [C979 v13 logarithmic derivatives](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked the degrees and scale in (5) for all three rational functions. |
| [Finding](#finding) | [C904 v284 sparse pair](../../claims/Yin_C_G0904_v284.md#statement) | I matched (2) for the input pair $(V,1)$, including joint coefficient height and support differences over the same field. |
| [Finding](#finding) | [C879 v1 sector count](../../claims/Yin_C_G0879_v1.md#angular-count) | I checked the sector estimate for complex coefficients, including multiplicity and boundary rays. |
| [Finding](#finding) | [C904 v310 selected pole bound](../../claims/Yin_C_G0904_v310.md#statement) | I matched the exact selection (1), actual inverse pairs, the height of the given presentation and both alternatives of (2). |
| [Finding](#finding) | [C904 v310 uniformity](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked that the final comparison allows the varying height used in (3). |
| [Finding](#finding) | [C933 v233 comparison](../../claims/Yin_C_G0933_v233.md#statement) | I checked the direction and hypotheses of the deficit bound (1) solely for the geometric mean comparison. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used arXiv 0905.0604v1, Section 1, pages 1–2 for probability arclength, integrability and total measure with leading coefficient. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree factor for the absolute height of an individual record root. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition evidence for Part I, Section 1.2, (1.2), including boundary zeros and the real log modulus. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I matched Theorem 2.1 on page 556 of the author-hosted journal edition to complex coefficients and purely imaginary frequencies. |
| [Finding](#finding) | [R2878](Yin_R_G2878_v1.md#finding) | I checked the reviewed record tail, block size, relative fields and distinct branches in v314. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the reviewed extension and local height conventions of v313. |
| [Finding](#finding) | [R2888](Yin_R_G2888_v1.md#finding) | I checked the reviewed scope of the norm, Wronskian and comparison in v320. |
| [Finding](#finding) | [R2842](Yin_R_G2842_v1.md#finding) | I checked the explicit proof of (5) for arbitrary rational inputs including powers at zero. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of the simultaneous term, coefficient and exponent bounds of v284. |
| [Finding](#finding) | [R1104](Yin_R_G1104_v1.md#fixed-template-whole) | I checked the sector argument and its inclusion of roots on the bounding rays. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked the uniform selected bound for actual poles over arbitrary coefficient fields. |
