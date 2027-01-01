---
author: Yin
---

# Independent review of power degrees and endpoint residues in a signed cyclic product

## Finding

I found no mathematical gap or unresolved source dependency in (A) through (E), the endpoint formula (5), or their stated consequences for the selected factor.
The estimate for \(E\) still permits harmonic growth, so the proof leaves the uniform bound \(E\ll h\) and the unrestricted Lehmer problem open.
This finding concerns the intermediate claim alone and selects no assessment or Task decision.

At 2027-01-01T15:41 UTC I reviewed the whole working text of [C1030 v3](../../claims/Yin_C_G1030_v3.md#statement) for Sheng Yin under author key `Yin`.
Its SHA-256 was `333351FB0B6C4940E8AE38346D2B4B86AFE8BDB2D798AC3EED0663BA4E44445F`.
I was the delegated agent in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the mathematical objective and the requested checks without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs before consulting their decisions, source evidence and earlier reviews.

### Polynomial, normalization and degree

I used the natural logarithm and the Haar probability integral in Den09.
After removal of the monomial at zero, Hay59 (1.2) adds the interior zero contributions to the logarithm of the absolute constant term.
The result keeps the logarithm of the absolute leading coefficient and every exterior logarithm with multiplicity.
Boundary zeros have integrable logarithms and contribute zero to the correction.

The trace closes the binary word, and complementation changes the adjacency exponent by an even number and preserves the product of the selected signs.
The two constant words alone supply the unit extreme coefficients at distance \(5h^2+hb\).
The unitary factors on the circle give the trace bound \(2^{h+1}\) for \(P\).
At one the first \(2h-4\) factors give \(2^{h-2}I\) and the last four give \(-4I\), including when \(h=4\).
The sign change from zero to one and reciprocity give the least exterior real root.
Its irreducible factor is monic integral with nontorsion unit roots and positive measure.

For \(0<|X|<6^{-1/h}\), every matrix parameter has modulus below \(1/6\).
The slope map \(w\mapsto(1-tw)/(1+tw)\) sends the closed disk of radius two strictly inside itself.
A trace-zero invertible product would have scalar square, contradicting this strict inclusion.
Reciprocity gives the other side of the annulus for all roots of \(P\).
With \(u_\alpha=\log|\alpha|\), the unit product gives \(\sum |u_\alpha|=2\mu\) over all \(d\) embeddings of \(Q\).
Thus C855 v2 Part A gives
\[
  1/10\le d\sum u_\alpha^2\le 2d\mu(\log6)/h.
\]
I checked the scope of the original-degree bound through (SC15) and (SC17)–(SC20).
For a relative norm with fiber size \(e\) and remaining field index \(f\), equal moduli in each fiber multiply the square sum by \(e/f\) and the degree by \(1/(ef)\).
Thus the squared norm is multiplied by \(1/f^2\le1\) and the degree strictly decreases.
At a reciprocal terminal unit of degree \(D'\), (SC9) and (SC14) at \(s=1,t=1/D'\) give \(D'\sum (u_\alpha)_+^2\ge1/20\), and reciprocal pairing doubles this sum.
At a nonreciprocal terminal unit the accepted Smyth bound gives a raw norm at least \(2\log\theta_0>1/\sqrt{10}\) by Cauchy–Schwarz.
These checks allow all power collisions in (1).

The initial progression and the one remaining exponent give \(J=B_0=1\) in C1030 v2, including even \(b\).
I checked the degree estimate there with the multiplicities retained.
In a range \(r\le w<2r\), a multiple of the order can be chosen from the first \(4r\) integers or the endpoint delays.
The exponent set of size \(O(r)\) and maximum at most \(7h\) realizes each chosen difference at least \(r\) times.
The truncated valuation bound supplies another factor \(r\), so the Vandermonde bound after division by \(r^2\log2\) gives \(O(d\log(2r)/r+h\mu)\) entries.
The low weights cost \(O(h(1+\mu))\) for a sufficiently large fixed starting cutoff raised to at least \(\mu\).
The total weight bound controls the high weights above the larger of that cutoff and a sufficiently large multiple of \(\log(3d)+\mu\).
The summable first term and high weights can together be limited to \(d/4\), leaving \(O(1+\log\log(3h))\) dyadic ranges for the second term.
The tail gcd costs at most \(d/4+O(h\mu)\) by the single norm at \(b\) with fixed large \(K\).
Absorption gives \(d\ll h(1+\mu\log\log(3h))\).
The separate exclusion in v2 (F) concerns primitive orders in the specified middle interval.

### Multiplicities and the valuation budget

Reduction of the word sum gives the displayed factorization of \(\overline P\).
Odd-order lifts are unique by separability, and nontorsion makes every \(x_\alpha\) finite.
If every binomial had valuation below \(1/2\), selecting \(l>0\) edges would add \(l\) and remove strictly less than \(l\) from the empty term.
Changing the binomial sign costs a difference of valuation one.
At a matching odd exponent the difference quotient reduces to a unit, so (2) follows, including transfer to any matching \(b\).

When \(q\nmid b\), only the progression supplies weights.
The disjoint symmetric blocks in v2 give the full truncated inequality by additivity of minimum coefficient valuation after scaling to nonzero reductions.
At the level \(\min(t,w_{m_\xi})\) the omitted roots contribute at most the sum of the omitted truncated weights.
Taking \(t=w_1\) forces every retained valuation to be at least \(w_1\).
Taking \(t\) above the assigned weights bounds their sum by the actual valuation sum without pairing particular roots with particular positions.

A shared root of \(Q(X)\) and \(Q(X^2)\) would be conjugate to its square and hence torsion by iteration.
The squarefree product has degree \(3d\) and measure \(2\mu\).
Its discriminant contains the squared resultant, giving the stated bound for \(V\) from Smy08 (33).
Tag 09ED applies over \(\mathbb Z_{(2)}\) to the indicated finite Galois field with separable finite residue extension even at a ramified place.
A lift \(\tau\) preserves the valuation and sends \(\zeta_\xi\) to \(\zeta_\xi^2\).
Both \(\alpha^2\) and \(\tau\alpha\) differ from this lift by elements of valuation at least \(x_\alpha\).
The ordered pairs selected by \(\tau\) are distinct, even if some squares coincide.
Separately, all \(m_\xi^2\) pairs above \((\xi,\xi^2)\) for \(q\nmid b\) cost at least \(1/2\) each.
This proves both comparisons in (3) with the same \(V\) and gives \(V\ll d\log(3h)\) when \(\mu\le1\).

### Both endpoint expansions

Under (4) the smallest weight forces a matching position at distance at most \(R\) from an end.
Two positions with end indices at most \(q/20\) are excluded by the step two at the same end and by \(0<6k+4l-5<q\) across the ends.
The latter integer equals \(3a_{+,k}-2a_{-,l}\).
Every other matching position has weight at least \(q/25\).
The bounds \(q\le6h\) and \(q>100(R+2)\) give \(h>4\) and room for both choices of block.

At \(X=\zeta\) the center and its \(k-1\) pairs give \(2^{k-1}T(1)\) by the identity used to derive v1 (11).
At the left end the cyclic flanking arguments are \(-\zeta^b,\zeta^{2k}\), giving \(2^kT(-\zeta^{b+2k})\).
At the right end they are \(\zeta^{-2k},+\zeta^b\), giving \(2^kT(\zeta^{b-2k})\).
The sign at \(h+1\) is positive since \(h>4\).
The other centers are spaced by \(q\) and their end indices exceed \(q/20>2k+R+2\).
Their radius-\((R+2)\) blocks are disjoint and avoid the chosen block.

Put \(\Delta=\alpha/\zeta-1\).
In each other block \(C(\Delta)/\Delta\), the constant term after division has valuation at least \(R+2-x_\alpha\ge2\), and terms originally of degree at least two reduce to zero.
The surviving linear coefficient has equal rows modulo the maximal ideal.
Its row sum is the product of the nonmatching constant row sums because the unique matching row sum has derivative one at zero.
This also explains why the common outside multiplier \(c_*\) is nonzero.

Holding these divided blocks fixed, the end constant after removing \(2^k\) has trace contribution reducing to \(c_*(1+zt^k)\).
The end derivative contributes \(c_*(1+z)L_k(t)\) from the flanking tail, the paired progression positions and the extra position at distance \(k\).
The derivative is a unit since \(z\ne1\) and \(t\) has order \(q>2k\).
Vanishing of the first reduction would give \(q\mid b+2\sigma k\) and hence divisibility of the corresponding excluded offset in (4).
The two leading valuations must coincide because the remainder has valuation at least \(2x_\alpha>x_\alpha\).
Thus \(x_\alpha=k\le R\), and reduction after division by \(2^k\) gives exactly (5) at either end.
The identity \(L_k(t^{-1})=t^{-k}L_k(t)\) also verifies the stated invariance under simultaneous inversion.

### Three rotations and arbitrary powers

Clearing the Laurent powers gives \(G_i\) of degree \(k^2\).
In characteristic two the paired factors become \(1+r^{2li}t^{2l}\) after extracting the monomial.
The coefficients at \(0,2,4\) have indices \(-M,-M+2,-M+4\), distinct modulo every odd prime.
For the inverse, multiplying the geometric series through degree five in \(y\) gives \(1,1,2,3,5,7\) before reduction.
Since \(k\ge15\), the extra factor cannot change the coefficients through degree ten in \(t\).
The inverse indices after the common translation by \(M\) can be taken from \(0,2,10\) for \(p=3\) and \(0,2,6\) for \(p\ge5\), including \(p=5\).
Both triples therefore give invertible Vandermonde matrices.

When \(c=0\) the vector \(G\) lies in the indicated span at each solution, and when \(c+k=0\) the common nonzero right side puts \(G^{-1}\) in its indicated span.
A nonzero constant annihilating functional gives a nonzero condition of degree at most \(3k^2\) after clearing denominators, including when both congruences hold.
In the remaining case the first two columns of (8) are independent over \(F(t)\).
If the coefficient determinant is identically zero, consistency would put \(G\) in the fixed span of \(\chi_0,\chi_{c+k}\), contradicting its first three independent coefficient vectors.
A nonzero augmented minor then bounds the consistent specializations.

For nonzero determinant the Cramer determinants have degree at most \(2k^2+k\).
The extra relation \(V_*=Uz\) would give \(U\ne0\) as a rational function.
For \(v(z)>10-k\), applying an annihilator of \(\chi_0,\chi_c\) to (8) after coordinatewise division by \(G\) would annihilate every coefficient of \(G^{-1}\) through degree ten.
This includes \(z=0\).
Otherwise \(w=1/z\) gives \(\ell=\min(v(w),k)\ge5\).
The vector \(UG\) agrees with \(w\chi_{-c}+t^k\chi_k\) up to an error of order at least \(2\ell\).
Independence of these columns gives order exactly \(\ell\) even at \(v(w)=k\), so \(v(U)=\ell\).
An annihilator of the two columns would therefore kill the coefficients of \(G\) through degree four.
Both contradictions show that clearing the extra relation gives a nonzero polynomial of degree at most \(4k^2+2k\).
Including the determinant zeros proves the uniform \(O(k^2)\) bound.

Suppose \(\mu\le1\) and \(d/h\to\infty\), so \(h\to\infty\).
For \(H=\lceil\log^2(3h)\rceil\), (3) discards \(O(d\log(3h)/H)=o(d)\) large valuations.
Cauchy–Schwarz on the \(O(h^{2/3})\) distinct residues with \(q\le h^{1/3}\) and \(q\nmid b\) discards at most \(O(h^{1/3}\sqrt{d\log(3h)})=o(d)\) roots.
In C147 v6 (1) the norm uses every original embedding, including repeated powered values.
At cutoff one the determinant degree \(K(K^2-1)/6\) and weight at least \(K^2/8\) give
\[
  \sup_{1\le n\le6h}d^{-1}\log R_n\le 4\log K/K+8Kh\mu/d .
\]
First taking the upper limit with fixed \(K\) and then increasing \(K\) gives zero.
The three exceptional exponents and the first fourteen at each end are positive and at most \(6h\) for large \(h\).
By (2) each excluded root costs at least \(1/2\) in one of these norms, so their union costs \(o(d)\) roots.

Now \(h^{1/3}>100(H+2)\) eventually.
For a surviving class with \(m_\xi\ge2\) the weights after the first sum to at least \(m_\xi q/50\).
The full valuation sum bounds the number of roots in all these classes by \(O(d\log(3h)/h^{1/3})\), including the members already excluded.
We retain \(d-o(d)\) roots with simple residues and \(15\le k\le H\).

For any loss at \(n\), the product of the \(e\) conjugates over the real field \(L=\mathbb Q(\beta^n)\) is \(\beta^e\) times a real root of unity.
Thus \(\beta^e\in L\), and the monic polynomial \(X^e-\beta^e\) has exactly the required relative degree.
For any prime \(p\mid e\) all \(p\) rotations are conjugates, and transitivity transports the full set of rotations to every root.
This permits varying composite \(n\).
For \(p=2\) each pair of opposite roots contradicts simplicity of any retained residue.
For odd \(p\) the rotation has order \(p\) after reduction, so at most one member of each orbit has order prime to \(p\).
If \(p>2(H+1)\), at most one exponent per end can be divisible by \(p\), supplying at most \(12h\) simple residues against at least \((1-1/p)d-o(d)\).

For \(p\le2(H+1)\), the intersection of the three inverse images of the retained set has size \(d-o(d)\).
The common order of the \(p\)-th powers divides the three residue orders and is at least \(q/p>10(H+1)\) eventually.
Equation (6) and the differences within each end force the same \((\sigma,k)\) in the triple.
Uniqueness of the odd-order lifts makes \(\alpha/\zeta\) unchanged by each rotation.
The three copies of (5) thus have common leading value \(u\) and give (7) with \(r=\bar\omega^{2\sigma}\) and \(r^c=\bar\omega^b\).
For each end these parameters are fixed and \(\xi\mapsto\xi^{2\sigma}\) is injective.
Summing the uniform bound gives \(O(H^3)=o(d)\) possible simple roots, a contradiction.
This excludes unbounded ratios on the entire loss subfamily and proves (A) with the uniform measure consequence from (1).

### Integral radical and repeated residues

Under degree preservation, both powered lists are simple full orbits and their maximum moduli differ since \(\beta>1\).
They are disjoint, so the square of \(f\) has simple zeros and \(f\) is nonrational.
The even and odd coefficient parts give \(A_{2n}=B^2-XC^2\).
This operation fixes integer inputs modulo two and gains one power of two on differences divisible by \(2^s\) for \(s\ge1\).
It yields \(A_8-A_4\in8\mathbb Z[X]\).
Since \(A_4(0)=1\), the equation \(Y+Y^2=(A_8/A_4-1)/4\) recursively determines integral coefficients with zero constant term, giving the normalized \(f=1+2Y\).

The fourth and eighth powers each permute the distinct residue classes preserving multiplicities.
Hence the two blocks at \(\eta\) have common degree \(m_\eta\) and reduction \((1-\eta X)^{m_\eta}\).
If the least valuation of a block difference coefficient were below three, it would be positive.
After division by that coefficient the reduced product difference is linear in the divided differences.
Reduction modulo the entire power \((1-\eta X)^{m_\eta}\) isolates one divided difference since all other blocks are coprime to this power.
Its degree is at most \(m_\eta\) and its constant term is zero, forcing its reduction to vanish.
Applying this to every block contradicts the minimum.
The congruence modulo eight therefore survives arbitrary multiplicities.

The substitution with \(\theta=\zeta_\eta\) clears the same degree on both sides.
Each difference \(\alpha^n-\theta\) has valuation at least \(\delta_\eta\), so multiplication and geometric inversion give the degree-\(j\) bound \(j\delta_\eta\).
The block congruence raises the bound for the ratio minus one to \(\max(3,j\delta_\eta)\).
The loss in its \(l\)-th binomial term is \(l+\nu(l!)\le2l\).
Since \(\max(3,a)-2\ge a/3\) for \(a\ge0\), the normalized square root has coefficient valuations at least \(j\delta_\eta/3\).
The first omitted degree \(\lceil3s/\delta_\eta\rceil\) thus suffices, even if only the constant term is kept.
Substituting \(X/(1-\theta X)\) preserves the error ideal and gives both degrees at most \(M_\eta\).
The product of the exact roots has constant one and square \(f^2\).
The product approximation has both degrees bounded by \(3s\sum_\eta\delta_\eta^{-1}\le6sS\), because the two inverse Frobenius powers are permutations.
This counts one denominator per distinct residue.

### The same shifted determinants at both places

For numerator and denominator degrees at most \(m\), the equation of coefficients at \(i+j+1>m\) makes every column \(j\ge m\) a combination of the preceding \(m\) columns.
The constant case has zero shifted rank.
The integral operations diagonalizing \(H_N\) preserve the congruence of the approximating matrix over the extension ring.
On indices with \(e_i<s\), division by each diagonal entry leaves an identity matrix modulo the maximal ideal.
Consequently the number of those indices is at most \(6sS\) over the extension field itself.
The integer valuations of the exact matrix, with infinity allowed, give
\[
 \nu(\Delta_N)\ge\sum_{s\ge1}(N-6sS)_+=N^2/(12S)+O(N)
\]
for fixed \(S>0\).

For the nonzero nonrational series \((f-1)/X\) the determinant has BNZ22 index \(N-1\).
I also checked the direct induction from \(\Delta_0=1\).
Failure of a first nonzero moment against the monic \(R\) would give a recurrence.
For the least such \(j\), the mixed entries use moments of index at most \(j-1\), and the last block is zero before a constant nonzero antidiagonal by monicity.
The triangular basis change preserves the determinant, giving \(\Delta_{j+1}\ne0\) and an unbounded nonzero subsequence.

The common disk contains the contracting and neutral endpoints, and each exterior fourth or eighth power has its radial segment.
Inversion makes the exterior on the sphere contractible toward zero, so the normalized square root extends there.
For one slit the Joukowski image interval has length \(2+e^v+e^{-v}\), giving capacity \(\cosh^2(v/2)\).
For the union the Green function differences extend harmonically over infinity.
At each boundary point one single-slit function vanishes and the other disk differences are nonnegative.
The comparison is valid at slit tips and repeated directions since the finite radial slit boundaries are regular.
At infinity this gives the upper bound by the sum of the single-slit logarithmic capacities.
Using \(\log\cosh x\le x^2/2\) costs \((4^2+8^2)/4=20\) times the sum of squared positive logarithms, at most \(20\mu\log6/h\).
This use of the geometry requires no reciprocal pairing for \(Q\).

The contour integral of \(z^jf(1/z)\) divided by \(2\pi i\) extracts \(f_{j+1}\).
Expanding both Vandermonde factors gives \(N!\) copies of the same shifted determinant after relabeling.
At fixed contour the length and supremum contribute \(O(N)\) to the logarithm, and \(\log(N!)=o(N^2)\).
The maximum squared Vandermonde has exponent \(N(N-1)\) in the transfinite diameter normalization.
The normalized exterior map sends the radius-\(a\) circle to a curve of capacity \(a\operatorname{cap}K\).
Letting \(N\) tend to infinity first and then \(a\) decrease to one gives the bound for \(K\).
On the nonzero integer subsequence this yields
\[
  \frac{\log2}{12S}\le\log\operatorname{cap}K\le\frac{20\mu\log6}{h},
\]
which proves (C) with its stated constant.

### Summation and implications

For \(\mu\le1\) the cutoff satisfies \(D\ll1+\log\log(3h)\), and classes with \(\rho_\xi>D\) cost at most \(d/D\le h\).
For \(b=2^eb_0\) with \(b_0\) odd and \(q\mid b\), an initial valuation below \(2^{-e-1}\) is unchanged by the odd power and doubles at each squaring because the incoming valuation is below one.
The resulting valuation below \(1/2\) contradicts (2), also when \(e=0\).
At most \(b_0\) residues therefore cost at most \(2b\) altogether.
Every other summand is at most two.
The small orders cost \(O(h^{2/3})\), and the two positive excluded offsets and the bounded list of end exponents cost \(O(h)\).

For large \(h\) the remaining minima satisfy (4) with \(R=D\), hence equal an index \(15\le k\le D\).
Repeated classes cost \(O(d\log(3h)/h^{1/3})=o(h)\) by the earlier weight argument and (1).
Each surviving simple class contributes \(1/k\) in \(E\), allowing proper divisors of the exponent.
The bound \(N_{\sigma,k}\le6h\) gives (D) on summing to \(\min(h,D)\).
The estimate \(S\le2b+2d\) handles bounded \(h\), including empty sums.

For preserved degrees (C) and (D) give the first bound of (B), and (A) with (1) gives a positive constant on degree loss.
For \(\mu\le1\), (1) bounds \(1+\log^+(d/h)\) by an absolute multiple of \(\log(2+\log\log(3h))\).
Both denominators are bounded away from zero for \(h\ge4\), so \(\mu>1\) is covered as well.
A bound \(E\le Ch\) gives the stated gap with dependence on \(C\).
As \(\mu\to0\), degree loss is eventually impossible, the additive one in the first denominator can be absorbed to give \(\log(d/h)\ge c_0/\mu\), and the \(O(h)\) in (D) can be absorbed against (C).
This gives both conclusions in (E).

### Evidence and limits

I checked the selected decisions of [C1030 v1](../../claims/Yin_C_G1030_v1.md#decision-dyadic-allocation-for-cyclic-products), [C1030 v2](../../claims/Yin_C_G1030_v2.md#decision-assigned-multiplicities-and-tail-restrictions), [C855 v2](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04), [C147 v6](../../claims/Yin_C_G0147_v6.md#decision-harmonic-cyclotomic-bound) and [C858 v4](../../claims/Yin_C_G0858_v4.md#decision-integral-dyadic-orders) at the uses below.
The mathematical body of C1030 v2 before its assessment history with one final LF matches the digest recorded in R3342 and R3343.
The corresponding C858 v4 digest begins `6C6DFF95`, while R1497 records `E54C14F3`.
I used R1497 only to check this distinction and examined the construction and rank argument directly.
The candidate establishes its repeated-residue estimates and comparison over the splitting field independently of the squarefree specialization in C858 v4.

I checked the cited passages in the local Dim19 v1 and BNZ22 v3 originals and used the cited audit records for the other source interfaces.
I accept the classical capacity identities, the centered Jensen formula, residue surjectivity and the nonreciprocal lower bound at the scopes recorded below.
The external proofs and the ancestors of Tag 09ED received no new full audit.
I checked the determinant expansions, extra dyadic congruence and local adaptations in the proof itself.
The finding makes no claim of formal verification or priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1030_v3.md#origin) | I checked the constant tail specialization and the limited role of the middle primitive orders. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1030_v3.md#statement) | I checked the factor, measure, valuation, counting conventions and all quantifiers of (A)–(E). |
| [Finding](#finding) | [Signed word and inputs](../../claims/Yin_C_G1030_v3.md#inputs) | I checked the order, signs, annulus, original degree, edge expansion and truncated weights. |
| [Finding](#finding) | [Valuation sum](../../claims/Yin_C_G1030_v3.md#budget) | I checked both lower counts against the discriminant bound, including ramification. |
| [Finding](#finding) | [Endpoint terms](../../claims/Yin_C_G1030_v3.md#ends) | I checked (4)–(6) at both ends, including all other matching blocks and the nonzero reductions. |
| [Finding](#finding) | [Three rotations](../../claims/Yin_C_G1030_v3.md#rotations) | I checked the small primes, exceptional characters, singular systems and uniform degree bound in (7)–(8). |
| [Finding](#finding) | [Power degrees](../../claims/Yin_C_G1030_v3.md#powers) | I checked the discarded counts, real relative product, prime rotations and uniform contradiction proving (A). |
| [Finding](#finding) | [Integral radical](../../claims/Yin_C_G1030_v3.md#radical) | I checked orbit disjointness, reversal, precision modulo eight and the integral branch. |
| [Finding](#finding) | [Residue blocks](../../claims/Yin_C_G1030_v3.md#blocks) | I checked the congruence at repeated residues, coefficient losses and the degree sum in (9). |
| [Finding](#finding) | [Shifted determinants](../../claims/Yin_C_G1030_v3.md#hankel) | I checked the shifted recurrence, extension field comparison, (10) and the nonzero subsequence. |
| [Finding](#finding) | [Complex estimate](../../claims/Yin_C_G1030_v3.md#complex) | I checked the branch domain, the slit comparison, (11), the contour limit and the constant in (C). |
| [Finding](#finding) | [Distinct residues](../../claims/Yin_C_G1030_v3.md#harmonic) | I checked the even tail, discarded classes, cutoff, harmonic sum and bounded cases of (D). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1030_v3.md#limits) | I checked (B), (E), the conditional gap, inversion symmetry and the remaining scope. |
| [Finding](#finding) | [C1030 v1 family](../../claims/Yin_C_G1030_v1.md#statement) | The initial length equals \(h\) and the tail entries may coincide. |
| [Finding](#finding) | [C1030 v1 words](../../claims/Yin_C_G1030_v1.md#words) | I checked (9) with the cyclic adjacency sign and both constant words. |
| [Finding](#finding) | [C1030 v1 collapse](../../claims/Yin_C_G1030_v1.md#evaluation) | I checked the three-matrix identity in the derivation of (11) and the additional cyclic step. |
| [Finding](#finding) | [C1030 v2 statement](../../claims/Yin_C_G1030_v2.md#statement) | I checked (C) for one tail value and the middle primitive scope of (F). |
| [Finding](#finding) | [C1030 v2 roots](../../claims/Yin_C_G1030_v2.md#roots) | I checked both sides of the annulus and (2) at the original degree. |
| [Finding](#finding) | [C1030 v2 weights](../../claims/Yin_C_G1030_v2.md#weights) | I checked (3)–(4) with one odd progression and the actual tail multiplicity. |
| [Finding](#finding) | [C1030 v2 truncation](../../claims/Yin_C_G1030_v2.md#truncation) | I checked (5) at the smallest and largest assigned weights, including ties and zero. |
| [Finding](#finding) | [C1030 v2 primitive residues](../../claims/Yin_C_G1030_v2.md#powers) | I checked the discriminant inequality (6) and the degree threshold used in (F). |
| [Finding](#finding) | [C1030 v2 total](../../claims/Yin_C_G1030_v2.md#total) | I checked the resultant and weight bounds in (8)–(9). |
| [Finding](#finding) | [C1030 v2 differences](../../claims/Yin_C_G1030_v2.md#scale) | I checked the multiplicity of each difference and the height cost in (10)–(12). |
| [Finding](#finding) | [C1030 v2 ranges](../../claims/Yin_C_G1030_v2.md#sum) | I checked the summable tail and number of dyadic ranges entering (C). |
| [Finding](#finding) | [C1030 v2 tail](../../claims/Yin_C_G1030_v2.md#alphabet) | I checked (13)–(14), the valuation threshold and absorption for the constant tail. |
| [Finding](#finding) | [C855 v2 Part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the universal raw square norm for nontorsion units including power loss. |
| [Finding](#finding) | [C855 v2 normalization](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17) with all original embeddings. |
| [Finding](#finding) | [C855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked (SC1)–(SC7) for the adapted endpoints and the unit proof through (SC20). |
| [Finding](#finding) | [C855 v2 sources](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked the recorded Dim19 conventions and the accepted scope of the nonreciprocal input. |
| [Finding](#finding) | [C147 v6 norms](../../claims/Yin_C_G0147_v6.md#harmonic) | I checked (1) at cutoff one for every positive exponent through \(6h\). |
| [Finding](#finding) | [C858 v4 construction](../../claims/Yin_C_G0858_v4.md#construction) | I checked (2) at root order two and levels two and three. |
| [Finding](#finding) | [C858 v4 rank argument](../../claims/Yin_C_G0858_v4.md#rank-proof) | I checked the shifted recurrence and Smith comparison used as a model for the new proof. |
| [Finding](#finding) | [R1255](Yin_R_G1255_v1.md#finding) | I checked the original embedding count and the determinant weights in its C147 v6 finding. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | I compared its recorded C858 v4 digest with the present mathematical text. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked its coverage of C855 v2 for the unit descent, reciprocal estimate and capacity identities. |
| [Finding](#finding) | [R3342](Yin_R_G3342_v1.md#finding) | I checked its coverage of C1030 v2 for truncated multiplicities and absorption. |
| [Finding](#finding) | [R3343](Yin_R_G3343_v1.md#finding) | I checked its coverage of C1030 v2 for the degree bound and the original norm convention. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used §1 of v1 for the Haar probability and natural logarithm. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient and every multiplicity. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the scope of Part I §1.2 (1.2) for center and boundary zeros. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked §9 (33) at degree \(3d\) and logarithmic measure \(2\mu\). |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I used §5.1 (15) at the nonreciprocal algebraic integer endpoint of C855 v2. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09ED for a finite Galois field above two with separable residue extension. |
| [Finding](#finding) | [BR10 U002](../literature/BR10/Yin_U002.md#formal-hankel-rank) | I checked Chapter 2 §1 for the one-letter formal matrix over a field. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#torsion-and-invariants) | I checked the invariant factor convention after IV.6.12 on page 225. |
| [Finding](#finding) | [For19 attribution](../literature/For19/readme.md#edition) | I checked the edition note for (1.7) and verified the parametrized determinant expansion directly. |
| [Finding](#finding) | [Dim19 v1 arithmetic](../../literature/pdf/Dim19.pdf#page=3) | I checked Lemma 2.1 and Proposition 2.2 on pages 3–4 for the congruence and integrality mechanism. |
| [Finding](#finding) | [Dim19 v1 geometry](../../literature/pdf/Dim19.pdf#page=12) | I checked §§3–4 on pages 12–15 for capacity, transfinite diameter and the shifted determinant convention. |
| [Finding](#finding) | [BNZ22 v3 criterion](../../literature/pdf/BNZ22.pdf#page=6) | I checked §2.2 on pages 4–6 for Corollary 2.3 over a field with the index shift by one. |
