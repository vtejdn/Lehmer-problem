---
author: Yin
---

# Independent review of the discriminant bound from nearly full prime coordinates

## Finding

At 2026-12-30T16:44 UTC I found the full argument of [C933 v242](../../claims/Yin_C_G0933_v242.md#statement) mathematically sound for both (1) and (2), including the residue and substitution conclusions.
I reviewed the working file with SHA-256 `39763FC1CFEA912228DBFB664AE095EBDE43D59F2FC7DB912DE63AADD939734B` for Sheng Yin as an isolated agent with no role in developing the proof.
The assignment supplied the research scope and the adoption status of earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the selected input decisions, the applicable source evidence and the earlier findings at their recorded interfaces.

### Positions and conditional entropy

The allowed quotients form a subgroup since the least common multiple of two allowed orders still divides $qm$ for a suitable $m$ supported below $q$.
Within each coset, changing the origin translates the $q$ labels.
The minimum of the sums over $q-b_q$ labels is homogeneous, monotone and superadditive, and the average of those sums gives the stated upper bound after scaling.
For a fiber of length $l$ the contribution on its own is $p(l-b_p)_+/(p-b_p)$, at least $p/2\ge l/2$ in (3).
This covers full fibers even though their center weight is zero.

In a torsion class of size $s$, fixing all larger primary components and the $q$-th power of the current component leaves precisely the stated group.
Indeed the quotient of two possible components belongs to the kernel of the $q$-th power map even if the common order contains a higher power of $q$.
All smaller components are still free subject to membership in the class.
A group of size $m$ and counts $a$ contributes $(m/s)H(a/m)$ at this second step, where $H$ is entropy with natural logarithms.
The ordered mixture weights sum to one by telescoping and recover each probability by summing the corresponding uniform masses.
On the uniform vector supported on the first $j$ positions the scaled minimum is $q(j-b_q)_+/(j(q-b_q))\le1$.
Linearity on the ordered cone and entropy concavity therefore give a contribution at least $B_q(a)\log(b_q+1)/s$.
The chain rule gives $\log s$ for all revelations because the coordinates identify the point.
Multiplying the class inequality by $s$ and then summing over classes gives (5), with zero contribution from absent primes.
Since $\log Y=2L/3$ and $b_q+1$ is bounded below by a fixed positive multiple of $q$, the degree criterion follows.
The missing-position criterion uses a common eventual cutoff along the sequence so that it applies throughout the moving summation range.

### Passing to the centers

All primes used for the selection eventually exceed $1000$, so the range $p\ge7$ in v240 and the real cutoff condition $R=p^{1/4}/2>1$ hold.
One can use the same finite Galois extension of the rationals containing the roots and the $p$-th roots of unity, with the same place above $p$, for the weight bound and the valuation count.
The centers with positive weight are equivariant distinct units indexed by their $p$-th powers.
Thus each $V_z$ gives a monic squarefree integer polynomial with unit constant term, and torsion status is unchanged.
For $q>p$ the twist from any fiber point to its center changes only a smaller primary component.
Using ambient origins, the integrated count in each label is bounded by the original count since $w_y\le r_y$.
The integral of the minimum is bounded by the integral for each fixed selection of labels, proving (4) even for centers outside the original set.

The fibers are disjoint and each retained one has more than $R$ members of the same modulus.
This gives $d_z\le d/R<d$ and $m(V_z)\le\mu/R$, while $\int n_z\,dz=\sum_y w_y\le n$.
The finite power argument gives positive measure when $d_z>0$.
The range $\rho_z<\rho R^{-1/8}$ costs at most $\rho R^{-1/8}\int n_z\,dz$ in integrated nontorsion count.
On the remaining positive counts, $u_z\le uR^{-7/8}$ gives $u_z^{1/3}\le tR^{-7/24}$ and $\rho_z\ge h_DtR^{-1/8}\ge h_Du_z^{1/3}$.
The logarithm increases, so the gains in $M$ and $Y$ are at least $R^{7/24}$ and $R^{7/12}$ respectively.
The latter exceeds $bL$ uniformly for fixed $a,b$ since $p\ge aLt^{-2}$.
Thus $Y(u_z)>p$ and every contributing prime also occurs in the parent summation range.
One may drop the varying restriction on $z$ separately for each such prime by nonnegativity in (4).
The sets take only finitely many values, and the bound $dB(T)\le dDY(u)$ on the integrated sum gives at most $dR^{-7/12}$ for the exceptional count.

On $J$ the smaller-count hypothesis now applies with the same $D,h_D,c_D,u_D$.
Outside $J$ the integrated negative contribution is bounded in magnitude by $2n\mu/R$ using the Vandermonde bound, including empty and torsion sets.
In v240 (3) the center term is nonnegative and $\sum_y r_y(r_y-1)\le n(p-1)$.
Since $p\mu\le btL$ and $nL\le dM(u)$, the remaining cost is $O(dM(u))$ under the assumed upper bound on $E(T)$.
This leaves $O(dR^{-7/24})$ on $J$, which gives (7) with the two exceptional ranges.

### The two ranges of ramification

The nonsingleton fibers left after (3) have $2\le l<p$ and $p-l\ge p/(2(\log p)^{1/3})$.
For $l<2R$ the nontrivial twist product in $\mathbb Q(y)$ has valuation $k/(p-1)$ with $k=l$ or $l-1$ and $k>0$.
Since $e_y k/(p-1)$ is a positive integer, $e_y\ge(p-1)/l$ excludes the small-index range.
Thus every remaining fiber with $e_y\le(p-1)/(2\sqrt p)$ has $l\ge2R$, and v240 (1) gives $w_y\ge l/(2048(\log p)^{1/3})$.
The resulting fraction is $O(R^{-1/8}(\log p)^{1/3})=o(1)$.

For larger indices I checked the calculation preceding the final estimate in v238 (8).
Bézout gives an equivariant unit $\beta_y$ in $\mathbb Q(y)$ with $\beta_y^p=y$ for every $l<p$.
At the fixed place the relative inertia subgroup has index $e_y$ by the local tower formula, also for a nonnormal intermediate field.
For inertia $h$, raising $\beta_y$ and $h\beta_y$ to successive $p$-th powers increases positive finite depth $s$ to at least $\min(1+s,ps)$.
For residue degree $f$ in $\mathbb Q(y)$, reduction there and valuation invariance under $h$ give $v(c^{p^{fm}}-c)\ge1/e_y$ for both $c=\beta_y$ and $c=h\beta_y$.
Taking $m$ large and using the ultrametric inequality gives $v(\beta_y-h\beta_y)\ge1/e_y$.
Twists by $p$-th roots preserve at least $1/\max(e_y,p-1)$ by v238 (10).
Each of the $e_y-1$ other images has a fiber of the same size, giving $l(p-l)$ extra factors for that ordered pair.
Distinct first images count separate occurrences, and integrality of all other factors permits summation at this single place in the nonzero integer product.

Even for $p/2<l<(p+b_p)/2$, the ratio $(e_y-1)/\max(e_y,p-1)$ is at least $1/(4\sqrt p)$ eventually, including $e_y>p-1$.
The log cost per point is therefore at least a constant times $\sqrt p(\log p)^{2/3}\gg_a M(u)L^{1/6}$.
The nonnegative layer entropy remainder, $\sum_j m(F_j)=p\mu$ and the Vandermonde estimate bound the total by $A(T)+2np\mu=O(dM(u))$.
The fraction here is $O(L^{-1/6})$.
Both errors are uniform on the interval.
At modulus one the prime count gives $|\mathcal P|\sim(b-a)Z/\log Z\sim3(b-a)Y/2$, and $aZ>Y$ eventually, proving (9).

### Induction and the leading coefficient

With $a=200(D+1)$ and $b=2a$, at most $8DY+o(Y)$ primes have $\eta_p>1/4$, fewer than half the interval.
When all returns are below $1/4$, the eligible fraction on the selected support is at least $1/2$.
The v239 comparison permits these finite nonnegative weights with depth $0<u/(nL)\le1/n$.
Its lower estimate for $g_p$ gives $1/(4\sqrt2)$ once $R_1\le2$.
The prime gain is then at least $k_a\epsilon\rho M$ with $k_a$ independent of $\epsilon$.
The smoothing and layer costs are $O_a(L)$ and expanding $2\rho u C_1H_1$ leaves only the product of the two prime sums at order $O_a(\epsilon^2)\rho M$.
Choosing $\epsilon$ first and then $h_D$ absorbs the two errors since $\rho M\ge h_DL$.
Division by $R_1\le2$ allows the stated $c_D$.

For a return fraction at least $\delta>0$, $U_p$ is an invariant subset of units and the singleton map is injective into $\Omega$.
Thus $m(U_p)\le\mu/p<\mu$ precludes $d'=d$, while $d'\ge\delta d$ gives positive measure and $\rho'\ge\delta\rho$ even with torsion.
The estimate of v239 (5) applies because $p\mu\le1$.
Now $u'\le u/(\delta p)$ gives $Y(u')\ge(\delta p)^{2/3}Y(u)$, $M(u')\ge(\delta p)^{1/3}M(u)$ and eventually $\rho'\ge h_D(u')^{1/3}$.
Restriction and the larger cutoff give $B(U_p)\le B(T)/\delta$.
For $\delta=1/4$ this is at most $DY(u')$ eventually, and the gain $(p/4)^{1/3}$ absorbs both the absolute comparison constant and $3n/(dM)\le3/L$.
The constants used to derive (10) require only the fixed fraction of good primes.
The threshold for that fraction may therefore be chosen after $c_D,h_D$ are fixed.
All recursive calls decrease $d$ and keep $u$ within the same upper threshold.
Neither type of positive smaller count occurs at $d=1$.

For (2), boundedness of $K$ and $E\ge-2\mu$ allow restriction to subsequences with bounded $E/(\rho M)$.
On each fixed interval (1) with $D=1$ yields the transfer estimate and (9) gives $\sum\eta_p=o(Y)$.
The return argument for any fixed $\delta>0$ would force $A(T)+3n$ to exceed every fixed multiple of $dM$, proving the uniform assertion about $\nu_p$.
These checks supply (11) without imposing the entropy hypothesis in v239.

The full-list statistic lies in $(0,1/2]$ by the balanced log radii and the counts of each strict sign.
C147 v277 Theorem 2 permits the real parameter $u$ throughout this range of $r$, including sequences approaching zero.
The coordinate equation and positive uniform lower bound on the optimum give $c_p=O(t)$ even near zero on the rescaled interval.
Below $aZ$ the normalized losses are $O(a)$ in upper limit by $\eta_p+\nu_p\le1$ and the prime count.
On $[aZ,B_0Z]$ they vanish by (11) for fixed $0<a<B_0$.
Letting $a$ decrease afterwards and using $\sum c_p\log p=O(M)$ controls the square root term in v239 (8) as well.
After factoring out $\rho$, the prime cost is exactly $u\sum_{p,q}c_pc_q(p+q-2r\min(p,q))$.
The base term $2\mu(C_1+H_1-1)=O(\rho L)$ and the $O(L)$ errors are negligible since $t/\rho\to0$.
The score denominator is $MR_1$, so division by $R_1\ge1$ retains $K(r)$.

### Applications and scope

Coprimality and the unit roots give a nonzero algebraic integer product of Laurent values in the coefficient field.
Its norm has absolute value at least one, so averaging the logarithm of the arithmetic–geometric mean inequality over embeddings gives at least $E(T)$ using $\prod_x|T'(x)|=|\operatorname{disc}T|$.
For $T(X^k)$ the $k$ distinct lifts of each root preserve torsion status and divide each log radius by $k$.
The absolute derivative product becomes $k^{kn}|\operatorname{disc}T|^k$ since the product of the lift moduli is one.
Thus $E,\mu,\rho$ and by homogeneity $r$ are unchanged for every $k$, with the count condition tested on the original list.

I found the local source evidence sufficient at the interfaces used here.
I accepted Ked07, Spring 2007, Theorem 4 on printed page 3 at statement depth with modulus one and error exponent greater than one.
I checked the local deductions from the recorded algebraic conventions and did not re-audit the original source proofs.
This finding covers the intermediate estimates only.
The count can still be large, and $E(T)\le\log n$ permits growing degrees.
I make no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v242 statement](../../claims/Yin_C_G0933_v242.md#statement) | I checked both quantified bounds, the count definition, the full radial data and the two applications. |
| [Finding](#finding) | [C933 v242 motivation](../../claims/Yin_C_G0933_v242.md#origin) | I checked why taking centers can change the fiber comparison and which smaller coordinates the count ignores. |
| [Finding](#finding) | [C933 v242 positions](../../claims/Yin_C_G0933_v242.md#properties) | I checked superadditivity, the nearly full fibers in (3) and integrated inheritance in (4). |
| [Finding](#finding) | [C933 v242 entropy](../../claims/Yin_C_G0933_v242.md#entropy) | I checked the decreasing order of primes, conditional probabilities, normalization of (5) and the two criteria. |
| [Finding](#finding) | [C933 v242 centers](../../claims/Yin_C_G0933_v242.md#transfer) | I checked every smaller-set hypothesis in (6), the exceptional integrals and (7). |
| [Finding](#finding) | [C933 v242 losses](../../claims/Yin_C_G0933_v242.md#loss) | I checked both index ranges, the estimate above half a fiber and the uniform errors in (8) and (9). |
| [Finding](#finding) | [C933 v242 induction](../../claims/Yin_C_G0933_v242.md#induction) | I checked (10), both return alternatives, the order of the constants and strict descent in count. |
| [Finding](#finding) | [C933 v242 coefficient](../../claims/Yin_C_G0933_v242.md#leading) | I checked (11), the optimized comparison, the order of limits, residue averaging and all substitutions. |
| [Finding](#finding) | [C933 v239 notation](../../claims/Yin_C_G0933_v239.md#statement) | I checked the ordered discriminant, the full-list statistic and the normalization of the coefficient. |
| [Finding](#finding) | [C933 v239 classes](../../claims/Yin_C_G0933_v239.md#count) | I checked the conditional entropy chain rule on a uniform torsion class. |
| [Finding](#finding) | [C933 v239 returns](../../claims/Yin_C_G0933_v239.md#returns) | I checked (5) for the invariant singleton preimages, including torsion points and strict count decrease. |
| [Finding](#finding) | [C933 v239 first layers](../../claims/Yin_C_G0933_v239.md#merge) | I checked the hypotheses of (7) and (8), the eligible fraction, orbit gains, repeated images and radial saving. |
| [Finding](#finding) | [C933 v239 prime intervals](../../claims/Yin_C_G0933_v239.md#intervals) | I checked the fixed endpoints, density and uniform logarithm scale. |
| [Finding](#finding) | [C933 v239 weights](../../claims/Yin_C_G0933_v239.md#induction) | I checked the constant-weight estimates with the new set of eligible primes. |
| [Finding](#finding) | [C933 v239 score](../../claims/Yin_C_G0933_v239.md#coefficient) | I checked the optimized score (12) and the use of (11) in bounding the losses. |
| [Finding](#finding) | [C933 v239 applications](../../claims/Yin_C_G0933_v239.md#applications) | I checked the norm average and invariance for arbitrary substitutions. |
| [Finding](#finding) | [C933 v239 decision](../../claims/Yin_C_G0933_v239.md#decision-prime-collisions) | I confirmed the selection of the return, first layer and coefficient arguments. |
| [Finding](#finding) | [C933 v240 comparison](../../claims/Yin_C_G0933_v240.md#statement) | I checked the prime, field, place and cutoff assumptions of (1)–(3) and the signs and sizes of all costs. |
| [Finding](#finding) | [C933 v240 assignment](../../claims/Yin_C_G0933_v240.md#fibers) | I checked equivariance, the inertia criterion, the twist relation and counting with and without torsion. |
| [Finding](#finding) | [C933 v240 decision](../../claims/Yin_C_G0933_v240.md#decision-unequal-fibers) | I confirmed the selection of the center assignment and its integrated discriminant bound. |
| [Finding](#finding) | [C933 v238 layers](../../claims/Yin_C_G0933_v238.md#layers) | I checked positivity, total layer measure and nonnegativity of the entropy remainder. |
| [Finding](#finding) | [C933 v238 completion](../../claims/Yin_C_G0933_v238.md#completion) | I checked the ordered integer product, (6), the bound in (7) and the empty-set convention. |
| [Finding](#finding) | [C933 v238 inertia](../../claims/Yin_C_G0933_v238.md#inertia) | I checked the valuation and orbit calculations for each incomplete fiber before the restriction in (8). |
| [Finding](#finding) | [C933 v238 applications](../../claims/Yin_C_G0933_v238.md#limits) | I checked the residue norm and full fibers used through v239. |
| [Finding](#finding) | [C933 v238 decision](../../claims/Yin_C_G0933_v238.md#decision-logarithmic-all) | I confirmed the selection of the layer, completion and inertia arguments. |
| [Finding](#finding) | [C147 v277 coefficient](../../claims/Yin_C_G0147_v277.md#statement) | I checked the formula for the coefficient and its continuous value at zero. |
| [Finding](#finding) | [C147 v277 Theorem 2](../../claims/Yin_C_G0147_v277.md#score) | I checked the real parameter range, uniform optimization, finite prime support and denominator. |
| [Finding](#finding) | [C147 v277 support](../../claims/Yin_C_G0147_v277.md#proof) | I checked the scaling and the absolute support cutoff. |
| [Finding](#finding) | [C147 v277 variation](../../claims/Yin_C_G0147_v277.md#variation) | I checked the uniform bound on every atom from the coordinate equation. |
| [Finding](#finding) | [C147 v277 profile](../../claims/Yin_C_G0147_v277.md#profile) | I checked the limiting coefficient for positive parameters and at zero. |
| [Finding](#finding) | [C147 v277 decision](../../claims/Yin_C_G0147_v277.md#decision-optimal-radial-prime-weights) | I confirmed the separate real optimization in the adopted argument. |
| [Finding](#finding) | [C933 v236 kernel](../../claims/Yin_C_G0933_v236.md#radii) | I checked the positive kernel and (10) for invariant weights on distinct units. |
| [Finding](#finding) | [C933 v236 rescaling](../../claims/Yin_C_G0933_v236.md#weights) | I checked the bounds (13) and (14) with the real input used in v239. |
| [Finding](#finding) | [C933 v236 errors](../../claims/Yin_C_G0933_v236.md#error) | I checked the base cost and smoothing estimates used in v239. |
| [Finding](#finding) | [C933 v231 identity](../../claims/Yin_C_G0933_v231.md#weights) | I checked the indicator case of (5) for the intersections in the return estimate. |
| [Finding](#finding) | [C933 v237 congruence](../../claims/Yin_C_G0933_v237.md#returns) | I checked (3) on the nontorsion singleton orbits in the first layer comparison. |
| [Finding](#finding) | [C345 v728 index](../../claims/Yin_C_G0345_v728.md#weights) | I checked the relative inertia subgroup index in the local tower. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the Spring 2007 Theorem 4 prime count at modulus one at statement depth. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Theorem 5.10 for conjugacy of primitive roots of prime order over the rationals. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the inertia kernel, finite residue extensions and normalized value groups in Tags 09EC, 09ED and 09E8. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the monic specialization of the total natural logarithmic measure in Section 1. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the absolute discriminant and the Vandermonde estimate (33) in Section 9. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention for monic resultants on distinct orbits. |
| [Finding](#finding) | [R2911](Yin_R_G2911_v1.md#finding) | I confirmed independent coverage of the v238 ordered product and local depths within the recorded scope. |
| [Finding](#finding) | [R2914](Yin_R_G2914_v1.md#finding) | I confirmed independent coverage of the v239 returns, first layers, optimization and applications. |
| [Finding](#finding) | [R2915](Yin_R_G2915_v1.md#finding) | I confirmed independent coverage of the v240 assignment and integral comparison. |
| [Finding](#finding) | [R2101](Yin_R_G2101_v1.md#finding) | I confirmed independent coverage of the v277 real optimization and uniform bounds. |
