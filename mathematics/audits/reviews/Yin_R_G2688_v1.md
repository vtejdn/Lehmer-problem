---
author: Yin
---

# Independent review of the rounded exponential construction

<a id="finding"></a>
## One isolated reciprocal pair and control of the auxiliary polynomials

At 2026-12-29T15:17 UTC I found the full statement and argument of [C980 v7](../../claims/Yin_C_G0980_v7.md#result) valid at their stated scope.
I was the isolated reviewing agent for Yin and took no part in development.
I checked the undecided text with SHA-256 `FA77AF727D7C245BFFB98850E4B2856DD6E69CC083A3439C9C0BC68A656C4A9F` and the relevant mathematical passages of the four earlier Claims before stating my initial findings.
I then checked the applicable decisions, source evidence and the meaning of the conditional implication for Lehmer's problem.
I used no development discussions, drafts, strategy records or previous review conclusions to decide this argument.

### Integer choices and the middle coefficient

The coefficient of the new \(e_j\) is the constant coefficient of the preceding product, hence one, and terms quadratic in \(e_j\) have degree above \(j\).
The cancelled prefix follows by taking the formal logarithm through \(b\).
All finite coefficient updates are rational.
When \(v_j\) is integral the mean-preserving rule assigns probability one to that integer, but both allowed choices remain available after \(J\).
For a fixed grid point, conditional interpolation on \([-r^j,r^j]\) gives the moment bound for each real component even though the rounding decisions depend on earlier ones.
The resulting union bound is at most \(4n^3\exp(-25sE^2/2)=o(1)\).
The derivative bound for the middle sum costs \(O(n^2/n^3)\) between grid points, and the remaining coefficients cost at most \(n^{-2}/s\).
Thus one prefix works for every continuation.
Since \(J=O(n^{2/3}(\log n)^{2/3})=o(n)\), the two choices at each later index give \(2^{n-J}\) lists.
At the first change the corresponding coefficient of \(F\) changes by the same amount.

For arbitrary signed lists the recurrence gives \((q+j)p_j=q(d_j+r_j)\) and \((q+N-j)p_j=q(d_j+r_{j+1})\).
Successive subtraction and reflection give (1), including the central coefficient \(-2d_n-1\) when \(r_{n+1}=1/2\).
Expansion of the affine recurrence gives exactly the weights in v5.
For \(q\) in the prescribed range one has \(q\asymp bN\).
Relative to \(q/(q+N)\) the logarithmic error in factor \(i\) of the ratio is \(O((1+i)/N)\), summable to \(O(j^2/N)=o(1)\) through \(n^{1/4}\).
Among the first \(j\) factors a fixed fraction have denominator exceeding numerator by at least \(n\), giving the exponential decay in (6).
The corresponding growing factors of \(w_0\) overcome its prefactor \(N/q\asymp1/b\).

On the Cauchy circle in (5) the terms of the exponent beyond \(b\) cost at most \(1/(\exp(1/\sqrt j)-1)\le\sqrt j\).
Both the geometric weights \(\lambda^{-j}\) and the finite ratios in (6) therefore give tails bounded by \(\exp(O(b)-c' n^{1/4}/b)\) for some \(c'>0\).
The retained error is at most \(O(b^3/N)\exp(O(b))\), uniformly over all choices.
At the two proposed endpoints the main term has opposite signs and magnitude at least \(n^{-1}\exp((C_1-O(1))b)\).
These endpoints remain in the allowed interval since \(b=o(\log n)\).
Choosing \(C_1\) sufficiently large gives at least one positive solution for each list without any uniqueness assumption.
The resulting \(P\) has constant term one, leading coefficient \(-1\) and \(p_1=N/(q+1)\).
The coefficient of \(z^{N-1}\) in \(A\) is \(-p_1/N\), and differentiation of the reversal identity gives \(zA^*=-zP'/N\) without a circle-root assumption.

### The two zero exclusions

The backward coefficients in the recurrence are nonnegative and sum to one on the inputs \(r_{j+1},-d_j\).
This bounds every \(r_j\) by \(\max_i |d_i|\) in absolute value and controls the entire reflected polynomial \(P\).
The bounds at \(r\) on \(H,C_0,1/C_0,U\) therefore have absolute exponential constants independent of \(K\).
In (8) the Taylor remainder after division costs at most \(\exp((2C_2-K+1)E)\) times a polynomial in \(n\).
The reflection costs at most \(\exp((2C_2+2-K)E)\) times such a polynomial, and the central term is smaller under the same bounds.
As \(\log n=o(E)\), a single sufficiently large fixed \(K\) works here and in the derivative estimates.
For large \(n\), \(0<R<r<1\) and \(Ks=o(1/b)\).
The comparison on the boundary is strict, and \(C_0\) has no zero on a neighborhood of the closed disk.
Rouché counts one simple zero with no boundary zero, and (8) inside places it within \(e^{-3E}/\beta\) of \(1/\beta\).
Conjugation fixes the unique zero, the distance bound makes it positive, and reciprocity gives the outer assertion including its boundary.

The two terms in (9) are \(O(1/(KE))\) and \(O(1/(K-1))\).
For \(a=\lfloor n/100\rfloor\) the differentiated Taylor tail is bounded by a polynomial in \(n\) times \(\exp((C_3-(K-1)/100)E)\).
The exterior maximum principle for \(L/z^a\) remains valid if \(\deg L<a\), and \(ea/N\le e/200<1/50\).
Since \(\lambda R-1\sim N/q\sim1/b\), the derivative contribution in the bound for \(\|U-1\|_R\) has coefficient at most \((2+o(1))(1/50+1/100)<1/10\).
Absorption gives \(\|U\|_R\le6/5\) and then \(\|U-1\|_R<1/5\).
For \(A/C_0\) the additional error is at most \((6/5)(1/50+1/100)+o(1)\).
Both quotients thus avoid zero throughout the closed disk, and reversal of \(P\) excludes its roots in \(|z|\ge1/R\) as well.

### The measure estimate and its limits

For a monic \(Y\) with circle roots the average of \(1/(1-z/\xi)\) over the roots gives \(B/Y\), including multiplicities.
At a root of order \(h\) the differentiated term has order \(h-1\) and nonzero leading coefficient because \(\xi\ne0\).
Consequently \(D/B\) extends through these points and has modulus one on the circle by \(\Re(B/Y)=1/2\) elsewhere.
The inner zero exclusion and \(|B(0)|=1\) give \(m(B)=0\), including boundary zeros.
With \(\tau=\operatorname{arcosh}\lambda\), the v1 circle inequality bounds the quotient by \(e^\tau |1-e^{-\tau}z|\,|1-e^{-\tau}D/B|\).
Both factors after the constant have zero mean log modulus by Jensen since they are zero-free on the closed disk and equal one at zero.

For general roots the normalized factors \(z-u\) and \(1-uz\) give polynomial dependence on each parameter, even at zero.
After \(\mathcal L\) the degree is bounded by \(N+1\), so the regularized log integrals of C904 v28 give separate subharmonicity through any degree loss.
Successive maxima reduce to unit parameters, where normalization changes the circle-root case only by a unit scalar.
Restoring the original leading coefficient and exterior scalars adds exactly \(m(Y)\).
For \(P\) the operator agrees with (1), and the exterior root of the monic \(F\) ensures strict positivity.
If \(k\) roots of \(P\) are exterior, \(m(P)\le k(-\log R)=O(ks)\).
Thus \(k=o(1/s)\) would suffice since \(\operatorname{arcosh}\lambda\to0\).
The annulus alone gives only \(O(E)\), and this review establishes neither the required count nor Task completion.

### Sources and comparisons

I checked the identified passages through the source units below and accepted the one-variable measure convention, Jensen's centered formula and the disk version of Rouché at those scopes.
I did not re-audit the original proofs.
The symmetric one-step moment estimate agrees with Hoeffding's endpoint interpolation on printed page 22, applied separately to each conditional distribution.
The proof in v7 supplies the iteration in place of the independent-sum hypothesis of his Theorem 2.
C916 v5 preserves a prescribed jet before rational approximation, whereas the new finite choices extend integrality through \(n\).
The Bannon and Feldman comparison agrees with the recorded affine correction and Gaussian integer rounding on pages 4–5 of v1.
At radius two the Taylor coefficients of an entire function are bounded by a fixed constant times \(2^{-j}\), forcing eventual zero for integer or Gaussian integer coefficients.
The finite induction alone leaves the later coefficients uncontrolled.
No realization theorem, general infinite-divisor proof or accompanying formalization is used or assessed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0980_v7.md#result) | All sufficiently large integers, common absolute constants, simultaneous conclusions for every retained list, (1)–(2) and the remaining sufficient condition. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0980_v7.md#rounding) | Formal cancellation, rational choices, integral tie case, (3) and comparisons. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G0980_v7.md#balance) | Adaptive moment estimate, grid interpolation, (4) and number of unrestricted continuations. |
| [Finding](#finding) | [Coupling](../../claims/Yin_C_G0980_v7.md#coupling) | Uniform (5)–(7), signs and existence of a nearby solution. |
| [Finding](#finding) | [Zero locations](../../claims/Yin_C_G0980_v7.md#annulus) | Backward bounds, common choice of radius, (8)–(10), strict boundary inequalities and all three polynomials. |
| [Finding](#finding) | [Measure transfer](../../claims/Yin_C_G0980_v7.md#transfer) | Arbitrary complex polynomials of positive degree, repeated roots, parameter maxima and resulting conditional implication. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0980_v5.md#recurrence) | Equations (1)–(3) for general signed integer lists, coefficient matching and weight ratios. |
| [Finding](#finding) | [Reversal and derivative](../../claims/Yin_C_G0980_v5.md#circle) | Reversal identity and disk averages only, with the hypotheses for each use checked separately. |
| [Finding](#finding) | [Circle inequality](../../claims/Yin_C_G0980_v1.md#construction) | Cauchy–Schwarz and the zero-free factors in the mean bound for two inner functions. |
| [Finding](#finding) | [Parameter maximum](../../claims/Yin_C_G0904_v28.md#contraction) | Bounded-degree continuity, subharmonicity and successive maxima only. |
| [Finding](#finding) | [Earlier exponential](../../claims/Yin_C_G0916_v5.md#realization) | Comparison of the cancelled jet and subsequent rational approximation only. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, leading scalar, multiplicity and circle zeros. |
| [Finding](#finding) | [Disk count](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with holomorphic quotients, strict inequality and multiplicity. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) and integrable boundary logarithms. |
| [Finding](#finding) | [Moment estimate](../literature/Hoe63/Yin_U001.md#independent-sum) | Attribution of the one-step interpolation in (4.11)–(4.16) only. |
| [Finding](#finding) | [Finite correction](../literature/BF26/Yin_U001.md#bf26-u001) | Comparison with Lemma 6, Claim 8 and the finite-support paragraph of v1 only. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) | Meaning of the sufficient small-measure condition only. |
