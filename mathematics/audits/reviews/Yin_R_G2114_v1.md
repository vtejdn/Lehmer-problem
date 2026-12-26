---
author: Yin
---

# Independent review of the signed-power cumulants in C933 v99

## Finding

At 2026-12-26T03:56 UTC I found the full [C933 v99 statement](../../claims/Yin_C_G0933_v99.md#statement), including (3)–(7), and the final sufficient condition supported under the stated hypotheses.
I found no mathematical gap or unresolved source premise at these uses.
The two upper bounds have different quantifiers.
One is exponential in the order for each fixed unit, and the other is uniform in the unit at each fixed order.
The proof gives neither a common exponential bound nor a resolution of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in developing or repairing the proof.
I checked the entire working candidate, from the opening summary through the last paragraph, at SHA-256 `746D5E5E6EC299DF3CB756A36587E57FE0B3B791D68E665A0C0A9EE4DD9A9F18`.
The assignment supplied the fixed input, scope, startup facts and checks requested.
I saw the attributions and citations in the mathematical text and formed my initial findings from the candidate and the relevant mathematical passages before consulting the input decisions, earlier findings or source assessments.
I then compared the selected decisions, review bindings and evidence at the uses below.
I received no proof-development dialogue or author defense.
This is an intermediate proof review only.

### Characters and the merge

Monic division and minimality give the power basis of the order \(\mathbb Z[\alpha]\).
If all conjugate moduli were one, every positive power of \(\alpha\) would satisfy a monic integral polynomial of degree \(d\) with coefficients bounded by the binomial coefficients, by taking the product over the powered conjugates.
There would then be only finitely many powers, contrary to nontorsion.
The unit product therefore gives \(\mu,H>0\).
The two unit end coefficients make the recurrence invertible in both directions, so the first \(d\) coordinates parametrize the dual with product Haar probability.
This part of C927 v1 applies to \(Q=P\) without any condition on degrees of powers.
Integrating a nonzero coordinate frequency gives zero.
The nontorsion assumption excludes both one-site and two-site returns, and translation multiplies every block sum by the same nonzero power.

In the squarefree coefficient of the logarithm, the ordered blocks from the \(p\)-th power of the nonconstant part contribute \(p!/p\) with sign \((-1)^{p-1}\).
This agrees with the joint cumulant since replacing the factors by exponentials preserves their images modulo the squares.
Each label occurs once, so averaging its two signs gives (8) by multilinearity.
In the same quotient the exponential counts each disjoint family once, including the empty family.
Both representatives in (9) are multiaffine, which lifts the identity to polynomials and justifies (10).
The blocks here can be decomposable, unlike the atoms counted in v87 (16).

For a fixed partition the allowed partners of \(i\) are precisely the other labels in its block.
Splitting the merged label preserves the weight, and the partners sum to \(-v_i\), giving (3) even for repeated frequencies.
Inserting a zero into one of \(p\) blocks or as a singleton gives opposite total weights of magnitude \(p!\).
Only a lone zero retains value one.
For instance \((u,-u,u,-u)\) with \(u\ne0\) gives \(1-2=-1\) from partitions.
Merging the first label leaves only the partner \(u\) contributing, with ratio one and remaining cumulant one, also giving \(-1\).

### Tree count and fixed orders

The embedding fixes the integer cumulants and preserves zero tests.
Every surviving proper group has nonzero sum.
The ordered tree, signs in leaf order and differences of child minima recover the normalized signed placement by shifting the right child by the recorded difference and renormalizing the minimum.
The current groups determine the left child by largest modulus, with ties resolved by least original site.
Its parent in the tree forces the sibling, which must already be present.
Thus the data admit at most one chronology, even with disjoint subtrees of equal modulus.
There is no permutation factor for the leaves once the exponents have been recovered.

For fixed nonzero child sums \(a,b\), the common shift cancels.
The admissible weights \(|b/a|e^{\lambda m}\le1\) lie on a geometric tail of ratio \(e^{-H}\) for either sign of \(\lambda\).
Its sum is at most \(R\).
At the root, cancellation requires modulus ratio one, which can occur for at most one integer \(m\) since \(H>0\).
Keeping proper sums nonzero while dropping other restrictions only enlarges the nonnegative sum.
Conditioning on both child configurations before summing the parent difference gives one factor \(R\) at each of \(r-2\) proper internal vertices.
Preorder needs at most \(2r-2\) bits after omitting the forced last leaf.
The \(2^r\) sign lists cancel the averaging factor, giving \(K_r\le4^{r-1}R^{r-2}\).
On each support the positive part of the mean is bounded by the mean absolute value, proving the other half of (4).

Every vanishing subset partitions into atoms with the original signs.
Consequently its intersections with all graph components vanish, and the converse follows by addition.
The character polynomial factors over the components, so a nonzero full logarithmic coefficient requires connectivity.
For each ordered sign list, division by the negative first term gives \(b-1\) variables in a product group of rank \(b-1\).
Minimality excludes vanishing subsums, including via complements for subsets containing the anchor.
Nontorsion makes the relative powers injective in their exponents.
ESS02 with dimension and rank both \(b-1\) gives \(\exp(b[6(b-1)]^{3(b-1)})\) per ordered sign list.
Ordering by exponent and allowing all \(2^b\) sign lists gives \(D_b\).
With \(N_r=r^2\sum_{b=3}^r D_b\), at most \(2\sum_{\ell=0}^{r-1}N_r^\ell\) construction lists suffice.
Indeed a reached site and its index in a crossing atom fix the translate, and each step adds a site.
Multiplying by the finite sum of absolute partition weights gives a valid bound for \(K_r\) even before the factor \(2^{-r}\).
Only the necessity of connectivity enters this count.

### Lower bound and order of limits

Equation (8) gives nonnegative polynomial coefficients and constant term one.
For \(t\ge0\), the ratios multiplying \(c(B)\) in (10) after division lie in \((0,1]\).
Dropping negative terms after sign averaging and applying \(\log u\le u-1\) gives (11).
Deleting the minimum is essential for the count used there, since each normalized support then has at most one translate in that step.

A specified difference word of weight \(w\) on a mask \(D\) has probability \(2^{-|D|-w}\), giving the collision formula also for the empty mask.
Filling gaps by zeros embeds its sums into the length-\(n\) support.
In the norm grid, half-open intervals of length one and complex squares of side \(1/\sqrt2\) force every same-cell difference to have all conjugate moduli below one.
A nonzero algebraic integer cannot have such a norm.
Centering at half the orbit sum gives radius \(nE/2\) with \(E=\max(1,|\gamma|)^{n-1}\) at each place.
The bounds \(nE+2\le4nE\) and \((\sqrt2 nE+2)^2\le(4nE)^2\) give \((4n)^d e^{(n-1)\mu}\) with complex places counted twice.
Cauchy–Schwarz bounds the collision probability below by the reciprocal support size.
For \(0\le t\le1\), independence gives \(F_{I_n}(t)=\mathbb E_D F_D(1)\) and \(\mathbb E_D 2^{|D|}=(1+t)^n\), proving (12).
Comparing (12) to the telescoped upper bound gives (5) since \(d\log(4n)/n\to0\) for fixed \(P\) and the upper partial sums increase, possibly to infinity.
No Taylor expansion at \(2\mu\) is used.

For \(0<\mu\le1/4\), the lower bound at \(2\mu\) is at least \(\mu/2\).
For fixed \(k\), the sum through \(k\) is at most \(8\mu^3\sum_{r=3}^k M_r\), hence at most \(\mu/4\) for sufficiently small \(\mu\) uniformly in \(P\).
It is empty for \(k=2\).
Failure of (6) at every larger order would bound the tail by \(2\mu\sum_{r\ge3}4^{1-r}=\mu/6\).
This gives \(5\mu/12<\mu/2\) as an upper bound for the whole sum, a contradiction that also proves the endpoint \(\mu_2=1/4\).

### The logarithm with multiplicities

The formal quotients exist by the constant terms alone.
In the weighted absolute coefficient norm a smaller deletion ratio within \(1/2\) of one has inverse norm at most two by geometric summation.
The \(|B|-1\) successive inverse ratios telescope on strictly smaller sets.
Now any of the \(r\) sites may translate to the distinguished \(i\).
Using \(|c(B)|\) bounded by the mean absolute signed cumulant, the majorant in (13) is at most
\[
 \frac{1}{16R^2}\sum_{r\ge3}r\,2^{1-r}=\frac{1}{8R^2}.
\]
This closes induction from the singleton for every \(i\).
The logarithm of the ratio has norm at most \(\sum_{p\ge1}2^{-p}/p=\log 2\).
Specializing \(z_i=0\) in the formal logarithm removes exactly the terms with \(\nu_i>0\), so subtracting that specialization retains every such term with its original coefficient.
For example \(P=X^2-X-1\) on \(A=\{0,1,2\}\) has just the two opposite full returns, giving \(F_A=1+z_A/4\) and coefficient \(-1/32\) at \(z_A^2\) in its logarithm.
This term survives each of the three subtractions.
Summing (7) covers every nonconstant monomial at least once.
Absolute convergence in the norm permits exponentiation and evaluation on the closed polydisk, so the resulting exponential equals \(F_A\) and excludes zeros even on the boundary.
The empty set gives the constant one.

### Scope and source evidence

The unit product gives \(H\le\mu\), and \(1-e^{-H}\le H\le e^H-1\) yields \(1/H\le R\le1+1/H\).
For \(H\ge\eta\mu\) and \(0<\mu\le1/4\) these inequalities and (4), (6) give the claimed two-sided order for both suprema.
The lower estimate is for a sum over supports and a supremum over orders.
It gives no corresponding lower bound on the limsup as \(r\to\infty\) for fixed \(P\), or on a single word.

For strict records, the coefficient bounds \(2\binom ji\) at multiplicative measure \(M\le2\) in degree \(j\) give attainment up to each degree, since the constant two is available.
Failure of a gap forces infinitely many strict drops.
Below \(2\) in multiplicative measure, integrality and strictness force a monic unit after sign normalization, since a zero root is removable and both nonzero end coefficients have modulus at most \(M\).
A proper factorization would yield a lower-degree positive competitor.
Smyth's strict threshold gives reciprocity eventually.
If \(L=\mathbb Q(\alpha^n)\) were a proper subfield of \(K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) would give the same modulus on \(\alpha\).
Thus \(\beta=N_{K/L}\alpha\) is a lower-degree unit with \(m(\beta)=\mu/[L:\mathbb Q(\beta)]>0\), contradicting strictness even at equality.
A common bound \(C^r\) for \(c_r^+\) on the proposed subsequence would bound the first supremum by \(C^{3/2}\), contradicting (6).
That bound remains a hypothesis.

I accept ESS02 Theorem 1.1 at statement and applicability depth from the retained arXiv:math/0409604v1 evidence for printed pp. 807–808 and the tuple rank on p. 810.
For the record implication I accept the published Smy71 theorem on p. 169 at \(1<M<\theta_0\) for a monic irreducible unit with root different from zero and one.
The coefficient lemma endpoint noted in the source inspection is unused.
I checked the cited local source evidence and the applications here without rereading the original papers or independently auditing their proofs.
The cited prior project findings concern the supporting passages only.
I checked the local deductions above directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v99 statement](../../claims/Yin_C_G0933_v99.md#statement) | Unit hypotheses, normalization and all claims (1)–(7), including the order of quantifiers. |
| [Finding](#finding) | [Opening and provenance](../../claims/Yin_C_G0933_v99.md#origin) | Opening summary and comparison with the disjoint families of minimal returns. |
| [Finding](#finding) | [Characters and disjoint supports](../../claims/Yin_C_G0933_v99.md#proof) | Haar integral, squarefree cumulants, sign average, polynomial lifting and (8)–(10). |
| [Finding](#finding) | [One merge](../../claims/Yin_C_G0933_v99.md#merge) | Partner sum, repeated labels and cancellation of zero entries. |
| [Finding](#finding) | [Weighted trees](../../claims/Yin_C_G0933_v99.md#trees) | Embedding, deterministic chronology, signs, all integer placements, proper vertices and the root. |
| [Finding](#finding) | [Fixed orders](../../claims/Yin_C_G0933_v99.md#shapes) | Component factorization, normalized atoms, connectivity and a bound depending only on the order. |
| [Finding](#finding) | [Positive parts](../../claims/Yin_C_G0933_v99.md#lower) | Least-site deletion, masks, support size, (11)–(12), infinite series and strict tail estimate. |
| [Finding](#finding) | [Closed polydisk](../../claims/Yin_C_G0933_v99.md#disk) | Arbitrary-site deletion, (13), formal inverses, repeated indices and absolute convergence through the boundary. |
| [Finding](#finding) | [Uniformity and records](../../claims/Yin_C_G0933_v99.md#scope) | Both suprema, radial hypothesis, conditional subsequence criterion and remaining limits. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive total logarithmic gap as the comparison objective only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Leading coefficient, all roots with multiplicity and equivalence of the two gap formulations. |
| [Finding](#finding) | [C927 v1](../../claims/Yin_C_G0927_v1.md#torus) | General unit-end recurrence, free coordinates and annihilation of nontrivial characters. |
| [Finding](#finding) | [C345 v668](../../claims/Yin_C_G0345_v668.md#forest) | Relative shifts of two nonzero child sums and uniqueness at two roots, for comparison only. |
| [Finding](#finding) | [C933 v87 definitions](../../claims/Yin_C_G0933_v87.md#statement) | Inherited signs, translation and minimal nonempty vanishing subsets. |
| [Finding](#finding) | [C933 v87 comparison](../../claims/Yin_C_G0933_v87.md#polymer) | Counting in (16) with every disjoint atom decomposition, solely for the opening distinction. |
| [Finding](#finding) | [C933 v87 shapes](../../claims/Yin_C_G0933_v87.md#shape-counts) | Only (14), with one anchor, increasing exponents and all sign lists. |
| [Finding](#finding) | [C933 v87 masks](../../claims/Yin_C_G0933_v87.md#proof) | Zero-frequency expansion (9) and the collision identity in (10) for every finite mask. |
| [Finding](#finding) | [ESS02 U001 inspection](../literature/ESS02/Yin_U001.md#ess02-u001) | Retained edition, printed pp. 807–808 and 810, statement-level acceptance and limits. |
| [Finding](#finding) | [ESS02 Theorem 1.1](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Equation (1.2), nondegeneracy and product rank over the complex field. |
| [Finding](#finding) | [ESS02 specialization](../literature/ESS02/Yin_U001.md#ess-normalized-power-shapes) | Equation (7), permutation of anchor, exponent injectivity and count per sign list. |
| [Finding](#finding) | [C281 v1 statement](../../claims/Yin_C_G0281_v1.md#statement) | Binary support of a nonzero algebraic integer for every positive length. |
| [Finding](#finding) | [C281 v1 grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Equation (1), strict norm exclusion and explicit factors at real and complex places. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima (9), all integer competitors, unit reduction, reciprocity and power degrees. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm in (17)–(19), degree loss and multiplicities of embeddings for the record argument. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem on p. 169, strict multiplicative threshold and reversal of a monic minimum. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Evidence for the inspection of pp. 169–175 and the qualification on the coefficient lemma. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Unit reduction and the unused constant-function endpoint. |
| [Finding](#finding) | [C933 v87 decision](../../claims/Yin_C_G0933_v87.md#decision-partitions-of-one-signed-support) | Selection of the definitions, masks, shape count and disjoint-family convention checked here. |
| [Finding](#finding) | [C927 v1 decision](../../claims/Yin_C_G0927_v1.md#decision-simultaneous-collision-zeros) | Selection of the recurrence argument within the simultaneous-power result. |
| [Finding](#finding) | [C345 v668 decision](../../claims/Yin_C_G0345_v668.md#decision-archimedean-forest-reviewed) | Selection of the forest reconstruction used for comparison. |
| [Finding](#finding) | [C281 v1 decision](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Selection of the absolute norm-grid proof with self-review. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the strict-record reduction and its inputs. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the direct relative norm argument with self-review. |
| [Finding](#finding) | [R2037 v1](Yin_R_G2037_v1.md#finding) | Independent coverage of v87 (9), (10), (14) and the convention in (16). |
| [Finding](#finding) | [R1506 v1](Yin_R_G1506_v1.md#finding) | Independent check of the general recurrence parametrization and Haar test. |
| [Finding](#finding) | [R562 v805](Yin_R_G0562_v805.md#finding) | Independent check of v668 relative differences and reconstruction within its nondegenerate setting. |
| [Finding](#finding) | [R535 v1](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the half-open cells and absolute binary support bound. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Independent check of v35 strict records and preservation of degree for every power. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm product and degree decrease used in the record argument. |
