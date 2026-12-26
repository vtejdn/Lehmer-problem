---
author: Yin
---

# Independent review of the Mahler height gap for sparse multiples with two separate factors

## Finding

I find the proof of (1) in [C904 v292](../../claims/Yin_C_G0904_v292.md#statement) complete for every fixed term bound \(s\).
The positive constant is uniform in both dimensions, all three coefficient fields, coefficient heights, exponents and the separate multipliers.
The proof gives no explicit constant.

I performed this initial independent review for Sheng Yin as a Codex agent in an isolated context at 2026-12-26T20:27 UTC.
I had no role in developing the argument.
I checked the entire mathematical body of the working file `Yin_C_G0904_v292.md`, SHA-256 `588B469658EF5E3DC203D730823883EBB6DD932E25CCF58766AE5A70DAA0D332`.
I formed my initial findings from that body and the mathematical arguments in the cited local inputs before checking source inspections and the supporting estimates for the short presentations.
I used no prior assessment, project review verdict, proposer discussion or application as support.
This finding concerns the intermediate theorem, its examples and the conditional implication at the end of the file.
It makes no Task decision.

### Which factors survive the substitutions

The finite coefficient norm is multiplicative by reduction after dividing by a maximizing coefficient.
Under field extension its logarithm at a prime above the original prime is multiplied by \(ef\), and the sum of these weights is the extension degree.
The embeddings repeat with the same total multiplicity.
Thus field enlargement preserves (2), and the product formula removes common scalars.
The logarithms are integrable by the sublevel estimate applied to one nonzero entry for the lower tail.
Successive Jensen bounds on a leading coefficient, followed by the product formula, give nonnegativity for one entry and hence for the list.
These facts justify (3) and the upper bound in (4) even when the geometric factors require a larger field.

Extreme coefficients in each coordinate multiply in a domain.
Widths therefore add, so pure factors cannot supply a mixed irreducible, and a monomial has no such factor.
Splitting a binomial along its primitive exponent difference excludes the case of two terms.
An empty group also precludes the hypothesis.

For a fixed number of product terms \(b\), diagonal extraction works on two copies of the countable lattice \(\mathbb Z^b\) without any extraction of coefficients.
Each eventual kernel is saturated and finitely generated, so on a common tail each exponent map factors through its quotient.
A fixed nonzero quotient vector lifts to a vector outside the eventual kernel, proving eventual separation on every fixed finite set.
Repeated labels in one group cause no difficulty since equality of both lifted labels would imply equality of the original pair.
Positive width in each group forces both ranks to be positive.
The coordinate widths of \(H'_n\) bound those of \(J_n\).
Shifting the coordinate minima to zero therefore leaves only finitely many possible supports, and one occurs on a subsequence.

No factor of \(H'_n\) maps to zero because \(H_n\ne0\).
For each mixed geometric prime \(D\) in the target Laurent ring,
\[
 \operatorname{ord}_D(\Phi_nJ_n)
 =\operatorname{ord}_D(H_n)
 =\operatorname{ord}_D(P_n).
\]
The two equalities use the separate factors in the two factorizations of \(H_n\).
Consequently \(P_n\) divides \(\Phi_nJ_n\), with the entire quotient splitting as in (5), including its Laurent unit.
If all mixed primes upstairs were binomial, each image would be a unit or a product of binomials.
This contradicts the given factor of \(P_n\).

A common polynomial divisor of the \(V\)-rows with a nonmonomial factor would supply a pure geometric factor of \(J_n\).
The coordinate minima exclude a common variable.
Hence the list is coprime even in the ordinary polynomial ring, and C904 v285 (2) applies with \(k\ge2\) distinct \(V\)-labels and gcd of height zero.
After separation, taking the coefficient of \(Y^{R_nw_j}\) in (5) gives
\[
  \phi_n E_{n,j}=A'_n [Y^{R_nw_j}](B'_nP_n).
\]
The left side is nonzero by separation within its row.
Thus \(A'_n\) divides every specialized row.
Exchanging the groups gives the divisibility by \(B'_n\).
No step assumes that specialization preserves coprimality or irreducibility.

### The two comparisons of list heights

In (7) the truncation of order \(j\) uses only frequencies of maximum norm at most \(2jL_0\).
For fixed \(j\) the exponent map eventually kills none of these frequencies except zero, even for the direct sum extended by the identity on an additional variable.
The truncated integrals therefore agree.
Separation preserves the finite norms and permits identical normalization at each embedding.
Both errors lie in \([0,E(j)]\), so the difference is bounded by \(E(j)\) after averaging, uniformly even for unbounded field degrees and coefficient heights.

Distinct labels in \(Q_q\) preserve the finite maximum raised to the \(q\)-th power.
At almost every base point the normalized polynomial in the labels has maximum coefficient modulus one.
Its positive log part is at most \(\log k\), and integrating the sublevel bound gives a negative part of integral at most \(C_k=16/\lambda_k\).
This proves (8) by Fubini, including for constant lists.
The errors in (8) for the original and specialized lists lie in the same interval \([-C_k,\log k]\).
Their difference costs at most \(C_k+\log k\).
For fixed \(q\) the powered rows with labels \(0,\ldots,k-1\) still occupy a fixed box, so (7) gives (9) by taking the upper limit in \(n\) before sending \(q\) to infinity.
The original labels at \(q=1\) give \(T_n\le m_n+C_k\).

Fix \(n\) and a number field \(K_n\) containing all coefficients, including those of the quotients, before choosing \(x_M\).
For every fixed \(u\ne0\), put \(b_u=\prod_i p_i^{u_i}\).
The height of \(\xi_M=x_M^u\) is \(h(b_u)/M\), and taking the rational norm of \(\xi_M^M=b_u\) at any \(p_i\) with \(u_i\ne0\) gives
\[
 [K_n(\xi_M):K_n]\ \ge\ \frac{M}{[K_n:\mathbb Q]\,|u_i|}.
\]
The norm has integer valuation even for negative exponents.
C904 v271 (1) now forces the integer rank defect to vanish eventually on each fixed finite set of distinct base monomials.
This proves the required avoidance for \(A'_n\) and every row.
The two lists of values differ by the nonzero common scalar \(A'_n(x_M)x_M^{-\gamma_n}\), so their projective heights agree.

The common shift makes the quotient entries polynomials, so evaluation at integral \(x_M\) cannot increase any finite coefficient maximum.
For each fixed nontrivial character, v271 (3) bounds the mean square of its phase averages by a quantity tending to zero by the same height and degree bounds.
Equal extension multiplicities and the fixed finite number of base embeddings imply convergence at each embedding.
Together with uniform radial convergence this gives Haar convergence for continuous test functions.
Capping the logarithm from below gives an upper bound and hence the required upper limit after removing the cap by integrability.
Applying this to the shifted list with one fresh label variable costs at most \((C_k+\log k)/q\) in the upper bound for \(\limsup_M H_{n,M}\).
Sending \(q\) to infinity gives (10), with the subtraction of \(\mathfrak m(A'_n)\) coming from (3).

### Box size, losses and the final quantifiers

Take \(\ell>\max_i a_i\) first, then take \(n\) large enough for \(S_n\) to separate the box with side lengths \(\ell^2+\ell a_i\).
For this \(n\) every ratio for a distinct pair in the box has the preceding form with a fixed nonzero \(u\).
There are finitely many pairs.
The same rank estimate gives independence over \(K_n\) for all sufficiently large \(M\), before extending the field for height evaluation.
A singleton needs no estimate.
Also \(S_{n,M}\to0\) for this fixed \(n,\ell\).
Thus the finite inequality of v279 applies over the actual field, without the integer-coefficient assumption of its later limit.

Dividing v279 (3) by \(\ell(2N-W)>0\) and using (10) gives
\[
 \frac{W}{2N-W}T_n
 \le T(\phi_n\mathcal E_n)-\mathfrak m(A'_n)
   +\frac{\log k}{2\ell}
   +\frac{kN-W}{2N-W}\frac{\log N}{2\ell}.
\]
In particular the coefficient lost from \(T_n\) is \(2(N-W)/(2N-W)\).
It tends to zero with \(\ell\), since \(W/N=\prod_i(1-a_i/\ell)\), including any zero degrees.
Since \((kN-W)/(2N-W)\le k\) and \(\log N=2a\log\ell\), both additive errors vanish as well.
For each tolerance one can therefore fix \(\ell\) before requiring separation and (9) on a tail in \(n\).
The limit in \(M\) is available separately at every index of that tail.
Choose the lost coefficient at most \(\epsilon\), the sum of the two additive errors at most \(\epsilon/2\) and the absolute error in (9) at most \(\epsilon/2\).
This gives \(\mathfrak m(A'_n)\le\epsilon(T_n+1)\).
Dividing by \(1+m_n\) bounds the result by \(\epsilon(1+C_k)\).
This proves (12) without assuming bounded \(m_n\).

The opposite list has fixed size and degrees and is coprime by the same minima and purity argument.
Using \(S_n\) for labels, \(R_n\) for the box and new points in the \(Y\) variables bounds the other factor on the same tail for each tolerance.
The factors in (5) were already fixed, so the two point choices need no compatibility.
Additivity, (4) and (7) would now give \(m_n/(1+m_n)\to0\), whereas (6) bounds it below by \(\eta_k/(1+\eta_k)>0\).
Every countersequence for one fixed \(s\) would yield such a subsequence.
Neither the box nor \(k\) needs to be bounded in advance in terms of \(s\).

### Checks on inputs and scope

I checked the rank estimate in v271 through the phase and scaled value matrices.
The pairwise phase estimates bound the mean squared Hilbert–Schmidt norm of the Gram error, and the scaled value matrix kills the relation space.
The projection trace bound then gives the coefficients \(16\) and \(6\) in (1).
In v279 independence on the enlarged box converts the conjugate equations to polynomial identities.
Coprimality forces a polynomial multiplier with exactly \(W\) free coefficients.
Reduction at finite primes and the lexicographic Jensen bound give the lower estimate \(\ell WT_n\) for the exterior height \(h_2\) of that space.
The complementary minors give the same height for its annihilator.
The first \(N\) independent evaluation vectors contribute \(N(k-1)\) dimensions, leaving \(N-W\) additional rows, which accounts for both \(2N-W\) and \(kN-W\).

For (6) I checked the general positive bound of v285, including its reduction to a coordinate of bounded width.
A short kernel vector lowers the lattice rank while preserving the original labels, and the final comparison is with the original polynomial.
In the width argument the ordered coefficient estimate bounds the joint height, and v284 gives a proportional list over the same field.
Its determinant estimate uses one selection of independent rows before the separate analytic divisions at the embeddings.
The translate bound and the lifting by connected components give the required uniform term bound.
For a root of the chosen factor at a small base tuple, the last exponent differences are bounded by the width \(R\).
By v285 (8)–(9) the quotient heights in the sparse relation are at most \(2R c_k(R)+o(1)<1/(16S^2)\) eventually for the term bound \(S\) there.
The rank estimate forces a bounded relative degree for one quotient.
For this fixed field and fixed polynomial, finiteness at bounded degree and height fixes that quotient on a subsequence.
A base character alone has growing degree, and a character involving the last variable would force a common zero with a coprime binomial.
Clearing denominators in a Bézout identity in the last variable then gives a nonzero base polynomial vanishing at points that eventually avoid its zeros.
This checks the use of (2) without needing the optimal two-label constant.

I found the source identifications adequate at the uses below.
I checked the cited local source evidence at statement and convention depth and did not re-audit the original external proofs.
In particular, Jensen applies to the reversed polynomial for a leading coefficient away from a null set, and the ordered coefficient bound costs at most \(2^{k-1}\) for at most \(k\) terms.
IL13 concerns fixed inputs and serves only for attribution.

In the first example the original entries depend on disjoint variables and are coprime.
The map \((a,b)\mapsto a+nb\) eventually kills no fixed nonzero vector, yet \(X-2\) divides \(X^n-2^n\) and already equals the first entry.
Its height stays \(\log 2\) while the second original entry costs \(n\log 2\).
In the second example the primitive direction \((1,1)\) gives geometric irreducibility and the binomial height is \(h(2^{1/n})=(\log 2)/n\).
Finally, the coefficient bound \(2\binom ji\) at total logarithmic measure at most \(\log 2\) gives attainment degree by degree.
Failure of the original gap would give infinitely many strict drops below \(\log 2\), with primitive minimizers by the content bound.
For these inputs the finite terms vanish and the height equals total logarithmic measure.
The original univariate inputs split geometrically into linear factors after removing Laurent units.
A sequence of relations of vanishing absolute height with a mixed nonbinomial factor and a uniformly sparse separate multiple would contradict (1).
The existence of such a construction from shrinking records remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v292 theorem](../../claims/Yin_C_G0904_v292.md#statement) | All quantifiers of (1), including arbitrary separate factors and unrelated coefficient fields. |
| [Finding](#finding) | [C904 v292 motivation](../../claims/Yin_C_G0904_v292.md#origin) | The one-sided projection removes only one of the two costs in general. |
| [Finding](#finding) | [C904 v292 heights](../../claims/Yin_C_G0904_v292.md#heights) | Normalization, (2)–(3), factorization and degenerate cases. |
| [Finding](#finding) | [C904 v292 lift](../../claims/Yin_C_G0904_v292.md#lift) | Both eventual kernels, fixed box, multiplicities and direction of (4)–(5). |
| [Finding](#finding) | [C904 v292 rows](../../claims/Yin_C_G0904_v292.md#rows) | Polynomial coprimality, (6) and both specialized divisibilities. |
| [Finding](#finding) | [C904 v292 transfer](../../claims/Yin_C_G0904_v292.md#transfer) | Uniform truncation, powers of list entries and (7)–(9). |
| [Finding](#finding) | [C904 v292 evaluation](../../claims/Yin_C_G0904_v292.md#points) | Avoidance, quotient shift, projective invariance and upper limit (10). |
| [Finding](#finding) | [C904 v292 box](../../claims/Yin_C_G0904_v292.md#box) | Enlarged box, norm and rank estimates, (11)–(12) in both groups. |
| [Finding](#finding) | [C904 v292 conclusion](../../claims/Yin_C_G0904_v292.md#conclusion) | Subsequence contradiction, uniformity in the original data and both examples. |
| [Finding](#finding) | [C904 v292 implication](../../claims/Yin_C_G0904_v292.md#scope) | Conditional sufficiency and the missing construction. |
| [Finding](#finding) | [C904 v285 projection](../../claims/Yin_C_G0904_v285.md#statement) | Height (1), general gap (2) for the coprime lifted rows and binomial formula (3). |
| [Finding](#finding) | [C904 v285 truncation](../../claims/Yin_C_G0904_v285.md#transfer) | Dimension-free sublevels, the interval of truncation errors and frequency comparison (4)–(6). |
| [Finding](#finding) | [C904 v285 small tuples](../../claims/Yin_C_G0904_v285.md#points) | Fixed-field zero avoidance and upper bound (7) with one additional variable. |
| [Finding](#finding) | [C904 v285 lattice reduction](../../claims/Yin_C_G0904_v285.md#reduction) | Preservation of labels and termination for the projection input. |
| [Finding](#finding) | [C904 v285 width](../../claims/Yin_C_G0904_v285.md#width) | Bound (8), sparse relation, bounded quotient and exclusion by coprimality. |
| [Finding](#finding) | [C904 v284 heights](../../claims/Yin_C_G0904_v284.md#statement) | Uncancelled joint height (1) and uniform size of a pair presentation. |
| [Finding](#finding) | [C904 v284 lists](../../claims/Yin_C_G0904_v284.md#lists) | Common multiplier identity and simultaneous presentation used in v285. |
| [Finding](#finding) | [C904 v284 determinants](../../claims/Yin_C_G0904_v284.md#rows) | Retained rows and determinant bounds across embeddings. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | Averaged mass, dependence and support count over the coefficient field. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | Specialization and lifting one component of the identity. |
| [Finding](#finding) | [C904 v279 finite inequality](../../claims/Yin_C_G0904_v279.md#statement) | Projective normalization, precise box (2) and all coefficients of (3). |
| [Finding](#finding) | [C904 v279 parameters](../../claims/Yin_C_G0904_v279.md#relative) | Choice of squared side lengths only, excluding reliance on (13). |
| [Finding](#finding) | [C904 v279 linear system](../../claims/Yin_C_G0904_v279.md#linear) | Multiplier space and rank of the conjugate equations. |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | Complementary minors, reduction and Jensen lower bound. |
| [Finding](#finding) | [C904 v279 row costs](../../claims/Yin_C_G0904_v279.md#rows) | Dimension and cost of the first hyperplanes and remaining individual rows. |
| [Finding](#finding) | [C904 v276 sublevel estimate](../../claims/Yin_C_G0904_v276.md#sublevel) | Induction in (5), integrability and tail control after scaling. |
| [Finding](#finding) | [C904 v276 content](../../claims/Yin_C_G0904_v276.md#calibration) | Content argument iterated from a field and localization in the variables. |
| [Finding](#finding) | [C904 v276 lattices](../../claims/Yin_C_G0904_v276.md#moving) | Extraction and saturated quotients only, independently of any coefficient restriction. |
| [Finding](#finding) | [C904 v271 rank defect](../../claims/Yin_C_G0904_v271.md#statement) | Inequality (1) for finitely many monomials over each fixed field. |
| [Finding](#finding) | [C904 v271 phase means](../../claims/Yin_C_G0904_v271.md#phases) | Estimate (3) and extension multiplicities for fixed characters. |
| [Finding](#finding) | [C904 v271 projection](../../claims/Yin_C_G0904_v271.md#rank) | Comparison of phase and value matrices establishing (1). |
| [Finding](#finding) | [C933 v4 place weights](../../claims/Yin_C_G0933_v4.md#weights) | Local degrees, extension and both embeddings of a complex pair. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decreases (9) and primitivity only. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant and coefficient square sums as used over complex embeddings. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Construction (2) for mass at most two and terminal box size. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Sections 1–4, pp. 322–327, absolute height versus total measure and the radical example. |
| [Finding](#finding) | [IL13 comparison](../literature/IL13/readme.md#specialization) | Theorems 1.1 and 1.2(i), pp. 759–760, for fixed polynomials and lists. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | Preprint v1, Theorem 1.1 and Corollary 1.1, p. 2, ordered terms in the width bound. |
| [Finding](#finding) | [AV19 edition](../literature/AV19/readme.md#edition) | Identification of the 29 October 2018 preprint and its pagination. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic edition, Part I, Section 1.2, pp. 1–4, centered Jensen formula including boundary zeros. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8, sum of local degrees for finite separable extensions. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, products over a unique factorization domain. |
| [Finding](#finding) | [Kni14 minors](../literature/Kni14/readme.md#edition) | Version 3, identity (1) and Corollary 8, pp. 1 and 16, conjugation for the Gram determinant. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure and primitive normalization only. |
| [Finding](#finding) | [G0002 common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer polynomial scope and equivalence of the two gap formulations. |
