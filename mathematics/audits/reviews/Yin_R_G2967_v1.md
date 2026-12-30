---
author: Yin
---

# Independent review of the gap and the zero family for two finite free inputs

## Finding

I found no mathematical gap in (1)–(8) of [C1003 v5](../../claims/Yin_C_G1003_v5.md#statement) or in the supporting arguments needed for this construction.
The spectral separation holds for integral outputs with no bound on total Mahler measure.
The finite description is necessary for all sufficiently large degrees and sufficient in every admissible degree.
The source attribution for one locally proved step remains to be checked.

I reviewed the entire working file `mathematics/claims/Yin_C_G1003_v5.md` at 2026-12-30T21:57 UTC for Sheng Yin.
Its SHA-256 was `0491C1A541C12A68A9B4757CE959A9306E1E7ABD84B0EBFCB1ECC454D2F9ACD9`.
I was an isolated Codex reviewer in a fresh context and took no part in proof development.
The delegation supplied earlier adoption metadata and the mathematical scope.
I formed my initial findings from v5 and the relevant mathematical bodies with assessment sections withheld.
I then checked the cited source evidence, the selected decisions in v1–v4 and the applicable parts of R2962, R2963, R2965 and R2966.
For each of those four inputs the text preceding its assessment history with one final line feed reproduced the corresponding earlier review hash.
I reconstructed the arguments independently of those verdicts and used no development dialogue or author defense.

### Arbitrary means and the extreme roots

In dimension $n$ the probability of disjoint positions for two prescribed subsets of sizes $i,j$ is $\binom{n-i}{j}/\binom nj$ when $i+j\le n$.
This gives (1) by averaging the products on permuted sums, with the two signs absorbed into the coefficients.
Shifts add, means add and simultaneous reflection sends $F(X)$ to $(-1)^n F(-X)$.
These identities allow repeated labels and either parity.

In the pencil $F_t=F_0-tB$ every real replacement gives a real-rooted polynomial.
For $n>1$ the monic degree $n-1$ limit of $-F_t/t$ has only real zeros by strict comparison on a circle isolating any putative nonreal zero.
The holomorphic quotient $F_0/B$ avoids the real line in the upper half-plane and has positive imaginary part there by its behavior at infinity.
Consequently $F_t/B$ has nonnegative derivative to the right of the last zero of $B$.
If that zero exceeded every root of $F_t$, the quotient would start at positive infinity on this interval.
Thus $B$ is nonnegative at the last root of $F_t$, and increasing $t$ gives a nonpositive polynomial value there, including at a common zero.

At the largest root after averaging two entries, lowering them both to $-T$ therefore gives a nonnegative value for large $T$.
Division by $T^2$ gives the sign of the mixed coefficient.
Restoring the original entries reduces their product by one quarter of their squared difference while preserving their sum.
Hence averaging cannot raise the largest root.
Averaging the extremes within any chosen sublist decreases its sum of squared deviations by half its squared range at each step.
The range tends to zero, and uniform convergence on isolating circles preserves root counts.
Averaging either whole list and reflecting proves v2 (4).
For $\rho(F)\le3$, shifting the first list by a nearest integer to the second mean and compensating on the second bounds the two lists by $7/2$ and $13/2$.
Neither mean needs to be integral.

### Concentration in v2

Bounded monotone quantile functions admit a simultaneous subsequence converging off the countable jump sets by diagonal extraction at rational arguments.
For an irreducible factor of degree $d$ and diameter at most $C>1$, its nonzero integral discriminant permits at most $1+d\sqrt{\log C/\log(1/\eta)}$ roots in an interval of length $\eta<1$.
Two sufficiently short intervals thus miss at least half the roots of every sufficiently large factor.
If the limiting law is carried by one or two points, the degree fraction of those large factors tends to zero, including repetitions.
Bounded degrees leave finitely many possible monic integral factors, so smaller neighborhoods isolate the exact points.
A singleton must be integral since each nonlinear factor places at most half its mass there.

For growing irreducible factors of the output the trace lifts have distinct roots, since the factors are separable and avoid $\pm2$.
The quadratic formula gives $\varepsilon=\max_i|\log|z_i||\to0$ from the radius alone.
Reflecting $z_i$ to $w_i$ as in v2 gives equality in the normalized distance comparison for opposite sides of the circle.
On the same side the difference of the squared quantities is $(1-|w_i|^2)(1-|w_j|^2)$.
For $u=w_i\overline{w_j}$ the further difference $|1-su|^2-s|1-u|^2=(1-s)(1-s|u|^2)$ is nonnegative.
The ordered sum of the off-diagonal log distances of the original roots is the log absolute discriminant.
Thus the normalized logarithmic series for $l$ lifted roots is bounded by $l^{-1}\log(1/(1-s))+2\varepsilon-\tfrac12\log s$.
Taking the degree limit before $s\uparrow1$ kills each fixed positive Fourier mode, and conjugation supplies the negative modes of the phases.
Each trace occurs twice and uniform polynomial approximation gives the arcsine limit.
A failure of uniform convergence for a fixed test above increasing degree cutoffs would select a contradicting sequence of factors.
Taking diagonal limits of the bounded-degree weights therefore gives exactly v2 (5).

For v2 (6) I checked the integral for $B_n$ by integrating $t^{n-j}e^{-nt}$, which gives $(n-j)!/n^{n-j+1}$.
Fixed shifts make the lists nonnegative, and the permutation formula confines the shifted output to a common compact interval $[0,C]$.
The product truncated at degree $n$ is exact, with discarded value bounded by $\sum_{j>n}(2eCs)^j$ for the stated small $s>0$.
All three values are at least one.
The concave exponent has its maximum in $[1-sC,1]$ where convergence is uniform.
A neighborhood of the maximizer gives the lower rate, and the maximum on the bounded part together with the tail bound $e^{-nt/2}$ gives the upper rate.
The prefactor contributes one.
Differentiating the resulting limiting identity cancels the derivatives of the maximizers and gives $t_\sigma=t_\lambda+t_\rho-1$.
Since $G_\eta(-t_\eta/s)=-s$ on the branch near infinity, this yields the claimed inverse identity after cancellation of the shifts and analytic continuation.

Cauchy–Schwarz gives $\Im h_\eta\ge0$, and the expansion at infinity bounds $h_\eta$ above every fixed positive height.
The fixed point map therefore has relatively compact image in the upper half-plane locally uniformly in $z$.
In disk coordinates a circle strictly enclosing the image gives exactly one simple fixed point by Rouché, hence holomorphic dependence.
At large imaginary $z$ both arguments are $z+O(1)$, so the common Cauchy value lies on the required inverse branches.
The inverse identity gives v2 (8) there and analyticity extends it.

An output atom of mass $a$ makes the common transform asymptotic to $a/(iy)$ on vertical approach.
Both arguments stay bounded and along a common subsequence converge to real points whose sum is the location of that atom.
Their imaginary parts divided by $y$ have subsequential limits $s_i\ge1$ summing to $1+1/a$.
The kernels multiplied by the respective imaginary parts have modulus at most one and tend to zero off the limiting coordinates.
The two input masses thus sum to at least $a(s_1+s_2)=1+a$.
Distinct output atoms cannot have pairs disjoint in both coordinates.
Two pairs sharing one coordinate force every further pair to share it.
When neither input is a point mass, a shared mass $b<1$ bounds every subsum of $k\ge1$ output masses by $1+k(b-1)\le b$.
There is positive nonatomic mass, hence a positive arcsine component.

The arcsine term forces $G_\sigma$ to diverge in magnitude from outside at both ends of the output interval.
For $x>2$ the imaginary parts of the subordinate functions are between $y$ and $O(y)$ locally uniformly at $x+iy$.
The first Fourier coefficient of the imaginary part on the circle of radius $y/2$ bounds the derivative since its modulus is $y|\omega_i'|/4$.
This gives continuous real boundary values, analytic reflection and real derivative at least one.
The image interval extends to positive infinity.
Fatou gives a locally bounded inverse-square integral on that image from $-\Im G_\sigma/\Im\omega_i$.
Integration over compact image intervals excludes any support in their interiors by divergence at each interior pole.
Thus the arguments approach the upper support endpoints $b_i$ from above as $x\downarrow2$.
Their sum tends to two, and multiplying the sum of their displacements by $G_\sigma$ gives endpoint masses summing to $1+\sigma(\{2\})$ by bounded convergence.
Reflection gives $1+\sigma(\{-2\})$ at the other end.
Distinct ends in each input exhaust both probabilities, forcing two-point laws.

Choose $0<\delta<1/8$ with all four limiting proportions above $3\delta$.
The two weighted prime estimates at $n$ and $(1-\delta)n$ differ asymptotically by $-\log(1-\delta)>0$ as $n\to\infty$.
The two dominant algebraic integers in each list stay distinct modulo the resulting prime $l$ once it avoids the norms of the fixed differences.
Each multiplicity is then below $l$ and each distinct count is $o(n)$.
With $r'=n-l$, a gap of $s$ coefficients just after $r'$, where $s$ counts the distinct reduced roots, would give $\bar p=X^l B+C$ with $\deg C\le l-s-1$.
The logarithmic derivative equation separates because the low part has degree below $l$ and the high part is divisible by $X^l$.
Equal residues force identical multiplicities at every reduced root in $B$ and $\bar p$, impossible since $\deg B=r'<l$.
The first surviving indices above $r'$ on both sides have sum below $n$.
After clearing the factorials only their pair survives modulo $l$, contradicting integrality.
This proves v2 (2) by excluding every subsequence on which both integer multiplicity fractions stay away from one.

### Rank and degree

I chose the input realizing the smaller exceptional count $r$ and translated its dominant integer root to zero by opposite shifts.
The ranges stay bounded by v2 (4), and the sum of means stays bounded, so both new lists are uniformly bounded.
The other input has positive variance $V$.
For $r\ge2$ I checked v3 (3)–(4) using the ordered distinct labels of v1, with the input order reversed.
For $R_j=q^{(j)}/((n)_j q)$ the coefficient of $X^{-j-2}$ is $jm_2+\binom j2 A$, where $A=m_2-nV/(n-1)$ by sampling without replacement.
Monic division gives integral Laurent coefficients of $F/q$ at every order, and $q'/q$ gives integral $nm_i$.

When $c_1\ne0$, orders two and three give integral $c_1\mu$ and $c_1^2m_2$, hence integral $c_1^2V$.
For $r\ge3$ the first later nonzero $c_h$ has $h=2$ or $3$ because otherwise $w^{(r-3)}$ has a multiple zero at zero.
Between distinct roots Rolle gives simple derivative roots by degree counting, so such a multiple zero would propagate back to $w(0)=0$.
For $r=2$ one has $c_2\ne0$ directly.
Multiplying v3 (14) by $n$ isolates the integral quantity $n^2\binom h2 c_hV/(n-1)$.
Thus both $n^2$ and $n-1$ multiply the expression in v3 (3) to integers.
Coprimality proves the assertion.
At $h=3$, $c_2=0$ gives $c_1^2=\sum a_i^2\le rB^2$, keeping the numerator $O_B(r^4)$ as for $h=2$.

For $c_1=0$ write $K=-c_2=\sum a_i^2/2>0$.
Order three gives integral $2K\mu$ and hence integral $4nK^2V$.
Multiplication of order four by $4K$ gives integral $(2n-3)4K^2V/(n-1)$.
The gcd of $n(n-1)$ and $2n-3$ is $\gcd(n,3)$, giving $n-1\le3r^2 B^6$.
These computations use the present root bound and remain valid when absent derivatives have zero coefficients.
Thus if $r\ge2$ infinitely often then $n=O(r^4)$ forces $r\to\infty$ there, with $r=o(n)$ already established.

### The growing range in v4

For a prime $l>10r$ dividing $\binom nr$ there is exactly one multiple $n-t$ in the numerator and its valuation $e$ is at most four eventually since $l^5>n$.
After scaling the differential operator by $l^e$ its coefficients through order $t$ vanish modulo $l^e$.
Outside the primes dividing $w(0)$ the first unit occurs at some $h>t$.
The resulting $U(D)$ is invertible by nilpotence of $D$ in degree at most $n$.
On $D^{t+1}q$ the commuting operators $D^{h-t-1}$ and $-lU(D)^{-1}V(D)$ agree, so their powers of order $e$ agree and vanish there, even for $h=t+1$.
The resulting differentiation order is at most $4r$, below both residues $l+t-j$ for $j=r,r+1$.
Each differentiated monomial has its own degree and its falling factorial is a unit at the two indices, recovering the full $l^e$.

The distinct monic factor product has degree $s$ and nonzero constant term bounded by $C^s$ with the same prime divisors as $w(0)$.
The omitted large powers cost $O(s)$ in logarithms.
The factorial floor differences cost at most $\log n$ per prime.
Summing the central binomial estimate over dyadic intervals gives $\sum_{l\le x}\log l=O(x)$ over primes and hence $\pi(x)=O(x/\log x)$ by splitting at $\sqrt{x}$.
This gives the first loss $O(r)$.

For fixed $\epsilon>0$ and $l\in[\epsilon r,10r]$ the exceptional powers have exponents two through four.
The rounding error for $n/x^m$ is at most $25r/x^m=O_\epsilon(1/r)$.
Rolle identifies the leading coefficient on $k+1$ nodes with the derivative of order $k$ divided by $k!$ at an intermediate point.
At separation $\sqrt L$ the Lagrange denominators give perturbation $O_\epsilon(1/(rL^{k/2}))$.
Relative to $M/r^k$ the three bounds have exponents $-1/128,-1/224,-1/24$ in $r$.
Multiplying the upper bounds for $M/r^k$ by $L^{k(k+1)/2}$ gives exponents $-1/64,-1/56,-1/3$.
The rounded leading coefficient times the integer Vandermonde would therefore be a nonzero integer of modulus below one.
A maximal separated set covers the qualifying nodes in each piece by at most $k$ intervals of radius $\sqrt L$.
The total count $O_\epsilon(r^{1-1/128})$ costs $o(r)$ even with the logarithmic factor.

For the retained primes, counting multiples through $25r$ gives v4 (5), and subtraction of the valuation of $r!$ gives $z>t$ and binomial valuation one.
The coefficient ratio has valuation $-1$ exactly for residues $x,y>t$ with $x+y\le l+t$, including equality.
With $W=l-t-1$ this gives $v+v'<W<l$.
Multiplication by $l/u_k$ at $k=ml+2(t+1)+v_0\le r+1+l+t<25r$ isolates exactly $v+v'=v_0$ and block sum $m$, proving v4 (6).

When $s=o(r)$ the primes dividing $w(0)$ cost $O_\epsilon(s)$ in this range.
The product of the discarded primes with $l-z\le D_0$ divides $\binom{r+D_0}{D_0}$ because each divides a numerator factor and exceeds $D_0$.
Its logarithm is $o(r)$.
For the remaining primes at most $s$ distinct reduced roots occur and zero is absent.
A gap of length $s$ in $A_0$ either kills the constant term or separates the equation for the leading part $H_1$ at degree $r-t-1$.
Its logarithmic derivative would be regular at zero, requiring an order divisible by $l$ in $[r-t,r]$, impossible since $z>t$.
This argument permits multiplicities at least $l$.
With $v=\operatorname{ord}_0 A_0<s$, the terms involving earlier blocks at step $m$ have order at least $W-mv$, giving $\operatorname{ord}_0 B_m\ge W-(m+1)v$.
Neither target residue wraps, and $l-(j\bmod l)>(m+1)v$ puts both positions strictly below the guaranteed order.
The remaining loss below $\epsilon r$ divided by $r$ has limit superior $O(\epsilon)$.
Sending $\epsilon$ to zero last proves the second lower bound.

The extra nearest-integer shift of $q$ is used only for the coefficient comparison.
Minimality of $r$ bounds the new zero multiplicity by $n-r$.
If both coefficients vanished, zero would be a multiple root after $n-r-1$ derivatives, forcing multiplicity at least $n-r+1$ originally.
For the nonzero index $j$, the circle estimate follows from $\log|1-yZ|\le-\Re(yZ)+|yZ|^2/2$.
The first radius gives $nbu\le j$ and $nu^2\le j$.
Replacing $\log\binom nr$ by $j\log(n/j)+j$ costs $O(r^2/n+\log n)=o(r)$.
The first lower bound then keeps $b_0$ away from zero, hence also $b$ since $j/n\to0$.
Now $nu^2=o(r)$ and $b\le1/2$ yields the loss $r\log2$ in v4 (10), including ties.

Returning to the opposite shifts, the mean of $p$ tends to zero and the limiting law of $q$ is supported on $[-2,2]$.
Its mean stays separated from the integers, so the singleton argument forces positive variance $V$ and mean $m\in(-2,2)$.
If the top entry of $p$ approached $2-m$, averaging the remaining entries to $c_n\to0$ would keep the largest output root at most $2+o(1)$.
At fixed $t>2$ the modified output and $q(t-c_n)$ are eventually positive, with the shifted poles a common positive distance from $t$.
Their quotient gives $(2-m)\int(t-y)^{-1}d\nu(y)\le1$ in the limit.
Expansion about $m$ cancels the linear term, and $t-y\le t+2$ gives a lower bound tending to $1+V/(4(2-m))$ as $t\downarrow2$.
The strict upper margin and the original lower bound confine $p$ to an interval of length $4c<4$ along this subsequence.
The distinct-root determinant has modulus at least one by integrality of its squared value.
The translated monic Chebyshev columns preserve the determinant and have norms at most $2\sqrt s\,c^j$ in degree $j$, with constant column norm $\sqrt s$.
Orthogonalizing the columns does not increase these lengths, so their product forces $s$ bounded.
The second lower bound now contradicts v4 (10).
This excludes every such subsequence and gives $r=1$ eventually.

### Rank one and the two gaps

A sequence of integral outputs with $2<\rho(F)\to2$ has an increasing degree subsequence by bounded coefficients in fixed degree.
After reflection and extraction the unique exceptional entry is a fixed positive integer $a$.
The derivative formula gives $F=q-aq'/n$, and the reversed monic denominator has constant term one, giving integral $a\int X^j\,d\nu_n$ for every $j\ge0$.
A root of $q$ of multiplicity $e$ retains exactly $e-1$ copies in $F$.
Strict decrease between poles gives one simple crossing in each gap and one above the largest pole.
These counts give a distribution function difference at most $1/n$, including at jumps.
The common subsequential limit is supported on $[-2,2]$.
For fixed $t>2$ the poles eventually lie below $(t+2)/2$, so bounded continuous extension of the kernel gives $aG_\nu(t)\le1$.
The arcsine transform $1/\sqrt{t^2-4}$ diverges as $t\downarrow2$, leaving only the atomic part of v2 (5).

I also checked the earlier shortcut to a gap in total measure.
In the rank-one argument for v3 (2), a sequence with positive total measure tending to zero gives roots of monic irreducible lift factors $H$ of height $m(H)/\deg H\le m(P)/\deg H\to0$.
Growing degree gives strictness in dimension one since proper algebraic subgroups are finite.
The published Bil97 Theorem 1.1 applies to the full conjugate probabilities and bounded continuous tests composed with $\Re(z+z^{-1})$.
The same degree cutoff argument gives the mixture in v3 (12).
For the spectral conclusion v5 uses the discriminant proof above, which needs only uniform control of individual root moduli.

For the atomic limit the integer moments persist by compactness.
By the pigeonhole principle the fractional parts of two multiples of the normalized angle vector with different indices lie in a common sufficiently small cube.
The positive difference $j$ of their indices is fixed before returning to the sequence.
The selected and omitted masses each contribute less than $1/2$ to $a\int(2-H_j)\,d\nu$.
This nonnegative integer vanishes, and the squared test on the original lists gives nonnegative integers tending to zero.
Thus every root eventually satisfies $H_j(x)=2$, even a possible isolated lower outlier.
Writing $x=z+z^{-1}$ gives $(z^j-1)^2=0$.
The monic integer quotient $F/(q/Q)$ has bounded degree and bounded roots, hence finitely many possibilities.
Every exterior root must occur in that quotient, contradicting convergence to two from above.
The finite set may depend on the chosen subsequence, which suffices for absolute separation.

The expansion $L=\sum_j f_j Z^j(1+Z^2)^{n-j}$ recovers each $cf_j$ integrally in increasing degree from $cL$.
Its leading coefficient after scaling is $c$, a nonzero integer.
Each trace occurrence contributes a quadratic with two roots of modulus one for $|x|\le2$, coincident at the endpoints, and exterior modulus $(|x|+\sqrt{x^2-4})/2$ otherwise.
This proves (2) and gives (3) with the stated minimum of $\log 2$ and $\operatorname{arcosh}(1+\epsilon/2)$, covering both signs and initially nonintegral $F$.

### Necessity and sufficiency at zero

Infinitely many exceptions in unbounded degree to rank one or to the lower bound $-2$ on the normalized second list would contradict the preceding subsequence arguments, which still apply when $\rho(F)\le2$.
The rightmost crossing excludes a pole at two and yields $aG_n(2)\le1$ with equality allowed.
Nonscalarity gives $G_n(2)>1/4$ even if $-2$ occurs repeatedly, so $1\le a\le3$.

For fixed $q$ the roots of $Z^n q(Z+Z^{-1})$ have modulus one.
The monic polynomials on their positive powers have integral coefficients by symmetry and bounded coefficients by the fixed degree and unit modulus.
Their combined root set is finite, so every nonzero lifted root has two equal powers and is torsion.
Cyclotomic irreducibility makes the primitive roots a single conjugacy class, with pairs under inversion giving the same trace except for the singleton at order two.
Rationality fixes the multiplicities within each class.
For $R_l$ the ratios of the first and second derivatives to the value at one are $(l-1)/2$ and $(l-1)(l-2)/3$.
Logarithmic differentiation gives $(l^2-1)/12$ over all nonidentity roots.
Inclusion and exclusion cancels the constant and leaves $l^2\prod_{p\mid l}(1-p^{-2})/12$ for exact order $l$.
Division by $\varphi(l)$ gives (8), including $1/4$ at order two.
Hence $a\sum l s_l\le12$.
Orders through 48 divide $J$, and the remaining contribution to the integer test at $J$ is at most $4a\sum_{l\ge49}s_l\le48/49$.
Its vanishing forces each order to divide $J$.
The test is valid even for $J>n$.

Conversely, class invariance and algebraic integrality give monic integral $q,Q$ and $q/Q$ with the prescribed positive multiplicities.
For $d=|S|$ the polynomial part of $Q(1-aG_n)$ uses exactly the terms through $X^{-d}$ of the second factor.
These are integral by the moments through index $d-1$, giving the stated $U$ and integral $F$.
The upper test puts the final crossing at or below two, and interlacing puts every other root in the interval.
The bound $a2^j$ on the integer moments and invertibility of the Vandermonde on the distinct traces leave finitely many weights for each of finitely many $a,S$.
All the normalizing operations are reversible.

For $a=1$ and equal weights at $1,-1$ the derivative of $(X^2-1)^{n/2}$ gives exactly the displayed even-degree example.
For $a=2$ and weights $2/3,1/3$ at $-2,1$ the moments are $2,-2$ at indices zero and one and the upper test is an equality.
Here $U=(X-2)(X+1)$, so $n=9$ gives five copies of $-2$ in $F$ and one of $2$.
This checks odd degree, repeated endpoints after lifting and the equality case.
A scalar input $X^n$ returns $q$, explaining its exclusion.

### Source evidence and limits

I accept MSS15 arXiv v2, Definition 1.1 and Theorem 1.3, for the signed formula and real-root preservation under all real replacements.
Den09 arXiv v1 supplies the total natural logarithm with multiplicities and leading coefficient.
The separate height convention in Bil97 gives the degree division above.
I checked the disk hypotheses of Sha23, the content argument of Hun74 over the integers, affine rescaling for Enc26 and the two sufficiently large arguments of Dus10 Theorem 6.11.
The Nat26 basis formula applies at distinct integer nodes regardless of spacing.
Mil22 Theorem 5.10 applies over the rationals at every order used here.
AP16 and Bel06 give conventions and comparisons for the locally derived transform and atom arguments.
The indexing issue in AP16 (2.9) has no effect on the direct integral calculation.
I used the cited local inspections at their recorded depths without reopening the original papers, auditing their proofs or repeating the numerical verification behind Dus10.

The power argument in v5 proves the unit-circle case of Kronecker's theorem directly.
I found no checked attribution for this classical result in the permitted passages.
The remaining bibliographic check is to identify a matching source and precise locator for that implication.
The local proof supplies the implication in full.

Additivity transfers the bound to a factor carrying the whole measure when the omitted factors have zero measure.
The argument supplies no bound for an arbitrary factor when the complement has positive measure.
This review covers only the stated two-input construction and makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction scope](../../claims/Yin_C_G1003_v5.md#origin) | I checked the unrestricted initial ranges and the scalar exception. |
| [Finding](#finding) | [Two gaps and the zero family](../../claims/Yin_C_G1003_v5.md#statement) | I checked (1)–(6), the quantifiers on degree and scaling and the example. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G1003_v5.md#chain) | I checked the minimizing integer multiplicity and the passage from v2 through v4 to rank one. |
| [Finding](#finding) | [Spectral separation](../../claims/Yin_C_G1003_v5.md#support) | I checked (7), the atomic limit, exact support, the finite quotient and both rescaling cases. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1003_v5.md#catalogue) | I checked the lower outlier exclusion, (8), the order-two fiber and the test at the common multiple. |
| [Finding](#finding) | [Finite description](../../claims/Yin_C_G1003_v5.md#weights) | I checked necessity, sufficiency, equality, parity, finiteness and the factor limitation. |
| [Finding](#finding) | [v2 concentration](../../claims/Yin_C_G1003_v2.md#statement) | I checked (1) and (2) for arbitrary means and real-rooted integral inputs. |
| [Finding](#finding) | [v2 extremes](../../claims/Yin_C_G1003_v2.md#bounds) | I checked the pencil, pair averaging, reflection, means and opposite shifts. |
| [Finding](#finding) | [v2 integral limits](../../claims/Yin_C_G1003_v2.md#integer) | I checked exact concentration and the discriminant decomposition in (5). |
| [Finding](#finding) | [v2 inverse transforms](../../claims/Yin_C_G1003_v2.md#transform) | I checked the truncation, limiting integral and inverse branch in (6)–(7). |
| [Finding](#finding) | [v2 atoms](../../claims/Yin_C_G1003_v2.md#analytic) | I checked the holomorphic fixed point, (8) and the mass outside the atoms. |
| [Finding](#finding) | [v2 endpoints](../../claims/Yin_C_G1003_v2.md#edges) | I checked real extension, exclusion of support, divergence and both mass identities. |
| [Finding](#finding) | [v2 prime obstruction](../../claims/Yin_C_G1003_v2.md#prime) | I checked the reduced multiplicities, logarithmic derivative and surviving coefficient. |
| [Finding](#finding) | [v2 conclusion](../../claims/Yin_C_G1003_v2.md#conclusion) | I checked the subsequence argument for (2) and the bounded translations. |
| [Finding](#finding) | [v3 rank hypotheses](../../claims/Yin_C_G1003_v3.md#statement) | I checked (1)–(4) for a bounded pair with nonscalar second list. |
| [Finding](#finding) | [v3 lift](../../claims/Yin_C_G1003_v3.md#lift) | I checked the derivative weights, triangular recovery and quadratic costs. |
| [Finding](#finding) | [v3 rank one](../../claims/Yin_C_G1003_v3.md#interlace) | I checked the signed perturbation, all moments, multiplicities and fixed exterior tests. |
| [Finding](#finding) | [v3 orbit limit](../../claims/Yin_C_G1003_v3.md#orbits) | I checked the total-measure shortcut at its shrinking-measure scope. |
| [Finding](#finding) | [v3 support](../../claims/Yin_C_G1003_v3.md#support) | I checked the simultaneous approximation, squared test and bounded quotient. |
| [Finding](#finding) | [v3 higher derivatives](../../claims/Yin_C_G1003_v3.md#moments) | I checked (13)–(14), the first nonzero index and the coprime multipliers. |
| [Finding](#finding) | [v3 degree bounds](../../claims/Yin_C_G1003_v3.md#bounds) | I checked the centered divisibility and both powers of the rank. |
| [Finding](#finding) | [v4 simultaneous hypotheses](../../claims/Yin_C_G1003_v4.md#statement) | I checked the growing minimum, polynomial degree bound and both coefficient estimates. |
| [Finding](#finding) | [v4 large primes](../../claims/Yin_C_G1003_v4.md#large) | I checked the commuting operators, full valuations and logarithmic losses. |
| [Finding](#finding) | [v4 higher powers](../../claims/Yin_C_G1003_v4.md#powers) | I checked all three interpolation scales and the count of discarded primes. |
| [Finding](#finding) | [v4 residue blocks](../../claims/Yin_C_G1003_v4.md#carry) | I checked the exact negative valuation range, block indices and truncation. |
| [Finding](#finding) | [v4 first block](../../claims/Yin_C_G1003_v4.md#first) | I checked the residue at zero, induction for the other list and both coefficient positions. |
| [Finding](#finding) | [v4 translation](../../claims/Yin_C_G1003_v4.md#mean) | I checked the nonzero coefficient, both circle bounds and the nearest-integer shift. |
| [Finding](#finding) | [v4 strict endpoint](../../claims/Yin_C_G1003_v4.md#edge) | I checked the variance correction and the distinct-root determinant bound. |
| [Finding](#finding) | [v1 conventions](../../claims/Yin_C_G1003_v1.md#statement) | I checked the order of the inputs and the scope of the centered variance calculation. |
| [Finding](#finding) | [v1 ordered labels](../../claims/Yin_C_G1003_v1.md#coefficients) | I checked the factorial normalization and expansion with repetitions. |
| [Finding](#finding) | [v1 variance](../../claims/Yin_C_G1003_v1.md#variance) | I checked the common divisor argument reused with the new root bound. |
| [Finding](#finding) | [v1 triangular comparison](../../claims/Yin_C_G1003_v1.md#gap) | I checked the coefficient and quadratic identities for the whole lift. |
| [Finding](#finding) | [C904 v341](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the two pointwise distance inequalities used in v2. |
| [Finding](#finding) | [C345 v952](../../claims/Yin_C_G0345_v952.md#statement) | I checked only the lift convention and Chebyshev recurrence. |
| [Finding](#finding) | [L460 v1](../../ledger/Yin_L_G0460_v1.md#lehmer-use-and-missing-transfer) | I compared (11) with the direct quadratic identity used in v1. |
| [Finding](#finding) | [MSS15 formula](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I matched Definition 1.1 and (A) to the ordinary signed coefficients. |
| [Finding](#finding) | [MSS15 inspection](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked statement coverage of Theorem 1.3 for all real changes of either list. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, leading coefficient, repetitions and unit roots. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for primitive factors over the integers and monic normalization. |
| [Finding](#finding) | [Mil22 conjugacy](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 for the full rational primitive class. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict boundary separation and multiplicities for root limits and the fixed point. |
| [Finding](#finding) | [Enc26 approximation](../literature/Enc26/readme.md#uniform) | I checked the passage from trace moments to continuous tests on a compact interval. |
| [Finding](#finding) | [Dus10 primes](../literature/Dus10/readme.md#weighted) | I checked the weighted bounds of Theorem 6.11 for a fixed proportional interval. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked the distinct-node basis from DLMF 3.3.1–3.3.2 at the three scales. |
| [Finding](#finding) | [AP16 convention](../literature/AP16/Yin_U001.md#transforms) | I checked the kernel sign and the compositional inverse at infinity. |
| [Finding](#finding) | [AP16 comparison](../literature/AP16/Yin_U001.md#indexing) | I checked the limited role of the cumulant results and the issue in (2.9). |
| [Finding](#finding) | [Bel06 notation](../literature/Bel06/Yin_U001.md#real-line) | I compared the reciprocal transform with the convention in v2. |
| [Finding](#finding) | [Bel06 system](../literature/Bel06/Yin_U001.md#subordination) | I compared the locally verified system with Theorem 2.16. |
| [Finding](#finding) | [Bel06 qualitative result](../literature/Bel06/Yin_U001.md#continuous) | I checked the nonpoint hypotheses of Theorem 4.1 (2) as context. |
| [Finding](#finding) | [Bil97 orbits](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked strictness, height, full orbits and weak tests in the v3 shortcut. |
| [Finding](#finding) | [Bil97 inspection](../literature/Bil97/Yin_U001.md#bil97-u001) | I checked the published edition and recorded depth for Theorem 1.1. |
| [Finding](#finding) | [R2962](Yin_R_G2962_v1.md#finding) | I compared the v1 coefficient, variance and lift bindings after my initial checks. |
| [Finding](#finding) | [R2963](Yin_R_G2963_v1.md#finding) | I compared the v2 concentration, transform and endpoint findings with their bindings. |
| [Finding](#finding) | [R2965](Yin_R_G2965_v1.md#finding) | I compared the v3 bounded-rank and degree findings with their bindings. |
| [Finding](#finding) | [R2966](Yin_R_G2966_v1.md#finding) | I compared both coefficient estimates and the growing-range exclusion with their bindings. |
