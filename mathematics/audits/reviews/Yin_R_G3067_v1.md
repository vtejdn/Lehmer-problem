---
author: Yin
---

# Independent review of the Mahler bound for parametrizations with rational nodes

## Finding

At 2026-12-31T07:32 UTC I completed an isolated independent review for Sheng Yin of the entire working [C1012 v4](../../claims/Yin_C_G1012_v4.md#statement) at SHA-256 `D222527383F7F9AE95918ACA89207883EE63B016E4C543751E4FC7BCF0804653`.
The digest covers the complete supplied file.
I find the argument complete for (2) through (6), the assertions about the discrepancies and the real example under the respective hypotheses.
This is an intermediate proof finding and leaves the unrestricted Lehmer problem open.

I worked as a delegated Codex reviewer in a fresh context and took no part in developing the proof.
The assignment supplied the object, scope, project context and identifiers of earlier adoptions.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then compared the relevant decisions, source evidence and earlier findings with the uses checked here.
I received no proof-development dialogue, defense or earlier verdict on this candidate.

### The projection in every chart

For any unimodular pair $l,k$, the orders at the signed nodes are the signed images of the spanning vectors under the row matrix.
Thus both functions are nonconstant, the order vectors still span and the pairwise determinants are multiplied by the same sign.
For rational nodes the integral inverse recovers both original functions and acts bijectively on Laurent exponents and on the angle torus.
It preserves the generated field, coefficient content and Haar integral.
After clearing monomials the primitive equation $F_{l,k}$ therefore differs from the inverse substitution only by a sign and a monomial.

In this rational case the maps from the parameter to $(P_l,P_k)$ and then to $P_l$ have generic degrees $e$ and $\deg_2 F_{l,k}$.
Indeed clearing denominators on each finite monomial support gives linear equations over the rationals, so scalar extension preserves the relation ideal for rational nodes.
The primitive relation gives the minimal polynomial in the second coordinate after division by its leading coefficient.
For $P_l=U/V$ in lowest terms, multiplication by $P_k$ over the first coordinate has $e$ companion blocks and diagonalizes over the roots of $U-XV$.
Consequently every root of multiplicity $b$ contributes $eb$ parameter values away from zeros of the leading coefficients, critical values and images of infinity and the marked points.
This accounts for all $\sum_i |l(w_i)|$ sheets, even when values of the second coordinate coincide.
Reflection fixes the phase and negates the second logarithm, so averaging the two positive parts gives the factor $1/(2e)$ in (4).

The second width is positive since the first coordinate is transcendental.
The leading coefficient therefore represents a proper face, including the possibility of a vertex.
I checked the following steps of the rational face argument under (1).
In each monomial chart the cleared symmetric product in C1012 v2 lifts finite points, since the parameter change keeps the first leading coefficient nonzero at the target and coprimality excludes denominator zeros.
For a torus point over a finite extension of $\mathbb Q_p$, negative parameter valuation cancels all charges after scaling.
For a finite parameter of nonnegative valuation the valuation vector is the voltage along the path to a nearest signed node, with the smaller of the two depths giving the common length even in a tie.
The value at infinity gives the zero vector.
Nonzero voltages lie on represented lines by the component argument below.
Specializing in an integral direction exposing a vertex and avoiding all ties and represented lines preserves every coefficient.
A prime dividing that vertex coefficient would force a root of negative valuation by primitivity and the elementary symmetric identities, contradicting the direction restriction.
At an edge the chart adapted to its primitive inward normal lifts every nonzero edge root at second coordinate zero to a signed node.
The regular character there is rational with modulus the positive root of the corresponding row product, so the roots are signs with all multiplicities retained.
Conversely each signed node gives such a root, hence an edge.
This proves both the exact normal rays and zero measure of each proper face, so Jensen leaves precisely (4).

### Arcs and angular flux

A local logarithm after constant subtraction has the form $z^j b(z)$ with $b(0)\ne0$.
Taking the local root of $b$ gives an invertible coordinate by the stated contraction estimate and inverse difference quotient.
The $j$ lines in this coordinate give all incident analytic branches, including at a critical point.
A node with nonzero projected order has no nearby cut.
For zero projected order the row is proportional to the determinant against $w_i$, so cancellation and (1) give a regular nonvanishing function of modulus one at the node.
The same local description works at the axis and in the reciprocal coordinate at infinity.
Finitely many critical points, local separation or coincidence of analytic graphs and compactness give a finite subdivision for each collection of cuts.
Radial distance on each outgoing branch gives transverse truncations near the punctures and infinity.

After removing the finite exceptional phases, compactness of the projective line and regular local inverses give all branches over each open phase interval.
A branch touching the imaginary axis there lies on it by uniqueness and has zero weight.
The two remaining half-planes contribute equally.
The absolute phase speed is $|\nabla l(V)|$ by the Cauchy–Riemann equations.
Thus circle probability and the two half-planes give $1/(2\pi e)$ times the right half-plane cut integral.
Increasing subintervals recover the full nonnegative integral.
At a cancelled node the phase speed is bounded and the other logarithm grows at most logarithmically in distance along each branch.
The reciprocal coordinate preserves gradient norm times arclength, so infinity adds no divergent term.

Harmonicity gives $\operatorname{div}J=0$ and the angle reduced modulo $\pi$ has gradient $J/|V|^2$ off the cut.
The divergence of $\theta J$ is $|J|^2/|V|^2$, bounded by $|\nabla V_1|^2+|\nabla V_2|^2$.
The same bound controls products of derivatives of the angle with components of $J$ on truncated pieces.
Integration along almost every coordinate line therefore gives the stated outward traces, with finitely many transverse intersections after splitting analytic arcs at extrema.
At a regular cut with $V\ne0$, $J$ points from trace $\pi$ to trace zero because the unreduced angle increases along $J$.
The determinant identity gives total flux $\pi |k(V)|\,|\nabla l(V)|$ for either orientation.
At common zeros, including entire common arcs and the axis, boundedness of the angle and $J=0$ give zero trace.
Bounded fields on each truncated region give vanishing fluxes around isolated crossings and endpoints.

Taking logarithms of (1) makes the regular vector at each node parallel to $w_i$ after the singular term is removed.
The remaining Taylor error in (7) is $O(\rho)$ with bounded derivative, so the terms of order $1/\rho$ in $J$ cancel and the circle flux is $O(\rho(1+|\log\rho|))$.
At infinity the field is $O(|t|^{-3})$ and its outer flux tends to zero.
Nonnegativity permits exhaustion and gives the second factor $1/\pi$ in (5).
This proves chart independence for real nodes without any rationality requirement.

### Median switches and boundary terms

The median is odd, linear on each line and Lipschitz.
On the smooth pieces its selected entry is harmonic and differentiating $B$ gives exactly $|\nabla(M-Y)|^2$.
The terms involving $\nabla Y$ have matching traces and the factor $M$ cancels the other term on $x=0$ or $y=0$, including coincident cuts.
Across $x=y>0$ the two outward derivatives of the minimum sum to $|\nabla(x-y)|$.
Across $x=y<0$ the maximum reverses that sign, so multiplication by $x$ gives the same positive density with $|x|$.
The pair $l=\alpha-\beta$, $k=\alpha$ has the required determinant and the inverse choice $\beta=k-l$ covers every chart.
Thus the switching contribution is $2\pi e\mathcal I(l,k)$.

On each incident piece near $r_i$ every selectable entry has singular coefficient $c_i$, including ties and $c_i=0$.
Both outward normal derivatives on a hole are $c_i/\rho+O(1)$ and the gradient difference stays bounded.
The surviving normal component is $c_i(Y-M)/\rho$ up to an integrable error whose circle integral vanishes.
The limiting contribution divided by $2\pi$ is $c_i(\sum_{j\ne i}G_{ij}c_j-\lambda_i c_i)$.
Both potentials vanish on the axis and their decay makes the outer contribution zero.
This verifies (8) with both orders of each pair.
In the rational case C1012 v1 gives positive measure, so the switching integral contains a regular point with $x\ne0$ and nonzero gradient jump.
Zero energy would make both smooth gradients of $M$ agree up to that interface with the same smooth gradient of $Y$, which is impossible.

### The finite sums and the first dyadic contribution

The valuation rows give the rational multipliers $\lambda_{p,i}$ since each $w_i$ is nonzero.
Counting the shared positive depths gives $v_p(z-z')$ for distinct leaves.
The path to $r_i$ counts its own charge $L_p$ times and the opposite charge subtracts $v_p(2r_i)$ copies even at two.
Pairing the other signed leaves gives $\nu_{ij}$ and negation reverses the path increments, proving (9) for both signs.
Summing the leaf determinants below a disc eliminates each deeper edge by its determinant with itself.
Hence both endpoints are collinear with any nonzero increment, and a zero increment leaves the endpoints equal.
Linearity on a whole line gives $\Delta_C M_p=\Phi(W_C)$ even across zero.
At nonzero internal voltages conservation passes to $M_p$ because all incident increments lie on that line.

Collecting the coefficients of $M_p$ in the two edge products leaves only leaf terms, since a failure of conservation can occur only where $M_p=0$.
The incoming leaf increments of $M_p$ and $Y_p$ both equal $\Phi(s_z)$, and $Y_p$ is conserved at every nonroot internal vertex.
Expanding the square therefore gives half the sum of $\Phi(s_z)(Y_p(z)-M_p(z))$.
The two signs double the same expression and the common terminal terms cancel, leaving $D_p(\Phi)=\sum_{i\ne j}\nu_{ij}c_ic_j-\sum_i\lambda_{p,i}c_i^2$.
This yields (10) with no depth dependence or dependence on the common integral scaling.
The plane integral is scale invariant by cancellation of the squared gradient and area factors.
Opposite discs pair the integer discrepancies and a fixed disc has discrepancy zero.
Only primes dividing some signed difference can contribute.
Unique factorization gives $\sum_p\nu_{ij}\log p=-G_{ij}$ and then $\sum_p\lambda_{p,i}\log p=-\lambda_i$.
The two ordered sums and both diagonal corrections thus cancel on adding the weighted (10) to (8), proving (6).

If $D_2=1$, the sole pair of discrepant discs has absolute discrepancy one.
Each is internal and has zero voltage by conservation and its children's zero discrepancies.
Its parent has zero voltage by symmetry if fixed, and otherwise by conservation since the opposite disc has a different parent.
The disc slope is therefore zero.
There are at most two children and their slopes sum to zero, so oddness and zero child discrepancies force zero discrepancy on the disc itself.
At three the ratios $3/5,6/7,9/17$ have valuations $1,1,2$ and the determinants $2,-2,1$ cancel in each valuation row.
The discs of $1$ modulo $3$ and $4$ modulo $9$ have slopes $(-1,-1)$ and $(1,1)$ and discrepancies $-1,-1$.
Their opposites give the other two squares, hence $D_3=2$, while the first global product is $49/100$.

### Separating directions

Simultaneous vanishing for all medians and primes gives equality of the two potentials from the root to each leaf, hence (11).
For a primitive representative in a signed positive quadrant, the congruence in the proof gives $0\le t<b$ and $\det(u,v)=sb-at=1$ in those coordinates, including $a=1$.
The dual median takes value one at $u+v$ and vanishes on the axes.
Every primitive representative of a different line where it is nonzero has, up to sign, positive integral coordinates in this basis with at least one greater than one.
The sum of absolute coordinates strictly increases because both generators are nonnegative in the same quadrant.
Descending in that sum isolates each nonaxial line, and the coordinate forms corrected on those lines isolate the axes.

For the resulting function supported on $L$, summing (11) against $\log p$ at nodes with charges outside $L$ gives the stated zeros of $B_L$.
Together with zero and infinity they determine $n-n_L+1$ intervals, of which at most $n_L$ contain poles of the derivative.
If the last interval contains no singularity, the coordinate $1/t$ makes its infinite endpoint finite and permits the same extremum argument.
The numerator of the derivative in $t^2$ has degree at most $n_L-1$ and is nonzero by the distinct simple poles with nonzero residues.
Consequently $n-2n_L+1\le n_L-1$, which gives $3n_L\ge n+2$ on every line and excludes three lines.
Spanning requires at least two.

Conversely, extending the tree to positive terminal multipliers preserves all old slopes and voltages.
After subdivision at interior zeros each nonzero component lies on a ray.
Conservation gives a weighted average with positive reciprocal length weights at internal vertices.
Without a leaf, a positive maximum along the ray would propagate to the zero boundary on a path to the root.
Taking a portion of the edge with nonzero voltage thus shows that each nonzero slope is parallel to a leaf charge.
With two lines a single linear form agrees with the median on both, including all slopes and charges, proving the converse.
In particular three or more lines force a positive contribution for some prime and some median.

### Descent, constants and quantifiers

Both generators are nonconstant over $\mathbb Q$.
For a reduced quotient the cross polynomial linear in its target is irreducible by coprimality and Gauss's lemma.
This gives the degree formula over both $\mathbb Q$ and $\mathbb C$.
In the two-generator argument the cross differences have no one-variable factors and their gcd has equal degrees by interchange of the variables.
Its common roots over the parameter field are transcendental over the constants and correspond exactly to embeddings fixing the two generators.
Characteristic zero gives simplicity.
The monic gcd is therefore the minimal polynomial, and a nonconstant coefficient has degree at most the extension index.
The tower law forces this coefficient to generate the intermediate field over $\mathbb Q$.

The induced nonidentity involution has degree one and fixes the rational point $s(\infty)$.
Moving this point to infinity and subtracting half the affine intercept makes the generator odd over $\mathbb Q$.
The rational expressions in both directions persist over $\mathbb C$, giving $\deg s=e$.
The descended functions have value one at infinity, are inverted by negation and have order zero at both fixed points.
Every marked point downstairs has a preimage by the homogeneous fiber equation with no base point.
At every preimage its order vector is multiplied by the positive local degree, so the full inverse image of the marked set consists precisely of the signed nodes.
Thus all marked images are rational, the opposite divisors and normalization give the required products, and the line count and spanning persist.
Transcendence preserves the equation ideal and the new covering degree is one.
For local degree $d$ the regular determinant character upstairs evaluates to the $d$-th power of the downstairs value.
The negative node gives the same modulus by inversion, so taking the positive root proves descent of (1) even at ramified points.

Applying (6) downstairs removes the covering divisor.
For $N\ge3$ under (1), a positive discrepancy sum contributes at least $2\log 2$ at two or $\log 3$ at an odd prime.
Strict positivity of the plane term gives (3).
Below $\log 2$, Jensen at exposed vertices forces unit endpoint coefficients.
The least order terms at each node cancel, so the regular primitive edge character and its reciprocal are rational algebraic integers.
Their moduli equal one and raising to the content of $w_i$ gives (1).
This proves the unconditional $\log 2$ bound for $N\ge3$.

I checked the width input with the entire two-dimensional support retained.
Irreducibility excludes a common nonzero root of all coefficients in the primitive edge character, since its minimal polynomial would give a factor and the support has dimension two.
The power and shear substitution preserves Haar measure, gives width $W_u$ and edge degree $u\cdot b$, and stays invertible in the remaining variable at each edge root.
The exposed coefficient gives the Jensen majorization and the resultant is nonzero even with repeated edge roots.

In C954 v1 write $R=W_u/(u\cdot b)$ and $M=2R+6$ in its notation.
Diagonal divergence and the linear penalty give a minimizer with every $t_i>0$, allowing equality in $t_i\ge y_i$.
Differentiation counts both diagonal occurrences, giving $f_i\le M$ with equality on free coordinates and $S\ge1/M$ from the diagonal.
Nearest-point comparison bounds the density by $4M$ and dilation by factors from one to two retains at least half the kernel, giving $B(t)\ge(M/2)(S-Y_0)-S$.
The logarithmic comparison costs at most half the change in the radial parameter per factor, with the reversed polynomial paying $W_u\log^+|\beta_i|$ outside.
The resultant cancels the leading coefficient term and repeated roots occur with their full multiplicities.
The remaining coefficient of $S$ is $M/2-1-(R+1)/2=M/4$.
The resultant and endpoint coefficients are nonzero integral Laurent polynomials and have nonnegative measures.
Thus $4M I+(R+1+M)m(E)\ge1/4$, and $I=m(F)-m(E)$ with $R+1+M\le4M$ gives $4M m(F)\ge1/4$.
This also gives the positive bound in C1012 v1 since the polygon has at most $2N$ edges by its width formula and some edge of the shorter path gains at least $W_u/N$.
For $N=2$ under (1) the four normal rays give a parallelogram, so a normal to the adjacent edge gives $W_u=u\cdot b>0$.
Here $R=1$ and $16M=128$.
Since $\log 2>1/128$, this completes (2) for arbitrary covering degree.

### The real example and source scope

The ratio $G(s)/G(s^2)$ is asymptotic to $1/s$, so the stated endpoints bracket each sufficiently large even $j$.
In the order $12,23,13$ the determinants are $1,1,-j$, so the three logarithmic rows cancel by $G(s)=jG(s^2)$.
The paired orders give the coprime degrees $2,j+1$.
Thus $e=1$ and there are three distinct lines.
Cross multiplication in the open half-plane leaves precisely the unit semicircle with the node at one removed.
Each of the two terms in the logarithmic derivative has modulus at most $2s/(1-s^2)$ there.
The weight is bounded by the integrable absolute logarithm of $|\tan(\theta/2)|$ plus $jG(s)=G(s)^2/G(s^2)\to2$.
On a fixed positive interval with $-\log|\tan(\theta/2)|>4$ the weight exceeds one eventually and the gradient divided by $s$ converges uniformly to $4\cos\theta$ bounded away from zero.
This gives both bounds of order $s$ simultaneously for every chart by (5).
Equation (3) and the rational chart identity exclude all-rational nodes eventually.
The example supplies no estimate for the total measure of an integral equation at irrational parameters.

I found adequate source evidence for these uses.
I accepted the cited local source records at statement and applicability depth and checked the deductions above without a fresh audit of the original books or papers.
Den09 v1 supplies the Haar probability convention and logarithmic integrability, with no height conversion here.
The root sum follows from the centered formula (1.2) in the TIFR electronic text of Hay59 after monomial removal.
The center is then nonzero and circle zeros give integrable logarithms and zero correction.
Mil22 in the 2022 Kea Books edition gives the subfield and degree statements over the required fields.
The polynomial ring and finite splitting field inputs in the earlier face argument apply over the stated characteristic zero fields, with the symmetric product taken over $\mathbb Q[V]$.
I checked the valuation extension in C944 v15, where completeness lifts a putative factorization with both endpoint coefficients nonunits and the resulting unit endpoint gives the norm inequality and uniqueness.
The pre-assessment texts of C1012 v1 and v2, C977 v1 and C954 v1 with a single terminal newline reproduce the corresponding reviewed digests, using the final digest in R2437.
Their selected decisions and review bindings cover the interfaces used here.
This finding gives no reduction from unrestricted univariate polynomials to these curves.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1012_v4.md#origin) | I identified the fiber and tree inputs and the scope of the motivating question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1012_v4.md#statement) | I checked the quantifiers, normalizations, inequalities (2) and (3), identities (4) through (6) and the discrepancy assertions. |
| [Finding](#finding) | [Monomial charts](../../claims/Yin_C_G1012_v4.md#charts) | I checked all unimodular substitutions, the entire generic fiber and the leading coefficient. |
| [Finding](#finding) | [Level arcs](../../claims/Yin_C_G1012_v4.md#arcs) | I checked local coordinates, compact subdivision, phase changes, reflection and the exceptional branches. |
| [Finding](#finding) | [Angular flux](../../claims/Yin_C_G1012_v4.md#angle) | I checked the sign and factor of the jump, common zeros, integrability and every boundary flux. |
| [Finding](#finding) | [Median energy](../../claims/Yin_C_G1012_v4.md#median) | I checked the three switches, tied singular coefficients, the ordered sums in (8) and strict positivity. |
| [Finding](#finding) | [Finite energies](../../claims/Yin_C_G1012_v4.md#finite) | I checked (9) and (10), conservation at nonzero vertices, zero crossings, integrality, scaling and the product formula. |
| [Finding](#finding) | [Dyadic exclusion](../../claims/Yin_C_G1012_v4.md#binary) | I checked both parents, all possible child counts at two and the local example at three. |
| [Finding](#finding) | [Line separation](../../claims/Yin_C_G1012_v4.md#lines) | I checked the unimodular cones, the count of derivative zeros and both directions of simultaneous vanishing. |
| [Finding](#finding) | [Degree one](../../claims/Yin_C_G1012_v4.md#descent) | I checked generation over the rationals, the fixed point, all marked preimages, multiplicities and the descended rows. |
| [Finding](#finding) | [Lower bounds](../../claims/Yin_C_G1012_v4.md#bound) | I checked the prime alternatives, strict inequalities and the width constant for two directions. |
| [Finding](#finding) | [Real family](../../claims/Yin_C_G1012_v4.md#example) | I checked existence, the row products, the covering degree and both uniform estimates on the semicircle. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1012_v4.md#limits) | I checked the distinction between the real integrals, rational primitive equations and the unrestricted objective. |
| [Finding](#finding) | [C1012 v1](../../claims/Yin_C_G1012_v1.md#statement) | I used the rational hypotheses and the positive lower bound in (1). |
| [Finding](#finding) | [Rational relation](../../claims/Yin_C_G1012_v1.md#equation) | I checked the complex kernel and the tower of fields for one rational component. |
| [Finding](#finding) | [Full fiber](../../claims/Yin_C_G1012_v1.md#cost) | I checked (6) with one embedding, including the leading term, specialization and multiplicity. |
| [Finding](#finding) | [Width and positivity](../../claims/Yin_C_G1012_v1.md#polygon) | I checked the degree formula for each primitive direction and the shorter boundary path. |
| [Finding](#finding) | [Necessary rows](../../claims/Yin_C_G1012_v1.md#faces) | I checked the rational unit conclusion below the strict threshold in (2). |
| [Finding](#finding) | [C1012 v2](../../claims/Yin_C_G1012_v2.md#statement) | I checked that the simultaneous conditions and the polygon conclusions match the transformed orders. |
| [Finding](#finding) | [Residue discs](../../claims/Yin_C_G1012_v2.md#tree) | I checked common path lengths, collinearity, extension of terminal depth and the leaf in each nonzero component. |
| [Finding](#finding) | [Local data](../../claims/Yin_C_G1012_v2.md#return) | I checked the signed example and the voltage returning to zero at three. |
| [Finding](#finding) | [Laurent substitution](../../claims/Yin_C_G1012_v2.md#equation) | I checked the primitive kernel, the Laurent units and preservation of two-dimensional support. |
| [Finding](#finding) | [Finite targets](../../claims/Yin_C_G1012_v2.md#lift) | I checked the specialization and the lift at zero second coordinate in each chart. |
| [Finding](#finding) | [Valuation vectors](../../claims/Yin_C_G1012_v2.md#values) | I checked interpolation on the nearest path, including ties and fractional depths. |
| [Finding](#finding) | [Vertex units](../../claims/Yin_C_G1012_v2.md#vertices) | I checked the separating direction and the obstruction from a root of negative valuation. |
| [Finding](#finding) | [Proper faces](../../claims/Yin_C_G1012_v2.md#faces) | I checked both inclusions of the normal rays and the leading sign and roots giving zero measure. |
| [Finding](#finding) | [C977 v1](../../claims/Yin_C_G0977_v1.md#parameter) | I checked the two-generator proof and its applicability over the rationals. |
| [Finding](#finding) | [Poisson averages](../../claims/Yin_C_G0954_v1.md#smoothing) | I checked the logarithmic factor mean and the limit for a boundary root. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0954_v1.md#comparison) | I checked nonvanishing, root multiplicity and the majorization required for (8). |
| [Finding](#finding) | [Radii](../../claims/Yin_C_G0954_v1.md#radii) | I checked the density and dilation bounds and the lower bound on the sum of the radial parameters. |
| [Finding](#finding) | [Radial estimates](../../claims/Yin_C_G0954_v1.md#averages) | I checked the reflected factors, the leading term cancellation and the constants in (7) and (8). |
| [Finding](#finding) | [C954 v1](../../claims/Yin_C_G0954_v1.md#width) | I checked the hypotheses of (14), the power and shear substitution and the path bound (15). |
| [Finding](#finding) | [Vertex inequality](../../claims/Yin_C_G0901_v78.md#faces) | I checked the exposed coefficient argument by Jensen used for the necessary rows. |
| [Finding](#finding) | [Valuation extension](../../claims/Yin_C_G0944_v15.md#valuation) | I checked the norm construction for finite extensions of the rational p-adic field and compatibility in towers. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure and integrability used in slicing. |
| [Finding](#finding) | [One-variable mean](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the leading coefficient and exterior root sum after monomial removal. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses of Part I, Section 1.2, formula (1.2) and the treatment of circle zeros. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#subfield) | I checked Theorem 9.19 and Lemma 9.24 at the recorded statement scope for the field generator and degrees. |
| [Finding](#finding) | [Symmetric product](../literature/Mil22/readme.md#symmetric) | I checked the coefficient ring for Theorem 5.36 in the finite point lift. |
| [Finding](#finding) | [Splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked Proposition 2.7 at the finite extension scope used in the lift and vertex test. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma over the polynomial rings used for the kernel and field degrees. |
| [Finding](#finding) | [Coprime pairs](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked the polynomial division and coprime identities used to exclude common denominator zeros. |
| [Finding](#finding) | [R3052](Yin_R_G3052_v1.md#finding) | I compared the binding and finding for the rational equation, full fiber, positivity and necessary rows. |
| [Finding](#finding) | [R3058](Yin_R_G3058_v1.md#finding) | I compared the binding and finding for the residue tree, example, lifting and proper faces. |
| [Finding](#finding) | [R2657](Yin_R_G2657_v1.md#finding) | I compared the binding and finding for the common parameter and the degree calculation. |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | I compared the final reviewed version and coverage of the edge and path estimates. |
