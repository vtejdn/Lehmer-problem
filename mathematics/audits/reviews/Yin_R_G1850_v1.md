---
author: Yin
---

# Independent review of distinct powers in a common normal metric

<a id="finding"></a>
## Whole-proof finding for C926 v44

At 2026-12-15T10:40 UTC I found the [arithmetic theorem, lattice corollary and real examples](../../claims/Yin_C_G0926_v44.md#statement) supported with all stated quantifiers.
The arithmetic obstruction is uniform in the distinct positive exponents and the rational isomorphism.
In the real examples the first quotient that fails to be an involution occurs at \(j=2n\).
The product of the window length and the smaller expansion can be any prescribed positive number.
I found no blocking mathematical or source issue.

I reviewed for Yin in a separate agent context outside proof development, with no collaborator dialogue, defense or repair role.
I verified the working-file SHA-256 `14FC5D94D8D8DE69A54B36D04986529A369D94A91C9426A2CAE5D519DB5D18C7` before inspection.
This finding covers lines 1–388 through the scope paragraph, before any assessment append.
I read the assignment, current rules, Task decisions and allocation, then the candidate and the needed mathematical arguments.
The candidate itself points to prior reviews and describes their scope.
I formed my first findings on both cases before opening earlier project verdicts, then compared the relevant decisions, findings, bindings and source evidence.
No project erratum file was present.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Equations on the full orbit

Monicity and reciprocity give constant coefficient one.
Irreducibility and positive measure exclude torsion roots, and degree preservation makes the values of each positive power distinct on the embeddings.
A torsion quotient would identify two such powers.
A torsion product identifies one root with the inverse of the other by the same reasoning.
Thus compression keeps the original degree, and the labels are exactly the two-element inverse pairs.

The inverse of \(X_j\) is \(V^jU^{-j}\), and conjugating it by \(U^{-j}\) gives \(X_{-j}\).
Hence the assumption of 36 involutions gives all the equations from \(-36\) through \(36\), including zero.
The evaluation matrix is invertible by the root bound for a nonzero polynomial of degree less than \(d\).
Its rows are permuted under field automorphisms, so rationality of the power-basis matrix gives the simultaneous covariance of \(C\) and its inverse.
Relabeling after applying \(g\) replaces \(\pi\) by \(g\pi g^{-1}\).

In the complexification both eigenbases are orthogonal for the same Hermitian product by normality and simplicity.
For instance a normal map minus a scalar has the same kernel as its adjoint, which puts an eigenvector in the adjoint eigenspace for the conjugate eigenvalue.
The twists only reassign the eigenvalues on each basis, including the possibly unnormalized columns of \(C\).
Taking adjoints reverses the order in (2), and exchanging sides gives (2) for \(c\pi,-j\).
Conjugation by \(g^{-1}\), this operation and conjugation by \(g\) allow successive left multiplications by every \(gcg^{-1}\) on the full interval.
This gives every element of \(H\) without applying Galois automorphisms to a metric.

### Small supports and independence

I checked the C345 v270 input at \(M=1\).
Two distinct labels have independent representatives since equal positive heights force equal absolute exponents in any dependence.
For two in a block of size \(l\) the absolute joint degree is at most \(2dl\) and \(d^2\).
The height product estimate at height \(\mu/d\) gives \(l\gg d/\log^{212}(3d)\).
This rules out competing minimal partitions, whose two block sizes would have product at most \(d/2\).
Writing \(r=d/(2l)\), we may take \(l>r+2\) and \(l\ge30\).

The reduction to natural alternating or symmetric actions concerns the actual labels.
The faithful action of the finite root permutation image on its multiplicative lattice remains faithful modulo three and gives rank \(\gg\sqrt{\log d}\).
For \(k\) independent roots in a block the relative joint degree over \(\mathbb Q^{\rm ab}\) is at most \(2^k r\) times the induced order.
With \(k\) as in C345 v264, the two costs \(\log c_2(k),\kappa_2(k)\) are at most \((\log d)^{1/3}\).
Order at most \(d^{k/2}\) would thus give at most \((3k/4)\log d+o(k\log d)\) against \(k\log(d/\mu)\).
This supplies the uniform growth used with the ordinary-pair and affine exclusions in v266–v268.
The separate review of v269 covers the classical alternative left as an input to the v270 review.
In particular it includes nested and complementary pairs, both symplectic refinement types and the odd orthogonal model in characteristic two.
For a natural module of dimension \(n\) over a field of size \(Q\), the bound \(l\ge Q^{n/4}\) holds even in the unitary case outside finitely many groups.
With \(H_{\rm loc}\) the induced group and \(e\) its socle index, \(e\ll n\log(2Q)\) and \(|H_{\rm loc}|\le eQ^{n^2}\).
Thus \(\log |H_{\rm loc}|/\log l\to\infty\) forces \(n\to\infty\) and \(eQ^2=l^{o(1)}\).
Thus the orbit bounds in v269 (1) at three or four independent coordinates contradict bounded measure even with the outer factor.

The block kernel projects with index at most \(r!<l!/2\), so its derived group surjects on each alternating factor.
A diagonal link would identify point stabilizers across linked blocks by the three-cycle argument for \(l\ge9\), yielding a block of size between two and \(r\).
The block lower bound excludes this.
The product of the separate factors is the unique minimal nontrivial normal subgroup by simplicity, transitivity on factors and triviality of the centralizer.
For the rank assertion, an intermediate rank from two through \(l-2\) would give a projective frame in the columns or their dual configuration that a three-cycle on the remaining letters fixes pointwise while moving other lines.
Thus the internal relation space has dimension at most one.
The perfect subgroup above one alternating factor fixes all roots outside that block and acts transitively on its labels.
Its fixed subspace on signed coordinates has dimension at most one, and each fixed vector has constant absolute coordinates.
An internal relation line, if present, exhausts this invariant space, so averaging leaves no invariant in the quotient.
Otherwise the column map is injective.
In either case a global relation has constant absolute coefficients on each block.
This gives the required independence on at most four labels, including labels from different blocks.

If \(c\) moves a label, the image of \(H\) contains every separate alternating factor.
Squaring a lift in \(H\) of a supported three-cycle kills all outside flips while moving all six selected roots.
Otherwise \(c\) flips precisely the nonreal pairs, which lie on the unit circle, so positive measure forces a real pair.
For this case I checked the count in v42 directly.
In v18 (4) the ordered off-diagonal distances give the absolute nonzero integral discriminant and each radial weight occurs \(2(d-1)\) times.
The diagonal bound \(1-e^{-1/d}\ge1/(2d)\) therefore gives
\[
 E_{1/d}\le d\log(2d)+2(d-1)\mu+(d-1)/2.
\]
At \(s=d^{-1/2}\) the geometric series converges absolutely for each reflected root.
Cauchy–Schwarz pairs \(e^{-j/d}b_{2j}/\sqrt{2j}\) with \(\sqrt{2j}e^{-(s-1/d)j}\), whose squared norm is \(O(d)\) since \(s-1/d\ge s/2\) for \(d\ge4\).
Thus \(\sum_x\Re((1+e^{-s}u_x^2)/(1-e^{-s}u_x^2))=O(d\sqrt{\log(2d)})\).
Each summand is nonnegative by the numerator \(1-e^{-2s}|u_x|^4\) after rationalization.
Except for at most \(2\mu/s\) roots by reciprocity, each real root contributes at least \(1/(1-e^{-3s})\ge1/(3s)\).
The real count divided by \(l\) is \(O(\log^{212+1/2}(3d)/\sqrt d)=o(1)\).
A block containing a real pair is therefore mixed.
Cycling a mixed triple changes exactly two flip positions, independently of signs in the lift.
The product with the original flips belongs to \(H\), and even permutations within a block and transitivity between blocks give any desired two labels.
One support size consequently works in every block.

### Separation of the powers and the row contradiction

The coefficient of \(u^k\) in the first diagonal change is \(I_{\sigma^{-1}u}-I_u\) for either sign of \(k\).
The changes add on disjoint supports, so the four equations leave exactly the two cross products on each side of (3).
Inversion of both labels' representatives reindexes the right side since the moved sets are unions of pairs.
Each base on the left has one signed exponent from each set.
A coincidence involves at most four labels, so independence forces agreement of both signed exponents.
Within either family this determines both roots.
Between families it would force \(a=b\) on the label in \(S\).

For \(q=2,3\) the number \(p=8q^2\) is 32 or 72.
The \(p\) consecutive equations beginning at \(-36\) end by \(35\), and the row at zero, when included, is a valid homogeneous equation.
Scaling the columns by nonzero powers reduces the coefficient matrix to the transpose of polynomial evaluation at \(p\) distinct nonzero points.
Its kernel is trivial.
The coefficient for \(u^a/v^b\) on the right comes from \(u^{-1},v^{-1}\) in the first term, with \(H_{u^{-1}}\) on the far right.
This verifies (4), including the order of multiplication.

For \(C_{xy}\ne0\) across labels the transitivity used in the proof is supplied by the subgroup fixing \(x\) and preserving the indicated block of \(\lambda(y)\).
The squared lifts of three-cycles avoiding \(\lambda(x)\) lie in that subgroup and move \(\lambda(y)\) to any available label.
There is no need for the full stabilizer of \(x\) to preserve another block or for arbitrary sign choices.
At most twelve labels suffice even in one block.
Row \(x\) of \(H_x\) has entry \(-1\) at \(x\), so (4) confines each \(w_i\) to the same two coordinates of \(H_{x^{-1}}\), including when \(\sigma\) flips that pair.
Right multiplication by \(C\) gives three disjointly supported rows, each nonzero at \(z_i\) with entry \(-C_{xz_i}\).
Invertibility preserves independence, impossible in that plane.

The remaining inverse-pair blocks of \(C\) are invertible.
On each pair \(UV^{-1}\) is an involution of determinant one, hence scalar \(I\) or \(-I\) by the distinct roots of \(t^2-1\).
On a pair with \(|x|>1\) equality of the larger moduli would give \(|x|^a=|x|^b\).
All large-degree requirements above concern the original orbit with \(\mu\le1\).
At bounded degrees the integral coefficients bounded by \(2^d e^\mu\) give a finite set, so a single positive threshold can avoid all remaining positive measures, including the empty-set case.
No bound on \(a,b\), the metric or the denominators of \(B\) entered this argument.

### Common lattice, powered orders and the fixed order

For the lattice corollary, \(U\) acts irreducibly because \(\mathbb Q[\alpha^a]=K\).
Both members of a nonreal conjugate pair count in the real singular spectrum, so the total expansion of \(U\) is \(a\mu\).
In v1 the primitive minima and submodular log volumes give the nested vertices and semistable quotient segments.
At exterior degree equal to the number of positive slope increases the unique maximizing selection consists of all these increases.
The two triangular changes cannot increase weight, and the leading rank-one component of the integral minors survives the change to orthogonal lifts.
The primitive decomposable factors and their duals bound its norm below by the exponential of the sum of the crossed jumps with multiplicities.
Irreducibility forces each cut to occur, giving spread at most \(a\mu\), also for a single segment.
This uses \(UL=L\) alone for invariance.

A nonzero integral \(D\) of rank \(k\) has primitive kernel, with torsion-free image.
The image slope is at least \(\lambda_{\min}\) even for an unsaturated image.
Subtracting the kernel ordinate from the total bounds the quotient slope above by \(\lambda_{\max}\).
On orthogonal representatives the induced volume multiplier is at most \(\|D\|^k\), giving (5) without covolume normalization.
Both lattice inverses exist, so equality on all of \(L/2L\) gives \(X_j=I+2Z_j\) with \(Z_j\) integral even without commutation.
The square defect divided by four equals \(Z_j+Z_j^2\).
For \(1\le j\le36\), normality and reciprocity give \(\|X_j\|\le e^{j(a+b)g}\le e^{36s_0}\), where \(g=\log\max_x|x|\le\mu\) and \(s_0=(a+b)\mu\).
Thus the norm of the divided square defect is at most \((e^{72s_0}+1)/4\le e^{72s_0}/2<e^{-s_0}\le e^{-a\mu}\) when \(73s_0<\log 2\).
This forces every defect to vanish, contradicting (1).
The extra condition on \(73s_0\) enters only here.

Each \(L_h\) has a power basis of length \(d\) and the monic unit equation gives an integral inverse to its multiplication.
For \(BL_b=L_a\), evaluating \((U-V)Bx\) gives \((A^aB-BA^b)x\) on \(L_b\).
This proves both invariances and the full congruence on \(L_a\) under the stated assumptions, allowing \(AL_a\ne L_a\).
Transport by an isometry and pullback of a common metric are inverse constructions for these normality requirements.

I checked the induced graph interpretation with domain \(L_b\) and target \(L_a\).
The graph of \(\bar B\) on the quotients is invariant under the reductions of \(A^b\oplus A^a\) exactly under the stated congruence.
Its inverse image \(\Gamma=\{(x,y)\in L_b\oplus L_a\mid y-Bx\in2L_a\}\) has index \(2^d\).
Since \(BL_b=L_a\), the two graph lattices of \(B,-B\) sum directly to \(\Gamma\), with parameters \((x+B^{-1}y)/2,(x-B^{-1}y)/2\) in \(L_b\).
In the orthogonal sum of the two metrics these graphs are perpendicular exactly when \(B\) is an isometry, by pairing \((u,Bu)\) with \((v,-Bv)\).
Thus the corollary excludes that splitting in the stated range.
At dyadic consecutive powers the usual power-basis identification gives the congruence by reduction of the powered polynomials, even with repeated residues.
A residue identification alone supplies no isometric lift.
Over \(\mathbb Q\) the powered minima have distinct measures \(b\mu,a\mu\), so the two axes are invariant and no graph of an isomorphism is invariant.
The rank-one condition on \(A^aB-BA^b\) in the separate graph test of v40 is neither assumed nor deduced here.
The exclusion in v42 concerns a single irreducible multiplication on an invariant lattice and cannot by itself exclude an orthogonal splitting of this reducible action.

On the fixed order, \(B\) preserves the same lattice and metric in both conjugations.
Conjugating the congruence once more gives \(B^2AB^{-2}\equiv (BAB^{-1})^2\equiv A^4\bmod 2\).
This lift is integral with integral inverse and has norm and inverse norm \(e^g\).
In v28 the source and target rescalings shift the mean slopes by \(2u,-2u\), giving the transformed lower bound \(e^{-2\mu-4u}\) for nonzero integral maps.
Writing \(D=B^2AB^{-2}\), the v28 products are \(Y=A^{-4}D\) and \(Z=DA^{-4}\), both congruent to the identity modulo two.
The transformed norm of \((Y-Y^{-1})/4\) is at most \(e^\eta/2\), giving the two involutions by vanishing and conjugation.
The transformed norm of \((YZ-ZY)/4\) is then at most \(e^{2\eta}/2\), forcing commutation.
The resulting eigenvector comparison gives \(e^{2t-4\eta}\le e^{2\eta}\).
At \(h=4,\ u=4\mu/d,\ \eta=g,\ t=4g\), the strict hypothesis is exactly \(16\mu/d+2\mu+2g<\log 2\), automatic for sufficiently small \(\mu\) since \(0<g\le\mu\).
The contradiction \(4g\le3g\) uses irreducibility of \(A\) and requires no degree condition on its powers.
A map between two powered orders need not preserve either lattice or metric under iteration.

### The real examples

I checked this construction independently of the arithmetic argument.
There are \(2^{2n-1}\) basis vectors, and the paired flips and the shift preserve their index set.
The single flip \(F_0\) acts on the ambient sign set and exchanges parity classes.
For \(Q=F_0F_1P_0\) the change in \(f\) is \(t(s_{-1}+s_0)\), while \((Qs)_0=-s_{-1}\).
Thus \(h\) is constant on \(Q\)-orbits and \(f\) on shift orbits.
Each positive diagonal factor commutes with its orthogonal permutation, giving normality and invertibility in the same standard metric.

The successive conjugates of \(F_0F_1\) multiply to \(F_0F_j\) after cancellations.
The weight at \(P_0^{-j}s\) differs from \(f(s)\) by \(ts_j\), giving (6).
For \(1\le j<2n\) the first application changes every basis norm and flips \(s_j\), so the second restores both the basis index and the norm.
At \(j=2n\) the permutation is the identity and the squared weights are \(e^{4nt s_0}\ne1\), where \(s_0\) here is a sign.
Hence the initial window ends exactly at \(m=2n-1\).
The power \(V^{2n}\) has a repeated eigenvalue already on the vectors with two minus signs.

The log singular values \(t(k-n)\) use even \(k\) for \(V\) and odd \(k\) for \(U\), with the full binomial multiplicities.
The two supports are disjoint, and reflection preserves parity and exchanges signs, giving equality with each map's inverse expansion.
The unsigned positive sum divided by \(t\) telescopes to \(n\binom{2n-1}{n}=(2n-1)D_n\).
In the alternating sum the index shift in the first tail changes its sign.
The two tails give \((-1)^{n+1}n(D_n-\binom{2n-2}{n})=(-1)^{n+1}D_n\), since the second binomial is \((n-1)D_n/n\).
Thus the two expansions are positive and distinct even at \(n=2\), where they are \(2t,4t\).
For every fixed \(M>0\), the specified \(t=M/(m(n-1)D_n)\) gives the smaller expansion \(M/m\) and the larger \(Mn/(m(n-1))\).
Both tend to zero and their larger-to-smaller ratio \(n/(n-1)\) tends to one.
This disproves exact equality and orthogonality tests at every stated fixed scale for general real normal maps.
It leaves quantitative control of the ratio open.

### Evidence and limits

The reviewed prefix of v42 through line 304 matches R1846's SHA-256.
Its coverage includes the two support cases and the real-root bound.
The propagation, separated coefficients and row argument for distinct powers require the new checks above.
I also matched the reviewed prefixes of C926 v27, v28, v29 and v40 through lines 464, 361, 397 and 497 respectively, and C910 v16 through line 239.
For C926 v1, v7, v10 and v18 and C917 v80 I found no matching whole-line prefix for the earlier candidate digests.
I checked the present arguments at the indicated scopes directly and compared the prior findings without assuming byte identity.

For source completeness I used the recorded edition and passage checks below at statement and applicability depth, without a new audit of the original external proofs.
Grayson's conventions agree with the polygon argument, and the later R1491 check establishes finite fibres in Lemma 1.15 and withdraws its initial source objection.
The quantitative crossing estimate belongs to v1.
Taylor's Theorem 5.2 (April 2021 edition, pp. 28–31) identifies the rational two-flag step proved there.
The evaluation argument agrees with Krattenthaler's square Vandermonde identity for arbitrary distinct complex nodes after transposition and column scaling.
The Salem sign-kernel comparison in v42 has a narrower signature than the calculation here.
I found no missing substantive attribution or unsupported external premise and draw no novelty conclusion from the reported search.

The full orbit recovers every coefficient of \(P\), hence all \(d/2\) free reciprocal coordinates in C910 v16.
Global integrality enters the discriminant and finite-degree arguments, and the corollary uses the entire quotient.
Negating the uniform theorem would require admissible arithmetic data at arbitrarily small positive \(\mu\) with a common normal metric and all 36 involutions, allowing the exponents and identification to vary.
Failure of any uniform threshold for the corollary would require arbitrarily small positive measures in that class with \(73(a+b)\mu<\log 2\), a common normal metric and a full common invariant lattice with equal reductions modulo two.
At equal exponents the separation between families disappears and \(B=I\) gives identity quotients.
The real examples fail the arithmetic simplicity requirement.
No argument here supplies the required simultaneous metric and congruence along a subsequence of every hypothetical shrinking family.
Both the uniform positive gap and the existence of integer polynomials with positive total log measures tending to zero remain open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v44 statement](../../claims/Yin_C_G0926_v44.md#statement) | All hypotheses, the uniform quantifiers in (1), the common-lattice corollary and the announced real comparison. |
| [Finding](#finding) | [C926 v44 proof](../../claims/Yin_C_G0926_v44.md#proof) | Negative powers, simultaneous covariance, adjoints in one metric and the whole normal closure in (2). |
| [Finding](#finding) | [C926 v44 permutations](../../claims/Yin_C_G0926_v44.md#permutations) | Inverse pairs, uniform independence, the real count and both sizes of prescribed support. |
| [Finding](#finding) | [C926 v44 difference](../../claims/Yin_C_G0926_v44.md#difference) | Four equations, both products, inversion of the indices, distinct bases, the full system and (3)–(4). |
| [Finding](#finding) | [C926 v44 rows](../../claims/Yin_C_G0926_v44.md#rows) | Squared lifts, both block positions, three independent rows, pair determinants and bounded degrees. |
| [Finding](#finding) | [C926 v44 lattice](../../claims/Yin_C_G0926_v44.md#lattice) | Powered irreducibility, quotient volumes in (5), integral square defects and the strict constant 73. |
| [Finding](#finding) | [C926 v44 orders](../../claims/Yin_C_G0926_v44.md#orders) | Full powered orders, transport of the congruence, pullback of metrics and the induced graph interpretation. |
| [Finding](#finding) | [C926 v44 fixed](../../claims/Yin_C_G0926_v44.md#fixed) | Iteration on one lattice, norms of the lift and the substitution into v28 (1). |
| [Finding](#finding) | [C926 v44 real](../../claims/Yin_C_G0926_v44.md#real) | All sign maps, normality, (6), nonorthogonal involutions through the exact last index and failure at the next one. |
| [Finding](#finding) | [C926 v44 expansions](../../claims/Yin_C_G0926_v44.md#expansions) | Both parities, (7), inverse expansions, scale for every positive \(M\), ratio limit and repeated spectrum. |
| [Finding](#finding) | [C926 v44 scope](../../claims/Yin_C_G0926_v44.md#scope) | Input provenance, limits of previous coverage, full arithmetic observation, equal powers and both unresolved alternatives. |
| [Finding](#finding) | [C926 v42 statement](../../claims/Yin_C_G0926_v42.md#statement) | Exact single-action lattice and metric hypotheses for the comparison. |
| [Finding](#finding) | [C926 v42 adjoint](../../claims/Yin_C_G0926_v42.md#adjoint) | Additional diagonal similarity and small obliqueness hypotheses in the stronger exclusion only. |
| [Finding](#finding) | [C926 v42 normal closure](../../claims/Yin_C_G0926_v42.md#normal-closure) | The two operations on permutations in the earlier commutator proof. |
| [Finding](#finding) | [C926 v42 labels](../../claims/Yin_C_G0926_v42.md#labels) | Compression, product action, independence and lifts supported on three pairs. |
| [Finding](#finding) | [C926 v42 real](../../claims/Yin_C_G0926_v42.md#real) | Equation (7), ordered energy, real-root count and flips of two pairs in each block. |
| [Finding](#finding) | [C926 v42 occupied](../../claims/Yin_C_G0926_v42.md#occupied) | Availability of disjoint moved sets and occupied columns, apart from the earlier projection rank condition. |
| [Finding](#finding) | [C926 v42 difference](../../claims/Yin_C_G0926_v42.md#difference) | Mixed commutator and coinciding inverse ratios in (8)–(9) for comparison. |
| [Finding](#finding) | [C926 v42 contradiction](../../claims/Yin_C_G0926_v42.md#contradiction) | The earlier plane and range contradiction and its distinct threshold. |
| [Finding](#finding) | [C926 v29 statement](../../claims/Yin_C_G0926_v29.md#statement) | Frobenius and order conditions distinguished from rational linearity. |
| [Finding](#finding) | [C926 v29 coordinates](../../claims/Yin_C_G0926_v29.md#coordinates) | Power basis, Galois permutation of rows and simultaneous transformation of indices. |
| [Finding](#finding) | [C926 v29 blocks](../../claims/Yin_C_G0926_v29.md#blocks) | Lifts fixing the row root and transitivity within the permitted labels. |
| [Finding](#finding) | [C926 v18 statement](../../claims/Yin_C_G0926_v18.md#statement) | The original single orbit at full degree. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected sums, arbitrary positive depth and absolute convergence. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Pointwise damping and the upper bound (4) at depth \(1/d\) with the actual polynomial discriminant. |
| [Finding](#finding) | [C926 v18 scales](../../claims/Yin_C_G0926_v18.md#scales) | Geometric series comparison only, excluding any use of its short depth range at the larger scale. |
| [Finding](#finding) | [C926 v1 statement](../../claims/Yin_C_G0926_v1.md#statement) | Expansion convention, real multiplicities, simultaneous jumps and the irreducible spread (2). |
| [Finding](#finding) | [C926 v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minima, submodularity, sublattice and quotient bounds, semistable wedges and duals. |
| [Finding](#finding) | [C926 v1 crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Flags, positive positions, integral rank-one component, orthogonal lifts and the sum over all cuts. |
| [Finding](#finding) | [C926 v1 graph](../../claims/Yin_C_G0926_v1.md#graph) | Finite gluing compared with the graph of an actual lattice isomorphism. |
| [Finding](#finding) | [C926 v1 powers](../../claims/Yin_C_G0926_v1.md#powers) | Distinct powered minima and the power-basis lift as context. |
| [Finding](#finding) | [C926 v27 statement](../../claims/Yin_C_G0926_v27.md#statement) | Original lattice, unit condition, normal metric and log house. |
| [Finding](#finding) | [C926 v27 integrality](../../claims/Yin_C_G0926_v27.md#integrality) | Kernel, unsaturated image, volume bound (4) and division of a binary square defect by four. |
| [Finding](#finding) | [C926 v27 separation](../../claims/Yin_C_G0926_v27.md#separation) | The two identities (7) and the eigenvector comparison reused in v28. |
| [Finding](#finding) | [C926 v28 statement](../../claims/Yin_C_G0926_v28.md#statement) | Full binary residue action, both norms, strict inequality and conclusion of (1). |
| [Finding](#finding) | [C926 v28 metrics](../../claims/Yin_C_G0926_v28.md#metrics) | Two normal rescalings, determinant costs and transformed map bound (6). |
| [Finding](#finding) | [C926 v28 binary](../../claims/Yin_C_G0926_v28.md#binary) | Integrality, vanishing in order, two identities and comparison in the original metric. |
| [Finding](#finding) | [C926 v10 metrics](../../claims/Yin_C_G0926_v10.md#metrics) | Real multiplicities in the complex embedding coordinates. |
| [Finding](#finding) | [C926 v10 trace](../../claims/Yin_C_G0926_v10.md#trace) | Orthogonality and permissible rescalings of the eigenlines only. |
| [Finding](#finding) | [C926 v10 reflected](../../claims/Yin_C_G0926_v10.md#reflected) | Damped distances in the two radial cases. |
| [Finding](#finding) | [C147 v45 energy](../../claims/Yin_C_G0147_v45.md#energy) | Conjugate reflected parameters and ordered discriminant bound (2). |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Square evaluation determinant and the Kra99 (2.1) attribution only. |
| [Finding](#finding) | [C910 v16 statement](../../claims/Yin_C_G0910_v16.md#statement) | Degree and reciprocal domain of the rank comparison. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational linear observation space, rank threshold and full coefficient recovery. |
| [Finding](#finding) | [C926 v7 statement](../../claims/Yin_C_G0926_v7.md#statement) | Residue identification and definition of the congruence lattice. |
| [Finding](#finding) | [C926 v7 gluing](../../claims/Yin_C_G0926_v7.md#gluing) | Full index and invariance under the sum action. |
| [Finding](#finding) | [C926 v7 powers](../../claims/Yin_C_G0926_v7.md#powers) | Identification of the two monogenic quotients in the dyadic example. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Power-polynomial congruence (3) for the dyadic comparison. |
| [Finding](#finding) | [C904 v244 digits](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient contraction including repeated residues at two. |
| [Finding](#finding) | [C926 v40 statement](../../claims/Yin_C_G0926_v40.md#statement) | Separate rank-one hypothesis on the powered graph. |
| [Finding](#finding) | [C926 v40 graphs](../../claims/Yin_C_G0926_v40.md#graphs) | Distinct irreducible factors, invariant axes and quotient by the graph. |
| [Finding](#finding) | [C345 v264 statement](../../claims/Yin_C_G0345_v264.md#statement) | Compressed degree and the dimension parameter for the order estimate. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton quotient classes, multiplicative labels and transitivity of the block stabilizers. |
| [Finding](#finding) | [C345 v264 block](../../claims/Yin_C_G0345_v264.md#block) | Absolute degree of two roots, block lower bound, lattice rank and degrees of tuples. |
| [Finding](#finding) | [C345 v264 order](../../claims/Yin_C_G0345_v264.md#order) | Uniform order growth from the relative joint degree and the choice of dimension. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | Fixed measure ceiling one at the original degree, independent alternating actions and omission rule. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Unique system, commutator projections, elimination of diagonal links and minimal normal subgroup. |
| [Finding](#finding) | [C345 v270 rank](../../claims/Yin_C_G0345_v270.md#rank) | Dual configurations, projective frames, perfect lifts and signed restrictions of global relations. |
| [Finding](#finding) | [C345 v260 intermediate](../../claims/Yin_C_G0345_v260.md#intermediate) | Dependence of both costs on dimension in the height inequality. |
| [Finding](#finding) | [C345 v266 statement](../../claims/Yin_C_G0345_v266.md#statement) | Pair stabilizer bound with one pair for every remaining label. |
| [Finding](#finding) | [C345 v266 ordinary](../../claims/Yin_C_G0345_v266.md#ordinary) | Ordinary line, independence of triples and the actual joint degree. |
| [Finding](#finding) | [C345 v266 pairs](../../claims/Yin_C_G0345_v266.md#pairs) | Short orbits for the subset and Cartesian actions. |
| [Finding](#finding) | [C345 v267 statement](../../claims/Yin_C_G0345_v267.md#statement) | Trivial radical for the induced action on each block. |
| [Finding](#finding) | [C345 v267 affine](../../claims/Yin_C_G0345_v267.md#affine) | Odd characteristic and the translated independent quartet in characteristic two. |
| [Finding](#finding) | [C345 v267 normal](../../claims/Yin_C_G0345_v267.md#normal) | Passage from a nonzero radical to a regular elementary abelian action on a subblock. |
| [Finding](#finding) | [C345 v268 statement](../../claims/Yin_C_G0345_v268.md#statement) | Uniform alternatives for the action on a minimal nonsingleton block. |
| [Finding](#finding) | [C345 v268 graphs](../../claims/Yin_C_G0345_v268.md#graphs) | Ordinary-pair valency bound and matching exclusion. |
| [Finding](#finding) | [C345 v268 normal](../../claims/Yin_C_G0345_v268.md#normal) | Simple factors, Cartesian and diagonal cases, subdirect induction and primitive action. |
| [Finding](#finding) | [C345 v268 standard](../../claims/Yin_C_G0345_v268.md#standard) | Bounded bases, subsets and the exclusion of nontrivial equal partitions. |
| [Finding](#finding) | [C345 v269 statement](../../claims/Yin_C_G0345_v269.md#statement) | All three classical subspace alternatives with varying dimensions and fields. |
| [Finding](#finding) | [C345 v269 degrees](../../claims/Yin_C_G0345_v269.md#degrees) | Simple and extended orbit counts, least degree, outer factors and (1). |
| [Finding](#finding) | [C345 v269 patch](../../claims/Yin_C_G0345_v269.md#patch) | Independent triples and quartets in translation actions and their orbit bounds. |
| [Finding](#finding) | [C345 v269 subspaces](../../claims/Yin_C_G0345_v269.md#subspaces) | Linear configurations, formed spaces, extensions, commutators and large orbits. |
| [Finding](#finding) | [C345 v269 refinements](../../claims/Yin_C_G0345_v269.md#refinements) | Both refinement types and the quotient by the polar radical in odd dimension. |
| [Finding](#finding) | [Gra84 statement](../literature/Gra84/Yin_U001.md#gra84-u001) | Printed pp. 605–610, lower polygon, log covolume slope and primitive quotient metric. |
| [Finding](#finding) | [Gra84 finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15 on printed p. 608, saturation and finite fibres. |
| [Finding](#finding) | [Gra84 edition](../literature/Gra84/readme.md#edition) | Journal scan and page numbering for the source correction. |
| [Finding](#finding) | [Tay92 source edition](../literature/Tay92/readme.md#yins-source-edition) | April 2021 edition and page numbering for the common basis attribution in v1. |
| [Finding](#finding) | [AD99 statement](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6, printed pp. 145–148, independent coordinates at rank two, absolute degree and exponent 212. |
| [Finding](#finding) | [Del09 statement](../literature/Del09/Yin_U001.md#del09-u001) | Theorem 1.6, printed pp. 981–984, relative degree, strict contrapositive and both explicit costs. |
| [Finding](#finding) | [GK00 statement](../literature/GK00/Yin_U001.md#gk00-u001) | Theorem I and corollary on pp. 744–745, automorphism bound for a nonabelian simple group. |
| [Finding](#finding) | [LS99 almost simple](../literature/LS99/Yin_U001.md#almost-simple) | Theorem 1.3, pp. 499–500, bounded base exception list. |
| [Finding](#finding) | [LS99 subspace action](../literature/LS99/Yin_U001.md#subspace-action) | Section 1.1, pp. 497–498, the three types entering v269. |
| [Finding](#finding) | [LS99 least degree](../literature/LS99/Yin_U001.md#least-degree) | Pages 501 and 508, faithful degree of the group and natural module field. |
| [Finding](#finding) | [Byo15 classical outer](../literature/Byo15/Yin_U001.md#classical-outer) | Section 5, printed pp. 892–894, field, graph and diagonal factors and bounded exceptions. |
| [Finding](#finding) | [Tay92 Witt extension](../literature/Tay92/Yin_U001.md#witt-extension) | Theorem 7.4 and extension with zero ambient radical. |
| [Finding](#finding) | [Tay92 orthogonal index](../literature/Tay92/Yin_U001.md#orthogonal-index) | Reflections and the derived group, including the odd orthogonal model. |
| [Finding](#finding) | [Tay92 finite indices](../literature/Tay92/Yin_U001.md#finite-indices) | Witt dimensions over the respective natural fields. |
| [Finding](#finding) | [BCP82 composition factors](../literature/BCP82/Yin_U001.md#composition-factors) | Simple-group list on p. 161 for alternating factors of degree at least five. |
| [Finding](#finding) | [Cox48 attribution](../literature/Cox48/readme.md#yin) | Attribution of the planar minimum-distance step to Kelly on p. 28. |
| [Finding](#finding) | [CM10 Salem kernel attribution](../literature/CM10/readme.md#cm10-salem-kernel-attribution) | Accepted manuscript, Proposition 2.3, pp. 4–5, one real pair only. |
| [Finding](#finding) | [R1846 v1 finding](Yin_R_G1846_v1.md#finding) | Earlier independent coverage of v42, particularly the two support constructions, the real count and their hypotheses. |
| [Finding](#finding) | [R562 v270 finding](Yin_R_G0562_v270.md#finding) | Independent check of separate factors, uniqueness and signed rank, using the classical exclusion at statement depth. |
| [Finding](#finding) | [R562 v269 finding](Yin_R_G0562_v269.md#finding) | Independent proof check of the classical exclusion including both linear configurations and characteristic two. |
| [Finding](#finding) | [R562 v268 finding](Yin_R_G0562_v268.md#finding) | Independent primitive reduction, subdirect products, exceptional actions and base-size interface. |
| [Finding](#finding) | [R562 v267 finding](Yin_R_G0562_v267.md#finding) | Independent check of translation, projected coincidences and passage to normal orbits. |
| [Finding](#finding) | [R562 v266 finding](Yin_R_G0562_v266.md#finding) | Independent coverage of ordinary pairs, projected lines and short orbits. |
| [Finding](#finding) | [R562 v264 finding](Yin_R_G0562_v264.md#finding) | Independent check of height normalizations, rank, degrees and uniform growth of the induced order. |
| [Finding](#finding) | [R562 v260 finding](Yin_R_G0562_v260.md#finding) | Independent check of the explicit constants for the growing dimension. |
| [Finding](#finding) | [R1642 v1 finding](Yin_R_G1642_v1.md#finding) | Independent check of the original orbit, damping, discriminant and sampling upper bound. |
| [Finding](#finding) | [R1620 v1 finding](Yin_R_G1620_v1.md#finding) | Independent check of normal coordinates and pointwise reflection in v10. |
| [Finding](#finding) | [R1297 v1 finding](Yin_R_G1297_v1.md#finding) | Independent check of the conjugate convention and discriminant normalization. |
| [Finding](#finding) | [R1826 v1 finding](Yin_R_G1826_v1.md#finding) | Independent check of rational covariance, squared lifts, separate actions and the Scott and alternating automorphism attributions. |
| [Finding](#finding) | [R1491 v1 finding](Yin_R_G1491_v1.md#finding) | Independent check of filtration, exterior estimate, congruence graph and Taylor Theorem 5.2 attribution. |
| [Finding](#finding) | [R1491 v1 source recheck](Yin_R_G1491_v1.md#source-recheck) | Withdrawal of the initial source caveat concerning Grayson Lemma 1.15 only. |
| [Finding](#finding) | [R1807 v1 finding](Yin_R_G1807_v1.md#finding) | Independent coverage of the original volume bound, integral defects and eigenvector comparison. |
| [Finding](#finding) | [R1823 v1 finding](Yin_R_G1823_v1.md#finding) | Independent check of the two rescalings, successive binary defects and bound in v28 (1). |
| [Finding](#finding) | [R1668 v1 finding](Yin_R_G1668_v1.md#finding) | Independent check of the reciprocal observation space and scope of deficient data. |
| [Finding](#finding) | [R1613 v1 finding](Yin_R_G1613_v1.md#finding) | Independent check of Kra99, arXiv:math/9902004v3, §2.1, p. 5, (2.1) only. |
| [Finding](#finding) | [R1587 v1 finding](Yin_R_G1587_v1.md#finding) | Independent finite gluing and powered-order verification, limited here to the objects and congruence. |
| [Finding](#finding) | [R1126 v1 finding](Yin_R_G1126_v1.md#finding) | Independent check of the digit gain in C911 (3). |
| [Finding](#finding) | [R562 v1967 finding](Yin_R_G0562_v1967.md#finding) | Independent coefficient calculation allowing arbitrary multiplicities. |
| [Finding](#finding) | [R1842 v1 finding](Yin_R_G1842_v1.md#finding) | Independent check of the two invariant axes and graph quotient in the rank-one comparison. |
| [Finding](#finding) | [C926 v42 decision](../../claims/Yin_C_G0926_v42.md#decision-orthogonal-exclusion) | Earlier commutator argument, small supports and selection of R1846. |
| [Finding](#finding) | [C926 v29 decision](../../claims/Yin_C_G0926_v29.md#decision-row-support-and-norm) | Selected embedding and block calculations. |
| [Finding](#finding) | [C926 v18 decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Selection of the proof containing the upper estimate. |
| [Finding](#finding) | [C926 v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selected crossing proof and both R1491 findings. |
| [Finding](#finding) | [C926 v27 decision](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Selected argument for integral defects. |
| [Finding](#finding) | [C926 v28 decision](../../claims/Yin_C_G0926_v28.md#decision-two-normal-metrics) | Selected binary comparison and evidence. |
| [Finding](#finding) | [C926 v10 decision](../../claims/Yin_C_G0926_v10.md#decision-canonical-trace-volume) | Earlier normal coordinates and reflected distances. |
| [Finding](#finding) | [C147 v45 decision](../../claims/Yin_C_G0147_v45.md#decision-farey-discriminant-transport) | Selection for the discriminant comparison. |
| [Finding](#finding) | [C917 v80 decision](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Selection for the determinant attribution. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation convention and selected finding. |
| [Finding](#finding) | [C926 v7 decision](../../claims/Yin_C_G0926_v7.md#decision-gaussian-affinity-through-congruence) | Finite identification and its reviewed realization only. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection for the power congruence. |
| [Finding](#finding) | [C904 v244 decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Reviewed contraction at two. |
| [Finding](#finding) | [C926 v40 decision](../../claims/Yin_C_G0926_v40.md#decision-rank-one-degree-or-lattice) | Separate graph hypotheses and selected review. |
| [Finding](#finding) | [C345 v260 decision](../../claims/Yin_C_G0345_v260.md#decision-intermediate-normal-closures-reviewed) | Explicit dimension costs. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Compression, block estimates and the selected review. |
| [Finding](#finding) | [C345 v266 decision](../../claims/Yin_C_G0345_v266.md#decision-ordinary-lines-reviewed) | Ordinary pairs and excluded actions. |
| [Finding](#finding) | [C345 v267 decision](../../claims/Yin_C_G0345_v267.md#decision-block-solvable-radicals-reviewed) | Affine exclusion and radical statement. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Primitive alternatives. |
| [Finding](#finding) | [C345 v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Classical exclusion and its own review. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Adopted partition, relation argument and exact earlier dependencies. |
| [Finding](#finding) | [T0001 decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual question and scope. |
| [Finding](#finding) | [T0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted objective and completion boundary. |
| [Finding](#finding) | [T0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, unrestricted integer polynomials and both alternatives. |
| [Finding](#finding) | [T0002 decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Joint scope and selection only. |
| [Finding](#finding) | [S0001 allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 full arithmetic requirement and the two-order question. |
| [Finding](#finding) | [S0016 route](../../strategies/Yin_S_G0016.md#threshold) | Identification of powers, earlier orthogonal exclusion and the missing existence implication. |
