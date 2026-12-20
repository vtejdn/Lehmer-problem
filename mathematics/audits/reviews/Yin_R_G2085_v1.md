---
author: Yin
---
# Independent review of centered quadratic forms at the original period

## Finding

At 2026-12-20T21:04 UTC I found the full [C933 v98 proposition](../../claims/Yin_C_G0933_v98.md#statement) and argument through (25) mathematically supported under the stated sequence and sampling hypotheses.
This includes the nonsquare construction, the uniform list rates, the simultaneous tests for varying forms, the half-period costs and both implications of the recovery criterion.
I found no unresolved mathematical dependency at the inspected scope.
There is one minor locator imprecision concerning v97 (11), detailed below.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context outside proof development and repair.
I verified the 53,920 working bytes through line 817 of v98, before any assessment append, with SHA-256 `11292684BF12EE7B87EAA485B7E4EEF80B3AB79A808CE9ABF626E4EEBF958CB5`.
I formed my initial findings from the Task requirements, the candidate and the necessary mathematical bodies before opening prior review findings or assessment histories.
I treated references to earlier checks in the candidate as claims to verify and subsequently checked the selections, findings, relationships, bindings and source evidence at the uses below.
I excluded strategy records, development discussions and author defenses.
This independent key-step review makes no adoption or completion decision.

### Original coordinates, period and sampling law

Monicity and reciprocity give a unit, irreducibility and positive measure exclude torsion, and the distinct conjugate \(\alpha^{-1}\in K\) gives the involution.
The quadratic relation over the trace field reduces powers to the two summands of \(O\), and fixed elements have zero second coordinate.
This proves the assertions about \(F,A,D\), gives \(4\mid n\) and puts the nonzero product of the two anti-invariant factors of \(s\) in \(A\).
Multiplication by \(s\) on this order has absolute determinant \(e^t\).
Multiplication by \(\alpha^{-n/2}\) and its inverse preserve \(O\), and the relative norm is one.
In the centered coordinates direct expansion gives \(Q\) and the numerator \(v_i u_j-u_i v_j\) of \(H_{ij}\), with the sign displayed in v98.

At each \(\tau\) the two extensions have opposite logarithms of the moduli of \(\alpha\), giving \(\sum_\tau\ell_\tau=\mu\) with both complex embeddings counted.
Centering bounds the modulus of either image of the word by \(ne^{n\ell_\tau/2}\), and solving the two linear equations with denominator \(\delta\) gives the common \(L_\tau\).
The product of the absolute denominators has logarithm between zero and \(D\log 2+\mu\) by integrality and the two extension values.
Voutier's bound gives \(d^{3/2}\log d/a=O(\log^4(3d)/\sqrt d)\to0\), and \(\mu\to0\) gives \(a\le d^2\) eventually.

For v96 (4), the original power basis has embedding row norms bounded by \(\sqrt d\max(1,|\sigma\alpha|)^{d-1}\).
Squaring the modulus of the embedding determinant bounds the absolute field discriminant times the squared order index by \(\exp(d\log d+2(d-1)\mu)\).
The height of \(x=\alpha^{n/2}\) is \(H=a/(2d)\) even if \(x\) generates a proper subfield.
It diverges, ensures escape from each fixed finite root set and dominates \(d^{1/2}(1+d^{-1}\log|\operatorname{disc}K|)\).
The squarefree Laurent polynomial \(Z-Z^{-1}\) has monomial height \(2H\) at this unit.
Multiplication of v54 (1) and (3) by \(d\) gives log norm \(a+o(a)\) and excess multiplicity \(o(a)\).
The extra factor \(\delta\) increases each by at most \(d\log2+2\mu\), giving \(2t=a+o(a)\) and \(\sum_\tau\log L_\tau=t+o(a)\).

Reduction at the distinct prime divisors in the maximal order loses the excess multiplicity and passage to \(O\) costs at most its log index.
The injection \(A/sA\to O/sO\) follows from the direct sum.
Distinct coordinate kernels on the image are comaximal maximal ideals, so one coordinate per kernel gives a product of image fields.
The selected primes of \(\mathcal O_K\) have distinct contractions to \(\mathcal R\) because their further contractions to \(A\) are distinct.
The difference between \(t\) and the sum of the log image sizes is \(o(a)\).
A proper subfield or a multiplicity above one loses at least half the corresponding full weight, and the weight dividing \(6\delta^2\) is \(o(a)\).
The number of fields is \(o(a)\) by the cutoff at \(\sqrt d\) and the total log norm.
This confirms (6), including the ability to discard further weight \(o(a)\) at that cost in the log kernel.

The constant and four singleton equations are the rank-five binary color constraints because \(O\) has no additive two-torsion.
In v88 (5) there are sixteen labels, \(B_1=a+o(a)\) and \(U_{16}=a+o(a)\), giving the return rate in (1).
Given the word and returns, each sign row is separately uniform on the valid choices on its support, including empty support.
Fixing the first coloring leaves three independent copies for the collision lower bounds before observing the other data.
Their probability of agreement in \(m\) classes is at least \(m^{-2}\) by summing cubed masses.
At fixed labels the two bit words instead collide in the five return observations and extra additive data with probability at least \(e^{-5a-o(a)}/M'\) by summing squared masses.
Subtraction gives the exact return and subgroup conditions, so the extra index is paid once.

For the upper bounds, conditional on \(\mathcal D_0\) under the original law, the occupied digits are independent fair signs and the Walsh matrix times its transpose is \(16I_{16}\).
Thus the full maximum atom is the product of the cell maxima, each equal to a bit maximum by an injective affine change.
Those maxima are nonincreasing under inclusion, so the exclusive assignment bound and thinning apply with marginal retention \(1/32\) here and \(1/16\) in the return count.
The finite thinning estimate uses all \(n\) positions and has relative error \(C_0e^{-c_0\rho/\mu}=o(1)\) at either fixed retention \(\rho\), with absolute \(C_0,c_0>0\).
Its replication takes the length limit at fixed polynomial first, so the Gram convergence cutoff need not be uniform in \(d\).
This gives the upper bound \(e^{-16a+o(a)}\) on the expected maximum before the constraints.
Counting eight unselected sums, fixing five zeros and dividing by the return probability gives the exponent \((-16+8+5)a=-3a\) in (7).
The count permits different lists at each observation and gives only an averaged conditional bound.

### Boxes, the choice of a nonsquare and the new field

With \(r_0=\max(1,(\prod L'_\sigma/M_0)^{1/m})\), the real cell lengths in (8) are at most \(L'_\sigma/(2r_0)\).
The complex diagonal adds only \(\sqrt 2\), so a nonzero same-cell difference would violate the norm threshold.
There are \(m\) real directions and at most \(5r_0\) intervals per direction.
In a fractional ideal a nonzero difference generates a contained principal ideal, giving the required direction of the norm inequality.
The retained product of primes has log norm \(t+o(a)\), so a fixed residue of each centered coordinate has at most \(e^{o(a)}\) lifts.

For a nonzero integral ideal of log norm \(O(a)\), small primes cost \(O(d^{3/2}\log d)\) in the log divisor count, and larger primes cost \(O(a/\log d)\).
Generator bins have log count \(O(d\log(2+a))\) and reduced radius product at most \(e^m\) times the ideal norm.
Thus a fixed nonzero product admits only \(e^{o(a)}\) ordered factorizations in the indicated integral boxes, including all unit multiples.
The inverse norm sum at exponent \(1+1/d\) is at most \((1+d)^d\), so the extra log cost for ideals of log norm at most \(y=O(a)\) is bounded by \(y/d+d\log(1+d)=o(a)\).

The trace basis is unitriangular over the power basis, with \(\sum_\tau\log C_\tau^*=D\log(2D)+D\mu=o(a)\).
At fixed \(\varepsilon>0\) in the stated range, the coefficient box gives at least \(e^{\varepsilon a}-1\) nonzero elements.
Within a square class the common valuation parities fix the squarefree ideal factor, leaving a square root ideal of log norm at most \(\varepsilon a/2+o(a)\).
The ideal and generator bounds limit the class to \(e^{\varepsilon a/2+o(a)}\) elements.
The \(3^{\#\mathcal P}\) patterns therefore cannot separate all classes.
Two elements from distinct classes in one pattern give a nonsquare product, square wherever both residues are nonzero since the square subgroup has index two.
Its height sum is at most \(2\varepsilon a+o(a)\), also bounding the weight lost at zero residues.
Successive thresholds for \(\varepsilon=1/j\) give the asserted sequence before sampling.
For any permitted \(c\), the intersection of its good primes with (6) still has weight \(t+o(a)\) since both sets lie in \(\mathcal P_0\) of weight at most \(t\).

Nonsquareness gives a quadratic field and integrality gives the free order \(A\oplus\gamma A\).
Subtracting the two blocks of embedding rows gives the absolute discriminant factor \(|N_F(4c)|\) times the square of the absolute discriminant of \(A\), as in (9).
Here and below \(N_F\) denotes the norm to \(\mathbb Q\).
The determinant bound \(D!\,2^D e^{D\mu}\) and integrality give the stated \(o(a)\) log cost.
At each retained prime the identity for \(2cy\) places every integral \(y\in K_c\) in \(\mathcal R_{\mathfrak p}[\gamma]\) since \(2c\) is invertible there.
The two distinct residue roots give a product of two fields, hence two distinct degree-one primes with multiplicity one.
No Jacobian estimate in this new field is needed.

The two extension radii for each \(Y_i\) contribute \(2t+o(a)\) in total over all embeddings since the extra log cost is at most \(2D\log 2+\lambda(c)\).
The quotient radii have log product \(t+o(a)\) after subtracting \(t\) once, also for \(Q\) by the trace bound.
The integral support estimate from (8) applies only to integral entries.
For (10) the cross term is \(+\eta s H_{12}\) in both fields.
The product vanishes exactly on \(\Delta\), and off it the two factors are integral with log norm bounded above by \(O(a)\).
Fixing the product and its first factor determines the sum and difference, including when \(R^Q_{12}\) is fractional.

### Congruences and the cost of the original norm

For both split forms each retained field of size \(q\) gives \((q-1)^4+(2q-1)^3\) triples of equal form value, including zero.
The lift count gives \(e^{4t+o(a)}\) as an upper bound and the collision in at most \(e^t\) classes supplies the matching probability lower bound.
The unchanged determinant event uses the separate rate in v96 (1).
There collinearity gives \(1+(q+1)(q^3-1)\) choices per field, and the \(q+2\) scalar orbits lift with at most \(|I|^2\) orbits per product orbit by lifting units using idempotent powers.
These checks give both separate rates \(-2t+o(a)\).

At nonzero common value collinearity forces two signs, and at zero the nonzero columns must be on one zero line.
The all-zero triple causes no loss whichever compatible choice is used.
There are at most \(6^{\#\mathcal P}\) patterns, each with log count at most \(2v+3w+o(a)=3t-v+o(a)\).
The exact axis \(v_i=0\) for all \(i\) costs at most \(3t+o(a)\) by the bit collision with all three second coordinates recorded.
For \(T\), the lifted slope satisfies \(1-c\kappa^2\in I\), so the annihilator of \(1-c\kappa^2\) has index at most \(|I|\).
The first coordinate makes the parameterization injective and annihilation makes the form and determinants vanish in the full quotient.
The subgroup for three such columns has log index at most \(3t+o(a)\).
This proves the joint rate, the further determinant cost and the normalization \(M e^{-3t+o(a)}\) in (11).

On \(\Delta\) the second column has at most two choices given the first, yielding log count at most \(2v+2w+o(a)\).
Three equal columns occur with probability at least \(e^{-2a-o(a)}\) given the returns, giving the matching exponent after division.
The zero word gives positive probability to the return and congruence events, and the bound on \(\Delta\) gives \(\Pr(\Delta^c\mid G_B)\to1\) for \(B=P,T\).
The exact axis has probability at least \(e^{-o(a)}\) given \(G_P\), which still holds after removal of \(\Delta\).
It gives every zero guess in (3) and forces at least \(e^{3t-o(a)}\) triples over the zero vector by (11).
The pattern count supplies the upper bound without implying nonvanishing limiting mass.

For (12), the minimal quadratic of \(-\alpha\) excludes a common root for a nonproportional \(B\), and \(Q(1,0)=1\) excludes infinity.
The product of the two evaluations is integral and fixed, with log absolute norm at most \(2\lambda(B)+2D\log3+4\mu\).
Both \(P,T\) qualify since \(P(1,0)=0\), \(T(1,0)=1\) and \(\theta\ne0\).
Removing primes of this product loses only \(o(a)\) weight even for varying \(B\).
For a nonzero target pair \((q_0,b_0)\), the nonzero form \(b_0Q-q_0B\) allows at most two projective directions, each with at most two multipliers.
The zero pair forces the zero column.
Thus the two simultaneous form tests admit at most \(e^{2t+o(a)}\) triples without the determinant condition.
The equal-column lower bound already imposes that condition and gives the zero joint target.
This proves both general rates in (5) and the all-zero success exponent.

For \(P,T\), subtracting the log probabilities \(-3t+o(a)\) and \(-4t+b+o(a)\) from \(-4t+o(a)\) gives the respective conditional rates \(-t+o(a)\) and \(-b+o(a)\).
In the latter input from v96 the split components admit independent choices on one lifted line and the others admit three equal columns, of combined log index \(4t-b+o(a)\).
The matching upper bound uses \(w\le b\) there.
For (13) on the fields remaining after exclusion of primes dividing \(D_B\), one equality of \(Q\) fixes the second column up to sign on a chosen line, also at zero.
This leaves at most \(q^2\) choices up to a constant there or at a sign prime, hence the same log count \(2t+o(a)\).
Equality of all three columns again supplies the lower bound and shows that integral lists of any positive size attain this exponent by guessing zero.

### List bounds and the determinant fibers

For nonzero vectors, any nonzero entry gives \(0\le g\le M\).
Scaling changes \(M,g\) by the same log absolute norm, and deletion of entries can only decrease \(M\) and increase \(g\) when the remaining vector is nonzero.
The floor indices in (14) have sum \(O(a)\), with \(O(D+1)\) log variation in each group.
The ideal count and (8) thus give at most \(e^{g+kh+o(a)}\le e^{t+(k-1)h+o(a)}\) vectors per group.

For \(\mathcal D_1\) off \(\Delta\), counting \(H_{12}\), the selected pairs from (10) and the final column costs at most \(L e^{t+w+o(a)}\) triples per pattern.
Fixing \(H_{12}=0\) and allowing the whole integral \(T\)-residual box gives at most \(e^{t+w+o(a)}\), proving (15) with the exceptional contribution.
For \(\mathcal D_2\) and nonzero \(H=(H_{12},H_{13})\), the first column is nonzero.
Third-column differences are multiples of it, and taking determinants with the second column and a reference third column gives both entries of \(sH\) times the scalar.
These determinants vanish at every retained prime by the fixed signs or the common line.
Hence scalar differences lie in \(\mathfrak f(s)^{-1}\mathfrak h^{-1}\), of log norm \(-g+o(a)\).
The bounds \(2U_\tau/P_\tau\) give log radius product \(t-M+o(a)\), so (8) allows at most \(e^{t-h+o(a)}\) completions.
This cancels the height term in (14), giving at most \(L e^{2t+o(a)}\) triples.
At \(H=0\) the fixed list gives at most \(L e^{w+o(a)}\) off \(\Delta\).
Equation (11), the probability cap and the exceptional cost give the upper rates for both residuals uniformly in \(L\ge1\).
Projection gives the joint upper bounds.

I checked (16) separately for the auxiliary field with its pattern and for the rescaled integral rows with no primes.
In the first case \(A_0=t+v+w=2t+o(a)\), and in the second the two extensions double a log product at most \(t/2+o(a)\) with additional cost at most \(2D\log2+2\mu\).
In both cases \(M\le t+o(a)\) follows from the minor bounds.
For (17) the common dot residues cost at most \(v\) in the logarithm.
At fixed cross product two input vectors differ by a multiple of \(\mathbf p\) with scalar in \(\mathfrak h^{-1}\), even for entries in \(\mathcal R\) outside \(A\).
The radii divided by \(P_\tau\) bound that multiplicity by \(e^{\rho-M+g+o(a)}\) since \(\rho=2a>h\) eventually.
Hence at least \(e^{2\rho+h-v-o(a)}\) distinct cross products remain.

Omitting a maximal coordinate leaves \(2D\) real directions.
The ratio of radius to mesh is \(2\exp((2\rho+h-v-E_d)/(2D))\), tending uniformly to infinity by \(a/D\to\infty\).
The log cell count is at most \(2\rho+h-v-E_d+O(D)\), so an \(o(a)\) margin larger than the uniform errors ensures a collision of distinct products.
Bilinear perpendicularity bounds the omitted difference by the sum of the others, with complex diagonals costing only \(O(D)\) in logarithms.
Subtraction gives the sign congruences and the nonzero \(\mathbf z\) in (17) for the entire prescribed fiber.

The identity \(\boldsymbol l\times(\mathbf U\times\mathbf V)=Y^{(1)}\mathbf U-Y^{(0)}\mathbf V=-s'\mathbf z\) forces \(Y\ne0\).
The dot products give \(\mathfrak c\subseteq\mathfrak r\subseteq\mathfrak v\), and \(\mathfrak c\) divides any nonzero \((s'z_i)\) of log norm \(O(a)\).
There are therefore only \(e^{o(a)}\) possible content ideals.
Eliminating the largest coordinate of \(\mathbf p\) from \(\boldsymbol l\) bounds the two remaining coefficients by \(Z_\tau/P_\tau\).
Both extensions contribute, yielding \(C\le A_0+2Z-2M+o(a)\le A_0+v-h+o(a)\).
This also controls the number of bins for the nonzero integral \(Y\)'s.

At a line prime \(\mathfrak p\), each sign difference of \(\mathbf V-\kappa\mathbf U\) at a distinct sign prime \(\mathfrak q\) belongs to \(\mathfrak p\mathfrak q\).
Multiplication by \(\mathfrak p^{-1}\) thus preserves the required sign conditions, integrality and perpendicularity.
Taking dot products gives \(Y^{(1)}-\kappa Y^{(0)}\in\mathfrak p\mathfrak r\), also for differences.
At fixed \(\mathfrak c\) both coordinates of each difference are in that ideal, giving norm divisibility by \(\mathfrak c^2\).
At equal orders \(m\) of \(\mathfrak c,\mathfrak r\), the error in the slope has order at least \(m+1\) and \(1-c\kappa^2\) vanishes modulo \(\mathfrak p\).
All three terms of the norm expansion therefore have order at least \(2m+1\).
The remaining line primes cost at most \(q-r\) by divisibility of \(\mathfrak c\mathfrak r^{-1}\).
This gives log norm at least \(q+w+r\) for nonzero differences and for \(Y\) itself, justifying (19) without a positive part.
With no primes the general bound \(2q\ge q+r\) suffices.

At fixed \(Y\), perpendicularity to the independent vectors \(\boldsymbol l,\mathbf p\) confines differences to \(y\mathbf z\).
The fixed determinants with \(Y\) and a nonzero component of \(\mathbf z\) give \(y=\xi Y\) with \(\xi\in F\), including when one coordinate of \(Y\) is zero.
Crossing both difference rows with all rows of \(\Lambda\) gives \(\xi\mathfrak c\mathfrak r\mathfrak h\subseteq\mathfrak v\) by the sign conditions.
This gives log separation \(v-q-r-g\) in norm, and taking the geometric mean across extensions gives log radius product at most \((A_0-C)/2-Z+o(a)\).
These are the two inputs to (20).
In the zero branch of its maximum, (19) costs at most \(A_0+v-h-2v-w\) up to \(o(a)\).
In the other branch the sum costs at most \(A_0-M-v-w+g\) up to \(o(a)\).
Both equal \(t-h\), proving (16) with uniform errors after the sums over bins and ideals.

### Recovery and the original fractional residual

For \(T\), the completed nonzero vector has height at least that of a nonzero observed pair.
Thus (14) and (16) bound the triples for an \(H_{23}\) list by \(L e^{2t+o(a)}\) outside the zero pair, which is covered by (15).
The integral support gives the matching lower rate for this entry and for \(R^T_{12}\).
For three determinants a height group accounts for at most \(e^{2t+h+o(a)}\) triples.
Using (11) and (15) proves (21) throughout \(0\le z\le t\).
Taking \(z=o(a)\) tending to infinity faster than the uniform log errors makes the exceptional probability vanish and leaves at most \(e^{o(a)}\) triples per vector across all patterns.

At \(\mathcal D_1\) the integral \(T\)-residual box and (10) enumerate at most \(e^{t+o(a)}\) original fractional values off \(\Delta\).
At \(\mathcal D_2\) enumerating the third minor and retaining the vectors of height greater than \(t-z\) gives at most \(e^{t+o(a)}\) joint values covering probability tending to one.
These constructions use only the indicated observations.
For each observation retaining the best \(L\) values of a list of size at most \(N\) retains at least \(\min(1,L/N)\) of its mass.
This step and projection prove the remaining lower rates for \(T\).
The same coverage holds given \(\Delta^c\), and dividing the upper estimates by its conditional probability costs \(1+o(1)\).

In the half-period argument both factors are nonzero and fixed by inversion.
Their common upper envelope has log product at most \(a/4+o(a)\), and their log norms sum to \(t\), forcing each to equal \(t/2+o(a)\).
The index of the six conditions is \(e^{3t}\) by multiplication of the separate indices, without coprimality.
Exact multiplication implies \(G_0\subseteq G_P\), giving (22) by collision and the upper bound on \(G_P\).
The sum of log minima is \(t\) minus the sum of log maxima, hence at least \(t/2-o(a)\).
The divided rows are integral with unchanged quotients as minors and meet the second box bound in (16).

For a fixed \(H_{12}\) the first product in the minor has at most \(e^{t+o(a)}\) values and fixes the second.
Two nonzero products cost only the factorization counts thereafter.
Each zero product allows at most \(2e^{t/2+o(a)}\) factor pairs, covering also two zeros.
For a zero vector one nonzero column fixes the line, so the two remaining columns cost at most \(e^{t+o(a)}\) together and the total including the all-zero triple is at most \(e^{2t+o(a)}\).
This gives (21) under \(G_0\) using (11), (14) and (16).
The pair and joint lists therefore cover at least \(e^{-o(a)}\) mass under \(G_P\) by (22).
Selecting the best \(L\) under this actual law proves (4) for \(P\), without claiming typical recovery on \(G_P\).

At each retained prime exactly one half-period factor vanishes, and \(Q\) on the specified axis is a square.
The sign choices and lifts leave at most \(e^{t+o(a)}\) triples for the added norm tests.
The equal-column subgroup has size \([s_-A:sA][s_+A:sA]=e^t\) in the six-coordinate quotient, so log index \(5t\) supplies the matching probability lower bound.
Dividing by (22) gives the further cost \(2t+o(a)\) in (23).

### The two implications in (24)

The pattern bound and (11) make \(v/a\to0\) in conditional probability for any fixed assignment of compatible patterns.
Under (24) a slowly decreasing deterministic threshold then selects patterns of probability tending to one with \(\min(x,y)=t/2+o(a)\) uniformly.
For either index \(i\), the trace coefficient box has more elements than the norm of the integral ideal \((s)\mathfrak a_i^{-1}\), so a difference supplies the stated nonzero \(\beta_i\).
This uses only an upper bound on the number of residues of \(A\) in the maximal-order quotient.
The rescaled rows are integral with common log radius product \(t-\min(x,y)+o(a)\), and the factor \(\beta_0\beta_1/s\) preserves the height of every nonzero vector.
The second case of (16) and the zero-vector count show that with conditional probability tending to one the chosen pattern is balanced and the vector is nonzero with height at least \(t-o(a)\).
Each such vector has at most \(e^{o(a)}\) triples in the balanced patterns.
Among all vectors, at most \(e^{3t-\eta a+o(a)}\) can have entire fibers larger than \(e^{\eta a}\) by the total triple count.
Consequently (11) bounds the mass of balanced samples of that height over these vectors by \(e^{-\eta a+o(a)}\).
Letting \(\eta\) decrease sufficiently slowly proves recovery for entire fibers.

Conversely, for \(y\ge x\) the ideal \((s)\mathfrak a_0\mathfrak a_1^{-1}\) is integral of log norm \(t+x-y\).
At \(\rho=2aD\), the factor \(e^{\rho/D}=e^{2a}\) dominates every \(|\tau s|\le4e^{a/2+\mu}\).
Ceilings in the real subdivisions thus cost only \(O(D)\) in the log cell count, which is at most \(\rho-t+o(a)\).
Together with the ideal index this leaves at least \(e^{y-x-o(a)}\) elements in one class.
The complex diagonal is at most \(|\tau s|/\sqrt2\), so subtraction and division give the claimed scalars of modulus at most one everywhere.

For a nonzero vector the second row is nonzero, making the scalars give distinct shears.
The sets of row pairs obtained from distinct vectors are disjoint because each shear preserves all minors.
The shears need only lie in the doubled boxes in the two row ideals.
Their log count is at most \(3(t-x)+3(t-y)+o(a)\), giving (25) on division and adjoining the zero vector.
Interchanging rows gives the absolute difference version.
For \(|x-y|\ge\eta a\) and \(v\le\eta a/8\), summing patterns and allowing entire fibers of size at most \(e^{\eta a/4}\) gives probability at most \(e^{-3t+\eta a/4+o(a)}+e^{-3\eta a/8+o(a)}\) by (11).
Both terms vanish for fixed \(0<\eta<1\), and the excluded sign weight has vanishing probability.
This proves necessity and accounts for the ambiguous patterns.

### Source completeness and limits

The fixed sources support the uses below.
The factorization cited as v97 (11) appears on line 269 in the paragraph introducing that display in [the period comparison](../../claims/Yin_C_G0933_v97.md#periods).
The display itself counts a difference of split weights.
The linked section contains the exact identity required and v98 uses no split proportion from it.

I matched the reviewed prefixes of v96 and v97 to the digests in R2066 and R2074 and checked their coverage of the specific earlier arguments.
The prefixes of v54, v69, v81, v88, v89, v92 and v95 also match their cited reviews.
For v67 and v68 I matched the digests in memory after excluding the subsequent attribution lines 605 and 277–278 respectively.
For v66 I checked the current Gaussian and Gram passages and used R2010's comparison of the added Tonelli citation with the earlier text reviewed in R2008.
I used these reviews only for the unchanged inputs and checked the altered fields, boxes, conditional counts and conclusions of v98 directly.

I checked the retained statements of Voutier, Mahler, Hungerford and Sutherland against the applications.
The ideal calculations take place in the Dedekind maximal orders of finite separable number fields.
Taking norms in the factorization of a rational prime gives the degree sum including ramification, avoiding the arbitrary-lift scalar action on a higher prime-power quotient questioned in Sut21e.
The Chinese remainder uses are in unital rings with pairwise comaximal ideals.

For the relative Jacobian inequality (J) I checked the retained declaration, definitions and invocation at Ope26u revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The equal-field substitution has relative degree one and zero relative charge.
The constant rate \(1/2\) works for every fixed source cost function.
Escape of \(x\) gives the eventual evaluation laws, and the height inequalities for sums, products and inverses give \(O(H)\) for every fixed rational function with a constant depending on it.
In the basis \(d\log Z\) the coordinate has determinant one and zero penalty, while the other determinant is \((Z+Z^{-1})/(Z-Z^{-1})\).
The fixed list precedes the simultaneous choice at the places, permitting the local maximum and the ultrafilter argument excluding a violating subsequence.
The finite weighted step is \(\log\mathrm N\mathfrak P/d\), and the infinite step is zero.
The two Laurent expressions recover both monomials by addition and subtraction, and their common prime weight is bounded by the normalized weight of \(2\).
This checks the one-variable use of v54 for both archimedean loss and excess multiplicity.

I rely on the external results at statement and applicability depth.
The reported external comparison for the solution of relative Theorem B provides no separate comparison against a challenge for (J).
I performed no Lean replay, transitive formal verification or independent audit of entire external proofs.
The full product-event balance and the original split weight remain undetermined.
This hypothetical shrinking-sequence result neither constructs arbitrarily small positive total measures nor proves a uniform positive gap over all nonzero integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v98 proposition](../../claims/Yin_C_G0933_v98.md#statement) | The whole experiment, the sequence and form quantifiers, (1)–(5), all list sizes, conditioning, zero fiber and recovery assertions. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v98.md#origin) | The mathematical comparison with v96 and v97 and the unchanged observations, excluding strategy history and personal provenance. |
| [Finding](#finding) | [Centering and sampling](../../claims/Yin_C_G0933_v98.md#proof) | The order, orientation, indices, embedding bounds, field hypotheses, (6) and the averaged estimate (7). |
| [Finding](#finding) | [Collision bounds](../../claims/Yin_C_G0933_v98.md#collisions) | The conditional copies and the separate fixed-label bit collision, including the subgroup index. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_G0933_v98.md#counting) | The constant in (8), fractional ideals, lifts, divisors, generators, factorizations and ideal counts for degrees at most d. |
| [Finding](#finding) | [Choice of coefficient](../../claims/Yin_C_G0933_v98.md#nonsquare) | Trace basis, global square classes, local patterns, excluded weights and the diagonal choice of c before sampling. |
| [Finding](#finding) | [Auxiliary field](../../claims/Yin_C_G0933_v98.md#extension) | Integrality, discriminants in (9), actual splitting, box products, signs and nonzero fibers in (10). |
| [Finding](#finding) | [Finite tests and axes](../../claims/Yin_C_G0933_v98.md#local-counts) | Separate and joint rates in (1), the full quotient lifts, (11), signed equality, (3) and zero-vector multiplicity. |
| [Finding](#finding) | [Original norm](../../claims/Yin_C_G0933_v98.md#transfer) | Nonproportional forms in (12), projective fibers, all parts of (5), joint zero guess and the integral restriction (13). |
| [Finding](#finding) | [Height and residual bounds](../../claims/Yin_C_G0933_v98.md#heights) | Content ideals, groups in (14), one and two observations, (15), completion differences and fractional and joint upper bounds. |
| [Finding](#finding) | [Determinant fibers](../../claims/Yin_C_G0933_v98.md#fibers) | Both settings of (16), the mesh of (17), projection in (18), value separation in (19) and scalar separation in (20). |
| [Finding](#finding) | [Recovery for T](../../claims/Yin_C_G0933_v98.md#recovery) | Third determinant lists, (21), entire fibers, joint lists, projection and the stated conclusions away from signed equalities. |
| [Finding](#finding) | [Half-period restriction](../../claims/Yin_C_G0933_v98.md#half-period) | Exact factors, index and mass in (22), divided rows, zero products and vectors, lists in (4) for P and the costs (23). |
| [Finding](#finding) | [Balance criterion](../../claims/Yin_C_G0933_v98.md#balance) | Both implications of (24), arbitrary compatible choices, rescaled rows, entire fibers, shears and (25). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v98.md#limits) | The roles of the earlier reviews, failure of simple transfer, unresolved balance and split weight and the conditional nature of the sequence. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Original positive gap or arbitrarily small positive total log measures and the distinct key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active scope for colored returns and retention of both alternatives. |
| [Finding](#finding) | [Adopted common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain, leading coefficient, multiplicities and total normalization, for scope comparison only. |
| [Finding](#finding) | [v96 experiment](../../claims/Yin_C_G0933_v96.md#statement) | The same three products, observations, original period, split weight and separate and joint rates in (1). |
| [Finding](#finding) | [v96 selection](../../claims/Yin_C_G0933_v96.md#decision-three-overlapping-products) | Selection of the original determinant and norm rates and their arithmetic and sampling arguments. |
| [Finding](#finding) | [v96 orders and period](../../claims/Yin_C_G0933_v96.md#proof) | Quadratic coordinates, determinant orientation, integral indices, scale and multiplicity estimate (4) for the original period. |
| [Finding](#finding) | [v96 fields](../../claims/Yin_C_G0933_v96.md#fields) | The quotient map in (5), distinct kernels, contractions, omitted weight and original split weight. |
| [Finding](#finding) | [v96 boxes and law](../../claims/Yin_C_G0933_v96.md#boxes) | The original word box, counts, conditional copies, expected maximum and the averaged triple estimate (8). |
| [Finding](#finding) | [v96 congruences](../../claims/Yin_C_G0933_v96.md#congruences) | Separate determinant rate, joint original norm rate, unit and slope lifting and fixed-label subgroup collision. |
| [Finding](#finding) | [v96 heights](../../claims/Yin_C_G0933_v96.md#height) | Ideal sum and height grouping in (12), checked for extension to pairs and triples over the maximal order. |
| [Finding](#finding) | [v96 projection](../../claims/Yin_C_G0933_v96.md#projection) | The construction in (14) compared with the changed rows and maximal-order determinant entries. |
| [Finding](#finding) | [v96 fiber](../../claims/Yin_C_G0933_v96.md#fiber) | The mechanism of (15)–(19) compared with both settings of v98, including the changed slope norm. |
| [Finding](#finding) | [v96 limits](../../claims/Yin_C_G0933_v96.md#scope) | Dependence of original prediction on the unknown split weight and distinction from changing the period. |
| [Finding](#finding) | [v96 reliance](../../claims/Yin_C_G0933_v96.md#inputs) | Arithmetic and sampling inputs, including the limit on use of disjoint products. |
| [Finding](#finding) | [R2066](Yin_R_G2066_v1.md#finding) | Independent coverage of the v96 prefix, its actual quotient, counts, sampling, prediction and recovery hypotheses only. |
| [Finding](#finding) | [v97 notation](../../claims/Yin_C_G0933_v97.md#statement) | The same trace field, admissibility, period, simple weights and original split question. |
| [Finding](#finding) | [v97 factorization](../../claims/Yin_C_G0933_v97.md#periods) | The identity on line 269 before (11) at the unchanged root, without a split-weight estimate. |
| [Finding](#finding) | [v97 selection](../../claims/Yin_C_G0933_v97.md#decision-proper-period-reduction) | Selected period comparison at the preceding identity only. |
| [Finding](#finding) | [R2074](Yin_R_G2074_v1.md#finding) | Independent v97 coverage of the two factors, allowed characteristics and restrictions on split conclusions. |
| [Finding](#finding) | [v54 unit estimates](../../claims/Yin_C_G0933_v54.md#statement) | Equations (1) and (3) at one escaping original unit with the two extreme Laurent monomials. |
| [Finding](#finding) | [v54 Jacobian argument](../../claims/Yin_C_G0933_v54.md#proof) | Eventual evaluation, local maxima, fixed lists and the subsequence argument in (6). |
| [Finding](#finding) | [v54 derivative](../../claims/Yin_C_G0933_v54.md#single) | One logarithmic derivative and finite and infinite losses in (7)–(8). |
| [Finding](#finding) | [v54 common prime weight](../../claims/Yin_C_G0933_v54.md#gcd) | The one-variable coprime case for the Laurent difference and sum. |
| [Finding](#finding) | [v54 excess](../../claims/Yin_C_G0933_v54.md#multiplicities) | Monomial recovery and the squarefree excess inequality at this fixed target. |
| [Finding](#finding) | [v54 determinant](../../claims/Yin_C_G0933_v54.md#field) | Single-generator row bound and squared integral index in the discriminant estimate. |
| [Finding](#finding) | [v54 selection](../../claims/Yin_C_G0933_v54.md#decision-fixed-laurent-targets-at-units) | Adopted single-unit case with its external input at the recorded scope. |
| [Finding](#finding) | [R1993](Yin_R_G1993_v1.md#finding) | Independent coverage of the fixed-target proof, normalization and external Jacobian scope. |
| [Finding](#finding) | [v81 field cost](../../claims/Yin_C_G0933_v81.md#cost) | The original field discriminant and order index from the power basis. |
| [Finding](#finding) | [v81 reduction](../../claims/Yin_C_G0933_v81.md#reduction) | The additive index and comaximal kernel argument underlying v96 (5). |
| [Finding](#finding) | [v81 selection](../../claims/Yin_C_G0933_v81.md#decision-products-on-a-cube) | Selection of the order and field calculations only. |
| [Finding](#finding) | [R2027](Yin_R_G2027_v1.md#finding) | Independent coverage of the determinant and finite product reduction. |
| [Finding](#finding) | [v67 ideal inputs](../../claims/Yin_C_G0933_v67.md#sources) | Dedekind property, ideal arithmetic, prime degree and norm statements for finite separable fields over the rational base. |
| [Finding](#finding) | [v67 selection](../../claims/Yin_C_G0933_v67.md#decision-primes-on-joint-returns-at-powers) | The recorded ideal statements only. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent source checks including the qualification to the scalar argument for ramified primes. |
| [Finding](#finding) | [v92 period](../../claims/Yin_C_G0933_v92.md#statement) | Unchanged period, normalization and reciprocal sequence. |
| [Finding](#finding) | [v92 order](../../claims/Yin_C_G0933_v92.md#proof) | Fixed order, determinant index and denominator estimates. |
| [Finding](#finding) | [v92 box argument](../../claims/Yin_C_G0933_v92.md#fibers) | The grid in (6), the prime cutoff and the generator bins, with generalizations checked in v98. |
| [Finding](#finding) | [v92 returns](../../claims/Yin_C_G0933_v92.md#conditioning) | Common return event and sign law only. |
| [Finding](#finding) | [v92 selection](../../claims/Yin_C_G0933_v92.md#decision-relative-norm-residual-rates) | Selection of the translated grid and field counts. |
| [Finding](#finding) | [R2044](Yin_R_G2044_v1.md#finding) | Independent coverage of the grid, unit multiples and ideal facts. |
| [Finding](#finding) | [v95 sampling](../../claims/Yin_C_G0933_v95.md#statement) | Four sign rows and the common word law before selecting different products. |
| [Finding](#finding) | [v95 orientation](../../claims/Yin_C_G0933_v95.md#proof) | The quadratic order and product identity (4). |
| [Finding](#finding) | [v95 directions](../../claims/Yin_C_G0933_v95.md#directions) | Coordinate kernels, finite scalar orbits and unit lifting used for the unchanged determinant event. |
| [Finding](#finding) | [v95 product count](../../claims/Yin_C_G0933_v95.md#boxes) | Nonzero integral product and recovery from sum and difference, excluding the exceptional pairs. |
| [Finding](#finding) | [v95 maximum](../../claims/Yin_C_G0933_v95.md#observations) | Equation (11) for the entire Walsh tuple given support and labels under the original sampling law. |
| [Finding](#finding) | [v95 selection](../../claims/Yin_C_G0933_v95.md#decision-two-period-determinant) | The product count and full maximum before constraints, excluding the disjoint-pair prediction rates. |
| [Finding](#finding) | [R2053](Yin_R_G2053_v1.md#finding) | Independent coverage of these earlier nonzero fibers, the support law and the order of maximization and averaging. |
| [Finding](#finding) | [v88 finite constants](../../claims/Yin_C_G0933_v88.md#statement) | Binary differences, finite rank bound and constants for sixteen labels. |
| [Finding](#finding) | [v88 returns](../../claims/Yin_C_G0933_v88.md#color) | Equation (5) for four binary coordinates, with rank five. |
| [Finding](#finding) | [v88 cell law](../../claims/Yin_C_G0933_v88.md#cells) | Collision lower bound and independent pivot estimates with retention 1/16. |
| [Finding](#finding) | [v88 rank](../../claims/Yin_C_G0933_v88.md#margins) | The constant and four indicator rows giving the rank of the color equations. |
| [Finding](#finding) | [v88 selection](../../claims/Yin_C_G0933_v88.md#decision-parameter-count-and-joint-colorings) | Selection of the return count under the joint sampling law. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Independent coverage of the rank, cell counts and weighting upon return. |
| [Finding](#finding) | [v89 sign products](../../claims/Yin_C_G0933_v89.md#products) | Validity on the occupied sites and the product observation (5). |
| [Finding](#finding) | [v89 conditional law](../../claims/Yin_C_G0933_v89.md#test) | The law given the word and singleton returns, with replacement and before further observations. |
| [Finding](#finding) | [v89 selection](../../claims/Yin_C_G0933_v89.md#decision-rank-of-the-observations) | Selection of this conditional sampling argument only. |
| [Finding](#finding) | [R2038](Yin_R_G2038_v1.md#finding) | Independent coverage of conditional weighting and independent valid sign choices. |
| [Finding](#finding) | [v69 exclusive assignment](../../claims/Yin_C_G0933_v69.md#colors) | Equation (12) for nonnegative nonincreasing maxima at full and half retention. |
| [Finding](#finding) | [v69 selection](../../claims/Yin_C_G0933_v69.md#decision-first-digit-cubic-error) | The one-site comparison in (12) only. |
| [Finding](#finding) | [R2013](Yin_R_G2013_v1.md#finding) | Independent coverage of exclusive colors and zero prefactors. |
| [Finding](#finding) | [v68 thinning](../../claims/Yin_C_G0933_v68.md#statement) | Theorem 1 (1) for the expected bit maximum, with the original interval length and marginal retention 1/16 or 1/32. |
| [Finding](#finding) | [v68 Gaussian estimate](../../claims/Yin_C_G0933_v68.md#proof) | The central term and the signed tails in (8) behind the thinning estimate. |
| [Finding](#finding) | [v68 iteration](../../claims/Yin_C_G0933_v68.md#integrals) | Fixed-input cutoff, full matrix updates and exponential error in (9)–(11). |
| [Finding](#finding) | [v68 replication](../../claims/Yin_C_G0933_v68.md#random) | Binary Fourier estimate and removal of the length limit at fixed polynomial before varying degree. |
| [Finding](#finding) | [v68 selection](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | The finite mask expectation estimate with its absolute constants. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent coverage of the update, mask replication and exact scope of the v66 citation change. |
| [Finding](#finding) | [v66 Gaussian ratio](../../claims/Yin_C_G0933_v66.md#proof) | The normalized rank-one update in (8) used in v68. |
| [Finding](#finding) | [v66 missing positions](../../claims/Yin_C_G0933_v66.md#omissions) | The mass-one mixture (11) for advancing the matrix at omissions. |
| [Finding](#finding) | [v66 Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | The squared coefficient minimum, reflection and monotonicity in (12). |
| [Finding](#finding) | [v66 upper estimate](../../claims/Yin_C_G0933_v66.md#taylor) | The Taylor row estimate (13) giving the required fixed-polynomial ratio limit. |
| [Finding](#finding) | [v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the Gaussian update and Gram convergence calculations. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent verification of the mixture, nonnegative integration and Gram limit used through v68. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 at statement scope for nonnegative measurable mixtures on sigma-finite spaces. |
| [Finding](#finding) | [Voutier normalization](../literature/Vou96/Yin_U001.md#height) | Corollary 2 at statement scope for the nontorsion root of degree d and total log measure. |
| [Finding](#finding) | [Vou96 p. 4](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Strict lower bound with numerator two and cubed log denominator. |
| [Finding](#finding) | [Mah64 Lemma 1](../../literature/pdf/Mah64--reprint.pdf#page=2) | Hadamard's determinant bound on the transpose of the power basis matrix. |
| [Finding](#finding) | [Hun74 III.2.25](../../literature/pdf/Hun74.pdf#page=157) | Chinese remainder surjections for the unital rings with distinct maximal ideals in the field reductions. |
| [Finding](#finding) | [Sut21d edition](../literature/Sut21d/readme.md#edition) | Lecture 3 and the recorded scope of the fractional ideal statement. |
| [Finding](#finding) | [Sut21d p. 4](../../literature/pdf/Sut21d.pdf#page=4) | Corollary 3.13 and the rules following Remark 3.14 for inclusion, products, intersections and inverses. |
| [Finding](#finding) | [Sut21e edition](../literature/Sut21e/readme.md#edition) | Lecture 5 and the recorded maximal-order and degree statements. |
| [Finding](#finding) | [Sut21e qualification](../literature/Sut21e/readme.md#quotient) | Exclusion of the arbitrary-lift scalar action on higher powers of primes. |
| [Finding](#finding) | [Sut21e p. 7](../../literature/pdf/Sut21e.pdf#page=7) | Corollary 5.27 for the rings of integers of all fields used. |
| [Finding](#finding) | [Sut21e pp. 10–11](../../literature/pdf/Sut21e.pdf#page=10) | Theorem 5.35 with ramification and the limit of the following quotient explanation. |
| [Finding](#finding) | [Sut21c p. 4](../../literature/pdf/Sut21c.pdf#page=4) | Proposition 6.7 for multiplicativity of ideal norms. |
| [Finding](#finding) | [Sut21c p. 5](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 for prime norms and residue degrees. |
| [Finding](#finding) | [Sut21c p. 7](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 for the absolute norm as an index. |
| [Finding](#finding) | [Sut21c p. 8](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 for fractional ideals and absolute principal norms. |
| [Finding](#finding) | [Ope26u revision](../literature/Ope26u/readme.md#edition) | Fixed revision, Jacobian declaration and separate final theorem. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Identity specialization and vanishing relative charge only. |
| [Finding](#finding) | [Height convention](../literature/Ope26u/Yin_U001.md#normalization) | Absolute height, embedding multiplicities and the single degree division. |
| [Finding](#finding) | [Relative Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | Statement (J) over the original K, eventual evaluation, cost, fixed tuple list and choice at every place. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Local weights, extension invariance of height, differential basis and single finite step. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Statement and applicability depth only, with no separate challenge comparison for (J). |
| [Finding](#finding) | [Reported external verification](../literature/Ope26u/Yin_U001.md#evidence) | Recorded checks on the final theorem only, without local replay. |
| [Finding](#finding) | [Jacobian entry](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, theorem and immediate proof term. |
| [Finding](#finding) | [Relative proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost and quantifiers on evaluations, fields, heights and place selections. |
| [Finding](#finding) | [Evaluation and penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four eventual laws and the charge for a selected tuple. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge in the identity extension. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, logarithm divided by the absolute degree. |
| [Finding](#finding) | [Place conventions](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, local degrees, absolute values and weights. |
| [Finding](#finding) | [Height definitions](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 31–47, degree of the generated field and adjoining one. |
| [Finding](#finding) | [Differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, the logarithmic differential at nonzero elements. |
| [Finding](#finding) | [Theorem B entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, invocation of the relative Jacobian theorem in the final solution. |
