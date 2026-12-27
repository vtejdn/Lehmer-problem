---
author: Yin
---

# Independent review of the periodic energy bounds in C933 v151

## Finding

At 2026-12-27T04:02 UTC I found no mathematical gap in the full working candidate [C933 v151](../../claims/Yin_C_G0933_v151.md#statement).
I checked lines 1–361 of `mathematics/claims/Yin_C_G0933_v151.md`, 22,856 bytes, with SHA-256 `9444950AF90D053B041790186C3B1AB78BED0873CC30902909881B7784ED9093`.
The argument proves (1) for nonconstant points at every prime in the stated range, both necessary conditions in (2) for arbitrary periods in that range and the separate constant point criterion.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing this proof.
I received the fixed input, the original question, the review instructions and the main agent's startup facts.
I formed my initial findings from the candidate and the mathematical passages of its dependencies before consulting selected decisions, source evidence or previous findings.
I excluded development dialogue and author defenses.

### Simultaneous vanishing from local collisions

Fix \(\epsilon>0\) and a sequence of nonzero points with \(\mu E(x)\le C\).
Bounded degree and bounded measure would bound every integer coefficient and leave only finitely many positive measures, so \(d\to\infty\).
Voutier's bound gives \(E(x)=O_C(\log^3(3d))\).
For \(q=22+\epsilon/2\), the function \(t/\log^q(2t)\) increases once \(\log(2t)>q\).
Evaluating at the lower endpoint gives \(d k^4\Lambda^6/n=O_\epsilon((\log d)^{-\epsilon/2})\), uniformly with no upper bound on \(n\).
In particular \(M_0=L_0\sim n/k\), \(kN=o(M_0)\) and the two extensions into a cell from its neighbors have combined length less than \(M_0\).
The enlarged cells therefore cover each index at most twice, leaving at most \(2000\Lambda E(x)=O_C(\Lambda^4)=o(k)\) bad cells.

Write a good cell as \([a,b]\) in integer order and observe on \(W=[a-N,b+kN]\).
For each \(0\le i<N\), \(W+i\) lies in the enlarged cell with no repeated coordinate modulo \(n\).
The sum of the coordinate variances is \(\tfrac14\sum_{i<N}\sum_{j\in W}u_{j+i}^2\le N/(4000\Lambda)\).
This uses independence of the input bits even though output coordinates may be correlated.
At least \(2^{N-1}\) words meet the doubled bound for the squared deviation.

In C281 the half-open cells of side one at real places and \(1/\sqrt2\) in each complex coordinate separate distinct algebraic integers by their nonzero integral norm.
Centering at the half sum gives radius at most \(N\max(1,|\beta|)^{N-1}/2\) at each embedding \(\beta\).
Counting complex places twice gives the stated \((4N)^d e^{(N-1)\mu}\) bound, and monic division identifies these values with the residues.
Its logarithm divided by \(N\) tends to \(1/10\).
Within each residue choose a retained reference word.
All output differences from it are integral by \(P(S)x=0\), and their squared norms are at most \(4N/(2000\Lambda)\).
The integer one-norm is bounded by the squared norm, so signed coordinate lists with zero padding give at most \(\exp(N/250)\) possibilities, even if the allowed list length is zero.
Thus \(e^{N/5+N/250}<2^{N-1}\) eventually, forcing equal real outputs in one residue.

For a word difference \(\pm X^j f_i\), the shift sends vanishing on \(W\) to vanishing of \(f_i(S)u\) on \(W+j\).
Since \(0\le j<N\), this contains \([a,b+kN]\).
The first and last surviving coefficients are signs, and \(P(0)\ne0\) permits removal of \(X^j\) without losing divisibility.
For the product \(f\), the other factors use only forward shifts of size less than \(kN\) on this cell.
This proves simultaneous vanishing on all good cells for the original lift.
The product is nonempty, has length at most \(N^k\) by convolution and has degree \(D+\deg A<kN\) after extracting the exact power \(P^s\).

### Deletions and the change of period

In the convention \(X^{-i}\) for position \(i\), multiplication by \(X\) implements \(S\).
If the extreme nonzero indices of a removed piece are \(a,b\), those of its Laurent quotient are \(a+D,b\) since the two endpoint coefficients of \(P^s\) are nonzero.
Monic division after a monomial shift gives an integral quotient.
The whole piece occupies less than one cycle, so reducing the quotient indices modulo \(n\) implements exactly the specified subtraction, including across index zero.
Each step erases an original nonzero entry and creates none.
At termination every proper interval meeting \(B_0\) has multiplicity less than \(s\) at \(P\).
On a subsequence with \(A(S)x\ne0\), the integral corrections preserve that reduction of \(z^*\), and \(B_0\) is nonempty because \(P\) has no root of unity and \(P^s(S)\) is invertible over the reals.

Put \(n'=n^k\) and \(q'=n'/n\).
On this cycle the sum of \(S^{tn}e_0\) for \(0\le t<q'\) is the indicator of the original zero class modulo \(n\).
Consequently repeating one correction uses precisely the translates \(X^{tn}H_\nu\) acting on the new coordinate vector.
There are at most \(nq'=n'\) terms altogether.
The common translation to the observation origin can be undone in the choice of ordinary representative for each term.
Its product with \(P^s\) then has degree below \(n\) and length at most \(nN^k\le(n')^2\), because the deleted entries are bounded by \(\ell(f)\|u\|_\infty\).
Also \(\ell(f)\le N^k\le n'\) and the repeated \(u\) is centered.
C933 v150 imposes no least-period hypothesis.

The two empty flanks and the nondivisible portion give v150 (2) on this repeated cycle.
Its observation interval is \([1-m,g+m+D-2]\) in translated coordinates, with \(g+2m+D-2\le n-2\) positions.
It counts each original coordinate at most once.
The test uses the local energy of \(x\) even after all changes to \(z^*\).
Since \(s=O(k\log(2d))\), \(\log(2n')\le k\Lambda\) and \(1/\mu=O(\log^3(3d))\), we have
\[
  \frac{\deg A + d s^2\log(2n')/\mu}{m}
  =O\left(\frac{d k^4\Lambda^6}{n}\right)=o(1)
\]
uniformly for \(m\ge M_0>D\).
In v150 the two integral differences are counted relative to a common observation and the unconditional cosine bound uses the original frequency.
The pressure input bounds both finite lengths by the same supremum for each \(P\).
Thus the error in (5) tends to zero uniformly even for intervals selected after the deletions and during subdivision.

### Both uses of the gap estimate

With fixed \(C\), choosing \(\delta\) as in the candidate leaves a fixed positive margin in (5) if \(g\le\delta m\).
For a ball of radius \(r\) comparable to \(n\), absence of a second error at distance in \((\delta r/40,r/2]\) would provide such a block.
Indeed \(2\lfloor\delta r/40\rfloor+1\le\delta\lfloor r/4\rfloor\) eventually, the flanks fit within radius \(r/2\), \(m=\lfloor r/4\rfloor\ge M_0\) and \(g+2m+D<n\).
The resulting two centers are separated by more than twice \(\lfloor\delta r/120\rfloor\), and both smaller balls lie in the parent.
For each fixed \(b\) the choice of \(c_b>0\) in (6) also leaves a fixed positive margin.
After a fixed number of binary subdivisions with \(2^j>C/c_b\), disjointness and the total bound give one ball of scaled energy at most \(c_b\) and radius \(r_*\gg_{C,b}n\).

Choose \(b\) depending on \(\epsilon\) so that (7) holds, possible since \(\alpha_b\to1\).
In a descendant with \(r\ge100b M_0\), \(m=\lfloor r/(4b)\rfloor\ge25M_0\).
An empty interval on each side would enclose a block containing the center with \(1\le g\le2bm+1\le3bm\).
Its observation reaches at most \(bm\) to the left and \(bm+D\) to the right, inside the ball, and \(g+2m+D\le n\).
This violates (6).
On the fully occupied side every other interval supplies centers separated by at least \(m+1\), so balls of radius \(\lfloor m/3\rfloor\ge r/(100b)\) are disjoint and stay in the parent.

For \(p=\lfloor\log(r_*/M_0)/\log(100b)\rfloor\), the radius before each of the first \(p\) subdivisions is at least \(100bM_0\).
Final radii are at least \(M_0\), so even a cell of length \(M_0+1\) contains at most one final center.
The resulting \(\lfloor b/2\rfloor^p\gg_{C,b}k^{\alpha_b}\) distinct bad cells contradict the upper bound by (7).
This proves eventual annihilation by \(A\) along every bounded sequence in the statement.

### The two bounds on the same subgroup

For \(F=P^j B\) with \(P\nmid B\) and \(B(S)x=0\), the quotient by \((P,B)\) maps onto \(H_x\) by evaluation on \(x\).
It is the cokernel of multiplication by \(B\) modulo \(P\), of order \(\prod_\beta |B(\beta)|\) by the power basis and evaluation at the distinct roots.
The coefficient of \(t^j\) in \(F(\beta+t)\) is exactly \(P'(\beta)^j B(\beta)\).
The binomial coefficient bound and \(\prod_\beta |P'(\beta)|=|\operatorname{disc}P|\ge1\) give (8) with the total measure \(\mu\).
First use \(F=f\) and \(B=A\).
The three terms are bounded by \(dk\log N\), \(kN\Lambda\) and \(\mu kN\), giving \(O(dk\Lambda^2)\).

A good cell has \(L\ge M_0\gg N\) and all internal real equations of its own \(f_i\).
The first \(\deg f_i\) values determine the entire extension over the reals and modulo one since both endpoint coefficients are units.
Its reduction is a translate of \(x\), hence nonzero, and the subgroup is unchanged since \(S^{-1}=S^{n-1}\) on the cycle.
The finite kernel of \(P(S)\) on the torus gives rational lifts.
Monic division and integrality of the roots give a monic integral minimal recurrence \(R\mid f_i\), with nonzero constant term and \(1\le h=\deg R<N\).

For the extension \(a_j\) let \(U=(a_{i+j})_{0\le i,j<h}\).
A nonzero rational kernel vector would give a shorter annihilator, since its output satisfies \(R\) and starts with \(h\) zeros.
Thus \(U\) is nonsingular.
Monic reduction modulo \(R\) represents every shift combination in degree below \(h\), and its first \(h\) coordinates determine its reduction everywhere.
Hence the kernel of \(z\mapsto Uz\bmod1\) on \(\mathbb Z^h\) has index \(|H_x|\).
Multiplying \(U\) by a basis matrix of that kernel gives a nonsingular integer matrix, so \(|\det U|\ge1/|H_x|\).

For \(t=h\lfloor L/(2h)\rfloor\) let \(V\) have rows the first \(t\) monomials reduced modulo \(R\).
I checked the finite lower bound of v66 directly for arbitrary \(m(R)\).
The coefficient columns of the successive shifts of \(R\) of degree below \(t\) form a basis of the integral kernel of \(V^{\mathsf T}=[I\ C_0]\).
Comparison with the basis having blocks \(-C_0,I\) gives Gram determinant \(\det(V^{\mathsf T}V)\).
Each successive squared residual is the minimum squared coefficient norm of \(R\) times a monic polynomial of the prescribed degree.
Reflecting each exterior factor of \(R\) preserves the circle modulus and gives leading coefficient of modulus \(e^{m(R)}\), with repetitions counted.
Thus \(\det(V^{\mathsf T}V)\ge e^{2(t-h)m(R)}\) without any smallness assumption on \(m(R)\).

The larger Hankel matrix \(VUV^{\mathsf T}\) has squared Frobenius norm at most \(tE(x)\) since \(2t-2<L\).
Orthogonalizing the columns of \(V\) reduces it isometrically to a square matrix of order \(h\) with absolute determinant \(|\det U|\det(V^{\mathsf T}V)\).
Bounding that determinant by the product of column norms and using their quadratic mean gives (9) since \(2(t-h)\ge L-4h\).

For positive \(m(R)\), one positive-measure irreducible factor gives \(m(R)\gg1/\log^3(3N)\) by Voutier or the integer bound in degree one.
The right side of (9) is bounded above by \(O_C(dk\Lambda^2+N\log(2L))=o(L/\log^3(3N))\) by (3), whereas \(h=o(L)\).
This forces \(m(R)=0\), so Kronecker gives the cyclotomic product with multiplicities.
Since \(P\) has positive measure, \(R\) divides \(B=f_i/P^j\) for the exact multiplicity \(j\) in this single factor.
Now \(B(S)x=0\) and (8) gives at most \(d\log N+N\log N+\mu N=O(d\log^2(2d))\) with an absolute constant.
Only the threshold for reaching this conclusion can depend on the fixed energy bound and \(\epsilon\).

### Prime periods and constants

Eventually \(n-1>h\).
If a root of \(R\) had order divisible by the prime \(n\), its field of degree at most \(h\) would contain a primitive \(n\)-th root of degree \(n-1\).
Thus the common multiple \(J\) in the candidate is coprime to \(n\).
The polynomial \(R\) annihilates the entire subgroup by commutation, so \(R\mid(X^J-1)^h\) implies \((S^J-I)^h=0\) there.
Writing \(S\) as a positive power of \(S^J\) gives \(B^h=0\) for \(B=S-I\).
For \(h=1\) this already forces constancy.
Otherwise the binomial expansion of \(S^n-I\) through \(h-1<n\) gives \(nB(I+T)=0\), where \(T=\sum_{j=2}^{h-1}(\binom{n}{j}/n)B^{j-1}\).
Primality makes the coefficients integral and nilpotence of \(T\) makes \(I+T\) invertible, so \(nBH_x=0\).

With \(R=(X-1)^vR_0\), the complementary factor divides \((1+\cdots+X^{J-1})^h\), hence \(R_0(1)\mid J^h\).
On \(BH_x\) the scalar \(R_0(1)\) is invertible and \(R_0(S)-R_0(1)I\) is nilpotent.
Applying \(R_0(S)^{-1}\) on this subgroup to \(B R(S)x=0\) yields \(B^{v+1}x=0\).
For \(v=0\) this gives constancy.
For \(v\ge1\), C901 v12 (2) with the primitive divisor \(X-1\) and exponent \(v\) gives \(v^2\le\pi e^2 N\log N\), using the individual \(f_i\).

The coordinates of \(B^i x\) for \(i\ge1\) are killed by \(n\).
Since \(v\le h<n\), all the binomial polynomials through degree \(v\) exist over \(\mathbb F_n\).
For a nonconstant point the resulting polynomial \(r\) is nonconstant, and every fiber has at most \(v\) elements.
The arc of length \(1/(4v)\) meets at most \(n/(4v)+1\) points of any translate of the grid.
As \(v=o(n)\), at least half the indices have distance at least \(1/(8v)\).
Thus \(\mu E(x)\ge n\mu/(128v^2)\to\infty\), contradicting boundedness.
Any failure of (1) would supply such a bounded subsequence of minimizers, since the groups are finite and an empty minimum is infinite.

The constant kernel is the kernel of multiplication by the nonzero integer \(P(1)\) on the circle.
For \(|P(1)|\ge2\) the least nonzero distance is \(1/|P(1)|\).
For \(|P(1)|=1\) only zero remains and \(n\mu\to\infty\) by Voutier.
Together these facts give both directions of the stated criterion even on mixed sequences.

### Evidence and limits

I checked the selected decisions for the cited Claim inputs at their uses.
The first 14,591 bytes of v150 and 9,704 bytes of v116 match the SHA-256 digests in [R2249](Yin_R_G2249_v1.md#finding) and [R2131](Yin_R_G2131_v1.md#finding), respectively.
The first 27,200 bytes of v136 match the digest in both [R2152](Yin_R_G2152_v1.md#finding) and [R2153](Yin_R_G2153_v1.md#finding).
I checked the v150 overlap and pressure calculations against the repeated data.
I used the established v136 pressure theorem for all shrinking monic inputs at its reviewed scope, including the supremum over finite lengths after the fixed-polynomial limit.
I did not repeat its underlying proof or the full chain of earlier reviews.
The restrictions on records, substitutions and prime size in v116 play no role in the finite determinant calculation above.

I found the source evidence sufficient for each external use.
I accept Vou96, author manuscript v1, Section 1, Corollary 2, pages 1 and 3–4, for degree times absolute logarithmic height of nonzero nontorsion algebraic numbers of degree at least two.
Smy08, arXiv math/0701397v2, page 322, supplies the root formula and Kronecker criterion with multiplicities.
Mil22, Kea Books edition, pages 83–84, Lemma 5.9 and Theorem 5.10, give the primitive cyclotomic degree over the rationals.
I used the specified local source inspections and checked applicability here without reopening the originals or auditing the source proofs.

If the unrestricted gap fails, the minima up to degree \(d\) exist by coefficient finiteness below the ceiling \(\log 2\) and decrease strictly infinitely often toward zero.
At such decreases below the ceiling, removing content, a zero root or a proper factor and bounding the two endpoint coefficients shows that the minimizer is a monic irreducible unit up to sign.
Thus the proposed construction on a subsequence of every shrinking record sequence would contradict (1) under the stated point condition.
This review establishes no construction, leaves the composite exceptions in (2) open and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v151 Method](../../claims/Yin_C_G0933_v151.md#origin) | I checked the comparison with the global collision and the use of distinct local multiples. |
| [Finding](#finding) | [v151 Periods and exceptions](../../claims/Yin_C_G0933_v151.md#statement) | I checked all sequence quantifiers, both bounds, the empty minimum and the constant criterion. |
| [Finding](#finding) | [v151 Local multiples](../../claims/Yin_C_G0933_v151.md#multiple) | I checked (3), cell coverage, variances, the two counts, trimming and the product on every good cell. |
| [Finding](#finding) | [v151 Deletions](../../claims/Yin_C_G0933_v151.md#deletion) | I checked the Laurent directions, quotient bounds, termination and nonempty final support under the contrary hypothesis. |
| [Finding](#finding) | [v151 Empty intervals](../../claims/Yin_C_G0933_v151.md#isolation) | I checked every hypothesis of v150 on the repeated cycle and both uniform consequences of (5). |
| [Finding](#finding) | [v151 Subdivision](../../claims/Yin_C_G0933_v151.md#branching) | I checked both radii, integer endpoints, disjointness, local energy, the number of generations and the contradiction. |
| [Finding](#finding) | [v151 Order and annihilator](../../claims/Yin_C_G0933_v151.md#order) | I checked the two applications of (8), the recurrence, (9), the zero measure deduction and the absolute constant. |
| [Finding](#finding) | [v151 Prime periods](../../claims/Yin_C_G0933_v151.md#prime) | I checked nilpotence, invertibility on the image of the difference, multiplicity, fiber sizes and energy. |
| [Finding](#finding) | [v151 Construction](../../claims/Yin_C_G0933_v151.md#scope) | I checked the conditional implication along strict records and the remaining restrictions. |
| [Finding](#finding) | [C933 v113 Periodic group](../../claims/Yin_C_G0933_v113.md#statement) | I matched the forward shift, periodic kernel and subgroup of shift combinations. |
| [Finding](#finding) | [C933 v113 Finiteness](../../claims/Yin_C_G0933_v113.md#order) | I checked invertibility over the reals and rationality of the lifts. |
| [Finding](#finding) | [C933 v116 Earlier theorem](../../claims/Yin_C_G0933_v116.md#statement) | I checked the large prime and record hypotheses for the comparison in the introduction. |
| [Finding](#finding) | [C933 v116 Binary words](../../claims/Yin_C_G0933_v116.md#collision) | I checked how global subtraction and removal of powers change for a local output. |
| [Finding](#finding) | [C933 v116 Minimal recurrence](../../claims/Yin_C_G0933_v116.md#minimal) | I checked the exact finite estimate (5) for a nonzero translated periodic point. |
| [Finding](#finding) | [C933 v116 Index](../../claims/Yin_C_G0933_v116.md#factor) | I checked the cokernel map and the determinant at simple roots, as well as the change to the prime argument. |
| [Finding](#finding) | [C281 v1 Binary residues](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the half-open cells, complex multiplicity and absolute constant in (1). |
| [Finding](#finding) | [C933 v148 Local pressure](../../claims/Yin_C_G0933_v148.md#statement) | I matched the pressure, original character and observation interval conventions. |
| [Finding](#finding) | [C933 v150 Local estimate](../../claims/Yin_C_G0933_v150.md#statement) | I checked (1)–(4) with period \(n^k\) and the original local energy. |
| [Finding](#finding) | [C933 v150 Overlap](../../claims/Yin_C_G0933_v150.md#overlap) | I checked control by the translated products and the integral differences at a common observation. |
| [Finding](#finding) | [C933 v150 Pressure](../../claims/Yin_C_G0933_v150.md#pressure) | I checked the conditional error, both lengths and the dependence on the logarithm of the enlarged period. |
| [Finding](#finding) | [C933 v136 Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | I matched the first assertion of (1) to the monic inputs and original frequency in v150. |
| [Finding](#finding) | [C933 v136 Length limits](../../claims/Yin_C_G0933_v136.md#limits) | I checked the order of the two fixed-input limits and the resulting uniform pressure bound. |
| [Finding](#finding) | [C933 v114 Kernel index](../../claims/Yin_C_G0933_v114.md#initial) | I checked the lattice argument after proving nonsingularity by minimality. |
| [Finding](#finding) | [C933 v114 Hankel matrix](../../claims/Yin_C_G0933_v114.md#hankel) | I checked the isometry, column bound and multiplicity of lifted entries. |
| [Finding](#finding) | [C933 v66 Measure range](../../claims/Yin_C_G0933_v66.md#statement) | I distinguished the opening measure hypothesis from the range of the finite lower estimate. |
| [Finding](#finding) | [C933 v66 Gram determinant](../../claims/Yin_C_G0933_v66.md#gram) | I checked the kernel bases and the lower half of (12) directly with repeated factors. |
| [Finding](#finding) | [C901 v12 Multiplicity](../../claims/Yin_C_G0901_v12.md#statement) | I checked (2) at the divisor \(X-1\) of the individual short multiple. |
| [Finding](#finding) | [C901 v12 Derivative bound](../../claims/Yin_C_G0901_v12.md#disk) | I checked the derivative and repeated-node estimate used at the root one. |
| [Finding](#finding) | [C901 v12 Arc integral](../../claims/Yin_C_G0901_v12.md#arcs) | I checked the normalized deficit for the single chosen root and its coefficient bound. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the monic irreducible unit reduction at strict decreases. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the original polynomial and for a positive-measure irreducible factor of the recurrence. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total natural logarithm, product formula and zero measure criterion with repetitions. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the degree over the rationals of a primitive root of prime order. |
| [Finding](#finding) | [R2249](Yin_R_G2249_v1.md#finding) | I matched the reviewed v150 text and the coverage of the overlap count and uniform estimate. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | I matched the v136 input and checked the pressure normalization and order of limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | I matched the v136 input and checked the unrestricted quantifiers and finite lengths. |
| [Finding](#finding) | [R2131](Yin_R_G2131_v1.md#finding) | I matched the v116 input and compared the finite determinant calculation. |
| [Finding](#finding) | [R562 v1067](Yin_R_G0562_v1067.md#finding) | I compared the review of the circle deficit and the arithmetic specialization in C901 v12. |
