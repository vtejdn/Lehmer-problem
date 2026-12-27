---
author: Yin
---

# Independent review of permutation kernels for two recurrence blocks in C933 v190

## Finding

At 2026-12-27T13:36 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0933_v190.md#statement) or the complete argument of the working candidate `mathematics/claims/Yin_C_G0933_v190.md` at SHA-256 `5F68B9AD66E056C6062DAE550D342420D5C09B2B6A355EE5A1904EEB32D4C556`.
This includes the simultaneous estimate for all primes, the two sufficient conditions, the divisibilities and both families of tests.
The proposed upper estimate (5) and its exponent variant remain open.
This finding concerns the intermediate Claim only and makes no Task determination.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I read the entire specified candidate and the relevant mathematical bodies of its cited Claims with assessment histories withheld.
I formed my initial findings before consulting the selected input decisions, earlier review findings and local source inspections.
I received the scope and points to scrutinize without proposer discussion or defenses.

### Recurrence, transpose and invariant factors

In the ascending basis the first \(d\) vectors \(C^je_0\) are the coordinate vectors, and reduction gives the same order \(d\) recurrence as for \(z_j\).
Pairing with the initial column therefore gives \(z_j\) at each nonnegative time, with unique backward continuation since \(p_0=1\).
The one-step map is \(C^\top\), the second block is \(Ax=(C^d)^\top x\), and row \(i\) of \(\Pi x\) uses \(\pi^{-1}(i)\).
Thus left multiplication by \(\Pi^\top\) takes the matching equations to \(M_\Pi x=0\).
The \(d\) independent shifts have zero remainder and span \(W^\perp\).
Their lower square block is unit upper triangular, so the columns are \(\begin{pmatrix}-C^d\\I_d\end{pmatrix}\) times that block.
This gives the same Gram determinant \(D\) as for \(R\).

The least attainable positive pivot divides its row and column by division with remainder.
After clearing them, adding a row containing a nonmultiple to the pivot row would again produce a smaller positive remainder.
This gives the divisibility chain by induction, with the zero block last, and invertibility of the operations in both directions preserves the gcd of minors of each size.
A zero diagonal entry leaves a free circle, and each positive entry \(s_j\) gives a cyclic kernel of order \(s_j\).
In the nonsingular case the last entry gives the exponent, including value one.
The map \(a\mapsto a/p\bmod 1\) identifies the modular kernel with torus \(p\)-torsion even in the singular case.

### Exterior powers and the determinant estimate

For a transposition the rank-one projection in its reflection formula can occur in only one wedge slot in a nonzero correction term.
The projections span the symmetric maps on \(e^\perp\) by the off-diagonal entries and zero row sums.
Their sum is \(dI/2\) there, so the transposition sum distinguishes all exterior degrees by the scalars \(\binom d2-dr\).
Within a degree the induced coordinate projections separate the basis wedges and symmetric exchanges connect them by single replacements.
Hence the commutant is scalar, including degrees zero and \(d-1\).
Averaging a matrix unit between the two orthogonal representations gives zero across distinct degrees and the trace divided by the dimension times the identity within a degree.
Taking its indicated entry yields all three deltas in (7).

For \(J_\Pi=\begin{pmatrix}I_d\\-\Pi\end{pmatrix}\) I get \((RJ_\Pi)^\top=I_d-\Pi^\top A=-M_\Pi\).
The column Gram matrix \(2I_d\) gives (8).
Changing the column basis to \(e,f_1,\ldots,f_{d-1}\) contributes a fixed sign and sends the first vector to \(\sqrt2\,u_-\).
Selecting second-copy positions \(J\) leaves first-copy positions \(J^c\), so each second-copy minor with rows \(I\) occurs once with a sign independent of the permutation.
These wedges exhaust the coordinates containing \(u_-\) and omitting \(u_+\).
Equation (7) gives weight \(2/\binom{d-1}{r}\) on their squared coefficients.
The squared norm of the first contraction is \(\|P_Wu_-\|^2\).
The second contraction has squared norm equal to the two-vector Gram determinant of \(P_Wu_-\) and \(P_Wu_+\), by expanding the minors.
Subtracting the latter leaves the nonnegative squared inner product in (9), proving the lower bound (2).

The removed multiple of \(P\) preserves the values of \(F\) at every root.
The product of these values is the nonzero integer \(\det F(C)\) since \(\Delta_d>0\).
Evaluation in length \(2d\) costs \(\sqrt{2d}\max(1,|\beta_i|)^{2d-1}\) per root in coefficient norm.
After taking the geometric mean and dividing by \(\sqrt{2d}\), the first projected norm is at least \(e^{-2\mu}/(2d)\).
Testing the second against the padded \(P\) gives \(|P(1)|/(\sqrt{2d}\|P\|_2)\), with \(\|P\|_2\le2^de^\mu\).
These factors in (2) give \(2^{-3d-1}d^{-3}e^{-6\mu}D\), eventually at least \(e^{-3d}D\) uniformly for bounded \(\mu\).
Below the cutoff in (11) the second moment costs at most \(e^{-4d}D\), so (8) leaves probability at least \(2^{-d}(e^{-3d}-e^{-4d})\ge e^{-4d}\).

The Vandermonde product gives \(|\det V_d|^2=|\det P'(C)|\ge1\) by simplicity and integrality.
Since \(V_{2d}=V_dR\), orthogonalizing its complex rows gives \(D\le(2d)^d e^{(4d-2)\mu}\).
Combining with (8) proves (12) uniformly in \(\Pi\).

### Deletion over any field and simultaneous control

Each coordinate orbit contributes at most one to the expectation in (3).
For \(p\le d\), the same count on simultaneous lists of \(h\) vectors gives \(Q^{r_p}\) choices at fixed permutation, where \(Q=p^h\) is the largest such power at most \(d\).
Since \(Q^2\ge p^{h+1}>d\), the orbit count at most \(4^d\) gives the asserted \(4^de^{-8d}\) tail.

On any principal part \(S\), independence of the coordinate forms on each kernel gives surjectivity onto the coordinates of \(K\).
Preimages of the individual basis vectors express each selected column using only unselected columns and each selected row using only unselected rows.
Deleting the rows preserves rank and leaves the column expressions valid, proving (13).
Maximality by inclusion suffices for (14).
A coordinate outside the right span must belong to the left span since otherwise it could be adjoined on both sides.
Right kernel vectors zero on \(K\) consequently vanish throughout \(S_0\), and left kernel vectors zero on \(K\) vanish throughout \(S_1\).
Their restrictions inject into the respective principal kernels on \(S_1\) and \(S_0\), each with dimension at least \(f(S)-|K|\).
The argument includes empty parts and \(K=\varnothing\).

Dividing \(F_{\ell+1}\ge2F_\ell-2h_\ell\) by \(2^{\ell+1}\) and telescoping gives (15).
The final term is at most \(d/(\log d)^2\) and the weights \(2^{-\ell}(6+\ell)\) sum to 14.
Thus a nullity above \(16d/\log d\) forces (16) at some level.

For the count I fixed the labeled partition and subsets before revealing any images.
Row \(i\) of \(\Pi^\top B-I_d\) is row \(\pi(i)\) of \(B-\Pi\).
Ordering the latter rows by known labels leaves precisely the rectangles \(\pi(K_j)\times K_j\) unknown in the respective parts.
The specified ranks are invariant under these reorderings.
If a completion has the rank of \(D_0\), projection to the upper rows is injective on its column space since the projected first columns already have that rank.
Solving \(D_0Y=U_1\) is possible by equality of the projected ranks, and subtraction forces \(Z=V_1Y\) for any solution.
This works for singular and empty \(D_0\), including rank zero.
Distinct bijections give distinct rectangles even in characteristic two.
The conditional sample space has \(\prod_j t_j!\) equally likely elements and at most one succeeds.

There are at most \((2b)^d\) descriptions at a level, including any chosen using the permutation itself.
Convexity with zero parts allowed gives a log factorial cost at least \(h(\log(h/b)-1)\).
For \(b\le2(\log d)^2\) and (16) this is at least \(0.99(6+\ell)d\) eventually with an absolute threshold.
The first exponent per \(d\) is \(\log2-5.94<-5.2\), and each step subtracts \(0.99-\log2>0\).
The geometric sum proves (17) for every fixed matrix over every field.

For \(N_\Pi>0\) a violation implies \(p^{r_p}\mid N_\Pi\).
Consequently (12) bounds \(\log p\) by \((\log d)/(16d)\) times the uniform upper bound for \(\log N_\Pi\).
All possible offending primes lie in one deterministic list of size \(\exp(O((\log d)^2))\) for bounded \(\mu\).
I used (17) unconditionally for \(A\bmod p\) at each prime in that list.
The union costs \(\exp(-5d+o(d))\) among all permutations.
The event in (11) already excludes zero determinants and its threshold has the extra factor \(e^{d\mu}\ge1\) over (1).
Subtracting the union from its probability at least \(e^{-4d}\) leaves at least \(e^{-5d}\) eventually.

### Orders, exponents and the sufficient conditions

For any set of primes the largest primary orders multiply to the exponent of the corresponding summand.
Each prime contributes at most \(r_p v_p(E_\Pi)\log p\) to its log order, proving (18).
A prime dividing the first nonunit invariant factor divides all subsequent factors, so the same bound on ranks bounds their number.
I obtain \(\log N_\Pi\le16T_\Pi\) and \(\log N_\Pi\le(16d/\log d)\log E_\Pi\).
Failure of both alternatives in (4) would give \(\log N_\Pi<9dG/20\), impossible since \(G/2-2>9G/20\) for \(G>40\).
For \(q\ge1\) the product of \(\gcd(q,s_j)\) is at most \(q^{16d/\log d}\).
Summing up to \(d^{aG}\) and dividing by \(N_\Pi\) costs at most \(a\log d/d+16a-1/2+2/G\) in the logarithm divided by \(dG\).
This is uniformly negative eventually for each fixed \(0<a<1/32\) when both parameters diverge.

At every bounded degree the coefficient bounds at measure at most \(\log2\) give a finite set containing the constant two.
Failure of the unrestricted gap forces infinitely many strict drops of the attained positive minima to zero, with degrees tending to infinity.
At each strict drop below \(\log2\) a minimizer has leading coefficient of absolute value one, no removable zero root and constant coefficient of absolute value one.
A proper factorization would yield a lower-degree positive competitor by additivity.
Smyth's strict multiplicative threshold applies eventually to the monic irreducible minimizer, giving reciprocity with constant term one.
Positive measure excludes torsion by irreducibility, so inverse pairs give even degree and \(\Delta_d>0\).
For \(L=\mathbb Q(\alpha^j)\) the extensions of any embedding of \(L\) to \(K=\mathbb Q(\alpha)\) have common modulus on \(\alpha\).
Thus the unit \(\gamma=\mathrm N_{K/L}\alpha\) has minimal polynomial of measure \(\mu/[L:\mathbb Q(\gamma)]\) by summing positive logarithms over those extensions.
A proper \(L\) would yield a lower-degree competitor even at equality of measures.

These facts match C933 v181 with even \(k\sim(2/\mu)^{1/3}\) and \(G=\gamma_{2d}(P)\) computed from exactly \(d\) shifts.
In its (7) the next normalized log minimum is at most the average \(G\) by nesting, so division by \(1+(512+o(1))\log k\) gives \(G\ge(1/512-o(1))k\).
On the same \(\mathcal L(P)\), both \(T_\Pi/(dk)\) and \(\log E_\Pi/(k\log d)\) are at least \((G/32-1/8)/k\ge1/16384-o(1)\).
On any infinite subsequence where either proposed estimate holds, its threshold is eventually smaller than this lower bound after normalization.
The exceptional fraction would be at least \(e^{-5d}\), contradicting the strict inequality in (5).
This establishes each sufficiency implication with the subsequence allowed to depend on the shrinking sequence.

### Transpositions and the gcd

For right multiplication by \(\tau=I_d-uu^\top\), left multiplication by \(\Pi^\top\) gives \(M+uu^\top\).
Multilinearity kills all terms with two replaced columns after factoring out \(M\), giving the plus sign in (19).
If \(UMV=\operatorname{diag}(s_j)\), the inverse has \(V\) on the left and \(U\) on the right of the inverse diagonal.
The final coordinate in zero-based indexing therefore gives \(v=Ve_{d-1}\), \(w=U^\top e_{d-1}\) and \(T=EM^{-1}\equiv vw^\top\pmod{E/b}\).
Both vectors are primitive and satisfy the stated right and left congruences modulo \(E\).
Factoring \(N/E\) from all determinants and subtracting \(E\) in the gcd gives (21) even for a zero neighbor.
If \(E=b\), then \(h\mid E=b\) suffices, including \(E=b=1\).
Equal local valuations also give \(v_p(h)\le v_p(b)\) immediately.

For \(\alpha=v_p(E)>\delta=v_p(b)\), a common coordinate residue at positive depth is a unit by primitivity.
The right congruence thus forces \(A\mathbf1\equiv\mathbf1\bmod p^a\), whose first entry gives \(p^a\mid P(1)\).
The left one gives \((C^d-I_d)\mathbf1\equiv0\bmod p^c\) because \(\Pi\mathbf1=\mathbf1\).
The adjugate then gives \(p^c\mid\Delta_d\).
When \(a+c\ge\alpha-\delta\) the bound \(v_p(h)\le\alpha\) suffices.
Otherwise both next residue partitions are nonconstant.
If every pair separated by the first agreed in the second, comparing two members of one first class with an index outside it would force the second partition to be constant.
A pair separated by both gives valuation exactly \(a+c\) in the quadratic form since the error is divisible by \(p^{\alpha-\delta}\).
This proves (6) at every prime, including two.
The two root product bounds and \(b\mid N/E\) give the final numerical bound, leaving \(N/E\) uncontrolled.

### Examples and their limits

For \(d\equiv8\bmod12\), the negative sign in C345 v682 gives exactly the cofactor \(X+1\) and the Salem root in \((2,9/4)\) tending to two.
The unique exterior conjugate precludes any power collision by transitivity.
Multiplication by \(X+1\) verifies the alternating coefficients, and evaluation at the \(d\)-th roots gives \(-1\) for the quotient except at \(-1\), where the derivative gives \(3d-1\).
Thus \(\Delta_d=3d-1\), \(|P_d(1)|=1\) and \(\|P_d\|_2^2=9d-7\).

The retained \(L_0\) and consecutive sums recover every recurrence equation by subtraction on the torus.
For the adjacent swaps I get \(2t_i=0\), \(c_{i+1}=-c_i\) and \(L_0=\sum_i t_i+c_0\) since \(m=d/2\) is even.
Every list of \(m\) freely chosen two-torsion values splits off by the identity action on two-torsion pairs.
Each pair map has kernel given by \(a_i=2b_i,\ 3b_i=0\), giving \(m\) cyclic factors of order six and \(E=b=6\).
The invertible shift acts bijectively on any finite stable subgroup, so the first two equations at all times impose coprime periods \(d-1,d+1\).
A constant solution vanishes since \(P_d(1)=-1\).
For the negative second block the even sums vanish identically, leaving at most \(m\) real equations and hence nullity at least \(m\).

Both squared projections are bounded below by a constant times \(d^{-2}\) here.
Monic prediction ratios are at least \(e^{2\mu}\) by the logarithmic mean, giving \(D>4^d\).
Thus \(e^{d/2}\) is negligible against \(d^{-4}2^{-d}D\), and (8) leaves probability at least \((c/2)d^{-4}2^{-2d}\) above the determinant cutoff \(e^{d/4}\).
Removing the simultaneous rank exceptions still leaves a proportion at least \(e^{-2d}\) eventually, with \(T_\Pi\ge d/64\) and \(\log E_\Pi\ge(\log d)/64\).
Separately, period \(d+1\) modulo two forces the \(r\) indicated zero rows when \(\pi(i-1)=i\).
Modulo three the quotient is \(X^d+1\), so the two odd cycles exclude a nontrivial kernel and ensure nonsingularity over the rationals.
Fixing the cycle start at zero gives \((d-r-2)!\) distinct choices, including the empty ordering.
The fraction at least \(d^{-r-2}\) for \(r=\lfloor d/\log d\rfloor\) exceeds \(e^{-5d}\) eventually and rules out the stated smaller rank scale.

In the last family \(2tQ\le d<4tQ\) gives \(2d<N\), and \(r\le tQ+t(t-1)/2\) leaves a nonnegative even degree to fill.
The interval of orders lies strictly between \(4\cdot2^{a+13}\) and \(6\cdot2^{a+13}\).
It avoids powers of two and three times powers of two.
The distinct padding orders contribute the binary digits since \(\varphi(3\cdot2^b)=2^b\) for \(b\ge1\).
No chosen order divides \(d\) and \(P_8\) has no torsion root, giving squarefreeness, \(\Delta_d>0\) and unchanged positive measure.

C917 v81 (2) applies with fixed \(L=8\), \(Q=1024Lt\) and \(r\le N\).
The primitive nodes have constant-one product \(B\), and the degree in the prediction minimum is the multiplier degree.
For each admissible \(U\) at degree \(d\), the multiplier \((P/B)U\) has constant term one and degree at most \(2d-r\le N\).
Orthogonalizing from the highest shift gives the product of the \(d\) minima indexed from zero through \(d-1\).
Each dominates \(\mathcal E_d(P)\ge\mathcal E_N(B)\).
The harmonic lower bound divided by \(2^{21}L^2\), together with \(d\) comparable to \(t^2\) and (12), gives \(G\) of order \(\log d\).
Equations (1) and (18) therefore give the asserted joint lower bounds on a proportion at least \(e^{-5d}\).
The measures of both example families stay bounded away from zero, leaving the proposed upper estimates on shrinking records undecided.

### Input evidence and attribution

I checked the selected decisions and their cited findings at the interfaces bound below.
For C933 v35, v178 and v181 the mathematical prefixes through their final newline reproduce the candidate hashes in R1890, R2303 and R2306 respectively.
I used the reviewed estimate (7) of v181 at its stated scope and checked its final division and its specialization here.
The record argument uses only the descent in v35, independently of its code estimates.
For the Salem inputs I checked the negative sign, root classification and power argument against C345 v682 and C147 v135.
For C917 v80 and v81 the decisions record attribution edits after review.
I compared the actual prediction and primitive arc arguments with R1613 and R1614.
In particular the primitive layer has \(dp-aq=1\) in the notation of v81, and the sum of squared counts is at least \(t^2H_t/8\).
The factor \(1/(128(N+r))\) then yields v81 (2) since \(N+r\le2048L^2t^2\).
I used earlier coverage only for the indicated input results and did not repeat the full reviews of their other arguments.

The local source inspections support the total natural logarithm with circle zeros allowed, the monic absolute resultant and the integral primitive cyclotomic products.
I also checked the indicated source evidence for reciprocity, the classification of the remaining circle factors and the centered polynomial mean used in the arc bound.
I did not inspect the original editions anew or perform formal verification.

The candidate lacks precise source attributions for several classical steps.
For (12), R1613 identifies the Vandermonde product in Krattenthaler, arXiv math/9902004v3, §2.1, (2.1), page 5, and Hadamard's inequality in Lin and Sinnamon, arXiv 2007.13155v1, §1, (1), page 1.
Here the exponents start at zero and the complex row Gram matrix is positive definite because the square minor is invertible.
For integer Smith normal form including determinantal divisors, the instance of Schur orthogonality in (7) and the rank-one determinant lemma in (19), precise source locators remain to be checked by the main agent under the local review restriction.
I checked the local proofs of those steps and found no unresolved mathematical reliance on a missing citation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v190.md#origin) | I checked the comparison between consecutive blocks and the role of the earlier volume estimate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v190.md#statement) | I checked the hypotheses, (1) through (6), the exponent variant, both families and all probability quantifiers. |
| [Finding](#finding) | [Two blocks](../../claims/Yin_C_G0933_v190.md#blocks) | I checked the recurrence, transpose conventions, complementary shifts, Smith reduction and torsion. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_G0933_v190.md#orthogonality) | I checked the transposition sum, scalar commutants and the matrix unit average in (7). |
| [Finding](#finding) | [Determinant average](../../claims/Yin_C_G0933_v190.md#average) | I checked the graph matrix, signs, multiplicities and both contractions in (8) and (9). |
| [Finding](#finding) | [Projection costs](../../claims/Yin_C_G0933_v190.md#volume) | I checked the integer product, both norm estimates, the event in (11) and the uniform bound (12). |
| [Finding](#finding) | [Finite fields](../../claims/Yin_C_G0933_v190.md#finite) | I checked the orbit count for vectors and tuples and the tail for primes at most \(d\). |
| [Finding](#finding) | [Principal deletions](../../claims/Yin_C_G0933_v190.md#deletion) | I checked simultaneous row and column deletion, both restricted kernels and the iteration in (13) through (16). |
| [Finding](#finding) | [Counting completions](../../claims/Yin_C_G0933_v190.md#tail) | I checked the conditional sample space, rank completion over every field and the union over adaptive partitions. |
| [Finding](#finding) | [All primes](../../claims/Yin_C_G0933_v190.md#primes) | I checked the deterministic prime cutoff for nonsingular cases and the subtraction yielding (1). |
| [Finding](#finding) | [Orders and exponents](../../claims/Yin_C_G0933_v190.md#orders) | I checked (18), both prime ranges, the alternative for \(G>40\) and uniform decay of the small-order fraction. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v190.md#records) | I checked the hypotheses at twice the degree and both contradictions on the permitted subsequences. |
| [Finding](#finding) | [Neighboring gcd](../../claims/Yin_C_G0933_v190.md#swaps) | I checked (19) through (22), zero neighbors, equal factors, both depths, the common pair and the numerical corollary. |
| [Finding](#finding) | [Salem inputs](../../claims/Yin_C_G0933_v190.md#salem) | I checked the sign and cofactor, degree under powers, coefficient expansion and resultant. |
| [Finding](#finding) | [Adjacent swaps](../../claims/Yin_C_G0933_v190.md#adjacent) | I checked the torus splitting, stable subgroup, equal largest factors and real eigenspace. |
| [Finding](#finding) | [Two permutation counts](../../claims/Yin_C_G0933_v190.md#population) | I checked (23), the determinant cutoff, the modular rows, odd cycles and both proportions separately. |
| [Finding](#finding) | [Cyclotomic factors](../../claims/Yin_C_G0933_v190.md#torsion) | I checked padding, squarefreeness, resultant, prediction comparison and simultaneous lower bounds. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v190.md#limits) | I checked the invariant factor count and the remaining scope of both upper estimates. |
| [Finding](#finding) | [C933 v178 conventions](../../claims/Yin_C_G0933_v178.md#statement) | I checked the dimensions and normalization of the remainder Gram determinant. |
| [Finding](#finding) | [C933 v178 inputs](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the degree argument, monic shift identity and lower bound for each prediction ratio. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment among all competitors, reciprocity and the norm descent for every positive power. |
| [Finding](#finding) | [C933 v181 hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | I matched the even parameter, total measure, full degrees and the precise length in (7). |
| [Finding](#finding) | [C933 v181 ratios](../../claims/Yin_C_G0933_v181.md#shifts) | I checked that the next normalized log minimum is bounded by the average at twice the degree. |
| [Finding](#finding) | [C933 v181 lower bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked the coefficient 512 and the consequence used for the normalized determinant. |
| [Finding](#finding) | [C147 v135 family](../../claims/Yin_C_G0147_v135.md#family) | I checked the degree, unique exterior conjugate and preservation under powers. |
| [Finding](#finding) | [C345 v682 signs](../../claims/Yin_C_G0345_v682.md#statement) | I checked the negative sign, cofactor for even degree, root interval and limit. |
| [Finding](#finding) | [C345 v682 roots](../../claims/Yin_C_G0345_v682.md#roots) | I checked the circle count and torsion classification for the Salem input. |
| [Finding](#finding) | [C917 v81 grids](../../claims/Yin_C_G0917_v81.md#grids) | I checked the primitive normalization, distinct orders and total degree convention. |
| [Finding](#finding) | [C917 v81 block](../../claims/Yin_C_G0917_v81.md#block) | I checked (1) and (2) for the primitive nodes with fixed \(L=8\). |
| [Finding](#finding) | [C917 v81 arcs](../../claims/Yin_C_G0917_v81.md#arcs) | I checked primitivity and disjointness for the first layer at the actual total degree. |
| [Finding](#finding) | [C917 v81 harmonic sum](../../claims/Yin_C_G0917_v81.md#totient) | I checked the floor estimate and the factor in (2). |
| [Finding](#finding) | [C917 v80 prediction](../../claims/Yin_C_G0917_v80.md#energy) | I checked Haar probability, the constant term constraint and the complex multiplier degree. |
| [Finding](#finding) | [C917 v80 comparison](../../claims/Yin_C_G0917_v80.md#comparison) | I checked the disjoint arc inequality (1) used for the primitive block. |
| [Finding](#finding) | [C917 v80 lower bound](../../claims/Yin_C_G0917_v80.md#lower) | I checked the polynomial mean, translated norm cost and integrated loss for (1). |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | I checked the square minor formula and its recorded attribution for (12). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic root formula and unit circle zeros in preprint v1, pages 1–2. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic evaluation product and invariance of the absolute resultant under exchange in v1, Section 2. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive root definition and monic integrality in the 2017 notes, pages 3 and 6, Theorem 7. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on printed pages 169–175 and the endpoint qualification. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the eventual irreducible minimizers. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the unit reduction and applicability limits in C933 v35. |
| [Finding](#finding) | [MV226 U001](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | I checked the classification for monic integral factors with nonzero constant term and all roots on the circle in C345 v682. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered mean and boundary zero convention in Part I, §1.2, (1.2) used by C917 v80. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of (9) in C933 v35 and the degree calculation for the norm. |
| [Finding](#finding) | [R2303 v1](Yin_R_G2303_v1.md#finding) | I checked the earlier coverage of monic Gram ratios and degree growth in C933 v178. |
| [Finding](#finding) | [R2306 v1](Yin_R_G2306_v1.md#finding) | I checked the earlier coverage of (7) in C933 v181, including its coefficient and the bound on \(G\). |
| [Finding](#finding) | [R1388 v1](Yin_R_G1388_v1.md#finding) | I checked the earlier verification of the congruence and preservation of degree in C147 v135. |
| [Finding](#finding) | [R562 v819](Yin_R_G0562_v819.md#finding) | I checked the earlier verification of the negative sign, cofactor and Salem root in C345 v682. |
| [Finding](#finding) | [R1614 v1](Yin_R_G1614_v1.md#finding) | I checked the earlier coverage of primitive nodes, the harmonic bound and the total degree in C917 v81. |
| [Finding](#finding) | [R1613 v1](Yin_R_G1613_v1.md#finding) | I checked the earlier coverage of the prediction minimum, the arc estimate and the two classical determinant attributions. |
