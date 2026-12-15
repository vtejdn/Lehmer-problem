---
author: Yin
---

# Polynomial division and denominator deletion in C917 v219

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T17:01 UTC I found the full [finite theorem](../../claims/Yin_C_G0917_v219.md#statement), (2)–(7), the necessity example and the conditional implication supported at their stated scopes.
The upper estimates on actual shrinking records remain hypotheses.
This finding makes no Claim or Task decision.

I reviewed for Sheng Yin as a separate Codex agent outside proof development and repair, without collaborator dialogue, development notes or a defense.
Before inspecting the working file I verified SHA-256 `7150396D62D5EE27F917340ADBCC646A2A2835D9C7B1EB418C23909B14ECC2D8`.
The input comprises all 274 lines and 14,869 bytes before any assessment append.
I read the applicable rules and Task context, examined the candidate and the relevant mathematical arguments and source statements, and formed my first findings before consulting prior project verdicts.
The candidate itself cites R1890 and R1693.
I then compared the selected dependency decisions, findings and bindings with the actual uses below.
There was no local `mathematics/erratum.md`.

### Polynomial part and logarithmic mean

Scaling a nonzero complex \(V\) by \(1/M(V)\) makes \(S(V)\) the tested ratio.
For \(s=\deg V\le k<d\), at least one of the positive weights multiplies a nonzero value.
At each \(\beta\) the possible pole is simple, with residue as in (2) and a removable singularity if \(V(\beta)=0\).
Subtracting the proper fraction leaves a polynomial of degree \(s\) with the leading coefficient of \(V\), including for \(s=0\).
It is \(V\) plus the quotient of \(V(Q-P)\) by \(P\) used in v214.
This identity needs neither an integral multiplier nor coprimality of \(V,P\).
The product of the other root moduli is at most \(M(P)\), so \(|\beta|\ge1/2\) and the pole sum costs at most \(4S(V)\) on the quarter disk.

For a root radius \(a\) inside the averaging interval of length \(L=1/8\), let \(t\) be its distance from the left endpoint.
The mean of \(\log|r-a|\) is
\[
 \frac{t\log t+(L-t)\log(L-t)}L-1\ge\log(L/2)-1>-4
\]
with the continuous endpoint convention.
Outside that interval the distances increase from the nearer endpoint, and for \(a>1\) the normalized distance is at least \(3/4\).
The singularities are integrable, so averaging the sum gives one radius for all roots and the reverse triangle inequality gives (3) at every angle.
The leading scalar survives and \(s\le k\) permits the stated exponent.
If \(e^{-4k}M(W)>2B\) for \(B=\max(4S(V),M(Q))\), then \(|U|>B\) there.
The radial log mean is at most \(m(Q)\) because replacing each root factor by \(\max(r,|\alpha|)\) cannot increase its unit-circle mean contribution, \(m(V)=0\), and the denominator mean is \(\log|P(0)|=0\).
This contradiction and the factorwise circle bound \(2\max(1,|\alpha|)\) give (4).

The interior group has common factor \(\bar z\) and the exterior weights absorb \(-1/\beta\) without increasing absolute mass.
The four real and imaginary sign choices in each group have total weight at most \(\sqrt2 S(V)\) across both groups.
Each nonempty normalized kernel has value one at zero and real part at least \(1/2\) by \(2\Re(1/(1-y))-1=(1-|y|^2)/|1-y|^2\).
Its reduced numerator and denominator are zero-free in the open disk.
Their log means cancel even with boundary poles, so the positive and negative parts have equal integrals of at most \(\log 2\).
Reflection preserves the integral.
The product of the eight or fewer truncated moduli bounds each such modulus and is at least one.

Almost everywhere \(\max(|V|,|U|)=|V|\max(|P|,|Q|)/|P|\).
All log singularities here are integrable, and \(P,Q\) have no common zero.
In units of \(2^k e^{4k}M(Q)(1+S(V))\), the three terms inside the height logarithm cost at most \(1,8,\sqrt2\) respectively, since \(M(Q)\ge1\).
Their sum is below \(16\), giving \(8\log2+\log16=12\log2\).
Continuity of \(\log(1+x)\) permits the infimum without an optimizer.
Coprimality and \(d\ge1\) exclude an identically zero difference, so the triangle inequality gives the additional \(\log2\) for every \(|\lambda|\le1\).

### Deletions, products and necessity

At a surviving root the derivative factors as \(P_I(\beta)P_{X\setminus I}'(\beta)\).
The deleted contributions vanish and division by \(M(P_I)\ge1\) can only decrease this cost.
All \(Z_h\) are positive by simplicity and coprimality.
In (5) adjoining \(\beta\) inserts exactly the missing distances, with \(k+1\) choices of the last label.
In the reverse comparison, interpolation is exact by agreement at \(k+1\) distinct complex nodes.
Every monic basis numerator has measure at most \(M(P)\) and supremum at most \(2^k M(P)\).
The denominator cancels precisely the distances incident to the chosen label in \(\Delta_J\).
The resulting pairs \((I,\beta)\) occur once each, giving \(Z_{k+1}/Z_k\le 2^k M(P)\sigma_k\) since \(M(V)\le\sup_{\mathbb T}|V|\).
This proves positivity of the infimum.
At \(k=0\) the three costs \(\sigma_0,\rho_0,Z_1\) coincide, and \(k=d-1\) leaves a linear denominator.

The product of derivatives in absolute value over \(I\) contains \(\Delta_I^2\) and each crossing distance once.
This gives (6) also at the empty and full sets, where \(\Delta_X^2=|\operatorname{disc}P|\) and \(\prod_X|Q(\beta)|=|\operatorname{Res}(P,Q)|\).
The product of the means in (5) through \(k=h-1\) telescopes to \(h!Z_h\).
Choosing a term at most its geometric mean proves (7) for \(1\le h\le d\), including \(d=1\).

For even \(d\), \(P=z^d+1\) has simple circle roots and \(P(-1)=2\), so it is coprime to \(Q=(z+1)^d\).
Both multiplicative measures are one.
The retained root has \(\beta^d=-1\) and \(|1+\beta|=2\sin(\pi/(2d))\le\pi/d\).
Its surviving derivative is one.
On the arc of mass \(1/3\), \(\log|Q|\ge d\log\sqrt3\), and the complementary integral of \(\log|P|\) is at least \(-(\log2)/3\) by its zero full mean.
The common real normalization gives \(|Q+iP|^2=|Q|^2+|P|^2\).
Thus \(H\) and \(m(Q+iP)\) grow at least linearly in \(k=d-1\), while \(\log(1+\sigma_k)\) and \(\log(1+\rho_k)\) tend to zero since \(\sigma_k\le\rho_k\le(\pi/d)^d\).
This excludes a uniform sublinear loss on the finite domain and supplies no example among the required powered records.

### Records and the prime limit

The coefficient bounds \(2\binom bi\) for degree \(b\) at multiplicative measure at most two and the constant competitor two give attainment at every degree bound.
Failure of the uniform gap forces infinitely many strict decreases to zero.
Below \(\log2\), content and leading coefficient have absolute value one, a zero root is removable, and the absolute constant coefficient lies in \([1,2)\).
Additivity excludes reducibility since some lower-degree factor would have positive logarithmic measure at most the record.
After a sign change the minimum is monic.
Eventually Smyth's strict threshold gives reciprocity, and inversion has no fixed point since neither \(1\) nor \(-1\) is a root.
This gives even degree and constant one.

If \(L=\mathbb Q(\alpha^n)\subsetneq K=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) give the same modulus on \(\alpha\).
Their positive log contributions therefore add to the positive log contribution of the norm \(\gamma=N_{K/L}\alpha\).
Counting extensions from \(\mathbb Q(\gamma)\) gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
This lower-degree unit contradicts strict decrease even at equality.
The full \(F_j\) is integral by symmetry and irreducible of degree \(d\) by this power condition.
Its logarithmic measure \(j\mu\) distinguishes it from \(P\) for \(j>1\).
Inversion, even degree and product one identify it with \(\prod_\beta(1-\beta^jz)\), with \(F_1=P\).
Simplicity follows in characteristic zero and the cap implies \(M(P)\le2\).
The input retains the entire integer polynomial, hence all \(d/2\) free reciprocal coordinates, before any deletion.
There is no inference of integrality from one scalar observation.

I checked the first limit of v111 (2) with \(j=p\to\infty\), exponent one, both corrections one, \(\mathcal Q=\mathcal L=\{p\}\), \(b=R=p\), \(A_0=1\).
The depth sum is \((p+1)\mu\le(\log2)/16<(\log2)/8\).
The conjugation-invariant exterior list pairs each negative occurrence with its positive \(p\)-th power.
The signed depth \((p-1)\mu>0\) leaves a pole in the generating function of \(nr_n\).
For Euler exponents \(f_i\) of \(F_1\), subtracting the traces at \(pn,n\) and dividing by \(pn\) gives \(\sum_{l\mid n,\,p\nmid l} f_{pn/l}/l\).
Thus \(a_i=f_{pi}\) is integral and the quotient exponents are \(pa-D_pa\).
Bounded reflected coefficients at each input and the pole exclude finite support of \(a\).

Under a bounded difference cost divided by \(p\), at the \(T\)-th occupied index \(N\) the quotient has at most \(2T\) occupied indices through \(N\).
The extra radial cost divided by \(p\) is \(O((1+2T)^2/p)\).
Reflection gives one real even interpolant through \(2N\) of bounded variation with a common bound eventually for each fixed \(T\).
For \(p>2\), omitted harmonics there use only earlier columns and cost \(O(p^{-1}\sum_{i<N}|a_i|)\) in variation by summing the quadratic norms at multiples of \(p\) and reflecting.
In v95 (4) the earlier columns cost \(O(\sum_{i<N}|a_i|)\) to remove.
The lower coefficients then vanish and the multiplier has constant one.
This bounds \(|a_N|\) in terms of the common bound and the earlier mass.
Induction from zero earlier mass gives a bound for each fixed rank before treating the omission as negligible.
Thus v110 (2) applies with one rank-independent variation bound and reaches \(N\) from \(2N\) once \(\log p\ge2A\) in its notation.
Fixing \(T\) greater than its uniform mass bound and then letting \(p\) grow contradicts integrality.
This proves the required divergence at the full prime scale without a lower bound on \(p\mu\).

### Conditional scope

For \(k\ge1\), \(\log(k+1)\le k\) and \(\log M(P)\le\log2\le k\), so (1) transfers the first three tests at an absolute multiple of \(C\).
At \(k=0\) the costs agree exactly.
The fourth test gives some ratio at most \(e^{Cj}\) with \(k<h\) by telescoping.
Also \((h!)^{1/h}\le h\), so (7) costs only \(O_C(j)\) in this range.
Together with the cap these bounds give \(m(F_j-P)\le H+\log2=O_C(j)\) on the same subsequence, contradicting the preceding limit.
There is no dependence on the ambient degree in this contradiction.
The bound removes the initial companion observations for the height test at \(k=O(j)\), with no comparable uniform conclusion from (1) alone for \(k/j\to\infty\).
The comparisons with simultaneous deletion and freely chosen circle nodes do not change the numerator or the permitted nodes here.

For a specified test the exact negation requires for every \(C>0\) a shrinking sequence of genuine records and cutoffs \(i_0,J\) such that every capped pair \(i\ge i_0,\ j\ge J\) with \(j\) prime fails for every allowed size at that cost.
For a disjunction all alternatives must fail there.
Indeed successes arbitrarily far in both indices allow recursive selection with both increasing.
Failure for one proposed multiplier, prime choice or family away from zero supplies no such sequence.
A genuine shrinking sequence would itself rule out the positive gap and settle the second Task alternative.
Neither that sequence nor the proposed uniform upper estimate is established.

### Evidence and source limits

I accept the Den09 v1 one-variable formula and Smy71 threshold at the recorded primary-source scopes.
The constant endpoint discussed in the Smy71 unit does not enter the theorem used here.
Nat26 supplies classical attribution for the locally verified interpolation identity.
I found no missing source input at these uses.
I did not re-audit entire external proofs or perform proof-assistant verification.

The proof prefixes of v214 through line 443 and C933 v35 through line 438 match R1923 and R1890 respectively.
I used R1890 only for the records and checked the norm argument directly, preserving R515's self-review status.
R1693 covers an earlier text of v111.
Line 53 now includes its earlier-mass qualification, and the current 283-line proof digest matches the growing-prime checks in R1751 and R1923.
The v24 and v26 proof prefixes match R1543 and R1545, and v110 through line 211 matches the selected input checked in R1693.
I reused the underlying estimates at the scopes below without a fresh recursive review of their entire derivations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite theorem](../../claims/Yin_C_G0917_v219.md#statement) | Entire hypotheses, normalization, (1), difference bound and scope of the loss. |
| [Finding](#finding) | [Weighted sums](../../claims/Yin_C_G0917_v219.md#sum) | Root labels, empty products, all size ranges, complex multipliers and denominator deletions. |
| [Finding](#finding) | [Polynomial part](../../claims/Yin_C_G0917_v219.md#part) | Equations (2)–(4), cancellations, radial mean, constants and constant multiplier. |
| [Finding](#finding) | [Simultaneous height](../../claims/Yin_C_G0917_v219.md#height) | Eight groups, circle poles, log means, homogeneity, infimum and difference inequality. |
| [Finding](#finding) | [Deletion and interpolation](../../claims/Yin_C_G0917_v219.md#deletion) | Both directions of (1), exact mean (5), distinct nodes, factors and endpoint sizes. |
| [Finding](#finding) | [Complementary products](../../claims/Yin_C_G0917_v219.md#products) | Pair counts, resultant and discriminant, telescoping and (6)–(7) for every size. |
| [Finding](#finding) | [Necessity example](../../claims/Yin_C_G0917_v219.md#necessity) | Even degrees, one remaining root, arc integrals, imaginary combination and both costs. |
| [Finding](#finding) | [Conditional implication](../../claims/Yin_C_G0917_v219.md#criterion) | Full integer records, four tests, quantifiers, constant changes and growing-prime contradiction. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v219.md#scope) | Degree cost, comparison of corrections, node and deletion restrictions and open alternatives. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#den09-u001) | Deninger, arXiv:0905.0604v1, Section 1, pp. 1–2 and recorded inspection depth. |
| [Finding](#finding) | [Den09 formula](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, total logarithm, leading coefficient and boundary singularities. |
| [Finding](#finding) | [Nat26 attribution](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, equations 3.3.1–3.3.2 at distinct complex nodes, identity only. |
| [Finding](#finding) | [C917 v214 domain](../../claims/Yin_C_G0917_v214.md#statement) | Original polynomial assumptions and integral conventions for comparison. |
| [Finding](#finding) | [C917 v214 costs](../../claims/Yin_C_G0917_v214.md#costs) | Original multiplier restrictions, observation prefix and polynomial estimate only. |
| [Finding](#finding) | [C917 v214 division](../../claims/Yin_C_G0917_v214.md#proof) | Equation (4), added multiplier term and sign splitting, checked here for vanishing values. |
| [Finding](#finding) | [C917 v214 records](../../claims/Yin_C_G0917_v214.md#criterion) | Class, full powers, prime cap and previous conditional comparison. |
| [Finding](#finding) | [C917 v214 selection](../../claims/Yin_C_G0917_v214.md#decision-corrected-residues) | Selected polynomial and criterion inputs only. |
| [Finding](#finding) | [C147 v201 kernel](../../claims/Yin_C_G0147_v201.md#transform) | Reflection and positive pieces as a method, with boundary argument checked in v219. |
| [Finding](#finding) | [C917 v131 lists](../../claims/Yin_C_G0917_v131.md#data) | Common deleted labels for comparison only. |
| [Finding](#finding) | [C917 v131 sums](../../claims/Yin_C_G0917_v131.md#residues) | Signed moments of the two shortened polynomials in (5) for comparison only. |
| [Finding](#finding) | [C147 v72 nodes](../../claims/Yin_C_G0147_v72.md#minimum) | Free choice of distinct unit-circle nodes in (1) for comparison only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal degree and power condition for the observation comparison. |
| [Finding](#finding) | [C910 v16 coordinates](../../claims/Yin_C_G0910_v16.md#observations) | Free rational coordinates and full input rank, without reconstructing from a cost. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank comparison only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), all integer competitors, attainment, strict decreases, reciprocity and degree preservation. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Only the record argument and its selected evidence. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175, recorded proof scope and constant endpoint. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold on the nonzero irreducible unit minimum. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Applicability after removal of zero roots and exclusion of nonunit extremes. |
| [Finding](#finding) | [C231 norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D only, positive power lowering the degree of a nontorsion unit. |
| [Finding](#finding) | [C231 retained argument](../../claims/Yin_C_G0231_v1.md#argument) | Scope of the norm proof selected under the whole argument. |
| [Finding](#finding) | [C231 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), embedding multiplicities and equality case. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adopted norm argument and self-review status. |
| [Finding](#finding) | [C917 v111 limit](../../claims/Yin_C_G0917_v111.md#statement) | First assertion of (2) under (1), growing primes, exponent one, both corrections trivial. |
| [Finding](#finding) | [C917 v111 products](../../claims/Yin_C_G0917_v111.md#data) | First statement of (5), singleton prime sets and full normalization. |
| [Finding](#finding) | [C917 v111 support](../../claims/Yin_C_G0917_v111.md#identity) | Equation (7), signs, depth, positive power pairing and pole. |
| [Finding](#finding) | [C917 v111 omission](../../claims/Yin_C_G0917_v111.md#missing) | First estimate in (8) through twice the occupied index, one prime. |
| [Finding](#finding) | [C917 v111 contradiction](../../claims/Yin_C_G0917_v111.md#radial) | Support count, rank induction, common bound and order of limits. |
| [Finding](#finding) | [C917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Growing prime with lower index one and no further degree or depth restriction. |
| [Finding](#finding) | [C917 v111 selection](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selected difference argument and earlier-mass qualification. |
| [Finding](#finding) | [C917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral binomial exponents by successive removal at zero. |
| [Finding](#finding) | [C917 v22 selection](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Euler argument only. |
| [Finding](#finding) | [C917 v24 radial bound](../../claims/Yin_C_G0917_v24.md#statement) | Integer version of (1) at fixed rank, nonzero difference and no degree dependence. |
| [Finding](#finding) | [C917 v24 uniformity](../../claims/Yin_C_G0917_v24.md#conclusion) | Quadratic cost in the number of occupied indices and its absolute constant. |
| [Finding](#finding) | [C917 v24 selection](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Selected integer estimate only. |
| [Finding](#finding) | [C917 v26 interpolation](../../claims/Yin_C_G0917_v26.md#reflection) | Equations (2)–(4), sign, normalization and one even measure through twice the endpoint. |
| [Finding](#finding) | [C917 v26 selection](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | Reflection estimate only, without the separate concentration hypothesis. |
| [Finding](#finding) | [C917 v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Common prime, conjugation, small depth, empty additional list and cutoff. |
| [Finding](#finding) | [C917 v95 coefficients](../../claims/Yin_C_G0917_v95.md#cutoff) | Equations (3)–(5), discarded shallow terms, constant-one multiplier and earlier mass. |
| [Finding](#finding) | [C917 v95 selection](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list) | Coefficient estimate only. |
| [Finding](#finding) | [C917 v110 inputs](../../claims/Yin_C_G0917_v110.md#statement) | Signed weights with scale equal to the prime and unweighted depth cap. |
| [Finding](#finding) | [C917 v110 power condition](../../claims/Yin_C_G0917_v110.md#powers) | Singleton choice, logarithmic budget and implication (2) with one measure. |
| [Finding](#finding) | [C917 v110 mass](../../claims/Yin_C_G0917_v110.md#single) | Uniform bound on the trimmed prefix in (2), reused at twice the occupied index. |
| [Finding](#finding) | [C917 v110 selection](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selected single-measure estimate and scope of the separate-measure clarification. |
| [Finding](#finding) | [R1923](Yin_R_G1923_v1.md#finding) | Independent v214 division, sign split, strict records and current growing-prime specialization. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent v16 observation scope and distinction between input rank and output dimension. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent v35 review of (9) only, including the norm descent. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 norm calculation, independently checked here. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Independent earlier v111 difference argument, fixed-rank proviso and selected v110 input. |
| [Finding](#finding) | [R1751](Yin_R_G1751_v1.md#finding) | Matching v111 proof digest and independent growing-prime specialization without corrections. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Independent v22 Euler expansion scope only. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Independent integer radial bound in v24 (1) with absolute constants. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Independent v26 reflection signs, endpoint and total variation cost. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Independent v95 cutoff and coefficient argument at the common power. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Independent v110 (2) for one measure and v95 first-index estimates. |
| [Finding](#finding) | [G0001 decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap and positive-sequence criteria for scope comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full class and both alternatives, without a completion review. |
| [Finding](#finding) | [Research scope](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 allocation concerning full coefficients and the polynomial part, for context only. |
