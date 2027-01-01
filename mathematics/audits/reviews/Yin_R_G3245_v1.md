---
author: Yin
---

# Independent review of integral deletion and logarithmic loss in C904 v346

## Finding

At 2027-01-01T09:13 UTC I found no mathematical gap in the entire [working candidate](../../claims/Yin_C_G0904_v346.md#statement), including (1) through (26), the controls and the stated limitations.
The SHA-256 of the complete file `mathematics/claims/Yin_C_G0904_v346.md` was `7202794CDE47D37AAF71C99D7D2ECADBA80B3E892A3F061CBA240DC100B9891C`.
The concentration assertion holds on every subsequence on which the constructed remainder has bounded measure.
The existence of such a subsequence and the fixed improvement in the arithmetic mean both remain unproved.
This is an intermediate proof review and makes no Task determination.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories and earlier findings withheld.
I then checked the applicable fixed decisions, review passages and local source evidence at the interfaces used below.
I received no proof development discussion or author defense.

### Records, ratios and deletion

The normalization includes the leading coefficient, all multiplicities and the empty sum for constants.
For a polynomial of measure at most $\log 2$ and degree $j$, the coefficient of $X^i$ has modulus at most $2\binom ji$.
This gives attainment at bounded degree and forces $d\to\infty$ along shrinking records.
Removing a zero root would preserve the measure at lower degree, and any proper factorization into positive degrees would give a lower-degree factor of positive measure at most the total.
Below $\log 2$ the content and the absolute leading and constant coefficients are one.
The strict Smyth threshold gives reciprocity, and irreducibility and positive measure exclude the fixed points of inversion.
For $K=\mathbb Q(\alpha)$ and $K'=\mathbb Q(\alpha^q)$ with $q>0$, all extensions of a given embedding of $K'$ have the same modulus on $\alpha$.
Thus the unit $\gamma=N_{K/K'}\alpha$ has total logarithmic measure $\mu/[K':\mathbb Q(\gamma)]>0$, contradicting strict improvement if $K'$ is proper.
Voutier's Corollary 2 applies to the nontorsion root of degree $d\ge2$ and gives $w=o(\log^3(3d))$ from $w\mu\to0$.

The lowest exponent before the optional multiplication is $b+\operatorname{ord}_0U-\deg V=0$.
The highest is $b+\deg U-\operatorname{ord}_0V$, increasing by $-2b$ when $b<0$.
Both resulting degrees are at most $2w$, and that extra factor changes the ratio by $X^{-2b}$ exactly when $a=0>b$.
Primitive division is valid by reduction modulo primes.
Reversal preserves the common divisor up to sign and leaves $Y,Y^*$ coprime after division.
The replacement $E_0$ has the same reversal sign and degree as $H$, including the constant case, and has measure zero.
This verifies (7) and $m_T=m(Y)$ even for unreduced presentations.

The degree bounds give nonvanishing at every conjugate.
The quotient $\alpha^{-a}T(\alpha)/B(\alpha)$ is invariant under inversion by (7), so multiplication by it permutes $K_0^\times$ in the quadratic extension.
The half identity supplies the minus sign in $v_\beta$.
For local values $x,y$ of $B/A$ the least sum of squared errors is $2-|x+y|^2/(|x|^2+|y|^2)=1-g_\beta$.
The minimizer $\overline{x+y}/(|x|^2+|y|^2)$ is real at real traces.
On the circle the two errors coincide for real multipliers and clipping preserves this minimum.
Off the circle a real trace forces both roots real, so $1/x$ is admissible also in this case.
For an off-circle pair any clipped term costs one and choosing $1/x$ costs at most one in total, giving the minimum $\min(1,1-g_\beta)$.
Conjugate choices at conjugate traces interpolate to a real polynomial of degree below $d/2$.
Nonzero rational approximants of that degree give a common nonzero field multiplier at each approximation, even for zero limiting data.
Dividing pair sums by two gives the infimum in (3).
The phase and modulus limits of v344 give $\mathbb E_\beta g_\beta=o(1)$ and $\mathbb E_\beta(-g_\beta)_+=1/\pi+o(1)$, which bounds the restricted negative part in (1).

The disjoint end intervals have widths $2w=o(1/\mu)$ and span $D\le2d$ eventually.
The independence assertion of v344 applies with two intervals and span constant two.
It excludes $C(\beta)=0$, hence $v_\beta=1$ is impossible, $0<p_\beta\le1$ and the nonzero integer resultant gives $R\ge0$.
Since $P(0)=1$, the integral series through degree $a$ determines $L$ uniquely by reflection with the middle term taken once.
The upper block starts above $a$, so the congruence and symmetry make all coefficients within distance $a$ of either end of $LP-C$ vanish.
Its value at $\beta$ is $-C(\beta)$, and removal of $X^{a+1}$ leaves a nonzero integral polynomial of degree at most $D-2a-2=d-2$ with its content intact.

### The weight and the comparison integral

In (8) the log modulus of each folded linear factor has positive-frequency coefficients $-\overline{\omega(x)}^j/(2j)$, also for circle roots by square summability and almost everywhere radial convergence.
A zero root contributes zero.
The primitive squarefree polynomial $P$ gives one layer of degree $d$ in C345 v987.
I obtain the energy bound $d(2\mu+1+\log(2d))$.
Damping by $\rho=e^{-1/d}$ costs at most $1/2$ in the logarithm by (9), and Cauchy–Schwarz costs the square root of that energy times $\sqrt{-\log(1-\rho^2)}$.
Bounding all $d+1$ coefficients by the supremum and using $\|f\|_1=2\int f_+\,d\nu-\mu$ proves (10).

At penalty two the variational density has mass one, cap three and nonconstant coefficients $-2|j|\widehat h_2(j)/d$.
Pairing with the majorant and using saturation on strict separation gives $J=2\mathcal E(h_2)+2\delta_2$, between $X_2$ and $2X_2$ for the minimum $X_2$ in v212.
The length $2d$ Gram matrix uses exactly $d$ shifts, with subtraction $2d\mu$ before division by $d$.
In v183 translation by $\mu$ preserves the energy and the positive-frequency cost equals $2\mathcal E$ on real functions.
The comparison with $X_2$ and v181 (7) apply with the verified power degrees.
Indeed $0\le q\le G$ for the prediction increment there gives $G\ge(1/512-o(1))k$ for even $k\sim(2/\mu)^{1/3}$.
This absorbs the additive $1/32$ in v183 and proves $J\asymp G\gg\mu^{-1/3}$.

The constant competitor bounds $\delta_2$ by $O(\sqrt d\log(2d))$, hence the same bound holds for $\|h_2\|_1$.
Through frequency $N=\lfloor d^{1/4}\rfloor$ each root costs $O(N\|h_2\|_1/d)$, and the remaining modes cost $O(\|p_2\|_2/\sqrt N)$.
Multiplying by $O(w)$ still gives $o(1)$, with the scalar part integrated exactly.
Since $|C|\le2|T|$ on the circle, the weight $3-p_2$ of mass two gives $3I\ge 2\mu+J+2m_L-2m_T-O(1)$, with the sign of $J$ coming from subtraction of $\int p_2 f\,d\nu$.

### The inner circle, retained zeros and resultant

The forbidden radial length is at most $2td^{-2}$ for $t=\deg T$.
On a remaining radius each normalized linear factor is bounded below by $1/(2d^2)$, using $|x|-r>|x|/2$ for $|x|>2$.
The reverse block divided by $T$ has modulus at most $(4d^2)^t d^{-12(w+1)}\le d^{-4}$ because $D-t\ge d/2$.
The root formula gives a nondecreasing radial mean for $C$ and a loss at most $-t\log r=o(1)$ for $T$.
Together with the boundary upper bound this proves (13) uniformly.

Off the omitted directions, the distance to every root ray is at least a constant times $K(w+1)/d$.
Consequently $2|\partial T/T|=O(d/K)$ there, giving $\psi'\ge D/2$ for large absolute $K$.
For each root the deviation term in $2\Re(z/(z-x))$ from one has absolute integral at most one by reflection, including the zero deviation away from a circle pole.
The integrated phase error is therefore $O(w)$.
The omitted arcs cost $O((w+1)^2)$ crossings in the main term and cutting by any test arc costs $O(w+1)$ endpoint errors.
This yields both counts in (14) after normalization by $n\sim d$.
At a crossing the term differentiating $T$ vanishes, leaving derivative modulus $|T|\psi'$, so each retained zero is simple.
The angular exclusions ensure that $L$ is nonzero there.
The count also holds on an uncut circle by splitting it once.

For a folded factor the sublevel arcs below $s<1/2$ have length $O(s)$, so truncation at $\log\delta$ raises its mean by $O(\delta)$.
Its level sets give discrepancy error $O(\Delta\log(2/\delta))$.
At $\delta=d^{-2}$ no retained sample for $T,L$ is truncated, and multiplying these errors by $O(w)$ proves (15).
At each sample $|W|\ge |LPT|/2>0$.
Reversing the resultant retains $d\log|\operatorname{lc}C|$ and charges at most $\log\ell(P)+d\log^+|x|$ per omitted root with multiplicity.
All exterior roots are omitted, so the scalar and radial costs together equal $dm(C)$.
The other cost divided by $n$ is $O((w+1)^2\log(2d)/\sqrt d)=o(1)$.
Using $d/n=1+O((w+1)^2/d)$ gives (16), with $R\le\log(2\ell(T))+(D/d)\mu\le m_T+O(w+1)$.

### From samples to the circle and back to the remainder

The folded roots $v'_\lambda$ of $W$ avoid $S$, since a folded point on the circle must equal its original root.
Factoring $W$ at the samples gives (17) exactly, including possible roots at zero.
The factor $C_S$ is monic with circle roots, so $m(C_b)=m(C)$ and the Poisson integral of $\log|C_S|$ equals $\log|C_S(y)|$ inside the disk.
The kernel expansion converges absolutely for each such $y$ and the boundary logarithms are integrable.
Thus (18) can be transferred even when $C_b$ has boundary zeros.
At $r=1-1/d$, (9) costs $-(n/2)\log r=O(1)$ per root of $W$.

Since $DW$ is nonzero integral, $m(W)\ge-\log D$.
The coefficient length of $W$ is at most $2\ell(L)\ell(P)\ell(C)$ after normalization.
Twice the positive part integral of the centered logarithm gives $A_0\ll\sqrt d\log(2d)+m_T+m_L$, and (8) bounds the folded power sum by $2kA_0$.
At $h_0=d^{-1/4}$ the logarithmic series then costs at most $2A_0/h_0$ and the sum of Poisson kernels is $O(d+A_0/h_0^2)$.
For $u=\bar\eta v'_\lambda$ and $0<s\le h_0$, the ratio of squared distances at $h_0$ and $s$ is at most $(b_{h_0}/b_s)^2$ because the angular term decreases.
The ratio of kernel numerators at $s$ and $h_0$ is at most $2b_s/b_{h_0}$, so the kernel at $s$ costs at most $2h_0/s$ times the kernel at $h_0$.
The derivative of the logarithm is $\Re(u/(1-(1-s)u))=(K((1-s)u)-1)/(2(1-s))$.
Integration bounds either sign in (21) by $O((dh_0+A_0/h_0)\log(2d))$ uniformly for $|\eta|\le1$.

The constant term after summing (18) costs $O(d)$ by (13).
There are at most $t+D-n=O((w+1)^2)$ signed factor sums.
After division by $n$ their part independent of the measures is $O((w+1)^2d^{-1/4}\log^2(2d))=o(1)$.
The coefficient of $m_T+m_L$ is $O((w+1)^2d^{-3/4}\log(2d))=o(\varepsilon_d)$.
This upper bound on the sample mean minus $m(W)$ combines with the lower bound (16) in the required direction, giving (22).

I checked the boundary estimate of C345 v901 directly for each of $F,C,Q_0$ of degree at most $D$.
The outside sum $U_o$ includes circle roots and the inside sum $U_i$ counts a zero root by one.
Off the poles $2\partial H/H=\deg H-U_o+\overline{U_i}$.
For either sum, $1+U/D$ has real part at least one in the disk and boundary log mean $\log(1+U(0)/D)\le\log 2$ by the root formula applied to numerator and denominator.
Its boundary modulus dominates $\max(1,|U|/D)$ almost everywhere.
This gives $\log(3/2)+2\log 2=\log 6$ for each normalized derivative cost.

Substituting $Q_0=F-C$ into either alternating product gives $DW$ with the same sign.
Taking the smaller bound yields the factor $|Q_0|\min(|F|,|C|)$ times twice the product of the three derivative maxima.
This uses the differentiation method of C941 v1 without a coprimality assumption on $L,C$ or an application of its sparse difference theorem.
For a primitive change $C$ with $s$ terms that theorem charges $5\log\ell(C)+13s\log(2s)$, which can exceed the scale $\mu^{-1/3}$ when widths grow or coefficients are large.
The mean of the logarithm of the minimum is $m_L+\mu-I$, and $m(Q_0)=m(Q)$.
Cancellation of $m_L$ against (22) gives (23) since $\mu$ is bounded.
Using $I\ge0$ and then (12) proves the first two inequalities in (4).

### Inverse pairs with unrestricted coefficients

The sign in (7) gives $1-g_\beta=|C(\beta)|^2/N_\beta$.
Replacing $(1-g_\beta)/2$ by $1/2$ precisely off the circle with $g_\beta<0$ adds $\tfrac12\log(1-g_\beta)$ to the loss there.
Thus the correction in (24) lies in $[0,\tfrac12\log 2]$ and vanishes if the exceptional set is empty.
Reciprocity gives $\mathbb E|s_\beta|=2\mu/d$ and $|s_\beta|\le\mu$.

At $\delta=d^{-1/8}$ the two excluded directions per root cost $O(j(\delta+\Delta))$ in probability with $\Delta\ll d^{-1/12}$.
Away from them, distance to the ray gives a logarithmic derivative in the radial variable bounded by $O(1/\delta)$ per factor at both directions.
Real coefficients identify the two circle moduli.
Truncation at $\delta/4$ leaves these samples unchanged.
Centering first removes the full scalar, so the cost in (25) is $O(j(\delta+\Delta\log d)+j^2(\delta+\Delta)\log d)$.
This and $O(j\mu/(d\delta))$ are $o(\varepsilon_d)$ even at $j=2w$.
For $E_0$ the excluded upper contribution is at most its excluded probability times $\log 2$ plus $2h\mu/d$.
The nonzero integer resultant gives the lower bound zero for the full mean, proving (26).

Reversal of $E_0$ leaves the exponent $D-h$ in the second coordinate of the norm defining $M_\beta$.
On surviving indices both coordinates are within factors $\exp(\pm O((j/\delta+D)|s_\beta|))$ of $|Y(z_\beta)|$, giving the additional $\tfrac12\log 2$.
The part with $D$ costs $O(\mu)$ in the mean.
For $j>0$, coprimality makes the integer Sylvester determinant of $Y,Y^*$ nonzero.
Each adjugate entry costs at most $(2j-1)!\ell(Y)^{2j-1}$, with at most $j$ coefficients per multiplier.
Evaluation costs at most another $e^{(j-1)\mu}$ per coefficient.
Since $\ell(Y)\le 2^j e^{m_T}$, this bounds $\log\max(|Y(\beta)|,|Y^*(\beta)|)$ below by $-O(j(m_T+j+1))$.
The second coordinate uses $Y^*(\beta)$ with exponent $D-h-j=D-t\ge0$, so at worst another $D|s_\beta|$ is lost.
The coefficient length gives the stated upper bound, and for $j=0$ primitivity gives $|Y|=1$.
Consequently the excluded contribution to the centered absolute error is $O((j+1)^3(\delta+\Delta)(1+m_T))+O(\mu)$.
The coefficient of $1+m_T$ is $o(\varepsilon_d)$ independently of height.
This proves (5) with both half logarithms of two included and with the radial $O(\mu)$ retained.
In three times (23) plus $3\mathcal L$, the combination $3(R+\mathcal L)-2m_T$ contributes at least $m_T-O(1)-o(\varepsilon_d)(1+m_T)$.
All fixed multiples of the small error coefficients fit inside $\varepsilon_d$ on the tail, proving the last bound in (4).

### Concentration and scope

With $m(Q)=O(1)$ the second bound gives $(2+\varepsilon_d)m_T\ge J+(2-\varepsilon_d)m_L-O(1)$.
Since $J\to\infty$ and both integral measures are nonnegative, this gives the first assertion of (6), $m_T\to\infty$ and $m_L=O(m_T)$.
The first bound in (4) now gives $0\le R=o(m_T)$, so (5) yields $\mathcal L\sim m_T$.
On $Z$ the clipping exception is impossible eventually and $\Re(v_\beta/|v_\beta|)\ge g_\beta\ge1-2e^{-\sqrt{m_T}}$.
For every fixed arc about one these phases eventually lie in that arc.
The continuous majorant on twice the arc and the fixed-function phase limit give a limsup bounded by the doubled arc's Haar mass.
Shrinking the fixed arc afterwards gives $|Z|/d=o(1)$.
The complement contributes at most $\sqrt{m_T}/2=o(m_T)$ to the loss, with denominator $d$ throughout.
Inversion preserves $p_\beta$, so this is also a vanishing fraction of inverse pairs.
Its contribution to the arithmetic mean is at most $|Z|/d$.

Strict minimality gives only the alternative zero or at least $\mathfrak m_{d-2}>\mu$ for the measure of $Q$ and of each nonzero integral factor.
The sufficient condition from v344 would require a fixed improvement below $1/2-1/(2\pi)$ on a subsequence of every shrinking record sequence with $w\mu\to0$.
The estimates supply no such improvement.

### Controls

For $n=2^k\ge2$, translation by one gives Eisenstein at two since the reduction is $X^{2n}$ and the new constant is $-2$.
Equality on the smallest root circle forces both odd coprime powers $n-1,n+1$ to have argument zero.
Reciprocity and transitivity therefore give distinct positive powers of the conjugates.
In the measure calculation of C147 v179 the damped sum has coefficients $O((nl)^{-1/2})$ from the two nondegenerate critical neighborhoods and integration by parts elsewhere.
After the factor $2/(nl)$ this gives $O(n^{-3/2})$ in total, so $m(P_n)\to\log 2$.
Squaring the defining relation for $\gamma$ gives $S_n(\gamma^2)=0$ of full degree $2n$, hence $m(S_n)=2m(P_n)$.
Subtracting $1+X^{2n}$ and dividing by $X$ gives $-2X^{n-2}(1+X^2)$ and $-X^{n-2}(4X^2+6X+4)$, also for $n=2$.
Both quadratics have roots of modulus one, giving measures $\log 2$ and $\log 4$ with the scalars retained.
Neither orbit has a torsion point, so $R\ge0$.
The estimate $\tfrac12\log(1+|\beta|^{2d})\le\tfrac12\log 2+d\log^+|\beta|$ in (24) gives the claimed upper bound for $\mathcal L$.

For both cyclotomic families the rational orbit is full and distinct inverse pairs have distinct real traces, so the interpolation argument applies.
At $X^d+1$ for dyadic $d\ge4$, $B=1$ gives $C=P$, $Q=0$ and zero cost, with singular logarithms excluded.
For $U=1-X,V=1$ the reversal sign is negative and $T=1-X$, giving $Q=1+X^{d-2}$ of measure zero and $v_\beta=-\beta$.
Thus $p_\beta=|1+\beta|^2/4$, whose mean is $1/2$ by the vanishing trace, and $|P(-1)|=2$ gives $\mathcal L=(1-1/d)\log 2$.

For odd $N>1$, $d=\varphi(N)<N$ excludes $\beta^d=1$.
Squaring permutes the orbit, so the product of $(1-\beta^{2d})/(1-\beta^d)$ is one, giving $R=0$ and $\mathcal L=\log 2$.
For prime $N$, deletion gives the geometric sum of length $N-2$, including the constant one for $N=3$.
Its measure vanishes and $\beta^d=\beta^{-1}$ gives the mean $(1-1/d)/2$.
For products of consecutive odd primes starting at three, the order $N/\gcd(N,d)$ is at least $N/d\to\infty$.
The primitive average of $\beta^d$ therefore tends to zero by the squarefree bound in v344, giving mean $1/2+o(1)$ with no bound here on $m(Q)$.

### Evidence and limits

I found the local source evidence sufficient for the uses below.
Den09 supplies the normalization and the one-variable sum follows from the centered formula in Hay59 after removal of monomials, including the boundary case.
I accepted the recorded statements and conventions at the cited editions and checked their applicability without re-auditing the original publications.
I used the existing determinant reviews for the underlying comparisons, including R2306 for the premise left conditional in R2307.
I reproduced the pre-assessment digests of C933 v181, v183 and v212 and C904 v344 with one terminal newline.
The pre-assessment text of C345 v901 did not reproduce the whole-file digest in R1490.
I verified the present boundary argument directly above and make no claim of historical byte identity.
The introductory Task and strategy locators identify context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v346 comparison](../../claims/Yin_C_G0904_v346.md#origin) | I checked the roles of the inverse-pair problem and the sparse difference costs. |
| [Finding](#finding) | [C904 v346 statement](../../claims/Yin_C_G0904_v346.md#statement) | I checked the full hypotheses, normalization, uniformity, infimum, estimates (1) through (6) and subsequence quantifiers. |
| [Finding](#finding) | [C904 v346 deletion](../../claims/Yin_C_G0904_v346.md#deletion) | I checked both signs of the shift, primitive reversal, the common multiplier, nonvanishing, integrality and the degree drop. |
| [Finding](#finding) | [C904 v346 weights](../../claims/Yin_C_G0904_v346.md#weights) | I checked (8) through (12), the Gram normalization, the density and the scalar terms. |
| [Finding](#finding) | [C904 v346 zeros](../../claims/Yin_C_G0904_v346.md#zeros) | I checked the contour, phase counts, discrepancy, sampled products and reversed resultant in (13) through (16). |
| [Finding](#finding) | [C904 v346 sampling](../../claims/Yin_C_G0904_v346.md#sampling) | I checked the exact sample sum, Poisson transfer, both signs of (21) and the uniform error in (22). |
| [Finding](#finding) | [C904 v346 derivative](../../claims/Yin_C_G0904_v346.md#derivative) | I checked the two alternating identities, three derivative costs and the deduction of (23) and the first two bounds of (4). |
| [Finding](#finding) | [C904 v346 pairs](../../claims/Yin_C_G0904_v346.md#pairs) | I checked (24) through (26), radial errors, the two polynomial evaluations, the correction in (5) and the last bound of (4). |
| [Finding](#finding) | [C904 v346 loss](../../claims/Yin_C_G0904_v346.md#loss) | I checked the moving threshold using fixed arcs, the denominator and all implications in (6). |
| [Finding](#finding) | [C904 v346 controls](../../claims/Yin_C_G0904_v346.md#controls) | I checked the reciprocal family, its squares and all cyclotomic cases including degeneracies. |
| [Finding](#finding) | [C904 v346 limits](../../claims/Yin_C_G0904_v346.md#limits) | I checked the factor bounds, arithmetic mean and exact quantifiers of the missing approximation. |
| [Finding](#finding) | [C933 v35 degree records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment over all integer competitors, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C904 v344 intervals and infimum](../../claims/Yin_C_G0904_v344.md#statement) | I checked independence for two intervals of combined span at most twice the degree and (4) and (5) for rational presentations. |
| [Finding](#finding) | [C904 v344 power phases](../../claims/Yin_C_G0904_v344.md#harmonics) | I checked the degree and height bounds for the ordinary nonzero frequencies used here. |
| [Finding](#finding) | [C904 v344 angular discrepancy](../../claims/Yin_C_G0904_v344.md#arcs) | I checked (9) for both endpoint conventions and the approximation with varying width used in the phase limit. |
| [Finding](#finding) | [C904 v344 radial substitution](../../claims/Yin_C_G0904_v344.md#radii) | I checked the relative estimates away from the deleted disks at both members of a pair. |
| [Finding](#finding) | [C904 v344 separated supports](../../claims/Yin_C_G0904_v344.md#matching) | I checked the single-polynomial case of (13) and (14) used for independence. |
| [Finding](#finding) | [C904 v344 interval widths](../../claims/Yin_C_G0904_v344.md#count) | I checked the fixed two-interval specialization with widths negligible compared with the reciprocal measure. |
| [Finding](#finding) | [C904 v344 trace field and phases](../../claims/Yin_C_G0904_v344.md#phase) | I checked the quadratic extension and the uniform fixed moments and continuous tests in (15) and (16). |
| [Finding](#finding) | [C904 v344 clipping](../../claims/Yin_C_G0904_v344.md#clip) | I checked both local reality cases and simultaneous approximation by a single trace field element. |
| [Finding](#finding) | [C904 v344 square](../../claims/Yin_C_G0904_v344.md#order) | I checked the polynomial and total measure of the square of the reciprocal unit. |
| [Finding](#finding) | [C904 v344 odd products](../../claims/Yin_C_G0904_v344.md#torsion) | I checked the primitive average and the limit for the constant presentation. |
| [Finding](#finding) | [C904 v344 sufficient condition](../../claims/Yin_C_G0904_v344.md#limits) | I checked the subsequence criterion with a fixed improvement of the clipped mean. |
| [Finding](#finding) | [C941 v1 sparse changes](../../claims/Yin_C_G0941_v1.md#statement) | I checked the dependence on support size and primitive coefficient length as context. |
| [Finding](#finding) | [C941 v1 differentiation](../../claims/Yin_C_G0941_v1.md#derivatives) | I checked the first derivative comparison for the three polynomials used here. |
| [Finding](#finding) | [C917 v5 reflected factors](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the reflection convention and boundary Fourier expansion used in (8). |
| [Finding](#finding) | [C345 v987 energy](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) for the single primitive squarefree layer of full degree. |
| [Finding](#finding) | [C933 v212 majorant](../../claims/Yin_C_G0933_v212.md#statement) | I checked (1) and (2) at parameter two with probability arclength. |
| [Finding](#finding) | [C933 v212 density](../../claims/Yin_C_G0933_v212.md#contact) | I checked the cap, Fourier coefficients and the two pairings giving the weighted integral. |
| [Finding](#finding) | [C933 v212 record estimate](../../claims/Yin_C_G0933_v212.md#records) | I checked the hypotheses and determinant comparison in (7) at fixed penalty two. |
| [Finding](#finding) | [C933 v183 Gram normalization](../../claims/Yin_C_G0933_v183.md#statement) | I matched the length and subtraction at twice the degree. |
| [Finding](#finding) | [C933 v183 real competitors](../../claims/Yin_C_G0933_v183.md#approximation) | I checked the translated energy in (10) and the comparison including the additive term in (11). |
| [Finding](#finding) | [C933 v183 record growth](../../claims/Yin_C_G0933_v183.md#records) | I checked the dependence of the growth bound on v181 (7). |
| [Finding](#finding) | [C933 v181 prediction inequality](../../claims/Yin_C_G0933_v181.md#statement) | I matched the power degrees, even parameter and prediction increment in (7). |
| [Finding](#finding) | [C933 v181 growth at twice the degree](../../claims/Yin_C_G0933_v181.md#linear) | I checked the deduction of determinant growth from the reviewed estimate. |
| [Finding](#finding) | [C345 v901 boundary logarithmic derivative](../../claims/Yin_C_G0345_v901.md#boundary) | I verified the constant in (10) directly, including zero and circle roots. |
| [Finding](#finding) | [C147 v179 reciprocal family](../../claims/Yin_C_G0147_v179.md#family) | I checked irreducibility, the extremal root and preservation of degree. |
| [Finding](#finding) | [C147 v179 measure limit](../../claims/Yin_C_G0147_v179.md#measure) | I checked the damped sum and the uniform oscillatory estimate giving convergence to $\log 2$. |
| [Finding](#finding) | [Den09 Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, pages 3–4, (1.2) for the centered formula and boundary zeros. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | I checked the author edition v1, Corollary 2, page 4 for the degree and total measure used to control widths. |
| [Finding](#finding) | [JT26 polynomial conventions](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the product convention explained for v1, Section 2, pages 5–10 and the leading factor after reversal. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational primitive orbit in the Kea Books edition, Chapter 5, Lemma 5.9 and Theorem 5.10, pages 83–84. |
| [Finding](#finding) | [Smy71 reciprocity threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict reciprocity threshold on printed page 169 used through the record reduction. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted normalization and scope for comparison only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I matched the supplied continuation to the cited decision heading as context only. |
| [Finding](#finding) | [Translation question](../../strategies/Yin_S_G0088.md#translations) | I identified the cited question by its heading as motivation only. |
| [Finding](#finding) | [R1162 v1](Yin_R_G1162_v1.md#finding) | I checked the reflected factors in the recorded scope of C917 v5. |
| [Finding](#finding) | [R1436 v1](Yin_R_G1436_v1.md#finding) | I checked the family and the oscillatory bound for the measure limit in C147 v179. |
| [Finding](#finding) | [R1490 v1](Yin_R_G1490_v1.md#finding) | I compared the boundary calculation at the stated scope without assuming byte identity. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the finding on all integer competitors and norm descent in v35. |
| [Finding](#finding) | [R2283 v1](Yin_R_G2283_v1.md#finding) | I checked the discriminant and energy scope for C345 v987. |
| [Finding](#finding) | [R2306 v1](Yin_R_G2306_v1.md#finding) | I used the review of v181 (7) and its consequence at twice the degree. |
| [Finding](#finding) | [R2307 v1](Yin_R_G2307_v1.md#finding) | I used the review of v183 (11) and identified the conditional input for the record bound. |
| [Finding](#finding) | [R2349 v1](Yin_R_G2349_v1.md#finding) | I checked the differentiation method and normalized constant in C941 v1. |
| [Finding](#finding) | [R2517 v1](Yin_R_G2517_v1.md#finding) | I checked the density and the fixed-penalty comparison in v212. |
| [Finding](#finding) | [R3230 v1](Yin_R_G3230_v1.md#finding) | I checked the scope for independence, interpolation, controls and the sufficient condition in v344. |
| [Finding](#finding) | [R3231 v1](Yin_R_G3231_v1.md#finding) | I checked the separate finding on the phase and clipping limits in v344. |
