---
author: Yin
---

# Review of the unshifted reciprocal difference below two

<a id="finding"></a>
## The exceptional factor and the two endpoint limits

At 2026-12-11 07:37 UTC a separate agent for Yin independently examined the four sections of the proposed G0147 v150 and the inputs listed below.
The reviewer took no part in developing the proof and received the candidate and its assigned scope without development dialogue, author explanations or prior conclusions about this version.
The factor classification, both boundedness criteria, the two endpoint limits and the width-one exclusion hold for the stated seed and completion families.

**The unshifted difference.**
The product of the interior moduli is \(1/\theta\), since the nonzero absolute integer norm is less than two.
In the difference of the two traces the interior contributions are \(-2\sinh(js_i)\cos(jt_i)\) after pairing conjugates, where \(t_i\) are the root arguments.
Their total absolute value is at most \(\theta^j-\theta^{-j}\), strictly less if there are at least two interior roots.
The normalized root products give \([z^j]\log R=D_j/j\), including the constant sign when \(f(0)=-1\).
A reciprocal minimum would have all conjugates paired by inversion, forcing exactly the exterior root and its positive inverse, whose sum lies strictly between 2 and \(5/2\).
Thus \(F\ne0\) and \(f,f^*\) are coprime.
Its antisymmetry up to sign at nominal degree \(d\) gives \(\deg(F/z^k)=d-2k\).
The winding \(d-2\) thus implies \(1\le k\le1\), even for \(d=2\), when the remaining factor is constant.
For \(d>2\) saturation of the winding count gives \(d-2\) simple roots and positive angular derivative at each.
The first and last nonzero coefficients of \(F\) have modulus \(b\), with \(b>0\) and \(b<3\) by the radial bound.
All monic irreducible factors with the indicated roots are cyclotomic by Kronecker.
Any nonconstant residual factor must consume all of the leading coefficient two, so it is primitive and irreducible, with nonreal reciprocal pairs, even degree and constant two.
Its first and last odd coefficients give the two slopes of magnitude \(1/a\) and the intervening horizontal segment when it has positive length.
The upward slope gives \(|\alpha|_2=2^{1/a}\), using \(|2|_2=1/2\).

The residues of \(Y\) at the simple circle roots are \(-2/R'(\zeta)\), while that at zero is \(-2/b\).
Inversion forces the linear polar term at infinity and annihilates the residual constant after the kernels are removed.
The Laurent constant at zero is \(2[z^2]R/b^2-1=D_2/b^2\).
In particular the total mass is at most \(7/b^2\), since \(D_2<15/2\) is integral.
The mod-two Newton identity gives the narrower mass list for \(b=2\), including zero.
On the circle \(\log|Y-1|\) is nonnegative almost everywhere, with mean \(\log(2\theta/b)\) from \(2cf/F\).
For positive Fourier indices its coefficients are those of \(\log|f|-\log|PC|\).
The reflected exterior root contributes \(\theta^{-j}\) to the Fourier trace formula, while all roots of \(PC\) are on the circle.
This gives the asserted sign and \(2j\) factor, and the absolute integral comparison follows on subtracting the scalar \(\log 2\).

**Filtering and bounded degree.**
Since \(P(1/z)=z^{-k}P(z)\), the exact rational expression for \(U\) has integral Laurent coefficients at zero even when the content of \(P\) is two.
Multiplication by \(D\) removes the exceptional poles and retains positive weights \(|P(\zeta)|^2w_\zeta\) at every torsion zero of \(C\).
After subtracting those kernels the pole orders at zero and infinity are at most \(k+1\).
Each residue class of the common torsion period has representatives above \(k+1\), giving integrality of every moment.
The normalized finite Fourier transform has precisely these torsion frequencies, up to conjugation, and norm at most \(2W\|P\|_1^2\).
The empty support gives the empty product.
The ordered coefficient bound gives \(\|P\|_1\le 2^{s-1}M(P)\le 2^s\), so the Fourier support theorem applies without dependence on \(k\).
Each binomial in the resulting normalized product for \(C\) has the same absolute logarithmic integral as \(1-z\).
Jensen gives \(\|\log|P|\|_1=2A(P)-\log M(P)\), so the kernel comparison bounds \(A(f)\), and \(|z^nf\pm f^*|\le2|f|\) is uniform over delays and signs.
The Fourier estimate for the seed and the weighted first-coefficient estimate use only these boundary bounds and the positive measure of the minima in question.
The asserted progression for Salem minima is the seed-dependent progression at sufficiently large delays, where the removed cofactor belongs to one fixed finite set.

For bounded \(k\) there are finitely many possible \(P\), by the preceding length bound with \(s=k+1\).
The negative Laurent coefficients of \(U\) involve only the bounded initial kernel expansion of \(Y\) and the fixed coefficients of \(D\).
Antisymmetry bounds all coefficients of \(L\).
Clearing the bounded signed coset expansion of \(V\) gives bounded coefficient lengths for \(B\) and \(BV\), including \(B=1\) when the moment sequence vanishes.
The scalar \(v_0/2\) is bounded by \(W\|P\|_1^2\).
At each root of \(C\) the numerator \(P f\) is nonzero, so the Laurent polynomial identity for \(B(U-D)\) forces a zero of \(B\).
Squarefreeness and monicity give \(C\mid B\) over the integers, and the fixed scalar \(2c\) and degree shift leave a bound on the length of \(P f(B/C)\).
For a fixed nonconstant \(P\), bounded integer length fixes finitely many possible ordered coefficient lists.
Along a subsequence with each gap fixed or diverging, evaluation at a root \(|\alpha|_2>1\) after division by the lowest power in the top block sends all earlier blocks to zero.
The top block is therefore divisible by \(P\) over \(\mathbb Q\), and primitivity gives integral division even though \(P\) is nonmonic.
Removing the entire translated block leaves a multiple of \(P\) at every row, so the argument descends through every block.
The resulting quotient is a sum of translates of finitely many fixed polynomials and has bounded length.
For constant \(P\) division is immediate.
Reversal of the monic cyclotomic product \(D_0=\pm B/C\) changes it only by sign.
Thus the same multiplier exhibits bounded support for each completion and preserves its measure, which is precisely the scope of the fixed-support gap.

**The endpoint.**
Primitivity in the exceptional case gives \(b=2\), and \(R-1=-F/f^*=\pm zPC/f^*\) has order \(a+1\) modulo two because \(C\) and \(f^*\) are units at zero.
Here \(d\ge4\), so strictness in the radial bound gives \(0<D_2\le7\).
Together with \(D_2=2[z^2]R-4\), the parity of \([z^2]R\) gives exactly the asserted mass alternatives.
The pole-removing factor in \(B_i\) has unit boundary modulus and its only denominator zero lies outside the disk.
Normal compactness and integrality of the coefficients of \(R_i\) imply eventual equality at each fixed order along an extracted convergent subsequence in a common neighborhood of zero.
Consequently \(A=(2-z)B\) has integer coefficients and initial terms \(1+0z\).
The disk bound yields \(\sum_j|A_j|^2\le5\) by radial Parseval and passage to the limit, so \(A\) is a polynomial and the boundary bound follows by continuity.
When the sum is 4 or 5, the nonnegative defect with integer Fourier coefficients must be constant, using strict triangle inequality on an arc if its mean is one.
The top autocorrelation of \(A\) would then force \(\deg A\le1\), contrary to the coefficient sum.
At sum 3, the linear defect coefficient forces adjacent higher exponents with opposite signs.
The remaining circle test is \(u\sin((2p+1)t/2)\le\sin(t/2)\), which fails near zero for \(u=1\) and at \(3\pi/(2p+1)\) for \(u=-1\), including \(p=2\).
At sum 2, evaluation at one eliminates the plus sign, and \(\cos(\pi/p)\ge1/2\) eliminates every \(p\ge3\) with the minus sign.
The surviving \(1-z^2\) has defect \((2\cos t-1)^2\), and \(A=1\) also satisfies the bound.
The published abstract of Pan's article describes the larger class with \(A(0)\ge1\) and \(|A(z)|\le|1-2z|\) on the circle, which agrees there with \(|2-z|\).
The two candidates here follow from the preceding direct argument. [Pan's indexed abstract](https://openurl.ebsco.com/contentitem/gcd%3A185548009?crl=f&id=ebsco%3Agcd%3A185548009&jrnl=17930421&sid=ebsco%3Aplink%3Acrawler-gcd)

The coefficient of \(z^2\) in the limiting quotient is three for \(A=1-z^2\) and four for \(A=1\), distinguishing the two parity branches.
On the even branch each fixed \(a\ge2\) would make the stabilized coefficient at \(a+1\) odd instead of \(2^{a+1}\), so \(a\) tends to infinity.
Applying extraction to every subsequence yields eventual agreement at each fixed order on the whole corresponding branch.
Formal logarithms give \(D_j=2^j-2\mathbf1_{2\mid j}\) and \(D_j=2^j\), respectively.
Substitution gives kernel limits \((1-z+z^2)/(2-z)\) and \(1-z\).
Taking real parts on the circle gives the stated densities, including their means \(1/2\) and \(1\).
The converging kernel coefficients control both conjugate moment lists and the mass, which suffices for weak convergence by trigonometric approximation.

**Width one and exclusion.**
For \(A=1-z^2,\ Q=1-2z\), the zero of \(Q\) at \(1/2\) is simple, \(A(1/2)\ne0\), and the denominator has no circle zero.
The defect is \(|z^2-z+1|^2\) and has multiplicative measure one.
A sequence of distinct seeds supplies distinct associated functions because their poles determine their seeds, and a late first discrepancy exists because the limiting circle modulus is strictly less than one on an arc.
The width is one by the defect formula, strictly below Boyd's uniqueness threshold.
In the two completions \(Q_p=Q+s z^p A(1/z)\) and \(A_p=A+s z^p Q(1/z)\), the discrepancy sign is read from \(s z^p\Delta/(Q_pQ)\), as in the cited proof.
The shrunken high term and Rouché give at most one interior pole in the limit of removing the shrinkage, and convergence near \(1/2\) gives one simple positive pole without cancellation for sufficiently large \(p\).
The reciprocal pair then gives a member of the associated class for either first discrepancy sign.
Uniqueness recovers the actual seed as the sole noncyclotomic factor of \(sA_p\).
This multiple has length at most \(2+3=5\).
Its full torsion divisor is the cofactor with all multiplicities, so the sparse torsion divisor theorem bounds its absolute boundary logarithm.
The same cofactor yields a bounded-term multiple of every completion by signed reversal.
These arguments apply along every distinct sequence in this fixed width-one branch approaching two.
Any contrary sequence approaching two has a distinct subsequence, since each fixed seed is strictly below two.
On compact intervals below two the analogous multiples have uniformly bounded term count and measure \(\theta<2\), hence bounded length by the ordered coefficient theorem.
The fixed-order and first-coefficient consequences therefore exclude each such interval and the width-one branch in the asserted divergence cases.
The sole remaining limit has \((1-\theta_i z)R_i\to1\) locally uniformly, which gives meromorphic convergence on the whole disk, including at \(1/2\) in the spherical metric.
The earlier result for delay two agrees with this conclusion in its restricted setting.
These necessary conditions leave the existence of the indicated escaping sequences open.
The review used the recorded source inspections of the cited established theorems at their stated scope and checked their interfaces here.
Pan's abstract supplied the scope of the literature comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Unshifted difference](../../claims/Yin_C_G0147_v150.md#unshifted) | Pisot units below two, both constant signs, full radial difference, winding, exceptional factor, dyadic slopes, circle masses and Fourier bound. |
| [Finding](#finding) | [Bounded support](../../claims/Yin_C_G0147_v150.md#sparse) | Filtered integrality with nonmonic content, periodic positive weights, full Fourier support, all-delay logarithmic bounds and first-coefficient consequences. |
| [Finding](#finding) | [Bounded degree](../../claims/Yin_C_G0147_v150.md#degree) | Uniform coefficients, cyclotomic multiplier, dyadic division by a fixed primitive polynomial, both signs at every delay and the sequence quantifiers. |
| [Finding](#finding) | [Endpoint and width](../../claims/Yin_C_G0147_v150.md#endpoint) | All coefficient-sum cases, both parity branches, stabilization, densities, width-one exclusion, compact intervals and meromorphic convergence. |
| [Finding](#finding) | [Pisot winding](../../claims/Yin_C_G0147_v140.md#roots) | Coprimality, degree count by the argument principle and the unshifted circle count including degree two. |
| [Finding](#finding) | [Kronecker classification](../literature/Smy08/Yin_U001.md#smy08-u001) | Integral monic factors with all roots on the circle, and factors of measure one in the width-one multiple. |
| [Finding](#finding) | [Circle Fourier identity](../../claims/Yin_C_G0147_v145.md#regular-fourier) | Reflected exterior Pisot root, boundary zeros and the normalization of the trace of the circle factor. |
| [Finding](#finding) | [Ordered coefficients](../literature/AV19/Yin_U001.md#av19-u001) | Theorem 1.1 applied to the irregular factor and to compact-interval seed multiples with arbitrary support gaps. |
| [Finding](#finding) | [Finite Fourier support](../../claims/Yin_C_G0147_v149.md#support) | Integer-valued periodic sequence with normalized bounded Fourier algebra norm, complete torsion support and integral of the logarithm. |
| [Finding](#finding) | [Boundary consequences](../../claims/Yin_C_G0147_v149.md#boundary) | Full fixed-order traces, strict doubling at high orders and genuine first coefficients from bounded logarithmic integrals. |
| [Finding](#finding) | [Weighted first coefficient](../../claims/Yin_C_G0147_v95.md#weighted) | Constant-one reversal and squared-root-list polynomial at the genuine first logarithmic difference. |
| [Finding](#finding) | [Eventual Salem progression](../../claims/Yin_C_G0147_v141.md#progression) | Uniform finite cofactor list at the sufficiently large delays on the specified progression for each seed. |
| [Finding](#finding) | [Nonreciprocal measure](../literature/Smy71/Yin_U001.md#smy71-u001) | Pisot lower bound above one for the strict large-index trace comparison. |
| [Finding](#finding) | [Signed coset theorem](../literature/San20/Yin_U001.md#san20-u001) | Finite cyclic group with normalized Fourier transform and integer values, including separate handling of the zero function. |
| [Finding](#finding) | [Clearing periodic denominators](../../claims/Yin_C_G0147_v147.md#sparse) | Bounded coefficient length of the product of binomials and the cleared generating function. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 on the positive logarithmic measures of nonzero integer polynomial multiples with bounded term counts. |
| [Finding](#finding) | [Boyd's narrow branches](../literature/Boy78/Yin_U001.md#narrow-branches) | Section 3 width formula and Lemma 1 for each late signed first departure from the fixed derived function. |
| [Finding](#finding) | [Width from the defect](../../ledger/Yin_L_G0462_v116.md#width) | Positive multiplicative measure of the nonzero defect, coprime numerator and denominator and one simple disk pole. |
| [Finding](#finding) | [Width-one reciprocal completions](../../ledger/Yin_L_G0462_v116.md#completions) | Signs, class membership and uniqueness, location of the sole exterior root and the actual seed multiplied by its full torsion cofactor. |
| [Finding](#finding) | [Full torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | All torsion multiplicities of each bounded-term seed multiple and the absolute logarithmic bound for the resulting binomials. |
| [Finding](#finding) | [Compact seed intervals](../../claims/Yin_C_G0345_v27.md#compact) | Uniform bounded-term cyclotomic multiple and positive all-delay gap below every fixed cutoff less than two. |
| [Finding](#finding) | [Delay-two concentration](../../claims/Yin_C_G0345_v28.md#statement) | Comparison with the earlier meromorphic convergence of the signed quotient for shrinking delay-two completions. |
