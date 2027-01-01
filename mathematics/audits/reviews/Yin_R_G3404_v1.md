---
author: Yin
---

# Independent review of the real polynomial construction at every positive power

## Finding

I find no mathematical gap in (1)–(4) of Yin C1036 v9 or in the stated limits of the construction.
This finding covers the whole intermediate proof for real coefficients.
The existence of a uniform gap for integer polynomials remains outside this finding.

I performed this review at 2027-01-01T18:27 UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the working file `mathematics/claims/Yin_C_G1036_v9.md` with SHA-256 `DDFDD9902E73915C6F4AC16A794E94BD9B04B6DB2D2FA54A3C042EEED5B4D809`.
I first examined the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I formed my findings before consulting the fixed input decisions, the source inspection evidence and the earlier review of the folded distance estimate.
I received no proof development dialogue or author defense.
I checked the estimates below directly.

### Measure and root counts

I accept the Haar probability convention of Den09, arXiv v1, Section 1, pages 1–2, and the centered Jensen formula in Hay59, TIFR electronic edition, Part I, Section 1.2, (1.2), pages 3–4, at the recorded inspection scope.
The cited Den09 audit derives the root formula using Hay59.
After clearing Laurent powers and removing zeros at zero, the polynomial is analytic across the closed disk and nonzero at its center.
The interior corrections cancel precisely the negative root logarithms in the logarithm of the central modulus, retaining the logarithm of the absolute leading coefficient and every multiplicity.
Boundary zeros have locally integrable logarithms and zero correction.
This also gives mean zero for $U_k$ by applying the formula to $1-X^k$.
I used the two source audits for the stated passages without reauditing the original proofs.

The $n=b^2$ conjugate pairs and the positive reciprocal pair give degree $d=2n+2$, constant term one and measure $\mu$.
Rational values of $t_i$, $2t_i$ or $t_i\pm t_j$ for distinct indices form a countable union of null events.
Unequal moduli exclude torsion quotients for the remaining pairs, so all powers retain all $d$ distinct roots simultaneously.
Conditioning on the other angles leaves a strictly monotone cosine term in the trace and hence probability zero of integral trace.
The circle distances from one are at least $12a$, and the smaller real distance $1-e^{-\mu}\sim\mu$ exceeds $8a$ eventually.

Write $q=k\mu$.
For each ordered pair of distinct indices the four sign choices contribute $2L_k$, and within each index the two orders give $2U_{2k}$.
For one circle root the distances to the two real roots are $e^q|1-e^{-q}e(kt_i)|$ and $|1-e^{-q}e(kt_i)|$.
Counting both conjugates and both orders gives $4q+8V_k(t_i)$ per index.
The real pair contributes $2q+2\log(1-e^{-2q})$.
Thus the coefficient of $q$ is $4n+2=2d-2$ in (5).

### Uniform mean and fluctuations

Multiplication by $k$ preserves probability Haar measure.
The distance estimate near zero gives the exponential logarithmic tail in (6) and a uniform fourth moment, also for the radially damped logarithm.
In the reflected average the gap has length $6a$.
Zero mean eliminates both mixed terms and the constant term in the double integral.
Integrating (6) over the other gap variable gives $O(a^2(1+\log(1/a)))$, which costs $O(n)$ after multiplication by $n^2$.
For one missing interval the integral triangle inequality gives $\|H_k\|_4=O(a)$.

The subtracted diagonal uses independent copies within each stratum.
For $k\le b$, scaling the difference to the unit interval contributes $\log(k/b)+\log |I|$, a bounded sine correction and the finite mean $-3/2$ of the logarithm of the absolute difference of two uniform samples.
For $k>b$ the wrapped density is at most $1+2b/(k|I|)$.
For sums of copies the doubled strata have disjoint interiors and the weight $1/b$ cancels the density bound $3b$ up to an absolute constant.
Thus subtraction and the outer factor two give $2n\log^+(b/k)$ with error $O(n)$.
The single sums cost $O(n)$ in expectation by the average density, and the last logarithm costs $O(1+|\log\mu|)$ since $q\ge\mu$.

The residual $R_{ij}$ is centered conditional on either endpoint by independence and symmetry of $L_k$.
Its fourth moments sum to $O(n^2)$ by conditional convexity and the product of the two average densities, adding independent copies for the diagonal bound.
Conditioning on all other samples kills every product with a vertex occurring once.
Four edges then use at most four vertices, so fixing one ordered edge leaves $O(n^2)$ choices up to a constant for the remaining slots.
Bounding the product by the average of the four fourth powers gives $O(n^4)$.

The two linear projections together give twice the centered sum of $nH_k(t_i)-h_i(t_i)$.
Their individual fourth moments sum to $O(n^5a^4+n^2)=O(n^3)$ by (7) and the independent diagonal bound.
Independence across $i$ and the fourth power expansion cost at most a further factor $1+3n$.
The same reasoning costs $O(n^2)$ for each single sum.
The fixed multipliers in (5) preserve (9) without requiring independence between these sums.

With $L=\log d$ and $\eta=L^{-1/8}$ the countable union bound costs at most a constant times
$$
\eta^{-4}\int_0^\infty (L+x\mu)^{-4}\,dx
=\frac{\eta^{-4}}{3\mu L^3}=\frac{1}{3\sqrt L}.
$$
One realization per large $b$ therefore suffices for every power and all the probability one restrictions.
The $O(d)$ mean error is uniformly negligible on the scale $d(L+k\mu)$.
For $k\le d^{1/4}$ the second term of (1) supplies at least $(1/4-o(1))dL$, and above that cutoff $k\mu/L$ diverges uniformly.
These estimates give strict positivity at every power.
For $k\mu\le1$ one has $\log k\le2\log L$ and $\log b=L/2+O(1)$, yielding (2).

### Energy and the local inverse

The squarefree calculation of C345 v987 applies pointwise.
For two interior points the squared distance comparison has difference $(1-|x|^2)(1-|y|^2)$.
For two exterior points the folded distance is $|x-y|/(|x||y|)$, and for opposite sides the first comparison is equality.
The damping comparison follows from
$$
|1-\rho^2u|^2-\rho^2|1-u|^2=(1-\rho^2)(1-\rho^2|u|^2)\ge0.
$$
Absolute convergence permits summing the logarithm series over all ordered pairs, including folded points that coincide.
Removing the two normalization factors costs $2(d-1)k\mu$, damping costs $d(d-1)/d=d-1$, and the diagonal costs at most $d\log(1/(1-\rho^2))$.
The remaining term is $-\mathscr D_k$, so positivity and $(1-\rho^2)^{-1}\le1+d/2\le2d$ give (3) directly for these real polynomials.

At power one the two Cauchy–Schwarz factors are $O(\sqrt{dL})$ and $O(\sqrt L)$, giving $O(M)$ for the damped sum.
Removing damping in the upper bound costs $d\log(1/\rho)=1$.
At one the folded distances are at least $4a$ and the perturbation is at most $2/d=o(a)$, so the total logarithmic error is $O(1/a)=O(M)$.
The reversed polynomial bounds the exterior part of the disk by adding at most $d\log(1+4a)\le4da$ to the circle bound.
The radius $4a$ disk is free of roots.
For $|z-1|\le2a$ the disk of radius $2a$ about $z$ is contained in it.
The ratio of areas is four, so the mean value property for the nonnegative harmonic majorant difference proves the lower bound on $\log|P|$ needed in (10).

### Kernel, Taylor error and simultaneous limits

With turns and normalized convolution, the overlap length gives plateau half width $\eta B$, integral $2A$ and support of chord radius at most $2\pi(A+B)<a/5$.
The Fourier coefficient bound is $\sqrt{2A}\sqrt{2B}/(2B)=\sqrt{1+\eta}$.
The coefficients of $R^s$ sum to one on at most $sp$ indices, giving the denominator bound $1/(sp)$ from below.
Thus $K$ has mass one, its Fourier multipliers have modulus at most one, and the geometric sum gives (11).

For each fixed $0<\eta<1/2$, the region $\|t\|\ge1/p$ has $|R|\le1/2$.
On the remaining tail $5\eta\le p\|t\|\le1$ when it exists, and uniform convergence to the modulus of $\sin(\pi v)/(\pi v)$ for $v=p\|t\|$ there gives a strict bound below one.
Since $\log(sp)=o(s)$, convolution gives (12) throughout the inner half of the plateau.
Reality and evenness give real Laurent coefficients.
For $r\ge1/2$ the support separation is at least $(r-1/5)a\ge3ra/5$, so the geometric bound is at most $1/(300r)$ before taking the power $2s$.
This suffices for (13).

The Cauchy estimate on radius $2a$ bounds the Taylor tail on radius $a/2$ by $e^{O(M)}(4/3)4^{-s}$.
In the outer range $\max(1,r/2)/(200r)^2\le10^{-4}$.
Since $M=o(s)$, the product $J(1-PT)$ satisfies (14) with an absolute exponential rate.
The combined exponent span is at most $d+s-1+2s(p-1)=O(dL^{7/4})$, giving $D\mu/d=O(L^{-1/4})$.
Integrating the error against each character and summing over this interval still gives $o(1)$.
At every root $F=1$ because all roots are nonzero, so $F$ is nonzero and its logarithm is integrable.
The constant coefficient is $1-2A+o(1)$ and $F(1)=o(1)$ for fixed $\eta$.
The coefficient sum is therefore at least $2-o(1)$ and at most $1+\sqrt{1+\eta}+o(1)$.

For fixed $\eta$ the arc has length $\eta B$, giving
$$
m(F)\le \eta B\big(\log 2-\min(c,c_\eta)s\big)+e^{-cs}.
$$
Here $as\sim L^{3/4}$, so the upper bound tends to negative infinity.
Strictly increasing integer thresholds for $\eta=1/j$ can enforce both coefficient errors below $1/j$ and $m(F)<-j$ for all subsequent $b$ at that fixed tolerance.
Using the largest eligible $j$ at each $b$ gives both limits with the same absolute span bound.
This step needs no uniform lower bound on $c_\eta$.

### Arithmetic scope

Nonintegral trace excludes the monic integer competitors of C933 v35.
The deficit in (2) exceeds the scale in C933 v245 since for $\mu\le u\le1$ one has $u^{-1/3}\log(1/u)\le 2L^{2/3}\log L=o(L)$.
This checks numerical compatibility only.
At evaluation value one the largest admissible logarithmic lower bound is $W=0$, so the limiting ratio two exceeds the C1036 v5 threshold $\sqrt{8/3}$.
The real kernel basis of integral polynomials used for rounding in C1036 v6 comes from an integer matrix of Galois invariant sums of algebraic integers.
The real construction supplies no such orbit hypothesis.
The comparison theorems enter only through these restrictions.
The example demonstrates that the analytic data alone permit unbounded loss in the integral and gives no conclusion about such loss on algebraic unit orbits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1036 v9 statement](../../claims/Yin_C_G1036_v9.md#statement) | I checked the quantifiers, measure, span, coefficient norm and assertions (1)–(4). |
| [Finding](#finding) | [C1036 v9 angles](../../claims/Yin_C_G1036_v9.md#angles) | I checked the independent samples, trace, gap, torsion exclusions and every ordered pair in (5). |
| [Finding](#finding) | [C1036 v9 mean](../../claims/Yin_C_G1036_v9.md#average) | I checked (6)–(8), the reflected density, the independent copies and both frequency ranges. |
| [Finding](#finding) | [C1036 v9 moments](../../claims/Yin_C_G1036_v9.md#moments) | I checked the projections, fourth moments, countable union and uniform consequences (1) and (2). |
| [Finding](#finding) | [C1036 v9 energy](../../claims/Yin_C_G1036_v9.md#energy) | I checked (3), the logarithm estimates and the harmonic comparison in (10). |
| [Finding](#finding) | [C1036 v9 plateau](../../claims/Yin_C_G1036_v9.md#plateau) | I checked the normalization, Fourier bounds, support and both tail estimates in (11)–(13). |
| [Finding](#finding) | [C1036 v9 inverse](../../claims/Yin_C_G1036_v9.md#inverse) | I checked interpolation, the two ranges for (14), the span, the logarithmic integral and the diagonal choice in (4). |
| [Finding](#finding) | [C1036 v9 scope](../../claims/Yin_C_G1036_v9.md#limits) | I checked the restrictions on arithmetic conclusions and the role of the real coefficients. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with leading coefficient, multiplicities, Laurent shifts and boundary zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of boundary zeros in the recorded TIFR edition. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked the squarefree folded distance calculation with degree equal to the damping parameter and the explicit discriminant term. |
| [Finding](#finding) | [R2283 v1](Yin_R_G2283_v1.md#finding) | I compared the prior finding on the ordered pair and diagonal costs after my own calculation. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the integer class in the definition of a strict record in (9). |
| [Finding](#finding) | [C933 v245](../../claims/Yin_C_G0933_v245.md#statement) | I compared the scale of the deficit in (1) on the range of powered measures at most one. |
| [Finding](#finding) | [C1036 v5](../../claims/Yin_C_G1036_v5.md#statement) | I compared the ratio bound in (1) at unit evaluation with the limiting coefficient sum. |
| [Finding](#finding) | [C1036 v6 hypotheses](../../claims/Yin_C_G1036_v6.md#statement) | I checked the algebraic unit and Galois orbit requirements for rounding. |
| [Finding](#finding) | [C1036 v6 rounding](../../claims/Yin_C_G1036_v6.md#approximation) | I checked where rational elimination supplies integral polynomials spanning the real kernel. |
