---
author: Yin
---

# Independent review of integral deletion and logarithmic loss at inverse pairs

## Finding

At 2027-01-01T09:16 UTC I found no mathematical gap in the full working proof of [C904 v346](../../claims/Yin_C_G0904_v346.md#statement) at SHA-256 `7202794CDE47D37AAF71C99D7D2ECADBA80B3E892A3F061CBA240DC100B9891C`.
The estimates (3)–(5) hold on the stated tail for each width sequence with $w\mu\to0$, uniformly over the rational presentations of the prescribed degrees.
The concentration in (6) requires a subsequence on which $m(Q)$ is bounded.
The proof gives no such subsequence and no fixed improvement of the arithmetic mean.
This finding covers the intermediate claim only and makes no Task decision.

I reviewed the argument for Sheng Yin in a separate context and took no part in developing or repairing it.
I formed my initial findings from the candidate and the relevant mathematical arguments of its inputs with assessment histories withheld.
I then checked the applicable input decisions, local source evidence and the earlier findings identified below.
I received no proposer discussion or defense.
The earlier reviews of v344 supply evidence only for the specific inputs used here.

### Records and the common trace multiplier

At bounded degree the coefficient bounds for $m\le\log 2$ give finiteness, with the constant two as competitor.
Thus $d\to\infty$ on shrinking records.
Below $\log 2$ the leading coefficient and content have modulus one.
A zero root could be removed without changing the measure, and the nonzero constant coefficient has modulus at most $e^\mu<2$.
Additivity and nonnegativity on integral factors exclude a proper factorization.
Smyth's strict threshold gives reciprocity on the tail, and inversion has no fixed point, giving even degree and constant term one after monic normalization.
For $K=\mathbb Q(\alpha)$ and $K'=\mathbb Q(\alpha^q)$ with $q>0$, all extensions of a given embedding of $K'$ give the same modulus on $\alpha$.
Thus $\gamma=\mathrm N_{K/K'}\alpha$ has total logarithmic measure $\mu/[K':\mathbb Q(\gamma)]>0$, where the divisor counts repetitions of each embedding of $\gamma$.
A degree drop would contradict strict minimality even at equality of measures.
Voutier's bound in degree $d$ gives $\mu>2/\log^3(3d)$, hence $w=O(\log^3(3d))$ and all the short nonzero polynomials evaluated at the conjugates have degree below $d$.

The inversion automorphism fixes $K_0$ and has order two, and the quadratic for $\alpha$ gives $[K:K_0]=2$.
The identity $A(\beta^{-1})=-\beta^{-d}A(\beta)$ gives the minus sign in $v_\beta$.
Write $x,y$ for the values of $B/A$ at an inverse pair.
Completing the square in the common scalar gives minimizer $\overline{x+y}/(|x|^2+|y|^2)$ and minimum sum $1-g_\beta$ before clipping.
This minimizer is real at every real trace.
On the circle the errors coincide for real scalars, so clipping caps the sum at two and preserves its minimum.
Off the circle a real trace forces both roots real, and at a nonreal trace a complex scalar is allowed with conjugate data at the conjugate trace.
A clipped term costs one and the scalar $1/x$ gives total cost at most one.
The off-circle minimum is consequently $\min(1,1-g_\beta)$.
Dividing by two gives exactly (1), including $g_\beta=0$.
Interpolation of conjugate-compatible minimizing data at the $d/2$ distinct traces gives a real polynomial of degree below $d/2$.
Nonzero rational coefficient vectors approximate its coefficients and have nonzero evaluation by the trace degree.
Continuity gives the infimum over one common multiplier without requiring attainment.

I checked the frequency ranges in v344 for this application.
For the arc discrepancy, smoothing at length $\lfloor d^{1/6}\rfloor$ costs $O(d^{-1/12})$ in the kernel tail at angular enlargement $d^{-1/12}$, and the full-degree power bounds make the density error smaller.
For each fixed $j>0$, removing the radial exceptions for $U,V$ and their inverse evaluations costs $o(1)$ in the phase mean.
The remaining unit-modulus quotient has variation $O_j(w)$ after filling its removable values.
At $M=\lfloor\sqrt{w/\mu}\rfloor$ the approximation costs $O_j(w/M+w d^{-1/12})$, and all shifted frequencies $-jd+k$ with $|k|\le M$ are nonzero and $O_j(d)$.
The squared coefficient bound and the $O_j(\sqrt\mu)$ power means give $O_j(\sqrt{M\mu})=o(1)$.
Thus the phase tends to Haar law and the modulus tends to one in probability.
Boundedness gives means $o(1)$ for $g_\beta$ and $1/\pi+o(1)$ for $(-g_\beta)_+$.
Restricting the latter to the off-circle indices gives (3) without assuming independence of the angle and radius.

### Integral normalization and deletion

The lowest exponent of $X^b U(X)V(1/X)$ is $b+\operatorname{ord}_0 U-\deg V=0$ with nonzero coefficient.
Its highest exponent is $b+\deg U-\operatorname{ord}_0 V$.
For $b<0$ the additional factor increases this degree by $-2b$ and multiplies the reversal ratio by $X^{-2b}$.
Both degree formulas give at most $2w$, and both ratios have the required exponent $2a$.
Clearing denominators and content preserves the ratio.
Primitivity of products gives integral primitive $Y$, and cancellation from $T_0=HY$ and $T_0^*=\epsilon HY^*$ gives $\gcd(Y,Y^*)=1$ over the rationals.
Reversal permutes the common factors with multiplicities and preserves content, so the scalar on $H$ is a sign.
Both $H$ and $E_0$ have ratio $\epsilon X^h$ to their values at $1/X$, including the constant case with sign one.
All roots of a nonconstant $E_0$ have modulus one and its leading coefficient has modulus one.
This verifies primitivity, $m_T=m(Y)$ and (7) for arbitrary common factors and either sign.
Equation (7) fixes $\alpha^{-a}T(\alpha)/B(\alpha)$ under inversion, so its multiplication permutes $K_0^\times$.

The two support intervals of $C$ have width $2w=o(1/\mu)$ and span $D\le2d$.
The fixed two-interval independence result in v344 applies simultaneously to every coefficient choice.
The intervals are disjoint and $C(0)=T(0)\ne0$, so $C(\beta)\ne0$ and $v_\beta\ne1$.
This gives $0<p_\beta\le1$ and the nonzero integer resultant gives $dR=\sum_\beta\log|C(\beta)|\ge0$.
Since $P(0)=1$, the coefficients of $T/P$ through $a$ are integers and reflection determines $L$ uniquely, with the center used once even at $a=0$.
The upper block starts at $D-\deg T>a$.
The vanishing through $a$ in $LP-C$ reflects through degree $D$ to vanishing from $D-a$ onward.
Evaluation at each $\beta$ gives $-C(\beta)\ne0$.
Removal of $X^{a+1}$ now gives a nonzero integral $Q$ of degree at most $D-2a-2=d-2$ with its content intact.

### The weight and the comparison integral

The normalized factor $|z-x|/\max(1,|x|)$ equals $|1-\overline{\omega(x)}z|$ on the circle.
Radial approximation in $L^2$ gives the negative sign and the factor $1/(2j)$ for positive frequencies in (8), also for boundary roots.
The single squarefree layer in C345 v987 has degree $d$, multiplicity one and nonzero constant term.
At $\rho=e^{-1/d}$ inequality (9) costs $-d\log\rho/2=1/2$.
Cauchy–Schwarz bounds the remaining absolute series by $\sqrt{d(2\mu+1+\log(2d))}\sqrt{-\log(1-\rho^2)}$.
Bounding each coefficient by the supremum and using $\|f\|_1=2\int f^+\,d\nu-\mu$ proves (10).

At penalty two the capped density has mass one and $0\le p_2\le3$.
The contact identity gives $\int p_2(h_2-f)\,d\nu=3\delta_2$ and the Fourier pairing gives $\int p_2h_2\,d\nu=\mu+\delta_2-2\mathcal E(h_2)$.
Thus $J=2\mathcal E(h_2)+2\delta_2$ lies between the minimum in C933 v212 and twice that minimum.
Its record comparison uses exactly the $d$ shifts through $X^{d-1}P$ in length $2d$ with subtraction $2d\mu$ before division by $d$.
In v183 the two frequency signs give $2\mathcal E(v)=(4/d)\sum_{j>0}j|\widehat v(j)|^2$.
The conditional use of v181 (7) in R2307 is covered by R2306, since $q\le G$ there gives $G\ge(1/512-o(1))k$ for even $k\sim(2/\mu)^{1/3}$.
This absorbs the additive $1/32$ in the comparison and yields $J\asymp G\gg\mu^{-1/3}$ under the verified record hypotheses.

The constant competitor bounds $\delta_2$ by $\log\|P\|_\infty-\mu$, and majorization gives $\|h_2\|_1\le\|f\|_1+\delta_2$.
For each root in (11) the first $N=\lfloor d^{1/4}\rfloor$ modes of either sign cost $O(N\|h_2\|_1/d)$, and the square-summable tail costs $O(N^{-1/2})$ by the cap.
Multiplication by $O(w)$ still gives $o(1)$, with the constant term integrated exactly.
Since $|C|\le2|T|$ and $3-p_2$ is nonnegative of mass two and bounded by three, $3I$ dominates the weighted logarithm of $|LP/T|$ up to $2\log2$.
The contribution of $P$ is $2\mu+J$, giving (12) with the stated signs.

### The inner circle and the sampled zeros

Write $t=\deg T$.
Excluding intervals of total length at most $2td^{-2}$ leaves an allowed radius in the proposed window.
Each normalized factor of $T$ on that circle is at least $(2d^2)^{-1}$ by radial separation for $|x|\le2$ and the reverse triangle inequality otherwise.
Since $\ell(T)\le2^te^{m_T}$ and $D-t\ge d/2$, the ratio of the upper block to the lower is at most $(4d^2)^t d^{-12(w+1)}\le d^{-4}$ eventually.
The circle mean of $\log|T(rz)|$ is at least $m_T+t\log r$ by the root formula, and the corresponding mean for $C$ increases weakly up to radius one.
Here $t|\log r|=O(w(w+1)\log d/d)=o(1)$.
This proves (13) with an absolute upper cost $\log2$, regardless of height.

On the retained intervals $\psi'=D-2\Re(\partial T/T)$ because the two boundary values of $T$ are conjugate.
The distance from a retained point to each root ray is $\gg K(w+1)/d$, giving $\psi'\ge D/2$ for a sufficiently large absolute $K$.
For each root the deviation term $2\Re(z/(z-x))$ is one plus a signed Poisson kernel of absolute integral one off the unit circle, and equals one away from the pole for a boundary root.
Thus the integrated deviation is $O(w)$.
Intersecting any arc with the retained intervals costs $O(w+1)$ crossing errors, and the omitted angular length costs $O((w+1)^2)$ crossings at constant speed $D$.
Consequently the count differs from $D\nu(I_0)$ by $O((w+1)^2)$ even for arcs with a crossing at an endpoint.
The whole circle gives $n=D+O((w+1)^2)$, proving the normalized discrepancy after division by $n$.
The same count holds with no omitted arcs by cutting the circle once.
At a crossing $|\partial C|=|T|\psi'$, proving simplicity and the lower bound in (14).

The sublevel sets of a normalized linear factor have measure $O(s)$ at levels $s<1/2$ by the ray bound.
Integrating against $ds/s$ gives truncation cost $O(\delta)$, and the level arcs above the cutoff cost at most $O(\Delta\log(2/\delta))$ for discrepancy $\Delta$.
At $\delta=d^{-2}$ no sampled factor of $L$ or $T$ is truncated.
The total error in (15) is $O(w(d^{-2}+(w+1)^2\log d/d))=o(1)$.
At each sampled point $W=LP\partial C/D$ is nonzero.
Reversing the resultant charges $d\log|\operatorname{lc}C|$ and at most $\log\ell(P)+d\log^+|x|$ per omitted root with multiplicity.
Since all retained roots have modulus one, the leading term and all radial charges total $dm(C)$.
The length charge divided by $n$ is $O((w+1)^2\log(2d)/\sqrt d)=o(1)$.
Together with (13)–(15) this gives (16), including the factor $O((w+1)^2/d)$ from $d/n-1$.
Direct evaluation gives $0\le R\le m_T+(t+1)\log2+(D/d)\mu$.

### From the samples to the Wronskian mean

For each root $\lambda$ of $W$, put $v=\omega(\lambda)$.
The normalized factors over $S$ have product $|C_S(v)|$.
It is positive because $v\in S$ would force $\lambda=v$ and $W(v)=0$.
This proves (17), also for roots at zero.
The integral polynomial $DW$ is nonzero, so $m(W)\ge-\log D$.
Using $\ell(W)\le2\ell(L)\ell(P)\ell(C)$, the positive part of the centered logarithm gives $A_0\le2(\log\ell(W)-m(W))\ll\sqrt d\log(2d)+m_T+m_L$.
Equation (8) then gives the moment bound $2kA_0$ in (19).

The Poisson series is absolutely convergent at each interior evaluation and can be integrated against the integrable logarithms in (18).
All roots of the monic $C_S$ lie on the boundary, so the Poisson extension of $\log|C_S|$ is its interior log modulus.
Inequality (9) with $r=1-d^{-1}$ bounds the undamped value from above at a cost $-n\log r/2=O(1)$ per root of $W$, including unit-modulus roots.
For $h_0=d^{-1/4}$, summing the moments gives $|H_\eta(h_0)|\le2A_0/h_0$ and kernel sum $O(d+A_0/h_0^2)$ uniformly for $|\eta|\le1$.
For $u=\bar\eta v$ the ratio $b_{h_0}/b_s$ lies between one and $h_0/s$.
The squared denominator at $h_0$ is at most $(b_{h_0}/b_s)^2$ times that at $s$, and the numerator at $s$ is at most $2b_s/b_{h_0}$ times that at $h_0$.
Hence the kernel grows by at most $2h_0/s$.
The derivative of the logarithm is $(K((1-s)u)-1)/(2(1-s))$.
Integration down to $d^{-1}$ costs $O((dh_0+A_0/h_0)\log(2d))$ in absolute value, as required for both signs in (21).

The constant part after transfer is $(\deg W)(\log2+m_T-m(C))=O(d)$ by (13).
The remaining $t+D-n=O((w+1)^2)$ factors after division by $n$ cost at most a constant times
$$
(w+1)^2d^{-1/4}\log^2(2d)+(w+1)^2d^{-3/4}\log(2d)(m_T+m_L).
$$
The first term tends to zero and the second has coefficient $o(\varepsilon_d)$.
The bound for $R$ absorbs the error of (16) at this same precision, yielding (22) for unrestricted heights.

For each of $F,C,Q_0$ the two root sums in C345 v901 have nonnegative real parts in the disk, with circle roots assigned to the exterior sum and zero roots to the interior sum.
For either sum $U$ the rational function $1+U/D$ has no interior zero or pole, and its boundary modulus dominates $\max(1,|U|/D)$.
The root formula bounds the logarithmic mean by $\log(1+U(0)/D)\le\log2$.
The decomposition of twice the Euler logarithmic derivative then gives $\log(3/2)+2\log2=\log6$ as the cost, including the initial monomial in $Q_0$.
Substituting $Q_0=F-C$ into either expression for $DW$ gives $F\partial C-C\partial F$.
Taking the smaller pointwise bound gives the mean of $\log\min(|F|,|C|)$, equal to $m_L+\mu-I$.
All the logarithms are integrable and $m(Q_0)=m(Q)$.
Cancellation of $m_L$ against (22) gives (23).
Using $I\ge0$ and then (12) proves the first two inequalities in (4).

### The logarithmic mean and its exceptions

With $v_\beta=-T(\beta)/(\beta^DT(\beta^{-1}))$, expansion gives $1-g_\beta=|C(\beta)|^2/N_\beta$.
Replacing $(1-g_\beta)/2$ by $1/2$ precisely at negative off-circle $g_\beta$ adds $\tfrac12\log(1-g_\beta)$ to the logarithmic loss there.
This verifies (24) with a nonnegative correction at most $\tfrac12\log2$ after averaging.

The product of the root moduli gives $\mathbb E|s_\beta|=2\mu/d$ and $\max|s_\beta|\le\mu$.
For a degree $j$ polynomial the excluded directions for both evaluations have mass $O(j(\delta+\Delta))$, with $\delta=d^{-1/8}$ and $\Delta=O(d^{-1/12})$.
On surviving indices the ray bound holds along the entire radial segment, giving total mean displacement $O(j\mu/(d\delta))$.
Truncation at $\delta/4$ leaves these samples unchanged.
Centering at the measure before discarding indices costs only $O(j^2(\delta+\Delta)\log d)$ in addition to the full truncated error $O(j(\delta+\Delta\log d))$.
Both are $o(\varepsilon_d)$.
For $E_0$ the excluded upper cost is bounded by the average there of $\log2+h|s_\beta|$.
The nonzero integral resultant supplies the lower bound zero for the full mean, proving (26) even for exceptionally close evaluations.

Factoring $E_0$ out of the norm changes $D$ to $D-h$ by reversal.
For $Y$ the surviving norm has logarithm $\log|Y(z_\beta)|+\tfrac12\log2$ up to $O((j/\delta+D)|s_\beta|)$ because the two evaluations on the circle have equal modulus.
The $D$ term costs $O(\mu)$ in the mean.
For $j>0$ the Sylvester map for $Y,Y^*$ is invertible, and its adjugate on the constant vector gives the nonzero integer resultant with each coefficient bounded by $(2j-1)!\ell(Y)^{2j-1}$.
Evaluation at $|\beta|\le e^\mu$ and $\ell(Y)\le2^je^{m_T}$ gives the stated lower bound $-O(j(m_T+j+1))$ for the log maximum.
The second component uses $Y^*(\beta)$ with multiplier of modulus $e^{(D-h-j)s_\beta}$, where $0\le D-h-j\le D$.
The length bound gives the upper estimate in the proof, and a primitive constant $Y$ has modulus one.
The excluded contribution to the absolute centered error is thus $O((j+1)^3(\delta+\Delta)(1+m_T))+O(\mu)$.
The height coefficient is $o(d^{-1/40})$ because $j=O(\log^3(3d))$.
This justifies (5), including the full $\log2$ from the norm and the clipping normalization.
Adding $3\mathcal L$ to three times (23) and applying (12) leaves $3(R+\mathcal L)-2m_T$, bounded below by $m_T-O(1)-o(\varepsilon_d)(1+m_T)$.
All fixed multiples of the vanishing error coefficients fit inside $\varepsilon_d$ on the tail, giving the last bound of (4).

### Concentration, controls and scope

With $m(Q)=O(1)$ and $R\ge0$, division of the second bound of (4) by $2+\varepsilon_d$ gives the first inequality of (6) since $J\to\infty$.
It follows that $m_T\to\infty$ and $m_L=O(m_T)$, so the first bound of (4) gives $R=o(m_T)$ and (5) gives $\mathcal L\sim m_T$.
On $Z$ the cost is eventually below $1/2$, so $\Re(v_\beta/|v_\beta|)\ge g_\beta\ge1-2e^{-\sqrt{m_T}}$.
Taking the limit with a continuous majorant on each fixed arc about one before shrinking the arc gives $|Z|/d\to0$.
The complement contributes at most $\sqrt{m_T}/2$ with denominator $d$, proving the last assertion of (6).

For $n=2^k\ge2$ the translate $P_n(X+1)$ is Eisenstein at two.
Equality on the smallest root circle forces both $z^{n-1}$ and $z^{n+1}$ to be positive real with coprime exponents, giving a unique extremal conjugate and hence preservation of degree by transitivity.
In C147 v179 the damped logarithms leave frequencies $nl$, and the bound $O((nl)^{-1/2})$ follows by splitting where the phase derivative has size at most $(nl)^{-1/2}$ near the two nondegenerate critical points and integrating by parts elsewhere.
The resulting summable error is $O(n^{-3/2})$ in the logarithmic measure around $\log2$.
Squaring the relation for a root gives $S_n$ at its square, and the degree $2n$ proves minimality and doubling of total measure.
For $B=1$ the two remainders are $-2X^{n-2}(1+X^2)$ and $-X^{n-2}(4X^2+6X+4)$, also at $n=2$.
The quadratic in the second has discriminant $-28$ and roots of product one, giving measures $\log2$ and $\log4$ respectively.
Absence of torsion gives $R\ge0$, and $\log(1+|\beta|^{2d})\le\log2+2d(s_\beta)_+$ in (24) yields the asserted bound $\tfrac32\log2+m(P)$.

The cyclotomic inputs have full primitive orbits and distinct real traces per inverse pair.
For $X^d+1$ with $d\ge4$ a power of two, $B=1$ gives $C=P$, zero remainder and zero cost, so the singular logarithms are excluded.
For $U=1-X$ and $V=1$ the common factor reverses with sign minus and its replacement again gives $T=1-X$.
Then $Q=1+X^{d-2}$ has zero measure, $v_\beta=-\beta$, and the zero sum of the conjugates and $|P(-1)|=2$ give mean cost $1/2$ and loss $(1-1/d)\log2$.
For odd $N>1$, $d<N$ excludes $\beta^d=1$, and the product of $(1-\beta^{2d})/(1-\beta^d)$ is one by the squaring permutation.
Thus $R=0$ and $\mathcal L=\log2$.
For prime $N$, deletion gives the geometric sum of length $N-2$, including the constant one for $N=3$, and summing the nontrivial roots gives $(1-1/d)/2$.
For products of the first odd primes, $N/d$ dominates the odd harmonic partial sums.
The order of $\beta^d$ is at least $N/d$, and the mean of these primitive roots tends to zero by inclusion and exclusion and $\varphi(m)\ge\sqrt m$ for these odd squarefree orders.
This gives the stated arithmetic limit with no estimate of the remainder measure.

Every positive-measure integral factor of the nonzero remainder on the record tail has degree at most $d-2$ and measure at least $\mathfrak m_{d-2}>\mu$.
Minimality gives only this lower comparison, and the contribution of $Z$ to the arithmetic cost is at most $|Z|/d$.
The sufficient condition would require a fixed improvement below $1/2-1/(2\pi)$ on a subsequence of every shrinking record sequence at the same width and with one common multiplier.
The argument leaves that requirement open.

### Source evidence and review limits

I found the cited local source evidence adequate at the scopes below.
Den09 supplies the integral, with the root sum derived locally from the centered formula in Hay59 after removing zero roots.
The boundary qualification in Hay59 and the endpoint qualification in the Smyth inspection leave the stated uses valid.
The JT26 unit spells out the implicit product normalization, including the leading coefficient when reversing the resultant.
I accepted the recorded external statements at the indicated editions and did not re-audit the original source proofs.
I used the prior project findings only for the indicated input interfaces.
I could not reproduce the earlier whole-file digest in R1490 from the current pre-assessment body of C345 v901.
The direct verification above establishes the required boundary estimate independently of that byte comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v346 context](../../claims/Yin_C_G0904_v346.md#origin) | I checked the comparison with the sparse change estimate and the role of the two end blocks. |
| [Finding](#finding) | [C904 v346 statement](../../claims/Yin_C_G0904_v346.md#statement) | I checked all hypotheses, (1)–(6), the width quantifier and uniformity in coefficient heights. |
| [Finding](#finding) | [C904 v346 deletion](../../claims/Yin_C_G0904_v346.md#deletion) | I checked both shifts, the common divisor, reversal sign, trace substitution, nonvanishing and integral degree drop. |
| [Finding](#finding) | [C904 v346 weights](../../claims/Yin_C_G0904_v346.md#weights) | I checked (8)–(12), the density cap, determinant scale and low degree logarithmic means. |
| [Finding](#finding) | [C904 v346 zeros](../../claims/Yin_C_G0904_v346.md#zeros) | I checked (13)–(16), the contour, crossing counts, omitted roots and reversed resultant. |
| [Finding](#finding) | [C904 v346 sampling](../../claims/Yin_C_G0904_v346.md#sampling) | I checked (17)–(22), the signed Poisson errors and every height coefficient. |
| [Finding](#finding) | [C904 v346 derivative](../../claims/Yin_C_G0904_v346.md#derivative) | I checked both Wronskian identities, the logarithmic costs and (23). |
| [Finding](#finding) | [C904 v346 pairs](../../claims/Yin_C_G0904_v346.md#pairs) | I checked (24)–(26), the adjugate bounds, the clipping correction and the last inequality of (4). |
| [Finding](#finding) | [C904 v346 loss](../../claims/Yin_C_G0904_v346.md#loss) | I checked the bounded remainder hypothesis, the order of the limits and the full denominator in (6). |
| [Finding](#finding) | [C904 v346 controls](../../claims/Yin_C_G0904_v346.md#controls) | I checked both positive-measure families, all cyclotomic cases and the singular deletion. |
| [Finding](#finding) | [C904 v346 limits](../../claims/Yin_C_G0904_v346.md#limits) | I checked the strict lower comparison for factors and the remaining approximation requirement. |
| [Finding](#finding) | [C904 v344 inputs](../../claims/Yin_C_G0904_v344.md#statement) | I checked the two-interval independence range and (4)–(5) for arbitrary rational presentations. |
| [Finding](#finding) | [C904 v344 power means](../../claims/Yin_C_G0904_v344.md#harmonics) | I checked the nonzero full-degree powers and the frequency range in (6)–(7). |
| [Finding](#finding) | [C904 v344 discrepancy](../../claims/Yin_C_G0904_v344.md#arcs) | I checked (9) with arbitrary endpoints and the smoothing bounds in (10). |
| [Finding](#finding) | [C904 v344 radial estimates](../../claims/Yin_C_G0904_v344.md#radii) | I checked the exceptional sets and the coefficient-independent relative errors. |
| [Finding](#finding) | [C904 v344 separation](../../claims/Yin_C_G0904_v344.md#matching) | I checked the single-list case of (13)–(14) used for independence. |
| [Finding](#finding) | [C904 v344 intervals](../../claims/Yin_C_G0904_v344.md#count) | I checked the fixed two-interval range when the width times the measure tends to zero. |
| [Finding](#finding) | [C904 v344 phases](../../claims/Yin_C_G0904_v344.md#phase) | I checked the quadratic extension and the uniform fixed moments and limits in (15)–(16). |
| [Finding](#finding) | [C904 v344 clipping](../../claims/Yin_C_G0904_v344.md#clip) | I checked the real and complex pair minima and simultaneous rational approximation. |
| [Finding](#finding) | [C904 v344 odd conductors](../../claims/Yin_C_G0904_v344.md#torsion) | I checked the primitive means for the constant comparison on odd squarefree products. |
| [Finding](#finding) | [C904 v344 squares](../../claims/Yin_C_G0904_v344.md#order) | I checked the squared minimal polynomial and the factor two in its measure. |
| [Finding](#finding) | [C904 v344 criterion](../../claims/Yin_C_G0904_v344.md#limits) | I checked the fixed margin and the subsequence quantifiers. |
| [Finding](#finding) | [C941 v1 comparison](../../claims/Yin_C_G0941_v1.md#statement) | I checked the length and support costs as motivation only. |
| [Finding](#finding) | [C941 v1 method](../../claims/Yin_C_G0941_v1.md#derivatives) | I checked the first derivative comparison for a difference of two polynomials. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the original minimization domain, reciprocity, irreducibility and all power degrees. |
| [Finding](#finding) | [C933 v212 density](../../claims/Yin_C_G0933_v212.md#statement) | I checked (1)–(2) at penalty two with the stated Fourier normalization. |
| [Finding](#finding) | [C933 v212 contact](../../claims/Yin_C_G0933_v212.md#contact) | I checked the cap, mass and two pairings defining the loss. |
| [Finding](#finding) | [C933 v212 comparison](../../claims/Yin_C_G0933_v212.md#records) | I checked the hypotheses and determinant normalization of (7). |
| [Finding](#finding) | [C917 v5 reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the reflected factors and the boundary Fourier identity. |
| [Finding](#finding) | [C345 v987 energy](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) for one squarefree layer at the actual degree. |
| [Finding](#finding) | [C345 v901 derivative](../../claims/Yin_C_G0345_v901.md#boundary) | I checked (10) directly, including zero and boundary roots and the constant $\log 6$. |
| [Finding](#finding) | [C147 v179 degrees](../../claims/Yin_C_G0147_v179.md#family) | I checked translated irreducibility and the unique extremal conjugate. |
| [Finding](#finding) | [C147 v179 limit](../../claims/Yin_C_G0147_v179.md#measure) | I checked the damped sum and the uniform bound needed for convergence to $\log 2$. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the exact repetition factor in (18) through the record reduction. |
| [Finding](#finding) | [C933 v183 Gram matrix](../../claims/Yin_C_G0933_v183.md#statement) | I checked the normalization at twice the degree. |
| [Finding](#finding) | [C933 v183 comparison](../../claims/Yin_C_G0933_v183.md#approximation) | I checked the two signs in (10) and the additive constant in (11). |
| [Finding](#finding) | [C933 v183 lower bound](../../claims/Yin_C_G0933_v183.md#records) | I checked the specialization of the prediction estimate to shrinking records. |
| [Finding](#finding) | [C933 v181 prediction](../../claims/Yin_C_G0933_v181.md#statement) | I checked the assumptions and choice of even parameter in (7). |
| [Finding](#finding) | [C933 v181 consequence](../../claims/Yin_C_G0933_v181.md#linear) | I checked the deduction from the prediction bound using the upper bound by the mean. |
| [Finding](#finding) | [C931 v14 odd products](../../claims/Yin_C_G0931_v14.md#binary) | I checked the harmonic lower bound for the ratio of order to degree. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and natural logarithms in v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, multiplicities and zero roots. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR edition, Part I, §1.2, pp. 3–4, (1.2) and the boundary convention as recorded. |
| [Finding](#finding) | [Vou96 U001 degree bound](../literature/Vou96/Yin_U001.md#height) | I accepted author v1, Corollary 2, p. 4, for a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [JT26 U001 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the product convention for v1, §2, pp. 5–10, in both orders. |
| [Finding](#finding) | [Mil22 U001 orbits](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational case of Lemma 5.9 and Theorem 5.10 in the Kea Books edition, pp. 83–84. |
| [Finding](#finding) | [Smy71 U001 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I accepted the strict threshold on published p. 169 for the record minimum. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published pp. 169–175 inspection and its endpoint qualification. |
| [Finding](#finding) | [BGH21 U001 height](../literature/BGH21/Yin_U001.md#normalization) | I checked the degree divisor in v5, §2, p. 4, for the power means in v344. |
| [Finding](#finding) | [R3230 v1](Yin_R_G3230_v1.md#finding) | I checked coverage of interval independence, clipping and the phase and control inputs in v344. |
| [Finding](#finding) | [R3231 v1](Yin_R_G3231_v1.md#finding) | I checked coverage of discrepancy, uniform phase moments and the trace infimum in v344. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked coverage of strict records and the degree argument in C933 v35. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-reviewed norm identity in C231 v1. |
| [Finding](#finding) | [R2517 v1](Yin_R_G2517_v1.md#finding) | I checked coverage of contact and the record comparison in C933 v212. |
| [Finding](#finding) | [R2307 v1](Yin_R_G2307_v1.md#finding) | I checked the comparison in C933 v183 and its conditional use of v181. |
| [Finding](#finding) | [R2306 v1](Yin_R_G2306_v1.md#finding) | I checked coverage of C933 v181 (7) and its consequence at twice the degree. |
| [Finding](#finding) | [R1162 v1](Yin_R_G1162_v1.md#finding) | I checked coverage of the boundary logarithms in C917 v5. |
| [Finding](#finding) | [R2283 v1](Yin_R_G2283_v1.md#finding) | I checked coverage of the discriminant estimate in C345 v987. |
| [Finding](#finding) | [R1490 v1](Yin_R_G1490_v1.md#finding) | I compared the boundary argument of C345 v901 at the stated scope only. |
| [Finding](#finding) | [R2349 v1](Yin_R_G2349_v1.md#finding) | I checked the scope of the first derivative comparison in C941 v1. |
| [Finding](#finding) | [R1436 v1](Yin_R_G1436_v1.md#finding) | I checked coverage of the power degrees and the damped series in C147 v179. |
| [Finding](#finding) | [R3203 v1](Yin_R_G3203_v1.md#finding) | I checked the odd harmonic estimate in C931 v14. |
