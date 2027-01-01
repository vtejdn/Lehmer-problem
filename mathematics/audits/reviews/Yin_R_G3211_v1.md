---
author: Yin
---

# Independent review of Gaussian smoothing and the height sum in C1023 v3

## Finding

At 2027-01-01T07:32 UTC I found no mathematical gap in the full argument of [C1023 v3](../../claims/Yin_C_G1023_v3.md#statement), including the explicit constants in (2) and (6), the parameter ranges in (4) and (5), and the limitations at the unit circle.
The fixed working file had SHA-256 `0E03E764AA5EB822AD1060745C2E10225477C11B62634D418280B4A0A9005AE4`.
This finding covers the intermediate claim only.
The estimates leave the original unsmoothed sum and the unrestricted Mahler measure problem unresolved.

Sheng Yin (Yin) is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I formed my initial findings from the candidate, the relevant mathematical passages of C1023 v1 and v2 and the cited source units, with assessment histories withheld.
I then checked the applicable decisions, the source inspection evidence and the parts of R3206 and R3207 concerning the height convention and count.
I received no proposer dialogue or defense and used no earlier verdict to justify a step.

### The two local bounds

In (1) the coordinate variance is $1/(bu)$, so multiplying the centered vector by $n=\sqrt{bu}$ gives independent standard normals.
The integrand of $Q(z)/\phi(z)$ strictly decreases with $z$ for each positive integration variable and is integrable for every real $z$.
Thus $-\phi/Q$ decreases, which puts $\log Q$ below its tangent at one with slope $-k$.
Integrating the derivative with no power of $y$ gives $I_1=1-m$, and all positive powers eliminate the boundary term at zero.
The recurrence gives $I_4=10m-6$ and $I_3-2I_2+I_1=6-9m$.
Both integrals are strictly positive, giving $3/5<m<2/3$ and the stated range of $k$.

The ball condition forces $Z_1\le -n(r-1)-\|Z'\|^2/(2n)$, even though the resulting half-line may include points outside the ball.
Conditioning is valid also when the transverse coordinates alone exclude the event.
Independence gives the factor $(1+k/n)^{-(b-1)/2}$ in (8), equal to one for $b=1$.

For $u\ge1$ and $r\ge1$ the real majorant with $n$ replaced by one peaks at $2/k$.
Its maximum $4e^{2k-5/2}/(k^3\sqrt{2\pi})$ increases with $k$ because $2-3/k>0$.
At $5/3$ it is less than $(108/125)(11/4)(5/12)=99/100$, which bounds $A$ as well.
For the disk the maximum is at one if $kn\ge4$ and at $4/(kn)$ otherwise.
In the latter range the terms of $\log B(n)$ beyond an affine function are $-(7/2)\log n-(1/2)\log(n+k)$.
Convexity reduces the test to $4/k$ and $\sqrt2$.
The former gives at most $A$, and the latter decreases with $k$ since $5/k>3>1+\sqrt2$.
At $k=3/2$ the exponent is below $-7/8$ by $\sqrt2<17/12$.

I checked the arctangent lower sum exceeds $31/40$ by $7/1620$ and the geometric majorant for $e$ falls below $11/4$ by $1/32$.
The fourth degree exponential sum at $7/8$ exceeds $19/8$ by $619/32768$.
The lower bound $(31/5)(35/17)$ for the squared denominator exceeds $625/49$ by $8/833$.
Hence the disk bound is $(2048/243)(8/19)(7/25)=114688/115425$, strictly between $99/100$ and $199/200$.

### The radius factor and both uniform extensions

For $r\ge1$ the additional power in (9) costs at most $\exp((b/2)\sqrt u(r-1))$.
The inequality $k\sqrt b-b/2\ge1$ leaves the displayed exponential decay, and $r^4e^{-(r-1)}$ peaks at four.
Interpolating with weights $1-4\delta$ and $4\delta$ preserves one factor $f_b$ and yields exactly $b(2+\delta+\delta\sqrt u)$ as the power.
The logarithmic constant is at most $-(1-4\delta)/200+32\delta=-447/409600<-\delta$.
For $0<r<1$ and $n(r-1)\ge-1$, (8) bounds the probability by $Q(-1)$ and the power costs at most one.
In the complementary range $\log M_b\le\delta\sqrt b\,n(r-1)<-\delta\sqrt b$.
These cases give a single $\rho_0<1$ down to arbitrarily small positive $t$.

For $s\ge1$ the integrand of $g_{b,s}$ lies between the ball indicator and $e^be^{-b\|Y\|^2}$.
Completing the square changes the precision from $n^2$ to $n^2+2b$ and leaves the exponent $-br^2/(1+t/\pi)$.
This gives (10) through $4\pi$.
For $a\le t\le4\pi$ the inner radial range uses $b\sqrt u\ge1/\sqrt2$, and the outer one uses $P_a r\le r^2/10$ at $r\ge R_a$.
Both products are at most $1/2$ there.
Between the cutoffs the power is at most $R_a^{P_a}$, including radii below one.

The density and its time derivative are continuous on the compact integration and parameter sets for $a=2\pi$.
The second centered moment is $b/n^2=t/(2\pi)$, giving the integral bound $b/t\le1/\pi$ for the absolute derivative of the density.
The logarithmic derivative of the power has magnitude at most $\delta\log(R_{2\pi}/r_-)/(2\pi)$ there.
The product rule therefore gives the stated finite $C>0$, so $T-2\pi$ is positive and the increase is at most $\rho-\rho_0$.
This proves (4) also at $T$.

Outside the ball the integral of the weight against Lebesgue measure is at most $1/s$ on the two real rays and equals $\pi/(2s)$ in polar coordinates on the plane.
Multiplication by the respective density maxima gives $D(t_0)/s$ as a common bound for $g_{b,s}-f_b$.
On the middle interval the specified $s_0(t_0)$ makes the weighted error at most $(1-\rho)/2$.
The outer estimates apply for every $s\ge1$, so $\rho'=(1+\rho)/2$ works independently of $t_0$ throughout (5).

### Heights, orders and summation

For $x\ne0$ the two BGH21 expressions for $h(x)$ give $\ell_K(x)=d h(x)=[K:\mathbb Q(x)]m(P_x)$, including the leading coefficient of the primitive polynomial.
If a root of a monic integer polynomial had modulus greater than one at a finite place, the leading term would strictly dominate all other terms there.
Thus only the infinite places contribute for elements of the order, with weight two per complex pair.
Multiplication by nonzero $x$ on a $\mathbb Z$-basis of $R$ has a nonsingular integer matrix whose absolute determinant is $N(x)$.
Thus $N(x)\ge1$ also holds for nonunits in nonmaximal orders.
With one common $t$, the product of the powers in (3) is exactly $N(x)^{\delta\sqrt u}e^{(2+\delta)\ell_K(x)}$.
This proves the product inequality with one factor $q$ per place.

I rechecked the cell occupancy in C1023 v2 directly for $K^\times$.
Reversing the primitive polynomial replaces its leading coefficient by $a\prod_i|\beta_i|$ in absolute value, canceling the change in the positive logarithms under inversion.
Subtracting the local expressions for the equal lengths of $z$ and $z^{-1}$ gives the product formula for $z=x_i-x_j\ne0$.
For each pair the product of the normalized distances with local degree exponents is $e^{-\ell_K(x_i)-\ell_K(x_j)}$.
Over all unordered pairs the resulting product is $\exp(-(N-1)\sum_i\ell_K(x_i))$.
The finite factors are at most one by the ultrametric inequality.
At each infinite place division of row $i$ by $\max(1,|x_i|_v)^{N-1}$ supplies its exact denominator and leaves a row of norm at most $\sqrt N$.
Orthogonal projection bounds the absolute determinant by $N^{N/2}$.

Set $N=\lceil4d\log(2d)\rceil+1$.
Inversion preserves the normalized distance between two exterior points, so in each separate grid the cell diameter bounds that distance by $\eta$.
If a cell contained $N$ points of length at most $H$, the remaining infinite places of total degree $d-f$ would give
$$
 e^{-HN(N-1)}\le \eta^{fN(N-1)/2}N^{(d-f)N/2},
 \qquad
 \eta^f\ge e^{-2H-(d-f)\log N/(N-1)}\ge e^{-2H-1}.
$$
Indeed $N\le8d^2+2\le(2d)^4$ and $N-1\ge4d\log(2d)$.
This contradicts $\eta^f=e^{-2H-2}$ even at $H=0$ or $d=f$.

The two grids require at most $2(2\sqrt f+1)^f\eta^{-f}\le32e^{2H+2}$ cells because $\eta\le1$ and $f\le2$.
Each contains at most $N-1\le6d\log(2d)$ points, including for $d=1$.
The resulting bound $192e^2 d\log(2d)e^{2H}$ counts all nonzero field elements of length at most $H$, including those of height zero.
On $j\le\ell_K(x)<j+1$ the count at $H=j+1$ contributes $e^{2j+2}$ in place of $e^{2H}$, while the weight after dropping the norm factor is at most $q^p e^{-(2+\delta)j}$.
Summing nonnegative terms gives precisely $192e^4 d\log(2d)q^p/(1-e^{-\delta})$.
Since $q^p\le(\rho')^{d/2}$ and $\log(d\log(2d))=o(d)$, the decay is exponential uniformly over all permitted parameters and orders.

### Scope at the unit circle

For $x=1$ the first coordinate condition gives probability at most $1/2$ at each place and the original weight is one.
Thus pointwise domination by the product requires a multiplier at least $2^p$ before torsion normalization.
For fixed $t>0$ the density has bounded first and second radial derivatives on the ball near $r=1$, and the boundary probability is positive.
The normalized reciprocal product is even in $z$ with value one at zero, so for each fixed $c>0$ its difference from $e^{-c|z|}$ is $c|z|+O_{t,c}(z^2)>0$ for sufficiently small nonzero $z$.
Only the expanding radius contributes to the original pair, giving $1-2sb|z|+O_s(z^2)$ at equal local degrees.
The cutoff in (5) is essential for a fixed finite threshold on $s$.
At $r=1$ we have $M_b=1$ and for fixed $s$ the integrand of $g_{b,s}$ tends almost surely to one as $t$ decreases to zero.
It is bounded by one, so the expectation tends to one as well.

### Source evidence and scope of reuse

I found the local source evidence sufficient for the cited statements and attribution.
I used the recorded primary inspections and did not re-audit the original publications or their proofs.
I accept the BGH21 v5 height convention in §2 on page 4 and the centered Jensen formula in Hay59, Part I, §1.2, pages 3–4, (1.2), at the stated scopes.
Den09 v1, §1, pages 1–2 supplies the Haar probability convention.
Removing all factors of the variable leaves a polynomial with nonzero center value and preserves the boundary modulus.
The logarithmic corrections for interior roots cancel their terms in the log modulus at zero.
Boundary roots have integrable logarithms and zero correction.
This verifies the deduction in the Den09 unit with the full leading coefficient and multiplicities.
The degree factor comes from BGH21, avoiding the height discrepancy recorded for Den09.
LM04, published pages 284–285, supplies the determinant method.
The count above is independent of its numerical counting theorem and the sentence about positive rationals on page 277.

The selected v2 decision includes the partition and the integral height argument.
The v2 body before the assessment history, ending with one newline, has the SHA-256 recorded by R3206 and R3207.
I checked their coverage of these interfaces after the direct calculation.
The v1 coordinate at a complex place has length $\sqrt2\,r$, so the excess there is $2(r^2-1)_+$ as required by the weight in (1).
The count needs no assumption about a minimizing unit or its powers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1023 v3 context](../../claims/Yin_C_G1023_v3.md#origin) | I checked the roles of the v1 weight and the v2 count in the smoothing question. |
| [Finding](#finding) | [C1023 v3 statement](../../claims/Yin_C_G1023_v3.md#statement) | I checked (1) through (6), both dimensions, the order of the parameter choices and uniformity in the field and the order. |
| [Finding](#finding) | [Normal tail](../../claims/Yin_C_G1023_v3.md#tail) | I checked the tangent bound, moment recurrence and strict bounds on the slope in (7). |
| [Finding](#finding) | [Interval and disk](../../claims/Yin_C_G1023_v3.md#bounds) | I checked the conditional probability in (8), both maximizations and every numerical comparison in (2). |
| [Finding](#finding) | [Radius power](../../claims/Yin_C_G1023_v3.md#scaled) | I checked the interpolation with (9) and the interior split for all positive times through the endpoint. |
| [Finding](#finding) | [Outer radii and time extension](../../claims/Yin_C_G1023_v3.md#extensions) | I checked (10), both cutoffs, differentiation under the integral and the choice of the common upper endpoint in (4). |
| [Finding](#finding) | [Exponential weight](../../claims/Yin_C_G1023_v3.md#weighted) | I checked the two exterior integrals and the uniform error for each positive lower cutoff in (5). |
| [Finding](#finding) | [Sum over the order](../../claims/Yin_C_G1023_v3.md#sum) | I checked the norm product, height normalization, explicit count, shell sum and uniform exponential decay in (6). |
| [Finding](#finding) | [Limitations at the circle](../../claims/Yin_C_G1023_v3.md#limits) | I checked the term at one, the reciprocal pair expansion and the need for the time cutoff at fixed weight. |
| [Finding](#finding) | [C1023 v1 definitions](../../claims/Yin_C_G1023_v1.md#statement) | I checked the full rank order, the two real coordinates of a complex place and the original one-sided weight before division by the torsion count. |
| [Finding](#finding) | [C1023 v2 length](../../claims/Yin_C_G1023_v2.md#statement) | I checked the ambient degree factor and the total logarithmic measure of the primitive polynomial. |
| [Finding](#finding) | [C1023 v2 partition](../../claims/Yin_C_G1023_v2.md#count) | I checked the complete argument for (5) there, including normalized distances, inversion and the bound per cell. |
| [Finding](#finding) | [C1023 v2 integral elements](../../claims/Yin_C_G1023_v2.md#tails) | I checked why integrality removes every finite contribution and retains both complex embeddings. |
| [Finding](#finding) | [C1023 v2 decision](../../claims/Yin_C_G1023_v2.md#decision-height-sum-and-one-group-of-powers) | I confirmed the selection of the partition and integral height passages used in v3. |
| [Finding](#finding) | [BGH21 v5 height](../literature/BGH21/Yin_U001.md#normalization) | I matched the local degrees and the primitive polynomial formula in §2 on page 4 for any containing field. |
| [Finding](#finding) | [Den09 v1 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in §1 on pages 1–2. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation of the root sum from the centered formula, including multiplicity and leading coefficient. |
| [Finding](#finding) | [Den09 height caution](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked why the discrepancy about normalized height has no effect on the cited integral convention. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked applicability of Part I, §1.2, (1.2) with a nonzero center value and possible boundary roots. |
| [Finding](#finding) | [LM04 determinant method](../literature/LM04/Yin_U001.md#vandermonde) | I checked the published pages 284–285 attribution and the change to projectively normalized rows. |
| [Finding](#finding) | [LM04 normalization caution](../literature/LM04/Yin_U001.md#rational) | I confirmed that the count avoids the ambiguous sentence after (1.1) on page 277. |
| [Finding](#finding) | [R3206 on v2](Yin_R_G3206_v1.md#finding) | I compared the reviewed body and the recorded checks of normalization, cell occupancy and integral elements. |
| [Finding](#finding) | [R3207 on v2](Yin_R_G3207_v1.md#finding) | I compared the reviewed body and the recorded checks of local degrees, inversion and the determinant bound. |
