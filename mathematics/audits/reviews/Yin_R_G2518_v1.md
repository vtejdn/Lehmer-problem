---
author: Yin
---

# Compatible changes of target at adjacent dyadic powers

<a id="finding"></a>
## Independent review of the complete argument

At 2026-12-28T13:42 UTC I found the [current mathematical text](../../claims/Yin_C_G0917_v22.md#statement) sound, including the comparison with denominators, both Euler assertions and the conditional implication for the unrestricted gap.
Yin is the record author.
I reviewed the argument as a separate Codex agent with no role in its development or repair.
I formed and reported my initial findings from the text and necessary mathematical inputs before consulting assessment histories, [the earlier finding](Yin_R_G1522_v1.md#finding) or reviews of the dependencies.
I received no development discussion or defense.
The reviewed text precedes the heading `## Assessment history` and includes the author header.
With LF line endings, trailing whitespace removed and one final LF, the 13,064 UTF-8 bytes have SHA-256 `56025c284702df471c7ebfbf912f0a96ff3e5c7e59aaa22de9c698bf2b118e16`.
The findings below apply directly to those bytes, independently of the earlier text states.

### Coefficient and denominator estimates

The circle integral gives total logarithmic measure with probability arclength.
After removing the monomial of order \(k\), Jensen gives the logarithm of the first coefficient modulus plus the nonnegative interior zero sum, with \(-ks\) on restoring the monomial at radius \(e^{-s}\).
Circle zeros have zero weight and integrable logarithms.
The maximum of two moduli has integrable logarithm whenever one entry is a nonzero polynomial.
The mean logarithm of a nonzero integral coefficient over all embeddings is nonnegative by its norm, and every embedding extends equally often.
Zero costs for identically zero forms enter only the sums of costs.

In the first inequality of G0917 v5, take the dilated \(Y^\sigma,X^\sigma\) in that order.
Padding either list with zero bases adds unit factors, even when one polynomial is constant.
Reflection makes the boundary factors have constant modulus, so Parseval bounds their differentiated contribution after division by \(g\) by \(e^{M'}\), with \(M'=m_{1/g}(X^\sigma)+m_{1/g}(Y^\sigma)\).
The weights \(1-j/g\) on the other contribution form a Fejér mean with norm at most \(e^{M'}\).
The positive Fourier coefficients of the boundary logarithmic difference give half the analytic coefficients, including circle roots by square summability of \(1/k\).
Its absolute integral is \(2h_{1/g}-M'\), which yields the correction \(4h_{1/g}-2M'\).
Since \(M'\ge0\), \(\mathbb E M'\le M\) and scaling multiplies the first discrepancy by \(e^{-1}\), arithmetic-geometric averaging gives (4) before clearing any denominator.

I checked the comparison (5) of G0917 v20 through both order cases.
For a nonconstant meromorphic map past the closed disk, the fibers there are finite and the spherical boundary length is finite.
The Ahlfors bound for either fixed triple counts distinct interior preimages with coefficient one for area divided by \(4\pi\).
The squared boundary length is at most \(8\pi^2 r S'(r)\), so integration of \(S'/(S-n)^2\) above the enlarged count \(n\) gives the additive loss \(O(1/\log(1+\eta))\).
Constant maps have zero area.
Factoring common zeros adds the smaller order to the Riesz mass of the logarithmic Euclidean norm.
When all six entries are nonzero functions, using the third value \(-1\) for each row bounds its potential loss in terms of row zeros and an absolute constant.
The Green kernel on the inner quarter disk has area integral \(O(d^2)\) for disk radius \(d\), by the bound \(\log(8d/|z-w|)\).
At a point of bounded combined loss, two entries in each normalized row have modulus at least half the row maximum.
Distinct indices can therefore be used in a large cross-product.
Jensen on the disk of radius \(2d\) about that point gives weight at least \(\log(8/5)\) on the original disk.
Only the other two areas need determinant counts.

Under \(z\mapsto z^h\), the order becomes \(hJ\) and each nonzero root has \(h\) lifts of weight divided by \(h\) at depth \(s/h\).
This permits the central tail bound for each fixed input while preserving \(Js\).
The upper and lower disk weights in (15)–(16) of v20 differ from the desired comparison by a factor tending to one for the determinant count.
The larger disks for row zeros incur only an absolute factor.
On deep disks free of denominator zeros, the Poisson extension majorizes both logarithms by reflection, also with complex coefficients and common boundary zeros.
The angular and embedding mean of the sum of the nonnegative losses is at most \(W(s)\).
The fraction of bad centers is therefore at most \(\min(1,16W(s)/(Jt))\), costing \(O_\eta(1+\log(2+W(s)))\) on integrating against \(dt/t\) from \(16/J\).
On good disks the Harnack factor three leaves exponent \(9/32-\eta>1/4\) in the Schwarz bound, so the area decays as \(O(e^{-Jt/2})\) by Cauchy's estimate.
The shallow contribution is \(O_\eta(1+\log(1/(Js)))\).

Proportional nonzero constant rows give matching orders truncated at \(J\).
An entry of order at least \(J/2\) in one row gives such an entry in both, allowing the remaining coordinate to supply the third value for each row quotient.
An identically zero entry leaves the other member of the pair alone.
Otherwise removing the shared monomials costs less than \(J/2\) in each pair.
The three Jensen bounds for the common determinant then divide the leading count by three.
The resulting coefficient \(2(1+O(\eta))/3\) permits absorption of the logarithmic error and geometric iteration from \(s=1/J\), since \(W(0)\) is finite for each tuple and the iterated additive costs grow at most linearly in the iteration index.
All arithmetic lower bounds use nonzero integral norms, so the comparison applies over any number field.

Removing the common monomial of \(U,V\) preserves the costs and makes each cleared row nonzero at zero.
Their minor \(d_1d_2UV(X-Y)\) has order \(J=g+k\), for the new \(k=\operatorname{ord}_0(UV)\).
Radial monotonicity allows passage from \(1/g\) to \(1/J\), and subtracting the mean of the common factor costs at most \(k/J-\log(d_1d_2)\).
For \(\ell=\log(d_1d_2)\) and \(w=\sum_i\mathcal M_K(W_i)\), integrality gives \(w\ge-\ell\) even if one form vanishes.
Clearing adds at most \(3\ell\) to the six costs.
Twice the expression on the right of (3) minus \(1+S\) equals \(1+M+w+\ell\ge1\).
This verifies the claimed logarithmic loss.

### Compatibility and Euler products

Symmetry gives \(F_j\in\mathbb Z[z]\), and the full list contributes \(j\mu\) also after any conjugate rotation.
Every embedding extends to the torsion factors and preserves their zero measures.
The squaring map on each coefficient has the form \(x_i^2+2Q_i(x)\) with integral \(Q_i\).
It fixes integral vectors modulo two and gains one digit on congruences of positive depth.
The initial congruence and \(t\) iterations give \(2a\), unchanged by reversal.
For \(a>1\) the scaled binomial coefficient at \(m\ge1\) has valuation \(m-v_2(m!)\ge1\) at two.
At odd primes the recursion divides by a unit.
Uniqueness of the rational constant-one root gives one integral series \(G\), the inverse of the adjacent ratio root in G0858 v4.
For \(a=1\) take the original quotient.
Independent polynomial powers in (1) suffice even if their roots are initially taken over a larger field, since normalizing the constant term gives torsion products with integral coefficients and the root recursion puts those coefficients in \(K\).

At modulus \(\rho^{-b}<\rho^{-a}<1\) no torsion factor or level \(a\) factor cancels a pole from \(F_b\).
Cancellation by the twist would identify two distinct conjugates after taking power \(b\,\operatorname{ord}(\xi)\), impossible by degree preservation and \(\xi\ne1\).
Thus the integral series \(HG/G(\xi z)\) has a first nonconstant coefficient \(\gamma\).
Raising to power \(a\) and multiplying the difference from one by \(Y\) gives \(c=a\gamma\), whence \(N_K(c)\ge a\).
With \(M=2(a+b)\mu\), (3) implies (2) with an absolute constant, and \(a\mu\le C\) gives the asserted positive linear coefficient depending only on \(C\).
This is an estimate on the simultaneous embedding average.

For integer coefficients, removing successive factors determines the Euler exponents uniquely by the negative residual coefficient, also for negative exponents.
Recursion puts the coefficients of a constant-one root over \(\mathcal O_K\) in \(\mathbb Q\), hence in \(\mathcal O_K\cap\mathbb Q=\mathbb Z\).
Multiplying all exponents by \(a\) proves necessity, and dividing them proves sufficiency.
For any finite \(m\), the truncation \(Q=D_+/D_-\) agrees with \(G\) modulo \(z^{m+1}\).
The rotated factors still split into torsion factors and have coefficients in \(\mathcal O_K\).
Choosing \(H=Q(\xi z)/Q(z)\) gives exact compatibility and cancels all nonconstant terms through degree \(m\), while the surviving pole excludes cancellation at every order.

### The conditional criterion

At \(\xi=-1\), the indicated choice gives \(H=B/A\), \(T_a=0\) and \(T_b=D_{A,B}\ne0\) by the same pole argument.
The first two costs sum to \(2a\mu\).
Consequently (6) holds uniformly over both products, including empty products and arbitrary common factors.

If the gap fails, removing zero roots and factoring below multiplicative measure two gives a positive-measure unit factor.
Under a degree drop the relative norm preserves units and divides the positive logarithmic measure by the index of the field generated by the norm in the smaller field.
Indeed all extensions of each smaller-field embedding give the same modulus of the initial unit, and the norm multiplies those moduli.
Degree strictly decreases, so the descent terminates.
Smyth's theorem applies eventually at multiplicative measure strictly below the real root greater than one of \(x^3-x-1\).
Thus the endpoint minima satisfy all the sequence hypotheses.
For each fixed \(u>0\), choosing the least dyadic \(a\) with \(a\mu\ge u\) gives \(u\le a\mu<2u\) eventually and \(a\to\infty\), hence
\[
  \inf_{A,B} m(D_{A,B})/a \ \ge\ c e^{-12u}-(1+2u)/a
\]
for an absolute \(c>0\).
No attainment is necessary.
This contradicts (7) on even one subsequence of the selected sequence, and the four-cost variant follows from (2) in the same window.
Neither required upper bound is supplied.
With unrestricted multipliers \(F_j^\xi,-F_j\) both forms vanish at cost \(2j\mu\) per row and the ratio change is \((G(\xi z)/G(z))^a\).
These multipliers have nontorsion factors, so the extension to arbitrary torsion products without (1) remains undecided.

### Sources and limits

I found adequate source evidence for the uses above.
I used the source records listed below for the total measure, centered Jensen formula and strict reciprocal implication.
For Ahlfors (1935), §21, (B₁), p. 181, I used the [recorded verification](Yin_R_G1514_v1.md#finding) of the area convention and the disk formulation in Zhang v1, Theorem A, and Lin, Chen and Zhang v2, Theorem 1.3.
The same record and G0345 v904 identify the Riesz and Jensen formulas in Cherry and Eremenko v2, §3, Theorems 3.1–3.2.
I checked the local applications with \(\Delta/(2\pi)\) for Riesz mass.
[Mazur and Petrenko, Theorem 1.1(ii), p. 184](Yin_R_G0562_v206.md#uniform-radical-bound) with exponent parameter \(t+1\) and [Pomerat and Straub v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](Yin_R_G1497_v1.md#finding) with witness one supply attribution for steps verified locally.
I used recorded inspections of those editions without reopening the originals or auditing their full proofs.
The review covers the current intermediate argument and the input portions below.
It excludes unrelated results in the cited works, formal verification and completion of the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Dyadic targets](../../claims/Yin_C_G0917_v22.md#statement) | Full hypotheses, (1)–(2), order and field uniformity, independent powers and bounded window. |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G0917_v22.md#comparison) | All of (3)–(4), unequal degrees, arbitrary shifts, clearing and zero forms. |
| [Finding](#finding) | [Integral radical](../../claims/Yin_C_G0917_v22.md#power) | Modulus, extraction, (5), pole and norm arguments giving (2). |
| [Finding](#finding) | [Euler products](../../claims/Yin_C_G0917_v22.md#euler) | Both directions over integer series and cancellation to every prescribed finite order. |
| [Finding](#finding) | [Single determinant](../../claims/Yin_C_G0917_v22.md#criterion) | All products in (6), subsequence quantifiers in (7), four costs and the final example. |
| [Finding](#finding) | [Fixed targets](../../claims/Yin_C_G0917_v20.md#statement) | Comparison with common multipliers, cost conventions and embeddings. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1), including zero bases after scaling. |
| [Finding](#finding) | [Integral triples](../../claims/Yin_C_G0917_v20.md#determinant) | Jensen, row hypotheses and (5) over arbitrary number fields. |
| [Finding](#finding) | [Area normalization](../../claims/Yin_C_G0917_v20.md#ahlfors) | Meromorphic disk hypotheses, common atoms and coefficient one in (6)–(7). |
| [Finding](#finding) | [Local selection](../../claims/Yin_C_G0917_v20.md#local) | Green potential and saving one of three counts in (8)–(9). |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0917_v20.md#radial) | Conditions for (10)–(12) and constants for both applications. |
| [Finding](#finding) | [Central disks](../../claims/Yin_C_G0917_v20.md#center) | Common zeros, substitutions, weighted counts and central tail. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0917_v20.md#averaging) | Both kernel estimates and integration of nonnegative measures. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Zeros, averaged losses, bad fractions and exponential decay. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0917_v20.md#orders) | High and zero entries, Jensen divisor three and uniform contraction. |
| [Finding](#finding) | [Green kernel](../../claims/Yin_C_G0345_v904.md#area) | Harmonic subtraction, Riesz convention and integral bound. |
| [Finding](#finding) | [Poisson denominator](../../claims/Yin_C_G0147_v199.md#separation) | Majorization after dilation for complex polynomials, including circle zeros. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Full powers in (3) and small-measure reduction. |
| [Finding](#finding) | [Coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Positive congruence depth under squaring. |
| [Finding](#finding) | [Matrix comparison](../../claims/Yin_C_G0345_v206.md#congruence) | Integral companion matrix, prime two, power parameter and reversal. |
| [Finding](#finding) | [Root criterion](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, prime-local integrality and rational uniqueness. |
| [Finding](#finding) | [Dyadic levels](../../claims/Yin_C_G0858_v4.md#construction) | Adjacent powers and inversion of the constant-one ratio root. |
| [Finding](#finding) | [Euler recursion](../../claims/Yin_C_G0904_v176.md#integrality) | Successive removal of integral binomial factors only. |
| [Finding](#finding) | [Degree descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Measure, unit preservation and termination in (17)–(19). |
| [Finding](#finding) | [Circle mean](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization and one-variable product formula. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) with monomials removed and circle zeros allowed. |
| [Finding](#finding) | [Nonreciprocal gap](../literature/Smy08/Yin_U002.md#smy08-u002) | Section 5.1, (15) at the descended unit. |
| [Finding](#finding) | [Primary theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the theorem on p. 169. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Positive-gap alternative and its domain for the conditional implication only. |
| [Finding](#finding) | [Disk source checks](Yin_R_G1514_v1.md#finding) | Recorded inspections of the area inequality and Riesz formulas. |
| [Finding](#finding) | [Matrix attribution](Yin_R_G0562_v206.md#uniform-radical-bound) | Source verification of the congruence of Mazur and Petrenko. |
| [Finding](#finding) | [Extraction attribution](Yin_R_G1497_v1.md#finding) | Source verification of the integral root criterion. |
| [Finding](#finding) | [Prior review](Yin_R_G1522_v1.md#finding) | Earlier input descriptions and stated scope consulted after the initial finding. |
