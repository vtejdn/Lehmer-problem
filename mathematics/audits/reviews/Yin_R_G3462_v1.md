---
author: Yin
---

# Frobenius orbits and odd power traces for signed binomial values in C1036 v14

## Finding

At 2027-01-01T21:11 UTC I found **no mathematical gap** in the [statement](../../claims/Yin_C_G1036_v14.md#statement) or the arguments of C1036 v14 at their stated hypotheses and accepted source scope.
I reviewed the entire working file with SHA-256 `36A3E3D9EC91B08478CDEABF42D6811E95364F9A6CE5AD352C3BE2E012C7377E`.
Sheng Yin is the human record author.
I worked in a fresh isolated Codex context and took no part in developing or repairing the proof.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld, including the norm calculation reproduced in C933 v35.
I then checked the relevant decisions, the original descent after the history in C231 v1, the cited findings and the source evidence.
I received no development discussion or defense.

The nine earlier direct Claim files, six directly cited source units, the Mil22 and Ope26u edition notes and R515 match the local blobs at `fe88bf32525f5681d2ba87e8424fb9c196d1f4b5`.
The first 29994 bytes of the later C1036 v13 match the candidate hash `85862C86F7C77C092BB7BFF0AE5847F014CDD1F57F5F21C0383FA0306EE5CEAB` recorded by R3446 and R3447.
I checked the interfaces used here against that body and the selected decision.
R515 records a self-review of the norm argument.
The two independent findings on v13 cover the cited estimates at their original scope.

### Records, signs and heights

The Haar probability convention and the centered Jensen formula after removal of zero roots retain the leading term $\log|a_F|$ and count multiplicities.
A boundary zero has an integrable logarithm and zero correction.
The absolute height is the total logarithmic measure of the primitive minimal polynomial divided by its degree.
In particular $h(A/B)=\log\max(|A|,B)$.

At the ceiling $\log 2$ each coefficient in degree $j$ is bounded by $2\binom ji$ at its corresponding index $i$, so the positive minima exist and shrinking requires $d\to\infty$.
A zero root or a proper positive-measure factor contradicts the strict decrease.
The nonzero constant term has modulus at most $e^\mu<2$ eventually, hence the roots are units, and positive measure and irreducibility exclude torsion.
Smy71 applies since $e^\mu$ is eventually strictly below the stated cubic root.
If $L=\mathbb Q(\alpha^j)$ were proper in $K=\mathbb Q(\alpha)$, extensions of each embedding of $L$ would give equal moduli of $\alpha$.
Thus $\gamma=N_{K/L}\alpha$ has total measure $\mu/[L:\mathbb Q(\gamma)]>0$ in smaller degree, contradicting strict decrease even for equality with $\mu$.
This checks the record argument in C933 v35 separately from its use of Ope26u for other results.

The sign substitution contributes $\sigma^{a+m}$ for every integral shift, preserves the reciprocal record and leaves both parts of the multiplier height unchanged.
For odd $m$ it turns the negative target into one.
The only remaining negative target has even $m$, so $N=2m$ adds no prime.
The identity puts $\beta'$ in $\mathbb Q(x)$.
At $p\mid A$, the deficit for each index is the negative part of the corresponding multiplier valuation.
The minimum coefficient valuation of $\prod_i(1+\beta'_i X)$ is $-dD_p$ by multiplication of nonzero reductions after scaling each factor.
The product is rational, so averaging over places gives the same deficit with weights $e_v f_v/D$ also at ramified primes.
At $p\mid B$ integrality gives $\log B\le h(1/\beta')=b$, hence $Y=\log|A|$ eventually.

The mean log modulus of the binomial is at least $Y-b_f$ by its integer norm and at most $mh+\log 2$ by the triangle inequality.
Averaging over inverse pairs cancels the shift and gives the lower modulus bound $e^{w_i}-e^{-w_i}$ for the geometric mean.
For $w_i>Y$ its logarithm is at least $w_i-\eta_Y$, so $\mathbb E(w_i-Y)_+\le b_\infty+\eta_Y$.
As $\mathbb E w_i=mh$, this proves (4), including $m/d\sim Y/\mu\to\infty$.
In (5) all finite orders are nonnegative and all primes used at a common $j$ share one nonzero integer norm.

### Discriminants and depth

Power degree preservation makes each $\Delta_j$ a positive integer.
Squaring the product of the Vandermonde row norms gives $\log\Delta_j\le d\log d+2(d-1)j\mu$, which implies (6).
I checked Mah64, Lemma 1 and (3), on printed pages 257–258 of the reprint.
For (7) the kernel decomposition in C147 v272 gives nonnegative quadratic forms frequency by frequency.
Depth $1/d$ gives absolute convergence, diagonal cost at most $d\log(2d)$ and total depth cost at most $d$.
The sum of log radii is zero.
Independent inverse pairing, including radii one, gives $(m/2)\mathbb E\bigl|\log |x_i|-\log |x_j|\bigr|=\mathbb E\max(w_i,w_j)$.
Bounding the maximum by $Y+(w_i-Y)_++(w_j-Y)_+$ gives the coefficient one of $Y$.
For the local bound the monic columns in v13 preserve the determinant.
At depth $t$ with $n$ retained rows each permutation contributes at least $\sum_{j=0}^{n-1}\lfloor j/q\rfloor$ in column exponents.
Twice this is at least $n^2/q-n$.
Integrating to $a_p$ and using $(n/d)^2\ge 2n/d-1$ gives the lower bound in (7) even for $p\mid m$.

Inversion preserves the order $v_i$ since the extra factor is $-\tau x_i^{-m}$.
In the coefficient defining $B_t$ the discarded set is the unique subset of its cardinality of least scalar valuation.
Its remaining polynomial is monic, so the leading coefficient has that valuation exactly and forces it to be an integer.
After division by that power of $p$ the coefficients are integral and reduction isolates the retained multiset up to nonzero scale.
This proves Frobenius invariance at fractional depths, also when the discarded set is empty or full.

In (8), $\ell r\mid N$ ensures $r\mid m$ and makes each exponent a unit.
For a retained index of full $\ell$-part, $n_i/\gcd(n_i,N/r)=r$.
Its $r$ images are distinct with equal reduced $r$-th powers.
For any two indices so matched, the geometric quotient for the outer power $m/r$ reduces to a nonzero derivative since $p\nmid m$.
The valuation of the inner difference is therefore at least $t$.
Each ordered pair is counted over a set of depths of length at most that valuation.
The square in the discriminant counts both orders, giving (9) with no further factor of two.
When $G_{p,\ell}\ge1/3$, the left side is at least $r(\log 2)/6$, so $2r\mu$ can be absorbed uniformly.

### Distribution and the prime powers

For $p\nmid N$ the polynomial $X^q-\bar\tau$ has $q$ simple roots even if the field of a conjugate is ramified.
The same quotient with outer power $q$ controls the within-class differences.
Writing $F_y=F_{p,y}(t)$, expansion gives $q\sum_y F_y^2=q\sum_y(F_y-1/q)^2+2\sum_y F_y-1$.
The integrated total mass is $a_p-D_p$, and removing the diagonal costs at most $qa_p/d$ after scaling.
At $p\mid N$ the column bound supplies the same lower bound without the discrepancy term.
Summing at the single discriminant $\Delta_{m/q}$ cancels $Y$ and combines $2b_f$ with $2b_\infty$, proving (10).

If the right side is $\lambda Y=o(Y)$, discarding $E_{p,q}>\sqrt\lambda$ costs at most $\sqrt\lambda Y$ and the mean error for every subset of classes is at most $\lambda^{1/4}$ elsewhere by Cauchy–Schwarz.
For $\ell\mid q$, the missing full order is equivalent to $n_i\mid N/\ell$.
For the positive target this selects $q/\ell$ classes with $y^{q/\ell}=1$.
For the negative target and odd $\ell$, $y^{2q/\ell}=1$ forces $y^{q/\ell}=-1$ since $y^q=-1$ in odd characteristic, again selecting $q/\ell$ classes.
Every retained negative-target root has full dyadic part, giving $G_{p,2}=1-D_p/a_p$.
Thus (11) holds simultaneously for the factors of this $q$.
With positive target, the contribution to $a_p(1-G_{p,\ell})$ beyond $D_p$ is bounded by the mean order at $m/\ell$ because the geometric sum reduces to $\ell$.
Summing (5) at this one divisor proves (12).
For one varying $\ell$ the errors divided by $Y$ tend to zero uniformly from (10) with $q=\ell\le\sqrt d$ or from (12) for $\ell>\sqrt d$.

The geometric sum for exponents prime to $\ell$ and the unique least binomial term for an $\ell$-th power give $v_\ell(g^j-1)=w+v_\ell(j)$, using $w\ge2$ at two.
Counting residues gives the whole indicated component subgroup.
The other component orders are coprime to $r_\ell$, so raising to their product isolates this subgroup and the Chinese remainder theorem yields exactly (8).

For $m=\ell^k$ and target one in characteristic $\ell$, and for the negative dyadic target in characteristic two, the only contributing class is one.
C901 v262 applies at ceiling one to the signed strict record.
Its pair polynomial has distinct roots because a nonzero relation on at most four inverse-pair labels cannot contain a whole large block.
For maximum multiplicity $b_z\ge4$, at least $b_z^2/4$ admissible products from that class have common depth at least $1/b_z$.
Their ordered differences contribute at least $(b_z^3/32)\log p$ to the log discriminant, which is bounded above by $d^3(\mu+(\log d)/d)$.
Smaller multiplicities are already negligible.
Thus $b_z/d=o(1)$ uniformly, the deficit is at least $(1-o(1))a_p$ and that prime has weight $o(Y)$.

Under the full congruence all conjugates meet depth $a_p$, excluding two altogether in (1).
Every remaining order is $2m$ and $G_{p,2}=1$.
Taking $g=\rho p$ with $p\equiv\rho\bmod4$ gives $w=v_2(p-\rho)\ge2$ for either sign of $\rho$.
If $r>1$, (9) gives $r=O(\log d)$ and $p\ge2m/r-1$.
For $r\ge4$ this forces $(3-o(1))\log m\le\log d+o(\log d)$.
For $r=2$ the stronger comparison $\log((m-1)/d)\le4\mu$ fails since $m/d\to\infty$.
Consequently $r=1$ uniformly over all numerator primes, giving (1).

In (2) both original signs give positive target.
Outside the discarded weight $G_{p,\ell}\ge2/3-o(1)$.
A nontrivial $r$ for $g=p^{\ell-1}$ satisfies $\ell\le r=O(\log d)$.
The odd power $m/r$ divides one of $p^{(\ell-1)/2}\pm1$ since their gcd divides two, including when $p=2$.
Hence $(r-1)\log p\ge2\log(m/r-1)=(2-o(1))\log m$.
The resulting coefficient $4/3-o(1)$ in (9) is impossible since $m/d\to\infty$ and $r\mu=o(\log d)$.
This leaves the automatic congruence for $k=1$ intact.
A sole numerator prime carries $Y$ and eventually lies outside the exceptional set.

### Fixed support and arbitrary ramification

For fixed $p$ in the enlarged $S$, the reductions with $v_i>0$ have prime-to-$p$ order $n_i\mid N$ and $n_i\mid p^{f_i}-1$.
Orbit multiplicity gives $f_i b_z\le d$.
The valuation calculation applied to $p^{\ell-1}$ at odd $\ell\ne p$ and to $p^2$ at two for odd $p$ bounds $n_i$ by a constant depending only on $S$ times a divisor of $f_i$.
This proves both bounds in (13).

Fix $J$ first.
If $\ell^J\mid N/n_i$ with $\ell\ne p$, the geometric sum for that power is a unit.
Otherwise $N_0/n_i$ is bounded in terms of $S,J$, whence $p^k/b_z\gg_{S,J} N/d\to\infty$ uniformly.
This second case eventually disappears if $p\nmid N$.
In the local field generated by $x_i$, inertia orbit size equals its ramification index and is at most $b_z$, so the starting valuation is at least $1/b_z$.
For unramified roots this starting bound improves to one.
Up to and including $u=1/(p-1)$ the next valuation is at least $pu$, with cancellation only increasing the bound.
Above that threshold the linear term alone has least valuation, so every step adds exactly one.
Since $p^{k-J}/b_z\to\infty$, the final $J$ steps all occur above the threshold, also at two.
For either sign the required valuation is bounded above by that of $x_i^N-1$.

Summing the nonnegative orders for every available divisor covers the index-dependent choices and costs at most $J\log p$ extra after averaging.
By (4) and (5) the upper limit of $a_p\log p/Y$ is at most $2\sum_{\ell\in S}\ell^{-J}$.
Letting $J$ grow and then summing over the finite set proves the fixed-prime assertion.
Outside $S$, the product of the distinct primes of $m$ is a bounded admissible $q$, giving a single exceptional set for (11).
The even $L$ in the candidate ensures the required valuations of $p^L-1$ at every component.
From (9), $r_\ell=O(\log d)$ and $(r_\ell-1)\log p=O(\log d)$.
Now $N/R=\gcd(N,p^L-1)$ and $\log R=O_S(\log\log d)$ imply $\log p\gg_S\log d$.
Substitution bounds each $r_\ell$ solely in terms of $S$, so $\operatorname{ord}_N(p)\mid LR$ is bounded as in (3).
The surviving weight is $Y-o(Y)$ and each survivor has $\log p\ge\log(N+1)/C_S$.
This gives $Y\gg_S\log m$ and excludes all $p\le m^{\delta_d}$ from the surviving set eventually for every $\delta_d\to0^+$.

### Dependence on the large power estimate

The proofs of (1), (2), (3) and (15) are independent of Ope26u.
In particular the bounds in v13 on the finite deficit, the radii, the radial discriminant and the local columns hold before any restriction on the size of $m$.
The fixed-prime estimates use proper divisor norms, and the block and inertia arguments of C901 v262 supply the single-class and ramification inputs separately.

For unrestricted simultaneous control, the product $q$ of primes with $\ell^2\mid N$ divides $m$ even when $N=2m$ and is at most $\sqrt N$.
It includes every prime needed in (8), and the empty product causes no condition.
The v13 bound on $m$ gives $q/d\le\sqrt2\,d^{-1/4}$, making (10) sufficient for all those primes at once.
This step uses Ope26u through C933 v4.
The earlier asymptotic period and pair-product tests cited for comparison also use the v13 bound, in the grouping of divisors and the error $m(1+\log(2D))/D$ for the pair polynomial of degree $D=d(d-2)/2$.

For the scale argument choose a conjugate outside the inverse pair, possible for large $d$.
A torsion product would identify a positive power of that conjugate with the same power of $x^{-1}$.
With exponent $2m$ for both signs each binomial divides the corresponding power difference.
The minimum of the two orders loses at most the sum of the multiplier deficits, giving common weight at least $Y-2b_f$.
The integer minimum is $e_v$ times the normalized minimum and the log ideal norm is $f_v\log p$, giving exactly the weights in (4).
For $2m\ge d^{3/2}$ the parameters $\kappa=1/2$, divisor one and trivial twists satisfy C933 v4 with $0<dh\le1$ and all power degrees preserved.
Its $o(2mh)$ upper bound contradicts (4).

I checked the solution declaration of Ope26u family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` and the cited definitions against the source unit.
With both fields equal, the ratio field has relative degree one and the relative charge vanishes.
The absolute degree may vary.
The height and radical each have one degree division, and the radical counts unequal orders once per prime ideal.
The homogeneous exceptional polynomial precedes the cost exponent and field, is one for triples and is evaluated on the first three coordinates for quadruples.
I accept this external theorem at the recorded statement and comparison scope.
I found adequate source evidence for the cited inputs and used the other established theorems at their checked statement and applicability scope.
I did not re-audit the original source proofs or the entire earlier block classification.
I did not rebuild the formalization, replay the kernels or audit its transitive proof closure.

In C933 v4 with exponent $2m\ge d^{3/2}$ and fixed auxiliary field $F$, Voutier gives $H=2mh\ge(2m)^{1/3-o(1)}$.
The degree $D\le [F:\mathbb Q]d^2$ and the determinant estimate for the normalized log discriminant give cost $O_F(D^{1/24}(1+\log D))=o(H)$.
Under a fixed monomial equation, power degree preservation bounds the monomial degree by $d$ times the degree of the fixed value, giving the required contradiction in height.
At the nonzero edge root the specialized polynomial is nonzero with zero constant term, so removing powers of the invertible variable leaves degree at most $s-1$.
The filtration therefore costs at most $l(s-1)$ conditions, leaving the indicated nonzero interpolant of degree below $s$ in the second variable.
Coprimality excludes its vanishing by the monomial test, and the strict radical coefficient $\nu<1$ contradicts the triple inequality at fixed sufficiently small error.
This supplies avoidance for the homogeneous four-term pullback, which is nonzero by the displayed rational inverse on the open set.
The orders $t,t,s,s$ subtract one minimum from the height and twice that minimum in the radical bound.
Keeping the signed log norm at infinity gives $(1+2\varepsilon)G\le2\varepsilon H+O_\varepsilon(1)+o_\varepsilon(H)$ at fixed $\kappa$.
Taking the upper limit before decreasing $\varepsilon$ proves the needed uniform estimate without minimality of the exceptional set or an effective threshold.

### Exact rank and the reduced example

The quotient $\mathbb Z[X]/(P)\simeq\mathbb Z[\alpha]$ takes the full congruence modulo $p$ to $\bar P\mid X^m+1$.
Here $p$ is odd and $p\nmid m$, so the divisor of $X^m+1$ has $d$ distinct nonzero roots.
Reducing the trace sums and grouping by squares cancels precisely the opposite pairs.
For the $u$ remaining squares the leading minor of size $u$ is the product of their nonzero coefficients times the squared Vandermonde determinant.
The factorization bounds rank above by $u$, the empty case gives rank zero, and minors preserve rank under field extension.
Thus $d-u$ counts ordered opposite pairs.
For each pair the outer exponent $m/2$ gives a unit quotient at the common reduced square and both original orders reach $a_p$.
Consequently $v_p(\Delta_2)\ge(d-u)a_p$.
Summing at this same integer and using (6) at $j=2$ proves (15).

For $m=16$ the selected odd classes modulo $32$ are invariant under negation and addition of $16$, the latter being multiplication by $17$ on these classes.
All six opposite pairs occur, and the ratio $\xi^3/\xi^{-3}$ has order $16$, so the common sixteenth power $-1$ occurs at the least scalar period.
The intersection bound gives at least eight ordered representations of each nonzero even target before removing at most two diagonal terms.
I also enumerated the unordered distinct noninverse pairs by adding their exponents modulo $32$.
In order of targets $0,2,\ldots,30$ the counts are
$$
(0,5,4,3,4,3,4,4,6,4,4,3,4,3,4,5).
$$
They sum to $60$ and give discrepancy $1/9\le1/5$ directly.
This finite comparison is independent of the asymptotic tests.
On the dyadic tail (1) leaves identity and inversion, neither of which acts as negation on primitive roots of order $2m>4$.
An inverse pair alone already illustrates that these actions do not force opposite pairs.
The review establishes necessary conditions at the assumed ordinary values and supplies no lift, existence assertion or Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1036_v14.md#origin) | I distinguished the period and product comparisons from the premises of the three restrictions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v14.md#statement) | I checked the normalization, varying signed data, precision hypotheses and all three conclusions. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G1036_v14.md#inputs) | I checked the record tail, signs, shifts, place weights and (4)–(7). |
| [Finding](#finding) | [Depth](../../claims/Yin_C_G1036_v14.md#depth) | I checked fractional depths, invariant multiplicities, partner counts and (8)–(9). |
| [Finding](#finding) | [Distribution](../../claims/Yin_C_G1036_v14.md#distribution) | I checked (10)–(12), including every sign and the common exceptional weight. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G1036_v14.md#groups) | I verified the valuations, component orders and simultaneous congruences. |
| [Finding](#finding) | [Dyadic case](../../claims/Yin_C_G1036_v14.md#dyadic) | I checked exclusion of two and both contradictions for nontrivial order in (1). |
| [Finding](#finding) | [Odd case](../../claims/Yin_C_G1036_v14.md#odd) | I checked both ranges of the varying prime, both signs and the sole numerator prime in (2). |
| [Finding](#finding) | [Fixed primes](../../claims/Yin_C_G1036_v14.md#fixed) | I verified (13)–(14), the ramification threshold and the successive limits. |
| [Finding](#finding) | [Outside primes](../../claims/Yin_C_G1036_v14.md#outside) | I checked uniform bounded order, both weight sums and both size consequences of (3). |
| [Finding](#finding) | [Varying support](../../claims/Yin_C_G1036_v14.md#simultaneous) | I checked the common divisor choice, exponent bound and exact use of relative Theorem B. |
| [Finding](#finding) | [Odd traces](../../claims/Yin_C_G1036_v14.md#traces) | I verified the exact rank including rank zero and the joint inequality (15). |
| [Finding](#finding) | [Residue comparison](../../claims/Yin_C_G1036_v14.md#limits) | I checked the period, counts, discrepancy and limits on lifting. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the scope of the cited continuation as context. |
| [Finding](#finding) | [G0002](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the restrictions with the unrestricted total measure question. |
| [Finding](#finding) | [C1036 v13](../../claims/Yin_C_G1036_v13.md#statement) | I matched the record and ordinary value hypotheses and the comparison tests. |
| [Finding](#finding) | [Selected v13 proof](../../claims/Yin_C_G1036_v13.md#decision-periods-and-support-of-pair-products) | I checked the adopted sections and both review selections. |
| [Finding](#finding) | [R3446](Yin_R_G3446_v1.md#finding) | I checked the independent finding and bindings on the original v13 bytes. |
| [Finding](#finding) | [R3447](Yin_R_G3447_v1.md#finding) | I matched the independent coverage of the v13 estimates and source uses. |
| [Finding](#finding) | [Finite heights](../../claims/Yin_C_G1036_v13.md#inputs) | I verified the coefficient minimum, denominator and weighted deficits. |
| [Finding](#finding) | [Inverse pairs](../../claims/Yin_C_G1036_v13.md#radii) | I checked the shift cancellation and both estimates in (2) of v13. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G1036_v13.md#upper) | I checked the coefficient of the main term for every divisor. |
| [Finding](#finding) | [Local columns](../../claims/Yin_C_G1036_v13.md#columns) | I checked the choice of column parameter one and full numerator depth. |
| [Finding](#finding) | [Exponent](../../claims/Yin_C_G1036_v13.md#scale) | I checked both signs at twice the exponent and the common weight contradiction. |
| [Finding](#finding) | [Period comparison](../../claims/Yin_C_G1036_v13.md#groups) | I identified the use of the exponent bound for the earlier divisor grouping. |
| [Finding](#finding) | [Pair comparison](../../claims/Yin_C_G1036_v13.md#pairs) | I checked the scale dependence of the earlier asymptotic discrepancy bound. |
| [Finding](#finding) | [Full precision](../../claims/Yin_C_G1036_v13.md#support) | I matched the class proportions and the scope of the earlier support test. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima, reciprocity and descent without the separate radical argument. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I verified embedding multiplicities and the exact measure identity in (17)–(19). |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope for the original norm descent. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked extension invariance and the product formula. |
| [Finding](#finding) | [C904 v55](../../claims/Yin_C_G0904_v55.md#index) | I applied the row bound in (4) to the powered polynomial. |
| [Finding](#finding) | [C933 v231 lists](../../claims/Yin_C_G0933_v231.md#weights) | I checked the ordered sum and unit weights. |
| [Finding](#finding) | [C933 v231](../../claims/Yin_C_G0933_v231.md#radial) | I checked (7) at common depth equal to inverse degree. |
| [Finding](#finding) | [C147 v272](../../claims/Yin_C_G0147_v272.md#proof) | I verified kernel positivity, convergence and the off-diagonal comparison. |
| [Finding](#finding) | [C345 v876](../../claims/Yin_C_G0345_v876.md#primary) | I checked the odd and dyadic valuation calculation and multiplication of variable factors. |
| [Finding](#finding) | [C901 v262](../../claims/Yin_C_G0901_v262.md#statement) | I checked the uniform single-class bound at measure ceiling one. |
| [Finding](#finding) | [Pair polynomial](../../claims/Yin_C_G0901_v262.md#pairs) | I checked injectivity on admissible pairs and the discriminant budget. |
| [Finding](#finding) | [Local indices](../../claims/Yin_C_G0901_v262.md#depth) | I verified the individual ramification bound and the constant 32. |
| [Finding](#finding) | [C901 v5](../../claims/Yin_C_G0901_v5.md#local) | I checked the inertia orbit in the field of each root. |
| [Finding](#finding) | [C901 v84](../../claims/Yin_C_G0901_v84.md#statement) | I checked eventual block size on the original records. |
| [Finding](#finding) | [Block relations](../../claims/Yin_C_G0901_v84.md#modules) | I checked the two kernels on supports of at most four labels. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#rank) | I traced the exclusion of proper support on each active block. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#statement) | I matched (1) with divisor one, trivial twists and a nontorsion product. |
| [Finding](#finding) | [Selected common ideal proof](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | I checked the selected proof and external inputs for this estimate. |
| [Finding](#finding) | [Ideal weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked extension of the minimum and the normalized height and radical. |
| [Finding](#finding) | [Field cost](../../claims/Yin_C_G0933_v4.md#cost) | I distinguished the determinant estimate from the higher abc application. |
| [Finding](#finding) | [Monomial equations](../../claims/Yin_C_G0933_v4.md#binomials) | I checked degree control under a fixed equation. |
| [Finding](#finding) | [Fixed curves](../../claims/Yin_C_G0933_v4.md#curves) | I checked the edge choice and the height comparison. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0933_v4.md#fiber) | I checked the dimension loss, coprimality and strict radical coefficient. |
| [Finding](#finding) | [Four terms](../../claims/Yin_C_G0933_v4.md#four-terms) | I checked exceptional avoidance, finite minima and the signed norm bound. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral in Section 1 of v1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the separate Jensen deduction and the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) with the center nonzero and boundary zeros allowed. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I matched the primitive minimum and absolute height in v2. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the proof inspection and the unused endpoint. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal order, residue norm and absolute height in v5. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | I matched the local value group and the degree sum in Tag 09E8. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 at the two degrees used in the common ideal proof. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | I read Lemma 1 and (3) on the scans of printed pages 257–258. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-fields) | I checked the Frobenius convention in Proposition 4.20 and its proof. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I matched family 383 to the pinned solution revision. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | I checked the ratio degree and the order of the polynomial and field quantifiers. |
| [Finding](#finding) | [Tuple data](../literature/Ope26u/Yin_U001.md#normalization) | I checked the single degree division and unequal-order indicator. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked the scope of the reported comparisons and their limits. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | I read the theorem and proof entry on lines 11–25. |
| [Finding](#finding) | [Ratio field](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | I checked the ratio field and first coordinates on lines 11–30. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | I checked the base cost and identity extension on lines 13–22. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | I checked the normalized log discriminant on lines 188–189. |
| [Finding](#finding) | [Radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | I checked the tuple height and finite sum on lines 12–22. |
