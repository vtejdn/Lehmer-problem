---
author: Yin
---

# Rigidity for comparable weights with small mean deviation on the circle

<a id="finding"></a>
## Independent finding on C957 v7

At 2026-12-28T07:47 UTC I found the full [statement and argument](../../claims/Yin_C_G0957_v7.md#statement) valid at their stated scope.
I reviewed for Sheng Yin in a separate agent context and took no part in developing the proof.
The SHA-256 of the fixed text from the origin through the conclusion before assessment was `619B9D30C9599509BA56BF5B9D19AF355C98253CC7340BF1866A1B5AAC25E09F`.
I formed and reported my initial findings from this text and the necessary mathematical inputs before consulting prior assessments, reviews, source records or the cited strategy.
I received no development discussion, author defense or other review of v7.

### Uniformity and the two lines

Fix \(C\ge1\).
Failure of a common positive threshold for both \(\mu\) and \(\delta\) would give exceptions with both quantities below \(1/k\) for arbitrarily large integers \(k\).
The weights can be rescaled separately on each input without changing its isometries.
Bounded degree and bounded measure would bound all integral coefficients by the binomial bounds times \(e^\mu\), leaving only finitely many positive measures.
Thus \(n\to\infty\), and we can use measure ceiling one for the large-degree results.
Reciprocity gives a unit and a nontrivial inversion over \(F\), since neither fixed point of inversion is possible.
The quadratic satisfied by \(\alpha\) then gives \([K:F]=2\).
Real traces force every nonreal root onto the circle, and positive measure supplies a real exterior root.

The full degrees of powers exclude torsion quotients between distinct roots.
Thus the alternating actions apply to the original \(n\) inverse pairs.
The real root count of C926 v45 is \(O(\sqrt{n\log n})\), smaller than one block eventually.
In particular there is a neutral pair, and a three-cycle on a mixed triple changes the set flipped by conjugation at exactly two labels.
Its commutator with conjugation gives a double flip irrespective of the lift signs.
Conjugating gives every within-block double flip.

The weighted embedding form extends to a positive Hermitian form because the weights agree at conjugate roots.
Polarization and scalar extension preserve the isometry equation.
At a neutral pair the two columns for an \(F\)-linear map \(M_u+M_vJ\) have inner product \(2w_x\overline{u_x}v_x\).
This part of C957 v2 uses no invariant lattice.
Injectivity forces one coefficient to vanish, and a real embedding forces any isometric multiplier to be a scalar sign.
For \(U=M_tJ\), \(t=U(1)\) is integral and \(tJ(t)\) has image one at the neutral pair, so \(J(t)\) is the integral inverse of \(t\).
Testing the columns gives \(w_x|t_x|^2=w_{x^{-1}}\).

Suppose now that \(U\) fails to be \(F\)-linear.
The operators \(A\) and \(UAU^{-1}\) are normal in the same metric since \(A\) is diagonal and \(U\) is isometric.
The fixed-label classification of C926 v47 therefore applies.
In the specialization in C957 v1, equality on the antisymmetric summands gives equal sums of the rescaled weights.
A nonzero cross term would make one row of the rational trace operator diagonal in embedding coordinates, hence all rows by Galois covariance, forcing \(F\)-linearity.
The cross terms thus vanish, giving equality within every rescaled real pair since \(x-x^{-1}\ne0\) there.
The two multipliers have equal absolute value at a real embedding, so they differ by a scalar sign.
After this sign change \(U\) fixes \(s(\alpha-\alpha^{-1})F\) pointwise and preserves \(sF\).

With \(t=s/J(s)\) these are the minus and plus lines of \(M_tJ\).
The rescaled weight identities give \(|t_x|^2=w_{x^{-1}}/w_x\), hence the bounds \(C^{-1},C\) and unit modulus at neutral roots.
Integrality of \(t\) is unnecessary here.
Projecting onto the minus line gives (2), and under \(yJ(y)=1\) multiplication by \(y\) gives \((y-\alpha^j)(y+t\alpha^{-j})=0\).
The second choice for even \(j\ge0\) makes \(t=-y\alpha^j\) integral, with inverse \(J(t)\).

### The interval and the averaged partial sums

For the original orbit C926 v18 gives its lower energy bound at \(2/(2n)=1/n\), with measure \(\mu\) and starting exponent one.
Its discriminant upper bound at the same depth yields \(\mu\gg(\log n)^{-3}\) and the moment estimate of C957 v6 by retaining one frequency and removing at most \(2r\) reflected terms.
Thus \(L\ge\mu/r\gg n^{-1/2}(\log n)^{-7/2}\).
The angular count in v6 uses frequencies at most \(2n^{1/4}\), and integrating it up to \(\log n\) costs \(O(n^{-1/4}(1+\log n)^2)\) beyond the term tending to zero with the cutoff.
This justifies taking the degree limit first.

Here \(\eta\ge1/\log n\), \(\delta\le\eta^2\) and \(r=o(\eta n)\).
The first crossing has overshoot at most \(e^{2L}\), while \(e^{2bL}\le D(b)\le r e^{2bL}\).
These give both bounds on \(bL\), in particular \(bL\to\infty\) and \(b\ll\sqrt n(\log n)^{9/2}\).
Since \(1\le pL<1+L\), we have \(a/b\to1\) and \(D(j-1)\ge e^{-8pL}D(b)\) for \(j\ge a+2\).
The interval \([a,b]\) contains at least \(2p\) even integers regardless of parity.

Through \(b\) the real squared norm of the unmodified power is at most \(D(b)+r=o(n)\).
For \(j>b\), \(m\ge2p\) and \(j-2m\) equals \(a\) or \(a+1\), so every nonconstant term of \(Q\) gives an earlier allowed power.
All coefficients are real and \(Q(0)=1\).
In the neutral calculation of v6 the upper limit on the truncation length enters only through the global \(O(\log(2n))\) integral bound for the partial sum kernel, still valid through \(5n\).
At angular distance \(d>0\) from \(1\), subtracting the value of \(B-1\) at the evaluation point costs \(O(\mu)\) on the arc of radius \(\min(d/2,d^2)\) by the derivative bound.
Outside the arc the kernel is uniformly bounded for \(d\ge\epsilon>0\), and \(\|B-1\|_1=o(1)\).
For small \(d\) the resulting logarithmic envelope has uniformly negligible squared tail by (3) of v6.
Convexity of the squared modulus therefore gives the same \(o(n)\) error for the average, with no factor \(p\).

The coefficient of \(z^k\) in \((B-Q)/z^{m_0+1}\) is \(c_{m_0+1+k}\min(k+1,p)/p\), since exactly \(\min(k+1,p)\) partial sums omit that index.
For \(0\le k\le m\) the coefficient in \(z^mQ(1/z)\) is \(c_{m-k}\min(k+1,p)/p\), counting the partial sums retaining that index.
The latter formula extends to \(k>m\) by setting coefficients at negative indices to zero.
This gives the same multiplier for each Fourier integral, with opposite frequency directions.
At \(\rho=\rho_i\) the absolute mean of the kernel is at most
\[
 \frac{2}{p}\int_{-\pi}^{\pi}\frac{du}{2\pi|1-\rho e^{iu}|^2}
 =\frac{2}{p(1-\rho^2)}.
\]
The equality follows by integrating the absolutely convergent geometric series and its conjugate.
For \(\lambda_i\ge L/4\), \(1-\rho_i^2\ge1-e^{-L}\gg L\), giving a bounded cost since \(\|B\|_\infty=e^{2\mu}\) on the circle.
For all indices both analytic functions have the global logarithmic bound by their circle bounds and removability at zero.
The zero \(B(\rho_i)=0\) gives exterior exponent \(j-2m_0-2\le a+1+2p-4\le b\), and reversal gives interior exponent \(2m-j\le0\).
Negative real roots obey the same estimates.
The larger depths cost \(O(D(b)+r)\), and the smaller ones cost \(O(r e^{bL/2}\log^2(2n))=o(n)\) since \(e^{bL/2}\ll n^{1/4}\).

### Integral norms

The common earlier choice identifies \(U\) on the real span of the correction with one weighted isometry \(W\), and \(q_j-\alpha^j=0\) for \(j\le b\).
The neutral correction has weighted norm \(o(\sqrt n)\), also after \(W\), while \(\|Uq_j\|_w^2=2(n-r)+o(n)\) by (5) and the mean deviation.
The triangle inequality on the neutral coordinates gives the asserted upper bound after squaring.
At a real coordinate \(Uq_j-Wq_j\) is \(O_C(\sqrt n)\), and \(W\alpha^j\) is \(O_C(e^{j\lambda_i})\) at either member.
The sum of positive logarithms at real pairs for \(y\), and for \(yJ(y)-1\) over \(F\), is \(O_C(r\log n+5n\mu)=o(n)\).

The nonzero integral norm of \(y\) counts one squared modulus per neutral pair.
As \(|\log w_x|\le C|w_x-1|\), replacing each squared modulus by \(z_i\) in the logarithmic sum costs \(o(n)\) in total.
Thus \(\sum_i(z_i-1-\log z_i)=o(n)\).
Each summand dominates \((\sqrt{z_i}-1)^2\), and \(\sum_i(\sqrt{z_i}+1)^2=O(n)\).
Cauchy–Schwarz and \(\big||y_x|^2-1\big|\le C(|z_i-1|+|w_x-1|)\) give the unweighted deviation.
The neutral factors of the second norm have mean tending to zero and product eventually at most \(2^{-(n-r)}\).
Since \(r=o(n)\), even the real factor \(e^{o(n)}\) leaves the product below one.
Integrality in \(F\) now forces \(yJ(y)=1\).
All bounds hold simultaneously through \(5n\) and use only exact choices from earlier steps.

### Comparing consecutive powers

In (6) swapping the order of the changed and unchanged powers conjugates a real inner product.
On real roots the left exponents add to \(2j-2\) with positive sign, whereas on the right they differ by only two.
The left real contribution is at least \(C^{-1}D(j-1)\), and the right costs \(O_C(r)\).
Both neutral weight errors are at most \(2n\delta\), and frequency two on the left costs \(O(\sqrt{n\log n})\).
For \(j>8b\), \(e^{8bL}\ge(\eta n/r)^4\gg n^2/(\log n)^6\) alone dominates the remaining \(2n\).

For \(j\le8b\) the right neutral sum up to sign is the sum of the neutral images of \(\gamma=\alpha^{2j-2}/t\) since conjugation inverts both factors there.
The changed power makes \(\gamma\) a unit.
At the exterior embedding of depth \(L\) its modulus is at least \(e^{(2j-2)L}/C\to\infty\) uniformly from \(j\ge a+2\).
Thus \(J(\gamma)=\gamma^{-1}\ne\gamma\).
In the argument of C345 v277, every nonsingleton root block through \(\alpha\) contains \(\alpha^{-1}\).
Indeed a second root outside that pair can be fixed while flipping the base pair and a spare pair, so the translated block intersects the original and coincides with it.
This puts every proper subfield in \(F\) and gives \(\gamma\) exactly \(2n\) distinct conjugates.

Only the real embeddings can contribute to its measure, bounded by \((2j-2)\mu+2r\log C\).
For its single separable monic integral polynomial, (4) of C926 v18 at depth \(1/n\) bounds the reflected energy by \(O(n(\log n+M))\) for measure \(M\).
The diagonal costs \(O(n\log n)\), the ordered off-diagonal distances give a nonzero integral discriminant and the radial term is \(2(2n-1)M\).
The first summand has weight \(e^{-1/n}\), so removing at most \(2r\) real images of modulus at most one after reflection gives the stated \(O_C(n^{3/4}(\log n)^{9/4})=o(\eta n)\).
This application requires neither small \(M\) nor full degree of the powers of \(\gamma\).
Both ranges contradict the lower bound (4) of v7.

### Basis, converse and limits

The norm test gives (3) on the initial interval and the comparison precludes a change of choice there and at each subsequent even exponent.
The first even exponent at least \(a\) is at most \(a+1\), so adding \(2(2n-1)\) still leaves an exponent at most \(5n\) eventually.
Multiplication by the initial power is invertible, and the full degree of \(\alpha^2\) makes these \(2n\) vectors a basis.
Either common action would be \(F\)-linear, a contradiction after either overall sign.

Conversely the weight identity gives the isometry by reindexing inverse pairs, and \(J\) and multiplication by a unit preserve algebraic integrality.
Scalar signs preserve eigenvalue moduli and \(J A J=A^{-1}\) gives \((M_tJA)^2=I\).
For an original order unit \(u\), the changed metric is the pullback by \(M_u\).
Then \(M_u^{-1}UM_u\) preserves the order and has the claimed form when the new weights satisfy the bounds.
Its product with \(A\) is similar to \(UA\).
There is no assertion of a suitable unit for every metric.
The equal-weight result needs only the first \(n\) even powers by its trace basis argument.

I checked the cited comparison and proof passages against their selected assessments and earlier findings after my initial inspection.
I used the existing reviews of the [alternating factors](Yin_R_G0562_v270.md#finding), including the separate [classical exclusion check](Yin_R_G1852_v1.md#finding), and the [arithmetic inputs to the energy estimate](Yin_R_G1642_v1.md#finding).
The [recorded Garcia, Mashreghi and Ross inspection](../literature/GMR18/Yin_U001.md#original-blaschke-author-reading) covers the finite Blaschke boundary derivative in arXiv v2, p. 14, (7.2)–(7.3), unchanged by constant normalization.
The averaged kernel and its application are local calculations.
I found no unresolved source issue for these uses.
I checked the research context against the cited strategy and Task passages without reconstructing the development history.
I did not re-audit the full ancestry of the project inputs or the original external proofs.
This mathematical review makes no formal verification, Task completion finding or assertion with only an integral output characteristic polynomial.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0957_v7.md#origin) | Original order test, equal-weight comparison and the change of summand. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0957_v7.md#statement) | All quantifiers, degree and trace assumptions, rescaling, mean deviation, integrality, both directions of (1) and the measure. |
| [Finding](#finding) | [Pair](../../claims/Yin_C_G0957_v7.md#pair) | Both signatures, trace-linear maps, sign, weight ratio, projection, factorization and unit in (2)–(3). |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0957_v7.md#scale) | First crossing, rounding, \(pL\), initial interval and (4). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0957_v7.md#approximation) | All even indices through \(5n\), (5), averaging, both coefficient directions and both depth ranges. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0957_v7.md#norm) | Correction span, real costs, neutral weights, the two integral norms and uniformity. |
| [Finding](#finding) | [Agreement](../../claims/Yin_C_G0957_v7.md#agreement) | Both orders in (6), both index ranges, degree, measure and reflected first moment. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0957_v7.md#conclusion) | Induction, basis, converse, product measure and conjugation by an order unit. |
| [Finding](#finding) | [C957 v6 statement](../../claims/Yin_C_G0957_v6.md#statement) | Equal weights and the smaller set of integral images. |
| [Finding](#finding) | [C957 v6 reduction](../../claims/Yin_C_G0957_v6.md#reduction) | Comparison with the fixed antisymmetric space. |
| [Finding](#finding) | [C957 v6 angles](../../claims/Yin_C_G0957_v6.md#angles) | Real count, largest depth, moments and the angular tail in (1)–(3). |
| [Finding](#finding) | [C957 v6 window](../../claims/Yin_C_G0957_v6.md#window) | First crossing estimates with the new threshold. |
| [Finding](#finding) | [C957 v6 polynomial](../../claims/Yin_C_G0957_v6.md#polynomial) | Normalization, circle bounds, derivative and neutral sampling extended to the new range. |
| [Finding](#finding) | [C957 v6 integer](../../claims/Yin_C_G0957_v6.md#integer) | Convexity and the two norm tests adapted to weighted squared moduli. |
| [Finding](#finding) | [C957 v6 induction](../../claims/Yin_C_G0957_v6.md#induction) | Trace basis and equal-weight scope for comparison. |
| [Finding](#finding) | [C957 v2 columns](../../claims/Yin_C_G0957_v2.md#square) | The two neutral columns and real multiplier test alone. |
| [Finding](#finding) | [C957 v1 normalization](../../claims/Yin_C_G0957_v1.md#real) | Common metric, vanishing cross terms, paired weights and sign. |
| [Finding](#finding) | [C926 v45 domain](../../claims/Yin_C_G0926_v45.md#statement) | Fixed labels at a fixed positive ceiling. |
| [Finding](#finding) | [C926 v45 labels](../../claims/Yin_C_G0926_v45.md#labels) | Original degree, quadratic fibers and size of each block. |
| [Finding](#finding) | [C926 v45 flips](../../claims/Yin_C_G0926_v45.md#fixed-labels) | Real count and double flips from the mixed triple. |
| [Finding](#finding) | [C345 v277 statement](../../claims/Yin_C_G0345_v277.md#statement) | Proper subfields in the independent inversion case. |
| [Finding](#finding) | [C345 v277 lattice](../../claims/Yin_C_G0345_v277.md#lattice) | Double flip fixing the second root and the subfield correspondence. |
| [Finding](#finding) | [C926 v18 domain](../../claims/Yin_C_G0926_v18.md#statement) | Original unit list at exponent one. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Normalization, reflection and (1) for the original orbit only. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | General separable domain of (4), depth and radial costs for both lists separately. |
| [Finding](#finding) | [C926 v47 statement](../../claims/Yin_C_G0926_v47.md#statement) | Common normality and necessity of the two-multiplier form. |
| [Finding](#finding) | [C926 v47 weights](../../claims/Yin_C_G0926_v47.md#weights) | Equality of the rescaled weights in (12). |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Size and separate alternating actions on the inverse pairs. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Meaning of independent inversions and the supported even flips. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#original-blaschke-author-reading) | Boundary logarithmic derivative, arXiv v2, printed p. 14, for attribution. |
| [Finding](#finding) | [S39 question](../../strategies/Yin_S_G0039.md#remaining) | Original order test and the distinction from output integrality. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited resumption. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and scope of the wider question. |
