---
author: Yin
---
# Independent review of the optimal real recurrence interval in C933 v146

## Finding

At 2026-12-26T21:50 UTC I independently reviewed the entire working candidate [Yin_C_G0933_v146](../../claims/Yin_C_G0933_v146.md#statement) for Sheng Yin.
The SHA-256 of the file was `C71AC540753C2D97083EE67EC9D58BCD32609A065315E1EA7F989F08801B429A`.
I was the reviewing agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories excluded.
Only then did I consult the source evidence and the cited [independent finding on C901 v29](Yin_R_G0562_v1086.md#finding).
I received no development dialogue or separate defense.

**I find the argument complete at its stated scope.**
For every prime \(n\) and budget \(0<\varepsilon\le1\) satisfying (3), I obtain
\[
 T-5B\le\mu L_0\le\mu L_{\rm gen}\le\mu L_{\rm all}\le T+5B
\]
with \(B=d\log(2d)\) and the actual cyclotomic norm in \(T\).
The prime selection, weighted interpolation, obstruction (20) and conductor comparison have the stated qualifications.
I checked the cited results at the interfaces below, including the proof of the truncated prime estimate.
I relied on the fixed pressure and large-prime theorems at their stated scopes without a new review of their entire dependency chains.
This is an intermediate proof review and makes no Task decision.

### Quotient and generators

No conjugate is torsion, since irreducibility would then force zero measure.
For the strict-record application, bounded degree and measure at most \(\log 2\) give finitely many integer coefficient lists by the root product.
Failure of the gap therefore gives infinitely many strict drops of the positive minimum.
At a strict drop below \(\log 2\) a minimizer is monic up to sign, with a nonzero constant term of modulus one by minimality and the root product.
A proper factorization would give a lower-degree positive-measure factor of no greater measure.
Smyth's result applies eventually since \(e^\mu<\theta_0\) and a root is an algebraic integer different from zero and one.
Reciprocity then gives \(P(0)=1\).

Reading the coefficient of \(X^{d-1}\) in the interpolant of \(X^k\bmod P\) gives \(\sum_b b^k/P'(b)\).
These integers are zero for \(0\le k<d-1\) and one for \(k=d-1\).
Thus the pairing of the power basis with its division by \(P'(a)\) is unimodular, giving the whole trace dual even for a nonmaximal order.
As \(a^{-1}\in R\), both \(\beta(a-1)a^j\) and \(\beta\) lie in \(R\).
After cancelling the cyclotomic denominator, this proves integrality of the period difference at every integer \(j\) and of the period sum.
Vanishing modulo one is equivalent to pairing \(\beta/(P'(a)\Phi_n(a))\) integrally with the power basis, hence to \(\beta\in\Phi_n(a)R\).

The eigenvalues of \(S\) give \(|\det P(S)|=|P(1)|e^{A_n}\), the index computing \(|K_n(P)|\).
The coordinate sum is killed by \(P(1)\) and attains \(1/P(1)\bmod1\) on the indicated inverse column, also when \(|P(1)|=1\).
The kernel thus has size \(e^{A_n}\), exactly the multiplication index of \(\Phi_n(a)\) in \(R\).
This proves surjectivity in (6), and multiplication by \(a\) advances the sequence by one.
In every residue field above \(\Phi_n(a)\), either the class of \(a\) has order \(n\) or it is one and the characteristic is \(n\).
The field has size at least \(n\) in both cases.
A nonunit class of \(\beta\) would give such a field as a quotient of \(R/\beta R\), impossible for \(0<|N_K\beta|<n\).
Its multiples therefore exhaust the quotient, which is nontrivial since \(A_n\ge T>0\).

### Radial factors, volume and the lower bound

For \(b=e^{v+i\theta}\) exterior, the partner \(1/\bar b\) has the same argument and opposite logarithmic radius.
The pairs are disjoint even for negative real roots and nonreal quartets.
After dividing the exterior Vandermonde row by \(e^{(d-1)v}\), subtraction of its partner gives entries of moduli \(\left|e^{-(d-1-k)v}-e^{-kv}\right|\le\min(1,(d-1)v)\).
The other rows have norms at most \(\sqrt d\).
Restoring the row factors gives the paired bound on \(\sqrt\Delta\), and dropping the savings gives the ordinary discriminant bound.
In \(C\) the two square roots per pair give one factor \(1-e^{-2v}\ge2v/(1+2v)\) by \(e^{2v}\ge1+2v\).
The ratio of \(2v/(1+2v)\) to \(\min(1,(d-1)v)\) is smallest at \(v=1/(d-1)\), where it is \(2/(d+1)\ge1/d\).
Hence
\[
 C\ge\sqrt\Delta\,d^{-d/2-q}e^{-(d-1)\mu}\ge e^{-2B}
\]
by \(q\le d/2\), \(\Delta\ge1\) and \(\mu\le1\).
Every factor is at least the product, proving (8) and \(2\mu\ge C\).

Since \(1\le |P(1)|\le 2^d e^\mu\), bounding each \(|b^n-1|\) by \(2\max(1,|b|)^n\) gives \(A_n\le n\mu+d\log 2\).
Consequently \(L_0\le n\) even at \(s=0,\ \varepsilon=1\), while \(n\ge(2d)^{8d}>12d\) and (3) give \(L_0\ge d\).
Put \(z=T-\mu L_0\), so \(4B\le z<4B+\mu\).
Each complex disk contributes its radius twice to the product, giving \(\mathcal V=\Delta d^{-d}C e^z\), with the factors \(n^{-s/2}\varepsilon^{d/2}\) already in \(e^T\).
In particular
\[
 \log(\mathcal V/\sqrt\Delta)
 \ge 4B-2d\log d-(d-1)\mu+\log\Delta>d\log 2,
 \qquad
 \log\mathcal V<4B+(2d-1)\mu<6B<\log n .
\]
The first strict inequality has margin at least \(2d\log d+3d\log 2-(d-1)>0\).
The second chain uses \(C\le1\), the upper bound on \(\Delta\) and \(\log(2d)>1\).

Passing from each pair of conjugate rows to real and imaginary parts divides the absolute determinant by two.
The covolume is \(2^{-r_2}\sqrt\Delta\), while the intervals and disks have volume \(2^{r_1}\pi^{r_2}\mathcal V\).
The ratio of this volume to \(2^d\) times the covolume is \((\pi/2)^{r_2}\mathcal V/\sqrt\Delta>1\), including either pure signature.
Integration over a lattice cell gives two distinct points of the half body congruent modulo the lattice, whose difference lies in the body by convexity and symmetry.
The resulting single nonzero \(\beta\) has integral absolute norm at most \(\mathcal V<n\).
For a circle root the squared geometric factor after weighting is \(L_0/n\).
For an interior root it is at most \((1-|b|^2)\sum_{j\ge0}|b|^{2j}=1\), and for an exterior root it is at most \((1-|b|^{-2})\sum_{k\ge1}|b|^{-2k}\le1\).
The triangle inequality over all \(d\) embeddings gives norm at most \(\sqrt\varepsilon\), and the trace satisfies the real recurrence termwise.
The floor costs less than \(\mu\le B\), proving the lower side of (4).

### Rectangular Hankel estimate

It suffices to bound \(L\ge n/3\), since an admissible generator already attains \(L_0\).
The periodic group is finite, so the first \(d\) lift entries are rational.
Their forward recurrence agrees with the prefix over the reals and with the periodic point modulo one by monicity.
It defines a nonzero rational functional on the field \(\mathbb Q[X]/(P)\), since zero initial data would force \(x=0\).
The product pairing \(M\) is nonsingular because multiplication by any nonzero field element is onto.
The map \(z\mapsto Mz\bmod1\) on \(\mathbb Z^d\) gives the initial \(d\) coordinates of all shift combinations by monic reduction, and these determine the entire point.
Its kernel thus has index \(|H_x|\), so multiplying \(M\) by a kernel basis gives a nonsingular integer matrix and \(|\det M|\ge1/|H_x|\).
For (5) the two Vandermonde factors have combined absolute determinant \(\Delta\), exactly canceling the derivative product and leaving \(|N_K\beta|e^{-A_n}\).

For multiplication matrix \(A\) in the power basis, the \(h\) successive blocks of \(V\) are \((A^{\mathsf T})^{kd}\) for \(0\le k<h\).
In a common unitary triangularization, earlier columns vanish in the diagonal position of each new column in every block.
Orthogonalization therefore retains at least \(\sum_{k<h}|b|^{2kd}\) in its squared norm.
Multiplying gives \(h^s e^{2(m-d)\mu}\) as a lower bound for \(\det(V^{\mathsf T}V)\), using the last term outside, the first inside and all terms on the circle.
This uses any positive block count and the circle count \(s\) of v146.

The identity \(J=VM\) uses reduction in the row index alone.
Since \(m+d-2\le L-1\), every column has squared norm at most \(\varepsilon\) without paying for the untested tail.
Thus
\[
 \varepsilon^{d/2}\ge\sqrt{\det(J^{\mathsf T}J)}
 =|\det M|\sqrt{\det(V^{\mathsf T}V)}
 \ge |H_x|^{-1}h^{s/2}e^{(m-d)\mu}.
\]
In fact \(m>L-2d\) and \(h=m/d\ge n/(6d)\) by \(L\ge n/3,\ n\ge12d\).
Taking logarithms and using \(|H_x|\le |P(1)|e^{A_n}\) gives
\[
 \mu L\le T+\tfrac s2\log(6d)+3d\mu+\log|P(1)|\le T+5B .
\]
The three losses are at most \(B,3B,B\), respectively, since \(6d\le(2d)^2\), \(\mu\le1\) and \(d\log 2+1\le B\).
This also covers \(s=0\) and arbitrary nonzero points outside \(W_n\).

### Weighted descent

Subtracting \(V_j\) leaves only the changed root.
At shift one, cancellation of \(a-1\) gives the denominator \(P'(a)\Phi_n(a)\).
The difference lies in \(K\), so tracing from \(E\) with weight \(\gamma\in R\) repeats each embedding \(f=[E:K]\) times.
For \(\gamma=1\) the sum runs over the same \(d\) images regardless of the changed root.
Every prime dividing \(f\) is at most \(d\) by the tower adjoining roots.
If \(f\) vanished in a residue field above \(\Phi_n(a)\), its characteristic \(p\) would divide \(f\).
As a quotient of \(R/pR\) this field would have size at most \(p^d\le d^d<n\).
Thus \(f\) is invertible in (6), and varying the weight reaches all of \(W_n\).

The example \(X^2-3X+1\) has \(|N_K(a-1)|=1\) and \(|N_K(a-b)|=5\), ruling out an integral divided difference even if the coefficients are allowed in an extension.
For the general interpolation, \(M_0\le\Delta<n\) follows from the multiplication index and \(d\log d+2(d-1)\mu<8B\).
Primality makes \(n\) invertible modulo \(M_0>1\), so \(n\ell\equiv-1\bmod M_0\) has a representative in \([1,M_0]\), with \(\ell=1\) valid in the trivial case.
Thus \(k=1+\ell n\) makes \((a^k-1)/P'(a)\in R\).
The polynomial quotient by \(X-a\) lies in \(R[X]\) by monic division and takes the value \(P'(a)\) at \(a\), giving exactly the required data.
The average positive logarithm is \(k\mu/d\), with no smallness requirement.

For \(f\gamma\equiv\beta\bmod\Phi_n(a)R\), expanding \(a^k-1=(a-1)+a(a^{n\ell}-1)\) gives precisely the two terms in \(\delta\) in (15).
They are both in \(R\), so the correction is a single integer recurrence for every \(j\), including negative indices.
Only after subtracting it does the real estimate apply.
Direct scaling of (5) by \(f\) would scale the energy by \(f^2\).

### Prime selection and the range of the asymptotics

I checked (2) of C901 v29 with \(H(t)=\log(1/\|t\|)\) and logarithmic prime weights.
For \(L'=\log N\), removing proper prime powers costs \(O(\sqrt N(L')^2)\), so the normalizing sum is asymptotic to \(N\).
At the first cutoff \(3\log L'\) the Lipschitz bound is \((L')^3\), and Fejér approximation at degree \(\lceil(L')^{12}\rceil\) has vanishing uniform error.
For reduced approximants with \((L')^{100}\le q\le N/(L')^{100}\), the Dirichlet error is at most \(q^{-2}\).
Vaughan's two denominator terms including the logarithmic loss are \(O(N(L')^{-43})\) at both endpoints, and the remaining term is \(O(N(L')^{-40})\).
This suffices after summation over the modes.
A smaller denominator at some mode gives \(\theta=b/r+\eta\) with \(r\le2(L')^{112}\), \(N|\eta|\le2(L')^{100}\).
Siegel–Walfisz with exponent 400 and variation \(O((L')^{103})\) costs \(O((L')^{-185})\) after summing the classes and normalizing.
For translation \(y+vt\), \(1\le t\le2\), periodicity suffices when \(|v|\ge1/8\).
For smaller \(|v|\) the distance stays at least \(\|y\|/2\) if \(\|y\|>4|v|\).
Otherwise for \(v\ne0\) the level-set length bound \(\min(|v|,2e^{-u})\) at level \(u\) gives an average at most \(O(1)+\log(1/|v|)\le O(1)+H(y)\).
For \(r>1\) the mean initial logarithm is bounded by \(\log(2\pi)\) since \(|\Phi_r(1)|\ge1\).
For \(r=1\) the integration length \(N|\eta|\ge1/8\) suffices by periodicity.
Between the two cutoffs, the separated reduced fractions give at most \(1+8Ny\) primes with \(\|p\theta\|<y\le(L')^{-3}\).
Layer integration with maximum weight \(O(L'/N)\) costs \(O((L')^2/N+(L')^{-2})\).
The cited review covers these steps and checks the two prime theorems at statement and application depth.

For v146, \(\|\theta\|\ge2^{1-d}e^{-\mu}/(2\pi)\ge1/(8N)\) by the product at one and \(\log N\ge8B\).
For \(\|p\theta\|<1/(8N)\), divisibility \(p\mid j_p\) would give \(\|\theta\|<1/(8Np)\), a contradiction.
Two such distinct primes would therefore give a nonzero integer \(qj_p-pj_q\) of modulus less than \((p+q)/(8N)\le1/2\).
Discarding at most one per angle costs \(O(d\log N/N)=o(1)\) uniformly.
Nonnegativity and surviving weight at least \(1/2\) give one prime with total untruncated logarithm \(O(s)\), also trivially when \(s=0\).
The chord bounds convert this to the two-sided circle estimate.
Off the circle, \(n|\log|b||\ge n^{3/4}/2\) leaves a bounded logarithmic error after extracting the exterior powers.
Subtracting \(\log|P(1)|=O(d)\) proves (16) with an absolute constant and an absolute, possibly ineffective, onset subject to the given size condition.

Here \(n\mu\ge n^{3/4}/2\) and \(d\le\log n\).
Thus \(d\log(2n)=o(n\mu)\), and \(d\log(1/\varepsilon)=o(n\mu)\) makes \(T/(n\mu)\to1\) and \(L_0/n\to1\), so (3) holds eventually.
Equation (4) now gives (18) for all three lengths.
At unit budget the main term dominates under the stated \(B=o(s\log n)\) for \(s>0\), while for \(s=0\) only the nonnegative \(O(B)\) deficit is asserted.

### Centering and the comparison with fixed polynomials

For (19) the first \(L_0\) entries remain unchanged and each later entry costs at most \(1/4\).
The minimum over representatives can only lower this energy, and \(1-\cos(2\pi t)\le2\pi^2\|t\|^2\).
Consequently (18) gives the upper estimate with coefficients \(s/8\) and \(d/8\).
An interval deficit alone places no positive lower bound on the cost per tail entry.

For \(\mu\to0\) the monic pressure theorem uses the same Haar probability, remainder columns, cosine and total logarithmic measure as C933 v114.
It gives \(p_P(\mu)=o(\mu)\) with the pressure limit taken at each fixed \(P\).
The mixed lift \(v\) has \(L_0\ge2d\), \(E(v)\le1+n/4\) and \(\log^+E(v)=o(n\mu/d)\).
The proof of v114 (3) allows this arbitrary lift.
Its real-interval estimate gives \(L_0/n\le\log|H_x|/(n\mu)+o(1)\), and v113 bounds the latter ratio by \(1-e^{-\mu D(x)/2}+o(1)\) using only the reduction.
Thus \(e^{-\mu D(x)/2}\to0\), forcing \(\mu E_{\rm c}(x)\ge\mu D(x)/(2\pi^2)\to\infty\).
The centered prefix contributes at most \(\mu\varepsilon\to0\), proving (20) for the constructed points.
For the separate assertion concerning every nonzero point, strict records and the stronger choice \(\mu\log N/B\to\infty\) ensure the hypotheses of v116 at the selected primes \(n>N\).
A bounded scaled centered energy construction at these scales on a subsequence of every shrinking record sequence would contradict that theorem in the event of gap failure.
The length estimate supplies no such construction.

On the full quotient the character is well defined since \((a^n-1)/\Phi_n(a)=a-1\).
Testing all \(y\in R\) in the trace dual gives annihilator \(\{c:c\beta\in\Phi_n(a)R\}\).
For a generator this equals \(\Phi_n(a)R\), which contains \((a^n-1)R\) with index \(|P(1)|\).
This verifies the exact full-conductor exception.
C345 v674 uses an actual order unit and denominator \(a^n-1\) for a fixed Salem input, bounding the middle and centering two ends at every sufficiently large period.
Its Fourier estimate has a restricted set of periods.
The weighted lattice in v670 controls two infinite tails for a fixed hyperbolic input.
Neither comparison supplies a uniform Fourier estimate here.

### Source scope

The local source records support the uses below.
I accepted Kedlaya's Theorem 4 and Vaughan's Theorem 1 at the recorded statement scope and used the retained Smyth inspection for strict records.
The discriminant and strict lattice-volume steps have complete local proofs, with Mah64, Theorem 1, p. 261, and Fuk19, §1.3, Theorems 1.3.1–1.3.2, pp. 10–11, supplying attribution.
The Mil22 and Vou96 units match the degree and measure alternatives in v116, and the Wus02 distance estimate used in v674 depends on the fixed input.
I found no missing source input at the reviewed interfaces.
I did not reopen private originals, independently re-audit the external proofs or check a full Lehmer completion chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two length problems](../../claims/Yin_C_G0933_v146.md#statement) | All hypotheses, both maxima, (1)–(5), rounding and the absolute \(5B\) error. |
| [Finding](#finding) | [Periodic motivation](../../claims/Yin_C_G0933_v146.md#origin) | The mathematical comparison with the unweighted trace. |
| [Finding](#finding) | [Trace quotient](../../claims/Yin_C_G0933_v146.md#quotient) | Trace dual, period, sum, kernel, index, residue fields and generation in (6). |
| [Finding](#finding) | [Radial product](../../claims/Yin_C_G0933_v146.md#radial) | Disjoint reciprocal conjugate pairs and both inequalities (7)–(8). |
| [Finding](#finding) | [One weight](../../claims/Yin_C_G0933_v146.md#construction) | Uniform constants in (9)–(12), signature, volume, norm and prefix energy. |
| [Finding](#finding) | [Optimality](../../claims/Yin_C_G0933_v146.md#optimality) | Arbitrary lifts, full blocks, (13)–(14), trace determinant and upper error. |
| [Finding](#finding) | [Single shifted root](../../claims/Yin_C_G0933_v146.md#descent) | Relative multiplicity, modular inverse, divided difference, simultaneous congruences and correction in (15). |
| [Finding](#finding) | [Prime periods](../../claims/Yin_C_G0933_v146.md#primes) | Both cutoffs, exceptional primes, uniformity in (16)–(17) and all ranges of (18). |
| [Finding](#finding) | [Centered cost](../../claims/Yin_C_G0933_v146.md#centered) | Mixed lift, constants in (19), limiting argument for (20) and separate record scale. |
| [Finding](#finding) | [Conductor](../../claims/Yin_C_G0933_v146.md#comparison) | Annihilator, equality criterion and fixed-input comparison limits. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict-drop reduction, irreducibility, eventual reciprocity and growing degrees. |
| [Finding](#finding) | [C904 v295 interpolation](../../claims/Yin_C_G0904_v295.md#moments) | Leading coefficients, monic reduction and trace moments for simple roots. |
| [Finding](#finding) | [C904 v295 periodic trace](../../claims/Yin_C_G0904_v295.md#periodic) | Forward shift, subtraction of the all-one data and multiplicities of embeddings. |
| [Finding](#finding) | [C904 v295 formula (13)](../../claims/Yin_C_G0904_v295.md#boundary) | Rootwise interpolation specialized to one changed value. |
| [Finding](#finding) | [C345 v626 trace dual](../../claims/Yin_C_G0345_v626.md#conductor) | Power-basis pairing and the character annihilator test. |
| [Finding](#finding) | [C933 v113 order](../../claims/Yin_C_G0933_v113.md#order) | Formula (6) for the lattice index of the periodic kernel. |
| [Finding](#finding) | [C933 v127 sum](../../claims/Yin_C_G0933_v127.md#quotient) | Image of the sum via an inverse column and its kernel. |
| [Finding](#finding) | [C933 v1 formula (16)](../../claims/Yin_C_G0933_v1.md#discriminants) | Polynomial discriminant, derivative norm, local row bound and Mah64 attribution. |
| [Finding](#finding) | [C345 v280 inequality (1)](../../claims/Yin_C_G0345_v280.md#statement) | Real separable reciprocal case with at least one exterior root. |
| [Finding](#finding) | [C345 v280 paired rows](../../claims/Yin_C_G0345_v280.md#radial) | Restored exterior scaling and product of individual radial savings. |
| [Finding](#finding) | [C147 v205 strict volume](../../claims/Yin_C_G0147_v205.md#application) | Half-body integration transferred from the unit lattice by a basis change. |
| [Finding](#finding) | [C933 v114 conventions](../../claims/Yin_C_G0933_v114.md#statement) | Lift, recurrence length, cosine cost and complementary root count. |
| [Finding](#finding) | [C933 v114 initial block](../../claims/Yin_C_G0933_v114.md#initial) | Field pairing and subgroup index in (6). |
| [Finding](#finding) | [C933 v114 Gram bound](../../claims/Yin_C_G0933_v114.md#gram) | Triangularization for any positive count of whole blocks in (7). |
| [Finding](#finding) | [C933 v114 square Hankel matrix](../../claims/Yin_C_G0933_v114.md#hankel) | Comparison with reduction in just the row index. |
| [Finding](#finding) | [C901 v29 logarithm](../../claims/Yin_C_G0901_v29.md#statement) | Distance, singular value and logarithm convention. |
| [Finding](#finding) | [C901 v29 prime average](../../claims/Yin_C_G0901_v29.md#prime) | Proof of (2), normalized weights, two denominator ranges and raising the cutoff. |
| [Finding](#finding) | [C933 v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | First assertion of (1) on shrinking monic inputs without a signature restriction. |
| [Finding](#finding) | [C933 v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of the fixed-input pressure limit and subsequent varying-input conclusion. |
| [Finding](#finding) | [C933 v136 arithmetic scope](../../claims/Yin_C_G0933_v136.md#scope) | Removal of the pressure hypothesis for the large-prime record application. |
| [Finding](#finding) | [C933 v114 cost](../../claims/Yin_C_G0933_v114.md#cost) | The arbitrary-lift inequality (3) at the constructed prefix. |
| [Finding](#finding) | [C933 v114 derivation](../../claims/Yin_C_G0933_v114.md#support) | Separation of the energy of the lift from the cost of the reduction. |
| [Finding](#finding) | [C933 v113 pressure convention](../../claims/Yin_C_G0933_v113.md#statement) | Haar normalization, subgroup term and finite error in (1). |
| [Finding](#finding) | [C933 v113 subgroup average](../../claims/Yin_C_G0933_v113.md#dual) | Cosine exponential with the factor one half in the subgroup estimate. |
| [Finding](#finding) | [C933 v113 volume error](../../claims/Yin_C_G0933_v113.md#volume) | Order of the finite error used in v114 (3). |
| [Finding](#finding) | [C933 v116 all points](../../claims/Yin_C_G0933_v116.md#statement) | Strict-record assumptions, stronger prime size and centered minimum in (1)–(2). |
| [Finding](#finding) | [C933 v116 factor exclusion](../../claims/Yin_C_G0933_v116.md#factor) | Scope of the cyclotomic and positive-measure alternatives behind the all-point conclusion. |
| [Finding](#finding) | [C345 v674 Salem comparison](../../claims/Yin_C_G0345_v674.md#statement) | Every sufficiently large period for energy, more limited amplitude quantifiers. |
| [Finding](#finding) | [C345 v674 middle interval](../../claims/Yin_C_G0345_v674.md#unit) | One unit for a dyadic range, fixed-input estimates and centering at both ends. |
| [Finding](#finding) | [C345 v674 exceptional periods](../../claims/Yin_C_G0345_v674.md#avoidance) | Range of the earlier Fourier conclusion only. |
| [Finding](#finding) | [C345 v626 order units](../../claims/Yin_C_G0345_v626.md#units) | Bounded-index selection for fixed input in the Salem comparison. |
| [Finding](#finding) | [C345 v670 tails](../../claims/Yin_C_G0345_v670.md#lattice) | Two geometric tails, scaling complex places and dependence on the hyperbolic input. |
| [Finding](#finding) | [Fuk19 edition](../literature/Fuk19/readme.md#edition) | Strict volume attribution in the Spring 2019 notes, with the local proof checked. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Retained inspection of the 1971 proof and its endpoint qualification. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, multiplicative threshold used by v35. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total natural logarithmic measure, embedding multiplicities and the zero-measure case. |
| [Finding](#finding) | [Ked07 Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Absolute weighted error at modulus one and over reduced classes in C901 v29. |
| [Finding](#finding) | [Vau77 Theorem 1](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | Single-frequency bound (2), approximation condition and logarithmic loss at both endpoints. |
| [Finding](#finding) | [R562 v1086 independent finding](Yin_R_G0562_v1086.md#finding) | C901 v29 prime average, truncation, source scope, relationship and applicable bindings only. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Primitive prime order in the zero-measure exclusion of v116. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | Degree and total logarithmic measure in the positive-measure alternative of v116. |
| [Finding](#finding) | [Wus02 logarithmic form](../literature/Wus02/Yin_U001.md#logarithmic-form) | Dependence on degree and heights in the earlier fixed-polynomial comparison. |
| [Finding](#finding) | [Wus02 distance estimate](../literature/Wus02/Yin_U001.md#unit-circle) | Nontorsion neutral roots at integer powers in C345 v674. |
