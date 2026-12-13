---
author: Yin
---

# Independent review of the common change of basis in C917 v91

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (1)–(7), the simultaneous integrality assertions and the applications at their stated scopes.**
I found no mathematical gap or unresolved necessary premise.
The exact minimum over rational bases concerns the finite primes with \(p\nmid a\) in (1), with zero cost attainable elsewhere.
The real lower bound is sharp for \(|a|=1\).
This finding makes no adoption decision.

At 2026-12-13T04:28 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I inspected the entire [fixed candidate](../../claims/Yin_C_G0917_v91.md#statement), lines 1–233, SHA-256 `B35275557AC8223FD26498ACD1FCD26AABDBEFB091E82A8BD0A7F648164974CB`.
I took no part in development or repair and received the fixed input and scope without proposer discussion.
I checked the arguments and required premises and formed my findings before consulting earlier project reviews.
This is a mathematical proof review without proof-assistant verification.

### Which matrices and corrections are allowed

Multiplication on the quotient by \(z^N\) respects products, and the Euler derivation preserves the ideal since \(\partial(z^N f)=z^N(Nf+\partial f)\).
Thus \(DG_N-G_ND=T_N(\partial G)=TG_N\), giving the claimed sign in \(D-T=G_NDG_N^{-1}\).
The inverse series is integral by recursion from constant one.
The coefficient of \(z^q\) in \(L\) is \(qg_q\ne0\) and lower coefficients vanish.
This uses only the product rule from [v85](../../claims/Yin_C_G0917_v85.md#volume), valid also at odd \(N\) and without any rationality assumption on \(L\).

For integral \(A\), if \(A/p=C+E\) with \(C\) integral and \(E\) rational of rank at most \(r\), then \(pE=A-pC\) is integral.
Its minors of order above \(r\) vanish before reduction, so the reduced rank of \(A\) is at most \(r\).
Conversely lift a factorization of \(A\bmod p\) through \(r\) coordinates, padding with zeros if necessary.
For the product \(S\) of the lifts, \((A-S)/p\) is integral and \(S/p\) has rational rank at most \(r\).
The zero product works at \(r=0\), and \(r=N\) is unrestricted.
The same basis must give one integral unscaled matrix for all the primes.
The low-rank terms may vary with \(p\).

### Exterior powers and the two directions of conjugation

On decomposable wedges composition acts factor by factor, and expanding multilinearly in ordered coordinate wedges gives precisely the minors.
At infinity the Euclidean operator norm bounds every absolute entry and equals the absolute value of the sole nonzero entry for a matrix supported on one position.
Applying the operator bound successively to each vector gives submultiplicativity.
At \(p\) the ultrametric inequality bounds every absolute entry of a product by the product of the two maximum entry norms.
Thus both norms are submultiplicative with constant one.
Applying this to \(W,W^{-1}\) gives a product at least one in each degree, exactly one in degrees zero and \(N\).
For rational \(W\) the two matrices are integral at almost all primes, giving \(K_p(W)=0\) there.

Write \(A=S+pC\) as above, also over \(\mathbb Z_p\) with local lifts.
In each \(R\)-minor, terms using more than \(r\) columns of \(S\) vanish even after row restriction.
For \(R>r\) this gives \(p^{R-r}\) entrywise in \(\bigwedge^R A\).
For integral \(A\) the distinct prime powers multiply to \(B^{R-r}\).
The identity
\[
 \bigwedge^R(A^j)=(\bigwedge^R A)^j
\]
therefore gives \(B^{j(R-r)}\) entrywise, with the analogous local exponent.
The factor \(j\) comes from multiplying the exterior matrices.

For \(R=N-jq>r\) with \(j\ge1\), \(L^j\) starts with \(a^j z^{jq}\).
The first \(jq\) rows and last \(jq\) columns of \(T^j\) vanish, so all remaining rows and columns are forced in a nonzero \(R\)-minor.
The resulting lower triangular block has determinant \(a^{jR}\).
Consequently \(\bigwedge^R T^j\) has exactly one nonzero entry and norm \(|a|^{jR}\) at infinity.
Similarity preserves the rank of \(T^j\), so some entry of \(\bigwedge^R A^j\) is a nonzero integral multiple of \(B^{j(R-r)}\).
Conjugating \(T^j\) once gives
\[
 K_\infty(W)\ge j(R-r)\log B-jR\log|a|.
\]
This works for real \(W\), with no arithmetic assumption on \(W\) itself.

In (5) reduce \(U^j\) first.
For \(R=N-jq_p>r\) its corresponding block determinant is a unit modulo \(p\), even if earlier coefficients are nonzero in \(\mathbb Z_p\).
One unit minor and integrality give \(\|\bigwedge^R T_p^j\|_p=1\), without needing rank \(R\) over \(\mathbb Q_p\).
Now use \(T_p^j=W_p A_p^j W_p^{-1}\), giving \(1\le e^{K_p(W_p)}p^{-j(R-r)}\).
The argument is local for each \(U\).
For (3) the same rational \(W\) works at each prime in (1) and \(q_p=q\).

The increments of \(j(s-jq)\) are \(s-(2j-1)q\).
Summing the positive ones gives \(F_q(s)\), including a possible tie at the maximum.
It vanishes exactly for \(s\le q\).
A positive maximum for \(s=N-r\) has \(j(R-r)=F_q(N-r)>0\).
Since \(jR\le F_q(N)\) and \(\log|a|\ge0\), the real estimate gives (2).
The local maximization gives (5) and (3), with nonnegativity covering zero in each argument.

### Attainment, including the last level

For \(N\le q+r\), the identity has cost zero and \(\operatorname{rank}T=N-q\le r\).
Otherwise put \(m=N-q-r\) and write \(m=2qu+d\) with \(0\le d<2q\).
There are \(qu\) entries of each sign on the full levels and \(\lfloor d/2\rfloor,\lceil d/2\rceil\) on the last level, in either order.
Neither sign occurs more than \(\lceil m/2\rceil\le\lfloor N/2\rfloor\) times because \(q+r\ge1\).
Hence zero is a median even for odd \(d\).
There is no requirement that the weights sum to zero.
At level \(j\) the count with \(|x_i|\ge j\) is \((m-2q(j-1))_+\), giving exactly \(F_q(N-r)\) on summation.

The decreasing order makes \(B^{x_l-x_i}\) integral for \(i\ge l\).
A tie at nonzero weight has length at most \(q\), too short for \(i-l\ge q\).
Modulo each selected prime only the zero block can contribute.
Its first \(q\) rows vanish within the block and the remaining \(r\) rows have a triangular minor with diagonal \(a\) on the first \(r\) columns when \(r>0\).
Thus the rank is exactly \(r\) in this case and zero when \(r=0\).
Both \(G_N\) and its inverse are integral lower triangular, so \(C=W^{-1}G_NW\) and \(C^{-1}\) are integral simultaneously.
Since \(W\) commutes with \(D\), the two polynomial actions become \(f(D)\) and \(C f(D) C^{-1}\).
Every indicated \(f\) has integral values on \(0,\ldots,N-1\), which suffices regardless of its coefficient denominators.

For ordered logarithms \(y_1\ge\cdots\ge y_N\) of diagonal absolute values, the degree-\(l\) product has log equal to the top \(l\) sum minus the bottom \(l\) sum by the diagonal wedge entries.
Its increment is \(y_l-y_{N+1-l}\), zero at the middle for odd \(N\).
At \(l=\lfloor N/2\rfloor\) the maximum is the sum of absolute deviations from any median.
Zero is still a median after scaling the weights by \(\log B\), by \(-\log p\) for \(p\mid B\), or by zero elsewhere.
This proves (4), equality in every (3) and the minimum \(F_q(N-r)\log B\) of the sum over all primes with all the extra requirements.
For the empty set \(B=1\) and the diagonal is the identity.
When \(|a|=1\) the same example meets (2) over the reals.
No general optimality of the loss in (2) for \(|a|>1\) is needed.

### First coefficient after correction

Let \(S=V+h\) and \(M_*=M+M_H\).
The unit \(G/H=GQ/P\) is integral and starts with \(1+c z^{q_H}\) through its first nonconstant term, where \(c\) is a nonzero integer.
Hence \(a_H=q_H c\) and \(q_H\le |a_H|\).
For \(t>0\), formal logarithmic differentiation gives
\[
 F=\frac{\partial\log(G/H)}{t}
 =\frac{1}{t}\left(\frac{\partial\log X-\partial\log Y}{b}
                    -\partial\log P+\partial\log Q\right).
\]
Each root \(\rho\ne0\) contributes \(z/(z-\rho)\) times its signed weight divided by \(t\).
The signs for \(X,Y,P,Q\) are \(+,-,-,+\) and their absolute weights per occurrence are \(1/b,1/b,1,1\).
Their total absolute weight is \(S>0\).
Each surviving pole is simple, so \(B_0\) with one constant-one factor per pole gives a coprime polynomial pair \(F=A_0/B_0\).
In \(m(B_0)\) each interior pole contributes \(\log(1/|\rho|)\) once.
The original measures count every such depth with full multiplicity, so \(m(B_0)\le M_*\) even with cancellations and without a factor \(b\) on \(M_H\).

I checked the weighted extension of [v79 (4)](../../claims/Yin_C_G0917_v79.md#actual) directly.
For \(J(w)=(1+w)/(1-w)\) the two expressions for the root term are \((1-J(z/\rho))/2\) for \(|\rho|\ge1\) and \((1+J(\rho/z))/2\) for \(|\rho|<1\).
On the circle the second kernel is the conjugate of \(J(\bar\rho z)\).
Grouping by sign and side therefore gives four unsigned holomorphic sums and the absolute constant, with signs and conjugations restored in \(F\).
The sums have values at zero totaling \(S/(2t)\), and the absolute constant is
\[
 \frac1{2t}\left|(\deg X-\deg Y)/b-\deg P+\deg Q\right|\le S/(2t).
\]
All five functions \(Z_i\) have nonnegative real part in the disk since \(\Re J(w)=(1-|w|^2)/|1-w|^2\).
Almost everywhere on the circle,
\[
 1+|F|^2\le 1+5\sum_i |Z_i|^2
       \le\prod_i(1+5|Z_i|^2)\le\prod_i|1+\sqrt5 Z_i|^2 .
\]
Each \(1+\sqrt5 Z_i\) is rational without open-disk zeros or poles.
Centered Jensen on numerator and denominator gives mean log modulus \(\log(1+\sqrt5 Z_i(0))\le\sqrt5 Z_i(0)\), including boundary singularities of zero depth.
Factoring out \(|B_0|\) therefore gives \(h_2(A_0,B_0)\le M_*+\sqrt5 S/t\).
As \(B_0(0)=1\), stripping \(z^{q_H}\) from \(A_0\) leaves constant \(a_H/t\) without changing its measure.
Thus \(\log(|a_H|/t)\le m(A_0)\le h_2(A_0,B_0)\).
At \(t=\sqrt5 S\) this gives exactly (6), and \(P=Q=1\) gives the uncorrected bound.

### Prime scale and singular values

Under the hypotheses of (7), \(1\le q_H\le |a_H|=o(N)\), so eventually \(N>q_H\) and \(p\nmid a_H\) for every prime \(N<p\le2N\).
In [Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) modulus and class one are admissible, \(\varphi(1)=1\), and any fixed positive error exponent suffices.
Subtract the two \(\psi\) estimates at \(2N,N\).
Higher powers have at most \(\sqrt{2N}\) possible bases, at most \(\log_2(2N)\) exponents per base and weight at most \(\log(2N)\) each.
Their total is \(o(N)\), giving \(\log B=N+o(N)\) for this interval.

Completing the square gives \(0\le s^2/(4q_H)-F_{q_H}(s)\le q_H/4\) by nearest-integer rounding.
For \(s=N-r,N\) the relative errors tend to zero since \(r=o(N)\) and \(q_H=o(N)\).
The real loss divided by \(N^3/(4q_H)\) is at most \(\log|a_H|/N=O(\log N/N)\).
This proves both bounds in (7) with coefficient \(1/4\), the sum requiring rational \(W\).
If \(M_*\le C_0\), either bound is eventually at least \(N^3/(8\sqrt5 e^{1+C_0} S)\).
The threshold for this estimate may depend on the sequence.
The diagonal in (4) also realizes the leading order.

For \(T_H=T_N(\partial\log(G/H))\) use the pair above at \(t=p\).
The stacked section of \((A_0,B_0)\) equals that of \((F,1)\) times \(T_N(B_0)\), whose determinant is one.
The [upper bound in v77](../../claims/Yin_C_G0917_v77.md#corner) works at **every** \(N\ge1\).
Indeed \(|A_0|^2+|B_0|^2\) on the circle is strictly positive by coprimality.
If this Laurent polynomial is nonconstant, the construction in [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) at power one uses its opposite extreme exponents and reciprocal conjugate root pairs after clearing its pole.
Selecting the exterior roots with multiplicities and adjusting the positive scalar gives a factor \(U\) zero-free on the closed disk, with the positive square root for constant data.
The normalized pair divided by \(U\) acts contractively by orthogonality and truncation.
Restoring \(T_N(U)\) costs \(|U(0)|^N=\exp(Nh_2(A_0,B_0))\) in volume.
Thus
\[
 \tfrac12\sum_i\log(1+s_i(T_H/p)^2)
 \le N(M_*+\sqrt5 S/p).
\]
This is the asserted half log determinant for \(H=1\).
For a fixed threshold \(\delta>0\) the count above it is bounded by twice the right side divided by \(\log(1+\delta^2)\).
It is \(o(N)\) uniformly for \(p>N\) when \(M_*\to0\) and \(S=o(N)\), retaining the degree hypothesis after correction.
Yet \(T_H\bmod p\) has rank exactly \(N-q_H\) by the first nonzero subdiagonal, unchanged by a unimodular integral basis invertible modulo \(p\).

### Full powers and the rational control

In [v79's unrotated pair](../../claims/Yin_C_G0917_v79.md#powers) denote the powering prime by \(\ell\), set \(b=\ell^k>1\), and use the degree \(d\) unit minimum of positive measure \(\mu\) from [v41](../../claims/Yin_C_G0917_v41.md#statement).
For \(C_P\) the integral companion matrix of the original minimum \(P\), each full \(F_j\) equals \(\det(I-zC_P^j)\).
It has degree \(d\), constant one and measure \(j\mu\) with all repetitions.
For \(X=F_{\ell b},Y=F_b\) this gives \(M=(\ell+1)b\mu,\ V=2d/b\).

I checked the arithmetic used in [v41](../../claims/Yin_C_G0917_v41.md#applications) and [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed), including inversion of the quotient.
In [MP10, Theorem 1.1(ii)](../../literature/pdf/MP10.pdf#page=2) the exponent parameter is \(k+1\), so reversal gives \(F_{\ell b}\equiv F_b\bmod\ell^{k+1}\).
The proof in [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) works because every proper period of a based closed walk of length \(\ell^{k+1}\) divides \(\ell^k\).
For each integral exterior power of \(C_P\), replacing its entries by nonnegative representatives modulo \(\ell^{k+1}\) preserves the traces of its powers modulo that number.
The shorter walks account exactly for the repetitions, and all other rotation orbits have size \(\ell^{k+1}\).
The traces give the signed characteristic coefficients.
Equivalently the coefficient map for powering has entries \(c_i^\ell+\ell H_i(c)\) with integral \(H_i\) by symmetry and reduction in the roots.
It fixes integral inputs modulo \(\ell\) and gains one digit on each already congruent pair by binomial expansion, giving the same exponent after \(k\) iterations beyond the first.

Division by \(F_b\) gives \(1+\ell^{k+1}Z\) with \(Z\in z\mathbb Z[[z]]\).
In [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) the witness one suffices since
\[
 v_\ell\left(\ell^{(k+1)n}\binom{1/b}{n}\right)=n-v_\ell(n!)\ge1\qquad(n\ge1).
\]
Indeed \(1-ib\) is a unit and \(\sum_{j\ge1}\lfloor n/\ell^j\rfloor<n\) even at two.
Only finitely many terms enter each coefficient, and at other primes recursion divides by a unit.
Thus the unique constant-one root is integral.
With degree preserved at both powers the two lists give squarefree reversals of irreducibles, distinct by their measures.
The resulting simple orders exclude a rational \(b\)-th root over \(\mathbb C\), hence equality to any rational correction.
For \(N\) comparable to \(2d\), \(V/N=O(1/b)\).
This alone supplies neither bounded nor vanishing \(M\).

For \(G=1-z^q\), \(X=G^b,\ Y=1\), all roots have modulus one and \(L=-qz^q/(1-z^q)\).
Thus \(M=0,\ a=-q,\ V/N=1/(8b)\), and every prime above \(N=8bq\) avoids \(a\).
The half log determinant is at most \(\sqrt5 q=o(N)\) and (3) is sharp as before.
Taking \(H=G\) makes the derivative zero, outside the \(G\ne H\) hypotheses of (6)–(7).

For a general rational integral germ, [v79's normalization](../../claims/Yin_C_G0917_v79.md#resultant) uses rational coefficients.
Even starting over \(\mathbb C\), for reduced maximum degree \(d_0\) impose \(GQ-P\equiv0\bmod z^n\) with both degrees at most \(d_0\) and \(n>2d_0\).
By [v77](../../claims/Yin_C_G0917_v77.md#scalar) the cross determinant vanishes identically by degree, and coprimality and the attained degree leave a one-dimensional rationally defined kernel.
Normalize a rational generator to a jointly primitive coprime integral pair.
By [v77 (3)](../../claims/Yin_C_G0917_v77.md#integers) applied to \((G,1)\), \(Q(0)^n\) divides the same nonzero padded determinant for arbitrarily large \(n\).
Indeed the common scalar \(1/Q\) multiplies the full column minors by \(Q(0)^{-n}\), giving integers.
The last \(d_0\) rows in each half vanish on the first \(n-2d_0\) columns, leaving the padded determinant up to sign on the remaining columns by transposition and reversal.
On the first columns the untruncated multiplication by the pair stays injective modulo every prime since at least one entry survives, giving a unit supplementary minor at each prime.
The padded determinant is nonzero since a relation between the two coprime entries would have coefficients proportional over the polynomial ring to \((Q,-P)\), which cannot both have degree below \(d_0\) for a nonzero multiple.
Divisibility at arbitrarily large lengths forces \(|Q(0)|=1\), and both constants can be set to one.
For this reduced \(P,Q\), \(X=D_0P^b,\ Y=D_0Q^b\) with \(D_0(0)=1\).
Adding degrees and measures gives \(bh\le bV\) and \(bM_H=M-2m(D_0)\le M\).
Thus the exact correction is available.
The uncorrected optimum only records \(q,N,r\) and the permitted primes.
The example illustrates why the cost does not exclude rational germs.
It gives no existence claim for nonrational families with vanishing measure and no completion of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted alternative](../../tasks/Yin_T_G0002_v1.md#contract).

### Source completeness and prior evidence

I found no unresolved source issue for these uses.
I checked the local editions of [Den09 v1, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) for total natural log measure against Haar probability and [Hay59, Part I, §1.2, pp. 1–4](../../literature/pdf/Hay59--tifr17.pdf#page=8) for centered (1.2), including boundary zeros and poles.
I accept that formula and [Ked07, Spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) at statement scope.
The prime estimate gives no effective threshold here.
I also checked [DR10, author survey, §1, p. 2](../../literature/pdf/DR10--author-survey.pdf#page=2) for scalar Fejér–Riesz, MP10 p. 184 for the characteristic congruence and [BR10, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134) for Fatou's lemma after rational descent.
The latter three steps have local arguments.
I reused the [C858 v4 source account](../../claims/Yin_C_G0858_v4.md#root-test) and [R1497](Yin_R_G1497_v1.md#finding) for the Pomerat–Straub v1 attribution, Theorem 1.1 and Proposition 1.2, pp. 1–2.
For the classical real exterior composition identity the [R1630 source check](Yin_R_G1630_v1.md#finding) identifies [Tropp, Winter 2022, Proposition 2.34(1), p. 18](https://tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31).
The coordinate proof here works over both fields directly.
I did not re-audit the external proofs.

After forming my findings I compared [R1607](Yin_R_G1607_v1.md#finding), [R1609](Yin_R_G1609_v1.md#finding), [R1624](Yin_R_G1624_v1.md#finding) and the [boundary factor review](Yin_R_G0562_v371.md#sylvester-row-integral-review) at the interfaces above.
I used the actual passages in v77, v79 and v85, whose files differ from the original candidate hashes in those reviews.
The present v79 includes the Fatou citation flagged in R1609.
For the arithmetic only, I compared [R1563](Yin_R_G1563_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1126](Yin_R_G1126_v1.md#finding), the [first digit](Yin_R_G0562_v1960.md#finding), [iteration](Yin_R_G0562_v1967.md#finding) and [matrix congruence](Yin_R_G0562_v206.md#uniform-radical-bound) findings and R1497.
No earlier verdict is extended to v91.
The discrepancy bounds of v79, the projection estimates of v85 and the difference theorem of v41 are unnecessary here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v91 statement](../../claims/Yin_C_G0917_v91.md#statement) | Entire statement and setup, Taylor coefficients, degree conjugation, (1)–(4), sharpness and permitted corrections. |
| [Finding](#finding) | [v91 distortion](../../claims/Yin_C_G0917_v91.md#distortion) | Both exterior norms, all degrees, finite support, integer maximum, real and rational quantifiers, simultaneous conditions and both rank implications. |
| [Finding](#finding) | [v91 maximal minors](../../claims/Yin_C_G0917_v91.md#minors) | Multiplicativity, both norm inequalities, lifted determinants, powers, unique nonzero minor and loss in (2). |
| [Finding](#finding) | [v91 local bound](../../claims/Yin_C_G0917_v91.md#local) | Arbitrary integral local series at reduced order, unit minor, conjugation direction, (5) and specialization (3). |
| [Finding](#finding) | [v91 attaining basis](../../claims/Yin_C_G0917_v91.md#attainment) | Every parity and endpoint, support of the reduction, both polynomial actions, diagonal norms, simultaneous minima and (4). |
| [Finding](#finding) | [v91 corrections](../../claims/Yin_C_G0917_v91.md#corrections) | Integral discrepancy, signed weights, surviving poles, five groups, centered Jensen, scale choice and both bounds in (6). |
| [Finding](#finding) | [v91 scales](../../claims/Yin_C_G0917_v91.md#scales) | Interval primes, rounding, both bounds and constants in (7), graph volume, uniform threshold counts, unimodular rank and full powers. |
| [Finding](#finding) | [v91 control](../../claims/Yin_C_G0917_v91.md#scope) | Reducible example, exact cancellation, rational descent and normalization, degree and measure budgets and limits. |
| [Finding](#finding) | [v85 operators](../../claims/Yin_C_G0917_v85.md#projections) | Degree and logarithmic derivative conventions only. |
| [Finding](#finding) | [v85 product rule](../../claims/Yin_C_G0917_v85.md#volume) | Integral inverse, commutator and polynomial conjugation, with the calculation verified for unrestricted section parity. |
| [Finding](#finding) | [v77 conventions](../../claims/Yin_C_G0917_v77.md#statement) | Truncated multiplication, graph volume, height and padded determinant. |
| [Finding](#finding) | [v77 integral data](../../claims/Yin_C_G0917_v77.md#integers) | Divisibility (3) and complex fitting above twice the reduced degree. |
| [Finding](#finding) | [v77 columns](../../claims/Yin_C_G0917_v77.md#corner) | Exterior coordinates, nonzero padded determinant, supplementary minors and upper estimate at all positive lengths. |
| [Finding](#finding) | [v77 normalization](../../claims/Yin_C_G0917_v77.md#scalar) | Rational kernel, primitive pair and unit supplementary minor at each prime. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive boundary factor at power one, including constant data. |
| [Finding](#finding) | [v79 notation](../../claims/Yin_C_G0917_v79.md#statement) | Formal unit root, unreduced degrees and measures. |
| [Finding](#finding) | [v79 height](../../claims/Yin_C_G0917_v79.md#actual) | Proof of (4), kernels, boundary poles and applicability to the weighted extension. |
| [Finding](#finding) | [v79 normalization](../../claims/Yin_C_G0917_v79.md#resultant) | Coprime integral constant-one presentation for an integral rational series. |
| [Finding](#finding) | [v79 powers](../../claims/Yin_C_G0917_v79.md#powers) | Unrotated full lists, parameters, integrality and nonrationality under degree preservation. |
| [Finding](#finding) | [v41 full lists](../../claims/Yin_C_G0917_v41.md#statement) | Unit minimum, full power polynomials and multiplicities only. |
| [Finding](#finding) | [v41 arithmetic](../../claims/Yin_C_G0917_v41.md#applications) | Integral root and measures in the unpadded orientation. |
| [Finding](#finding) | [v25 adjacent powers](../../claims/Yin_C_G0917_v25.md#mixed) | Congruence (16) and integral root in either orientation. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full polynomial coefficient congruence (3). |
| [Finding](#finding) | [C904 v239](../../claims/Yin_C_G0904_v239.md#frobenius) | First congruence and integral powering with repeated roots. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient contraction and iteration only. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic coefficients via closed walks and exterior powers. |
| [Finding](#finding) | [C858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, binomial valuation including two, recursion elsewhere and recorded attribution. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure against Haar probability and one-variable conventions. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, centered (1.2), interior depths and circle singularities. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007 Theorem 4 for the von Mangoldt sum at modulus one, statement only. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar factorization and pairing of reciprocal conjugate roots for attribution. |
| [Finding](#finding) | [MP10](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii), p. 184, companion matrix at adjacent prime powers. |
| [Finding](#finding) | [BR10](../../literature/pdf/BR10.pdf#page=134) | Chapter 7, Corollary 1.2, p. 122, reduced rational function over the rationals with denominator constant one. |
