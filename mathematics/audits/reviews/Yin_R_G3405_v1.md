---
author: Yin
---

# Independent review of the real model for power discriminants and interpolation

## Finding

At 2027-01-01T18:30 UTC I found no mathematical gap in the full argument of [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) for the stated real polynomials.
I checked the entire working file with SHA-256 `DDFDD9902E73915C6F4AC16A794E94BD9B04B6DB2D2FA54A3C042EEED5B4D809`.
The same choices of roots satisfy (1) and (3) at every positive integer power, satisfy (2) when $k\mu\le1$ and admit the interpolants in (4).
This finding concerns the intermediate claim only and makes no Task assessment.

Sheng Yin is the human record author.
I acted as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then checked the cited versions' decisions, the scope of the source inspections and the corresponding parts of R1890, R2921, R2283 and R3400 through R3403.
I derived the estimates below independently and used the earlier reviews only to compare the stated interfaces.

### Roots and ordered distances

Put $L=\log d$ and $\ell=1/2-3a$, so the stratum length is $\delta=\ell/b$.
Each pair contributes a monic real reciprocal quadratic with constant coefficient one.
Only $e^\mu$ contributes to the total logarithmic measure, and powering multiplies that contribution by $k$.
The real roots have distance at least $1-e^{-\mu}\ge\mu/2$ from one eventually, with $\mu/a=\sqrt d/L^{3/2}\to\infty$.
For the circle roots the chord bound gives at least $12a$.
The exceptional angle relations for torsion or collisions have probability zero, including $2t_i\in\mathbb Q$ within a pair and $t_i\pm t_j\in\mathbb Q$ between pairs.
Distinct moduli exclude torsion quotients involving the real roots.
These exclusions suffice for every power at once.

For ordered indices $i\ne j$ the four sign choices give two copies of each of $U_k(t_i-t_j)$ and $U_k(t_i+t_j)$.
The two orders within a conjugate pair give $2U_{2k}(t_i)$.
For one circle point, factoring $e^{k\mu}$ out of the exterior distance leaves the same modulus as the interior distance.
Counting signs and orders gives $4k\mu+8V_k(t_i)$ per pair.
The real pair contributes $2k\mu+2\log(1-e^{-2k\mu})$, so the total linear coefficient in (5) is $4n+2=2d-2$.

### Mean and the independent copies on the diagonal

Multiplication by any positive integer preserves Haar probability.
For radii in $[1/2,1]$ the squared distance in the candidate dominates half the squared unit chord, and smaller radii give distance at least $1/2$.
This bounds the fourth moments uniformly by integrability of the fourth power of the logarithm of the distance to the nearest integer.
The chord bound gives a tail of order $e^{-u}$ for $|U_k|>u$ above $\log 2$.
Integrating the tail restricted to a set of length $\lambda$ and splitting at $\log(2/\lambda)$ gives (6).

Put $G=[-3a,3a]$ modulo one.
The zero mean of $U_k$ gives $H_k=-2U_k*\mathbf 1_G/(1-6a)$ and hence $\|H_k\|_4\le 12a\|U_k\|_4/(1-6a)$.
Evenness permits replacing $\tau$ by its symmetric mixture in the integral of $H_k$.
The surviving double integral is over $G\times G$ with factor $2/(1-6a)^2$.
By (6) its contribution after multiplication by $n^2$ is $O(n^2a^2(1+\log(1/a)))=O(n)$.

The product of the average laws includes independent copies on the diagonal.
For $k\le b$ the scaled difference is $k\delta(X-Y)$ for independent uniforms on $[0,1]$, with $k\delta\le1/2$.
The two chord bounds and $2\int_0^1(1-u)\log u\,du=-3/2$ give $\log(k/b)+O(1)$ since $\ell\ge1/3$ eventually.
For $k>b$ the wrapped density is at most $1+2/(k\delta)\le7$, also after conditioning on the copy and translating.
For the sums of a sample and its copy each triangular density is at most $1/\delta$ on its doubled stratum.
These strata have disjoint interiors in $[6a,1]$, so the mixture with weights $1/b$ has density at most $1/\ell$.
Thus subtracting the copies in (5) gives $2n\log^+(b/k)+O(n)$.
The individual sums cost $O(n)$ in expectation by the average density, and the final logarithm costs $O(1+|\log\mu|)$ uniformly since $k\ge1$.
This proves (8) with an absolute error constant.

### Fourth moment and simultaneous choice

For fixed $k$ write $Q=L_k$.
Given $t_i$, the expectations of $Q(t_i,t_j)$ and $h_i(t_j)$ are $h_j(t_i)$ and $c_{ij}$ respectively by independence and symmetry for $i\ne j$.
Thus $R_{ij}$ has both conditional means zero even for distinct stratum laws.
With independent copies in the full double sum,
$$
\sum_{i,j}\mathbb E|Q(t_i,t'_j)|^4
=n^2\iint |Q|^4\,d\tau\,d\tau=O(n^2).
$$
The last estimate uses both bounded average densities and translation of $U_k$.
Conditional convexity therefore bounds the sum of residual fourth moments by $O(n^2)$.
A product with a singleton index has expectation zero by conditioning on the other samples.
The eight endpoints of a surviving product involve at most four indices.
Bounding the product in absolute value by the mean of the four fourth powers leaves $O(n^2)$ completions for each fixed ordered edge in each slot, including repeated and reversed edges.
This gives $O(n^4)$ for the residual sum's fourth moment.

The two ordered projections give twice the centered sum of $Y_i=nH_k(t_i)-h_i(t_i)$ because $\sum_{j\ne i}h_j=nH_k-h_i$.
The omitted projection satisfies $\sum_i\mathbb E|h_i(t_i)|^4\le\sum_i\mathbb E|Q(t_i,t'_i)|^4=O(n^2)$ by the same nonnegative double sum.
The other part costs $n^5\int |H_k|^4\,d\tau=O(n^5a^4)=O(n^3)$.
Centering increases these bounds by at most a factor of sixteen.
For independent centered real $Z_i$ the cross terms are $6\sum_{i<j}\mathbb E Z_i^2\,\mathbb E Z_j^2\le3n\sum_i\mathbb E Z_i^4$.
This gives $O(n^4)$ for the centered projection sum and $O(n^2)$ for each centered single sum, whose individual fourth moments total $O(n)$.
The fourth power triangle bound combines the groups without any independence between groups.

Applying the union bound to (9) costs at most a constant times $L^{1/2}\int_0^\infty(L+x\mu)^{-4}\,dx=L^{-1/2}/3$.
One realization for each large $b$ therefore has normalized error $O(L^{-1/8}+L^{-1})$ in (1), uniformly over the infinite set of powers.
For $k\le d^{1/4}$ the second term controls $dL$ and the first controls $dk\mu$.
Indeed $\log(b/k)\ge L/4-O(1)$ in this range.
Above this range $k\mu/L\ge d^{1/4}/L^3\to\infty$, so the first term controls both scales.
This proves strict positivity throughout.
When $k\mu\le1$, $\log k\le2\log L$ and $\log b=L/2+O(1)$ give (2).
For $\mu\le u\le1$ the comparison function in C933 v245 is at most $2L^{2/3}\log L=o(L)$, consistent with the deficit even with the additive four in that claim.

### Folded energy and the local inverse

I checked the one-layer calculation independently for the monic powered polynomial.
Inside the disk the squared distance comparison has difference $(1-|x|^2)(1-|y|^2)$.
Outside, conjugate inversion divides the distance by $|x||y|$, and across the circle the normalized distance equals the folded expression.
The damping step follows from
$$
|1-\rho^2u|^2-\rho^2|1-u|^2=(1-\rho^2)(1-\rho^2|u|^2)\ge0
\qquad (|u|\le1).
$$
The series has absolute majorant $d^2\sum_{j\ge1}\rho^{2j}/j$ at fixed $d$.
The ordered off-diagonal terms sum to at most $2(d-1)k\mu+d-1-\mathscr D_k$, including $1/d$ per pair for damping.
The diagonal costs at most $d\log(1/(1-\rho^2))$.
The proved positivity of $\mathscr D_k$ supplies the needed discriminant bound, and $(1-e^{-2/d})^{-1}\le1+d/2\le2d$ gives (3).

Splitting $\rho^{2j}/j$ into two factors $\rho^j/\sqrt j$ gives the stated Cauchy–Schwarz estimate $O(\sqrt d\,L)=O(M)$ for $V-\mu$.
Folding preserves each distance on the unit circle after division by the exterior modulus, and damping costs at most one in the sum of logarithms.
At one the folded distances are at least $4a$, so moving by at most $2/d$ changes each logarithm by $O(1/(da))$ and the sum by $O(1/a)=O(M)$.
Applying the maximum modulus principle to $P$ and its reversal bounds growth relative to the circle maximum on $|z-1|\le4a$ by $(1+4a)^d\le e^{4da}$ with $da=o(M)$.
The root gap makes $\log|P|$ harmonic there.
For $|z-1|\le2a$ the disk of radius $2a$ about $z$ lies in that larger disk, so the area means of the nonnegative harmonic function $CM-\log|P|$ compare with factor four.
Its value at one is $O(M)$, giving both sides of (10).

### Cutoff constants and interpolation

The normalized overlap has plateau half-width $A-B=\eta B$, integral $2A$ and support of half-width $A+B$.
The chord on this support is at most $2\pi(A+B)<\pi a/20<a/5$.
Projection onto finitely many exponentials and Cauchy–Schwarz give coefficient sum at most $\sqrt{2A}\sqrt{2B}/(2B)=\sqrt{1+\eta}$.
With $N=s(p-1)$ the $N+1\le sp$ coefficients of $R^s$ sum to one, so orthogonality bounds the denominator in $K$ below by $1/(sp)$.
The geometric sum gives $|R(z)|\le\min(1,2/(p|1-z|))$ away from one and $R(1)=1$.

For $\|t\|\ge1/p$ the bound on $|R|$ is at most $1/2$.
In the rest of the tail $v=p\|t\|\ge p\eta B/2\ge5\eta$ and $v\le1$.
For fixed $\eta$ the sine quotient converges uniformly on this interval when nonempty, and its limit has maximum strictly below one there.
Since $\log(sp)=o(s)$, the normalized tail has mass at most $e^{-c_\eta s}$ eventually.
For $|t|\le\eta B/2$ every translate by the complementary central interval remains in the plateau.
This proves the error in (12), and the even probability kernel gives real coefficients, constant term $2A$ and $0\le J\le1$.
Each Fourier coefficient is multiplied by a number of modulus at most one.
For $r=|z-1|/a\ge1/2$ and $y$ in the support, $|z-y|\ge a(r-1/5)\ge3ra/5$.
Consequently $2/(p|z-y|)\le1/(300r)\le1/(200r)$, which suffices for (13) since $\int\phi=2A\le1$.

The Taylor coefficients are real and bounded by $e^{O(M)}(2a)^{-j}$ by (10).
For $r\le1/2$ the omitted series costs at most $(4/3)4^{-s}e^{O(M)}$ after multiplication by $P$.
For $r\ge1/2$ the first $s$ terms cost at most $s e^{O(M)}\max(1,r/2)^s$ after that multiplication.
The ratio $\max(1,r/2)/(200r)^2$ is at most $10^{-4}$ on $[1/2,2]$ and equals $1/(80000r)$ for $r\ge2$.
Thus $F-(1-J)=J(1-PT)$ satisfies (14) with an absolute exponential rate since $M/s\to0$.
All the roots are nonzero, so evaluating $F=1-PTJ$ gives one at every root.

The combined exponents lie in $[-N,d+s-1+N]$.
Here $sp=O(dL^{7/4})$, so $D\mu/d=O(L^{-1/4})$, and integrating each coefficient of the error gives total error at most $(d+s+2N)e^{-cs}=o(1)$.
Hence the upper bound is $1+\sqrt{1+\eta}+o(1)$ and the constant coefficient is $1-2A+O(e^{-cs})$.
The nonconstant coefficients have absolute sum at least $|[X^0]F|-|F(1)|$, yielding the lower bound in the candidate.
For $q=\min(c,c_\eta)>0$ we have $|F|\le2e^{-qs}$ throughout the central arc of length $\eta B$ in turns and $|F|\le1+e^{-cs}$ elsewhere.
The nonzero Laurent polynomial has integrable logarithm, so
$$
m(F)\le \eta B(\log 2-qs)+e^{-cs}.
$$
For each fixed $\eta$ this tends to $-\infty$ because $as\sim L^{3/4}$.
Taking increasing thresholds for $\eta=1/j$ as specified makes the two coefficient errors tend to zero and the integral fall below $-j$ while keeping the absolute span bound.
This step requires no rate uniform in $\eta$ for the central tail.

### Arithmetic and source limits

Conditioning on all but one angle leaves a strictly monotone continuous cosine on its stratum, so the trace avoids every integer almost surely.
The coefficient of $X^{d-1}$ is the negative trace, excluding the monic integer minimizers of C933 v35.
The mean logarithm of the interpolation values is zero, so any lower weight $W$ satisfies $W\le0$ and $\liminf\|F\|_1e^{-W}\ge2>\sqrt{8/3}$.
This also places the example outside the coefficient hypothesis of C1036 v5.

In C1036 v6 the square evaluation block is invertible by successive interpolation in the two coordinates.
Galois invariance of the sums and integrality of all powers of units make the matrix obtained by left multiplication by the transposed block integral.
Rational elimination and clearing denominators then give a real basis of integral vectors for the kernel used in rounding.
Nonintegral trace alone does not exclude rational coefficients.
Here one can also discard the null event that the root $e(t_1)$ is algebraic, since its law has no atoms and the algebraic numbers are countable.
Clearing negative powers shows that no nonzero rational Laurent polynomial can vanish at this transcendental point.
The real kernel contains the nonzero vector $F-1$ for large $b$, since $m(F)<0$.
This checks the failure of the rounding premise without assuming that every real polynomial of nonintegral trace has this property.
The construction leaves the algebraic unit question open.

I found the source evidence adequate for the uses here.
I accepted the recorded Haar normalization from Den09 arXiv v1, Section 1, pages 1–2, and the centered Jensen formula from Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), pages 3–4.
After removal of monomials at zero, the interior corrections cancel precisely the negative root logarithms in $\log|P(0)|$.
Boundary zeros are logarithmically integrable with zero correction, giving the root sum with multiplicities and leading coefficient and the zero mean of $U_k$.
The local deduction in Den09 U001 makes this attribution explicit, and the Hay59 unit resolves the electronic display issue for the formula used.
I used the cited local source inspections and checked their application here without rereading the original publications or reassessing the other results of the cited claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1036_v9.md#origin) | I checked the proposed implications of the power bounds and the intended scope of the real model. |
| [Finding](#finding) | [Real model](../../claims/Yin_C_G1036_v9.md#statement) | I checked the degree, normalization, simultaneous quantifiers, (1) through (4) and the span assertion. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G1036_v9.md#angles) | I checked reciprocity, the gap, the null events and all multiplicities in (5). |
| [Finding](#finding) | [Discriminant mean](../../claims/Yin_C_G1036_v9.md#average) | I checked (6) through (8), including the missing arc, the independent copies and both ranges of the power. |
| [Finding](#finding) | [Fourth moments](../../claims/Yin_C_G1036_v9.md#moments) | I checked the unequal laws, the centered projections, (9), the infinite union and both consequences for the deficit. |
| [Finding](#finding) | [Folded energy](../../claims/Yin_C_G1036_v9.md#energy) | I checked (3), the smoothing cost at one, the reversed polynomial and the harmonic comparison in (10). |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G1036_v9.md#plateau) | I checked the overlap, kernel normalization, two tail ranges and all constants in (11) through (13). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1036_v9.md#inverse) | I checked the Taylor estimates, (14), support, coefficient bounds, integral and diagonal choice. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G1036_v9.md#limits) | I checked the distinction between real interpolation and integral rounding on an orbit. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the natural logarithm and Haar probability convention of Section 1 of arXiv v1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for multiplicities, leading coefficients and Laurent shifts. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the sign and boundary terms of Part I, (1.2) as recorded for the TIFR electronic edition. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I compared the nonintegral trace with the integer competitors in (9). |
| [Finding](#finding) | [C1036 v5](../../claims/Yin_C_G1036_v5.md#statement) | I compared the orbit mean zero and the limiting coefficient sum with the threshold in (1). |
| [Finding](#finding) | [C933 v245](../../claims/Yin_C_G0933_v245.md#statement) | I compared the normalized deficit with the lower bound in (1) at measures up to one. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked the monic squarefree calculation with the proved lower bound on the absolute discriminant. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | I checked the two distance inequalities used in the layer calculation. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the conversion of the Section 9 discriminant convention in arXiv v2 to ordered distances. |
| [Finding](#finding) | [C1036 v6 hypotheses](../../claims/Yin_C_G1036_v6.md#statement) | I checked the unit and Galois orbit requirements of the comparison. |
| [Finding](#finding) | [C1036 v6 rounding](../../claims/Yin_C_G1036_v6.md#approximation) | I checked why the integral spanning vectors used to preserve evaluations require arithmetic input. |
| [Finding](#finding) | [C1036 v4](../../claims/Yin_C_G1036_v4.md#matrix) | I checked the successive interpolation argument used for the invertible block in v6. |
