---
author: Yin
---

# Independent review of the lower bound for integer squares over a positive Laurent polynomial

<a id="finding"></a>
## Domination on the circle with no span restriction

At 2026-12-28T11:22 UTC I found the full argument of [G0962 v2](../../claims/Yin_C_G0962_v2.md#statement) valid, including the sparse assertions, the growth of the total logarithmic Mahler measure and the multiplier consequence.
The inspected file before assessment had SHA-256 `3E6C6E6D7E0A22569320AB0B6FA77D50C4A04C15B3088D0CA6D610CDD3A85A94`.
For every sufficiently large integer \(r\), one can take a sufficiently large power of two \(n\) depending on \(r\) so that (1) holds with \(c=1/240\) for every nonzero integral Laurent polynomial, including multiples of \(P_0\) and polynomials of arbitrary span.
The construction leaves open the regime \(m(P_0)\to0\).
This finding concerns an intermediate result and makes no Task completion or adoption decision.

I was the isolated reviewing agent for Yin and had no role in developing or repairing the proof.
I first read the fixed candidate and the relevant mathematical passages of its direct Claim inputs without assessment histories, prior findings, drafts, strategy discussions or author defenses.
I reported my initial judgment before consulting the input assessments, corresponding review passages and source evidence.
I checked the arguments below directly, using the earlier inspections for comparison and for the stated attribution.

### Uniform sparse bounds

In a group with just one nonzero entry of a difference vector, cancellation is impossible.
In a group with two nonzero entries they must be opposite, and then cancellation occurs exactly when the second index is one of two partners among \(N-1\).
Two such groups already cost \(O(N^{-2})\) by independence, so it remains to bound the probability in a single group with at least three nonzero entries.
Three entries must occupy one triple.
For four to six entries, a second exposure at a nonzero entry is always possible, and for seven to \(C\log N\) a third is possible.
The unexposed partition stays uniform, so requiring another nonzero partner at each step costs \(O(N^{-2})\) and \(O((\log N/N)^3)\), respectively.
For larger support \(l\), the first \(\lfloor l/12\rfloor\) exposures remove at most \(l/4\) entries, leaving an available majority sign and at least \(3N/4\) positions before each step.
At most \(N/2\) positions have opposite sign, so avoiding it twice has conditional probability at least \(1/16\) for large \(N\).
An absolute \(C>24/\log(16/15)\) suffices for the claimed tail.
These bounds are independent of the number of groups and give an isolated character by the union bound when \(s\le\sqrt N\).

For the derivative assertion, interpolation on each three-point line puts its direction matrix in a space of dimension at most \(s\).
Each unordered pair has a distinct off-diagonal position, proving the edge bound.
Peeling vertices of degree at most \(\sqrt{2s}\) and coloring the outgoing edges injectively at each vertex gives forests, since the first vertex removed from a cycle has two outgoing edges there.
Successive leaf coordinates certify linear independence in a forest.
In a basis extending those directions, the conditional law on a coordinate fiber is uniform.
Its entropy in bits is at least one on a nonsingleton fiber.
Conditioning on fewer coordinates and summing in order bounds the mean incidence count per forest by \(\log_2 s\), including \(s=1\).
Thus some \(x\) has at most \(\lceil\sqrt{2s}\rceil\log_2 s\) relevant directions with three or more points through it.
All differences along any one such direction share a collision event.

For the remaining two-point lines the sum of the numbers of outgoing pairs in a peeling order is \(O(s^{3/2})\).
Each colliding triangle requires a particular triple, with probability \(1/\binom{N-1}{2}\).
The three error terms at \(s\le N^{6/5}\) are \(O(N^{-4/5})\), \(O(N^{-2/5}\log N)\) and \(O(N^{-1/5})\).
On a successful partition every colliding edge lies inside a triple, so the absence of triangles excludes every cycle.
Subtracting \(x\) times the value equation from the derivative equations gives a linear dependence among distinct scaled forest directions.
Independence forces all other coefficients to vanish, and the value equation then forces the coefficient of \(x\) to vanish as well.
The phases from any ordering are nonzero and extra variables can be fixed to preserve a nonzero coefficient.

### Quadratic form and forced factors

The shift identities in G0345 v918 give \(C=(I+K)^2\) and \(C^{-1}=(I-K)^2\) since \(K^2=I-J\) and \(J^2=I\).
The inverse has first row \((2,-1,0,1,-1,1,0,-1)\), so its integral minimum is two by positivity, evenness and a coordinate vector.
In the tensor estimate, lifting after projection along a shortest vector of length \(\lambda\) leaves a component of length at most \(\lambda/2\) along it.
This gives projected minimum at least \(\sqrt3\,\lambda/2\) and the two Gram determinant bounds in G0904 v296.
The arithmetic mean bound on the Gram product gives \(j(3/4)^{j-1}\), which is one at rank one and at least \(2187/2048\) at ranks two through eight.
Splitting off one eight-dimensional factor always stays in this range, and scaling back multiplies the squared minima.
In the Eisenstein integer decomposition at least two of \(a,b,a-b\) are nonzero, proving (3).

For \(r\ge2\) the four selected words are distinct.
The mixed pairings with either constant word sum to \(2+2^{r-1}\), and \(h^\top Hh=2^{r+1}+2\).
Replacing one basis vector by its sum with another is unimodular, so the remaining column scalings give integral \(2R^{-1}\).
Distinct characters in \(F\) give (6) by orthogonality.
Thus (7) would bound both the integral coefficient energy and support by \(O(N32^r)=O(N^{21/20})\).

At a prescribed zero, differentiation along paths in the full torus gives (9), including directions transverse to the substituted torus.
Two phases in a triple have nonreal ratio, giving real surjectivity in each group and hence after \(R\).
The kernel condition gives a well-defined real-linear map \(L\) on the image.
The combinations \((L(z)\mp iL(iz))/2\) each satisfy the same norm bound, and the real symmetric form is invariant under conjugation.
Duality therefore gives both bounds in (10).
Differentiating a conjugate phase introduces the minus sign in \(D_a\).
The two sums against opposite powers of \(\omega\) isolate the components with divisor three, and solving by \(R^{-\top}\) costs at most another factor two.
Orthogonality over all free phases would charge at least \(2^r/36=2B\) for any nonzero vector coefficient in either component.
Thus the full differential vanishes at every prescribed zero.

The second sparse assertion first gives divisibility by each \(1+w_\ell\).
Since these are distinct nonassociate primes in the integral Laurent ring, their product divides \(A\), giving \(A=UA_1\).
For each fixed grouped exponent in \(A_1\), multiplication by \(U\) preserves a nonzero coefficient polynomial.
Each occupied line in a \(w_\ell\) direction in its product has at least two terms, and projecting away one coordinate is injective on lines in each other coordinate direction.
Thus each grouped exponent costs at least \(2^k\) terms of \(A\), leaving fewer than \(N^{1/2}\) grouped exponents in \(A_1\).
The transverse derivative at \(w_\ell=-1\) gives the stated vanishing after canceling the remaining factors as a polynomial identity in free variables.
The first sparse assertion now gives \(U\mid A_1\).
Two distinct exponents cannot satisfy both value and first derivative cancellation at a nonzero root with both coefficients nonzero.
The resulting lower bound \(3^k>N^{6/5}\) contradicts (8).

### Transfer, arithmetic and measure

With \(r\) fixed, each fixed nonzero frequency gives a nonzero polynomial in \(n\), so any finite list eventually avoids zero.
This gives the exact mean and a uniform bound on the number and absolute values of the integral coefficients.
Along a subsequence they are fixed, and countably many equality tests admit simultaneous eventual decisions by diagonal extraction.
Uniqueness of each eventual difference vector and additivity give the classes, with distinct vectors in each class by distinctness of the original exponents.
For any one test polynomial only finitely many decisions enter.
Cross-class terms vanish after integration, and within each class the remaining terms have exactly the Haar integrals of the products with \(\lvert Q_E\rvert^2\).
Normalized powers of the proposed test function concentrate at its unique maximizer since the maximum outside any neighborhood is strictly below its values on some smaller neighborhood of positive measure.
Continuity then gives pointwise domination of each nonzero \(Q_E\), contradicting the torus result.
No simultaneous cutoff over all tests or bound on the exponent differences is needed.

Only \(p,q\) occur at the extreme exponents of \(F\), and their pairing is one.
Symmetry gives reciprocity.
Modulo two the surviving cross terms give \(U(z^{-1})U(z)(z^b+z^{-b})\).
After the shift by \(g\), the power-of-two exponents give \((1+z)^{2g}\) in characteristic two.
At one the mixed term in the norm of \(Nh+2v\) is divisible by four, leaving residue two.
The monic translate is Eisenstein at two.
At a circle zero the angular derivative vanishes by nonnegativity, giving a repeated root of \(P_0\) since \(iz\ne0\) there.
Separability excludes it.

On the circle \(\log|P_0|=\log P\), so Jensen's inequality gives (11).
Since \(104/240<1\), eventually \(\log B>m(P_0)/240\), giving the strict maximum bound.
For the lower bound an untouched coordinate gives \(G\ge4|S_i|^2/2^r\) by duality.
For each fixed \(r\) the shortest relation tends to infinity by finite avoidance in every bounded integer box, including along powers of two.
The specialized sum is nonzero and the logarithmic specialization theorem allows zeros.
Integrability permits taking the last circle mean first, giving \(\log^+|W|\).
The fourth moment counts the two matchings with the \(J\) diagonal repetitions removed.
The event \(|W|^2\ge J/2\) contributes at least \(J/2\) to the second moment and so has probability at least \(J^2/(4(2J^2-J))\ge1/8\).
Taking the specialization error at most one for each \(r\) gives the lower bound \((100/8-1)r\log 2-O(1)\).

### Multipliers and comparison

For \(L\) large enough, the pair \(z^LT,z^L\) consists of nonzero integer polynomials and has normalized joint height \(h(T)\).
The length bound in G0147 v203 uses the real coefficient lists of the two quotients by the common analytic denominator of value \(e^{h(T)}\) at zero.
Their energy is at most two and the first nonzero integer coefficient after clearing the denominator gives separation \(e^{-h(T)}\).
Each failed shift test adds disjoint mass greater than \(\epsilon\), yielding \(\log |S|\ll\epsilon^{-2}\log(2/\epsilon)\).
For \(q=e^{-h(T)}/4\) the second and fourth digit moments give rounded second moments bounded by \(4(M/q)^2v\) and \(48(M/q)^4v^2\).
The Gaussian entropy estimates thus charge at most \(2C_2(M/q)^4\sqrt\epsilon\,|S|\) off the exceptional set.
Taking \(M=\lceil\exp(C_3(1+h(T)))\rceil\) with \(C_3\) sufficiently large and \(\epsilon\) a small constant times \((q/M)^8\) gives the strict entropy deficit on the full finite rounded output.
The collision error is at most \(q\), forcing exact equality of quotients with lengths at most \(2M|S|\), as required.

The polynomial identity \(TV_0=U_0\) gives \(|AV_0|^2\le |U_0||V_0|P\) even at zeros of \(V_0\), and \(AV_0\) is nonzero.
For a vector row one may take any nonzero component.
Consequently \(m(P_0)/240<2\exp(C(1+h(T)))\), proving the asserted asymptotic lower bound on \(h(T)\).
The pole estimate is motivational only.
For the irreducible reciprocal inputs, if \(P_0\nmid A\), multiplication by a suitable monomial makes \(A(z)A(z^{-1})/P(z)\) regular at zero with integral Taylor coefficients and preserves all interior poles.
The boundary bound then controls its positive logarithm, explaining the comparison.

### Source checks and limits

I checked the retained pages of Madiman and Tetali, arXiv:0901.0044v2, Lemma IV and (6) on p. 4 with the entropy interpretation on p. 5, and Conrad's monic Theorem 4.1 on pp. 3–4.
I also checked Deninger, arXiv:0905.0604v1, pp. 1 and 12, and Issa and Lalín, pp. 759–760, Theorems 1.1 and 1.2(i).
I accept Haar logarithmic integrability, Jensen's formula and the specialization theorem at statement and applicability depth, without a new audit of their original proofs.
The logarithmic formulation agrees with taking the logarithm in Deninger's Theorem 14 because the limiting measure is positive.
For the Newman–Taussky row I used the published-page evidence in G0345 v918 and [R1585](Yin_R_G1585_v1.md#finding).
I found no missing substantive source input.
I did not recheck the full pole theorem, unrelated results in the cited Claims or the strategy and Task history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0962_v2.md#statement) | Entire claim, absolute exponent, sequence, all nonzero Laurent polynomials and small-measure limitation. |
| [Finding](#finding) | [Sparse assertions](../../claims/Yin_C_G0962_v2.md#sparse) | Both bounds, arbitrary finite group count and free parameters. |
| [Finding](#finding) | [Collisions](../../claims/Yin_C_G0962_v2.md#collision) | Every support range, uniform constants, independent groups and isolated character. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G0962_v2.md#directions) | Interpolation, forests, conditional entropy and selection of the base point. |
| [Finding](#finding) | [Triangles](../../claims/Yin_C_G0962_v2.md#triangle) | Three error bounds, forest independence and derivative cancellation. |
| [Finding](#finding) | [Form](../../claims/Yin_C_G0962_v2.md#form) | Tensor minimum, Eisenstein integers, pairings and inverse denominators. |
| [Finding](#finding) | [Symbol](../../claims/Yin_C_G0962_v2.md#symbol) | Construction, constant coefficient and support threshold in (5)–(8). |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0962_v2.md#derivative) | Full real differential, complex components, Fourier coefficients and strict energy gap. |
| [Finding](#finding) | [Two factors](../../claims/Yin_C_G0962_v2.md#twice) | Both uses of sparsity, grouped supports, transverse derivative and product counts. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0962_v2.md#transfer) | All sufficiently large specializations, subsequences, class sums, finite tests and concentration. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0962_v2.md#irreducibility) | Endpoints, reciprocity, two congruences, irreducibility and strict positivity. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0962_v2.md#measure) | Total measure, both growth bounds, specialization order, moments and strict exponent. |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G0962_v2.md#multiplier) | Laurent pairs, normalized height, integer lengths and logarithmic lower bound. |
| [Finding](#finding) | [Pole comparison](../../claims/Yin_C_G0147_v288.md#poles) | Motivating disk-pole estimate (5) and relevance of nondivisibility only. |
| [Finding](#finding) | [Entropy](../literature/MT10/readme.md#edition) | Ordered chain rule for a finite joint distribution, in bits. |
| [Finding](#finding) | [Circulant](../../claims/Yin_C_G0345_v918.md#matrix) | Row attribution, positivity, inverse and diagonal entries. |
| [Finding](#finding) | [Circulant attribution](Yin_R_G1585_v1.md#finding) | Prior inspection of the Newman–Taussky row on p. 71 only. |
| [Finding](#finding) | [Tensor estimate](../../claims/Yin_C_G0904_v296.md#lattice) | Integral rank, projection minimum, Gram determinants and (9) through rank eight. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0147_v171.md#product) | Coordinate fiber induction only. |
| [Finding](#finding) | [Character integrals](../../claims/Yin_C_G0147_v7.md#resultants) | Eventual vanishing of fixed nonconstant characters, extended to the specified powers. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion at two. |
| [Finding](#finding) | [Circle formula](../literature/Den09/Yin_U001.md#mahler-measure) | Haar logarithmic integral, integrability and one-variable Jensen formula including circle roots. |
| [Finding](#finding) | [Boyd–Lawton](../literature/IL13/readme.md#specialization) | Positive integer vectors, shortest relation and logarithmic convergence with zeros. |
| [Finding](#finding) | [Lawton formulation](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14, multiplicative measure and sup norm of relations. |
| [Finding](#finding) | [Short quotient](../../claims/Yin_C_G0147_v203.md#estimate) | First length assertion for arbitrary nonzero integer pairs on normalized arclength. |
| [Finding](#finding) | [Shift sets](../../claims/Yin_C_G0147_v203.md#shifts) | Box growth, disjoint mass and cardinalities in (2). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Rounded entropy bounds, separation and quotient lengths. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Common majorant, coefficient energy and first surviving integer coefficient. |
| [Finding](#finding) | [Digit moments](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison and moment estimates used by v203. |
