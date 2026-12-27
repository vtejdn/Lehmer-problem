---
author: Yin
---

# Independent review of the two cyclotomic orders in C933 v193

## Finding

At 2026-12-27T14:17 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0933_v193.md#statement) or the argument through (19).
I checked the entire working file with SHA-256 `DB4986185A128F6B1BC9589BCE61E4804196CB7DA375D4BE610E252F6F08BBA5`.
I worked for Sheng Yin in a separate agent context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments in its fixed inputs before consulting their decisions, review findings or source assessments.
I then compared the selected versions, review coverage and source evidence at the uses below.
The earlier signed comparison and paired examples give context only.

The example separates the restriction on primitive orders from the cost in total degree.
Its measure stays bounded away from zero and two cyclotomic factors cause repeated powers.
This review covers the intermediate result and leaves the unrestricted gap question and the proposed upper estimate on shrinking irreducible records open.

### Sizes and distinct powers

In either prime interval the ratio of endpoints is $e^l$.
The error in $\vartheta(x)/x=1+o(1)$ is uniform above the lower endpoint, so partial summation costs $o(l)$ in the integral and $O(1)$ at the ends.
Removing the higher prime powers costs $O(\sqrt x\log^2 x)$ in the von Mangoldt sum.
Replacing $1/p$ by $1/(p-1)$ changes the weighted sum by a relative $o(1)$.
Also $\sum 1/p=O(1/l)$ there, and the difference of the two endpoint values of $\vartheta$ is asymptotic to the upper endpoint.
These give all three assertions in (5).

We have $\log X\sim l\exp(l^2+2l)$ and $X/a_i\ge X^{1-1/l}$.
The intervals for $H_i$ are disjoint since $a_2/a_1\to\infty$, and both lie above all the original primes.
The prime count supplies a prime in each.
Thus the $Q_i$ are coprime and squarefree, $h_i\sim Q_i$ and the extra term in $S(Q_i)$ tends to zero.
Successive powers of three have ratio three, giving the required $n$.
Consequently $h\asymp X$, $d\asymp n\asymp X\sqrt l$ and $2n/d\to1$.
Taking logarithms gives (7), including the additive $o(1)$ in $\log\log d$.
For every fixed $0<\delta<1$, $(1-\delta)\log\log d<l^2$ eventually and $\log H_i=\log X-\log a_i+O(1)$ gives $H_i>\max(a_i,d^{1-\delta})$ eventually.

For $n=3^r$ the reduction of $R_n$ modulo two has the primitive $3^{r+1}$-st roots as its simple roots.
The valuation $v_3(4^b-1)=1+v_3(b)$ gives one squaring orbit of length $2n$, proving irreducibility.
On the circle division by $z^n$ gives a real number in $[-13,-1]$.
In the exterior equation the ellipse bound of C917 v126 is attained at the unique positive root of largest modulus, since equality requires the positive horizontal direction.
Transitivity would send any collision of powers to a second root of this modulus.
The largest radial logarithm $g$ satisfies $2\cosh(ng)=7+4\cosh g$ with $g\to0$, and every exterior logarithm $u$ satisfies $2\cosh(nu)\ge7-4\cosh g$.
Hence $0<c\le nu\le C$ uniformly on the tail.
There are $n$ exterior roots, giving the measure bounds and logarithmic house $O(1/d)$.

The two other factors are irreducible with disjoint primitive lists and reciprocal pairs giving constant term one.
They contribute zero measure.
All powers of the first factor stay off the circle.
Every positive integer below $e^{l^2}$ permutes each primitive list by coprimality, proving the asserted simultaneous range.
Conversely a prime $p\mid Q_i$ gives multiplicity $p-1>1$ on the primitive list of order $Q_i/p$ by counting lifts.
This applies in particular to each $H_i$.

### Frequencies of the nontorsion factor

The first possible nonconstant coefficient of $\log R_n$ at zero has degree $n-1$, and reciprocity identifies the inverse and ordinary root sums.
For the reflected sums the absolute Fourier coefficient sum of $(4\cos t-2\cos v)/7$ is $6/7$.
The logarithmic series therefore has bounded absolute coefficient sum even after grouping frequencies under $v=nt$.
At frequency $j>0$ the Fourier coefficient is $-s_j(R_n)/(2j)$ by reflection and conjugate symmetry.
This gives the first estimate in C917 v126 (2), and $|s_j|\le2n$ gives the weighted square bound $O(n)$.

The real equation has right side at least $7-4\cosh g>0$ eventually.
The imaginary equation then places $n\theta$ within $O(1/n)$ of zero modulo $2\pi$, using $\sinh(nu)\ge\sinh c$.
In the rectangle for $w$ the real part of $2\sinh w$ is at least $\sinh c$, while the derivative of the other side is uniformly $O(1/n)$.
A difference quotient integrates the derivative on the straight segment with parameter in $[0,1]$, so two solutions for one grid point are impossible.
Counting exterior roots now fills the grid and the partners $1/\bar\beta$ give a second copy of the arguments.
Each exact grid contributes zero at every $1\le j<n$, and the errors total $O(2n j/n^2)$.
Summing their squares with weight $1/j$ costs $O(1)$, as in (9).

### Joint determinant and the single factor estimate

For a squarefree monic polynomial of degree $b$, the shift columns span the kernel of $V_s$ by rank and polynomial division.
Adjoining the first $b$ coordinate vectors gives absolute determinant one by monicity.
Projecting those vectors onto the range of $V_s^*$ gives Gram determinant $|\det V_b|^2/\det(V_sV_s^*)$.
This proves the finite identity at circle nodes as well as interior nodes, with $|\det V_b|^2$ equal to the absolute discriminant.

The resultant against $1-z^{Q_j}$ has modulus one because powering permutes the other primitive list and $\Phi_{Q_i}(1)=1$.
Both integral resultant factors are nonzero, so the cross factor in the discriminant of $B$ has modulus one.
For (11), $s'=d+h\ge Q_1+Q_2$ eventually and the coefficient map $T$ has squared norm at most five.
The lower block of $VT$ has row Gram matrix $Q_2 I$.
Projecting off these rows leaves the first block of the upper rows intact and adds a positive semidefinite contribution from their remaining coordinates.
The first block alone has Gram determinant $Q_1^{h_1}\prod_\beta |1-\beta^{Q_2}|^2=Q_1^{h_1}$.
The projection preserves the full squared volume by row subtraction.
The inequality $VTT^*V^*\le5VV^*$ thus costs exactly the factor $5^h$ in the lower bound.
The upper bound follows from the squared row norms $s'$.

Subtracting (10) leaves $\sum_i h_iS(Q_i)$ up to $O(h\log l)$ since $s'/Q_i\ll\sqrt l$.
Multiplication by $R_n$ on the same $d$ trial columns changes the log determinant by between zero and $2d\log13$ by the circle norm comparison.
Subtracting $2dm(P)$ also costs $O(d)$.
Both errors are $o(hl)$, giving $dG\sim hl$, $G\asymp\sqrt l$ and $d/G\asymp X$.

For $b'=\varphi(a_i)$ the first $a_i$ columns fit in length $2b'$ and give row Gram matrix $a_i I$.
The normalized excess for $\Phi_{a_i}$ is therefore at least $S(a_i)$.
The input to C933 v183 is real, monic, reciprocal, of degree at least two and of measure zero, with boundary roots allowed.
I checked the direction of (11) there using the minimizer at $t=100b'$.
The weighted stationarity inequality gives $\sigma\le A/20$, the finite upper comparison gives excess at most $A+\sigma$, and the Poisson mean against the density bounded by $404$ gives $39A/40\le404\|L_{\Phi_{a_i}}\|_1$.
This is the zero trial function in (10) and proves (13).

### Signed comparisons and deletion

Averaging over the $H$ preimages contracts $L^1$ by the change of variables on the arcs.
For $\gcd(m,H)=1$ the preimage product gives $\mathcal A_H L_{\Psi_m}=H^{-1}L_{\Psi_m}$, including $m=1$ since the normalization has modulus one.
Thus $\mathcal B_{H_i}$ annihilates every allowed low order and the other primitive factor.
The lift count and $\Phi_{a_i}(z^{H_i})=\Phi_{Q_i}(z)\Phi_{a_i}(z)$ leave $L_{\Phi_{a_i}}(z)-H_i^{-1}L_{\Phi_{a_i}}(z^{H_i})$.
Its norm is at least $(1-H_i^{-1})\|L_{\Phi_{a_i}}\|_1$.
Subtracting the possible $2\log13$ from $R_n$ and using $\|\mathcal B_{H_i}\|\le2$ proves (2) for arbitrary real weights since $G^2\asymp l$.

For odd squarefree $a$, independent primitive prime lists give the product for $c_a$.
Expanding $(p-1)^2=1+p(p-2)$ yields the nonnegative weights $w(b)$ of (14).
Their sum is $\varphi(a)$ and their sum over $p\nmid b$ is $\varphi(a)/(p-1)$.
At the strict cutoff $x=\alpha a/b$, the harmonic sum through $\lceil x\rceil-1$ dominates $\log x$ even when $x\le1$.
Summing gives exactly the right side of (14) as a lower bound.
For a prime $p_0\nmid a$, multiplication by $p_0$ preserves $c_a$ and the removed sum is at most $1/p_0$ of the total.

For fixed $c_0>0$ the lower comparison $d/G\gg X$ allows a fixed $c_3$ small enough to absorb rounding in $N_0$.
Then $N_0<n-1$ eventually.
For any $q\ge2$ choose $p_0\mid q$ prime and $i$ with $p_0\nmid Q_i$.
If $j<\alpha a_i$ with $\alpha=c_3/4$, then $j<H_i$ and $H_i j<\alpha Q_i\le c_3X/2$.
For $p_0\nmid j$ both indices survive the deletion, including when $q$ is composite.
The change of index preserves all comparison sums and the sum from the other primitive list.
The factor for $H_i$ in $c_{Q_i}$ changes from $-1$ to $H_i-1$, giving (15) exactly.
After division by $H_i j$ the two squared terms cost at most $2(1+1/H_i)$ times the sum over surviving indices by injectivity of each indexing map.
The retained lower bound is at least $H_i\varphi(a_i)(S(a_i)+\log\alpha)/2\gg Xl$ for the squared differences.

The ordinary contribution from $R_n$ vanishes and the other two squared norms are $O(n)$ and $O(1)$, both $o(Xl)$.
Applying the reverse triangle inequality to the norms proves the first part of (3) at $N_0$.
The second follows there from $1/j^2\ge1/(N_0j)$ and $dG/N_0\asymp G^2$.
Monotonicity then applies to each chosen list, even when the list depends on $N$ and $q$.

The proper divisors in $B_1 B_2$ include order one twice, with $\Psi_1=1-z$.
The negative multiplicities give the sign in (4) and cost $\sum_i(Q_i-h_i)=o(X)$.
Every proper divisor is at most $2Xe^{-l^2}$, within the asserted cutoff by (7), while the divisors $H_i$ exceed $d^{1-\delta}$ eventually.
The two completed binomials have integrable logarithms of fixed norm by Haar invariance.
Their root sums vanish below their respective orders, so the common interval ends no earlier than $\min(n-1,Q_1,Q_2)\gg d/G$.

### Farey projection and the centered primitive

Each primitive list is a subset of a regular grid, and the two perturbed grids from $R_n$ require only an $O(n^{-2})$ enlargement of each end of an arc.
This gives $\tau(I)\ll d|I|+1$ with multiplicities.
Interpolation and orbit averaging preserve mass and contract total variation, so both measures have total mass zero and $\sum_m|b_m|\varphi(m)\le2d$.
A Farey cell with smaller denominator $r$ has width at most $2/(rM)$ since adjacent denominators sum to more than $M$ and their fractions differ by the reciprocal of their product.
At most $2\varphi(r)$ cells use that denominator, counting the periodic endpoint once.

For a cell of width $g$ the common $\log g$ cancels near the three kernel singularities and the absolute integrals there cost $O(g)$.
Away from the cell the constant and linear Taylor terms cancel and the integrated second derivative error is $O(g)$.
This estimate includes nodes and arbitrary interior angles.
Integrating against both positive measures before subtraction therefore costs $O(1+d\log(2M)/M^2)=O_{C_0}(1)$.
The original Haar term has zero potential.
Radial projection costs exactly $m(R_n)$ since the squared distance identity gives a nonnegative log difference after the signed radial logarithms sum to zero.
Thus the first bound of (17) holds with the projected Haar term retained in $\eta$.

The orbit means give $K*\eta_0=\sum b_m L_{\Psi_m}$ in turns.
Using $M\le d^{3/4}$ in (2) and absorbing the bounded error yields the second bound of (17).
The difference measure has mass zero, so it admits a periodic step primitive with the stated jumps, including the jump at zero.
After centering, the nonzero multipliers $1/(2\pi i j)$ and $-1/(2|j|)$ have absolute ratio $1/\pi$.
The logarithmic kernel is square integrable and its coefficients follow by radial convergence in $L^2$.
Parseval and probability normalization give the claimed equality and lower bound for $\pi\|F\|_2$.

### Large powers and strict records

In (18) the damping parameter requires positive degree $d$.
Distinct powered roots give a squarefree monic integer polynomial of that degree with unit constant term by symmetric functions.
Folding commutes with powering and the total logarithmic measure is multiplied by $H$.
In the single layer of C345 v987 the discriminant is a nonzero integer, the ordered off-diagonal damping loss is at most $1/d$ per pair and the diagonal cost is at most $d\log(2d)$.
With $j=Hk\le d$, removing $e^{-2k/d}$ costs at most $e^2$ and the weight contributes $1/H$.
This proves (18), including the empty sum for $H>d$.

On shrinking strict records, minimality forces irreducibility and a unit constant term, and Smyth's threshold gives reciprocity and hence even degree eventually.
For a root $\beta$ of the record $Y$, suppose that $L=\mathbb Q(\beta^H)$ is proper in $\mathbb Q(\beta)$.
The extensions of any embedding of $L$ would have equal moduli on $\beta$.
The relative norm $\gamma$ would then have positive measure $m(Y)/[L:\mathbb Q(\gamma)]$ in lower degree, contradicting strict decrease.
This verifies the all-power hypothesis of C933 v181.
With even $k\sim(2/m(Y))^{1/3}$ the coefficient of the next normalized increment in (7) there is $(512+o(1))\log k$.
That increment is at most the average $G$ of the preceding $d$ increments by nesting of the prediction minima.
Hence $(1+(512+o(1))\log k)G\ge(1-o(1))k\log k$, giving $G\ge(1/512-o(1))k$.
Thus (18) is $O(d)=o(dG)$ uniformly for $H\ge\log(2d)$, also on any bounded union by summing indicators.

For the constructed inputs the indices $H_i j$ with $j<\alpha a_i$ are below $d$ eventually for every fixed $0<\alpha<1$.
The contribution from order $Q_i$ alone is bounded below by $(H_i-1)^2\varphi(a_i)(S(a_i)+\log\alpha)/H_i\gg Xl$ in the squared norm.
Powering permutes the other primitive list, so the layer estimate with ambient parameter $d$ and degree $h_{i'}\le d$ costs $O(d\log(2d)/H_i)=o(Xl)$.
The reflected squared norm from $R_n$ is $O(n)=o(Xl)$.
The reverse triangle inequality proves (19) separately for both primes.
The multiplicity $H_i-1$ prevents applying the single squarefree layer estimate to the full powered list.

### Source evidence

I found the source evidence adequate for these uses.
I used the recorded source inspections for the one-variable Mahler formula, the prime count at modulus one, the classical cyclotomic statements and Smyth's strict threshold.
The Bell units distinguish the corrected power basis attribution from the discriminant formula.
I used the stated polynomial discriminant with that basis and the value at one only at orders having at least two prime divisors.
I did not re-audit the external original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0933_v193.md#origin) | I distinguished the motivating examples from the hypotheses used in the proof. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v193.md#statement) | I checked the normalization, the sequence and all quantifiers in (1) through (4). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0933_v193.md#orders) | I checked both prime intervals, (5) through (7), the degrees and the retained powers. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G0933_v193.md#angles) | I checked (8), the reflected norm, the unique grid assignment and (9). |
| [Finding](#finding) | [Joint volume](../../claims/Yin_C_G0933_v193.md#volume) | I checked the finite identity, both blocks of (11), the discriminants and the deductions in (12) and (13). |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0933_v193.md#comparison) | I checked annihilation of all allowed orders and the surviving logarithm in (2). |
| [Finding](#finding) | [Ramanujan sums](../../claims/Yin_C_G0933_v193.md#energy) | I checked the divisor weights, the strict harmonic cutoff in (14) and deletion at a coprime prime. |
| [Finding](#finding) | [Excluding multiples](../../claims/Yin_C_G0933_v193.md#deletion) | I checked the choice of order, (15) and (16), both weights in (3) and uniformity in the comparison. |
| [Finding](#finding) | [Larger orders](../../claims/Yin_C_G0933_v193.md#larger) | I checked all proper divisors, signs, cost, logarithms and the exact interval in (4). |
| [Finding](#finding) | [Farey projection](../../claims/Yin_C_G0933_v193.md#farey) | I checked the two centered measures, the errors in (17), jumps and the Parseval constant. |
| [Finding](#finding) | [Powered lists](../../claims/Yin_C_G0933_v193.md#powers) | I checked the domain of (18), its use on records and the two separate lower bounds in (19). |
| [Finding](#finding) | [C933 v192 Earlier signed comparison](../../claims/Yin_C_G0933_v192.md#statement) | I checked the distinct hypotheses and the weighted degree restriction for context only. |
| [Finding](#finding) | [C147 v48 Earlier paired examples](../../claims/Yin_C_G0147_v48.md#pair) | I checked the comparison with the finite range of distinct powers for context only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the v1 Section 1 convention for natural logarithms, probability measure and circle zeros. |
| [Finding](#finding) | [C933 v183 Finite determinant](../../claims/Yin_C_G0933_v183.md#statement) | I checked the shift count, normalization at twice the degree and permission for boundary roots. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the Spring 2007 Theorem 4 estimates on printed page 3 at modulus one. |
| [Finding](#finding) | [C917 v126 Integer family](../../claims/Yin_C_G0917_v126.md#family) | I checked the ternary powers, coefficients and folded root convention. |
| [Finding](#finding) | [C917 v126 Family bounds](../../claims/Yin_C_G0917_v126.md#statement) | I checked (1) and the first assertion of (2) at the chosen degrees. |
| [Finding](#finding) | [C917 v126 Exterior roots](../../claims/Yin_C_G0917_v126.md#roots) | I checked the reduction, largest modulus, preservation of degree and uniform radial depths. |
| [Finding](#finding) | [C917 v126 Fourier series](../../claims/Yin_C_G0917_v126.md#fourier) | I checked absolute summability under substitution and the factor of two in the reflected coefficient. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked factorization, integrality, irreducibility, degree and the power basis on pages 3 and 6–7 and Theorem 9 on page 8. |
| [Finding](#finding) | [C933 v180 Evaluation matrix](../../claims/Yin_C_G0933_v180.md#series) | I checked the finite projection identity independently of convergence of the infinite series. |
| [Finding](#finding) | [Bel17 U002](../literature/Bel17/Yin_U002.md#bel17-u002) | I checked the absolute discriminant on page 7 of the 2017 notes and its polynomial interpretation. |
| [Finding](#finding) | [C917 v81 Product discriminant](../../claims/Yin_C_G0917_v81.md#absolute-discriminant) | I checked the squared cross product and integrality for disjoint monic factors. |
| [Finding](#finding) | [C933 v183 Approximation inequality](../../claims/Yin_C_G0933_v183.md#approximation) | I checked (10) and the first inequality of (11) at the zero competitor for each smaller order. |
| [Finding](#finding) | [C933 v180 Stationarity](../../claims/Yin_C_G0933_v180.md#weights) | I checked the weighted series estimate at one hundred times the degree. |
| [Finding](#finding) | [C933 v180 Upper determinant bound](../../claims/Yin_C_G0933_v180.md#finite) | I checked the boundary comparison and the upper bound at twice the degree. |
| [Finding](#finding) | [C933 v176 Kernel estimate](../../claims/Yin_C_G0933_v176.md#minimum) | I checked the constrained derivative and the bound on the density used in (13). |
| [Finding](#finding) | [C933 v177 Poisson mean](../../claims/Yin_C_G0933_v177.md#product) | I checked the negative sign and normalization of the mean of the displaced logarithm. |
| [Finding](#finding) | [C147 v7 Primitive sums](../../claims/Yin_C_G0147_v7.md#sampling) | I checked the normalization by summing over the entire primitive orbit. |
| [Finding](#finding) | [C147 v44 Endpoint interpolation](../../claims/Yin_C_G0147_v44.md#compression) | I checked the local inequality at all points of a cell and the radial cost. |
| [Finding](#finding) | [C916 v1 Radial identity](../../claims/Yin_C_G0916_v1.md#projection) | I checked the nonnegative log difference and its integral for a monic unit. |
| [Finding](#finding) | [C147 v48 Farey widths](../../claims/Yin_C_G0147_v48.md#centered) | I checked the squared width sum and its application to torsion angles. |
| [Finding](#finding) | [C147 v47 Centered primitive](../../claims/Yin_C_G0147_v47.md#centered) | I checked periodic jumps and the norm identity for a centered signed measure. |
| [Finding](#finding) | [C917 v5 Logarithmic kernel](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the real Fourier coefficients at a circle root in probability measure. |
| [Finding](#finding) | [C345 v987 Squarefree layer](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) for one layer and the allowed degree below the ambient damping parameter. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict decrease, the norm descent and eventual admissibility for every power. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the recorded statement of the theorem on page 169 at multiplicative measure below the cubic threshold. |
| [Finding](#finding) | [C933 v181 Prediction hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | I checked the record hypotheses, the scale of the even parameter and the next increment bound. |
| [Finding](#finding) | [C933 v181 Short determinant](../../claims/Yin_C_G0933_v181.md#linear) | I checked the passage from (7) to divergence of the same normalized excess on shrinking records. |
