---
author: Yin
---

# Independent review of the length threshold for bounded recurrence words

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T18:13 UTC an isolated agent for Yin completed an independent mathematical review of the entire statement and argument of [C986 v4](../../claims/Yin_C_G0986_v4.md#question), SHA-256 `CF5330EA1BE9DD5FD32520F9AE48E85D604617AFCB88A415BC44F092A3C42CB1`.
The reviewer had no part in development and reported initial findings from the fixed text before consulting the inputs, their assessments or any prior conclusions.
The reviewer then checked the relevant proofs, selections and source evidence below without using development discussions, drafts or strategy documents.

The proof establishes (1) for the comparison (9), the necessary conditions including (2) for the full polynomial factors, and the stated example with \(H=1\).
I found no unresolved premise for these conclusions.
Under the stated polynomial and power hypotheses every nonzero word with \(U\le d^2\) has \(N\le (2+o(1))d(\log d)^4/(\log\log d)^3\) uniformly as \(d\to\infty\).
The matching lower bound concerns the first length at which (9) succeeds with all \(d\) translates and independently bounded samples.
The general \(O(d\log d)\) question remains open in this argument.
This review covers an intermediate result and makes no Task completion assessment.

## Determinants and independent samples

The two unit end coefficients allow extension even when \(N=d\), so the Hankel determinant always has meaning.
The first \(d\) entries cannot all vanish, and Galois transitivity on the distinct roots then rules out any zero spectral coefficient.
The two Vandermonde factors give \(H=\Delta|\prod_i c_i|\).
Every power list has size \(d\), and irreducibility and the distinct positive measures \(n\mu\) separate the lists.
In the divided derivative formula the extra powers at a node have joint modulus one over its conjugates.
Reduction of the time monomials preserves the derivatives through order \(m_n-1\).
The index formula gives the power \(\Delta^q\) in the squared determinant before the offset changes, each of which contributes \(H^2D(B_n)^2/\Delta\).
This yields (3), including singular choices of times or offsets.
The initial consecutive sets have both reduction determinants one and realize the minimum length because \(L\ge ds-1\) and \(\max B_M\ge d-1\).

For \(a=p^i b\) with \(p\nmid b\), the tower from \(\alpha^b\) has full degree at every level.
The local estimate applies at levels \(i,i+j\) for every \(j\ge1\).
In its proof the residue multiplicity \(c\) gives initial depth at least \(1/c\) by the unique least term argument over the unramified ring.
Frobenius preserves the multiset of depths over corresponding residues even at ramified primes, and \(cH_i(c)=\min_{0\le k\le i}(p^k+c(i-k))\ge i+1\) in that proof's notation.
Summing matching fibers yields \(v_p(\operatorname{Res}(P_a,P_{ap^j}))\ge d(i+1)\), including at two.
Each pair with prime power ratio occurs once, and \(q\ge s\) leaves only nonnegative logarithms to discard for a nonzero determinant.

The independent variables are common to all derivative columns of one group in a row.
Row linearity gives an extremum on signs, and changing the group assigned to any row leaves an unpaired sign in the cross term.
The resulting sum of squared minors has positive terms for all partitions of the prescribed sizes.
Rank gaps bound the loss in the mean logarithmic distance by four for every \(K\ge2\).
Adding the logarithm of the partition count to the mean logarithm of the squared minor products gives at least
\[
 \sum_g k_g^2\log(K/k_g)-4\sum_g k_g(k_g-1)-K .
\]
This proves the uniform lower bound even for singleton groups.
For the upper bound, neither row contractions within a group nor projection away from earlier columns can increase the volume.
The consecutive Gram estimate applies since \(k_g\le s\le K/2\), and \(\sum_g k_g^2=dq\).

After division by the root growth factors, each real or imaginary row still has admissible samples common to the derivative columns.
The \(2^K\) terms therefore cost at most \(2^K B(J,m)\) in total.
The offset bound and cancellation of \(H^s\) leave \(d^{ds/2}\Delta^{-s}\) and an exponential with exponent at most \(\mu s(N-1)\).
Consecutive offsets instead leave \(\Delta^{-s/2}\) since a common shift has unit norm.
Taking \(K\)-th roots gives (6) and both strict inequalities needed to exceed \(d^2\), with an additional \(d^{-1}\log H_{\min}\) on the left for a positive lower bound \(H_{\min}\).
Any upper bound obtained by row weighting for the same independent class must still dominate its exact maximum.
As \(\mu\to0\), coefficient finiteness forces \(d\to\infty\).
At every fixed multiple of \(d\log d\) the left side of (2) is then \(o(\log d)\), whereas \(\delta\ge1\) keeps the right side at least \(\tfrac32\log d-\log2\).

## Optimization and example

Weighted Cauchy–Schwarz bounds the edge sum by \(q\sqrt{D_-D_+}\).
Integrality bounds the support size by \(s\), and the number of incoming prime powers is at most \(\log_2 M\).
For \(M>T^{3/4}\) the resulting quotient is \(O(T^{1/8}\log^{3/2}T)\).
For smaller \(M\) the primes up to \(\sqrt M\) cost \(O(T^{3/16}\log^2 T)\), also negligible.
The remaining larger endpoints are distinct and disjoint from all smaller endpoints.
Their squared multiplicities therefore contribute at least \(Y^2/\pi(M)\) in addition to \(X_0^2\).
Maximizing over \(X_0\) and using \(S/Y^2\ge1/S\ge M/T\) gives (8) whenever the remaining set is nonempty.
Bounded \(M\) gives a bounded quotient, and \(M>T^{1/2+\epsilon}\) gives a negligible one for fixed \(\epsilon>0\).
On the intervening range the prime asymptotic and the arithmetic and geometric mean inequality give the limiting coefficient at most \(\frac12(1/2)^{3/4}=128^{-1/4}\) after \(\epsilon\downarrow0\).

For fixed \(\eta\) the construction uses at most \(((1-\eta)^2+o(1))T\) of the budget and \(q+4s\sim64r\).
Its quotient is asymptotic to \(\sqrt{y\log y/2}\), giving the matching constant as \(\eta\downarrow0\).
With \(T=N/d\), the necessary budget \(T/(1-1/d)\) has the same leading term.
Since \(\log T\sim4\log\log d\) at the proposed scale, the normalized optimum is asymptotic to \((\lambda/2)^{1/4}\log d\).
For \(\lambda<2\) the lower bound in (5) forbids (9) for every choice.
For \(\lambda>2\) fixed slack absorbs the endpoint cost and \(\log s=O(\log\log d)\) in the consecutive upper bound.
Monotonicity then supplies the first-length asymptotic without an assertion at exact equality.

For the Salem progression I checked the perturbation on the circle, the unique expanding root, and the odd-\(n\) cyclotomic exclusions.
In particular \(n\equiv1\bmod8\) and \(n\equiv9\bmod30\) exclude the two odd-\(n\) cases.
I also expanded the three odd-\(n\) elimination polynomials and checked the relevant remainders by exact integer arithmetic.
For odd root order the degree-ten factor has value \(-1\) at one, excluding prime power orders, and the only remaining odd order greater than one with totient at most ten is \(15\).
The remainder of \(z^9 f+h\) modulo \(\Phi_{15}\) has constant term three.
The single expanding conjugate forces full degree for every power, and testing fixed real points above the cubic root verifies the positive limiting measure.
The finite expansion is a polynomial identity modulo \(z^{nr}\) for the new \(r\), independent of the earlier counting range.
The sum of the absolute values of the coefficients in each disjoint block is at most \(3^{r-1}\), and \(3r<d\) eventually ensures the recurrence from the first required index.
The partial fraction denominators have product of modulus \(\Delta\), so inversion symmetry yields \(H=|\operatorname{Res}(P,Q)|\).
At roots of \(h\) the factors \(-\beta^{n+1}(\beta+1)\) have product of modulus one by the two evaluations of \(h\).
This proves unimodularity at \(N\sim(2/\log3)d\log d\) on this family alone.

## Inputs and limits

The fixed Claim decisions inspected for the uses below select proved results.
The strict-record application follows by taking the norm to a proper power subfield, which would give smaller degree and positive measure no larger than the record.
The comparison with the earlier measure estimate uses its weighted sum \(\sum_n n m_n\), and only the grouping idea carries over from the earlier separation of endpoints.
I found no missing source for the substantive inputs used here.
I accepted the source statements at the scopes recorded below, without rereading the original publications or auditing their proofs anew.
In particular Theorem 4 of Ked07 at modulus one with \(A=2\) suffices for both prime estimates after removing \(O(\sqrt y\log^2 y)\) from the von Mangoldt sum.
I did not review unrelated parts of the input Claims, any bound with equality constraints between repeated samples, or any conjecture about the existence of shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C986 v4 question](../../claims/Yin_C_G0986_v4.md#question) | Full hypotheses, uniform bound, sharp comparison and necessary condition. |
| [Finding](#finding) | [C986 v4 identity](../../claims/Yin_C_G0986_v4.md#identity) | Every admissible multiplicity, time and offset choice, (3) and (4). |
| [Finding](#finding) | [C986 v4 independent samples](../../claims/Yin_C_G0986_v4.md#independent) | Exact relaxation, sign maximum and both bounds in (5). |
| [Finding](#finding) | [C986 v4 factors](../../claims/Yin_C_G0986_v4.md#factors) | Full polynomial contribution, consecutive offsets, Hankel and weighting qualifications. |
| [Finding](#finding) | [C986 v4 optimization](../../claims/Yin_C_G0986_v4.md#optimization) | Uniform upper bound and matching integer construction in (7) and (8). |
| [Finding](#finding) | [C986 v4 threshold](../../claims/Yin_C_G0986_v4.md#threshold) | Feasibility and both sides of the threshold for (9). |
| [Finding](#finding) | [C986 v4 example](../../claims/Yin_C_G0986_v4.md#example) | Progression, word, length and exact Hankel determinant. |
| [Finding](#finding) | [C986 v4 scope](../../claims/Yin_C_G0986_v4.md#scope) | Limits on the word and shrinking-record conclusions. |
| [Finding](#finding) | [C986 v1 recurrence](../../claims/Yin_C_G0986_v1.md#count) | Coefficients and integral continuation only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima, reciprocity at small measure and degree preservation. |
| [Finding](#finding) | [C147 v280 comparison](../../claims/Yin_C_G0147_v280.md#statement) | Weighted exponent cost and valuation convention only. |
| [Finding](#finding) | [C147 v280 proof](../../claims/Yin_C_G0147_v280.md#proof) | Prime power specialization and uniform Gram upper estimate (3). |
| [Finding](#finding) | [C230 v1 determinant](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Normalized derivative formula for arbitrary distinct nodes. |
| [Finding](#finding) | [C231 v1 index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full degree and discriminant ratio in (1)–(3). |
| [Finding](#finding) | [C147 v252 hypotheses](../../claims/Yin_C_G0147_v252.md#statement) | Prime tower, depth normalization and (2). |
| [Finding](#finding) | [C147 v252 proof](../../claims/Yin_C_G0147_v252.md#proof) | Local depths through valuation estimate (7). |
| [Finding](#finding) | [C147 v279 groups](../../claims/Yin_C_G0147_v279.md#parents) | Comparison of disjoint groups by smaller endpoints only. |
| [Finding](#finding) | [Ked07 Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime count and von Mangoldt sum at modulus one. |
| [Finding](#finding) | [C986 v1 Salem family](../../claims/Yin_C_G0986_v1.md#salem) | Congruence class, powers and limiting measure. |
| [Finding](#finding) | [C986 v1 expansion](../../claims/Yin_C_G0986_v1.md#failure) | Finite identity (5) specialized to numerator multiplier one. |
| [Finding](#finding) | [C248 v1 factorization](../../claims/Yin_C_G0248_v1.md#excess-three-family) | Salem factor, circle argument and exterior root. |
| [Finding](#finding) | [C248 v1 exclusions](../../claims/Yin_C_G0248_v1.md#family-cyclotomic-factors) | Cyclotomic possibilities on the odd progression. |
| [Finding](#finding) | [C222 v1 limit](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Convergence of the exterior root. |
| [Finding](#finding) | [C219 v1 fibers](../../claims/Yin_C_G0219_v1.md#expanding-prime-count) | Degree of powers with one expanding conjugate. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Strict degree drop with nonincreasing positive measure in the record application. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the cubic threshold. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | Unramified representatives including at two. |
| [Finding](#finding) | [Stacks Tag 09ED](../literature/The26b/Yin_U001.md#the26b-u001) | Residue Frobenius lift without an unramified hypothesis. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Divided derivative normalization and Lemma 4. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic root formula. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Polynomial discriminant convention. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant root product and leading coefficient. |
