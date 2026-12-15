---
author: Yin
---

# Independent review of correlated deletion by a real stable polynomial

<a id="finding"></a>
## Finding on the entire fixed argument

At 2026-12-15T19:53 UTC I found the full [statement and argument of C934 v19](../../claims/Yin_C_G0934_v19.md#statement) mathematically supported, including the conditional transfer, both exact minima and the limits in the Salem case.
I found two missing attributions for results proved in the text, detailed below.
The mathematical dependencies are resolved at the stated scopes, including the reported catalogue exhaustion used for the two records.
The proposed uniform bound (9) remains open.

Sheng Yin is the human author of this record.
I worked in a separate Codex context outside all proof development and repair, with no collaborator dialogue, development summary or proposer defense.
I verified the supplied SHA-256 `DDCE7972D1D0155840CDB0C7FD8D26005C99FF4ED7958535BA1B60B5D7AB55A5` before inspecting the 44,919-byte working file, prior to any decision append.
I read the assignment, current rules and Task scope, the candidate including its references to earlier work, the relevant allocation, the mathematical inputs and the source statements.
I formed my first mathematical findings before opening prior project reviews or consulting their verdicts.
I then compared the applicable decisions, findings and bindings, checked further source passages and replayed the finite comparisons identified below.
I found no local erratum file.
This is a mathematical review without proof-assistant verification or a decision on any Claim or Task.

### Real stability and boundary means

For \(k=\deg G\), the nonnegative coefficients prevent cancellation in the top diagonal coefficient.
The homogenization of actual degree \(k\) has value \(G(x)>0\) in direction \((x,1)\) for \(x>0\).
BBL09 Theorem 4.5 applies even if some variables are absent.
The real-rooted polynomial in \(u\) has degree \(k\) and leading coefficient \(G(x)\).
At \(-i\) its value is \(H(y-ix,-i)=(-i)^kG(x+iy)\), so each real root contributes a factor of modulus at least one.
Continuity gives (5) with zero coordinates.
The diagonal has only strictly negative roots by conjugation, positivity and the constant term.
Taking logarithms of its factors gives (6) by concavity, and at least one positive nonconstant coefficient makes \(\gamma<q\).

For \(\lvert\alpha_j\rvert\le1\) and \(\lvert z\rvert<1\), every \((1-\alpha_j z)^{-1}\) has real part greater than \(1/2\).
Thus the strict modulus comparison excludes an interior zero even at \(|s|=\gamma\).
The weak boundary comparison extends at every zero of \(P\) before taking logarithms.
The center \(q-s\) is nonzero, and the centered Jensen formula counts interior zeros with multiplicity and permits boundary zeros.
This proves equality in (2) there, also for an identically zero second entry of the maximum.

Each replaced product is separately affine, including the factor \(u_j\) on a deleted exterior label.
For a finite left side of (7), the selected affine entry has nonzero value at \(a\).
After clearing \(1+\bar a\xi\) its numerator is at most linear, and the denominator is zero-free on the closed disk with constant term one.
The choice is pointwise and needs no measurable choice across fibers.
A common zero gives the trivial lower bound \(-\infty\), even on an identically zero fiber.
With a common finite upper bound \(K\), Tonelli applies successively to the nonnegative Borel function \(K-L\) on the probability circles, also after the continuous disk substitutions.
This permits iteration without an assumption of intermediate integrability or invariance of arclength under the disk maps.
The terminal tuples have modulus-one extracted factor, whereas at the desired tuple its modulus is \(e^{-\mu}\).
No inverse of a zero parameter occurs.
Jensen at the original center and the bounded maximum give finiteness and the other inequalities of (2).
At \(s=0\) use \(\gamma\ge1\) to dominate both entries of \(h(P,Q)\), and at \(s=1\) retain the first entry.
Zero labels, repetitions, vanishing leading terms and any number of exterior entries are allowed throughout.

### Strict records and the conditional implication

The coefficient box at multiplicative measure at most two gives attainment in every bounded degree.
Taking the first degree attaining the bounded-degree minimum gives strict decrease when the positive logarithmic measure is at most \(1/5\), since the degree-zero minimum is \(\log 2\).
Below the plastic threshold, content, leading and constant coefficients, removal of zero roots, factorization and Smyth's theorem give a monic irreducible reciprocal unit after a sign choice.
There are no torsion roots or fixed points of inversion.
For a putative degree drop to \(L=\mathbb Q(\alpha^n)\), all extensions of a given embedding of \(L\) agree on the modulus of \(\alpha\).
The relative norm \(\beta\) therefore has total logarithmic measure \(\mu/[L:\mathbb Q(\beta)]>0\) at smaller degree, contradicting strict decrease even if the measure is unchanged.
This checks C933 v35 (9) independently of its code estimates.
Inversion of the root list gives exactly the normalized product \(P\) and the annulus \([1/r,r]\).

The linear test with all singleton weights one has positive imaginary part when all variables are in the upper half-plane.
Counting the available deletions for each monomial gives \(R=dP-zP'\) and \(q=d+1\).
Since every nonempty deletion has degree below \(d\), the integral \(Q\) is monic and \(q\ge2\) integral.
This proves the existence and ordering of the minima in (4).
Also \(R(0)=q-1\ne0\) and \(\deg R<d\), giving coprimality with \(P\).
The reduced pair in C934 v13 (5) is precisely \(P,Q\), with no scalar content to discard.
At the common height ceiling \(\log B+\log\theta\), multiplication by its monic cyclotomic product preserves the positive exterior sum of \(P\).
Thus (6) there gives (8) without a degree bound or an assumption on the interior zeros of \(Q\).

I checked the supporting short-presentation argument through the first nonzero integer coefficient and the entropy collision.
The two disk quotients have combined squared coefficient norm at most two.
The fourth moment bound gives a rounding cost linear in the small squared weight, and the intermediate band is chosen after bounding the shift-set size.
The two omitted tails together cost less than half the separation, in addition to the mesh of one quarter of it.
Thus the relation is exact.
In the descent, geometric coprimality after gcd removal permits the bounded character on each component of codimension at least two.
Infinite order forces an exact relation on the exponents.
Restricting the original pair at that node preserves both specializations and lowers the rank with finite branching.
At termination the shared nonzero roots are torsion, and Gauss's lemma removes only integral contents after the common monomial shift.
In the separation argument, the eventual relation lattice is saturated, and every bounded set of nonzero quotient relations is eventually avoided.
Lawton's limit gives the log of the fixed leading modulus.
The strict exponent order preserves that modulus under all phase twists.
Integrability and translation invariance give exactly the same mean over twists, whereas one exterior zero persists on an open set by strict disk comparison.
One fixed specialization suffices for this contradiction.

For a monic irreducible factor \(D\) of \(Q\) meeting the open disk, Jensen bounds its interior deficit by \(m(Q)-\log q\le\mu\).
Reciprocity would give unit constant term, hence a proper factor with positive measure at most \(\mu\), impossible by strict decrease.
The primitive reversal has nonzero constant term, leading modulus dividing \(q\) and exterior sum equal to that deficit, exactly the hypotheses of v13 Theorem 1.
When \(Q\) has no interior zero, some monic irreducible factor has absolute constant term greater than one and cannot share a unit-circle root with its reversal.
All its roots then have modulus greater than one and absolute algebraic norm at most \(q\).
Neither argument assumes a relative field degree.

The full coefficient observation \(Q-R=P\) recovers the identity on the \(g\) free reciprocal coefficients, regardless of how the weights were chosen.
No rank or recovery claim for \(q\) alone is needed.
Since \(e^{1/5}<5/4<\theta\), the strict-record reduction and (8) give the asserted conditional gap with the minimum taken against \(1/5\).
Negating (9) means that for each integer \(B\ge2\) some eligible record defeats every candidate of integral total weight from two through \(B\).
It imposes no smallness limit on those records.
For each fixed \(B\), (8) forces \(W(P)>B\) eventually along every shrinking sequence, which proves the bounded-subsequence implication.
The argument establishes neither alternative in the joint contract from failure of (9) alone.

### Residues and the exclusion at two

BBL09 Theorem 4.1 controls the mixed derivatives of \(\log G\) on the nonnegative orthant, and multiaffinity gives the nonpositive pure derivatives.
Comparison between zero and one gives \(a_i\le m_i\le q a_i\), with the lower bound by nonnegativity.
The diagonal product gives the two logarithmic estimates by summing the scalar inequalities, and the distinct-index terms in \(A B_k\) give the factor \(k+1\), including the vacuous upper tail.
Interpolation at the distinct reciprocal roots gives (11) with the minus sign from differentiating \(1-\alpha_i z\).
Only sets containing \(i\) survive there, yielding (12).
Irreducibility excludes any zero partial-fraction coefficient for nonzero rational \(F\) of degree below \(d\).
If \(a_i=0\), (10) would erase every term involving that label.
This proves strict singleton positivity without a symmetry assumption on the original weights.
The two coefficient identities (13) use respectively every deleted label and only a single deletion, with leading multiplier \(-1/\alpha_i\).

At two, (3), integrality and strict decrease force \(m(R)=0\).
The constant term one removes any monomial factor in Kronecker's classification.
In (14) the inverted fraction at the opposite label has coefficient \(-w_{i'}\), and the power of \(z\) on the right evaluates to \(\alpha_i^{n-d}\).
An entirely real list would make the nonzero integer \(\lvert P(1)P(-1)\rvert\) a product of squares strictly below one.
No positive integral power of a nonreal label is real, since conjugation would give a collision.
Thus (14) forbids all-real weights both for this \(R\) and for the constant one.

The integers \(u,v\) have moduli below two since \(2r\log 2<2\) and \(rA<2\).
For \(A>9/10\), summing \(kB_k\le A B_{k-1}\) from three onward costs at most \(A(1-A)\).
The remaining bound on \(\lvert u+v\rvert\) is strictly below \(7/12+2/5=59/60\).
For \(A\le9/10\), inversion preserves the real-part groups and their two maximal moduli satisfy \(XY\le r\).
Writing \(\alpha=\rho e^{i\phi}\) gives \(\Re(t\alpha-c/\alpha)=(t\rho-c/\rho)\cos\phi\).
The two positive upper bounds agree at the displayed \(c>1\), with common value at most \(23/21\).
Their weighted total is at most \(69/70\).
Negating the labels reverses both integers and allows a different constant greater than one.
These inequalities force \(u=-v\) for each of the three possible \(v\), proving the coefficient equality at every deletion degree.

For a positive Salem record, a cyclotomic zero of \(R\) with \(\Re\zeta\le1/r\) gives nonnegative real parts in every coordinate and strict positivity at \(r^{-1}\).
The corresponding singleton prevents \(G(w)=1\) by (5), also for a cyclotomic factor at larger weight.
The four indicated exponent choices are coprime to their orders and in the required interval, including order six at the endpoint.
At two only \((1-z)^k\) remains.
For \(k=d-1\) the trace sum would be \(d\), so the positive compact deficits sum to \(\Delta<1\) and force \(0<\lvert P(1)\rvert<1\).
Thus \(v=0\) and \(k=-[z]P\le d-2\).
At \(-1\) the compact real parts are \(1/2\), the other two are at least \(1/(1+r)\), and \(P(-1)>0\).
This gives the direction and constant of (15).

### Quadratic and linear constructions

For \(B\ne0\) completing the square leaves \(-(aa^{\mathsf T}-2B)/4\) on the \(x\) coordinates.
For each strictly positive \(e\), \(H(e)>0\), and the discriminant condition is nonpositivity on the orthogonal complement of \(e\) for the polar form of \(H\).
A second positive direction after completing the square gives a positive definite plane meeting that complement nontrivially.
Conversely, when \(aa^{\mathsf T}-2B\succeq0\), every plane contains a nonzero vector with \(t+a^{\mathsf T}x/2=0\) and \(H\le0\).
A vector \(v\) in the complement with \(H(v)>0\) would span a positive definite plane with \(e\), contradicting this observation.
This proves both directions of (16) via BBL09, including singular matrices.
When the pair matrix vanishes, either the linear part has strictly positive imaginary part whenever all variables have positive imaginary parts or the polynomial is the constant one.
Testing at \(\mathbf1\) counts the off-diagonal entries twice and gives \(A^2\ge4(q-1-A)\).

In the signed representation of one, a nonreal label has nonzero real part by degree preservation under squaring.
Thus the denominator \(\Im\lambda_i\) is nonzero and the two conjugate weights in (11) are reproduced with the same real pair coefficient.
Real labels need only their real singleton weights.
Evaluation at zero then gives total signed weight one.
Counting disjoint deletions gives the integral \(U\) with constant term \(N\).
For \(\tau=s/n\le1/(1+E)\), the perturbations in each normalized singleton and off-diagonal entry have size at most \(\tau E/(4\sqrt d)\) and \(\tau E/2\), respectively.
Both types remain strictly positive.
The unperturbed matrix dominates \(2I\), the linear error is bounded by \(\tau E<1\) in quadratic-form norm and the quadratic correction is positive semidefinite.
Rescaling adds the indicated positive semidefinite rank-one term.
Since \(0\le s<N\), the stated floor condition also works for \((n-1,s+N)\).
The determinant \(q-1\) is nonzero, so real partial-fraction coefficients for both outputs would imply real coefficients in (11) for \(F=1\).
This proves existence of an output with no real linear deletion representation for each sufficiently large integer, with the threshold depending on the fixed record.

For any positive Salem minimum there is a neutral pair.
For a linear witness the two weights on that pair are real partial-fraction coefficients, hence equal by conjugation.
The rational function \(x\mapsto -xR(1/x)/P'(1/x)\) has no pole on the labels, so after clearing denominators the inverse-pair equality propagates by irreducibility.
Adding the two fractions gives (18), with residues \(2c_i\) and total \(h\).
The signs at adjacent poles force one zero in every gap, exhausting degree \(g-1\).
Division by \(1-z^2\) at zero and triangular Laurent coefficient recovery give integral \(H\).
Modulo two \(1-z^2=zT\), and the distinct highest Laurent powers make the substitution injective.
Conversely strict interlacing gives positive residues of total \(h\), and the congruence makes the reconstructed coefficients integral.
Odd \(S(0)\) forces \(h\) and \(H\) even, and doubling any integral interlacer suffices.
Hence \(W_1(P)=1+2t(S)\) in this parity case, with \(S'\) available even in trace degree two.

For \(t>0\) the reversal sum is \((2+th)P\), so a common root would also annihilate \(R\).
Reality excludes unit-circle zeros.
Strict Rouché comparisons on the unit circle give local constancy, and on disjoint circles at the simple roots of \(P\) they give convergence with multiplicity one as \(t\downarrow0\).
At a neutral root \(\eta\) the displacement divided by \(t\) tends to \(\eta w_i(R)\), giving the strictly positive first variation \(2w_i(R)\) of the squared modulus.
Only the zero from \(1/r\) stays inside.
The signs at \(1/r\) and one put the simple zero \(\xi\) in the stated interval.
A unit-constant monic factor has logarithmic measure at most \(-\log\xi<\log r\).
When \(r<\theta\), Smyth would make it reciprocal, contradicting reversal coprimality.
The product of the remaining absolute constant terms is \(q\), so primality gives irreducibility with multiplicity one.

### The two minima and strictly positive pair weights

I used the reported primitive catalogue exhaustion only below \(1.3\) through degree ten.
With the retained row reader and integer Graeffe comparison at \(6/5\), I obtained the single row \(f(-z)\) through degree nine and signs \(-,+,+,+,+,+,+\) on lines 154–160.
The tests compare the coefficient length and the binomial coefficient bounds with the cutoff raised to the same power as the roots.
The sign substitution and power substitutions preserve measure, and a positive-measure product has a positive-measure irreducible factor of no greater degree or measure.
These checks support the two strict records without relying on rounded catalogue values.
I did not repeat the external enumeration.

Exact evaluation gives \((-,+)\) at both pairs of rational endpoints for \(r\).
The trace signs for \(f\) alternate starting positive at the five listed arguments, with \(S(2)=-1\).
For \(g_{10}\) the endpoint signs alternate from \((-,+)\) in the five ordered intervals of C904 v71.
The cubic signs in the three intervals of v75 are \((-,+),(+,-),(-,+)\).
Together with \(-1\) these place the four interlacer zeros in successive gaps.
The intervals put both measures below the plastic threshold and only the second logarithm below \(1/5\).

At two the linear coefficient of \(g_{10}\) would require \(k=-1\).
For \(f\) it requires \(k=0\), but \(3(2^{1/(1+r)}-1)>1\) since \(8>(4/3)^7\).
These contradictions use (15) at unrestricted deletion degree.
At three \(H=2Y\) satisfies (17) in each row.
I expanded both trace lifts and obtained respectively \(1+z^2-z^6-z^8\) and \(1+z-z^9-z^{10}\) for the term added to \(2P\).
The displayed outputs, their reversed leading coefficients and exterior-root counts follow.
Thus \(W=W_2=W_1=3\) on both inputs, and the odd trace constants exclude even linear total weights.

In (19) the denominators stay positive on the closed interval, with the endpoint values squared distances from \(1\) or \(-1\).
Conjugation keeps the sum real.
At \(b=-2\) the compact contribution exceeds \(-1/2\) and the split contribution is twice \(c_* /(t_*-2)\), where the partial fraction comparison gives lower bounds six and nine for this quotient.
At \(b=2\), replacing the split numerator two by \(t_*>2\) gives the strict upper bounds \(-3,-1\), respectively.
Continuity supplies an interior zero.
Since \(\lvert b\rvert<2\), both strict requirements on \(\epsilon\) hold for all sufficiently small positive choices.
The singleton bracket is positive by \(2\sqrt\lambda>\lvert b\rvert\), and distinctness makes every pair weight positive.
The vanishing weighted first moment cancels the conjugate cross term, so the pair contribution exactly restores each \(p_i-a_i\).
Interpolation preserves \(R\) and its constant term.
For real \(x\), (20) gives \(x^{\mathsf T}Bx=2\epsilon(XY_0-\lvert Z\rvert^2)\).
If this is positive then \(X,Y_0\) have the same sign and \(\lvert Z\rvert<\sqrt{XY_0}\), so \(\lvert a^{\mathsf T}x\rvert\ge(2\sqrt\lambda-\lvert b\rvert)\sqrt{XY_0}>2\sqrt{\epsilon XY_0}\).
For \(x^{\mathsf T}Bx\le0\) the required inequality holds immediately.
This proves stability without requiring positive definiteness on a common kernel.

### The discriminant bound and its limits

For all positive Salem minima in the stated range, reversal cancels the degree-\(d\) term of \(F\) and leaves constant \(2(q-1)\).
The inverted partial fractions give \(C_i=w_i+w_{i'}\).
The multiplication determinant on the monic quotient is a nonzero integer by irreducibility, so the product of their moduli is at least the inverse absolute polynomial discriminant.
Counting both labels gives \(\prod_i\lvert2-t_i\rvert=\lvert P(1)\rvert^2\).
The arithmetic-geometric mean and conjugation on neutral pairs give (21), using the triangle inequality on the two real labels with equal trace.

A singleton costs at most four.
For distinct neutral labels each of the two real parts is \(1/2\), even without a lower bound on separation.
The real pair costs \(\Delta(r+r^{-1})/(r-r^{-1})<5/2\).
For a mixed pair the squared distance is \(y(u+\Delta)\), and the opposite signs of the two corrections to \(1/2\) give the bound \((u+\Delta+\lvert y-y^{-1}\rvert)/2\le3\).
Here \(u<4\), \(\Delta<1/2\) and \(\lvert y-y^{-1}\rvert<3/2\).
Taking real parts before absolute values and retaining every higher subset proves (22).
For degree at most two it gives the full bound with \(\lvert P(1)\rvert^{2/d}\), hence \(D\le8(q-1)\).

The unique maximal modulus preserves the degree over every positive power by separability.
In C219 the two conjugate lists are disjoint by finite Galois iteration, the resultant is divisible by \(p^d\), and the nonzero integral Vandermonde quotient gives the powered discriminant lower bound.
The squared Hadamard estimate uses \(2(2d-1)(p+1)\mu\) in the exponent, giving the factor \(2-1/d\) after division by \(2d\).
Substitution gives the stated positive bound for every prime \(p>16(q-1)\).
Along a shrinking sequence coefficient finiteness forces \(d\to\infty\), and the fixed-prime inequality forces \(D\to\infty\).
The prime number theorem at modulus one gives a prime at \((2e+o(1))D\) by comparison in every fixed relative interval.
The numerator tends to one and the denominator divided by \(D\) tends to \(4e\).
Thus \(\liminf\mu D\ge1/(4e)\) yields \(\liminf\mu(q-1)\ge1/(32e)\) in (23).
For arbitrary degree and \(\mu(q-1)\to0\), the singleton and pair contribution to (22) after multiplication by \(\mu\) tends to zero.
The factor two on the remainder gives \(\liminf\mu T_{\ge3}\ge1/(8e)\).
This leaves its possible size for higher deletions unresolved.

### Source coverage and limits of reuse

I checked BBL09 at arXiv:0707.2340v2, including Definitions 2.9–2.10, Theorem 4.1 and §4.1 through Theorem 4.5.
Its U001 alone covers neither stability theorem.
I also checked Tao11 in the preliminary edition and the rendered Hun74 polynomial factorization statements.
I used the other source inspections below at statement and applicability depth.
The centered Hay59 formula allows the boundary singularities, and the total normalization avoids the unrelated normalized-height issue in Den09.
I found no unresolved external premise and did not independently audit entire external proofs.

Two attributions are missing from the fixed text.
For (5) I checked [Gurvits, arXiv:0711.3496v2, Definition 4.1 and Corollary 4.5 (33), pp. 15–17](https://arxiv.org/pdf/0711.3496v2#page=17).
For homogeneous \(H\), rotation of all variables identifies upper and right half-plane nonvanishing.
The corollary at \(Z=(x+iy,1)\) gives exactly (5), including \(x\ge0\).
For (16) I checked [Choe, Oxley, Sokal and Wagner, arXiv:math/0202034v2, Theorem 5.3 (b)–(c) and Remark 2, pp. 38–39](https://arxiv.org/pdf/math/0202034v2#page=38).
With variables ordered as \((x,t)\), their nonnegative symmetric matrix is
\(\begin{pmatrix}B&a\\a^{\mathsf T}&2\end{pmatrix}\).
Their half-plane criterion allows at most one positive eigenvalue.
The positive last pivot leaves \(B-aa^{\mathsf T}/2\), giving exactly the condition in (16) for the quadratic case.
These are identifications of known results at statement and application depth.
The local arguments already prove both steps from the cited stability input.
I found neither work in the bibliography at review time.
Registration and attribution at the corresponding uses remain outstanding.

The pre-assessment texts of C933 v35, C934 v13 and C910 v16 reproduce the respective digests in R1890, R1951 and R1668.
The current full C147 v199 matches the digest in R1938.
I checked the current pair argument directly and used the matching passages of R1951 and R1938 without assuming byte identity with the earlier R1473 candidate.
R509 and R515 are self-reviews.
I checked the single-prime and norm arguments directly, with independent coverage of the relevant uses in R562 v1708 and R1890.
I used the earlier finite reviews only for the catalogue comparison, root intervals and interlacer.
The inverse-variable, polar, field and trace comparisons supply no additional hypothesis for the deletion estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exact statement](../../claims/Yin_C_G0934_v19.md#statement) | All hypotheses, normalizations, admissibility, (1)–(4), strict records, both finite minima, general witnesses and the extended Salem range. |
| [Finding](#finding) | [Real stability](../../claims/Yin_C_G0934_v19.md#proof) | Hyperbolicity, [Gurvits (33)](https://arxiv.org/pdf/0711.3496v2#page=17) as attribution for (5), diagonal bound (6) and equality in the closed polydisk. |
| [Finding](#finding) | [Exterior labels](../../claims/Yin_C_G0934_v19.md#extension) | Deletion factors, (7), boundary zeros, singular fibers, all integration orders, extraction and (2)–(3) for arbitrary lists. |
| [Finding](#finding) | [Arithmetic transfer](../../claims/Yin_C_G0934_v19.md#transfer) | Existence in (4), reduced pair, (8), both factor cases, full recovery, (9), its negation and sequence quantifiers. |
| [Finding](#finding) | [General coefficients](../../claims/Yin_C_G0934_v19.md#residues) | All of (10)–(13), including vanishing singleton obstruction, integrality, real parts and residue signs. |
| [Finding](#finding) | [Total weight two](../../claims/Yin_C_G0934_v19.md#two) | Cyclotomicity, constant case, inversion (14), existence of nonreal labels and exclusion of real linear weights. |
| [Finding](#finding) | [Two extreme coefficients](../../claims/Yin_C_G0934_v19.md#coefficients) | Both ranges of singleton mass, boundary at nine tenths, the two real-part groups and all integer cases. |
| [Finding](#finding) | [Salem arc](../../claims/Yin_C_G0934_v19.md#salem-two) | Arc at general weight, primitive exponents, degree exclusion, exponent and evaluation inequality in (15). |
| [Finding](#finding) | [Quadratic criterion](../../claims/Yin_C_G0934_v19.md#quadratic) | Both directions of (16), zero and singular cases, total singleton constraint and [Theorem 5.3](https://arxiv.org/pdf/math/0202034v2#page=38) as attribution. |
| [Finding](#finding) | [All large weights](../../claims/Yin_C_G0934_v19.md#large) | Signed representation, integral polynomial, positive coefficients, matrix margin, both decompositions of the weight and exclusion of a linear representation. |
| [Finding](#finding) | [Trace criterion](../../claims/Yin_C_G0934_v19.md#linear) | Inverse-pair equality, both directions of (17)–(18), strict residues, integrality, parity and least linear weight. |
| [Finding](#finding) | [Interior root](../../claims/Yin_C_G0934_v19.md#linear-output) | Reversal, disk counts, limiting motion, location, Jensen deficit and prime-weight irreducibility. |
| [Finding](#finding) | [Two records](../../claims/Yin_C_G0934_v19.md#examples) | Membership, unrestricted exclusion at two, both trace polynomials, interlacers, outputs, reversals and the exact minima at three. |
| [Finding](#finding) | [Keeping the same output](../../claims/Yin_C_G0934_v19.md#positive-pairs) | Both endpoint comparisons and continuity in (19), strict positivity, all residues, total weight and the quadratic form from (20). |
| [Finding](#finding) | [Salem restriction](../../claims/Yin_C_G0934_v19.md#discriminant) | Determinant, (21)–(23), each pair type, all higher subsets, finite prime, powers and both lower limits. |
| [Finding](#finding) | [Scope of inputs](../../claims/Yin_C_G0934_v19.md#sources) | Distinction between premises, precedents, source checks, missing attributions and the open uniform assertion. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective and scope of this review only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic normalization, primitive reduction and alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two completion criteria, for comparison with (9) only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 instruction to retain the original arithmetic data, used only to delimit scope. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected observation criterion and R1668. |
| [Finding](#finding) | [Rank setting](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal degree, irreducibility and power preservation. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and full coefficient recovery, without treating the choice of weights as affine. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of (9) and R1890 for the degree reduction. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree attainment, all integer competitors, unit endpoints, reciprocity, all powers and shrinking records. |
| [Finding](#finding) | [Norm selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Part D and R515 only. |
| [Finding](#finding) | [Norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Lower degree, unit and positive measure in part D. |
| [Finding](#finding) | [Norm argument](../../claims/Yin_C_G0231_v1.md#argument) | Only the retained proof of part D. |
| [Finding](#finding) | [Degree descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding counts and norm product in (17)–(19), including equal measure. |
| [Finding](#finding) | [Separation selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Selection of Theorem 1 and (5)–(6) with R1951, independently of any polar bound. |
| [Finding](#finding) | [Exterior sums](../../claims/Yin_C_G0934_v13.md#statement) | Leading modulus, primitive reversal and uniform dichotomy for nonreciprocal irreducibles. |
| [Finding](#finding) | [Bounded multiple](../../claims/Yin_C_G0934_v13.md#proof) | Equation (5) for both entire primitive reduced sides, uniform length, termination and normalization. |
| [Finding](#finding) | [Leading term](../../claims/Yin_C_G0934_v13.md#face) | Equations (6)–(7), relation lattice, specialization, fixed leading phase modulus, average and root persistence. |
| [Finding](#finding) | [Reversed factor](../../claims/Yin_C_G0934_v13.md#gap) | Theorem 1 from coprimality with reversal, bounded height and separation. |
| [Finding](#finding) | [Small records](../../claims/Yin_C_G0934_v13.md#records) | The inclusive logarithmic threshold and all signatures. |
| [Finding](#finding) | [Polar test](../../claims/Yin_C_G0934_v13.md#polar) | Earlier derivative construction as motivation only. |
| [Finding](#finding) | [Pair selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Decision for (2) and the scope of R1473. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Definition on integer pairs and the bounded presentation in (2). |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorants, energy and first surviving integer coefficient. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Both digit estimates and order of choices. |
| [Finding](#finding) | [Common shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform cardinality, recursion and small intermediate band. |
| [Finding](#finding) | [Short relation](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit, restored tails and nonzero exact presentation. |
| [Finding](#finding) | [Common-factor removal](../../claims/Yin_C_G0147_v154.md#descent) | Reduction through terminal residuals, keeping the earlier monic qualification. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on algebraic components with trivial torsion twists and ALS15 comparison. |
| [Finding](#finding) | [Laurent restriction](../../claims/Yin_C_G0345_v236.md#descent) | Geometric coprimality, exact relation, primitive quotient and finite branching. |
| [Finding](#finding) | [Field criterion](../../claims/Yin_C_G0934_v16.md#statement) | Additional field hypothesis for comparison only. |
| [Finding](#finding) | [Field obstructions](../../claims/Yin_C_G0934_v16.md#limitations) | Small ideals and real trace places under that hypothesis only. |
| [Finding](#finding) | [Inverse coordinates](../../claims/Yin_C_G0904_v28.md#contraction) | Precedent for clearing inverse entries, separate from the proof of (7). |
| [Finding](#finding) | [Positive residues](../../claims/Yin_C_G0345_v34.md#interlacer) | Trace residues and interlacing as a comparison only. |
| [Finding](#finding) | [Bilateral moments](../../claims/Yin_C_G0914_v26.md#cap) | Comparison with equal inverse-pair weights under integral moments only. |
| [Finding](#finding) | [Example selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selection of the record comparison and R562 v1494. |
| [Finding](#finding) | [Finite pair](../../claims/Yin_C_G0901_v377.md#statement) | Exact coefficient lists and consecutive strict record assertion. |
| [Finding](#finding) | [Finite identification](../../claims/Yin_C_G0901_v377.md#records) | Reported catalogue coverage, sign and power substitutions, rational intervals and Salem signatures. |
| [Finding](#finding) | [Subplastic reduction](../../claims/Yin_C_G0901_v163.md#rows) | Positive irreducible competitor at strict decreases and invariance under the allowed substitutions. |
| [Finding](#finding) | [Interlacer selection](../../claims/Yin_C_G0904_v75.md#decision-expansive-displacement-equivalence-reviewed) | Adoption of the finite interlacer check with R562 v1716. |
| [Finding](#finding) | [Degree-ten interlacer](../../claims/Yin_C_G0904_v75.md#lehmer) | Four separated roots and the values at two only. |
| [Finding](#finding) | [Size selection](../../claims/Yin_C_G0904_v71.md#decision-integral-salem-axis-cost-reviewed) | Adopted discriminant comparison and trace intervals with R562 v1708. |
| [Finding](#finding) | [Salem parameters](../../claims/Yin_C_G0904_v71.md#statement) | Actual degree and polynomial discriminant convention. |
| [Finding](#finding) | [Discriminant growth](../../claims/Yin_C_G0904_v71.md#size) | Power preservation, escape, prime choice and lower limit for the product of total logarithmic measure and normalized discriminant. |
| [Finding](#finding) | [Trace intervals](../../claims/Yin_C_G0904_v71.md#lehmer) | Five rational isolation intervals and the degree-five trace polynomial only. |
| [Finding](#finding) | [Finite-prime selection](../../claims/Yin_C_G0219_v1.md#decision-complete-retained-proof-adoption) | Part A and R509 at its self-review scope. |
| [Finding](#finding) | [Prime inequality](../../claims/Yin_C_G0219_v1.md#statement) | Nonzero nontorsion algebraic integer and degree-preserving prime in part A. |
| [Finding](#finding) | [Determinant argument](../../claims/Yin_C_G0219_v1.md#argument) | Single-prime part of the retained proof only. |
| [Finding](#finding) | [Direct finite bound](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Resultant divisibility and nonvanishing, discriminant comparison, Hadamard exponent and exact denominator. |
| [Finding](#finding) | [Escape](../../claims/Yin_C_G0219_v1.md#discriminant-escape) | Fixed-prime exclusion of bounded normalized discriminants under all-power preservation. |
| [Finding](#finding) | [Finite calculation](../../computations/programs/Yin_J_G0194/readme.md#records) | Scope of the record check through degree ten. |
| [Finding](#finding) | [Record verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Read the record comparisons and rational boxes in verify_records, without running the unrelated quotient and lift tests. |
| [Finding](#finding) | [Exact cutoff](../../computations/programs/Yin_J_G0188/radial_cores.py) | Ran compare_measure at six fifths on the eight relevant rows with integer powers of the cutoff. |
| [Finding](#finding) | [Trace helper](../../computations/programs/Yin_J_G0187/small_cores.py) | Imports and recurrence for trace_from_half on the two catalogue representatives. |
| [Finding](#finding) | [Catalogue reader](../../computations/programs/Yin_J_G0185/pole_catalogue.py) | Used table_rows for degree selection and reflection of the half rows. |
| [Finding](#finding) | [Root squaring](../../computations/programs/Yin_J_G0144/pilot.py) | Used graeffe on reciprocal polynomials of even degree. |
| [Finding](#finding) | [Catalogue edition](../literature/Mos26/readme.md#complete-small-cores) | Reported completeness and one sign representative per primitive core. |
| [Finding](#finding) | [Original catalogue](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | 31 May 2026 header and coefficient rows 152 and 154–160, selected through degree ten. |
| [Finding](#finding) | [Published coverage](../literature/MRW08/Yin_U001.md#mrw08-u001) | Primitivity, Theorem 1, Table 1 and reported search range as needed through degree ten. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization, logarithmic singularities, leading coefficient and multiplicity. |
| [Finding](#finding) | [Lawton specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for a fixed Laurent polynomial including torus zeros in v13. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I (1.2) with nonzero center, boundary zeros and interior multiplicities. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169 for monic irreducibles excluding roots zero and one. |
| [Finding](#finding) | [Kronecker normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Integer measure-one classification with signs, products and multiplicities. |
| [Finding](#finding) | [Kronecker cross-check](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 proof by root squaring, used only for the measure-one characterization. |
| [Finding](#finding) | [Cyclotomic roots](../literature/Bel17/Yin_U001.md#bel17-u001) | All primitive roots of each order, integral coefficients and irreducibility. |
| [Finding](#finding) | [Determinant source](../literature/Mat96/Yin_U001.md#mat96-u001) | Scope and nontorsion restriction of the finite construction. |
| [Finding](#finding) | [Finite specialization](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Comparison with (5)–(7) for a single good prime, with the sharper exponent established in C219. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for a prime in every sufficiently large fixed relative interval. |
| [Finding](#finding) | [Earlier BBL09 unit](../literature/BBL09/Yin_U001.md#bbl09-u001) | Scope limited to the Newton specialization and related conventions. |
| [Finding](#finding) | [BBL09 edition](../../literature/pdf/BBL09--arxiv-v2.pdf#page=1) | Title and version arXiv:0707.2340v2. |
| [Finding](#finding) | [Stability conventions](../../literature/pdf/BBL09--arxiv-v2.pdf#page=9) | Definitions 2.9–2.10 for the upper half-plane and the normalized generating polynomial. |
| [Finding](#finding) | [Rayleigh criterion](../../literature/pdf/BBL09--arxiv-v2.pdf#page=21) | Theorem 4.1 on real multiaffine polynomials and the homogenization and hyperbolicity conventions in §4.1. |
| [Finding](#finding) | [Hyperbolicity](../../literature/pdf/BBL09--arxiv-v2.pdf#page=23) | Theorem 4.5 on p. 23 with the conventions of pp. 21–22, especially (2) and (4) in both directions for nonnegative coefficients. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, both orders for nonnegative Borel functions on finite products. |
| [Finding](#finding) | [Primitive factors](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content and factorization over the integers and rationals. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent check of C933 v35 (9), including the exact norm descent. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the all-power norm product in C231. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent coverage of v13 (1), (5)–(7), the pair proof and the small record class. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Earlier independent check of the height proof through collision, compared by passage. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Current C147 v199 digest and independent check through the exact relation. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Independent coverage of the original-pair descent at its monic scope. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent check of the BMZ07 character and the lattice restriction. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the earlier rank criterion only. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent verification of the finite record comparison, rational boxes and reported catalogue scope. |
| [Finding](#finding) | [R562 v1716](Yin_R_G0562_v1716.md#finding) | Independent check of the specific degree-ten interlacer and its trace intervals. |
| [Finding](#finding) | [R509](Yin_R_G0509_v1.md#current-finite-prime-finding) | Self-review of C219 part A, including the full determinant exponent. |
| [Finding](#finding) | [R562 v1708](Yin_R_G0562_v1708.md#finding) | Independent coverage of C904 v71 for the trace intervals, finite-prime comparison and Salem limit. |
| [Finding](#finding) | [R562 v1645](Yin_R_G0562_v1645.md#trace-derivative-contraction) | Independent review of the earlier inverse-variable proof only. |
| [Finding](#finding) | [R1953](Yin_R_G1953_v1.md#finding) | Independent coverage of the earlier field obstructions for comparison only. |
