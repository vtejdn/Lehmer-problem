---
author: Yin
---

# Independent review of rational phases and trace periods in C939 v4

## Finding

I found no mathematical gap in (1)–(14) of [C939 v4](../../claims/Yin_C_G0939_v4.md#statement) at the stated scopes.
The estimate in (3) and the sampling assertion in (4) hold for every pair of probability laws under (1) and (2), with absolute constants independent of both matrix dimensions and the field degree.
The trace consequences use the least period, with the growth hypothesis in (13) and (14) imposed on that period.

I completed this review at 2026-12-30T18:23 UTC as an isolated Codex delegate for Sheng Yin (Yin) with no role in developing the proof.
I checked the entire working candidate at SHA-256 `760F867CE59BA68BBA6A7277A666C005B20E00F467749209D7359203238C2D9F`.
The delegation supplied the object, scope, round context and input adoption notices.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories excluded.
Only then did I examine the selected input decisions, earlier findings and source evidence for the interfaces below.
I used no development dialogue or author defense.

### Sampling and summation over scales

The squared Frobenius norm of the phase matrix is \(\sum_{i,j}u_iv_j=1\), so its largest singular value lies in \((0,1]\) even when some weights vanish.
The linear first argument in (2) gives the product of the weighted row factor and the adjoint of the weighted column factor.
Pairing these factors against left and right singular vectors and applying Cauchy–Schwarz bounds the nuclear norm by the product of their Frobenius norms.
Their squared norms are weighted means of squared vector lengths, proving (5).
For a sample the product of the two dimension factors is \(\sqrt{4k}\sqrt{k}=2k\), including repeated rows and columns.

For a minor of size \(j\), first choose positions in the two lists.
A repeated row or column label among those positions forces the determinant to vanish.
For distinct labels the \((j!)^2\) orderings have the same squared determinant and the same product probability, which is exactly the weight in the squared minor of \(M_\sigma\).
Repetitions outside the chosen positions are unrestricted.
The empty minor contributes one and all minors above either available dimension vanish.
The position and ordering factor is the product of the falling factorials of \(4k\) and \(k\), bounded by \((2k)^{2j}\).
Thus the expected Gram determinant is at most \(\det(I+(2ktM_\sigma)^*(2ktM_\sigma))\).
Concavity bounds the expected half log determinant by half the logarithm of the expected determinant, giving (6).

For \(0<y\le1\) the dyadic terms with \(ky\le1\) sum to at most \(2y\).
At the first remaining size \(k_0\) we have \(1<k_0y\le2\), so the tail is bounded by an absolute multiple of \(k_0^{-1}\sum_{a\ge0}(1+a)2^{-a}\).
For \(y>1\) the same sum starting at one costs \(O(1+\log y)=O(y)\), and a zero singular value costs zero.
Using \(y=2t s_h(M_\sigma)\) and summing nonnegative terms proves (7) uniformly, without any dimension factor.

### Exceptional embeddings and the signed relation

Extension to a Galois field repeats each embedding equally often and preserves integrality and \(V\).
For a fixed sample and fixed \(\gamma\), rationality cancels \(\mathcal R\) in \(U\), making the difference integral even if the lift itself has denominators.
Its rank is unchanged by each embedding.
For \(r>0\) choose a single nonzero maximal minor \(D\) before averaging.
The Gram expansion gives \(q(tU^\sigma)\ge rL+\log|\sigma D|\), and the integer norm makes the last term nonnegative on average.
This proves (8) with the real scale outside the embeddings.
Rank zero gives zero throughout.

For \(r>0\) the nuclear norm bound for the difference and concavity on the \(r\) nonzero singular values give the first upper estimate after (8).
The second uses \(2kt/r\ge1\) and \(1+A_\sigma+A_{\sigma\gamma}\le(1+A_\sigma)(1+A_{\sigma\gamma})\).
For each fixed \(\gamma\) both marginals are uniform, so the exceptional union has mass at most \(1/8\).
Its two restricted logarithmic integrals sum to at most \(2V\) by nonnegativity, without assuming independence of the two embeddings.
Since \(r\le k\), the nonnegative \(r\log(k/r)\) may be charged in full.
Maximizing \(r(\log(k/r)-L/8)\) gives \(ke^{-L/8-1}\le ke^{-126}<\eta^2 k\).
The remaining coefficient of \(r\) is at most \(L/4+(\log 2)/8+2V\le L/2\), proving (9).

If the full mean is \(X\) and the contribution from two good embeddings is \(G\), (8) and (9) give \(X\le G+X/2+\eta^2k\).
The sum inequality of C939 v3 gives \(G\le4Q\) by dropping one indicator in each term and using the marginal laws.
Uniform independent \(\sigma,\gamma\) give uniform independent \(\sigma,\sigma\gamma\) by a bijection.
Monotonicity in \(t\) now gives (10).

Write \(W=1+V\).
On the good set \(tA_\sigma\le e^{1016W}\), so (7) bounds the sum of the normalized expectations of \(Q\) by \(C_0e^{1016W}\) for an absolute \(C_0\ge1\).
Choosing \(C_1\ge1016+\log(10C_0/\eta^2)\) suffices for every collection of the stated cardinality.
The resulting size can depend on the laws and the collection and is chosen before sampling.
Markov's inequality gives \(Q\le\eta^2 k\) with probability at least \(9/10\).
For every such sample the fraction with \(q(\mathcal F^\sigma)>\eta k\) is at most \(1/16+\eta<1/2\), and (10) is at most \(10\eta^2 k<\eta k\).
The sample preserves (1) entrywise and has exactly \(4k\) rows, the allowed endpoint in C939 v3.
Its conclusion is precisely the strict distance and nonzero ternary vector in (4).

### The phase estimate and the periodic specialization

For each fixed nonzero \(x\), conditioning on all but one position with \(x_l=\pm1\) leaves that position distributed as \(v\), including outcomes equal to previously sampled indices.
The fixed phases times \(\sqrt{u_i}\) form a unit vector.
The remaining weighted sum of squares is obtained from the transpose for the positive sign and the adjoint for the negative sign.
Both have norm \(\delta\), giving the tail \(64\delta^2\) at \(1/8\).
Conditional on the columns, the nonnegative function \(1+\Re e(\sum_l x_l R_{i j_l})\) has row mean at most \(9/8\) on the complementary event and exceeds \(1+\cos(\pi/8)\) at distance below \(1/16\).
The ratio is below \(3/5\).
Independence of the \(4k\) draws and the union bound over at most \(3^k\) vectors give (11), including coincident row outcomes.

For \(k\ge1\), \((3(3/5)^4)^k\le243/625<2/5\).
At the size from (4) this yields \(\delta^2\ge1/(128\cdot3^k)\).
With the first \(n\) sizes we have \(k\le2^{n-1}\) and \(n-1\le e^{C_1W}\).
Consequently \(\log(1/\delta)\le(\log128+2^{n-1}\log3)/2\) fits (3) after an absolute increase of the constant since \(W\ge1\).

For a nonzero Fourier coefficient \(b_\chi\) use the row phase \((b_\chi/|b_\chi|)\chi(a_i)\) and column phase \(\overline{\chi(b_j)}\), each with modulus factor \(\sqrt{|b_\chi|}\).
Zero coefficients contribute zero coordinates.
Fourier inversion yields (2) with the product of norms equal to the sum of the coefficient moduli for arbitrary nonempty lists.
On the full uniform group the matrix entries carry \(1/m\), and column reversal gives convolution with character eigenvalues \(\widehat{e(r)}(\chi)\).
The common change from Euclidean to probability norms leaves the operator norm unchanged.

### Orbit count, periods and growth

Frobenius fixes the sum and the Vandermonde system for a period \(h\) forces \(a_z(z^h-1)=0\) for each \(z\).
The nonzero coefficients therefore give least period \(T\), also for the phase since \(e_p\) is injective on the prime field.
The pairing in C992 v11 is nondegenerate by the same Vandermonde determinant on the orbit vectors.
Each Frobenius orbit of length \(h\) supplies \(h\) dimensions over the prime field.

For the zero set \(I\) of the selected sums, the difference of the two indices is fixed modulo \(M_I\) whenever compatible.
Off \(I\) the inverse sum recovers the product, giving at most two choices per coordinate for a third index, and the full vector determines the fourth.
The inequality \(M_I M_{I^c}\ge T\) gives at most \(3^lT^2\) quadruples after summation, including characteristic two, repeated orders and \(T=1\).
Orthogonality contributes \(p^{r_0}\), the four normalized sums contribute \(T^{-4}\), and the nonzero coefficient vector has \(T\) distinct translates of equal Fourier modulus.
This gives the fourth power bound used in (12).
Only the orbit estimate of C992 v11 enters this deduction.
Pullback to any multiple \(m\) kills the characters nontrivial on the kernel and preserves every other coefficient with the original normalization, even for \(p\mid m\).
This concerns the phase, while the lift may have additional frequencies.
Taking logarithms yields the one-sided upper bound \(4\log(1/\delta)\) for the left side of (12), and the factor four is absorbed in (3).

Under inversion closure one may choose \(l\le\omega(T)\).
The product of \(l\) distinct prime divisors is at least \((l+1)!\), giving \(l=o(\log T)\) also along sequences with bounded \(l\).
The period hypothesis gives \(3\log T-r_0\log p\ge (9\epsilon/(1+3\epsilon))\log T\).
Eventually (12) bounds \(c_\epsilon\log T\) from above for some \(c_\epsilon>0\).
Two logarithms give \(C(1+V)\ge\log\log(c_\epsilon\log T)=\log\log\log T+o(1)\), proving (13).

### Trace lifts and the meaning of the grid norm

C933 v35 compares against all integer polynomials through degree \(d\) using total natural log measure including the leading coefficient.
Finiteness at bounded degree forces \(d\to\infty\), and strict improvement and the small measure give irreducible units, eventually reciprocal by Smyth's strict threshold.
Reduction counts multiplicities modulo \(p\) and preserves inversion and Frobenius on the visible set.
For the lift, \((E_j-t_j)/p\) is integral and \((t_j-\widetilde s_j)/p\) is a rational integer, giving the required congruence at every index.

In C992 v10 (17) the letter \(r\) counts the \(r_0\) visible roots of v4.
If there are \(b\) distinct roots in all, the derivative multiplication matrix has nullity at least \(d-b\) modulo \(p\), giving \(p^{d-b}\mid\Delta(P)\), and \(b-r_0\le d/p\).
Hence
\[
 \log d-d^{-1}\log\Delta(P)
 \le \log(d/p)+r_0\log p/d+(\log p)/p .
\]
The left side tends to infinity by C933 v233 (1) and the two terms outside \(r_0\log p/d\) are bounded above for \(p\ge cd\).
Thus visibility is eventually nonempty and the assumed least period gives \(\log T/d\to\infty\).
In particular \(\log\log\log T\ge\log\log d\) eventually, proving (14).

The period called \(T\) in C992 v10 is the chosen \(m\) here and is prime to \(p\) in that lift setup.
At \(\chi_\xi(j)=\xi^j\) the coefficient of \(\sigma(E_j/p)\) is \(E^\sigma(\xi^{-1})/(pm)\).
Extensions of embeddings occur equally often and permute the grid, preserving the mean logarithm.
On the full grid of v10 this is the norm formula for \(V_E\) since \(\gamma_\xi=E(\xi^{-1})\).
For partial support the Fourier norm still sums the absolute values of the original grid evaluations divided by \(pm\), with zeros included.
The reduced numerator values on smaller support carry separate derivative factors.
The comparison \(H_E\le\log 4+4V_E\) gives no lower bound for \(H_E\) from (14).

### Evidence and limits

I checked the selected decisions and relevant bindings of [R2936](Yin_R_G2936_v1.md#finding), [R2873](Yin_R_G2873_v1.md#finding), [R2871](Yin_R_G2871_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding) and [R2817](Yin_R_G2817_v1.md#finding).
The corresponding mathematical bodies before the assessment histories with a single terminal newline reproduce their reviewed hashes, using the rechecked hash for C992 v11.
I also checked the modular determinant step against [R562 v1281](Yin_R_G0562_v1281.md#finding).
I used the local source records at the scopes below without reauditing the external proofs or the entire earlier Claim chains.
The argument supplies no existence assertion for primes satisfying the growth hypothesis.
This is an intermediate proof review and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C939 v4 origin](../../claims/Yin_C_G0939_v4.md#origin) | I checked the comparison with the degree factor in C992 v11. |
| [Finding](#finding) | [C939 v4 statement](../../claims/Yin_C_G0939_v4.md#statement) | I checked (1)–(4) for arbitrary finite probability spaces, zero weights, all embeddings and any prescribed collection of sizes. |
| [Finding](#finding) | [C939 v4 scales](../../claims/Yin_C_G0939_v4.md#scales) | I checked (5)–(7), repeated labels, rectangular dimensions and the uniform dyadic sum. |
| [Finding](#finding) | [C939 v4 exceptional](../../claims/Yin_C_G0939_v4.md#exceptional) | I checked (8)–(10) for every fixed sample and group element, including rank zero and correlated exceptional sets. |
| [Finding](#finding) | [C939 v4 sampling](../../claims/Yin_C_G0939_v4.md#sampling) | I checked the selection of one size, both embedding thresholds and the application of the signed relation. |
| [Finding](#finding) | [C939 v4 phase](../../claims/Yin_C_G0939_v4.md#phase) | I checked the conditional norm estimate, the row probability, (11) and the inversion yielding (3). |
| [Finding](#finding) | [C939 v4 periodic](../../claims/Yin_C_G0939_v4.md#periodic) | I checked the Hilbert space factors and the uniform convolution norm. |
| [Finding](#finding) | [C939 v4 traces](../../claims/Yin_C_G0939_v4.md#traces) | I checked (12)–(14), the least period, all permitted multiples, the growth constants and the limitation on the circle integral. |
| [Finding](#finding) | [C939 v3 statement](../../claims/Yin_C_G0939_v3.md#statement) | I checked the two embedding hypotheses, row endpoint and strict conclusion with the stated value of \(\eta\). |
| [Finding](#finding) | [C939 v3 graphs](../../claims/Yin_C_G0939_v3.md#graphs) | I checked the minor expansion, sum inequality and maximal minor estimate used in (6), (8) and (10). |
| [Finding](#finding) | [C939 v3 height](../../claims/Yin_C_G0939_v3.md#height) | I checked that finiteness is used separately in each fixed field. |
| [Finding](#finding) | [C939 v3 choice](../../claims/Yin_C_G0939_v3.md#choice) | I checked the Galois descent and the independent embedding average in the subspace bound. |
| [Finding](#finding) | [C939 v3 residues](../../claims/Yin_C_G0939_v3.md#residues) | I checked how integrality of the difference from the rational matrix controls the lattice volume. |
| [Finding](#finding) | [C939 v3 volume](../../claims/Yin_C_G0939_v3.md#volume) | I checked the box widths and the Gaussian comparison at four rows per column. |
| [Finding](#finding) | [C992 v11 statement](../../claims/Yin_C_G0992_v11.md#statement) | I checked the data, least period and distinction between the fourth moment estimate and the comparison involving the field degree. |
| [Finding](#finding) | [C992 v11 energy](../../claims/Yin_C_G0992_v11.md#energy) | I checked the zero sets, inverse coordinates, translation multiplicity and fourth moment for the phase with multiplier one. |
| [Finding](#finding) | [C992 v10 statement](../../claims/Yin_C_G0992_v10.md#statement) | I checked the allowed period, trace lift congruence, full grid definition and normalization of the weights. |
| [Finding](#finding) | [C992 v10 period](../../claims/Yin_C_G0992_v10.md#period) | I checked trace reduction and the least period with multiplicities reduced modulo the prime. |
| [Finding](#finding) | [C992 v10 loss](../../claims/Yin_C_G0992_v10.md#loss) | I checked the visible count and uniform divergence in (17) for primes at least a fixed positive multiple of the degree. |
| [Finding](#finding) | [C992 v10 circle](../../claims/Yin_C_G0992_v10.md#circle) | I checked the full grid coefficients and direction of (10) at the circle integral. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum in (9), degree growth, unit condition and eventual reciprocity. |
| [Finding](#finding) | [C933 v233 statement](../../claims/Yin_C_G0933_v233.md#statement) | I checked applicability of the discriminant deficit in (1) to the irreducible units in (17). |
| [Finding](#finding) | [C904 v2 modular](../../claims/Yin_C_G0904_v2.md#modular) | I checked the nullity and determinant divisibility argument used in (17). |
| [Finding](#finding) | [San20 convention](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the probability transform and unweighted dual sum in the recorded arXiv v5 convention. |
| [Finding](#finding) | [Kni14 convention](../literature/Kni14/readme.md#edition) | I checked the conjugation needed for the Hermitian all-minors formula in C939 v3. |
| [Finding](#finding) | [BGH21 convention](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal exponents and absolute norm used for the height in C939 v3. |
| [Finding](#finding) | [Mil22 convention](../literature/Mil22/readme.md#finite-fields) | I checked the finite field sizes and Frobenius action for the orbit count. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic measure used for the records. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the reciprocity step. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the retained scope of the published theorem inspection. |
| [Finding](#finding) | [Hay59 convention](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen convention with boundary zeros for the upper comparison in C992 v10. |
