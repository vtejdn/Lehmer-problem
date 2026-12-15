---
author: Yin
---

# Common normality on fixed inverse pairs and unbounded integral ranks in C926 v47

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T11:00 UTC I found the full [classification](../../claims/Yin_C_G0926_v47.md#statement), [integral bounds](../../claims/Yin_C_G0926_v47.md#binary-statement) and [Salem examples](../../claims/Yin_C_G0926_v47.md#example-statement) supported, including (1)–(16) and the limiting assertions.
I found no blocking mathematical defect.
Necessity uses a sufficiently large degree at each fixed measure ceiling.
Sufficiency, the rank formula and the conditional integral bounds have no such threshold.

I reviewed for Yin as a separate Codex agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspecting the candidate I verified the working-file SHA-256 `5033054B61899FAE0E912B5E7F3C2514DD396F90DFCE6D3DC6E6EB45393DE72F`.
This finding covers lines 1–482 before any assessment append.
I read the assignment, current rules, Task and allocation constraints, then the candidate, its necessary arguments and relevant source statements.
I formed my first findings before reading earlier project verdicts.
I then compared the decisions, review texts and bindings at the scopes below and checked the remaining source identifications.
There was no project erratum file.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### The fixed-label input from v45

Write \(d=2m\).
The inverse root generates the same field, and positive measure and irreducibility exclude both fixed points of inversion.
Consequently \(J\) is nontrivial, the quadratic equation gives \([K:F]=2\), and the \(J\)-eigenspaces are \(F,\delta F\).
The \(m\) distinct pair traces are real because conjugation fixes each pair.
The monic lift of \(S\) has degree \(2m\) and vanishes at \(\alpha\).
Reciprocity puts \(\alpha^{-1}\) in \(L\), and reducing by the quadratic gives \(L=R\oplus\alpha R\) by independence over \(F\).
In particular \(L\cap F=R\).

In the unweighted evaluation matrix \(V=(x^j)\) with embeddings as rows, \(P_ge_x=e_{gx}\) gives \(g(V)=P_g^{-1}V\).
For a rational matrix \([B]\) this gives \(g(V[B]V^{-1})=P_g^{-1}BP_g\), so entry \((x,y)\) goes to \((gx,gy)\) in (8).
Simple normal eigenlines are mutually orthogonal in the Hermitian complexification.
Real conjugation exchanges conjugate coordinates isometrically, counting both.
The eigenbases are \(e_x\) and \(Be_x\), with Gram matrices \(W\) and \(Z=B^\dagger WB\).
Thus the target metric is \(W\) and the source metric is \(Z\).

Transposing this last equation gives \(\bar B=W^{-1}B^{-t}Z\).
Ratios on the occupied entries lie in \(E\).
Normalizing one vertex in each connected component and solving for factors along its tree preserves every edge equation by the original solution's common row scaling and inverse column scaling.
This allows Galois conjugation of the new algebraic factors without conjugating the metric.
Conjugating back by \(P_g\) gives the inverse-transpose equivalence for \(gcg^{-1}\).
Inverse transpose preserves diagonal equivalence and commutes with relabeling, so an even word gives equivalence to \(B\).
Its factors cancel on occupied rectangles, also after transposition.

Every positive power has degree \(d\), so the compression classes are singletons and a torsion product forces the two roots to be inverses by the quotient test.
The first conclusion of C345 v270 therefore applies at the original degree with \(w=2\), \(b=d/(2u)\gg_M d/\log^{212}(3d)\) and independent alternating actions on the blocks.
I checked the bound and the passage to separate factors against the supporting arguments.
Two distinct labels give independent representatives by equality of their positive heights \(\mu/d\).
Their absolute joint degree in a block is at most \(\min(2db,d^2)\), so AD99 Theorem 1.6 gives the exponent \(2(3(3!)^2-2)=212\).
Competing minimal block systems would give \(bb'\le d/2\), impossible at this bound.
The primitive alternatives in v268 and the separate exclusion in v269 leave the natural \(A_b,S_b\) actions.
The block kernel projects normally with index at most \(u!<b!/2\), so its derived group surjects on each simple \(A_b\).
The subdirect decomposition and the identification of point stabilizers for \(b\ge9\) in v270 would give a block of equal stabilizers of size between two and \(u\) for any linked factors, contradicting the same size bound.
Thus one can prescribe a three-cycle on one block alone.

I checked how the uniform hypotheses pass through C345 v264 and v266–v269, reusing their independent reviews and the source statements listed below.
The permutations of the roots over a block act faithfully on the multiplicative group they generate modulo torsion.
This finite matrix group injects modulo three, so a block of size \(b\) has multiplicative rank at least \(\sqrt{\log_3 b}\).
For \(k\) independent roots over that block, the relative joint degree over \(\mathbb Q^{\rm ab}\) is at most \(2^ku\) times the order of the induced group on the block.
With \(k\) the integer part of a sufficiently small fixed multiple of \(V(d)\) in v264, both \(\log c_2(k)\) and \(\kappa_2(k)\) in Del09 are at most \((\log d)^{1/3}\).
An order at most \(d^{k/2}\) would give a log degree at most \((3k/4)\log d\) and a remaining cost \(o(k\log d)\), short of \(k\log(d/\mu)\).
At an ordinary pair each third label gives an independent triple, so the bound on its orbit excludes sparse invariant graphs and the short exchanges in subset and Cartesian actions.
The binary affine case uses the ordinary pair after projection and removal of repeats.
Translation preserves independence of the four triples of the affine plane, so the fourth point projects off the chosen ordinary line.
The resulting quartet has joint degree \(O(d^3)\), impossible by Del09, while in odd characteristic a pair fixes a third point.
The regular subblock argument excludes a solvable radical.
The diagonal and regular cases in v268 contradict either the graph bound or the order bound, and the bounded-base theorem leaves the stated alternatives after the equal-partition exclusion.

For the classical cases the faithful degree bound \(b\ge Q^{n/4}\) outside bounded exceptions and the outer index bound \(e\ll n\log(2Q)\) use the module field size \(Q\).
Since the induced group has order at most \(eQ^{n^2}\) but grows faster than every power of \(b\), the natural dimension \(n\) tends to infinity and \(eQ^2=b^{o(1)}\).
The translation configurations in v269 give \(j\) independent roots for some \(j\in\{3,4\}\) of joint degree \(O_j(d^{j-1}e(Q^2+Q+1))\), impossible at bounded measure by Del09.
I checked the alternative large-dimension orbit counts against the order bound, the use of Witt extension with zero ambient radical, both refinement types and the separate radical projection in odd dimension over an even field.
This is the uniform exclusion needed for the action on individual labels.

For the real roots I checked the actual upper estimate of C926 v18 (4) at depth \(1/d\).
With \(s_j=\sum_x (x/\max(1,|x|)^2)^j\), it gives
\[
 \sum_{j\ge1}e^{-j/d}|s_j|^2/j
 \le d\log(2d)+2(d-1)\mu+(d-1)/2.
\]
The diagonal factors are at least \(1/(2d)\).
On the ordered off-diagonal pairs the damped reflected distances cost \(1/(2d)\) each plus both radial logarithms, and the original distances multiply to the absolute nonzero integral discriminant.
For \(t=d^{-1/2}\), the geometric series converge absolutely.
Pairing \(e^{-j/d}s_{2j}/\sqrt{2j}\) with \(\sqrt{2j}e^{-(t-1/d)j}\) gives \(O_M(d\sqrt{\log(2d)})\), since the second squared norm is \(O(d)\).
Every real part in the kernel sum is nonnegative.
Outside at most \(2M/t\) roots by reciprocity, a real root contributes at least \(1/(3t)\) since its damped reflected square is at least \(e^{-3t}\).
The real count is \(O_M(\sqrt{d\log(2d)})=o(b)\).
Positivity forces a real pair, so its block is mixed.
A mixed three-cycle changes exactly two positions of the flip set of \(c\), regardless of the signs in its lift \(g\).
Hence \(cgcg^{-1}\) is a double flip in the even subgroup \(N\).
Normality, the alternating actions and transitivity on blocks give every required double flip.

### Necessity and sufficiency with two metrics

In the commuting case, \(F\)-linearity and the values at \(1,\alpha\) determine \(M_a+M_eJ\).
At a nonreal pair the inner product of the two columns is \((w_\sigma+w_{\sigma J})\overline{\sigma(a)}\sigma(e)\).
Orthogonality forces \(a=0\) or \(e=0\), and the stated choices of \(s,t,T\) work with any positive \(p_i\).

Otherwise one off-pair entry is nonzero.
Transitivity and covariance give nonempty off-pair support in every row and column.
A flip at \(i\) and a spare label avoiding the chosen column shows equality of the two row supports there.
For two occupied columns \(y,z\) one can avoid both labels when choosing the spare and still choose two further unused labels in the block.
The fourth power of a lift of the three-cycle on \(i\) and those two labels still induces that cycle and kills every flip off it.
It fixes \(y,z\) individually and carries the occupied row to a row fixed by the double flip.
Only this last flip needs the even-word equivalence.
Cancellation in the resulting rectangle identifies the two row ratios, including for two columns on the same label.
One occupied column suffices by support equality alone.
Transposition gives the corresponding column calculation.
Thus both restricted ranks are exactly one, giving the dimensions in (9).

In (10), the equation \(S(H)=0\) gives \(H\)-stability on both sides.
At the distinct traces the Lagrange projectors span the powers of \(H\) through degree \(m-1\).
Over \(E\), left projection of \([B,H]\) isolates the row images and right projection isolates the column kernels since the off-diagonal factors \(\tau_j-\tau_i\) are nonzero.
Scalar extension preserves these finite sums and intersections.
Each rational space therefore has dimension \(m\), hence is an \(F\)-line.
For \(j\ne i\), \(Y_i\perp_Z V_j\) implies \(BY_i\perp_W BV_j\).
As \(BY_i\subset V_i\), this gives orthogonality to each \(B_{ij}V_j\).
Dimension and the isometry give both equalities in (11).
The complements split by labels, so the rational spaces on the left of (11) are \(H\)-stable.
On \(Y\), vanishing of the commutator and \(H\)-stability give \(F\)-linearity of \(B|_Y\).

For orthogonal \(vF,wF\), projection to one nonreal pair gives the sum of the two values of \(w/v\) after division by the common weight and \(|\sigma v|^2\).
Here \(\sigma J=\bar\sigma\) at that pair, even when \(J\) does not act as complex conjugation at other pairs.
Injectivity gives \(w/v\in\delta F\).
Thus \(B^{-1}X=sF\) forces \(Y=\delta sF\), and \(BY=\delta X\) gives \(t=B(\delta s)/\delta\) generating \(X\).
The remaining restriction \(a\mapsto t^{-1}B(sa)\) is a rational bijection of \(F\).

On each label, the directions \(1,\delta\) have inner product \(\sigma(\delta)\) times the difference of the rescaled weights.
Both differences vanish, including at the real pairs.
Since \(B|_Y\) intertwines the projectors, the projected \(\delta\) direction has the same squared norm on both sides.
Cancelling \(2|\sigma\delta|^2>0\) identifies the common rescaled weight \(p_i/2\), giving (12) and then (2).
Conversely (12) defines positive conjugation-compatible weights for any \(s,t\) in (1).
The opposite signs of \(\delta\) cancel the two cross terms.
Equation (2) extends to the real space by continuity, and polarization gives (7) with the common metric \(W\) for both operators.
This direction works even without a nonreal pair.

In the target coordinates \(C\) is the direct sum of \(TUT^{-1}-U\) and zero.
Multiplying on the right by \(B\) preserves the rank, giving (3).
If this rank vanishes then \(T\) commutes with \(\mathbb Q[U]\) and acts by multiplication by \(T(1)\).
The diagonal isometry forces every embedding of this element to be \(1\) or \(-1\), and injectivity of even one embedding gives \(T=\pm I\).
Substitution gives \(M_{t/s}\) and \(-M_{t/J(s)}J\), respectively.
Both commute with \(H\).

### The integral bounds and the two ranks in (15)

The lattice \(\Lambda=L\cap tF\) is full in \(tF\) by clearing rational denominators and primitive by intersection.
Assuming only \(C(L)\subseteq L\) in addition to (1)–(2), we have \(C(L)\subseteq\Lambda\) and \(H\Lambda\subseteq\Lambda\).
For \(x\in\Lambda\), \(C(\delta x)=0\) and \(Ax\in L\), giving \(CHx=2CAx\in2\Lambda\).
Thus \(k\) is at most the nullity of \(H\) modulo two on \(\Lambda\).
Primitivity embeds this kernel into the full-order kernel.
There \(z\) is a unit and multiplication by \((z+1)^2\) has kernel generated by \(\bar P/\gcd(\bar P,(z+1)^2)\) modulo \(\bar P\), also for repeated factors.
The other bound follows from \(\left|\det(H|_{tF})\right|=|S(0)|\ne0\), since a zero trace would imply a torsion root.
Integral lifts of swaps and row additions produce at least \(h\) even rows for a matrix of nullity \(h\) modulo two.
This proves (4).

The traces are real, so \(H\) and \(BHB^{-1}\) are self-adjoint in \(W\), and so is their difference.
For \(r>0\) exactly \(r\) eigenvalues are nonzero, all on \(tF\).
Up to sign their product is the degree \(m-r\) coefficient of the characteristic polynomial on \(\Lambda\).
Each principal minor contributing to it has binary rank at most \(k\le r\), giving a divisor \(2^{r-k}\) by the same row argument.
The coefficient cannot vanish, and its modulus equals the top nonzero exterior norm in an orthonormal eigenbasis.
This proves (5) also when \(r=m\) or \(k=r\).

The projection to the first summand of \(x/s\) is the half-sum with its \(J\)-image.
The displayed order test follows on the full power basis since \(\det_{\mathbb Q} B=N_{K/\mathbb Q}(t/s)\det_{\mathbb Q} T\) and (2) gives \(|\det_{\mathbb Q}T|=1\).
For \(s=t=1\) the first coordinate of \(a+\alpha b\) is \(a+\tau b/2\).
Testing the two independent \(R\)-summands and using \(L\cap F=R\) gives both necessary conditions in (14).
They give inclusion by (13) and equality by the determinant.

The trace form on \(F\) is positive definite with rational pairings.
Monic orthogonalization keeps the basis rational.
For \(0\le j<m-1\) the coefficient of \(q_{j+1}\) in \(Uq_j\) is one, and that of \(q_j\) in \(Uq_{j+1}\) is \(\|q_{j+1}\|^2/\|q_j\|^2>0\).
Self-adjointness and degree exclude all further diagonals, including in the last column.
Alternating signs change exactly the neighboring entries, so the difference has zero diagonal and both neighboring diagonals nonzero.
Its leading determinants alternate between nonzero even sizes and zero odd sizes by expansion at the last row.
Thus \(r=2\lfloor m/2\rfloor\), using the preceding even minor for odd \(m\).
For any \(F\)-linear \(D\), the rank of \([B-D,H]\) is at most twice that of \(B-D\).
With \(D=I\) the latter rank counts exactly the negative signs, proving the minimum.
The equal source and target weights here give an orthogonal involution without any general integrality conclusion.

### An integral family on the full order

Sut21, Theorem 18.1, supplies arbitrarily large primes in the fixed reduced class \(1\bmod30\).
Then \(m\ge31\) is odd and \(n=2m-2\) is divisible by 60.
I checked the general arguments of C345 v131 at these indices, independently of its two special recursions.
The cubic has discriminant \(-23\) and its nonreal pair has modulus \(\theta^{-1/2}\).
Strict Rouché comparison of \(z^nf\) with the perturbation \(-t f^*\) for \(0<t<1\) gives \(n+2\) interior zeros.
Continuity at \(t=1\) permits at most one exterior zero with multiplicity.
The derivative \(7-n<0\) at one and the positive value at \(\theta\) give exactly one such zero \(\beta_n\in(1,\theta)\).
Anti-reciprocity supplies its inverse.
The irreducible monic unit factor containing either must contain both by the product of moduli, and all remaining factors are cyclotomic by Kronecker.
At \(\beta_n\) the next numerator has sign given by \((\beta_n-1)\beta_n^nf(\beta_n)<0\).
Hence \(\beta_n\) increases and \(f(\beta_n)=\beta_n^{-n}f^*(\beta_n)\to0\) since \(\beta_n\ge\beta_8>1\).
The limit is \(\theta\).

In the three conductor cases the exponents of the comparison conjugates are \(2,\ 1+d'/2,\ 2+d'/2\) for conductor \(d'\) odd, divisible by four, or twice an odd number, respectively.
They are units in their respective cases, and even \(n\) removes the extra signs.
I multiplied out the three eliminants and checked the remainders by exact integer polynomial arithmetic.
The possible orders are \(1,3,5,12,30\), with unique residues \(1,2,4,6\) for the last four.
None of these four residues occurs for \(60\mid n\), and division removes the simple root at one.
Thus (16) gives the whole irreducible degree \(2m\) polynomial.
For any \(j\ge1\), an equality \(x^j=y^j\) for distinct roots would, after sending \(x\) to \(\beta_n\), give a second exterior root.
This proves degree preservation for every positive power.
The action on the \(m\) inverse pairs is transitive, so any block size divides the prime \(m\) and \(u=1\).

The two initial lifts are \(z^2+z+1\) and \(z^4+1\).
Their recurrence with coefficients \(1+z^2,-z^2\) propagates the formula with numerator \(z^{2j-1}f-f^*\).
Restoring the last diagonal adds \(L_{m-1}\), whose lift with prefactor \(z^m\) contributes \(z\widehat L_{m-1}\).
The sum cancels \(z+1\) from \(z^2-1\), giving exactly \(P_n\) on this progression.
The lift is injective, so \(Q_m\) has characteristic polynomial \(S\).
The columns \(Q_m^j e_1\) form a triangular integer matrix with diagonal one, identifying all of \(R\) with \(\mathbb Z^m\).
Symmetry and simple spectrum give positive diagonal embedding weights for the pulled-back form.
The alternating signs preserve this form and are the identity modulo two on \(R\).
Equation (14) therefore gives an automorphism of \(L\) with inverse itself, and (12) gives \(W=Z\).

Conjugating \(Q_m\) changes the signs of both neighboring diagonals alone.
Thus \(C\) is \(-2N_m\) on \(F\) and zero on \(\delta F\), giving \(r=m-1\) and minimum distance \((m-1)/2\).
For \(m=2a+1\), \(S(0)=3(-1)^a\), so multiplication by \(\tau\) is invertible modulo two on \(R\).
Although \(k=0\), the \(\alpha b\) term has image \(-N_m\Psi(\tau b)\) in path coordinates.
The determinants at sizes \(m-1\) and \(m\), respectively \(\pm1\) and zero, give binary rank \(m-1\), retained by the injection into \(L/2L\).
The recurrence for \(d_j\) gives \(d_{2a}(0)=(-1)^a\) and \(d'_{2a+1}(0)=(-1)^a(a+1)\) by differentiation and induction.
The simple zero leaves absolute eigenvalue product \(a+1\), so scaling gives the exact exterior norm \(2^{m-1}(m+1)/2\).

### Source checks and limits

I checked [R1852](Yin_R_G1852_v1.md#finding) and the [selected v45 decision](../../claims/Yin_C_G0926_v45.md#decision-rank-over-inverse-pairs) after forming my findings.
Lines 1–344 still have SHA-256 `FF72CD424812F8CBBD82B2F8F4A5740EAFC9F109C316C7CEE733274D731EABF0` after the decision append.
R1852 covers (4), (4a), (5), (7) and the fixed-label argument at every fixed \(M\).
The v45 proof cites v18 (4) directly, while the decision table inspected at review time lists v42's comparison but omits the direct v18 dependency.
That registration detail does not leave a mathematical premise unresolved.
R1852 binds the estimate, and I verified it above.
The reviewed prefixes for v29 and v32 match R1826 and R1830.
I could not match the older hashes in R1620 and R1642 to current v10 and v18 line prefixes, so I checked the current metric and energy arguments directly and used those older findings for comparison only.

For the alternating actions I checked the uniformity and interfaces against the fixed arguments and their independent reviews.
R562 v270 uses v269 at statement scope.
I checked the separate review R562 v269, including the two-subspace and characteristic-two alternatives.
I used the recorded source inspections for the height products and group results, the prime supply, Rouché and Kronecker at statement and applicability depth without auditing the original proofs anew.
The exterior norm convention agrees with Tro22, Propositions 2.34(1) and 2.36, as checked in R1852.
For attribution I also checked [NIST DLMF §18.2](https://dlmf.nist.gov/18.2#iv), version 1.2.8, equations 18.2.3 and 18.2.11_4–18.2.11_6 and the finite-set remark.
The trace form has unit weights on \(m\) distinct real points, and the monic recurrence has positive backward coefficients through the last basis vector.
These formulas identify the classical calculation in (15).
The proof establishes rationality and the rank assertions locally.
I found no unresolved source issue for v47.

Reading all coefficients of (16) has rank \(m\) on the reciprocal perturbation space of C910 v16, and the arithmetic argument uses the entire power order.
The path example uses sufficiency alone.
With a moved label and sufficiently large degree at fixed \(M\), v45 (1) gives rank distance at most \(q\le2u\) and \(r\le2q\le4u\) under common normality.
No lattice volume inequality from v45 is needed here.
With the fixed ceiling \(M=\log\theta\), for every constant \(K_0>0\) and degree threshold there are admissible integral examples above that threshold with both \(r>K_0u\) and minimum rank distance \(>K_0u\).
This disproves each proposed uniform \(O_M(u)\) extension to fixed labels while leaving the moving-label result of v45 intact.
The example gives no such conclusion for arbitrarily small ceilings.
Its measures tend to \(\log\theta>0\), and (15) alone has no integrality guarantee.
Neither alternative of the unrestricted Lehmer contract follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v47 statement](../../claims/Yin_C_G0926_v47.md#statement) | All assumptions, the threshold depending only on \(M\), both implications, (1)–(3) and the two commuting forms. |
| [Finding](#finding) | [Integral statement](../../claims/Yin_C_G0926_v47.md#binary-statement) | Exact inclusion hypothesis, the restricted rank, both nullity bounds and the nonzero product in (4)–(5). |
| [Finding](#finding) | [Examples statement](../../claims/Yin_C_G0926_v47.md#example-statement) | All assertions of (6), the prime subsequence, degree preservation, measure limit and both proposed bounds. |
| [Finding](#finding) | [Common normality](../../claims/Yin_C_G0926_v47.md#proof) | Embedding coordinates, two Gram matrices, uniform group inputs, nonreal pair and commuting case. |
| [Finding](#finding) | [Restricted rows and columns](../../claims/Yin_C_G0926_v47.md#pairs) | Covariance, spare labels, fourth power, same-label columns, transpose and exact dimensions in (9). |
| [Finding](#finding) | [Rational descent](../../claims/Yin_C_G0926_v47.md#descent) | Projectors, both rational spaces and complements, involution eigenspaces and the choices of \(s,t,T\). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0926_v47.md#weights) | Rescaling, (12), both pair types, converse in every degree, (3) and the zero rank criterion. |
| [Finding](#finding) | [Integral reduction](../../claims/Yin_C_G0926_v47.md#binary) | Primitivity, full quotient, determinant valuation, principal minors and self-adjoint exterior product. |
| [Finding](#finding) | [Order test](../../claims/Yin_C_G0926_v47.md#order) | General membership and norm tests, the half-sum and both directions of (14). |
| [Finding](#finding) | [Rational examples](../../claims/Yin_C_G0926_v47.md#rational-rank) | Rational orthogonalization, nonzero neighboring entries, parity, exact rank and attainment of (15). |
| [Finding](#finding) | [Salem path](../../claims/Yin_C_G0926_v47.md#path) | Prime supply, (16), conductor exclusions, all powers, block count, lifted recurrence, lattice basis and metric. |
| [Finding](#finding) | [Integral involution](../../claims/Yin_C_G0926_v47.md#integral-example) | Integrality in both directions, rank distance, two distinct binary ranks, derivative and exact exterior norm. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v47.md#scope) | Role of v45, comparison with v46, arithmetic observation, exact failed extension and limits for G0001. |
| [Finding](#finding) | [C926 v45 hypotheses](../../claims/Yin_C_G0926_v45.md#statement) | Common hypotheses and the moving-label restriction on (1), used for comparison only for the two rank bounds. |
| [Finding](#finding) | [C926 v45 evaluation](../../claims/Yin_C_G0926_v45.md#proof) | Permutation convention, (4) and (4a), real structure and arbitrary normal metrics. |
| [Finding](#finding) | [C926 v45 equivalences](../../claims/Yin_C_G0926_v45.md#diagonal) | Algebraic diagonal factors, even products in (5), rectangle (7) and transpose. |
| [Finding](#finding) | [C926 v45 labels](../../claims/Yin_C_G0926_v45.md#labels) | Original degree, singleton compression, trace fibers and independent block actions. |
| [Finding](#finding) | [C926 v45 fixed labels](../../claims/Yin_C_G0926_v45.md#fixed-labels) | Bound for every fixed ceiling, existence of a nonreal pair and all within-block double flips in the even subgroup. |
| [Finding](#finding) | [C926 v45 comparison](../../claims/Yin_C_G0926_v45.md#scope) | Limits of the even subgroup and the absence of a general fixed-label rank conclusion. |
| [Finding](#finding) | [C926 v45 selection](../../claims/Yin_C_G0926_v45.md#decision-rank-over-inverse-pairs) | Selected arguments and R1852 at the above scopes, including the direct citation of v18 in the proof. |
| [Finding](#finding) | [R1852](Yin_R_G1852_v1.md#finding) | Independent finding on the matching v45 input for (4), (4a), (5), (7), the block action, fixed labels and exterior norm convention. |
| [Finding](#finding) | [C926 v1 conventions](../../claims/Yin_C_G0926_v1.md#statement) | Normality with respect to the real adjoint and induced exterior operator norms. |
| [Finding](#finding) | [C926 v6 trace field](../../claims/Yin_C_G0926_v6.md#metrics) | Quadratic extension, integral direct sum and both extensions of a trace embedding only. |
| [Finding](#finding) | [C926 v10 coordinates](../../claims/Yin_C_G0926_v10.md#metrics) | Real structure and multiplicities of the embedding coordinates. |
| [Finding](#finding) | [C926 v10 normal metrics](../../claims/Yin_C_G0926_v10.md#trace) | Positive conjugation-compatible diagonal weights without a covolume requirement here. |
| [Finding](#finding) | [C926 v10 reflection](../../claims/Yin_C_G0926_v10.md#reflected) | Damped comparison on and across the circle and diagonal lower bound. |
| [Finding](#finding) | [C926 v18 setting](../../claims/Yin_C_G0926_v18.md#statement) | Single list at exponent one, with no small-measure lower bound required. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflection, moments, conjugation, ordered pairs and arbitrary positive depth. |
| [Finding](#finding) | [C926 v18 upper estimate](../../claims/Yin_C_G0926_v18.md#distances) | Equation (4) at \(1/d\) for the separable monic integer polynomial, with the original total measure. |
| [Finding](#finding) | [C926 v29 setting](../../claims/Yin_C_G0926_v29.md#statement) | Additional Frobenius congruences distinguished from general rationality. |
| [Finding](#finding) | [C926 v29 covariance](../../claims/Yin_C_G0926_v29.md#coordinates) | Unweighted power basis, simultaneous permutation of indices and support for a rational map. |
| [Finding](#finding) | [C926 v32 setting](../../claims/Yin_C_G0926_v32.md#statement) | Trace and original order with power degree preserved. |
| [Finding](#finding) | [C926 v32 trace](../../claims/Yin_C_G0926_v32.md#trace) | Quadratic decomposition, polynomial substitution and solving on the two field basis elements. |
| [Finding](#finding) | [C926 v32 binary quotient](../../claims/Yin_C_G0926_v32.md#binary) | Polynomial quotient kernel including repeated factors and the invertible power-basis generator. |
| [Finding](#finding) | [C926 v42 labels](../../claims/Yin_C_G0926_v42.md#labels) | Ceiling one and normal closure as antecedents only. |
| [Finding](#finding) | [C926 v42 real roots](../../claims/Yin_C_G0926_v42.md#real) | Earlier real count and mixed triple compared with the general ceiling and even subgroup in v45. |
| [Finding](#finding) | [C926 v46 graph case](../../claims/Yin_C_G0926_v46.md#fixed) | Only the comparison between two shared-row arguments on different operators. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Integral reciprocal input and degree preserved by all positive powers. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Free coefficient space and full-rank recovery, independent of output rank. |
| [Finding](#finding) | [C904 v154 Jacobi basis](../../claims/Yin_C_G0904_v154.md#cut) | Tridiagonalization precedent only, with the monic rational basis checked in v47. |
| [Finding](#finding) | [C904 v122 path](../../claims/Yin_C_G0904_v122.md#examples) | Diagonal convention and recurrence at \(n=60h+8\) for comparison, without transferring irreducibility. |
| [Finding](#finding) | [C345 v131 negative completions](../../claims/Yin_C_G0345_v131.md#minus) | All \(n\ge8\), simple exterior root, reciprocal factor, strict monotonicity and limit. |
| [Finding](#finding) | [C345 v131 conductor test](../../claims/Yin_C_G0345_v131.md#torsion) | All three eliminants, primitive substitutions, four excluded residues and removal of the simple root at one. |
| [Finding](#finding) | [C222 v1 cubic](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Pisot seed, discriminant and root moduli only. |
| [Finding](#finding) | [Sut21](../literature/Sut21/Yin_U001.md#sut21-u001) | Lecture 18, Theorem 18.1, p. 1, infinitely many primes in the fixed class 1 modulo 30. |
| [Finding](#finding) | [Sut21b](../literature/Sut21b/Yin_U001.md#sut21b-u001) | Lecture 19, Theorem 19.16, nonvanishing premise recorded in the source account only. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, strict disk comparison with multiplicity before the limit. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | Selected source edition, total measure and Kronecker convention used in C345 v131. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure-one criterion at p. 322 for the remaining monic unit factors and height conversion. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–3.3.2 at the distinct trace values for the projectors in (10). |
| [Finding](#finding) | [Nat26 finite support](../../literature/pdf/Nat26/section-18-2.html#E3) | DLMF 1.2.8, equation 18.2.3, the finite positive discrete inner product. |
| [Finding](#finding) | [Nat26 monic coefficients](../../literature/pdf/Nat26/section-18-2.html#E11_4) | Squared-norm ratio for the backward coefficient. |
| [Finding](#finding) | [Nat26 recurrence](../../literature/pdf/Nat26/section-18-2.html#E11_5) | Three terms for monic polynomials and the finite-set remark before 18.2.11_9. |
| [Finding](#finding) | [Nat26 positivity](../../literature/pdf/Nat26/section-18-2.html#E11_6) | Strict positivity of the existing backward coefficients. |
| [Finding](#finding) | [R1630 source check](Yin_R_G1630_v1.md#source-completeness-and-decision-scope) | Tro22, Winter 2022, p. 18, exterior composition and singular products only. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | First conclusion only, with the original degree, two roots per label, uniform block count and separate alternating actions. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Minimal blocks, kernel index, matching natural stabilizers and exclusion of linked factors. |
| [Finding](#finding) | [C345 v264 parameters](../../claims/Yin_C_G0345_v264.md#statement) | Compressed degree, total height and the dimension scale in the order estimate. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton classes, multiplicative independence of two labels and primitivity on a minimal block. |
| [Finding](#finding) | [C345 v264 size](../../claims/Yin_C_G0345_v264.md#block) | Absolute pair degree and exponent 212, uniform rank growth and the tuple degree estimate. |
| [Finding](#finding) | [C345 v264 order](../../claims/Yin_C_G0345_v264.md#order) | Growing number of independent coordinates and superpolynomial size of each induced group. |
| [Finding](#finding) | [C345 v260 constants](../../claims/Yin_C_G0345_v260.md#intermediate) | Growth of the two dimension penalties in Del09 only. |
| [Finding](#finding) | [C345 v266 setting](../../claims/Yin_C_G0345_v266.md#statement) | A simultaneous lower bound for all third-label orbits of one pair. |
| [Finding](#finding) | [C345 v266 ordinary line](../../claims/Yin_C_G0345_v266.md#ordinary) | Projective projection, ordinary pair, independent triples and relative joint degree. |
| [Finding](#finding) | [C345 v266 actions](../../claims/Yin_C_G0345_v266.md#pairs) | Subset and Cartesian exchanges giving short orbits. |
| [Finding](#finding) | [C345 v267 radical](../../claims/Yin_C_G0345_v267.md#statement) | Trivial radical for the induced permutation action. |
| [Finding](#finding) | [C345 v267 affine case](../../claims/Yin_C_G0345_v267.md#affine) | Odd fixed point and binary independent quartet under translations. |
| [Finding](#finding) | [C345 v267 normal orbits](../../claims/Yin_C_G0345_v267.md#normal) | Passage to a regular elementary abelian group on a nontrivial subblock. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Natural alternating or symmetric action or a classical subspace action. |
| [Finding](#finding) | [C345 v268 graphs](../../claims/Yin_C_G0345_v268.md#graphs) | Ordinary-pair valency bound including the matching exception. |
| [Finding](#finding) | [C345 v268 simple factors](../../claims/Yin_C_G0345_v268.md#normal) | Stabilizer projections, subdirect induction, diagonal graphs and order restrictions. |
| [Finding](#finding) | [C345 v268 bases](../../claims/Yin_C_G0345_v268.md#standard) | Bounded bases, nontrivial subset actions and the equal-partition graph. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | All three classical subspace alternatives with varying dimensions and fields. |
| [Finding](#finding) | [C345 v269 field sizes](../../claims/Yin_C_G0345_v269.md#degrees) | Socle degree, outer factors, relative and absolute tuple bounds and uniformity. |
| [Finding](#finding) | [C345 v269 configurations](../../claims/Yin_C_G0345_v269.md#patch) | Translation rank, independent triples and binary quartets with bounded last choices. |
| [Finding](#finding) | [C345 v269 subspaces](../../claims/Yin_C_G0345_v269.md#subspaces) | Linear pairs, Witt extension and the graph counts near maximal dimension. |
| [Finding](#finding) | [C345 v269 even fields](../../claims/Yin_C_G0345_v269.md#refinements) | Both orthogonal types, projected fibers and the odd-dimensional model. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 with two equal positive heights and absolute joint degree. |
| [Finding](#finding) | [Del09](../literature/Del09/Yin_U001.md#del09-u001) | Theorem 1.6 at relative joint degree, with the dimension penalties in the denominator. |
| [Finding](#finding) | [Cox48](../literature/Cox48/readme.md#yin) | Attribution of the planar minimum-distance argument to Kelly on p. 28. |
| [Finding](#finding) | [GK00](../literature/GK00/Yin_U001.md#gk00-u001) | Theorem I and corollary at a nonabelian simple group, bounding its automorphisms. |
| [Finding](#finding) | [LS99 primitive alternatives](../literature/LS99/Yin_U001.md#almost-simple) | Theorem 1.3 for a primitive almost simple group and an ordered base. |
| [Finding](#finding) | [LS99 subspace actions](../literature/LS99/Yin_U001.md#subspace-action) | Single subspaces, two linear configurations and orthogonal stabilizers in even characteristic. |
| [Finding](#finding) | [LS99 least degree](../literature/LS99/Yin_U001.md#least-degree) | Faithful permutation degree and the weaker natural-module field convention in v269. |
| [Finding](#finding) | [Byo15](../literature/Byo15/Yin_U001.md#classical-outer) | Outer factors, field convention and bounded symplectic exceptions. |
| [Finding](#finding) | [Tay92 extension](../literature/Tay92/Yin_U001.md#witt-extension) | Theorem 7.4 for zero ambient radical, with the quadratic form preserved in characteristic two. |
| [Finding](#finding) | [Tay92 index](../literature/Tay92/Yin_U001.md#orthogonal-index) | Reflection generation at large dimension and odd-dimensional symplectic quotient. |
| [Finding](#finding) | [Tay92 Witt indices](../literature/Tay92/Yin_U001.md#finite-indices) | Uniform singular-space dimensions and field conventions. |
| [Finding](#finding) | [R562 v260](Yin_R_G0562_v260.md#finding) | Independent check of the explicit Delsinne penalties and dimension choice. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Independent check of label compression, uniform block size and order growth. |
| [Finding](#finding) | [R562 v266](Yin_R_G0562_v266.md#finding) | Independent check of the ordinary pair and the subset and Cartesian exclusions. |
| [Finding](#finding) | [R562 v267](Yin_R_G0562_v267.md#finding) | Independent check of the affine exclusion and passage to a subblock. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Independent check of the primitive alternatives and subdirect argument. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Independent proof check of the separate classical exclusion including both even-characteristic cases. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent partition argument using the classical exclusion at statement scope. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent check of negative completions, monotone limit and conductor calculation at the general even indices. |
| [Finding](#finding) | [R562 v1775](Yin_R_G0562_v1775.md#finding) | Earlier path recurrence on the progression 8 modulo 60 only. |
| [Finding](#finding) | [R562 v1832](Yin_R_G0562_v1832.md#finding) | Prior Jacobi setting for comparison only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent normality and exterior norm conventions, without using the filtration. |
| [Finding](#finding) | [R1586](Yin_R_G1586_v1.md#finding) | Quadratic field and integral order calculation only, independent of the later measure bound. |
| [Finding](#finding) | [R1620](Yin_R_G1620_v1.md#finding) | Real multiplicities and diagonal metric convention compared with the current argument. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Ordered discriminant and sampling upper bound compared with the current argument. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation rank and need for an actual factorization through the measurements. |
| [Finding](#finding) | [R1826](Yin_R_G1826_v1.md#finding) | Independent covariance and support argument and recorded attributions for the group inputs. |
| [Finding](#finding) | [R1830](Yin_R_G1830_v1.md#finding) | Independent trace field, order basis and full polynomial quotient calculation. |
| [Finding](#finding) | [R1846](Yin_R_G1846_v1.md#finding) | Real count and mixed triple for the earlier ceiling one. |
| [Finding](#finding) | [R1851](Yin_R_G1851_v1.md#finding) | Graph compression comparison only, without using its rank conclusion. |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selection for the normality and norm conventions only. |
| [Finding](#finding) | [C926 v6 decision](../../claims/Yin_C_G0926_v6.md#decision-trace-order-gaussian-events) | Selection for the original quadratic order. |
| [Finding](#finding) | [C926 v10 decision](../../claims/Yin_C_G0926_v10.md#decision-canonical-trace-volume) | Selection for embedding metrics and reflection only. |
| [Finding](#finding) | [C926 v18 decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Selection of the proof containing the upper estimate (4). |
| [Finding](#finding) | [C926 v29 decision](../../claims/Yin_C_G0926_v29.md#decision-row-support-and-norm) | Selection for the rational embedding calculation. |
| [Finding](#finding) | [C926 v32 decision](../../claims/Yin_C_G0926_v32.md#decision-trace-field-and-delay) | Selection for the trace field and repeated-factor reduction. |
| [Finding](#finding) | [C926 v42 decision](../../claims/Yin_C_G0926_v42.md#decision-orthogonal-exclusion) | Selection for the earlier real count and explicit energy inputs. |
| [Finding](#finding) | [C926 v46 decision](../../claims/Yin_C_G0926_v46.md#decision-two-compression-ranks) | Provenance of the graph comparison only. |
| [Finding](#finding) | [C345 v131 decision](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Selection of the general negative completion and conductor arguments. |
| [Finding](#finding) | [C345 v260 decision](../../claims/Yin_C_G0345_v260.md#decision-intermediate-normal-closures-reviewed) | Selection for the dimension costs only. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selection for the label, block and order inputs. |
| [Finding](#finding) | [C345 v266 decision](../../claims/Yin_C_G0345_v266.md#decision-ordinary-lines-reviewed) | Selection for the ordinary pair and exchange estimates. |
| [Finding](#finding) | [C345 v267 decision](../../claims/Yin_C_G0345_v267.md#decision-block-solvable-radicals-reviewed) | Selection for the radical exclusion. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selection for the primitive reduction. |
| [Finding](#finding) | [C345 v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Separate selection for the classical cases. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selection for the alternating factors and uniformity. |
| [Finding](#finding) | [C904 v122 decision](../../claims/Yin_C_G0904_v122.md#decision-hankel-compression-descent-reviewed) | Prior path example only. |
| [Finding](#finding) | [C904 v154 decision](../../claims/Yin_C_G0904_v154.md#decision-rank-one-tail-obstruction) | Prior tridiagonal construction only. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection for the observation threshold. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected question and continuing scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives, for scope only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the unrestricted common question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials, total logarithmic measure and both alternatives. |
| [Finding](#finding) | [December 15 allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Original integer data and scope of the S16 investigation. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Lattice motivation only, with existence on shrinking families left open. |
