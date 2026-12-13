---
author: Yin
---

# Independent whole-proof review of the two singular-value tails in C917 v168

<a id="finding"></a>
## Whole-proof finding

**I recommend adoption of [C917 v168](../../claims/Yin_C_G0917_v168.md#statement) in full at its stated scope.**
I found no mathematical gap, circular dependence or unresolved necessary premise in (1)–(7), the two constructions, the fixed-factor variant or the stability assertions.
The same pair works for both signs and both strict tails.
The minor bound includes the actual full log determinant even after augmentation.
I give a source attribution for the elementary rank argument below.

I reached this finding at 2026-12-13T13:09 UTC as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed input and review assignment without proposer discussion or defenses.
I checked the entire working candidate, lines 1–204, 12,932 bytes, SHA-256 `46AED1E1C416A8478AD30B640FAFDE280CB55196461FBA2470C008757DE472A6`.
I formed my findings from the argument, its mathematical premises and the relevant source evidence before consulting prior project review findings.
This is a mathematical review without proof-assistant verification, adoption or a Task decision.

### Signed matrices and the shifted estimate

The hypotheses of [v146](../../claims/Yin_C_G0917_v146.md#data) allow products and any admissible integer \(q\ge1\).
Odd degree would give the common root \(-1\), so \(d\) is even and at least two.
In the increasing orthonormal basis of [v77](../../claims/Yin_C_G0917_v77.md#statement), multiplication modulo \(z^d\) preserves products of germs.
Thus \(A^{\pm1}=T_d(R^{\pm1})\) have unit diagonal.
The differences \(R-1=(Q-P)/P\) and \(R^{-1}-1=(P-Q)/Q\) have coefficients divisible by \(q\) since both denominators have constant one.
This gives integral \(H_\pm,K\).

By reciprocity the coefficient at \(z^{-n}\) at infinity is the Taylor coefficient at \(z^n\) at zero.
For \(n\ge1\) the partial fractions of \(Q/P\) give \(\sum_{P(x)=0}x^{n-1}Q(x)/P'(x)\).
At \(n=i+l+1\) the two Vandermonde factors in \(H_+\) cancel the product of the derivatives in absolute determinant, leaving \(\lvert\operatorname{Res}(P,Q)\rvert/q^d\).
Swapping \(P,Q\) and using \(\det A=1\) gives the same answer for \(H_-,K\).
Simplicity and coprimality give nonvanishing, so integrality implies \(\tau\ge0\).

With reversal \(J\), the lower left block of \(T_{2d}(R)\) has entry \([z^{d+i-l}]R\) and equals \(qH_+J\).
The inverse block is \(qH_-J\).
Block inversion, \(JA^{-1}J=A^{-t}\) and symmetry give
\[
 H_-=-A^{-1}H_+A^{-t}=-KA^{-t},\qquad AH_-=-K^t .
\]
This verifies all four products in (4), including the order of the factors after inversion.

For either orientation in (3), the denominator is \(D_\rho\).
The [reflection factors](../../claims/Yin_C_G0917_v86.md#reflection) have boundary modulus one and center value \(e^{-m(D)}\).
Circle integration and projection give contractions whose determinant is \(e^{-dm(D)}\).
Their inverse expansions are \(dm(D)\), by reciprocating every singular value.
Only the denominator inverse is charged.
The reflected quotient with shift has no disk zero or pole and its log modulus is the Poisson extension of \(a=\rho u-b\).
Indeed the remaining nonconstant factors have bases of modulus at most one.
For a unit base \(\beta\) and \(|z|=1\),
\[
 |1-\lambda\beta z|^2=\lambda|1-\beta z|^2+(1-\lambda)^2 .
\]
For \(1/2\le\lambda<1\) this bounds the negative part of the logarithm by an integrable function, and the positive part is at most \(\log2\).
The Poisson kernel is bounded at each fixed interior point and has mass one, so signed limits and every real shift are allowed.
In [v86 (9)](../../claims/Yin_C_G0917_v86.md#outer), the auxiliary multiplier with log modulus \(-\mathcal P(a_+)\) and its product with the shifted quotient are both contractive.
Its center value \(e^{-\int a_+\,d\nu}\) gives the second term of (3) on inversion.
The argument needs no boundary square integrability of the quotient itself.

In singular bases the maximum exterior norm including order zero equals \(e^\Lambda\), so composition gives subadditivity as in [v83](../../claims/Yin_C_G0917_v83.md#matrix-sums).
Multiplying in either direction in (4) leaves the scalar on the compared matrix and costs at most \(\Lambda(K)\), since transposition preserves singular values and \(\Lambda(K^{-1})=\Lambda(K)-\tau\).
The exponent of \(A\) is \(\rho=\epsilon\kappa\) in each case.
This gives (5) for every \(b\).
At zero both orientations have expansion \(\Lambda(A)\) by unimodularity.
For \(b>0\), \(x^2-4b(x-b)=(x-2b)^2\) and \(m(D_\rho)\le M\) give (6), with \(u\in L^2\) by its logarithmic singularities.

### Cyclotomic data, multiplicities and the fixed seed

Write \(d_0=\varphi(N)\) for the original degree and \(d=d_0\) or \(d_0+10\) for the degree in use.
For odd squarefree \(N>1\), the two primitive orbits are simple, disjoint and closed under inversion without fixed points.
They give monic reciprocal irreducible integral polynomials with constant one.
Negation maps the primitive \(2N\)-th roots bijectively onto those of order \(N\).
Squaring gives the same target once each because it permutes the odd-order orbit after negation.
Thus \(P(-z)=P_{[2]}=Q\) in even degree, giving the congruence modulo two.
The ratio of the two root orders is two, so the absolute resultant is \(2^{d_0}\).
This gives \(\tau=M=0\).

Write \(S\) for the [Lehmer seed in C226](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) to distinguish it from the scale \(L\).
I obtain \(S(z)=z^5 g(z+z^{-1})\), where
\[
 g(x)=x^5+x^4-5x^3-5x^2+4x+3 .
\]
Modulo two there is no linear factor and the remainder modulo \(x^2+x+1\) is \(x\).
Every reducible quintic over a field has a factor of degree one or two, so \(g\) is irreducible modulo two and hence over the rationals.
Its values at \(-2,-3/2,-1,0,1,2,3\) are \(-1,3/32,-1,3,-1,-1,159\), giving four simple interior traces and one above two.
The quadratic lift is irreducible over the trace field since the discriminant \(x^2-4\) is negative at an interior real embedding.
Thus \(S\) has degree ten as a minimum, one expanding root \(\lambda>1\), its inverse and eight unit-circle roots, with no torsion by irreducibility.
Every embedding fiber above a positive power has size equal to the relative degree, and only \(\lambda\) can lie above \(\lambda^k\).
This gives full degree at every positive power, as required in [v146](../../claims/Yin_C_G0917_v146.md#powers).
The squared list is simple, nontorsion and disjoint from the original because the two irreducible minima have distinct maximum moduli.

Multiplying \(S(z)S(-z)=S_{[2]}(z^2)\) gives the ascending coefficients
\[
 (1,-1,0,-1,1,-1,1,-1,0,-1,1)
\]
of \(S_{[2]}\), verifying reciprocity, integrality, constant one and congruence to \(S\) modulo two.
Neither list meets either torsion set.
The products are therefore simple, coprime, monic, reciprocal and related by full squaring, with \(M=3m(S)>0\) fixed.
No negation identity or vanishing of the enlarged \(\tau\) is used.
The added log modulus \(\log|S_{[2]}/S|\) has fixed finite \(L^2\) norm.
Its \(L^1\) norm bounds the change in \(t_R\) by the Lipschitz property of the positive part.

### Exact moments and the two choices of primes

All integrations use circle probability.
For \(f_a=\log|1-z^a|\), the radial series of \(f_1\) gives coefficients \(-1/(2|k|)\) for \(k\ne0\) in \(L^2\), with mean zero.
Matching the frequencies \(a(b/g)j=b(a/g)j\), \(g=\gcd(a,b)\), gives \(\pi^2g^2/(12ab)\) for the inner product.
For odd \(a,b\), the four products of \(2f_a-f_{2a}\) and \(2f_b-f_{2b}\) give the multipliers \(4,-1,-1,1\) of this answer.
In particular \(v=\pi^2/4\).
The quotient at \(z,-z\) gives the signed divisor expansion since every divisor is odd.
At each prime \(p\mid N\), the two equal choices contribute one each and the two unequal choices contribute \(-1/p\) each.
The product is \(2^r\varphi(N)/N\), proving (7) for every stated \(N\) without a separation limit.

As a check on the constants, \(u_0(e^{it})=\log|\tan(t/2)|\) has density \(1/(\pi\cosh x)\) by substitution.
For \(j=1,2\), integration of \(z^{2j}/\cosh z\) around the positively oriented rectangle with vertices \(\pm H,\pm H+i\pi\) as \(H\to\infty\) gives
\[
 \int_{\mathbb R}\frac{x^{2j}+(x+i\pi)^{2j}}{\pi\cosh x}\,dx
       =2(i\pi/2)^{2j}.
\]
The vertical integrals tend to zero exponentially up to a polynomial factor, and the sole pole has residue \((i\pi/2)^{2j}/i\).
Symmetry gives \(2v-\pi^2=-\pi^2/2\) and \(2w-6\pi^2v+\pi^4=\pi^4/8\).
Hence \(w=5v^2\) and \(\gamma=\sqrt{v/8}=\pi/(4\sqrt2)\).
The proof itself only needs \(w<\infty\) and \(v>0\) for this choice of \(\gamma\).

For [the separated primes](../../claims/Yin_C_G0917_v147.md#obstruction) put \(D=2^r=L^2\).
At fixed \(r\), the largest differing prime separates any two divisor products by a ratio greater than \(T\).
The largest active divisor thus dominates any fixed nonzero integer frequency combination once \(T\) exceeds the sum of absolute coefficients.
This gives product Haar convergence on characters and then on continuous tests by product Fejér approximation.
Clipping \(u_0\) at \(\pm H\) gives a continuous test after extension at its singularities.
On either law the error in the absolute sum is at most \(D\int(|u_0|-H)_+\,d\nu\) by the marginals.
This tends to zero at fixed \(r\), with no independence assumption on a finite divisor list.
For the limiting independent signed sum, centering kills all singleton indices, giving
\[
 \mathbb E W^2=Dv,\qquad
 \mathbb E W^4=Dw+6\binom D2 v^2,\qquad
 \mathbb E|W|\ge\frac{(Dv)^{3/2}}{\sqrt{\mathbb E W^4}}\ge\gamma L
\]
by Hölder with exponents \(3/2,3\) on \(|W|^{2/3}|W|^{4/3}\).
Taking half the limiting lower bound and then half the absolute mean since \(\int u=0\) gives \(t_R\ge\gamma L/4\) before augmentation.
The fixed change costs at most another factor two eventually.
The triangle inequality and (7) give \(\|u\|_2^2\le4vL^2\) for both pairs.

The [second construction](../../ledger/Yin_L_G0462_v225.md#conductors) uses primes selected in \([X,2X]\), \(X=\exp(C_0r)\), with the short relations excluded.
With truncation order \(T=D^2\), collect a relation with at most four distinct divisors and total coefficient size at most \(4T\) into \(a+pb=0\) at the next prime \(p\).
Every nonempty group has nonzero sum by induction, even when a divisor occurs in both groups before scaling.
There are \(O((DT)^4)=O(2^{12r})\) choices of relations, each excluding at most one prime.
The [dyadic bound](../../ledger/Yin_L_G0462_v54.md#all-units), lines 139–142, gives \(\gg X/\log X\) primes.
Indeed for \(n=\lfloor X\rfloor\) one has \(\log\binom{2n}{n}\ge2n\log2-\log(2n+1)\).
Small bases cost \(O(\sqrt n\log n)\), primes in \((2n/3,n]\) contribute zero, and \(\psi(2n/3)\le(4n/3)\log2+O(\log^2 n)\) by the dyadic upper bound.
This leaves positive linear logarithmic weight in \((n,2n]\).
Fixed \(C_0>12\log2\) suffices even after excluding earlier primes.
Thus \(\log d=C_0r^2+O(r)\) with either degree, giving the asserted lower bound on \(L\) with some \(c_0>0\).

I checked the [fourth-moment argument](../../ledger/Yin_L_G0462_v225.md#moments) used by [v142 (2)](../../claims/Yin_C_G0917_v142.md#orbits).
Write \(F_T\) for the Fejér mean of \(f_1\) to distinguish it from a dilate.
The kernel is nonnegative with mass one, so \(\|F_T\|_4\le\|f_1\|_4\), and its Fourier weights give
\[
 \|f_1-F_T\|_2^2=\frac{T}{2(T+1)^2}+\frac12\sum_{k>T}k^{-2}\le T^{-1}.
\]
The signed sum \(U\) of the \(D\) truncated dilates thus differs from \(G=\log|\Phi_N|\) in \(L^1\) by at most one.
After collecting repetitions in products through order four, every surviving frequency must vanish at each distinct divisor by the exclusion above.
Consequently
\[
 \frac{\|U\|_2^2}{D}=\|F_T\|_2^2\longrightarrow v/3,\qquad
 \frac{\|U\|_4^4}{D^2}=\frac{\|F_T\|_4^4}{D}
       +3(1-1/D)\|F_T\|_2^4\longrightarrow 3(v/3)^2 .
\]
The same interpolation gives \(\liminf\|G\|_1/L\ge\sqrt v/3\).
Squaring has both primitive orbits as the full inverse image of the odd-order orbit, each root once, so \(\Phi_N(z^2)=\Phi_N(z)\Phi_{2N}(z)\).
Hence the unaugmented logarithm is \(2G(z)-G(z^2)\), with norm at least \(\|G\|_1\) by measure preservation.
It has mean zero.
This yields \(\liminf t_R/L\ge\sqrt v/6>\gamma/8\) even after the bounded seed cost.
Thus the stated allowance for smaller constants is safe and the same conservative constants already suffice.

### Energy and the two full-degree estimates

For either cyclotomic polynomial \(B_0\), negation preserves the absolute discriminant and the power basis identifies the field and polynomial discriminants.
Thus \(D_{B_0}=d_0\log d_0-\log|\operatorname{disc} B_0|\) satisfies
\[
 D_{B_0}/d_0=\log(d_0/N)+\sum_{p\mid N}\frac{\log p}{p-1}
\]
with the sum over primes.
This tends to zero for fixed \(r\) as the separation grows, so one can also impose \(D_{B_0}\le d_0\) and increasing degree when choosing \(T\).
In the second construction the upper bound is \(r\log(2X)/(X-1)=o(1)\).
Here \(d_0\) is used before adding factors.

Expanding the absolutely convergent energy at \(t=1/d\) gives \(d_0\) diagonal terms \(-\log(1-e^{-t})\).
For distinct unit roots, \(|1-e^{-t}x\bar y|\ge e^{-t/2}|x-y|\).
The ordered pairs give the absolute discriminant once, so [C926 v18 (4)](../../claims/Yin_C_G0926_v18.md#distances) and \(1-e^{-t}\ge te^{-t}\) give
\[
 E_{B_0}(1/d)\le D_{B_0}+d_0\log(d/d_0)+d_0/d+d_0(d_0-1)/(2d).
\]
This checks [v148 (6)](../../claims/Yin_C_G0917_v148.md#residues) and the required change of depth since \(d_0\log(d/d_0)\le10\).
The original difference costs at most twice the sum of the energies.
The extra reflected difference has modulus at most twenty per moment, counting all ten roots on each side even at reflected coincidences.
Its energy is at most \(-400\log(1-e^{-1/d})=O(\log d)\).
Another use of \(|a+b|^2\le2(|a|^2+|b|^2)\) gives \(E_-(1/d)=O(d)\) uniformly.

I checked both [v147 estimates](../../claims/Yin_C_G0917_v147.md#statement) on the actual pair at full degree.

* For the lower bound take \(X=Q,Y=P\), exponent one, \(V=2d\) and length \(n=d/2\) in [v94 (2)](../../claims/Yin_C_G0917_v94.md#statement).
  With minimizing constant-one denominator \(D_*\) and numerator \(T_n(R)D_*\), the model has constant terms one, agreement modulo \(z^n\), degree sum at most \(2n-2\) and log maximum height at most \(\log\rho_n(R)\) by the quadratic mean.
  The arithmetic sign comes from the original integral coprime pair.
  At reflected length \(2d\), [v87 (4)](../../claims/Yin_C_G0917_v87.md#energy) retains the loss \(m(P)/2\) from \(t_R/2\).
  The model may have complex coefficients.
  With \(V/n=4\), the height coefficient is \(4+16\cdot4=68\) and the remaining bound is \(\log2+2\sqrt2+32+160\log7+35M\).
  Reverse orthogonalization of the \(2d\)-by-\(d\) graph gives the product of the prefix minima.
  Truncation makes them nondecreasing, so at least \(d/2\) factors dominate \(\rho_n(R)\), the others are at least one, and passing to \(\Lambda\) loses at most \(d(\log2)/2\).
  This verifies the coefficient \(d/136\), including the length-one endpoint.
* The first \(d\) columns of \(T_{2d}(R^{-1})\) times \(A\) form the stack of \(I,-qKJ\) without volume change.
  Its log volume is \(\Gamma(qK)\ge\Lambda(K)\).
  Reflection at length \(2d\) costs at most \(2dM\) by the unit-diagonal constant-modulus factors, and undoing damping costs at most \(sd^2\) by the maximal index-sum difference for \(d\) columns.
  The damped reciprocal of \(Q^\flat/P^\flat\) has constant one and is analytic and nonvanishing past the closed disk.
  The positive Fourier coefficients of its log squared modulus are \(e^{-sn}Z_n/n\).
  In [C926 v12 (8)](../../claims/Yin_C_G0926_v12.md#analytic-factor), extending the columns to full shifts bounds the squared volume by the size-\(d\) Toeplitz determinant.
  The determinants increase weakly because reversing the monic residual factor and conjugating gives constant one with unchanged boundary norm.
  The fixed-symbol limit thus bounds the finite log volume by \(E_-(2s)/2\).
  At \(s=1/(2d)\) this gives \(\Lambda(K)\le2dM+d/2+E_-(1/d)/2=O(d)\), without any uniform limit in the symbol.

### Tail counts, minor dimensions and perturbations

Since \(M\) is bounded in both examples, (5) at zero shows that each \(H_\epsilon^\kappa\) has expansion at least \(\gamma dL/1088-O(d)\), hence at least \(\alpha dL\) eventually with \(\alpha=\gamma/2176\).
At \(b=BL\), the quadratic term of (6) is at most \(C_2dL/(4B)\le\alpha dL/8\).
The remaining \(O(d)\) is also at most \(\alpha dL/8\) eventually.
These choices are simultaneous over the signs, inversions and fixed seed.

For \(y=\log s_i(H_\epsilon^\kappa)\), \(y_+-(y-BL)_+=\min(y_+,BL)\).
The sum is at least \(3\alpha dL/4\).
Terms at or below \(cL\) contribute at most \(cL\) each and the others at most \(BL\) each.
Thus at \(c=\alpha/4\) there are at least \(\lceil\delta d\rceil\) strict exceedances for \(\delta=\alpha/(2B)\).
With \(C_2=4v=\pi^2\) one has \(B=2C_2/\alpha>\max(1,\alpha)\), so
\[
 c=\frac{\pi}{34816\sqrt2},\qquad
 \delta=\frac{\alpha^2}{4C_2}=\frac1{606076928}.
\]
Reciprocating the singular values of \(H_\epsilon\) with multiplicity gives the strict lower tail of \(H_\epsilon^{-1}\), while \(\kappa=-1\) directly gives its upper tail.
Each tail separately contains at least \(100/606076928\) percent of the \(d\) values.
No equality at a threshold is counted and the two tails are disjoint.

For \(h=\#\{i:s_i(H_\epsilon)>1\}\) this gives \(\lceil\delta d\rceil\le h\le d-\lceil\delta d\rceil\), allowing ties at one.
The exterior matrix at this proper order has \(\binom dh\) rows and as many columns, with the minors as entries.
Its norm is at most \(\binom dh\) times the largest absolute entry by the Frobenius bound.
Its log norm is exactly \(\Lambda(H_\epsilon)=\tau+\Lambda(H_\epsilon^{-1})\).
Thus the largest log minor is at least \(\tau+\alpha dL-d\log2\ge\tau+cdL\) eventually.
This uses the unscaled matrix and allows different witnesses for the two signs.

Deleting \(k=o(d)\) values leaves at least \(\lceil\delta d\rceil-k\) in each tail.
For a rank-\(k\) additive perturbation of the matrix being counted, intersect each tail's right singular space with the kernel.
Dimension drops by at most \(k\) and on every nonzero vector the strict norm inequality persists.
If the new count were smaller than this dimension, the intersection would meet the new complementary space nontrivially, where the norm ratio is respectively at most the high threshold or at least the low threshold.
This proves both count bounds even if the resulting matrix is singular.
It gives no guarantee that a perturbed matrix remains invertible.

### Source completeness, earlier reviews and limits

I found the substantive premises identified and applicable.
I checked the following sources at statement and application depth, without a new audit of the full external proofs.

* [Den09, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) supplies the total log integral, with no division by degree.
  I used the boundary convention of [Hay59, Part I, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001).
  [ABR01, pp. 12–15, (1.15)–(1.16), Proposition 1.20 and Theorem 1.21](../literature/ABR01/readme.md#selected-poisson-attribution) cover the kernel and continuous reproduction in dimension two.
  The passage to singular boundary data is local to v86.
* [Bell, pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) gives the primitive orbits, factorization, integrality, irreducibility and power basis.
  I checked [the discriminant on p. 7](../literature/Bel17/Yin_U002.md#bel17-u002) with the basis attribution corrected in U001.
  [Louboutin, p. 75](../literature/Lou97/Yin_U001.md#lou97-u001) applies with \(2N>N>1\) and prime quotient two.
* I checked the journal edition of [Lalín and Sinha, Definitions 1–2, Theorem 21 and Proposition 22](../literature/LS11/Yin_U001.md#definitions), pp. 257–258 and 270–271.
  The [printed mixed formula](../literature/LS11/Yin_U001.md#mixed) on p. 259 gives \(+\pi^2/24\) for orders \(4,2\), whereas the binomial kernel gives \((\pi^2/12)(1/2-1/4-1+1/2)=-\pi^2/48\).
  Neither that formula nor Proposition 23(1) supplies (7).
* [Simon, Sim05b, Theorem 1.1, p. 3, (1.5)](https://arxiv.org/pdf/math/0402110#page=3) uses determinant index \(d-1\) for size \(d\) and positive frequencies only.
  The log weight here is real analytic, of mean zero, with integrable exponential.
  [Tropp, Tro22, §2.5, Proposition 2.36, p. 18](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31) gives the exterior products at distinct indices, including repeated singular values.
* **Attribution only.**
  Lines 176–180 give a complete dimension proof of the rank bound without naming a source.
  The matching reference is [Kösters and Tikhomirov, KT18, arXiv:1506.04436v2, §6.1, Lemma 6.3, p. 30](https://arxiv.org/pdf/1506.04436#page=30).
  For square \(C\) and a perturbation \(F\) of rank \(k<d\), take the second index \(k+1\), so \(s_{k+1}(F)=0\).
  Applying the sum bound also to \(C=(C+F)-F\) gives both index shifts by \(k\).
  Theorem 6.1 there matches the product bound of v83.
  This supplies the missing rank attribution for any later assessment without adding a proof premise.

After the independent checks I compared [R1741](Yin_R_G1741_v1.md#finding), [R1744](Yin_R_G1744_v1.md#finding), [R1745](Yin_R_G1745_v1.md#finding) and [R1746](Yin_R_G1746_v1.md#finding) on the indicated construction and matrix interfaces.
The prefixes through lines 120, 281 and 266 of v142, v147 and v148 respectively match their reviewed digests.
For v146 the proof through line 184 reproduces the reviewed digest on excluding lines 136–138 in memory, an attribution addition concerning an unused inverse formula.
I also compared the relevant scopes of [R1607](Yin_R_G1607_v1.md#finding), [R1622](Yin_R_G1622_v1.md#finding) and [R1626](Yin_R_G1626_v1.md#finding) against the current truncation, exterior and Poisson arguments.
I used [R1647](Yin_R_G1647_v1.md#finding) and [R1628](Yin_R_G1628_v1.md#finding) for prior coverage of the finite lower estimate with its denominator loss, and [R1625](Yin_R_G1625_v1.md#finding) and [R1642](Yin_R_G1642_v1.md#finding) for the finite determinant and distance estimates at the scopes checked above.
[C226's R513 finding](Yin_R_G0513_v1.md#current-joint-minor-finding) is self-reviewed.
The seed check above is independent of its finite certificate and of any classification beyond this polynomial.
I used all earlier findings only for the unchanged inputs they cover.

The radial potential mentioned in the introduction is motivation only.
The [v148 criterion](../../claims/Yin_C_G0917_v148.md#criterion) concerns growing prime powers on nontorsion units with measure tending to zero through positive values and full degree at every positive power.
Here \(q=2\), the irreducible examples have measure zero, and the positive examples are reducible with fixed measure.
These examples neither settle that criterion nor answer [G0001](../../tasks/Yin_T_G0001_v1.md#contract).
This finding covers no later proof or consumer.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Entire statement](../../claims/Yin_C_G0917_v168.md#statement) | Lines 1–54, both signs on one pair, both strict proportions in (1), (2) with the full determinant, both linear bounds, the fixed seed and both choices of degree. |
| [Finding](#finding) | [Shifted estimates](../../claims/Yin_C_G0917_v168.md#tails) | Lines 55–96, general hypotheses, both orientations and inversions, all real shifts in (3)–(5) and the positive shift in (6). |
| [Finding](#finding) | [Cyclotomic second moment](../../claims/Yin_C_G0917_v168.md#moment) | Lines 97–122, exact mixed binomial calculation, variance and (7) for every odd squarefree conductor greater than one. |
| [Finding](#finding) | [Prime selection and constants](../../claims/Yin_C_G0917_v168.md#selection) | Lines 123–155, limiting moments, quantifiers, root lists, measure, depth, fixed-factor costs and all four unshifted bounds. |
| [Finding](#finding) | [Both counts and proper minors](../../claims/Yin_C_G0917_v168.md#count) | Lines 156–181, clipping constants and percentages, strict inequalities, reciprocity, exterior dimensions, determinant excess, deletions and rank perturbations. |
| [Finding](#finding) | [Controlled degrees](../../claims/Yin_C_G0917_v168.md#degree) | Lines 182–204, selected conductors, doubling, degree and energy estimates, both versions, constants and full limit of the obstruction. |
| [Finding](#finding) | [v77 Taylor sections](../../claims/Yin_C_G0917_v77.md#statement) | Increasing orthonormal monomials and multiplication modulo the stated length. |
| [Finding](#finding) | [v83 singular sums](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Definition, exterior products, order zero and subadditivity for square matrices. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | All factors, center values, boundary modulus and orientation. |
| [Finding](#finding) | [v86 (9)](../../claims/Yin_C_G0917_v86.md#outer) | General Poisson hypothesis, singular limits, constant shift and both contractive multipliers. |
| [Finding](#finding) | [v146 hypotheses](../../claims/Yin_C_G0917_v146.md#data) | Positive even degree, reciprocity, separability, coprimality and coefficient congruence. |
| [Finding](#finding) | [v146 forms](../../claims/Yin_C_G0917_v146.md#forms) | Both series, indices, normalization by \(q\) and definition of the mixed matrix. |
| [Finding](#finding) | [v146 (2)](../../claims/Yin_C_G0917_v146.md#statement) | Integrality, nonsingularity, signed identities and common absolute determinant. |
| [Finding](#finding) | [v146 trace](../../claims/Yin_C_G0917_v146.md#trace) | Expansion at infinity and determinant by simple roots, including products of fields. |
| [Finding](#finding) | [v146 blocks](../../claims/Yin_C_G0917_v146.md#mixed) | Reversal and inversion of the two Taylor blocks. |
| [Finding](#finding) | [v146 power lists](../../claims/Yin_C_G0917_v146.md#powers) | Full degree, distinct squares and disjointness for the fixed unit. |
| [Finding](#finding) | [v147 conventions](../../claims/Yin_C_G0917_v147.md#data) | Total logarithmic measures, positive mean and both singular sums. |
| [Finding](#finding) | [v147 signed energy](../../claims/Yin_C_G0917_v147.md#energy) | Reflected moments, multiplicities and damping after taking the signed difference. |
| [Finding](#finding) | [v147 (1)–(2)](../../claims/Yin_C_G0917_v147.md#statement) | Lower estimate for the Taylor expansion and upper estimate for the mixed matrix at the actual degree. |
| [Finding](#finding) | [v147 lower bound](../../claims/Yin_C_G0917_v147.md#lower) | Least-squares lengths, original integer pair, degree sum, constants and graph loss. |
| [Finding](#finding) | [v147 first block](../../claims/Yin_C_G0917_v147.md#blocks) | Volume of the first \(d\) columns and the factor \(q\). |
| [Finding](#finding) | [v147 damped columns](../../claims/Yin_C_G0917_v147.md#columns) | One interval at length twice the degree, projection, damping and log volume cost. |
| [Finding](#finding) | [v147 (6)–(7)](../../claims/Yin_C_G0917_v147.md#obstruction) | Separation, character limit, integrability, moments, orbits, resultant and discriminants. |
| [Finding](#finding) | [v147 fixed factors](../../claims/Yin_C_G0917_v147.md#positive) | Enlarged degree, all roots, actual depth, measure and logarithmic costs. |
| [Finding](#finding) | [v148 (6)](../../claims/Yin_C_G0917_v148.md#residues) | Individual energy bound on the cyclotomic lists. |
| [Finding](#finding) | [v148 exterior entries](../../claims/Yin_C_G0917_v148.md#minors) | Operator norm versus largest minor at one unscaled order. |
| [Finding](#finding) | [v148 comparison](../../claims/Yin_C_G0917_v148.md#criterion) | Domain of the simultaneous test only. |
| [Finding](#finding) | [v142 (2)](../../claims/Yin_C_G0917_v142.md#orbits) | Selected conductors and lower absolute moment of the unseeded cyclotomic logarithm. |
| [Finding](#finding) | [v142 doubling](../../claims/Yin_C_G0917_v142.md#cancellation) | Primitive preimages, quotient identity and norm lower bound for the cyclotomic part only. |
| [Finding](#finding) | [L462 v225 selection](../../ledger/Yin_L_G0462_v225.md#conductors) | Dyadic prime count, exclusion of short relations, distinct primes and degree growth. |
| [Finding](#finding) | [L462 v225 moments](../../ledger/Yin_L_G0462_v225.md#moments) | Fejér errors, repeated divisors, second and fourth moments and interpolation. |
| [Finding](#finding) | [C226 v1 seed](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Exact degree-ten polynomial, one expanding conjugate and preservation of power degrees only. |
| [Finding](#finding) | [v94 (2)](../../claims/Yin_C_G0917_v94.md#statement) | Integral original pair with exponent one and complex model at half the degree. |
| [Finding](#finding) | [v94 arithmetic](../../claims/Yin_C_G0917_v94.md#arithmetic) | Resultant sign and denominator loss before the divergence applications. |
| [Finding](#finding) | [v87 (4)](../../claims/Yin_C_G0917_v87.md#energy) | Unit weights at twice the degree and the denominator term. |
| [Finding](#finding) | [C926 v12 (8)](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Finite Gram estimate for a damped analytic nonvanishing symbol with constant one. |
| [Finding](#finding) | [C926 v18 (4)](../../claims/Yin_C_G0926_v18.md#distances) | Ordered pairs and diagonal terms for the original list at both depths. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Circle probability and total log measure only. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Kernel, unit mass and continuous harmonic reproduction on the disk. |
| [Finding](#finding) | [LS11 binomial kernel](../literature/LS11/Yin_U001.md#definitions) | Definitions 1–2, Theorem 21 and Proposition 22 with the two odd indices and their doubles. |
| [Finding](#finding) | [LS11 discrepancy](../literature/LS11/Yin_U001.md#mixed) | Excluded mixed expression and its counterexample only. |
| [Finding](#finding) | [Bel17 primitive orbits](../literature/Bel17/Yin_U001.md#bel17-u001) | Definition, factorization, degree, integrality, irreducibility and power basis. |
| [Finding](#finding) | [Bel17 discriminant](../literature/Bel17/Yin_U002.md#bel17-u002) | Absolute discriminant for the odd order and its negation. |
| [Finding](#finding) | [Lou97](../literature/Lou97/Yin_U001.md#lou97-u001) | Resultant for conductor quotient two and smaller conductor greater than one. |
