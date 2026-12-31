---
author: Yin
---

# Independent review of the order three Mahler gap and the rational sum corollary

## Finding

I found no mathematical gap in (1)–(2) of [C1004 v7](../../claims/Yin_C_G1004_v7.md#statement) or in its corollary with $h=6s$.
The bound is uniform over the polynomial degree, coefficients and multiplicities for each fixed equation degree bound.
The proof gives no uniformity as that bound grows and supplies no representation of general reciprocal polynomials by such equations.
This intermediate review gives no Task verdict.

I completed the review at 2026-12-30T23:11 UTC for Sheng Yin, the human record author, as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
The assignment supplied the fixed candidate, research context, prior adoption notices, points to test and notice of an earlier row sum correction.
I formed my initial findings from v7 and the relevant mathematical bodies with assessment histories withheld.
I then checked the applicable decisions, source evidence and earlier findings, including the two recorded computations of the row sum.
I used no development dialogue or author defense.

The entire working file of v7 has SHA-256 `D47FEB309D367B14B23B080708B8AEC7D378E6BE4B52A624866256B1E35DC95C`.
For each supporting C1004 version I hashed the original bytes through the last body line including its terminating LF, excluding the blank separator and assessment history.
The digests identify the files, and the bindings specify the portions used.

| Version | Body bytes | SHA-256 |
| --- | --- | --- |
| v1 | 25267 | `8851D4665C201890E223A2FCE28E6074E4E85D38E2858ECB31DC1CE03E012EAE` |
| v2 | 10232 | `C9605116EEC54712FB7991F23CFF5F46C081AB00FA30EEE515B17D721D6A267E` |
| v4 | 13150 | `E98E05BD7F3CF5868577636B060331210AE6E02438BE77F44F2A1A72E592DEDF` |
| v5 | 10223 | `335DE1318AF9B17C4FDE1FC597FB4B91AD3E12C80221B1B25A9BECDBB7ACB6AD` |
| v6 | 9532 | `7EA85F5F4B83D6E4019173F4A7995230942C451F110A3DB0F389633AE06A6708` |

The v1, v4, v5 and v6 digests match those in R2970, R2971, R2972 and R2975 respectively.
I independently checked the parts of all five arguments used below.

### Reduction and the order two input

Den09, Section 1, gives the total natural logarithm with multiplicities and the leading coefficient.
Reversal forces the constant coefficient to be the leading coefficient times the sign, so every root is nonzero.
A sequence with $m(P)\to0^+$ eventually has both coefficients of modulus one, and a sign change makes the constant one.
The coefficient bound $\binom Nj e^{m(P)}$ in degree $N-j$ excludes bounded degrees even on a subsequence, covering constants as well.
Order zero contradicts the integral domain property, and applying $\theta$ to an order one equation retains its nonzero highest coefficient at order two without raising any coefficient degree.
A sign change restores monicity whenever v1 is invoked.

In either order $q=2,3$, a root $x$ of multiplicity $t\ge q$ gives a unique possible term of order $t-q$ with multiplier $x^q t!/(t-q)!$ times the highest coefficient evaluated at $x$.
There are at most $h$ such points for a nonzero highest coefficient.
Galois conjugacy preserves multiplicity, and inversion preserves these lists by reciprocity.
Gauss's lemma over the integers and the unit end coefficients give integral factors with unit end coefficients and their own reversal signs.
Every removed irreducible has degree at most $h$ and nonnegative measure bounded by the total, so bounded degree finiteness forces each such measure to vanish eventually.
The remaining degree tends to infinity by the same finiteness applied to the unchanged positive measure, even if the removed degree was large.

For the removed product $D$ write $B=Q\theta D/D$ with $\deg B,\deg Q\le h$ and $Q$ the product on its distinct roots.
An operator coefficient $f/Q^i$ in the conjugated power contributes $Q\theta f-i(\theta Q)f+Bf$ and $Qf$ at the next step over $Q^{i+1}$.
Thus clearing by $Q^q$ gives degree at most $(q+1)h$ and preserves the top coefficient multiplied by $Q^q$, including $Q=1$.
I use the new degree and sign in each subsequent reversal.

For v1 the remaining list is squarefree.
With its notation, the reflected discriminant estimate below gives $L\le N^{1/2+o(1)}$ for $M\le\log^2 N$, $M/\log N\to\infty$ and $M\mu=o(\log N)$.
In the Riccati equation the expansion at infinity uses $T=N-T(1/z)$, so only indices through $d$ enter the nonnegative part involving inverse powers.
Combining the two norm bounds gives $(N-2L)\|B+NA\|\le4NL+4L^2$ for the equation coefficients of v1.
Replacing $AT$ by $C/N$ in the linear and square terms costs $O(L^3/N^2)$ and the derivative costs $O(ML/N)$.
This gives (7) of v1 without division by $A$ at zero.

For $b=2d$ the $b+1$ shifts of $z^b A(1/z)^2$ sample coefficients strictly above $b$ through $M$.
Their independence follows from polynomial multiplication, and the largest absolute determinant of a coordinate completion has positive minimum on the normalized coefficient sphere.
The other $b$ columns cost at most $L$ each, giving $N^{-1/2+o(1)}$ for every full integer minor.
Reversing a rational kernel vector through its last nonzero index gives a unit denominator at zero, even for index zero.
The resulting $R=F/J$ agrees through $M-r$ with $r=2b$, so the cleared Riccati residual of degree at most $d+2r$ vanishes.
The shift calculation below with shift $\lfloor M/2\rfloor$ applies since $r+1+\lfloor M/2\rfloor+2\deg J-2\le M-r$ eventually.
It puts $J$ in a fixed finite set with torsion roots, including the constant case.

Inverting the equation sends $Y$ to $N-Y(1/z)$ and preserves the derivative term with positive sign.
Elimination on $T$ leaves a linear relation of degree at most $2d$ whose linear coefficient vanishes at all $N$ distinct poles, so both coefficients vanish.
Thus $S=N-R(1/z)$ solves the original equation.
Neither bounded degree solution equals $T$, and $\|F\|=O_d(L)$ by the initial agreement and finiteness of $J$.
Evaluation at $2$ and $1/2$ then rules out $R=S$.
Subtracting the Riccati equations gives $\theta U/U=R$ for $U=P(T-S)/(R-S)$, and reversal gives $P-U=\varepsilon z^N U(1/z)$.
The order of $U$ at zero is $R(0)=0$, and each finite nonzero divisor point is a pole of $R$.
Rationality pairs these torsion points with their inverses, so the reversed quotient differs by a sign and a power.
In v1 (14) a negative exponent would give a pole at zero and exponent zero would force $P=0$ or $T=R$.
A positive exponent leaves only torsion roots after cancellation, contradicting positive measure.
This verifies exactly the lower order exclusion used twice in v7.

### Reversal and the first coefficient

For v7 let $N,h$ now refer to the reduced degree and coefficient bound.
Conjugation on rational functions by $F\mapsto z^NF(1/z)$ acts on the Euler derivative by $\theta\mapsto N-\theta$ and preserves the order of composition.
The reversed leading coefficient is $-z^h a_3(1/z)\ne0$.
The difference $b_3a-a_3b$ has coefficient degrees at most $2h$ and order at most two.
If it is nonzero infinitely often, the preceding exclusion applies along that subsequence.
Its vanishing gives (3) over $\mathbb C(z)$ before taking limits.

For v1 and v5 I checked the moment calculation on each squarefree layer of reciprocal roots.
Each layer is a complete monic integral root list with nonzero integral discriminant, and inversion preserves total radial cost since the product of moduli is one.
For $u=w_\beta\overline{w_\gamma}$ the squared smoothing excess is $(1-\rho)(1-\rho|u|^2)$.
Before smoothing, opposite sides give the normalized distance exactly and the same side gives squared excess $(1-|w_\beta|^2)(1-|w_\gamma|^2)$.
For a layer of size $n$ the ordered discriminant product therefore bounds the logarithmic loss by $n\log N+n(n-1)|\log\rho|/2+2(n-1)\mu$.
Absolute convergence at $\rho=1-1/N$ gives the weighted sum of squared moments, and Cauchy–Schwarz combines at most two layers for v7.
Smoothing the circle product costs $\mu+N|\log\rho|/2$ and the remaining sum is $O(\sqrt{N\log N}\sqrt{\log N})$.
Restoring exterior powers costs at most $2j\mu e^{jg}$ at index $j$.
The length in v5 satisfies $\log N=o(m)$, $m\le\log^2 N$ and $mg=o(\log N)$ because $g\le\mu\to0$.
Consequently the integer traces have total absolute value at most $N^{1/2+o(1)}$ through $m$ and size $O_h(\sqrt{N\log N})$ through fixed $h$.

The maximum coefficient norm one persists under subsequential convergence and the reversal on bounded degrees is an involution.
Thus both limiting lists are nonzero even if the top order drops.
Through degree $h$ the recurrence for $F_i$ bounds each positive order by a power of $(h+\|T\|_h)/N=o(1)$.
This forces the entire polynomial $a_*(z,0)$ to vanish.
The cross identity (3) survives coefficientwise and implies proportionality by comparing a nonzero coefficient over $\mathbb C(z)$.
The multiplicities of $0$ and $1$ in $X$ for $a_*$ coincide and are positive.
Their sum is at most three, so each is one even in the quadratic limit.
Hence $\|a_1\|$ stays bounded below on this subsequence and eventually meets the threshold of v5, including $h=0$.

### Integer recurrence and the exact solution

In v5 the truncated norm ratio $q=(m+\|T\|_m)/N$ is at most $N^{-1/2+o(1)}$.
After scaling by $N$ the higher orders cost at most $Nq^3/(1-q)$ and the differentiated trace costs at most $m\|T\|_m/N$.
Thus $a_1T+Na_0$ has norm at most $N^{o(1)}$ and $a_1T-Na_0$ has norm at most $N^{1/2+o(1)}$.
Their product divided by $N$ justifies replacing the square in (7), with polynomial term $N(a_1^2a_0+a_2a_0^2)$ of degree at most $e=\max(1,3h)$.
The $e+1$ shifts of the reversed normalized cube use indices $e+1$ through $m$ and admit the same compact completion argument as in v1.
Division by $\|a_1\|^3$ loses at most $N^{1/(4(e+1))}$.
With $e$ further columns the determinant exponent is $(e+1)(-1/2+1/(4(e+1)))+e/2=-1/4$.
Integrality gives dependence over the rationals and the last nonzero column gives agreement through at least $m-2e$, including the zero approximation.

For v2 set $s=2e$, prefix length $m'=m-2e$ and $X=N$.
The trace bound gives $|t_j|\le X$ on that prefix and $m'/\log X\to\infty$.
Matching the denominator with constant one is a consistent rational linear system and cross multiplication gives uniqueness of the function once $m'\ge2s$.
Subtracting the polynomial through degree $s$ and shifting leaves a proper tail with the same reduced denominator of degree $b$.
For $b>0$ a relation among the first $b$ columns of $H_0$ would propagate by recurrence and lower that degree.
The companion action gives $H_j=H_0K^j$, and $j=m'-3s$ uses original indices at most $m'+2b-2s-1\le m'-1$.
Cofactors give $b!X^b$ per entry of $H_0^{-1}H_j$ and $b\,b!X^b$ per absolute row sum since $|\det H_0|\ge1$.

For either shift argument the primitive characteristic polynomial with leading coefficient $a>0$ acts by multiplication modulo $W^j-Y$.
In characteristic zero the determinant is up to sign $a^j\prod_\gamma(Y-\gamma^j)$, retaining coincident powers.
Modulo every prime the primitive polynomial stays nonzero and is coprime to $W^j-Y$ over the field of rational functions in $Y$, even in characteristic dividing $j$.
Thus the determinant is primitive and $a^j$ divides $\det H_0$ by comparison with $\det(YH_0-H_j)$.
The shift dominates the logarithm of the bound on the original entries, forcing $a=1$ and all characteristic root moduli at most $1+o(1)$.
Finiteness in the fixed monic integral coefficient box then forces moduli at most one.
The monic integer polynomials on positive powers of those lists likewise occupy a finite box, so all nonzero roots are torsion.

Removing just the three bytes `b\,` from the current v2 row bound in memory reproduces the R2968 digest `0F7FFF7375BCE69B5FA22FBA61DA4E136AC28027F12794A18FBEBA26D17DAB2F`.
R2968 and R2972 both computed the full row bound above.
Its additional factor contributes at most $(\log s)/j$ to the logarithmic root bound.
The current text agrees with those computations and preserves the conclusion.

The tail polynomials on residue classes modulo the fixed $L_s$ have degree below $s$, with bounded common denominator and coefficients $O_s(X)$ by fixed interpolation.
This includes the zero tail when $b=0$.
Formal integer factor extraction gives $t_j=-\sum_{d\mid j}d f_d$ and $t_{pj}\equiv t_j\bmod p$.
For $J=s+(s+1)L_s$, Sut21 Section 18.4 and Ked07 Theorem 4 at modulus one give asymptotically $m'/(2J\varphi(L_s)\log m')$ primes in each reduced class in $(m'/(2J),m'/J]$.
Their product has logarithm $\gg_s m'$, so every cleared difference of size $O_s(X)$ in the congruence vanishes.
Indices through $J$ include the initial exceptions and at least $s$ tail nodes per class, forcing constant class polynomials.
Unit orbits are indexed by the gcd with $L_s$ by lifting unit ratios at each prime power.
The triangular divisor equations therefore give integral exponents with weighted sum bounded by a fixed multiple of the first $L_s$ trace maximum.
Equality of logarithmic derivatives through the prefix gives agreement of the series through that same degree since their constants are one.

For $L=L_s$ and $E=1-z^L$, the numerator $E\theta U/U$ has degree at most $L$ for either sign of every exponent.
Clearing as in the reduction gives $\deg(E^3\mathcal L U/U)\le h+3L$.
Its coefficients through $m'$ vanish since $\theta$ preserves the prefix and $E,U$ are units at zero.
This proves exact annihilation with fixed $r=3=o(m)$.
The reversed equation has the same rational kernel by (3), and direct inversion gives $z^NU(1/z)=(-1)^{\sum u_b}z^MU$ with $M=N-\sum b u_b=N+o(N)>0$.

### Distinct zeros and the residual

The same $P,U$ meet both size bounds of v6 with one fixed $A$ by v7 (5).
The reduced polynomial has $N\to\infty$ and $0<m(P)\to0$.
I checked the following contradiction in v6 under failure of its distinct zero bound.

The reversal of $H=P/U$ has sign $\eta=\epsilon(-1)^{\sum u_b}$ and exponent $M$.
If $G=\theta(\theta-M)H$ vanishes identically, the Taylor multipliers $j(j-M)$ and reversal give $H=1+\eta z^M$.
Then all surviving roots of $P$ are on the circle, contradicting positive measure.
For $G\ne0$, writing $R=\theta U/U$ gives
$$
W=E^2UG=E^2\big(\theta^2P-(2R+M)\theta P+(R^2-\theta R+MR)P\big).
$$
Both $ER$ and $E^2\theta R=E\theta(ER)-(ER)\theta E$ are integral, with degrees at most $L$ and $2L$.
Thus $W$ is integral, and coefficient bounds from the circle maximum of $P$ cost only a polynomial in $N$ beyond that maximum.
Reversal fixes $\theta(\theta-M)$ under $\theta\mapsto M-\theta$, giving $W(z)=\epsilon z^{N+2L}W(1/z)$ even when its degree drops.

For $a=\operatorname{ord}_0 W=\operatorname{ord}_0 G$ and $n=\deg W-a$, the two integral end coefficients of $W/z^a$ bound the sum of absolute root depths by $2m(W)$.
The nonnegative mean bounds $\|\log|W|\|_1$ by $2\log\|W\|_\infty$.
For the phase measure $\sigma$ of its nonzero roots with repetitions, the factor coefficients $-1/(2|j|)$ times the reflected Poisson coefficients give the smoothed estimate of v6.
Passing from Poisson radius $e^{-t}$ to radius one costs $O(kt)$ per root by integrating the finite Fourier derivative with $\|\mathcal D F_k\|_1\ll k$.
Hence $\|F_k*\sigma-n\|_1\ll k\log\|W\|_\infty$.
For $B>0$ distinct nonzero roots, $k=\lceil10DB\rceil$ with large fixed $D$ leaves at least three quarters of the circle outside the phase arcs and at most $n/4$ of the smoothed mass there.
This proves the span bound, also immediate for $B=0$.

Outside the $L$-th roots, multiplication by $E^2U$ preserves every finite nonzero order.
Under the proposed small count, $B\le L+\sqrt N/(2\log^9 N)$, so $n=N+2L-2a=O_{A,L}(N/\log^8 N)$.
Consequently $a/N\to1/2$ and $0<a<M$ eventually.
The integer coefficients of $H$ and the multipliers $j(j-M)$ give first discrepancy at $a$ and $|[z^a]G|\ge N^2/8$.

For the half moment in C904 v337, split the normalized logarithmic derivative into the two groups of roots inside or on the circle and outside.
Each nonempty group uses an average of $(1-av)^{-1}$ with $|a|\le1$ and $v=z$ or $\bar z$ on the boundary.
The exterior group also contributes a constant and a minus sign.
The analytic average has real part at least $1/2$ in the disk and value one at zero.
Taking the mean of the real part of its principal square root and using Fatou gives the bound $\sqrt2$ per group, hence $1+2\sqrt2\le4$ overall, allowing repetitions.
Applying this to $P$ and $\theta P$, both of degree $N$, bounds the integrated positive logarithm of their product of normalized quotients.
The terms involving $R/N$ and $\theta R/N^2$ have the same control by the cleared numerators and integrability of $\log|E|$.
This proves v6 (7).
Jensen applied to $W/z^a$ gives $m(W)-2\log N\ge-\log8$, while $\log|H|$ has mean $m(P)$.
The positive part bound and this lower bound on the mean difference control both signs in (8) and give $m(W)\le2\log N+O_{A,L}(1)$.

### The boundary comparison in v4

With $U=U_+/U_-$ the comparison $G/N^2$ has integral numerator $WU_-$, scalar $N^{-2}$ and allowed denominator $E^2U_+$.
The numerator has measure $m(W)$ and at most the distinct zeros counted for $G$ plus $L$ away from zero, even before cancellation.
This meets v4 (2) eventually.
The order $a>N/3$, (8) and the original size bounds permit one enlarged fixed constant throughout v4.

For the Fejér kernels the second differences of $|j|(1-|j|/k)_+$ have bounded absolute sum.
Integrating the smaller of $O(k^2)$ and $O(t^{-2})$ gives the multiplier bound.
The product representation of $F_k$ and Cauchy–Schwarz give derivative norms at most $(2k)^n$ at order $n$.
Integrating the $O(t\log(2/t))$ translation bound for the boundary logarithm against the kernel split at $1/k$ gives $O(\log^2(2k)/k)$ per factor, uniformly under Poisson convolution.
The translation bound follows by integrating the logarithms near both singularities and the cotangent derivative elsewhere.

Dividing $H-1$ by its initial power on radius $1-1/N$ excludes zeros of $P$ on $|z|\le e^{-g}$ with $g=C_A\log^2 N/\sqrt N$, since $Ng/A$ dominates the boundary growth for large $C_A$.
Through $K=\lfloor\sqrt N/\log^3 N\rfloor$ the analytic logarithm has zero positive coefficients.
For an interior root $x=e^{-g_x+it_x}$ the correction at $j>0$ is $(x^{-j}-\bar x^j)/(2j)$, with positive constant contribution $g_x$.
The derivative bounds sum the hyperbolic sine series at cost $O(g_x)$ since $Kg=o(1)$.
Summing uses $\sum g_x=m(P)\le1$, and the assumed logarithmic error transfers the smoothed bound to the comparison.

For a primitive irreducible factor of degree $b$ with a nonzero nontorsion root in the numerator, either an end coefficient costs at least $\log2$ or its monic unit normalization is squarefree with nontorsion fraction one.
Kronecker gives positive measure $v$ in the latter case.
For $v\le1/3$, C933 v246 (1) and the nonzero integer discriminant give $\log b+4\ge c_*v^{-1/3}\log(1/v)$.
Since $b$ is bounded by the distinct nonzero count, each such factor has multiplicity $O_A(\log^4 N)$.
The total nontorsion count with repetitions is therefore $O_A(J)$ for $J=\lfloor\sqrt N/\log^5 N\rfloor$.

Use $\sigma,s,\tau,n_*$ as in v4 (11).
The first $L$ Fourier modes of the signed torsion measure are $O_{A,L}(1+n_*)$ by the smoothed bound.
Outside the allowed poles its masses form positive full cyclotomic classes by Mil22, Theorem 5.10.
Powering a class of order $n$ by $L$ gives the uniform primitive class of order $d=n/\gcd(n,L)>1$ by lifting units.
Its mean real part $\mu_{\rm M}(d)/\varphi(d)$ is at most $1/2$, including $d=2$.
Thus $s-\Re\widehat\sigma(L)$ controls half the outside mass and inversion at modes $1,\ldots,L$ bounds $\|\sigma\|$ by $O_{A,L}(1+n_*+|s|)$.

The multiplier of $2F_{2J}-F_J$ is one on the support of $F_J$ in frequency and $2J\le K$ eventually.
Removing the mean and using the multiplier bound gives $\|F_J*\sigma-s\|_1=O_{A,L}(J)$ after subtracting the positive nontorsion mass.
Arcs of radius $D/J$ about the torsion support have total length $o(1)$ for fixed $D$.
The tail outside them costs $O(\|\sigma\|/D)$, so choosing $D$ large first absorbs the term in $|s|$.
This gives total variation $O_{A,L}(J)$ and the final smoothing error is bounded since $J\log^2(2K)/K=O(1)$.
The comparison error then bounds $\|\log|H|\|_1$.

The uncancelled pair $(U_+,PU_-)$ is integral with both constants one, so all finite maxima are one and its joint torus height is $\int\log^+|H|\,d\nu$ since $m(U_+)=0$.
Every nontorsion factor of $P$ survives in the reduced denominator with its multiplicity.
Their primitive product has measure $m(P)$ since $P(0)=1$ and the remaining factors have zero measure.
C904 v309 (1)–(3) apply over $\mathbb Q$ with one variable, one denominator and the identity embedding.
In this case the presentation of C904 v284 gives a rational multiple of the reduced denominator with bounded support and projective coefficient height.
Primitive scaling gives bounded integer length, and torsion removal preserves the specified divisor.
C345 v1004 (2) gives the gap for that primitive divisor.
For bounded $N$ the size bounds in v4 leave finitely many $P,U$, so this step also covers the finite remainder.
This verifies the contradiction in v6 with its strict lower bound on distinct finite nonzero zeros after cancellation.

### Completing the equation and testing the sums

Conjugation by $U$ and clearing by $E^3$ preserve a nonzero cubic coefficient $c_3=E^3a_3/N^3$ and give degree at most $h+3L$ by the same product rule.
The solutions $1,z^M$ force $c_0=0$ and $c_1=-Mc_2-M^2c_3$ because $M>0$.
Composing on the right with $\theta(\theta-M)$ differentiates no variable coefficient in the left factor.
Expansion gives exactly the cleared operator, so the nonzero residual satisfies $\theta G/G=-(c_2+Mc_3)/c_3$.
At a finite nonzero zero $x$ of order $k$ the residue is $kx$.
Cancellation on the right can only decrease the number of available poles, bounded by $h+3L$.
This contradicts v6 since $\sqrt N/(2\log^9 N)\to\infty$.
All the bounds used in this contradiction are fixed along the selected subsequence, which suffices to exclude a shrinking sequence for each original $h$.

For $1\le t\le3$, the order at zero of a summand contributes a constant to its Euler logarithmic derivative.
The simple denominator $Q$ clears every other finite pole of that derivative even for arbitrary signed orders.
Differentiating $Y_iB_{ij}/Q^j$ gives the stated recursion and degree at most $(j+1)s$ after clearing and dividing by $Y_i$.
The initial column is all ones, so $1\le b\le t$ and an extra column always exists.
The signed minor for the added column is nonzero and the selected rows span all rows over $\mathbb C(z)$.
This covers proportional summands and every smaller rank.
For the chosen index set $I$ each nonzero coefficient $D_jQ^j$ has degree at most $s\sum_{k\in I}k\le6s$.
The identity holds individually after multiplying by $Y_i$, hence also for the nonzero integral sum through all cancellations.
When $s=0$ the product $Q$ is one and all coefficients are constant.
The reversal and integrality hypotheses apply to the sum alone.

### Evidence limits

I checked the selected decisions for the five supporting C1004 versions against the interfaces above.
For C933 v246 (1) and C904 v309 (3) I used the independent coverage of R2923 and R2861 on matching mathematical bodies.
I checked the specializations and the height transfer, retaining the earlier proof coverage of C904 v284 and C345 v1004 at the matching inputs of R2221 and R2347.
I used the cited source inspections at their recorded editions and depths, including the centered formula in Hay59 (1.2) with integrable boundary zeros and the statement level prime counts.
The bounded length input retains the first assertion of ND26, Hexagon 2612.05226v1, Theorem A over $\mathbb Q$ for each fixed irreducible Laurent polynomial free of torsion factors.
It uses columns with sufficiently large minimum relation norm and removes torsion after specialization.
Its two-step input relies on the reported external kernel checks and correspondence of the export to the pinned Ser26 source.
The ND26 U005 and Ser26 U001 digests agree with R2341 and R2334.
I did not recheck original external proofs, run formal verification or independently reconstruct the older discriminant and bounded length theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v7 origin](../../claims/Yin_C_G1004_v7.md#origin) | I separated the comparison with order two from the premises of the order three proof. |
| [Finding](#finding) | [C1004 v7 statement](../../claims/Yin_C_G1004_v7.md#statement) | I checked the quantifiers, both signs, the total measure and the conclusion for the sum after cancellation. |
| [Finding](#finding) | [C1004 v7 reduction](../../claims/Yin_C_G1004_v7.md#reduction) | I checked normalization, the two lower order exclusions, removal of whole classes, the new degree and (3). |
| [Finding](#finding) | [C1004 v7 simple](../../claims/Yin_C_G1004_v7.md#simple) | I checked nonvanishing of both limit lists, the endpoint multiplicities, the threshold and both exact solutions. |
| [Finding](#finding) | [C1004 v7 residual](../../claims/Yin_C_G1004_v7.md#residual) | I checked the conjugated operator, its right factor, applicability of v6 and the residue contradiction. |
| [Finding](#finding) | [C1004 v7 sums](../../claims/Yin_C_G1004_v7.md#sums) | I checked all ranks, the derivative recursion, the signed minors and the degree bound including empty support. |
| [Finding](#finding) | [C1004 v1 statement](../../claims/Yin_C_G1004_v1.md#statement) | I used (1)–(2) for monic polynomials after a sign change at each fixed coefficient degree. |
| [Finding](#finding) | [C1004 v1 reduction](../../claims/Yin_C_G1004_v1.md#reduction) | I checked removal of repeated classes and preservation of the order two equation. |
| [Finding](#finding) | [C1004 v1 moments](../../claims/Yin_C_G1004_v1.md#moments) | I checked inversion and the growing prefix estimate (4). |
| [Finding](#finding) | [C1004 v1 bounds](../../claims/Yin_C_G1004_v1.md#bounds) | I checked the two end expansions, absorption and the error in (7). |
| [Finding](#finding) | [C1004 v1 rank](../../claims/Yin_C_G1004_v1.md#rank) | I checked the shifted squares, the uniform completion determinant and integral vanishing. |
| [Finding](#finding) | [C1004 v1 series](../../claims/Yin_C_G1004_v1.md#series) | I checked the rational kernel, the order of agreement and exact Riccati equation. |
| [Finding](#finding) | [C1004 v1 poles](../../claims/Yin_C_G1004_v1.md#poles) | I checked the proper tail, primitive determinant, row bound and torsion conclusion. |
| [Finding](#finding) | [C1004 v1 reverse](../../claims/Yin_C_G1004_v1.md#reverse) | I checked elimination using all poles and separation of the two comparison solutions. |
| [Finding](#finding) | [C1004 v1 recovery](../../claims/Yin_C_G1004_v1.md#recovery) | I checked (12)–(14), signed orders and the exclusion of nonpositive final exponents. |
| [Finding](#finding) | [C1004 v2 statement](../../claims/Yin_C_G1004_v2.md#statement) | I checked (1)–(3) with degree $2e$, length $m-2e$ and trace bound $N$. |
| [Finding](#finding) | [C1004 v2 shift](../../claims/Yin_C_G1004_v2.md#shift) | I checked denominator recovery, tail rank, powers modulo primes and the current row sum. |
| [Finding](#finding) | [C1004 v2 classes](../../claims/Yin_C_G1004_v2.md#classes) | I checked prime counts at both endpoints, interpolation, transient terms and unit orbits. |
| [Finding](#finding) | [C1004 v2 product](../../claims/Yin_C_G1004_v2.md#product) | I checked the signed integral exponents, uniform estimate and agreement through the tested prefix. |
| [Finding](#finding) | [C1004 v4 statement](../../claims/Yin_C_G1004_v4.md#statement) | I checked (1)–(4) for the comparison $G/N^2$ with one enlarged constant. |
| [Finding](#finding) | [C1004 v4 kernels](../../claims/Yin_C_G1004_v4.md#kernels) | I checked (5)–(6) for the boundary and Poisson factors and the tail estimate used in v6. |
| [Finding](#finding) | [C1004 v4 low](../../claims/Yin_C_G1004_v4.md#low) | I checked the radial exclusion, interior correction and smoothed norm at both lengths. |
| [Finding](#finding) | [C1004 v4 multiplicities](../../claims/Yin_C_G1004_v4.md#multiplicities) | I checked the bound on nontorsion multiplicities and their total count. |
| [Finding](#finding) | [C1004 v4 signed](../../claims/Yin_C_G1004_v4.md#signed) | I checked the fixed modes, complete outside classes and inversion at the permitted poles. |
| [Finding](#finding) | [C1004 v4 localization](../../claims/Yin_C_G1004_v4.md#localization) | I checked recovery of the missing mean, absorption and the final smoothing error. |
| [Finding](#finding) | [C1004 v4 transfer](../../claims/Yin_C_G1004_v4.md#transfer) | I checked the uncancelled pair, all finite maxima and the surviving primitive divisor. |
| [Finding](#finding) | [C1004 v5 statement](../../claims/Yin_C_G1004_v5.md#statement) | I checked the length and coefficient conditions and (3)–(5) with multiplicity at most two and order three. |
| [Finding](#finding) | [C1004 v5 moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked (6) on fixed and growing indices and the circle maximum for the reduced polynomial. |
| [Finding](#finding) | [C1004 v5 expansion](../../claims/Yin_C_G1004_v5.md#expansion) | I checked the derivative and higher order errors and elimination of the square in (7). |
| [Finding](#finding) | [C1004 v5 minors](../../claims/Yin_C_G1004_v5.md#minors) | I checked the exponent in (8), column completion and the rational dependence including last index zero. |
| [Finding](#finding) | [C1004 v5 solution](../../claims/Yin_C_G1004_v5.md#solution) | I checked the v2 substitution, exponent bound and the degree after clearing the exact equation. |
| [Finding](#finding) | [C1004 v6 statement](../../claims/Yin_C_G1004_v6.md#statement) | I checked (1)–(2) with the same $P,U,M$ and fixed $A,L$ on the reduced sequence. |
| [Finding](#finding) | [C1004 v6 degree](../../claims/Yin_C_G1004_v6.md#degree) | I checked both end bounds, angular smoothing and the degree span including monomials. |
| [Finding](#finding) | [C1004 v6 center](../../claims/Yin_C_G1004_v6.md#center) | I checked the zero residual case, reversal of $W$, its roots, the initial order and (6). |
| [Finding](#finding) | [C1004 v6 comparison](../../claims/Yin_C_G1004_v6.md#comparison) | I checked (7)–(8), the scale $N^2$ and every hypothesis of v4 for the cleared comparison. |
| [Finding](#finding) | [C1004 v1 decision](../../claims/Yin_C_G1004_v1.md#decision-order-two-gap) | I matched the adopted order two theorem to the lower order uses. |
| [Finding](#finding) | [C1004 v2 decision](../../claims/Yin_C_G1004_v2.md#decision-finite-cyclotomic-recovery) | I checked the selected finite implication and the absolute prime count. |
| [Finding](#finding) | [C1004 v4 decision](../../claims/Yin_C_G1004_v4.md#decision-few-distinct-zeros) | I checked the selected simultaneous approximation and gap. |
| [Finding](#finding) | [C1004 v5 decision](../../claims/Yin_C_G1004_v5.md#decision-linear-coefficient-test) | I checked the selected exact solution and the recorded correction to v2. |
| [Finding](#finding) | [C1004 v6 decision](../../claims/Yin_C_G1004_v6.md#decision-zeros-after-differentiation) | I checked the selected count after common division. |
| [Finding](#finding) | [C904 v341 arcs](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the reflected distance inequality and the damping identity for distinct roots. |
| [Finding](#finding) | [C1003 v2 integer](../../claims/Yin_C_G1003_v2.md#integer) | I checked the discriminant calculation used for comparison in v1. |
| [Finding](#finding) | [C345 v359 powers](../../claims/Yin_C_G0345_v359.md#powers) | I compared the powered polynomial convention with the local determinant argument allowing collisions. |
| [Finding](#finding) | [C999 v11 bounds](../../claims/Yin_C_G0999_v11.md#bounds) | I checked the circle smoothing and exterior power correction used in v5. |
| [Finding](#finding) | [C917 v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | I checked the second difference estimate specialized to the Fejér multiplier. |
| [Finding](#finding) | [C904 v334 smoothing](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected Poisson probability and nonzero Fourier coefficients of each centered factor. |
| [Finding](#finding) | [C904 v337 derivative](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment calculation for both derivatives in v6 with repeated and zero roots allowed. |
| [Finding](#finding) | [C933 v246 statement](../../claims/Yin_C_G0933_v246.md#statement) | I applied (1) to one irreducible unit factor with nontorsion fraction one and measure at most one third. |
| [Finding](#finding) | [C933 v246 decision](../../claims/Yin_C_G0933_v246.md#decision-arbitrary-cyclotomic) | I checked selection of the uniform discriminant estimate used in v4. |
| [Finding](#finding) | [C904 v309 statement](../../claims/Yin_C_G0904_v309.md#statement) | I checked (1)–(3) for one rational denominator with the identity embedding. |
| [Finding](#finding) | [C904 v309 sparse](../../claims/Yin_C_G0904_v309.md#sparse) | I checked divisibility by the reduced denominator in the short presentation. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked primitive scaling in the rational case and removal of torsion before the divisor bound. |
| [Finding](#finding) | [C904 v309 decision](../../claims/Yin_C_G0904_v309.md#decision-rational-divisors) | I checked the evidence selected for (3) and its factorization assumptions. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1)–(3) for an uncancelled pair over the rational field. |
| [Finding](#finding) | [C345 v1004 statement](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (2) for a primitive divisor of the remaining nontorsion part of a bounded length multiple. |
| [Finding](#finding) | [C345 v1004 source](../../claims/Yin_C_G0345_v1004.md#source) | I checked the scope of the factorization input inherited by the gap. |
| [Finding](#finding) | [C345 v1004 measure](../../claims/Yin_C_G0345_v1004.md#measure) | I checked why the bounded length estimate uses a whole multiple with unchanged measure. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm, leading coefficient and multiplicities in Section 1 of arXiv v1. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 for primitive products and integral monic factors. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the Kronecker convention on page 322 of arXiv v2 with repetitions and monomials. |
| [Finding](#finding) | [Sut21 U001](../literature/Sut21/Yin_U001.md#fixed-progression-pnt) | I used the relative ordinary prime count in Section 18.4 for fixed reduced classes. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used Theorem 4 with modulus one and error exponent two for the absolute scale. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) with zeros on the bounding circle. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Theorem 5.10 over the rationals for the complete primitive classes in v4. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the inherited first assertion of Theorem A for fixed rational inputs and removal after evaluation. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the reported external verification and the limit of the local export evidence. |
| [Finding](#finding) | [Dob06 U001](../literature/Dob06/Yin_U001.md#sparse-measure) | I checked the whole polynomial condition of Theorem 1 in the inherited measure step. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked the fixed polynomial limit reported as Theorem 14 in the inherited measure step. |
| [Finding](#finding) | [R2970](Yin_R_G2970_v1.md#finding) | I matched the v1 body digest for the order two input. |
| [Finding](#finding) | [R2968](Yin_R_G2968_v1.md#finding) | I checked the earlier v2 digest and the cofactor computation with the full row factor. |
| [Finding](#finding) | [R2971](Yin_R_G2971_v1.md#finding) | I matched the v4 digest and the two earlier statement interfaces used in the gap. |
| [Finding](#finding) | [R2972](Yin_R_G2972_v1.md#finding) | I matched the v5 digest and compared its independent computation of the row sum in v2. |
| [Finding](#finding) | [R2975](Yin_R_G2975_v1.md#finding) | I matched the v6 digest and the scope of its invocation of v4. |
| [Finding](#finding) | [R2941](Yin_R_G2941_v1.md#finding) | I matched the C904 v334 body and the recorded Fourier factor scope. |
| [Finding](#finding) | [R2945](Yin_R_G2945_v1.md#finding) | I matched the C904 v337 body and the scope of the half moment calculation. |
| [Finding](#finding) | [R2923](Yin_R_G2923_v1.md#finding) | I verified independent coverage of C933 v246 (1) on the matching body. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I verified independent coverage of C904 v309 (1)–(3) and its stated source limits. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I verified coverage of the same field presentation on the matching C904 v284 body. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I checked the matched C345 v1004 input and the depth of the factorization review. |
| [Finding](#finding) | [R2341](Yin_R_G2341_v1.md#finding) | I matched the ND26 U005 digest and the recorded Theorem A statement scope. |
| [Finding](#finding) | [R2334](Yin_R_G2334_v1.md#finding) | I matched the Ser26 U001 digest and the recorded verification boundary. |
