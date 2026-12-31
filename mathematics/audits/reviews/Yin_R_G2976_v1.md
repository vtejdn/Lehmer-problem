---
author: Yin
---

# Independent review of the parameter bound in C980 v15

## Finding

At 2026-12-30T23:02 UTC I completed this review as an isolated agent for Sheng Yin.
I had no role in developing the proof.
I checked the entire working version of [C980 v15](../../claims/Yin_C_G0980_v15.md#statement) with SHA-256 `5637DA34C0A1AC0C142B9C3CAD68A56A0699A45A0C456EEFE94B18B2F2E0A447`.
The delegation supplied the scope, project context and fixed input.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input decisions, selected review passages and local source evidence.
I used no development dialogue or author defense.

I found no mathematical gap in (1)–(17), the trial or the stated limits.
The argument proves the existence of an absolute $\eta>0$ with $\lambda\ge 1+\eta$ for every integral output in (1), including repeated real parameters and independently varying positive delays.
The estimate $m(P)\le\operatorname{arcosh}\lambda$ gives no positive lower bound on $m(P)$ from this separation.
This finding covers the intermediate claim only.

### Measure and multiplicity

The factorization of $A$ follows by taking the reciprocals of its real zeros and using $A(0)=1$.
Since $\ell>0$, reversal of $Q$ to degree $N$ supplies the leading coefficient one and leaves the constant coefficient one.
The sign at one and monicity give a real zero above one.
For $u=z^k$, $v=z^\ell A^*/A$ and $\tau=\operatorname{arcosh}\lambda$, I checked the decomposition of $P/A$ in C980 v1.
Cauchy–Schwarz gives a factor $\sqrt{2\lambda-2\Re u}=e^{\tau/2}|1-e^{-\tau}u|$ and the corresponding factor for $v$ on the circle.
Both functions $u,v$ vanish at zero and have modulus at most one throughout the disk.
Thus $A$ and the two factors inside absolute values have zero logarithmic means by centered Jensen, and boundary zeros of $P$ have integrable logarithms.
This proves (3) for the total measure, including the empty product.

The numerator of the circle quotient has $\ell+D$ interior zeros and its denominator has $k$, with no boundary zeros.
Common interior factors cancel equally in these counts.
At a circle zero of order $j$, the local argument relative to $-1$ has a nonzero leading term of order $j$ because $1+W=P/Q$ for the circle quotient $W$.
A nearby regular value counts one oriented passage for odd $j$ and zero net passages for even $j$.
Thus $N-2k\le N-r+1$ when $r>0$, which suffices through $k=4$ even if the winding number is nonpositive.

For $k\ge5$ the factor $A(z)(z^k-\lambda)$ is nonzero at $-1$ and I verified $P=A(z)(z^k-\lambda)(v-u)$ with $u=-B_{1/\lambda}(z^k)$ in the notation of (5).
Contact of order at least ten makes the angular derivative difference $O(t^9)$.
I obtained $|{-e^{it}}-a|^2=(1+a)^2-4ax$ and the sign $(-1)^k$ in the other squared distance.
The chain rule gives the multiplier $k$, and the $\ell$ unit parameters account for the delay.
As $x=t^2/4+O(t^4)$, the difference vanishes through $x^4$.
Its constant term gives the positive normalization $\sum p_i=kp$.

Eliminating the component in $e^\perp$ gives the term $-x^2w^{\mathsf T}(I+xJ)^{-1}w$ in (6), also valid when the complement has dimension zero.
The recurrence for $g$ gives the successive coefficient ratios $-b$, $-2(k^2-4)/15$ and $-(k^2-9)/14$ in $f_k$ starting at degree one.
They reproduce $-k^2b,k^2c,-k^2d$ in degrees two through four.
For odd $k$ the required squared norm $ab$ is negative.
For even $k$, the squared norms $ab,ad$ and inner product $ac$ of $w,Jw$ require $c^2\le bd$.
The ratio $28(k^2-4)/(15(k^2-9))$ exceeds one, proving $r\le9$ uniformly.

### Integer moments and the order of the estimates

Failure of separation permits integral outputs with $\lambda\to1^+$.
The nonzero integer $P(1)$ forces (7), so $D\to\infty$ even if both delays grow.
Reciprocity and the full root sum give both radial bounds with $\mu\to0$.
The series $1/P$ has integer coefficients since $P(0)=1$, so $-zP'/P$ supplies integer inverse power sums with multiplicities.
In (8) the logarithm of $1-\lambda z^k$ contributes $k\lambda^{j/k}$ exactly when $k$ divides $j$.
On the closed quarter disk the denominator of $W$ stays away from zero and $(1/4)(7/4)/(5/8)=7/10$ bounds its modulus.
The logarithm series and coefficient integral therefore give the factor $(7/3)j4^j$ with exact vanishing below $\ell$.

The exponents in $T$ are $4qs+2qh$ for $0\le h\le2s$, with absolute coefficient sum $4^s$.
At $k\le8s$ they all contribute to the binomial term and give $k[\lambda^2(1-\lambda^2)]^{2s}$.
At $k>8s$ they all lie below $k$.
The remaining terms are strictly positive once $D\ge1$, and $(D+8s)16^{-s}\to0$.
Consequently $\ell>J$ would place an integer strictly between zero and one.
If $k>D+\ell$, only $-\lambda z^\ell A^*$ contributes at degree $D+\ell$, contradicting integrality.
These two deductions give $N\le3D$ before any estimate requiring that comparison.

The parity formula gives precisely the asserted zeros at $-1$.
Monic division by $(z+1)^r$ preserves integrality, and exact order makes the Taylor coefficient $E_-$ a nonzero integer even when $r=0$.
Each endpoint product bounds the number of nearby roots by its degree times $\log3/\log(3/\delta)$ after removing the exact zeros.
Restoring $r$ costs at most nine roots.
Away from both neighborhoods the geometric sum has denominator $M(\alpha^2-1)$ of modulus at least $M\delta^2$.
Taking the limit with $\delta,M$ fixed removes $r/N$ and sends $e^{2M\mu}$ to one.
One may then fix a small $\delta$ and a large $M$ giving (14) below $1/24$.
For this fixed $M$, all contributing delays $k$ in (8) are at most $2M$ and the errors are bounded independently of $D$.
If half the parameters exceeded $u$ in modulus with $u^{2M}\ge1/2$, the normalized even moments would contribute at least $D/(4N)\ge1/12$.
Hence at least half the factors have the same absolute contraction bound $\rho<1$ on the quarter disk.

### Concentration and contradiction

The prefactor $4^sJ4^J$ has logarithm $O(\log^2(D+2))$, so $\rho^{D/2}$ gives (15) with an absolute exponential rate.
Now $I\to0$ forces $I=0$ eventually.
Each nonnegative summand of $B$ is at most $e^{-cD}$.
For $y=|a_i|^{2q}$ this bounds $\min(y,1-y)$ by $2e^{-cD/(2s)}$.
Taking a $2q$-th root on the small side and using $1-|a_i|\le1-y$ on the other gives (16) uniformly since $q\le8s$.

Multiplication by $A(1)$ makes each paired constant coefficient have modulus $1-a_i^2$ for either summand.
At most $r$ small constants can be replaced by linear coefficients of modulus at most two.
The binomial count is $\binom{D+m}{r}\le N^r$ for each monomial shift $m$, and the scalar sum is at most five.
This gives (17) also for $r=0$.
Even one remaining factor $2E$ forces the upper bound for $|P(1)E_-|$ to vanish since $N\le3D$ and $r\le9$.
Its positive integer lower bound leaves at most nine exceptional parameters, whence $A(1)\le2^9e^{DE}$ contradicts (7).

### Trial and source scope

The trial's endpoint magnitude has derivative at least $2(1+1/n)^{n^2}\ge2^{n+1}$ on an interval of length $1/\log D$, so it attains an integer there.
I obtained $[z]P=n$ and the difference of $[z^2]P$ from the integer $n^2/2-1$ as $1-\lambda^2/2-(n+\lambda)^2/(2D)-\lambda b^D$.
This tends to zero from below.
Differentiating the reversal at $-1$ gives $(3+2\lambda)(1-b)^D+(1+\lambda)D(1-b)^{D-1}$ for even $D$.
Adding the derivative of $Q$ gives the displayed positive derivative tending to zero, so the simple zero yields a second failure of integrality.

For fixed $j$, the reversal contributes $O_j(D^j b^{D-j})$, leaving the leading asymptotic $n^j/j!$ and growing support.
Equation (8) applies to these real data and gives $S_j/N\to0$.
The radial replacement error is at most $e^{j\mu}-1$, and the conjugate modes give both Fourier signs.
The normalized Fejér kernel has mass one and is $O(1/h)$ away from the origin, which gives the claimed uniform approximation and angular convergence.
Real parameters are essential to the positivity argument, since for small $t>0$ and $a=t e^{i\pi/(4qs)}$ the conjugate pair contributes $2\Re T(a)\sim-2t^{4qs}$ for fixed $q,s$.

I found the cited source evidence adequate for these uses.
I accepted the one-variable formula in Den09, Section 1, and the centered Jensen formula in Hay59, Part I, Section 1.2, corollary (1.2), for the uses recorded below.
The Fejér formula in DTU17 v3, Section 2.1, page 15, uses index $h-1$ and angle $2\pi x$.
I checked the local argument directly and reused the recorded edition and passage checks without reopening the original publications or auditing their full proofs.
The earlier reviews supply context for the input selections only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0980_v15.md#origin) | I checked the construction and the comparison with the earlier equal-delay test. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0980_v15.md#statement) | I checked the full parameter range, reciprocity, the total measure estimate and the uniform implication. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0980_v15.md#crossing) | I checked the signed count for small delays and the angular expansions at minus one through degree four in the new variable. |
| [Finding](#finding) | [Schur complement](../../claims/Yin_C_G0980_v15.md#schur) | I checked normalization, the recurrence, the three inner products and both parity obstructions. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0980_v15.md#moments) | I checked the integer series, radial bounds and uniform analytic error including the initial zero range. |
| [Finding](#finding) | [Integer test](../../claims/Yin_C_G0980_v15.md#test) | I checked both choices of exponent, positivity, decay and the two delay restrictions. |
| [Finding](#finding) | [Endpoint counts](../../claims/Yin_C_G0980_v15.md#endpoints) | I checked the nonzero integer evaluations, multiplicities and fixed even averages in the required limit order. |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_G0980_v15.md#small) | I checked exponential accuracy up to the growing degree and the uniform alternatives for every parameter. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G0980_v15.md#product) | I checked coefficient pairing, the binomial count and the final contradiction with the value at one. |
| [Finding](#finding) | [Trial](../../claims/Yin_C_G0980_v15.md#trial) | I checked parameter selection, both integrality failures, support growth and angular convergence. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0980_v15.md#limits) | I checked the direction of the measure inequality and the obstruction to using nonreal factors. |
| [Finding](#finding) | [C980 v1 construction](../../claims/Yin_C_G0980_v1.md#construction) | I checked (1)–(2) for arbitrary positive delays, real stable input and the real trial. |
| [Finding](#finding) | [C980 v1 comparison](../../claims/Yin_C_G0980_v1.md#folding) | I checked the equal-delay and arithmetic restrictions as historical context only. |
| [Finding](#finding) | [C980 v2 crossing](../../claims/Yin_C_G0980_v2.md#crossing) | I checked (5)–(6) for the real summand with no circle zero and arbitrary contact order. |
| [Finding](#finding) | [C980 v9 derivative](../../claims/Yin_C_G0980_v9.md#rational) | I checked the angular derivative of one disk factor directly, independently of the rational realization. |
| [Finding](#finding) | [C961 v1 local count](../../claims/Yin_C_G0961_v1.md#crossings) | I checked the local odd and even contributions underlying C980 v2 without using its special exterior root count. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Section 1 convention, log integrability and one-variable root formula in the preprint v1. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered mean and boundary zero treatment recorded for the TIFR electronic edition, printed pages 1–4. |
| [Finding](#finding) | [DTU17 edition](../literature/DTU17/readme.md#edition) | I checked the recorded one-dimensional kernel, index and angle normalization for the trial. |
| [Finding](#finding) | [S58 construction](../../strategies/Yin_S_G0058.md#stable) | I checked the origin of the stable factor proposal as context only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the named decision solely to identify the stated research setting. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope of the bound with the unrestricted question without assessing completion. |
| [Finding](#finding) | [R2682](Yin_R_G2682_v1.md#finding) | I checked the earlier coverage of the measure estimate and the two source interfaces. |
| [Finding](#finding) | [R2683](Yin_R_G2683_v1.md#finding) | I checked the earlier coverage of the signed count in C980 v2. |
| [Finding](#finding) | [R2690](Yin_R_G2690_v1.md#finding) | I checked the earlier use of the positive angular derivative in C980 v9. |
| [Finding](#finding) | [R2481](Yin_R_G2481_v1.md#finding) | I checked the earlier scope of the signed crossing argument cited by C980 v2. |
