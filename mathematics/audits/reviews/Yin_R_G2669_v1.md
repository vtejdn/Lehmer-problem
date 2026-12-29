---
author: Yin
---

# Independent review of the rank and cost of finite sets of rotations

<a id="finding"></a>
## The determinant, the component count and the minimum cost

At 2026-12-29T13:03 UTC I found the full [statement and proof of G0979 v2](../../claims/Yin_C_G0979_v2.md#statement) valid at SHA-256 `69CDB5C10C629F6A7E4EE0D50C93D6AE336D64CE48B99BA36782AB88EF80753F`.
I worked for Sheng Yin as an isolated reviewing agent outside proof development.
I read the candidate and the necessary mathematical inputs without drafts, development discussions, author defenses or prior verdicts on the argument.
I reported my first findings before consulting the selected decisions and reviews of the inputs.

### Concentration in a small number of classes

Every column is nonzero, and in a minimal dependence deleting any column leaves an independent list.
Scaling the coefficient rows preserves rank, so the first \(s-1\) columns admit a fixed nonsingular minor on support exponents.
The determinant with last row indexed by \(n\) vanishes even if \(n\) repeats one of these exponents.
Its terms using the last entry of that row sum to the fixed minor times \(\zeta_s^n\), which never vanishes.

The \(p\)-part of the order of \(\zeta_s/\zeta_j\) is \(p^{a-v_p(u_s-u_j)}\) under the separation hypothesis.
For \(p\nmid m\), a primitive \(m\)-th root times \(\omega\) generates the field of \(mp^a\)-th roots since the two orders are coprime.
Dividing the two rational degrees gives \(\varphi(mp^a)/\varphi(m)=\varphi(p^a)\), so the minimal polynomial over \(K\) is \(\Phi_{p^a}\).
The determinant polynomial has coefficients in \(K\) for each fixed \(n\), even though the factors \(\eta_j^n\) can vary.
The quotient by \(\Phi_{p^a}\) has degree less than \(p^{a-1}\) if nonzero.
Each nonzero quotient coefficient therefore produces a disjoint block of \(p\) exponents congruent modulo \(p^{a-1}\).
Their values cancel at \(\omega\) by the geometric sum.
For \(p>s!\) even one block is impossible, so the terms in each exponent class modulo \(p^a\) sum to zero.

Some group has nonzero subtotal from the last column and must contain a term from another column.
If the same pair of permutations works at \(n,n'\), subtraction gives \(p^{a-e}\mid (u_s-u_j)(n-n')\).
Since \(v_p(u_s-u_j)\le a-b\), this forces \(p^{b-e}\mid n-n'\), including the vacuous case \(b=e=1\).
The pairs are drawn from a fixed set of size at most \((s!)^2\), independent of \(n\).

### Uniformity and rank

The stabilizer embeds as a set into the finite orbit of one nonzero root by evaluation there.
As a subgroup of order \(t\) it equals \(\mu_t\).
The bound on the number of classes allows \(k=((r+1)!)^2\) in G0979 v1 for every \(2\le s\le r+1\).
Removing a monomial shifts the support, and below \(\delta_k<\log 2\) the first nonzero integer coefficient is a unit by the root formula.
Thus v1 gives \(d\mid Q\) with \(Q/d\le H_k\) and equal multiplicities on \(\mu_d\)-orbits, also for the original polynomial.
It follows that \(d\mid t\) and \(Q\mid t\operatorname{lcm}(1,\ldots,H_k)\).
The factor \(\operatorname{lcm}(1,\ldots,(r+1)!)\) supplies the extra \(p\) whenever \(e=1\), even if \(p\) already divides the preceding product.
This proves \(p^b\mid B_r t\) with \(B_r,\epsilon_r\) depending only on \(r\).

A singleton component after powering would separate its column from each other one at \(b=v_p(B_r t)+1\), contradicting that divisibility.
The count uses column indices even for equal powers.
In any list of rank \(u\le r\), a minimal dependence has size at most \(u+1\).
One representative per component is therefore independent.
For a list of distinct powers of size greater than one, some prime separates a pair, giving \(v\ge2\) classes.
A basis in any one class together with one representative from each other class is independent since a minimal dependence would contain one of those other representatives as a singleton.
Consequently \(v\le u\) and each class has rank at most \(u-v+1<u\).
This excludes a split at rank one and gives \(v2^{u-v}\le2^{u-1}\) by induction since \(v\le2^{v-1}\).
Each power has at most \(B_r t\) preimages, proving both bounds in (1).

All roots of \(P\) are assumed nonzero and nontorsion.
Any nonidentity rotation carrying one to another contradicts the ratio hypothesis.
The permitted sign, power of \(z\) and cyclotomic factors preserve this multiset and the measure, so \(t=1\) uniformly.
For each fixed \(r\), eventually \(\mu<\epsilon_r\) and the set size exceeds \(2^{r-1}B_r\) along the indicated sequences.
The singleton argument also excludes every dependence of size at most \(r+1\) under component injectivity, without assuming a rank bound on the whole list.
On a shrinking strict record sequence the monic irreducible unit minima have positive measure and hence no torsion root.
Two conjugates differing by a torsion factor would give a lower degree at the same measure by the class compression in G0901 v163.

### Cost and endpoints

For \(j\ge1\) a common multiple of the orders in \(A\) is admissible for \(g_j\).
For every positive \(a\), distinct roots of \(P\) have distinct \(a\)-th powers, so the completion construction applies even at \(a=1\).
Each factor contributes \(a\) simple roots of modulus \(|\alpha|\), and repetition of \(\alpha\) repeats its entire orbit.
Integrality and Galois invariance give \(L_a\in\mathbb Z[z^a]\), monic division gives \(P\mid L_a\), and the root formula gives \(m(L_a)=a\mu\).
Its rotations depend only on \(\zeta^a\), proving admissibility at \(a=g_r(A)\).

For each admissible multiple the full \(\mu_t\)-orbits forced by its stabilizer are disjoint for distinct roots of \(P\).
This gives \(L_t\mid F\) with the required multiplicities and an integral quotient, so \(m(F)\ge t\mu\).
Below the threshold, (1) gives \(B_r t\ge g_{2^{r-1}}(A)\ge |A|/2^{r-1}\) by counting fibers.
Above or at the threshold the first entry of the minimum suffices.
In a coset of the \(p\)-primary subgroup, ratios remain \(p\)-primary after any power, so the component distinguishes the powered values.
When \(p\nmid B_r\), raising those ratios to \(B_r\) has trivial kernel.
Hence \(|A^t|\le r\) below the threshold, giving \(t\ge g_r(A)\).
The sharpened lower bound meets the constructed upper bound throughout \(g_r(A)\mu\le\epsilon_r\), including equality.
For \(A=\mu_q\) the small-measure lower bound is \(q\mu/(2^{r-1}B_r)\), and \(L_q\) has rank one and cost \(q\mu\).
Multiplication of the whole list by a common nonzero polynomial is injective and preserves its rank.

### Inputs and limits

I found the source evidence adequate for these uses.
I checked the selected proofs and independent findings below at the invoked interfaces.
The texts of G0979 v1 and G0972 v8 before assessment history, with LF endings and a single final LF, match the digests in R2668 and R2642.
I used only the orbit construction from G0972 v8, which requires no two-class hypothesis.
I relied on the earlier findings for the underlying theorems without repeating their full proofs.

I accepted Milne's rational degree formula from Chapter 5, Lemma 5.9 and Theorem 5.10, at \(m\) and \(mp^a\) in characteristic zero.
The relative degree follows by the tower law above.
Deninger's Section 1 convention gives total logarithmic measure against Haar probability.
Hayman's centered Jensen formula (1.2) applies after removal of any initial monomial and includes boundary zeros.
I used the recorded source inspections without reopening the publications or auditing the original proofs.
This review covers the intermediate claim only and gives no bound for independently chosen column factors or proof of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0979_v2.md#statement) | Stabilizer, all quantifiers of (1), components, multiplicities, strict records, padding and injectivity. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0979_v2.md#minor) | Fixed rows, cyclotomic extension, both groupings, valuation loss and uniform count in (2). |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0979_v2.md#rank) | Constants, normalization, divisibility, minimal dependence, component representatives, induction and fibers. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0979_v2.md#cost) | Nonemptiness, orbit multiplicity, (3), threshold endpoints, cosets, full groups and common factors. |
| [Finding](#finding) | [Bounded index](../../claims/Yin_C_G0979_v1.md#statement) | Fixed class count, arbitrary modulus, unit normalization and nonzero nontorsion root orbits. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0901_v163.md#rows) | Strict improvements, irreducible unit minima and simultaneous separation under powers. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0972_v8.md#cost) | Construction, integrality, divisibility, multiplicity and measure of the orbit product. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability arclength, monomials and root formula. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, formula (1.2), including boundary zeros. |
| [Finding](#finding) | [Degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Rational cyclotomic degrees at the coprime product and its prime-to-\(p\) part. |
| [Finding](#finding) | [Moduli decision](../../claims/Yin_C_G0979_v1.md#decision-moduli) | Selected uniform factorization and orbit conclusion. |
| [Finding](#finding) | [Records decision](../../claims/Yin_C_G0901_v163.md#decision-two-point-test-on-adjacent-record-degrees) | Selected record and power properties. |
| [Finding](#finding) | [Completion decision](../../claims/Yin_C_G0972_v8.md#decision-classes) | Selected proof of the completion construction. |
| [Finding](#finding) | [R2668](Yin_R_G2668_v1.md#finding) | Independent coverage of the bounded index and normalization at arbitrary moduli. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Independent coverage of strict records and class compression. |
| [Finding](#finding) | [R2642](Yin_R_G2642_v1.md#finding) | Independent coverage of the orbit product and repeated roots. |
