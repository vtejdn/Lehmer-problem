---
author: Yin
---

# Independent review of long periods and Fourier norms of trace lifts

## Finding

At 2026-12-30T11:59 UTC I found the full argument of [C992 v11](../../claims/Yin_C_G0992_v11.md#statement) valid with (2) understood as a one-sided upper bound.
I reviewed the working file of 30 December 2026 with SHA-256 `ED1FCC0F87C761C5B20C0A3F969B2E1E53508AFD2A50A59BC16B0CB38DB37898`.
The precise conclusion I verified is
$$
3\log T-r\log p-l\log 3\ \le\ 192\pi D e^V.
$$
The sign matters in the notation $\ll$ in (2).
An absolute-value interpretation fails for $\Lambda=\{1\}$, $a_1=1$, $T=m=1$, $l=0$, $K=\mathbb Q$ and $f(0)=1/p$.
The left side is $-\log p$ while $D e^V=1+1/p$ stays bounded as the prime grows.
The displayed one-sided inequality suffices for every use in the candidate.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context with no part in proof development or repair.
I received the fixed target, review questions, objective and startup facts.
I formed my first findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories and earlier proof findings withheld.
I then compared the selected input decisions, applicable review passages and source evidence.
I received no development dialogue or author defense.
This review covers the intermediate proof and its applications in this file and gives no Task verdict.

### Least period and fourth moment

Frobenius permutes the terms of $s_j$ and fixes the sum, also for negative $j$.
For a period $b$, the equations $s_{j+b}-s_j=0$ for $0\le j<r$ give an invertible Vandermonde system with unknowns $a_z(z^b-1)$, so each order divides $b$.
Conversely their least common multiple is a period.
The same divisibility test gives injectivity of $j\mapsto u_j$ modulo $T$.
One coordinate on each orbit of length $h$ ranges over the roots of $X^{p^h}-X$, contributing $h$ dimensions to $\mathcal V$.
The pairing takes values in $\mathbb F_p$ by Frobenius invariance, and orthogonality to $u_0,\ldots,u_{r-1}$ forces every coordinate to vanish by the same determinant.
This works even when $p$ divides an orbit length.

For a prescribed zero set $I$, each equation $z_i^{b-a}=-1$ gives at most one class modulo $t_i$.
A compatible list gives one class modulo $M_I$, hence at most $T^2/M_I$ ordered pairs.
For each remaining index write $x=z_i^a$, $y=z_i^b$.
The inverse sum is $(x+y)/(xy)\ne0$, so the two sums recover the product and the unordered pair with multiplicities.
This also holds for $z_i=z_i^{-1}$ and for a double root of the quadratic.
In characteristic two equal entries belong to the zero case.
Each assignment for $c$ gives at most one class modulo $M_{I^c}$, even for overlapping orders or repeated inverse pairs, and the full vector fixes $e$ uniquely.
Since $\operatorname{lcm}(M_I,M_{I^c})=T$, summing the bounds gives $T^2\sum_I2^{l-|I|}=3^lT^2$.
Empty index sets give the same count for $T=1$.

In the fourth moment the sum over $\mathcal V$ contributes $p^r$ exactly on (5) and zero elsewhere.
The character factors have modulus one and the four averages give $T^{-4}$.
For $v=(a\,a_z)_z$ with $a\ne0$, translation gives $Z(vu_k)=\chi(k)Z(v)$.
Nonzero coordinates make the $T$ vectors distinct even if phases coincide, so $T|Z(v)|^4\le 3^lp^r/T^2$.
Parseval gives $1\le\|\widehat{e_p(a s)}\|_\infty\|e_p(a s)\|_A$.
Averaging over the kernel of reduction modulo $T$ kills all characters except those pulled back from the quotient, each with its original coefficient.
This proves both estimates in (3) for every multiple $m$, including $p\mid m$.

### Lattice and integer functional

Conjugating a function permutes the coefficient moduli by inversion of characters.
Thus the scalings agree within each conjugate pair.
Each real embedding contributes one real coordinate and each complex pair contributes two, with inner product $2\Re(y_\sigma\overline{z_\sigma})$ on the pair.
The resulting real dimension is $D$ and the squared norm counts both embeddings.
The product of the scaled absolute coordinates of a nonzero algebraic integer is $|N_{K/\mathbb Q}x|e^{-DV}\ge e^{-DV}$, giving (8) by the arithmetic-geometric mean inequality on the squares.
The embeddings of the powers of an integral primitive element give a Vandermonde matrix with nonzero row scalings.
Its columns form a real basis, and separation by $\delta_0$ leaves finitely many representatives in a bounded basis cell.

The image of $1/p$ modulo $\mathcal B$ has order $p$ since $\mathcal O_K\cap\mathbb Q=\mathbb Z$.
If all classes in its cyclic subgroup had representatives of norm below $\delta_0/3$, differences of two choices and every defect of additivity would be lattice vectors of norm below $\delta_0$.
This would embed the subgroup additively in a torsion-free real space.
Hence a multiple $v=h\,i(1)/p$ has the required distance and $p\nmid h$.

In C345 v917 (3) the dimension is $D$, the Gaussian parameter is $t^2$ and the shift is $v$ after replacing each lattice point by its negative.
Unfolding the periodization divides by the covolume, and the product Gaussian transform gives $t^{-D}e^{-\pi\|u\|^2/t^2}$ in orthonormal coordinates.
Gaussian decay justifies the integrals and absolutely convergent sums.
For $t=12e^V$ the distance costs a factor $e^{-\pi t^2\delta_0^2/18}=e^{-8\pi D}$ after splitting the exponent.
Positivity of the dual coefficients gives the centered maximum, and halving the squared scale doubles the dual exponent while multiplying the prefactor by $2^{D/2}$.
Thus $\Phi_t(v)/\Phi_t(0)<1/4$.
For the normalized dual weights the mean of $1-\Re e(\langle u,v\rangle)$ exceeds $3/4$.
It vanishes on $p\mid\langle u,i(1)\rangle$ and is at most two, giving mass above $3/8$ on the complementary set.
The tail beyond $2t\sqrt D$ has mass at most $e^{-2\pi D}2^{D/2}<1/4$ by splitting the dual exponent and using $\Phi_{\sqrt2t}(0)\le\Phi_t(0)$.
Both numerical upper bounds $2^{D/2}e^{-8\pi D}$ and $2^{D/2}e^{-2\pi D}$ are below $1/4$ at $D=1$ and decrease with $D$.
A short vector with the required nondivisibility therefore exists even for $p=2$ or $p\mid D$.
Duality gives integrality of $L$, and $c_\sigma=\overline{u_\sigma}/A_\sigma$ gives a real-valued rational-linear functional with $\sum_\sigma|c_\sigma|A_\sigma\le\sqrt D\|u\|\le24De^V$.

### Comparison, progressions and lifts

The triangle inequality gives $\|L(f)\|_A\le24De^V$ and rational linearity turns (1) into the phase identity with $a=L(1)\bmod p$.
Convolution bounds the exponential series absolutely in the algebra norm by $\exp(2\pi\|L(f)\|_A)$.
Taking four times the logarithm in the comparison with (3) gives the bound above.
One order for each maximal prime power suffices under inversion invariance.
The factorial bound gives $\omega(T)=o(\log T)$, so the positive coefficient $3-1/(1/3+\delta)$ absorbs the loss $l\log3$ for large $T$.
Taking logarithms yields (4) with the stated dependence on $D$.

Set $n=m/\gcd(h,m)$.
Since $m\mid hn$, each $w=z^h$ satisfies $w^n=1$.
Frobenius permutes the fibers by $w\mapsto w^p$ and carries their coefficient sums to their $p$-th powers.
After cancellation the surviving orders therefore give the new least period dividing $n$ by Vandermonde.
Restricted characters acquire unit phases and their coefficients add within fibers, so every embedding norm can only decrease.
For $u=0$ inversion bijects opposite fibers with equal coefficient sums under the stated symmetry, including self-inverse fibers.
For a general offset the inverse-order hypothesis must be checked again.
Complete cancellation lies outside the nonempty hypothesis.

In C992 v10 the roots are algebraic units, so their Galois invariant power sums are rational integers at all integer indices.
Reduction counts multiplicities modulo $p$.
Reciprocity preserves these multiplicities under inversion.
For nonempty visibility the lift congruence gives (1) over the field generated by the $E_j$, since integrality descends to that field.
On the full grid the coefficient at $\xi$ is $E^\sigma(\xi^{-1})/(pm)$, and each embedding extends equally often to the larger field with the extensions permuting the grid.
This proves the identification with $V_E$ in v10 (10) at its stated scope.
With partial support the Fourier sum still uses the full grid values of $E$ with zeros included, and the reduced numerator values need their own derivative factors.
Each of the four kernel sums $F$ in v10 has nonnegative coefficients and nonnegative real part in the disk and on the regular boundary.
Thus $|1+F|\ge\max(1,|F|)$ there, and centered Jensen applied to the numerator and denominator of $1+F$ gives $H_E\le\log 4+4V_E$ after the product bound.
Boundary zeros and poles have integrable logarithms.
The lower bound for $D e^V$ therefore gives no lower bound for $H_E$ and forces no growth of $V$ for unrestricted $D$.

### Example and sources

For $g\ge1$, $p^g+1$ divides $p^{2g}-1$ and exceeds $p^k-1$ for every proper divisor $k$ of $2g$.
An element of that order has orbit length $2g$, and the $g$-th Frobenius power pairs the roots by inversion without fixed points.
The orbit polynomial is irreducible over $\mathbb F_p$, reciprocal and of constant term one.
Changing the middle coefficient by a multiple of $p$ preserves reduction and reciprocity, and monicity ensures irreducibility over the rationals by reduction.
Each product in the middle coefficient has modulus at most $e^{m(P)}$ by the root formula for the monic lift.
The strict coefficient threshold thus gives $m(P)>\log2$.
Here $r=d$, $l=1$ and $T>p^{d/2}$ permits $\delta=1/6$, yielding the claimed growth even with varying $p$ and $g$.
This example supplies no long-period assertion for shrinking records.

I verified the cited source uses at their stated scopes.
Sanders, arXiv v5, §1, printed p. 1 uses the conjugate character, probability measure on the group and counting measure on the dual, as confirmed in the rendered formula.
Milne, Kea Books 2022, printed pp. 65–66 invokes cyclicity in the proof of Proposition 4.19 and gives the finite fields and Frobenius action in Proposition 4.20.
Theorem 5.1 on printed p. 78 applies by separability over $\mathbb Q$, and scaling a generator by a common denominator makes it integral without changing its field.
I checked these passages for applicability and used the local Den09 and Hay59 inspections for the conventions in v10.
I did not re-audit the original source proofs.
The mathematical bodies preceding the two input decision histories match the hashes in R2871 and R1583 with a single trailing newline.
I checked the cited interfaces directly and used the prior findings only to compare their recorded scope.

### Recheck of the explicit bound in (2)

At 2026-12-30T12:02 UTC I independently rechecked the revised [C992 v11 statement](../../claims/Yin_C_G0992_v11.md#statement) at SHA-256 `18DEBD792CB56E803688B2D512B181015CB25494B71A65EB892BB79F15ACA118`.
I took no part in the revision.
Restoring the original notation in (2) in memory reproduced the original file hash above, confirming that this was the only change.
The [comparison](../../claims/Yin_C_G0992_v11.md#comparison) gives $3\log T-r\log p-l\log 3\le 8\pi\|g\|_A\le192\pi D e^V$ by taking four times the logarithm and using $\|g\|_A\le24D e^V$.
The revised inequality states exactly the one-sided estimate verified in the original finding.
The counterexample above concerns only the absolute-value interpretation of the earlier notation.
The full independent finding and its bindings remain applicable at the revised hash with the same source and application limits.
This recheck gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0992_v11.md#origin) | I checked the intended test and its independence from prescribed grid residues. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v11.md#statement) | I checked the hypotheses, (1)–(4), the sign qualification in (2) and the lift interpretation. |
| [Finding](#finding) | [Orbit count](../../claims/Yin_C_G0992_v11.md#energy) | I checked (5)–(6), coincident pairs, the fourth moment, phase multiplicity and pullback. |
| [Finding](#finding) | [Functional](../../claims/Yin_C_G0992_v11.md#functional) | I checked (7)–(8), the real metric, torsion, both Gaussian estimates and nondivisibility for all degrees. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0992_v11.md#comparison) | I checked the exponential estimate, asymptotics, restriction, cancellation and inverse pairing. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0992_v11.md#example) | I checked existence, orbit length, irreducibility, the coefficient bound and the stated limitations. |
| [Finding](#finding) | [C992 v10 definitions](../../claims/Yin_C_G0992_v10.md#statement) | I checked the lift, Fourier weights, coefficient field and full-grid definition of the quantity in (10). |
| [Finding](#finding) | [C992 v10 periods](../../claims/Yin_C_G0992_v10.md#period) | I checked reduction with multiplicities and the least period including the empty visibility boundary. |
| [Finding](#finding) | [C992 v10 integral](../../claims/Yin_C_G0992_v10.md#circle) | I checked the full-grid upper estimate (10) and the direction of its implication. |
| [Finding](#finding) | [C345 v917](../../claims/Yin_C_G0345_v917.md#gaussian) | I checked (3) with the squared scale, dual lattice, covolume and translate used here. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the finite Fourier normalization against arXiv v5, §1, p. 1. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the finite-field dimensions, Frobenius action and use of cyclicity on pp. 65–66. |
| [Finding](#finding) | [Mil22 generator](../literature/Mil22/readme.md#simple-extension) | I checked the hypothesis of Theorem 5.1 on p. 78 for the lattice basis. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithmic measure used for the coefficient estimate. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula and boundary singularities in the v10 comparison. |
| [Finding](#finding) | [R2871](Yin_R_G2871_v1.md#finding) | I compared the prior scope for trace periods and the full-grid upper bound. |
| [Finding](#finding) | [R1583](Yin_R_G1583_v1.md#finding) | I compared the prior scope for the lattice transform and centered maximum. |
