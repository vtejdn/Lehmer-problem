---
author: Yin
---

# Review of separation from a rotationally periodic logarithm

At 2026-12-10T12:15 UTC an agent outside the proof development independently checked both sections of \(G0916\), physical version 2.
The inputs were the fixed statement and proof, the coefficient identity, the prime compactness criterion and the degree-preserving descent interface.
The reviewer received no development dialogue, author explanation or prior review finding for this proof.

<a id="finding"></a>
## The rotation estimate and its compactness consequence

The coefficient estimate (1) holds uniformly in the integer \(h\ge2\), including for \(r=1\) and for polynomials with roots on the unit circle.
The compactness consequence applies to the unscaled centered logarithms of completed polynomials when their positive measures \(k\,m(Q)\) tend to zero.

### The choice of rotation and the coefficient estimate

Write \(P(z)=\sum_j a_jz^j\).
The \(r\)-th power map on the \(h\)-th roots of unity has image of order \(m=h/\gcd(h,r)\ge2\).
The farthest point of this image from one is at chord distance \(2\sin(\pi\lfloor m/2\rfloor/m)\).
The distance is two for even \(m\), and \(2\cos(\pi/(2m))\ge\sqrt3\) for odd \(m\ge3\).
Choose any preimage \(\omega\) of a maximizing point.
Every nonzero term below \(r\) has exponent divisible by \(h\), so the first coefficient difference between \(P(\omega z)\) and \(P(z)\) is \(c=a_r(\omega^r-1)\).
Integrality gives \(|a_r|\ge1\), and translation by \(\arg\omega\) fixes each \(2\pi/h\)-periodic \(v\) up to equality almost everywhere.

For \(F=P\), \(G=P(\omega z)\), the normalized rational factors \(B_F,B_G\) from the fixed coefficient identity have constant term one.
Their constant boundary modulus is \(e^\varepsilon\) because rotation preserves the measure and the polynomials have constant term one.
Write their coefficients as \(b_j,d_j\) respectively, and put \(s=e^{2\varepsilon}-1\).
Parseval gives \(\sum_{j\ge1}|b_j|^2=\sum_{j\ge1}|d_j|^2=s\).
The degree-\(r\) coefficient of \(B_FzB_G'-B_GzB_F'\), divided by \(r\), is \(\sum_{j=0}^r(1-2j/r)b_jd_{r-j}\).
Its endpoints are \(d_r-b_r\), of modulus at most \(2\sqrt{s}\).
The terms with \(1\le j<r\) contribute at most \(s\) in absolute sum by Cauchy–Schwarz, including the empty sum when \(r=1\).

Since \(G/F=1+cz^r+O(z^{r+1})\) near zero, the normalized coefficient on the left side of the identity is \(c\).
The remaining term is the integral of twice the boundary-log difference against an exponential of modulus one times the analytic Fejér mean of \(B_F B_G\).
Its norm bound is \(2e^{2\varepsilon}\|f(\cdot+\arg\omega)-f\|_1\), using the nonnegative Fejér kernel of mass one and the boundary modulus of the product.
The logarithms at circle roots have integrable boundary values, as required by this coefficient identity.
Inserting \(v\) and using translation invariance bounds the norm of the difference by \(2\|f-v\|_1\).
This yields \(|c|\le2\sqrt{s}+s+4e^{2\varepsilon}\|f-v\|_1\), with the sign and factor in (1).
As \(\varepsilon\to0\) the lower limit is at least \(\sqrt3/4\), uniformly in the choice of \(h\) and \(v\).

### Completion and exclusion of compact approximations

A monic cyclotomic product and the minimal polynomial of an algebraic unit both have constant coefficient of modulus one.
Multiplying \(CQ^k\) by the required sign therefore gives a polynomial of the stipulated kind and preserves its boundary log.
Its measure is \(k\,m(Q)>0\).
For a primitive \(h\)-th root \(\xi\), membership in \(\mathbb Z[z^h]\) would imply invariance of the roots under \(\alpha\mapsto\xi\alpha\).
Choose any root \(\alpha\) of \(Q\).
Then \(\xi\alpha\) is nonzero, different from \(\alpha\), and nontorsion, so it would have to be another root of \(Q\).
The two conjugates would have the same \(h\)-th power.
In characteristic zero all embeddings are separable and the distinct conjugate \(h\)-th powers are precisely the conjugates of \(\alpha^h\), contradicting \([\mathbb Q(\alpha^h):\mathbb Q]=\deg Q\).
The argument uses only the support of the nontorsion roots and allows any cyclotomic multiplicities and any positive integer \(k\).

If the infima in (2) tend to zero, take near minimizers \(b_i,h_i\) with excess at most \(1/i\).
Each \(b_i(h_i\,\cdot)\) is \(2\pi/h_i\)-periodic in \(L^1\).
An infinite subsequence with \(h_i\ge2\) contradicts the uniform positive lower limit in (1) since \(k_i m(Q_i)\to0\).
Thus \(h_i=1\) eventually, and \(\|f_i-b_i\|_1\to0\).
Total boundedness of the fixed \(\mathcal K\), the finite initial segment and completeness of \(L^1\) imply relative compactness of the \(f_i\).
Returning to the monic signs gives the hypotheses of the fixed large-prime criterion even if the polynomials are reducible or have repeated roots.
Specifically, its contractions \(T_p\) tend uniformly to zero on compact subsets of centered \(L^1\), whereas (1) of that criterion bounds \(\|T_{p_i}f_i\|_1\) below by \(1/2-o(1)\) at primes \(p_i\to\infty\) with \(p_i k_i m(Q_i)\to0\).
Such primes exist, for example by taking the greatest prime at most \((k_i m(Q_i))^{-1/2}\) for all large \(i\).
This establishes the contradiction.
If the unrestricted gap fails, the cited descent gives degree-preserving nontorsion units of positive measures tending to zero.
An approximation as in (2) with one relatively compact set along such a sequence and completions of vanishing measure would therefore imply the gap.
The approximation hypothesis remains open, and the conclusion does not extend through this proof to the logarithms divided by \(k_i\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rotational separation](../../claims/Yin_C_G0916_v2.md#rotation) | Optimal chord for the selected rotation, first integral coefficient, Wronskian and Fejér terms, and uniform lower limit. |
| [Finding](#finding) | [Completed polynomials](../../claims/Yin_C_G0916_v2.md#completion) | Sign, root rotations, full power degree, variable multiplicities and exponents, dilation choices, compactness and conditional gap implication. |
| [Finding](#finding) | [Coefficient identity](../../claims/Yin_C_G0917_v5.md#coefficient) | Normalization at zero, Wronskian coefficients and boundary integral with the Fejér mean for complex polynomials of equal degree. |
| [Finding](#finding) | [Large-prime criterion](../../claims/Yin_C_G0909_v3.md#prime) | Incompatibility of relatively compact centered logs with positive measures tending to zero for monic integer polynomials of unit constant modulus. |
| [Finding](#finding) | [Unit descent](../../claims/Yin_C_G0911_v1.md#digits) | Reduction of a failure of the unrestricted gap to units retaining degree under every positive power. |
