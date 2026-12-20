---
author: Yin
---

# Earlier powers and the normalized logarithmic covolume

## Finding

At 2026-12-20T20:49 UTC I found Theorems 1 and 2, the corollary and the scope statements in [C147 v258](../../claims/Yin_C_G0147_v258.md#statement) mathematically supported under their stated hypotheses.
I found no proof gap or unresolved source premise in this scope.
For the dyadic set in (4) the upper bound by half the normalized logarithmic covolume concerns the quadratic form evaluated with the inverse of the principal matrix.
The comparison with the actual normalized contribution runs in the direction \(J_H\ge Q_H\).

I reviewed for Sheng Yin in a fresh isolated Codex context, with no role in developing or repairing the proof.
I checked the entire 535-line working file before any later decision, with SHA-256 `34E5FDDB9A7E1ADD4D5199CE18F09EB00C995C4E77E1FC8AE71CDEFAF59C8334`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical arguments before consulting prerequisite assessments and review conclusions.
I then compared the source records, selected prerequisite decisions, findings, relationships and bindings with the actual uses below.
I consulted no other review of v258.
This is an independent key-step review and makes no adoption or Task completion decision.

### Normalizations and the integral identity

The all-power degree assumption makes each conjugate list simple and complete, so total logarithmic measure scales by \(n\) from \(m(F)/A>0\).
The distinct measures separate the irreducibles, inversion pairs the roots without fixed points, and the previous dyadic measure is strictly below one.
The circle mean counts all roots and the leading coefficient, with powers of \(X\) removable before using the centered formula.
It gives \(1\le m(F)\le h\) even with content or extra copies of \(F\), and the witness \(F\) gives \(b\le\log\ell(F)\).

Writing \(W=d(x-1)\), the cofactor degrees are the integers from zero through \(\lceil aW\rceil-1\).
For \(s>b\) a single strict witness bounds the support and gives \(0\le\Delta(s)<W\), while the cofactor one gives zero for \(s>\log\ell(F)\).
Each infimum is nonincreasing and hence measurable.
Increasing the prescribed exponent to the full multiplicity of \(F\) preserves feasibility and removes any extra \(F\) from the cofactor.
The strict range in v249 (6) is sufficient since an initial witness can be taken below \(s\).

I checked the rank and volume argument of v254 (3) at fixed \(F,x\).
The upper rank bound removes the common powers with exponents \(\lceil a\rho_S(s)\rceil\).
In the reverse bound the initial witness limits the possible common factors, and separately approximating their infima before passing to a common exponent \(a_0\) gives a primitive cofactor gcd of degree at most \(a_0(\Delta(s)+o(1))\) as the approximation errors vanish.
After removing this gcd, products of \(k\) quotients and the allowed shifts span the asserted space by reduction modulo a maximal-degree member against a coprime combination, with constants handled by shifts alone.
The strict degree and height margins absorb the bounded residual exponent in \(a=ka_0+j'\).
Taking \(a\to\infty\) first gives scaled strict rank \(W-\Delta(s)\) above \(b\), with rank zero at and below \(b\).
On \(s\ge0\) the scaled tails of the minima are bounded by \(W+1\) and supported up to \(\log\ell(F)\).
Integration and the two product bounds in the actual span, with logarithmic error \(O(a\log(2a))\), give \(Wb+\int_b^\infty\Delta(s)\,ds\) for the limit of \(a^{-2}\log\operatorname{covol}\Lambda_a\).

For the equivalent supremum, the integral of the squared modulus of the evaluation determinant is \(\lceil aW\rceil!\) times the squared covolume by permutation expansion and coefficient orthogonality.
The factorial and the comparison of the supremum and integral norms cost \(o(a^2)\) in logarithms.
The empirical mass tends to \(W\), and truncation at \(-K\) adds only \(K\lceil aW\rceil/(2a^2)\) when removing the diagonal of the pair integral.
Weak convergence at fixed \(K\) precedes removal of the truncation.
For the lower bound the radial Poisson averages lose at most \((Wd+W^2)|\log r|/2\) by the reflected-root inequality and the radius \(r^2\) for the pair kernel.
Bounded densities then permit independent sampling with limiting coefficients one and one half.
Thus (2) uses the correct multiplier \(2/d\) and requires no uniform covolume limit over changing towers.

### Summation over odd parts

Primitive gcd cancellation leaves coprime integral rows even with residual contents.
The squaring map is unramified at every root in the lists in characteristic zero.
For an occupied odd part \(r\), choose a maximizing \(i\) and write \(N_r=a s_{r2^i}\).
Only finitely many indices are occupied, so positive forward differences telescope to at least \(N_r\) copies in \(U_r\).
In particular \(s_A\ge1\) ensures a positive degree sum.

For v252 take \(p=2\), starting unit \(\alpha^r\), level \(i\) and prescribed multiplicity \(N_r\).
This use includes \(i=0\) and requires no measure window for \(B_{r2^i}\).
For an initial residue multiplicity \(q\), expansion at its odd-order lift gives depth at least \(1/q\) because lower coefficients are divisible by two in the unramified coefficient ring.
After \(i\) squarings the depth bound multiplied by \(q\) is \(\min_{0\le k\le i}(2^k+q(i-k))\ge i+1\).
Counting ordered pairs within each fiber gives \(E\ge i+1\).
A decomposition group lift of Frobenius preserves the depth multisets above corresponding residues even at ramified primes, so the forward root product gives the bound by \(W(z)\) in v252 (6).
Here \(W(z)\) denotes the local weight of v258, distinct from the mass \(W\) above.

Each pair of children has depths summing to the parent depth by evaluation of the quadratic at the common lift.
Truncation at each matching depth gives a sum of child weights at least the parent weight.
If \(n(u)\) is the multiplicity in \(G\), the multiplicity at a child \(u\) in \(V\) is \((n(u^2)-n(u))_+\).
Summing the signed lower bounds past the last occupied level leaves at least \(N_r dE\) in v252 (9).
A common preimage at depths \(k,k'\) would equate the exponents \(r2^{i_r+k'}\) and \(r'2^{i_{r'}+k}\), forcing the same odd part and then the same depth.
The selected roots with their multiplicities form complete conjugacy classes independently of their weights, so the monic integral divisor leaves an integral quotient.
Every retained forward copy therefore contributes at least \(N_r dE\) to the valuation against the same \(V\).
The product of the pairwise coprime \(U_r\) divides \(U\) integrally, which permits summation in the first argument with no repeated charge to a resultant factor.

For the upper bound in C345 v366 the exterior-root factor gives a zero-free analytic \(k\)-th root \(w\) on a neighborhood of the closed disk.
Truncated multiplication scales the Sylvester determinant by \(w(0)^{-\deg U-\deg V}\), and Parseval and Hadamard bound its new modulus by one.
The mean logarithmic error is at most \(\log 2/(2k)\) and vanishes at fixed rows.
Cancellation subtracts the nonnegative mean logarithm of the integral gcd, with integrable boundary singularities.
Thus the cost is at most \(3adD\log\ell(G)\), whereas the lower bound is \(d\log 2\sum_r(i_r+1)N_r^2\).
Division proves (1), and the term at \(A\) followed by the strict-budget infimum gives \(xb\ge(j+1)\log 2/3\).

### Individual rows and the quadratic comparison

For \(N=\deg G\) and \(k=aw_S\) the Taylor coefficient uses the linear term in each copy of \(S\), with no factorial.
The remaining cofactor norm over \(S\) is a nonzero integer.
After division by \(ad\) the derivative term is \(w_S\log|\operatorname{disc}S|/d\), the modulus term is \((N-k)m(S)/(ad)\le xm(S)\), and only the height and binomial terms carry the factor \(p_S\) on the upper side.
This includes \(S=X\), degree one and \(k=0\).
The binomial bound followed by maximization at \(w=xe^{-L'}\) gives the error \(p_S xe^{-L'}\).
Replacing other multiplicities by their separate infima can only increase the rearranged left side.
Taking a sequence for the remaining coordinate works for either sign of its coefficient and proves (6).

In (7) the increase of the diagonal is valid by nonnegativity.
For \(0<v<\min_I u_n\), each coordinate of the infimum vector must be positive, and scaling by this vector on both sides gives positive row sums.
The row-sum decomposition into squares and the negative-minimum test give positive definiteness and inverse nonnegativity, preserved on every principal block after scaling back.
For any real \(f\), coercivity and uniqueness give continuity of the constrained optimizer.
On its positive support the optimizing equations are equalities, and dropping the other columns from the comparison with \(q\ge0\) can only increase the left side.
The principal inverse gives \(q\ge w(v)\), including the trivial empty support case.
Comparison at the two optimizers gives derivative \(-2\lambda\sum_n w_n(v)\), from the right at zero, and the maximum vanishes once \(\lambda v\ge\max_n f_n\).
This proves (8) even with negative entries of \(f\).
Taking \(f=u_I\) and \(\lambda=1\) gives the lower bound \(Q_I\) on the normalized integral for \(I\), while extension by zero gives \(0<Q_H\le Q_I\) for nonempty \(H\).

### Higher powers and split preimages

For \(n=r2^i<A\) with \(r\mid R\), \(AR/n\) is integral and \(k_n>CA\).
Taking \(C\)-th powers separates the roots of different \(H_n\) and excludes all \(B_m\) with \(m\le A\).
Each \(H_n\) is monic and squarefree with unit roots.
The full-rank order inclusion multiplies the absolute discriminant by the square of a positive integer index.
The simultaneous powering quotient of resultants is a nonzero integer by the product of integral divided differences over complete conjugate lists.
The multipliers \((AR/n)^2\), \((AR/n)(AR/m)\) on \((m,n)\), and \(CA/n\) on \((A,n)\) give all three directions in (9).

For a root \(\beta\) of an irreducible factor \(T\mid H_n\), separability gives exactly \(p_T=d_T/d\) extensions of each embedding of \(\mathbb Q(\beta^C)\) to \(\mathbb Q(\beta)\).
In the unweighted sum of the component rows the coefficient of \(\rho_T\) involves each other factor of \(H_n\) once.
Indeed the product of \(|H_n'(\beta)|\) over the roots of \(T\) is both
\[
 |\operatorname{disc}T|\prod_{S\in\mathcal S_n\setminus\{T\}}|\operatorname{Res}(T,S)|
 \quad\text{and}\quad C^{d_T}|\operatorname{disc}B_{k_n}|^{p_T},
\]
since the absolute norm of \(\beta\) is one.
With the signed diagonal retained, the term \(-p_T\log C\) cancels the shift from \(L\) to \(L'=L+\log C\).
For a factor of \(H_m\) in a different group, evaluation of \(H_n\) over its roots yields exactly \(-p_T c_{k_m,k_n}\) as coefficient.
These checks prove (10) and (11) column by column without requiring equal multiplicities or common minimizing witnesses.

The powered list from \(F\) occurs once, the \(C\) preimages over each root together retain its logarithmic contribution, and \(\sum_{T\mid H_n}p_T=C\) over irreducible factors.
Thus the three costs in (12) are \(xm(B_{k_n})\), \(C(b+v)\) and \(xe^{-L}\).
The replacements in (9) can only increase the left side on nonnegative \(z\) and can only decrease the resultant term on the right.
Subtracting the earlier cost gives precisely \(e_n+Cv\) in (13).
The two disjoint families contribute additively to \(\Delta/d\), and the second use of (8) divides the new maximum by \(C\).
On the ray through \(y_H\) the optimal parameter is \((Q_H-e^{\mathsf T}y_H)_+/Q_H\), giving (3) also when the added term vanishes.

### Constants, limits and scope

For each \(v>0\) a single strict witness bounds the restricted infima from above and satisfies both the degree bound and (1).
The lower vector \(M_H^{-1}(u_H-v\mathbf1)\) tends to \(y_H\), so finite sums and maxima of its positive parts give (14) without passing to a limiting witness.
Within each odd part the selected geometric sum is at most \(\sqrt{b/x}/12\).
Cauchy–Schwarz and \(\sum_{r\mid R}r^{-2}\le2\) give \(b\sqrt{6/\log 2}/12\).
Since \(\log 2>2/3\) by the strict tangent integral, multiplying by \(xm(F)<2x\) gives at most \(t\) for \(x\ge2\).
For \(1<x<2\), (4) and the bound on \(xb\) give \(A/n\le b\sqrt{3/\log 2}/24\).
Now \(xm(F)<4\) and \(\sum y_n\le x-1\) suffice for (15).

Consequently \(0\le e^{\mathsf T}y_H/C\le(2-1/C)t\).
The positive-part estimate gives \(P_*=\mathcal V-Q_I\ge Q_H/C-2(1-1/C)t\).
Adding \(1-1/C\) times \(P_*\ge2t\) gives \((2C-1)P_*\ge Q_H\), including \(C=1\), and the empty case follows directly.
Thus \(Q_H/\mathcal V\le1-1/(2C)\) and \(Q_H/\mathcal V\le(2C-1)(1-Q_I/\mathcal V)\).
The latter forces vanishing in the stated limit for fixed \(R\).

When \(x,b\asymp\sqrt j\), the two bounds on \(b/x\) and \(i+1\ge j/2\) in the proposed range place the cutoff within \(O(1)\) of \(\tfrac12\log_2 j\).
On the dyadic levels v252 (7) gives \(u_{2^i}\ge(i+1)\log 2-b-2x>0\) eventually, uniformly for \(L>0\).
Other odd parts still require eligibility.
The principal solution \(M_H^{-1}u_H\) is recomputed on \(H\), so the conclusion does not identify \(Q_H\) with \(\sum_{n\in H}u_n(M_I^{-1}u_I)_n\).
The comparison \(J_H\ge Q_H\) cannot transfer the upper bound on \(Q_H\) to \(J_H\).

At each degree bound the coefficient bounds at \(M\le2\) ensure attainment among all integer competitors, including constants.
Under failure of the gap, a strict decrease below \(\log 2\) forces unit content and leading coefficient of modulus one.
Removing a zero root would contradict strict decrease, so the constant coefficient also has modulus one by the root product.
Additivity excludes any proper factorization, giving the minimal polynomial of an algebraic unit after sign normalization.
Smyth's strict threshold gives reciprocity eventually.
A degree drop to \(L_0=\mathbb Q(\alpha^n)\) would give a lower-degree unit \(\gamma=\mathrm N_{\mathbb Q(\alpha)/L_0}\alpha\) with \(m(\gamma)=m(\alpha)/[L_0:\mathbb Q(\gamma)]>0\) because the embeddings over each embedding of \(L_0\) have equal moduli on \(\alpha\).
This contradicts strict minimality even at equality.
The first dyadic depth then tends to infinity, but the comparison \(x,b\asymp\sqrt j\) is additional.
The argument leaves full-matrix saturation and both alternatives for unrestricted positive total logarithmic measure open.

### Source coverage and limits

I found the recorded sources adequate for the uses below.
The mathematical prefixes of C147 v249, v252, v254 and C933 v35 through lines 495, 521, 432 and 438 respectively match the digests in R2069, R2072, R2076 and R1890 with LF endings and a single terminal newline.
I checked the uses of C231 directly and retained R515's self-review classification.
The attribution question in R2076 is addressed in the v254 decision by the For19 locator for Andréief's formula, with the finite expansion supplying the equality independently.
I used the retained source inspections at their recorded depths without freshly auditing the original publications or their foundational references.
The strategy reference is provenance only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure and distinction between key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active scope for the assigned review only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives against which the conditional scope was checked. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v258.md#origin) | Mathematical comparison with earlier work and scope of the question. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v258.md#statement) | Complete tower, measures, multiplicities, unrestricted degree in (1) and the strict-budget consequence. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v258.md#volume) | Strict infima, lattice and energy normalization (2), admissible sets, principal matrices and (3). |
| [Finding](#finding) | [Corollary](../../claims/Yin_C_G0147_v258.md#band) | Cutoff (4), inequality (5), both ratio claims, comparison constants and dyadic eligibility. |
| [Finding](#finding) | [Odd parts](../../claims/Yin_C_G0147_v258.md#proof) | Cancellation, maximum per odd part, both telescoping estimates, integral divisors and the Sylvester bound. |
| [Finding](#finding) | [Individual rows](../../claims/Yin_C_G0147_v258.md#rows) | Varying degrees, Taylor coefficient, signed diagonal, binomial error and separate limits in (6). |
| [Finding](#finding) | [Principal comparison](../../claims/Yin_C_G0147_v258.md#matrix) | Scaling, restrictions, optimizer comparison, derivative, integral (7)–(8) and monotonicity of the quadratic value. |
| [Finding](#finding) | [Higher powers](../../claims/Yin_C_G0147_v258.md#powers) | Integrality, simplicity, disjointness and the three multipliers in (9). |
| [Finding](#finding) | [Split preimages](../../claims/Yin_C_G0147_v258.md#components) | Embedding counts, each column in (10)–(11), summed costs and directions in (12)–(13). |
| [Finding](#finding) | [Additional degree](../../claims/Yin_C_G0147_v258.md#integral) | Disjoint support, parameter C, constrained maximum and the positive part in (3). |
| [Finding](#finding) | [Height estimates](../../claims/Yin_C_G0147_v258.md#estimates) | Transfer to the principal solution in (14), both ranges of x in (15), elimination of t, empty set and ratios. |
| [Finding](#finding) | [Depth](../../claims/Yin_C_G0147_v258.md#depth) | Both cutoff estimates, uniform positivity on the dyadic range and retained restrictions for other indices. |
| [Finding](#finding) | [Interpretation](../../claims/Yin_C_G0147_v258.md#scope) | Strict records, depth limit, extra growth assumption and distinction between the principal quadratic form, full quadratic form and actual degree integral. |
| [Finding](#finding) | [C147 v249 setup](../../claims/Yin_C_G0147_v249.md#statement) | Same strict budget, cofactor convention and irreducible family. |
| [Finding](#finding) | [C147 v249 least multiplicities](../../claims/Yin_C_G0147_v249.md#least) | Separate infima in (6) only above an initial witness height. |
| [Finding](#finding) | [C147 v249 Taylor estimate](../../claims/Yin_C_G0147_v249.md#tower) | Product before the dyadic simplification in (15), with the varying-degree calculation checked in v258. |
| [Finding](#finding) | [C147 v252 hypotheses](../../claims/Yin_C_G0147_v252.md#statement) | Theorem 1 at two for each odd starting power, prescribed exponent, weight and lower bound in (2). |
| [Finding](#finding) | [C147 v252 local estimates](../../claims/Yin_C_G0147_v252.md#proof) | Initial depth, residue transport and (6)–(7) including level zero and ramification. |
| [Finding](#finding) | [C147 v252 preimages](../../claims/Yin_C_G0147_v252.md#branches) | All branches in (8)–(9), integrality and the contribution per retained forward copy. |
| [Finding](#finding) | [C147 v254 setup](../../claims/Yin_C_G0147_v254.md#statement) | Same coefficient lattice, strict multiplicities and rank. |
| [Finding](#finding) | [C147 v254 identity](../../claims/Yin_C_G0147_v254.md#energy) | Empty prescribed support in the supremum and fixed-parameter limits in (3). |
| [Finding](#finding) | [C147 v254 dyadic comparison](../../claims/Yin_C_G0147_v254.md#tower) | Earlier dyadic lower bound in (6) as comparison only. |
| [Finding](#finding) | [C147 v254 dimension](../../claims/Yin_C_G0147_v254.md#proof) | Separate witnesses, common gcd, product span, shifts and lower rank limit. |
| [Finding](#finding) | [C147 v254 lattice](../../claims/Yin_C_G0147_v254.md#lattice) | Minima product estimates and integration of the strict rank. |
| [Finding](#finding) | [C147 v254 determinant](../../claims/Yin_C_G0147_v254.md#vandermonde) | Empty-support case of (8), Gram identity, truncations, Poisson averaging and sampling. |
| [Finding](#finding) | [C147 v254 matrix](../../claims/Yin_C_G0147_v254.md#matrix) | Earlier scaled matrix and integration argument, with general parameters rechecked in v258. |
| [Finding](#finding) | [C147 v254 attribution](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Selected evidence and recorded resolution of the Gram integral attribution. |
| [Finding](#finding) | [C231 statement](../../claims/Yin_C_G0231_v1.md#statement) | Full powered lists, index, divisibility and degree-lowering norm only. |
| [Finding](#finding) | [C231 argument](../../claims/Yin_C_G0231_v1.md#argument) | Only the order, common powering and norm calculations specified in the next three rows. |
| [Finding](#finding) | [C231 order inclusion](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Formula (3) for two orders of full rank in the same field. |
| [Finding](#finding) | [C231 mixed resultants](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Formula (7) for simultaneous powering of distinct exponents. |
| [Finding](#finding) | [C231 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding product (17)–(18) used in the record argument. |
| [Finding](#finding) | [C345 v366 inequality](../../claims/Yin_C_G0345_v366.md#statement) | Only (1) for coprime complex rows with positive degree sum, allowing a constant row. |
| [Finding](#finding) | [C345 v366 factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity and zero-free analytic normalization. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Column norms, degree coefficient and vanishing logarithmic error. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Attainment in (9), unrestricted competitors, strict drops, reciprocity and all-power preservation. |
| [Finding](#finding) | [C147 v245 division](../../claims/Yin_C_G0147_v245.md#proof) | Primitive division and integral resultant factors in the cancellation and rank arguments. |
| [Finding](#finding) | [C147 v246 span](../../claims/Yin_C_G0147_v246.md#spanning) | Product span (8) by reduction modulo a maximal-degree member. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Square Vandermonde identity and its elementary proof only. |
| [Finding](#finding) | [C147 v229 compactness](../../claims/Yin_C_G0147_v229.md#dual) | Weak subsequences for bounded mass on a compact circle. |
| [Finding](#finding) | [C147 v229 smoothing](../../claims/Yin_C_G0147_v229.md#source) | Rootwise radial loss for the one-variable logarithm. |
| [Finding](#finding) | [C147 v226 Poisson integral](../../claims/Yin_C_G0147_v226.md#proof) | Reproduction of reflected logarithms with the boundary limit. |
| [Finding](#finding) | [C147 v225 boundary](../../claims/Yin_C_G0147_v225.md#energy) | Radial convergence in the integral norm in (14). |
| [Finding](#finding) | [C147 v225 reflection](../../claims/Yin_C_G0147_v225.md#smoothing) | Reflected root identity (17) and convolution at an interior radius. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total root product with natural logarithms and probability arclength, excluding the height convention. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) and boundary integrability after removing zero roots, with the electronic display qualification. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 polynomial discriminant convention in degrees at least two, with the linear case by empty product. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 root product with leading coefficients and multiplicities, used locally by the same algebraic identity. |
| [Finding](#finding) | [Bui15 U001](../literature/Bui15/Yin_U001.md#bui15-u001) | Page 246 unramified coefficient ring with odd-order representatives at two. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Tag 09ED for a finite Galois extension with finite residue fields, without an unramified hypothesis. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar Fejér–Riesz attribution on survey page 2, with the strictly positive case proved in C345. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3 at statement depth for the symmetric coefficient ball in its real span. |
| [Finding](#finding) | [ABR01 disk formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Continuous harmonic data and kernel mass only, with the singular limit checked locally. |
| [Finding](#finding) | [For19 edition](../literature/For19/readme.md#edition) | Preprint page 2, (1.7), attribution for the squared determinant integral only. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published page 169 strict multiplicative threshold for a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Retained inspection of pages 169–175 and the unused coefficient lemma endpoint qualification. |
| [Finding](#finding) | [R2069](Yin_R_G2069_v1.md#finding) | Independent v249 coverage of (6) and the original Taylor calculation through (15). |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent v252 coverage of the local depths, inverse tree and cancellation in Theorem 1. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent v254 coverage of (3), its energy representation and the dyadic matrix comparison, with the attribution limit above. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231, inspected for the index, mixed-power and norm formulas only. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent C345 v366 coverage of the analytic inequality (1) only as used here. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent C933 v35 coverage of the strict-record reduction and norm argument. |
