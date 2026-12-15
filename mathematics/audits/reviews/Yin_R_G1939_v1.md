---
author: Yin
---

# Independent review of the finite quadratic minima and Mahler gap in C934 v7

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T18:16 UTC I found the full [C934 v7 argument](../../claims/Yin_C_G0934_v7.md#statement) mathematically supported at the stated integral scope.
This includes the absolute presentation bounds, the reduced denominator gap, the moment consequence and both determinant tests.
The bound using \(J\) after (5) retains the hypothesis \(\int\log(1+V)\le J\), and the power-basis transfer (14) concerns \(P\in\mathbb Z[t]\) as in G0001.
I found a more general source attribution for the normalization, recorded below.
No uniform realization for unrestricted polynomials follows.

Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or author defense.
I received the fixed input, Task scope and requested checks and verified SHA-256 `F93E186B2A0A74CE1778704623A56F2C3A74A502C6A5B2DBA0F7CFD8A6A25261` before inspection.
This finding covers those 28,018 working-file bytes before any decision append.
I read the applicable rules, selected contracts and allocation, then the candidate, mathematical arguments and source evidence.
The candidate itself identifies earlier selections and a review of the bounded character input.
I formed first findings before consulting prior project verdicts, then checked the relevant decisions, findings, bindings and further source passages.
There was no `mathematics/erratum.md` or relevant pending objection in maintenance.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Finite minima and real arrays

With \(Q\) the truncated lower triangular convolution matrix, the form in (1) has matrix \(I+Q^*Q\).
Its principal block on the free coordinates is positive definite, so the unique minimizer depends continuously on the entries.
At \(N=0\) the only choice gives \(E_0^2=1+|q_0|^2\).
The constant term contributes at least one, and restriction to a shorter prefix drops nonnegative terms.
Extending the functions by dummy coordinates preserves their integrals.
Conversely the prefix of \(D\) with \(D(0,X)=1\) gives the prefix of \(P\) as product, and each evaluated coefficient list has Euclidean norm at most the corresponding polynomial length.

Conjugation of the torus point conjugates the minimizer by uniqueness.
The finite product of the kernels in the proof has mass one, is even and has mass tending to zero off any neighborhood of the identity by the geometric sum estimate in each coordinate.
The dimension is fixed for this approximation at each \(N\).
The convolution preserves the mean and gives the prescribed uniform error, also with the constant choice on the point torus.
Reality and inversion symmetry give \(p_{-k}=p_k\in\mathbb R\).
The order restricts consistently to the exponent lattice of each finite set of coordinates.
Every nonconstant term in the exponential expansion in (7) has positive frequency, since the positive cone is closed under addition.
Absolute convergence permits taking Fourier coefficients and gives \(\widehat W(0)=e^{-H_N}\) and \(|W|=e^p\).

Both weighted lists have real Fourier coefficients by conjugate reflection.
Only the slice of \(b\) at power zero needs the frequency restriction within that slice, and there the multiplier is \(W\).
Orthogonal projection onto any finite set of characters bounds the combined squared sum by
\(\int e^{2(p-f)}\le\sqrt 2\).
The group \(\Gamma\) is countable because the supports of its exponent vectors are finite.
Zero extension and diagonal extraction give a common subsequence with \(N\to\infty\), preserving the zero conditions, the lower bound on \(b_0\) and every finite energy bound.
At power \(n\), only \(q_0,\ldots,q_n\) and finitely many of their monomials enter any one product coefficient.
Thus the identities hold eventually at each index and pass to (6), without convergence in norm or multiplication of two limiting arrays.

For \(FU+V\ne0\) the first occupied power has finite nonempty Laurent support and hence a least exponent \(\gamma\).
In the product with \(b\), each strictly positive index of \(b\) would require an index strictly below \(\gamma\) to contribute there.
Finite convolution permits the reassociation in the proof.
The only contribution is \(b_0\) times a nonzero integer, giving the required separation without a well-order on the array supports.
This uses every coefficient direction.

### Translates, entropy and the size bounds

Taking the image of the integer box preserves the cover by \(2^l\) translates even when many points coincide.
The \(J_1\) growth ratios telescope, and \((3/2)^{J_1}>2^{D_1}\) forces the required ratio.
A failed test adds mass greater than \(\epsilon\) disjoint from all earlier sets because \(S+B_k\subset T\).
In the enlarged box the new set uses coefficient one on the new generator and old coefficients of modulus at most \(jk\).
The argument includes the initial singleton and stops within \(D_1\) additions.
Consequently \(\log\#S\le D_1(\log(4J_1+1)+D_1\log(2J_1+1))\), as required in (8).
Translating both sets by the same amount in the first coordinate reindexes the exceptional-set inequality and puts both input polynomials in \(R[z]\).

Let \(Y\) be the nearest integer to \(Z/q\) for the unscaled digit sum \(Z\), and put \(R_*=M/q\).
Centering and independence give \(\mathbb E Z^2\le M^2v\) and \(\mathbb E Z^4\le3M^4v^2\).
On \(Y\ne0\) one has \(|Z|\ge q/2\) and \(|Y|\le2|Z|/q\), including ties.
Thus \(\mathbb E Y^2\le\min(4R_*^2v,48R_*^4v^2)\).
By concavity of the logarithm, comparison with probabilities proportional to \(e^{-t j^2}\) bounds the entropy above by \(t\mathbb E Y^2+\log\sum_j e^{-t j^2}\).
At \(t=R_*^{-2}\) the sum is at most \(1+\sqrt\pi R_*\).
For \(0<v\le2\) take \(t=\log(1+v^{-2})\), so the sum is at most \(1+2v^2\) and \(\sqrt v\,t\) is bounded.
This gives (9) with absolute constants, with zero entropy at \(v=0\).

Each output uses distinct shifts within each list, so \(v_x\le2\) and \(\sum_x v_x\le2\#S\).
Each finite combination of translated arrays is square summable, with finitely many coordinates reaching \(q/2\) in magnitude.
The union over the finite input space is finite.
Comparison with the product of the marginals gives subadditivity even for dependent outputs.
Off \(T\), the bound \(v_x^{3/2}\le\sqrt\epsilon\,v_x\) makes the total cost at most \(\#S\) for the stated choice of \(c_1\).
The uniform input entropy per shift, \(2\log(2M+1)\), exceeds the output bound per shift by at least \(\tfrac12\log M-\tfrac32 H-O(1)>0\) for sufficiently large absolute \(C_3\).
A collision therefore gives coefficient differences of magnitude at most \(q<e^{-H}\), forcing the exact relation.
Neither difference can vanish alone since \(F\ne0\) and \(R[[z]]\) is a domain.
The signs in \(A=-V'\), \(B=U'\) give \(BF=A\).
As \(\log(1/\epsilon)=O(1+H)\), (8) gives \(\log(2M\#S)\le\exp(O(1+H))\), while \(\log(2M)=O(1+H)\).
One absolute constant covers both bounds, without controlling exponents or assuming shortness after cancellation.

### Reduction and specialization

The initial power of \(z\) in \(B\) also divides \(A=BF\).
After removing it, series division in the smaller fraction field determines every \(q_n\).
Clearing a denominator from that field cannot annihilate a nonzero coefficient at any nonzero exponent vector in the other variables.
Hence the finite Laurent ring \(R_0\) suffices.
Gauss's lemma and inversion of the variables give unique factorization there and in \(R_0[z]\).
A prime of the latter stays prime after adjoining any further Laurent variables, by the quotient domain test.
After cancellation in the series domain, a prime of \(R_0\) dividing every coefficient of \(D\) would divide all of \(P=DF\).
This gives primitivity of \(D\), even if \(P\) has content.

Coprimality survives over the fraction field, so the cleared Bézout identity in \(z\) gives \(D(UF+V)=c\ne0\) in \(R_0[[z]]\).
For each prime of \(c\), the image of \(D\) is nonzero over the quotient domain and cannot annihilate a nonzero series.
Division of the second factor by that prime is therefore integral and can be repeated until a unit remains on the right.
This proves \(1/D\in R_0[[z]]\).
The unit \(D(0,X)\) has width zero in every Laurent variable and scalar coefficient \(\pm1\), so the joint normalization preserves integrality and coprimality.

For a fixed pair the vector in (10) eventually avoids every bounded set of nonzero relations by finiteness and the distinct powers of \(k\).
This preserves all fixed nonzero factors, and the \(z\)-weight dominates all negative Laurent exponents in \(D-1\).
Thus \(D_k(0)=1\) for large \(k\).
Lawton's multiplicative limit passes to logarithms since \(M(D)>0\).
For \(r=0\) powering preserves the circle mean and cannot create common zeros.
In all cases the integral in (11) is the corresponding mean for \(A_k,B_k\) minus \(m((C_0)_k)\).
The latter is nonnegative by the integer root formula after a monomial shift.
The boundary bound follows from the lengths before reduction, including common circle zeros since the logarithms are integrable.

For \(r\ge1\) any common geometric hypersurface on the torus would yield a rational common factor by multiplying distinct conjugate equations with their monomial shifts and leading scalars fixed.
The quotients are invariant as well, contradicting coprimality after localization.
There are finitely many components of dimension at most \(r-1\) in ambient dimension \(r+1\).
A common nonzero nontorsion root \(\alpha\) of the specialized pair is algebraic and gives exactly the point of powers in BMZ07, Theorem 4.1, with trivial twists.
The bounded character taking value one there gives \(\alpha^{b\cdot u}=1\), hence \(b\cdot u=0\) for the vector \(u\) in (10).
If the intersection is nonempty, the maximum of the component bounds excludes every such root eventually.
This threshold can depend on the pair.
Only common torsion roots remain possible, all on the boundary.

After clearing negative powers of \(P_k\), division by \(D_k\) gives an integral Taylor germ.
There is no cancellation at any disk zero of \(D_k\), even with multiplicity.
By Jensen the pole term at radius \(\rho\) equals the circle mean of \(\log|D_k(\rho t)|\), and the full pole sum is \(m(D_k)\).
Adding the positive logarithm in the characteristic gives exactly the mean of the logarithm of the maximum in the proof.
For \(N_k=t^lP_k\), integration in \(Y\) of \(\log|N_k(\rho t)+Y D_k(\rho t)|\) gives the logarithm of the same maximum almost everywhere.
The two-variable polynomial is nonzero for every \(0<\rho\le1\), and its log modulus is integrable by the leading-coefficient induction in v1, valid over complex coefficients.
After exchanging integrals, at most one \(Y\) makes the polynomial in \(t\) identically zero.
For all others each root contributes \(\log\max(\rho,|\beta|)\) in the radial formula, including a root at zero.
Monotonicity up to the boundary follows, and the monomial used for clearing has boundary modulus one.

Thus C147 v201 (2) applies with the same \(\log L(H)\) for every sufficiently late specialization, with radii avoiding the finite set of pole moduli.
I checked the underlying real radial pair, separation, finite shift and rounding argument, primitive normalization and removal of common nontorsion factors.
In that descent bounded length gives finitely many starting pairs, each primitive character quotient preserves both original specializations and lowers the rank, and the branching is finite.
At a terminal pair the extra Laurent factor of the reduced denominator is a scalar times a monomial and a cyclotomic product, counting the common multiplicities.
The scalar is integral by the lowest coefficient since the reduced denominator has constant one.
This uses the intermediate residual pair of v154 even for a nonmonic denominator with torsion roots.
The fixed-support gap of DS17 applies to the whole completed denominator, with no change in measure.
It gives a gap depending only on the characteristic bound.
The closed set \(\{0\}\cup[\delta(H),\infty)\) contains the tail and hence the limit in (11), including the constant-denominator case.

### Complex moments

At a point satisfying (4) with finite \(G(x),V(x)\), the bound \(e^{G(x)}\) on the radii and finite variation justify geometric expansion near zero.
On any disk of radius \(0<R<1\), choose \(1<s<1/R\).
Only finitely many exterior moduli exceed \(s\), and the remaining kernels are bounded by \(1/(1-Rs)\).
The disk integral is holomorphic there.
Each exterior node gives a pole at \(1/\alpha_j\) with residue \(-w_j/\alpha_j\ne0\), so positive integrated expansion rules out the zero series.
A zero fibre or an empty list causes no problem in the estimates.

At an admissible radius the interior scaled nodes and the reciprocals of the exterior scaled nodes stay strictly inside the circle by the same cutoff.
Reflection replaces each exterior kernel by one minus the reciprocal-node kernel at the conjugate angle.
The constant costs at most \(\sqrt V\) in the half-power mean.
Splitting the two measures gives at most eight positive pieces of mass at most \(V\).
For each nonzero piece of mass \(b\), the transform has positive real part, so the mean of its absolute square root is at most \(\sqrt{2b}\) by the principal square root and the mean value property.
Logarithmic concavity and the pole cost at most \(G\) give (12), also at \(V=0\).
The bound by \(G+\log(1+V)+2\log(2+8\sqrt2)\) follows from \(1,\sqrt V\le\sqrt{1+V}\).
This use of v201 requires no pointwise arithmetic hypothesis.

Only finitely many poles are enclosed and countably many radii excluded.
The Blaschke zeros cancel all enclosed poles.
The real Poisson extension tends uniformly to the continuous boundary data, enough for the modulus bounds even without continuity of the conjugate part.
The negative logarithm of \(B_\rho(0)>0\) is exactly the left side of (12).
Orthogonality on increasing circles gives the two squared coefficient bounds of one.
For fixed \(N,x\) a common subsequence preserves them through \(N\) and sends each \(\rho^j q_j(x)\) to \(q_j(x)\).
Dividing by the limiting constant, at least \(e^{-T(x)}\), gives \(E_N(x)\le\sqrt2 e^{T(x)}\).
Only \(E_N,V,G\) need be measurable.
There is no integration of selected minimizer limits, nodes or measures.

The nonzero cleared coefficient \(c(X)\) vanishes on a Haar null set by induction on the variables.
Elsewhere the specialized pair has no common root, even if a leading coefficient drops.
Agreement of the germs gives meromorphic identity on the disk.
Thus almost everywhere the exterior list is finite and the reciprocals \(1/\alpha_j(x)\) are exactly the interior zeros of \(D(z,x)\), each simple.
The constant term one and Jensen give \(m_z(D)=G(x)\).
Logarithmic integrability gives \(m(D)=\bar G\).
For \(0<\bar G\le1\) a single bound \(1+J+2\log(2+8\sqrt2)+\tfrac12\log 2\) works in (3).
Taking the minimum of its gap and one covers larger \(\bar G\), including infinity, with no monotonicity assumption on \(\delta\).
The \(J\) hypothesis matters for the size assertion after (5).
For example on the point torus \(q_n=M2^n\) with \(M\) a positive integer has fixed \(G=\log 2\), but the first nonzero coefficient of \(BF\) has magnitude at least \(M\) for every nonzero integral \(B\).

### Matrix tests and the transfer

On small disjoint circles around the distinct characteristic roots, the strict perturbation inequality preserves each count including multiplicity.
This proves lower semicontinuity of the number of roots counted without repetition.
On a stratum with fixed count each disk contains a single distinct root varying continuously with constant multiplicity.
The polynomial formula for the projections acts correctly on every eigenspace at diagonalizable points, including the empty product.
The diagonalizable locus there is Borel, for instance by vanishing of the product of the distinct linear factors evaluated at the matrix.
A countable cover by these local charts suffices.
The quadratic roots can also be labelled measurably by the quadratic formula.
Combining equal nodes and discarding zero weights therefore gives measurable \(V,G,W_i\) up to harmless null sets.

For \(P_0\) the factors are \(1-z\lambda\), the reversals at degree one of the factors used in C917 v224.
The contribution is \(\log^+|\lambda|\), zero also at \(\lambda=0\) where the factor is constant.
For \(P_1\) the recurrence \(C_{n+1}=tC_n-C_{n-1}\), \(C_0=2,\ C_1=t\), gives integral coefficients and the sum of the two reciprocal powers.
In both constructions every diagonal moment is an integral Laurent polynomial, including the initial value.
Only the spectral identities of v224 are used at individual points.
Repeated lifts at \(\pm1\) count twice in the disk, and different eigenvalues cannot have a common lift.
Each visible expanding node survives, and all determinant factors enter with the ranks of the projections.
Consequently \(0\le G(x)\le m_z(P_b(z,x))\) and \(V(x)\le2W_i(x)\), with \(G(x)>0\) on the specified set.
Both determinants have constant term one, so integration gives \(0<\bar G\le m(P_b)<\infty\).
The bound \(1+2W_i\le2(1+W_i)\) gives exactly \(J+\log2\) in (13).

Positive determinant measure guarantees a visible coordinate by positive projection trace and the finite union over coordinates.
The budget on that coordinate is a separate condition.
For a normal matrix the commuting Hermitian parts have a common orthonormal eigenbasis by restriction to the eigenspaces of the first part.
Projecting both \((S^{-1})^*e_i\) and \(Se_i\) onto these orthogonal spectral subspaces and applying Cauchy–Schwarz to the sum gives the claimed product of norms.
The stated integrated similarity bound therefore suffices for every coordinate, with expansion still required.

For (14) separability gives the evaluation basis and the unit constant term gives the integral inverse of multiplication by \(t\).
Integrality uses the integer-polynomial setting.
Over \(\mathbb Q\) alone, \(t^2-(7/3)t+1\) has nonsquare discriminant \(13/9\) and positive measure, yet multiplication by \(t\) has a nonintegral power-basis entry.
For distinct roots \(\alpha,\beta\) the only possible coincidences satisfy \(X^2=1/(\alpha\beta)\).
Off this finite set the projections are exactly those of \(T\).
The lifts are \(X\alpha,(X\alpha)^{-1}\), and reciprocity with both end coefficients one gives \(P(zX)P(z/X)\) without a scalar.
For each fixed \(X\) on the circle, rotation in \(z\) gives total measure \(2m(P)\).
The first diagonal projection entry is the constant coefficient of the Lagrange basis polynomial, exactly \(-1/(\alpha P'(\alpha))\), so every root is represented there.

For any power-basis coordinate the weights sum to one and their full-orbit moments are the integers \((T^n)_{ii}\).
Thus C904 v205 (1) gives \(m(P)\ge\log 2/(600(1+W_i)^2)\) with \(W_i\) constant almost everywhere.
I checked the odd-prime argument forcing degree preservation immediately after a partial drop, the single Vandermonde offset on a surviving fibre and the integral numerator giving \(D_R\le e^{m(P)}W_i\).
Full drops preserve measure and a partial drop costs at most \(p/2\) before degree preservation.
For \(m(P)\le1\) the selected prime satisfies \(4D_R\le p<24(1+W_i)\).
The nonzero resultant and the powered discriminant bound in C219 give the finite-prime estimate at that endpoint, with degree one covered by absolute value at least two.
Then \(p(p+1)\le600(1+W_i)^2\).
This use needs neither an initial good prime nor the strict-record specialization.

At fixed finite \(J\), a failure of the uniform positive gap in (13) would require visible integral realizations obeying that same budget with positive determinant measures tending to zero.
The proof excludes them.
For any hypothetical sequence of the specified matrices with \(0<m(P_b)\to0\), each finite \(J\) therefore satisfies \(\int\log(1+W_i)>J\) eventually for every coordinate seeing expansion on a set of positive measure.
For a transfer required on every member of a given family, failure of a common budget means that for every finite budget some input admits no compatible realization with a visible coordinate within it.
It gives no sequence with \(m(P)\to0^+\).
A single coordinate may miss other eigenvalues in general.
The arithmetic in the separation step uses full Laurent coefficients, and (14) retains the full polynomial without obtaining a uniform budget.
Neither alternative of the unrestricted contracts is settled.

### Sources and prior coverage

I accepted the external statements at the indicated hypothesis and application depth without a new audit of their underlying proofs.
In particular I checked the published BMZ07 statement, the Lawton statement as reported in Den09, the DS17 fixed-support statement and the Hun74 factorization passages.
The height issue in Den09 is irrelevant to the total logarithmic measure used here.
In the Tao11 preliminary version, Theorem 1.7.21(iii), printed p. 205, repeats the same iterated integral in the display.
Theorem 1.7.15 gives both orders for each nonnegative Borel part, with finiteness here from logarithmic integrability.
The display slip does not affect the argument.

There is an attribution to add at v7 line 232.
The linked C147 v201 now credits the integer case in BR10, Chapter 7, Corollary 1.2.
The coefficient-ring conclusion is also a case of [BR10, Theorem 1.5(i)–(ii)](../../literature/pdf/BR10.pdf#page=135), attributed there to Chabert, printed p. 123, lines 2533–2537 of the April 2010 manuscript.
Indeed a fraction with a negative prime valuation cannot have all its powers brought into \(R_0\) by one nonzero multiplier, so the unique factorization domain is completely integrally closed.
Regularity at zero allows the reduced fraction over its fraction field to be scaled to constant denominator coefficient one.
The theorem gives exactly integrality of both normalized polynomials.
This is checked attribution only, since the local prime cancellation proves the assertion independently.
I found no unresolved mathematical source dependency.

The reviewed prefixes for C934 v1, v3 and C917 v224 match the digests in R1932, R1934 and R1935.
The C147 v201 candidate digest in R1477 is recovered by omitting the added BR10 attribution line from the pre-assessment body.
The digests of the current pre-assessment bodies of C147 v199 and v203 differ from the candidate digests in R1473 and R1480.
I checked the current arguments directly, using the earlier findings only at matching mathematical passages.
R1938 also checks the current v199 through the short relation.
The v4 positive-rate comparison, the ordered-group precedent and the rank limitation carry no proof obligation for the asserted gaps.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite minima](../../claims/Yin_C_G0934_v7.md#statement) | All hypotheses, (1)–(3), both size bounds, finite dependence, normalization and converse. |
| [Finding](#finding) | [Moment statement](../../claims/Yin_C_G0934_v7.md#moments) | All of (4)–(5), measurability, empty and countable lists, finite expansion consequences under the stated budget. |
| [Finding](#finding) | [Real arrays](../../claims/Yin_C_G0934_v7.md#energy) | Finite systems, symmetry, mean-preserving approximation, (6)–(7), energy, countable extraction and convolution. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0934_v7.md#separation) | Full exponent order and first surviving integer in every polynomial combination. |
| [Finding](#finding) | [Short relation](../../claims/Yin_C_G0934_v7.md#digits) | Box selection, (8)–(9), entropy deficit, nonzero differences and absolute constants. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0934_v7.md#reduction) | Finite variables, coprimality after extension, prime powers, inverse series and signed monomial unit. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0934_v7.md#gap) | Both parts of (11), (10) in all dimensions, common roots, characteristic, one-variable gap and limit. |
| [Finding](#finding) | [Moment argument](../../claims/Yin_C_G0934_v7.md#transform) | Pole identification, (12), coefficient limits at the original radius, almost-everywhere specialization and uniformity in (5). |
| [Finding](#finding) | [Matrix tests](../../claims/Yin_C_G0934_v7.md#matrices) | Both determinants, strata, all moments, multiplicities, visibility, (13) and measurable normal similarity. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_G0934_v7.md#transfer) | Integral reciprocal input, both factors in (14), their full measures, projection entries and obstruction. |
| [Finding](#finding) | [Scope and attribution](../../claims/Yin_C_G0934_v7.md#origin) | Antecedents, comparison roles, coefficient information, source limits and scope relative to G0001. |
| [Finding](#finding) | [Pair convention](../../claims/Yin_C_G0147_v199.md#height) | Joint height and integral pair presentation as context for the scalar argument. |
| [Finding](#finding) | [Scalar separation](../../claims/Yin_C_G0147_v199.md#separation) | Real lists and first surviving coefficient, compared with the group argument. |
| [Finding](#finding) | [Digit moments](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison, centering, variance, fourth moment and rounding with ties. |
| [Finding](#finding) | [Scalar shifts](../../claims/Yin_C_G0147_v199.md#supports) | Growth, thresholds and band energy in the proof used by v201. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Product of marginals, entropy deficit, tail restoration in v201 and exactness. |
| [Finding](#finding) | [Pair selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of those passages and R1473. |
| [Finding](#finding) | [Quantitative presentation](../../claims/Yin_C_G0147_v203.md#estimate) | Normalized arclength and both size scales only. |
| [Finding](#finding) | [Translate selection](../../claims/Yin_C_G0147_v203.md#shifts) | Box cover, disjoint masses, termination, size and translation in (2). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Both estimates in (3), absolute choices and joint entropy for the entire rounded list. |
| [Finding](#finding) | [Quantitative selection](../../claims/Yin_C_G0147_v203.md#decision-quantitative-pair) | Scope of the Haar convention, digit estimates and R1480. |
| [Finding](#finding) | [Scalar moments](../../claims/Yin_C_G0147_v201.md#moments) | Original total expansion statement and its variation hypothesis. |
| [Finding](#finding) | [Pole estimate](../../claims/Yin_C_G0147_v201.md#poles) | Full (2)–(3), radial pairs, integer relation, normalized denominator and fixed-support gap. |
| [Finding](#finding) | [Scalar transform](../../claims/Yin_C_G0147_v201.md#transform) | Simple poles, reflected kernels, positive pieces and the half-power bound without pointwise integrality. |
| [Finding](#finding) | [Pole selection](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Selected proof, dependencies and R1477. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Geometric coprimality and the finite descent through the bounded terminal residual pair. |
| [Finding](#finding) | [Descent selection](../../claims/Yin_C_G0147_v154.md#decision-short-power-quotients) | Intermediate residuals and R1408, including the monicity limit on the final corollary. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on each geometric component with torsion twists one. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0345_v236.md#descent) | Galois products, primitive lattice quotient, rank drop and finite branching for the scalar input. |
| [Finding](#finding) | [Character selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Bounded character and descent evidence in R562 v236. |
| [Finding](#finding) | [Laurent logarithms](../../claims/Yin_C_G0934_v1.md#scalar) | Null sets, integrability over complex coefficients, integral nonnegativity and quadratic recurrence. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0934_v1.md#identity) | Polynomial unique factorization, Laurent localization, units and exponent widths. |
| [Finding](#finding) | [Scalar selection](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | The two preceding interfaces and R1932 only. |
| [Finding](#finding) | [Root continuity](../../claims/Yin_C_G0934_v3.md#proof) | Strict disk comparison, multiplicities and continuity at collisions with fixed leading coefficient. |
| [Finding](#finding) | [Continuity selection](../../claims/Yin_C_G0934_v3.md#decision-diagonal-and-root-sum) | Root argument and R1934 only. |
| [Finding](#finding) | [Spectral identities](../../claims/Yin_C_G0917_v224.md#matrix) | Oblique idempotents, reversal for the first determinant, both lifts for the second and total multiplicities. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0917_v224.md#interpolation) | Distinct-node basis and the scope of recovery when weights vanish. |
| [Finding](#finding) | [Matrix selection](../../claims/Yin_C_G0917_v224.md#decision-finite-angle-moments) | Spectral constructions and R1935 only, without invoking the finite-list gap fibrewise. |
| [Finding](#finding) | [Trace recurrence](../../claims/Yin_C_G0917_v209.md#moments) | Initial values and integral recurrence giving the reciprocal powers. |
| [Finding](#finding) | [Trace selection](../../claims/Yin_C_G0917_v209.md#decision-weighted-path) | The recurrence and R1917 only. |
| [Finding](#finding) | [First-kind identity](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26 DLMF 18.5.1 and the normalization by twice the value at half the trace. |
| [Finding](#finding) | [Orbit bound](../../claims/Yin_C_G0904_v205.md#statement) | Inequality (1) for nontrivial integer moments on one full irreducible orbit. |
| [Finding](#finding) | [Power drops](../../claims/Yin_C_G0904_v205.md#layers) | Both affine cases for successive odd-prime powers. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0904_v205.md#transport) | Single offset, common fibres, numerator, resultant and variation. |
| [Finding](#finding) | [Prime choice](../../claims/Yin_C_G0904_v205.md#choice) | Good endpoint, change of measure, degree one and constant 600. |
| [Finding](#finding) | [Orbit selection](../../claims/Yin_C_G0904_v205.md#decision-integral-residue-transport-adopted) | Full-orbit inequality and R562 v1915 only. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0219_v1.md#statement) | Part A with degree preservation and nontorsion. |
| [Finding](#finding) | [Single-prime proof](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Nonzero resultant, discriminant comparison and Vandermonde estimate at the powered minimum. |
| [Finding](#finding) | [Discriminant selection](../../claims/Yin_C_G0219_v1.md#decision-complete-retained-proof-adoption) | Part A and the self-review in R509. |
| [Finding](#finding) | [Positive rates](../../claims/Yin_C_G0934_v4.md#statement) | Comparison with the mean upper rate in (2), allowing nonatomic positive mixtures. |
| [Finding](#finding) | [Earlier metric](../../claims/Yin_C_G0934_v4.md#matrix) | Motivating positive-metric application only. |
| [Finding](#finding) | [Ordered group](../../claims/Yin_C_G0147_v197.md#limit) | Comparison with one-sided Fourier support and preservation of the central coefficient. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G0910_v16.md#statement) | Rank threshold at the specified reciprocal degree-preserving inputs only. |
| [Finding](#finding) | [Rank convention](../../claims/Yin_C_G0910_v16.md#observations) | Aggregate rational affine observations and the denominator limitation only. |
| [Finding](#finding) | [Positive-rate selection](../../claims/Yin_C_G0934_v4.md#decision-integrated-positive-expansion) | Earlier statement, matrix consequence and R1938 as comparison only. |
| [Finding](#finding) | [Ordered-group selection](../../claims/Yin_C_G0147_v197.md#decision-bounded-signed-products) | Ordered Fourier comparison and R1471 only. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank comparison and R1668 only. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint §1, pp. 1–2, Haar probability, leading coefficient, Jensen and Laurent shifts. |
| [Finding](#finding) | [Height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the normalized-height identification. |
| [Finding](#finding) | [Lawton coverage](../literature/Den09/Yin_U002.md#den09-u002) | Edition, reading depth and exclusion of unrelated determinant issues. |
| [Finding](#finding) | [Lawton limit](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for fixed Laurent polynomials with possible torus zeros and the supremum norm of relations. |
| [Finding](#finding) | [Specialization statement](../../literature/pdf/Den09.pdf#page=12) | Direct check of the multiplicative limit in Den09 arXiv v1, p. 12, reporting Law83. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), center value one, disk multiplicities and circle zeros. |
| [Finding](#finding) | [Fixed support](../literature/DS17/Yin_U001.md#ds17-u001) | Nonzero integral completion at bounded support in one variable and monomial case. |
| [Finding](#finding) | [Support statement](../../literature/pdf/DS17.pdf#page=2) | Preprint v2, (3) and Theorem 2, total logarithm and isolation at zero. |
| [Finding](#finding) | [Character statement](../../literature/pdf/BMZ07.pdf#page=20) | Published pp. 20–21, ambient dimension, field, twists, nonzero character and dependence only on the variety. |
| [Finding](#finding) | [Gauss's lemma](../../literature/pdf/Hun74.pdf#page=188) | Printed pp. 162–164, III.6.11–13 on primitive products, associates and passage to the fraction field. |
| [Finding](#finding) | [Polynomial rings](../../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14, unique factorization before inversion of variables. |
| [Finding](#finding) | [Bézout](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial division over the fraction field, III.3.9 and III.3.11. |
| [Finding](#finding) | [Fatou normalization](../../literature/pdf/BR10.pdf#page=134) | April 2010 manuscript, Chapter 7, Corollary 1.2 and Proposition 1.3, integer case and quasi-integrality criterion. |
| [Finding](#finding) | [Coefficient-ring attribution](../../literature/pdf/BR10.pdf#page=135) | Chapter 7, Theorem 1.5, printed pp. 123–124, statement and relevance only. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Printed p. 362, quotient definition as historical context. |
| [Finding](#finding) | [Cantor](../literature/Can63/Yin_U001.md#cantor-rationality) | Printed p. 365, Theorem 1 for the scalar antecedent only. |
| [Finding](#finding) | [Fejér normalization](../literature/Sil12/Yin_U001.md#sil12-u001) | Triangular weights in §6 for kernel length greater than one only. |
| [Finding](#finding) | [Product means](../../ledger/Yin_L_G0208_v1.md#actual-coset-hyperbolic-density) | Finite torus approximation precedent only, verified directly in (7). |
| [Finding](#finding) | [Blaschke convention](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Factors, empty product and boundary modulus only. |
| [Finding](#finding) | [Poisson convention](../literature/ABR01/readme.md#selected-poisson-attribution) | Probability kernel on the disk. |
| [Finding](#finding) | [Continuous data](../../literature/pdf/ABR01.pdf#page=20) | Printed pp. 12–15, (1.15)–(1.16), Theorem 1.17 and Proposition 1.20 for the real boundary extension. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, both orders for nonnegative Borel parts on finite tori. |
| [Finding](#finding) | [Fubini](../../literature/pdf/Tao11--author-preliminary.pdf#page=220) | Theorem 1.7.21, pp. 204–205, absolute integrability and duplicated order in (iii). |
| [Finding](#finding) | [Printed display](../../literature/pdf/Tao11--author-preliminary.pdf#page=221) | Visual check of p. 205 and proof by positive and negative parts. |
| [Finding](#finding) | [Disk counts](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity. |
| [Finding](#finding) | [Symmetric case](../literature/Bin22/Yin_U001.md#bin22-u001) | Recorded real case and lecture identification only. |
| [Finding](#finding) | [Hermitian decomposition](../../literature/pdf/Bin22.pdf#page=1) | Lecture of 27 October 2022, §1, unitary resolution for the commuting Hermitian parts. |
| [Finding](#finding) | [Lagrange basis](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 for distinct complex nodes. |
| [Finding](#finding) | [Bertrand](../literature/Erd32/Yin_U001.md#erd32-u001) | Prime interval applied to the ceiling in C904 v205. |
| [Finding](#finding) | [Finite determinant](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Single-prime specialization of (7) for the comparison with C219. |
| [Finding](#finding) | [Torsion restriction](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Nonzero nontorsion endpoint and degree preservation in the local proof. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Bibliographic keys of the sources above, including BR10, BMZ07, Den09 and Law83. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent scalar separation, shift, entropy and collision reasoning at matching passages. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Independent scalar box and digit estimates for normalized arclength. |
| [Finding](#finding) | [R1847](Yin_R_G1847_v1.md#finding) | Independent comparison of v199 digit moments and v203 shifts and rounding. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent v201 radial, pole, completion and transform checks and the earlier attribution issue. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Independent v154 residual descent through termination and common multiplicities. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent bounded character and geometric coprimality checks at the untwisted specialization. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent v1 integrability and Laurent factorization checks. |
| [Finding](#finding) | [R1934](Yin_R_G1934_v1.md#finding) | Independent v3 disjoint disks and root continuity. |
| [Finding](#finding) | [R1935](Yin_R_G1935_v1.md#finding) | Independent v224 spectral decompositions, lifts and interpolation only. |
| [Finding](#finding) | [R1917](Yin_R_G1917_v1.md#finding) | Independent recurrence normalization only. |
| [Finding](#finding) | [R562 v1915](Yin_R_G0562_v1915.md#finding) | Independent power tower, offset, discriminant and full-orbit constant only. |
| [Finding](#finding) | [R509](Yin_R_G0509_v1.md#current-finite-prime-finding) | Constructor self-review of the finite-prime determinant argument. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Independent check through the v199 relation and comparison with v4 at its own scope. |
| [Finding](#finding) | [R1471](Yin_R_G1471_v1.md#finding) | Independent ordered-limit comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank and denominator comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Actual selected scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure and limits on reductions. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, independent variables and arithmetic observation requirements only. |
