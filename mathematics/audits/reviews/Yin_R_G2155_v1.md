---
author: Yin
---

# Entropy and reflection on periodic solution groups in C933 v138

## Finding

At 2026-12-26T10:30 UTC I found the full [C933 v138 candidate](../../claims/Yin_C_G0933_v138.md#statement) supported at its stated scope.
I found no mathematical gap in (1)–(16), the extensions to mixtures, symmetries and tuples, or the arithmetic comparisons.
In particular, the exceptional term in (16) is \(qH(V\mid U,D=1)/\lambda\) for \(q>0\), with the auxiliary labels mixed before taking the entropy.
Neither (14) nor (16) requires a pressure estimate.
The applications that invoke small pressure retain that hypothesis outside the range supplied by v90.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context with no role in developing or repairing the proof.
I received the fixed input, original objective, review questions and startup and allocation facts.
I verified SHA-256 `91EE7CDA8CA843C6CD8F9BFC61402A919A236C2CA09FD14AE7342276860D25C5` over the entire 28,658-byte working file, lines 1–485, before any assessment append.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs before checking selected decisions, earlier findings, their bindings and the source inspection evidence.
I used no development dialogue, author defense, profile, draft, strategy, coordination list or later synthesis.
This is an isolated independent mathematical review of an intermediate result.
It makes no Claim decision or Task determination.

### Finite variational comparison

A torsion root would force the irreducible polynomial to divide some \(X^k-1\), contradicting \(\mu>0\).
The map \([x]\mapsto [P(S)x]\) from \(K\) to \(\mathbb Z^n/P(S)\mathbb Z^n\) has inverse \([a]\mapsto [P(S)^{-1}a]\).
The shift spectrum therefore gives the product in (1), with each factor at most \(2\max(1,|\beta|)^n\).
The same estimate at length one gives \(c\le 2^d e^\mu\).

At fixed \(P,t\), the nonnegative Fourier coefficients of \(e^{t(\cos(2\pi s)-1)}\) sum to one.
Integration selects zero residues in \(\mathbb Z[X]/(P)\).
Concatenating two such words multiplies the second residue by a power of \(X\) and adds it to the first, so \(e^{-Nt}Z_N(t)\) is supermultiplicative.
The logarithms are finite and bounded above by zero after this normalization.
Division into blocks and a bounded remainder gives the supremum for the limit of \(N^{-1}\log Z_N(t)\).
This yields the finite inequality at the original \(P\) before allowing the input to vary.

For the Gibbs probabilities \(r_x\), the sum of \(p_x-r_x\) over \(p_x>0\) is the missing \(r\)-mass and is nonnegative.
Thus relative entropy gives the first inequality of (2) even for a proper support.
The next inequality needs separation for every pair in \(K\).
In v113 write \(A\) for multiplication by \(X\), \(N=n+d\), \(G=\sum_{j<N}v_jv_j^{\mathsf T}\), and take \(u^{\mathsf T}Gu\le1/256\).
The first \(d\) observations give \(G\ge I\) and identify each periodic center by monic recurrence, also for \(n<d\).
An overlap makes \(((A^{\mathsf T})^n-I)(u-u')\) integral.
Observations \(j,n+j\) on both offsets bound each coordinate by \(4/16<1\), so real invertibility forces identical offsets and centers.
There is no subgroup restriction in this step.

With \(D=(\beta^i)_{\beta,0\le i<d}\), the evaluated observation rows are \((\beta^j)_{j<N}\).
Their Gram determinant is \(|\det D|^2\det G\le N^d e^{2N\mu}\), while \(|\det D|^2=|\operatorname{disc}P|\ge1\) by separability and integrality.
The cube of side \(1/(8\sqrt d)\) in the radius \(1/16\) ball gives the volume in v138.
Opposite offsets multiply each central cosine by \(\cos(2\pi v_j^{\mathsf T}u)\) on averaging, so even with signed central cosines the loss through \(n-1\) is at most \(2\pi^2 u^{\mathsf T}Gu\le\pi^2/128\).
Convexity and disjoint integration over all the centers give
\[
 \log\sum_{x\in K}e^{\mu C(x)}-\log Z_n(\mu)
 \le (n+d)\mu+\tfrac d2\log(n+d)+d\log(8\sqrt d)+\pi^2\mu/128.
\]
Subtracting \(\lambda\) leaves exactly \(B_{n,d}\).
For shrinking \(\mu\) with \(d\log(2n)=o(\lambda)\), one has \(n\to\infty\), \(d/n=o(1)\) and both logarithmic terms are \(O(d\log(2n))\).
Hence \(B_{n,d}/\lambda=o(1)\).
For a finite tuple \(A\), the map \(X=f(A)\) loses \(H(A\mid X)\) by the chain rule.
Comparison with the uniform law on the output support gives \(H(X)\le\log|\operatorname{supp}X|\), with equality exactly for uniform output masses.

### Zero coordinates and cosets

For odd prime \(n\), in characteristic \(n\) the matrix \(S-I\) is nilpotent and \(\det P(S)=P(1)^n\) in the field.
Thus \(n\nmid c\) excludes that characteristic from point orders, while \(n\mid c\) supplies a constant of order \(n\).
For a point of order \(a>1\) and any prime \(p\mid a\), the positive multipliers yielding a point killed by \(p\) are the multiples of \(a/p\).
The first gives a nonzero point of order \(p\) and preserves every previous zero.
This includes higher powers of \(p\) in \(a\).

In the splitting field in characteristic \(p\ne n\), the \(n\) distinct roots give a basis of shift eigenvectors, also for \(p=2\).
Only roots of the reduced monic polynomial contribute.
Even repeated factors give at most \(d\) distinct frequencies, and a single frequency never vanishes.
For \(k\ge2\) the \(M^{k-1}+1\) vectors in \(M^{k-1}\) half-open boxes give \(1\le r\le M^{k-1}\le M^d\le n-1\).
The signed differences \(t_i\) have \(|t_i|<n/M\) and are distinct modulo \(n\) because \(r\) is invertible.
After removing the nonvanishing factor \(\zeta^{(ra_1+t_*)j}\), the remaining polynomial is nonzero and has degree \(<2n/M\).
Both \(j\mapsto rj\) and the enumeration of \(\zeta^j\) preserve the count of distinct test positions.
This proves (3) by the field root bound, with the cap \(n\) covering \(M\le2\).

A character average on \(B\) survives exactly when its restriction is trivial.
For the first moment this tests the coordinate, and for the second it tests a difference of coordinates, giving both phases in (4).
Any nonzero member bounds \(|I_B|\).
For nonconstant \(w\in B\) and each nonzero lag \(h\), \((S^h-I)w\) belongs to \(K\) and is nonzero since \(h\) generates the index group.
Every surviving pair at lag \(h\) gives a zero of this difference, even if the difference lies outside \(B\).
Taking absolute values bounds the second moment by
\[
 \frac{n+(n-1)n\epsilon}{n^2}=\rho.
\]
A nonzero constant subgroup kills the mean and preserves \(|F(z)|^2\), while the zero subgroup gives a point mass.

Both tuple constructions push uniform measure to uniform measure on the actual image coset by equal fiber sizes.
The tests on generators survive dependencies, repetitions, order-one terms and an empty tuple.
For general weights each output mass is the sum over its fiber, and a nonzero coefficient vector can have zero or constant image.
The two Cauchy–Schwarz bounds in (6) use \(f-1\) and \(f\) respectively with \(\|F\|_2\le\sqrt\rho\).
The mean term for the first is at most \(\epsilon\), and \(|F|\le1\) supplies the cap.
Linearity followed by the triangle inequality allows overlapping components.

### Reflection and doubling

In v127 the integral symmetric matrix \(A=S^{-g}P(S)=Q(T)\) commutes with \(S,J\).
The point \(x_*=A^{-1}e_0\bmod1\) is \(J\)-fixed and its shifts generate \(K\) because the shifts of \(e_0\) generate the integer lattice.
The coordinate sum on \(K\) is killed by \(P(1)\) and takes the value \(1/P(1)\bmod1\) at \(x_*\), so its image has order \(c\).
Its kernel contains \(\partial K\) and has the same size, since \(S^2\) traverses the cycle and \(\ker\partial=C_0\) on \(K\).
Hence \([x]\mapsto\partial x\) identifies \(K/C_0\) with \(W\).
The restriction of the quotient projection to \(W\) has kernel \(C_0[n]\), trivial under \(n\nmid c\).

The zero coordinate and oddness give \(L\subseteq W\) and \(TL\subseteq L\).
For \(v,Sv\in L\), reflection gives \(Sv=S^{-1}v\), forcing \(v\) constant and then zero.
The sum \(L+SL\) is shift invariant by \(S^2=TS-I\) and contains \(\partial x_*\in L\), whose shifts generate \(W\).
This verifies the direct sum in (7).
On \(L\), \(\partial\) is injective and changes odd to even, so \(|E|=|L|\), both groups avoid nonzero constants, and (1) gives (8).

For \(v\in L\), \(\partial v=2Sv-Tv\) lies in \(L\) exactly when \(2Sv\in L\cap SL\), equivalently \(2v=0\).
Thus \(E\cap L=\partial(L[2])\), and the addition kernel consists of \((u,-u)\) for \(u\) in this intersection.
Since \(|E||L|=|W|\), both the kernel size and \([W:E+L]\) equal \(|L[2]|\).
The first \(d\) coordinates give \(|K[2]|\le2^d\), and a nonconstant member would have \(n\) distinct shifts.
This proves the stated splitting for \(n>2^d\) without dividing by two.
If \(2L\ne0\), doubling uniform measure on either group gives uniform measure on a subgroup containing a nonconstant point.
Equation (5) therefore proves (9) even with a nontrivial doubling kernel.
For \(2L=0\), \(F(2y)=1\) and \(\ell\le d\log2\).

### Conditional entropy and the paired cosine

The \(w_{uti}\) are joint masses.
At fixed \(u,i\), the label weights are \(w_{uti}/p_i(u)\) whenever \(p_i(u)>0\).
On \(D=1\) the weights of \(u\) are \(p_1(u)/q\) for \(q>0\).
Integrating the kernels against the prescribed measures gives the same finite output masses for general labels.
The entropy calculation uses only finite variables, with (12) stated for finite labels.
Concavity of \(h\) gives the bound on \(H(D\mid U)\) with the actual ratios \(p_1(u)/p(u)\).

Expanding \(H(U,D,V)\) first in this order gives \(H(U)+H(D\mid U)+\mathcal H_0+\mathcal H_1\).
Expanding instead through the deterministic sum \(X_0\) gives \(H(X_0)+H(U\mid X_0)+H(D\mid U,V)\), since \(U,X_0\) recover \(V\).
Every occupied fiber has at most \(|L[2]|\) possible first components.
Also \(X\) recovers \((Z,X_0)\) by the direct sum with constants.
This gives (11) with both losses, \(\mathcal H_0\le(1-q)\ell\) and \(H(Z\mid X_0)\le\log c\), zero for fixed \(Z\).
For \(q>0\) and finite labels, conditioning further on the label subtracts exactly \(qI(V;T_0\mid U,D=1)\) from \(\mathcal H_1\).
The support bound uses \(k_u\) after mixing, so determinism given \(u\) on the event costs zero while determinism in each cell need not.
Zero mass cells drop out, \(q=0\) gives \(\mathcal H_1=0\), and \(q=1\) gives \(\eta_0=\mathcal H_0=0\).

For a check with actual collisions, take \(n=3\) and \(P=X^2-3X+1\), irreducible of positive measure with \(c=1\).
On \((0,t,-t)\) one has \(T=-I\), so \(L\) is parametrized by \(4t=0\), and \(\partial(0,t,-t)=(2t,-t,-t)\).
Thus \(2L\ne0\) and each represented sum has two decompositions.
Take independent uniform \(U,V\), choose the flag given \(U\) with any probability \(s(U)\) independently of \(V\) given \(U\), and let the label reveal \(V\) only on \(D=1\).
Then \(H(D\mid U,V)=H(D\mid U)\), \(\mathcal H_1=q\ell\) despite point masses in the exceptional cells, and \(H(U\mid X_0)=\log2\) by equal fibers.
The actual \(H(X_0)=2\ell-\log2\) agrees with (11) for every \(s\).

On \(D=0\), \(u\) and the label fix the translation \(u+z(t)\).
The translated density has unchanged norms, and each nonzero subgroup of \(A_V\) contains a nonconstant point.
Equation (6) costs \(\eta_0\) with the unnormalized weights, at most \((1-q)\epsilon\) for uniform cells.

On \(D=1\), place the constant in the even component \(a\), leaving the odd component \(b\).
Averaging the two positions \(j,-j\) gives the product of cosines, also at the fixed point because \(b_0=0\).
Bounding this product by half the sum of squares and expanding the squares gives \(1/2+(\Re F(2a)+\Re F(2b))/4\) after averaging.
Adding a constant multiplies the doubled average by a phase, so the absolute values in the proof of (13) work for either ordering and for a dependent \(Z\).
The restricted density \(g_{Y,1}\) has mass \(q\).
Thus its integral against \(|F(2y)|\) is bounded by \(q\) and, when \(2L\ne0\), by \(\sqrt\rho\,\|g_{Y,1}\|_2\) from (9).
This proves (13) without assuming conditional uniformity.

In (14) the entropy term contributes \((2-q)/2\) at leading order, which cancels the subtraction of one together with the cosine term \(q/2\).
The remaining size contribution is
\[
 (1-q/2)(d\log2-\log c)+\log c
   =(1-q/2)d\log2+(q/2)\log c
\]
before division by \(\lambda\).
When \(2L=0\), \(H(X)\le H(U,V,Z)\le2d\log2+\log c\) suffices since the cosine is at most one.
When \(L=0\) only the constant remains and the nonzero subgroup branch has zero mass.

### Limits, changes of law and arithmetic comparisons

Under (15), \(n>2^d e^\mu\) eventually, \(M\to\infty\), \(\epsilon,\rho\to0\) and \(d+\log c+\log n=o(\lambda)\).
For uniform overall marginals \(0\le g_{Y,1}\le1\), hence \(\|g_{Y,1}\|_2^2\le q\).
With uniform cells and \(2L\ne0\), the error beyond \(\mathcal H_1/\lambda\) in (14) is at most
\[
 \frac{\log2+d\log2+\log c}{\lambda}
       +(1-q)\epsilon+\tfrac12\sqrt{q\rho}.
\]
It tends to zero uniformly, and the separate entropy bound covers any subsequence killed by two.
For a bijection with \(q=1\), only \(U,Z\) are needed to determine \(X\) and (13) gives the stated \(1/2+\sqrt{\rho}/2\) when \(2L\ne0\).
For changed densities, weighted Cauchy–Schwarz gives
\(\eta_0^2\le(1-q)\rho\sum_{u,t}w_{ut0}\|f_{ut}\|_2^2\).
The other two terms in the density condition control the restricted marginals.
Consequently (16) holds with the specified hypotheses even for varying flags.

A fixed gain forces \(\mathcal H_1\ge(\delta-o(1))\lambda\).
Using \(\mathcal H_1\le q\ell\) and \(\ell/\lambda\le1/2+o(1)\) gives \(q\ge2\delta-o(1)\) without a lower bound on \(\ell\).
Independent uniform summands give a uniform output on \(E+L\) at \(Z=0\).
When this is \(W\ne0\), shifts make every coordinate character nontrivial, giving zero mean cosine even with maximal exceptional entropy at \(q=1\).
Reversing the orientation requires the corresponding conditional laws.
The entropy difference follows by expanding the same joint entropy on \(D=1\) in both orders.

Reciprocity preserves \(K\) under \(J\), and signed shifts and reflections preserve the real average.
Even dependent choices add at most \(\log(4n)\) to the entropy by adjoining the choice.
An independent uniform shift gives stationarity, with every block determined by one period and hence zero entropy rate at fixed \(n\).
The finite label cost \(H(R)\) follows by the same joint entropy bound.
For tuples, subadditivity leaves the sum of the individual numerators, yielding the weights \(\lambda_i/\Lambda\).
Using successive conditional entropies instead gives the history-dependent version by averaging the costs on the same histories.
This requires the stated hypotheses on those conditional laws and retains all weighted errors for varying tuple length.

For the comparison in v127, equality of two distinct coordinate characters on a \(T\)-stable subgroup of \(L\) forces \((S^i-S^j)(I+S^{-i-j})b=0\) for each member.
The second factor applied to \(b\) is then constant, so \(S^{2(i+j)}b=b\).
Only opposite indices can coincide for a nonzero subgroup, and then \(2b\) is constant and zero at the origin.
The unnormalized second moment is \(n\) for \(2B\ne0\) and at most \(1+4(n-1)/2=2n-1\) for \(2B=0\), even at primes dividing \(c\).
The example has \(P(1)=-3\) and \(n=3\), outside (3).
The individual reflection comparison retains the finite factor \(2n/(n-1)\) and requires asymptotically full logarithmic order and \(\lambda/d\to\infty\) for the simultaneous order and energy conclusion.
The pressure exclusion uses the stronger length bound and \(n-C(x)\le2\pi^2 E_2(x)\).

The minimum in v35 includes same-degree competitors.
Coefficient finiteness ensures attainment, and at strict decreases below \(\log2\) a minimizer has full degree, unit leading and constant coefficients up to sign, and no proper factor of positive measure.
Smyth's strict threshold applies eventually to the monic irreducible minimizers, and inverse pairing gives even degree.
In the prime range of v116, \(d,\mu^{-1}=o(\log n)\), so \(d\log(2n)/(n\mu)=o((\log n)^3/n)\) and (15) holds eventually.
Then \(c=n^{o(1)}\) and a nonzero constant costs at least \(\mu n/c^2\to\infty\).
The all-point divergence in v116 allows an empty minimum and assumes small pressure on shrinking records.
It is used only for comparison.
For a shrinking Salem input, v90 at \(m_0=1\), \(a=\mu\) gives \(\Psi(P,\mu)/\mu\to1\), hence \(p_P(\mu)=\mu-\Psi(P,\mu)=o(\mu)\).
Neutral roots still count in \(d\).
A fixed positive excess on a subsequence satisfying the error condition of (2) would contradict small pressure there.
Equation (16) eliminates that excess for the stated laws with \(\mathcal H_1=o(\lambda)\), leaving other laws and the unrestricted gap open.

### Evidence and source limits

I checked the selected decisions of the eight cited C933 versions against their uses.
For v35, v90, v113, v116 and v127, I compared the relevant findings, relationships and bindings and verified that the respective pre-assessment byte prefixes match the SHA-256 values recorded in R1890, R2039, R2128, R2131 and R2143.
I used this coverage for the unchanged inputs at the scopes below, including the bounded exterior-root theorem and the individual-point comparisons.
I checked the packing, quotient and sampling interfaces directly.
The entropy convention in v69, scalar comparison in v119 and box argument in v115 need none of the further hypotheses of their larger results.

I found the source evidence adequate for these uses.
Smy08 supplies the total logarithmic normalization, and the Smy71 inspection supplies the strict multiplicative threshold used through v35.
EPF26 identifies the simultaneous approximation method on PDF page 8.
The strict residual here follows from the local half-open boxes without using the slide's proof.
I checked the cited local source records and did not re-audit the original publications or the full proofs of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v138 statement](../../claims/Yin_C_G0933_v138.md#statement) | All hypotheses, opening consequence for fixed constants, normalizations and distinction between finite and limiting assertions. |
| [Finding](#finding) | [Variational bound](../../claims/Yin_C_G0933_v138.md#pressure) | Product (1), supremum, Gibbs comparison, packing over all of the group, exact error in (2), collisions and conditional pressure consequence. |
| [Finding](#finding) | [Zero count](../../claims/Yin_C_G0933_v138.md#zeros) | Exclusion of characteristic equal to the period, reduction at every other prime, frequencies, signed exponents and all cases of (3). |
| [Finding](#finding) | [Subgroups and tuples](../../claims/Yin_C_G0933_v138.md#cosets) | Both identities (4), lag count (5), exceptional images, equal fibers and changed densities in (6). |
| [Finding](#finding) | [Reflection groups](../../claims/Yin_C_G0933_v138.md#reflection) | Decompositions (7)–(8), intersection at two, index, shift orbits and the doubled moment (9). |
| [Finding](#finding) | [Branch laws](../../claims/Yin_C_G0933_v138.md#branches) | Joint weights and kernels (10), both entropy losses in (11), label information (12), examples and endpoints. |
| [Finding](#finding) | [Paired estimate](../../claims/Yin_C_G0933_v138.md#bound) | Cell translations, reflection in either order, restricted marginals, constants in (13)–(14) and groups killed by two. |
| [Finding](#finding) | [Limiting laws](../../claims/Yin_C_G0933_v138.md#limit) | Uniform errors in (15)–(16), density condition, necessary gain, reversal, signed shifts, finite mixtures and conditional tuple bounds. |
| [Finding](#finding) | [Arithmetic comparisons](../../claims/Yin_C_G0933_v138.md#scope) | Stable subgroup comparison, excluded prime, individual and all-point regimes, record reduction, Salem specialization and conditional obstruction. |
| [Finding](#finding) | [C933 v113 finite test](../../claims/Yin_C_G0933_v113.md#statement) | Periodic and pressure conventions, generated subgroup and the finite bound used in the individual comparison. |
| [Finding](#finding) | [C933 v113 order](../../claims/Yin_C_G0933_v113.md#order) | Lattice index and determinant product in (6) at every period. |
| [Finding](#finding) | [C933 v113 packing](../../claims/Yin_C_G0933_v113.md#volume) | All centers, extra observations, Gram determinant, volume and symmetric loss before restriction to a subgroup. |
| [Finding](#finding) | [C933 v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Fourier normalization, zero-residue concatenation and the fixed-input limit. |
| [Finding](#finding) | [C933 v90 Theorem 1](../../claims/Yin_C_G0933_v90.md#statement) | Fixed bound on exterior multiplicity at intensity equal to total logarithmic measure, specialized to a single exterior root. |
| [Finding](#finding) | [C933 v69 entropy](../../claims/Yin_C_G0933_v69.md#statement) | Natural logs, zero masses and averaged conditional Shannon entropy only. |
| [Finding](#finding) | [C933 v119 comparison](../../claims/Yin_C_G0933_v119.md#comparison) | Scalar logarithmic inequality underlying (10), checked here on positive output masses. |
| [Finding](#finding) | [C933 v115 boxes](../../claims/Yin_C_G0933_v115.md#permutation) | Half-open boxes and invertibility of a nonzero multiplier at prime period, applied to frequency differences. |
| [Finding](#finding) | [C933 v127 quotient](../../claims/Yin_C_G0933_v127.md#quotient) | Cyclic generator, reflection, kernel of the difference, coordinate sum and projection modulo constants. |
| [Finding](#finding) | [C933 v127 odd subgroup](../../claims/Yin_C_G0933_v127.md#odd) | Invariance, directness and generation of the sum in (4)–(5) including two-torsion. |
| [Finding](#finding) | [C933 v127 sampling](../../claims/Yin_C_G0933_v127.md#coset) | Character coincidences and unnormalized moments (12) in the setting of (12)–(13) for stable subgroups. |
| [Finding](#finding) | [C933 v127 example](../../claims/Yin_C_G0933_v127.md#example) | Reciprocal degree-four Salem input with period and constant group order both three. |
| [Finding](#finding) | [C933 v127 individual result](../../claims/Yin_C_G0933_v127.md#statement) | Finite nonconstant reduction and the simultaneous order and energy estimates with their growth assumptions. |
| [Finding](#finding) | [C933 v127 pressure](../../claims/Yin_C_G0933_v127.md#pressure) | Extra length hypothesis, full logarithmic order, pressure premise and squared energy conversion. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | Degree records (9), attainment, unit reduction, reciprocity threshold and relation to failure of a gap. |
| [Finding](#finding) | [C933 v116 all points](../../claims/Yin_C_G0933_v116.md#statement) | Exact prime growth condition, shrinking strict records, pressure premise and divergence including the empty minimum. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithm of the full root product with multiplicities and unit leading coefficient. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Recorded arXiv v2 edition and inspection of the normalization on PDF pages 1–6. |
| [Finding](#finding) | [EPF26 attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Lecture 10, PDF page 8, simultaneous approximation attribution only. |
| [Finding](#finding) | [Smy71 theorem via v35](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169, hypotheses and strict multiplicative inequality giving reciprocity. |
| [Finding](#finding) | [Smy71 inspection via v35](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, recorded inspection of pages 169–175 and limitation of the coefficient lemma at the unused endpoint. |
| [Finding](#finding) | [v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected finite inequality, order and volume with R2128. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selected elementary bounds and Theorem 1 with R2039 at fixed exterior multiplicity. |
| [Finding](#finding) | [v69 decision](../../claims/Yin_C_G0933_v69.md#decision-first-digit-cubic-error) | Identification of the statement containing the entropy convention. |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Identification of the selected relative entropy comparison. |
| [Finding](#finding) | [v115 decision](../../claims/Yin_C_G0933_v115.md#decision-number-of-error-intervals) | Identification of the selected permutation argument and its method attribution. |
| [Finding](#finding) | [v127 decision](../../claims/Yin_C_G0933_v127.md#decision-odd-projections-at-prime-periods) | Selected reflection, quotient, sampling, example and pressure arguments with R2143. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected strict record reduction and Smy71 input with R1890. |
| [Finding](#finding) | [v116 decision](../../claims/Yin_C_G0933_v116.md#decision-all-points-at-large-primes) | Selected conditional divergence with R2131. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Independent v113 coverage of the period range, full separation argument, finite constants and determinant. |
| [Finding](#finding) | [R2143](Yin_R_G2143_v1.md#finding) | Independent v127 coverage of the quotient, odd group, individual reduction, character comparison, example and pressure qualifications. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent v90 coverage of the normalization, fixed exterior count, limiting order and Theorem 1. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent v35 coverage of strict decreases, all integer competitors and reciprocity. |
| [Finding](#finding) | [R2131](Yin_R_G2131_v1.md#finding) | Independent v116 coverage of divergence for every nonzero point under the stated three sequence hypotheses. |
