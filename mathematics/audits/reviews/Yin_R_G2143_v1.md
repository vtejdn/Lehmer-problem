---
author: Yin
---

# Reflections at odd prime periods in C933 v127

## Finding

At 2026-12-26T09:28 UTC I found the full [C933 v127 candidate](../../claims/Yin_C_G0933_v127.md#statement) supported at its stated scope.
I found no gap in (1)–(18), the mixed-sign estimate, the finite example or the conditional pressure applications.
The same axis gives both conclusions of (1).
The reduction leaves the existence of a short element with the required properties open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed candidate, review questions, original objective and startup and allocation facts.
I verified SHA-256 `3A9788995125BBE7A6BC8263BF1AF6B126DB4F52F70918DA4EB2B11D15D47356` for all 29,118 bytes of the working file, lines 1–515, before any assessment append.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs before consulting the input decisions, earlier findings, bindings and source inspections.
I used no development dialogue, author defense, profile, draft, strategy or coordination list.
This is an isolated independent review of an intermediate proof, with no Claim decision or Task verdict.

### Quotients, pairings and odd points

Reciprocity pairs the off-center terms of \(X^{-g}P\) into the integral polynomials \(V_j\) and gives \(A=Q(T)\).
A torsion root would force the irreducible \(P\) to divide a polynomial \(X^k-1\), contradicting \(\mu>0\).
Thus \(A\) is invertible over the reals and \(K=A^{-1}\mathbb Z^n/\mathbb Z^n\).
The shifts \(S^j e_0=e_{-j}\) identify the cyclic polynomial lattice with \(\mathbb Z^n\).
The inverse image of \(A\mathbb Z^n\) is \((X^{-g}P)=(P)\) there.
The map \([w]\mapsto [A^{-1}w]\) from the lattice cokernel has inverse \([u]\mapsto[Au]\).
This proves (2) with the forward shift and, since \(Jq=q\), identifies \(J\) with inversion of \(X\) and \(H_x\) with \(aR\).

The kernel of \(\partial\) is the group of constants killed by \(P(1)\), since \(S^2\) traverses the cycle.
The coordinate sum kills \(\partial K\) and has image of order \(c\), as \(P(1)\) kills it and the sum at \(q\) is \(1/P(1)\bmod1\).
Thus \(W\) is exactly its kernel.
The isomorphism \(K/C\to W\) sends \([x]\) to \(\partial x\).
The restriction of the projection to \(W\) has kernel \(C\cap W=C[n]\) of order \(\gcd(n,c)\).

In \(b\), integer changes of lifts pair integrally with \(Av,Au\), and testing against \(A^{-1}e_j\) detects every nonintegral coordinate.
Since \(A\) is symmetric and commutes with \(\partial\), the real matrix \(A\partial\) is skew-symmetric.
Hence \(u^{\mathsf T}A\partial u=0\) over the reals, including for lifts of elements of order two.
The right radical of \(\omega\) is \(\ker\partial=C\) by nondegeneracy of \(b\), and alternation gives the same left radical.
On each nondegenerate group the distinct pairing characters are orthogonal and already exhaust the dimension of its function space.
For (3) the two orders of summation give \(|U||U^\perp|\) and \(|U\cap C||K|\).
In particular, if all shifts of \(x\) lie in an isotropic subgroup then so does \(H_x\), giving \(|H_x|^2\le c|K|\).

The zero coordinate in \(L\) permits real odd lifts even at half-integers and excludes nonzero constants.
An odd lift is orthogonal to the even vector obtained by applying \(A\partial\) to an odd lift.
Thus \(L+C\subseteq L^\perp\), so (3) gives \(c|L|^2\le |K|\).
Opposite coordinates sum to zero, giving \(L\subseteq W\) and preserving the zero coordinate under \(T\).
For \(w,Sw\in L\), applying \(J\) to \(Sw\) gives \(Sw=S^{-1}w\), whence \(w\) is constant and zero.
This proves directness in (4), while \(S^2=TS-I\) makes the sum stable and \(S^{-1}=S^{n-1}\) places it in \(H_y\).
Since \(h=-\partial q\in L\) generates \(W\) under shifts, (4) forces equality in the bound for \(L\) and \(B_h=L\).
This gives (5) inside \(K\), and \(|L^\perp|=c|L|\) gives maximal isotropy of the image in \(K/C\).
No splitting into eigenspaces by division by two is required.

### The index bound and a common axis

Counting the fibers of \(\partial\) on \(H_x\) gives (6) with the subtracted term \(\log[C:C\cap H_x]\).
In (8), multiplication by \(X^r\) changes the second term to \(-\varepsilon_r b\), so cancellation uses the same \(b\) for the two indices.
After removing a unit, the surviving operator is \(S^{2(r-s)}-I\) or \(S^{2(r-s)}+I\).
The first has kernel \(C\).
In the second kernel \(S^{4(r-s)}\) fixes each point, so primality and oddness give exactly \(C[2]\).
Restriction to \(H_x\) therefore multiplies \([K:H_x]\) by the size of its intersection with the respective kernel to give the principal index.
This argument needs no equality between \(aR\) and \(a^*R\).

For equal signs the image on \(K\) has sum zero and size \(|K|/c\), so \((X^{2r}-X^{2s})R=\Delta R\).
Multiplying the equality of ideals by \(a\) gives \(I_r+I_s\supseteq\partial H_x\) for the reflections.
The map \(R/\operatorname{Ann}(\Delta)\to\Delta R\), \(\bar v\mapsto\Delta v\), is bijective as a module map.
Shift stability pulls each \(I_r\) back to an ideal of this quotient \(R'\), and \(\partial H_x\) pulls back to \(\bar a R'\).
This avoids any injectivity assumption on \(\partial|_W\).

In \(\prod_{j<i}(J_{r_i}+J_{r_j})\), every term using a factor from \(J_{r_i}\) lies in \(J_{r_i}\) and the remaining product lies in \(M_{i-1}\).
The product contains \(\bar a^{i-1}R'\).
Multiplication by \(\bar a^v\) maps \(R'/\bar aR'\) onto \(\bar a^vR'/\bar a^{v+1}R'\), so the logarithmic index of \(M_{i-1}+J_{r_i}\) is at most \((i-1)\delta_W\) even for a zero divisor.
The map from \(M_{i-1}\) to \((M_{i-1}+J_{r_i})/J_{r_i}\) has kernel \(M_i\).
Summing the index identities gives
\[
 \sum_{i=1}^k\log[R':J_{r_i}]=\log[R':M_k]+\sum_{i=2}^k\log[R':M_{i-1}+J_{r_i}].
\]
This gives (7), including \(k=1\), and adding \(k\log c\) gives the bound in \(K\).
At \(x=q\) one has \(\partial H_x=W\) and \(I_0=0\), forcing every other \(I_r=W\) and the asserted equality on lists containing zero.
For \(k=2\) a constant \(x\) also gives equality with \(\delta_W=\log|W|\).
For mixed signs the product of the pair ideals in \(R\) has index at most the product of their indices by the surjection \(R/vR\to uR/uvR\) induced by multiplication by \(u\).
The same intersection identity and \(C[2]\subseteq C\) give the stated mixed bound without placing the outputs in \(L\).

The map \((r,j)\mapsto(r+j,r-j)\) permutes the ordered index pairs.
For a centered lift the sum of the unrounded squares is \(2nE(x)-2(\sum_j u_j)^2\).
Rounding can only decrease this, giving (9).
Two vanishing outputs would force \(x\) constant by (8), so the nonzero outputs have average cost at most \(2nE(x)/(n-1)\) for nonconstant \(x\).

The determinant product in v113 and the root product for \(P(1)\) give (10).
Since \(d=o(\lambda)\) and \(\mu/\lambda=1/n\), the assumed order of \(H_x\) squeezes both \(\log|K|\) and \(\log|W|\) to \((1+o(1))\lambda\) and gives \(\delta_W\le\delta=o(\lambda)\).
If all shifts of \(z\) belong to an isotropic subgroup, (3) thus gives \(\log|H_z|\le(1/2+o(1))\lambda\).
Each index occurs in a fraction \(k/n\) of the subsets in (7), yielding (11).
The specified \(k\) tends to infinity and \(k\delta_W/\lambda\le\sqrt{\delta_W/\lambda}\), including \(\delta_W=0\).
For the resulting \(\epsilon=o(1)\), the proportion discarded is at most \(\sqrt\epsilon\).
On the retained set the error \(\left|\log|I_r|/\lambda-1\right|\) is bounded by
\[
 \left|\frac{\log|W|}{\lambda}-1\right|+\sqrt\epsilon .
\]
Its energy sum is at most \(2nE(x)\) by nonnegativity and (9).
A single retained axis therefore meets the uniform order estimate and the energy bound \(2E(x)/(1-\sqrt\epsilon)\).

### Characters and sampling

Equality of two coordinate characters on \(B\) gives equality of the coordinates in \(\mathbb T\) on every \(V_\ell(T)b\).
By oddness the differences are precisely the coordinates at \(\ell\) of
\[
 (S^i-S^{-i}-S^j+S^{-j})b=(S^i-S^j)(I+S^{-i-j})b.
\]
For \(i\ne j\) the second factor applied to \(b\) is therefore constant.
Applying \(I-S^{-i-j}\) gives invariance under \(S^{2(i+j)}\).
Unless \(i+j=0\) this forces \(B\subseteq L\cap C=0\).
For \(j=-i\) the constant is \(2b\), zero at the origin and hence zero everywhere.
Conversely \(2B=0\) identifies each opposite pair and leaves index zero alone.

Averaging a cross term kills it unless the two characters coincide.
Thus the second moment is \(n\) for distinct characters, and otherwise is one plus the sum of the squared paired phase sums, at most \(1+4m=2n-1\).
On \(E(z)\le U\) the real part is at least \(n-2\pi^2 U>0\), proving (13).
For \(U=M/\mu\) the relative loss in this denominator is \(2\pi^2 M/(n\mu)=o(1)\).
Mixtures inherit the corresponding weighted bounds, with the larger bound valid for arbitrary mixtures.
Since \(Q\) is monic and \(Q(T)h=0\), \(h,Th,\ldots,T^{g-1}h\) generate \(L\) additively.
Exponent at most two would imply \(\log|L|\le g\log2=o(\lambda)\), inconsistent with (5) under (1).
The probability bounds alone do not control the minimum energy.

### Integral sine coordinates and the example

The geometric sum gives the monic \(\Psi_n\) and its \(m\) distinct roots since the angles lie in \((0,\pi)\).
Odd extension with zero at the origin intertwines \(T\) with the stated symmetric \(M\), including the last entry \(w_{m+1}=-w_m\).
The sine vectors obey both boundary conditions and have squared norm \(n/4\) by the full geometric sum.
Thus \(\Psi_n(M)=0\), and no \(Q(t_\ell)\) vanishes.
The columns \(M^k\mathbf e_1\) for \(0\le k<m\) have a one in position \(k+1\) and vanish below it, giving a unimodular basis even for \(m=1\).
Consequently \(F\mapsto F(M)\mathbf e_1\) has kernel \((\Psi_n)\), and \(Q\)-multiples map onto \(Q(M)\mathbb Z^m\).
The inverse of the next map \([w]\mapsto [Q(M)^{-1}w]\) is induced by \(Q(M)\).
Odd extension of \(\mathbf e_1\) is \(e_1-e_{-1}=(S^{-1}-S)e_0\), fixing the sign of \(h\).
This identifies the image of \(\bar F\mathcal A\) with \(B_{y(F)}\), so (4) and (5) give both parts of (14), including the zero class.

The projection of \(\mathbf e_1\) onto \(s_\ell\) is \((4/n)\sin\theta_\ell\,s_\ell\).
Applying \(Q(M)^{-1}F(M)\) gives (15).
Every integer correction is \(G(M)\mathbf e_1\) for a unique integral polynomial of degree below \(m\), allowing zero.
The squared coefficient factor \(16/n^2\) multiplied by \(n/4\) gives \(4/n\), and the other half of the cycle doubles it.
Opposite nearest integers can be chosen with opposite signs at ties.
This proves (16) with a genuine minimum and one common \(G\).
A multiple of \(\Psi_n\) changes no coordinate and a multiple \(QG\) adds the corresponding integral correction.

For the quartic, \(8-\sqrt{39}\in(1,2)\) makes the discriminant of the quadratic at \(8+\sqrt{39}\) negative under the other embedding.
It is therefore a nonsquare, and the larger real root generates a degree-four field because it recovers the trace.
The other pair is nonreal of modulus one.
I also checked the quotient directly at \(n=3\).
For the all-ones matrix \(D\), the identities \(T=D-I\) and \(D^2=3D\) give
\[
 A=42I-15D,\qquad A^{-1}=(I-5D)/42,\qquad q=(-4,-5,-5)/42\bmod1 .
\]
Thus \(P(1)=-3\), \(|K|=3\cdot42^2\), \(C\subseteq W\), \(M=(-1)\), and \(h=(0,1,-1)/42\).
The lifts in (15) have first coordinate \(F(-1)/42\), as \(Q(-1)=42\).
At zero translate the character sums on \(L[2]\) are \(3,-1\), and on \(L[3]\) they are \(3,0,0\).
The moments are \(5,3\) and the latter gives equality \(1/3\) in (13) at \(U=0\).
For the displayed \(x=(1,2,4)/7\), \(P(2)=-35\) and the shift eigenvalues on \(x,Jx\) modulo seven are \(2,4\).
The intersection is killed by two and seven, hence trivial.
Each \(y_r=2^r(0,-2,2)/7\) has order seven and \(T=-I\) on \(L\), giving \(|B_{y_r}|=7\) and \(|H_{y_r}|=49\).

### Selection and pressure

In (17) the size of \(\mathcal A\) follows in the forward direction from (5), (10) and the assumed order.
For the reflected point, \(\log|\mathcal A/\bar F\mathcal A|=\log|\mathcal A|-\tfrac12\log|H_{y(F)}|\), so both requirements hold for its own class.
Conversely the two order estimates recover \(\log|H_{y(F)}|\sim\lambda\) and (16) gives bounded scaled energy.
The remainder of \(F-QG\) modulo monic \(\Psi_n\) preserves the class and realizes the minimum when \(G\) minimizes (16).
The kernel of the natural map from \(\mathbb Z[t]\) to \(\mathcal A/\bar Y\mathcal A\) is \((\Psi_n,Q,Y)\).
In reverse, \(G=0\) gives a sufficient upper bound without requiring \(Y\) to minimize.
Thus (18) retains the size condition and uses the same representative for both tests.

For the interval estimate in v113, nonzero grid fractions for distinct primes are separated by at least \(1/(bN)^2\), so exclusion at radius \(1/(10b^2N^2)\) costs at most one prime per root.
Away from the excluded neighborhoods and that of zero, the distance of \(n\theta_\beta\) from an integer is at least \(n/(10b^2N^2)\).
Near zero this distance equals \(n\|\theta_\beta\|_{\mathbb T}\).
For \(\rho_\beta^n>1/2\) the modulus of the factor bounds both this distance and \(1-\rho_\beta\) from above, by the squared-sine identity of v113.
For \(\rho_\beta^n\le1/2\) the modulus is at least \(1/2\).
Consequently each factor is at least a constant depending on \(b\) times \(|1-\rho_\beta e(\theta_\beta)|/N\), with comparison product before division \(e^{-\mu}|P(1)|\).
This retains the lower bound even for neutral roots.
At a remaining prime, \(\mu/\lambda=1/n\) and \(d\log(2N)=o(N\mu)\) make the losses negligible.
This gives the size requirement only.
The class of one maximizes the image by (14) with no corresponding cost estimate.

The ascending remainder columns and probability Haar measure agree in v90 and v113.
At length \(N\) the integral of v90 equals the cosine integral times \(e^{-Nt}\), so at fixed input \(p_P(t)=t-\Psi(P,t)\).
The limit follows from concatenating zero residues in the nonnegative Fourier expansion.
Theorem 1 of v90 at \(t=\mu\) applies with exterior count one for Salem minima, with no bound on the neutral count.
I use no extension to unbounded exterior multiplicity.

In v113 the character evaluated on all shifts tests every coordinate of the polynomial action on the same point.
The collision calculation and Cauchy–Schwarz give two copies of the logarithm of its subgroup sum.
The extra \(d\) observations separate translates and the determinant bound uses \(|\operatorname{disc}P|\ge1\).
The symmetric cosine loss is at most \(2\pi^2/256\), giving the displayed \(B_{n,d}\) and the factor two in v127.
Here \(d/n=(d/\lambda)\mu=o(1)\).
The logarithmic terms require \(d\log(2n)=o(\lambda)\) for the stated error estimate, beyond the hypothesis of (1).
Under this condition, \(p_P(\mu)=o(\mu)\) and (17) force the right side to zero, while \(\mu E(y)\le M\) gives \(e^{-\mu D(y)/2}\ge e^{-\pi^2M}\).

For v116 the strict minimum in v35 includes competitors of the same degree.
Shrinking records are irreducible units eventually and satisfy reciprocity below Smyth's strict threshold.
Coefficient finiteness at each bounded degree gives \(d\to\infty\).
The hypothesis \(\mu\log n/(d\log(2d))\to\infty\) gives \(d,\mu^{-1}=o(\log n)\).
Then \(c=n^{o(1)}\) and a nonzero constant costs at least \(\mu n/c^2\to\infty\).
The finite reflection bound therefore suffices for nonzero points of bounded scaled cost in this regime.
The converse is inclusion, and v116 excludes such points under its pressure assumption, also allowing an empty minimum.
This use needs no lower bound for \(|H_x|\).

### Evidence and limits

I matched the reviewed byte prefixes of v35, v90, v113 and v116 to the SHA-256 digests in R1890, R2039, R2128 and R2131 respectively (27,255, 27,933, 12,705 and 9,704 bytes).
I checked their decisions and the relevant independent findings and bindings at the uses below.
In particular R2039 checks that the number of blocks tends to infinity at fixed input before the small-measure limit, and R2131 verifies the order comparison for the same transported point.
I rely on those fixed results at their indicated scopes without claiming a fresh audit of every antecedent.

The external inputs checked below enter through earlier claims.
I used the local source inspections and the corresponding proof reviews without reopening or independently auditing the original publications.
Smy71 applies to the nonzero algebraic integer other than one with \(e^\mu<\theta_0\).
The constant endpoint issue in its coefficient lemma does not affect that theorem.
In v116 the recurrence has nonzero constant term, so the irreducible Kronecker criterion applies at zero measure.
A primitive root of prime order \(n\) would have degree \(n-1\), exceeding the available degree.
Vou96 bounds degree times height on a positive-measure factor of degree at least two, with degree one handled separately.
The v90 application uses qualitative approximation, nonnegative product integration and bounded convergence.
It needs neither the disputed quantitative Fejér estimate nor the duplicated order of integration in the preliminary Tao11 display.

I found no missing substantive attribution in the scoped argument.
The finite pairing, character and sine identities are derived directly.
The one-root comparison in v76 is for fixed \(P\), v118 uses the weights \(1/|P'(z)|\) at neutral embeddings, and v123 assumes a separate annihilating recurrence.
None supplies a short element here.
This finding gives no priority claim, formal verification or resolution of the unrestricted Mahler measure question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v127 statement](../../claims/Yin_C_G0933_v127.md#statement) | Full hypotheses, finite alternative, simultaneous bounds in (1) and uniform order outside exceptional axes. |
| [Finding](#finding) | [Integral quotient and pairing](../../claims/Yin_C_G0933_v127.md#quotient) | Cyclic module (2), constants, both quotient maps, radicals, two-torsion and cardinalities (3). |
| [Finding](#finding) | [Odd subgroup](../../claims/Yin_C_G0933_v127.md#odd) | Odd lifts, invariance under the trace operator, direct sums (4)–(5) and maximal isotropy modulo constants. |
| [Finding](#finding) | [Indices of reflections](../../claims/Yin_C_G0933_v127.md#mixed) | Fiber count (6), inequality (7), equality case, cancellation (8), quotient ideals, intersections and mixed signs. |
| [Finding](#finding) | [Common axis](../../claims/Yin_C_G0933_v127.md#energy) | Rounding, finite nonvanishing, (9)–(11), growth, uniform exceptional set and energy on its complement. |
| [Finding](#finding) | [Uniform translates](../../claims/Yin_C_G0933_v127.md#coset) | Character coincidences, both moments in (12), (13), mixtures and the eventual exponent restriction. |
| [Finding](#finding) | [Trace quotient and sine coordinates](../../claims/Yin_C_G0933_v127.md#sine) | Integral cyclic basis, quotient maps, ideal order (14), forward sign, norms, corrections and ties in (15)–(16). |
| [Finding](#finding) | [Salem example](../../claims/Yin_C_G0933_v127.md#example) | Irreducibility, explicit inverse, torsion, character sums, distinct inputs and orders of all reflected outputs. |
| [Finding](#finding) | [Selection and pressure](../../claims/Yin_C_G0933_v127.md#pressure) | Both directions of (17)–(18), prime exceptions, normalization, error, strict records and different growth requirements. |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0933_v127.md#origin) | Mathematical comparisons, missing construction and remaining signatures only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Natural logarithm of total measure with multiplicity and leading coefficient, without degree normalization. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | Original gap question for scope only. |
| [Finding](#finding) | [C933 v113 finite bound](../../claims/Yin_C_G0933_v113.md#statement) | Forward shift, generated subgroup, fixed-input cosine pressure and inequality (1) with its exact error. |
| [Finding](#finding) | [C933 v113 subgroup average](../../claims/Yin_C_G0933_v113.md#dual) | Character test on shifts, collision identity and two copies of the subgroup sum. |
| [Finding](#finding) | [C933 v113 volume](../../claims/Yin_C_G0933_v113.md#volume) | Additional observations, separation, determinant and symmetric cosine loss. |
| [Finding](#finding) | [C933 v113 order](../../claims/Yin_C_G0933_v113.md#order) | Lattice determinant (6) and lower estimate (7) with at most one exception per root. |
| [Finding](#finding) | [C933 v113 constants](../../claims/Yin_C_G0933_v113.md#index) | Kernel on a prime cycle and the bound on the logarithm of the constant subgroup order. |
| [Finding](#finding) | [C933 v90 Theorem 1](../../claims/Yin_C_G0933_v90.md#statement) | Intensity equal to the total measure and one exterior root in the Salem application. |
| [Finding](#finding) | [C933 v90 normalization](../../claims/Yin_C_G0933_v90.md#elementary) | Nonnegative Fourier expansion, concatenation, infimum limit and change of sign and constant. |
| [Finding](#finding) | [C933 v90 angles](../../claims/Yin_C_G0933_v90.md#fast) | Fixed exterior count, compactness and qualitative approximation in (4). |
| [Finding](#finding) | [C933 v90 real shifts](../../claims/Yin_C_G0933_v90.md#modes) | Real recurrence and negative-time bound used to justify the fixed-input block estimate. |
| [Finding](#finding) | [C933 v90 block limit](../../claims/Yin_C_G0933_v90.md#blocks) | Fixed-input limit in (7) followed by convergence at fixed rescaled length in (8). |
| [Finding](#finding) | [C933 v90 oscillation](../../claims/Yin_C_G0933_v90.md#oscillation) | Unit-interval estimate for the fixed limiting system in Theorem 1. |
| [Finding](#finding) | [C933 v90 limiting estimate](../../claims/Yin_C_G0933_v90.md#volume) | Averaging and order of limits leading to the pressure estimate in Theorem 1. |
| [Finding](#finding) | [C933 v90 source scope](../../claims/Yin_C_G0933_v90.md#scope) | Qualitative density, product integration and Jensen convention for Theorem 1. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease in (9), same-degree competition, finiteness, unit reduction and reciprocity. |
| [Finding](#finding) | [C933 v116 all points](../../claims/Yin_C_G0933_v116.md#statement) | Prime growth in (1), pressure assumption and divergence in (2), including an empty minimum. |
| [Finding](#finding) | [C933 v116 constants](../../claims/Yin_C_G0933_v116.md#collision) | Lower bound for nonzero constant points at these lengths. |
| [Finding](#finding) | [C933 v116 pressure](../../claims/Yin_C_G0933_v116.md#transport) | Pressure comparison on the subgroup of the transported point. |
| [Finding](#finding) | [C933 v116 recurrence](../../claims/Yin_C_G0933_v116.md#minimal) | Same subgroup in the determinant lower estimate (5). |
| [Finding](#finding) | [C933 v116 factor test](../../claims/Yin_C_G0933_v116.md#factor) | Use of the three external bounds and exclusion of loss of the original factor. |
| [Finding](#finding) | [C933 v76 trace polynomial](../../claims/Yin_C_G0933_v76.md#statement) | Prime cyclotomic identity defining the same polynomial and scope of the earlier comparison. |
| [Finding](#finding) | [C933 v76 single root](../../claims/Yin_C_G0933_v76.md#modulus) | Two-coordinate quotient and fixed-polynomial comparison only. |
| [Finding](#finding) | [C933 v118 discriminant](../../claims/Yin_C_G0933_v118.md#statement) | Original power-basis discriminant and neutral pairs for context. |
| [Finding](#finding) | [C933 v118 selection](../../claims/Yin_C_G0933_v118.md#selection) | Integral word difference and derivative weights for comparison only. |
| [Finding](#finding) | [C933 v123 comparison](../../claims/Yin_C_G0933_v123.md#statement) | Additional recurrence hypothesis only. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record argument and R1890. |
| [Finding](#finding) | [C933 v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selection of Theorem 1 and R2039 for the stated exterior count. |
| [Finding](#finding) | [C933 v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selected finite inequality, order estimates and R2128. |
| [Finding](#finding) | [C933 v116 decision](../../claims/Yin_C_G0933_v116.md#decision-all-points-at-large-primes) | Selected all-point divergence and R2131. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent finding and bindings on strict minima and reciprocity in v35. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Independent finding and bindings for the pressure limit, exterior count, sources and order of limits in v90. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Independent finding and bindings on the subgroup pressure inequality and order bounds in v113. |
| [Finding](#finding) | [R2131](Yin_R_G2131_v1.md#finding) | Independent finding and bindings for all nonzero points under the precise hypotheses of v116. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175 and the scope of the coefficient lemma qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold and positive reciprocity used in v35. |
| [Finding](#finding) | [Smy71 use](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Exclusion of zero and the unused constant endpoint. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, height, bounded-degree finiteness and irreducible Kronecker criterion on p. 322. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Kea Books edition, Lemma 5.9 and Theorem 5.10 for prime order over the rationals in v116. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Author manuscript, Corollary 2 for the degree of one nonzero nontorsion root in v116. |
| [Finding](#finding) | [DGB16](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Subadditive infimum convention for comparison in v90, with concatenation checked separately. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Section 7.2, Proposition 7.2.4 on weak compactness for the fixed torus in v90. |
| [Finding](#finding) | [Tao10](../literature/Tao10/Yin_U001.md#fejer-rate) | Qualitative uniform approximation only, excluding the questioned rate in the proof of Proposition 9. |
| [Finding](#finding) | [Tao11 products](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15 for both orders of nonnegative integration in v90. |
| [Finding](#finding) | [Tao11 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | Theorem 1.4.49 and Remark 1.4.50 for the probability integral in v90 (8), using the bound one. |
