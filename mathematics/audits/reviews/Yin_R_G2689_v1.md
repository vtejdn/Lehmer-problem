---
author: Yin
---

# Independent review of the prescribed disk zero and weighted trace estimates

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T15:27 UTC I verified the statements and proofs of [C980 v8](../../claims/Yin_C_G0980_v8.md#rounding) through (9) on the corrected undecided text with SHA-256 `2BE424013302DDF66E6F06ED84A8586ACA38096FA0AD3A735A416949F898CC9B`.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the initial text with SHA-256 `3C795379B814A7734FDCBD4C31590895B1AFDC1FAEF1041E0BD3460BAC258E46`, its mathematical inputs and the two cited theorem statements before reporting my initial findings.
Only then did I check the input decisions, relevant prior reviews and their bindings, and source records for applicability.
I received no development discussion or prior verdict on this text.
I verified that the author's changes were confined to the two signs discussed below and the introductory qualification of sharpness to allow cyclotomic multiples.

### Positive digits and the annulus

The ceiling changes the exponential by a factor at most \(e^m\), giving \(\beta^J/J\to32\).
The endpoint bound on \(\beta^j/j\) is uniform by convexity of its logarithm.
The next coefficient depends on \(e_j\) with slope one, so a closed interval of length one always allows that coefficient to be integral.
Below degree \(2J\) the omitted logarithmic tail enters its exponential at most linearly, and \(\sum_{i=J}^{2J-1}1/i<3/4\) eventually.
Thus \(\beta Q_{j-1}\ge\beta^J/4>2j\) for \(J\le j\le2J\).
From \(2J\) to \(4J\) the linear tail supplies at least \(\beta^J\), and from \(4J\) onwards the quadratic tail supplies at least \(j\beta^J/8\).
These bounds prove the strict sign by the differentiated recurrence.
On the circle of radius \(e^{-1/\sqrt j}\), the bound on \(W\) and Fourier coefficient extraction cost \(O(\sqrt j)\) in the logarithm.
The exponential has no zeros in the disk.

At fixed \(0<a<1\), both \(e^{-amJ}/m\) and \(e^{(1-a)mJ}/(mJ)\) have order \(m^{a-1}L^{-a}\).
The first half of the initial segment and the logarithmic loss from \(\beta\rho-1\) are of smaller order.
The positive tail gives the matching lower bound, which exceeds the \(O_a(L)\) logarithm available under any common polynomial digit bound.

In the middle equation of v5 the ratios increase in \(q\), and \(1/(2w_0)\) increases from zero to infinity.
For \(q=DN\) with \(D>0\) fixed, exponential decay on the first half dominates the subexponential digit majorant, including its whole tail starting at \(J\).
Here \(J=o(n)\), and \(n\exp(C\sqrt n)\rho_D^{\lfloor n/2\rfloor}\to0\) controls the rest.
This proves uniqueness and \(q/N\to\infty\) without invoking the simple circle root hypothesis of v5.

For \(K>C\) the omitted series costs \(O_K(\sqrt n e^{-(K-C)\sqrt n})\), and reflection costs at most \((n+1)e^{-(K-C)\sqrt n}\).
The middle term after division by \(1-z\) costs \(O_K(\sqrt n e^{-K\sqrt n})\).
Division by \(\exp W\) loses at most \(e^{C\sqrt n/K}\), so a fixed large \(K\) suffices.
Both comparison functions are holomorphic past \(|z|=R\), where \(m\sqrt n\to\infty\) makes the error strictly smaller than \(\beta R-1\sim m\).
The disk count with multiplicity gives simplicity, conjugation gives reality and substitution gives the claimed positive root location.
The same estimates apply at \(\rho<R\) eventually, with \(\beta\rho-1\asymp_a m\), so both finite expressions retain (2).
The degree is \(2n+2\), and reciprocity leaves at most \(n\) other exterior roots with total logarithmic contribution at most \(K\sqrt n\).

### The weighted infimum

The large solution satisfies \(mT=\log T=L+\log L+o(1)\) by substitution into \(mT=L+\log(mT)\).
For any constant-one integral series, eliminating its next coefficient by a power of \(1-z^j\) gives integral Euler exponents at every finite order.
Their sequence is \(-K\) applied to the logarithmic coefficients by divisor inversion.
Here \(v-f\) consists of the logarithmic coefficients of \(B/(1-z)\), giving the required congruence without convergence assumptions.

For fixed \(A\), \(j/T=1+O_A(1/\log T)\) on \(I_A\), and the proper divisors in \(Kf\) cost \(O_A(m\sqrt T\log T)=o(1)\).
For \(Kv-v\), each divisor map is injective on its own multiples and the weight ratio is at most \(e^{aA/2}T^{-a/2}\).
Summing \(1/k\) proves (5) with a factor tending to zero even at \(p=1\).
The cost through \(2T\), times one plus that factor, therefore dominates the weighted distance of \(Kf\) to the integers on \(I_A\).
Multiplying the \(p\)-th powers by \(mT^{ap}\) gives the mesh-\(m\) integral on \([-A,A]\) uniformly in the choice of \(B\).
Taking \(A\to\infty\) gives a positive finite constant since the tails decay at rates \(p(1-a)\) and \(pa\).

For the upper bound \(f_j=\int_0^m e^{tj}\,dt\) increases and is uniformly \(o(1)\) through \(3T/4\).
Two nonzero rounded terms cannot enter degree \(3T/2\) or below, so multiplication by \(1-z\) gives integral nonpositive coefficients there in positive degree.
Later rounding keeps \(|v_j|\le1/2\) and the prescribed simple zero.
The two normalized tails above \(T/2\) are bounded by convergent geometric tails after multiplication by the mesh.
Below \(T/2\) the normalized contribution is \(O(mT(mT^{(1+a)/2})^p)=o(1)\).
This proves (3) for fixed \(0<a<1\) and \(1\le p<\infty\).

Factoring the reciprocal polynomial with multiplicities gives (4), and division by \(1-z\) adds \(1/j\).
Absolute convergence at the indicated radius allows termwise circle integration against normalized arclength, so orthogonality gives the squared norm for \(p=2\).
The lower bound diverges for \(a<1/2\), while \(p=1\) gives the scale of (2).
The norm alone cannot give a comparable positive maximum of the real part, as \(-2z/(1-z)\) has real part at most one and unbounded radial mean square.

### Local traces and the possible zero at one

My initial check found that the strict signs in the pairing paragraph were too strong.
The exterior pair contributes a negative factor at one, and the remaining real roots and conjugate pairs contribute nonnegative factors.
Hence \(F(1)\le0\), and an unpaired center equals \(F(1)/2\le0\).
For an algebraic check take \(P=1-z^2-z^3-z^4+z^6\) and \(F=(1-z)^2(1+z)P\).
With \(x=z+z^{-1}\), \(P/z^3=x^3-4x-1\) has roots in \((-2,-1),(-1,0),(2,2.12)\) by endpoint signs.
Thus the root configuration holds, \(D=9\), and \((d_1,d_2,d_3,d_4)=(0,-2,-1,0)\), with \(F(1)=0\).
This tests the sign inference alone and makes no assertion of a sequence with \(m\to0\).

The corrected weak signs suffice for the same pairing inequality.
The exterior root is a non-torsion algebraic integer of degree \(h\) between two and \(D\) for small \(m\), with total logarithmic measure \(m\) because its minimal polynomial divides \(F\).
Voutier gives \(3D\ge3h>\exp((2/m)^{1/3})\).
Consequently \(r^{D-1-2b}=o(1/b)\), so the paired inequality gives \(U(r)\le1+o(1/b)\).
At \(y=r e^{-1/b}\) positivity bounds \(U(y)\) by \(1-1/(2b)\).
The nonnegative expansion through \(b\) and \(r^i/y^i\le e\) give the claimed logarithmic bound.
Each proper divisor \(i\) of an index in \(I_A\) is at most \(b/2\), costing \(r^{-b/2}=O_A(\sqrt T)\) to remove the weight and \(1+\log b\) to sum over multiples.
Since \(m\sqrt T\log^2 T\to0\), the square root of the mean bound gives uniform vanishing error outside \(o(1/m)\) indices.
Divisor inversion for \(F/(1-z)\) then gives (6), and \(e^{-2}>1/10\) supplies the indicated trace threshold.
Separately, (7) in (5) gives vanishing normalized \(p\)-th moment of the unweighted error on \(I_A\), yielding the same exceptional-set conclusion.
The optimal order satisfies (7) since \(T^{-a/2}\log T\to0\).

### Prescribing traces and counting exceptions

The Euler formula forces equal residues modulo \(p\) along a chain of successive multiplications by \(p\).
Conversely, at most one prescribed value per chain permits the stronger constant residue modulo \(p^{\lfloor\log_p b\rfloor}\).
The prime powers for different primes are coprime, so one can combine the residues independently at each missing index.
For \(p\mid j\), pairing squarefree divisors \(k,pk\) with \(p\nmid k\) gives divisibility by \(p^{v_p(j)}\) in the inversion numerator.
This proves sufficiency, including \(b=1\) when the congruence list is empty.

For prescribed Euler differences, two or three fresh primes give the required signs through degree \(b\).
In the product formula for \(\Phi_u\), the exponents sum to zero and those over divisors containing any given prime also sum to zero.
Thus the value at one is exactly one.
For \((u,d)=1\) the orders of the roots of \(\Phi_u(z^d)\) are \(ut\) with \(t\mid d\), and all roots are simple by differentiation.
Fresh primes exceed \(b\) and every torsion order of \(F\), ensuring disjointness and coprimality.
All orders exceed two, giving reciprocity.
Setting the full trace to a nearest integer to \(\beta^j+\beta^{-j}\) leaves circle error at most \(1/2\), with no irreducibility guarantee.

The downward choice needs only the congruences between \(j\) and \(pj\) modulo \(p^{1+v_p(j)}\).
These give exactly the same required divisibility in each pair of inversion terms.
Taking the nearest point of the resulting residue class gives half its modulus as a bound.
For \(j\ge b/K\), each \(p\le K\) contributes at most \(b(1+1/(p-1))\log p\) to the sum of logarithms, by counting multiples.
Dividing by \(b\log(2H)\) and adding \(1/K\) proves uniformity in \(b,F\) by first sending \(H\) and then \(K\) to infinity.
The product is chosen before \(H\).

For (8) the reversed monic polynomial still has integral coefficients and constant one after any cyclotomic multiplication.
The difference of the two full traces at \(qj,qj/2\) is a multiple of \(q\), since every missing divisor has the full two-part of \(qj\).
There is always a dyadic \(q\) in \((8H,16H]\).
With \(\max(2c,\gamma)<u<v<d\), the lower bound \(T^u/q\to\infty\) and upper bound \(mT^v\to0\) give the stated uniform estimates for \(g\) and its derivative.
The two incomplete intervals together lose \(O(1/(mT^u))=o(T/q)\).
On a complete unit interval in the range, \(g'/g\sim mq\) bounds the derivative ratio, so the middle third captures a fixed fraction of the inverse image.
Integer rounding costs \(O(1+T^v/q)=o(T/q)\) uniformly up to \(H=T^\gamma\).
Each retained pair has both indices in \([cT,dT]\) and its circle traces differ by at least \(q/3>2H\).
An index occurs at most twice, giving (8), and integration to \(T^{d/2}\) gives the stated first moment.

For \(2c<d<3c\) the descending product leaves at most the prime two in the modulus.
Counting multiples of the first power of two greater than \(H\) gives the matching upper bound, and summing the valuation classes costs \(O(T\log T)\).
At equality \(d=2c\) only the endpoint pair can have prime-power ratio, and below equality there is no such pair.

### Fixed exterior root and scope of the evidence

At fixed \(m>0\) both initial choices of \(F_0\) have finite cost by (4).
For finite-cost \(B\), divisor inversion for \(B/F_0\) gives integer \(k_d\) bounded by \(M\rho^{-d}(1+\log d)\).
Realizing these exponents through \(b\) matches the logarithmic coefficients exactly there.
For \(j>b\) every contributing \(d\le b\) divides \(j\) properly, and each individual factor has at most eight logarithmic terms with coefficient of modulus at most one apiece at degree \(j\).
The resulting majorant \(8Mj(1+\log j)\rho^{j/2}\) has vanishing \(\ell^p\) tail, as does the target error sequence.
Weighted norm convergence and integrality in the reverse inclusion prove (9).
Along any proposed sequence one may approximate each positive infimum with relative error tending to zero, with no uniform degree or partial-sum control.

I checked the cited project arguments at the interfaces below and used the earlier energy, prime choice and boundary closure results only for comparison.
The source records establish Shapiro's Corollary 7.44 with multiplicity, Voutier's Corollary 2 with total logarithmic measure, and the one-variable measure convention.
I used these at statement scope without reauditing the original proofs.
I found no remaining mathematical or source gap in this scope.
This review establishes neither the existence of a vanishing-measure Salem sequence nor sharpness within the irreducible class, and it does not assess Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0980_v8.md#rounding) | All sufficiently small positive \(m\), integer induction, strict signs, growth and simple zero in (1). |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0980_v8.md#growth) | Fixed \(0<a<1\), both estimates in (2) and exclusion of a common polynomial digit bound. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0980_v8.md#annulus) | Every \(m\sqrt n\to\infty\), unique coupling, disk and exterior counts, approximation, finite sums and remaining radial cost. |
| [Finding](#finding) | [Weighted infimum](../../claims/Yin_C_G0980_v8.md#weighted) | Formal and analytic classes, (3)–(5), cutoff, constants, weighted tails and circle norm consequences. |
| [Finding](#finding) | [Local traces](../../claims/Yin_C_G0980_v8.md#local) | Corrected nonpositive pairing, nonpositive partial sums without a size bound, (6), the threshold and the separate sufficient condition (7). |
| [Finding](#finding) | [Prescription](../../claims/Yin_C_G0980_v8.md#prescription) | Necessity and sufficiency of excluding prime-power ratios on nonempty finite sets, squarefree products, coprimality, value at one and trace control. |
| [Finding](#finding) | [Sparse traces](../../claims/Yin_C_G0980_v8.md#sparse) | Downward congruences and one product per \(b,F\) for all thresholds with uniform limiting proportions. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0980_v8.md#threshold) | Uniform (8), cyclotomic multiplication, integrated estimate, sharp range and interval endpoints. |
| [Finding](#finding) | [Closure](../../claims/Yin_C_G0980_v8.md#closure) | Fixed \(m\), both versions of (9), norm convergence and conditional asymptotic sharpness with multiples. |
| [Finding](#finding) | [Middle equation](../../claims/Yin_C_G0980_v5.md#recurrence) | Reciprocal coefficients, weight ratios, strict increase and decay for delayed negative entries. |
| [Finding](#finding) | [Circle criterion](../../claims/Yin_C_G0980_v5.md#circle) | Comparison with the sufficient hypothesis of simple unit roots and its single-pair conclusion. |
| [Finding](#finding) | [Earlier rounding](../../claims/Yin_C_G0980_v7.md#rounding) | Formal prefix cancellation and affine change of the next coefficient. |
| [Finding](#finding) | [Angular energy](../../claims/Yin_C_G0917_v13.md#bands) | Comparison of scales, weights and exterior levels only. |
| [Finding](#finding) | [Multiple levels](../../claims/Yin_C_G0917_v13.md#rows) | Summation over integer bands in that comparison. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0147_v180.md#last) | Successive elimination and both formal divisor identities through any finite order. |
| [Finding](#finding) | [Exterior rounding](../../claims/Yin_C_G0909_v8.md#arithmetic) | Comparison with formal Euler rounding only. |
| [Finding](#finding) | [Reciprocal traces](../../claims/Yin_C_G0904_v176.md#integrality) | Integral exponents, signs and unnormalized trace inversion. |
| [Finding](#finding) | [Distinct primes](../../claims/Yin_C_G0345_v148.md#labels) | Comparison of initial factors for both signs and root orders with disjoint prime choices. |
| [Finding](#finding) | [Boundary closure](../../claims/Yin_C_G0912_v5.md#closure) | Comparison with normalized boundary logarithms in real even mean-zero \(L^2\). |
| [Finding](#finding) | [Disk count](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, strict boundary comparison and multiplicities. |
| [Finding](#finding) | [Height](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the exterior root of degree at least two. |
| [Finding](#finding) | [Logarithmic measure](../literature/Den09/Yin_U001.md#mahler-measure) | Monic root sum with multiplicities and circle roots. |
