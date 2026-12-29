---
author: Yin
---

# Short integral multiples of degree records and the simultaneous divisibility bounds

<a id="finding"></a>
## Independent review of the full argument

At 2026-12-29T00:57 UTC I found the full mathematical argument of [C147 v300](../../claims/Yin_C_G0147_v300.md#origin) valid at its stated conditional scope.
The reviewed file before assessment had SHA-256 `DA9053579F82B8BE92585B1A39125F1A067EE508285C015B42BF055A29D69AF8`.
Sheng Yin is the human record author.
I was the isolated reviewing agent and took no part in developing the argument.
I formed and reported my initial findings from the candidate and the necessary mathematical inputs before consulting assessment decisions and earlier findings.
I then checked the relevant bindings, source evidence and comparison scopes.
I received no proposer discussion or defense.

### The records and the degree range

At bounded degree the coefficient bounds at multiplicative measure at most two give a finite set containing the constant two.
Thus failure of the unrestricted gap forces arbitrarily late strict decreases to zero.
At a strict decrease below \(\log 2\), the leading coefficient and content have modulus one, a zero root is removable and the nonzero constant coefficient has modulus less than two.
Additivity precludes a proper factorization, since a positive factor of smaller degree would contradict strict decrease.
After a sign choice this gives a monic irreducible unit polynomial, reciprocal on the tail by Smyth's strict threshold.
Its root \(\alpha\) is nonzero and nontorsion.
For \(L=\mathbb Q(\alpha^n)\subseteq K=\mathbb Q(\alpha)\), all extensions of an embedding of \(L\) give the same modulus on \(\alpha\).
Hence \(\gamma=\mathrm N_{K/L}\alpha\) satisfies \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) by the root product.
A proper subfield would give a positive competitor of smaller degree even if the two measures were equal.
This confirms the degree assertion for every positive power used in the tests.

Voutier's lower bound concerns \(d h(\alpha)=\mu\) at the actual degree of each strict record.
It forces \(\mu(d)(\log d)^3>(\log\log d)^3/4\) on the tail, so each nonempty tail has a minimizer.
For \(n\ge d\) the last strict decrease through \(n\) lies in the same tail, and increasing \(n\) on a plateau can only increase the product.
This proves the claimed bound simultaneously for all such \(n\), including ties.
Degrees below \(d\) already have the lower bound \(\mu\).
Here \(\log N=\log d+2\log k=(1+o(1))\log d\), so the asymptotic comparison applies over the entire required range.

### The lattice and the number of short vectors

The Taylor matrix uses \(\binom ij\alpha^{i-j}\) for \(i\ge j\) and zero otherwise.
Distinctness of the roots makes the first \(dk\) columns invertible by divisibility.
The square of their determinant is a nonzero rational algebraic integer because the Galois action permutes whole row blocks.
The graph map \(T=-A_0^{-1}A_1\) is real by conjugation and uniqueness.
The last \(r\) coordinates of the shifts form a triangular integer matrix with diagonal entries one, so the lattice in this graph projects onto all of \(\mathbb Z^r\) with no index loss.
Taking either Schur complement in the matrix with identity diagonal blocks and off-diagonal blocks \(T,-T^*\) gives \(\det(I+T^*T)=\det(I+TT^*)\).
Thus the squared covolume is \(\det(AA^*)/|\det A_0|^2\).
Orthogonalizing the rows can only shorten them, giving Hadamard's bound for this positive definite Gram matrix.
Each row has at most \(N\) entries bounded by \(N^j\max(1,|\alpha|)^N\).
Summing \(j+1/2\) gives \(k^2/2\) per root, while the root terms sum to \(kN\mu\).

Minkowski's bound in the real span applies to its Euclidean unit ball, which contains the cube of side \(2/\sqrt r\) in orthonormal coordinates.
Using \(r=dk(k-1)\) gives the stated mean log bound since \(kN/r=k+k/(k-1)\).
For every nonzero lattice vector, orthogonality of the circle monomials gives \(\int |F|^2=\|F\|_2^2\) for the coefficient norm.
The logarithm is integrable even at circle zeros, so concavity gives \(\log\|F\|_2\ge m(F)=k\mu+m(Q)\ge k\mu\).
The excesses of the logarithmic minima are therefore nonnegative.
At least \(h=\lfloor r/2\rfloor\) independent vectors have excess at most twice the displayed upper bound on the mean excess.
After conversion to coefficient length the excess is at most
\[
 \log r+\left(\frac{k}{k-1}+\frac12\right)\log N
              +\frac{2k}{k-1}\mu\ \le\ 6\log N
\]
for large \(d\), since \(r<N,\ k\ge2,\ \mu\le\log 2\).
For \(g=\log|F|-k\mu\), the pointwise upper bound yields \(\int g_+\le E\), and \(\int g=m(Q)\ge0\) gives \(m(Q)\le E\) and \(\int|g|\le2E\).
The identity with the logarithms in (1) holds almost everywhere.
Every positive-measure factor costs at least \(\mu(\log d/\log N)^3\), including repeated copies of \(P\) and any prime content counted as a constant factor.
Thus \(B=O((\log d)^4/(\log\log d)^3)=o(k)\), with no corresponding count of cyclotomic factors.

### Simultaneous tests and their limits

For any one of the nonzero short multiples and any admissible \(R\), the first nonzero Taylor coefficient at a root \(\beta\) is the displayed product at order \(s_R\), also for \(s_R=0\).
Separability and coprimality ensure that the derivative and residual cofactor products over the orbit are nonzero integers.
The remaining absolute product is \(|\operatorname{Res}(P,R)|^k\).
Bounding each binomial coefficient by \(N^{s_R}\) and multiplying over the orbit gives
\[
 k\log|\operatorname{Res}(P,R)|
 \le b_R(k\mu+E+s_R\log N)+N m(R).
\]
This gives the claimed ceiling including the zero and negative score cases.
All tests hold on the same vectors.
Additivity and (2) give the first two sums for every finite family of distinct tests.
The product of the required powers has degree \(D=\sum_R b_Ru_R<r\) since it divides a nonzero cofactor of degree below \(r\).
Its multiples of degree below \(r\) have dimension \(r-D\), and cancellation of \(P^k\) preserves independence, giving \(h\le r-D\).

For the full \(p\)-th power polynomial the degree is \(d\), and the measure \(p\mu\) excludes equality with \(P\).
The elementary symmetric functions of the powered roots reduce modulo \(p\) to the \(p\)-th powers of the original integral symmetric functions, hence to those functions themselves.
For irreducible \(P(X^p)\) with \(p<k^2\) the degree is \(dp<N\) and the root product gives measure \(\mu\).
Here Frobenius gives \(P(X^p)\equiv P(X)^p\bmod p\).
Both congruences give divisibility by \(p\) at each original root, hence a guaranteed factor \(p^d\) in the nonzero resultant.
The normalized lower bounds \(\log p\) and \((\log p)/p\) fall short of the respective charges \(kp\mu\) and \(k\mu/p\), uniformly in the stated ranges since \((\log p)/p\) is bounded and \(k\mu/\log(k^2)\to\infty\).
In either case a positive score needs a logarithmic resultant per original root greater than \(k\mu\).
These comparisons leave open any extra divisibility beyond the single congruence.

Reversing all copies of a nonreciprocal \(R\) with nonzero constant term preserves degree and circle modulus and removes that irreducible factor.
Its integral reversal is coprime to \(R\) even if the reversal is nonmonic.
One of the constructed vectors with the Euclidean bound suffices, since the same conversion to coefficient length works after reversal.
This rules out a positive score for such \(R\) without presuming invariance of coefficient length itself.

### Comparisons and evidence

C917 v193 trades degree against inverse cube root of measure with an additive penalty.
The product minimized here has its own proof.
C147 v254 fixes the input and degree allowance per copy in its rank limit, and the large-degree conclusion of C147 v264 concerns sufficiently close approximations at fixed input and allowance.
Neither comparison supplies a uniform assertion for this changing sequence.
I checked these statements and the applicable earlier review scopes without re-auditing the comparison proofs.
I found the recorded source identifications adequate for the mathematical uses above, including the Hadamard attribution in R1613 to Lin and Sinnamon, arXiv:2007.13155v1, §1, (1), p. 1.
I used the recorded source inspections at statement scope and did not repeat the original external proofs.
The draft history and strategy administration were outside this mathematical review.
The estimates supply no family exceeding a budget and decide neither alternative of the common problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v300.md#origin) | Finite supply and remaining need to force factors on the same multiples. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0147_v300.md#records) | Conditional selection on every late tail, all later degrees and the asymptotic comparison. |
| [Finding](#finding) | [Multiples](../../claims/Yin_C_G0147_v300.md#multiples) | Integral graph, covolume, rank, constants, all three bounds in (1) and multiplicities in (2). |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0147_v300.md#test) | Taylor products, rounding, three simultaneous sums, both prime ranges, reversal and unresolved supply. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial domain, logarithmic normalization and meaning of gap failure only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decrease, monic irreducible units, reciprocity and all powers. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding counts and total measure in (17)–(19). |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Earlier independent coverage of C933 v35 at the strict record argument only. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold for the late record. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Author v1, pp. 1 and 3, degree times height, constant and logarithmic saving. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithm, probability arclength and integrability. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Circle zeros in (1.2) after removing any power of the variable. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | Preprint pp. 1–2, Theorem 1.3 and Euclidean ball in the real span. |
| [Finding](#finding) | [BV04](../literature/BV04/Yin_U002.md#jensen-probability) | Equation (3.5) for negative logarithm of squared modulus, positive almost surely. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Checked Lin and Sinnamon attribution for Hadamard on a positive definite Gram matrix only. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 convention for coefficient length and absolute resultant of monic inputs. |
| [Finding](#finding) | [C917 v193](../../claims/Yin_C_G0917_v193.md#statement) | Comparison with the additive degree penalty in (1) and (A). |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Earlier coverage of that comparison only. |
| [Finding](#finding) | [C147 v254](../../claims/Yin_C_G0147_v254.md#statement) | Fixed input, fixed allowance and strict degree convention for comparison. |
| [Finding](#finding) | [Rank limit](../../claims/Yin_C_G0147_v254.md#energy) | Parameters fixed in (3) as the exponent grows. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Earlier scope of the strict rank limit only. |
| [Finding](#finding) | [C147 v264](../../claims/Yin_C_G0147_v264.md#statement) | Fixed input and allowance in the comparison with prescribed irreducibles. |
| [Finding](#finding) | [Large factors](../../claims/Yin_C_G0147_v264.md#mass) | Dependence of the constants in Theorem 2 on the input and allowance. |
| [Finding](#finding) | [R2088](Yin_R_G2088_v1.md#finding) | Earlier coverage of the large-degree assertion at fixed parameters. |
