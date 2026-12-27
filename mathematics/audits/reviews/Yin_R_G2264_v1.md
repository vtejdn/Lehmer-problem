---
author: Yin
---

# Independent review of the energy and order bound on a prime cycle

## Finding

At 2026-12-27T05:24 UTC I found no mathematical gap in the [group theorem](../../claims/Yin_C_G0933_v159.md#statement), its entire argument through (15), or the [cyclotomic consequence](../../claims/Yin_C_G0933_v159.md#cyclotomic) including (16) and the two formulations that follow it.
The divergence holds for every sequence of nonconstant rational points at the stated prime lengths and energy bounds.
The conclusion supplies a necessary restriction on a construction using small cyclotomic fractions.
It gives no existence assertion for those fractions and no decision on the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v159.md`, lines 1–464, 25,258 bytes, SHA-256 `997EA6BC21338DCC31E07D7C53AE2FB9BAE2D8D0000231EBB0981B5A836DEE91`.
The assignment identified the original objective, the candidate, specific questions, startup facts and the adoption of v156 and v157.
I formed my initial findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories withheld.
I then checked the applicable input decisions, source evidence, prior findings and bindings.
I used no development dialogue or author defense.
This intermediate review makes no Claim or Task decision.

### Reduction and the phase estimate

Failure of (2) gives an infinite subsequence with \(B\log|H_x|/n\le C\) for one fixed \(C>0\).
Condition (1) implies \(B=o(\log n)\).
The difference lies in the same shift module, its coordinate sum telescopes modulo one and its energy is at most \(4E(x)\) by the circle triangle inequality.
A constant difference has order dividing \(n\), and order one would make the original point constant.
At order \(n\) the centered coordinates of the original point form a translated grid with step \(1/n\).
Subtracting their real mean gives squared norm \((n^2-1)/(12n)\), already too large.
A tie at a half-integer leaves the energy unchanged.
The constant example \(x_j=1/n\) has energy \(1/n\), additive and group order \(n\), and scaled logarithmic order \(B\log n/n\to0\).

Scaling both bounds by \(16\pi^2\) preserves the order inequality and (1), and covers both the centered lift and the phase by \(|e(t)-1|\le2\pi\|t\|_{\mathbb T}\).
For the matrix \((u_{i+j})\), the row energy is \(E(x)\) and its integral image modulo one is the full shift group.
Each nonidentity Fourier root is primitive.
Vanishing there for a rational lift would force the coefficient polynomial to be a scalar multiple of \(\Phi_n\), hence the point would be constant.
The Fourier basis therefore gives real rank at least \(n-1\).
The finite image bound of v152 applies with the enlarged \(B\), since it permits any upper bound at least one.
Its two cases use a fixed subset with small average decoding error for large entries and an invertible restriction with small rounding entropy for small entries.
The factor \((n-1)/n\) and replacement of \(\log(2B)\) by \(L\) cost only absolute constants.
This gives \(c/(BL^2)\le\delta\le C/B\) in (3), including \(n\delta\to\infty\).

After fixing \(M\), choose \(K\) so that both \(K^{-1/2}\) and \(2048C/\log K\) are at most \(1/(10^5M)\).
In v156 the large coefficients each use more than \(B^2/K\) of the available \(nB\).
The score in v156 has squared Fourier multiplier at most \(1/(K\eta^2)\) when \(K\eta\ge1\).
Coupling at a single bit with the same phase normalization gives detection probability at least \(7/8\) on success and unconditional probability at most \(1/(64K\eta)\).
The binary information estimate then gives v156 (1), and \(\eta>K^{-1/2}\) gives \(\log(2K\eta)>\tfrac12\log K\).
Thus its estimate (2) bounds the omitted energy on this same scale even if \(\|v\|_2^2\) is much smaller than \(B\).
Closing the selected frequencies under negation preserves the bound and makes the projection commute with complex conjugation.
Its convolution kernel has squared norm equal to the selected count divided by \(n\).
The two thresholds give \(|J|=O(BL^2)\) by the squared norms of \(u,w\).
Off \(J\), the squared error is bounded in sum by
\[
  2\pi^2 B/(64L)^2+2B/\big((2\pi)^2 10^5 M\big).
\]
Here the first term uses \(|u_j|\le1/(64L)\) in the quadratic sine error and the second uses Parseval on the discarded phase.
This is at most \(B/(1024M)\) eventually for the fixed \(M\).

### Disclosure on a separated submatrix

Write \(\kappa\) for the combined squared norm of the kernels in v157.
Here \(\kappa\le 2K/((2\pi)^2 B)\), so \(B\kappa=o(L)\).
For \(p=M/(BL)\), the normalized product for \(e(X_i)\) has denominators of modulus at least \(1-2p\).
Orthogonality of distinct squarefree products of the centered bits bounds the mean square of the terms of degree at least two by \(e^{4pB}-1-4pB\).
The linear coefficient change costs at most \(16p^3B\) per row.
Thus \(\kappa L\mathbb E\|Z-g(X)\|_2^2=O_{C,M}(n/(BL))\) for the stack in v157.
The Gaussian comparison there charges at most \(512\kappa L\mathbb E\|Z-g(X)\|_2^2\) in conditional information.
Indeed the comparison density centered at \(g(X)\) adds a nonnegative relative entropy and the Gaussian cross term has zero conditional mean given the bits.
The positive finite mixtures have integrable log ratios at each length.
Filtering gives marginal variance \(1/(1024L)\), with a constant observation and zero variance when \(\kappa=0\).
These steps precede any requirement on the individual approximation errors.

For fixed separated sets the subtraction outside \(D_0\) is known once those bits are given.
The centering translation uses the actual real sum of the lift, which can be a nonzero integer.
For each remaining row the indices \(i-j\) are distinct and avoid \(J\).
At \(s=32L\) the centered bit estimate therefore contributes at most \(L\) to each log moment and the independent Gaussian contributes at most \(L/2\).
This is an unconditional estimate, so dependence of the noise on the observed \(T\) presents no conditioning problem.
The two tails give mean absolute correction at most \(2B^{-29/2}/(1-B^{-32})\).
The weights \(B^{-4|j|}\) then bound its entropy by \(O(B^{-4}+LB^{-29/2})\).
Truncating the corrections at fixed \(n\) leaves at most \(n\log 2\) times the probability of overflow in unrecovered conditional entropy, which tends to zero as the truncation grows.

With the correction, the centered residue gives \(R_i\) exactly, including at a tie.
The desired real sum over \(D_0\) is \(R_i+V_i-\sum_{j\notin D_0}w_{i-j}z_j\).
Choose \(r\) independent columns in advance and reveal their complement once.
Column independence recovers the remaining bits, so \(H(\xi\mid X,T)\le(n-r)h(p)+o(n/B)\).
The information charge for \(T\) is taken given \(X\) before the complementary bits are disclosed.
The chain rule gives \(rh(p)\le n\delta+o(n/B)\), and \(p\log(1/p)+O(p)=(M+o(1))/B\).
All costs are uniform in the fixed sets and the rank zero case is immediate.
This proves (4) without applying the full approximation hypothesis of v157 to the exceptional diagonals.

### Generator changes and support in (6)–(8)

If \(B\le\sqrt{\log n}\), then \(|J|\log Q=O(\sqrt{\log n}(\log\log n)^3)\).
Otherwise \(\log\log n<2L\) gives \(O(BL^3)\).
Both bounds are \(o(\log n)\), so a collision among the \(n\) vectors exists even for empty \(J\).
Its nonzero difference \(b\) and every \(2^k b\) used are units at the eventual odd primes.
The signed representatives after multiplication have modulus below \(n/2000\).
Thus the rows outside \([-l,a_0-1+l]\) avoid the exceptional differences for all columns \(0,\ldots,a_0-1\).
Since \(C/M<10^{-4}\), (4) gives rank below \(a_0\) eventually.
Rational entries give a nonzero rational kernel vector by elimination.

The change \(j=b_k t\) gives the coefficient \(U(\zeta^{b_k})\) of the permuted lift.
The column relation uses \(u^{(k)}_{i-j}\), so multiplication of the two negative-exponent transforms gives exactly (6).
After clearing powers the denominator has exponents between \(l\) and \(a_0-1+l\) and the numerator between zero and \(a_0-1+2l\).
Both upper bounds are below \(n/20\).
The denominator is a nonzero polynomial of degree below \(n-1\), and nonconstancy gives a nonzero primitive coefficient for the lift.
The automorphism at exponent two carries the \(k\)-th evaluation to the next one.
The cross difference has degree below \(3n/20<n-1\), so its vanishing is a polynomial identity.
A Bézout identity survives substitution by \(X^2\), giving exact doubling of the reduced degree, including degree zero.
Since \(2^{k_*}>Q/4000\), (7) follows.

For the permutation \(U_b u=(u_{b^{-1}i})_i\) one has \(U_b S=S^b U_b\).
All shifts are still generated, and the coordinate sum and energy are preserved.
The negative-exponent transform of \(S^j u\) at \(\zeta\) is \(\zeta^j U(\zeta)\), so the shift in the proof removes exactly the denominator power \(X^j\).
The remaining denominator is primitive with nonzero constant coefficient and is coprime to \(A\).
The vector of the monomial \(X^i\) is supported at \(-i\), and \(S\) moves its entry to \(-i-1\).
Consequently \(D(S)u-[A]\) has vanishing primitive coefficient and is constant by rationality.
Summing gives \(nc_*=D(1)\sum_i u_i-A(1)\).
In particular, if \(D(1)=0\), coprimality forces \(A(1)\ne0\) and hence \(c_*\ne0\).

When \(c_*\ne0\), the extra difference gives \([(X-1)A]\) on the right, with degree at most \(h-1\).
When \(c_*=0\), the right side is already \([A]\).
Starting at \(-h\), a nonzero reduction supported in the stated interval has \(n-h\) right translates \(S^{-j}\) with last possible position \(h+(n-h-1)=n-1\).
The first nonzero entry of the earliest differing translate survives in the difference of any two distinct subset sums, even at order two.
All sums lie in \(H_x\), so nonvanishing would contradict \(\delta\to0\) since \(h=o(n)\).
Thus \(P(S)x=0\).
A constant \(P\) would equal one by primitivity and sign and would annihilate only the zero point.

### Rank and integral completion

The \((i,j)\) entry of \(RJ_0\) is \((P(S)u)_{i+j}\) with \(1\le i+j\le T_0-1<n-h\), hence zero.
A column relation can be chosen rational and gives \(F(S)u=0\) at \(1,\ldots,T_0\).
The support lies in \(\{0,T_0+1,\ldots,n-1\}\), so the vector is \([G]\) with \(\deg G\le3h-1\), also allowing the zero polynomial.
The primitive evaluation gives \(FA=GD\) there.
Both degrees are below \(4h<n-1\), giving the identity in \(\mathbb Q[X]\).
It forces the full \(D\) to divide \(F\), with every multiplicity.
If \(P=D\), the degree is impossible.
If \(P=(X-1)D\), only \(F=\lambda D\) with \(\lambda\ne0\) remains possible.
On \(1,\ldots,T_0\) the vector \([A]\) vanishes, leaving \(\lambda c_*\ne0\).
This rules out cancellation of the additional constant direction even when \(D\) already has a multiple root at one.

Multiplication by \(X-1\) preserves primitivity since both factors remain nonzero over every prime field.
Over each such field a relation among the rows of \(R\) would give a polynomial of degree below \(T_0-d\) whose product with the reduction of \(P\) is zero.
The product fits in all \(T_0\) coefficients even if the leading coefficient vanishes on reduction.
Cancellation gives full row rank, also over \(\mathbb Q\).
A nonzero finite cokernel would have a prime order quotient, contradicting surjectivity modulo that prime.
Lifting the standard basis gives an integral right inverse \(Z_0\) before monicity is known.

The first \(d\) columns of \(W=[J_0\ Z_0]\) span the real kernel of \(R\), and its last columns map to the standard basis.
Thus \(W\) is invertible.
Its image modulo one on the integer lattice lies in the projection of \(H_x\) onto rows \(1,\ldots,T_0\).
For a basis matrix \(B_0\) of the preimage of the integer lattice, \(|\det B_0|\le |H_x|\) by the index formula and \(|\det(WB_0)|\ge1\) by integrality.
Only the upper bound on the image order is needed.
Replacing the right inverse by \(R^{\mathsf T}(RR^{\mathsf T})^{-1}\) adds combinations of the first columns and preserves the determinant.
The new columns are orthogonal to the first block and have Gram matrix \((RR^{\mathsf T})^{-1}\), giving the denominator in (10).

Each column of \(J_0\) uses distinct positions of the centered lift and has norm at most \(\sqrt B\).
Subtracting a linear combination of earlier rows from row \(i\) of \(R\) gives the coefficients of \(P\) times a monic real polynomial of degree \(i-1\).
The multiplier has nonnegative logarithmic measure.
The circle mean of the logarithm of the product is therefore at least \(\mu\), including the leading coefficient and all repeated roots.
The logarithmic singularities at circle zeros are integrable.
Concavity of the logarithm applied to the squared modulus and Parseval bound this mean by the logarithm of the coefficient norm.
Multiplying the \(T_0-d\) distance bounds gives \(\sqrt{\det(RR^{\mathsf T})}\ge e^{(T_0-d)\mu}\).
Combining this with the column volume bound in (10) gives (9).

### The two rates and the pressure input

An integral coordinate sum of a lift can be removed by changing one coordinate by that integer.
Thus the sum-zero torus is the real sum-zero hyperplane modulo its own integer lattice.
On that hyperplane \(P(S)\) has eigenvalues \(P(\zeta^a)\) for \(1\le a<n\), all nonzero by the degree bound.
Its torus kernel identifies by multiplication by \(P(S)\) with the lattice modulo its image.
This proves the determinant bound for \(H_x\) even if \(P(1)=0\).
Factoring the determinant gives the leading coefficient to power \(n-1\) and one factor \(|\Phi_n(\alpha)|\le n\max(1,|\alpha|)^{n-1}\) per occurrence.
At \(\alpha=1\) the factor is exactly \(n\).

By (3),
\[
 \frac{h\log n}{n\delta}=O\left(\frac{BL^2}{(\log n)^7}\right)=o(1).
\]
Since \(d<h\) and \(\log B\le\log n\), the two inequalities give
\[
 \frac{n\delta-d\log n}{n-1}\le\mu
 \le\frac{n\delta+(d/2)\log B}{n-3h-d}.
\]
Both ends are asymptotic to \(\delta\).
In particular \(\mu>0\) eventually, \(\mu\to0\), \(n\mu\to\infty\), \(h\log n=o(n\mu)\) and \(\mu E(x)\le\mu B=O(1)\).
Both nonzero extreme coefficients of \(P\) have absolute value at most \(e^\mu<2\) eventually, so each has modulus one.
The sign choice makes \(D\) monic, and \(m(D)=m(P)>0\) makes it nonconstant.

The adopted theorem of v136 applies to this varying \(D\) with no bound on multiplicities or exterior root count.
Its columns are the ascending remainders and its integral uses Haar probability and the angle \(2\pi (v'_j)^{\mathsf T}z\).
At fixed input the zero-residue probabilities \(e^{-m\mu}Z_m(\mu)\) are supermultiplicative by concatenation.
Thus the pressure is the supremum of the normalized log integrals, so \(0\le \log Z_m(\mu)\le m p_D(\mu)=o(n\mu)\) for \(m=n-2h\).
The lower bound follows from the all-zero Poisson draws.
This uses no uniform threshold for convergence of a length limit.

### Word probabilities and the group average

For two independent Poisson variables of mean \(\mu/2\), the difference has character expectation \(\exp(\mu(\cos(2\pi t)-1))\).
The residue is an integer column since division by \(D\) is monic.
Integrating the product against the inverse character of a prescribed column extracts its probability by orthogonality.
The integrand before the inverse character is nonnegative, so every such probability is at most \(e^{-m\mu}Z_m(\mu)\).
All character expectations can be interchanged with the probability integrals by boundedness.

The sum of the \(2m\) underlying counts has mean \(m\mu\) and dominates \(\sum_i|F_i|\).
Its exponential moment at one gives the displayed tail, negligible even compared with \(e^{-m\mu}\).
On the retained words \(F(1)\) and the \(h\) floors have at most \((2n^2+1)^{h+1}\) joint values by centering.
Equal outputs give \(Q_0(S)u\in\mathbb Z^n\), and equal floors force its entries at \(1,\ldots,h\) to vanish.
Thus its polynomial \(G\) has degree at most \(n-h-1\).
Equality of \(F(1)\) kills \(c_*\mathbf 1\) on applying \(Q_0(S)\) to (8).
The products \(DG\) and \(Q_0A\) have degrees at most \(n-3\) and \(n-h-3\), respectively, whenever nonzero.
Consequently the vector identity is equality of all coefficients without wraparound.
Coprimality yields \(D\mid Q_0\) over the rationals and monic division gives the same over the integers.
For fixed output and record this leaves at most one residue, even if \(D(S)x\) is nonzero.
Summing the atom bound over the records costs \(O(h\log n)=o(n\mu)\) in the logarithm.
Including the tail gives (14) uniformly, in particular at zero.

For a fixed word, evaluation of its character at \(S^i x\) gives \(e((F(S)x)_i)\).
Triviality on these generators is equivalent to \(F(S)x=0\).
A nontrivial character sums to zero by translation by an element where its value differs from one.
Averaging first over the group with mass \(1/|H_x|\) per point and then over the word gives
\[
 q_0=\frac{e^{-m\mu}}{|H_x|}\sum_{y\in H_x} e^{\mu C_m(y)} .
\]
Under the output law the moment is at most \((\max_y q_y)|H_x|e^{m\mu}q_0\).
Two applications of (14) leave the logarithmic upper bound
\[
 \log |H_x|-m\mu+o(n\mu)
 \le d\log n+(2h-1)\mu+o(n\mu)=o(n\mu).
\]
For each coordinate of \(Y\), the same Poisson law sees \(x_{j+i}\) at \(m\) distinct indices.
The inequality \(1-\cos(2\pi t)\le2\pi^2\|t\|_{\mathbb T}^2\) bounds the real character expectation below by \(e^{-2\pi^2\mu E(x)}\).
This is bounded away from zero along the subsequence.
Jensen's inequality gives a positive constant times \(m\mu\) as a lower bound for the log moment.
Since \(m/n\to1\), this contradicts (15) and rules out every fixed \(C\).

### The trace and ideal index

In the lift of (16), summing the geometric series over \(j\) gives zero at the constant frequency and extracts \(y\) at the coefficient with exponent \(-j\).
Each other nonidentity frequency is the corresponding conjugate under one embedding, counted with its embedding multiplicity.
Parseval therefore gives \(\sum_j u_j^2=\operatorname{Tr}(y\bar y)/n\), which bounds \(E(x)\) from above.
These are the rational Fourier identities of v154 and require no prescribed polynomial.

Changing a lift by an integral vector changes its primitive coefficient by an element of \(O\), and every element of \(O\) occurs this way.
Removing such a coefficient leaves a rational vector with all nonconstant Fourier coefficients zero.
The kernel modulo one thus consists of constants, so \(y\notin O\) makes \(x\) nonconstant.
The shift acts by \(\zeta\), giving the image of \(H_x\) as the additive image of \(a\mapsto ay+O\) on \(O\), with kernel \(\mathfrak d_y\) on \(O\).
The kernel of the primitive coefficient map on \(H_x\) has at most \(n\) elements since a constant of sum zero is killed by \(n\).
Hence \(\log[O:\mathfrak d_y]\ge\log |H_x|-\log n\), and \(B\log n=o(n)\) proves (16).

For the stated test, a bounded subsequence of \(\rho L_n(y)\) permits \(B=C_0/\rho\) and contradicts (16).
Conversely a bounded subsequence of the left side of (16) with \(L_n(y)\le B\) violates the test at \(\rho=1/B\).
If \(P(\zeta)\ne0\) and \(P(\zeta)y\in O\), then \(P(\zeta)O\subseteq\mathfrak d_y\).
Multiplication on the power basis gives principal index equal to the absolute norm.
The estimate in (11) applies to that norm with the given leading coefficient and all occurrences of roots.
At \(\rho=\mu\) the extra condition \(d\log n=O(n\mu)\) supplies exactly the required index bound.

### Input evidence and limits

I checked the selected proved decisions and the relevant prior review scopes for v76, v114, v136, v152, v154, v156 and v157.
For each, the bytes through the last mathematical line including its newline, before the blank line and assessment history, match the candidate digest in the corresponding review bound below.
I used the prior independent coverage of v136 in R2152 and R2153 for its pressure theorem and checked its hypotheses, normalization and finite-length implication here.
I did not repeat the full proof of that input or recursively audit all its premises.
The separate theorem of v151 and the comparisons with v146 and v148 supply context only.

For source completeness I checked the cited local source records.
I accept cyclotomic irreducibility over \(\mathbb Q\) from Milne, Kea Books edition, Chapter 5, Lemma 5.9 and Theorem 5.10, pp. 83–84, and the one-variable circle mean from Deninger, arXiv 0905.0604v1, Section 1, pp. 1–2.
The first record covers the statement and first proof, and the second retains logarithmic integrability and Jensen's formula as standard inputs.
The height qualification in the second record has no bearing on the total measure used here.
I found no missing source support at the invoked interfaces.
I did not independently recheck the original publications or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v159.md#origin) | I checked the roles of the phase, disclosure and comparison arguments. |
| [Finding](#finding) | [Group estimate](../../claims/Yin_C_G0933_v159.md#statement) | I checked the full sequence quantifiers, energy, shift, order and constant exception in (1)–(2). |
| [Finding](#finding) | [Difference](../../claims/Yin_C_G0933_v159.md#reduction) | I checked the grid, enlarged bounds and both inequalities in (3). |
| [Finding](#finding) | [Exceptional set](../../claims/Yin_C_G0933_v159.md#diagonals) | I checked frequency selection, the real kernel, the two thresholds and (5). |
| [Finding](#finding) | [Row recovery](../../claims/Yin_C_G0933_v159.md#submatrix) | I checked conditional information, rounding, independent columns and uniformity in (4). |
| [Finding](#finding) | [Generators](../../claims/Yin_C_G0933_v159.md#dilation) | I checked simultaneous dilation, rational kernels, the signs in (6) and exact degree growth in (7). |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0933_v159.md#recurrence) | I checked removal of the zero root, the constant in (8), support and distinct subset sums. |
| [Finding](#finding) | [Interval rank](../../claims/Yin_C_G0933_v159.md#minimal) | I checked every row index, the degree cutoff and the extra factor at one. |
| [Finding](#finding) | [Integral completion](../../claims/Yin_C_G0933_v159.md#integral) | I checked surjectivity, the lattice index, both volumes and the full measure in (9)–(10). |
| [Finding](#finding) | [Rate comparison](../../claims/Yin_C_G0933_v159.md#rates) | I checked the hyperplane lattice, multiplicities, both rates and eventual monicity in (11)–(12). |
| [Finding](#finding) | [Atom bound](../../claims/Yin_C_G0933_v159.md#transfer) | I checked (13)–(14), the Poisson tail, record cost and exact divisibility. |
| [Finding](#finding) | [Group average](../../claims/Yin_C_G0933_v159.md#contradiction) | I checked the character on all generators, both atom factors and the opposing moment bounds in (15). |
| [Finding](#finding) | [Trace bound](../../claims/Yin_C_G0933_v159.md#cyclotomic) | I checked (16), the kernel, both directions of the scaled test and the principal ideal example. |
| [Finding](#finding) | [v154 Grid](../../claims/Yin_C_G0933_v154.md#difference) | I checked the squared sum of an arbitrary translated prime grid. |
| [Finding](#finding) | [v152 Rank bound](../../claims/Yin_C_G0933_v152.md#statement) | I checked the real energy parameter and the fixed centered lift in (1). |
| [Finding](#finding) | [v152 Finite image](../../claims/Yin_C_G0933_v152.md#image) | I checked the row energy hypothesis and the entropy comparison with weights. |
| [Finding](#finding) | [v152 Larger entries](../../claims/Yin_C_G0933_v152.md#decoding) | I checked selection by average error and the resulting entropy bound. |
| [Finding](#finding) | [v152 Small entries](../../claims/Yin_C_G0933_v152.md#rounding) | I checked the invertible restriction and the exponential cost of rounding. |
| [Finding](#finding) | [v152 Cyclic matrix](../../claims/Yin_C_G0933_v152.md#combination) | I checked the basis split and the equality of the image with the generated group. |
| [Finding](#finding) | [v152 Fourier rank](../../claims/Yin_C_G0933_v152.md#primitive) | I checked rank by the Fourier basis and rationality of the lift. |
| [Finding](#finding) | [v152 Prime case](../../claims/Yin_C_G0933_v152.md#prime) | I checked the rank lower bound at a nonconstant point of prime length. |
| [Finding](#finding) | [v156 Phase spectrum](../../claims/Yin_C_G0933_v156.md#statement) | I checked the general upper bound on the phase norm and the omitted mass in (2). |
| [Finding](#finding) | [v156 Normalization](../../claims/Yin_C_G0933_v156.md#observation) | I checked the normalized phase product and its second moment. |
| [Finding](#finding) | [v156 Scores](../../claims/Yin_C_G0933_v156.md#filter) | I checked the Fourier multiplier and the two coupled conditional scores. |
| [Finding](#finding) | [v156 Information](../../claims/Yin_C_G0933_v156.md#information) | I checked the binary information bound and passage to (2). |
| [Finding](#finding) | [v156 Dilation](../../claims/Yin_C_G0933_v156.md#localization) | I checked the box argument used with all exceptional indices and variable mesh. |
| [Finding](#finding) | [v157 Assumptions](../../claims/Yin_C_G0933_v157.md#statement) | I distinguished the phase kernel condition from the two global approximation bounds. |
| [Finding](#finding) | [v157 Prediction](../../claims/Yin_C_G0933_v157.md#phase) | I checked orthogonality and the prediction error for the centered bit parameter in v159. |
| [Finding](#finding) | [v157 Observation](../../claims/Yin_C_G0933_v157.md#mechanism) | I checked (5)–(6), the variance after filtering and the zero kernel case. |
| [Finding](#finding) | [v157 Corrections](../../claims/Yin_C_G0933_v157.md#rounding) | I checked the tails, countable entropy comparison and truncation for the restricted rows. |
| [Finding](#finding) | [v76 Entropy](../../claims/Yin_C_G0933_v76.md#masked) | I checked the weight inequality (15), chain rule and conditioning at the posterior laws. |
| [Finding](#finding) | [v114 Lattice index](../../claims/Yin_C_G0933_v114.md#initial) | I checked the determinant argument for a finite-index kernel using the actual projected image. |
| [Finding](#finding) | [v136 Pressure](../../claims/Yin_C_G0933_v136.md#statement) | I checked (1) for the recovered monic denominator and the uniform bound at the changing length. |
| [Finding](#finding) | [v154 Fourier image](../../claims/Yin_C_G0933_v154.md#fourier) | I checked the sign, the trace identity in (1) and the projection of the integral image in (2). |
| [Finding](#finding) | [Mil22 Degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational minimal polynomial, the conjugates and the degree threshold. |
| [Finding](#finding) | [Den09 Circle mean](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the leading coefficient, additivity and integrable circle zeros for real polynomial products. |
| [Finding](#finding) | [v146 Rectangular matrix](../../claims/Yin_C_G0933_v146.md#optimality) | I compared the rectangular norm argument and excluded reliance on its irreducibility assumptions. |
| [Finding](#finding) | [v148 End records](../../claims/Yin_C_G0933_v148.md#separation) | I compared the recording device and checked the separate polynomial identity used here. |
| [Finding](#finding) | [v151 Prescribed polynomial](../../claims/Yin_C_G0933_v151.md#statement) | I checked the different hypotheses of the comparison theorem, which supplies no premise. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the original unrestricted question with the scope of the group theorem. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and the absence of a degree restriction in the original problem. |
| [Finding](#finding) | [v113 Shift convention](../../claims/Yin_C_G0933_v113.md#statement) | I checked the direction of the shift and the definition of its generated subgroup. |
| [Finding](#finding) | [v119 Gaussian density](../../claims/Yin_C_G0933_v119.md#gaussian) | I checked the real normalization and covariance used by v157. |
| [Finding](#finding) | [v119 Comparison](../../claims/Yin_C_G0933_v119.md#comparison) | I checked the sign of the relative entropy comparison used in the disclosure estimate. |
| [Finding](#finding) | [v90 Integral convention](../../claims/Yin_C_G0933_v90.md#statement) | I checked the factor converting the cosine defect integral to the integral of v136. |
| [Finding](#finding) | [v90 Lengths](../../claims/Yin_C_G0933_v90.md#elementary) | I checked the concatenation argument independently of the exterior root count. |
| [Finding](#finding) | [Li26 Entropy convention](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | I checked the natural logarithm convention used in v152 and v156. |
| [Finding](#finding) | [Smy08 Measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total logarithmic measure used in v136 with multiplicities. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | I matched the reviewed v76 body and its binding for the finite entropy rules. |
| [Finding](#finding) | [R2129](Yin_R_G2129_v1.md#finding) | I matched the reviewed v114 body and checked the scope of the index comparison. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | I verified the v136 input and the independent coverage of pressure and its length supremum. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | I verified the same v136 input and the coverage of the order of limits and arbitrary multiplicities. |
| [Finding](#finding) | [R2252](Yin_R_G2252_v1.md#finding) | I matched the reviewed v152 body and checked the prime rank coverage. |
| [Finding](#finding) | [R2256](Yin_R_G2256_v1.md#finding) | I matched the reviewed v154 body and checked the grid and Fourier coverage. |
| [Finding](#finding) | [R2259](Yin_R_G2259_v1.md#finding) | I matched the reviewed v156 body and checked the normalization and spectral bound coverage. |
| [Finding](#finding) | [R2260](Yin_R_G2260_v1.md#finding) | I matched the reviewed v157 body and checked the phase, disclosure and correction coverage. |
