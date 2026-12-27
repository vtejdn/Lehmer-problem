---
author: Yin
---

# Independent review of the entropy comparison for changed integral controls

## Finding

At 2026-12-27T06:19 UTC I found no mathematical gap in the full argument of [C319 v5](../../claims/Yin_C_G0319_v5.md#statement).
The comparison (3) holds along the stated sequences for arbitrary \(L\ge d\), real isomorphisms \(D\) onto \(E_0\) and nonzero integral rows \(\ell\).
I also checked the realization, entropy allowance and lower estimate for integral \(Y\) with \(D=\pi_0Y\).
The conclusion concerns the specified estimates with a fixed bound on the number of expanding roots.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the assignment, original objective, startup facts, review questions, fixed digest and notice that v3 and v4 had been adopted.
I reviewed the entire working file `mathematics/claims/Yin_C_G0319_v5.md`, 24,634 bytes with SHA-256 `BE2D588EB3D346B5634B21A3AA984FFF752CE189AEFAD54BBE501650D01F487C`.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories and selectors excluded.
I then checked the relevant decisions, source evidence, earlier findings and bindings.
A decision lookup at that stage also displayed surrounding sections of the cited files.
I used only the passages relevant to the interfaces below and received no proof-development dialogue or author defense.

### Hypotheses and the change of controls

Each product of a subset of the roots has modulus at most \(e^\mu\), giving the stated coefficient bound and excluding a bounded-degree subsequence.
The monic irreducible polynomial is the minimal polynomial of each root, and the unit constant term and positive measure exclude zero and one.
I accept Smyth's theorem on printed page 169 of the 1971 edition from the local Smy71 inspection.
Its product is \(e^\mu\), eventually strictly below the specified cubic root, so reversal pairs every expanding root with its inverse and \(r=d-2\nu\).
The coefficient lemma qualification in that inspection concerns an endpoint unused in the theorem.
I did not reopen the publication or re-audit its proof.

The companion matrix is unimodular, and the distinct eigenvectors give real spectral summands by conjugate pairing.
The leading ones of \(T^i b\) make the reversed column matrix \(\mathcal B\) lower triangular with unit diagonal.
Thus \(N\) is integral and digit \(i\), indexed from zero in the last \(d\) places, has \(d-1-i\) further steps after injection.
Its column in the next boundary state is \(T^{d-1-i}b\), giving \(\mathcal B N c_k=Yc_k\).
In \(D\)-coordinates the new central boundary is \(Q\xi_k+\eta_k+g_k+c_k^+\) for the plus copy, which equals \(\xi_{k+1}+Q^{-1}\eta_{k+1}\) by (5).

Conditional on the entire input and on \(\xi_k,\eta_{k+1}\), the forward map translates the uniform vector \(\eta_k\) modulo the cube to give \(\xi_{k+1}\).
Consequently \(\xi_k,\xi_{k+1},\eta_{k+1}\) have product uniform law given the input, and the reverse congruence recovers the unique representative of \(\eta_k\).
This uses no integral action of \(Q\) on a torus.
Replacing a reverse step and its initial law by the equal adjacent forward law gives the claimed finite interval laws by iteration and restriction.
Each boundary pair is independent of the input, while the joint law of successive pairs can depend on it.
The construction is invariant under block shifts.

At fixed data (5) has bounded first moments uniformly in \(k\), and multiplication by the fixed \(N\) preserves finiteness.
The sum of expected norms of the hyperbolic terms is finite by exponential decay, and \(G_h-TG_{h-1}\) vanishes except at zero where it equals \(b_-+b_+\).
The central recursion has only \(L\) steps from a bounded boundary.
Together these facts give integrable solutions of (4) in both copies.
The common uniform shift makes their difference jointly stationary with the input and corrections, since wrapping the shift moves by one block.
Every shift gives the same product input law, and the shift rows and last row of \(T\) give \(P(S)x=W+C\).

### Entropy and the character

In a coordinate of the subtracted equation (5) the four cube terms cost at most \(2+\|Q\|_\infty+\|Q^{-1}\|_\infty\).
The remaining input is centered with variance \((\mu/2)\sum_{0\le h<L}|(F_h)_a|^2\), so its first absolute moment is bounded by the square root in (1).
For a coordinate \(c\), the normalized exponential weights give \(H(c)\le\mathbb E|c|/K+\log(1+2K)\le1+\log(1+2K)\) in nats.
Revealing the shift and then the \(r\) entries of each of at most \(n/L+2\) vectors determines the observed correction block, including its partial end blocks.
This proves (6) by subadditivity as \(n\to\infty\) at fixed data, with no bound needed on the entries of \(N\).

Conditioning on the common shift leaves independent copies with identical laws, giving (7) and the nonnegativity of every summand.
The first central correction acts at \(L-d+1\), so \(j=L-d\) is included even when \(L=d\) and only \(j=0\) remains.
After omission of the hyperbolic corrections the two independent cube integrals produce the two rows in \(J_j\) after taking the squared modulus.
For \(h=j-1-i\) the coefficients on \(h<0\), \(0\le h<j\) and \(h\ge j\) are respectively \(-u_h^+\), \(a_h-u_h^+\) and \(u_h^-\).
Since \(a_h\) is integral, evenness and periodicity give \(T_j\).
The Poisson mean \(\mu/4\) gives the exponent \(-\mu f/2\) after squaring, and absolute convergence of the tails permits bounded convergence of the characters.

For the digits ending just before \(nL\), the smallest exponent \(j-nL\) is nonnegative when \(n\le0\).
For \(n\ge1\) the largest exponent \(j-nL+d-1\) is at most \(-1\).
Thus the same signed projection applies to the whole block and factoring the powers gives exactly \(\Gamma_{j-nL}(Y)c_{n-1}\).
In the expectation of the difference the coordinates of \(c_{n-1}\) are integral and have first absolute moments at most \(K\).
Reducing each coefficient modulo one before the triangle inequality yields (8) with a single \(2\pi K\), even with dependence on the retained terms.
The summable bound justifies passing from finite truncations to the full correction.
Taking the positive part and dropping the remaining nonnegative summands gives (9).

In C319 v3 (2) the input filter is one, \(t=\mu>0\), and \(B\) is nonzero of degree below \(d\).
The preceding joint law meets the stationarity and integrability hypotheses, including the permitted dependence of \(C\).
Division by \(\mu\) gives two copies of \(p_P(\mu)/\mu\) and (6) supplies the remaining term.
The proof of (3) is independent of this estimate.

### Real recovery and the trimmed matrix

An excess of at least \(\delta\) in (3) gives \(W_A/L\ge r(1+\log(1+2K))/(\mu L)+\delta/2\), since the excluded weights total at most \(\delta L/2\).
Consequently (10) holds and \(\tau\ge s\ge\beta\ge1\) eventually by \(r/d\to1\) and \(K\ge2\).
It follows that \(M/d\ge1/\mu\) and \(\mu M\ge d\), so \(p/M\to0\) and \(\mu(p-1)\to\infty\).

The endpoint weights bound the two scaled costs separately by \(2\log(2/\delta)\).
For \(u_h^+\) and \(u_{-h}^-\) the distinct bases occur in conjugation-closed sums with at most \(m_0\) terms and logarithmic moduli in \((0,\mu]\).
The first crossing estimate of v4 allows arbitrary coefficients and collisions in the limit.
In that proof the negative-time Gram bound controls the coordinates in the basis for merging exponents, and negative half-line integrability excludes surviving modes of limiting depth zero.
For a nonzero remaining limit the translated oscillatory integrals go to zero, contradicting finite positive half-line cost.
This gives the supremum assertion by selection of a violating time.
At endpoints \(k-1,-l\) the respective margins \(p-1,p\) cover exactly the needed sides of \([l+p,k-p]\).

The floor gives \(m\le M-2p-d+1\) and \(m>M-2p-2d+1\), hence \(m/M\to1\) and \(n_0+d+m-2\le k-p\).
Each exponential in the error separates in the two indices, so complexification gives real rank at most \(2m_0\).
The entrywise error gives the Frobenius bound in (12).

### Averaging and truncation

For \(|x|\le1/2\) the integrated chord estimate gives \(0\le\operatorname{sinc}(x)\le1-2x^2/3\le(1+x^2)^{-1/2}\).
For \(|x|\ge1/2\) the inequality \(\pi^2x^2\ge1+x^2\) suffices.
Multiplication over both rows bounds \(w_j\) times their combined squared norm by one.
Summing the coordinate variance bounds in (1) gives the other half of (13).

For \(l-d+1\le t\le k\), the extremes of \(v=n_0+h-t\) are \(1-M+p\) and \(p+m+d-2\le M-p-1\).
Thus the negative branch uses \(v+L\) and the other branch uses \(v\), both in \([0,L-1]\).
At each fixed \(t\), the \(m\le L\) consecutive integers give distinct residues even across the cut at zero.
It follows that \(\|C_t\|_F^2\le\sum_{h=0}^{L-1}\|F_h\|_2^2\) with no extra factor of two.
In either branch the exponents in the paired row and column add to \(n_0+i+h\), and \(DD^{-1}\) acts as the identity on the central space.
For fixed \(i\) each \(j\in A\) contributes once at \(t=j-i\), including times in the margins.
The weights therefore sum to one in each row, giving \(Z=\sum_t B_tC_t\).
The squared weights contribute at most \(d\sum_{j\in A}w_j/W_A^2=d/W_A\) to the first sum of squared norms.
There are \(M+d-1\) translations in the other sum.
These checks justify both estimates in (14) for an arbitrary set \(A\).

### Determinant and comparison of constants

The functional on \(\mathbb Q[X]/(P)\) descends by \(P(T)=0\) and is nonzero by invertibility of \(T^{n_0}\), cyclicity of \(b\) and \(\ell\ne0\).
For a class \(c\) with nonzero functional value, every nonzero \(g\) pairs nontrivially with \(g^{-1}c\).
Thus the integral matrix \(H_0\) has determinant of modulus at least one.
Reduction in the column index gives \(H=H_0V^{\mathsf T}\), and \(v_{jd+i}=A_P^{jd}e_i\) for \(0\le i<d\) gives the stacked blocks.
Under a common unitary triangularization of \(A_P^{\mathsf T}\), earlier columns vanish in the new diagonal position in every block.
Orthogonalization preserves those coordinates, giving (15) by multiplication of squared residual lengths.

For a reciprocal pair with expanding logarithm \(\gamma\), reversing the expanding sum leaves the common decreasing sum twice and the factor \(\exp(2(m-d)\gamma)\).
The integral lower bound on each decreasing sum is at least \(q/(1+2\gamma m)\).
With the \(r\) neutral factors this gives \(q^d\) in the numerator and a denominator bounded by \((1+2\mu m)^{2m_0}\) before taking the \(2d\)-th root.
This verifies (16) without any lower bound on \(\gamma/\mu\).

Since \(O=G^{-1/2}H\) and \(G=HH^{\mathsf T}\) is positive definite, \(OO^{\mathsf T}=I_d\) and \(HO^{\mathsf T}=G^{1/2}\).
Thus \(\langle H,O\rangle\) is the sum of the singular values of \(H\) and dominates \(d\det(G)^{1/(2d)}\) by the arithmetic and geometric mean inequality.
For the central part, \(O\) contracts each column of \(C_t^{\mathsf T}\), so Cauchy–Schwarz over the translations gives the first term of (17).
For the error the projection onto its column space gives \(\|\Pi O\|_F^2=\operatorname{rank}(H-Z)\).
Since \(m=qd\), division by \(d\sqrt q=\sqrt{dm}\) leaves at most \(\sqrt{2m_0}\epsilon_M=o(1)\) from this term.
The central term after division is \(K\sqrt{(2/\beta)(r/d)((M+d)/m)}\).
Here \((M+d)/m\to1\) and \(\beta\ge1\), so the coefficient of \(K\) is at most \(\sqrt2+o(1)\).
This leaves room for the additive error within \(2K\) uniformly for \(K\ge2\).

The loss in the exponent divided by \(s\) is at most \(2p/M+3d/M=o(1)\).
The denominator contributes at most \(m_0(\log(1+2d)+\log\tau)/d=o(\tau)\), since \((\log\tau)/\tau\) is bounded for \(\tau\ge1\).
Thus \(s\le\log(2K)+o(\tau)\).
Equation (10) bounds \(1+\log(1+2K)\) by \((d/r)\tau\), so replacing \(r/d\) by one there costs at most \(2m_0\tau/r=o(\tau)\).
The lower bound for \(s\) exceeds \(\log(2K)\) by at least \(1+\delta\tau/2-o(\tau)\), which contradicts the upper bound after division by \(\tau\).
This works for bounded and unbounded \(\tau\), with no growth restriction on \(L\), the row or the conditioning of \(D\).

### Evidence and limits

The mathematical prefixes of v3 and v4 of lengths 22,177 and 17,376 bytes match the SHA-256 digests in R2266 and R2267 respectively.
I checked the selected findings at the character and recovery interfaces and the earlier pairing and Gram arguments at the places adapted here.
The determinant proof in v5 supplies its own nonzero functional and integral lower bound without a periodic point.
I relied on the cited local evidence for the established inputs and made no fresh recursive audit of their auxiliary theorems.

By (9) the full average dominates the interior numerical test even when the loss is set to zero.
If the allowance in (6) is \(o(\mu)\), nonnegativity and (3) force that average to tend to zero.
The result leaves open sharper bounds on the actual entropy rate, direct use of the exact expectation, other boundary laws and an unbounded number of expanding roots.
This intermediate review makes no Claim or Task decision and draws no conclusion on the existence of shrinking sequences.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C319 v5 context](../../claims/Yin_C_G0319_v5.md#origin) | I checked how the original observation test motivates the change of controls. |
| [Finding](#finding) | [C319 v5 statement](../../claims/Yin_C_G0319_v5.md#statement) | I checked the polynomial hypotheses, normalizations, arbitrary coordinates and quantifiers in (1) through (3). |
| [Finding](#finding) | [Control realization](../../claims/Yin_C_G0319_v5.md#controls) | I checked the integral digits, (4) and (5), both transitions, the bilateral law, convergence and stationarity. |
| [Finding](#finding) | [Entropy allowance](../../claims/Yin_C_G0319_v5.md#rate) | I checked the coordinate variance, first moment, coding by the original vectors and fixed-input limit in (6). |
| [Finding](#finding) | [Character estimate](../../claims/Yin_C_G0319_v5.md#interior) | I checked (7) through (9), both endpoints, the signed block contribution and the pressure comparison. |
| [Finding](#finding) | [Real recovery on the interval](../../claims/Yin_C_G0319_v5.md#interval) | I checked the retained mass, both margins, the floor, rank and error bounds in (10) through (12). |
| [Finding](#finding) | [Averaged factorizations](../../claims/Yin_C_G0319_v5.md#average) | I checked (13) and (14), the two branches, distinct indices, row weights and the truncated column norms. |
| [Finding](#finding) | [Integer matrix growth](../../claims/Yin_C_G0319_v5.md#determinant) | I checked nondegeneracy, the remainder matrix, triangularization and all reciprocal factors in (15) and (16). |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_G0319_v5.md#comparison) | I checked (17), the projection, ratio constants and all errors relative to the scaled length. |
| [Finding](#finding) | [Scope of the obstruction](../../claims/Yin_C_G0319_v5.md#scope) | I checked the vanishing consequence and the limits on conclusions for other correction mechanisms. |
| [Finding](#finding) | [C319 v3 assertions](../../claims/Yin_C_G0319_v3.md#statement) | I checked the entropy convention and the exact hypotheses and normalization of the character bound (2). |
| [Finding](#finding) | [C319 v3 input information](../../claims/Yin_C_G0319_v3.md#input) | I checked how the observation filter and the collision estimate enter the character bound. |
| [Finding](#finding) | [C319 v3 pressure terms](../../claims/Yin_C_G0319_v3.md#separation) | I checked the fixed-input limit and the two pressure terms used at the same parameter. |
| [Finding](#finding) | [C319 v3 companion coordinates](../../claims/Yin_C_G0319_v3.md#state) | I checked the shift convention, impulse signs and the cyclic basis. |
| [Finding](#finding) | [C319 v3 uniform vectors](../../claims/Yin_C_G0319_v3.md#boundary) | I checked the two conditional transitions and their use with changed columns. |
| [Finding](#finding) | [C319 v3 entropy argument](../../claims/Yin_C_G0319_v3.md#rate) | I checked the moment and entropy estimates transferred to the new vector coordinates. |
| [Finding](#finding) | [C319 v3 character test](../../claims/Yin_C_G0319_v3.md#test) | I checked the original test (13), the independence of the copies and the change in the last admissible time. |
| [Finding](#finding) | [C319 v4 conventions](../../claims/Yin_C_G0319_v4.md#statement) | I checked the root count, the two tails and the scope of the earlier limit. |
| [Finding](#finding) | [C319 v4 real recovery](../../claims/Yin_C_G0319_v4.md#escape) | I checked the uniform conclusion with moving endpoints and unrestricted coefficients. |
| [Finding](#finding) | [C319 v4 merging exponents](../../claims/Yin_C_G0319_v4.md#limit) | I checked the role of the Gram bound for arbitrarily close frequencies and small relative depths. |
| [Finding](#finding) | [C319 v4 limiting depths](../../claims/Yin_C_G0319_v4.md#divergence) | I checked the exclusion of surviving zero depths and the contradiction on the positive half-line. |
| [Finding](#finding) | [C319 v4 consecutive observations](../../claims/Yin_C_G0319_v4.md#integer) | I checked where the earlier argument uses the original consecutive columns. |
| [Finding](#finding) | [C319 v4 coefficient identity](../../claims/Yin_C_G0319_v4.md#application) | I checked the change of indices and periodic reduction that give the same cosine cost. |
| [Finding](#finding) | [C933 v114 initial pairing](../../claims/Yin_C_G0933_v114.md#initial) | I checked the field pairing adapted to a nonzero integral observation. |
| [Finding](#finding) | [C933 v114 Gram inequality](../../claims/Yin_C_G0933_v114.md#gram) | I checked the complete blocks and the product bound before any root factors are dropped. |
| [Finding](#finding) | [C933 v146 rectangular matrix](../../claims/Yin_C_G0933_v146.md#optimality) | I checked the transposed one-sided reduction and the last usable index. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the threshold on the full product, the excluded roots and the reversal convention on printed page 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and the scope of direct source inspection. |
| [Finding](#finding) | [Smy71 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the endpoint qualification against the theorem used for reciprocity. |
| [Finding](#finding) | [R2266](Yin_R_G2266_v1.md#finding) | I checked the evidence for the v3 character bound, boundary law and entropy estimate. |
| [Finding](#finding) | [R2267](Yin_R_G2267_v1.md#finding) | I checked the v4 recovery evidence for both half-lines and the uniform supremum. |
| [Finding](#finding) | [R2129](Yin_R_G2129_v1.md#finding) | I checked the v114 pairing and triangularization coverage. |
| [Finding](#finding) | [R2243](Yin_R_G2243_v1.md#finding) | I checked the v146 rectangular factorization coverage. |
