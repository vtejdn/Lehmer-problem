---
author: Yin
---

# Independent review of the two-layer reflection bound and the test for arbitrary coordinate sets

## Finding

I found no gap in the statement or arguments of [Yin_C_G0991_v2](../../claims/Yin_C_G0991_v2.md#statement).
For the specified graphs the lower bound is uniform in \(p,\ell,r\) once \(D\) is fixed.
For arbitrary coordinate sets the conclusion is the conditional bound (7), with the stated sufficient criterion for \(L=1\).

I reviewed the entire working file for Sheng Yin at 2026-12-30T06:43 UTC in a fresh isolated context as an agent outside proof development.
Its SHA-256 was `5A4B3C210E09E8817890AEC622879C2E657D6257FD8E88ECCB46E9BFBFF28C35`.
The assignment supplied the fixed candidate, the project objective and the checks requested.
I formed my initial findings from the candidate, the mathematical body of C345 v6 and the Fourier convention and theorem statement in San20 before reading the selected decision, the earlier review of C345 v6 or the source inspection account.
I used no development discussions, defenses or other versions of the candidate.

### Reflection and summation over the layers

The \(I\) rows of \(Gv=-hv\) give \(C\mathbf1=2\mathbf1+2hB^{-1}\mathbf1\).
Thus \(Rv-v=u\) is integral, and symmetry gives \(w_I=2\mathbf1\) and \(w_J=-C^\top\mathbf1\) for \(w=Gu/h\).
Positive definiteness of \(B\) gives \(s>0\), and \(v^\top G=-hv^\top\) gives the displacement \(1+s/n\).
In the graph case \(a>0\) is an eigenvalue of \(B\), so the common entry \(r=2h/a\) of \(u_I\) is a positive integer and \(s=pr\).

For the blocks of \(rG/h\), horizontal translation makes every row and column sum of \(H_y\) equal to \(b_y\), and transposition gives \(b_{-y}=b_y\).
Adding the formulas for \(w_0,w_1\) leaves \((b_0+b_1)\mathbf1+(H_{-1}-H_1)f\).
The second term has zero inner product with \(f\) because \(H_{-1}=H_1^\top\), including when \(\ell=2\).
On layer zero the omitted \(p-m\) selected entries each equal two, and on layer one the \(m\) entries selected by \(f\) each equal two.
Consequently
\[
 m(b_0+b_1)=W_0-2(p-m)+2m=(p-m)b_0+mb_1-2(p-2m).
\]
This forces \(b_0=2\) precisely at the step that uses \(p-2m\ne0\).
The calculation also works for \(|p-2m|=1\) and gives no such constraint at exact balance.

With \(q=\gcd(p,m)\), subtracting the known multiples of \(qb_{y-1}\) from \(W_y,W_{1-y}\) gives the two integral multiples \(P_0qb_y,P_1qb_y\).
Since \(P_0,P_1\) are coprime, induction from \(qb_0=2q\) proves integrality even if the two layer indices coincide.
Each normalized layer indicator has entries \(1/\sqrt p\) on its layer, so the restricted matrix has entries \(b_{y-j}\).
The Fourier eigenvalues are \(-r\) at one and strictly positive elsewhere by (1).
For \(qr<\ell\) the measure in the proof is positive, with moments \(1+qb_{-k}\) for every \(k\in\mathbb Z\) and total mass \(1+2q\).
Its identity mass \(1-qr/\ell\) lies strictly below one, giving \(qr/\ell\ge\eta(1+2D,1)\) when \(q\le D\).
The case \(qr\ge\ell\) gives \(r/\ell\ge1/D\) directly, proving (3).

For an odd prime the nonzero square roots occur in distinct pairs of opposite elements, so \(m=(p-1)/2\) and \(q=1\).
The proposed \(a=2h\) would give \(r=1\) while \(2\lceil\log p\rceil\) tends to infinity, contradicting (3) eventually.
That layer count is eventually less than \(p\), so \((1,1)\) has order \(p\ell\) in the product.

### Projection and the bound in (7)

For general \(I\) the blocks now come from \(G/h\), with \(b(1)=-1\).
Their column sums give the cyclic convolution \(bM\) as the layer totals of \(w\), so its coefficients are integers.
The layer projection of \(u\) has entries \(M_y/p\) and normalized coordinates \(M_y/\sqrt p\).
The residual lies in \(v^\perp\) and has zero cross term with the projection since the layer space is invariant and \(G\) is symmetric.
Its energy is nonnegative and the full energy is \(u^\top w=2s\) by the support of \(u\) and (4).
The Fourier coefficient of the projection against the unit vector with entries \(z^{-y}/\sqrt\ell\) is \(M(z)/\sqrt{p\ell}\).
The identity term in the unnormalized energy sum is \(-s^2\), so
\[
 \sum_{z^\ell=1,\ z\ne1}b(z)|M(z)|^2\le 2p\ell s+s^2.
\]
Using (6) on these roots bounds their total measure by \(K(2+s/(p\ell))\le3K\).
For \(0<L(1)<\ell\) the identity mass is \(1-L(1)/\ell\), and every other weight is nonnegative even at a zero of \(M\).
The total mass is at most \(1+3K\), and the \(k\)-th moment equals one plus the coefficient of index \(-k\bmod\ell\) in \(bL\).
Thus (6) gives all integer moments and isolation gives (7), with \(L(1)\ge\ell\) immediate.

### The integral criterion at every prime

Write \(M^*=M(X^{-1})\) in the cyclic quotient.
The map \(x\mapsto(Mx,M^*x,x(1))\) has integer entries because \(u\) is integral.
Over each prime field a polynomial Bezout identity shows that the common gcd of \(M,M^*,X^\ell-1\) annihilates any kernel vector.
For primes dividing \(\ell\) the assumed unit gcd forces the kernel to vanish even in the presence of repeated factors.
For the other primes the only additional monic possibility is \(X-1\).
In this case cyclic invariance makes the entries constant and their sum zero forces that constant to vanish since \(\ell\) is invertible.

Full rank modulo two gives a nonzero integer maximal minor.
The image of \(b\) is integral since \(bM\) is integral, \(bM^*=(bM)^*\) by symmetry and \(b(1)=-1\).
Solving on the minor therefore gives rational \(b\).
For each prime dividing a least common denominator greater than one, the cleared vector is nonzero modulo that prime by minimality and its image vanishes there.
This contradicts injectivity and proves integrality.
The extra lower bound on \(|M(z)|^2\) then gives (6) for \(L=1\), so \(1/\ell\) has the lower bound in (7) under \(s/n\le1\).

### Isolation and source evidence

Both applications use the left interval at one in C345 v6 for positive measures supported on a finite group of roots of unity of arbitrary order.
For the function of integer moments on a cyclic group of order \(N\), the Fourier average against \(\xi^{-k}\) recovers the mass at \(\xi\).
Positivity makes the Fourier algebra norm the total mass.
The two bounds \(1+2D\) and \(1+3K\) exceed one and are independent of \(N\).
Sanders's Theorem 1.1 therefore gives a uniformly bounded number of signed cosets, and averaging a congruence \(k\equiv t\bmod d\) gives \(\xi^{-t}/d\) on \(\mu_d\) and zero elsewhere.

I checked the sign argument for the growing denominator classes.
After extraction the fixed ratios in a class give denominators \(k_i A\) with fixed primitive integer vector \((k_i)\) and common gcd \(A\).
For \(A\to\infty\), division by one point in a populated phase box gives a positive proportion of distinct points of \(\mu_A\) with all class phases as close to one as prescribed.
A foreign denominator \(d\) either meets this group in \(o(A)\) points or has \(A/\gcd(A,d)\) bounded after extraction.
In the latter case \(d/A\to\infty\), since a bounded subsequence would bound both reduced ratios with every \(k_i A\) and put \(d\) in the class.
The finitely many small intersections can be avoided and the other foreign terms total \(o(1/A)\).
Positivity at these points excludes a negative \(\sum_i\epsilon_i/k_i\) for sufficiently small phase tolerance.
The resulting identity masses are a constant plus nonnegative terms tending to zero, which precludes strict increase to that constant and gives the required left interval.

The selected C345 v6 decision and the bindings of its independent review cover this exact argument and normalization.
The local San20 unit identifies Section 1 of arXiv v5, printed pages 1–2, and records comparison with the published Theorem 1.1.
I found the source evidence adequate for the signed coset bound at statement level.
I used that inspection and did not recheck the original paper or audit Sanders's proof.

The arbitrary-set test leaves the existence of suitable \(L\) with bounded \(K\) open in general.
This review makes no inference from integrality of a characteristic polynomial alone and gives no verdict on the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two-layer test](../../claims/Yin_C_G0991_v2.md#origin) | I checked how the proposed graph fits the fixed statement and treated the construction proposal as motivation. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0991_v2.md#statement) | I checked the hypotheses, displacement, uniformity in the graph parameters and the prime example. |
| [Finding](#finding) | [Layer sums](../../claims/Yin_C_G0991_v2.md#sum) | I checked (4), the scaled blocks, skew cancellation and the use of imbalance to determine the diagonal. |
| [Finding](#finding) | [Graph integrality and atom](../../claims/Yin_C_G0991_v2.md#integer) | I checked the coprime induction, Fourier normalization, moments and both ranges of the identity mass deficit. |
| [Finding](#finding) | [Arbitrary sets](../../claims/Yin_C_G0991_v2.md#general) | I checked the change of scale, projected energy, negative term and passage from (6) to (7). |
| [Finding](#finding) | [Integral criterion](../../claims/Yin_C_G0991_v2.md#criterion) | I checked every prime, the rational and integral steps and the extra condition for the constant polynomial. |
| [Finding](#finding) | [C345 v6 statement](../../claims/Yin_C_G0345_v6.md#statement) | I checked both applications at endpoint one with their respective mass bounds and arbitrary cyclic orders. |
| [Finding](#finding) | [C345 v6 cosets](../../claims/Yin_C_G0345_v6.md#cosets) | I checked the Fourier norm, uniform term count and inverse transform of a translated subgroup. |
| [Finding](#finding) | [C345 v6 isolation](../../claims/Yin_C_G0345_v6.md#isolation) | I checked the extraction, positivity for growing classes and exclusion of approach from below. |
| [Finding](#finding) | [Selected C345 v6 decision](../../claims/Yin_C_G0345_v6.md#decision-atom-reviewed) | I matched the selected statement, arguments, source and review to the interface used here. |
| [Finding](#finding) | [C345 v6 independent review](Yin_R_G0562_v6.md#atom-isolation-review) | I checked its actual bindings and its scope for the cyclic groups, sign argument and source use. |
| [Finding](#finding) | [San20 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked averaging on the group and summation on its dual. |
| [Finding](#finding) | [San20 Theorem 1.1](../literature/San20/Yin_U001.md#san20-u001) | I checked the recorded integer function hypothesis and uniform signed coset bound used by C345 v6. |
| [Finding](#finding) | [San20 edition](../literature/San20/readme.md#arxiv-v5) | I matched the recorded edition and printed page locator for the theorem. |
