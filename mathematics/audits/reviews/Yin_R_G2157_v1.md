---
author: Yin
---

# Independent review of positional entropy and periodic costs in C933 v140

## Finding

At 2026-12-26T11:10 UTC I found no mathematical gap in the full argument of [C933 v140](../../claims/Yin_C_G0933_v140.md#statement).
The bounds (7) and (9) are finite inequalities for every period, and (1) gives (2)–(3) with the exterior root hypothesis and no primality assumption.
For shrinking strict records at the primes in (4), the order estimate (5) holds at the full cost \(\mu E(x)=O(L)\) without that root hypothesis.
Restoring the hypothesis gives (3) for every nonzero point there and (2) for the points covered by (5).
The two conclusions in (6) allow any sequence of the specified numerators.

I read “under (4) alone” in the setting of prime periods immediately preceding (4), as specified again in line 182.
The numerical growth condition by itself would not justify (5) at composite periods.
In particular, \(r<n\) would not ensure a permutation, and \(0<|Q(1)|<n\) would not ensure coprimality with \(n\).
The torsion argument below also uses the degree of a primitive root of prime order.

Sheng Yin is the human record author.
I reviewed the entire working candidate as a Codex reviewer in a fresh isolated context with no role in proof development or repair.
The checked input comprises lines 1–288, 16,018 bytes, SHA-256 `19B8B0AE727487CDE1DB25D5853628562BB429EFF6BF9EB7D98DEB0FC30FD00A`.
I received the fixed input, questions, original objective, allocation and startup facts.
I formed my initial findings from the candidate and the mathematical statements and arguments of the cited inputs before consulting their selected decisions, source inspection evidence and earlier review findings.
I used no development dialogue, author defense or prior verdict on this candidate.
This is a review of the intermediate proof only, with no Claim decision or Task verdict.

### The entropy bound for arbitrary periods

An irreducible \(P\) with \(\mu>0\) cannot divide any \(X^n-1\).
Thus the real matrix \(P(S)\) is invertible, and multiplication by it identifies \(K_n\) with \(\mathbb Z^n/P(S)\mathbb Z^n\).
The shift spectrum gives \(|K_n|=\prod_\alpha|1-\alpha^n|\le 2^d e^{n\mu}\).
Taking the real part inside each average and summing all cyclic shifts gives \(V_A\le D\).
The inequalities \(2|\sin(\pi t)|^2\ge8\|t\|_{\mathbb T}^2\) and \(2|\sin(\pi t)|^2\le2\pi^2\|t\|_{\mathbb T}^2\) give both cost comparisons used in the proof.

For fixed unit phases put \(C_\omega(y)=\sum_{j<n}\Re(\omega_j e(y_j))\).
Comparison of the law of \(W\) with masses proportional to \(\exp(\mu C_\omega)\) gives
\[
 H(W)+\mu\mathbb E C_\omega(W)
 \le \log\sum_{y\in K_n}\exp(\mu C_\omega(y)).
\]
Summing the logarithm inequality over the positive masses of \(W\) leaves a nonnegative missing reference mass, so this covers every support.

For \(G=\sum_{j<n+d}v_jv_j^{\mathsf T}\), the ellipsoid \(u^{\mathsf T}Gu\le1/256\) projects injectively since \(G\ge I\).
The centers consist of the first \(d\) entries of the periodic extensions and determine their points by the monic recurrence, even for \(n<d\).
If translates meet, the difference of the offsets under \((A^{\mathsf T})^n-I\), with \(A\) multiplication by \(X\) modulo \(P\), is integral.
Observations at \(j,n+j\) on both offsets bound each coordinate by \(4/16<1\).
Invertibility forces identical offsets and centers.
Evaluation at the distinct roots has squared determinant modulus \(|\operatorname{disc}P|\ge1\).
The evaluated rows have norms bounded by \(\sqrt{n+d}\max(1,|\alpha|)^{n+d}\), giving \(\sqrt{\det G}\le(n+d)^{d/2}e^{(n+d)\mu}\).
The cube of side \(1/(8\sqrt d)\) in the radius \(1/16\) ball therefore gives the stated volume lower bound.

For opposite offsets the loss at one site is \(\Re(\omega_j e(y_j))(1-\cos(2\pi v_j^{\mathsf T}u))\), bounded above by \(2\pi^2(v_j^{\mathsf T}u)^2\) for either sign of the central value.
The loss summed over the first \(n\) sites is at most \(\pi^2/128\).
Convexity and integration over the disjoint translates bound the log sum by
\[
 \log Z_{n,\omega}(\mu)+(n+d)\mu+\tfrac d2\log(n+d)
       +d\log(8\sqrt d)+\pi^2\mu/128,
\]
where \(Z_{n,\omega}\) is the corresponding integral with phases.
In its expansion the two exponential powers \(p_j,q_j\ge0\) at each site contribute the phase \(\omega_j^{p_j-q_j}\).
Absolute coefficient mass before integration is \(e^{n\mu}\).
The surviving indices satisfy exactly \(\sum_j(p_j-q_j)v_j=0\), so the triangle inequality gives \(Z_{n,\omega}(\mu)\le Z_n(\mu)\).
This argument allows phases chosen separately at each coordinate.

Zero residues concatenate, making \(\log Z_n(\mu)\) superadditive since the normalization in v90 is the factor \(e^{-n\mu}\).
Blocking at fixed \(P\) gives \(\log Z_n(\mu)\le n p_P(\mu)\) at every length.
Aligning each nonzero marginal mean, with any unit phase for a zero mean, now gives precisely (7).
The unrestricted estimate of v136 gives \(n p_P(\mu)=o(n\mu)\) in this normalization.
The length condition implies \(n\to\infty\), \(d/n\to0\) and \(d\le n\) eventually, so both logarithmic volume terms are \(O(d\log(2n))\).
The remaining ratios are \(d/n\) and \(\pi^2/(128n)\).
Hence \(R_{n,d}=o(n\mu)\) without a convergence rate in the degree.

### Separation, width and number of words

For the last unequal digit at index \(a\), the earlier differences sum in modulus to at most \(\Delta(|\beta|^{aB}-1)/(|\beta|^B-1)<\sigma|\beta|^{aB}\).
This includes \(a=0\) and uses no restriction on the angle.
The difference \(T\) is nonzero at \(\beta\), so irreducibility makes multiplication by \(T\) modulo \(P\) nonsingular.
If the two outputs agree, both generators of the ideal \((P,T)\) kill \(x\).
Thus \([U]\mapsto U(S)x\) maps the additive quotient onto \(H_x\), since all polynomial images occur.
The quotient is the cokernel of that multiplication on the integral power basis.
Its order is \(\prod_\alpha|T(\alpha)|\), bounded by \((2kM)^d e^{((k-1)B+b)\mu}\) from the degree and coefficient sum, even for overlapping supports.
The strict second inequality of (8) excludes equality of outputs.

Injectivity preserves the joint entropy \(kH(F)\) for any law, including zero masses.
Independence gives the product of the shifted marginal moduli, whose defect is bounded by the sum of their defects.
Each shift preserves the full sum, so applying (7) and dividing by \(k\) gives (9) with exactly \(R_{n,d}/k\).
In fact, comparing (8) with \(\log|K_n|\le n\mu+d\log2\) gives \((k-1)B+b<n\), although the summation only uses shift invariance.

For monomials the reverse triangle inequality gives \(\sigma\ge e^\rho-1\ge\rho\), and \(\Delta\le2e^{\rho b}\).
Adding one after the floor gives strict separation even at an integral threshold.
Since \(c\mu\le\rho\le\mu\),
\[
 \mu B\le\mu+\mu b+\frac{\mu}{\rho}\log(1+2/\rho)=O_{c,C}(L).
\]
The length condition gives \(n\mu/\log(2n)\to\infty\), so \(L\le\log n\) eventually and \(B,b=o(n)\) uniformly.
Choose a fixed \(\delta>0\) below half the lower limit in (1).
Then \(k=\lfloor\delta n/B\rfloor\sim\delta n/B\to\infty\), and the left side of the second inequality in (8) is at most \(\delta n\mu+b\mu+d\log(2k)<2\delta n\mu\) eventually.
It follows that \(R_{n,d}/k=o(B\mu)=o(L)\) uniformly in \(A\).
The equiprobable digit has entropy \(\log|A|\ge\eta L\).
For (3) one may take \(C=1,\eta=1/2\), since \(\log\lfloor1/\mu\rfloor=L+o(1)\).
A Salem root supplies \(\rho=\mu\).
If \(\rho/\mu\) tends to zero, this estimate for the spacing no longer guarantees the required error at scale \(L\).

For the prime example of v113, nonzero grid fractions for two distinct primes in \((N,QN]\) are separated by at least \(1/(Q^2N^2)\).
Excluding distances below \(1/(10Q^2N^2)\) therefore costs at most one prime per root.
For a normalized factor \(|1-u^n e(n\theta)|\), \(0<u\le1\), the case \(u^n\le1/2\) gives a lower bound of \(1/2\).
Otherwise its modulus dominates both \(1-u\) and \(2\sqrt2\|n\theta\|_{\mathbb T}\).
On a remaining grid either \(\|n\theta\|_{\mathbb T}\ge n/(10Q^2N^2)\) or the nearest fraction is zero and \(\|n\theta\|_{\mathbb T}=n\|\theta\|_{\mathbb T}\).
In either case the normalized factor is at least \(c_Q/N\) times \(|1-u e(\theta)|\), using \(|1-u e(\theta)|\le\min(2,1-u+2\pi\|\theta\|_{\mathbb T})\).
Those length-one factors multiply to \(e^{-\mu}|P(1)|\ge e^{-\mu}\).
The polynomial unit is invertible on \(K_n\), and each difference loses at most \(|P(1)|\) because its shift is a single cycle.
The total logarithmic loss from \(n\mu\) is at most \(\mu+O_Q(d\log(2N))+b(d\log 2+\mu)=o(n\mu)\) with \(b\) as in v113.
This verifies (1) for the indicated families independently of the numerator.

### The larger energy in the collision argument

Strict records minimize among competitors of degree at most \(d\), including degree \(d\) itself.
Bounded measure and bounded degree allow only finitely many integer polynomials by the coefficient bounds, so \(d\to\infty\).
Voutier gives \(L\le3\log\log(3d)-\log2\) eventually.
Condition (4) says \(d\log(2d)/\mu=o(\log n)\), hence \(d=o(\log n)\), \(1/\mu=O(\log n)\) and \(d\log(2n)=o(n\mu)\).
A nonzero constant would cost at least \(n/|P(1)|^2=n^{1-o(1)}\), impossible since \(L/\mu=n^{o(1)}\).

The number \(k\) in (10) counts blocks, whereas the dimension in the later box argument depends on the number of errors.
For the new \(k,w,N\) one has
\[
 k\sim20d\log(2d)/L,\qquad \log w=L/2+o(1),\qquad
 \log(4N)=\log d+O(\log\log(3d)),\qquad
 N\mu\le k\sqrt{\mu}=o(d\log d).
\]
In particular \(N=n^{o(1)}\).
The \(w^k\) choices are distinct binary words since the blocks are disjoint.
The centered shifted vectors are independent with mean zero, so cross terms vanish and their squared norms have expectations at most \(E(x)\) each.
At least half the words have total squared deviation at most \(2kE(x)\).

Evaluation at a root identifies residues by monic division.
In the grid of C281, distinct sums in a common half-open cell would have a nonzero integral norm of modulus below one, using widths \(1\) at real places and \(1/\sqrt2\) on each complex axis.
Centering at the half sum gives radius \((N/2)\max(1,|\alpha|)^{N-1}\) at an embedding with root \(\alpha\).
The two endpoint cells per axis are covered by the factor \(4N\max(1,|\alpha|)^{N-1}\), counting complex places twice.
Thus the logarithm of the residue count is at most \((1+o(1))d\log d\), while \(\log(w^k/2)=(10+o(1))d\log d\).

The common mean cancels in a good collision.
The squared norm of the difference is at most \((2\sqrt{2kE(x)})^2=8kE(x)\).
Removing a power of \(X\) preserves divisibility since \(P(0)\ne0\), and the shift and sign preserve the norm.
The resulting monic \(f\) has nonzero constant term, degree below \(N\) and coefficients in \(\{0,\pm1\}\).
Reduction modulo one gives \(f(S)x=0\), so every nonzero entry of \(f(S)u\) contributes at least one to its squared norm.
Consequently the number \(s\) of errors satisfies
\[
 s\le8kE(x)=O(d\log(2d)/\mu)=o(\log n).
\]
This is where the factor \(L\) in the energy cancels.
The argument would lose that cancellation if one charged \(N E(x)\) instead.

### The subgroup order and the transfer from v116

Fix \(M>8\) integral before taking limits.
For \(s\ge2\) the \(M^{s-1}+1\) multiples of the \(s-1\) relative positions divided by \(n\) fall in \(M^{s-1}\) half-open boxes.
A difference gives \(1\le r\le M^{s-1}=n^{o(1)}\) and residuals below \(1/M\).
For \(s\le1\) take \(r=1\).
Thus the errors fit in at most \(2n/M+2\) positions after multiplication.
Primality makes \(r\) a unit, so the permutation \(U\) satisfies \(US=S^rU\) and carries the generated group onto the new generated group.
A further translation preserves its order and the energy.
The real equations use \(F=f(X^r)\), while \(Q=P(X^r)\) kills the translated reduction \(y\).

For \(\alpha\) a root of \(P\), choose \(\gamma^r=\alpha\) and set \(K=\mathbb Q(\alpha)\), \(e=[K(\gamma):K]\).
The integral relative norm \(z\) of \(\gamma\) satisfies \(z^r=\alpha^e\).
Counting embeddings gives \([K:\mathbb Q(z)]m(z)=(e/r)\mu\), where \(m(z)\) denotes the total logarithmic measure of its minimal polynomial.
If \(e<r\) the record minimum is violated.
Thus \(Q\) is irreducible of degree \(rd\) and the \(r\) preimages per root give \(m(Q)=\mu\).
These facts and the permutation use no pressure estimate.
In particular the bound in v116 (4), which needs a fixed bound on \(\mu E\) for its fixed positive deficit, is never used for (5).

Since \(\deg F<rN=n^{o(1)}\) and \(J\ge(1-2/M)n-O(1)\), the real recurrence through index \(J-1-\deg F\) reproduces the first \(J\) entries without wraparound.
Starting from the first \(\deg F\) rational lifts gives a rational extension, and forward uniqueness modulo one gives \(y\) on the whole half-line since \(Q\mid F\).
Its minimal monic recurrence \(R\) divides \(F\) by division with remainder and has integral coefficients by integrality of its roots.
It has \(R(0)\ne0\) because \(F(0)\ne0\), and \(1\le h=\deg R\le rN\) since the reduction is nonconstant.
Reducing the integral recurrence on the extension gives \(R(S)y=0\) on every residue class.

Write \(a_i\) for the extension and \(A=(a_{i+j})_{i,j<h}\).
A nonzero rational null vector would produce a combination of shifts with the first \(h\) entries zero, hence identically zero by \(R\), violating minimality.
Thus \(A\) is nonsingular even if \(R\) is reducible.
Monic division by \(R\) and forward determination from \(h\) entries identify the image of \(z\mapsto Az\bmod1\) on \(\mathbb Z^h\) with the generated group of \(y\).
Multiplying \(A\) by a basis matrix of the kernel gives a nonsingular integer matrix, so \(|\det A|\ge1/|H_x|\).

Set \(b_0=\lfloor J/(2h)\rfloor\ge1\) eventually and \(t=b_0h\).
For the matrix \(V_t\) of the first \(t\) remainder rows modulo \(R\), I checked the lower bound \(\det(V_t^{\mathsf T}V_t)\ge e^{2(t-h)m(R)}\) directly.
Indeed \(V_t^{\mathsf T}=[I\ C]\) has integral kernel bases given by the columns of \(\begin{pmatrix}-C\\ I\end{pmatrix}\) and by the coefficient columns of \(X^jR\) for \(0\le j<t-h\).
Their equal Gram determinants are \(\det(I+C^{\mathsf T}C)=\det(I+CC^{\mathsf T})\).
Each successive squared orthogonal residual is the minimum squared coefficient norm of \(RW\) for monic real \(W\) of the corresponding degree.
Reflecting each exterior factor \(X-\beta\) to \(1-\bar\beta X\) preserves the circle modulus and gives leading coefficient of modulus \(e^{m(R)}\) in the product.
Integration of the squared modulus gives the bound including repeated roots, with no smallness requirement on \(m(R)\).

Reduction in both indices gives \(V_t A V_t^{\mathsf T}\) for the Hankel matrix through \(2t-2<J\).
Factoring \(V_t\) into a column isometry and an invertible square matrix, then applying the determinant bound by column lengths and the arithmetic-geometric mean inequality, gives
\[
 tE(x)\ \ge\ \|V_t A V_t^{\mathsf T}\|_F^2
 \ \ge\ h\bigl(|\det A|\det(V_t^{\mathsf T}V_t)\bigr)^{2/h}.
\]
Each index occurs at most \(t\) times.
Taking logs with \(E(x)>0\) and using \(2(t-h)\ge J-4h\) yields (11).
Only an upper estimate for \(\log(b_0 E(x))\) is needed, and \(b_0 E(x)\le n^2\) suffices even if the logarithm is negative.

If \(m(R)=0\), Kronecker's criterion and \(R(0)\ne0\) give only roots of unity.
An order divisible by the prime \(n\) would give a primitive \(n\)-th root in a field of degree at most \(h<n-1\).
Thus the least common multiple \(a\) of the orders is prime to \(n\), and \(R\mid(X^a-1)^h\) covers all multiplicities.
The divisibility and \(R(S)y=0\) imply that \((S^a-I)^h\) kills \(y\) and all its shifts.
Since \(S\) is a power of \(S^a\), \((S-I)^h=0\) on the generated group.
There \(Q(S)=0\) makes \(Q(1)I\) a polynomial multiple of \(S-I\), so \(Q(1)^h\) kills the group.
Multiplication by \(n\) is therefore invertible by coprimality.
The sum of the \(n\) shifts is \(nI\) plus a commuting nilpotent, hence invertible.
Its product with \(S-I\) vanishes, contradicting nonconstancy.

If \(Q\nmid R\), the additive map \([U]\mapsto U(S)y\) from \(\mathbb Z[X]/(Q,R)\) onto the generated group gives the bound from the nonzero determinant of multiplication by \(R\) modulo \(Q\).
Each root difference is at most twice the product of the moduli truncated below at one.
Thus \(\log|H_x|\le h\deg(Q)\log2+h\mu+\deg(Q)m(R)\).
The geometric sum of the lower terms excludes roots of \(f\) outside radius two, so \(m(R)\le m(F)=m(f)\le N\log2\).
The upper bound is \(n^{o(1)}\).
A positive-measure irreducible factor of degree \(j\le h\) gives at least \(\log2\) in degree one and more than \(2/\log^3(3j)\) otherwise.
Then the left side of (11) is at least \(n^{1-o(1)}\), contradicting the upper bound and \(h\log n=n^{o(1)}\).

Hence \(Q\mid R\) and \(m(R)\ge\mu\).
Since \(h\log(2n)=o(n\mu)\), (11) gives a lower limit of at least \(1-2/M\) for \(\log|H_x|/(n\mu)\) for every fixed \(M>8\).
The subgroup order is unchanged for every such choice, so letting \(M\) grow and using the upper bound on \(|K_n|\) proves (5).
Failure of (3) would give a subsequence with \(\mu D(x)\le(1-\epsilon)L\) for some \(\epsilon>0\), hence \(\mu E(x)=O(L)\).
Equation (5) now supplies the order condition in (1), and the exterior root assumption gives the contradiction by (3) under (1).
This does not require the order estimate for points of unrestricted energy.

### Periodizing the Laurent series

For all sufficiently late inputs \(0<|P(0)|\le e^\mu<2\), so the unit hypothesis in v111 holds.
Its geometric expansions themselves require only the separation of the roots from the unit circle.
For each fixed pair \(P,Y\), weighted absolute convergence on both tails gives real coefficients by conjugation and justifies folding and multiplication.
At \(X^{-j}\), multiplication by \(X^a\) gives \(y_{j+a}\), so folding gives \(P(S)u^{(n)}=Y(S)e_0\) with the stated shift.
The shifts of \(e_0\) form an integral basis, so the class of \(P(S)^{-1}e_0\) generates \(K_n\) under polynomial action.
Commuting the operators yields \(H_{x^{(n)}}=Y(S)K_n\).

Clearing negative powers by a monomial preserves the image because \(S\) permutes \(K_n\).
Irreducibility and nondivisibility give a nonzero determinant for multiplication by \(Y_0\) modulo \(P\).
The adjugate applied to the constant basis vector gives \(q\in(P,Y_0)\) up to sign, so \(qK_n\subseteq Y(S)K_n\).
The index of \(qK_n\) equals the size of the kernel of multiplication by \(q\) on the finite group, at most \(q^d\) by the first \(d\) entries.
All normalized factors in the periodic determinant tend to one by hyperbolicity.
Thus \(\log|K_n|=n\mu+o_P(1)\), and \(d\log q\) bounds the loss in log order independently of \(n\) for this pair.

The defect \(1-\cos(2\pi t)\) vanishes at zero and is \(2\pi\)-Lipschitz.
On nearest representatives the perturbations by folded tails and the omitted defects each cost at most \(2\pi\sum_{|i|\ge(n-1)/2}|y_i|\), including an even-period tie.
For the \(i\)-th pair one can therefore take \(n\) so large that \(d\log(2n)/(n\mu)\) and the absolute deviation of the order ratio from one are each below \(1/i\), with cost error at most one.
The latter costs at most \(\mu=o(L)\) after scaling.
Applying (3) on this diagonal proves the first inequality of (6).
Integrating the absolutely convergent product with its conjugate gives \(\sum_j y_j^2=\|Y/P\|_2^2\) for probability Haar measure, yielding the second inequality with \(1/(2\pi^2)\).
No uniform decay radius or bound on \(q\) over \(Y\) is used.

### Input evidence and limits

I checked the selected decisions and the relevant passages, relationships and bindings of the earlier findings listed below.
The pre-assessment byte prefixes of C933 v35, v90, v111, v113, v114, v115, v116, v136 and v138 match the SHA-256 values recorded in the corresponding reviews.
In particular both R2152 and R2153 cover the same 27,200-byte v136 input.
I use the independently reviewed pressure theorem in v136 (1), having checked the normalization, the fixed-input order of limits and its application here.
I did not re-audit the internal proof of that theorem.
The finite comparison of v138 precedes its conditional asymptotic applications, and the argument for (5) here uses no pressure premise.
R0535 records self-review for C281.
The first 27,558 bytes of v66 differ from R2008's digest.
Its decision notes a later attribution, so I use R2008 only for comparison and rely on the direct Gram calculation above.
The earlier findings do not cover the new phase choice, sparse words at the enlarged cost or diagonal periodization, which I checked here.

I found the source evidence sufficient for the actual uses.
I accept Vou96, arXiv:1211.3110v1, §1, pp. 1 and 3–4, Corollary 2, for degree times absolute logarithmic height of a nonzero nontorsion number of degree at least two.
I accept Smy08, arXiv:math/0701397v2, §1, for the measure and height conventions and the irreducible case of Kronecker's criterion on p. 322.
Mil22, Kea Books edition, pp. 83–84, Lemma 5.9 and Theorem 5.10, give the primitive root degree over the rationals.
The EPF26 citation in v115 identifies the simultaneous approximation method, with the strict residual proved by the boxes.
I used the local source inspections without reopening the external originals or independently reviewing their proofs.
This review establishes no construction of small-cost points, unrestricted Mahler gap, sequence of shrinking measures or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v140 Local phase variation](../../claims/Yin_C_G0933_v140.md#statement) | Full candidate, assumptions (1) and (4), natural logarithms, all quantifiers and conclusions (2)–(6). |
| [Finding](#finding) | [C933 v140 Marginal means](../../claims/Yin_C_G0933_v140.md#entropy) | All phases, entropy on arbitrary support, full error in (7) and its limiting size. |
| [Finding](#finding) | [C933 v140 Separated alphabet](../../claims/Yin_C_G0933_v140.md#alphabet) | Both strict inequalities in (8), injectivity, the quotient and the entropy cost (9). |
| [Finding](#finding) | [C933 v140 Positions](../../claims/Yin_C_G0933_v140.md#positions) | Uniform width, spacing, length, rounding and the digit law giving (2)–(3). |
| [Finding](#finding) | [C933 v140 Sparse multiple](../../claims/Yin_C_G0933_v140.md#short) | Energy regime, nonconstant points, word count, exact support cost and (10). |
| [Finding](#finding) | [C933 v140 Order of the same subgroup](../../claims/Yin_C_G0933_v140.md#order) | Permutation, recurrence, (11), torsion, determinant contradiction, (5) and the all-points implication. |
| [Finding](#finding) | [C933 v140 Periodization](../../claims/Yin_C_G0933_v140.md#hyperbolic) | Laurent direction, generator, adjugate, index, tails, diagonal lengths and the two bounds in (6). |
| [Finding](#finding) | [C933 v140 Range](../../claims/Yin_C_G0933_v140.md#scope) | Root and cost hypotheses, limits of the method and absence of an upper construction. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | Minimum through the same degree, irreducibility, units and degree growth. |
| [Finding](#finding) | [C933 v90 Nonnegative expansion](../../claims/Yin_C_G0933_v90.md#elementary) | Character weights, vanishing residues, concatenation and the change of normalization. |
| [Finding](#finding) | [C933 v111 Laurent convention](../../claims/Yin_C_G0933_v111.md#statement) | Unit domain, Haar convention and indexing of the quotient. |
| [Finding](#finding) | [C933 v111 Decay](../../claims/Yin_C_G0933_v111.md#quotients) | Geometric expansions, both tails, reality, multiplication and squared norm. |
| [Finding](#finding) | [C933 v113 Single-point comparison](../../claims/Yin_C_G0933_v113.md#statement) | Periodic group, pressure, costs, finite constant and distinction from the order hypothesis here. |
| [Finding](#finding) | [C933 v113 Signed counts](../../claims/Yin_C_G0933_v113.md#dual) | The earlier independent signed-count method in the opening comparison only. |
| [Finding](#finding) | [C933 v113 Prime families](../../claims/Yin_C_G0933_v113.md#prime) | Length, allowed numerators, exceptional primes and uniformity for the example following (3). |
| [Finding](#finding) | [C933 v113 Disjoint neighborhoods](../../claims/Yin_C_G0933_v113.md#volume) | All periodic centers, additional observations, determinant, cube and opposite offsets. |
| [Finding](#finding) | [C933 v113 Periodic determinant](../../claims/Yin_C_G0933_v113.md#order) | Lattice formula at arbitrary periods, upper bound, good primes and hyperbolic limit. |
| [Finding](#finding) | [C933 v113 Numerator image](../../claims/Yin_C_G0933_v113.md#index) | Inverse column generator, invertible units and successive difference kernels. |
| [Finding](#finding) | [C933 v115 Substitution](../../claims/Yin_C_G0933_v115.md#substitution) | Relative norm, irreducibility and measure identity for all positive multipliers. |
| [Finding](#finding) | [C933 v115 Permutation](../../claims/Yin_C_G0933_v115.md#permutation) | Box proof on singleton errors, interval rounding, shift conjugacy and subgroup preservation. |
| [Finding](#finding) | [C933 v116 Earlier large primes](../../claims/Yin_C_G0933_v116.md#statement) | Same growth regime and original bounded-energy contradiction compared with (5). |
| [Finding](#finding) | [C933 v116 Earlier multiple](../../claims/Yin_C_G0933_v116.md#collision) | Centered word selection, trimming and the change from the original support estimate. |
| [Finding](#finding) | [C933 v116 Transport](../../claims/Yin_C_G0933_v116.md#transport) | Real error interval and modular annihilator, excluding the bounded-cost pressure upper bound. |
| [Finding](#finding) | [C933 v116 Minimal recurrence](../../claims/Yin_C_G0933_v116.md#minimal) | Rational extension, nonsingularity by minimality, kernel index and (5) there with the actual lift norm. |
| [Finding](#finding) | [C933 v116 Retention of the factor](../../claims/Yin_C_G0933_v116.md#factor) | Torsion exclusion, quotient onto the group, two resultant applications and height comparison. |
| [Finding](#finding) | [C933 v66 Gram determinants](../../claims/Yin_C_G0933_v66.md#gram) | Finite lower bound in (12) for arbitrary monic recurrences including repeated roots. |
| [Finding](#finding) | [C933 v114 Kernel index](../../claims/Yin_C_G0933_v114.md#initial) | Integral kernel basis and determinant comparison after nonsingularity is proved by minimality. |
| [Finding](#finding) | [C933 v114 Hankel matrix](../../claims/Yin_C_G0933_v114.md#hankel) | Range, column isometry, multiplicities of entries and determinant estimate. |
| [Finding](#finding) | [C933 v136 Full pressure theorem](../../claims/Yin_C_G0933_v136.md#statement) | Original frequency at critical intensity for arbitrary monic inputs as total measure tends to zero. |
| [Finding](#finding) | [C933 v136 Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Fixed-polynomial order of the length limits and the unrestricted pressure conclusion. |
| [Finding](#finding) | [C933 v138 Law convention](../../claims/Yin_C_G0933_v138.md#statement) | Domain, periodic group and entropy in nats. |
| [Finding](#finding) | [C933 v138 Finite entropy comparison](../../claims/Yin_C_G0933_v138.md#pressure) | Finite Gibbs inequality (2), packing on all centers and constants before the new phases. |
| [Finding](#finding) | [C281 statement](../../claims/Yin_C_G0281_v1.md#statement) | Nonzero algebraic integer and all binary lengths. |
| [Finding](#finding) | [C281 grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Half-open cells, complex multiplicity and absolute constant in the residue count. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the record degree and for a positive-measure irreducible factor of the recurrence. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author edition and exact page references for the two uses of the bound. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, multiplicities and Kronecker for nonzero irreducible factors. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Degree of a primitive root of prime order in the torsion exclusion. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Method attribution for simultaneous approximation in v115 only. |
| [Finding](#finding) | [C933 v35 Selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adopted strict-record definition and argument in (9). |
| [Finding](#finding) | [C933 v66 Selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Scope of (12) and the timing of the attribution relative to R2008. |
| [Finding](#finding) | [C933 v90 Selection](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Elementary part only, independently of the bounded exterior count in the main theorem. |
| [Finding](#finding) | [C933 v111 Selection](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral) | Selected decay and Fourier convention. |
| [Finding](#finding) | [C933 v113 Selection](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected finite comparison, periodic order and prime example. |
| [Finding](#finding) | [C933 v114 Selection](../../claims/Yin_C_G0933_v114.md#decision-real-recurrence-intervals) | Index and Hankel estimates at their actual use in v116. |
| [Finding](#finding) | [C933 v115 Selection](../../claims/Yin_C_G0933_v115.md#decision-number-of-error-intervals) | Substitution and coordinate permutation before the interval contradiction. |
| [Finding](#finding) | [C933 v116 Selection](../../claims/Yin_C_G0933_v116.md#decision-all-points-at-large-primes) | Earlier large-prime conclusion and the precise parts reused for the larger energy. |
| [Finding](#finding) | [C933 v136 Selection](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Unrestricted critical pressure and both selected independent findings. |
| [Finding](#finding) | [C933 v138 Selection](../../claims/Yin_C_G0933_v138.md#decision-conditional-reflection-laws) | Selected finite law comparison. |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Grid argument and selected self-review. |
| [Finding](#finding) | [R0535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the C281 count at its stated constant. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of v35 (9) and the competitors allowed. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Earlier Gram calculation for comparison only because the current byte prefix differs. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent coverage of the elementary expansion and concatenation in v90. |
| [Finding](#finding) | [R2127](Yin_R_G2127_v1.md#finding) | Independent coverage of the v111 kernel coefficients and Haar normalization. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Independent coverage of the v113 packing, order product and numerator bounds. |
| [Finding](#finding) | [R2129](Yin_R_G2129_v1.md#finding) | Independent coverage of the v114 kernel index and Hankel norm comparison. |
| [Finding](#finding) | [R2130](Yin_R_G2130_v1.md#finding) | Independent coverage of v115 substitution and permutation. |
| [Finding](#finding) | [R2131](Yin_R_G2131_v1.md#finding) | Independent coverage of the original v116 estimates, in particular the minimal recurrence and factor retention. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent review of v136 (1), normalization and order of limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Second independent review of v136 (1), all lengths and unrestricted exterior roots. |
| [Finding](#finding) | [R2155](Yin_R_G2155_v1.md#finding) | Independent coverage of v138 (2) before the moving-phase extension. |
