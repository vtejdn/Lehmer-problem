---
author: Yin
---

# Independent review of the energy bound for one orbit and two powered orbits

<a id="finding"></a>
## Finding on the full proof

At 2026-12-13T04:39 UTC an independent reviewing agent for Yin checked the entire [fixed candidate](../../claims/Yin_C_G0926_v18.md#statement), SHA-256 `FE6E6962A40148B96AB546BFF6513F5066D9EA6334D148DA2150C6D68DECCB68`.
I had no role in the proof development and reviewed the fixed text without proposer discussion or defense.
I formed my findings from the statement, argument and mathematical inputs before consulting the earlier reviews of those inputs.

**The proof supports (1) on both stated domains.**
I found no mathematical gap in (1)–(6) or in the required dependency interfaces.
For example, the estimates permit \(M_*=e^{-48}\) and \(c=1/1040\) simultaneously for all the allowed \(\alpha,d,a\).
This finding is available for a Claim decision and makes no adoption or Task decision.

### Lists and energy

For each \(k\ge1\), the \(d\) embeddings of \(\mathbb Q(\alpha)\) restrict bijectively to those of \(\mathbb Q(\alpha^k)\) since the fields have the same degree and one contains the other.
Thus the powered conjugates are distinct and form the whole root set of the monic integral minimum.
The [total logarithmic measure](../../tasks/Yin_T_G0001_v1.md#contract) of that minimum is \(k\mu\) by summing \(k\log^+|\alpha_i|\), without division by \(d\).
If all conjugates had modulus at most one, the coefficients of all these degree-\(d\) minima would be bounded by the binomial coefficients.
Their roots would form a finite set, contrary to nontorsion.
Two different positive exponents cannot share a root, since their irreducible minima would then agree despite their different positive measures.

This gives \((N,M)=(d,a\mu)\) and \((2d,3a\mu)\), respectively.
In the union \(b_j=\sum_i(u_{\alpha_i}^{aj}+u_{\alpha_i}^{2aj})\) because \(a_{x^k}=a_x^k\) and \(u_{x^k}=u_x^k\).
All norms below use this sum before squaring when \(N=2d\).
The reference depths are \(2/d\) and \(1/d\), respectively.
No inversion symmetry or count of exterior roots enters.

On an arbitrary finite nonempty list as in the definition, \(|b_j|\le N\).
For \(t\ge\epsilon>0\) the series and its derivative are dominated termwise by \(N^2e^{-\epsilon j}/j\) and \(N^2e^{-\epsilon j}\), respectively.
Expansion over all ordered pairs and the real part of the logarithmic series give the displayed identity for \(E_t\), including the diagonal.
Thus \(-E_t'=L_t\ge0\), and the same absolute convergence gives \(\|v_i\|^2=E_t(Z^{[i]})\) with all multiplicities.

### Depth comparison (2)

The geometric series for each kernel has constant term one and twice the real part of the positive-frequency sum, giving \(N^2+2L_t\).
For \(0<t\le s\), set \(h=-\log|u_xu_y|\ge0\) and \(w=\cos\theta\).
The only \(w\)-dependent factor of the kernel ratio is
\[
  \frac{\cosh(s+h)-w}{\cosh(t+h)-w}.
\]
Its derivative is nonnegative, so the ratio is largest at \(w=1\).
There it is the quotient of the two hyperbolic tangents in the proof, bounded by \((s+h)/(t+h)\le s/t\) since \(\tanh\) is concave on the positive half-line and vanishes at zero.
This also covers coincident reflected points and \(h=0\).

At \(s=4/N\), maximizing \(x e^{-2x/N}\) gives \(L_s\le NE/(2e)\).
Consequently \(N^2+2L_t\le (4/(Nt))(N^2+NE/e)\le4NA/t\).
Integration up to \(2/N\) when \(t<2/N\), and monotonicity otherwise, give
\[
 L_t\le 2NA/t,\qquad
 E_t/N\le A-1+2A\log^+(2/(Nt))\qquad(0<t\le4/N).
\]
The extra \(\log 2\) is absorbed by the constant in (2).
This calculation also works for \(N=1\) and lists with repetitions.

### Mixed distances and the discriminant (3)–(4)

On the same side of the circle the normalized distance equals \(|u_x-u_y|\), using \(u_x=1/\bar x\) for exterior roots.
The difference of squares in the candidate is nonnegative.
For \(|x|\ge1\ge|y|\), \(|1-u_x\bar u_y|=|x-y|/|x|\), and symmetry handles the other order.
Both descriptions include the boundary.
The damping identity with \(r=e^{-t}\) therefore costs at most \(t/2\) in each negative logarithm.

For powers \(i,l\), expanding \(\Re\langle v_i,v_l\rangle\) gives the sum of those negative logarithms for \(x^i,y^l\) over \(N^2\) pairs.
The radial costs are \(NiM+NlM\), and the product of the unreflected distances is the absolute monic resultant.
Disjointness across the two lists makes this product nonzero.
Internal repetitions in either powered list would still be counted correctly in (3).
For (4) the distinctness needed is within the original list.
The \(N(N-1)\) ordered off-diagonal distances give exactly \(|\operatorname{disc}F|\), and each radial weight occurs \(2(N-1)\) times.
The \(N\) diagonal factors are at least \(1-e^{-t}\).
This verifies all signs and coefficients, including the empty off-diagonal product for \(N=1\).
At \(t=1/N\), the nonzero integral discriminant and \(1-e^{-1/N}\ge1/(2N)\) give
\[
 E_{1/N}\le N\log(2N)+2(N-1)B+(N-1)/2\qquad(M\le B).
\]

### Rotations (5)

For any integer \(p\ge2\) and \(z=e^{-t/p}u_x\bar u_y\), the product \(\prod_{\zeta^p=1}(1-\zeta z)\) equals \(1-z^p\).
The negative logarithms of the moduli thus sum over all pairs and rotations to the energy of the powered list at depth \(t\), and the identity rotation contributes the original energy at depth \(t/p\).
For the other rotations \(u_{\zeta x}=\zeta u_x\) and \(a_{\zeta x}=a_x\).
No distance \(|\zeta x-y|\) vanishes, since equal indices have \(x\ne0\) and unequal indices have \(x^p\ne y^p\) by separability of \(F_{[p]}\).

The diagonal product is \(p^N|F(0)|^{p-1}\), using \(\prod_{\zeta\ne1}(1-\zeta)=p\) over these rotations.
Here \(|F(0)|\ge1\), with equality for both unit lists.
For \(x\ne y\) the product over nonidentity rotations is \(|(x^p-y^p)/(x-y)|\).
The full off-diagonal product is the squared absolute Vandermonde quotient because each unordered pair occurs twice.
If \(V=(x^j)_{x\in Z,\,0\le j<N}\), the matrix with columns the residues of \(z^{pj}\) in the monomial basis modulo \(F\) is integral by monicity.
Multiplying it on the left by \(V\) gives \((x^{pj})\).
Both evaluation matrices are invertible, so the quotient is a nonzero integer even for reducible \(F\).
Its squared modulus is the stated discriminant ratio.
The \(p-1\) rotations cost \(2N(p-1)M\) radially and \(tN^2(p-1)/(2p)\) in damping, leaving the gain \(-N\log p\).
Neither primality nor disjointness between \(Z\) and \(Z^{[p]}\) is required in (5).

### The two resultants (6)

For the union the exponent sets divided by \(a\) are \(\{1,2\},\{p,2p\},\{l,2l\}\).
Their odd parts distinguish the three sets for distinct odd primes \(p,l\).
The single orbit uses the respective singleton subsets \(\{1\},\{p\},\{l\}\).
The earlier argument by degree and measure proves internal separability and cross-list disjointness in both cases.
In particular \(p=2\) would give a shared orbit for the first comparison on the union, even with a separable powered list.

The coefficients of every \(F_{[i]}\) are symmetric integral polynomials in the roots and hence integral polynomials in the coefficients of \(F\).
Modulo \(p\), each signed elementary symmetric function of the \(p\)-th powers is the \(p\)-th power of the corresponding coefficient, equal to that coefficient over \(\mathbb F_p\).
This checks [C911 v1, (3)](../../claims/Yin_C_G0911_v1.md#digits) at exponent one on the entire \(F\), including the product of two minima.
It uses only the first digit of [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) and allows repeated residue roots and primes dividing \(a\) or the discriminant.

For \(G=(F_{[p]}-F)/p\), the resultant is \(p^N\prod_{x\in Z}G(x)\).
The last product is integral by symmetry and nonzero by disjointness of the base and \(p\)-th lists.
This gives \(p^d\) or \(p^{2d}\) with the actual \(N\).
For \(F_{[p]},F_{[l]}\), disjointness of those two lists gives a nonzero integral resultant, so the available lower bound is one.
No power of either prime is needed there.

### Uniform constants and averaging

I checked the first paragraph of [C219 v9, prime selection](../../claims/Yin_C_G0219_v9.md#selection) separately from its subsequent field arguments.
For real \(x\ge64\) and \(n=\lfloor x/2\rfloor\), the valuation of \(\binom{2n}{n}\) at each prime is a sum of zeros and ones over powers up to \(2n\).
Thus the contribution of each prime is at most \(2n\), and
\[
 \pi(x)\log x\ge 2n\log2-\log(2n+1)
 \ge (x-2)\log2-\log(x+1)\ge x/2.
\]
The last inequality holds at 64 and the difference increases thereafter.
Conversely the product of the primes in \((m,2m]\) divides \(\binom{2m}{m}\le4^m\).
Summing at dyadic endpoints up to the first power of two at least \(x\) gives \(\sum_{p\le x}\log p\le4x\log2\).
Splitting at \(\sqrt{x}\) gives \(\pi(x)\le\sqrt x+8x\log2/\log x\le7x/\log x\).

Take \(L=\log(1/M)\ge48\), \(Y=M^{-2/3}L\), \(\tau=M^{1/3}L\) and \(t=\tau/N\).
Then \(Y\ge64\), \(\log(64Y)\le2\log Y\), and \(\log Y=2L/3+\log L\le L\).
Take all primes in \((Y,64Y]\) for every comparison.
They are odd and their number is
\[
 K=\pi(64Y)-\pi(Y)\ge9Y/\log Y\ge9M^{-2/3}.
\]
Every such prime satisfies \(pM\le64\tau\), \(\log p\ge2L/3\), and \(p/\tau\le64/M\).
In particular \(\tau\le1\) and \(129\tau\le L/6\) since \(\tau/L=e^{-L/3}\).
Both \(t\) and \(t/p\) lie in (2), regardless of the relative sizes of \(p,N\).

The explicit depth bounds give \(E_t/N\le AL\) and \(E_{t/p}/N\le3AL\), using
\(1+2\log(2/\tau)\le L\) and \(1+2\log(2p/\tau)\le1+2\log128+2L\le3L\).
In (5) the positive costs divided by \(N\) are at most \(129\tau\), hence \(\|v_p\|^2\le4NAL\).
In (3) and (6) the base comparison divided by \(N\) is at most \((1+p)M+\tau/2-\log p\le-L/2\), since \(M\le\tau\).
The distinct-prime comparison divided by \(N\) is at most \((p+l)M+\tau/2\le129\tau\).
These estimates require only upper bounds on real parts.

For \(v=K^{-1}\sum_p v_p\), the \(K\) diagonal and \(K(K-1)\) ordered off-diagonal terms give \(\|v\|^2\le N(4AL/K+129\tau)\).
Averaging against \(v_1\) gives \(\Re\langle v_1,v\rangle\le -NL/2\), hence \(|\langle v_1,v\rangle|\ge NL/2\).
Cauchy–Schwarz with \(\|v_1\|^2\le NAL\) and division by \(N^2L^2\) yield, for \(X=AM^{1/3}\),
\[
 \frac14\le \frac{4A^2}{K}+129A\frac{\tau}{L}
             \le \frac49 X^2+129X .
\]
For \(X\le1\) this implies \(X\ge1/520\), which also holds for \(X>1\).
Since \(M^{-1/3}\ge e^{16}>1040\), subtracting one from \(A\) proves the stated choice of \(c\).

### Sources and limits

I found no unresolved source or applicability issue at the scope used.
The [reflected inequality](../../claims/Yin_C_G0926_v10.md#reflected) uses the [same scalar comparison](../../claims/Yin_C_G0909_v1.md#transfer) at a particular radius.
In [C147 v45, (2)](../../claims/Yin_C_G0147_v45.md#energy) the reflected parameters are conjugated and \(r=e^{-t}\) gives exactly (4).
The local deductions above cover all \(t>0\), including the broader separable domain.
The [rotation product](../../claims/Yin_C_G0909_v2.md#rotation) and its [power-basis determinant](../../claims/Yin_C_G0231_v1.md#powered-order-index) explain the single-orbit calculation.
The candidate proves the extension to a product of minima directly, without invoking a finite bandwidth estimate or requiring a field index for the product.

For source identification, [Matveev, Lemma 2, p. 416 and the finite construction on p. 417](../literature/Mat96/Yin_U001.md#nonvanishing-and-simultaneous-arithmetic-divisibility) covers the single-minimum resultant divisibility at a degree-preserving prime.
The qualitative interval count also follows from [Kedlaya, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus one and error exponent two by subtraction at \(64Y,Y\).
I used the recorded source inspections for these comparisons only.
The effective constants above come from the elementary argument in C219 v9.
No external proof or asymptotic threshold is assumed here.

After checking the premises I compared the corresponding findings on [reflection](Yin_R_G1620_v1.md#finding), [discriminants](Yin_R_G1297_v1.md#finding), [rotations](Yin_R_G1125_v1.md#finding), [coefficient powering](Yin_R_G0562_v1967.md#finding), [the congruence](Yin_R_G1126_v1.md#finding) and [prime counts](Yin_R_G1457_v1.md#finding).
Their applicable parts agree with the checks above.
No broader theorem from these files is needed.

On the [one-denominator examples](../../claims/Yin_C_G0910_v6.md#range), integrality away from \(q\) permits a denominator that is a power of \(q\), so the argument from a nonzero integer to an absolute lower bound requires separate support.
This does not contradict the [large resultants obtained there](Yin_R_G1241_v1.md#finding).
In the [torsion examples](../../claims/Yin_C_G0147_v125.md#tests), every prime coprime to \(U_i\) permutes the primitive \(U_i\)-th roots.
Thus even [distinct entries within each tested list](Yin_R_G1378_v1.md#finding) allow common roots across lists and zero resultants in (6).
Finally \(E_{2/N}\le E_{1/N}\) leaves a \(\log(2N)\) term after normalization in (4).
The two estimates alone give only a degree-dependent lower bound of order \((\log(2N))^{-3}\) for small \(M\).
The [unrestricted gap](../../tasks/Yin_T_G0002_v1.md#contract) remains open in this argument.
This review covers the fixed mathematics only, with no conclusion on later applications or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v18.md#statement) | Both full-degree unit lists, their total measures, all starting powers and absolute constants in (1). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflection, multiplicities, series, diagonal, depth and cancellation in the union. |
| [Finding](#finding) | [Depth comparison](../../claims/Yin_C_G0926_v18.md#scales) | Both bounds of (2) for arbitrary nonempty lists throughout the stated depth interval. |
| [Finding](#finding) | [Distances](../../claims/Yin_C_G0926_v18.md#distances) | General monic separable domain, mixed ordered products, (3), (4) and the sampling bound. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0926_v18.md#rotations) | All integer powers in (5), both products, separability, damping and the reducible determinant. |
| [Finding](#finding) | [Prime average](../../claims/Yin_C_G0926_v18.md#primes) | Both resultants in (6), common growing interval, all norm and real-part estimates and deduction of (1). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v18.md#limits) | Denominator, torsion, degree dependence and limits on the gap question. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at input exponent one for the entire monic integral polynomial. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient reduction with multiplicities, first digit only. |
| [Finding](#finding) | [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) | First paragraph only, effective elementary prime count for real lower endpoints. |
| [Finding](#finding) | [C926 v10](../../claims/Yin_C_G0926_v10.md#reflected) | Scalar reflected distance and damping, with general radius checked locally. |
| [Finding](#finding) | [C147 v45](../../claims/Yin_C_G0147_v45.md#energy) | Equation (2) only, conjugate convention and discriminant normalization. |
| [Finding](#finding) | [C909 v2](../../claims/Yin_C_G0909_v2.md#rotation) | Rotation product only, with the two-orbit extension checked in v18. |
| [Finding](#finding) | [C910 v6](../../claims/Yin_C_G0910_v6.md#range) | Scope comparison only, failure of automatic global integrality with a genuine denominator. |
| [Finding](#finding) | [C147 v125](../../claims/Yin_C_G0147_v125.md#tests) | Scope comparison only, common primitive roots across powered lists. |
