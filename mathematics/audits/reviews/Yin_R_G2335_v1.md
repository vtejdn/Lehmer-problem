---
author: Yin
---

# Independent review of the Fourier divisor estimate and reflected rounding in C933 v195

## Finding

At 2026-12-27T16:33 UTC I found no mathematical gap in the [statement and complete argument of C933 v195](../../claims/Yin_C_G0933_v195.md#statement).
The two Fourier estimates hold on the positive integers with the stated restriction to initial intervals.
On each sufficiently late polynomial input the degree hypothesis for one choice of weights forces (5) for every choice on the same shallow set and implies the strict inequality (6).
This intermediate finding gives no Task verdict.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the original question, the requested checks and the main agent's startup information.
I checked the entire 27,608-byte working file `mathematics/claims/Yin_C_G0933_v195.md` at SHA-256 `CB682C06C746B4904AD1C1997A6A83DB30820E13BE33A3CB40110945B48C3A12`.
I formed initial findings from the candidate and the relevant mathematical arguments of its cited inputs with assessment histories and selectors withheld.
I then checked the applicable fixed decisions, review evidence and local source inspections.
I used no development dialogue or author defense.

### Large Fourier coefficients and ratios

After division by $A>0$, the normalized coefficients have modulus at most one and $M=Q^2/A^2\ge1$.
Bessel's inequality makes every positive level set finite, even for an infinite Fourier series.
On each nonempty subset $E$ the chosen phases give $\int F\overline U\,d\nu=\sum_{n\in E}|r_n|$ in this normalization.
The surviving terms in the fourth moment of $U$ have modulus one, so Hölder gives $E_+(E)\ge t^4|E|^4/M$.
The condition $|E|\ge\delta M/4$ supplies exactly $K_*=4/(\delta t^4)$.

I checked the extraction in C147 v208 with its set size equal to $|E|$.
Popular sums have cardinality at most $2K_*|E|$ and give graph density at least $1/(2K_*)$.
The neighborhood choice bounds the bad ordered pairs by $|B|^2/50$, so pruning leaves at least half the neighborhood and any two survivors have at least $|B|/2$ common good partners.
The resulting walks number $\gg |E|^3/K_*^5$ per chosen endpoint pair.
Their four edge sums recover the walk from the first endpoint and determine the difference by alternating addition.
Choosing one pair per difference gives $|X-X|\ll K_*^9|E|$ for the surviving set of size $\gg |E|/K_*$.
Minimizing growth under addition of $X$ on subsets of $-X$ gives ratio $O(K_*^{10})$.
The translate argument counts only new points, since the overlap already contributes its sum with $X$ to the old union.
Applying it with translates indexed by $X$ gives $|X+X|\ll K_*^{20}|X|$.
This uses only the finite energy hypothesis through (3) of that input.

Each removal costs at least a constant times $\delta M/K_*$ points, so there are $s\ll(t\delta)^{-6}$ pieces and their individual sumsets have size $O(M(t\delta)^{-82})$.
On a positive ray each coordinate determines the other, so the two possible appearances of the remainder cost fewer than $\delta M/2$ points.
If $s=0$ no qualifying ray exists.
Otherwise each qualifying ray has at least $c_0 M(t\delta)^{13}$ points in some ordered rectangle.
Within one rectangle, adding points on adjacent rays gives an injective map by the nonzero slope difference, with disjoint images for distinct adjacent pairs by positivity.
The product of sumset sizes divided by the squared occupancy gives exponent $164+26=190$.
The extra one covers a single ray even at occupancy below one, and summing over the rectangles gives $b=202$ in (7).

### Infinite summation and the threshold

The squared norm on a divisor block counts exactly the pairs $ax=a'y=m$ with weight $1/(aa')$ and ratio $y/x=a/a'$.
At most $V$ pairs of divisors in the block realize one ratio.
Putting $\delta=V^{-1/(b+1)}$ in the two contributions gives $O(Mt^{-2-b}V^{-1/(b+1)})$.
Interpolating this squared bound with $Mt^{-2}$ at weight $1/b$ and taking square roots gives $M^{1/2}t^{-3/2}V^{-2\kappa}$ up to an absolute constant.
The coefficient bands include modulus one and omit only zeros.
After paying $4t^2(2V)^\kappa$, the majorant norms sum by the two geometric series in $t^{1/2}$ and $V^{-\kappa}$.
Monotone convergence on squares of finite nonnegative partial sums therefore gives the infinite estimate, with scale $A^2 M^{1/2}=AQ$ in (1).

For $0<A\le1/16$ the small divisors cost at most $A+1/16\le1/8$.
On the closed threshold in (2), $Z_m\ge1/8$ gives $|(Kr)_m|\le2Z_m\le16Z_m^2$.
Cauchy–Schwarz costs $O_\epsilon(Y^{-\epsilon})$ for the square, with $\epsilon=\kappa/2$.
Applying $\mathcal J$ groups the two divisors by their product $q$ and yields $q^{-1}\sum_{a\mid q}a^\epsilon\ll_\epsilon q^{-1+2\epsilon}$ by the prime power bound in the proof.
Thus (1) absorbs the entire divisor loss and leaves $\exp(-\epsilon/(16A))$.
Every output uses only its divisors, so a finite interpolant suffices through its last prescribed index.
For $A=0$ all coefficients vanish.

### Determinant scale, angles and interpolation

For shrinking strict records, removing a zero root or taking a positive-measure proper factor contradicts the strict drop.
Below $\log 2$ both end coefficients have modulus one.
Eventually $e^\mu$ is below the real root greater than one of $x^3-x-1$, so Smyth's theorem gives reciprocity for the monic choice.
For $L=\mathbb Q(\alpha^a)$ the extensions of any embedding of $L$ agree on the modulus of $\alpha$.
Thus $\gamma=\mathrm N_{\mathbb Q(\alpha)/L}\alpha$ has total measure $\mu/[L:\mathbb Q(\gamma)]>0$, excluding a drop in degree by the same strict inequality.
In the stated polynomial class inversion has no fixed roots, so $d$ is even.
The even parameter asymptotic to $(2/\mu)^{1/3}$ in C933 v181 and the width $s=d$ in C345 v989 give the bounds of C933 v186 (1) with the same $d$ shifts and subtraction of $2\mu$.
In particular $G\to\infty$ and $G=O(\log(2d))$, giving $1\le J<N\le d$ eventually for each fixed $C>0$.

Folding pairs each exterior root with its inverse conjugate at the same point and leaves the circle roots as singletons.
The tied derivatives in C933 v176 agree within the matched groups, so at $100d$ the nearest point comparison bounds the kernel sum by $4(d+100d)$.
Nonnegativity of the series for $A(b)$ gives $100\sigma\le\mathcal B(100d)\le100\mathcal B(d)$.
C933 v183 (3) bounds the latter by $100(51199G+1/32)$ after the comparison has returned to length $2d$.
The original radial depths sum to $2\mu$ by the constant term, hence $\sum_i\rho_i\ll G$.

In each occupied arc at least half the occurrences have depth at most $2R_U/M_U$.
When this quantity is below one, the enlargement contains a centered interval of radius $\rho_i$ for each such occurrence, on which its Poisson kernel is $\gg1/\rho_i$.
For larger enlargement the trivial count $M_U\le d$ suffices.
Thus $\sum_U M_U^2\ll d^2/N+dG\ll_C d^2/N$ including coincident angles.
The Fejér weights at length $4N$ dominate half the indicator through both endpoints $\pm2N$.
After expanding the weighted squares, kernel positivity permits taking absolute values of the complex weights.
Each cyclic shift costs at most $\sum_U M_U^2$ in count products, and the kernel bounds $O(N/(1+l^2))$ sum to $O(N)$ over shifts.
This proves (8) for all the required sublists.

For $\eta=\lambda$ or $\lambda'-\lambda$ the modulated kernels have integrable norm bound $2e^{Nv}$ down to $v=0$.
Translation by $+\phi_i$ supplies $e^{in\phi_i}$ and conjugation symmetry gives a real even sum.
For $1\le n\le N$, integration of $e^{nv}+e^{-nv}$ gives $(e^{nu_i}-e^{-nu_i})/n$, also at $n=N$.
The kernel $2\mathcal F_{2N}-\mathcal F_N$ preserves this entire band, has norm at most three in $L^1$ and has multipliers in $[0,1]$ supported on $|n|<2N$.
The increasing quotient $(e^{Nx}-1)/x$ gives the stated $L^1$ bound.
Using (8) for the weights restricted by $u_i\ge v$ inside the finite coefficient norm gives $Q_\eta\ll_C d(e^{NH}-1)/N$.
This retains the exponential at depths beyond the small range of the original modulation example.

Since $NH=T-B$, eventually $A_\eta\le12e^{-B}/T$ and $Q_\eta\ll_C G/\mu$.
The absolute choice $ce^B/12\ge2$ makes the exponential in (2) at most $\mu^2$ for every nonzero interpolant.
This proves (11) uniformly, including the zero interpolant separately.
It needs no estimate for the exponential power sums beyond $N$.

### Two choices of weights and the degree budget

For the single list at exponent one in C917 v32, the off-diagonal distances contribute $-\log|\operatorname{disc}(P)|\le0$.
The diagonal costs $O(d\log(2d))$, and the other costs are $(d-1)/2+2(d-1)\mu$ at damping $e^{-1/d}$.
Removing damping through $J\le d$ costs at most $e$.
Counting the multiples of each $n\le J$ and applying Cauchy–Schwarz gives $O(J\sqrt d\log(2d))$ in weighted degree.
Writing $m=ak$ bounds the added cost by $A_\lambda\sum_{a\le J}\sum_{k\le J/a}k\ll A_\lambda J^2$.
Thus $D_0$ in (12) can be absolute.

The convolution coefficient at $q$ in $\mathcal J K$ is $q^{-1}\sum_{a\mid q}\mu_{\rm M}(a)$, so $g=K((S_n/n)_n)$ and $\mathcal J g^\lambda=(S_n/n)_n+r^\lambda$.
Put $x=Kr^{\lambda'-\lambda}$ on the same input.
Translation by the integer $a_m^\lambda$ leaves the increment $\lfloor\theta_m^\lambda+x_m+1/2\rfloor$.
For $|x_m|<1/4$ this is at most one in modulus and a nonzero increment requires $|\theta_m^\lambda|\ge1/4$.
For $|x_m|\ge1/4$ the bound $|x_m|+1\le5|x_m|$ includes equality at the threshold.
Both half-integer ties leave remainder $-1/2$ under the stated convention.

On $I$ the residual $E_m$ therefore costs at most $5|\theta_m^\lambda|+5|x_m|\mathbf1_{\{|x_m|\ge1/4\}}$.
The full columns of $\mathcal J$ at $a,b$ have inner product $\zeta(2)ab/\operatorname{lcm}(a,b)^2=\zeta(2)\gcd(a,b)^2/(ab)$.
In LR17b the centered sawtooth gives the corresponding inner product $\gcd(a,b)^2/(12ab)$ by matching the nonzero harmonics.
Taking the full sum in Theorem 5 for the sorted distinct indices and taking the square root gives one factor $1+\log\log(3|I|)$, with bounded small cardinalities handled directly.
An empty support contributes zero.
Positivity allows extending the large increment term to all indices through $N$ in (11), giving (14) with the absolute coefficient on the first term since $|I|\le d$.

### Odd projection and the strict depth conclusion

The early odd entries use $g^\lambda$ itself and the later odd entries use only $a^{\lambda'}$.
Their combined absolute weighted degree is at most $(D+D_0)d$.
Collecting normalized cyclotomic logarithms preserves this upper bound by the triangle inequality and $\sum_{l\mid m}\varphi(l)=m$, including $m=1$.
C933 v192 allows these signed real weights, with empty integer comparator family, both auxiliaries one, $M=1$, $L=0$ and $q=2$.
Its real-weight approximation preserves the budget and its nonidentity rotation is coprime to $P$ by degree preservation at the square.
This gives (15) with the stated real trials and positive-frequency energy.
The trial zero bounds the infimum by the absolute mean.

The odd projection is half the difference of two isometries, so it contracts $L^1$ and commutes with convolution.
The even kernel of C933 v183 has first absolute moment $O(1/l)$, and the circle logarithm has second difference of absolute mean $O(|y|)$ at step $y$.
Summing the resulting errors for spans $d$ and $m$ separately gives (16) with $M_D$ independent of $C$, since $l=\lfloor(N+1)/2\rfloor\ge N/2$.
For every odd $n\le N$ all divisors are odd and $g^\lambda-v=E$ on them, including the zero differences through $J$.
Reciprocity identifies the bases with the root list, and reflection gives $-S_n/(2n)$ at positive frequency $n$.
The binomial contributes $-m/(2n)$ for $m\mid n$.
Consequently $2\widehat f(n)=(\mathcal Jv)_n-S_n/n=r_n^\lambda-(\mathcal J E)_n$, with every earlier divisor retained inside $g^\lambda$.

The smoothing degree $2l-2<N$ keeps all nonzero modes inside the interpolated range.
Subtracting the smoothed odd part of $F_\lambda/2$ removes the first term in (17).
The mean and even modes vanish, and the two conjugate frequencies give the factor $1/\sqrt2$ in the norm of the remaining term.
The interpolant costs at most $A_\lambda/2$ in absolute mean.
Choose $C_0(D)$ after $D$ so that $M_D/C_0(D)\le\gamma_D/2$.
Now $d/N\le G/C$, and for each fixed $C\ge C_0(D)$ the errors $O_C(G\mu/T)+O(1/T)$ are uniformly $o(G)$ over both choices.
Absorbing them and squaring gives (5) with a lower constant depending only on $D$.

Successive cancellation in the integral series with constant term one gives integral Euler exponents at every index.
Formal logarithmic differentiation gives $t_n=\sum_{m\mid n}m e_m$ and hence $e=g+Kr^{\rm all}$.
Translation invariance of the remainder under integers puts the minus sign inside $\rho$ in (18), including at ties.
If $Nh\le T-B$, all exterior occurrences lie in $W$ and unit weights give zero error, contradicting (5) for any admissible degree witness $\lambda'$.
This excludes equality too.
Otherwise the omitted occurrences have depth strictly greater than $H$, giving the count $\mu N/(T-B)$ as an upper bound.
The proof leaves open the simultaneous construction of a degree witness and a sufficiently small error on the same inputs.
The norm estimate (11) gives no weighted degree bound on the changes in rounded integers.

### Evidence and limits

The selected decisions for the fixed Claim inputs cover the uses below.
The mathematical bodies before assessment history, with LF endings and one final newline, reproduce the reviewed digests for C933 v35, v176, v181, v183, v186 and v192, C345 v989 and C917 v104.
The finite estimates (3) and (14) of C933 v183 fall within R2307's unconditional scope.
The separate determinant growth input has coverage in R2306 and R2309.
For C147 v208, C909 v7 and C917 v22, v32 and v114 the current bodies under that convention have different digests from the earlier reviewed texts.
I checked the current extraction, column calculation, Euler recursion, discriminant estimate and rounding convention directly.
I use the old findings for those five inputs only to compare their stated scopes.

I found the local source evidence adequate for these uses.
Den09 supplies the total natural logarithm with Haar probability and permits circle zeros.
Sol09 identifies the adjacent-ray argument proved locally.
I accept the recorded statement of LR17b, arXiv:1408.2334v1, Theorem 5 on page 5, with the direct specialization above independent of the normalization in its equation (4).
I used the recorded strict threshold of Smy71 and the cyclotomic conventions of Bel17 at their indicated scopes.
I did not re-audit the original publications or the complete proofs of all earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and method](../../claims/Yin_C_G0933_v195.md#origin) | I checked the roles of the signed comparison and the adjacent-ray count. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v195.md#statement) | I checked the hypotheses, scales, quantifiers and conclusions in (1) through (6). |
| [Finding](#finding) | [Frequent ratios](../../claims/Yin_C_G0933_v195.md#ratios) | I checked the extraction on every remainder and the exponents in (7). |
| [Finding](#finding) | [Divisor blocks](../../claims/Yin_C_G0933_v195.md#divisors) | I checked the multiplicities, geometric interpolation, infinite limit and rescaling. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0933_v195.md#threshold) | I checked both endpoints, the tail and the second divisor convolution. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G0933_v195.md#arcs) | I checked the folded groups, displacements, arc counts and complex weights in (8) and (9). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0933_v195.md#interpolation) | I checked the phases, endpoint multipliers and uniform bounds (10) and (11). |
| [Finding](#finding) | [Initial degree](../../claims/Yin_C_G0933_v195.md#early) | I checked the single discriminant and both contributions to (12). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0933_v195.md#rounding) | I checked both choices, the tie cases and the column norm in (13) and (14). |
| [Finding](#finding) | [Odd projection](../../claims/Yin_C_G0933_v195.md#comparison) | I checked the signed degree, smoothing, all divisors, Fourier signs and absorption in (15) through (17). |
| [Finding](#finding) | [Exterior depths](../../claims/Yin_C_G0933_v195.md#depth) | I checked integrality at the actual index, (18), equality at the cutoff and the remaining count. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v195.md#limits) | I checked the same-input requirement and the remaining degree and error obligations. |
| [Finding](#finding) | [C909 v7 operators](../../claims/Yin_C_G0909_v7.md#coefficients) | I checked the factors of the divisor and inversion on each initial interval. |
| [Finding](#finding) | [C147 v208 extraction](../../claims/Yin_C_G0147_v208.md#energy) | I checked the graph and minimal growth argument through (3) for arbitrary finite subsets. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict degree descent, reciprocity and the norm argument for every power. |
| [Finding](#finding) | [C933 v186 growth](../../claims/Yin_C_G0933_v186.md#statement) | I checked (1) at the normalized determinant of length twice the degree. |
| [Finding](#finding) | [C933 v181 parameters](../../claims/Yin_C_G0933_v181.md#statement) | I checked the even degree and even parameter required for (7). |
| [Finding](#finding) | [C933 v181 lower bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked the deduction with coefficient 512 from the prediction bound. |
| [Finding](#finding) | [C345 v989 upper bound](../../claims/Yin_C_G0345_v989.md#width) | I checked (9) with width equal to the degree and integral discriminant. |
| [Finding](#finding) | [C933 v176 minimization](../../claims/Yin_C_G0933_v176.md#statement) | I checked the admissible pairs and the Poisson bound at the specified parameter. |
| [Finding](#finding) | [C933 v176 derivatives](../../claims/Yin_C_G0933_v176.md#minimum) | I checked the tied coordinates and the nearest point comparison. |
| [Finding](#finding) | [C933 v183 determinant](../../claims/Yin_C_G0933_v183.md#statement) | I checked the common infimum and the factor 51199 in (3). |
| [Finding](#finding) | [C933 v183 lengths](../../claims/Yin_C_G0933_v183.md#length) | I checked the passage to twice the degree by decreasing increments. |
| [Finding](#finding) | [C933 v183 functional](../../claims/Yin_C_G0933_v183.md#approximation) | I checked the real trial space and the factor four on positive frequencies. |
| [Finding](#finding) | [C933 v183 smoothing](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked (14) for the kernel degree and the error per polynomial span. |
| [Finding](#finding) | [C917 v104 modulation](../../claims/Yin_C_G0917_v104.md#multiplier) | I checked the Poisson identity up to the last frequency with its exponential retained. |
| [Finding](#finding) | [C917 v32 discriminant](../../claims/Yin_C_G0917_v32.md#energy) | I checked the individual list at exponent one through the early cutoff. |
| [Finding](#finding) | [C917 v114 convention](../../claims/Yin_C_G0917_v114.md#rounding) | I checked the zero-weight list, full denominator and direction of rounding. |
| [Finding](#finding) | [C909 v7 columns](../../claims/Yin_C_G0909_v7.md#integers) | I checked the common multiples and the finite support estimate for the full output. |
| [Finding](#finding) | [C933 v192 boundary estimate](../../claims/Yin_C_G0933_v192.md#statement) | I checked (2) with deletion at two, empty comparator family and unit auxiliaries. |
| [Finding](#finding) | [C933 v192 real weights](../../claims/Yin_C_G0933_v192.md#weights) | I checked preservation of the weighted degree and uniformity in rational approximation. |
| [Finding](#finding) | [C933 v192 deletion](../../claims/Yin_C_G0933_v192.md#rotations) | I checked the nonidentity rotation and the scaling of the odd projection. |
| [Finding](#finding) | [C933 v192 binomials](../../claims/Yin_C_G0933_v192.md#cutoff) | I checked the degree calculation in the argument for (20). |
| [Finding](#finding) | [C933 v192 reflection](../../claims/Yin_C_G0933_v192.md#fourier) | I checked the positive frequency coefficient and the treatment of boundary roots. |
| [Finding](#finding) | [C917 v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | I checked successive integral cancellation for constant term one. |
| [Finding](#finding) | [Sol09](../literature/Sol09/readme.md#slopes) | I checked the recorded v3 attribution on pages 4 and 5 for different sets on the two axes. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the convention and root formula recorded for Section 1 of the preprint in the local source audit. |
| [Finding](#finding) | [LR17b edition](../literature/LR17b/readme.md#edition) | I matched the theorem locator to the recorded preprint edition. |
| [Finding](#finding) | [LR17b Theorem 5](../literature/LR17b/Yin_U001.md#lr17b-u001) | I checked the sawtooth specialization and the unnormalized matrix bound at statement depth. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used in C933 v35. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the degree and factorization conventions used in C933 v192. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the strict record and norm descent scope. |
| [Finding](#finding) | [R2301](Yin_R_G2301_v1.md#finding) | I matched the constrained minimum and kernel estimate. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I checked coverage of the lower estimate at twice the degree. |
| [Finding](#finding) | [R2286](Yin_R_G2286_v1.md#finding) | I checked coverage of the arbitrary width determinant formula. |
| [Finding](#finding) | [R2307](Yin_R_G2307_v1.md#finding) | I distinguished the finite comparison and smoothing from the conditional applications. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | I checked coverage of the determinant growth bounds and their hypotheses. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | I checked coverage of real weights, boundary deletion and the reflected coefficient formula. |
| [Finding](#finding) | [R1686](Yin_R_G1686_v1.md#finding) | I checked the frequency endpoint and original depth restriction in the modulation argument. |
| [Finding](#finding) | [R1516](Yin_R_G1516_v1.md#finding) | I compared the graph extraction scope and the two attributions now present in C147 v208. |
| [Finding](#finding) | [R1483](Yin_R_G1483_v1.md#finding) | I compared the column calculation and the stated use of Theorem 5. |
| [Finding](#finding) | [R1551](Yin_R_G1551_v1.md#finding) | I compared the individual discriminant bound before combining the powers. |
| [Finding](#finding) | [R1703](Yin_R_G1703_v1.md#finding) | I compared the normalization and the half-integer remainder convention. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | I compared the formal recursion for integral Euler exponents. |
