---
author: Yin
---

# Independent review of the uniform discriminant deficit in C933 v245

## Finding

I found no mathematical gap in (1) or (2) of [C933 v245](../../claims/Yin_C_G0933_v245.md#statement) for $0<\mu\le1$.
The bound is uniform over the stated squarefree products of nontorsion units, including products with arbitrarily many identifications under powering.

I performed this review at 2026-12-30T17:02 UTC for Sheng Yin as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing the proof.
I checked the entire working candidate with SHA-256 `43491545696487D4A6473074C6D1B37D768C2239D1F2FEF34E96F93CCB7038AC`.
The assignment identified the research setting, earlier adoptions and the points to test.
I first formed findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
I then checked the relevant decisions, earlier findings and local source records.
The bodies of v238, v239, v243 and v244 before their decisions, with one terminal line feed, match the candidate hashes in R2911, R2914, R2917 and R2918 respectively.
I used these findings to check the scope of the inputs and independently checked their applications here.

### The minimum and the prime

A finite invariant set of distinct algebraic units defines a monic squarefree integer polynomial with constant term of modulus one.
At measure zero every modulus would be one, and the integral polynomials formed from the lists of positive powers would have bounded coefficients at fixed degree.
Their finite union of root sets would force torsion.
The squared Vandermonde bound gives $A_+(V)\ge4|V|-2(|V|-1)m(V)\ge2|V|$ for each nonempty set of measure at most one.
The empty set contributes zero.

Failure of a uniform constant supplies a failure for each fixed $c$ in a sequence decreasing to zero.
Minimizing the integer degree over the entire range $0<m\le1$ gives (3) at that same $c$ for every smaller degree in the range.
This includes measures larger than the failing $\mu$ and applies independently to each nonempty center set.
Since $cM(\mu)>2$ and $M$ is bounded on each $[\eta,1]$ with $\eta>0$, the failing measures tend to zero.

With $\rho=1$ the parameter of v239 is $\mu$, and $-2\le E(T)<cM-4$ gives its required $O(M)$ bound.
Here $\log Z=2L/3+\log L$, so the count on $[Z,2Z]$ is asymptotic to $Z/\log Z\sim3/(2t^2)$ and $p\mu\le2tL=o(1)$ uniformly.
Powering maps $U_p$ bijectively to $(\Omega\cap F_{p,1})\setminus(\Omega\cap F_{p,2})$.
Thus $m(U_p)\le\mu/p$, excluding equality of $U_p$ with $\Omega$.
In v239 (5) the intersection bounds use the nonnegative log resultant of the two disjoint differences and a union of size at most $2n$ and measure at most two.
The kernel subtraction checked below at scale $n$ controls the difference of the two intersections, and the completed product on its pairs costs at most $\mathcal B_p$.
Consequently $A_+(U_p)\ll A_+(T)$ since $A_+(T)\ge2n$.
Applying (3) and $M(m(U_p))\ge p^{1/3}M$ for a nonempty return gives $|U_p|/n\ll p^{-1/3}$.

If the minimum singleton fraction stays above $\delta>0$ on a subsequence, the fraction eligible for v239 (7) is at least $\delta/2$ throughout its prime interval.
I checked that coincidences between primes preserve the gain in that estimate.
For each prime the orbit of any eligible source point maps injectively to a complete orbit of equal size outside $\Omega$.
The ratio of their positive measures determines $p$ and the orientation.
The target polynomial is the source polynomial modulo $p$ by Frobenius on the symmetric functions.
Evaluating it at each source root and dividing by $p$ gives algebraic integers with nonzero integral product, yielding at least the source degree times $\log p$ in the log resultant.
The Euclidean length in v239 preserves the sum of squares and increases pair coefficients by nonnegative amounts constant on orbit pairs.
On the distinguished pairs the target has zero base coordinate, giving a gain in each order of at least $c_p/(2\sqrt{R_1})$ in the coefficient by rationalization.

For $c_p=\epsilon t$ on the interval and zero elsewhere, $R_1=1+O(\epsilon^2)\le2$ for small fixed $\epsilon$.
The depth $v=\mu/(nL)$ is admissible and $\log(2/(nv))=L+\log(2L)$.
The total mass and absolute log moment of the weighted power list are $nC$ and $2\mu H_1$ in the notation of v239.
Thus $nvC^2\ll(t^3+\epsilon^2t)/L$, $\sum c_p^2\log p\ll\epsilon^2 L$ and $2\mu C H_1\ll L+\epsilon^2 M$ for $\epsilon\le1$.
The radial subtraction has the favorable sign.
Summing the gains over $\asymp t^{-2}$ primes gives a lower bound of order $\delta\epsilon M$.
This contradicts $E(T)<cM-4$ by fixing $\epsilon$ sufficiently small in terms of $\delta$ and then using $L/M=t\to0$.
This proves the assertion about the minimizing prime without any hypothesis on collisions.

### Layers and repeated charges

Eventually $s_p<1$ gives $n_j\le n_1<n$, and $\mu_j\le p\mu<1$ allows (3) on every nonempty layer.
Counting an image $r_y$ times gives $\sum n_j=n$ and $\sum\mu_j=p\mu$, so $x_j=pn_j/n$ and $y_j=\mu_j/\mu$ are nonincreasing with mean one and have common zeros by positivity.
Completing the larger fiber in each ordered pair, choosing the second at equality, gives exponent $\min(r_y,r_{y'})$.
The added factors have nonzero integer product on each invariant collection of pairs.
Within fibers the first entries multiply with their multiplicities to a rational unit and the nontrivial quotients occur equally often among primitive $p$-th roots.
This gives the subtraction in $G$ with denominator $p-1$ and the positive sign of $\mathcal B$ in (4).
The shift by four is additive in the layer sizes.

Dividing (4) by $cnM$ gives $\bar P+\sum D_j+G/(cM)+\mathcal B/(cnM)<1$ with all terms nonnegative.
In particular $\bar P<1$ precedes the use of v244 (1).
The ratio $M(\mu_j)/M$ gives exactly its $f(y_j)$ on nonempty layers, and eventually $p\ge17$, $L\ge10$ and $\log p\le L$.
I checked the tangent estimate there using the positive uniform lower bound for $f''$ on $(0,10]$.
For $x\ge1/2$ the mixed term costs $O((x-1)^2/x)=O(\Psi(|x-1|))$ after completing the square.
For $x<1/2$ this last variation is bounded below by $1/6$, and for $y>10$ the negative linear term absorbs the constant in $x\le2+3\Psi(|x-1|)$.
This also covers the simultaneous zeros by the small $x$ case.
Hence $1-\bar P+W\ll V$ and $V>0$, excluding even the case of all full fibers.

Reflection takes a drop at $r$ to $p-r$ and a layer at $j$ to $p+1-j$.
The truncated last interval still satisfies (6) since $p/4-1\ge m/4$ for the primes in use.
The enlarged left ranges of v244 lie in $[m/4,4m]$, so at most five dyadic sizes can contain a given index on each side.
The endpoint groups have at least $m/8$ indices even for $m=1$.
They control $h_I x_{a+1}$ and $h_I\Psi(\omega_I)$ by monotonicity as in v244.
The nonnegative remainder $Q_j$ there has mean at most $CV$, which makes the errors in its (3) summable.
For the reverse bound on $V$, telescoping toward the middle and using Jensen weights proportional to $2^{-k/2}$ charges a block of size parameter $m'$ at most a constant times $(m'/p)\sum_{k\ge0}2^{-k/2}$.

Each ordered pair of exact fiber sizes indexes an invariant collection with nonnegative total log contribution.
Its charge to $\mathcal B_{a,b}$ occurs at most as often as the first size belongs to a layer range.
This argument permits arbitrary multiplicities and individual negative logarithms.
The same overlap bound applies to $\sum D_j$.
Together with $mn_{a+1}=nh_I x_{a+1}$ and $cM>2$ this gives both parts of (7) with absolute constants.

### Arithmetic at one place and the entropy estimate

I reconstructed the valuation bound for all $r=r_y<p$.
Choose integers $a_0,b_0$ with $a_0r+b_0p=1$.
Then $\beta=(\prod_{x\in C_y}x)^{a_0}y^{b_0}$ is a unit fixed by the stabilizer of $y$ and $\beta^p=y$.
This uses the whole fiber, which can meet several irreducible factors.
At the chosen place the inertia order in each of the two Galois extensions over $\mathbb Q$ and over $\mathbb Q(y)$ is its ramification index by the degree formula and surjectivity on the finite residue fields.
Their ratio gives $|Iy|=e_y$ by the tower law even for nonnormal $\mathbb Q(y)$.

Normalize the valuation by $v(p)=1$.
For $h\in I$ the depth of $\beta-h\beta$ is positive.
Simultaneous $p$-th powering raises any finite positive depth $d$ to at least $\min(1+d,pd)$ by the binomial formula.
For $q=p^{fk}$ with $f$ the residue degree in $\mathbb Q(y)$, the difference $\beta^q-\beta$ has depth at least $1/e_y$ by reduction in that field.
Its conjugate by $h$ has the same bound.
Letting $k$ increase and comparing the three differences gives $v(\beta-h\beta)\ge1/e_y$, including equality of the powered elements.
The nontrivial $1-\zeta^i$ for a primitive $p$-th root $\zeta$ all have depth $1/(p-1)$ by their product and their unit ratios.

For each of the $e_y-1$ distinct other images $hy$, the $r(p-r)$ added differences between the two equally sized fibers have the form $\xi\beta-\eta h\beta$ for $p$-th roots of unity $\xi,\eta$.
Their depths are at least $1/\max(e_y,p-1)$ by splitting off $\xi(\beta-h\beta)$.
Changing the first image gives disjoint ordered occurrences.
All remaining factors are integral at this place and the whole product is a nonzero rational integer.
Thus these depths can be summed before multiplying by $\log p$, even for a selection that varies within a Galois orbit.
For $e_y>(p-1)/(2\sqrt p)$ the ratio $(e_y-1)/\max(e_y,p-1)$ is at least $1/(4\sqrt p)$ eventually, including $e_y>p-1$.
Since $r(p-r)\ge(p/2)\min(r,p-r)$, the contribution per selected image is at least $m\sqrt p\log p/8$ up to $r=p-1$.
Each such image contributes $m/n$ to $h_Iv_I$, proving the first inequality in (8).

For $2\le r<\sqrt p$ the product of $1-x/\beta$ omitting $x=\beta$ belongs to $\mathbb Q(y)$ and has depth $k/(p-1)$ with $k=r$ or $r-1$.
The value group forces $e_y k\ge p-1$, excluding the first part.
The entropy difference between the mixture and its component mean is the weighted sum of the relative entropies of the uniforms against $\pi$.
Each is nonnegative, and the singleton contribution is exactly $s_p\log(1/\pi_1)$.
The chord estimates for $g_p$ on $[\sqrt p,p/2]$ and $[p/2,p]$ give $rg_p(r)\gg\min(r,p-r)\log p$ there.
Consequently the second part in (8) and the nonsingleton contribution in (10) are each $O(cV/\sqrt L)$ since $M/(\sqrt p\log p)\ll L^{-1/2}$.
For $x_1\le2$ the singleton term in (10) obeys the same bound by $\pi_1\le2/p$.
For $x_1>2$ one has $\Psi(x_1-1)=(x_1-1)^2/x_1\ge x_1/4$ and $s_p\le x_1/p$, giving at most $4V/\sqrt p$.
Both estimates are relative to $V$ however small it becomes.

### Local comparison and the first drop

The action of inertia on $\zeta$ has order $p-1$ by its depth calculation and the cyclotomic degree.
The stabilizer of $y$ therefore acts with at least $(p-1)/e_y$ multipliers about the origin $\beta$.
For every nonsingleton counted by $u_I$ this is at least $2\sqrt p$.
I checked the separation argument of v240 used in v243.
The affine commutator gives translations of cost at most four times the symmetric difference, and orthogonality bounds each nonzero normalized multiplier sum by $\sqrt p/|H|\le1/2$.
The mean translated symmetric difference is therefore at least $r(1-r/p)$.
Two admissible sets with different centers thus have distance at least one eighth of the sum of their cutoff values.
Subtracting their distances to a given set excludes competing centers of positive weight in v243.
The resulting choice is equivariant under affine maps and the weights are invariant.
Using the cutoff at both endpoints gives $w_y\ge m/2048$ for the indicated images by (6).

In v243 the old coefficient for an interior pair at a given shift is the intersection size minus $a$ after subtracting the added differences.
For comparable layer counts $l,l'$ the squared difference of the two adjusted square roots is at most $3(33/32)^2D/(4(511/512))$, where $D$ is the size of the symmetric difference and the old coefficient is assumed positive.
Adding the center discrepancy of at most $D/32$ leaves a bound by $D$.
For a ratio at least two the product of square roots already dominates the smaller count.
A nonpositive old coefficient costs nothing in the comparison.
Across the upper endpoint the cutoff gives $w\le l(1-l/(b-a))$ for the interior size, and a size at most $a$ contributes no layers.
The coefficient increases are constant on triple orbits.
On each such orbit the product of the differences divided by the corresponding units is a nonzero rational integer, and the removed unit logarithms sum to zero.
Thus real coefficient increases preserve the inequality after summation.
With $N=n_{a+1}>0$, the sum of the squared remaining weights plus the integrated center count equals $\sum_{j=a+1}^b n_j$.
This cancels the $\log N$ term at depth $1/N$ and leaves $O((b-a)N)$ since $p\mu\le1$ and $n_j\log(N/n_j)\le N/\exp(1)$ for nonempty layers.

Off the first left interval, $u_I>0$ implies $a+1\gg\sqrt p$ by the size bound on the left and reflection on the right.
Thus $\omega_I/p\le1/(a+1)=o(1)$ uniformly there.
The sets $V_z$ are invariant sets of distinct nontorsion units of size at most $N<n$ whose powers lie injectively in $F_{a+1}\setminus F_b$.
Their measures are at most $(\mu_{a+1}-\mu_b)/p=\mu\omega_I/p$ and their integrated cardinality is at least $nh_Iu_I/2048$.
Positive weight thus forces $\omega_I>0$.
On each nonempty set (3) gains the factor $(p/\omega_I)^{1/3}$ since the logarithmic factor in $M$ can only increase.
Integration is a finite sum and the extra shift costs at most $4(b-a)N$.
This proves (11) from (7).

At this point $V\le2$ and $\sum h_I\le2$ suffice to sum (11) off the first interval with total $o(1)$.
Adding $s_p=o(1)$ and (8) gives $V\ll\sum h_I z_I=o(1)$ by v244 (2).
It follows that $W=o(1)$ and $y_1/p\le W+2/p=o(1)$.
This establishes the small maximum for the first interval before using its version of (11).

The singleton set $S$ maps bijectively to $J=F_1\setminus F_2$.
When nonempty it has smaller degree and $0<m(S)=(\mu_1-\mu_2)/p\le(\mu_1-\mu_3)/p$.
The completed product on distinct pairs in $J$ gives $\log\Delta(J)-\log\Delta(S)\le\mathcal B_{0,3}$ by invariance of the complement.
For the subtraction use the kernel in v239 at depth $1/N$ with $N=n_1$.
For each frequency $k\ge1$ the radial kernel $e^{-k|s-s'|}$ is the Gram kernel of the functions $\sqrt{2k}e^{-k(s-u)}\mathbf1_{u\le s}$ in $L^2(du)$.
Phase multiplication and the absolutely convergent damped logarithmic series give the positive semidefinite form.
For $b'=e^{-2/N}$ and the undamped ratio $\xi$ of modulus at most one, the identity
$$
 |1-b'\xi|^2-b'|1-\xi|^2=(1-b')(1-b'|\xi|^2)
$$
gives the nonnegative remainder.
The diagonal error and total depth cost are $O(N)$, and the maxima cost at most $2N\sum_{y\in F_1}\bigl|\log|y|\bigr|=4Nm(F_1)\le4N$.
Changing the degree term and adding the shift cost $O(N)$ even for the empty subset.
The form on the difference of indicators is bounded by twice the sum of the two forms and the remainder on $J$ by that on $F_1$.
Absorbing $O(N)$ into $A_+(F_1)\ge2N$ proves (12).
The same calculation at scale $n$ on subsets of $\Omega$ justifies the subtraction for returns.
Equation (7) for $a=0,b=3$ now yields (11) for $S$ using (3), with no separate error left at the first drop.

### Contradiction and residues

Write $\delta_p$ for the maximum of $\omega_I/p$ on $u_I>0$, using zero on empty support.
Let $K$ be a fixed constant for (11).
The weighted sum of $\Psi(v_I)$ is $o(V)$ by (8).
Where $E_I>h_I$, the weighted sum of $\Psi(u_I)$ is bounded by $2K\delta_p^{1/3}\sum E_I=o(V)$.
On the other intervals $u_I\le2K(\omega_I/p)^{1/3}$.
For fixed $B\ge1$, the terms with $\omega_I\ge Bu_I$ contribute at most $\sum h_I\Psi(\omega_I)/B\ll W/B$ by convexity at zero.
Otherwise $u_I>0$ and cubing gives $u_I^2\le(2K)^3B/p$.
Hence $\Psi(u_I)\le u_I^2\ll_B u_I/\sqrt p$, contributing $o_B(V)$ by (10).
Using $\Psi(u+v)\le2\Psi(u)+2\Psi(v)$ and v244 (1)–(2) gives $1\le o_B(1)+C/B$ after division by $V>0$, with $C$ independent of $B$.
Choosing $B>2C$ before taking the limit rules out the sequence and proves (1).

Since every root of $T$ is an algebraic unit, even negative powers in $F$ give integral values.
Coprimality makes the numerator product nonzero.
It is an algebraic integer in the coefficient number field, and extending each embedding permutes the roots of $T$, giving the corresponding product for $F^\sigma$.
Its mean log modulus is nonnegative by the absolute norm.
The derivative product in modulus is $\Delta(T)$, so the arithmetic and geometric mean inequality adds $\log n$ and subtracts $\log\Delta(T)/n$ before averaging.
This proves (2) at the roots of $T$.

### Sources and limits

I found the local source evidence sufficient at the interfaces below.
I used Ked07 Theorem 4 at modulus one with error exponent two at its recorded statement scope.
The local algebra uses the finite separable residue fields and the valuation normalization in The26b, with the orbit and depth deductions checked above.
I relied on the recorded source inspections without a new audit of the original proofs.
The conclusion supplies neither an optimal coefficient nor control of signed cancellation.
The upper bound $E(T)\le\log n$ follows from the nonzero integer discriminant and still permits decreasing measures in growing degree.
This is an intermediate proof review only and makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v245 uniform bound](../../claims/Yin_C_G0933_v245.md#statement) | I checked the polynomial class, the full measure range, the ordered discriminant and the embedding average. |
| [Finding](#finding) | [C933 v245 scope](../../claims/Yin_C_G0933_v245.md#origin) | I distinguished the earlier restricted estimates from the assertion for arbitrary fibers. |
| [Finding](#finding) | [C933 v245 least degree](../../claims/Yin_C_G0933_v245.md#minimum) | I checked the varying measures, uniform return bound, weighted gain and prime selection. |
| [Finding](#finding) | [C933 v245 layer sums](../../claims/Yin_C_G0933_v245.md#parameters) | I checked the shift, positivity, strict inequality and normalized sequences. |
| [Finding](#finding) | [C933 v245 interval costs](../../claims/Yin_C_G0933_v245.md#intervals) | I checked both orientations, the cutoffs and the summability of all charges in (7). |
| [Finding](#finding) | [C933 v245 inertia and entropy](../../claims/Yin_C_G0933_v245.md#indices) | I reconstructed the valuation estimate for every incomplete size and checked (8)–(10) relative to the variation. |
| [Finding](#finding) | [C933 v245 local comparison](../../claims/Yin_C_G0933_v245.md#centers) | I checked the weight, degree, measure and integrated cost in (11) and the preliminary limit for the first interval. |
| [Finding](#finding) | [C933 v245 first drop](../../claims/Yin_C_G0933_v245.md#singleton) | I checked the restricted product and kernel subtraction on the first layer in (12). |
| [Finding](#finding) | [C933 v245 conclusion](../../claims/Yin_C_G0933_v245.md#conclusion) | I checked all four conditions for exclusion and the norm and derivative argument for (2). |
| [Finding](#finding) | [C933 v238 layers](../../claims/Yin_C_G0933_v238.md#layers) | I checked the count and measure identities and positivity on nonempty nontorsion layers. |
| [Finding](#finding) | [C933 v238 completion](../../claims/Yin_C_G0933_v238.md#completion) | I checked the integer subproducts, ordered identity (6) and Vandermonde bound (7). |
| [Finding](#finding) | [C933 v238 inertia](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the orbit count, original field depth and twists underlying the extension past half size. |
| [Finding](#finding) | [C933 v238 residues](../../claims/Yin_C_G0933_v238.md#limits) | I checked the absolute sum over the denominator roots for Laurent numerators. |
| [Finding](#finding) | [C933 v239 parameters](../../claims/Yin_C_G0933_v239.md#statement) | I checked the specialization to nontorsion fraction one and the sign of the radial statistic. |
| [Finding](#finding) | [C933 v239 prime interval](../../claims/Yin_C_G0933_v239.md#intervals) | I checked the prime count and uniform asymptotics on the interval with endpoints $Z$ and $2Z$. |
| [Finding](#finding) | [C933 v239 returns](../../claims/Yin_C_G0933_v239.md#returns) | I checked (5) and the subtraction argument at both kernel depths. |
| [Finding](#finding) | [C933 v239 fraction](../../claims/Yin_C_G0933_v239.md#small) | I used the definition of the nonsingleton fraction in (8) of v239. |
| [Finding](#finding) | [C933 v239 merged weights](../../claims/Yin_C_G0933_v239.md#merge) | I checked the eligible fraction, orbit coefficients and errors in (7)–(8) of v239. |
| [Finding](#finding) | [C933 v243 interval comparison](../../claims/Yin_C_G0933_v243.md#statement) | I checked the hypotheses and all three conclusions for the same place and endpoints. |
| [Finding](#finding) | [C933 v243 weights](../../claims/Yin_C_G0933_v243.md#weights) | I checked the two cutoffs, equivariance and exact weight for small index. |
| [Finding](#finding) | [C933 v243 local products](../../claims/Yin_C_G0933_v243.md#local) | I checked the signed old coefficient and the nonnegative changes on orbits. |
| [Finding](#finding) | [C933 v243 width cost](../../claims/Yin_C_G0933_v243.md#kernel) | I checked cancellation of the degree logarithm and the dependence on the first layer size. |
| [Finding](#finding) | [C933 v244 two sequences](../../claims/Yin_C_G0933_v244.md#statement) | I checked the means, common zeros, parameter range and exact hypotheses of (4). |
| [Finding](#finding) | [C933 v244 tangent estimate](../../claims/Yin_C_G0933_v244.md#convex) | I checked the uniform mixed term bound and both consequences of (1). |
| [Finding](#finding) | [C933 v244 drops](../../claims/Yin_C_G0933_v244.md#intervals) | I checked the reflected indices, the two variation estimates and bounded overlap. |
| [Finding](#finding) | [C933 v244 layer cost](../../claims/Yin_C_G0933_v244.md#cost) | I checked the summable error used in (7) of v245. |
| [Finding](#finding) | [C933 v244 exclusion](../../claims/Yin_C_G0933_v244.md#exclusion) | I checked the order of the two limits and the division by positive variation. |
| [Finding](#finding) | [C933 v236 radial kernel](../../claims/Yin_C_G0933_v236.md#radii) | I checked positivity, damping and the weighted estimate (10) used in v239 and v243. |
| [Finding](#finding) | [C933 v237 prime congruence](../../claims/Yin_C_G0933_v237.md#returns) | I checked the Frobenius congruence and the divisibility in (3) for injective image orbits. |
| [Finding](#finding) | [C933 v240 translation](../../claims/Yin_C_G0933_v240.md#translation) | I checked the separation estimate for distinct admissible centers. |
| [Finding](#finding) | [C933 v240 choice](../../claims/Yin_C_G0933_v240.md#choice) | I checked the Lipschitz selection with the two endpoint cutoffs of v243. |
| [Finding](#finding) | [C933 v240 multipliers](../../claims/Yin_C_G0933_v240.md#fibers) | I checked the inertia image size and the affine action on exponent sets. |
| [Finding](#finding) | [C933 v240 orbit products](../../claims/Yin_C_G0933_v240.md#products) | I checked the invariant increments and the zero log sum of the removed units. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the v1 preprint gives the total natural logarithm with zero contribution from the leading coefficient for monic polynomials. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 and (33) of the v2 preprint give the discriminant convention and the Vandermonde bound. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 on printed page 3 of the Spring 2007 edition gives the required prime count at modulus one. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Theorem 5.10 gives conjugacy of the primitive roots and degree $p-1$ for the prime order used here. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I used the inertia definition, residue surjectivity and local degree formula of tags 09EC, 09ED and 09E8. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked monic resultant evaluation with multiplicities under the conventions of Section 2. |
| [Finding](#finding) | [C933 v233 irreducible case](../../claims/Yin_C_G0933_v233.md#statement) | I checked the scope of the comparison in the opening paragraph only. |
| [Finding](#finding) | [C933 v238 logarithmic estimate](../../claims/Yin_C_G0933_v238.md#statement) | I checked the earlier unrestricted logarithmic estimate for context. |
| [Finding](#finding) | [C933 v242 restricted coefficient](../../claims/Yin_C_G0933_v242.md#statement) | I checked the hypothesis for the earlier optimized coefficient for context. |
| [Finding](#finding) | [R2911](Yin_R_G2911_v1.md#finding) | I checked earlier coverage of v238 on completion, local valuations and residues. |
| [Finding](#finding) | [R2914](Yin_R_G2914_v1.md#finding) | I checked earlier coverage of the v239 return and merged weight estimates. |
| [Finding](#finding) | [R2917](Yin_R_G2917_v1.md#finding) | I checked earlier coverage of the local v243 estimate and its overlap limitation. |
| [Finding](#finding) | [R2918](Yin_R_G2918_v1.md#finding) | I checked earlier coverage of the v244 estimates and the arithmetic hypotheses left to verify. |
