---
author: Yin
---

# Independent review of ordered quadratic sums and simultaneous integer correlations

## Finding

At 2026-12-30T12:12 UTC an isolated Codex agent for Sheng Yin reviewed the entire working [C1001 v1](../../claims/Yin_C_G1001_v1.md#statement) with SHA-256 `E3A52F06AFA782B27C6BEF722E87E8D3502D5D8F7B06639B4A102389F470FB71`.
The reviewer had no part in developing the proof.
I formed my initial findings from the candidate and the mathematical inputs with assessment history withheld, then checked the relevant fixed decisions, source evidence and prior findings at the interfaces below.
I received no earlier verdict on this candidate or author defense.

I found no mathematical gap in (1)–(6), the two finite examples or the stated limits of the argument.
The [common contract](../../tasks/Yin_T_G0002_v1.md#contract) fixes the unrestricted question for context.
This finding covers the intermediate claim only.

### The ordered sum and the integral coordinates

In C281 the centered binary sums have radius at most \(A/2\) at a root \(\beta\), where \(A=n\max(1,|\beta|)^{n-1}\).
Half-open cells of width one on the real line and \(1/\sqrt2\) on each complex axis force every conjugate of a difference within one cell to have modulus below one.
The integer norm excludes a nonzero difference.
The counts \(A+2\le4A\) and \((\sqrt2 A+2)^2\le(4A)^2\) give the support bound with two embeddings per complex place.
The affine change from bits to signs is injective on endpoints, so the sum of squared endpoint masses gives (1).
Monic division gives the integral quotient on every return and forces \(Q=0\) when \(n=d\).

In the matrix product the first step at \(j\) precedes the second at \(i\), giving \(\alpha^{-j}\alpha^i\).
The diagonal in \(W(\alpha^{-1})U(\alpha)\) vanishes termwise, leaving \(B(W,U)+\iota B(U,W)=0\).
Expanding at \(x=U+W\) and \(y=U-W\) therefore gives exactly \(2(B-\iota B)\).
At a fixed \(j\), a translate \(X^sP\) gives a full vanishing sum for \(s>j\), an empty sum for \(s+d\le j\), and \(b_{j-s}\) otherwise.
The list \((-1,b_{d-1},\ldots,b_1)\) has triangular change of basis with determinant \(-1\) from the power basis of \(O\).
The equation \(P(\alpha^{-1})=0\) and reciprocity give \(\iota b_h=-p_h-b_{d-h}\), so \(c_0\) cancels, the middle coefficient in (8) is \(2c_g\), and symmetry of the \(p_h\) kills the scalar when the other coefficients vanish.
This also covers \(g=1\).

More explicitly, \(a+\sum_{h=1}^{d-1}t_h b_h\) with integral coordinates is anti-invariant exactly when
\[
 t_h=t_{d-h},\qquad 2a=2\sum_{1\le h<g}p_h t_h+p_g t_g.
\]
Thus the paired basis elements are \(b_h+b_{d-h}+p_h\) for \(1\le h<g\).
The last element is \(b_g+p_g/2\) for even \(p_g\) and \(2b_g+p_g\) for odd \(p_g\).
For \(Z\) the coordinates in the original order are \(t_h=(c_h+c_{d-h})/2\) for \(1\le h<g\), and \(t_g=c_g\).
Indeed the full shifted support lies in the word even for \(h=d\), so reduction modulo two subtracts \([X^h]W(X)Q(X^{-1})\) from \(Q(1)\).
This coefficient is symmetric about \(g\), and at \(g\) only \(p_g\sum q_i^2\) survives modulo two.
Hence the paired sums and \(p_gc_g\) are even, proving that division of the ordered difference by four lands in this lattice.
For odd \(p_g\) parity is automatic.
For even \(p_g\) it requires \(Q(1)\) even, since \(c_g\equiv(1-p_g)Q(1)\pmod2\).
The bit words have identical remainders by minimality of \(P\), so \(Q=A_x-A_y\).
Given a particular common endpoint the words are independent and identically distributed on its fiber, so the parity collision probability is \(r^2+(1-r)^2\ge1/2\) for its parity mass \(r\).
Averaging with the conditional endpoint weights proves the claim about \(\rho_1\).

### Conditional moments, packing and the holes

The event \(\mathcal E\) depends on \(W\) alone.
Given \(W\), precisely the holes carry independent signs.
The unconditioned digits of \(W\) are independent with masses \(1/4,1/2,1/4\), so forcing two zeros gives \(a_{ij}=p(\{i,j\})/(4p(\varnothing))\).
At zero tilt the Fourier factors lie in \([0,1]\), proving \(1/4\le a_{ij}\le1\) by deletion and the probability interpretation.
In the C419 product the absolute value of each factor adds \(\sinh^2(tu_i/2)\) to its zero-tilt value.
Comparing quadratic coefficients for a fixed real form gives the factor \(1/2\) in the second moment since each single deletion has coefficient \(u_i^2/4\) and sign reversal removes the linear term.
Adding the real and imaginary estimates, omitting \(j\), then forcing \(W_j=0\) supplies the other factor \(1/2\) before division by \(p(\varnothing)\).
This proves (10) even for an empty remaining sum.

At a hole the identity \(\beta^jW(\beta^{-1})=0\) replaces the subtracted tail by the sum over \(i<j\) with a plus sign in \(2Z(\beta)\).
Inverting exterior roots gives coefficient moduli \(r_\beta^{|i-j|}\).
Averaging the signs first removes cross terms between distinct holes, leaving the ordered pairs in \(T_\beta/4\).
All \(T_\beta\) are positive since \(n\ge2\).
The anti-invariant space has real dimension \(g\) by the displayed coordinates, also agreeing with the quadratic extension over the fixed trace field since \(\alpha\ne\alpha^{-1}\).
For a nonzero difference of values of \(Z\) the product of squared absolute values over all embeddings is the square of a nonzero integer norm.
The arithmetic and geometric mean inequality therefore bounds the weighted squared norm below by \((\prod T_\beta)^{-1/d}=L^{-2}\).
Its conditional expectation at \(Z\) is at most \(1/4\), placing at least half the mass within radius \(1/\sqrt2\).
Open balls of radius \(1/(2L)\) give the stated volume ratio \((1+\sqrt2 L)^g\).
On each endpoint fiber Cauchy–Schwarz bounds any translated inner product of the law of \(R/4\) by its squared norm.
Zero remains a largest difference atom under mixing, which gives (3) and \(\rho_m\ge\rho_\infty\) by inclusion.
The bound \(T_\beta\le n(n-1)\) also gives the weaker stated constant.

For \(n=d^2\) and \(\mu\to0^+\) the conditioning cost in the exponent is at most \(d\log(4n)+(n-1)\mu=o(n)\).
The fair-bit moment bound at \(t=\pm4\epsilon\) gives the two-sided tail \(2e^{-2\epsilon^2 n}\) before conditioning.
Dividing by the return probability proves conditional convergence of \(H/n\) to \(1/2\).
Since \(H/n\le1\), this gives the conditional factorial moment \((1/4+o(1))n^2\), bounding every \(T_\beta\) and giving equality there for circle roots.
Reciprocity gives \(\max\ell_\beta\le\mu\) and \(\sum\ell_\beta=2\mu\).
For \(n\ge4\) and \(\ell_\beta\le1/4\) the cutoff before flooring in (12) is at least one, so at least half that many terms remain, each at least \(ne^{-1}/2\) before the pair weights.
The geometric sum gives the upper estimate \(n/(2\ell_\beta)\) for positive \(\ell_\beta\), while the trivial bound \(n^2\) covers small or zero \(\ell_\beta\).
Taking the \(1/(2d)\) power of the product proves (5), and the arithmetic mean of \(1+n\ell_\beta\) gives (13).
With one exterior root the two off-circle factors change the logarithm of \(L/n\) by only \(O(\log n/d)\).

### Simultaneous control of the moduli

The formal extension before conditioning is valid modulo every \(m\) because \(p_0=1\).
The paired exponents of \(F_t\) leave its first nonzero term \(t_bX^b\) unchanged in \(F_t/P\), including \(b=g\).
Given \(\mathcal F_{j-b-1}\), translation of \(t_bW_{j-b}\) leaves its largest atom at most \(1/2\), including the merger of the two outer atoms for additive order two.
All earlier indicators are measurable there, so the one-step bound \(3/4\) for the conditional mean of \(2^{-Y_j}\) gives \(\mathbb E2^{-S}\le(3/4)^N\).
At the second step \(Y_j\) is known at \(\mathcal F_{j-1}\) because \(b\ge1\).
For \(Y_j=1\) the conditional factor is \((4/3)(1/2+1/4)=1\), and for \(Y_j=0\) it is one as well.
Applying Markov’s inequality to \(2^{-S}\) on \(S<N/4\) and to \((4/3)^S2^{-D}\) on \(S\ge N/4, D<N/16\) gives respective bounds \(e^{-\lambda N}\) and \(e^{-\lambda N/4}\) with \(\lambda=\log(4/3)-(\log2)/4>0\).
Thus \(N\ge n/2\) gives \(D\ge n/32\) outside these failures.
The union cost \((64n)^{g+1}\) and the reciprocal return probability both have logarithm \(o(n)\).
This proves (14) with an absolute exponential rate and uses no independence after conditioning on a return.

For \(k=128g\) draws with replacement, (14) at \(p\mid m\) gives a rank increase with conditional probability at least \(\delta=1/32\) before full rank.
Counting subsequent draws as successes bounds the failure probability by \(2^g e^{-k\delta/2}=2^g e^{-2g}\) per prime.
The union over at most \(\log_2(64n)\) primes costs less than \(1/4\) eventually.
A nonzero kernel modulo \(m\) would contain an element of order \(p\), of the form \((m/p)t'\), contradicting injectivity modulo \(p\) by cancellation.
This includes repeated prime factors.
For each fixed \(t\) with \(B_m(t)\le u\), the sampled squared sum has mean at most \(ku\).
Markov’s inequality and the union bound give probability at least \(1/2\) of both injectivity and a sum at most \(4ku\), with zero sum automatic for \(u=0\).
On an injective sample distinct frequencies give distinct centered integer vectors.
Each vector in the ball has weight at least \(e^{-4k}\), and the one-dimensional Gaussian sum is at most \(1+2(1+e^{-1})\sqrt{1+u}\le4\sqrt{1+u}\).
Averaging proves (15).

Given \(W\) on a return, any odd coordinate of \(V\mathbf1\) rules out all the congruences.
Otherwise division by two gives exactly the target \(V\mathbf1/2\) modulo \(m\) for the independent bits.
Averaging each bit gives \((1+e_m(t\cdot v_j))/2\), and the factor \(m^g\) cancels the Fourier normalization.
Combining both parity cases leaves the indicator of evenness as the main term.
For centered representatives the sine chord bound gives \(|\cos(\pi x)|\le e^{-2x^2}\) on \(|x|\le1/2\), yielding (16).
The direct count suffices when \(m^2g\log(2m)=o(n)\), which eventually implies the stated cutoff.
For \(2^l\delta\le B_m(t)<2^{l+1}\delta\), (15) and \(1+2^{l+1}\delta\le2^{l+1}\) bound the logarithm of each nonempty group size by
\[
 \log 2+128g\bigl(4+\log4+(l+1)(\log2)/2\bigr)
 \le 1024g\,2^l .
\]
Since \(\delta n/m^2\ge2048g\), the exponent remaining after this cost is at most \(-\delta 2^l n/m^2\).
Summing by \(2^l\ge l+1\) gives \(O(e^{-\delta n/m^2})\) with an absolute constant.
Even multiplied by \(m^g\), the exceptional probability is exponentially small in \(n\) uniformly over the allowed moduli.
Averaging thus yields (4) with center \(\rho_1\), including the identity for \(m=1\).

### The two certificates and successive lifts

For \(n=16\) I multiplied the displayed polynomials and reconstructed all seven columns in the stated order.
The row sums are \((0,2,2,-2,2)\) and the absolute row sums are \((4,6,4,4,4)\).
The columns \(14,13,6,5,7\) have successive new coordinates \(1,2,3,5,4\) over the binary field, giving four solutions for the bits modulo two.
The absolute sums force any solution modulo eight to be exact.
Row four then forces \(U_7=U_8=-U_{10}\), rows five and three give \(U_5=U_6=U_8\), and row two requires \(3U_8+U_{13}=0\).
For \(n=11\) both columns equal the second coordinate vector, so opposite signs work and the highest lag is \(W_{10}W_0=1\).
As a cross-check I enumerated all \(128\) and \(4\) choices respectively, comparing \(VU_J=0\) with equality of the two ordered sums reduced by monic division modulo \(P\).
They agreed throughout, with respective counts \((4,0,0)\) and \((2,2,2)\) for modulus four, modulus eight and equality.
In C933 v93 a single label with weight one gives exactly \(W(X)W(X^{-1})\), and reversal after clearing the negative powers gives a triangular map with diagonal one when divisibility holds.
Only this algebraic comparison enters here.

Nesting on the same pair of words and (3) justify every conditional ratio.
The sum telescopes to \(g\log m_*+\log\rho_{m_*}-\log(m_0^g\rho_{m_0})\).
By (4) the last logarithm before subtraction has uniform upper bound \(\log(1+o(1))\), and (3) gives (6) without using (4) at \(m_*\).
The largest power of two at most \(d^{1/3}\) is eventually within the cutoff, and \(32n\ge8(1+\sqrt2 L)\).
For the alternative first power at least the required threshold, (13) gives \(L/\sqrt{n/g}\to\infty\), while \(L\le n\) keeps the number of steps \(O(\log n)\).
The total lower bound \(g\log8-\log2-o(1)\) therefore forces a factor of at least \(\exp(cg/\log n)\) at some step.

### Source evidence and the remaining implication

I found the recorded sources adequate for the uses above and below.
Den09 U001 supports the total natural logarithm from arXiv v1, §1, pages 1–2, including the leading coefficient and multiplicities.
The questioned normalized height sentence plays no role.
I checked the cell and digit calculations against the scoped findings in [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) and [R639](Yin_R_G0639_v1.md#isolated-conditional-gaussian-whole-finding), and the reversal against [R2045](Yin_R_G2045_v1.md#finding).
The polynomial in C904 v248 supplies only coefficients, so the certificates require no result on its prime differences.

In C933 v35 the bound \(2\binom ji\) on each coefficient at \(M\le2\) gives attainment at bounded degree.
Failure of the gap therefore forces infinitely many strict decreases to zero.
Below \(\log2\), the leading coefficient and nonzero constant have modulus one, a zero root is removable, and a proper factorization supplies a lower-degree positive competitor by additivity.
After changing sign the irreducible minimizer meets Smyth's strict threshold eventually, since \(e^\mu<\theta_0\) and its roots exclude zero and one.
The published theorem recorded in Smy71 U001 gives exact reciprocity, and the absence of either fixed point of inversion makes the degree even.
The source inspection confines the constant-function qualification to an unused endpoint.
For \(K=\mathbb Q(\alpha)\) and \(F=\mathbb Q(\alpha^k)\), extensions of a fixed embedding of \(F\) have the same modulus on \(\alpha\).
Thus the unit \(\gamma=N_{K/F}\alpha\) satisfies \(m(P)=[F:\mathbb Q(\gamma)]m(\gamma)\).
If \(F\ne K\) this contradicts the strict record even if the two measures agree.
These checks agree with the descent passages of [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) and [R1890](Yin_R_G1890_v1.md#finding).

For the rational comparison I used only the denominator and irreducibility in C984 v5, also checked in [R2710](Yin_R_G2710_v1.md#finding).
The constant numerator condition leaves a nonzero trace polynomial modulo \(p\) after clearing \(p^{\lceil d^9\rceil}\).
Its highest surviving trace power gives a unique highest power after the reciprocal substitution, proving primitivity since only \(p\) divides the leading coefficient.
At the specified other primes the distinct reductions identify the Frobenius permutations by the decomposition group surjection of The26b U001, Tag 09ED, for the finite Galois splitting field.
The cycle on pairs and the single inversion already imply transitivity on roots.
Hence a root has a nonmonic primitive minimal polynomial and cannot annihilate a nonzero ternary word with unit leading coefficient.
Only the diagonal returns there, with probability \(2^{-n}\).
The comparison requires none of the simultaneous norm estimates.
I used the local source inspections at these precise interfaces and did not re-audit the external originals.

On the proposed shrinking integral records the diagonal contributes \(2^{-n}/\Pr(\mathcal E)=\exp(-n\log2+o(n))\), negligible beside (3) since \(g\log n=o(n)\).
The proposed upper bound \(g\log2\) along the specified subsequences would contradict (6).
The proof leaves open how strict minimality could yield this control beyond (4).
An earlier congruence can constrain the signs, and \(n/m^2\) tends to zero at \(m\asymp n\).
The finite obstruction concerns one word.
Neither a uniform positive gap nor a sequence of positive measures tending to zero follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison of the two quotients](../../claims/Yin_C_G1001_v1.md#origin) | The opening comparison separates the word quotient from the quotient of a cleared correlation. |
| [Finding](#finding) | [Conditional probabilities](../../claims/Yin_C_G1001_v1.md#statement) | I checked the finite hypotheses, zero extension, laws, normalizations and all quantifiers of (1)–(6). |
| [Finding](#finding) | [Endpoint and ordered sum](../../claims/Yin_C_G1001_v1.md#endpoints) | I checked the support count, monic division, matrix order and sign in (7). |
| [Finding](#finding) | [Basis of the order](../../claims/Yin_C_G1001_v1.md#basis) | I checked triangularity, the summation limits and every coefficient of (8), including the middle one. |
| [Finding](#finding) | [Divisibility and parity](../../claims/Yin_C_G1001_v1.md#parity) | I checked (9), integrality after division by four and the conditional parity probability. |
| [Finding](#finding) | [Conditional second moment](../../claims/Yin_C_G1001_v1.md#moment) | I checked both deletion factors, the complex estimate and the sum over ordered pairs in (10)–(11). |
| [Finding](#finding) | [Counting integral differences](../../claims/Yin_C_G1001_v1.md#packing) | I checked the real dimension, weighted separation, volume ratio and maximal conditional atom. |
| [Finding](#finding) | [Root moduli](../../claims/Yin_C_G1001_v1.md#radii) | I checked the conditional hole count, geometric sums, product bounds and single exterior root case. |
| [Finding](#finding) | [Detection at the holes](../../claims/Yin_C_G1001_v1.md#holes) | I checked the first nonzero coefficient, both conditioning steps and simultaneous error in (14). |
| [Finding](#finding) | [Small residues](../../claims/Yin_C_G1001_v1.md#frequencies) | I checked sampling with replacement, injectivity modulo each composite and the lattice count in (15). |
| [Finding](#finding) | [Simultaneous congruences](../../claims/Yin_C_G1001_v1.md#uniform) | I checked the parity restriction, Fourier expansion, group sizes and error in (4) and (16). |
| [Finding](#finding) | [Finite examples](../../claims/Yin_C_G1001_v1.md#witness) | I checked both products, all sign choices, the rank and the exact incompatibility or equality claimed. |
| [Finding](#finding) | [Dyadic accumulation](../../claims/Yin_C_G1001_v1.md#lifts) | I checked nesting, telescoping, scale choices and the lower bound for one step. |
| [Finding](#finding) | [Scope of the upper bound](../../claims/Yin_C_G1001_v1.md#limits) | I checked the application to records, the diagonal mass, the rational comparison and the open implication. |
| [Finding](#finding) | [Den09 U001](../../audits/literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1 gives the total one-variable logarithm with multiplicities and leading coefficient. |
| [Finding](#finding) | [C281 v1 (1)](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | The real and complex cell bounds apply to all binary endpoints at the original degree. |
| [Finding](#finding) | [C419 v1 §1](../../claims/Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments) | The unconditioned digit product gives the deletion expansion at the zero endpoint. |
| [Finding](#finding) | [C933 v93 correlation](../../claims/Yin_C_G0933_v93.md#statement) | The single label with scalar weight one gives the ordinary Laurent correlation. |
| [Finding](#finding) | [C933 v93 (9)](../../claims/Yin_C_G0933_v93.md#cofactor) | Reversal on divisibility gives the triangular comparison for a terminal interval. |
| [Finding](#finding) | [C904 v248 coefficients](../../claims/Yin_C_G0904_v248.md#statement) | I used only the degree-ten polynomial in the two finite examples. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima over all integer polynomials and the resulting power degrees. |
| [Finding](#finding) | [Smy71 U001 theorem](../../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on printed page 169 applies to the monic irreducible minimizers. |
| [Finding](#finding) | [Smy71 U001 inspection](../../audits/literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published source inspection and the endpoint qualification. |
| [Finding](#finding) | [C231 v1 (17)–(19)](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | The relative norm preserves positivity with the indicated multiplicity in the record argument. |
| [Finding](#finding) | [C984 v5 rational examples](../../claims/Yin_C_G0984_v5.md#statement) | I checked the irreducibility and exact denominator hypotheses used to exclude nonzero ternary returns. |
| [Finding](#finding) | [C984 v5 denominator](../../claims/Yin_C_G0984_v5.md#approximation) | I checked primitivity after clearing the denominator by reduction at its prime. |
| [Finding](#finding) | [C984 v5 irreducibility](../../claims/Yin_C_G0984_v5.md#group) | The specified reductions give transitivity on the roots of the rational polynomial. |
| [Finding](#finding) | [The26b U001](../../audits/literature/The26b/Yin_U001.md#the26b-u001) | The residue Frobenius lift in C984 v5 uses surjectivity for a finite Galois splitting field. |
