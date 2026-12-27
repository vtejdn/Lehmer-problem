---
author: Yin
---

# Independent review of the energy bound at almost linear prime periods in C933 v151

## Finding

At 2026-12-27T04:00 UTC I found no mathematical gap in the [statement and proof of C933 v151](../../claims/Yin_C_G0933_v151.md#statement).
I checked the entire working file `mathematics/claims/Yin_C_G0933_v151.md`, lines 1–361, 22,856 bytes, SHA-256 `9444950AF90D053B041790186C3B1AB78BED0873CC30902909881B7784ED9093`.
The argument gives (2) for arbitrary periods in the stated range, (1) for prime periods and the exact test for including the nonzero constant points.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, review questions, original objective and startup facts.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories and prior findings withheld.
For C281 the initial mathematical text included the statement and the cited norm argument in L91.
I then checked the retained C281 argument following its assessment history, the relevant input decisions, earlier findings and source evidence.
I used no development dialogue, author defense or concurrent review of v151.

### Quantifiers and the local collisions

Fix \(\epsilon>0\).
A failure of divergence in (1) gives a subsequence with a nonconstant point at each index and one finite bound \(C\) for \(\mu E(x)\).
Indeed irreducibility and positive measure exclude roots of unity, so \(P(S)\) has nonzero determinant and \(K_n(P)\) is finite with rational coordinates.
Empty minima cannot witness this failure.
For (2) the same bound is imposed on arbitrary nonzero points with no assumption that the displayed period is minimal.

The coefficient bound at bounded degree forces \(d\to\infty\).
Write \(a=22+\epsilon/2\) and \(n_0=d\log^{22+\epsilon}(3d)\).
The logarithmic derivative of \(\log^a(2n)/n\) is \((a/\log(2n)-1)/n\).
Thus the worst value of \(d k^4\Lambda^6/n\) is bounded by a fixed multiple of \(d\log^a(2n_0)/n_0=O_\epsilon((\log d)^{-\epsilon/2})\).
This handles arbitrarily fast growth of \(n\) and gives \(M_0=L_0\sim n/k\), \(kN=o(M_0)\).
The extension widths of neighboring cells sum to less than \(M_0\), so no index lies in three extended cells, even across the cut of the cycle.
The number of bad cells is at most \(2000\Lambda E(x)\), which is \(O_C(\Lambda^4)\) by Voutier.

For each output index the independent bits contribute one fourth of the sum of the corresponding input squares to the variance.
Each input occurs at most \(N\) times in this sum over outputs, giving total variance at most \(N/(4000\Lambda)\) on a good cell with its output margins.
The right margin \(2kN\) covers the output extension \(kN\) and the additional \(N-1\) possible shifts.
At least \(2^{N-1}\) words therefore lie within squared radius \(N/(2000\Lambda)\) of the common mean.
Half-open cells of side one at real places and side \(1/\sqrt2\) in each complex coordinate separate distinct algebraic integers by the absolute norm.
The centered embedding radii \(N\max(1,|\beta|)^{N-1}/2\) give the bound \((4N)^d e^{(N-1)\mu}\) with complex places counted twice.
The normalized logarithm of this bound tends to \(1/10\).

Within one residue class the output differences from a fixed selected word are integral by monic division and \(P(S)x=0\).
Their squared norm is at most four times the squared radius and dominates their absolute sum.
There are at most \(n\) output positions, so padding with zeros costs at most \(\lfloor N/(500\Lambda)\rfloor\log(2n+1)\le N/250\) in the logarithm.
When the floor is zero every such difference already vanishes.
Since \(1/5+1/250<\log 2\), two distinct words agree in both respects.
Removing \(X^j\) preserves the factor \(P\) and moves the zero interval forward by \(j<N\), leaving the full cell and the next \(kN\) positions.
The other factors shift by less than \(kN\) in total.
Hence the product error vanishes on all good cells simultaneously, including when some chosen factors coincide.

### Deletion and repetition

Take \(s\) to be the full multiplicity in \(f=P^sA\).
With exponent \(-i\) at position \(i\), multiplication by \(X\) implements the forward shift.
If a removed portion has first and last nonzero positions \(l,r\) in an integer reading, its quotient has first and last positions \(l+D,r\).
This follows from the two nonzero end coefficients of \(P^s\).
Monic division after a monomial translation gives an integral quotient, and projecting modulo \(X^n-1\) preserves the identity even across the cycle boundary.
Thus each subtraction changes the lift by an integer vector and deletes exactly the selected entries.
There can be at most \(n\) deletions, even if later intervals contain positions already cleared.
Under \(A(S)x\ne0\) the final support is nonempty by real invertibility of \(P^s(S)\).
Every proper interval meeting it now fails divisibility by \(P^s\), allowing multiplicity as high as \(s-1\).

For \(n'=n^k\) put \(q=n'/n\).
The \(q\) Laurent polynomials \(X^{jn}H_\nu\), \(0\le j<q\), reproduce each correction on the larger cycle because their exponents run once through all lifts of each residue modulo \(n\).
There are at most \(nq=n'\) terms.
Each still admits the ordinary translate with product degree below \(n\) and length at most \(nN^k\le(n')^2\).
Also \(\ell(f)\le N^k\le n'\) and \(\deg f<kN<n\).
Translation to the beginning of the selected interval only changes the monomial shifts.
The observed indices run from \(1-m\) through \(g+m+D-2\), a total of \(g+2m+D-2\le n-2\) positions.
Their squared distances are those of the original \(x\) on a single cyclic interval, irrespective of how large the energy of the repeated point becomes.

In v150 the two end vectors are integral differences at a common observation.
If two residues give the same pair, truncating the difference with both ends zero forces \(P^s\mid (F-F')U\) in the Laurent ring, hence \(P\mid F-F'\) even at multiplicity \(s-1\) in \(U\).
The reflected parameters can coincide in the Gram determinant by continuity inside the disk.
The off-diagonal product uses the discriminant of the distinct original roots, leaving the factor \(r^{ds(s-1)}L^{-2s^2}\le1\) in v150 (7).
The dual lattice separation of at least \((n')^9\) controls the Gaussian sum even in dimension \(D<n'\).
Together these bounds charge \(O(ds^2\log(2n'))\) for both ends.
The difference of two independent Poisson variables of mean \(\mu/4\) has characteristic function \(\exp((\mu/2)(\cos(2\pi t)-1))\) at frequency \(t\).
Independence gives expected cosine at least \(e^{-\pi^2\mu E_I}\) per observation for the original point, where \(E_I\) denotes the energy on the observed interval.
Integrating the squared modulus of the joint characteristic function over the residue coordinate torus gives collision probability \(e^{-m\mu}Z_m(\mu)\).
The length cutoff changes the normalized cosine mean by at most \(1/n'\).
The supremum defining the pressure controls both observation lengths at each fixed \(P\), so v136 (1) applies without a uniform convergence rate in the length.

Here \(s\le kN/d=O(k\Lambda)\), \(\log(2n')\le k\Lambda\) and \(1/\mu=O(\Lambda^3)\).
Consequently \(\deg A+ds^2\log(2n')/\mu=O(dk^3\Lambda^6)=o(M_0)\).
This checks v150 (3) and \(D<m\) simultaneously for every \(m\ge M_0\).
A violating choice of intervals along any subsequence would itself meet these bounds, giving the uniformity needed in (5).

### The two subdivisions

For the fixed \(C\), choosing \(0<\delta<1/4\) with \(1/(1+\delta)+e^{-\pi^2 C}>1\) excludes \(g\le\delta m\) by a fixed margin.
In a ball about a surviving error with \(r\le n/10\) comparable to \(n\), suppose no other error lies at distance in \((\delta r/40,r/2]\).
The central interval then has length \(2\lfloor\delta r/40\rfloor+1\le\delta\lfloor r/4\rfloor\) eventually.
Its flanks through distance \(\lfloor\delta r/40\rfloor+\lfloor r/4\rfloor-1\) fit inside radius \(r/2\).
Here \(m=\lfloor r/4\rfloor\ge M_0\) eventually and \(g+2m+D<n\).
This contradiction works even if the central interval contains many surviving entries.
The separation exceeds twice the child radius \(\lfloor\delta r/120\rfloor\), and both children fit in the parent.
For fixed \(b\) and \(c_b\), the depth \(j\) with \(2^j>C/c_b\) is fixed before \(n\) grows.
Every radius through depth \(j\) stays at least a positive multiple of \(n\), however small that multiple is.
Disjointness at that depth gives a ball of scaled energy at most \(c_b\).

The inequality \(1/(1+3b)+e^{-\pi^2 c_b}>1\) now excludes \(g\le3bm\) wherever the observation stays in that ball.
For \(r\ge100bM_0\) one has \(m=\lfloor r/(4b)\rfloor\ge25M_0\).
Two empty intervals on opposite sides leave a nonempty intervening interval containing the center with \(g\le2(b-1)m+1\).
The observation extends at most to distance \(bm+D\le r/4+M_0\) and \(g+2m+D\le2bm+1+D<n\).
Thus one side meets the support in each of its \(b\) intervals.
Alternating intervals separate the selected centers by at least \(m+1\), even for points chosen at the closest endpoints.
Their disjoint children of radius \(\lfloor m/3\rfloor\ge r/(100b)\) stay inside the parent and inherit its energy bound.

Set \(q_b=\lfloor b/2\rfloor\).
For each fixed \(\epsilon>0\) we can choose \(b\) once with \((4+\eta)\alpha_b>4\) since \(\alpha_b\to1\).
At depth \(\lfloor\log(r_*/M_0)/\log(100b)\rfloor\) all radii are at least \(M_0\), and each preceding radius was at least \(100bM_0\).
There are at least \(q_b^{-1}(r_*/M_0)^{\alpha_b}\) leaves.
Two centers in the same cell would have cyclic distance at most \(M_0\), impossible for disjoint balls of those radii.
Every center lies in a bad cell because deletions only shrink the support of the product error.
Since \(r_*\gg_{C,b}n\) and \(n/M_0\ge k\), the bad cell count dominates a positive constant times \(k^{\alpha_b}\ge\Lambda^{(4+\eta)\alpha_b}\), contradicting its \(O_C(\Lambda^4)\) upper bound.
Only the constant in this lower bound depends on the initial subdivision for large \(C\).
This rules out a subsequence with \(A(S)x\ne0\).

### The subgroup and loss of the original recurrence

For \(F=P^jB\) with the full multiplicity \(j\) and \(B(S)x=0\), the map \([U]\mapsto U(S)x\) from \(\mathbb Z[X]/(P,B)\) is well defined and onto \(H_x\).
Multiplication by \(B\) on the free power basis modulo \(P\) has this quotient as cokernel and has nonzero determinant \(\prod_\beta B(\beta)\) by evaluation at the distinct roots.
The coefficient of \(t^j\) in \(F(\beta+t)\) is \(P'(\beta)^jB(\beta)\).
Its binomial expansion costs at most \(\ell(F)(\deg F)^j\max(1,|\beta|)^{\deg F}\).
The product of derivative moduli to the power \(j\) is the absolute discriminant to that power, at least one.
This gives (8) even with large \(j\) and yields \(O(dk\Lambda^2)\) for \(\log|H_x|\) using the full product.

A good cell has \(L\ge M_0\gg N\) with \(N/L\to0\).
The monic \(f_i\) and its unit constant term propagate the rational initial data in both directions and determine their reduction modulo one uniquely.
The real extension is nonzero since its reduction is a translate of \(x\).
The least monic rational annihilator \(R\) divides \(f_i\) by division with remainder and has integral coefficients by algebraic integrality.
Its constant term is a unit.
Translation preserves \(H_x\) because \(S^{-1}=S^{n-1}\) on the cycle.

For the extension \(a\), a nonzero rational null vector of \(U=(a_{i+j})_{0\le i,j<h}\) would give a shorter annihilator since the output satisfies \(R\) and vanishes on \(h\) consecutive entries.
Thus \(U\) is nonsingular, including when \(R\) has repeated factors.
The map \(z\mapsto Uz\bmod1\) on \(\mathbb Z^h\) has image the initial \(h\) coordinates of \(H_x\) by monic reduction modulo \(R\).
These coordinates determine the periodic point by the same recurrence.
Multiplying \(U\) by a basis matrix of the kernel gives a nonsingular integer matrix, so \(|\det U|\ge1/|H_x|\).

For \(t=h\lfloor L/(2h)\rfloor\), let \(V\) have rows the remainders of \(1,\ldots,X^{t-1}\) modulo \(R\).
The finite Gram estimate gives \(\det(V^{\mathsf T}V)\ge e^{2(t-h)m(R)}\).
Indeed the shifted copies of \(R\) and the graph basis for the kernel of \(V^{\mathsf T}\) differ by a unimodular matrix, giving the same Gram determinant as \(V\) by block elimination.
Each successive squared residual minimizes the squared coefficient norm of \(R\) times a monic multiplier.
Reflecting every exterior occurrence preserves that norm and makes the leading modulus \(e^{m(R)}\).
No error depending on the particular \(R\) enters this lower bound.
The Hankel matrix \(VUV^{\mathsf T}\) uses indices through \(2t-2<L\), so its squared Frobenius norm is at most \(tE(x)\).
Orthogonalizing \(V\) and applying the column determinant bound to the resulting square matrix gives the lower bound \(h(|\det U|\det(V^{\mathsf T}V))^{2/h}\).
This proves (9) since \(2(t-h)\ge L-4h\).

A positive-measure factor of \(R\) would give \(m(R)\gg1/\log^3(3N)\) by its own degree, with the integral linear case bounded below by \(\log 2\).
The logarithmic term on the right of (9) is bounded above by \(O(N\log(2L))\) since \(0<E(x)\le n/4\) and \(\log n=O(\log(2L))\).
Multiplying the total upper bound by \(\log^3(3N)/L\) gives \(O(dk^2\Lambda^5/n)=o(1)\).
This contradicts (9) whether \(R\) retains \(P\) or loses it in favor of a different positive-measure factor.
At zero measure Kronecker gives a product of cyclotomic polynomials with multiplicities since \(R(0)\ne0\).
Now \(R\) divides the cofactor after all copies of \(P\) are removed from this single \(f_i\), so that cofactor annihilates \(x\).
The second use of (8) costs at most \(d\log N+N\log N+\mu N\), with an absolute constant independent of \(C,\epsilon,n\).

### Prime actions and the constant exception

A root of \(R\) of order divisible by a prime \(n\) would generate a field containing a primitive \(n\)-th root of degree \(n-1>h\) eventually.
Thus \(\gcd(J,n)=1\) and \(R\mid(X^J-1)^h\), covering all repeated factors.
Annihilation of \(x\) extends to \(H_x\) by commutation.
Writing \(S=(S^J)^a\) for \(aJ\equiv1\bmod n\) with \(a>0\) gives \(B^h=0\) for \(B=S-I\).
For \(h=1\) the action is already constant.
For \(1<h<n\) all terms of \((I+B)^n-I\) surviving truncation have coefficients divisible by \(n\).
After factoring out \(nB\) the remaining operator is the identity plus a nilpotent, so \(nBH_x=0\).

For \(R=(X-1)^vR_0\), coprimality of \(R_0\) with \(X-1\) gives \(R_0\mid(1+\cdots+X^{J-1})^h\) by monic division, hence \(R_0(1)\mid J^h\).
This scalar is invertible on \(BH_x\), and \(R_0(S)-R_0(1)I\) is a commuting nilpotent there.
Applying invertibility to \(R_0(S)B^{v+1}x=0\) proves \(B^{v+1}x=0\), including \(Bx=0\) when \(v=0\).
The argument allows \(n\mid P(1)\).

I tested the need for the final counting step with \(P=(X-1)^2-n^2X\) and \(x_j=1/n^2+j/n\bmod1\).
Here \(P(S)x=0\), \(B^2x=0\) and \(Bx\) is the nonzero constant \(1/n\), while \(x\) has order \(n^2\).
For even composite periods, \(P=X^2-3X+1\) and \(x_j=(-1)^j/5\bmod1\) give \(P(S)x=0\) and \(R=X+1\) with \(J=2\) sharing a factor with the period.
These examples test individual algebraic implications outside the shrinking-measure regime.

For \(v\ge1\), C901 v12 (2) applies with divisor \(X-1\), degree one, measure zero and exponent \(v\) in \(f_i\).
In its arc argument the half-length is \(v/(e^2\deg f_i)\), the logarithmic deficit there is at least \(v\), and \(m(f_i)\ge0\).
This gives \(v^2\le\pi e^2 N\log N\), using the individual multiple.
Each \(B^ix\) for \(i\ge1\) lies in the group killed by \(n\).
Writing \((B^ix)_0=c_i/n\bmod1\), the expansion of \((I+B)^j\) gives \(x_j=x_0+r(j)/n\bmod1\) with \(r(Z)=\sum_{i=1}^v c_i\binom Zi\).
This is a polynomial over \(\mathbb F_n\) since \(v\le h<n\) makes the factorials units.
Nonconstancy of \(x\) forces nonconstancy of \(r\), so every fiber has at most \(v\) elements over the field.
An arc of length \(1/(4v)\) contains at most \(\lfloor n/(4v)\rfloor+1\) grid points even when it crosses zero or contains an endpoint.
Thus at most \(n/4+v\le n/2\) indices have distance at most \(1/(8v)\) eventually.
It follows that \(\mu E(x)\ge n\mu/(128v^2)\to\infty\), since \(n\mu/(d\log^2(2d))\gg\log^{17+\epsilon}(3d)\).
This contradicts the chosen subsequence.

Finally \(Q=|P(1)|\) is positive, and the constants are exactly \(a/Q\bmod1\) with integer \(a\).
For \(Q\ge2\) the least nonzero distance \(1/Q\) is attained, giving minimum constant energy \(n/Q^2\) among nonzero constants, including the tie at \(Q=2\).
For \(Q=1\) there is no nonzero constant and \(n\mu/Q^2\to\infty\) along any such infinite subsequence.
Hence any bounded subsequence of this ratio eventually has \(Q\ge2\) and supplies bounded scaled energy through constants.
Conversely divergence of the ratio and (1) exclude every bounded subsequence of nonzero minima, including for varying \(Q\).

### Evidence and limits

I checked the selected decisions at the cited interfaces.
The mathematical prefixes of v150, v148, v136 and v116 match the respective reviewed digests for 14,591, 11,582, 27,200 and 9,704 bytes.
I compared the local estimate with [R2249](Yin_R_G2249_v1.md#finding), its end and averaging identities with [R2246](Yin_R_G2246_v1.md#finding) and [R2247](Yin_R_G2247_v1.md#finding), and the recurrence estimate with [R2131](Yin_R_G2131_v1.md#finding).
I rely on the established first assertion of v136 (1) at the scope of [R2152](Yin_R_G2152_v1.md#finding) and [R2153](Yin_R_G2153_v1.md#finding).
I checked the normalization, length supremum and order of limits without repeating the transitive proof reviews of that theorem.

The local source evidence suffices for the invoked statements.
I accept Vou96, Corollary 2, from the inspection of Section 1 of the author manuscript, pp. 1, 3–4, for nonzero nontorsion roots of degree at least two with \(d\,h=\log M\).
I use Smy08, arXiv math/0701397v2, Section 1, printed p. 322, for the product formula and the zero-measure criterion applied factor by factor.
The separate resultant issue in that source unit has no role here.
I accept Mil22, Kea Books edition, Chapter 5, Lemma 5.9 and Theorem 5.10, printed pp. 83–84, over \(\mathbb Q\).
I used the recorded source inspections without reopening the originals or independently auditing their proofs.

At each degree bound the constant competitor \(2\) and coefficient finiteness for \(m(P)\le\log 2\) ensure attainment of the least positive measure.
If the unrestricted gap fails, the minima decrease to zero with infinitely many strict drops.
At a drop below \(\log 2\) the minimizer is monic up to sign, has no removable zero root, has unit constant term by the root product and is irreducible by additivity and strict decrease.
This justifies the conditional use of shrinking records.
The proposed existence of points on a subsequence of every such sequence remains an additional requirement for that contradiction.
The proof gives necessary restrictions at composite periods and supplies no construction of the points.
This intermediate review makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v151 Method](../../claims/Yin_C_G0933_v151.md#origin) | I checked the comparison with the global collision and the separate choice of each local multiple. |
| [Finding](#finding) | [v151 Statement](../../claims/Yin_C_G0933_v151.md#statement) | I checked the quantifiers, normalization, empty minima, both assertions and the exact constant criterion. |
| [Finding](#finding) | [v151 Short multiples](../../claims/Yin_C_G0933_v151.md#multiple) | I checked (3), overlap of extended cells, local variance, residue and output counts, trimming and the product. |
| [Finding](#finding) | [v151 Deletions](../../claims/Yin_C_G0933_v151.md#deletion) | I checked Laurent orientation, support, integrality, termination and nonvanishing in (4). |
| [Finding](#finding) | [v151 Empty intervals](../../claims/Yin_C_G0933_v151.md#isolation) | I checked repetition of every correction, the size condition, original energy and uniformity in (5) and (6). |
| [Finding](#finding) | [v151 Subdivision](../../claims/Yin_C_G0933_v151.md#branching) | I checked both ratios, observation margins, disjointness, integer radii, depths and the bad cell contradiction. |
| [Finding](#finding) | [v151 Order](../../claims/Yin_C_G0933_v151.md#order) | I checked both uses of (8), the full multiplicity, the minimal recurrence, (9) and the cyclotomic conclusion. |
| [Finding](#finding) | [v151 Prime periods](../../claims/Yin_C_G0933_v151.md#prime) | I checked the nilpotent action, the subgroup killed by the prime, multiplicities and the translated grid estimate. |
| [Finding](#finding) | [v151 Consequences](../../claims/Yin_C_G0933_v151.md#scope) | I checked the conditional record implication and its limits for constructions and composite periods. |
| [Finding](#finding) | [C933 v113 Periodic group](../../claims/Yin_C_G0933_v113.md#statement) | I matched the forward shift and the additive subgroup generated by all translates. |
| [Finding](#finding) | [C933 v113 Finiteness](../../claims/Yin_C_G0933_v113.md#order) | I checked the integer lattice quotient and nonzero determinant for arbitrary periods. |
| [Finding](#finding) | [C281 v1 Binary sums](../../claims/Yin_C_G0281_v1.md#statement) | I checked the domain of the absolute estimate for a monic minimal polynomial. |
| [Finding](#finding) | [C281 v1 Norm cells](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked strict separation, the complex place count and the uniform constant in the residue bound. |
| [Finding](#finding) | [L91 v1 Norm cells](../../ledger/Yin_L_G0091_v1.md#norm-grid-support-bound) | I compared the initially available norm argument with the retained proof in C281. |
| [Finding](#finding) | [C933 v116 Earlier theorem](../../claims/Yin_C_G0933_v116.md#statement) | I identified the growth, record and pressure hypotheses of the comparison result. |
| [Finding](#finding) | [C933 v116 Collision](../../claims/Yin_C_G0933_v116.md#collision) | I checked the global support comparison and the effect of removing initial zero coefficients. |
| [Finding](#finding) | [C933 v116 Index](../../claims/Yin_C_G0933_v116.md#factor) | I checked the cokernel and its surjection onto the subgroup when the two annihilators are coprime over the rationals. |
| [Finding](#finding) | [C933 v116 Minimal recurrence](../../claims/Yin_C_G0933_v116.md#minimal) | I checked (5) using only minimality, rationality, the reduction and the interval bound. |
| [Finding](#finding) | [C933 v114 Initial determinant](../../claims/Yin_C_G0933_v114.md#initial) | I checked the kernel index calculation after nonsingularity has been established by minimality. |
| [Finding](#finding) | [C933 v114 Hankel matrix](../../claims/Yin_C_G0933_v114.md#hankel) | I checked the column isometry and the squared Frobenius norm bound. |
| [Finding](#finding) | [C933 v66 Gram inequality](../../claims/Yin_C_G0933_v66.md#gram) | I checked the finite lower estimate of (12) with repetitions and arbitrary measure. |
| [Finding](#finding) | [C933 v148 Local pressure](../../claims/Yin_C_G0933_v148.md#statement) | I matched the pressure convention and the energy of the original character. |
| [Finding](#finding) | [C933 v148 Separation](../../claims/Yin_C_G0933_v148.md#separation) | I checked the finite Laurent identity with both ends zero and the possible multiplicity of the central portion. |
| [Finding](#finding) | [C933 v148 Volume](../../claims/Yin_C_G0933_v148.md#volume) | I checked the evaluation determinant and averaging of opposite offsets used in v150. |
| [Finding](#finding) | [C933 v148 Averages](../../claims/Yin_C_G0933_v148.md#averaging) | I checked the unconditional mean and collision identities (7) and (9). |
| [Finding](#finding) | [C933 v150 Local estimate](../../claims/Yin_C_G0933_v150.md#statement) | I matched the hypotheses (1)–(3) and conclusion (4) on the repeated cycle. |
| [Finding](#finding) | [C933 v150 Metric](../../claims/Yin_C_G0933_v150.md#metric) | I checked the geometric mean bound for nonzero integral tests. |
| [Finding](#finding) | [C933 v150 Determinant](../../claims/Yin_C_G0933_v150.md#determinant) | I checked the reflection cases, the discriminant and all multiplicities in (6) and (7). |
| [Finding](#finding) | [C933 v150 Lattice count](../../claims/Yin_C_G0933_v150.md#integer) | I checked dual separation and the dimension dependence in (9). |
| [Finding](#finding) | [C933 v150 Integral differences](../../claims/Yin_C_G0933_v150.md#overlap) | I checked the two end vectors at one observation, their size and the residue implication. |
| [Finding](#finding) | [C933 v150 Pressure](../../claims/Yin_C_G0933_v150.md#pressure) | I checked the truncation, collision estimate and normalized error for the two varying lengths. |
| [Finding](#finding) | [C147 v74 Covariance](../../claims/Yin_C_G0147_v74.md#covariance) | I checked the disk determinant and continuity for repeated reflected parameters. |
| [Finding](#finding) | [C345 v917 Gaussian sum](../../claims/Yin_C_G0345_v917.md#gaussian) | I checked (3) at zero shift with the scaled dual lattice in v150. |
| [Finding](#finding) | [C933 v136 Pressure](../../claims/Yin_C_G0933_v136.md#statement) | I matched the original frequency and the first assertion of (1) for unrestricted monic inputs. |
| [Finding](#finding) | [C933 v136 Limits](../../claims/Yin_C_G0933_v136.md#limits) | I checked the order of the two length limits at each fixed input. |
| [Finding](#finding) | [C901 v12 Multiplicity](../../claims/Yin_C_G0901_v12.md#statement) | I checked (2) for the primitive divisor of degree one at the root one. |
| [Finding](#finding) | [C901 v12 Disk estimate](../../claims/Yin_C_G0901_v12.md#disk) | I checked the derivative and repeated root estimate for the selected copies of one. |
| [Finding](#finding) | [C901 v12 Arc estimate](../../claims/Yin_C_G0901_v12.md#arcs) | I checked the half-length, normalized integral and coefficient norm in the specialization. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, strict decreases and reduction to irreducible units for the conditional implication. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the total logarithmic lower bound for \(P\) and for an individual positive-measure factor of \(R\). |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the root formula with multiplicities and the precise product form of the zero-measure case. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational degree of a primitive root of prime order in the field of a root of \(R\). |
