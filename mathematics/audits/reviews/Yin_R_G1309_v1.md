---
author: Yin
---

# Independent review of the signed-shift determinant and its odd ideal norm

On 10 December 2026 at 22:21 UTC a reviewing agent examined the complete fixed text prepared for G0147 v56 on behalf of Yin.
The agent had no part in developing this proof and received only the fixed text, the assigned review scope and its mathematical dependencies.
No proof-development discussion, author explanation or earlier verdict on this text was consulted.

<a id="finding"></a>
## The norm and its arithmetic lower bound

The six sections establish their stated conclusions for the indicated powers of two.
The proposed bound on \(I^{1/n}\) remains the hypothesis of the sufficient condition for a Lehmer gap.

### Determinant and minimum

The signed shift has characteristic polynomial \(X^n+1=\Phi_{2n}(X)\), and its Fourier eigenbasis diagonalizes \(A^\top A+B^\top B\) with eigenvalues \(|F(u)|^2+|G(u)|^2\).
Reciprocity gives \(u^{-d/2}F(u),u^{-d/2}G(u)\in\mathbb R\).
The cross term in \(|F(u)+\sigma(i)G(u)|^2\) therefore vanishes at every embedding, including those with \(\sigma(i)=-i\).
The coefficient congruence makes \(W=F(\zeta)+(1+i)(G(\zeta)-F(\zeta))/2\) integral, and \(|1\pm i|^2=2\) yields \(\det(A^\top A+B^\top B)=2^nS^2\). [Full power coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits)
The single-order convex estimate applies to the maximum of the two log moduli with \(U=3\mu\) and total degree \(2d\).
The half log of the squared sum differs from this maximum by at most \(\log(2)/2\).
Subtracting \(\mu\) or \(2\mu\) from its Haar maximum mean gives the respective positive-part integrals in (1). [Prime-power orbit estimate](../../claims/Yin_C_G0147_v52.md#orbit)

Evaluation at all primitive \(2n\)-th roots gives Parseval with weight \(1/n\), and the product of the absolute values of a nonzero multiplier on this grid is \(|\det V(T)|>0\).
The arithmetic-geometric mean inequality thus gives exactly the denominator of (2) after taking the square root.
Clearing rational power-basis coefficients of \((F(\zeta)+iG(\zeta))^{-1}\) gives an integral multiplier of degree less than \(n\) with every summand in Parseval equal.
The pair has no common root because equality of a conjugate and a squared conjugate would imply \(h(\alpha)=2h(\alpha)\) for the nontorsion input. [Continuous multiplier infimum](../../claims/Yin_C_G0912_v3.md#coefficient-test) and [reciprocal power-sum estimate](../../claims/Yin_C_G0912_v3.md#reciprocal)

### Ideal cancellation and rational prime support

The column lattice for the two multiplication maps is exactly \(\mathfrak g=(W,\bar W)\), so its index gives the claimed greatest common divisor of maximal minors.
Conjugation and reciprocity give \(\bar W=\zeta^{-d}(F(\zeta)-iG(\zeta))/(1-i)\), which confirms the root-of-unity factor in \(Z\).
Dividing \((W)\) and \((\bar W)\) by \(\mathfrak g\) leaves coprime conjugate ideals of norm \(I\).
All archimedean absolute values of \(Z\) equal one, so the denominator ideal alone contributes \(n h(Z)=\log I\).
Both projective transformations between \(x=G(\zeta)/F(\zeta)\) and \(Z=(1+ix)/(1-ix)\) admit matrices with nonzero entries of modulus one at every place.
Each matrix has operator norm at most two at infinity and at most one at finite places for the maximum norm on coordinate vectors.
Applying the projective height estimate once to each matrix bounds the absolute height difference by \(\log2\), giving (3) by the single-order height estimate.

The unique dyadic prime is fixed by conjugation, so it cancels.
At odd primes the reduced primitive root retains its order \(q\), forcing every prime-ideal norm in \(I\) to be one modulo \(q\).
For \(\ell\equiv-1\bmod q\), conjugation is the Frobenius automorphism above \(\ell\) and fixes each such prime ideal.
If \(I=1\), \(Z\) is a unit all of whose conjugates have modulus one, hence is a root of unity.
For a power of two \(q\ge4\), every proper multiple of \(q\) has larger totient, so the roots of unity in \(K\) are precisely \(\mu_q\).
The two long gaps in the supports of \(F(\zeta)\pm iG(\zeta)\) have starting indices \(d,n/2+d\) modulo \(n\).
All within-block gaps have length at most \(d\), so translation preserving the support must preserve these two starting indices as a set.
The possible scalars \(\pm1,\pm i\) force a vanishing polynomial value or \(F(\zeta)=\pm G(\zeta)\).
The torsion-free hypotheses exclude vanishing, and \(d<n\), monicity and the unequal measures exclude equality up to sign.
Thus \(I>1\) and its congruence implies \(I\ge q+1\).

At an odd prime dividing \(S\), \(F(X)+iG(X)\) reduces to degree \(d\) over \(\mathbb F_{\ell^e}\) with \(e=1\) for \(\ell\equiv1\bmod4\) and \(e=2\) otherwise.
Its leading coefficient \(1+i\) stays nonzero, and its root of order \(q\) has degree \(\operatorname{ord}_q(\ell^e)\).
This power of two is at most \(d\), hence divides \(D\).
Writing \(D=2^s\), the factorization by repeated squaring gives \(v_2((\ell^e)^D-1)=v_2(\ell^e-1)+s\) as \(\ell^e\equiv1\bmod4\).
For \(e=2\), \(v_2(\ell-1)=1\), so the resulting divisor of \(\ell+1\) is \(q/(2D)\).
For \(e=1\) the divisor of \(\ell-1\) is \(q/D\).
The strict bound \(q>2D(Y+1)\) therefore excludes all primes up to \(Y\) from \(I\).

### Dyadic floor and numerical endpoint

At the unique place above two, \(v(\zeta-1)=1/n\).
In \(F(1+X)\), the coefficient at \(r\) is odd and every lower coefficient is even.
Since \(r\le d<n\), the term at \(r\) has the unique least valuation, including when \(r=0\).
This gives \(v(x-1)\ge 1+v_2(a)-r/n>1/2\), so \(v(1-ix)=v(1-i)=1/2\).
The identity \(Z-i=(1-i)(1-x)/(1-ix)\) gives the exact valuation of \(Z-i\), which is nonzero because \(d<n\) and \(F\ne G\).
At the dyadic place the contribution to the unnormalized sum of logarithms is at most \(-(n(1+v_2(a))-r)\log2\).
The archimedean sum is at most \(n\log2\), and the other finite positive terms sum to at most \(\log I\).
The product formula gives (4) with precisely these constants.
Under gap failure the degree-preserving construction supplies increasing degrees, \(v_2(a)\to\infty\) and measures converging to any chosen positive interior point.
For the prescribed smallest power of two \(n>4d\), \(r/n<1/4\) uniformly, so (4) contradicts bounded \(I^{1/n}\) along that sequence. [Dyadic construction](../../claims/Yin_C_G0147_v36.md#dyadic)

For the Lehmer example I recomputed \(G\) from the even and odd coefficients of \(F\), formed \(W\) modulo \(X^{16}+1\), and multiplied conjugate factors in the successive rings of ranks \(8,4,2,1\) by integer convolution.
In increasing degree the four resulting vectors were \((3,0,1,-1,-3,-1,-3,-1)\), \((8,-9,-24,-24)\), \((-80,111)\) and \((18721)\), in agreement with the text.
Direct fraction-free elimination on the two signed-shift matrices gave \(\det(A^\top A+B^\top B)=22968784715776=2^{16}(18721)^2\).
The primes \(97,193\) are distinct and both are one modulo \(32\).
Since they split completely and occur with exponent one in \(S\), neither can occur at both members of a conjugate pair dividing \(W\).
This yields \(I=S=18721\) from the ideal formula, which applies to this power of two even though \(16<4d\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed shift and Gram determinant](../../claims/Yin_C_G0147_v56.md#gram) | Integrality, diagonalization, norm normalization and both signs in the Haar comparison. |
| [Finding](#finding) | [Integer multiplier](../../claims/Yin_C_G0147_v56.md#multiplier) | Parseval normalization, determinant denominator and an attaining integer vector. |
| [Finding](#finding) | [Conjugate ideals](../../claims/Yin_C_G0147_v56.md#ideals) | Ideal cancellation, height comparison, congruence, exclusion of the dyadic prime and strict nontriviality. |
| [Finding](#finding) | [Odd prime support](../../claims/Yin_C_G0147_v56.md#support) | Residue degree over the field of the reduced \(i\), the two congruences and the arbitrary prime cutoff. |
| [Finding](#finding) | [Dyadic floor](../../claims/Yin_C_G0147_v56.md#digits) | Valuation of the denominator, product-formula constants and the conditional bounded-interval test. |
| [Finding](#finding) | [Order thirty-two example](../../claims/Yin_C_G0147_v56.md#example) | Powered coefficients, all norm remainders, split primes, asymmetric norm and the small-order scope. |
| [Finding](#finding) | [Power coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | Proof input for the integrality of \(W\) and the precision \(1+v_2(a)\) of \(G-F\). |
| [Finding](#finding) | [Single-order orbit and height estimates](../../claims/Yin_C_G0147_v52.md#orbit) | Proof input for the primitive-orbit log maximum in (1) and the quotient height in (3), with \(m(F)+m(G)=3\mu\). |
| [Finding](#finding) | [Dyadic construction](../../claims/Yin_C_G0147_v36.md#dyadic) | Proof input for the bounded-interval test under gap failure, including degree preservation and \(v_2(a)\to\infty\). |
| [Finding](#finding) | [Circle multiplier infimum](../../claims/Yin_C_G0912_v3.md#coefficient-test) | Comparison only with the separate continuous infimum using higher powers and constant-term normalization. |
| [Finding](#finding) | [Reciprocal power-sum estimate](../../claims/Yin_C_G0912_v3.md#reciprocal) | Comparison only between the Haar log maximum and univariate Mahler measures for equal-degree reciprocal pairs. |
