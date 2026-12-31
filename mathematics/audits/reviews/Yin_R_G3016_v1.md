---
author: Yin
---

# Independent review of short recurrences for cyclotomic power sums of squarefree period

## Finding

I found no mathematical gap in the full argument of [C1004 v28](../../claims/Yin_C_G1004_v28.md#statement) for the finite criterion, the rational approximation consequence and the boundary example.
I reviewed the working file on 2026-12-31T02:38 UTC for Sheng Yin as an isolated Codex delegate with no role in developing the proof.
The SHA-256 digest of the complete file was `B59219F5A1A5825A03D7AE00CF0546AFEEA46E2CF04E3FF6BF249773D1D143AE`.
The delegation supplied the Task scope and earlier adoption metadata.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then checked the applicable input decisions and source evidence and compared the relevant parts of R3009 on v22.
I reached the conclusions below by checking the arguments directly.

### The zero list and uniqueness

The sum of the $j$-th powers of all $l$-th roots equals $l$ for $l\mid j$ and zero otherwise.
Inclusion and exclusion therefore gives $c_m(j)=\sum_{l\mid(m,j)}l\mu(m/l)$, where $\mu$ is the Möbius function.
Thus $S_j$ depends only on $(j,M)$, including at zero and negative indices.
In (6) the inverse has factor $1/M$ and the negative exponent by orthogonality.
For a list vanishing through $N$, a nonzero transform value at $j$ requires $g=(j,M)>N$, whence $M/g<1/\rho<B$.
Squarefreeness gives $M/g\mid b$, so inverse transformation gives period $b$ in $x$.
Choosing the coordinates of $x$ to be one at primes of $m$ and zero at the remaining primes of $M$ realizes order $m$ with residue modulo $b$ determined by $(m,b)$.
Conversely $(M/(x,M),b)=b/(x,b)$, so summing the $M/b$ lifts gives exactly (7) and the upper index $\lfloor Nb/M\rfloor$ in (2).
This includes an empty reduced test and the case $N\ge M$, where inversion forces all zero-list weights to vanish.

For (2) the residual sum has precisely $h$ distinct nonzero bases and $2h\le 2\eta M\le N$.
Applying an annihilator of degree at most $h$ leaves at least $h$ consecutive samples with each coefficient multiplied by the polynomial evaluated at its base.
The starting powers are nonzero column factors in the Vandermonde matrix, so every such value must vanish.
The monic cyclotomic product in (3) attains degree $h$ over $\mathbb Q$ and is unique.
Two residual sums have at most $2\eta M$ bases in their difference, so the same argument identifies their coefficients and hence all $z_u$ by taking $m=u$.
For $r=0$ one may remove $a$ itself, and the empty product is one.
For $M=1$ the short range forces $r=0$.
When $W=0$ all weights are equal, and the sum vanishes until the first multiple of $M$.
If that sample is present and nonzero, no order below $M$ can predict it from the preceding zeros.

### Recovering the projected sequence

For $r\ge1$ in the short range, $\ell\le p$ gives $\rho H\ge16K^2r$.
Hence $L\ge\rho H-1\ge\rho H/2\ge8K^2r\ge4K^2(r+1)$ and $L\ge3H/B$.
In particular $H/p>r$, $2H/p\le L$ and $pr\le L$.
After writing $f=X^v g$, the recurrence for $g$ holds at all starting indices from $v+1$ through $N-\deg g$.
There are enough data for extension in both directions since $N\ge r$ and both end coefficients of $g$ are nonzero.
For $g=1$ the tail vanishes.
The shift span of the extension $T$ has dimension at most $\deg g$.
In particular $U_j=T_{\ell j}=S_{\ell j}=F_j$ for $r<j\le L$ since $r<\ell j\le N$.
Restricting to any arithmetic progression maps shifts to a space of dimension at most $r$, including for negative steps.
For a difference the bound is $2r$, and cancellation of a common bilateral shift in a shortest dependence gives a nonzero constant coefficient.
Thus $2r$ consecutive zeros propagate in both directions.

Because $p\nmid H$, the three indices on the left of (9) have the same gcd with $H$ as $j$.
The first comparison has $\lfloor L/p\rfloor-r$ samples.
The other two intervals for $pj$ each have length $L-r$ with one endpoint included, so each supplies at least $\lfloor(L-r)/p\rfloor$ consecutive indices.
The bounds on $H/p$ and $2H/p$ put those indices in $(r,L]$, and $K\ge p$ makes both counts at least $2r$.
This proves (9) globally.
The images $D_p E^{pi}U=E^iU$ span $\mathcal V$, so finite dimension forces $D_p(\mathcal V)=\mathcal V$ and a trivial kernel there.
The first two identities give $D_p(E^{-H}U-U)=0$, so $E^{-H}U=U$.
The third and first identities then give $U_j=U_{2H-pj}=U_{-pj}=U_{-j}$.
Repeated multiplication by $p$ takes every index from $1$ through $r$ into $(r,pr]$ while preserving both values.
In the resulting periodic expansion the first $s$ shifts are independent for $s$ nonzero coefficients by the Vandermonde determinant on their support.
Thus (10) holds with at most $r$ frequencies even when the initial recurrence allowed zero or repeated roots.

### Recovery outside the small denominators

Write $t=H/(j,H)$ and take $1\le k\le K$.
For $Q=(k,H)$, squarefreeness gives $(kQi,H)=(Qi,H)$, and $kQ\le K^2$ supplies at least $2r$ comparisons.
For $(k,t)=1$ every prime in $Q$ divides $j$, giving (12) on precisely the needed indices.
If a prime $q\mid t$ satisfies $B<q\le K$, write $a=H/q<L/3$.
The comparison of $i$ with $i+a$ preserves the gcd on every class avoiding zero at both endpoints modulo $q$.
There are at least $\lfloor(L-a)/q\rfloor\ge2r$ consecutive progression parameters in each such class by (8).
Since $q\nmid a$, exactly one vertex of the cycle of translates is divisible by $q$.
The remaining path contains $j$ and meets $[1,L]$ because that interval contains at least two representatives before the deletion.
Both sequences are constant on the path, proving agreement there.

Now suppose $t>B$ has no prime divisor in $(B,K]$.
Multiplication by $p^h$ preserves the reduced denominator $t$ of $x=j/H$.
If $x$ is within $1/J$ of a rational $v$ of denominator at most $B$, then $x\ne v$.
The first $h$ with $p^h|x-v|>1/J$ puts $x'=p^hx$ at distance at most $p/J$ from $p^hv$.
Every other rational of denominator at most $B$ is at distance at least $1/B^2-p/J>1/J$ from $x'$.
If no such $v$ exists, $h=0$ suffices.
Two of the $J+1$ fractional parts in $J$ intervals give $|e_0x'-a_0|\le1/J$ with $1\le e_0\le J$.
Reduction gives $|x'-a/e|\le1/(eJ)$ since $e\le e_0$, forcing $B<e\le J$ even for exact approximation.
The inverse of the numerator modulo $e$ already avoids all prime factors of $e$.
Imposing residue one at the other primes of $C$ gives a positive $k\le eC\le K$ coprime to $C$ and hence to $t$.
Since $ka\equiv1\pmod e$ and $kx'$ still has denominator $t$, its distance to the nearest integer is positive and at most $1/e+k/(eJ)\le1/e+C/J<2/B$.
Multiplication by $H$ gives a nonzero absolute residue at most $L$.
Periodicity, evenness, (9) and (12) recover the original value since each transformation preserves $F$ as well.
This proves (11) in both cases.

### Lifting and returning to the original observations

The fibers in (13) carry the unnormalized sum because $\zeta_M^\ell=\zeta_H$.
For $\ell=1$ the fiber is a singleton.
For $\ell=p$ exactly one lift is zero modulo $p$ and has order $m$, while the others have order $pm$.
A change of the second integer coordinate contributes at least $p-1>W$ in absolute value, which exceeds the largest possible change of the first coordinate and proves injectivity.
By (11) a nonzero difference requires $H/(j,H)\mid b$, so $w-u$ has period $b$ by inversion.
Each class contains $H/b\ge L/C\ge4K^2(r+1)/C>(p+1)r+1$ entries.
At most $r$ entries in total have nonzero $u$, so the constant in each class is an attained strict majority.
It gives a weight directly for $\ell=1$ and a unique pair with the prescribed assignment to lifts for $\ell=p$.
The resulting array has period $\ell b$ and differs from the original in at most $\ell r$ places.
Units preserve the projected values, permute the classes and preserve divisibility by $p$ when $\ell=p$.
They therefore preserve the reconstructed array and act transitively on each order by taking ratios at the nonzero prime coordinates.
This justifies the use of order weights $a_m^0$.

Summing over a class modulo $\ell b$ annihilates its contribution unless $H/b\mid j$.
Hence $V$ agrees with the data through $R=\min(N,H/b-1)\ge(\ell+1)r$.
If $s$ bases remain, $f(E)V$ has $R-r\ge\ell r\ge s$ consecutive zero samples, so Vandermonde uniqueness forces $f$ to vanish on all of them.
Monicity alone now propagates agreement through the full $N$, including observations beyond $M$.
Thus $S_j(a^0)=0$ throughout the required range.
The residual orders give a rational annihilator of degree $s$, so $r\le s$, and the distinct roots of $f$ give $s\le r$.
Consequently $h=s=r$, completing both directions of the criterion.
The residual integers have magnitude at most $W$ and are signs when nonzero in the binary case.

### Rational approximation and the last sample

The bounds $cM\le d\le WM$ give $M\to\infty$ and $\deg A+\deg D=o(M)$.
Eventually $N=n-1\ge\min(1,c\delta/2)M$ and $\deg A<n$.
Fixing the auxiliary choices for this lower bound and $W$ keeps $\eta$ positive and constant.
Since $P(0)=\pm1$ and $A(0)=P(0)D(0)\ne0$, the quotient $PD/A$ lies in $1+z^n\mathbb Q[[z]]$.
The operator $z\,d/dz$ preserves $(z^n)$, and expansion of the negative logarithmic derivative gives the inverse-root sums of $A$ minus those of $D$ through $n-1$, with $Q=1$ in v22.
Inversion permutes the primitive classes.
Coprimality prevents cancellation between the two root sets.
The monic squarefree part of the reciprocal of $AD$ gives a rational annihilator with degree $s\le\deg A+\deg D$, including degree zero.
Thus $r\le s=o(M)$, and $s+r\le N$ eventually identifies every signed multiplicity in (15) with (3).
The remaining integral leading coefficients have equal absolute values by the constant terms, and this common divisor of all coefficients is one by joint primitivity.
This proves (5) with both measures zero.

For the primorial example each new odd prime contributes a factor of at least two to $\varphi(M)$, and the geometric expansion of $M/\varphi(M)$ contains the harmonic sum through $Y$.
Hence $d/M\to1$ and $\varphi(M)=o(d)$.
The full sum over the $M$-th roots vanishes through $M-1$, leaving $-c_M$ and the unique shortest polynomial $\Phi_M$ from $2\varphi(M)$ through $M-1$ observations.
This covers $\lfloor\delta d\rfloor$ even at $\delta=1$.
At $N\ge M$, an order $k<d$ leaves $M-1-k\ge\varphi(M)$ initial comparisons, so it annihilates $-c_M$ everywhere.
At starting index $M-k$ the leading coefficient would force $S_M=-\varphi(M)$, contradicting $S_M=d$.
The polynomial $P$ attains order $d$.

### Sources and limits

I checked the local source records for Bell's factorization and integrality and Deninger's one-variable root formula, including unit-circle zeros.
The recorded inspection includes Bell's proof of Theorem 7.
I used the established root formula with natural logarithms, leading coefficient and multiplicities and made no fresh audit of the original sources or the proof of Jensen's formula.
The normalized-height issue in Den09 lies outside this use.
I found no missing source input at these interfaces.

For the v22 binary question $d\le M$ and eventually $\lfloor\delta d\rfloor\ge c\delta M/2$, so an order $o(d)$ forces only roots of unity even for growing sets of orders.
The constants give no uniform conclusion for vanishing $N/M$.
The pairs $(p-1,0)$ and $(0,1)$ both project to $p-1$ outside the diameter restriction.
This limits the recovery argument for unrestricted weights.
The review covers the stated intermediate result only.
The source of a long approximation on shrinking strict records and control of a general denominator remain open here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v28 origin](../../claims/Yin_C_G1004_v28.md#origin) | I checked the relationship to the primorial question and the earlier class bounds. |
| [Finding](#finding) | [C1004 v28 statement](../../claims/Yin_C_G1004_v28.md#statement) | I checked the finite equivalence, uniqueness, weight bounds and eventual factorization with all degree hypotheses. |
| [Finding](#finding) | [Zero lists](../../claims/Yin_C_G1004_v28.md#weights) | I checked the Fourier normalization, divisor parametrization, zero case and uniqueness for two residual lists. |
| [Finding](#finding) | [Full period](../../claims/Yin_C_G1004_v28.md#period) | I checked the scale bounds, bilateral extension, three comparison intervals, injectivity on the shift span and sparse Fourier expansion. |
| [Finding](#finding) | [Large denominators](../../claims/Yin_C_G1004_v28.md#residues) | I checked the restricted multiplier identity and the path obtained by removing the unique forbidden translate. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G1004_v28.md#approximation) | I checked the separation, reduced denominator, inverse congruences and transfer to an observed index. |
| [Finding](#finding) | [Projected weights](../../claims/Yin_C_G1004_v28.md#projection) | I checked both fiber sizes, integer injectivity, the majority count, lifting and invariance under units. |
| [Finding](#finding) | [Original list](../../claims/Yin_C_G1004_v28.md#return) | I checked the initial length, the exact number of roots and forward propagation for arbitrary observation length. |
| [Finding](#finding) | [Numerator and denominator](../../claims/Yin_C_G1004_v28.md#poles) | I checked the signed inverse roots, rational annihilator, scale comparison, scalar factors and measures. |
| [Finding](#finding) | [Primorial boundary](../../claims/Yin_C_G1004_v28.md#boundary) | I checked the totient estimates and the shortest orders on both sides of the sample at the period. |
| [Finding](#finding) | [Exclusion scope](../../claims/Yin_C_G1004_v28.md#limits) | I checked the binary specialization, the fixed density requirement and the collision outside the weight bound. |
| [Finding](#finding) | [C1004 v22 hypotheses](../../claims/Yin_C_G1004_v22.md#statement) | I checked the polynomial hypotheses for the logarithmic derivative and the scope of the earlier squarefree bound. |
| [Finding](#finding) | [C1004 v22 finite sums](../../claims/Yin_C_G1004_v22.md#sums) | I checked the divisor identity and uniqueness from consecutive values at distinct nonzero bases. |
| [Finding](#finding) | [C1004 v22 signed sums](../../claims/Yin_C_G1004_v22.md#prefix) | I checked the sign and range of the expansion with residual polynomial one and zero exponents omitted. |
| [Finding](#finding) | [C1004 v22 classes](../../claims/Yin_C_G1004_v22.md#patterns) | I checked the comparison with separate costs for each choice of divisor classes. |
| [Finding](#finding) | [C1004 v22 question](../../claims/Yin_C_G1004_v22.md#limits) | I matched the binary inputs, observation floor and convention for a shortest rational recurrence. |
| [Finding](#finding) | [C345 v140 divisor calculation](../../claims/Yin_C_G0345_v140.md#divisors) | I checked the inclusion and exclusion identity cited by v22 independently of the asymptotic estimates. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the recorded factorization on page 3 and integrality in Theorem 7 on page 6 of the 12 April 2017 notes. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded total logarithmic root formula from Section 1 on pages 1–2 of arXiv 0905.0604v1. |
| [Finding](#finding) | [C1004 v22 decision](../../claims/Yin_C_G1004_v22.md#decision-cyclotomic-inputs-and-periods) | I confirmed the fixed decision selects the two calculation sections used here. |
| [Finding](#finding) | [R3009 on v22](Yin_R_G3009_v1.md#finding) | I compared the prior scope on the divisor formula, uniqueness and signed sums after forming my findings. |
| [Finding](#finding) | [S71 denominator test](../../strategies/Yin_S_G0071.md#selected) | I checked the context of the primorial test with a growing number of orders. |
| [Finding](#finding) | [S71 general approximation](../../strategies/Yin_S_G0071.md#one-end) | I checked the distinction between the prescribed input and the outstanding approximation requirement. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited resumption as context for the intermediate review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and the unrestricted scope solely to delimit this finding. |
