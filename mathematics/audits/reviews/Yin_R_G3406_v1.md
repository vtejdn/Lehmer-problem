---
author: Yin
---

# Simultaneous arc interpolation and the disk construction in C1036 v8

## Finding

I found the full argument of [C1036 v8](../../claims/Yin_C_G1036_v8.md#statement) valid at its stated scope.
The test is equivalent to a fixed saving on an infinite subsequence of the given sequence of strict integer records.
The disk condition is sufficient for a divergent saving, and the real example violates the arithmetic estimate at a growing power.
The existence of such disks on shrinking integer records and the unrestricted Mahler measure problem remain open here.

I completed this intermediate proof review at 2027-01-01T18:34 UTC for Sheng Yin, the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire working file with SHA-256 `25081DC17ACE9F2B5497CB12E7DC0A993B0A0BD0686A646AD1AE1221665A5DD9`, including the stated limits.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories and selectors excluded.
I then checked the relevant decisions, earlier findings, the underlying norm calculation and the local source evidence at the interfaces identified below.
I used no proposer discussion or defenses.
This finding addresses the intermediate claim only and makes no Task decision.

### Arithmetic and the quadratic mean

I read a strict record as a monic integer minimizer in C933 v35 (9), with all nonzero integer polynomials of degree at most $d$ admitted as competitors.
The logarithm includes $\log|A|$ for the leading coefficient $A$.
Removing powers of $X$ and applying the centered formula to the remaining polynomial cancels the negative root logarithms and permits circle zeros with integrable logarithms.
Strict decrease excludes zero roots by removal and proper factorizations by additivity and nonnegativity on integer factors.
Below $\log 2$ the nonzero constant coefficient has absolute value one.
Smyth's strict threshold applies eventually since $e^\mu\to1$ and the irreducible polynomial has positive measure.
This gives reciprocity, and the unit product gives $\sum_j|s_j|=2\mu$ and $\max_j|s_j|\le\mu$.

For any $k\ge1$ a degree drop to $L=\mathbb Q(x_1^k)$ makes the norm $\gamma$ of $x_1$ down to $L$ a unit of lower degree.
Above each embedding of $L$ the common modulus makes the sum of positive log moduli equal to the positive log modulus of the norm image.
Counting embeddings gives $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$, contradicting strict decrease even at equality of measures.
Thus $P_{[k]}$ is primitive, squarefree and monic of degree $d$ with measure $k\mu$.
For its one layer the off-diagonal cost is at most $2(d-1)k\mu+d-1$ since the absolute discriminant is a positive integer.
The diagonal costs at most $d\log(2d)$, giving (8) for every $k$.

The first frequency of this powered estimate bounds the phase mean by $e^{1/d}\sqrt{(2k\mu+1+\log(2d))/d}+2kh$ after removing radial damping.
This is $O(\tau_N)$ uniformly through $2N$.
At the original phases the squared error of $H$ from one is bounded by $O_M(\min(1,N|s_j|))$, including the indices with $N|s_j|>1$.
Averaging costs $O_M(Nh)$.
The Fourier coefficient sum of $|H-1|^2$ is at most $(M+1)^2$, so the phase comparison gives the first estimate in (9).
The pointwise bound $\log^+|H|\le |H-1|$ and Cauchy–Schwarz give the second.

### Smoothing and necessity at all selected lengths

Reflecting each exterior zero extracts precisely its positive logarithm on the circle.
At a circle zero the radial logarithms admit an integrable majorant by a constant plus the absolute logarithm of angular distance, so convolution at fixed $b>0$ gives (10).
Inside the disk each reflected factor costs at most $(b-|s|)/2$ when the damping increases from $|s|$ to $b$.
For $s>0$ reversal with degree bound $l$ adds $ls$, even if the degree is smaller than $l$.
This gives $l(b+s)/2$ on both sides, including $|s|=b$.
Taking $p=X^NH$ and subtracting $Ns$ gives exactly $Nb$ in (12).

For (2) the product $H(X)=F(X)F(X^{-1})$ removes every common translation of the exponents and has coefficient sum at most $C^2$.
Reciprocity preserves every prescribed value and reality gives $H=|F|^2$ on the circle.
Since $m(H)\le-2\delta$, the nonzero polynomial $X^N(H-1)$ vanishes at $d$ distinct points, forcing $2N\ge d$ for $N=D(F)$.
In particular $N\to\infty$ and $\tau_N\to0$.

For every qualifying closed interval of length $\ell$ the kernel is at least $\gamma/\ell$ throughout that interval when centered at any of its points.
The numerator is bounded below by a constant times $\ell$ up to $2\pi$, and the denominator is at most $4\ell^2$.
With $dt$ in (13) the negative contribution is at least $\gamma K(1+N\ell)/(2\pi)$.
This absorbs $2\log C+N\ell$ with the margin in (14) for all $|s|\le\ell$.
It excludes roots even at the angular endpoints and at $|s|=\ell$ and rules out the full circle on the tail.

Maximal dyadic intervals cover every qualifying interval, have disjoint interiors and inherit the upper bound $K(2\ell+4N\ell^2)$ from their failing parents.
On their union $|H-1|\ge1-e^{-100}$, giving total length $O_C(\tau_N)$ by (9).
Outside it, continuity along shrinking dyadic intervals bounds $v_-$ by $K$ except possibly at finitely many zeros.
The inequality $\min(K,v_-)\le K|H-1|/(1-e^{-K})$ makes that outside integral $o(1)$.
Since the total negative integral in radians is at least $4\pi\delta$, summing the parent bounds leaves a fixed positive lower bound on $N\sum_I\ell_I^2$.
Removing every interval with $N\ell_I<\eta/\tau_N$ costs only $O_C(\eta)$ in this last sum.
A sufficiently small fixed $\eta$ leaves a finite nonempty family at each late index, and $m_I\le17N\ell_I$ gives $O_L(N\tau_N)$ rows counting shared endpoints separately.

### The dual and the converse

For a real symmetric Laurent polynomial the coordinates are $b_0=[X^0]H$ and $b_k=2[X^k]H$ for $k>0$, so their absolute sum equals $\lVert H\rVert_1$.
The constant vector of values is $Ae_0$, and the objective in (15) has compact sublevels and positive attained minimum $t_*$ on the feasible set.
Scaling both $b$ and the independent box coordinates in $\mathcal K$ shows that membership of $(\mathbf1,0)$ in $t\mathcal K$ is equivalent to feasibility with objective at most $t$.
For every real-linear $\lambda$ on the real space underlying $\mathbb C^d$ with $\lambda(\mathbf1)=1$ and every real row array $u$, the support value at $(\lambda,-u)$ is exactly the sum in (1).
The box contributes one term for each incidence, even for coincident sample points.
Thus $1\le t_*\kappa$.
For each $0<t<t_*$ strict separation from the compact convex set gives a functional with positive value on $(\mathbf1,0)$ since the set contains zero.
Normalizing it gives $t\kappa<1$, hence $\kappa=1/t_*$ without a rank hypothesis or any attainment assumption for the infimum.
The same $H$ in (14) therefore gives $\kappa\ge C^{-2}$ for the entire family.

Conversely one minimizing vector gives all sample bounds and $\lVert b\rVert_1\le1/c$ simultaneously.
On each interval the $m$ real nodes are distinct in its interval representation.
Summing the absolute product bases costs at most $2^{m-1}(m-1)^{m-1}/(m-1)!\le(2e)^{m-1}$.
The real cosine sum has $m$th derivative bounded by $N^m/c$.
At any additional point choose the multiple of the monic node product that agrees there with the interpolation error.
Their difference has $m+1$ zeros, so $m$ applications of Rolle's theorem bound the error by $(N\ell)^m/(c\,m!)$.
The error at a node is zero.
Both $17\log(2e)-100$ and $16\log(e/16)$ are less than $-1$, so $\min_I N\ell_I\to\infty$ absorbs the fixed prefactors uniformly in (16).
Integrating on disjoint interiors and using (9) for the positive part gives $m(H)\le o(1)-c/(2\pi)$ with span at most $2N$.
This proves (2) with $\delta=c/(4\pi)$ eventually.
A failure of convergence of the nonnegative infima on any admissible subsequence gives a further subsequence with a fixed positive lower bound, allowing the common $c$ to decrease.

### Comparison on the disk and analytic cutoff

In (18) the factor left after Cauchy–Schwarz has squared weights $e^{-2(b-1/d)k}/k$ with $b-1/d\ge15a$.
For angular distance $r\le a$ the weighted sum with the difference factor is $O(r^2/a^2)$.
For $r>a$ the ranges through $1/r$, between $1/r$ and $1/a$, and above $1/a$ cost respectively $O(1)$, $O(1+\log(r/a))$ and $O(1)$, allowing the first range to be empty.
The chord comparison converts this into the required growth on the circle.
On the disk of radius $4a$ the angular change is $O(a)$ and $\lvert\log|v|\rvert\le8a$, so (11) gives (19).

For $v_y=w(y)e^{-it_0}$ the denominator $|1-v_y|$ is at least $8a/(1+8a)$ because $\max(1,|y|)\le1+|\zeta-y|$.
Writing $\rho=e^{-b}$ gives $|1-\rho v_y|\le |1-v_y|+b\ll |1-v_y|$.
In the logarithm estimate the difference of the squared moduli equals $(1-\rho)(1-\rho|v_y|^2)-(1-\rho)|1-v_y|^2$.
Dropping the last term gives the upper bound used in the proof.
The resulting Poisson fractions sum to at most $d+O(\sqrt E/a)$ by the geometric series and the weighted sum $\sum k e^{-30ak}=O(a^{-2})$.
Thus the center deficit $M-\log|R(\zeta)|$ is $O(B_0)$.
Every closed subdisk in the $4a$ disk is free of zeros, so integrating the centered circle means in radius gives the area mean identity.
Nonnegativity and the area ratio four transfer the bound to the entire $2a$ disk, yielding (17) with constants independent of the configuration.

The coefficients of $D_p^J$ sum to one on at most $Jp$ positions, so $Z_0\ge1/(Jp)$ and the geometric sum gives (22).
The normalized self-convolution of the interval indicator gives the tent with nonnegative Fourier coefficients of sum at most one on every finite frequency set.
Translation preserves their moduli, hence $\lVert\phi*K\rVert_1\le3$.
For $y$ in the support of $\phi$ the Taylor circle of radius $a/2$ lies inside the $2a$ disk.
Absolute convergence of the reciprocal factor expansions there gives the coefficient bounds used with (17).
For $|z-y|\le a/4$ the integrated tail costs at most $2e^{O(B_0)}2^{-J}$ by the mass of $K$.

For $r=|z-y|/a\ge1/4$ the Taylor polynomial contributes at most $J e^{C_5 B_0}\max(1,r)^{C_5 B_0}\max(1,2r)^J$ after multiplication by $R(z)$.
Through $r=1$ the kernel leaves a geometric factor at most $(2(8/1000)^2)^J$.
Above one the residual power is $r^{C_5B_0-J}\le1$ eventually, with geometric factor $(2(2/1000)^2)^J$.
The subtracted constant satisfies the kernel bound alone.
Since $B_0=o(J)$ and $p=O(J)$, (23) is uniform.
Condition (20) gives $d=o(J/a)$ and $J/a=O(J^2)$, so summing the coefficient errors over the support still gives $o(1)$.

The plateau of $\phi$ leaves chord distance at least $a/(8\pi)$ from the smaller arc to points where $\phi\ne1$, giving the stated exponential leakage bound.
The Laurent multiple $U$ vanishes at every root, all of which are nonzero.
The product of $1-U$ and its coefficient conjugate is real, equals one on the conjugation-invariant root set and has coefficient sum at most $(4+o(1))^2$.
The second factor is bounded on the circle, so the first factor's exponential saving survives on an arc of probability $a/(16\pi)$.
This gives the integral in (21) and the stated absolute support bound.

### Powers, the necessary covering estimate and rounding

Under (4) the ratio of $B_0+1/a$ to $da/(q\mu)$ tends to zero by the two divergent ratios and $q\mu\to0$.
Rounding up their geometric mean gives (20), $aJ\to\infty$ and $qJ\mu/(ad)\to0$.
Substitution of $X^q$ preserves the integral and coefficient sum, multiplies the span by $q$ and maps every prescribed node to a zero of $R$.
For (6) let $b_d$ denote its right-hand scale.
It tends to zero and dominates $1/d$, $\sqrt{q\mu/d}$ and, up to an absolute factor, $q\mu(1+\sqrt E)/d$ by (8).
If the maximum distance divided by $b_d$ diverges on a subsequence, taking one eighth of that distance capped by $\sqrt{b_d}$ still gives $a/b_d\to\infty$.
A maximizing point then satisfies (4), contradicting exclusion of (2) by (5).

For any permitted pair orbit the original rectangle is invertible by interpolation first in the second coordinate and then in the first.
In v4 the squarefree reductions preserve this invertibility, and a common matching pair of starting precisions gives all subset products before rounding.
Arbitrarily large spacings give arbitrarily large common multiples of $n_0$ as differences.
In v6 the ordinary transposed evaluation matrix of the rectangle sends the enlarged evaluation matrix to an integer matrix with the same kernel by Galois invariance and the unit property.
Clearing denominators in a rational basis gives integral vectors spanning the real kernel containing $F-1$.
At fixed data the normalized rounding error beyond the original approximation is bounded by half the sum of their coefficient norms times $2^{-s/n_0}$ for every positive weight.
Thus one sufficiently large available $s$ gives tolerance $e^{-c_2J}$ for all those subsets, with every orbit value, finite order and disjoint product preserved.
Zero weights permit the constant one, including when all graphs are empty.

Adjoining the rectangle costs a total span of $O(d+qJ/a)$, hence a vanishing product with $h$.
The normalized coefficient bound gives a uniform bound everywhere and the error estimate gives modulus at most $2e^{-c_2J}$ on the full inverse image of the arc, for every second coordinate.
The product logarithm is integrable by the leading coefficient argument of v6, and the inverse image still has probability $a/(16\pi)$.
The resulting divergent saving is relative to $W_s(T)$ for positive-weight subsets at selected precisions.

### Real reciprocal example and arithmetic restriction

The negative pair contributes measure $\mu$ and the conjugate circle pairs avoid the $8a$ disk since $2\sin(5a)/a\to10$.
The uniform $O(a)$ mean of a pair and independence give $\mathbb E|S_k(R)|^2=O(n+n^2a^2)=O(n)$.
Summation gives expected energy $O(n\log(2n))$.
Only tuples with at most four distinct indices survive in the centered eighth moment.
The union bound over $n^2$ frequencies thus costs $O(n^2n^4/n^7)=O(1/n)$, compatible with the energy event of probability at least $3/4$ and almost sure distinctness.

Here $J=\lceil\sqrt n\log n\rceil$ satisfies (20) at degree $n$ and $aJ\to\infty$.
For $q=n^2$ the complete fibers annihilate both sums away from multiples of $q$.
At $k=q l$ the factor $q$ in each sum and the denominator $q l$ give $E_d(P_0)=qE_n(R)$ since $d=nq$.
The exponent bound $O(qn\log n)$ gives span cost $O(1/\log n)$ and squared gap cost $O(n\log n/q)$.
Every fixed multiple of that span lies within the tested frequency range eventually, with normalized phase errors $O(n^{-1/8})$.

The diagonal of the nonnegative Fejér sum gives $4n(n-2)$ against a constant contribution $(n-2)^2$.
Thus the unweighted sum of squared circle sums below $4n$ is bounded below by a positive constant times $n^2$.
The two folded real roots cost at most four per term after halving that bound, and the weights are bounded below by a constant times $1/n$.
Consequently $E_d(R)\gg n$ and the repeated powered list has energy $\gg q^2 n$.
The right-hand side of (8) divided by $q^2 n$ is $2\mu+(1+\log(2d))/q\to0$.
Here $q\mu\to\infty$, which is allowed in (8) and lies outside the hypothesis on powers in (4).

At fixed $n$ all initial roots are distinct and nonreal since $q$ is even and the real base roots are negative.
Independent changes of the positive angles of conjugate pairs and reciprocal quadruples preserve the moduli, reality and reciprocity.
For equal moduli only countably many angle choices are forbidden at each step, and unequal moduli preclude a root of unity quotient.
The summable energy majorant at fixed $d$ works also for the powered list at collisions.
The finitely many phase bounds persist by continuity, and moving angles by less than $1/q$ increases the maximal gap by at most $2/q$.
The Lagrange correction tends to zero in coefficient sum at fixed $n$ because the original nodes are distinct and all residuals vanish there.
Conjugation makes the correction real and its degree is below $d$.
One can therefore impose the error $e^{-c_2J}$ along with all the preceding restrictions before passing to the sequence.
The original small set still gives a divergent saving and all common positive powers now have distinct values.

### Evidence and limits

I checked the selected decisions for the fixed input claims and the relevant earlier findings against the mathematical inputs used here.
The phase comparison, radial inequalities and tent bounds are justified locally in v8.
The earlier dominance and projection results give context only.
I accepted the cited source statements at the scope of the local inspections, including the strict Smyth threshold, the centered Jensen formula and strict finite-dimensional separation.
The interpolation source supplies the finite basis on distinct nodes and the kernel source fixes the index convention.
I checked the remainder, normalization and decay estimates in this argument.
I did not re-audit the original external proofs or undertake a formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1036_v8.md#origin) | I checked how the stated comparison with v4 through v6 distinguishes the present interpolation problem. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v8.md#statement) | I checked the normalization, both subsequence quantifiers, (1) through (7) and the scope of the arithmetic comparison. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G1036_v8.md#moments) | I checked the all-power bound (8), removal of radial damping and both estimates in (9). |
| [Finding](#finding) | [Radial estimates](../../claims/Yin_C_G1036_v8.md#radial) | I checked (10) through (12) on both sides of the circle, including zeros and the endpoint radii. |
| [Finding](#finding) | [Arc selection](../../claims/Yin_C_G1036_v8.md#arcs) | I checked symmetrization, maximality, (13) and (14), discarded scales, endpoint exclusion and the row count. |
| [Finding](#finding) | [Duality and converse](../../claims/Yin_C_G1036_v8.md#dual) | I checked (15) over the real spaces, the common vector, interpolation in (16) and the return to a fixed saving. |
| [Finding](#finding) | [Local comparison](../../claims/Yin_C_G1036_v8.md#disk) | I checked (17) through (19), including the center loss and transfer of the lower bound by area averages. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G1036_v8.md#kernel) | I checked (20) through (23), the two Taylor ranges, coefficient control, support and conjugation. |
| [Finding](#finding) | [Substitution and rounding](../../claims/Yin_C_G1036_v8.md#rounding) | I checked the choice of $J$, the contrapositive for (6) and simultaneous preservation of the orbit values. |
| [Finding](#finding) | [Real example](../../claims/Yin_C_G1036_v8.md#example) | I checked the joint probability bounds, lifting by complete fibers, span, gaps and frequencies in (24) and (25). |
| [Finding](#finding) | [Powered energy](../../claims/Yin_C_G1036_v8.md#powers) | I checked (26), preservation under perturbation, exclusion of every torsion quotient and exact correction at the nodes. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1036_v8.md#limits) | I checked the remaining arithmetic question and the distinction between the relative saving and an absolute estimate. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, units, reciprocity and the degree of every power. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm product in (17) through (19) used by C933 and the extra contradiction from strict minimality. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) with $r=d$ and one squarefree layer for every powered record. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | I checked the reflected distance comparison and the centered triangular Fourier coefficients. |
| [Finding](#finding) | [C926 v21](../../claims/Yin_C_G0926_v21.md#poisson) | I checked the factor and reversal comparisons in (12) used to vary the smoothing radius. |
| [Finding](#finding) | [C345 v933](../../claims/Yin_C_G0345_v933.md#sampling) | I checked the boundary loss in (6) and the radial limit at a circle zero. |
| [Finding](#finding) | [C1036 v5 statement](../../claims/Yin_C_G1036_v5.md#statement) | I checked the coefficient threshold and span hypotheses quoted for context. |
| [Finding](#finding) | [C1036 v5 phases](../../claims/Yin_C_G1036_v5.md#orbit) | I compared the frequency range in (5) with the direct one-variable bound in v8. |
| [Finding](#finding) | [C1036 v4 statement](../../claims/Yin_C_G1036_v4.md#statement) | I checked the places, graphs, weights, exact valuations and common precision in (2). |
| [Finding](#finding) | [C1036 v4 evaluation](../../claims/Yin_C_G1036_v4.md#matrix) | I checked the rectangular interpolation and integral coordinate criterion. |
| [Finding](#finding) | [C1036 v4 local index](../../claims/Yin_C_G1036_v4.md#single) | I checked the good-prime projector, congruence index and coefficient box used to obtain representatives. |
| [Finding](#finding) | [C1036 v4 finite data](../../claims/Yin_C_G1036_v4.md#finite) | I checked cancellation of the surplus orders and congruences at determinant primes. |
| [Finding](#finding) | [C1036 v4 common choice](../../claims/Yin_C_G1036_v4.md#infinite) | I checked joint matching before subset selection and the large spacing argument. |
| [Finding](#finding) | [C1036 v6 statement](../../claims/Yin_C_G1036_v6.md#statement) | I checked product logarithm integrability and every hypothesis and quantifier of (1). |
| [Finding](#finding) | [C1036 v6 rounding](../../claims/Yin_C_G1036_v6.md#approximation) | I checked the integral spanning vectors, exact values and uniform normalized errors including empty graphs. |
| [Finding](#finding) | [C1036 v6 powers](../../claims/Yin_C_G1036_v6.md#powers) | I checked the comparison with the growing coefficient bound in (2). |
| [Finding](#finding) | [C1036 v6 unrestricted spans](../../claims/Yin_C_G1036_v6.md#long) | I checked the fixed-input qualification on the comparison in (4). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient, multiplicities and circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked TIFR Part I (1.2) for the root formula and for each translated disk free of zeros. |
| [Finding](#finding) | [BV04 U001](../literature/BV04/Yin_U001.md#bv04-u001) | I checked the seventh printing, Section 2.5.1, for strict separation of an exterior point from a compact convex set. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked DLMF 1.2.8, (3.3.1) and (3.3.2), for distinct real sample nodes and distinct complex roots. |
| [Finding](#finding) | [DTU17](../literature/DTU17/readme.md#edition) | I checked the index and normalization on page 15 of arXiv v3 for both kernel sizes. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 at the irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked why the constant endpoint of the coefficient lemma has no effect on the cited theorem. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the conversion of the discriminant to ordered root distances in the layer argument. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the root evaluation convention for the resultant of a monic polynomial and its derivative. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the conjugate orbit and fixed field facts behind the integer evaluation matrices. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope of the embedding product used in the norm descent. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the coverage of the strict record reduction and the equality case of norm descent. |
| [Finding](#finding) | [R2283](Yin_R_G2283_v1.md#finding) | I checked the coverage of the one-layer discriminant estimate and its signs. |
| [Finding](#finding) | [R3395](Yin_R_G3395_v1.md#finding) | I checked the earlier coverage of simultaneous products and arbitrarily large common spacings. |
| [Finding](#finding) | [R3397](Yin_R_G3397_v1.md#finding) | I checked the coverage of matching before subset choice and integral descent. |
| [Finding](#finding) | [R3402](Yin_R_G3402_v1.md#finding) | I checked the coverage of the evaluation kernel and exact preservation of orbit values. |
| [Finding](#finding) | [R3403](Yin_R_G3403_v1.md#finding) | I checked the coverage of zero weights and the order of tolerance and precision choices. |
