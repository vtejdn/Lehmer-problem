---
author: Yin
---

# Independent review of the energy and order bound for prime cycles in C933 v159

## Finding

At 2026-12-27T05:20 UTC I found no mathematical gap in the [prime cycle theorem](../../claims/Yin_C_G0933_v159.md#statement) or its [cyclotomic consequence](../../claims/Yin_C_G0933_v159.md#cyclotomic).
For every sequence of nonconstant rational points at prime lengths with \(E(x)\le B\), \(B\to\infty\) and \(B(\log B)^3=o(\log n)\), the argument proves \(B\log|H_x|/n\to\infty\).
It also proves (16) for every \(y\in\mathbb Q(\zeta)\setminus\mathbb Z[\zeta]\) subject to the stated trace bound.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in proof development or repair.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v159.md`, lines 1–464, comprising 25,258 bytes with SHA-256 `997EA6BC21338DCC31E07D7C53AE2FB9BAE2D8D0000231EBB0981B5A836DEE91`.
The assignment supplied the fixed input, the original question, startup information, points to test and notice that v156 and v157 had been adopted.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, source evidence and prior findings and bindings.
I used no development dialogue, author defenses or other research routes.

### Reduction and the exceptional set

A failure of divergence gives a subsequence with a fixed finite upper bound \(C\).
The circle triangle inequality gives \(E((S-1)x)\le4E(x)\), and applying \(S-1\) sends the original group onto the new one.
For a nonconstant input a constant difference must be nonzero and killed by \(n\), hence of order \(n\).
The centered grid then has squared norm \((n^2-1)/(12n)+ns^2\) for its mean \(s\), impossible since (1) gives \(B=o(\log n)\).
The constant example in the statement has scaled logarithmic order \(B\log n/n\to0\).

Scaling both bounds by \(16\pi^2\) preserves the order constraint and (1), and covers the phase cost since \(|e(t)-1|\le2\pi\|t\|_{\mathbb T}\).
The new point has sum zero modulo one.
For any fixed centered lift, including ties, rationality and nonconstancy force every primitive Fourier coefficient to be nonzero by the degree of \(\Phi_n\).
The real rank is therefore at least \(n-1\).
The bound in v152 gives (3) since \(\log(2B)\sim L\), and \(n/(BL^2)\to\infty\).

Fix \(M\) first, then choose \(K>1\) so that both \(K^{-1/2}\) and \(2048C/\log K\) are at most \(1/(10^5M)\).
Equation (2) of v156 controls the missing squared mass on the scale \(nB\) for this upper bound \(B\), even if the actual phase energy is much smaller.
The symmetric enlargement has at most \(2Kn/B\) frequencies.
Its projection commutes with complex conjugation and its convolution kernel has squared norm equal to that cardinality divided by \(n\).
In particular \(\|(I-\Pi)\Im v\|_2^2\le B/(10^5M)\).

The two thresholds give \(|J|\le (64L)^2\|u\|_2^2+(32L)^2\|u-w\|_2^2=O(BL^2)\).
Off \(J\), the Taylor error is at most \(\pi |u_j|^2\), so
\[
 \sum_{j\notin J}|u_j-w_j|^2
 \le \frac{2\pi^2 B}{(64L)^2}+\frac{2 B}{4\pi^2\,10^5M}
 \le \frac{B}{1024M}
\]
eventually for the fixed \(M\).
The other threshold gives the pointwise bound on the same complement, including equality.

### Information and exact recovery of the restricted real rows

All sets, kernels and chosen columns can be fixed before sampling.
Write \(\kappa\) for the combined squared kernel norm in v157 to distinguish it from the polynomial denominator.
Here \(B\kappa=O_{C,M}(1)=o(L)\).
For \(p=M/(BL)\), the product predictor in row \(i\) of v157 has coefficient \(v_{i-j}/(1+pv_{i-j})\) multiplying the centered bit \(z_j\) in its linear term.
The denominators have modulus at least \(1-2p\).
Distinct squarefree monomials are orthogonal because some centered bit occurs only once in the product with the conjugate.
The error per row in mean square is at most \(16p^3B+\exp(4pB)-1-4pB=O_M(L^{-2})\).

For \(\kappa>0\), comparing the conditional mixture with the Gaussian centered at this predictor bounds \(H(\xi\mid X)-H(\xi\mid X,T)\) by \(512\kappa L\) times the total mean square error.
The excess in the comparison is a nonnegative relative entropy, and the noise cross term vanishes given the bits.
The mixtures have integrable log ratios at each fixed length because their common covariance is positive definite and their centers form a finite set.
This gives \(O_{C,M}(n/(BL))=o(n/B)\) before revealing any bits.
Filtering gives \(V=w*z+N\) with centered Gaussian noise independent of the bits and row variance \(1/(1024L)\).
For \(\kappa=0\) the extra observation is constant and \(V=N=0\).
These steps use only the prediction and observation parts of v157.

The known centering offset is \(p\sum_j u_j\) even if the real sum is a nonzero integer.
After disclosing the bits outside \(D_0\), subtracting their contributions with coefficients \(u-w\) from \(u*z-V\) gives \(R_i\) modulo one.
For fixed \(i\in I\), the indices \(i-j\) for \(j\in D_0\) are distinct and avoid \(J\).
The moment calculation holds under the original law and also given the outside bits alone.
For either sign at \(s=32L\), each bit argument has modulus at most one, the bit contribution to the log moment is at most \(L\) by (5), and the Gaussian contribution is at most \(L/2\).
Consequently \(A_i=\lfloor R_i+1/2\rfloor\) satisfies
\[
 \Pr(|A_i|\ge a)\le 2B^{-29/2-32(a-1)},\qquad
 H(A_i)\le\log\frac{1+B^{-4}}{1-B^{-4}}+4L\,\mathbb E|A_i|
          =O(B^{-4}+LB^{-29/2})
\]
for integers \(a\ge1\), by summing the tails and comparing with weights \(B^{-4|j|}\).
The half-open representative of the observed class is \(R_i-A_i\) even at a tie.
Revealing \(A_i\) therefore gives the exact real value
\[
 R_i+V_i-\sum_{j\notin D_0} w_{i-j} z_j
       =\sum_{j\in D_0}u_{i-j}z_j .
\]

Choose \(r\) independent columns and reveal their complement among all \(n\) inputs once.
This includes the outside bits and permits subtraction of every other column from the recovered rows.
The resulting real linear system is injective on the \(r\) remaining centered bits.
Truncating the corrections at a fixed length leaves at most \(n\log 2\) times the probability of overflow in conditional entropy, which tends to zero as the truncation increases.
The finite weight estimate applied on increasing boxes gives the displayed marginal bounds, and subadditivity costs at most their sum.
Thus \(H(\xi\mid X,T)\le(n-r)h(p)+o(n/B)\).
This uses unconditional bounds on the disclosure costs and requires no independence after conditioning on \(X,T\).
Since \(X\) is a function of the bits, the chain rule gives \(rh(p)\le n\delta+o(n/B)\).
Now \(Bh(p)\to M\), proving (4).
The estimates use at most \(n\) rows with common bounds and one observation cost independent of the sets.
They include empty sets and rank zero and give a deterministic uniform inequality without summing errors over choices of sets or dilations.

### Dilation and doubling

If \(B\le\sqrt{\log n}\), then \(|J|\log Q=O(\sqrt{\log n}(\log\log n)^3)=o(\log n)\).
Otherwise \(\log\log n<2L\) gives the bound \(O(BL^3)=o(\log n)\).
There are fewer boxes than residues even for empty \(J\).
A collision gives a nonzero \(b\), and every \(b_k\) is a unit at the eventual odd primes.
The representatives after scaling have modulus below \(2^k n/Q\le n/2000\).
Permuting both index sets sends the exceptional differences to \(b_kJ\).
Thus the rows outside \([-l,a_0-1+l]\) are separated from the chosen columns for every \(k\).
The rank bound is below \(a_0\) eventually since \(C/M<10^{-4}\), and rational elimination supplies a nonzero column relation.

Reindexing the negative transform by \(j=b_k t\) gives \(U(\zeta^{b_k})\), and cyclic convolution becomes multiplication at \(\zeta\).
After clearing (6), the denominator exponents lie in \([l,a_0-1+l]\) and the numerator exponents in \([0,a_0-1+2l]\).
Both degrees are below \(n/20\).
The nonzero denominator cannot vanish at a primitive root, and vanishing of the transformed lift would force a constant point.
Different relations may be chosen at different scales.
Rational coefficients allow the automorphism \(\zeta\mapsto\zeta^2\) to carry \(R_k(\zeta)\) to \(R_{k+1}(\zeta)\).
The cross difference for \(R_k(X^2)\) and \(R_{k+1}(X)\) vanishes at \(\zeta\) and has degree below \(3n/20<n-1\), so it is identically zero.
Substituting in a Bézout identity preserves coprimality, giving exact degree doubling even for degree zero.
Since \(2^{k_*}>Q/4000\), (7) gives the required \(O(n/Q)\) bound on the reduced numerator and denominator.

### The recurrence and its rank

The dilation conjugates the shift to another generator, and a translation preserves the shift group.
The latter multiplies the transform by \(\zeta^j\) for \(S^j\), which removes exactly the initial power \(X^j\) in the denominator.
Primitivity and coprimality persist.
The rational vector \(D(S)u-[A]\) has zero primitive coefficient and is therefore constant, giving (8).
When \(c_*\ne0\), multiplication by \(S-1\) removes this constant and gives \([(X-1)A]\).
The degree margins place the support of \(P(S)u\) in \([-h,0]\) in both cases.
If the reduction were nonzero, the \(n-h\) right translates would fit without wrapping when the first position is \(-h\).
At the first nonzero entry of the earliest differing translate, two subset sums differ by that entry up to sign, even for torsion of order two.
This would imply \(n\delta\ge(n-h)\log2\), impossible by (3).
Thus \(P(S)x=0\), and a constant primitive \(P\) with positive leading coefficient would give \(x=0\).

In \(RJ_0\) the evaluation indices for \(P(S)u\) range from \(1\) to \(T_0-1<n-h\), so the product vanishes.
A real dependence of the \(d\) columns would give a rational one with polynomial \(F\) of degree below \(d\).
Vanishing on \(1,\ldots,T_0\) leaves exactly the possible indices represented by \([G]\) with \(\deg G\le3h-1\), allowing zero.
Then \(FA-GD\) vanishes at \(\zeta\) and has degree at most \(4h<n-1\).
Coprimality forces \(D\mid F\).
For \(P=D\) the degree rules this out.
For \(P=(X-1)D\) a nonzero \(F\) would be a scalar multiple of \(D\), which is impossible since \(D(S)u=c_*\ne0\) throughout the interval.
This argument includes a denominator already divisible by \(X-1\).

### Integral completion and both order bounds

Modulo every prime the primitive \(D\) stays nonzero and so does its product with \(X-1\).
The shifts defining \(R\) involve no truncation of the products, so cancellation in each polynomial ring gives full row rank, even at primes dividing the leading coefficient.
The rational rank makes the integral cokernel finite and its reduction at every prime vanishes.
A nonzero finite abelian cokernel would have a quotient of prime order.
This proves existence of an integral right inverse \(Z_0\) before any monicity assertion.

Write \(W=[J_0\ Z_0]\).
Applying \(R\) and using the column rank of \(J_0\) proves invertibility.
The image of \(W\mathbb Z^{T_0}\) modulo one lies in a projection of \(H_x\), since the extra columns are integral.
The kernel lattice thus has a basis matrix of absolute determinant at most \(|H_x|\), and left multiplication of that basis by \(W\) gives a nonsingular integer matrix.
Hence \(|\det W|\ge |H_x|^{-1}\).
The right inverse \(R^{\mathsf T}(RR^{\mathsf T})^{-1}\) differs from \(Z_0\) by columns in the span of \(J_0\).
It preserves this determinant, is orthogonal to that span and has Gram matrix \((RR^{\mathsf T})^{-1}\), proving (10).

Each column segment has squared norm at most \(B\).
Subtracting any real combination of the preceding rows from a row of \(R\) gives the coefficients of \(P\) times a monic polynomial.
Its circle logarithmic mean is at least \(m(P)\) by the root formula with multiplicities, and at most the logarithm of its coefficient norm by concavity and Parseval.
The logarithmic singularities at circle zeros are integrable.
Multiplication of the successive distances gives (9), including the leading coefficient and all repeated factors.

The sum-zero torus is the quotient of the real sum-zero hyperplane by its integer lattice, since subtracting an integer in one coordinate corrects any integral sum.
The restriction of \(P(S)\) preserves this lattice and has eigenvalues \(P(\zeta^a)\) for \(1\le a<n\), all nonzero by the degree bound.
Its torus kernel has order the lattice index of the image, hence the absolute determinant, and contains \(H_x\).
Factoring this determinant gives (11) since \(|\Phi_n(\alpha)|\le n\max(1,|\alpha|)^{n-1}\), including \(\alpha=1\).

The two bounds yield
\[
 \frac{n\delta-d\log n}{n-1}\le\mu
 \le\frac{n\delta+(d/2)\log B}{n-3h-d}.
\]
Here \(h\log n/(n\delta)=O(BL^2/(\log n)^7)=o(1)\) by (1) and (3).
Consequently \(\mu\sim\delta>0\) eventually, \(\mu\to0\), \(h\log n=o(n\mu)\) and \(\mu E(x)=O(1)\).
Both endpoint coefficients are nonzero integers with magnitude bounded by \(\exp(\mu)<2\) eventually.
The positive leading coefficient gives monicity, and \(m(D)=m(P)>0\) forces \(\deg D\ge1\).

### Word probabilities and the contradiction

The ascending remainder columns for this integral monic \(D\) and Haar probability agree with v136.
That theorem allows varying degrees and arbitrary multiplicities.
In particular \(0\le m^{-1}\log Z_m(\mu)\le p_D(\mu)=o(\mu)\) for \(m=n-2h\).
The supremum over lengths follows also by concatenating zero residues for the normalized integral \(e^{-m\mu}Z_m(\mu)\), which makes \(\log Z_m(\mu)\) superadditive at fixed input.
This avoids any requirement that the selected length be past a convergence threshold depending on \(D\).

At each site the two Poisson means \(\mu/2\) give the characteristic function \(\exp(\mu(\cos(2\pi t)-1))\).
The residue is an integer vector by monic division.
Integration against the conjugate character extracts any specified atom, and positivity of the product bounds its modulus by the zero atom \(e^{-m\mu}Z_m(\mu)\).
The total Poisson count has mean \(m\mu\) and dominates \(\sum_i|F_i|\), giving the stated negligible tail at \(n^2\).
On the retained words \(F(1)\) and each of the \(h\) floors have \(O(n^2)\) possibilities by centering.

Equal outputs and records give an integral \(Q_0(S)u\) vanishing on \(1,\ldots,h\), so its polynomial \(G\) has degree at most \(n-h-1\).
Equality at one gives \(Q_0(1)=0\), removing the constant in (8).
Both \(DG\) and \(Q_0 A\) have degree below \(n\), hence equality of their cyclic vectors is literal polynomial equality.
Coprimality gives rational divisibility of \(Q_0\) by \(D\), and monic division gives integral divisibility.
Only uniqueness of the residue given the output and record is needed.
The number of records costs \(\exp(O(h\log n))=\exp(o(n\mu))\), proving (14) uniformly in the output.

For fixed \(F\), evaluation of the word character on \(S^i x\) is \(e((F(S)x)_i)\).
Averaging over the group therefore detects precisely \(F(S)x=0\).
Averaging over the same word law gives the identity with \(q_0\), and (14) applies to both \(q_0\) and the largest atom.
The upper bound for the log moment is \(\log|H_x|-m\mu+o(n\mu)\), at most \(d\log n+2h\mu+o(n\mu)=o(n\mu)\).
At each coordinate the \(m\) shifted entries have distinct indices.
The characteristic function and \(1-\cos(2\pi t)\le2\pi^2\|t\|_{\mathbb T}^2\) give a real mean at least \(\exp(-2\pi^2\mu E(x))\), uniformly positive by (12).
Jensen's inequality gives a lower bound by a fixed positive multiple of \(m\mu\), contradicting (15) since \(m/n\to1\).

### Arbitrary cyclotomic fractions

The embeddings at prime length enumerate the nonconstant frequencies exactly once.
Inverting with zero constant coefficient gives \(u_j=\operatorname{Tr}(\zeta^j y)/n\), with sum zero, coefficient \(y\) at \(\zeta\) in the negative transform and \(\|u\|_2^2=\operatorname{Tr}(y\bar y)/n\).
Centering can only decrease this cost.
The integral vectors map onto \(O\) at that frequency.
If a lift maps into \(O\), subtracting such an integral vector leaves a rational vector with vanishing primitive coefficient, hence a constant.
This proves the kernel assertion on all rational classes and gives nonconstancy for \(y\notin O\).

The shift acts by \(\zeta\), so the image of \(H_x\) is \(O(y+O)\), isomorphic as an additive group to \(O/\mathfrak d_y\).
A common integer denominator gives finite index.
The kernel on \(H_x\) consists of constants killed by \(n\) since all sums vanish modulo one.
Thus \(\log[O:\mathfrak d_y]\ge\log|H_x|-\log n\), and \(B\log n=o(n)\) proves (16).
A bounded subsequence of \(\rho L_n(y)\) permits \(B=C_0/\rho\) with fixed \(C_0>0\), and conversely failure of (16) gives the reverse test with \(\rho=1/B\) on a bounded subsequence of the scaled log index.
For \(P(\zeta)y\in O\) and \(P(\zeta)\ne0\), the inclusion \(P(\zeta)O\subseteq\mathfrak d_y\) gives the claimed direction of the index inequality.
The determinant of multiplication on the power basis is the field norm.
The root bound of (11) applies with the full leading coefficient and multiplicities, so the example with \(\rho=\mu\) follows under the stated length and degree controls.

### Evidence and limits

I matched the mathematical texts preceding the assessment histories in v76, v114, v136, v152, v154, v156 and v157 to the SHA-256 digests in their selected independent findings below.
I checked the [v156 decision](../../claims/Yin_C_G0933_v156.md#decision-phase-spectrum) and [v157 decision](../../claims/Yin_C_G0933_v157.md#decision-conditional-filter) against their actual uses.
The [v136 decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) and both of its findings cover the unrestricted monic pressure estimate.
I relied on that reviewed theorem and checked its normalization, length quantifier and application here without repeating the audits of its underlying estimates.
The older Hankel and end record arguments supply comparisons only.
The prime theorem for prescribed polynomials supplies no premise.

I found the local source evidence sufficient for the uses above.
I accept Mil22, Kea Books edition, Chapter 5, Lemma 5.9 and Theorem 5.10, printed pages 83–84, for cyclotomic irreducibility over the rationals.
I accept Den09, arXiv 0905.0604v1, Section 1, pages 1–2, for the one-variable circle mean with normalized Haar measure and natural logarithms.
The questioned height normalization in that source is unused.
Li26 supplies the Shannon convention through the entropy inputs, and the biased-bit estimates follow from their explicit laws.
I used the local inspection records without reopening the original publications or independently auditing their proofs.
The argument supplies no construction of bounded scaled trace from a hypothetical shrinking sequence of integer polynomials.
The unrestricted gap question lies outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v159 question](../../claims/Yin_C_G0933_v159.md#origin) | I checked the proposed chain and distinguished the polynomial comparison from the inputs used. |
| [Finding](#finding) | [v159 statement](../../claims/Yin_C_G0933_v159.md#statement) | I checked the prime sequence, energy budget, group order, divergence and constant example. |
| [Finding](#finding) | [v159 reduction](../../claims/Yin_C_G0933_v159.md#reduction) | I checked the difference, translated grid, scaling and both order bounds in (3). |
| [Finding](#finding) | [v159 diagonals](../../claims/Yin_C_G0933_v159.md#diagonals) | I checked the Fourier normalization, projection, size of the exceptional set and (5). |
| [Finding](#finding) | [v159 restricted rows](../../claims/Yin_C_G0933_v159.md#submatrix) | I checked the observation cost, side information, real recovery, entropy and uniform rank estimate (4). |
| [Finding](#finding) | [v159 dilation](../../claims/Yin_C_G0933_v159.md#dilation) | I checked the two scale ranges, simultaneous permutation, rational relations, (6) and exact doubling in (7). |
| [Finding](#finding) | [v159 recurrence](../../claims/Yin_C_G0933_v159.md#recurrence) | I checked removal of the power of the variable, (8), the constant correction and annihilation modulo one. |
| [Finding](#finding) | [v159 interval rank](../../claims/Yin_C_G0933_v159.md#minimal) | I checked the support indices, polynomial identity and both cases for the column rank. |
| [Finding](#finding) | [v159 integral completion](../../claims/Yin_C_G0933_v159.md#integral) | I checked surjectivity, the lattice index, both Gram determinants and the total measure bound (9). |
| [Finding](#finding) | [v159 order comparison](../../claims/Yin_C_G0933_v159.md#rates) | I checked the torus kernel, the product over primitive roots, (11), (12) and both endpoint coefficients. |
| [Finding](#finding) | [v159 transfer](../../claims/Yin_C_G0933_v159.md#transfer) | I checked the use of pressure in (13), inversion, tail, records, integral divisibility and (14). |
| [Finding](#finding) | [v159 zero atom](../../claims/Yin_C_G0933_v159.md#contradiction) | I checked the character identity, the two uses of the atom bound and the incompatible moment bounds. |
| [Finding](#finding) | [v159 trace bound](../../claims/Yin_C_G0933_v159.md#cyclotomic) | I checked the trace lift, kernel, ideal index, (16), both parameterizations and the polynomial example. |
| [Finding](#finding) | [v154 translated grid](../../claims/Yin_C_G0933_v154.md#difference) | I checked the sum of squares in the constant difference case independently of a prescribed polynomial. |
| [Finding](#finding) | [v152 rank estimate](../../claims/Yin_C_G0933_v152.md#statement) | I checked (1) with a fixed centered lift and the enlarged energy budget. |
| [Finding](#finding) | [v152 Fourier rank](../../claims/Yin_C_G0933_v152.md#primitive) | I checked (9) using the primitive coefficients of the rational lift. |
| [Finding](#finding) | [v152 prime length](../../claims/Yin_C_G0933_v152.md#prime) | I checked the rank lower bound for nonconstant points at prime length. |
| [Finding](#finding) | [v156 spectral estimate](../../claims/Yin_C_G0933_v156.md#statement) | I checked the threshold count and the absolute missing energy in (2) for fixed constants. |
| [Finding](#finding) | [v156 phase normalization](../../claims/Yin_C_G0933_v156.md#observation) | I checked the common mean and the variance estimate for the spectral test. |
| [Finding](#finding) | [v156 detection](../../claims/Yin_C_G0933_v156.md#filter) | I checked the multiplier norm and the score change under coupled bits. |
| [Finding](#finding) | [v156 entropy](../../claims/Yin_C_G0933_v156.md#information) | I checked the event probabilities and the information sum leading to the spectral estimate. |
| [Finding](#finding) | [v156 simultaneous dilation](../../claims/Yin_C_G0933_v156.md#localization) | I compared the box argument with the use of every exceptional difference in v159. |
| [Finding](#finding) | [v157 hypotheses](../../claims/Yin_C_G0933_v157.md#statement) | I separated the kernel condition from the global approximation hypothesis of the final proposition. |
| [Finding](#finding) | [v157 phase predictor](../../claims/Yin_C_G0933_v157.md#phase) | I checked the product expansion and its mean square error for the projected imaginary part. |
| [Finding](#finding) | [v157 observation](../../claims/Yin_C_G0933_v157.md#mechanism) | I checked (5), (6), the variance after filtering and the zero kernel case. |
| [Finding](#finding) | [v157 rounding](../../claims/Yin_C_G0933_v157.md#rounding) | I checked the marginal tails, countable entropy and truncation for the restricted rows. |
| [Finding](#finding) | [v76 entropy rules](../../claims/Yin_C_G0933_v76.md#masked) | I checked (15) and the finite chain and conditioning rules on the disclosed variables. |
| [Finding](#finding) | [v152 weights](../../claims/Yin_C_G0933_v152.md#image) | I checked the finite weight bound used before passing to the countable corrections. |
| [Finding](#finding) | [v119 Gaussian law](../../claims/Yin_C_G0933_v119.md#gaussian) | I checked the scalar covariance normalization used in v157. |
| [Finding](#finding) | [v119 relative entropy](../../claims/Yin_C_G0933_v119.md#comparison) | I checked the comparison of normalized densities by the elementary logarithm inequality. |
| [Finding](#finding) | [v114 lattice index](../../claims/Yin_C_G0933_v114.md#initial) | I checked the determinant and index argument for a finite image bounded by the shift group order. |
| [Finding](#finding) | [v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | I checked (1) for the varying monic denominator at its total positive logarithmic measure. |
| [Finding](#finding) | [v136 order of limits](../../claims/Yin_C_G0933_v136.md#limits) | I checked the fixed-input length limits and the resulting scope along shrinking sequences. |
| [Finding](#finding) | [v90 concatenation](../../claims/Yin_C_G0933_v90.md#elementary) | I checked the normalized zero residue probability underlying the supremum in v136. |
| [Finding](#finding) | [v154 rational inversion](../../claims/Yin_C_G0933_v154.md#fourier) | I checked (1) and (2) for the zero sum lift and the integral image at the primitive frequency. |
| [Finding](#finding) | [v146 rectangular comparison](../../claims/Yin_C_G0933_v146.md#optimality) | I compared the column volume estimate and excluded reliance on the irreducible recurrence argument. |
| [Finding](#finding) | [v148 end records](../../claims/Yin_C_G0933_v148.md#separation) | I compared the recording device with the direct equality of cyclic products in v159. |
| [Finding](#finding) | [v151 prescribed polynomial](../../claims/Yin_C_G0933_v151.md#statement) | I checked the scope of the comparison with prescribed irreducible polynomials. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the rational base field and the degree at prime lengths used for Fourier vanishing and polynomial identities. |
| [Finding](#finding) | [Den09 circle mean](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable formula for nonzero polynomial products with possible circle zeros. |
| [Finding](#finding) | [Li26 entropy convention](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | I checked the Shannon definition with natural logarithms through v152 and v156. |
| [Finding](#finding) | [R2252](Yin_R_G2252_v1.md#finding) | I checked the independent coverage of the v152 real rank and prime specialization. |
| [Finding](#finding) | [R2256](Yin_R_G2256_v1.md#finding) | I checked the independent coverage of the v154 grid and the rational and integral Fourier maps. |
| [Finding](#finding) | [R2259](Yin_R_G2259_v1.md#finding) | I checked the independent coverage of the v156 spectral bound and box argument. |
| [Finding](#finding) | [R2260](Yin_R_G2260_v1.md#finding) | I checked the independent coverage of the v157 prediction, observation and rounding estimates. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | I checked the binding for the finite entropy rules in v76. |
| [Finding](#finding) | [R2129](Yin_R_G2129_v1.md#finding) | I checked the coverage of the v114 lattice calculation. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | I checked the independent coverage of v136 at all lengths with unrestricted multiplicities. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | I checked the second independent coverage of the pressure normalization and order of limits in v136. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the unrestricted objective only as context for this intermediate result. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and the scope of the remaining question. |
