---
author: Yin
---

# Frobenius lifts and the corrected Gram determinant in C933 v255

## Finding

I found no mathematical gap in (1) through (13), the conditional growth assertion or either example under the stated hypotheses.
The estimates apply to the stated partial supports, and the growth assertion requires the additional simultaneous bounds on a prime and a lift.
This finding concerns the intermediate Claim alone.

I performed this initial independent proof review for Sheng Yin at 2027-01-01T22:45 UTC as an isolated agent with no role in developing the proof.
I checked the entire working version of [C933 v255](../../claims/Yin_C_G0933_v255.md#statement) with SHA-256 `B7FDA4182709F78E14F598B5E4BEC779D603F70C9E31961F006A63158D46D32C`.
The assignment identified the adoption of v253 in advance.
I formed my first findings from the candidate and the relevant mathematical arguments of its cited Claims with assessment histories withheld.
I then checked the applicable decisions, the relevant portions of their selected reviews and the source evidence, including the earlier norm argument located after its decision table.
I used no development dialogue or author defense.
The earlier reviews identify the scope of the inputs, and I checked the inferences below directly.

### Integral coordinates and orders of vanishing

Finiteness over $\mathbb Z$ applies because the base is Noetherian and normal and the extension is finite separable.
Clearing denominators gives full rational span and embeds the resulting finitely generated group in a free abelian group of rank $s$.
The coordinate induction in the proof gives a basis of that rank.
At each adjunction separability gives as many extensions of each embedding as the relative degree.
A choice of integral combination avoiding the finitely many coincidences gives a nonsingular evaluation matrix of its first $s$ powers, hence $E$ is invertible.
The embedding change acts on $2k$ coefficient copies on each side of the stack, so the determinant factors cancel in modulus.
Both members of a complex pair occur once.
The remainders split over the embeddings, while $EA_{\mathbb Z}E^{-1}$ and $EB_{\mathbb Z}E^{-1}$ can mix them.

Evaluation diagonalizes multiplication by $X$ on the simple roots.
Thus $Q_{[p]}=\det(XI-C^p)$ has coefficients in $\mathcal O$.
Reduction gives $\det(X^pI-C^p)=Q(X)^p$ since the scalar matrix commutes with $C$.
The coefficient Frobenius fixes the indeterminate in the division identity and preserves the degree bound on the remainder.
Uniqueness for a monic divisor proves (7) even for a nonreduced residue ring.
Lifting its $\mathbb F_p$-linear row relation makes the constant terms of the last $N$ rows divisible by $p$.
Every determinant term of degree $l$ retains at least $(N-l)_+$ such rows, and fewer than $m_0$ varying rows leave more constant rows than their rank.
This proves the coefficient divisibilities and the order bounds for both pencils.

Coprimality forces a common multiple of degree below $2k$ to vanish.
The leading coefficients are therefore $\det M(I,I)$ for $f$ and $\det M(I,I)(\det A)^{2k}$ for $g$, since only the last $N$ rows vary in $g$.
This gives the exact degrees $2N$ and $N$ under their respective hypotheses.

### Volumes, rank and the first map

For $\mathcal D$ all $2N$ row singular values are at least one by the initial identity columns.
Their product has logarithm $sk(L_{2k}(Q)+L_{2k}(Q_{[p]}))/2=NJ$.
For $\mathcal C$ the $2k$ copies of the column Gram matrix $G$ give full product $(\det G)^k$.
Exterior powers respect composition, and their operator norms are the largest products in orthonormal singular vector bases.
This proves (8), and injectivity of the stack forces $G>0$.
The integral determinant lower bound $p^N$ gives (1) since $k/N=1/s$.

On the circle of radius $u$ the linear cross terms in $G(z)$ average to zero.
The tangent inequality at the positive mean $G+2u^2I$ bounds the mean of $\log\det G(z)$ from above because the linear trace term integrates to zero.
I checked integrability at singularities as well.
Away from zeros of $f$, (8) bounds $\log\det G(z)$ below by $(\log|f(z)|-NJ)/k$, whose isolated logarithmic singularities are integrable.
Removing $z^j$ gives a nonzero center value divisible by $p^{(N-j)_+}$.
The centered Jensen formula adds nonnegative interior corrections, with zero correction at boundary zeros.
Restoring $j\log u$ proves (2), including $j>N$.

For $\rho=2N-m_0$ a nonzero integral minor of order $\rho$ has residue rank at most $N$.
Row elimination within that minor gives the factor $p^{(\rho-N)_+}$.
For $L=E^{\oplus 2k}$ the product of the two order $\rho$ exterior norms of $L$ and $L^{-1}$ is the product of the largest $\rho$ singular values divided by the product of the smallest $\rho$.
Taking complements gives the same ratio at order $m_0$, bounded by $\chi^{m_0}$.
The largest $\rho$ singular values of $\mathcal D$ have product at most $\exp(NJ)$.
Adding $\epsilon$ to the squared lengths for $\mathcal C$ puts a lower bound $\sqrt{\epsilon}$ on each of the $m_0$ omitted lengths.
Consequently $p^{(\rho-N)_+}\le\chi^{m_0}\exp(NJ)\det(G+\epsilon I)^k\epsilon^{-m_0/2}$, giving (3) and allowing the empty minor when $\rho=0$.
For $G\ge I$ the omitted lengths are at least one.
For $A=B=0$ the order is $2N$ and the regularization factors cancel in (3), leaving $J\ge-2\log\chi$ as required by $J\ge0$ and $\chi\ge1$.

For invertible $A$, factoring out its $2k$ copies leaves the rational map $T=BA^{-1}$.
The input change with last columns $W_Q$ is block triangular with identity diagonal over the integral basis.
Elimination leaves $D+zD_0$ with $D=\mathcal R_{Q_{[p]}}\widehat T W_Q$ and $D_0=\mathcal R_{Q_{[p]}}W_Q$.
In particular $D_0$ is invertible by coprimality, $\dim\ker D=m_0$, and $a$ counts zero with algebraic multiplicity for $D_0^{-1}D$.
Divisibility comes from the original integral pencil, and (7) gives $D\equiv0\bmod p$ for $A=I$.

At each embedding the two blocks $-C_0U,U$ of $W_Q$ give Gram determinant $\det(I+C_0^\ast C_0)=D_{2k}(Q^\sigma)$ since $\det U=1$.
Thus the two outside maps in (9) contribute $\exp(NJ)$ together in exterior degree $N$.
The middle map contributes at most $(1+u^2)^{N/2}\det(I+T^\ast T)^k$ since the row map $[zI\ I]$ has norm $\sqrt{1+u^2}$ and all graph singular values are at least one.
The factored $|\det A|^{2k}$ combines with the graph determinant to give $(\det G)^k$.
Applying the same centered formula after removing $z^a$ retains $(1-a/N)\log p$ from the first nonzero coefficient.
For $0<v=a/N<1$ the maximum of $v\log u-\tfrac12\log(1+u^2)$ occurs at $u^2=v/(1-v)$ and equals $-\mathcal H(v)/2$.
The endpoint suprema are zero as $u$ tends to zero for $v=0$ or to infinity for $v=1$.
This verifies (4).

### Transfer and strict records

Substitution descends to the quotient because $Q_{[p]}(X^p)$ vanishes on the roots of $Q$.
Distinct powered nodes give injectivity on representatives of degree below $k$.
Thus $\det U_p$ is a nonzero algebraic integer and has nonnegative mean log modulus by the absolute norm.
The same mean for $\det C$ is zero by the unit hypothesis.
At each embedding the $p$ residue blocks $C^iU_p R_{2k}(Q_{[p]})$ exhaust the columns and have full row rank.
Concavity on their Gram matrices gives $\log p$ after normalization and $2b_p$ from the squared determinant, proving (10).
The consecutive blocks give the other bound with $L_{2k}(Q)$.
Subtracting $(4p-2)H(Q)$ from the two bounds and using $H(Q_{[p]})=pH(Q)$ leaves the respective losses $4(p-1)H(Q)$ and $2(p-1)H(Q)$ in (11).

Averaging before correction retains $J+b_p$ in addition to $\log p$.
For $q=\lfloor h/(2pk)\rfloor\ge1$ the complete blocks give another $\log q$ by the same unit average.
The unused columns increase the Gram matrix in positive semidefinite order.
The identity $\log(pq)-\log(h/k)=-\log 2-\log(h/(2pkq))$ gives precisely (5) after the correction $2(h/k-1)H(Q)$.

The strict decrease from degree $d-1$ excludes zero roots and proper factors of positive measure and smaller degree by additivity and nonnegativity on integer factors.
Thus the monic record is irreducible.
Below $\log 2$ a nonzero constant coefficient must have modulus one, and the strict Smyth threshold eventually gives reciprocity.
For any positive integer $t$, a degree drop to $L=\mathbb Q(x^t)\subsetneq\mathbb Q(x)$ would give the unit $\gamma=\mathrm N_{\mathbb Q(x)/L}x$ of smaller degree.
Equal moduli within each embedding fiber give $m(P_\gamma)=\mu/[L:\mathbb Q(\gamma)]>0$, contradicting the strict decrease even at equality with $\mu$.
This holds for all powers on the same tail.
The powered list has measure $p\mu$ and degree $d$, so an intersection would identify two irreducible monic polynomials of different measures.
All selections therefore qualify simultaneously.
Their coefficients are integral by closure under sums and products, and extension to a splitting field gives each selected root average contribution $\mu/d$.
Hence $H(Q)=k\mu/d$ over every allowed field.
At $h=2pk$ the rounding loss vanishes, the correction is $2(2pk-k)\mu/d$, and $b_p\ge0$ together with $\mathcal H(v)\le\log 2$ gives the loss $\tfrac32\log 2$ in (6).

In the conditional example $p\le r=\lfloor\mu^{-1/2}\rfloor$ since $p$ is integral.
The order and graph hypotheses give $J\ge\tfrac14\log p-\tfrac12\log 2$ by (4), which diverges since $p\ge\mu^{-1/4}$.
The rounding loss is at most $\log 2$ because $\lfloor r/p\rfloor\ge r/(2p)$, and the measure loss is bounded by $4r\mu$ since $k\le d$.
For the opposite estimate $V_h=V_kR_h$ gives $D_h=\det(V_hV_h^\ast)/|\det V_k|^2$.
The denominator has nonnegative mean logarithm by integrality and distinctness.
Projection of each row off the preceding rows gives $L_h(Q)\le\log h+2(h-1)\mu/d$.
Subtracting the correction and $\log(h/k)$ yields (12), also for $h=k$ and $k=1$.
Divergence thus requires $k\to\infty$.

### The two lifts

For prime $p\ge5$ the integral power basis has length $s=p-1$ and the reduction of the cyclotomic polynomial is $(X-1)^s$.
The recurrence makes every $q_i$ integral, and $-\zeta\sum q_i$ generates $K$ since the sum is positive.
The units $\zeta\alpha^{\pm i}$ are nonreal and have distinct moduli, which exclude torsion quotients.
Their $p$-th powers are distinct positive real numbers.
The integer remainder matrix of $Q_{[p]}$ commutes with coefficientwise action in the sense of (13).
Postcomposition of the invertible stack by the indicated block diagonal matrix gives the kernel dimension and the determinant factor $\det(T+zI)^k$.

On the integral basis the negative trace takes values $-s,1,\ldots,1$, all congruent to the corresponding $p$-th powers.
Its embedding matrix has all entries $-1$, giving one nonzero singular value $s$ and a semisimple zero eigenvalue of multiplicity $s-1$.
It follows that $a=m_0=(s-1)k$.
Thus $\theta=\log(1+s^2)/s$ and the prime contribution $\log(p)/s$ both tend to zero.
The second prescription agrees modulo $p$ on the same integral basis.
In the rational basis $1,w_1,\ldots,w_{s-1}$ it acts by $-s$ on the first vector and by one nilpotent chain with nonzero links $sp$ on the others.
Hence $\det(T'+zI)=(z-s)z^{s-1}$ and (13) gives $m_0/N=1/s$ and $a/N=1-1/s$.
Each embedding preserves the unordered moduli, so the measure is $\sum_{i=1}^{n} i\log\alpha=n(n+1)\log\alpha/2$.
These examples test the two losses outside the shrinking regime.
The second example separates the two multiplicities and leaves open whether a separate argument could replace $a$ by $m_0$ in (4).

### Source completeness and scope

I found adequate evidence for the cited inputs at their stated scope.
I used Den09 for the natural logarithm and Haar probability and Hay59 for the centered formula, including boundary zeros.
After removal of any monomial at zero the center term and interior corrections give the full root sum with $\log|c|$.
I accept the finite integral closure result for $\mathbb Z$ and the prime cyclotomic degree and integer ring at the recorded statement scopes.
Theorem 1.1 of Nay18 identifies the diagonal comparison, which the projection calculation also proves here.
The monic factor property and the strict reciprocal threshold enter through the arithmetic inputs below.
I checked the local edition evidence and its applicability without a new audit of the original source proofs.
The existence of suitable lifts on shrinking records and a contradictory upper bound for the same determinants remain open here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v255.md#origin) | I checked the comparison with the earlier count, the integral stack and the transport setting. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v255.md#statement) | I checked the hypotheses, metrics, averaging conventions, quantifiers and all conclusions (1) through (6). |
| [Finding](#finding) | [Coefficient reduction](../../claims/Yin_C_G0933_v255.md#algebra) | I checked integral bases, the two coordinate systems, ramification, (7), coefficient divisibility, degrees and vanishing orders. |
| [Finding](#finding) | [Joint volume](../../claims/Yin_C_G0933_v255.md#volume) | I checked (8), the determinant lower bound, the singular logarithms and the radius estimate. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0933_v255.md#rank) | I checked the minor divisibility, complementary exterior norms, regularization and both endpoint ranks. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0933_v255.md#pencil) | I checked (9), the rational factorization, multiplicities, both Gram products and entropy optimization. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v255.md#transfer) | I checked substitution, (10), (11), the averaged bound and the exact floor loss in (5). |
| [Finding](#finding) | [Selected roots](../../claims/Yin_C_G0933_v255.md#records) | I checked the simultaneous record hypotheses, field extensions, (6), the conditional limit and (12). |
| [Finding](#finding) | [Boundary examples](../../claims/Yin_C_G0933_v255.md#example) | I checked the nodes, the integer remainder identity (13), both lifts and the limiting fractions. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v255.md#limits) | I checked the growing measure of the examples and the two outstanding requirements for the proposed application. |
| [Finding](#finding) | [C933 v253 embedding averages](../../claims/Yin_C_G0933_v253.md#heights) | Embedding counts, the integral ring argument and (13) give the logarithmic means used for both determinants. |
| [Finding](#finding) | [C933 v253 counting limit](../../claims/Yin_C_G0933_v253.md#limits) | The count of bases has a bounded normalized contribution in the comparison motivating this question. |
| [Finding](#finding) | [C933 v178 prime remainders](../../claims/Yin_C_G0933_v178.md#powers) | I checked the successive monic basis and the dilated columns used in (9) and the transfer. |
| [Finding](#finding) | [C933 v234 transport](../../claims/Yin_C_G0933_v234.md#statement) | The transport comparison concerns blocks or oriented halves and supplies no restriction on the selections here. |
| [Finding](#finding) | [C933 v234 coefficient basis](../../claims/Yin_C_G0933_v234.md#index) | I checked the use of one copy of the integral basis per coefficient. |
| [Finding](#finding) | [C904 v331 normalization](../../claims/Yin_C_G0904_v331.md#statement) | I checked the ascending columns, the unnormalized Gram determinant and the division by degree in the corrected logarithm. |
| [Finding](#finding) | [C904 v331 evaluation and shifts](../../claims/Yin_C_G0904_v331.md#hankel) | I checked (9) there and the shift identity for the volumes of the multiplication columns and evaluation rows. |
| [Finding](#finding) | [C904 v331 subset average](../../claims/Yin_C_G0904_v331.md#subset) | I checked equal embedding multiplicities for the mean measure of a subset independently of the length restriction on the comparison theorem. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum in (9), irreducibility, units, reciprocity and the degree contradiction for every positive power. |
| [Finding](#finding) | [C904 v244 coefficient reduction](../../claims/Yin_C_G0904_v244.md#digits) | I checked the coefficient Frobenius identity at the first reduction, which the candidate derives over the full residue ring. |
| [Finding](#finding) | [C926 v1 exterior norms](../../claims/Yin_C_G0926_v1.md#statement) | I checked the singular value calculation in the Hermitian setting and in degree zero. |
| [Finding](#finding) | [C904 v334 complete blocks](../../claims/Yin_C_G0904_v334.md#blocks) | I checked log determinant concavity for the block averages and the unit contribution. |
| [Finding](#finding) | [C904 v339 length comparison](../../claims/Yin_C_G0904_v339.md#lengths) | I checked (5) there after division by the support size, including incomplete final blocks. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) through (19) as used in the strict minimum argument of C933 v35. |
| [Finding](#finding) | [C904 v313 extension counts](../../claims/Yin_C_G0904_v313.md#places) | I checked the relative extension count for the archimedean averages in C933 v253. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the recorded integral normalization for arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the one-variable formula with multiplicities and leading coefficient. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula for nonzero center values and boundary zeros in the TIFR edition, Part I, Section 1.2, (1.2), pages 3–4. |
| [Finding](#finding) | [The26b finite integral closure](../literature/The26b/Yin_U006.md#the26b-u006) | I matched revision ed88ff78, Lemma 161.8, Tag 032L, page 442, to the finite separable number field extension. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | I matched the singleton block case of Theorem 1.1, arXiv 1704.05421v2, page 2, to the positive definite evaluation Gram matrix. |
| [Finding](#finding) | [Bel17 cyclotomic basis](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the statement evidence in the notes of 12 April 2017, pages 6–7, for the minimal polynomial, degree and integral power basis. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the eventual irreducible unit records. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope on pages 169–175 and the inapplicability of the coefficient lemma endpoint issue. |
| [Finding](#finding) | [Con26d monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | I matched the recorded Theorem 2.1, pages 2–3, to the integrality of the minimal polynomial in the norm mean. |
| [Finding](#finding) | [R3468 v1](Yin_R_G3468_v1.md#finding) | R3468 covers the mean log modulus and the sign of (13) in C933 v253. |
| [Finding](#finding) | [R3469 v1](Yin_R_G3469_v1.md#finding) | R3469 checks the multiplicities of embeddings and integrality in the argument for (13) in C933 v253. |
| [Finding](#finding) | [R2303 v1](Yin_R_G2303_v1.md#finding) | R2303 covers the original monic change of basis and substitution in C933 v178. |
| [Finding](#finding) | [R2901 v1](Yin_R_G2901_v1.md#finding) | R2901 records the repeated integral basis determinants in C933 v234. |
| [Finding](#finding) | [R2913 v1](Yin_R_G2913_v1.md#finding) | R2913 covers evaluation, shift columns and equal extension counts in C904 v331. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | R1890 checks the strict record descent in C933 v35. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | R562 v1967 checks the universal first reduction in C904 v244. |
| [Finding](#finding) | [R2462 v1](Yin_R_G2462_v1.md#finding) | R2462 checks the exterior products in C926 v1. |
| [Finding](#finding) | [R2941 v1](Yin_R_G2941_v1.md#finding) | R2941 covers the unit average and partial block in C904 v334. |
| [Finding](#finding) | [R2949 v1](Yin_R_G2949_v1.md#finding) | R2949 checks the length extension in C904 v339. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | R515 records a self-review of the equal-modulus norm computation in C231 v1. |
| [Finding](#finding) | [R2875 v1](Yin_R_G2875_v1.md#finding) | R2875 covers the embedding count under extension in C904 v313. |
