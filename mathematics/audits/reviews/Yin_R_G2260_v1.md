---
author: Yin
---

# Independent review of prediction and recovery for short rational cycles

## Finding

At 2026-12-27T05:05 UTC I found no mathematical gap in the entire [C933 v157 candidate](../../claims/Yin_C_G0933_v157.md#statement), including the conditional estimate, both predictions and the applications.
The SHA-256 of the complete working file at review was `AC2C12312DEAED022A74D41A3C2B6F26F3563FAB8EB9890BD689DD1AFE75ADEE`.
The finding covers that revision and the input uses specified below.

I reviewed this proof for Sheng Yin in a fresh isolated agent context and took no part in its development.
I first checked the statement, argument and relevant mathematical passages of the cited inputs with assessment histories withheld.
I then compared the fixed input decisions, source evidence and the corresponding earlier review scopes.
I used no development discussion or author defense.
This is an intermediate proof review.
Under the order bound \(B\log|H_x|\le Cn\) and the remaining hypotheses, \(M>C\) forces at least one error above \(1/(32L)\) eventually.
It supplies no construction of short points or resolution of the unrestricted Mahler measure question.

### What the noisy observation costs

Fix each instance and its witnesses before sampling the bits.
The real vectors and kernels may depend on the instance, with any finite stack size at each length.
The decoder knows these choices and the function \(g\) of \(X\).
The proof uses no choice based on the hidden bits.
Eventually \(0<p=M/(BL)<1\), and \(S^n=I\) puts each \(S^{-j}x\) in \(H_x\).
A common denominator \(q\) puts \(H_x\) inside \((q^{-1}\mathbb Z/\mathbb Z)^n\).

For \(D>0\), conditioning on a bit string fixes both \(Z\) and \(X\).
For each attainable \(X\), the posterior on its fiber multiplies the conditional prior masses by \(f_\xi(T)/f_X(T)\).
Averaging the logarithm gives the conditional information in (6).
Replacing \(f_X\) in the denominator by the Gaussian \(q_X\) centered at \(g(X)\) adds the average of \(\int f_X\log(f_X/q_X)\), nonnegative by \(-\log y\ge1-y\).
All these densities are finite mixtures of positive Gaussian densities whose individual covariances are \(\sigma^2 I\).
A single positive component bounds each mixture from below and the Gaussian maximum bounds it from above, giving integrable logarithms at each fixed length.
In the comparison with \(q_X\), the difference of squared distances is
\[
  \|Z-g(X)\|_2^2+2\langle G,Z-g(X)\rangle .
\]
The cross term has zero mean given the bits.
The factor \(1/(2\sigma^2)=512DL\) gives \(o(n/B)\) by (5), with no separate charge per component.

Associativity gives the signal \(w \ast z\) after summing the filtered blocks.
Each row of this real linear operation consists of permutations of the kernels and has squared norm \(D\).
Thus the noise is independent of the bits and each marginal has variance \(D\sigma^2=1/(1024L)\).
The proof allows dependence among output coordinates.
If \(D=0\), all kernels vanish, \(w=0\), and a constant disclosure gives zero information and zero noise.

### Lifts, rounding and the cost of exact recovery

For any fixed lift \(b'\) we have \(b' \ast \xi\bmod1=X\), so the centered convolution reduces to \(X-p(\sum_j b'_j)\mathbf1\bmod1\).
Replacing \(b'\) by \(b'+k\) for integral \(k\) adds the integral vector \(k \ast \xi\) before centering and changes this reduction by the known translation \(-p(\sum_j k_j)\mathbf1\).
Every integral combination of shifts has the same torus image for either lift.
The group and its order stay fixed, and the translation preserves the number and probabilities of observation values.
One can therefore predict with \(u\) and recover with \(b'=w+d\) using the respective known offsets.
Here \(|d_j|=r_j\), and rationality of every lift follows coordinatewise from \(x\in(\mathbb Q/\mathbb Z)^n\).

Given \(X,T\), subtracting \(V\) gives \(R\bmod1\).
Its representative in \([-1/2,1/2)\) is \(R-J\), including at ties.
Revealing \(J\) recovers \(R+V=b' \ast z\).
For \(|t|\le1\), the estimate \(\exp(t)-1-t\le(\exp(1)-2)t^2\le t^2\) follows by bounding the absolute values in the power series.
Together with \(\log(1+y)\le y\) this verifies the centered bit estimate.
At \(s=32L\), (1) gives \(s|d_j|\le1\) and \(ps^2\sum d_j^2\le L\).
The Gaussian term is at most \(s^2/(2048L)=L/2\).
Since \(|J_i|\ge h\) implies \(|R_i|\ge h-1/2\), the two tails give
\[
 \Pr(|J_i|\ge h)\le 2 B^{-29/2-32(h-1)},\qquad
 \mathbb E|J_i|\le \frac{2 B^{-29/2}}{1-B^{-32}} .
\]

Write \(p_j=\Pr(J_i=j)\), \(\alpha_h=\Pr(|J_i|\le h)\) and \(W=(1+B^{-4})/(1-B^{-4})\).
The finite weight inequality for the conditional masses \(p_j/\alpha_h\) with weights \(B^{-4|j|}\) gives, for \(\alpha_h>0\),
\[
 \sum_{|j|\le h}-p_j\log p_j
 \le \alpha_h\log W+4L\,\mathbb E[|J_i|\mathbf1_{\{|J_i|\le h\}}]
       -\alpha_h\log\alpha_h .
\]
The left side increases to the entropy and the last term vanishes.
Thus each entropy is \(O(B^{-4}+LB^{-29/2})=o(1/B)\) uniformly.
Truncate each coordinate outside the box to a special symbol.
The entropy sum over retained joint atoms is bounded by the truncated vector entropy, hence by the sum of the marginal entropies since merging atoms decreases entropy.
Increasing the box gives \(H(J)=o(n/B)\) without assuming its finiteness in advance.

For prime \(n\), each nonidentity Fourier root is primitive and has minimal polynomial \(1+X+\cdots+X^{n-1}\) over the rationals.
The polynomial of \(b'\) has degree at most \(n-1\).
Vanishing at such a root would force it to be a scalar multiple of the minimal polynomial, impossible for any lift of a nonconstant point.
Fourier inversion leaves at most a constant difference between two bit strings with equal real convolution, and \(\xi_0\) fixes that difference.
The finite chain rule on the posterior given \(X,T\), with the truncated vector and \(\xi_0\) revealed, bounds the remaining uncertainty on the exceptional event by \(n\log2\).
Averaging and applying concavity to the finite marginal laws gives
\[
 H(\xi\mid X,T)\le H(J)+H(\xi_0)+n\log2\,\Pr(\|J\|_\infty>h).
\]
First send \(h\) to infinity at fixed \(n\).
The binary entropy is \(H(\xi_0)=p(L+\log L-\log M)+O(p)=(M+o(1))/B\), negligible on the scale \(n/B\) since \(n\to\infty\).
Independence gives \(H(\xi)=nH(\xi_0)\), and \(X\) is a function of \(\xi\).
Subtracting both conditional costs from \(H(\xi)\) gives \(H(X)=(M+o(1))n/B\).
Since \(H(X)\le\log|H_x|\), this proves (2) even along sequences where \(n/B\) tends to zero.

### The two prediction errors

The complex identification of the phase stack preserves the sum of both real squared norms.
Permuting \(i-j\) in each row gives the product in the candidate with its own \(p\).
Since \(|v_j|\le2\) and \(1-2p\ge1/2\) eventually, the normalized coefficient satisfies \(|c_j|\le2|v_j|\) and \(|c_j-v_j|\le2p|v_j|^2\le4p|v_j|\).
In the product of two distinct squarefree monomials in the centered bits, some variable occurs exactly once.
Independence gives orthogonality also with complex coefficients, and each unweighted degree \(k\) monomial has squared norm \([p(1-p)]^k\).
The higher degree contribution per coordinate is bounded by \(e^{4pB}-1-4pB=O_M(L^{-2})\), and the orthogonal linear error by \(16p^3B\).
Thus the left side of (5) divided by \(n/B\) is \(O_M(BD/L)=o(1)\).

For the small lift, the centered representative of \(Z\bmod1\) is known from \(X\) and the offset for \(u\).
At \(s=\lambda L\), \(\lambda A\le1\) and \(M\lambda\le1/8\) give the moment bound \(\lambda L/8\).
An integer discrepancy of absolute value at least \(h\) requires \(|Z_i|\ge h-1/2\), giving exponent \(-3\lambda/8-\lambda(h-1)\) in base \(B\).
Summing the tails with weights \(2h-1\) bounds the second moment per coordinate by
\[
  2B^{-3\lambda/8}\frac{1+B^{-\lambda}}{(1-B^{-\lambda})^2}.
\]
The ratio in (5) is now \(O(BDL B^{-3\lambda/8})=o(L B^{-\lambda/8})\), which tends to zero for each fixed \(\lambda>0\).

### The spectral consequence and the composite example

I checked the phase estimate in v156 at its own parameters \(B',K,\eta\).
When \(K\eta\ge1\), its bit probability \(p'=\eta/(512B')\) gives squared normalization at least \(1-p'B'\) and normalized variance at most \(2p'B'\).
Projection gives inner product \(\eta B'\) with the phase and squared score multiplier at most \(1/(K\eta^2)\).
Cyclic symmetry therefore bounds the score second moment by \(2p'B'/(K\eta^2)\).
Holding the normalization fixed and conditioning on zero costs at most a factor two.
Cauchy–Schwarz bounds the mean square error in the score change by \(4p'B'/\eta\).
The conditional second moment of the score given a zero bit is at most \(4p'B'/(K\eta^2)\).
Twice the sum of the two bounds gives at most \(16p'B'/\eta=1/32\) for the mean square distance from one given a one bit.
Threshold \(1/2\) gives detection probability at least \(7/8\) and unconditional probability at most \(1/(64K\eta)\).
The binary divergence bound gives at least \(p'\log(2K\eta)/2\) per bit since the excess after division by \(p'\) is at least \((3/8)\log(K\eta)+(15/4)\log 2\).
Independence and conditional subadditivity give the factor \(1/1024\) in v156 (1).
For \(\eta>K^{-1/2}\) the logarithm exceeds \((\log K)/2\), giving the factor \(2048\) in v156 (2).
The other branch includes zero energy.

Here \(B'=4\pi^2B\) bounds \(\|v\|_2^2\) and the corresponding order constant is \(4\pi^2 C\).
With \(K=B^\gamma\) the omitted Fourier energy is at most
\[
 n B'\max\{B^{-\gamma/2},2048(4\pi^2 C)/(\gamma L)\}.
\]
Adding negatives leaves at most \(2Kn/B'\) selected frequencies and can only reduce the omitted energy.
The inverse transform of their indicator is real with squared norm equal to the selected count divided by \(n\).
Thus \(BD=O(B^\gamma)=o(B^{\lambda/4})\).
The second derivative of \(e(t)\) has modulus \(4\pi^2\), giving \(\|v-2\pi i u\|_2\le2\pi^2 A\sqrt B/L\).
Parseval divides the omitted energy by \(n\), and contraction of \(I-\Pi\) gives \(\lVert(I-\Pi)u\rVert_2^2=O_{C,\gamma,A}(B/L)\).
Reduction modulo one can only decrease this squared error, so the sum condition holds eventually for fixed \(M\).
For \(M>C\), any infinite subsequence meeting the maximum condition as well would contradict (2).
This reasoning applies to every admissible sequence of projections meeting the sum condition.

For the subgroup \(U\) of order \(h\) in the composite example, \(\mathbf1_U \ast \mathbf1_U=h\mathbf1_U\) gives \(w=\mathbf1_U/2\) and \(B\|a\|_2^2=4h/(16h)=1/4\).
The \(m\) coset vectors independently generate order \(2^m\), giving \(4\log 2\) after scaling.
The lift has Fourier support on the \(m\) multiples of \(h\).
Two strings with a single one at different positions in the same coset avoiding zero give identical real convolutions and identical \(\xi_0\).
This verifies the failure of recovery for that lift.

### Input evidence and limits

I accepted the cyclotomic statement recorded in Mil22, Kea Books edition, Chapter 5, printed pages 83–84, Lemma 5.9 and Theorem 5.10.
The unit records the first proof, where a prime exponent coprime to \(n\) taking a root to the complementary factor would produce a repeated factor of \(X^n-1\) after reduction, excluded by its derivative.
The application uses characteristic zero and degree \(n-1\) for prime \(n\).
Li26 supplies the Shannon convention through the finite entropy inputs.
All estimates for biased bits here follow from the calculations with their actual probabilities.
I used the local source evidence and did not independently audit the original publications.

The selected decisions for v113, v119, v152, v76 and v156 cover the cited passages.
I checked the corresponding scopes in [R2128](Yin_R_G2128_v1.md#finding), [R2135](Yin_R_G2135_v1.md#finding), [R2252](Yin_R_G2252_v1.md#finding), [R2020](Yin_R_G2020_v1.md#finding) and [R2259](Yin_R_G2259_v1.md#finding) after forming my own findings.
The review covers the interfaces below and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v157.md#origin) | I checked how the spectral input motivates the conditional prediction question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v157.md#statement) | I checked the prime sequence, both error thresholds, the kernel allowances and the scaled order conclusion. |
| [Finding](#finding) | [Conditional observation](../../claims/Yin_C_G0933_v157.md#mechanism) | I checked the fixed stack, posterior comparison, Gaussian variance and zero kernel case. |
| [Finding](#finding) | [Exact recovery](../../claims/Yin_C_G0933_v157.md#rounding) | I checked the lift offsets, both tails, countable entropy, prime rank and final information count. |
| [Finding](#finding) | [Phase prediction](../../claims/Yin_C_G0933_v157.md#phase) | I verified the product, orthogonality and the limit under (3). |
| [Finding](#finding) | [Small lift prediction](../../claims/Yin_C_G0933_v157.md#real) | I checked the centered representative, moment bounds and the limit under (4). |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0933_v157.md#residual) | I checked the Fourier projection, uniform obstruction and composite example. |
| [Finding](#finding) | [v113 shifts](../../claims/Yin_C_G0933_v113.md#statement) | I checked the shift direction and the definition of the generated subgroup. |
| [Finding](#finding) | [v119 Gaussian density](../../claims/Yin_C_G0933_v119.md#gaussian) | I checked the real normalization at scalar covariance in every block. |
| [Finding](#finding) | [v119 density comparison](../../claims/Yin_C_G0933_v119.md#comparison) | I checked the logarithm inequality for the two normalized conditional densities. |
| [Finding](#finding) | [v152 finite weights](../../claims/Yin_C_G0933_v152.md#image) | I checked (3) on finite conditional supports and the unit weight bound. |
| [Finding](#finding) | [v76 finite entropy](../../claims/Yin_C_G0933_v76.md#masked) | I checked (15), the chain rule and concavity for the posterior laws. |
| [Finding](#finding) | [v76 attribution](../../claims/Yin_C_G0933_v76.md#inputs) | I checked the scope of the finite entropy and Jensen attributions. |
| [Finding](#finding) | [v156 spectrum](../../claims/Yin_C_G0933_v156.md#statement) | I checked the counting normalization and both branches of (2) at the rescaled parameters. |
| [Finding](#finding) | [v156 phase product](../../claims/Yin_C_G0933_v156.md#observation) | I checked the common mean and the variance used in the spectral estimate. |
| [Finding](#finding) | [v156 detection](../../claims/Yin_C_G0933_v156.md#filter) | I verified the Fourier multiplier and the two conditional score bounds. |
| [Finding](#finding) | [v156 information](../../claims/Yin_C_G0933_v156.md#information) | I checked the binary divergence estimate and the sum over positions. |
| [Finding](#finding) | [v156 subgroup](../../claims/Yin_C_G0933_v156.md#controls) | I checked the coset count and Fourier support of the subgroup example. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the recorded irreducibility over the rationals for each nonidentity root at prime length. |
| [Finding](#finding) | [Li26 entropy convention](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | I checked the natural logarithm definition of Shannon entropy used through v152 and v156. |
