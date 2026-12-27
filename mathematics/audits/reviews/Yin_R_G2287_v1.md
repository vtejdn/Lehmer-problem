---
author: Yin
---

# Independent review of reachability by translates of projected intervals

## Finding

At 2026-12-27T09:11 UTC I completed an isolated independent review for Sheng Yin of the entire working version of [C933 v163](../../claims/Yin_C_G0933_v163.md#statement).
The SHA-256 digest of all 16,501 bytes was `B963F88ABBB90DD60BDE0B02B16B48DA3B897B522D0BD03C568472CD46A7E042`.
I had no role in developing the proof.
I received the fixed candidate, the scope of the problem and the requested checks in a fresh context.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories and selectors withheld.
I then checked the relevant input decisions and source units and compared the order calculation with the corresponding passages of R2256.
I used no proposer dialogue or defense.

I found no gap in the subgroup equality, the common interval construction, the precision assertions or the prime period consequences.
The equality and construction apply for \(p\nmid B\) and every \(n,m\ge1\).
The lower bound on precision uses \(p\nmid n\).
This finding concerns the intermediate claim alone.

### Projection and orientation

Irreducibility and positive measure exclude a root of unity, since its minimal polynomial would have measure zero.
Reciprocity therefore gives the stated constant term and \(d\ge2\).
For \(H\) the coefficient at degree \(j-1\) is \(j(d-j)p_j\), so vanishing would force \(1+z^d\), also of measure zero.
Thus \(H\) has degree less than \(d\) and is coprime to \(P\).
In the integral power basis modulo monic \(P\), multiplication by \(H\) has determinant \(\prod_i H(\alpha_i)\) by evaluation at the distinct complex roots.
Replacing \(H\) by \(P'\) gives the signed discriminant.
Both determinants are nonzero integers and their reductions remain units at every allowed prime, even if the degree of \(H\) drops on reduction.

With \((Sx)_i=x_{i+1}\), ascending coefficients send \(S\) to \(z^{-1}\) and \(C=P(S^{-1})=S^{-d}P(S)\) to multiplication by \(P(z)\).
Thus \(C\) has kernel \(K_n\), and its eigenvalues at the roots of unity are nonzero, giving a rational inverse and a finite torus kernel.
For a recurrence list with the stipulated denominators, monicity and the initial identity block give the unique form \(F_La/p^m\) with integral \(a\).
Orthogonality to the columns of \(F_L\) requires \(F_L^{\mathsf T}v=G_La/p^m\) for the integral input \(v\).
The identity block realizes every integral right side, proving (2), including \(L=d\).
The residual lies in the span of the ordinary shifts of \(P\) fitting in the interval.
Hence the remainder of the numerator equals \(p^m\) times the integral remainder of \(v\) by monic division.
This establishes ordinary divisibility modulo \(p^m\) before folding, without any closure hypothesis.
Reduction modulo \(z^n-1\) and translation preserve the image of \(C\) on \(\mathcal T_m\), also for \(n<d\) and \(n=1\).

### The singular length and all its lifts

At a good prime the roots in the finite splitting field are distinct and nonzero.
Their orders divide the size of its multiplicative group, so \(p\nmid h\), and \(P\bmod p\) divides \(z^h-1\), giving \(h\ge d\).
The rows of \(F_L\) are \(e_0^{\mathsf T}T^j\), and the columns of \(R\) advance with eigenvalues \(\lambda_i\).
This gives \(T^h=I\bmod p\).
The ordinary transpose in the Gram matrix pairs the two columns by summing \((\lambda_i\lambda_k)^j\).
One block contributes \(hJ\) and the extra row contributes \(\mathbf1\mathbf1^{\mathsf T}\).
The reciprocal permutation fixes \(\mathbf1\), and \(p\nmid d\) splits off its line from the subspace of coordinate sum zero.
At \(bh=-d\bmod p\) the latter subspace has nonzero scalar eigenvalue after multiplication by \(J^{-1}\).
The kernel in initial coordinates is consequently spanned by \(R\mathbf1\), whose first entry is \(d\bmod p\).
For the pencil \(G_L+xG_h\) the transformed determinant replaces \(b\) by \(b+x\).
Its linear coefficient in the original basis is
\[
  (\det R)^{-2}\det J\,h(-d)^{d-1}\ne0
\]
in the splitting field, hence also nonzero in the base field.

Raising \(I+p^{j+1}M\) to the \(p\)-th power gives the identity modulo \(p^{j+2}\), starting with \(T^h\equiv I\bmod p\).
In a block starting at \(i hp^j\), terms of order two in the change of basis vanish modulo \(p^{j+2}\) since \(2j+2\ge j+2\).
The linear terms cancel at this precision because \(p\) is odd and \(p\mid\sum_{i=0}^{p-1} i\).
The resulting block sum is \(pG_{hp^j}\bmod p^{j+2}\), proving (3) by induction from \(j=0\).
For the appended blocks the starting powers reduce to \(T\), and \(T^{\mathsf T}G_hT-G_h=(T^h)^{\mathsf T}ET^h-E\) vanishes modulo \(p\).
Thus the next digit \(a\) adds \(ap^jG_h\bmod p^{j+1}\).
For \(j\ge1\), \(2j\ge j+1\) leaves only the linear determinant term, giving one digit at each stage.
The first digit is nonzero and already suffices at \(m=1\), so \(1\le b<p^m\) throughout.
Rank \(d-1\) modulo \(p\) guarantees an adjugate column nonzero there.
Multiplication by \(G_L\) gives a column of \((\det G_L)I\), verifying (2) at precision \(m\).
A unit initial coordinate gives exact denominator \(p^m\), and neither the column nor its realizing input uses \(n\).

### The derivative, generation and precision

Writing the reduced column as \(cR\mathbf1\) gives \(c\ne0\) and the asserted power sums for the numerator.
For \(v=\beta/\alpha\ne1\), differentiation of the geometric sum before using \(v^{L-1}=1\) gives \((L-1)v/(v-1)\) for the weighted sum.
The diagonal contributes \(L(L-1)/2\).
The off-diagonal sum of \(\beta/(\beta-\alpha)\) is \(d-1-\alpha P''(\alpha)/(2P'(\alpha))\) by the root product.
Using \(L\equiv1-d\bmod p\) gives exactly
\[
 c^{-1}\alpha^{-1}Z'(\alpha^{-1})
       =\frac{L-1}{2}\frac{H(\alpha)}{P'(\alpha)}\ne0 .
\]
Here \(L-1\equiv-d\), and both polynomial values are units by the two determinants.
Since \(Z=PQ\) and inversion permutes the simple roots, \(Q\) is nonzero at each root.
An inverse modulo \(P,p\) lifts modulo \(P,p^m\) because the ideal generated by \(p\) there has zero \(m\)-th power.

In the cyclic quotient the resulting identity \(UQ+VP=1\) gives \(x=UQx=UyZ\) whenever \(x=Py\) and \(Px=0\).
The residues of the coefficients of \(Uy\) in degrees below \(n\) give the permitted translate counts between zero and \(p^m-1\).
This proves (1) with a single input for all periods, including \(p\mid n\).
A rational lift and \(C^{-1}\) give a torsion preimage of each primary point.
Taking its \(p\)-part preserves the image \(x\), and \(p^ey\) then lies in the primary kernel, so \(p^{2e}y=0\).

Conversely any obtainable point in the kernel has numerator \(Z_x=PY\) with \(PZ_x=0\) in the cyclic quotient, hence \(Z_x^2=0\).
For an integral lift \(Z_0\) of degree below \(n\), evaluation gives an algebraic integer \(Z_0(\zeta)^2/p^m\) at each \(n\)-th root.
Integrality passes to its square root, so summing against \(\zeta^{-i}\) gives the algebraic integer \(n[z^i]Z_0/\sqrt{p^m}\).
Its rational square is integral.
For \(p\nmid n\) every coefficient is therefore divisible by \(p^{\lceil m/2\rceil}\), bounding the order by \(p^{\lfloor m/2\rfloor}\).
The nontrivial finite primary group contains an element realizing its exponent, which forces \(m\ge2e\) even for sums using different lengths.

### Exceptional primes and the zero sum subgroup

For the folded distances the disk comparison follows from \((1-|x|^2)(1-|y|^2)\ge0\) inside the disk and inversion outside, with equality across the circle.
For \(t=\bar w_i w_j\), the difference \(|1-\rho^2t|^2-\rho^2|1-t|^2=(1-\rho^2)(1-\rho^2|t|^2)\) is nonnegative.
The logarithmic expansion converges absolutely because \(\rho<1\), and summation over ordered pairs gives the negative sum of squared moduli.
Removing the diagonal costs at most \(d\log(2d)\) since \(D_{ij}\ge1-e^{-2/d}\ge1/(2d)\).
The off-diagonal factors of \(\rho^{-1}\) and \(M_i M_j\) contribute \(d-1\) and \(2(d-1)\mu\) to the logarithm.
In \(P''(\alpha_i)\) each omitted majorant costs at most \(2d\) and each omission occurs twice.
This gives \(4d(d-1)U_i\) and then \(5d^2M_iU_i\) for the bound on \(|H(\alpha_i)|\).
Multiplication and \(|\operatorname{disc}P|\le d^d e^{(2d-2)\mu}\) give (5) uniformly for bounded \(\mu\).

The product of \(k\) distinct prime divisors of \(B\) is at least \((k+1)!\), so (5) gives \(k=O(d)\).
Each such prime contributes at most \(d\) orders, and \(0<|P(1)|\le2^d e^\mu\) contributes only \(O(d)\) more primes.
For any nonzero primary component of a zero sum point, taking integer multiples preserves the zero sum through passage to order \(p\).
Its nonzero polynomial of degree below \(n\) vanishes at one.
If \(p=n\), the exclusion \(n\nmid P(1)\) makes \(P\) invertible modulo \((z-1)^n\).
If \(p\ne n\), some other \(n\)-th root has nonzero polynomial value by separability and the degree bound.
Since \(P\) annihilates the polynomial modulo \(z^n-1\), that root is a zero of \(P\bmod p\) and has exact order \(n\).
The exclusions force \(p\nmid B\), so the construction applies separately to every component.

For prime \(n\) the Fourier quotient in v154 has kernel the constant points of size \(|P(1)|\), also the kernel of \(S-1\) on \(K_n\).
The congruence at the constant frequency is soluble for every allowed cyclotomic coordinate since \(\mathbb Z[\zeta]/(\zeta-1)\simeq\mathbb Z/n\mathbb Z\).
Thus \((S-1)K_n\) has the full cyclotomic module order and lies in the zero sum subgroup.
At retained periods the sum on constants multiplies by \(n\), invertible on the group killed by \(P(1)\) in \(\mathbb T\).
Every sum from \(K_n\) belongs to this group by summing the recurrence.
This also verifies the index \(|P(1)|\) directly.

On shrinking strict records the degrees tend to infinity by finiteness at bounded degree and measure.
Strict decrease rules out removable factors of measure zero and proper factors of positive measure at most the minimum.
The hypotheses of v154 thus hold eventually by the reciprocity threshold below.
With \(N=d^3\), Voutier’s bound \(\mu>2/\log^3(3d)\) gives \(\log|P(1)|=o(n\mu)\) and
\[
 \eta_N\ll(\log\log(3d))^2
       \left(\frac{\log^5(3d)}{d^2}+\frac{\log(3d)}{\sqrt d}\right)=o(1).
\]
In the order estimate used for (21), separation of nonzero fractions for distinct prime denominators removes at most one prime per root.
The near-zero factors retain the comparison product \(e^{-\mu}|P(1)|\), so the logarithmic loss \(O_Q(d\log(2N))+\mu\) is \(o(n\mu)\).
For every sufficiently large fixed \(Q\), the elementary lower count \(\gg_Q d^3/\log(2d)\) makes the additional \(O(d^2)\) exclusions negligible.
Intersecting with the primes of (21) therefore gives the stated order \(\exp((1+o(1))n\mu)\) on a proportion tending to one.

### Source scope and limits

I checked the source conventions and accepted the cited statements at the passages bound below using the retained source inspections.
I checked the discriminant estimate by the Vandermonde row norms and the normalization \(\mu=\sum_i\log M_i\) for monic \(P\).
The strict threshold for reciprocity applies eventually to the nonzero nontorsion record roots, and the degree in the height inequality is their full degree \(d\).
I did not re-audit the original source proofs.
When a residue root has order \(n\), \(n\mid h\) gives \(L\equiv1\bmod n\).
The coefficients representing a point depend on a preimage, and the construction supplies no estimate of the centered energy of a nonzero output strong enough for the comparison in v151.
I draw no conclusion on the unrestricted Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v163.md#origin) | I checked the change from an already periodic projection to a sum of arbitrary translates after folding. |
| [Finding](#finding) | [Reachable subgroup](../../claims/Yin_C_G0933_v163.md#statement) | I checked the hypotheses, the two nonzero determinants, the order of quantifiers in (1) and the precision claims. |
| [Finding](#finding) | [Interval projection](../../claims/Yin_C_G0933_v163.md#lists) | I verified (2), integral realizability and ordinary divisibility before folding. |
| [Finding](#finding) | [Gram matrix](../../claims/Yin_C_G0933_v163.md#gram) | I checked the bilinear pairing, determinant, rank and kernel in the initial coordinates. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G0933_v163.md#lifting) | I checked (3), every length digit, the rank after lifting and the exact denominator of the adjugate construction. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0933_v163.md#quotient) | I checked (4) at inverse roots and the inverse of the quotient at every precision. |
| [Finding](#finding) | [Generation and exponent](../../claims/Yin_C_G0933_v163.md#reach) | I verified both inclusions, the common interval, the translate counts and both exponent bounds. |
| [Finding](#finding) | [Excluded primes](../../claims/Yin_C_G0933_v163.md#bad) | I verified (5) with the diagonal cost and the estimates for both derivatives. |
| [Finding](#finding) | [Prime periods](../../claims/Yin_C_G0933_v163.md#periods) | I checked the exceptional count, the primary decomposition, the index and the limiting proportion and order. |
| [Finding](#finding) | [Energy limitation](../../claims/Yin_C_G0933_v163.md#limits) | I checked the length congruence and the scope of the comparison left open. |
| [Finding](#finding) | [C933 v161 projection](../../claims/Yin_C_G0933_v161.md#statement) | I compared the ordinary interval and cyclic conventions with the new hypothesis on sums. |
| [Finding](#finding) | [C933 v161 remainder](../../claims/Yin_C_G0933_v161.md#remainder) | I checked that the row space argument applies before any periodicity is imposed. |
| [Finding](#finding) | [C933 v161 square](../../claims/Yin_C_G0933_v161.md#order) | I checked the shift and the integrality argument with a prescribed prime power denominator. |
| [Finding](#finding) | [C345 v987 distances](../../claims/Yin_C_G0345_v987.md#layers) | I checked the folded distance inequalities for all pairs with the specified radius. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict degree minima, eventual irreducibility and reciprocity along shrinking records. |
| [Finding](#finding) | [C219 v9 prime count](../../claims/Yin_C_G0219_v9.md#selection) | I checked the binomial coefficient bounds giving the count for a sufficiently large fixed interval ratio. |
| [Finding](#finding) | [C933 v154 Fourier quotient](../../claims/Yin_C_G0933_v154.md#fourier) | I checked the image at the constant frequency and the quotient by constant points in (2)–(4). |
| [Finding](#finding) | [C933 v154 hypotheses](../../claims/Yin_C_G0933_v154.md#aggregate) | I matched the hypotheses and interval in (17) required for the use of (21). |
| [Finding](#finding) | [C933 v154 module order](../../claims/Yin_C_G0933_v154.md#range) | I checked the module order in (21) and the exceptional fraction at the cubic degree scale. |
| [Finding](#finding) | [C933 v151 energy](../../claims/Yin_C_G0933_v151.md#statement) | I compared the centered energy and nonconstant point condition in (1) solely to identify the remaining limitation. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the total natural logarithm and root formula in the preprint version 1, Section 1, pages 1–2. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I matched the monic resultant product with the convention recorded for preprint version 1, Section 2. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant bound in preprint version 2, Section 9, equation (33). |
| [Finding](#finding) | [C933 v113 periodic group](../../claims/Yin_C_G0933_v113.md#statement) | I matched the kernel and shift conventions underlying the order estimate. |
| [Finding](#finding) | [C933 v113 order](../../claims/Yin_C_G0933_v113.md#order) | I checked the determinant product and the prime exclusions in (6)–(7) used by v154. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I matched the strict multiplicative threshold on printed page 169 of the published edition to the record reduction in v35. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the total measure bound of Corollary 2 in the author manuscript, pages 1 and 3–4, used in v154. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I matched the prime cyclotomic degree in v154 with Lemma 5.9 and Theorem 5.10 in the Kea Books edition, pages 83–84. |
| [Finding](#finding) | [R2256 comparison](Yin_R_G2256_v1.md#finding) | After forming my findings I compared only the constant quotient and varying period order checks for v154. |
