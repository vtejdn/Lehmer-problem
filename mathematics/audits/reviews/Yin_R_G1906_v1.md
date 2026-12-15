---
author: Yin
---

# Independent review of linear powers and the sign test in C345 v951

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-15T15:36 UTC I found the [statement of v951](../../claims/Yin_C_G0345_v951.md#statement) supported, including (1)–(8) and the [signed consequence](../../claims/Yin_C_G0345_v951.md#signed) in (19)–(20).
The conclusions are conditional on the specified shrinking integer sequence with \(p=o(d)\).
The obstruction in (8) concerns the size of that upper bound.
It gives no positive lower bound on the integral on its left.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue or a proposer defense.
I received the assignment, Task and allocation context, requested points of scrutiny, fixed path and digest.
Before inspecting v951 I verified the 41,664-byte working file against SHA-256 `88533EF16C62948ADEF0FC0F2E53EA36BC8552B3793A6476BAA469F4EDD58517`.
This review concerns that text before any decision append.
I read the applicable rules and Task materials, the candidate, its necessary mathematical inputs, the source units and the primary passages for its direct uses.
I formed my first findings before reading the predecessor assessments and project review conclusions.
I then compared the selected findings and their bindings, checked further source passages and verified the mathematical texts of v938, v940, v941, v944, v948, v949 and v950 against the pre-assessment digests in R1881, R1883, R1885, R1889, R1895, R1899 and R1900 respectively.
There was no local mathematics erratum file.

### The integer hypotheses and the two counts

I checked that the same word, quotient and reconstructed \(H\) enter throughout.
The strict disk inequality for \(A\), the winding count for \(H\) and the signs at \(0,a,b\) and near positive infinity in v938 exhaust the degrees.
Thus \(R,U\) are disjoint and simple, \(U\) has exactly two positive outliers and the two crossing tests hold together.
The radial error \(2/(3d-2)\) sends the outliers to \(a,b\), so the two expanding contributions to \(m(\mathcal F(U))\) tend to zero.
The equal reciprocal branches and the integrable paired logarithms in v938 give the angular density \(\alpha'/\pi\) and the potential \(\tfrac12\log x\) through the support.
In particular the latter vanishes at \(1\).

In v948 the mismatch \(\ell=p-1\) has limiting ratio zero even when \(p=0\).
The endpoint inequality in v941 gives \(\liminf h/d>15/16\) for the right mismatch and leaves room for \(p+2k\).
The partial fractions in v944 include both outliers and give \(r^j b_j\) through \(d-1\).
Multiplication by the fixed weight gives the odd integer \(m_0=(1+2^k)b_0-2^k b_k\).
At \(j=k\) the difference term uses \(2D_0\).
Thus the bounded integers \(m_j/r^j\) in (12) include the initial indices, and \(Q\ne0\) has actual degree \(n\le p+k=o(d)\).
I checked the two residue bounds, the cutoff gain \(I\) in the derivative and the localization count of v948.
The sign comparison is required only at interior nodes.
The four exterior constraints and the exceptional nodes cost \(o(d)\), whereas two constraints per matching node give the factor two in the count.
The comparison of the decay linear in \(\delta\) with the cost quadratic in \(\delta\) is at fixed auxiliary parameters before passing to the degree limit.

For the torsion subtraction I checked the unperturbed use of v949 in v950.
The squarefree rational \(U\) supplies complete classes at every sufficiently large represented order by the fixed cover satisfying (PB) and the cyclotomic degree calculation.
Order two contributes at most one node.
The discarded small orders cost \(O(d^{9/10})\).
For \(T_0=|2h_1d+h_2n_d|\) with a fixed nonzero character \((h_1,h_2)\) and \(n_d\to\infty\), the range \(T_0\le d^{1/10}\) costs \(O((1+T_0)d^{-9/20+o(1)}+T_0^{-1})\).
In the fast range the normalized square on a retained grid of size \(M\ge d^{2/5}\) costs \(O(T_0^{1/3}/M+T_0^{-1/3})\), sufficient after the subpower divisor loss.
The zero character controls the deletions and the total mass, also when the limiting torsion fraction vanishes.
The bounded and growing degree alternatives for \(Q\) then give balanced torsion signs to \(o(d)\) at each fixed \(\delta\).
Here \(I>1/12\) and \(\lambda_*<3/5\) give \(c_*>5/144>1/30\).
The resulting nontorsion excess divided by \(N_d(\delta)\) has iterated lower limit at least \(\beta/\lambda_*-1=c_*\).
It is bounded above by the nontorsion fraction on that arc.
Along every subsequence of convergent total torsion fraction \(\tau\), this last fraction tends to \(1-\tau\) at each fixed \(\delta\).
Removing the two outliers from the nontorsion degree changes the ratio by only \(2/d\), proving the required \(\liminf D_d/d\ge c_*\).

### Complete orbits and the quadratic cover

A monic rational factor \(T\) and its complement are integral with constant terms in \(\{1,-1\}\).
The reciprocal quadratic and extension of embeddings make torsion constant on each irreducible factor.
An entirely interior factor gives a monic integral normalized resultant with every root on the unit circle, so Kronecker's criterion applies.
Each exterior root gives a positive expanding root.
Thus each nontorsion irreducible factor has \(1\le e_T\le2\) and there are at most two such factors.

For \(D\ge cd\), at least one embedding of the totally real \(\mathbb Q(u)\) has negative quadratic discriminant eventually.
This excludes a square there, including when the original chosen \(u\) is exterior.
Hence \(E=\mathbb Q(s)\) has \(2D\) embeddings, two over each \(u\)-image.
The factors of \(u=(1+s)(1+2/s)\) are nonzero and \(y+y^{-1}=u+u^{-1}-4\) makes \(y\) a unit.
The factor \(-u\) at each root in the resultant gives the product \(T(0)\).
After division the orbit polynomial counts every conjugate of \(y\) exactly \([E:\mathbb Q(y)]\) times, even if reciprocal nodes give the same quadratic.
Its total logarithmic measure is \(2D h(y)\).
The monic normalized cofactor has nonnegative measure, so \(2D h(y)\le m(\mathcal F(U))=o(1)\), giving \(h(y)=o(1/d)\).

For diverging \(|j_d|=O(d)\), each fixed nonzero character on the base gives the angular part of a power with eventually nonzero exponent \(g+h_1j_d\).
Its height tends to zero and it is nontorsion, which verifies strictness in dimension one for Bil97.
Restriction of embeddings has constant multiplicity.
Fejér approximation gives product Haar for the angular projections, and at most \(2e_T\) exceptional embeddings affect bounded tests on the compact surface.
Every proper geometric closed subset over \(\overline{\mathbb Q}\) has finitely many Galois translates.
Their union is proper by irreducibility and cuts out a Haar-null set on the compact torus by the Laurent polynomial zero bound in successive variables.
An infinite subsequence in the subset would put all its orbits in that closed union, contradicting the limit.
This proves geometric genericity even for varying exponents.

The two homogeneous quadratics defining \(\psi\) have no common projective zero in characteristic zero.
The finite map of degree two on the first factor has the stated involution, whose matrix has determinant \(-2\) and square \(2\,\mathrm{id}\).
It preserves \(\psi\), and the two lifts over the same base sequence are each generic because the image of a proper closed subset of the source has dimension at most one.
The source is a smooth geometrically integral projective surface over \(\mathbb Q\).
The pulled-back bundle \(\mathcal O(2,1)\) is ample with self-intersection four.
The maximum metrics are canonical for powering and their pullback is semipositive.
For the model argument one takes models carrying the morphism, so this check requires no good reduction of the displayed formula at two.

The height of either lift is \((1+|j_d|)h(y)=o(1)\).
To check the comparison height separately, point heights on the whole surface are nonnegative and preimages of torsion pairs are dense by finite surjectivity and the same dimension bound.
Both minima are zero.
BS26, Remark 4.3, §4.2 and Theorem 4.22 apply to the semipositive metric with big geometric divisor.
Over \(\mathbb Q\) this gives exactly \(\widehat c_1(\overline L)^3/(3L^2)=0\), the normalized height for \(n=3\) in Yua08 §3.1.
Thus Theorem 3.1 gives the same limit for both sequences on the geometric complex space, where the two half-planes remain distinct.
The involution is defined over \(\mathbb Q\) and maps one orbit bijectively onto the other.
Projection repeats each base conjugate equally.
This proves both identities in (9) without assuming that either orbit contains whole fibres.

### Restriction and finite places

Off \(Y=1\) on the base circle, the inverse angle gives one upper lift.
The formula for \(\Im\iota(s)\) puts the other below.
By (9) the projection gives full mass to the product torus with the slice \(Y=1\) removed.
Averaging a continuous test with its transform gives the symmetric fibre average in v951.
The real boundary including infinity is null, and cutting off near \(1\) makes the chosen argument continuous on the relevant support.
The upper part has \(D-e_T\) atoms of mass \(1/(2D)\) because the first coordinate generates \(E\).
Renormalization therefore gives (10).

Taking \(j_d=d\) gives the marginal.
For intervals moving along a subsequence, pass to convergent endpoints and either a constant integer frequency or one diverging in modulus.
For each fixed endpoint neighborhood the marginal mass tends to its length divided by \(\pi\).
Shrinking these neighborhoods after taking the degree limit handles coalescing endpoints and either convention for atoms.
On the limiting interval (10) handles divergence and the marginal handles a constant frequency.
This proves the supremum assertion for each large factor.
On further subsequences with convergent degree ratios the factors of vanishing ratio have total weight \(o(1)\), since there are at most two and \(D_d\gg d\).
The remaining mixture uses exactly the weights \((D-e_T)/D_d\).
For (2) each fixed nonzero character gives a diverging integer of size \(O_{\mathbf k}(d)\).
Equation (1) and the elementary integral against \(\omega\) give its vanishing on fixed intervals, and step and product Fejér approximation give continuous tests for fixed \(l\) in both versions.

The marginal for \(T\) gives the root law \(\eta\) after restoring the bounded outliers of mass \(e_T/D\).
The factor \(T\) has no root at \(1\) since it would give \(y=-1\).
Thus the nonzero integer \(T(1)\) supplies the lower bound in (11).
For the upper bound one first passes to the limit with the continuous truncation at \(-M\), then lets \(M\to\infty\) using the finite potential at \(1\).
The norm of \(u-1\) from \(E\) has absolute value \(|T(1)|^2\).
Consequently the weighted finite valuation sum with \(v(p_v)=1\) equals \(2\log|T(1)|/(2D)=o(1)\), and integrality bounds its dyadic part by the same quantity.

Both \(s,2/s\) are integral with product two.
At a dyadic place \(a_v=v(s)\in[0,1]\) and \(b_v=\min(a_v,1-a_v)\le1/2\).
If \(v(u-1)<1/2\), then \(v(u-3)=v(u-1)\) because \(v(2)=1\), and \(u-3=s+2/s\) gives \(b_v\le v(u-1)\).
The same bound holds immediately for \(v(u-1)\ge1/2\).
The field involution \(s\mapsto2/s\) fixes \(u\) and inverts \(y\).
It pairs \(a_v\) with \(1-a_v\) with equal weights, including fixed places with \(a_v=1/2\).
The deck involution instead fixes \(y\).
Squaring puts the twist in \(E\) without presuming \(r\in E\).
The unit \(y\) has zero valuation, so averaging the two positive parts and dividing by two for the square gives
\[
 h_{\rm fin}(z^K y^j)
   =\frac{|K|\log 2}{4}\left(1-2\sum_{v\mid2}w_v b_v\right).
\]
Here the weights above two sum to one.
This checks uniformity in both integers, negative powers and \(K=0\).
The identity \(zz'=-y\) leaves only \(K-K'\) in the finite cost of the two-lift twist.

### Sign excess and absolute estimates

The normalized error in the cosine for \(R\) is \(O(r^{-d})\), and the combined length of the possible sign changes is of that order.
The mean-zero periodic sign has a primitive of size \(O(1/d)\).
Integrating against the smooth angular density on the at most \(n+1\) constant-sign pieces of \(Q\) gives the continuous assertion in (4).
The discrete numerator in (13) is exactly \(2M_d^{\rm nt}-N_d^{\rm nt}\), with zeros counted negatively.
At fixed \(\delta\), \(N_d/(da_J)\to1\).
For any \(0<c'<c_*\), the first ratio has lower limit strictly above \(c'\) on every sufficiently small fixed arc.
Only then can \(d/D_d\ge1\) be used in that direction.
This verifies the order of limits and the eventual positive discrepancy required in (20).

In (14) the empirical diagonal contributes \(H_0\nu_d(J)/D_d\).
The off-diagonal terms of the empirical square are nonnegative, the two mixed integrals each cost at most \(\nu_d(J)\), and the continuous square tends to \(a_J\) by concentration at every interior point and domination by one.
After removing the zero mode using (1), the lower limit is at least \((C-1)a_J\).
The remaining weights sum to \(H_0-1\) and \(H_0-1<Cd\), giving exactly (5).

For (17) bounded actual degrees permit a fixed nonzero \(Q\) by the finite coefficient sets.
For growing degrees the reversed coefficients are bounded by \(C_k r^{-j}\) and the constant term has modulus at least one.
Diagonal extraction and the geometric tail give uniform convergence on each disk \(|w|\le s<r\).
Since \(r>1\), the nonzero analytic limit has only finitely many zeros on the unit circle.
For every fixed nonzero character the change to \(\theta\) and integration by parts cost \(O(1/n)\).
Thus the limiting real part under the product law has no atom at zero.
Continuous majorants of closed strips and then shrinking the strips rule out a subsequence with a fixed positive mass at thresholds tending to zero.
The cosine has the same small-value control by periodicity.
The odd polynomial approximations stay bounded by one, and their errors off the two small sets and the cost of those sets sum to at most \(\gamma\).
Convolution bounds the absolute coefficient sum independently of \(d\).
Odd powers of the cosine exclude its zero mode and the additional shifts are at most \(Mn=o(d)\), as needed in (16).

Since \(S_d^2=1\) even at zeros, restriction to \(J'\) and the two approximation errors give (18) also for complex coefficients.
On \(J'\) the curvature has modulus bounded below and \(|L|\ge2d-o(d)\).
Splitting at \(|\phi'|=\sqrt d\) costs \(O(d^{-1/2})\) uniformly over all frequencies and intersected intervals.
For \(0<\delta<3\pi/4\) and \(1<C_0<\Theta'(\alpha(\delta))\), the low frequencies have monotone phase derivative of modulus at least \((2d-Mn)\Theta'(\alpha(\delta))-2C_0d\gg d\).
Integration by parts costs \(O(d^{-1})\) there.
These bounds with (15) give the lower estimates in (6) and (7).
For the upper estimate, the rounded slope leaves error at most \(\rho/\sqrt d+O_\gamma(\rho^2)\) per mode.
With \(\gamma\) fixed first, the bounded coefficient sum allows fixed sufficiently small \(\rho\), giving \(O(\sqrt d)\) total cost and frequencies \(O(d)\).
The at most \(2d+n+1\) sign intervals give the restricted upper order \(d\) at frequency zero.
Both approximations concern \(L^1(\omega)\) only.

For (8), a node in \(J\) eventually exists by (1), so intervals shrinking around it give \(E_{d,J}(0)\ge1/D_d\).
Each cutoff above \(C_0d\) includes the full-arc maximum in (5) with \(C=C_0>1\).
Consequently the right side of (8) dominates a fixed positive multiple of
\[
 d^{-1}\sum_{|j_\ell|\le C_0d}|c_\ell|
   +d^{-1/2}\sum_{|j_\ell|>C_0d}|c_\ell|.
\]
Equation (7) bounds this expression away from zero uniformly over the stated approximants, and a common cutoff can only increase the bound in (8).
This reasoning leaves open estimates using individual intervals and frequencies or their signed errors.

### Signed comparison and scope

Rounding the slope changes it by at most one in the exponent.
The quadratic remainder on each piece is at most \(\|\Theta''\|_\infty\rho^2/2\).
The disjoint partition assigns atoms once, so total variation at most two gives (19) without a factor for the number of pieces.
On a sufficiently small fixed arc, take the fixed-\(Q\) or growing-degree extraction from (17).
For \(h_1\ne0\) one has \(|L_d|\sim2|h_1|d\) since \(n_d=o(d)\).
The fixed case takes \(h_2=0\), while the growing case also tests \(h_1=0,\ h_2\ne0\), for which \(|L_d|=|h_2|n_d\to\infty\).
If all these tests vanished against \(\Delta_d\) on every interior interval, their continuous integrals would also vanish asymptotically by the angular change of variables.
Equation (1) handles the zero mode and the deleted endpoint neighborhoods.
Step and Fejér approximation would then give the claimed product limit on the arc.
The rescaled products converge uniformly to the fixed expressions evaluated at the moving coordinates.
The finite exceptional angles and Haar-null slices give a null zero set, so the two continuous cutoffs justify the strict sign test even with exact sampled zeros.
Symmetry in \(v_1\) would give zero limiting sign mean, contrary to (4).

Hence a single fixed character and interior interval have discrepancy of modulus at least \(2\xi>0\) along a further subsequence.
A singleton cannot witness this since its mass is at most \(1/D_d\).
Choosing \(\rho_0\) for the quadratic error and then \(d\) for the linear error proves (20) for every allowed partition, choice of points and tie in rounding at once.
The growing case permits a pure \(n_d\) character.
Small individual errors from (1) do not ensure cancellation of this sum.

I accepted the established external inputs at the statement and applicability scopes below.
I checked the local deductions, without a full audit of external proofs or proof-assistant verification.
R0403 records an unknown relationship, and I checked the diagonal argument directly.
The methods in v569 and the rank comparison in C910 v16 supply no unverified premise.
The arithmetic information here includes the integral quotient, full conjugate orbits, both crossings on the same input and the actual sign polynomial.
The short prefix alone does not provide it.

The restricted supply fails exactly when each fixed word and central neighborhood admit \(\varepsilon_0>0,D_0\) such that every matching admissible pair beyond \(D_0\) has \(\max(\eta_+,\eta_-,p/d)\ge\varepsilon_0\).
The exact negation of the full v938 supply requires some \(\varepsilon_0>0,D_0\) with \(\max(\eta_+,\eta_-)\ge\varepsilon_0\) for every admissible pair at every even \(d\ge20\) above \(D_0\), without a prefix condition.
Neither exclusion nor a supply follows here.
Even the full exclusion would concern that construction alone.
This review makes no Claim assessment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v951 integer sequence](../../claims/Yin_C_G0345_v951.md#statement) | All simultaneous hypotheses, the two angles, actual degree, counts, measures, interval conventions and cutoffs. |
| [Finding](#finding) | [v951 linear tests](../../claims/Yin_C_G0345_v951.md#linear) | Equations (1)–(3), both choices of probability, character quantifiers, every lift and uniformity in the twists. |
| [Finding](#finding) | [v951 sign test](../../claims/Yin_C_G0345_v951.md#sign-test) | Equations (4)–(8), strict sign, fixed arcs, error norm, both frequency ranges and scope of the obstruction. |
| [Finding](#finding) | [v951 context](../../claims/Yin_C_G0345_v951.md#provenance) | Respective roles of torsion, linear powers and the rank comparison. |
| [Finding](#finding) | [v951 conjugates](../../claims/Yin_C_G0345_v951.md#proof) | Integrality, exterior count, quadratic irreducibility, embedding multiplicities and the first equality in (3). |
| [Finding](#finding) | [v951 base](../../claims/Yin_C_G0345_v951.md#base) | One-dimensional strictness, moving exponent, compact orbit limit and genericity over the algebraic closure. |
| [Finding](#finding) | [v951 cover](../../claims/Yin_C_G0345_v951.md#cover) | Finiteness, involution, both generic sequences, metrics, minima, normalized height and both assertions in (9). |
| [Finding](#finding) | [v951 upper lift](../../claims/Yin_C_G0345_v951.md#branches) | Null boundary, fibre weights, (10), marginal, moving intervals, mixture and every fixed-dimensional limit. |
| [Finding](#finding) | [v951 finite places](../../claims/Yin_C_G0345_v951.md#dyadic) | Truncation (11), norm multiplicity, local degrees, both involutions, square, all powers and the two-lift identity. |
| [Finding](#finding) | [v951 signs](../../claims/Yin_C_G0345_v951.md#excess) | Uniform cosine estimate and coefficients in (12), density, strict count (13), denominators and iterated limits. |
| [Finding](#finding) | [v951 kernel](../../claims/Yin_C_G0345_v951.md#fejer) | Full signed expansion (14), diagonal, both mixed terms, continuous square, zero frequency, cutoff and constant in (5). |
| [Finding](#finding) | [v951 bounded approximants](../../claims/Yin_C_G0345_v951.md#approximation) | Both extractions, absence of an atom in (17), odd polynomials, absolute sums and frequency separation in (15)–(16). |
| [Finding](#finding) | [v951 lower estimates](../../claims/Yin_C_G0345_v951.md#lower) | Dual pairing (18), complex coefficients, compact restriction, both derivative estimates and uniformity in the intervals. |
| [Finding](#finding) | [v951 upper estimates](../../claims/Yin_C_G0345_v951.md#upper) | Taylor error, integer frequencies, both matching orders, node isolation and the absolute comparison in (8). |
| [Finding](#finding) | [v951 signed sums](../../claims/Yin_C_G0345_v951.md#signed) | Equations (19)–(20), atoms, fixed modes and intervals, cutoffs, subsequence and simultaneous partition quantifiers. |
| [Finding](#finding) | [v951 source uses](../../claims/Yin_C_G0345_v951.md#sources) | Exact roles, normalizations, primary passages and depth of reliance. |
| [Finding](#finding) | [v951 limits](../../claims/Yin_C_G0345_v951.md#scope) | Conditional necessity, pure modes, distinction between joint distribution and sign excess and unresolved supply. |
| [Finding](#finding) | [v938 construction](../../claims/Yin_C_G0345_v938.md#statement) | Conditional transfer of the same integer pair to a reciprocal polynomial. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Radius, reflected polynomial, resultant order and total logarithmic measure. |
| [Finding](#finding) | [v938 integer input](../../claims/Yin_C_G0345_v938.md#inputs) | Hypotheses (1), roots, simplicity, constant coefficient and shrinking in (2)–(4). |
| [Finding](#finding) | [v938 limiting assertions](../../claims/Yin_C_G0345_v938.md#limits) | Root law, equal branches and compact interior potential used in the residue estimates. |
| [Finding](#finding) | [v938 root count](../../claims/Yin_C_G0345_v938.md#proof) | Disk inequality, winding, endpoints, monic division and degree exhaustion. |
| [Finding](#finding) | [v938 radial comparison](../../claims/Yin_C_G0345_v938.md#radial) | Uniform error for both outliers including simultaneous zeros. |
| [Finding](#finding) | [v938 product](../../claims/Yin_C_G0345_v938.md#measure) | Leading sign, multiplicities, two expanding contributions and convergence to zero. |
| [Finding](#finding) | [v938 reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | Same integral correction, quotient and word in (7)–(8). |
| [Finding](#finding) | [v938 tests](../../claims/Yin_C_G0345_v938.md#crossings) | Necessity of both inequalities (9) and the interior orientation. |
| [Finding](#finding) | [v938 potential](../../claims/Yin_C_G0345_v938.md#law) | Paired logarithms, discriminant, uniqueness of the weak law and (10) at one. |
| [Finding](#finding) | [v938 angles](../../claims/Yin_C_G0345_v938.md#oscillation) | Reciprocal branches, derivative, continuous density, fixed-arc counts and formula for the prescribed factor. |
| [Finding](#finding) | [v938 supply](../../claims/Yin_C_G0345_v938.md#scope) | Unrestricted pair quantifiers within the construction and their negation. |
| [Finding](#finding) | [v938 selection](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Adopted root, measure and law interfaces and selection of R1881. |
| [Finding](#finding) | [v940 disk bounds](../../claims/Yin_C_G0345_v940.md#bounds) | Fixed outer radius and uniform inequalities (6) used in v948. |
| [Finding](#finding) | [v940 selection](../../claims/Yin_C_G0345_v940.md#decision-two-end-rates) | Disk estimate and qualification in R1883. |
| [Finding](#finding) | [v941 setting](../../claims/Yin_C_G0345_v941.md#statement) | Shrinking sequence, normalization and degree conventions. |
| [Finding](#finding) | [v941 endpoints](../../claims/Yin_C_G0345_v941.md#endpoints) | Fixed central word, zero extension, both extreme indices and (3) at limiting left ratio zero. |
| [Finding](#finding) | [v941 coefficients](../../claims/Yin_C_G0345_v941.md#coefficients) | Uniform bound in (7) through the last index, including right limit one. |
| [Finding](#finding) | [v941 frequency values](../../claims/Yin_C_G0345_v941.md#separation) | Fixed arguments in (8) and separation of active contributions by interpolation. |
| [Finding](#finding) | [v941 selection](../../claims/Yin_C_G0345_v941.md#decision-fourteen-periods) | Endpoint assertion and selection of R1885. |
| [Finding](#finding) | [v944 moments](../../claims/Yin_C_G0345_v944.md#proof) | Partial fractions including exterior nodes and normalization of (8)–(9). |
| [Finding](#finding) | [v944 selection](../../claims/Yin_C_G0345_v944.md#decision-orientation-and-residues) | Moment interface and selection of R1889. |
| [Finding](#finding) | [v948 hypotheses](../../claims/Yin_C_G0345_v948.md#statement) | Exact word, defect, polynomial in (1), nonvanishing, counts and constants of (2). |
| [Finding](#finding) | [v948 moments](../../claims/Yin_C_G0345_v948.md#moments) | Difference terms, bounded integral coefficients, actual degree and square identity including both exterior roots. |
| [Finding](#finding) | [v948 residue bounds](../../claims/Yin_C_G0345_v948.md#weights) | Simultaneous rates and exceptional set in (6). |
| [Finding](#finding) | [v948 weight](../../claims/Yin_C_G0345_v948.md#factor) | Positivity, normalization, cutoff gain and strict bound on the integral in (8). |
| [Finding](#finding) | [v948 interpolation](../../claims/Yin_C_G0345_v948.md#nodes) | Phase derivative, fixed small arcs, averaging and retained cardinal values. |
| [Finding](#finding) | [v948 local excess](../../claims/Yin_C_G0345_v948.md#localization) | Degree, dimensions, exterior and interior constraints and ordered limits used by v950. |
| [Finding](#finding) | [v948 limits](../../claims/Yin_C_G0345_v948.md#scope) | Cutoff and initial defect restrictions. |
| [Finding](#finding) | [v948 selection](../../claims/Yin_C_G0345_v948.md#decision-sign-excess) | Local theorem, actual predecessor uses and R1895. |
| [Finding](#finding) | [v949 limit](../../claims/Yin_C_G0345_v949.md#statement) | Unperturbed torsion law on fixed arcs, including zero total limiting mass and projection. |
| [Finding](#finding) | [v949 torsion count](../../claims/Yin_C_G0345_v949.md#nodes) | Squarefree rational input and unique interior angles, including order two. |
| [Finding](#finding) | [v949 application](../../claims/Yin_C_G0345_v949.md#smooth) | Applicability to the integral quotient with zero perturbations. |
| [Finding](#finding) | [v949 inverse](../../claims/Yin_C_G0345_v949.md#proof) | Branch, derivatives (3), trace relation and reciprocal pairing. |
| [Finding](#finding) | [v949 primitive classes](../../claims/Yin_C_G0345_v949.md#factors) | Fixed cover, power pullbacks, degree and complete represented orders. |
| [Finding](#finding) | [v949 order estimates](../../claims/Yin_C_G0345_v949.md#orders) | Small orders, degree budget and discrepancy (7)–(8). |
| [Finding](#finding) | [v949 characters](../../claims/Yin_C_G0345_v949.md#modes) | Divergence for each fixed nonzero pair with sublinear growing second frequency. |
| [Finding](#finding) | [v949 slow range](../../claims/Yin_C_G0345_v949.md#slow) | Arbitrarily slow divergence by variation and integration by parts. |
| [Finding](#finding) | [v949 fast range](../../claims/Yin_C_G0345_v949.md#large) | Divisor split, overlap, curvature, shift lengths and normalized saving. |
| [Finding](#finding) | [v949 passage to measures](../../claims/Yin_C_G0345_v949.md#limit) | Deleted sets, angular weights, product Fejér approximation and projection. |
| [Finding](#finding) | [v949 limits](../../claims/Yin_C_G0345_v949.md#scope) | Degree normalization and restriction to torsion nodes. |
| [Finding](#finding) | [v949 selection](../../claims/Yin_C_G0345_v949.md#decision-torsion-moving-phases) | Unperturbed use of (1) and R1899. |
| [Finding](#finding) | [v950 theorem](../../claims/Yin_C_G0345_v950.md#statement) | Nontorsion fraction, positive constant, two successive limits and classification (3). |
| [Finding](#finding) | [v950 profile](../../claims/Yin_C_G0345_v950.md#profile) | Finite coefficient choices, fixed polynomial and analytic limit with nonzero constant. |
| [Finding](#finding) | [v950 sign balance](../../claims/Yin_C_G0345_v950.md#balance) | Uniform scaling, zero sets, continuous cutoffs and torsion cancellation at fixed arc length. |
| [Finding](#finding) | [v950 remaining fraction](../../claims/Yin_C_G0345_v950.md#mass) | Subtraction, denominator, both lower limits and all limiting fractions. |
| [Finding](#finding) | [v950 irreducible factors](../../claims/Yin_C_G0345_v950.md#factors) | Classification, Kronecker criterion, at most two nontorsion factors and resultant multiplicities. |
| [Finding](#finding) | [v950 limits](../../claims/Yin_C_G0345_v950.md#scope) | Conditional scope and lack of an input controlling moving nontorsion phases. |
| [Finding](#finding) | [v950 selection](../../claims/Yin_C_G0345_v950.md#decision-nontorsion-fraction) | Exact predecessor uses, factor theorem and R1900. |
| [Finding](#finding) | [v569 genericity](../../claims/Yin_C_G0345_v569.md#scales) | Comparison with the finite-union argument on the product torus. |
| [Finding](#finding) | [v569 fibre symmetry](../../claims/Yin_C_G0345_v569.md#residue) | Comparison with common limiting measures for different lifts only. |
| [Finding](#finding) | [v569 selection](../../claims/Yin_C_G0345_v569.md#decision-four-term-block-reviewed) | Identification of the comparison proof and R562 v706. |
| [Finding](#finding) | [C168 diagonal](../../claims/Yin_C_G0168_v1.md#phase-alias-fejer-lower-bound) | Ordered-pair identity (5) with repeated labels, rechecked before localization. |
| [Finding](#finding) | [C168 selection](../../claims/Yin_C_G0168_v1.md#decision-current-actual-product-proof-homes) | Identification of the retained historical finding for the diagonal comparison. |
| [Finding](#finding) | [C910 domain](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree, irreducibility and power assumptions in the comparison. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Domain of rational affine observations and the full-data distinction only. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of R1668 for the observation comparison. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent coverage of v938, including the potential and both crossing tests, with the two source qualifications. |
| [Finding](#finding) | [R1883](Yin_R_G1883_v1.md#finding) | Independent check of the reflected disk estimates in v940 at fixed outer radius. |
| [Finding](#finding) | [R1885](Yin_R_G1885_v1.md#finding) | Independent coverage of the v941 endpoints, coefficient uniformity and frequency separation. |
| [Finding](#finding) | [R1889](Yin_R_G1889_v1.md#finding) | Independent check of the moment scale and both exterior evaluations in v944. |
| [Finding](#finding) | [R1895](Yin_R_G1895_v1.md#finding) | Independent coverage of v948 including the interior sign restriction and order of limits. |
| [Finding](#finding) | [R1899](Yin_R_G1899_v1.md#finding) | Independent coverage of the inverse angle, arithmetic classes and unperturbed limit used from v949. |
| [Finding](#finding) | [R1900](Yin_R_G1900_v1.md#finding) | Independent coverage of v950, its actual inputs, nontorsion excess and multiplicities. |
| [Finding](#finding) | [R562 v706](Yin_R_G0562_v706.md#finding) | Earlier genericity and fibre argument in v569 only. |
| [Finding](#finding) | [R403](Yin_R_G0403_v1.md#projection-sobolev-whole-independent-finding) | Historical check of C168 (5) with unknown relationship, used for comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Scope of the rational observation comparison, without adopting a rank premise. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books 2022 and the ten-page offset in the numbered chapters. |
| [Finding](#finding) | [Mil22 factors](../../literature/pdf/Mil22.pdf#page=18) | Proposition 1.14, printed p. 8, monic rational divisors of monic integral polynomials. |
| [Finding](#finding) | [Mil22 embeddings](../../literature/pdf/Mil22.pdf#page=39) | Proposition 2.1(b), printed p. 29, both extensions after transport of coefficients. |
| [Finding](#finding) | [Mil22 products](../../literature/pdf/Mil22.pdf#page=82) | Propositions 4.35(b) and 4.36, printed p. 72, monic-first resultant and discriminant. |
| [Finding](#finding) | [The26b](../../literature/pdf/The26b--algebra-20261002.pdf#page=77) | Commutative Algebra, Lemmas 36.6–36.7, transitivity and closure of integrality for the quadratic units. |
| [Finding](#finding) | [FM13 normalization](../literature/FM13/Yin_U001.md#place-space-and-height-normalization) | Local weights, distinction between absolute height and the full logarithmic norm. |
| [Finding](#finding) | [FM13](../../literature/pdf/FM13--author-2013.pdf#page=2) | Author manuscript of 6 May 2013, pp. 2–3, positive parts, field independence and product formula. |
| [Finding](#finding) | [Bil97 conventions](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Strictness, normalized embeddings and bounded continuous tests in dimension one. |
| [Finding](#finding) | [Bil97](../../literature/pdf/Bil97--published.pdf#page=1) | Published p. 465, Theorem 1.1 applied to each fixed character power. |
| [Finding](#finding) | [Bil97 closed sets](../../literature/pdf/Bil97--published.pdf#page=3) | Printed p. 467, Lemma 2.1(c)–(d), subsequences and support in a fixed closed set. |
| [Finding](#finding) | [Yua08 edition](../literature/Yua08/readme.md) | Published pagination and local copy. |
| [Finding](#finding) | [Yua08 conventions](../literature/Yua08/Yin_U001.md#small-generic-orbits) | Geometric orbit probabilities, genericity and smallness. |
| [Finding](#finding) | [Yua08 surfaces](../literature/Yua08/Yin_U001.md#surface-finite-pullback) | Standard product metric, finite pullback, normalized intersection and point heights. |
| [Finding](#finding) | [Yua08 geometric setting](../../literature/pdf/Yua08.pdf#page=33) | Section 3.1, printed pp. 635–636, geometric space, semipositivity, both heights and orbit normalization. |
| [Finding](#finding) | [Yua08 theorem](../../literature/pdf/Yua08.pdf#page=35) | Printed p. 637, Theorem 3.1 on the complex analytic surface for both lifted sequences. |
| [Finding](#finding) | [Yua08 canonical metric](../../literature/pdf/Yua08.pdf#page=45) | Section 3.5, printed p. 647, semipositivity of the canonical metric for coordinatewise powering. |
| [Finding](#finding) | [BS26 edition](../literature/BS26/readme.md#edition) | Identification and pagination of the 83-page author typescript of 5 October 2026. |
| [Finding](#finding) | [BS26 metric](../literature/BS26/Yin_U001.md#adelic-divisors) | Adelic convention, normal projective variety, heights and minima. |
| [Finding](#finding) | [BS26 height](../literature/BS26/Yin_U001.md#equidistribution-height) | Equality criterion for the two minima and normalized intersection only. |
| [Finding](#finding) | [BS26 weights](../../literature/pdf/BS26.pdf#page=10) | Section 2, field, normality and local degree weights. |
| [Finding](#finding) | [BS26 positivity](../../literature/pdf/BS26.pdf#page=14) | Pages 13–14, Definition 4.1, pullbacks and archimedean and model semipositivity. |
| [Finding](#finding) | [BS26 intersection](../../literature/pdf/BS26.pdf#page=15) | Remark 4.3 and §4.2, pp. 15–16, metric identification, orbit mean and arithmetic intersection. |
| [Finding](#finding) | [BS26 minima](../../literature/pdf/BS26.pdf#page=20) | Section 4.4, pp. 20–21, infimum on algebraic points and essential minimum over open subsets. |
| [Finding](#finding) | [BS26 theorem](../../literature/pdf/BS26.pdf#page=22) | Theorem 4.22, geometric bigness, semipositivity and equality with the normalized surface height. |
| [Finding](#finding) | [Smy08 convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic root product including leading coefficient and multiplicity. |
| [Finding](#finding) | [Smy08 product](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, printed p. 322, (1)–(2) and the circle mean of a linear factor. |
| [Finding](#finding) | [Smy08 kernel](../literature/Smy08/Yin_U001.md#section-4-checked-mechanisms-and-external-theorems) | Nonnegativity of the shifted geometric square. |
| [Finding](#finding) | [Smy08 identity](../../literature/pdf/Smy08.pdf#page=4) | Printed p. 325, §4.1, doubled cosine expansion with angle twice the parameter. |
| [Finding](#finding) | [Tao26 first derivative](../literature/Tao26/Yin_U001.md#tao26-u001) | Monotonicity, interval independence and scope of the constant. |
| [Finding](#finding) | [Tao26 second derivative](../literature/Tao26/Yin_U002.md#tao26-u002) | Order two in the higher derivative statement, used for attribution. |
| [Finding](#finding) | [Tao26](../../literature/pdf/Tao26.pdf#page=5) | Undated Lecture notes 8 for 247B, §2, pp. 3–5, unweighted integral and Lemmas 2.4–2.5 at parameter one. |
| [Finding](#finding) | [Sha23 isolated zeros](../../literature/pdf/Sha23.pdf#page=71) | May 2023 notes, Lemma 7.20 inside the disk of radius greater than one. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary inequality and multiplicity in v938. |
| [Finding](#finding) | [Sha23 comparison](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44, pp. 83–84, comparison of the two entire polynomials. |
| [Finding](#finding) | [Keh25 truncation](../../literature/pdf/Keh25.pdf#page=36) | May 2025 notes, Theorem 3.45 after subtraction from a common upper bound. |
| [Finding](#finding) | [Keh25 domination](../../literature/pdf/Keh25.pdf#page=38) | Theorem 3.51 on the fixed finite measures for kernels and cutoffs. |
| [Finding](#finding) | [Keh25 integration](../../literature/pdf/Keh25.pdf#page=39) | Remark 3.54, first iterated equality on finite products for null slices, excluding the last mislabelled differential. |
| [Finding](#finding) | [MV226 edition](../literature/MV226/readme.md#edition-1-0-25cfec7) | Identification of the fixed text used for Kronecker's criterion. |
| [Finding](#finding) | [MV226 criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integral input with nonzero constant term and roots in the closed disk. |
| [Finding](#finding) | [MV226 multiplicity caution](../literature/MV226/Yin_U001.md#mv226-resultant-error) | The separate claim about powered minimal polynomials in §6 is excluded. |
| [Finding](#finding) | [MV226 limits](../literature/MV226/Yin_U001.md#mv226-project-use-boundary) | Scope of the elementary criterion only. |
| [Finding](#finding) | [MV226 original](../../literature/pdf/MV226/25cfec788c330430968048a3f95a88e2d952f440/README.md) | Version 1.0, §§2(g) and 3, lines 75–100, squaring multisets and repetition. |
| [Finding](#finding) | [Zan10 statement](../literature/Zan10/Yin_U001.md#zan10-u001) | Degree over the cyclotomic closure outside a finite exceptional set for the fixed cover in v949. |
| [Finding](#finding) | [Zan10 pullbacks](../../literature/pdf/Zan10--arxiv-v1.pdf#page=2) | Preprint v1, condition (PB) for all positive powers. |
| [Finding](#finding) | [Zan10 theorem](../../literature/pdf/Zan10--arxiv-v1.pdf#page=6) | Theorem 2.1, degree and exceptional torsion cosets in dimension one. |
| [Finding](#finding) | [Bel17 statement](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive root orbit and cyclotomic degree in v949. |
| [Finding](#finding) | [Bel17](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Notes of 12 April 2017, pp. 6–7, irreducibility and degree over the rationals. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Keys and editions for the indicated primary passages and source units. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction, unrestricted question and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Leading coefficient, multiplicities, degree independence and both alternatives for all nonzero integer polynomials. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 15 December 2026 nontorsion sign question and requirement to retain the arithmetic data. |
| [Finding](#finding) | [S19](../../strategies/Yin_S_G0019.md#prescribed-factor) | Scope of the integral construction and the remaining phase question. |
