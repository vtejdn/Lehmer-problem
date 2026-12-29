---
author: Yin
---

# Independent review of integral traces of cyclic matrix products

<a id="finding"></a>
## The measure bound and the obstruction at prime lengths

At 2026-12-29T16:58 UTC I completed an independent review for Sheng Yin of [the trace construction](../../claims/Yin_C_G0985_v1.md#product), including all four sections and (1)–(7).
The file before assessment had SHA-256 `0088E4A0B8FF509794078E557CEF59F42FAB623AA13402E4E48175DDA414DA69`.
I worked as an isolated Codex agent outside proof development and received no development discussion or author defense.
I formed and reported my initial findings from the candidate, the mathematical text of the interval result and the unrestricted contract before consulting prior assessments, reviews, source records or strategy comparisons.
I found the statements and proofs valid within their stated hypotheses.
In particular, the obstruction at odd prime lengths needs more arithmetic information than the proof extracts from integrality of the trace alone.

### The whole polynomial

Each matrix entry contributes a power of \(z\) equal to the column bit and a parameter exactly when the two bits differ.
Closing the word gives (1), and complementation preserves its weight in the parameters.
This proves reciprocity even after changing \(a_0\).
The two constant words fix the leading and constant coefficients, so \(V\) vanishes at zero and has degree below \(n\) if nonzero.
At one the two eigendirections give the stated products, and the factors \(1-a_i\) for \(i\ne0\) are positive.
Thus (2) gives the sign change between zero and one and a reciprocal pair off the circle.

In the open parameter interval the determinants \(z(1-a^2)\) are nonzero for \(0<|z|<1\).
The strict disk inequality ensures a nonzero denominator even on the boundary.
The product and its square therefore send the closed disk into its interior, whereas a traceless invertible matrix has scalar square.
The constant term excludes zero, and reciprocity then excludes exterior roots.
Monicity preserves the conclusion at both endpoints by continuity.
The disk root of the original trace then rules out \(V=0\).

I checked the upper bound in the [interval argument](../../claims/Yin_C_G0980_v9.md#slit) and its selected independent review.
The inverse slit map followed by the disk automorphism sends zero to zero with nonzero derivative.
Since there is no common disk root with \(V\), this preserves the zero orders of \(F\) in the disk, where the product of root moduli is \(e^{-\mu}\) by monicity and reciprocity.
The disk estimate thus counts every exterior root with multiplicity.
For \(a=\varepsilon\) and \(b=2+\varepsilon\), cross multiplication in (3) gives \(\cosh\mu\le1+\varepsilon\) since \(\mu>0\).
Thus \(\mu\le\operatorname{arcosh}(1+\varepsilon)\to0\), which would give \(L=1\) if integral examples existed for arbitrarily small \(\varepsilon\).

### Local integrality

Cyclic shifts give Galois invariance in the field case, and the indicated vertex reflection induces exactly the claimed edge reflection.
Both families of invariant polynomials have even squarefree monomials, with repeated occurrences counted at their full multiplicities.
At a denominator prime, coprimality leaves just one parameter \(a_i\) of negative valuation.
Removing \(a_i\) from a monomial containing it leaves an odd set of indices outside \(i\).
Reflection interchanges the elements of \(I\setminus\{i\}\) in pairs because \(n\) is odd, so it cannot preserve the odd set.
Hence the monomials pair with equal coefficients, and (4) makes the reduced products opposite modulo \(\mathfrak p^e\).
This recovers the full missing valuation without division by two.
Integrality at every prime and rationality give ordinary integers.
For the trace alone, the part independent of \(a_i\) is locally integral, so subtracting it proves necessity as well as sufficiency of the coefficientwise derivative test.

### Nonzero parameters at odd prime lengths

The inequality \(1\le\varepsilon 2^{n-1}\) forces \(n\to\infty\).
If \(\Delta>3+2\log(4n)\), omitting up to three indices loses at most three units of deficit.
The exceptional factor costs at most two, and the \(2n\) group elements give the strict bound below one for the indicated integer sums.
Division by the nonzero full product gives \(2\sum_i b_i=0\) and the vanishing of \(T(j,k)\) for distinct \(0,j,k\).
For \(j\ne0\), shifting the summation index gives
\[
T(j,j)=\sum_t b_t^2(b_{t+j}+b_{t-j})=T(j,0).
\]
The row sum vanishes, forcing both terms to vanish, and symmetry and the row at zero settle the last entry.

The two Fourier transforms of the translated factors give phases \(\zeta^{ut}\) and \(\zeta^{vt}\) in the forward term and opposite phases in the reflected term, yielding (6).
For prime \(n\) the translate \(((1+X)^n-1)/X\) is monic, reduces to \(X^{n-1}\) modulo \(n\) and has constant term \(n\).
This meets [Conrad's monic Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001), Theorem 4.1.
The tower law and \([K:\mathbb Q]\in\{1,n\}\) force the same degree \(n-1\) over \(K\).
A vanishing nonzero frequency would thus make all coefficients \(b_i\) equal, contrary to their zero sum and nonvanishing.
Dividing (6) gives the claimed character law, including opposite frequencies by the reciprocal ratios.
Fourier inversion gives \(b_i=-b_{c-i}\), impossible at the unique solution of \(2i=c\).
This proves (7) since \(\sum_i a_i^2=n-1-\Delta+(1+\varepsilon)^2\).

For \(h\ge cn\) with fixed \(c>0\), the logarithm of the endpoint product bound is at most \(n\log 2-cn\log(cn/(3+2\log(4n)))\) for large \(n\).
Thus \(h=o(n)\), also allowing \(h=0\).
Either global sign leaves at least \(k\) minus signs, of which at most \(h+1\) are lost to nonpositive or exceptional parameters.
The remaining \(\ell\sim n/2\) selected factors have sum at most \(\delta=O(\log n)\).
The resulting bound on \(|W(x)|\) tends to zero uniformly in the sign vector, and integrality from (5) forces exact vanishing before summation.

Summing over the sign vectors selects \(C_k\) and \(C_{n-k}\) once per group element.
For either index \(j\), counting the positive parameters in each product for \(e_j\) gives \((j-h)e_j\le\delta e_{j-1}\), since \(r_i\le1-a_i\) for \(a_i>0\).
Here \(j-h\sim n/2\) and \(e_{j-1}>0\).
The ratio therefore tends to zero while \(r_0\le-3\) and the prefactor is negative.
Both coefficients are strictly positive, contradicting the vanishing sum.

I used the existing source inspections for the root product and the monic irreducibility test and found no unresolved source issue affecting these uses.
I did not re-audit the original publications, the other assertions about optimal intervals or the development history.
This review leaves open the construction from grouped coefficients alone, the cases outside the prime obstruction and the unrestricted problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Trace and measure](../../claims/Yin_C_G0985_v1.md#product) | All odd lengths at least three, the stated real parameters, (1)–(3), both endpoints and the implication for arbitrarily small positive parameters. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0985_v1.md#reflection) | Both coefficient fields, coprime ideals, all prime powers, and (4) implying integral coefficients and (5) with multiplicities. |
| [Finding](#finding) | [Prime obstruction](../../claims/Yin_C_G0985_v1.md#prime) | Nonzero parameters in both settings, odd primes, (5) and \(F(1)\le-1\), all frequencies in (6), (7) and the uniform sign contradiction. |
| [Finding](#finding) | [Remaining conditions](../../claims/Yin_C_G0985_v1.md#remaining) | Exact local derivative condition under coprimality and limits of the obstruction. |
| [Finding](#finding) | [Interval bound](../../claims/Yin_C_G0980_v9.md#interval) | Upper bound for a real monic reciprocal polynomial of positive total logarithmic measure with arbitrary root multiplicities. |
| [Finding](#finding) | [Disk argument](../../claims/Yin_C_G0980_v9.md#slit) | Upper bound from the disk map, including the zero orders and normalization used in (3). |
| [Finding](#finding) | [Interval decision](../../claims/Yin_C_G0980_v9.md#decision-interval) | Selected upper bound and review for the real interval. |
| [Finding](#finding) | [Interval review](Yin_R_G2690_v1.md#finding) | Independent coverage of the disk estimate with full multiplicities. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and total root product including circle roots. |
| [Finding](#finding) | [Irreducibility](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 applied to the translated prime cyclotomic polynomial over the rationals. |
| [Finding](#finding) | [Full contract](../../tasks/Yin_T_G0002_v1.md#contract) | Meaning of the infimum and the sufficient sequence criterion only. |
| [Finding](#finding) | [Cyclic construction](../../strategies/Yin_S_G0061.md#cycle) | Comparison with the proposed entries and reflection residues. |
| [Finding](#finding) | [Reciprocal sums](../../strategies/Yin_S_G0058.md#intervals) | Context of the interval comparison only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the identified continuation only. |
