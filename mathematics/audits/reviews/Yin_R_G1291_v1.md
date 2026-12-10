---
author: Yin
---

# Review of mixed relative norms at distinct primes

On 2026-12-10T20:56 UTC I independently reviewed the four sections of the completed G0147 version 39 candidate.
I previously reviewed the primitive rotation identity, conductor weight comparisons and some of the single-prime estimates cited in this family.
I did not develop the mixed relative norms, the mixed-array argument, the approximation bound or the torsion comparison in this candidate.
I checked the aligned identity in the completed version 36 candidate and independently factored the rotations in the required composite setting.
The original review covered the four sections before the fixed-upper-conductor paragraph was added to the first section.
I checked that paragraph in the final candidate on 2026-12-10T21:00 UTC, after the proposed identity and its intended interpretation had been supplied to me.

<a id="finding"></a>
## The mixed congruences hold for the actual relative norms and force the asserted approximation cost

The factors \(\omega^{-d}Q(\omega X)\) are monic and Galois conjugation permutes them over all primitive rotations of fixed order.
Their product has integral coefficients since they are algebraic integers fixed by the rational Galois group.
When \((m,D)=1\), the relative Galois group over \(\mathbb Q(z)\) runs over all primitive \(c\)-th roots \(\omega\), while the map \(z\mapsto z^{D/c}\) permutes the lower primitive orbit.
Every primitive \(mc\)-th root occurs once as the product of the two orbit coordinates.
Consequently the mean of the log absolute relative norm is \(\varphi(c)V_{a,mc}\), with the full multiplicity factor and nonnegative signed mean.
On multiplying all rotation products for \(c\mid D\), the roots give \(Q_{[D]}(X^D)\).
The substitution \(X\mapsto X^D\) also permutes the primitive \(m\)-orbit.
Thus the full divisor sum equals \(V_{aD,m}\), bounding the subgrid sum by nonnegativity.

On a fixed \(p\)-line the other coordinates give an integer \(c'\) prime to \(p\).
Raising the roots of \(E_{c'}^{P_{[a/p^h]}}\) to \(p^h\), where \(h=v_p(a)\), permutes their primitive rotation factors without changing any multiplicities and yields \(W=E_{c'}^Q\).
Thus the Frobenius digit congruence for the full monic polynomial gives \(W_{[p^t]}\equiv W\bmod p^{1+h}\) for every \(t\ge0\).
The composition of the two primitive rotation products is exact by the bijection of rotations at coprime orders, with \(\omega^{-d}\) precisely the monic normalization at the input degree.
Putting \(Z=X^{D/(c'p^J)}\), the full-product quotient for a depth \(j_p\) gives
\[
 B_{\mathbf j}W_{[p^{j_p-1}]}(Z^{p^{J-1}})
           =W_{[p^{j_p}]}(Z^{p^J}).
\]
After reduction, the factors multiplying every \(B_{\mathbf j}\) on this line coincide and are monic.
A monic polynomial is a nonzero divisor over the coefficient residue ring even at a higher prime power, by examining the leading term of a nonzero product.
This proves coefficientwise congruence with no inversion at any cyclotomic value.

Equal sums of positive and negative coefficient multiplicities on each \(p\)-line give congruent products from that line.
Multiplication over the lines and coprimality of the rational prime powers establish the asserted product modulus.
Let \(R\) be the largest modulus among the roots of \(Q\), strictly larger than one by positive logarithmic measure and monicity.
Rotation does not change this radius, and the substitution \(X^{D/c}\) gives largest root modulus \(R^{c/D}\).
Unique factorization distinguishes the \(c_{\mathbf j}\), so the largest radius from all nonzero entries of the array occurs on one side alone and cannot be canceled on comparing the two polynomials.
All degrees are \(dD\prod_{p\in S}(1-1/p)\), and \(BJ^r dD\) bounds each product degree.
Summing the degree bound over at most \((2B+1)^{J^r}\) arrays yields the common exceptional totient budget.
Off these orders the difference divided by the product modulus has a nonzero integral norm.
The pointwise triangle bound costs one \(\log2\), and either of the two product log means is at most \(B\sum \nu_{\mathbf j}\).
Subtracting the appropriate mean gives each direction in (2).

For the interval assertion, stages can be fixed until \(u_i,\log(2d_i)\) are sufficiently large to realize both little-oh restrictions with error at most the inverse stage index.
The floors in \(C_i\) give \(C_i\mu_i\le1/u_i\); multiplication by \(1+v_p(a_i)\) in logarithmic units recovers the lost rounding on summation, giving the stated lower bound \(u_i-\log u_i\).
The actual powered measure approaches \(t\) from at most \(t\) and full degree persists under all subsequent powers by the seed property.
The exceptional totient budget is \(o(d_i\log(2d_i))=o(M_i^2)\); its natural count is \(o(M_i)\).
For growing primes the noncoprime count is also \(o(M_i)\) since \(r\) is fixed.
For fixed primes the coprime natural fraction is the finite Euler product as stated.
At cutoff a fixed multiple of the critical scale, the harmonic inequality bounds the normalized harmonic mean of \(B_iV_{a_iD_i,m}\) by \(O_{L,t}(B_i(1+D_i))=o(u_i)\).
Nonnegativity and Markov give a uniform pointwise little-oh of \(u_i\) outside a vanishing harmonic fraction.
The harmonic-to-counting bound and the \(O_L(1/M_i)\) maximum individual normalized totient weight give the same common set for all three weights, together with the exceptions already removed.
This accounts for the quantifiers over every bounded zero-line array before choosing any approximation.

On a genuine box with two distinct values in every coordinate the alternating sum of each proposed summand vanishes identically since it omits one coordinate.
Its alternating coefficient array is admissible, so the mean absolute value of the corresponding relative-norm sum is at least \((2-o(1))u_i\).
Adding the \(2^r\) proposed approximation errors on this box contradicts that bound if each satisfies (4).
For a subset of density \(\delta\), in dimension \(r\) condition on both sampled last coordinates and apply the induction hypothesis to the intersection of the two slices.
Averaging and convexity raise their expected intersection density to the power \(2^{r-1}\).
That density equals \(\mathbb E_x(\mathbb E_y f(x,y))^2\ge\delta^2\), giving the lower probability \(\delta^{2^r}\).
A box with a repeated coordinate has probability at most \(r/J\), so absence of true boxes proves the stated power bound on \(\delta\).
For the zero approximation the fixed slack can be sent slowly to zero since the error in (3) is uniform.
Splitting the absolute value into its two one-sided parts then costs at most half the individual signed mean, which is uniformly \(o(u_i)\) by (1) and the preceding Markov bound.
The result concerns the actual products on the common lower orbit, with no requirement that the associated upper orders lie in the initial window.

Möbius inversion leaves precisely the squarefree quotient divisors \(p_T\) of \(c_{\mathbf j}\).
Substitution into the full rotation product therefore gives the factors \(Q_{[c_{\mathbf j}/p_T]}(X^{D/p_T})\) with signs \((-1)^{|T|}\).
For \(Q=\Phi_n\) and primes coprime to \(n\), all these full power polynomials equal \(Q\), including when some exponents are one.
The remaining expression is independent of the depth vector, so every mixed difference vanishes wherever the logarithms are defined.
I found no gap in the four sections at the scope of the original review.

<a id="radical"></a>
## The updated grid has the same upper orbit at every depth

Write \(s=\operatorname{rad}(c)\) and \(h=c/s\).
For a primitive \(s\)-th root \(\eta\), every solution of \(\omega^h=\eta\) satisfies \(\omega^c=1\).
For each prime \(p\mid s\), the order equation gives \(\max(0,v_p(\operatorname{ord}\omega)-v_p(h))=1\), so the order of every such solution is exactly \(c\).
These \(h\) roots exhaust the fiber, including the case \(h=1\).
For every root \(\alpha\) of \(Q\) the product of \(X-\alpha/\omega\) along the fiber is \(X^h-\alpha^h/\eta\).
Multiplying over primitive \(\eta\) and every root of \(Q\) with its multiplicity proves the asserted monic polynomial identity.
In the grid every depth has \(s=\operatorname{rad}(D)\) and \(hD/c=D/s\).
Consequently \(B_{\mathbf j}(z)=E_s^{Q_{[h]}}(z^{D/s})\), and the coprimality of \(m,D\) gives the same primitive \(m\)-orbit in the lower field under this substitution.
The relative Galois group runs over the \(\varphi(s)\) primitive rotations at this fixed upper order \(sm\), giving the exact sum of their logarithms for each \(b_{\mathbf j}\).
In particular \(\varphi(c)V_{a,mc}=\varphi(s)V_{ah,ms}\), and the previously checked mixed inequalities transfer pointwise to this common-field presentation.
The lower bound for the mixed logarithmic sums still uses the distinct-prime modulus and the unequal houses established in the original proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Radical compression](#radical) | self-reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Relative norm grid](../../claims/Yin_C_G0147_v39.md#grid) | Full rotations, orbit multiplicities, divisor sums, aligned exponents and cancellation of the common monic factor. |
| [Radical compression](#radical) | [Fixed upper orbit in the grid](../../claims/Yin_C_G0147_v39.md#grid) | Order of every root in the fiber, exact monic product, fixed lower substitution and common upper orbit with its full relative norm. |
| [Finding](#finding) | [Mixed arrays](../../claims/Yin_C_G0147_v39.md#mixed) | Line balance, product modulus, unequal houses, exception budget and both directional lower bounds. |
| [Finding](#finding) | [Interval and conductor sets](../../claims/Yin_C_G0147_v39.md#interval) | Parameter choices, exact degree preservation, growth of primes, simultaneous arrays and all three weights. |
| [Finding](#finding) | [Approximation obstruction](../../claims/Yin_C_G0147_v39.md#approximation) | Actual relative-norm transforms, deletion of lower-order summands on boxes, extremal probability, constants and torsion boundary. |
| [Finding](#finding) | [Full-list Frobenius digits](../../claims/Yin_C_G0911_v7.md#difference) | Coefficient congruence for the partly powered rotation product. |
| [Finding](#finding) | [Aligned primitive rotation identity](../../claims/Yin_C_G0147_v36.md#relative) | Single-coordinate factorization in the composite array and monic normalization. |
| [Finding](#finding) | [Degree-preserving descent](../../claims/Yin_C_G0911_v1.md#digits) | Actual reciprocal minima at all positive powers under gap failure. |
| [Finding](#finding) | [Exceptional totient count](../../claims/Yin_C_G0147_v23.md#density) | Cardinality from the combined degree budget. |
| [Finding](#finding) | [Finite harmonic norm inequality](../../claims/Yin_C_G0147_v6.md#harmonic) | Original-field estimate at exponent \(a_iD_i\) and the critical cutoff. |
| [Finding](#finding) | [Three conductor weights](../../claims/Yin_C_G0147_v24.md#window) | Transfer and normalized total masses for the common good set. |
| [Finding](#finding) | [Oscillatory torsion profile](../../claims/Yin_C_G0147_v27.md#profile) | Boundary comparison on powers coprime to the cyclotomic index. |
