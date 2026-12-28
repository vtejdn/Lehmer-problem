---
author: Yin
---

# Individual Mahler measures with variable box dimension and radius

## Finding

On 2026-12-28T15:07 UTC I independently checked the full argument of [C944 v28](../../claims/Yin_C_G0944_v28.md#statement) for Sheng Yin as an isolated agent outside proof development.
The reviewed file before assessment had SHA-256 `6789A3794CF3A646AE35DA907649AC23AACB0323208BC07D758953FC67EC2A2F`.
I first read the fixed text, the necessary mathematical inputs and the arguments used with changing parameters.
I communicated my initial finding before looking at the selected upstream assessments and the verification records for the external inputs.
I received no development discussion, author defense or earlier verdict on this proof.

I find (1), (2) and the stated applications justified at the recorded source scope.
The constant is absolute, with no bound fixed in advance on the number of terms, the integer generators, the common dilation or the remaining factors.
The result gives an individual estimate even among roots with equal orders.
It leaves open the existence of low-cost presentations at prescribed poles and gives no completion of the unrestricted Task.

### The two widths and the coefficient bound

In a counterexample sequence the extreme coefficients eventually make the root a unit.
For a power attaining the minimum over the abelian closure the splitting group acts by a subgroup of roots of unity of order \(l\).
It fixes \(\alpha^l\), which therefore generates the same extension of the abelian closure as that power.
The degree over \(\mathbb Q(z)\) is at most \(l\) by the power equation and at least \(l\) by extension of scalars.
Thus \(\mu=d h(z)\), and every nonzero power of \(z\) has ordinary degree at least \(D\) by minimality and inversion.
The maximal abelian subfield of \(\mathbb Q(z)\) has degree \(d/D\).
The cubic estimate there gives \(d/D\ll\mu Y^3\) and \(Y^3\gg1/\mu>A^k\).
This gives (4) even for a bounded subsequence of \(A\), since \(A\ge4\).

The degree \(l\) separates residues even for negative initial exponents.
A rational circuit inside one residue has one relation up to scale and no proper subsum vanishes.
The vector \((m_jc_j)_j\) is independent of \(c\), so applying \(T\partial_T\) to the relation polynomial gives a nonzero value at \(z\).
Two terms would give a rational unit as a nonzero power of \(z\).
The signed minors of \(t-1\) independent embedding rows have projective height at most \((t-1)Xh(z)+\log(t!)\) in the coefficient length convention.
Primitivity identifies this with a bound on \(\log\mathcal H\).
In particular \(d\le X\ll dY^4\), and \(\log\mathcal H=o(\log d)\) by (4) and \(Xh(z)<A^{-k}Y\).

Projection onto independent rows after selecting the columns is injective, and the adjugate lifts \(e\mathbb Z^{r_0}\) into the integral lattice.
The reduced lifts have row norms bounded by \((4nR)^{O(n)}\), since multiplication by \(J^{-1}\) cancels the factor \(e\) from the projected basis.
Inverting the projected basis then costs at most \((4nR)^{O(n^2)}\).
Dividing \(m\) by its gcd inside this saturated lattice gives the primitive \(u\) and the exponents \(b_j u\) have gcd one.
Simplicity and the nonvanishing of proper subsums persist at \(z^g\).
From \(D\le d_*\le X/g\le bN\), \(N\le A^{O(1)}X/g\) and (4) we obtain \(\log N=\log d+O(\log Y)\), which also excludes rank one and gives \(\mathcal H\le N\) eventually.

### Ramification with varying support

I traced the proof of v1 for the rational ground field.
Inversion of independent rows controls \(1/\omega\), and the largest gap gives \(Nh(z^g)\le(t-1)\log\mathcal H/\omega\).
The ratio of the product of the reduced basis lengths to the covolume is at most \(2^{n(n-1)/4}\), and the dual vector bound \(V\) also costs \(A^{O(1)}\).
If every row were short the log product would be at most \(n B_*\log\log N=o(\log N)\), contradicting the covolume lower bound.
The basis of the kernel of the short rows enters the height sum through the logarithm of its maximum length.

For a long row the transverse derivative is nonzero at each critical label by definition.
The graph has contact order between two and \(t-1\) by the binomial Vandermonde, giving isolation even with a common component elsewhere.
After removing the gcd, the rank of the specialized Sylvester map drops by at least the number of distinct isolated points over that coordinate.
The corresponding minor of generic rank thus retains that many zeros with multiplicity.
Its size is at most \(4bC'\), its degree at most \(8b^2B'C'\), and its log length at most \(A^{O(1)}C'\log N\).
The reversed projection interchanges \(B'\) and \(C'\).
Together the two sums of heights cost \(A^{O(1)}B'C'\log N\) after returning to the original coordinates and the monomial field basis.
Here \(B'C'\le2\kappa\sqrt{r_0}M_i\), and evaluation of a binomial coefficient of order below \(t\) adds at most \(O(t\log(2bN+2t))\) to a log length.
The label count also bounds each field degree since it includes its whole orbit.

For \(S_r\ne1\) the height term in Theorem 2.1 costs \(A^{O(1)}\ell_i M_i\log N/(\log N)^6\).
The radical uses only primes of nonunit coordinates, with no factor \(\ell_i\).
The other powers of \(\log N\) are at most \(7\cdot32^{18}\) in the exponent and \(B_*\) exceeds this by more than five.
The resulting excess is \(O(A^{O(1)}N/(\log N)^5)\).
For \(S_r=1\) the first nonzero Taylor coefficient replaces this input.

At each finite prime the zero class is occupied and proper.
For a chosen basis of that class modulo the prime, its rational span meets the row list inside the class by the augmented minors.
Each outside row can enter only at primes dividing a chosen nonzero augmented minor, also for the empty basis.
There are at most \((1+t)^{r_0}\le A^{O(1)}\) bases to consider and at most \(t\log_2((r_0+1)!(1+b)^{r_0+1})\) such primes per basis.
The integral interpolation projector uses only this one class at the prime, and the real interpolation uses only the upper block at the chosen gap.
Consequently the shortened list suffices for both Taylor bounds and the sum of errors is at most \(A^{O(1)}d_*(1+\log\mathcal H+\log\log N)\).

The normalized implicit graph has an integral series and a derivative coefficient of order at most \(t-2\) of valuation at most \(C_f E\).
The constant term of the derivative is nonzero by simplicity.
The closed-disc bound therefore applies with \(\Lambda>C_f\), including \(E=0\) by nested radii.
At a good order-one contact the lifted Eisenstein factor has degree \(j<t<p\).
The common residue lift puts the same ramification index in the root completion and the derivative valuation is \((j-1)\log p/j\).
Removing each embedding and prime pair only once bounds these terms by the different with coefficient one.
For the remaining pairs the Gauss norm after removing the zero at the centre bounds the sum of distinct displacement valuations.
Multiplicity costs at most \(t\), and a remaining positive contact order \(k'\) is at most \(2(k'-1)_++\mathbf1_{\rm bad}\).
Summing over each full label orbit removes the degree normalization in the excess and bad-prime weights.

At infinity the interpolation and small-circle constants involve \(\log J_0\) and \(\log(1/\epsilon_t)\), both at most \(A^{O(1)}\).
For the first radius the factored differential system has norm at most \(1+b\).
After normalizing its initial maximum, a derivative of \(q_0\) of order below \(t\) has modulus at least \((1+b)^{1-t}\) at zero.
The Cauchy and Jensen estimates then give a bound of \(O(1+b+t\log(1+b)+\log(t!))\) zeros regardless of frequency separation.
For each transverse choice a zero determines at most one embedding by primitivity, so the first count uses \(M_i(1+\ell_i/(\log N)^{10})\) times a fixed power of \(A\).
At the second radius the factor \(e^{-l'/2}\) absorbs \(b^2V^3N^3\exp((1+b(2+V)+C_0)E)\) by the stated \(C_5\).
The boundary cost after removing a zero is at most \(2t\log N\) plus the coefficient, coordinate and perturbation terms.
Thus the second Jensen sum uses the label heights and infinite excess with at most \(t\) repetitions per root per group.
The product formula retains the main term \(d_*\log N\).
Finally \(N/d_*\le A^{O(1)}Y^4\), and the different in the tower and the power-basis index give (8) at \(z\) without any equality of the ordinary fields.

### Reduction of dimension and simultaneous specialization

The reciprocal of every \(\varepsilon_j\) is at most \(M^{6n+4}\le A^{O(1)}\), so (4) absorbs the fixed powers of \(A,Y\) uniformly at every stage.
The two-coordinate operations and the row multiplication cost at most \(d^{3r\rho_j}\) in (9).
The next allowance \(M^2\rho_j\) absorbs this and the factor \(r\) needed to recover the lower bound from the pairing \(X\).
The rank drops at each elimination, and rank one would give degree at most \(2d^{\varepsilon_j}\) for a nonzero power of \(z\), below \(D\).

I checked the pointwise width argument in v4.
The unique occupied coset forces full rank of the component and the minimal relations connect the labels.
The normalized minors on each relation have support in \((t-1)(t-2)\) times the Newton polytope of the chosen geometric factor after translation.
The lattice counts are taken separately for each input before using the explicit volume ratio, so no convergence rate uniform in dimension enters \(C_{r,t}\).
The vertex determinant bounds the number of factors above each geometric component on every power cover.
Indeed if there are \(c_0\) factors above a geometric component, the index calculation gives \(c_0^{r-1}\mid e'\).
The kernel orbits stay unchanged on adding \(e'\mathbb Z^r\) to \(UL\mathbb Z^r\) when \(v\in L\mathbb Z^r\), since the sum then equals \(U\mathbb Z^r\).
This gives the required rational irreducibility on all those lattices.
The adjugate costs at most \(r!(e')^{r-1}\) in the annihilator bound and \(e'\le d^{2r\varepsilon}\).
Since \(M>100r^2\), these losses fit (11) and \(C_{r,t}\le A^{O(1)}\) follows from \(r\le n\) and \(t\le(2R+1)^n\).

The approximation with denominator \(m'\) and the permitted interval for \(B_1\) give the relative error \(2d^{-4\delta}+d^{-3\delta+\eta}\).
For each row and cover at most \(q\) integers are excluded because \(b'v\ne0\) determines the quotient when \(b'c\ne0\).
The total \(3^r d^{r\rho'+2\delta}\) is negligible compared with the interval length, so the same \(a,c,B_1\) work for every cover.
The monic replacement has base size bounded by \(d_qd^\eta\le r d^{\gamma+\delta+2\eta}\).
The recursion gives \(C'_r\le(400n^4)^r\), so \((2D_0)^{2C'_r+4}<d^{\rho'}\) uniformly by the margin in \(M\).
The columns of \([L,qc]\) generate a lattice containing \(v\) when \(L\mathbb Z^r=d_q\mathbb Z^r+\mathbb Z a_q\).
The kernel splits off as an unused variable, and localization preserves irreducibility by positive \(Z\)-width.
This is exactly the lattice test of Lemma 5.2, and the separated extreme coefficients allow reversal of the monic change.

At \(q=1\) the distinct base pairings preclude collisions.
Vanishing of the removed content at \(z\) would give a proper subsum since the parent has at least two \(y\)-degrees.
The primitive coefficients remain coprime after multiplying by Laurent units on every cover.
Thus (12) applies to the actual minimum \(P_z\).
Since \(d^\delta\) dominates every fixed power of \(AY\), we have \(L_x=o(X/C_{r,t})\).
The comparison \(|N_4-w_G(v)|\le L_x\) yields (13), including \(\log N_4=\log d+O(\log Y)\), and ensures the cover range and size condition with \(\sigma=\delta/2\).

### The degree argument with a varying exponent

I checked the implication in the cover notation for any \(0<\sigma<1\) satisfying the two stated limits.
The case \(d>N\) follows from the degree cap, and otherwise the determinant bound forces \(d\ge N/U\).
The choice of rows uses the norm of the putative relation, whose resultant has degree strictly below \(d\).
The loss from supplements is \(O(N/U^{998})\).
The two averages and the radial estimate at one infinite place give \(\Delta_q\le11NU\log N\), including when the coefficient field varies.

The Sylvester rank drop accounts for missing roots at a branch point or at infinity.
Simple roots at zero are separately charged to the constant coefficient.
The logarithmic integral for the two extreme coefficients and bounded overlap give \(O(RL)\) discarded large branches in the notation \(R=1+h_1(G)\) of v2.
The contraction and endpoint margins leave \(O(NU^{-40}\log N)=o(E)\) exceptions before any choice of cover.
Thus the label sets for the original grid are common to every \(q\).

Since \(U\) dominates every fixed power of \(\log N\), the logarithm of the approximation tail is bounded above by \(\log(CN)-cU^{70}\log U\) with absolute positive constants.
The complex extension uses \(P_*U^{40}/B=O(U^{-660})\).
The discarded determinants with more than \(E\) error columns cost an exponential with negative term of order \(EU^{60}=NU^{30}\), dominating the largest individual loss.
Deleting the remaining errors costs \(O(E\log N)=o(d)\) besides the \(O(d)\) selection cost.
The Gram factorization uses \(nqP_*=O(NU^{-699})\) and the shift costs \(O(P_*d\log N/B)=o(d)\).
Completion by separated additions gives the original count error at most \(6E\), regardless of the retained columns on that cover.

The diagonal kernel term cancels the completed determinant main term.
The remaining radial and sampling bounds are uniform since \(B/q\ge U^{999}\) and the grid occupancy uses the fixed representatives even across the cut.
The frequency correction has norm at most three with \(P_*=o(B/U^6)\) and \(P_*+q=o(B/(qQ))\).
The rounding errors cost \(O(U^6E)=o(d)\) in the weighted range.
The small-denominator union costs \(o(dB/\log N)\) by the second average.
For the remaining frequencies \(q_0>Q^{1/4}\) and \(Q^3=o(B)\) permit the weight \(q_0/(2Bv)\) for \(4\le v\le q_0/4\) in each full block.
This gives at least \(Q\log Q/(32B)\) per frequency.
The unchanged grid and the count error now give \(dB(1-d/N)\ll BE+B\Delta/\log Q=o(dB)\) by Parseval.

### Returning to the original input

The primitive monic divisor gives \(D_{\mathbb Q}(P_z)=\log|\operatorname{disc}P_z|\).
The bound \(1/\sigma\le A^{O(1)}\) and (4) give \(\log U/\log\log N_4\to\infty\).
Using (5) for the parent and (8), (13) for the discriminant gives \(\Delta/(d\log Q)\) at most \(A^{O(1)}((1+\log Y)/Y+A^{-k})=o(1)\).
Therefore \(d/N_4\to1\), implying \(Xh(z)\le4C_{r,t}\mu\).
The rational relation at the unit \(z\) has effective support at most \(t\) by Cauchy–Schwarz, so \(Xh(z)\ge c/t^2\), a contradiction.

For (2) the sublist is chosen anew from the given integer coefficients.
The norm bound for the upper block uses integrality of the shifted evaluation and nonvanishing of the complementary sums, giving a cost of at most \(H\) per gap.
There are at most \((2R+1)^n-1\) gaps, giving \(Y\le A^{O(1)}H\) in the small-measure range.
Taking the trivial abelian subfield in the cubic bound and using the decreasing function \(\log(2+x)/x\) gives (2) after enlargement of the absolute exponent.
That enlargement also covers the other range since \(\log(2+H)/(1+H)\le1\).
An integral relation at a positive power pulls back without any change in length or box parameters.

The simultaneous presentation of a nonconstant quotient bounds \(n,\log(2+R),H\) and hence \(\log A\) by \(\exp(O(1+h_*))\).
After cancellation a pole forces the new denominator to vanish and a zero forces the corresponding numerator to vanish.
This proves (14), including passage to the infimum by continuity, and the radial case uses the reduced integer presentation of boundary height at most the radial bound.
For a shortest integer relation put \(x=\log(1/\mu)>0\).
The choice \(n=s-1,R=1\) gives \(x\ll L^2\log(2L)\), which yields the asserted inversion by splitting at \(L=x\), also for relations at powers.
The degree ratio in the power estimate follows from \(m(P_{\alpha^q})=q\mu/[\mathbb Q(\alpha):\mathbb Q(\alpha^q)]\le H\).

For each fixed multivariate input Lawton convergence applies on the collision-free tail to the factor, including zeros on the torus.
Such columns exist by taking successive powers of a growing integer.
The specialized parent retains its length bound, and a specialized factor of positive measure with only torsion nonzero roots has measure at least \(\log2\).
Otherwise Gauss's lemma and additivity give the root bound for that factor.
The same reasoning by specialization gives nonnegativity on every integral cofactor, so taking limits and counting with multiplicity is valid.
Finally \(h_*=o(\log\log(1/\mu))\) would contradict (14) along a shrinking subsequence, with no existence assertion for those presentations.

### Source scope

I checked the stated versions, normalizations, quantitative hypotheses and applications against the linked project arguments and source records.
I used the proved upstream results at the scopes below and rechecked the adaptations of their arguments here.
The fixed-support and fixed-exponent asymptotic statements by themselves do not yield this uniformity.
Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1 is used with the recorded two-step Witt transcription and the reported external kernel checks, including the correspondence assumption on the exported declarations.
The geometric input is Lemma 5.2 with the explicit exponent of Theorem 5.1 at the recorded geometric evidence depth.
The plane construction on p. 37 supplies the method, with the varying margins verified above.
I found no missing source support for these uses.
I did not repeat the external builds, inspect new original editions, reprove the geometric foundations or audit the original proof of Lawton's theorem.
I checked the comparisons at their stated scopes and did not verify development history, reassess earlier Claims or review a Task contract for completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v28, origin](../../claims/Yin_C_G0944_v28.md#origin) | Comparison with selection by equal orders, qualitative divergence and the two widths. |
| [Finding](#finding) | [C944 v28, statement](../../claims/Yin_C_G0944_v28.md#statement) | Both absolute bounds, rational Laurent supports, coefficient length and pullback at a power. |
| [Finding](#finding) | [C944 v28, circuit](../../claims/Yin_C_G0944_v28.md#circuit) | Compression, rational minimality, saturation and the size comparisons (3)–(6). |
| [Finding](#finding) | [C944 v28, arithmetic](../../claims/Yin_C_G0944_v28.md#arithmetic) | Lattice constants, critical fields, heights, excess and bad primes in (7). |
| [Finding](#finding) | [C944 v28, residues](../../claims/Yin_C_G0944_v28.md#residues) | Uniform subsum list and finite contact charges including zero local error. |
| [Finding](#finding) | [C944 v28, complex](../../claims/Yin_C_G0944_v28.md#complex) | Factored system, both radii, product formula and transfer through (8). |
| [Finding](#finding) | [C944 v28, coordinates](../../claims/Yin_C_G0944_v28.md#coordinates) | All stopping stages, rank exclusion, pullbacks and quantitative bounds (9)–(11). |
| [Finding](#finding) | [C944 v28, plane](../../claims/Yin_C_G0944_v28.md#plane) | Common choice of plane, lattice test, content, specialization and (12)–(13). |
| [Finding](#finding) | [C944 v28, covers](../../claims/Yin_C_G0944_v28.md#covers) | Varying exponent implication with both limiting conditions and the full cover range. |
| [Finding](#finding) | [C944 v28, conclusion](../../claims/Yin_C_G0944_v28.md#conclusion) | The divisor at original width, contradiction, given coefficient list and (2). |
| [Finding](#finding) | [C944 v28, applications](../../claims/Yin_C_G0944_v28.md#applications) | Individual poles and zeros, short relations, powers, integral factors and the conditional record test. |
| [Finding](#finding) | [C345 v775, compression](../../claims/Yin_C_G0345_v775.md#compression) | Cyclic relative degree and preservation of the ordinary measure. |
| [Finding](#finding) | [C345 v726, statement](../../claims/Yin_C_G0345_v726.md#statement) | Cubic lower bound for the maximal abelian subfield and for the rational base. |
| [Finding](#finding) | [C944 v6, compression](../../claims/Yin_C_G0944_v6.md#compression) | All nonzero powers after choosing the minimum degree. |
| [Finding](#finding) | [C944 v6, dependence](../../claims/Yin_C_G0944_v6.md#dependence) | Minor heights and the simple root argument over the rationals. |
| [Finding](#finding) | [C944 v6, plane](../../claims/Yin_C_G0944_v6.md#plane) | Comparison of the two widths in the fixed term argument. |
| [Finding](#finding) | [C944 v1, statement](../../claims/Yin_C_G0944_v1.md#statement) | Hypotheses and normalization of the starting ramification estimate. |
| [Finding](#finding) | [C944 v1, line](../../claims/Yin_C_G0944_v1.md#line) | Largest gap, degree and height on the primitive line. |
| [Finding](#finding) | [C944 v1, lattice](../../claims/Yin_C_G0944_v1.md#lattice) | Products of lengths, transverse coordinates and the kernel basis. |
| [Finding](#finding) | [C944 v1, critical](../../claims/Yin_C_G0944_v1.md#critical) | Isolated labelled points, contact order and fields of definition. |
| [Finding](#finding) | [C944 v1, minor](../../claims/Yin_C_G0944_v1.md#minor) | Generic-rank minors and projected multiplicities in both variables. |
| [Finding](#finding) | [C944 v1, fields](../../claims/Yin_C_G0944_v1.md#fields) | Monomial degree bounds and the embedding determinant. |
| [Finding](#finding) | [C944 v1, excess](../../claims/Yin_C_G0944_v1.md#excess) | Excess and prime weights for the full label orbits. |
| [Finding](#finding) | [C944 v1, local](../../claims/Yin_C_G0944_v1.md#local) | Taylor estimates with the shortened interpolation list. |
| [Finding](#finding) | [C944 v1, finite](../../claims/Yin_C_G0944_v1.md#finite) | Integral graph, derivative coefficients and contact displacements. |
| [Finding](#finding) | [C944 v1, tame](../../claims/Yin_C_G0944_v1.md#tame) | Order-one contacts, ramification index and the different. |
| [Finding](#finding) | [C944 v1, groups](../../claims/Yin_C_G0944_v1.md#groups) | Remaining positive valuations and orbit normalization. |
| [Finding](#finding) | [C944 v1, complex](../../claims/Yin_C_G0944_v1.md#complex) | Transverse derivative, analytic estimates and local Jensen inequality. |
| [Finding](#finding) | [C944 v1, radii](../../claims/Yin_C_G0944_v1.md#radii) | First count and dependence on the exponential system. |
| [Finding](#finding) | [C944 v1, jensen](../../claims/Yin_C_G0944_v1.md#jensen) | Second count, Taylor comparison and the sum over labels. |
| [Finding](#finding) | [C944 v1, product](../../claims/Yin_C_G0944_v1.md#product) | Leading coefficient in the discriminant lower bound. |
| [Finding](#finding) | [C944 v1, tower](../../claims/Yin_C_G0944_v1.md#tower) | Field inclusion, integral index and polynomial discriminant. |
| [Finding](#finding) | [C940 v1, statement](../../claims/Yin_C_G0940_v1.md#statement) | Disc hypotheses and explicit constants for the derivative series. |
| [Finding](#finding) | [C940 v1, application](../../claims/Yin_C_G0940_v1.md#application) | Exhaustion at a strict valuation threshold, including zero. |
| [Finding](#finding) | [C944 v4, statement](../../claims/Yin_C_G0944_v4.md#statement) | All-direction width constant for a factor through a nondegenerate point. |
| [Finding](#finding) | [C944 v4, component](../../claims/Yin_C_G0944_v4.md#component) | Coset rank and connectivity of the relation graph. |
| [Finding](#finding) | [C944 v4, wronskians](../../claims/Yin_C_G0944_v4.md#wronskians) | Word length and supports of the normalized minors. |
| [Finding](#finding) | [C944 v4, volume](../../claims/Yin_C_G0944_v4.md#volume) | Pointwise lattice limits and the explicit projection bound. |
| [Finding](#finding) | [C944 v4, coordinates](../../claims/Yin_C_G0944_v4.md#coordinates) | Bézout operations keeping all pairings and full rank. |
| [Finding](#finding) | [C944 v4, lattice](../../claims/Yin_C_G0944_v4.md#lattice) | Projected bases, vertex determinant and preservation of the component under covers. |
| [Finding](#finding) | [C944 v4, plane](../../claims/Yin_C_G0944_v4.md#plane) | Removal of content, primitivity, width comparison and the original graph. |
| [Finding](#finding) | [C944 v2, statement](../../claims/Yin_C_G0944_v2.md#statement) | Algebraic, size and cover hypotheses and normalization of the deficit. |
| [Finding](#finding) | [C944 v2, local](../../claims/Yin_C_G0944_v2.md#local) | Evaluation determinant, upper degree and lower degree reduction. |
| [Finding](#finding) | [C944 v2, rows](../../claims/Yin_C_G0944_v2.md#rows) | Independent rows by the norm and resultant degree, including supplements. |
| [Finding](#finding) | [C944 v2, place](../../claims/Yin_C_G0944_v2.md#place) | Common embedding, both averages and individual determinant losses. |
| [Finding](#finding) | [C944 v2, grid](../../claims/Yin_C_G0944_v2.md#grid) | Holomorphic branches, discarded roots and shared indices. |
| [Finding](#finding) | [C944 v2, approx](../../claims/Yin_C_G0944_v2.md#approx) | Cutoff, Fourier tail and complex extension with changing scales. |
| [Finding](#finding) | [C944 v2, minor](../../claims/Yin_C_G0944_v2.md#minor) | Uniform determinant threshold and retained square minor. |
| [Finding](#finding) | [C944 v2, gram](../../claims/Yin_C_G0944_v2.md#gram) | Sheet counts, column shifts and separated completions. |
| [Finding](#finding) | [C944 v2, energy](../../claims/Yin_C_G0944_v2.md#energy) | Kernel comparison and cancellation of the diagonal. |
| [Finding](#finding) | [C944 v2, return](../../claims/Yin_C_G0944_v2.md#return) | Sampling, occupancies and displacement costs. |
| [Finding](#finding) | [C944 v2, round](../../claims/Yin_C_G0944_v2.md#round) | Residue phase correction, zero input and dyadic ranges. |
| [Finding](#finding) | [C944 v2, sum](../../claims/Yin_C_G0944_v2.md#sum) | Small denominators, harmonic weight, common indices and Parseval. |
| [Finding](#finding) | [C345 v186, statement](../../claims/Yin_C_G0345_v186.md#statement) | Effective support at most the term count in the rational width bound. |
| [Finding](#finding) | [C345 v189, upper](../../claims/Yin_C_G0345_v189.md#upper) | Gap norm argument without a shortest-length hypothesis. |
| [Finding](#finding) | [C147 v289, layers](../../claims/Yin_C_G0147_v289.md#layers) | Common integer presentation for an arbitrary nonconstant quotient. |
| [Finding](#finding) | [C147 v285, box](../../claims/Yin_C_G0147_v285.md#box) | Generator, radius and length bounds from the shift construction. |
| [Finding](#finding) | [C147 v285, gap](../../claims/Yin_C_G0147_v285.md#gap) | Boundary height of the reduced integer presentation. |
| [Finding](#finding) | [C147 v203, shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Bounds on the number of generators and the radius. |
| [Finding](#finding) | [C147 v203, rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Digit lengths and exact collision for the pair. |
| [Finding](#finding) | [C147 v201, poles](../../claims/Yin_C_G0147_v201.md#poles) | Rationality and normalization at zero under the radial hypothesis. |
| [Finding](#finding) | [C147 v290, selection](../../claims/Yin_C_G0147_v290.md#selection) | Comparison with selection by the full vector of orders. |
| [Finding](#finding) | [C147 v290, partners](../../claims/Yin_C_G0147_v290.md#partners) | Comparison with the bound for a signed order class. |
| [Finding](#finding) | [C147 v290, poles](../../claims/Yin_C_G0147_v290.md#poles) | Radial hypothesis and scope of the total mass comparison. |
| [Finding](#finding) | [C345 v1004, statement](../../claims/Yin_C_G0345_v1004.md#statement) | Definitions of shortest length and the infimum over integer presentations. |
| [Finding](#finding) | [C345 v1004, poles](../../claims/Yin_C_G0345_v1004.md#poles) | Qualitative divergence at the prescribed pole for comparison. |
| [Finding](#finding) | [C345 v208, statement](../../claims/Yin_C_G0345_v208.md#statement) | Length-only comparison at a degree-preserving power of a unit. |
| [Finding](#finding) | [C933 v35, records](../../claims/Yin_C_G0933_v35.md#records) | Strict degree records and the meaning of shrinking sequences. |
| [Finding](#finding) | [Smy08 U001, height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height and primitive minimal polynomial including nonintegral roots. |
| [Finding](#finding) | [Den09 U001, Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic normalization and the one-variable root product. |
| [Finding](#finding) | [Den09 U002, specializations and remaining source reports](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14, including polynomials with torus zeros and arbitrary integer columns. |
| [Finding](#finding) | [LLL82 U001, reduction](../literature/LLL82/Yin_U001.md#reduction) | Rank-dependent product from the diagonal instances of (1.7). |
| [Finding](#finding) | [LLL82 U001, complexity](../literature/LLL82/Yin_U001.md#complexity) | Existence of reduced bases in the Euclidean span. |
| [Finding](#finding) | [ND26 U001, Theorem 2.1](../literature/ND26/Yin_U001.md#nd26-u001) | Theorem 2.1, prime weights, absolute constant and exponent. |
| [Finding](#finding) | [ND26 U001, Witt input](../literature/ND26/Yin_U001.md#witt) | The two-step input used in Lemma 2.3. |
| [Finding](#finding) | [ND26 U001, conclusion](../literature/ND26/Yin_U001.md#conclusion) | Scope of acceptance for the asymmetric height estimate. |
| [Finding](#finding) | [Ser26 U001, chain](../literature/Ser26/Yin_U001.md#chain) | Order of quantifiers in the recorded Witt transcription. |
| [Finding](#finding) | [Ser26 U001, verification](../literature/Ser26/Yin_U001.md#verification) | External build and kernel evidence and the correspondence limitation. |
| [Finding](#finding) | [ND26 U002, different](../literature/ND26/Yin_U002.md#nd26-u002-different) | Different exponents and the normalized sum over ramified primes. |
| [Finding](#finding) | [ND26 U002, base change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | Hensel lifting and preservation of the ramification index. |
| [Finding](#finding) | [Con26g U001, different](../literature/Con26g/Yin_U001.md#con26g-u001) | Trace-dual normalization and equality at a tame prime. |
| [Finding](#finding) | [ND26 U003, statement](../literature/ND26/Yin_U003.md#nd26-u003-statement) | Discriminant and height conventions and the fixed-parameter comparison. |
| [Finding](#finding) | [ND26 U004, Bertini](../literature/ND26/Yin_U004.md#nd26-u004-bertini) | Explicit recursion and the degree of the monic replacement. |
| [Finding](#finding) | [ND26 U004, descent](../literature/ND26/Yin_U004.md#nd26-u004-descent) | Lemma 5.2 over the rationals, with the strict relation threshold. |
| [Finding](#finding) | [ND26 U004, plane](../literature/ND26/Yin_U004.md#nd26-u004-plane) | Construction on p. 37 and the fixed-parameter limits of that statement. |
| [Finding](#finding) | [ND26 U004, covers](../literature/ND26/Yin_U004.md#nd26-u004-covers) | Image lattice, unused coordinate and localization in each cover. |
| [Finding](#finding) | [ND26 U004, evidence](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | Geometric evidence and limits of the recorded inspection. |
