---
author: Yin
---

# Additive translations and simultaneous restrictions on units in C1023 v5

## Finding

At `2027-01-01T07:58` UTC I completed this isolated independent proof review for Sheng Yin as a separate Codex agent.
I took no part in developing or repairing the proof.
I read the entire working candidate and the cited mathematical arguments with assessment histories withheld, formed my initial findings, then checked the selected decisions of the six fixed Claim inputs and the relevant local source evidence.
I used no development dialogue, author defense or prior proof-review verdict.
The scope is [C1023 v5](../../claims/Yin_C_G1023_v5.md#statement) at SHA-256 `745B78DFC6BAB8C94B02658478ECF824675ADBBF46E17FE3D8F1A18F29593BA7`, including all the argument sections and limitations bound below.

I found no gap in the stated results.
The overlap estimate is uniform in each nonzero shift.
Fix $T>0$ and $H\ge1$ independent of the record.
Suppose each monic strict record below $\log\theta_0$ has a root $\alpha$ such that $\mathbb Z[\alpha]$ satisfies $\#A\le H$ for every finite set of units with nontorsion quotients and both bounds in (3) on every distinct pair.
Then every nonzero integer polynomial of positive total logarithmic measure has measure at least $\min\{\log\theta_0,\log(1+T)/(2H)\}$ and $B(d^{-2})/w_R$ stays bounded on these orders for each fixed $s>1$.
The reciprocal family disproves the extension of that packing bound to the larger class in the statement.
The hypothesis on strict records remains open.
This finding concerns the intermediate Claim only.

### Normalizations and smoothing

Removing the zeros at the origin preserves the boundary modulus.
The centered Jensen formula at radius one then cancels the negative root logarithms against the interior corrections, with multiplicities and integrable boundary zeros.
This leaves the natural logarithm of the absolute leading coefficient and all positive root logarithms, also giving the constant case.
For nonzero $x$ the height formula gives $d h_{\rm W}(x)=[K:\mathbb Q(x)]m(P_x)$ for the primitive minimal polynomial.
For integral $x\ne0$ the finite terms vanish and $2d h_{\rm W}(x)\le D(x)$ by $2\log r\le r^2-1$ for $r\ge1$.
The factor $\sqrt 2$ in a complex block counts both embeddings in the squared norm and in its excess.

The separating integral linear combination in C1023 v1 has an invertible power matrix on the embeddings, so the real block coordinates of an order basis give a full lattice.
Completing the square in each Gaussian coordinate of variance $1/(2\pi d^2)$ gives the displayed summable majorant in every degree.
Blockwise orthogonal invariance includes negation and every torsion multiplier in the order.
The change in the positive parts sums to at most $2\|\iota x\|\|Z\|+\|Z\|^2$ in absolute value.
Using $\|\iota x\|^2\le d+T$ and $\mathbb E\|Z\|^2=1/(2\pi d)$ with Cauchy–Schwarz and convexity gives the uniform lower bound (6).
Keeping the initially positive blocks costs at most $\sum_v b_v/d=1$ after the quadratic inequality.
The Gaussian moment in (7) has base $1-s(d-1)/(\pi d^2)$ and exponent $-d/2$, hence stays bounded for fixed $s>1$ in large degree.
There $s(1-1/d)\ge s_0=(s+1)/2$.

In the determinant argument of v2 the normalized finite distances are at most one.
The product formula and the row bounds at the other infinite places force $\eta^f\ge e^{-2T'-1}$ for $\lceil4d\log(2d)\rceil+1$ distinct points of length at most $T'$ within one cell of diameter $\eta$ at a place of degree $f$.
The chosen $\eta^f=e^{-2T'-2}$ excludes that many points per cell, including after simultaneous inversion outside the unit ball.
With $T'=u/2$ this gives $O(d\log(2d)e^u)$ points of excess at most $u$.
The intervals in (8) therefore cost a geometric sum of ratio $e^{-(s_0-1)}$ with leading bound $O_s(d\log(2d)e^{-(s-1)d/32})$.
Absorbing the polynomial factor gives $c_s=(s-1)/64$.

### Inversion and overlap

For three or four nonzero algebraic integers of sum zero the cleared reciprocal sum is integral even for nonunits.
If nonzero, its absolute norm is at least one.
At each embedding the factor $|u|/\max(1,|u|)^2=e^{-|\log|u||}$ combines with subtraction of the conjugate zero sum and superadditivity of $\sinh$ to give the positive ratio bounded by $1-e^{-2t_\sigma}$.
In particular $t_\sigma>0$.
The average of $t_\sigma$ equals $2U-d^{-1}\sum_j\log|N(z_j)|\le2U$.
The average logarithm of the ratio is at least $-2U$, so concavity and monotonicity give $e^{-2U}\le1-e^{-4U}$.
This forces $e^{2U}\ge\varphi$.
On $S$ each height is at most $1/32$, and even four terms give $e^{2U}\le e^{1/4}\le4/3<\varphi$.
The inversion conclusion thus permits signs and repetitions.

For $a+b=c+e=h\ne0$ with entries in $S$, inversion gives $h/(ab)=h/(ce)$, so the two monic quadratics with these root pairs coincide.
The map $x\mapsto(x+h,-x)$ counts a repeated pair once and a distinct pair twice.
The complement in $C(h)$ costs at most twice (8) by translation, independently of $h$.
The distinct omitted indices $0,-h$ contribute exactly $2f(0)f(h)$.
For $h\in S\cap R^\times$ and $x,y=x+h$ in $S$, inversion of the three-term relation forces $y^2=xh$ and hence $(x/h)^2+x/h+1=0$ in the order.
The two primitive cube roots belong to $R$ together since they are squares of one another.
Each such root $\omega\in R$ gives $x=\omega h$ and $y=-\omega^2 h$ of weight $f(h)$ each, proving both alternatives in (2).

Absolute convergence permits summing $C(h)$ over all nonzero shifts to obtain $(B(d^{-2})-f(0))^2-\sum_{x\ne0}f(x)^2$ by counting ordered pairs of distinct nonzero entries.
Summing the uniform error bound in (1) over that infinite set of shifts gives a divergent series.
In a subset of $S$ with pairwise nontorsion quotients, the only other possible realization of $y-x$ is $(-x)-(-y)$, which would require opposite elements.
Consequently a set of size $k$ there realizes $k(k-1)$ distinct ordered nonzero differences.
Equation (2) also excludes a shift in $S\cap R^\times$ for such a pair, since $y/x=-\omega$ would be torsion.
These restrictions still leave the number of available shifts uncontrolled.

### Packing on strict records

The bound $|u-e^{i\theta}v|^2\le2|u|^2+2|v|^2$ gives $Q\le2D(x)+2D(y)$ for a common angle across all embeddings.
For units $x,y$ with nontorsion quotient and both excesses at most $T$, each $z=\pm x/y$ has infinite order and height at most $h_{\rm W}(x)+h_{\rm W}(y)\le T/d$ by inversion invariance.
In C345 v730 the auxiliary polynomial has degree $m(m^2-1)/6$ and circle bound $m^{m/2}$ from the Vandermonde determinant.
The maximum principle inside and reversal outside give the bound at every embedding.
The first cyclotomic factor has exponent $m(m-1)/2$ and the remaining factors have nonnegative logarithmic absolute norms at these units.
Division by this exponent gives $\log|N(1-z)|\le d\log m/(m-1)+(m+1)T/3$, retaining every extension of an embedding of $\mathbb Q(z)$.
With $X=\sqrt{d\log d}$ and $m=1+\lceil X\rceil$, the bounds $m\le2d$, $m-1\ge X$ and $m+1\le4X$ hold even at $d=2$.
The estimate is at most $(2+4T/3)X$ and $|N(y)|=1$ gives both signs of (3).

For $0<m(F)<\log\theta_0$, every competitor of degree $l$ and measure at most $\log2$ has coefficient at degree $l-i$ bounded by $2\binom li$ in absolute value.
The finite coefficient choices give attained minima starting with $\log2$ in degree zero.
The first degree with minimum at most $m(F)$ gives a strict decrease.
Content and absolute leading coefficient must be one.
Removing a zero root would contradict the strict decrease, and the nonzero constant coefficient has absolute value below two.
Additivity rules out a factorization into positive degrees.
Smyth's strict threshold gives reciprocity for the monic minimizer.
Inversion has no fixed root, so its degree is even, and its unit constant term puts the inverse of each root in the order generated by that root.

For the root selected by the hypothesis, summing $e^{2j\log^+|\sigma\alpha|}-1$ gives $2j\mu\le D(\alpha^j)\le e^{2j\mu}-1$ by $e^t-1\ge t$ and superadditivity on the nonnegative half-line.
The powers with indices from zero through $J=\lfloor\log(1+T)/(2\mu)\rfloor$ qualify simultaneously, since an expanding conjugate excludes torsion quotients.
The torsion multiples form disjoint sets of size $w_R$ and (6) bounds their contribution below by $c_{s,T}w_R(J+1)$ for some $c_{s,T}>0$.
Even for $J=0$, $\log(1+T)/(2\mu)<J+1\le H$ gives the strict lower bound on $\mu$.
Taking the minimum with $\log\theta_0$ includes the threshold itself and all larger measures.

For the upper bound on the smoothed sum, v2 applies at $s_0>1$ to the nonzero terms of (7).
Record minimality gives shortest positive length $\lambda=\mu$.
In v2 the rank two product estimate at joint degree at most $d$ gives $\lambda\ell_K(x)\ge c^2d/(\log(3d))^{212}$ for an independent element.
For $x^a=\zeta\alpha^b$ with torsion $\zeta$, $a>0$ and $br+at=1$, the element $x^r\alpha^t$ has length $\lambda/a$, forcing $a=1$ by minimality.
Intersecting the resulting powers and torsion with the order keeps precisely the $w_R$ multipliers because $\alpha^{-1}$ lies there.
Thus the error in v2 (3) is bounded by the exponential decay at $L\ge c\sqrt d/(\log(3d))^{106}$, which absorbs $d\log(2d)$ for fixed $s_0>1$.
The main series is bounded by $1+2\sum_{j\ge1}e^{-2s_0j\mu}$ under (4).
The bound $f(0)/w_R\le1$ and convergence for the finitely many record polynomials of remaining degrees complete the estimate.

### The two families

For $n=2^k$ the shift by one is Eisenstein at two since the reduction is a pure power and $P_n(1)=-2$.
Equality on the smallest root circle in C147 v179 requires both powers $n-1,n+1$ to have zero phase, which singles out the positive root by coprimality.
Reciprocity and transitivity then exclude collisions of conjugates under every positive power.
The real embedding forces $w_{R_n}=2$.
The extremal root equation gives the logarithmic radius bound in (10), and the first possible term of $-zP'_n/P_n$ has degree $n-1$.

For $q=p-j$, positivity forces $|\delta_\beta|\le\pi e^2\sqrt{2a}\le b\sqrt{L/n}$ and the excess per contributing root is $O(L/n)$.
The floor defining $M$ covers this arc by $|t|\le\pi/M$ and gives $Mq<n-1$ uniformly for large $n$.
Subtracting the vanishing trace for $mq$ costs $O(mq/n)$ because $|mq r_\beta|\le\log4$.
Translation changes only Fourier phases, so the average kernel is bounded by $1+O(M^2q/n)=O(1)$ for every $1\le q\le L$ and every common angle.
The kernel is nonnegative and at least $4M/\pi^2$ on the arc, including zero.
This bounds the count by $O(n/M)$ and gives $Q\ll L/M\ll L^{3/2}/\sqrt n$ with only finitely many small $n$ to absorb.

Factoring out the unit $\alpha_n^j$ and reversing the two finite root products gives $q$ factors $|P_n(\zeta)|\le6$ at $\zeta^q=\mp1$.
The norm is a nonzero integer, as the real powers are distinct and positive.
Choosing $0<c_T\le1$ with $Cc_T^{3/2}\le4T$ for the absolute constant in (5) controls every pair for $L=\lfloor c_T n^{1/3}\rfloor$, with $L\log6=o(\sqrt{d\log d})$.
For $L=o(n^{1/3})$ even the maximum of $Q$ tends to zero.
Each quotient of distinct powers has infinite order because the base is real and greater than one.
In the cited measure calculation the damped factors admit integrable logarithmic domination and only frequencies $nl$ survive.
The derivative bounds near and away from the two nondegenerate critical points give $O((nl)^{-1/2})$ for each oscillatory coefficient uniformly in $l$.
The resulting error is $O(n^{-3/2}\sum_{l\ge1}l^{-3/2})$, giving $\mu_n\to\log2>\log\theta_0$.
Consequently $2L\mu_n$ diverges at the chosen scale and (7) bounds the sum over all nonnegative powers by a bounded geometric series up to a constant depending on $s$.
This estimate concerns only those powers.

For the cyclotomic family a primitive root of unity of order $2d$ has degree $d$.
Orthogonality over odd exponents gives squared norm $d\sum_l m_l^2$, so only the $2d$ signed basis vectors occur in $S$.
Their group has no element of order three.
For the remaining nonzero elements (7) and the separated Gaussian sum of v1 give a normalized error $O_s(de^{-s_0d})$ after subtracting the torsion contribution.
Thus $M(h)=0$ for every torsion shift by (2), and the lower bound on $f(1)$ in (6) gives total mass of order $d$.

### Source coverage

I found the cited source evidence adequate for these uses.
I accepted the recorded statements and conventions at the indicated editions and checked their substitutions without a new inspection of the original papers or their proofs.
The height calculation avoids the degree omission flagged in Den09, and the centered formula in Hay59 resolves the boundary convention.
The Beukers and Zagier citation identifies the general zero-sum inequality at integer sum zero.
I checked the integral cases and the Fejér estimates in v5 and the determinant estimate in v2 directly.
The rank two input uses the published product theorem at fixed rank.
I made no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1023_v5.md#origin) | The question compares the overlap at a single shift with the size of a set subject to simultaneous restrictions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1023_v5.md#statement) | I checked all parameters, the two identities and estimates for shifts, the conditional bounds and the example in (1)–(5). |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_G1023_v5.md#smoothing) | I checked convergence, the uniform lower bound, the Gaussian moment and the tail rate in (6)–(8). |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G1023_v5.md#inversion) | I checked (9) for the integral triples and quadruples, including signs, repetitions and nonunits. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G1023_v5.md#overlap) | I checked uniqueness, diagonal multiplicity, endpoint terms, uniform error and the cube root criterion. |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G1023_v5.md#packing) | I checked both signs, the common angle, the simultaneous set of powers, the floor and both conclusions under the packing hypothesis. |
| [Finding](#finding) | [Arcs](../../claims/Yin_C_G1023_v5.md#arcs) | I checked (10)–(12), the kernel scale and the bound uniform in every permitted exponent difference and angle. |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G1023_v5.md#norms) | I checked the two root products, the growing sets and the smoothed sum over nonnegative powers. |
| [Finding](#finding) | [Cyclotomic comparison](../../claims/Yin_C_G1023_v5.md#cyclotomic) | I checked the single torsion class, vanishing main overlap at its shifts and the normalized error. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1023_v5.md#limits) | I checked the distinction between individual shifts, simultaneous restrictions, the indicated powers and the entire order. |
| [Finding](#finding) | [C1023 v1 coordinates](../../claims/Yin_C_G1023_v1.md#statement) | The block sizes and scaling recover the excess over all embeddings. |
| [Finding](#finding) | [C1023 v1 lattice](../../claims/Yin_C_G1023_v1.md#lattice) | The real embedding matrix has full rank and the torsion group is finite. |
| [Finding](#finding) | [C1023 v1 powers](../../claims/Yin_C_G1023_v1.md#powers) | Both cost bounds, the disjoint torsion orbits and the first strict decrease apply with total logarithmic measure. |
| [Finding](#finding) | [C1023 v1 family](../../claims/Yin_C_G1023_v1.md#shallow) | The reciprocal unit, degree and measure in (3) agree with the inputs used for (5). |
| [Finding](#finding) | [C1023 v1 cyclotomic sum](../../claims/Yin_C_G1023_v1.md#cyclotomic) | Orthogonality and (4) control the contribution outside the signed basis at the reduced exponent. |
| [Finding](#finding) | [C1023 v2 length](../../claims/Yin_C_G1023_v2.md#statement) | I checked the field multiplicity in the height and the definitions of the separation parameters. |
| [Finding](#finding) | [C1023 v2 order sum](../../claims/Yin_C_G1023_v2.md#orders) | Equation (3) uses exactly the order torsion normalization and permits every fixed exponent above one. |
| [Finding](#finding) | [C1023 v2 count](../../claims/Yin_C_G1023_v2.md#count) | The determinant and partition bound (5) applies at half the excess cutoff. |
| [Finding](#finding) | [C1023 v2 separation](../../claims/Yin_C_G1023_v2.md#direction) | The rank two estimate and the coprime exponent argument justify the cutoff outside one group of powers. |
| [Finding](#finding) | [C1023 v2 tails](../../claims/Yin_C_G1023_v2.md#tails) | I checked the integral height inequality, the intersection with the order and the tail at twice the reduced exponent. |
| [Finding](#finding) | [C1023 v2 gap](../../claims/Yin_C_G1023_v2.md#gap) | The lower bound in v5 (4) controls the main series and the error uniformly in the degree. |
| [Finding](#finding) | [C904 v272 height](../../claims/Yin_C_G0904_v272.md#height) | I checked the archimedean ratio and concavity in (5)–(6) as adapted in the integral proof. |
| [Finding](#finding) | [C904 v272 identity](../../claims/Yin_C_G0904_v272.md#reciprocal) | Equation (4) supplies the comparison of the two products when the common sum is nonzero. |
| [Finding](#finding) | [C345 v730 inequality](../../claims/Yin_C_G0345_v730.md#statement) | I checked the first cyclotomic term of (1) for both signed nontorsion quotients. |
| [Finding](#finding) | [C345 v730 auxiliary polynomial](../../claims/Yin_C_G0345_v730.md#auxiliary) | The degree, circle maximum and first exponent give the full field norm with every embedding counted. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, (9), all integer competitors, irreducibility, the unit property and reciprocity below the strict threshold. |
| [Finding](#finding) | [C147 v179 family](../../claims/Yin_C_G0147_v179.md#family) | I checked irreducibility, uniqueness of the maximal modulus, preservation of power degrees and the radius bound. |
| [Finding](#finding) | [C147 v179 traces](../../claims/Yin_C_G0147_v179.md#windows) | The series $-zP'_n(z)/P_n(z)$ vanishes through degree $n-2$. |
| [Finding](#finding) | [C147 v179 measure](../../claims/Yin_C_G0147_v179.md#measure) | The damped expansion and uniform coefficient estimate suffice for convergence to $\log2$. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#den09-u001) | The recorded definition belongs to the v1 preprint, section 1, pages 1–2. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | The logarithm uses Haar probability measure. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with the leading coefficient retained. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | The degree correction agrees with the separate height convention used in v5. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, section 1.2, pages 3–4, (1.2) applies after removing the monomial and allows boundary zeros. |
| [Finding](#finding) | [BGH21 edition](../literature/BGH21/Yin_U001.md#bgh21-u001) | The source record identifies the inspected v5 preprint and pages. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | Section 2, page 4 uses local degrees in any containing field and the primitive minimal polynomial. |
| [Finding](#finding) | [BZ97 sum](../literature/BZ97/readme.md#sum) | Corollary 2.1 on page 105 permits integer sum zero and the height convention on page 103 gives (9). |
| [Finding](#finding) | [DTU17 kernel](../literature/DTU17/readme.md#edition) | Version 3, section 2.1, page 15 gives the index $M-1$ kernel after conversion to radians. |
| [Finding](#finding) | [AD99 scope](../literature/AD99/Yin_U001.md#ad99-u001) | I accepted the recorded published statement of Theorem 1.6 for the separation step in v2. |
| [Finding](#finding) | [AD99 product](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | At rank two the logarithm has exponent 212 for the product of heights with the joint degree. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Lemma 5.9 and Theorem 5.10 give degree $d$ for the primitive root of order $2d$ here. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | The recorded qualification for the coefficient lemma leaves the strict theorem applicable. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The monic irreducible minimizer has a nonzero root different from one and multiplicative measure below the cubic threshold. |
| [Finding](#finding) | [LM04 count](../literature/LM04/Yin_U001.md#lm04-u001) | The trivial multiplier gives the same exponential scale as the direct count in v2. |
| [Finding](#finding) | [LM04 normalization](../literature/LM04/Yin_U001.md#rational) | The calculation avoids the disputed sentence about positive rational arguments. |
| [Finding](#finding) | [LM04 determinant](../literature/LM04/Yin_U001.md#vandermonde) | The normalized Vandermonde row estimate agrees with the method used in v2. |
