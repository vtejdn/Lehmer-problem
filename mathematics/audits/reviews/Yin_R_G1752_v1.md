---
author: Yin
---

# Independent whole-proof review of the degree-38 Salem construction in C0917 v153

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (1)–(4), the endpoint lift and the explicit example at their stated mathematical scope.**
I found no proof gap or unresolved mathematical premise.
The carry conclusion is a lower bound with an exact value of \(\eta_5\).
In line 9, “bounds the carry count” would clarify that the exact cardinality is not asserted.
The source attribution for the power assertion should be supplied as indicated below.
This finding makes no adoption or Task decision.

At 2026-12-13T12:02 UTC I reached this finding for Yin, the human record author, as a separate Codex reviewer outside proof development and repair.
I received the fixed input and review instructions without proposer discussion or defense.
I inspected all 168 lines of [C0917 v153](../../claims/Yin_C_G0917_v153.md#statement), 9,283 bytes, SHA-256 `FB793960254B2DF008C2B7C5FA47F9D045782C078B4E2D25A4B52165230894DA`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input independently of that base.
I formed my findings from the candidate, the actual mathematical inputs and independent exact calculations before consulting project review conclusions.

### The lift, including both endpoints (lines 32–59)

With \(V,R\) fixed, \(H_L/(-L)=V-(tV+R)/L\) converges uniformly on each bounded interval.
Choose disjoint neighborhoods of the \(g-1\) simple roots, with opposite signs at the two test points for each interior root.
If \(V(2)=0\), the test point just inside has \(V<0\), hence eventually \(H_L>0\), opposite to \(R(2)\).
If \(V(-2)=0\), the inside sign of \(V\) is \((-1)^{g-2}\), so the sign of \(H_L\) there is eventually \((-1)^{g-1}\), opposite to \(R(-2)\).
These checks cover either endpoint alone, both together and \(g=2\).
Select one interior zero from each neighborhood.
Dividing out those \(g-1\) real linear factors leaves a real linear polynomial.
The trace sum is \(L-[t^{g-2}]V-[t^{g-1}]R\), so this last root is \(L+O_{V,R}(1)>2\) eventually and all roots are simple.

In this range also take \(L>2+\sup_{[-2,2]}|R|\).
Coprimality excludes a common zero, so \(0<|V(y)|=|R(y)|/(L-y)<1\) at every bounded root.
A proper factorization over the rationals would give a nonconstant monic integral factor supported there, since only one simple root is outside.
The product of \(V(y)\) over that factor is a nonzero integer (its resultant with \(V\)) of modulus below one.
This proves irreducibility of \(H_L\).
The size inequality is used after locating the roots.

For the large trace \(x\), irreducibility and \(g\ge2\) give a real embedding sending \(x^2-4\) to a negative number.
Thus adjoining \(\lambda>1\) with \(\lambda+\lambda^{-1}=x\) doubles the degree, since \(x\in\mathbb Q(\lambda)\) and the quadratic discriminant is nonsquare.
In \(z^gH_L(z+z^{-1})\) the top trace power alone supplies the two extreme coefficients, both one.
This integral reciprocal polynomial has degree \(2g\) and vanishes at \(\lambda\), so it is the minimum.
The distinct trace pairs give \(\lambda,\lambda^{-1}\) and \(2g-2\) simple circle roots.
A torsion conjugate would force \(\lambda\) to be torsion, so every positive cyclic period is nonsingular.
For each positive integer power, transitivity sends any fiber on the conjugates bijectively to the exterior fiber, which has size one by modulus.
This proves the power assertion in line 17 with the convention of line 57.
The total logarithm is \(\log\lambda\to\infty\) for fixed data.

### Grid, signed determinants and transfer (lines 62–104)

The recurrence gives monic \(C_j\) for \(j\ge1\).
Inversion pairs the 34 nonidentity roots, with distinct traces because each trace determines its quadratic.
The centered geometric sum therefore accounts for all 17 simple zeros of \(D\), and \(D(2)=35\).
The remaining trace \(2\) makes \(V\) monic of degree 18.
Multiplication by \(u\) verifies
\[
 \Phi_{42}=1+z-z^3-z^4+z^6-z^8-z^9+z^{11}+z^{12},
 \qquad b=C_6+C_5-C_3-C_2+1 .
\]
Indeed \(u(z^7)\) has the simple primitive sixth and forty-second roots.
Hence \(b(2)=1\) and \(b\) has no zero on the trace grid.
Taking the negative of the remainder of \(b^k\) modulo the monic \(V\) gives integral \(R\) of degree below 18 with \(R(2)=-1\) and no common zero with \(V\).
It yields (3) for every \(k\ge1\), including negative monomial exponents since \(w\ne0\).

For each \(m\mid35\), \(-1\) is absent and \(3\) is coprime to \(m\).
Thus the product of \((1+w^3)/(1+w)\) is one.
Seventh powering has fibers of size \(\gcd(7,m)\) over the grid of order \(m/\gcd(7,m)\), where the same product is one.
The monomials multiply to one by inversion, leaving \((-1)^m=-1\) even at \(m=1\).
Reciprocity gives \(F_1=P_L\), and \(\det F_a(S_m)=\prod_\beta(1-\beta^{am})=(-1)^{38}\operatorname{Res}(P_L,z^{am}-1)\).
This checks the signed and absolute conventions and the hypotheses of v152 at \(p=7,n=5\).
Unimodular multiplication is surjective over the integer lattice, so the preimage of one gives a ring inverse and both indicated quotients are trivial.

For \(z^5=1\), the fiber \(w^7=z\) has product \(z\) and \(\prod_w(1-\beta w)=1-\beta^7 z\).
The full conjugate list gives \(F_7\) with no reversal, and the same computation for \(u\) gives \(u(z)\) because \(7\equiv1\bmod6\).
The numerator is consequently \(-z^{19-6k}u(z)^{6k}\).
The denominator is \(-z^{19-6k}(u(z^7)/u(z))^k\).
This gives exactly (4) in the order \(F_7/F_1\).

### The integral example and the constants (lines 106–159)

For \(k=1\), \(\deg b=6\) gives \(R=-b\).
The identity \(D(2\cos\theta)=\sin(35\theta/2)/\sin(\theta/2)\) gives the displayed \(V\)-values, including \(j=17\) at \(-2\).
Concavity gives \(4\sin(\pi/70)\ge4/35\), and each of the twelve factors of \(\Phi_{42}\) on the circle has modulus at most two.
Since \(4(100000-2)=399992>143360=35\cdot2^{12}\), the 18 samples decrease in trace with signs of \(H_L\) alternating from positive to negative.
They give 17 intervening roots, one more between the first sample and \(2\) by \(H_L(2)=-1\), and a nineteenth above \(2\) by monicity.
Also \(99998>4096\), so the resultant proof applies at this very parameter.

I checked the trace and ordinary polynomial coordinates by exact integer arithmetic in Python.
Expanding \(b\) gives coefficients \((1,8,8,-6,-6,1,1)\) in increasing degree.
Multiplying \(z^{18}V=(1-z)(1-z^{35})\) by \(1-100000z+z^2\) and subtracting \(z^{13}\Phi_{42}\) reproduces the full reciprocal degree-38 input.
I obtained \(\operatorname{Res}(H_L,V)=1\) and \(H_L(-2)=-400009\).
As a separate irreducibility check, I reduced \(H_L\) modulo five and obtained the coefficients in increasing degree
\[
 (4,0,0,2,0,4,0,1,2,3,0,2,2,4,1,0,2,2,4,1).
\]
Its values at \(0,1,2,3,4\) are \(4,4,4,1,1\).
Starting at \(t\), replacing each exponent \(i\) by \(5i\) and reducing by this monic row 19 times gives \(t\).
Thus the orbit of any root under fifth powering has length dividing the prime 19 and cannot have length one.
Its 19 distinct elements are roots of the same irreducible factor.
This independently checks the trace degree, and the real embedding above then gives degree 38.

For integer coefficient vectors I folded indices modulo five and multiplied by cyclic convolution.
I obtained the stated rows \(u,v,g_0,f_0,t_0\), with \(g_0\) from \(\Phi_{42}\), \(f_0=u^6\) and
\[
 \begin{aligned}
 u g_0&=(1,0,-1,0,1)=v,\\
 g_0t_0&=(-104,129,-104,40,40)=f_0,\\
 vt_0&=(-104,273,-337,273,-104)=u^7,\\
 t_0\cdot(883,273,-714,-714,273)&=(1,0,0,0,0).
 \end{aligned}
\]
The determinants of all five rows are \(+1\), also following from those of \(u,v\) and the displayed products.
Thus evaluation at the shift gives \(T_{7,5}=t_0(S_5)^k\), an integral unit.
For the explicit polynomial I independently computed the integer determinants of the multiplication matrices with columns \(z^jP\bmod(z^m-1)\) by fraction-free elimination.
In order \(1,5,7,35\) they gave \((-1,-1,-1,-1)\).
The reduced rows are
\[
 P=-z^{13}g_0=(-1,2,2,-1,-3),\qquad
 F_7=-z^{13}f_0=(104,-40,-40,104,-129)=P t_0 .
\]

I also recomputed the entire powered polynomial before folding.
From \(-zP'/P=\sum_{i\ge1}t_i z^i\) one has \(t_i=\sum_\beta\beta^i\), so the negative sign in \(j a_j=-\sum_{i=1}^j t_{7i}a_{j-i}\) is required.
I used all indices through \(7\cdot38=266\), with exact division through \(j=38\).
For \(s=0,\ldots,38\) the resulting polynomial at \(s\) agreed with the determinant of multiplication by \(P(w)\) modulo \(w^7-s\).
For \(s\ne0\) this determinant is the product over the seven distinct roots of \(w^7=s\), and at zero it is \(P(0)^7=1\) by triangularity.
Agreement at 39 points checks the degree-at-most-38 polynomial in full.
Folding it gives the same signed row above.

### Spectrum, carries and limits (lines 15–30 and 155–168)

The nontrivial traces solve \(t^2+t-1=0\) by dividing the fifth cyclotomic sum by \(z^2\).
Seventh powering exchanges these two pairs.
In \(u(z)^7/u(z^7)\) the phases cancel, and the negative values \(-\varphi^{-2},-\varphi^2\) of \(t-1\) give positive ratios \(\varphi^{-16},\varphi^{16}\), each twice.
The value at one is one.
The normalized character vectors \(5^{-1/2}(z^{-j})_{j=0}^4\) diagonalize \(S_5\) unitarily, so the singular values are the moduli of the powered ratios.
Exactly two expanding values give \(5\eta_5=32k\log\varphi\).

I checked the lower bound of v152 (1) directly.
For \(T=T_{7,5}\) and \(K=|\mathcal K_5(T)|\), rounding covers \(TQ_5\) by the \(K\) closed unit cubes, including ties.
Restricting to input coordinates \(J\) and projecting to \(I\) with \(|I|=|J|\) covers a parallelotope of volume \(|\det T_{I,J}|\) by at most \(K\) unit cubes.
The empty minor is one and \(K\ge1\).
Expanding the Gram determinant of the vertically stacked \(I_5,T\) gives the squared minors, since the chosen identity rows remove their own columns.
Hence
\[
 e^{10\eta_5}\le\det(I_5+T^\top T)
   \le \binom{10}{5} K^2 \le 4^5 K^2 .
\]
This gives precisely \(32k\log\varphi-5\log2\) as a lower bound for \(\log K\).

With \(j=p=7\), \(A=1\) and \(B=u^k\), v111 (3) uses \(u(z^7)^kF_7-u(z)^{7k}F_1\).
Both multipliers are units on this grid, and (4) makes the difference zero there.
As a check on the whole-circle limitation, the difference has zero constant term and linear coefficient \(-t_7+t_1+7k\).
At fixed \(k\) this coefficient is asymptotic to \(-\lambda^7\) as \(L\to\infty\), since the other 37 conjugates have modulus at most one.
After removing the factor \(z\), the logarithmic measure is at least the logarithm of the absolute value of this coefficient for all sufficiently large \(L\).
Thus even the corrected measure has no uniform upper bound from this grid cancellation.
The exponent \(k\) here belongs to \(B\), while \(j/p=1\).
The growing-prime-power limit of v111 and the sampling and small-measure tests of v152 are unused.

A bounded total measure bounds each coefficient of index \(38-i\) by \(\binom{38}{i}e^{m(P)}\).
Only finitely many integer inputs would then be possible, whereas \(\varphi^{16k}\) distinguishes the transfers.
Indeed (3) gives \(|P(w)|=\varphi^{4k}\) on one fifth-root pair, while each linear factor is bounded there by twice the maximum of one and its root modulus.
Thus \(m(P)\ge4k\log\varphi-38\log2\) for any allowable choices of \(L\).
The obstruction concerns bounds from the quotient groups alone.
It leaves the regime \(m(P)\to0^+\) untouched and resolves neither alternative of the unrestricted contract.

### Dependency evidence and source completeness

I checked v152 lines 12–48 and 60–107 at the uses above, then compared [R1751](Yin_R_G1751_v1.md#finding).
The initial 7,530-byte input matches the digest in that finding.
I rechecked the relevant passages of v152 after its assessment appeared.
Through line 153 the only change is the Cauchy–Binet citation at line 41, which resolves the attribution issue in R1751.
I used the source checks in [R1620](Yin_R_G1620_v1.md#finding) and [R1643](Yin_R_G1643_v1.md#finding) for [Knill, arXiv:1306.0062v3, Corollary 8, p. 16](https://arxiv.org/pdf/1306.0062v3#page=16) with both real matrices equal to \(T\) and parameter one.
Equivalently, take the full-size expansion for the stacked matrix used above.

The description of v49 agrees with its interpolation for compatible nonzero dyadic data and arbitrarily large measure.
Its 23,320-byte proof prefix matches [R1573](Yin_R_G1573_v1.md#finding).
It supplies provenance only, since the endpoint argument here stands on its own.
I compared [R1693](Yin_R_G1693_v1.md#finding) after checking the current v111 conventions and correction directly.
Its reviewed bytes differ from the current proof, and I use no earlier verdict to establish the substitution.

I checked [Den09, §1, pp. 1–2](../../literature/pdf/Den09.pdf#page=1) for the Haar probability convention and [Hay59, Part I, (1.2), printed p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) for the centered formula with boundary zeros.
Here \(P(0)=1\) and the only interior zero is \(\lambda^{-1}\), giving \(\log\lambda\) without degree division.
The [height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) does not affect this use.

**Attribution follow-up for v153, lines 54–57.**
I checked the definition, Lemma 2 and Proposition 3(i) with their relevant proofs in [Smyth, *Seventy years of Salem numbers*, pp. 1–3](../../literature/pdf/Smy15.pdf#page=1).
The signature with \(2g\ge4\) meets the definition, and Lemma 2 on p. 2 gives precisely the assertion about positive powers.
Proposition 3(i) describes the corresponding trace field once the quadratic index has been proved.
Cite [Smy15-U001](../literature/Smy15/Yin_U001.md#smy15-u001) at this passage, in particular Lemma 2 for line 57.
The local proof is complete, so this is a source credit issue only.
I found no further source issue at the uses reviewed.
The calculations check the written mathematics independently, without certifying the development history, extending the finding to subsequent applications or claiming proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v153 statement](../../claims/Yin_C_G0917_v153.md#statement) | All quantifiers, degree, signature, powers, nonvanishing, (1)–(2), integral unit and unbounded total measure. |
| [Finding](#finding) | [v153 lift](../../claims/Yin_C_G0917_v153.md#lift) | Both endpoints, simple roots, resultant, quadratic extension, irreducibility, positive powers and fixed-data limit. |
| [Finding](#finding) | [v153 construction](../../claims/Yin_C_G0917_v153.md#construction) | All traces and remainders, four cyclic products, full fiber calculation, signs and (3)–(4) for all \(k\ge1\). |
| [Finding](#finding) | [v153 example](../../claims/Yin_C_G0917_v153.md#explicit) | Explicit parameter, all root and size bounds, both degrees, cyclic rows, determinants, full seventh power, eigenvalues and carry constants. |
| [Finding](#finding) | [v153 limits](../../claims/Yin_C_G0917_v153.md#limits) | Unit removal, linked correction on the grid, both measure regimes and limits of the obstruction. |
| [Finding](#finding) | [v152 statement](../../claims/Yin_C_G0917_v152.md#statement) | Closed cubes, ties, singular values, natural logarithms and the lower half of (1). |
| [Finding](#finding) | [v152 volume](../../claims/Yin_C_G0917_v152.md#volume) | Projected minors and the Gram determinant estimate at dimension five. |
| [Finding](#finding) | [v152 transfer](../../claims/Yin_C_G0917_v152.md#transfer) | Shift, full list, resultant signs, quotient orders, transfer direction and (2) for the indicated periods. |
| [Finding](#finding) | [v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | Power convention and admissible factors in (3) at \(j=p=7\) only. |
| [Finding](#finding) | [v49 interpolation](../../claims/Yin_C_G0917_v49.md#interpolation) | Comparison with the earlier interior construction only. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and one-variable root convention. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Unit radius, nonzero center and integrable boundary zeros. |
| [Finding](#finding) | [Smy15 Salem numbers](../literature/Smy15/Yin_U001.md#smy15-u001) | Attribution for positive powers and comparison with the quadratic trace description. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Measure and unrestricted scope for comparison only, without completion review. |
