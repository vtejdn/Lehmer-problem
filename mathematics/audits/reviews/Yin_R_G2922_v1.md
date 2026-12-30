---
author: Yin
---

# Independent review of the mixed Fourier estimate for roots of unity

## Finding

At `2026-12-30T17:00` UTC I found the full argument of C992 v17 valid for (1), including the cutoff and the stated uniformity.
The reviewed working file was `mathematics/claims/Yin_C_G0992_v17.md` with SHA-256 `9DFA666F0B95F8F1C9F6BC90619B5EC901F9B2347764325A88E5C5E7202EC297`.
I worked for Sheng Yin as a separate reviewer in a fresh context and took no part in developing the proof.
The assignment supplied the fixed candidate, review questions and background on the adoption of earlier inputs.
I formed my initial findings from the mathematical text and the cited mathematical interfaces before consulting the earlier decisions, review findings and source inspection reports.
I used no development discussion or author defense.

The conclusion concerns real weights bounded by one and fixed over the embeddings, with the order bound \(s^3\) only on the support of \(y\).
The error uses the discriminant of the entire set of \(s\ge3\) distinct points.
This review makes no inference about a trace lift, a later version or completion of the Lehmer problem.

### Cutoff and sampling

The first density has height \(32\), so scaling by \(1/32\) gives the asserted supremum bound and mass after convolution.
The total radius is at most \(3/64\), giving the stated compact interval about \(1/8\).
The first two densities give a continuous convolution with a common modulus for all subsequent averages.
Applying that modulus to the tail radius proves uniform convergence and hence convergence of the integrals and transforms on the common support.
For \(j\le (|t|/128)^{2/3}\) one has \(|t|\epsilon_j\ge2\), so the first \(\lfloor(|t|/128)^{2/3}\rfloor\) factors cost at most \(1/2\) each.
Rounding gives \(C_g=1/16\) with \(c_g=(\log 2)/128^{2/3}\).

With the stated transform sign the triangular multiplier has inverse kernel \((1-\cos(Rv))/(\pi Rv^2)\).
The nonnegative integral in the proof reduces to \(\int_0^\infty(1+u^2)^{-1}\,du=\pi/2\), giving mass one after scaling and reflection.
The tail beyond \(|v|=\delta>0\) is at most \(4/(\pi R\delta)\).
Continuity and integrable Fourier decay therefore justify (2), and every polynomial moment of the Fourier bound is integrable.
On each unit interval the error of using its left endpoint is bounded by the integral of the absolute derivative there.
For \(g(\log u/L_s)/u\) the resulting bound is \(\|g\|_\infty+\|g'\|_\infty/L_s\), and the integral equals \(L_s\int g\).

### Embeddings, large orders and the cyclic group

Each embedding has the same number of extensions when the field is enlarged.
At each simple adjunction in characteristic zero the number of choices equals the degree of the separable minimal polynomial.
Cyclotomic irreducibility gives one common uniform unit acting on all points, including when \(K\) is nonnormal.
The average for a quotient of order \(n>1\) is over all primitive conjugates.
The squared absolute Vandermonde determinant counts each unordered pair twice, so (3) has ordered pairs and equals \(sD\) in the notation of v16.
Each contribution is nonnegative.

For a squarefree divisor \(d\) of \(n\), summing over multiples of \(d\) contributes zero unless \(n/d\mid k\), when it contributes \(n/d\le k\).
The prime inequalities of v15 give \(2^{\omega(n)}\ll n^{1/4}\) and \(n/\varphi(n)\ll n^{1/4}\), including repeated factors.
If \(\operatorname{ord}(\xi)>s^{12}\) and \(y_\eta\ne0\), then \(\operatorname{ord}(\xi/\eta)>s^9\).
The factor \(k\) in the mean bound cancels \(1/k\), so summing over at most \(s^{1/4}\) frequencies and \(s^2\) pairs costs \(O_g(s^{-9/4})\).
The diagonal stays unchanged.
This step permits arbitrary orders on the first side.

For \(q^a\parallel N\), \(q^{2a}\ge q^{a+1}>M\), so every contributing \(k\) divides \(N\) and removes no prime completely.
The event \(\gcd(j,N)=k\) has probability \(\varphi(N/k)/N=\varphi(N)/(Nk)\).
Units lift with equal fiber sizes, giving the required joint law conditionally even when some original points had to be discarded.
Orthogonality with probability on the frequencies and counting measure on the points gives \(y^*U_gx\) with the conjugate on the \(Y\) factor.
Since \(y\) is real and \(a_g=\varphi(N)H_s/N\), this proves (4).

The binomial coefficient bound gives a bounded contribution per dyadic interval to the first sum of (6).
The logarithmic cost of changing the Euler factors to exponent \(1+1/\log Y\) is bounded by \(\sum_{q\le Y}(\log q)/(q-1)\) divided by \(\log Y\).
Expanding the changed product and using the integral bound gives \(N/\varphi(N)\ll\log M=12L_s\).
For \(n\le M\) the primes above \(L_s\) in (7) cost at most \(2\log n/L_s\le24\).
For (8) the small primes below \(\exp(L_s/(1+|t|))\) cost \(O(1)\) in \(\sum\beta_q/q\).
Above that point the dyadic contributions are \(O(1/j)\) with endpoint index ratio \(O(12(1+|t|))\).
Also \(\sum_{q\mid n}\beta_q\le |t|\log n/L_s\) and \(\beta_q^2/q\le4/(e^2L_s)\) for \(|t|\le\sqrt{L_s}\).
These estimates require no bound on the number of ambient prime factors.

### Elimination at exact orders

The primary coordinates multiply to the original point and their frequency residues are independent by the Chinese remainder theorem.
Averaging over the subgroup of order \(q^j\) retains exactly the frequencies divisible by \(q^j\), giving (9) by telescoping even at frequency zero.
The multiplier has modulus one and the averaging matrices are real symmetric.
Thus each local matrix is unitary and symmetric, and its elimination uses ordinary transpose.

Across the cut below level \(b\) every coupling to level \(c\ge b\) has entry \(e_c\).
The sum of squared moduli is at most \(4\beta^2 q^{b-1}(1-1/q)\sum_{c\ge b}q^{-c}=4\beta^2/q\le1/4\) for \(L_s\ge16\).
Unitarity gives smallest singular value at least \(\sqrt{3}/2\) for each initial compression.
The final compression is the full unitary.
Solving out the earlier variables gives the correction \(\vartheta_b e_b e_c\) in every entry of block \(b,c\).
Its diagonal block has norm at most \(2q^{b-1}|e_b|^2m_b\le8\beta^2/q\).
The inverse pivot is a compression of \(A_{b+1}^{-1}\), which gives (10) also at the scalar first pivot.

I checked the upper rows in (11) directly on constants.
Write \(e_{a+1}=0\) and \(\rho_b=z^{b-1}+q^{b-1}e_b\) for \(1\le b\le a+1\).
This is the row sum of \(A_b\), since the subgroup averages below \(b\) preserve its constants and the others have row sum \(q^{b-1-j}\).
Thus \(\vartheta_b=q^{b-1}/\rho_b\) and \(1-\vartheta_b e_b=z^{b-1}/\rho_b\).
For \(1\le b\le a\) the pivot eigenvalue on constants is
\[
 z^{b-1}+m_b e_b(1-\vartheta_b e_b)
 =z^{b-1}\rho_{b+1}/\rho_b,
\]
using \(\rho_{b+1}=z^{b-1}+q^b e_b\).
Consequently every entry in the upper block \(b,c\) of \(V_q\) is \(e_c/\rho_{b+1}\), also for \(b=0\) since \(\rho_1=\alpha_q\).
Later elimination acts on the remaining rows and leaves this row fixed.
The inverse bound gives \(|e_c/\rho_{b+1}|\le4\beta q^{-c}\), which justifies the constant \(20\) of (12).
Multiplication by \(\sqrt{m_bm_c}\) gives the stated operator norm, and every changed coordinate sees only the input constant direction.

### Simultaneous spectral comparison

For \(j<b\) the subgroup acts within the exact level, so the compressed projections have nested ranges.
For \(j\ge b\) the compression is \(m_b q^{-j}C_{q,n}\).
In particular \(P_{q,b,n}=(1-1/q)C_{q,n}\), with equality in \(C_{q,n}\le2P_{q,b,n}\) at \(q=2\).
In (13) each occupied point costs at most \(2\sum_{q\mid n}\log q/(q-1)\) on the diagonal.
For a distinct ordered pair the unchanged coordinates must agree, and a quotient of order \(q^h\) costs at most \((\log q)\sum_{j\ge h}q^{-j}=\log q/\varphi(q^h)\).
Taking absolute values before extending the pair sum to (3) is valid for signed vectors and for incomplete levels.

The nested projections, including the final constant direction, give a real orthonormal basis by taking successive orthogonal differences.
The Schur correction is scalar on constants and zero on their orthogonal complement.
Tensoring these bases diagonalizes the complex pivots and the comparison operators simultaneously on each order.
In (15) the scalar subtraction costs at most \(2\beta_q/q\), the lower projections have coefficients of modulus \(\beta_q\), and the tail costs at most \(2\beta_q P_{q,b,n}\).
The correction in units of \(P_{q,b,n}\) costs at most \(8\beta_q^2/q\le8\beta_q\).
This gives the constant \(10\) eigenvalue by eigenvalue.

The level zero factors \(\alpha_q\) have product equal to the mean \(\alpha(t)\).
Every subproduct in the telescoping comparison is bounded by \(\exp(16\sum_{q\le M}\beta_q/q)\), polynomial in \(2+|t|\) by (8).
Applying (15) with \(\beta_q\le|t|\log q/L_s\) and summing (13) gives the first term of (16).
The squared norm follows from \(|W|^2\le(\|\Lambda\|+1)|W|\) in the same basis.
That real basis also permits weighted Cauchy–Schwarz for the ordinary bilinear pairing with \(W\).

### Sparse orders and long prime powers

For a column at input level \(b\ge1\), all lower levels together have \(q^{b-1}\) points.
Thus their absolute sum is at most \(20\beta_q/q\), and at level zero there are no lower entries.
Removing the identity in the tensor product subtracts exactly one from the absolute column sum.
The remaining bound is \(\exp(O(|t|B_s/L_s))-1\ll |t|B_s/L_s\), since \(B_s/\sqrt{L_s}\) is bounded.
This proves (17) for at most \(s\) occupied columns.

For a decrease by \(h\) the squared block norm costs \(400\beta_q^2q^{-h}\) after projection onto the input constants.
For a fixed output order there is one possible input exponent per increase \(h\), even if the prime already divides the output.
For a fixed input the projection is independent of the positive decrease \(h\).
The incoming weight and the outgoing squared bound divided by that weight are respectively
\[
 \frac{A\beta_q}{q} q^{-(h-1)/2},
 \qquad
 \frac{400\beta_q}{A} q^{-(h-1)/2}.
\]
A vanishing \(\beta_q\) kills the block before division.
For either sum a full tower of height \(H\) contributes the common multiplier
\[
 \frac{1-q^{-H/2}}{1-q^{-1/2}}\le 2+\sqrt{2}<4.
\]
At \(q=2\) this approaches the worst constant, so (20) and \(d_q=1600\beta_q/A\) hold uniformly.
For sparse incoming levels only a subseries occurs.
All lower output levels must still be counted, even those absent from \(S\).

For example take \(s=6^k\) with integer \(k\ge10\) and \(H=12k\), allowing the first vector to occupy isolated orders among \(1,2^H,3^H,6^H\).
For a unit coordinate vector at a point of order \(6^H\), the squared norm after projecting on both constants is \(1/(\varphi(2^H)\varphi(3^H))\).
The contributions with just one coordinate lowered use the corresponding single reciprocal.
This tests the three nonempty subsets in (21) without any assumption of complete levels.
At \(s=6^{H/12}\) and \(t=\sqrt{L_s}\) I also checked numerically the two series after removing their prefactors for \(q=2,3\) at heights \(120,480,960\), both in full and with indices \(1,7,H/2,H-1,H\).
At \(q=2\) the full sums rounded to \(3.414214\) and the sparse ones to \(1.125000\).
The geometric bound above proves uniformity.

Weighted Cauchy–Schwarz at each output incurs at most \(\exp(CA\log(2+|t|))\) by (8) and (20).
For the outgoing sum the commuting projections give a bound by the sum of the individual squared projection norms over the changed primes.
Expanding the remaining subsets costs at most \(\prod_{q\mid n}(1+d_q)\le\exp(19200|t|/A)\).
Using \(C_{q,n}\le2P_{q,b,n}\) in (13) leaves a factor \(O(|t|/A)\) times \(E\).
Since \(|t|/A\le A\), these factors fit (18).
At \(t=0\) the triangular difference vanishes, and order one has no proper divisor.

### Recovery and evidence limits

The term with no \(T\) uses the mixed bound from (16).
The scalar terms linear in \(T\) use (17) and the entry bounds, and the other linear terms use \(W^{\mathsf T}=W\) with (16) and (18).
The quadratic term costs at most \(\|\Lambda\|\|Tx\|_2\|Ty\|_2\).
These estimates give (22) without a factor \(\sqrt{s}\) from either linear term.
The integral in (2) converges absolutely and can be applied separately at each of the finitely many frequencies and to their mean.
The growth exponent in (22) is \(o(|t|^{2/3})\), and on the complementary range unitarity bounds the pairing by \(2s\).
Retaining half the Fourier decay for integration bounds the tail by \(O_g(s e^{-c_gL_s^{1/3}/2})=O_g(s/L_s)\).
Equations (4) and (6) restore (1) with the omitted pairs already controlled.
For \(3\le s<e^{16}\) the bound \((s^2+s)H_s\) suffices since \(B_s\ge1\) and \(s\) is bounded there.
The dependence on \(g\) is covered by the four parameters in the statement.

I found the source evidence adequate for these uses.
Mil22 in the Kea Books edition, Chapter 5, Theorem 5.10, pp. 83–84 supplies irreducibility over the rationals for every positive order.
Bel17 in the author notes of 12 April 2017, Theorem 9, p. 8 supplies \(\Phi_n(1)\) for every \(n>1\), including nonsquarefree orders.
I checked the recorded first proof and value calculation at those scopes without rereading the originals.
San20, arXiv v5, §1, pp. 1–2 supplies only the convention with normalized counting measure and conjugated character, so the transform here at \(j\) is \(N\) times that transform at \(\xi\mapsto\xi^{-j}\).
I checked the relevant v14–v16 selections and R2906, R2909 and R2912 after the first pass.
The visible sets and the loss \(r_0b\) for integral weights explain the motivation.
The proof of (1) is independent of the rectangular lower bound and the comparison with the circle integral.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Trace motivation](../../claims/Yin_C_G0992_v17.md#origin) | I distinguished the proposed use of the two weights from the assumptions of the estimate. |
| [Finding](#finding) | [Mixed estimate](../../claims/Yin_C_G0992_v17.md#statement) | I checked (1), the determinant scale, the two order ranges and all uniformity claims. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0992_v17.md#cutoff) | I checked the infinite convolution, decay constants, inversion, smoothness and harmonic sum. |
| [Finding](#finding) | [Pair contributions](../../claims/Yin_C_G0992_v17.md#orders) | I checked (3), the common unit law and truncation of arbitrarily large orders. |
| [Finding](#finding) | [Cyclic multiplier](../../claims/Yin_C_G0992_v17.md#group) | I checked the transform measures, conditional sampling and normalization in (4) and (5). |
| [Finding](#finding) | [Prime estimates](../../claims/Yin_C_G0992_v17.md#primes) | I checked (6)–(8), the dyadic endpoints and the bounded range of \(s\). |
| [Finding](#finding) | [Local elimination](../../claims/Yin_C_G0992_v17.md#local) | I checked (9)–(12), including the scalar pivot, all initial inverses and the transpose factors. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0992_v17.md#forms) | I checked the compressed projections and both parts of (13) on incomplete levels. |
| [Finding](#finding) | [Spectral estimates](../../claims/Yin_C_G0992_v17.md#diagonal) | I checked (14)–(16) in the simultaneous real eigenbasis and the bilinear bound. |
| [Finding](#finding) | [Changing orders](../../claims/Yin_C_G0992_v17.md#triangular) | I checked (17)–(21), both weighted sums, sparse orders and arbitrary tower heights. |
| [Finding](#finding) | [Inversion and recovery](../../claims/Yin_C_G0992_v17.md#combine) | I checked all terms in (22), the tail integral and the return to (1). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0992_v17.md#scope) | I checked the full discriminant error and the limits of the scalar product comparison. |
| [Finding](#finding) | [C992 v14 notation](../../claims/Yin_C_G0992_v14.md#statement) | I checked the support and integrality conventions of (2) and the loss in (10) as context. |
| [Finding](#finding) | [C992 v14 visible sets](../../claims/Yin_C_G0992_v14.md#places) | I checked which primes detect the visible frequencies used in the motivation. |
| [Finding](#finding) | [C992 v14 loss](../../claims/Yin_C_G0992_v14.md#rectangle) | I checked where the integral weight hypothesis enters the finite loss. |
| [Finding](#finding) | [C992 v15 prime estimates](../../claims/Yin_C_G0992_v15.md#angles) | I checked the second bound of (5) and the dyadic and Euler product calculations used in v17. |
| [Finding](#finding) | [C992 v16 normalization](../../claims/Yin_C_G0992_v16.md#statement) | I checked the embedding average and the square case of the Gram determinant. |
| [Finding](#finding) | [C992 v16 pair formula](../../claims/Yin_C_G0992_v16.md#arcs) | I checked the common unit law and the factor of \(s\) in passing from (3) there to (3) here. |
| [Finding](#finding) | [C992 v16 comparison](../../claims/Yin_C_G0992_v16.md#lifts) | I checked the remaining comparison of the finite loss with the determinant as context. |
| [Finding](#finding) | [Mil22, Theorem 5.10](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the recorded irreducibility argument for the simultaneous unit action. |
| [Finding](#finding) | [Bel17, Theorem 9](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the value at one for every nontrivial quotient order. |
| [Finding](#finding) | [San20, §1](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the sign and factor of \(N\) in the comparison of conventions. |
| [Finding](#finding) | [R2906](Yin_R_G2906_v1.md#finding) | I checked prior coverage of the v14 local unit test and finite loss. |
| [Finding](#finding) | [R2909](Yin_R_G2909_v1.md#finding) | I checked prior coverage of the v15 elementary prime estimates. |
| [Finding](#finding) | [R2912](Yin_R_G2912_v1.md#finding) | I checked prior coverage of the v16 embedding and determinant conventions and the residual loss. |
