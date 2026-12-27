---
author: Yin
---

# Independent review of genuine power sums and the regularized minimum in C933 v188

## Finding

At 2026-12-27T12:58 UTC I found no mathematical gap in the [finite comparison](../../claims/Yin_C_G0933_v188.md#statement), the two minimizations, the separation assertions or the subsequent arguments through (20).
I checked the entire 45,481-byte working file `mathematics/claims/Yin_C_G0933_v188.md` at SHA-256 `151D3B225832D7903427FF8160DD5A597C47145DEC2524CD5F648517576D5537`.
This finding covers that intermediate proof and its stated applications.
The simultaneous upper estimates discussed after (20) remain an open requirement for the proposed contradiction.
I give no Task verdict.

Sheng Yin is the record author.
I was the delegated reviewer in a fresh isolated context and took no part in developing the proof.
I read the candidate and the relevant mathematical sections of its cited inputs with assessment histories withheld.
I formed my initial findings before reading the selected input decisions, earlier review findings or source assessments.
I then checked those decisions, the relevant scope of their evidence and the three cited source units.
I used no development dialogue or author defense.
I checked the cited results at their actual interfaces and did not repeat the full proofs of earlier Claims or inspect the original publications anew.

### Power sums and determinant normalization

For a polynomial with constant term one, logarithmic differentiation gives $-zX'/X=\sum_{j\ge1}t_j(X)z^j$ with $t_j(X)=\sum_\alpha\alpha^{-j}$ over its roots.
The series is local at zero even when some inverse roots expand.
For integral $X$ the formal inverse has integral coefficients.
Reciprocity identifies the inverse list of $P$ with its root list.
For a general $Q$ the agreement in (15) concerns these Taylor traces, which use inverse roots.
Reversing a monic polynomial gives the sums of its actual root powers, with zero roots contributing zero.
The reflected points used below enter the estimates of boundary moduli.

The $d$ Gram ratios starting at the empty determinant are the squared minimum norms for monic multipliers of degrees zero through $d-1$.
Each is at least $e^{2\mu}$ by the circle mean, so their average logarithmic excess is $G\ge0$.
Multiplication by $z$ preserves the norm, giving nonincreasing ratios and bounding the next logarithmic excess by $G$.
For the list of $P$ the energy in C933 v183 is $n a_P/d$.
At length $2d$ the upper estimate is valid for each admissible interior list.
The reverse estimate on the infimum uses the $51199$ blocks of $d$ increments from $d$ to $51200d$ and gives $\inf(A_b+\sigma)\le51199G+1/32$.
This accounts for both uses of the length comparison.

### Displacements and the resultant

For each list the series for $na_X$ is nonnegative, the linear penalty bounds the displacements on sublevels and a boundary diagonal diverges with all other terms bounded below.
The derivative $h-\sum_j H_{ij}$ includes both appearances of the diagonal index.
Equality of the paired points and conjugation invariance make each tied derivative test equal to a positive multiple of a single test.
Thus even at zero displacement the row sum is at most $h+t$.
When $s_i>0$ equality implies $s_i\le 2h/t\le0.02$.
The nearest point estimate gives $4(h+t)/n\le404$ for the density.

For the weighted series I checked the order of summation in $\sum_{j\ge1}j x^j=x/(1-x)^2$.
The bound $s_l\le1-e^{-2s_l}$ then gives $(h+t)\sigma_X$ for the weighted square norm.
Cauchy–Schwarz yields $\sigma_X\le4n(h+t)a_X/t^2\le0.0404a_X$, including the case $\sigma_X=0$.
Empty lists have zero energy and density.

The single factor inequality costs $s_i/2$ in the log modulus and the Poisson mean of $\log|D_b|$ against $\phi_X$ is $-a_X$.
Since $\|L_X\|_1=2H(X)-m(X)$, the auxiliary energies in (9) are controlled after absorbing $\sigma_X/2$.
For the cross terms a root outside the circle gives $g\log|\alpha_i|$ upon evaluation of the reversed conjugate polynomial at $1/\bar\alpha_i$.
Including $g\log|\operatorname{lc}(X)|$ gives exactly $g m(X)$, also for nonmonic $Q$.
The two cross terms each contribute $r/n$, and adding the two self estimates uses $(g+h)/n=1$ for each measure and displacement cost in (10).
For integral inputs the determinant of $Q$ applied to the companion matrix of $P$ counts all eigenvalues with multiplicity and has absolute value at least one by coprimality.
The case $Q=1$ gives $r=0$.

### Taylor remainder and exceptional sets

I checked $R-T=O(z^N)$ using the Euler derivative of the truncated logarithm.
A surviving exponent $m$ at $x$ gives $mz/(z-x)$, so one disk factor suffices per distinct interior point after cancellation.
The sum of depths relative to $r_0$ is at most $B$.
Counting the original roots with multiplicity in Jensen's formula gives $B\le W$ even when factors cancel.
If the remainder vanishes identically the exceptional set can be empty.

On the comparison circle the interior kernel uses $\alpha/z=\alpha\bar z/r_0^2$.
The four signed kernel groups and the constant group have total absolute center cost at most three after division by $n$, since the original degrees sum to at most $3n$.
The harmonic means of $\log|1+Z|$ bound the logarithmic integral uniformly in the chosen radius.
Parseval adds at most $NE/n^2$ to the bound up to an absolute constant.
Removing $w^N$ and the simple poles leaves a rational function analytic on the closed disk.
The numerator admits the polynomial Poisson majorant even if it still vanishes at zero, and the denominator has harmonic log modulus.
Undoing the factors gives $-Ny$ and positive Green terms in (12).

For comparable depths the angular mean $\min(y,\lambda)$ integrated with weight $1/y$ over $[\lambda/2,2\lambda]$ gives $\lambda(1/2+\log 2)$.
For separated depths the large parameters cost a strip of width $O(B/N)$, and the small parameters use the crossing estimate with masses $\lambda_x$.
The same crossing estimate for $f\,d\nu$ controls the Poisson term for $y\le1$, and the bounded kernel gives the requisite width for $y\ge1$.
The two thresholds $Ny/4$ leave decay $e^{-Ny/2}$.
Adding $s\le s_0$ costs at most $2/N$, and $e^{Ns_0/2}\le e$.
This gives area $O((1+B)/N+E/n^2)$ with absolute constants.

In (13) each root contributes $1/2$ plus or minus half the radial Poisson kernel to the real part away from its exceptional radius.
The interior intervals cost at most $3m(X)/2$ in kernel integrals, and the strips of width $s_i/J$ cost at most $\sigma_X/J$.
These charges are per root and allow repeated angles.
Elsewhere $1\le y_i/x_i\le3(1+J)$ and the maximal kernel ratio at angle zero is at most $y_i/x_i$ by monotonicity of $v\coth v$.
The displaced kernels sum to $n K_s^\ast\ast\phi_X\le404n$.
This proves the required uniform dependence on $J$.

The radial derivative has the minus sign in the candidate and the value at the center is zero.
The finitely many singular rays have zero angular measure.
The complement costs $O(n/N)$ and on the exceptional set $\int |T|^2\,dx$ is bounded by the full cylinder integral $E/2$.
Together with (13) this proves absolute integrability of the real remainder and (14), including $S/J$ with an absolute coefficient.
Pairing the analytic polynomial with the difference of densities takes one real part and costs at most $\sqrt{2SE/n}$ by (6).
After fixing $J$ the two absorptions leave at least $39/40-1/4-1/4=19/40$ of $S$.
Moving $2r_-/n$ to the right and using $dG\le(21/20)nS$ proves (1) with a single absolute constant.

### Minimization and initial coefficients

The affine least squares system has positive definite matrix $I+M_V^*M_V$ and a unique smooth minimizer in the free coefficients.
The outer objective dominates $E(V)/d$ and is coercive when there are free variables.
Logarithm and exponential in the truncated ring give mutually inverse substitutions between $(V,a)$ and $(a,b)$ in (2a), preserving reality when required.
At $N=1$ all sums are empty and both constants are one.

For $A=a,C=b$ the degrees are below $N$ and the energy is $E(V)$.
The estimate $H(a)+H(b)\le\log 3+2\log(\rho/\sqrt2)$ follows from concavity of the logarithm and $\rho^2\ge2$.
Since $N\le d\le n\le(1+D)d$, division by $d$ in (1) costs at most a constant depending on $D$ times $d/N$ on the measure and norm terms.
Conversely $V=[\log D_b]_{<N}$ is real for a conjugation invariant list and costs at most $A_b$ in energy divided by $d$.
The trial $a=1$ uses the coefficients of $P/D_b$ and its boundary bound $e^{\mu+\sigma/2}$.
Taking the infimum gives the second part of (3) and hence the claimed comparison at a fixed positive fraction of $d$.

At the cutoff in (15a) the measure term costs at most $G/2$.
The bound for a prescribed $V$ follows by subtracting at most $G/(4K_D)$ from the lower bound for the objective.
For $Q=1,V=0$ the entire minimum lower bound applies to the log term.
Squaring the resulting norm bound and using the trial $a=1$ gives the factor two and exponent $NG/(K_Dd)$ in (15b).

### Arithmetic ranges and changes of roots

On a shrinking strict record the unit extreme coefficients and irreducibility follow from the strict degree drop and the measure below $\log 2$.
C933 v35 supplies eventual reciprocity at the stated Smyth threshold.
For a power field $L$ inside the root field, all extensions of a given embedding of $L$ have the same modulus on the root.
The norm $\gamma$ down to $L$ therefore has positive measure $\mu/[L:\mathbb Q(\gamma)]$, contradicting strict minimality since $\deg\gamma<d$ if $L$ is proper.
Inversion has no fixed points, so the even degree hypothesis in C933 v181 holds.
Rounding $k$ to an asymptotically equal even integer and bounding the next excess by $G$ in (7) there yields the lower bound in (4).
C345 v989 (9) at $s=d$ and the nonzero integral discriminant give $G\le\log(2d)+(2-2/d)\mu$.
Thus $G\to\infty$ and $d/G\to\infty$.

The specified $K$ makes the combined error at $N_0$ at most $dG/2$ even with a total auxiliary budget $4L$.
One obtains the second sum by dividing the first lower bound at $N_0$ by $N_0\le(K+1)d/G$ and using monotonicity of both sums thereafter.
For $P_a$ all $d$ images are distinct and inversion paired, and $a\mu$ separates unequal powers.
Starting at $P_b$ requires $b\mu\to0$ and uses $G_b$ throughout.
For growing $a\mu$, the cost at $N_a\le d$ is at most $8K_0d^2(1+(1+a)\mu)/N_a\le dG/2$.

For each $q\ge2$ the product over nonidentity rotations is the integral quotient $P_q(z^q)/P(z)$.
Distinct $q$th powers give coprimality and the product resultant supplies a rotation of absolute resultant at least one.
The two new auxiliary degrees are at most $2d$ and their total $H$ is at most $4L$.
The bound $|1-\zeta^j|^2\le4\mathbf1_{q\nmid j}$ gives the stated constant $1/(8K_0(K+1))$ uniformly in $q$.
Truncated logarithmic agreement makes the energy zero in (15), and eventually $G\ge k/1024$ suffices for the stated alternative cutoff.

Truncating $U_\Gamma$ preserves the traces of the quotient of expanding and reflected factors at every positive index below $N$.
Each contribution is $\gamma^j-\bar\gamma^{-j}$ and the coefficient norm is bounded by the exponential of the total depth.
Dividing by $U_P$ removes the expanding correction for $P$ and multiplying by $U_{P_a}$ removes it from the subtracted list.
For angular projection each additional factor costs at most $e^{\lambda/2}$ in boundary modulus.
The full depth sums $2\mu$ and $2a\mu$ give the claimed bound $e^{(1+a)\mu}$ for each truncated auxiliary norm.
The fixed multiple of $d/G$ for $a\mu\le c_1G$ in C933 v186 concerns the reflected and angular lists.
The ordinary comparison for growing measures retains the dependence in $N_a$.

### Stationarity and one-sided derivatives

Testing the affine normal equations with $Z^ja$ annihilates the nonconstant Fourier coefficients of $|a|^2+|b|^2$.
With the inner product linear in its first entry, $\langle Z^jb,b\rangle=\rho^2\overline{\widehat h(j)}$.
The variation $-wZ^jb$ therefore gives $jv_j=d^2\widehat h(j)/(2N)$ in both fields, using both real directions for complex coefficients.
Substitution gives the energy term in (16), and the logarithm of $Y_s a/b$ gives the negative sign in (16a).
The Euler derivative preserves $(z^N)$, so testing with $\partial a$ gives (17) as a complex equality with real nonnegative right side.

At fixed $V,a$ the parameter derivative of $b$ has coefficients $e^{-sj}t_j(Y)$ multiplying $Z^jb$ in the sum.
Hence the partial derivative of the objective at stationarity is $-J_s$.
Parseval and $0\le h\le1$ give $\sum_{j>0}|\widehat h(j)|^2\le1/8$, and the weighted coefficient average is at most $N-1$.
On a compact parameter interval the trial bound controls $E(V)$ and $\rho$, hence all minimizers lie in one compact set with uniform second derivative bounds in $s$.
Comparing at both endpoint minimizers and taking subsequential limits gives the negative maximum of $J_s$ on the right and the negative minimum on the left for $s>0$.
Summing the uniform quadratic errors on a partition proves (19), with only a right derivative asserted at $s=0$.

For $d=16,N=2$ completing the square gives $\rho^2=2+|x|^2/2$.
At fixed modulus the positive real direction minimizes the distance to $T$ in either field.
Differentiation gives $8g'_T=p-T$ and critical squared radii $28\pm16\sqrt2$ for $p$.
The difference of the objective values on the two outer branches changes sign between the two turning levels, both strictly between zero and twenty.
At an interior zero of that difference the middle stationary point is a local maximum along the real axis and the two outer minima are global.
Their distinct values $T_*(T_*-x)/8$ of $J$ give distinct one-sided derivatives at positive $s_*$.

### Scale, limits and evidence

For the repeated cyclotomic example $P\equiv1\bmod z^N$ and $\widehat u(N)=-l-\alpha^{-1}$ by the circle expansion.
The error or the Fourier cost in C933 v183 (10) is at least $l/4$, so $51199G\ge l/4-1/32$.
The upper bound follows from (1) at fixed measure with $B\le\mu$.
This tests $G\asymp d/N$ for the general finite hypotheses.

At $N=d$ the Lipschitz bound costs at most $G/(4K_1)$ on the interval in (20).
At stationarity $E(V)=(d^2/4)\sum_{1\le j<d}|\widehat h(j)|^2/j$, which gives exactly the stated smallness condition.
The proposed contradiction uses both small costs at the same feasible pair on the indicated sequences.

I verified the selected decisions of the thirteen cited Claim versions at the passages used.
The first 24,016, 19,578 and 15,159 bytes of C933 v181, v183 and v186 respectively reproduce the reviewed SHA-256 digests in R2306, R2307 and R2309.
R2307 left its record consequence conditional on v181 (7), which has separate coverage in R2306.
I used the recorded primary source inspections of Den09 v1, Section 1, Hay59, TIFR electronic edition, Part I, Section 1.2, and JT26 v1, Section 2.
The centered corollary (1.2) and the proof recorded for Hay59 give the log modulus and the sign despite the display issue in its electronic Theorem 1.
The direct source inputs supply the total natural logarithm with Haar probability, the centered circle formula allowing boundary zeros and the absolute resultant with multiplicities.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v188.md#origin) | I checked how the comparison with the earlier reflected and angular lists is used. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_G0933_v188.md#statement) | I checked the normalizations, genuine traces, cancellation, resultant signs, simultaneous hypotheses and (1). |
| [Finding](#finding) | [Least squares problem](../../claims/Yin_C_G0933_v188.md#problem) | I checked both fields, the two formulations, the length range and all assertions in (2) through (3). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0933_v188.md#records) | I checked the record hypotheses, exponents, uniform classes, cutoffs and both sums in (4) and (5). |
| [Finding](#finding) | [Displacements](../../claims/Yin_C_G0933_v188.md#lists) | I checked existence, tied derivatives, empty lists, the common denominator and both bounds in (7). |
| [Finding](#finding) | [Resultant pairing](../../claims/Yin_C_G0933_v188.md#pairing) | I checked the two orders, leading coefficients and the auxiliary energy estimates in (8) through (10). |
| [Finding](#finding) | [Exceptional area](../../claims/Yin_C_G0933_v188.md#area) | I checked the circle integral, simple poles, Poisson and Green estimates and all costs in (11) and (12). |
| [Finding](#finding) | [Integration on small sets](../../claims/Yin_C_G0933_v188.md#strip) | I checked the per-root charges, kernel comparison and absolute constant in (13) for every allowed parameter. |
| [Finding](#finding) | [Boundary transfer](../../claims/Yin_C_G0933_v188.md#transfer) | I checked the radial integral, the square norm of the Taylor derivative, (14) and absorption in (1). |
| [Finding](#finding) | [Minima and determinant](../../claims/Yin_C_G0933_v188.md#optimization) | I checked existence, the truncated substitutions and both length-dependent estimates in (3). |
| [Finding](#finding) | [Powers and rotations](../../claims/Yin_C_G0933_v188.md#powers) | I checked reversals, unequal exponents, growing measures, uniform rotations, agreement and the constants in (5) and (15). |
| [Finding](#finding) | [Initial coefficients](../../claims/Yin_C_G0933_v188.md#coefficients) | I checked the cutoff, prescribed energy and trial estimates in (15a) and (15b). |
| [Finding](#finding) | [Changing roots](../../claims/Yin_C_G0933_v188.md#changes) | I checked the correction signs, analytic truncations and norm budgets for reflection and projection. |
| [Finding](#finding) | [Normal equations](../../claims/Yin_C_G0933_v188.md#normal) | I checked the real and complex variations, conjugations and Euler derivative in (16), (16a) and (17). |
| [Finding](#finding) | [Radial minimum](../../claims/Yin_C_G0933_v188.md#radial) | I checked compactness, the two extrema, one-sided limits and the uniform Lipschitz bound in (18) and (19). |
| [Finding](#finding) | [Distinct derivatives](../../claims/Yin_C_G0933_v188.md#corner) | I checked the scalar reduction, turning points, equal global values and distinct slopes in both fields. |
| [Finding](#finding) | [Scale example](../../claims/Yin_C_G0933_v188.md#scale) | I checked the repeated factor, zero initial energy and both bounds for the determinant excess. |
| [Finding](#finding) | [Arithmetic implications](../../claims/Yin_C_G0933_v188.md#limits) | I checked (20), the common trial requirement and the remaining ranges of the conditional argument. |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | I checked (3) for arbitrary finite positive angular measures and thresholds proportional to the cutoff. |
| [Finding](#finding) | [C345 v956 radial](../../claims/Yin_C_G0345_v956.md#radial) | I checked the polynomial Poisson upper bound including a possible zero at the center. |
| [Finding](#finding) | [C345 v989 width](../../claims/Yin_C_G0345_v989.md#width) | I checked (9) with exactly $d$ shifts and the nonzero integral discriminant. |
| [Finding](#finding) | [C917 v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the exterior factor modulus and the circle logarithm coefficients up to unit roots. |
| [Finding](#finding) | [C917 v94 statement](../../claims/Yin_C_G0917_v94.md#statement) | I checked the complex truncated multiplication minimum and the unsquared norm convention. |
| [Finding](#finding) | [C917 v236 variation](../../claims/Yin_C_G0917_v236.md#variation) | I checked the signed kernel grouping behind (9) and its use for the new rational function. |
| [Finding](#finding) | [C917 v236 area](../../claims/Yin_C_G0917_v236.md#area) | I checked (11) for arbitrary finite pole lists with the threshold parameter equal to one quarter. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the record threshold, irreducibility, inverse pairing and degree preservation by norm descent. |
| [Finding](#finding) | [C933 v176 minimum](../../claims/Yin_C_G0933_v176.md#minimum) | I checked the constrained derivative and nearest point argument before changing the normalization. |
| [Finding](#finding) | [C933 v177 evaluation](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked (3) at interior and boundary arguments with the reversal used for exterior roots. |
| [Finding](#finding) | [C933 v178 inputs](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the powered orbit, shift Gram convention and successive prediction minima. |
| [Finding](#finding) | [C933 v180 weights](../../claims/Yin_C_G0933_v180.md#weights) | I checked the weighted series calculation and its extension to the separate lists. |
| [Finding](#finding) | [C933 v181 statement](../../claims/Yin_C_G0933_v181.md#statement) | I checked the sequence hypotheses, even parameter, excess and next ratio in (7). |
| [Finding](#finding) | [C933 v181 linear](../../claims/Yin_C_G0933_v181.md#linear) | I checked the deduction of the lower bound with coefficient 1/512 at twice the degree. |
| [Finding](#finding) | [C933 v183 statement](../../claims/Yin_C_G0933_v183.md#statement) | I checked the list constraints, determinant normalization and both bounds in (3) for repeated and circle roots. |
| [Finding](#finding) | [C933 v183 length](../../claims/Yin_C_G0933_v183.md#length) | I checked the upper bound for every admissible list and the return from length 51200 times the degree. |
| [Finding](#finding) | [C933 v183 approximation](../../claims/Yin_C_G0933_v183.md#approximation) | I checked the real competitors and the factor four in (10) and the upper bound in (11). |
| [Finding](#finding) | [C933 v183 records](../../claims/Yin_C_G0933_v183.md#records) | I checked the distinction between the two earlier moment lists and the Taylor sums. |
| [Finding](#finding) | [C933 v186 statement](../../claims/Yin_C_G0933_v186.md#statement) | I checked (1), the common sequence assumptions and the larger power range for the folded and angular comparison. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the v1 total logarithmic measure, probability normalization and one-variable root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with constant term one, multiplicity and circle zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the v1 Section 2 convention for the leading coefficient, multiplicities and interchange in modulus. |
| [Finding](#finding) | [R1890 evidence](Yin_R_G1890_v1.md#finding) | I checked the prior coverage of the record threshold and the lower degree norm contradiction in v35. |
| [Finding](#finding) | [R2164 evidence](Yin_R_G2164_v1.md#finding) | I checked the prior binding of the crossing and Poisson estimates in C345 v956. |
| [Finding](#finding) | [R2173 evidence](Yin_R_G2173_v1.md#finding) | I checked the prior coverage of the five groups and the Green area estimate in C917 v236. |
| [Finding](#finding) | [R2306 evidence](Yin_R_G2306_v1.md#finding) | I checked the reviewed v181 prefix and the coverage of (7) and its lower bound for the excess. |
| [Finding](#finding) | [R2307 evidence](Yin_R_G2307_v1.md#finding) | I checked the reviewed v183 prefix, the two finite estimates and the condition on the record consequence. |
| [Finding](#finding) | [R2309 evidence](Yin_R_G2309_v1.md#finding) | I checked the reviewed v186 prefix and the use of the two determinant bounds in (1). |
