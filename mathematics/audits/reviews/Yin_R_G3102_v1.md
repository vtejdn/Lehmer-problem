---
author: Yin
---

# Independent review of the derivative resultant at arbitrary output widths in C1016 v3

## Finding

I found no mathematical gap in (1)–(4) or in the examples and scope qualifications of [C1016 v3](../../claims/Yin_C_G1016_v3.md#statement).
The derivative bound uses a largest output width and imposes no additional rank condition on the exponent differences.
The approximation for the primitive complete norm uses $1\le r\le d$.
The relative asymptotic and divergence use rank at least two and the stated fixed polylogarithmic bound on $r$ along shrinking records.
This is an intermediate proof review and gives no Task verdict.

At 2026-12-31T10:29 UTC I completed this review for Sheng Yin as a separate Codex agent in an isolated context with no role in the development of the proof.
I checked the entire working file with SHA-256 `C65DCC96631F97A668099B91B6B79C96AAF03F394883BB4B71046F870E260E97`.
The assignment supplied the project scope, earlier adoption identifiers and questions to test.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, earlier evidence and source inspections.
I used no development dialogue or author defense.

### Polynomial inputs and the coefficient energy

Removing the coordinate minima excludes variable divisors, so a proper polynomial factorization would survive Laurent localization.
Since $F$ is irreducible and has positive parameter degree, its coefficients have no nonconstant common factor.
Primitive multiplication then gives irreducibility over the output fraction field.
A constant complex root on all outputs would be algebraic by any nonzero coefficient in the output expansion and its minimal polynomial would divide the whole family.
Positive output width excludes this.
Divisibility of $XF_X$ by $F$ would descend to the polynomial ring and force a constant quotient by coordinate degrees, incompatible with the terms at exponents zero and $L$.
Separability gives the other nonzero resultant $\Theta$.

In the Sylvester determinant the first shifted columns supply the leading coefficient to the formal second degree.
Successive products of the linear root factors give a triangular multiplication matrix in the quotient even at repeated roots.
Thus degree loss in the second slot preserves the stated formula.
The coefficient norm lies between the modulus of any coefficient and $2^r\exp(m_T F)$ on full fibers.
The columns from $F$ and $F_T$ in $\Theta$ have lengths at most $e^g$ and $r e^g$ respectively.
Using $|a_r|\le e^g$ and integrating the logarithms gives (5).
For $r=1$ the derivative is constant in $T$ and $\Theta=a_1$.

The Bézout identity in $\mathbb Q(Y)[X]$ excludes common finite zeros after dropping the finitely many bad specializations.
A nonzero top coefficient excludes a common zero at infinity there as well.
For each remaining slice the Gaussian scalar polynomial has full degree almost surely.
Root counts in disjoint small disks give continuity of the multiset with multiplicities and hence measurable sums.
The absolute log moment of a scalar evaluation on compact sets is bounded by $|g|+\mathbb E|\log|u_0||$.
This justifies integration against a compactly supported test Laplacian and the unit circle.
The boundary term at a deleted zero of a linear factor is $2\pi$ times the test value in the limit.
Consequently the mean counting measure is $\rho=(2\pi)^{-1}\Delta g\,dA$ of mass $L$, with log moment $h_y-g_\infty$ for $\log^+|X|$.

The boundary at infinity contributes zero since $G$ is bounded with gradient $O_y(|X|^{-2})$.
The inner minus outer radial derivative at one is $L$, giving $E_y=Lh_y-\int G\,d\rho$.
The log moment makes $g$ absolutely integrable for $\rho$ and gives (7).
For the two scalar combinations a full first degree and avoidance of its finite zero set by the second prove that $S$ is nonzero.
Averaging at these zeros and at the leading coefficient gives $Lg_\infty+\int g\,d\rho+2L\kappa$.
Conditional on the Gaussian moduli, successive circle means give a lower bound from one fixed monomial of degrees $L,L$ in the two vectors with a nonzero integer coefficient.
The expected log modulus of this term including those radii is at least $2L\kappa$.
Polynomial growth controls the positive part, so this lower bound controls the joint negative part and permits the averaging giving (6).
No uniform lower bound on $h_y$ is needed.

### Integer minor and projected volume

The pairing used to analyze (9) is nondegenerate by the reversed monomial basis.
An annihilator of the first columns has entries of degree below $q$, so the relations (10) of degree at most $L+q-1$ hold before reduction.
Irreducibility survives the independent transcendental extension by clearing primitive factors in $\tau$.
The recurrence determines the last $r$ entries from the first $r$ over the field of rational functions in $X$.
A nonzero annihilator therefore induces a nonzero functional on the degree $r$ field, and multiplication by any nonzero element is onto.
This proves nonsingularity of the first square Hankel block.
The cofactor vector spans the kernel and is a polynomial multiple of $\mathbf a$ by Bézout.
Each cofactor has degree at most $r(q-1)<L$, contradicting the presence of a degree $L$ entry in $\mathbf a$.
At every root of $X^n=\tau$ the polynomial in $T$ is nonzero, giving injectivity on the $J$ columns.
Since $q\le L$, all these columns extend to a square minor with $nr$ of the $H$ columns.

The normalized grid evaluation is unitary on the target and the entire selected $J$ domain.
The block volumes are bounded by the shifted coefficient lengths and the projected minor by the square root of the sum of squared maximal minors.
Thus $-\log V\le r\sum_\nu g(x_\nu,y)-\log|M_0|$ wherever $M_0\ne0$.
This one fixed integer minor gives (11) by averaging the grid over $\tau$ and using $m(M_0)\ge0$.
Outside finitely many slices the minor has finitely many exceptional shifts and an integrable logarithm.
The projection formula also makes the volume measurable.

On a cyclic block the modulation puts every retained frequency at distance at least $\pi\delta$ from zero, including across the wrap.
Discrete orthogonality bounds the retained norm by $e^{-p\delta^2}\|C_1\|_2$ with the integer $p$ of (12).
In (13) the relative length within angular distance $\ell e^{-t}$ of the singular angle is at most $\min(1,2e^{-t})$.
Integration bounds the loss per root and gives the lower norm estimate on the short central arc.
The negative term per index in the log ratio has magnitude at least $c/r^2$ while the loss is $O(B^{-5}\log(Cr))$.
The lower bound on $k$ absorbs the arc length factor and the floor in the dimension.
These estimates give (12) with one sufficiently large absolute $K$.

### Analytic dichotomy and singular sheets

The radius six disk about $z_0$ lies inside $\mathbb D_8$ and every zero in $\mathbb D_4$ costs at least $\log(6/5)$ in Jensen's formula.
After division by the disk factors the nonnegative harmonic deficit on $\mathbb D_4$ is controlled on $\overline{\mathbb D}_2$ by the radius three Poisson kernel bounds.
Each removed factor costs at most $\log(6/|z-a|)$ there.
Projection onto the real coordinate gives the first integral in (14) and projection onto the imaginary coordinate gives the second even with the horizontal supremum.
Only the finitely many ordinates of removed zeros can give infinite suprema.

The exponential chart is injective on the largest disk and its area Jacobian cancels the gradient scaling in the energy.
Adding back $w(-v)_+$ costs $O(w^2)$ in the squared gradient integral.
The segment averaging in (16) uses a Jacobian at least $1/4$ on each appropriate half.
Disk means give the upper estimate and vertical integration gives the real trace.
Differentiation on unit circles about points of $\mathbb D_8$ controls the vector derivative with the same exponential bound after enlarging $K$.
Both formal degrees are $r$, so the normalized resultant has factor $i^r e^{-2rb} L^{-r}$.
The two successful tests therefore give (17) by (14).

If the second test fails and $\int_{-1}^1 p\le w$, the trace estimate and the identity for $\log|A\Theta_f|$ give a point with deficit at most $B^4w$.
The second integral of (14) and the separate upper bounds imply (19) outside a set of heights of length below $1/8$.
On the regular set the simple roots are locally holomorphic by the divided difference formula.
The bound for $At_j$ makes $A^rQ(z,t_j)$ uniformly bounded by $\exp(B^3 w)$ even near degree loss.
The smoothing has continuous nonnegative second derivative and vanishes on the negative half-line.
Thus $v_j$ is zero near zeros of $H_j$, and elsewhere the chain rule gives $\Delta v_j\ge0$.
Permutation invariance makes $S_0,S_1$ single-valued with $0\le S_0\le4rM^2$ and $\Delta S_0\ge2S_1$.

For each fixed input there are finitely many punctures on the compact disk and the transition annuli can be made disjoint.
The area integrals of the absolute gradient and Laplacian of each radial transition are respectively $O(\epsilon/\log(1/\epsilon))$ and $O(1/\log(1/\epsilon))$.
The first estimate also controls the cross terms with the smooth outer cutoff.
Testing away from the punctures and then exhausting the regular disk gives (20) with only the outer cutoff constant left.
This order of limits allows arbitrarily many nearby branch points and requires no continuation through a singular fiber.

The segment energy excludes a further set of heights of length below $1/8$, leaving a line satisfying both bounds.
Cauchy–Schwarz gives total variation $O(rM)$ summed over labels, so one of the $\lceil B^3\rceil$ equal pieces costs at most $M/4$.
Its initial point lies in the unit disk, where $\prod H_j=A^{r^2-r}{\cal R}$ forces some $v_j=0$.
This also holds for a zero product.
Following that same label gives $\log|H_j|\le-2M/3$ throughout the piece.
Using (19) in $\Theta_f=A^{r-1}\prod f_T(z,t_j)$ and bounding the other derivatives above gives the lower log bound $-B^{10}w$ for each derivative.
The factor $w$ in $t'_j$ and the cost of dividing by $A^r$ fit within the margin to $e^{-M/2}$.
Freezing the initial root costs at most $r^2 e^{Bw+2rB^6w}$ times its displacement in the polynomial.
If (18) failed, (14) would bound the horizontal negative logarithm by $O(B^{15}w)$, below the contribution $M/(3\lceil B^3\rceil)$ of this piece.
An identically zero frozen evaluation already satisfies (18).

### Projected tests and the changing scales

The random grid count lies between $w/4$ and $w$.
For the low norm points the expected count is $O(ns/B^9)$, so the fixed threshold $w/(16B^5)$ suffices for success with probability at least one half.
At each retained point the prefactor in the chordal product is at least $2^{-r/2}$.
Taking the smallest distance thus costs at most the $r$th root of the product bound.
In the chart where the frozen root has modulus at most one the other root has modulus below two.
If inversion is used, a zero of the other root in the original chart would violate the distance bound.
Reversal up to phase and subtraction of powers give a loss at most $C^r$ in approximating the normalized evaluation vector, absorbed in $e^{-B^{11}w}$.

Vanishing at the exceptional indices leaves at least $k/(2B^5)$ dimensions.
Multiplication by the chosen unit vectors is isometric and lands in the block complements by evaluation at roots.
The constant vector replacement is tested by the ambient contraction before restriction to the complements.
By (12) the image lengths for an orthonormal basis are at most $2e^{-k/B^3}$.
Disjoint arcs have orthogonal supports, so the volume bound adds at least a constant times $k^2/B^8$ to the negative logarithm per successful arc.
Taking expectations of the separate measurable success indicators gives (21) without selecting roots measurably or assuming simultaneous success.

For disjoint disks the three costs in (22) follow from conformal energy, the probability arc integral exceeding $w^2/(2\pi L)$, and (21).
Their expected sum bound is $O(B^{12}L(1+h))$.
At each scale the tests are continuous on the regular parameter set since the line of gradient discontinuity is fixed and null.
Maximal selection in decreasing radii covers omitted centers within $64s$ of a selected center of scale $s$.
At the large scales $\sum s\ll\sum s^2$, which proves (24).
For a largest failed scale outside $E$, the scale $128s$ exists and passes both tests at the selected center.
Its arc covers the assigned centers and (17) costs $O(B^{31}w^2/L)$ there, including both factors of $128$.
For centers passing all tests the smallest scale has $Ls_*<2B^{10}$, giving total cost $O(B^{41})$.
These slice bounds use measurable right sides independent of the selected collections and give (25) after integration.

The arc estimate bounds the mean deviation of a log linear factor by twice the gap between its supremum and mean.
Changing one coordinate at a time gives the sum of the degree bounds on squares.
The scalar Gaussian representation passes this estimate to $g$ by the absolute log moments.
Both output degrees of $R$ are at most $2rL$, and comparison with the positive part of the mean gives (26).
If $|E|\le1/2$, the maximal distinct parents are disjoint, have at least half their mass outside $E$ and each contains a selected child of density above one half.
This controls their total mass by $2^{b_0'+1}|E|$ even for nested original parents.
It follows that the extra cost is bounded by the good integral and $O(rL|E|)$.
For $|E|>1/2$ use (24) directly, and for $Ls_0<B^{10}$ use $m(R)\ge0$.
The resulting bounds with $h\le I+r\log 2$ fit (1), including $L=1$ and the case of one output.

### Moving roots and the complete norm

I rechecked the applications of C1016 v1 directly.
For a fixed regular slice, reflection gives the second polynomial with parameter argument $2u-T$ or $T-2iu$ and output arguments $X^{-1},\bar y$ after clearing by $X^L$.
At one regular $X$ only finitely many levels can give a common root by pairing the two root lists.
For every other level the determinant of degree at most $2rL$ in $X$ counts at most $2r^2L$ visits including all labels.
The discarded contacts with any fixed finite list are null since each specialized polynomial is nonzero.
Repeated targets only repeat integrable terms in the weight of integral at most $4+8N$.
Substitution on each interval of nonzero projected derivative counts visits, and the original integrand for that projection vanishes on the complement, including constant projections.

The products of the numerator and denominator moduli in the angular derivative are $|R|/|a_r|^r$ and $|a_r|^{2-r}|\Delta_T|$.
After the speed normalization the log product is $\log|R|-\log|\Delta_T|-2m_T F$.
This expression is integrable and bounds $r\log V_1$ from below.
The two projection integrals bound the mean of $V_1$ and hence that of $\log^+ V_1$.
This justifies integration of the arithmetic and geometric mean comparison and gives (27) including the factor two on $m(R)$.
The width cost becomes exactly $2(r\log L-m(R))$.
The chordal conversion adds at most $r\log 4+2(I-m(a_r))$ in mean.
Each summand in (2) is nonnegative, so the bound also applies to their maximum.

The independent output resultant of v1 is nonzero by avoiding the first list of roots in the second specialization.
For reflected roots $w,v$ the normalized distance equals $|1-w\bar v|$ on opposite sides and $|w-v|$ on the same side.
The inequality between them follows from $|1-w\bar v|^2-|w-v|^2=(1-|w|^2)(1-|v|^2)\ge0$.
Regularization uses $|1-qw\bar v|^2-q|1-w\bar v|^2=(1-q)(1-q|w\bar v|^2)$.
Independence turns the absolutely convergent negative log expansion into a sum of squares.
Letting $q$ increase to one in the upper bound gives $m(S)\le2rI$ for this resultant.

At each prime the chosen finite extension splits the fibers on the whole grid.
The grid order is prime to the residue characteristic, so its roots of unity stay distinct after reduction.
Normalizing each listed polynomial by a least valuation coefficient gives a nonzero product modulo the prime of degree below the grid size.
A single pair of grid points therefore realizes all minima, including every translated coefficient and both contents.
The least minimizing index in each factor gives a unique minimal contribution at their sum, proving additivity for every real depth.
Right derivatives count roots in strict disks, so the two copies have identical counts there even at jumps.
The negative valuations of roots cancel the leading terms by primitivity.
Integrating $nb$ and $n(n-1)$ over the disks and depths and summing with weights $\log p$ gives $\log c$ and $\log|\operatorname{disc}P|$.
Each cross pair counted in $b^2$ consists of units and is charged to its difference valuation in the independent resultant.
All remaining corrected valuations are nonnegative by the valuation inequality.
Using $b\le b^2$ and $n\le1+\sqrt{n(n-1)}$ gives the content estimate by Cauchy–Schwarz.

For the signed circle sums, the potential of one circle is constant inside and equals the negative log distance outside.
Mass cancellation gives gradient decay of order $|x|^{-2}$ at infinity.
Radial integration against each circle potential therefore gives the Dirichlet identity and positivity even when circles meet.
At radius $1/d$ the ordered close pair excess in (12) of v1 is bounded by $d\log d-\log|\operatorname{disc}P|+2d(\mu+1)$.
Grouping by a nearest moving root spends at most one $M_\ell$ per group and charges each remaining index to a distinct ordered pair within twice its distance to that root.
This verifies the two radius costs in (13) of v1.
Opposite radii sum to at most half the center distance, and the Lipschitz errors in the mixed energy sum to at most $r/2$.
The mixed term is therefore $d m_T F+r\mu-\log|D|$ up to this error.
The moving self energy retains $-\log|\Delta_T|-2\log|a_r|$ until integration.
In the determinant for $\operatorname{Res}_T(F,F_T)$ the column of highest powers is divisible by $a_r$, so division by $a_r$ gives an integral discriminant up to sign.
The Vandermonde row estimate gives (5) of v1 with the full leading factor.
Both discarded averages have the required sign and $r^2/d\le r$.
Substituting (28) bounds the two mean energies by $O(B_P+U)$ and $O(U)$.
Cauchy–Schwarz first for the energies and then over the outputs, followed by subtraction of $\log c$, proves (3).

### Descent, tests and source scope

I used (1) of C954 v4 at its reviewed scope and checked the descent in this application.
Normalized geometric factors form one orbit without repetition by rational irreducibility.
Equal supports and multiplication of extreme forms give dimension $k\ge2$ and positive integral width $r/s$ on each of the $s$ factors.
Additivity of the absolute height, Galois invariance and integer primitivity give height $I/s$.
In a basis of the difference lattice the torus restriction preserves Haar probability by character orthogonality and a factorization would lift to Laurent nonunits.
The restricted parameter functional is integral even for a nonsaturated lattice.
The ceiling in the cited bound gives $I\gg1/\log(2r)$.
Thus $U/(dI)$, $B_PU/(dI)^2$ and $r\mu/(dI)$ all tend to zero in the stated range and $dI$ diverges.
A primitive coefficient combination equal to one forces $\lambda^dc$ integral, proving the scalar assertion.

In the equal width example $X$ divides the constant term exactly once and all lower coefficients are divisible by $X$.
The differences from $X$ to $XT,XY,T^r$ generate all three directions.
Monicity removes the extra formal leading factors and evaluation at $-B_0-LX^{L-1}$ gives the displayed resultant.
Even at $L=6,r=2$ the strict comparison holds, and $(L-3)^r>L-1$ throughout the range.
The bracket has all $r(L-1)$ zeros inside and leading modulus $L^r$, giving equality.
In the split example the bilinear determinant is $-P(T)$ and specialization gives $-(X-\alpha_i)(Y-\alpha_i)/\alpha_i$.
The primitive norm has measure $2\mu$ at $r=d-1$.
The conclusion leaves individual factors and the transverse disk construction open.

I found adequate recorded source evidence for these uses.
Den09 fixes the normalization and Hay59 gives the centered calculation including boundary zeros and the zero-free Poisson formula.
Tao11, Theorem 1.7.15, applies to the nonnegative Borel parts on the sigma-finite spaces here, including Gaussian and area measures.
The strict boundary comparisons in Sha23 preserve multiplicity.
The two Hun74 statements apply over the indicated polynomial unique factorization domains.
The Mah64 attribution covers degree at least two and the local determinant proof covers degree one.
I checked the cited inspections and applicability without a new audit of the original publications.
The mathematical texts of C1016 v1 and C954 v4 through their last pre-assessment sentences and terminating newlines match the hashes in R3092 and R2440 respectively.
I relied on the latter for the established directional inequality and checked its hypotheses and use here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1016_v3.md#statement) | I checked all four bounds, their quantifiers and the common scalar conclusion. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1016_v3.md#origin) | I distinguished the earlier derivative comparisons from the complete norm input. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G1016_v3.md#inputs) | I checked normalization, irreducibility, nonvanishing and (5). |
| [Finding](#finding) | [Coefficient energy](../../claims/Yin_C_G1016_v3.md#energy) | I checked the Gaussian zero measure, boundary terms and integral resultant in (6)–(8). |
| [Finding](#finding) | [Integer minor](../../claims/Yin_C_G1016_v3.md#grid) | I checked the pairing, recurrence and degree contradiction in (9)–(10). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1016_v3.md#volume) | I checked the full block selection and averaged volume bound (11). |
| [Finding](#finding) | [Frequency bound](../../claims/Yin_C_G1016_v3.md#frequencies) | I checked (12)–(13) on arbitrary cyclic blocks. |
| [Finding](#finding) | [Segments](../../claims/Yin_C_G1016_v3.md#lines) | I checked both estimates in (14) including singular ordinates. |
| [Finding](#finding) | [Local tests](../../claims/Yin_C_G1016_v3.md#scales) | I checked the chart, trace and normalized determinant in (15)–(17). |
| [Finding](#finding) | [Continued root](../../claims/Yin_C_G1016_v3.md#branches) | I checked (18)–(20), the punctures and the transfer from one piece. |
| [Finding](#finding) | [Grid intervals](../../claims/Yin_C_G1016_v3.md#intervals) | I checked the interval count, chordal charts and disjoint subspaces in (21). |
| [Finding](#finding) | [Scale changes](../../claims/Yin_C_G1016_v3.md#cover) | I checked (22)–(25) slice by slice and the measurable global bounds. |
| [Finding](#finding) | [Exceptional set](../../claims/Yin_C_G1016_v3.md#oscillation) | I checked (26), nested parents and the exponent in (1). |
| [Finding](#finding) | [Target lists](../../claims/Yin_C_G1016_v3.md#contacts) | I checked (27)–(28) with unrestricted targets and the chordal bound. |
| [Finding](#finding) | [Primitive norm](../../claims/Yin_C_G1016_v3.md#norm) | I checked both energy costs, content subtraction and the limits in (3)–(4). |
| [Finding](#finding) | [Equal widths](../../claims/Yin_C_G1016_v3.md#example) | I checked the lattice, formal degree and strict disk comparison. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1016_v3.md#limits) | I checked the high degree example and the scope of the exclusion. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Equation (9) compares all degrees through the given degree. |
| [Finding](#finding) | [C954 v1](../../claims/Yin_C_G0954_v1.md#comparison) | I checked the quotient determinant at repeated roots and with formal padding. |
| [Finding](#finding) | [C1016 v1](../../claims/Yin_C_G1016_v1.md#statement) | I checked the match of the family, record and product hypotheses. |
| [Finding](#finding) | [C1016 v1 inputs](../../claims/Yin_C_G1016_v1.md#inputs) | I checked the product, discriminant and leading coefficient conventions. |
| [Finding](#finding) | [C1016 v1 copies](../../claims/Yin_C_G1016_v1.md#copies) | I checked nonvanishing and the reflected pair bound in (6). |
| [Finding](#finding) | [C1016 v1 finite places](../../claims/Yin_C_G1016_v1.md#finite) | I checked simultaneous specialization, strict depths and (1). |
| [Finding](#finding) | [C1016 v1 moving roots](../../claims/Yin_C_G1016_v1.md#contact) | I checked the two projections and the speed product in (9)–(11). |
| [Finding](#finding) | [C1016 v1 energy](../../claims/Yin_C_G1016_v1.md#energy) | I checked (12)–(15) with the new mean contact estimate. |
| [Finding](#finding) | [C1016 v1 width](../../claims/Yin_C_G1016_v1.md#width) | I used only the parent height deduction in (16). |
| [Finding](#finding) | [C1016 v1 split norm](../../claims/Yin_C_G1016_v1.md#split) | I checked the bilinear determinant and the full specialization. |
| [Finding](#finding) | [C954 v4](../../claims/Yin_C_G0954_v4.md#statement) | I used (1) with one positive integral width and full intrinsic lattice. |
| [Finding](#finding) | [C954 v4 descent](../../claims/Yin_C_G0954_v4.md#lattice) | I checked the height, orbit, support and lattice change. |
| [Finding](#finding) | [C955 v1 identity](../../claims/Yin_C_G0955_v1.md#finite) | I checked integrality of the discriminant. |
| [Finding](#finding) | [C955 v1 bound](../../claims/Yin_C_G0955_v1.md#infinite) | I checked the row norm estimate in (5). |
| [Finding](#finding) | [C345 v331](../../claims/Yin_C_G0345_v331.md#energy) | I checked the reflected distance inequalities before averaging. |
| [Finding](#finding) | [C345 v919](../../claims/Yin_C_G0345_v919.md#content) | I checked coefficient minima and the weighted extension in v1. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | I verified positivity for the signed circle sums used here. |
| [Finding](#finding) | [C904 v290](../../claims/Yin_C_G0904_v290.md#energy) | I compared the single point energy with the two lists of v1. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1 fixes the Haar probability convention. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered and zero-free formulas in the inspection of Part I, pp. 1–4. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | I checked the scope of Theorem 1.7.15 in the preliminary edition. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 supplies the primitive product step. |
| [Finding](#finding) | [Hun74 criterion](../literature/Hun74/readme.md#eisenstein) | Theorem III.6.15 applies at the prime element $X$. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 counts multiplicities under strict boundary comparison. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the scaling to $v(p)=1$ in the finite calculation. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | Proposition 2.7 permits the common finite splitting field. |
| [Finding](#finding) | [Mah64](../literature/Mah64/readme.md#mahler-on-the-discriminant) | I checked the attribution of Theorem 1 on original p. 261 via R2441. |
| [Finding](#finding) | [R2441](Yin_R_G2441_v1.md#finding) | I used the recorded reprint inspection and degree restriction. |
| [Finding](#finding) | [C1016 v1 decision](../../claims/Yin_C_G1016_v1.md#decision-complete-norm) | I verified the selection of the cited arguments. |
| [Finding](#finding) | [R3092](Yin_R_G3092_v1.md#finding) | I matched the v1 body and checked its source coverage at the used interfaces. |
| [Finding](#finding) | [C954 v4 decision](../../claims/Yin_C_G0954_v4.md#decision-edge-energy) | I checked adoption of the directional bound and descent. |
| [Finding](#finding) | [R2440](Yin_R_G2440_v1.md#finding) | I matched the C954 v4 body and verified review coverage for (1) and descent. |
| [Finding](#finding) | [C345 v352](../../claims/Yin_C_G0345_v352.md#resultant) | I checked the comparison with the angular product in (7). |
| [Finding](#finding) | [C345 v353](../../claims/Yin_C_G0345_v353.md#decision-cyclic-angular-derivative-reviewed) | The cited historical decision selects the angular calculation. |
| [Finding](#finding) | [C345 v919 comparison](../../claims/Yin_C_G0345_v919.md#wronskian) | I checked the initial coefficient scale in (10) as context. |
| [Finding](#finding) | [C904 v290 comparison](../../claims/Yin_C_G0904_v290.md#wronskian) | I checked the scale in (12) as context. |
| [Finding](#finding) | [S80 test](../../strategies/Yin_S_G0080.md#test) | I checked the requested width uniformity as context. |
| [Finding](#finding) | [S80 scope](../../strategies/Yin_S_G0080.md#mechanism) | The transverse disk construction remains a separate requirement. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited assignment context only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | The unrestricted question extends beyond the complete norms reviewed here. |
