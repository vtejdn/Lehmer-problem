---
author: Yin
---

# Independent review of successive minima, forced factors and mixed resultants in C147 v254

## Finding

At 2026-12-20T20:16 UTC I found Theorems 1 and 2, the counting and variational formulas and the conditional application to records in [C147 v254](../../claims/Yin_C_G0147_v254.md#statement) mathematically supported at the stated scope.
I found no proof gap or unresolved mathematical premise.
One attribution check remains for the determinant integral below.

I reviewed for Sheng Yin in a fresh isolated Codex context with no role in developing or repairing the proof.
I checked the entire working file through line 432, before any subsequent decision, with SHA-256 `BEBBFE1F909D7FEF6878321F079B117ABCF69B5D2446721E86E89819BBA4C51B`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the proof and the necessary mathematical arguments before consulting prior assessments and review conclusions.
I then compared the selected decisions, findings, relationships, bindings and source evidence with the uses recorded below.

### Strict degree and the dimension limit

The degree condition is \(\deg H<aW\), including when \(aW\) is integral, so the \(m_a\) shifts of \(F^a\) give exactly the stated lattice basis.
The circle mean and \(\sup_{\mathbb T}|G|\le\ell(G)\) give \(0<m(F)\le b\le\log\ell(F)\), since every nonzero integral cofactor has nonnegative total logarithmic measure.
At \(s>b\), increasing the prescribed exponent to the full multiplicity of \(F\), removing content and fixing the sign preserve strict feasibility.
This supplies the initial witness required in v249 (6) with \(h_0<s\).
Only this strict range is used.
One such cofactor contains the support of \(r(s)\) and bounds \(\Delta(s)\) by its degree divided by the exponent, strictly below \(W\).
The cofactor one suffices above \(\log\ell(F)\).
The extra multiplicity of \(F\) can be zero, and replacing every copy of a primitive irreducible \(R\) with \(R^*\ne\pm R\) by its reversal removes that factor, including \(X\).
The circle modulus is unchanged and the length overhead on the \(k\)-th power is at most \(\sqrt{k\deg G+1}\) by coefficient orthogonality, which preserves the strict height bound for large \(k\).

The infimum gives the lower bound on the first minimum and excludes all nonzero strict witnesses at \(s\le b\).
For \(s>b\) a fixed witness repeated with a bounded residual power of \(F\) has linear slack in degree and log length against bounded residual costs.
This gives the first limit along all integers.
The rational and real ranks agree, and division by the common powers with exponents \(\lceil ar_R(s)\rceil\) bounds the strict rank by \(m_a-\sum_R n_R\lceil ar_R(s)\rceil\) for large \(a\).

For the reverse bound the initial witness is retained when the other witnesses are chosen separately for the finitely many distinct irreducible factors of its cofactor.
Exact normalization cannot increase their multiplicity ratios, and powering to \(a_0\) preserves the normalized ratios after that step.
The primitive gcd \(C\) has no other factors, so the error in \(\deg C/a_0\) is bounded by \(\epsilon\) times a fixed sum of degrees.
Primitive division gives integral \(U_i\) without a common complex root.
For \(m>0\) a combination \(V\) avoiding the roots of a degree-\(m\) member \(U\) is a unit modulo \(U\), also for repeated roots.
Successive reduction modulo \(U\) and cancellation give independence of \(X^h U^i V^{k-i}\) for \(0\le h<m\) and \(0\le i\le k\).
These \(m(k+1)\) columns fill degrees through \(km+m-1\).
The shifts of \(U^k\) supply each further degree through \(km+t_a\) since \(t_a\to\infty\), and constants suffice when \(m=0\).
The finite list has a common strict height margin, so after restoring \(F^a C^k\) the generating products and shifts are short for large \(a\).
Their rank is \(km+t_a+1=m_a-k\deg C\).
Taking \(a\to\infty\) before \(\epsilon\downarrow0\) proves the lower limit.

In a product of two powered witnesses the weights are proportional to the two contributions to the prescribed exponent of \(F\).
Their ratios approximate every positive real ratio while the strict slack absorbs the error at the target height.
This gives convexity of each infimum, and nesting gives monotonicity.
A witness below the left endpoint of each compact subinterval of \((b,\infty)\) bounds the entire support there.
This proves the asserted concavity, monotonicity and positivity of \(W-\Delta\) without a continuity assertion at \(b\).

### Lattice volumes and counting

Independent vectors attaining all minima can be chosen by extending independent sets at each successive distinct radius.
Their sublattice has positive integral index, so the Euclidean volume bound by the product of their lengths has the stated direction.
The coefficient one-norm in the span is bounded by \(\sqrt D\) times Euclidean norm.
The cube of radii \(1/\sqrt{Dl}\) in orthonormal coordinates therefore lies in the symmetric unit body with nonempty relative interior.
Henk's Theorem 1.3 gives the opposite bound with factor \((Dl)^{l/2}\).

In (7) the lower count loses at most \(l\log l\) in logarithms by the independent sums.
For the upper count, the lattice points in the closed ball span a space of dimension \(l'\), so the intersection lattice is full there and has exactly the initial \(l'\) minima.
If \(l'=0\) only zero is counted.
Otherwise the total volume of the disjoint translates within each coset is bounded by the ball volume at radius \((l'+1)T\).
The number of cosets cancels the index in the volume of the parallelepiped.
The same product theorem in dimension \(l'\) gives the upper error \(l'\log(2(l'+1))\), including ties at \(T\).

For the original lattice \(D=ad+m_a\) and \(l=m_a\) are \(O(a)\) at fixed \(F,x\).
The product error in logarithms and the count error are \(o(a^2)\).
Integrality and the shifts of \(F^a\) keep all scaled logarithms in \([0,\log\ell(F)]\).
On this interval the scaled tail is bounded by \(m_a/a\le W+1\), and its limit integrates to \(Wb+\int_b^\infty\Delta\).
Likewise the sum of the positive parts in (7) divided by \(a^2\) is \(\int_{-\infty}^s R_a(v)\,dv/a\), yielding zero in the limit for \(s\le b\) and the first integral in (4) otherwise.
The value of the scaled strict rank at \(b\) does not exclude mass there in a weak limit.

### Prescribed powers and the maximum

For fixed finite support the rank \(l=l_a\) satisfies \(l/a\to w_t>0\).
The weighted functional is bounded above and the uniform measure of mass \(w_t\) gives a finite value.
Monomials have modulus one, and the singularities of the remaining factors and of the pair logarithm are integrable against arclength, including on the boundary.

The determinant of evaluations has the stated sign for the Vandermonde product.
In the integral of its squared modulus, each permutation of the columns in the first factor leaves one Gram determinant after summing the conjugate permutations and integrating the independent rows.
The entries are coefficient inner products under probability arclength, so the integral is \(l!\) times the squared Euclidean covolume.
Each variable has degree at most \(\deg U_a+l-1=ad+m_a-1\).
The coefficient count and orthogonality bound the ratio of supremum to integral two-norm by \((ad+m_a)^{l/2}\).
Both logarithmic corrections are \(O(a\log(2a))\).

The empirical masses are \(l/a\), so a subsequential weak limit on the compact circle has the required mass.
Convergence of product measures follows by uniform approximation with sums of separated continuous functions and the bounded masses.
At fixed \(K\), truncating from below raises the terms, and removing the diagonal in half the product integral adds \(Kl/(2a^2)\).
The coefficients of the truncated one-variable weights converge on fixed finite support before \(K\to\infty\).
Monotone convergence applied to the deficits from upper bounds gives the upper estimate even for extended negative values.

For the lower estimate, reflection retains all leading and exterior constants, and the Poisson formula applies to the boundary logarithm by its radial \(L^1\) limit against a bounded kernel.
Two convolutions replace the radius in the pair kernel by \(r^2\).
The identity \(|1-ru|^2-r|1-u|^2=(1-r)(1-r|u|^2)\) for \(|u|\le1\) bounds the total possible decrease by
\[
  \tfrac12\big(w_t(d+|t|)+w_t^2\big)|\log r|.
\]
Nonnegative integration of the deficits justifies these averages for a measure of finite value.
The smoothed densities are bounded for each fixed \(r<1\).
Sampling from \(\mu/w_t\) then gives the factors \(l/(aw_t)\to1\) and \(l(l-1)/(2a^2w_t^2)\to1/2\) by integrability and independence.
The maximum dominates this expectation, proving (8) and the missing equality in (3) at empty support.

With floor powers, (7) for the sublattice and the product bounds give the lower estimate \(w_t s-V(t)\) for each fixed \(t\), hence \(V(t)\ge w_t b\).
For \(t=r(s)\) all strict witnesses lie in that sublattice by primitive division.
The rank difference \(l_a-R_a(s)\) is nonnegative and \(o(a)\), and the basis shifts bound all log minima by \(a\log\ell(F)+\sum_R k_R(a)\log\ell(R)=O_s(a)\).
Dropping the positive parts thus costs \(o(a^2)\) there.
The strict count in the original lattice has the same limit after taking logarithms and scaling as the closed count by the squeeze from \(s-\epsilon\) and continuity of the integral.
This gives equality at the indicated finite vector without interchanging an extremum and a limit.
The integral is positive for every \(s>b\), so (5) follows by letting \(s\downarrow b\) without claiming attainment at \(b\).
For v229 (1), approximation of \(b(x)\) at each \(x>1\) gives one inequality and \(x\downarrow D\) for each witness gives the other, including \(D=1\) and any \(\lambda>0\).

### Mixed resultants and optimization

The full simple conjugate lists through \(j\) give inverse pairing and \(m(P_i)=2^i m(P_0)>0\), hence distinct minima.
For \(i<k\le j\) the consecutive power congruences telescope modulo \(2^{i+1}\).
The full squaring map on monic coefficient vectors fixes residues modulo two and gains one digit from any positive congruence exponent because each coordinate is the corresponding square plus twice an integral polynomial.
Taking the norm of the nonzero integral difference quotient at a root of \(P_i\) gives \(2^{d(i+1)}\) dividing the resultant.
This part of v225 (9) needs no levels beyond \(j\).

For \(N=\deg G\), \(D=N/(ad)\) and \(r=as_i\), the Taylor term uses one linear term from each copy of \(P_i\).
The product of absolute derivatives is \(|\operatorname{disc}P_i|\) by monicity, and the remaining cofactor gives a nonzero integral resultant, even if it includes further copies of \(F\).
After division of logarithms by \(ad\) the actual mixed terms satisfy
\[
 c_{ij}+\sum_{k<j,\ k\ne i}c_{ik}s_k
 \le h+(D-s_i/d)m(P_i)+a^{-1}\log\binom Nr
               -(s_i/d)\log|\operatorname{disc}P_i|,
 \qquad h=a^{-1}\log\ell(G).
\]
For \(r>0\) the binomial term is at most \(s_i\log(\mathrm e d x/s_i)\).
Combining the term in \(\log d\) with the discriminant gives \(\delta_i\), which can be enlarged to \(\delta_i^+\), and at \(r=0\) both the derivative and binomial terms vanish.
Replacing \(h,D\) by \(s,x\) gives (9).

Maximizing \(y\log(\mathrm e x/y)-Ly\) gives \(xe^{-L}\).
All discarded terms are nonnegative, and replacing each retained multiplicity on the right by its own infimum cannot increase the right side.
The coefficient \(\delta_i^++L\) on the left is positive, so taking the remaining infimum proves (10) without simultaneous realization.
For \(0<s-b<\min_I u_i\) the vector \(z=r_I(s)\) is positive by (10) and the off-diagonal signs.
The scaled symmetric matrix has row sums \(z_i(Mz)_i>0\).
Its quadratic form splits into the row-sum terms and nonnegative weighted squares of differences.
If a vector has a negative minimum coordinate, the corresponding entry of its image is at most that coordinate times the positive row sum.
Restriction cannot decrease the retained row sums, so positive definiteness and inverse nonnegativity hold for every principal block after undoing the scaling.

The quadratic objective has a unique optimizer, bounded locally in \(v\) by coercivity and continuous by uniqueness.
On its positive coordinates the linear equations are exact, and removing the other columns on the left of (10) only increases that side.
The corresponding principal inverse gives \(r_I(b+v)\ge y(v)\) for \(v>0\), including the trivial empty support case.
The two optimizer comparisons give the common derivative \(-2\sum_i y_i(v)\), from the right at zero.
The value drops from \(u^{\mathsf T}M^{-1}u\) to zero by \(v=\max_I u_i\).
Each selected factor contributes degree \(d\), so \(2\int_b^\infty\Delta\ge d u^{\mathsf T}M^{-1}u\).
Using \(W=d(x-1)\) yields the left side of (6), and nonnegativity alone suffices for empty \(I\).

### Upper determinant bound and scope

The first \(ad\) columns use multiplicity \(a\) at each of \(d\) distinct roots and divided derivatives of orders \(0,\ldots,a-1\).
Matveev's formula gives exponent \(a^2\) per unordered pair and hence \(|\det A_0|=|\operatorname{disc}F|^{a^2/2}\) with no factorial.
The kernel is stable under conjugation, and its graph over the last \(m_a\) coordinates is unique, so \(C\) is real.
Monicity makes the map from quotient coefficients to these last coordinates integral triangular with diagonal one.
Thus the graph columns give the full integral lattice.
Block elimination gives \(\det(I+C^\dagger C)=\det(I+CC^\dagger)\), and \(A=A_0[I\ C]\) gives the stated Gram quotient.

With \(N=ad+m_a\), the row bound follows from monotonicity of the binomial coefficients in \(k\) and \(0\le k-l\le N-1-l\) on the nonzero range.
The logarithmic contribution of \(\sqrt N\) vanishes after scaling.
The sum of the root exponents is \(a(N-1)-a(a-1)/2\) for each root, giving \(dx-1/2\) after division by \(a^2\).
Since \(N/a\to dx\), the binomial upper sum per root tends after scaling to \(\tfrac12\log(dx)+\tfrac34\) by the continuous extension at zero.
Multiplying by \(2/d\) gives the signed \(\delta_j\), constant \(3/2\) and coefficient \(2x-1/d\) in (6).

Failure of the unrestricted gap would supply shrinking strict degree records by bounded-degree finiteness at multiplicative measure at most two.
The late records are irreducible units by additivity, the endpoint bounds and strict decrease, and reciprocal by Smyth's threshold.
A degree drop under any positive power would give a lower-degree relative norm of positive log measure at most that of the record, since all extensions of a fixed embedding have the same modulus on the root.
Thus the all-powers hypothesis used in v229 (8) holds here, and the first dyadic index tends to infinity.
For the triple \((a,G,1)\) the pair height \(H\) lies between \(m(F)\ge1\) and \(h\).
The tower bound \(D(6H+\log 2)\ge(j+1)\log 2\) therefore gives \(x b(x)\ge(j+1)\log 2/(6+\log 2)\) by taking the height infimum at \(D<x\).
This verifies the proposed contradiction even with \(x\) chosen afresh on the subsequence.
The limits above hold at fixed input and provide no such uniform smallness, no uniform bound on the signed discriminant difference and no resolution of either unrestricted alternative.
This is a proof review of the fixed intermediate result only.

### Source coverage and limits

I checked the retained Henk preprint on pages 1–2 and the Russian Matveev original on printed pages 416–417 directly at statement and applicability depth.
I used the other source inspections and prior independent findings only at the scopes below.
In particular the disk formula for continuous data is supplemented by the local boundary limit, and the earlier weighted Vandermonde argument supplies a method without assuming (8).
I did not re-audit the external proofs or verify priority, novelty or the three abstract leads BC11, Mor12 and Bal21, none of which supplies a premise.

The Gram integral at lines 260–264 suggests Andréief's integration identity as a source attribution.
I found no checked locator for that identification in the permitted fixed inputs.
The finite permutation calculation establishes the equality with its factorial directly.
Verifying an edition and passage for that attribution remains a bibliographic follow-up for the responsible agent outside this isolated review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive total logarithmic gap, the alternative and separate review obligations for scope comparison. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Same contract and the question about factors forced into a short multiple. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, unbounded parameters and both alternatives, without a completion review. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v254.md#origin) | Opening claims, relation to earlier methods and explicit nonreliance on the three abstract leads. |
| [Finding](#finding) | [Setup](../../claims/Yin_C_G0147_v254.md#statement) | All hypotheses, strict budget, both norms, (1), normalization of witnesses, support, reversal and strict rank. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v254.md#energy) | Finite real weights, mass, singularities in (2), all limits and the identity in (3), concavity and the endpoint qualification. |
| [Finding](#finding) | [Counting and price](../../claims/Yin_C_G0147_v254.md#count) | Closed counts including zero, every equality in (4), the infimum in (5) and the maximum price for positive lambda. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v254.md#tower) | First entry, distinct levels, signed differences, mixed resultants, all admissible subsets, positivity and both bounds in (6). |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_G0147_v254.md#proof) | All exponents, common divisors, separate approximations, product span, shifts, constant case, limit order and convexity. |
| [Finding](#finding) | [Lattice estimates](../../claims/Yin_C_G0147_v254.md#lattice) | Both product bounds, (7) in the occupied span including ties and rank zero, uniform errors and both integrations. |
| [Finding](#finding) | [Prescribed covolume](../../claims/Yin_C_G0147_v254.md#vandermonde) | Arbitrary fixed support and approximating powers in (8), Gram integral, norm comparison, weak limit, diagonal, regularization and sampling. |
| [Finding](#finding) | [Maximizer](../../claims/Yin_C_G0147_v254.md#maximum) | Floor powers, inclusion of strict witnesses, rank deficit and norm bound, comparison at equality, attainment in (4) and passage to (5). |
| [Finding](#finding) | [Mixed contributions](../../claims/Yin_C_G0147_v254.md#matrix) | Taylor products, (9)–(10), all signs and constants, separate infima, principal submatrices, constrained maximum, derivative and integration. |
| [Finding](#finding) | [Divided derivatives](../../claims/Yin_C_G0147_v254.md#upper) | Kernel, full lattice basis, determinant ratio, complex row norms, Riemann sum and signed upper bound in (6). |
| [Finding](#finding) | [Remaining condition](../../claims/Yin_C_G0147_v254.md#scope) | All forced factors, necessary inequality and sufficient subsequence condition only. |
| [Finding](#finding) | [C147 v245](../../claims/Yin_C_G0147_v245.md#proof) | Primitive products and division, integral factorization and nonzero absolute resultants including constants. |
| [Finding](#finding) | [C147 v246 definitions](../../claims/Yin_C_G0147_v246.md#statement) | Exact domain, degree and height charges, strict infimum and individual exclusions. |
| [Finding](#finding) | [C147 v246 exclusions](../../claims/Yin_C_G0147_v246.md#proof) | Exact exponent and single-factor reversal with the subexponential cost on taking powers. |
| [Finding](#finding) | [C147 v246 products](../../claims/Yin_C_G0147_v246.md#spanning) | Equation (8) for a list with gcd one, repeated roots, constant case and rank over the rationals. |
| [Finding](#finding) | [C147 v249 setup](../../claims/Yin_C_G0147_v249.md#statement) | Same strict charges, primitive initial cofactor with exact exponent, weight box and support. |
| [Finding](#finding) | [C147 v249 least vector](../../claims/Yin_C_G0147_v249.md#least) | Identification in (6) only above the initial height, independent of the normalized witness. |
| [Finding](#finding) | [C147 v249 proof](../../claims/Yin_C_G0147_v249.md#proof) | Continuity, monotonicity in the other factors and convexity used in the least-vector identification. |
| [Finding](#finding) | [C147 v249 intersection](../../claims/Yin_C_G0147_v249.md#intersection) | Coordinatewise witness choice and the role of (12) in the lower bound for each multiplicity. |
| [Finding](#finding) | [C147 v249 realization](../../claims/Yin_C_G0147_v249.md#lifting) | Fixed denominators, residual product and degree allowance for the reverse direction of (6). |
| [Finding](#finding) | [C147 v249 basis](../../claims/Yin_C_G0147_v249.md#basis) | Evaluation lattices, quotient bases and triangular rounding in the reviewed rational realization. |
| [Finding](#finding) | [C147 v249 avoidance](../../claims/Yin_C_G0147_v249.md#avoidance) | Exact multiplicities on the finite list and strict slack after repetitions. |
| [Finding](#finding) | [C147 v249 threshold](../../claims/Yin_C_G0147_v249.md#threshold) | Leastness, strict approximation, empty support and normalization of the initial witness. |
| [Finding](#finding) | [C147 v249 tower](../../claims/Yin_C_G0147_v249.md#tower) | Finite level hypotheses and full Taylor product before replacing resultants by lower bounds in (15). |
| [Finding](#finding) | [C147 v225 costs](../../claims/Yin_C_G0147_v225.md#cost) | Admissibility of the triple with second row one and no exact-exponent restriction. |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | All dyadic degrees and constant six for the conditional record comparison only. |
| [Finding](#finding) | [C147 v225 determinant](../../claims/Yin_C_G0147_v225.md#proof) | Finite telescoping and norm in (9) for (6), and orders, cancellation and resultant bounds through (12) for the record comparison. |
| [Finding](#finding) | [C147 v225 energy](../../claims/Yin_C_G0147_v225.md#energy) | Radial convergence in arclength of the boundary logarithm in (14). |
| [Finding](#finding) | [C147 v225 root formula](../../claims/Yin_C_G0147_v225.md#smoothing) | Reflected terms in (17), zero roots, Poisson coefficients and the boundary limit. |
| [Finding](#finding) | [C147 v225 method](../../claims/Yin_C_G0147_v225.md#direct-energy) | Earlier weighted maximum and diagonal treatment as provenance only. |
| [Finding](#finding) | [C147 v226 Poisson integral](../../claims/Yin_C_G0147_v226.md#proof) | Single-root reproduction at an interior point with a boundary root allowed, applied twice to the pair kernel. |
| [Finding](#finding) | [C147 v226 records](../../claims/Yin_C_G0147_v226.md#records) | Strict records and first dyadic entry only, without the proposed avoidance hypothesis. |
| [Finding](#finding) | [C147 v229 charges](../../claims/Yin_C_G0147_v229.md#statement) | Maximum in (1), positive parameter and arbitrary extra copies of the prescribed factor. |
| [Finding](#finding) | [C147 v229 compactness](../../claims/Yin_C_G0147_v229.md#dual) | Weak sequential compactness on a compact metric space after normalization of masses. |
| [Finding](#finding) | [C147 v229 regularization](../../claims/Yin_C_G0147_v229.md#source) | Poisson smoothing and one-root logarithmic loss only, without the orbit realization. |
| [Finding](#finding) | [C147 v229 records](../../claims/Yin_C_G0147_v229.md#records) | First comparison in (7), lower bound (8), every admissible multiple and the subsequence quantifiers. |
| [Finding](#finding) | [C917 v80](../../claims/Yin_C_G0917_v80.md#determinant) | Square Vandermonde with exponents starting at zero, polynomial identity even at coinciding nodes. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Prime-power congruence (3) for the full root lists at two. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Adjacent congruence for the integral companion by closed walks and exterior powers. |
| [Finding](#finding) | [C345 v366 estimate](../../claims/Yin_C_G0345_v366.md#statement) | Coprime resultant bound (1) with positive total degree, including a constant row, in v225. |
| [Finding](#finding) | [C345 v366 multiplier](../../claims/Yin_C_G0345_v366.md#factor) | Positive boundary factor and analytic root for the two coprime rows. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncated columns, determinant scaling and limit in the upper resultant bound for the record criterion. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict records (9), finite attainment, reciprocity, norm descent and degree preservation for every positive power. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded v1 Section 1 convention for total measure with leading coefficient, multiplicities and monomial invariance. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded Part I, Section 1.2, (1.2) after removing zero roots, including integrability at circle zeros. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Minima of the closed symmetric body and Minkowski product bound in each actual span, statement only. |
| [Finding](#finding) | [Henk v1, page 1](../../literature/pdf/Hen02--arxiv-v1.pdf#page=1) | Direct inspection of the full-rank conventions and Definition 1.1. |
| [Finding](#finding) | [Henk v1, page 2](../../literature/pdf/Hen02--arxiv-v1.pdf#page=2) | Direct inspection of Theorem 1.3, volume normalization and factor of two per dimension, without the proof or a lattice point conjecture. |
| [Finding](#finding) | [Mat96 U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Finite determinant normalization and coalescing-node verification only, without the source arithmetic estimates. |
| [Finding](#finding) | [Matveev, page 416](../../literature/pdf/Mat96.pdf#page=2) | Direct inspection of point blocks, total size and division by each derivative factorial. |
| [Finding](#finding) | [Matveev, page 417](../../literature/pdf/Mat96.pdf#page=3) | Direct inspection of Lemma 4 and its product exponents, without the cited original proof. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Recorded v1 Section 2 convention for coefficient length and the resultant with both leading coefficients. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Recorded v2 Section 9 polynomial discriminant only, with the derivative product checked for monic separable inputs. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk probability and harmonic reproduction on continuous data, with the boundary extension verified locally. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded printed page 169 strict threshold for late nonzero algebraic integer records other than one. |
| [Finding](#finding) | [R2065](Yin_R_G2065_v1.md#finding) | Independent coverage of v245 primitive division and integral resultants. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent coverage of v246 normalization, reversal, common gcd and product span (8). |
| [Finding](#finding) | [R2069](Yin_R_G2069_v1.md#finding) | Independent coverage of the v249 realization and least vector (6), and Taylor calculation for the finite tower (15). |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of v225 tower congruences, determinant estimate, radial limit and weighted Vandermonde precedent. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of v226 boundary reproduction and first dyadic entry. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 charges, compactness, radial loss and record bound (8). |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Independent coverage of the C917 v80 determinant, including the recorded Kra99 (2.1) and Hadamard attributions. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent coverage of C911 v1 coefficient contraction including the prime two. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Independent coverage of the companion congruence and the recorded Mazur and Petrenko Theorem 1.1(ii) check. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent coverage of the positive factor and Sylvester columns of C345 v366 for the tower bound. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 strict records, reciprocity and the relative norm argument. |
