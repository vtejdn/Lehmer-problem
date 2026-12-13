---
author: Yin
---

# Independent whole-proof review of square Hankel determinants and section lifting

<a id="finding"></a>
## Finding on C0858 v8

At 2026-12-12T20:38 UTC I completed the mathematical examination for Yin of the [whole fixed candidate](../../claims/Yin_C_G0858_v8.md), SHA-256 `0708D1974129E2DADAD033199D25D16D4F6282C81BEBAA1C60223B3CA93D87E6`.
I was the independent reviewing agent and took no part in development or repair.
I received the fixed input and the requested scope without proposer discussion, defense or a prior verdict on v8.
I formed my findings from the candidate, the mathematical premises and their proofs before consulting the project reviews of those premises.

**I recommend a proved assessment for (1)–(4), the stated section bound and the conditional implication in the test.**
I found no blocking mathematical or source gap at those scopes.
The hypothesized lower bound and the height comparison remain open.
This finding makes no adoption and supplies no completion review for [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or its [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

### The polynomial and the actual square window

The constant term one and monicity give the positive reciprocity sign.
Odd degree would force the factor \(x+1\), excluded by irreducibility and \(\mu>0\).
For \(e=2,4\) the full degree gives \(d\) distinct conjugates of \(\alpha^e\).
Inversion preserves each orbit, so the reversed products are monic integral polynomials with constant one.
An intersection would identify the two orbits, whose total logarithmic measures are \(2\mu\) and \(4\mu\).

In [C0858 v4](../../claims/Yin_C_G0858_v4.md#construction) take \(b=2,\ j=J=1,\ T=2\).
The even coefficients of \(U_t(x)U_t(-x)\) are signed squares plus twice integral cross terms.
Thus the coefficient operation fixes integral inputs modulo two and takes congruence modulo two to congruence modulo four, giving \(B\equiv A\bmod 4\).
The constant-one unit \(B/A\) lies in \(1+4x\mathbb Z[[x]]\).
The coefficient \(4^k\binom{1/2}{k}\) has 2-adic valuation \(k-v_2(k!)\ge1\) for \(k>0\), and at odd primes coefficient recursion divides by a unit.
Inverting this integral square root gives precisely \(f\), including its sign.
A simple zero of \(A\) has odd order in \(A/B\), so neither \(f\) nor \((f-1)/x\) is rational.
The latter nonzero series over \(\mathbb Q\) has coefficient \(a_{n+1}\) at \(n\).
Its determinant of index \(m-1\) in [BNZ22 v3, §2.2, pp. 4–6, Corollary 2.3](../../literature/pdf/BNZ22.pdf#page=4) is exactly \(\Delta_m\).
In the direct proof in v4 the first nonzero moment at \(j\) after orthogonalizing a monic polynomial of degree \(k\) gives a new block with nonzero antidiagonal at index sum \(j-k\), extending the nonsingular size to \(j+1\).
Thus there are arbitrarily large \(m\) with \(\Delta_m\ne0\).
[C0858 v5](../../claims/Yin_C_G0858_v5.md#residual) motivates the square window with \(n=2d\) here.
No estimate on its extra rows or simultaneous choice of primes enters this argument.

### Model, sheaves and divisors

The monic quadratic relations give free rank two over each base chart, with \(y'=x^{-d}y\) on the overlap.
The cover is proper over the ground ring because the finite morphism and the projective line are proper.
At \(t=0\) the right side is one.
I read the two sections in line 88 as the integral sections and their base changes.
They are disjoint over the good bases, coincide modulo two and need not exhaust solutions over bad rings, as \(3^2=1\bmod 8\) illustrates.

On the good special fibre, squarefreeness of \(AB\) gives a unit \(x\)-derivative at every branch point, all of which are finite.
Elsewhere \(2y\) or \(2y'\) is a unit, including at infinity.
This criterion persists over each good \(R_s\) by nilpotence of \((p)\) and holds directly in characteristic zero.
The simple zeros obstruct a square even over the geometric rational function field, giving a geometrically integral smooth curve.
The two affine charts and their affine intersection compute \(H^1\).
For the \(y\) component the quotient is by \(k[x]+x^{-d}k[x^{-1}]\) inside \(k[x,x^{-1}]\), leaving \(d-1\) terms, and the constant component leaves none.
This also covers the genus-one case \(d=2\) of the double cover.

The displayed action on \(1,e\) squares to \(AB\) and scales by \(t^d\), so the module glues with unchanged base frame even at bad primes.
At a good base the resultant is invertible.
Where \(B\) is invertible, the frame becomes \(1,y/B\).
Where \(A\) is invertible, multiplication by \(y\) sends \(1,A/y\) to \(y,A\), a basis of the algebra on this open.
Indeed \(AB\) is monic and acts injectively on the free algebra, so \(y\) is regular also over the nonreduced base.
On this latter open, \(y=0\) has quotient \(R[x]/(B)\) for ground ring \(R\), since \(A\) is already a unit modulo \(B\).
This gives a flat degree-\(d\) Cartier divisor without splitting the roots.
The frame agrees with \(1,y'/B'\) near infinity.
Hence \(\mathcal M=\mathcal O(D_B)\) on these bases.

Locally \(B=y^2/A\) along \(D_B\) and \(B=t^{-d}B'\) at infinity.
The fibres of zero and infinity are cut out by \(x,t\), respectively, both nonzerodivisors by freeness over the base charts.
Each fibre splits over the good bases because the two signs differ by a unit.
Consequently \(2D_B\sim dH\) and \(H\sim Q_++Q_-\), with the precise principal divisors in the candidate.
Subtracting the proposed representative of \([\mathcal L_m]\) from its defining divisor gives \(m(H-Q_+-Q_-)\).
This verifies the sign, \(2\eta=0\) and the degree \(d-2=g-1\).

### Jet restriction and the full valuation

Twisting the two base summands by \(\mathcal O(m-1)\) gives two polynomials of degree below \(m\) over every ring in question, including two constants at \(m=1\).
In the truncated algebra the assignments \(y=Bf,\ e\mapsto f\) respect both module relations by \(Bf^2=A\).
The quotient defining \(Z_m\) is free on \(1,x,\ldots,x^{2m-1}\) and vanishes on inverting \(x\).
Thus the map taking \(1\) to \(1\) is surjective as a sheaf map, and flatness of its target over the ground ring preserves the kernel sequence under reduction.
At two this construction uses the given integral truncation and requires no unique root in the residue ring.

On the good bases \(2Bf\) is a unit modulo \(x^{2m}\), separating the two factors.
Near \(Q_+\), \(y+1\) is a unit and \(y-1\) is divisible by \(x\).
Thus \(x\) cuts out \(Q_+\) and the selected component is exactly \(2mQ_+\).
The twist adds \((m-1)H\), and restriction in the frame \(1\) subtracts \(2mQ_+\) in the kernel.
At bad primes the proof only uses \(\mathcal K_{m,s}\).

On sections the identity columns eliminate the first \(m\) rows.
Reversing the remaining columns changes \(a_{m+i-j}\) to \(a_{i+j+1}\) with sign \((-1)^{m(m-1)/2}\).
Left exactness suffices to identify the kernel at each depth.
Over the indicated fields the matrix rank persists over the algebraic closure, so singularity is equivalent to geometric effectivity in (1).
The zero divisor of a nonzero geometric section has degree \(d-2\), precluding vanishing on \(d-1\) distinct geometric points.
This gives \(b_{p,s}(m)\le h^0(\mathcal L_{m,\overline{\mathbb F}_p})\le d-1\) at good primes, including \(d=2\).
It gives neither a depth bound nor a scheme multiplicity for theta.

Reduction of kernel sections is coordinate reduction in the polynomial frame.
Over the PID \(\mathbb Z_p\), a least-valuation pivot divides every entry, allowing invertible row and column elimination and iteration.
The basis changes reduce compatibly at all depths.
A Smith coordinate with \(e_i<s\) must lie in \(p^{s-e_i}R_s\) and vanishes upon reduction, whereas \(e_i\ge s\) leaves a free residue coordinate.
Thus the dimension of the image counts precisely the latter coordinates, without assuming surjectivity on global kernel sections or identifying their tensor product with the special-fibre kernel.
With \(v_p(p)=1\) this gives
\[
  \sum_{s\ge1} b_{p,s}(m)=\sum_{s\ge1}\#\{i:e_i\ge s\}
  =\sum_i e_i=v_p(\det J_m)=v_p(\Delta_m).
\]
A zero diagonal entry contributes at every depth and a unit contributes at none.
For nonzero determinant only its prime divisors and finitely many depths contribute.

As an exact check, \(P=x^2-41x+1\) has distinct positive reciprocal roots of different moduli and nonsquare discriminant, so every positive power still has degree two.
Write \(A=1-bx+x^2,\ B=1-cx+x^2\), where \(b=1679,\ c=b^2-2\), and \(u=(c-b)/2=1408680\).
Coefficient comparison gives \(a_1=u,\ a_2=uc-u^2/2,\ a_3=u(c^2-1)-ua_2\), hence \(\Delta_2=u^2(u^2/4-1)\).
Modulo \(11\), \(b,c\) are \(7,3\), giving disjoint simple roots.
Here \(u\) is a unit and \(u+2=11^2\cdot11642\) with \(11\nmid11642\).
Eliminating with the unit entry leaves one direction through depth two and none deeper.
At two, \(m=1\) leaves the scalar \(u=8\cdot176085\), giving one direction through depth three.
Direct enumeration of the residue images through depth four agreed in both cases.
These checks illustrate the proof and supply no asymptotic premise.

### The comparison and the open test

At each \(m\) with \(\Delta_m\ne0\), weighting (2) by \(\log p\) and summing over all primes gives \(\log|\Delta_m|\) by unique factorization.
Omitting bad primes leaves a nonnegative sum bounded above by this logarithm.
The limsup uses one common index, with no exchange of prime sum and limit.

In [C0855 v2](../../claims/Yin_C_G0855_v2.md#argument) the singleton mask \(\{0\}\) is its own orbit for any allowed odd prime.
Its quotient is \(\sqrt{B/A}\), so the application to v8 needs the contour proof for the inverse.
In \(z\) the radicand of \(f(1/z)\) is \(\prod_i\frac{z-\alpha_i^2}{z-\alpha_i^4}\), with value one at infinity.
The disk of radius one and the indicated radial slits contain every zero and pole.
Inversion of the exterior on the sphere gives a domain contractible toward zero.
The normalized branch and its inverse are therefore holomorphic and nonvanishing throughout that exterior.

I checked (SC1)–(SC7) at the needed parameters.
For a slit of logarithmic length \(v\), the Joukowski image after rotation omits an interval of length \(2+e^v+e^{-v}\), giving capacity \(\cosh^2(v/2)\).
For the common disk write \(g_0,g_j,g\) for the exterior Green functions of the disk, single-slit sets and union.
The boundary values are continuous and zero on the respective boundaries, including slit tips, as is also seen from the exterior map whose inverse has modulus tending to one there.
The maximum principle gives \(g_0-g_j\ge0\), and at each boundary point of the union one \(g_j\) vanishes.
Thus \(\sum_j(g_0-g_j)-(g_0-g)\) is nonnegative on the boundary and harmonic across infinity by cancellation.
Its value at infinity bounds the log capacity of the union by the sum of the single costs, allowing repetitions.

The contour moment against \(z^n\,dz/(2\pi i)\) extracts \(a_{n+1}\).
Expanding the two Vandermonde determinants gives \(m!\) copies of the determinant after permuting variables, hence the factor \(1/m!\) in (SC6).
The absolute bound is \(A_\Gamma^m\delta_m(\Gamma)^{m(m-1)}/m!\).
After division of its logarithm by \(m^2\), the contour constant and factorial cost vanish and the diameter term has coefficient tending to one.
Filling the Jordan curve preserves each maximal Vandermonde product by the maximum principle in each variable.
For the image of the circle of radius \(R>1\) the exterior leading coefficient is \(R\operatorname{cap}K_0\).
Letting \(R\downarrow1\) after the fixed-input limsup proves the required capacity bound.
Zero determinants with logarithm \(-\infty\) do not change this limsup.

The single rotation and disk parameter zero give lengths \(2(u_i)_+\) and \(4(u_i)_+\), counting every embedding.
Integrating \(\tanh t\le t\) gives costs at most \((u_i)_+^2\) and \(4(u_i)_+^2\), respectively.
Summation gives \(5E_2(P)\le5\mu^2\) since the summands in \(\mu\) are nonnegative.
There is no degree normalization, extra sheet factor or finite-place lower estimate in this calculation.

Suppose the infimum of positive total logarithmic measures is zero.
After removing zero roots, each primitive irreducible factor has multiplicative measure at least the absolute value of either endpoint coefficient.
Nontrivial content or an endpoint of absolute value at least two would therefore cost at least \(\log 2\).
By multiplicativity we can select irreducible unit factors with positive logarithms tending to zero.
At a degree drop put \(L=\mathbb Q(\alpha^\ell)\), \(e=[\mathbb Q(\alpha):L]>1\), \(\gamma=N_{\mathbb Q(\alpha)/L}\alpha\), \(h=[L:\mathbb Q(\gamma)]\).
The \(e\) extensions of each embedding of \(L\) give equal moduli for \(\alpha\) because their \(\ell\)-th powers agree.
Their product gives the modulus of the corresponding conjugate of \(\gamma\), counted \(h\) times as the embeddings of \(L\) vary.
Thus \(M(\alpha)=M(\gamma)^h\).
The norm stays a unit of degree \(d/(eh)\) with positive logarithm no larger than before.
Iteration terminates with all powers preserving degree.
Eventually the multiplicative measure is strictly below the real root greater than one of \(X^3-X-1\).
Smyth then gives reciprocity at the endpoint, which is neither zero nor one.
The resulting minimal polynomials have the required constant term and full degree property.
This reduces a hypothetical failure of the unrestricted gap without imposing reciprocity on the original polynomials.

The proposed common \(c>0\) would force \(c\mu\le5\mu^2\), hence \(\mu\ge c/5\) along an infinite subsequence approaching zero.
This contradiction proves only the implication.
It supplies neither such a \(c\) nor an unconditional numerical floor \(c/5\) for all inputs.
The height paragraph proposes a comparison with fixed normalization across genera.
It establishes no height identity, torsion conclusion, quadratic height bound or lower bound for \(T(P)\).
The translate, excluded indices, discarded primes and archimedean contribution remain unaccounted for in that proposal.

### Source scope and earlier findings

I checked [Dim19 v1, Lemma 2.1 and Proposition 2.2, pp. 3–4](../../literature/pdf/Dim19.pdf#page=3) after reversal, [Pomerat–Straub v1, Theorem 1.1](https://arxiv.org/pdf/2406.12010v1#page=1) at \(p=2,r=1\), and the BNZ22 indexing above.
The coefficient and determinant arguments are also available locally.
[Hun74, IV.6.12, p. 225](../../literature/pdf/Hun74.pdf#page=251) supplies the PID convention for nonunit factors and free rank.
The matrix proof separately includes valuation zero and \(+\infty\).
I accept the classical transfinite-diameter and exterior-map normalization in [Dim19, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12) and the nonreciprocal threshold in [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1), checked against [Smy08, §5.1, (15)](../../literature/pdf/Smy08.pdf#page=7).
These are statement and applicability checks without a fresh audit of the external proofs.

For the scheme facts I checked the Stacks Project at statement and applicability scope on 2026-12-12 UTC.
The relevant passages are [finite maps, Lemma 29.45.11](https://stacks.math.columbia.edu/tag/01WG), [standard smooth algebras, Definition 10.137.5 and Lemma 10.137.6](https://stacks.math.columbia.edu/tag/00T1), [affine Čech covers, Lemma 30.2.6](https://stacks.math.columbia.edu/tag/01XD), [relative divisors, Definition 31.19.2](https://stacks.math.columbia.edu/tag/056P) and [degrees, Lemma 33.44.9](https://stacks.math.columbia.edu/tag/0AYY).
I checked the local restriction determinant for a chosen auxiliary divisor in [Smith–Varley, PDF p. 8](https://www.math.uga.edu/sites/default/files/inline-files/sv6pfaff.pdf#page=8) and the increment \(\infty_2-\infty_1\) in [Hone v3, §2, (2.18), p. 6](https://arxiv.org/pdf/1907.05204#page=6).
Both are comparisons only.

I compared the rechecked premises with [R1497](Yin_R_G1497_v1.md#finding) on v4, [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding) on the coefficient congruence, [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) on capacity and [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) on descent.
R515 is a self-review.
None of those findings covers the new model or substitutes for checking the inverse germ.
I found no circular dependency or unresolved attribution affecting this argument.
This is a mathematical review without proof-assistant verification or a novelty assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Square window](../../claims/Yin_C_G0858_v8.md#statement) | All input hypotheses, integral inverse, nonvanishing subsequence, good fields, classes, (1) and (2) including all bad-prime qualifications. |
| [Finding](#finding) | [Integral model](../../claims/Yin_C_G0858_v8.md#model) | Both charts, smooth cases, genus, module and line bundle, Cartier divisors, translation and degrees. |
| [Finding](#finding) | [Jets](../../claims/Yin_C_G0858_v8.md#jets) | Sections, truncated quotient, sheaf surjection, base change at every prime and the good-base identification. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0858_v8.md#lifting) | Sign in (3), theta equivalence, all Smith depths, zero determinants, finiteness and the good-prime dimension bound. |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G0858_v8.md#sources) | Both cited passages and limits of attribution. |
| [Finding](#finding) | [Measure test](../../claims/Yin_C_G0858_v8.md#test) | Definitions, all inequalities in (4), inverse continuation, constants, full-domain descent and conditional implication only. |
| [Finding](#finding) | [Height proposal](../../claims/Yin_C_G0858_v8.md#height) | Scope and unresolved requirements only. |
| [Finding](#finding) | [Root extraction](../../claims/Yin_C_G0858_v4.md#root-test) | Square-root witness at two and integrality elsewhere. |
| [Finding](#finding) | [Dyadic construction](../../claims/Yin_C_G0858_v4.md#construction) | Levels one and two, full orbits, integral quotient and small-measure reduction. |
| [Finding](#finding) | [Shift modules](../../claims/Yin_C_G0858_v4.md#rank-proof) | Leading Hankel criterion and finite Smith diagonalization only. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Formula (3) at prime two and exponent two. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | First two dyadic digits, arbitrary residue multiplicities. |
| [Finding](#finding) | [Invariant factors](../literature/Hun74/Yin_U005.md#hun74-u005) | PID conventions applied over the p-adic integers. |
| [Finding](#finding) | [Capacity normalization](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Classical diameter and leading coefficient for the filled contours and slit compactum. |
| [Finding](#finding) | [Capacity proof](../../claims/Yin_C_G0855_v2.md#argument) | (SC1)–(SC7) for a single unrotated mask at disk parameter zero, with the inverse application checked here. |
| [Finding](#finding) | [Ordinary norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | (17)–(19) for degree loss, units, positive total logarithm and termination. |
| [Finding](#finding) | [Reciprocity threshold](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Strict multiplicative threshold in (15) for the descended unit. |
| [Finding](#finding) | [Primary theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Original strict inequality, exclusions and positive reciprocity sign. |
