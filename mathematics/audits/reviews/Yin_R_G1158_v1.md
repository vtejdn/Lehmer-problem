---
author: Yin
---

# Review of angular powering for a type IV output and its two inputs

On 2026-12-10T11:26 UTC an agent outside development of \(G0914\), physical version 5, independently examined its three fixed sections and the interfaces listed below.
The reviewer had previously reviewed version 4 of \(G0914\) and collaborated on the separate layer-energy calculation in version 8 of \(G0911\).
The present finding covers their use here and the proof in version 5, including its new example.
The reviewer received no proof-development discussion of version 5.

<a id="finding"></a>
## Angular cost transfer, the degree restriction and the cubic example

The two cofactor terms have the stated sign, the normalization of the squared transfer term is \((p^2-1)G/12\), and the degree and matching conclusions (3)–(5) follow under their stated hypotheses.
The cubic gives genuine type IV Salem outputs for all sufficiently large indices.

### The complete counts and the two differences of logarithms

For each choice \(J=P,Q\), the interlacing argument pairs the circle roots of \(F\) and \(J\) up to a bounded remainder, with bounded discrepancy on every arc.
The extra degree of \(F\) is included when centering the two counts.
The positive exterior and reciprocal interior roots of both lists project to zero turns, canceling with their multiplicities.
It follows that the mean-zero primitive \(N_F-N_J\) has bounded oscillation and essential supremum.
The distributional derivative of \(S_pN_B\) is the pushforward under multiplication by \(p\) of the centered measure, and \(S_p\) preserves the zero mean.
Thus \(D_p(B)=(S_p-I)N_B\), with operator norm at most \(p+1\) in \(L^\infty\).
Since \(N_F-N_J=N_R-N_H-N_{C_J/C_F}\), this proves (1) separately for each input.

With Fourier convention \(e^{2\pi i n t}\), integrating a centered counting measure divides its \(n\)-th Fourier coefficient by \(2\pi i n\) for \(n\ne0\).
Multiplication by the Hilbert transform symbol \(-i\operatorname{sgn}(n)\), followed by multiplication by \(\pi\), gives the coefficient \(-1/(2|n|)\) of the log-distance kernel.
Both projected boundary logarithms have mean zero, so their difference is \(\pi\mathcal H D_p(B)\).
For the signed cofactor ratio, the frequency layer \(e\ge1\) has valuation \(e-1\).
Before dilation its coefficient for the term with index \(u\) is \(-pu/(2|n|)\) on \(u\mid n,\ p\nmid n\), and zero elsewhere.
Summing over both signs with \(\operatorname{lcm}(u,v)\mid n\) gives covariance \((p^2-1)\pi^2\gcd(u,v)^2/(12uv)\).
Orthogonality between layers and the Hilbert isometry yield \(\|D_p(C_J/C_F)\|_2^2=(p^2-1)G/12\), also for negative grid exponents.
If the cyclotomic multiplicities agree at the orders divisible by \(p\), only prime-to-\(p\) factors remain in the signed ratio, which powering fixes.
Finally \(\inf_c\|D-c\|_1\) is the total circular transport cost for the two equal-mass lists in turns, and its change under adding a function is bounded by that function's \(L^2\) norm on the probability circle.
This proves (2), also when the degrees of \(H\) and \(R\) differ.

### Growth on divisible powers

Write \(L=(j+1)\log p-\log2\).
The integral power-difference estimate gives \(\|g_{R_{[p]}}-g_R\|_1\ge2L-(p+1)m(R)\).
The nonnegative errors from projecting each root list radially have respective integrals \(p\,m(R)\) and \(m(R)\).
Removing them costs at most another \((p+1)m(R)\).
The projected difference is exactly \(\pi\mathcal H D_p(R)\) in \(L^2\), so its \(L^1\) norm is at most \(\pi\|D_p(R)\|_2\).
These checks give both sides of (5).

For the upper bound, write \(Z\) for the \(k-2\) circle roots of the irreducible input minimum and put \(s_n=\sum_{z\in Z}z^n\).
At smoothing radius \(\rho=e^{-1/k}\), the diagonal log sum is \(O(k\log(2k))\) and \(|1-\rho z\bar w|^2\ge\rho|z-w|^2\) adds \(O(k)\) over distinct roots.
The absolute discriminant is at least one, and the factors involving \(r,r^{-1}\) have product at most \(r^2[4(r+1)^2]^{k-2}\).
Thus \(\sum_{n\le k}|s_n|^2/n\ll k(\log(2k)+\log r)\), since \(\rho^n\ge e^{-1}\) there.
The trivial bound on \(s_n\) contributes \(O(k)\) to the tail with denominator \(n^2\).
Adding the two projected positive roots replaces \(s_n\) by \(s_n+2\) and adds at most an absolute term after bounding the square by \(2|s_n|^2+8\).
Parseval and \(\|S_p\|_{2\to2}\le p\) now give \(\|D_p(H)\|_2\ll(p+1)\sqrt{k(\log(2k)+\log r)}\).
This calculation also accommodates \(k=2\), when \(Z\) is empty.
Combining this upper bound, (1), the cofactor energy and (5) recovers (3) with an absolute implied constant.

For fixed \(p\), bounded \(m(R)\) and \(G=o(j^2)\), the two errors in the transfer have combined \(L^2\) norm \(o(j)\).
Their Hilbert transforms therefore have combined \(L^1\) norm \(o(j)\).
This gives both \(\|D_p(H)\|_2\gg_{p,v}j\) and \(\|\mathcal H D_p(H)\|_1\gg_{p,v}j\).
In particular \(k(\log(2k)+\log r)\gg_{p,v}j^2\).
At bounded \(r\), separating \(k\ge j^2\) from \(k<j^2\) gives the stated degree conclusion.
Around a median the essential supremum of \(D_p(H)-c\) is at most \(k\) by the signed count on arbitrary arcs.
If the positive and negative parts have masses \(a_+,a_-\), their entropy sum is at most \(w\log(2k/w)\) by concavity, where \(w=a_++a_-\) is precisely the matching cost.
The entropy estimate yields \(j\ll_{p,v}w\log(2ek/w)\), in particular \(j\ll_{p,v}k\).
For \(w<j\), set \(y=j/w\) to get \(y\ll_{p,v}\log(2+k/j)+\log y\), which bounds \(y\ll_{p,v}\log(2+k/j)\) since \(\log y=o(y)\).
Together with \(w\ge j\) this proves (4).
These are conditional sequence bounds for each input whose cofactor energy has the specified size.

### The signs and the actual type IV witnesses

I checked Theorems 6.3 and 7.3 in the retained McKee–Smyth preprint, pages 14–17, for the consecutive quotient and the definition of type IV.
For the given cubic the values at \(-1,0,1,2,3\) have signs \(-,+,-,-,+\).
Its only possible rational roots are \(\pm1\), neither of which vanishes.
Thus the three simple real roots have the asserted locations and the exterior root is Pisot.
The product of the three roots is \(-1\), giving \(1/\theta=b|c|<b\) for compact roots \(b>0>c\).
Hence \(f(1/\theta)>0\) and \(f^*(\theta)>0\).
Also \(f,f^*\) are distinct monic irreducibles.
The source gives interlacing and the single positive exterior root of each \(T_k\) for all large \(k\), and \(T_k(\theta)<0\) places that root above \(\theta\).
The difference \(T_{n+1}-T_n=X^nf\) rules out any common root of consecutive terms, since a root of \(f\) would have to be a root of \(f^*\) and \(T_k(0)=1\).
The derivatives \(f'(1)=-2,\ (f^*)'(1)=-1\) and \(f(1)=-1\) give \(T_{n+1}(1)=-(n+2)\), excluding the extra common endpoint.
Finally \(T_{n+1}(\beta_n)=\beta_n^nf(\beta_n)>0\), so the larger exterior root is in \(Q\), as required for type 2 SS interlacing.

Expanding the cleared equation gives exactly \((X-1)(X^nf+f^*)\).
On the circle the ratio \(z^nf/f^*\) has modulus one and argument derivative \(n+O_f(1)>0\), since neither cubic has a circle root.
The argument principle gives winding \(n+2-1=n+1\), hence precisely \(n+1\) simple preimages of \(-1\).
The reciprocal polynomial of degree \(n+3\) has room for two other roots.
At \(\theta-\epsilon>1\) sufficiently close to \(\theta\) the negative \(X^nf(X)\) dominates for large \(n\), whereas at \(\theta\) the value is \(f^*(\theta)>0\).
This gives one positive exterior root approaching \(\theta\) strictly from below and, by reciprocity, its inverse.
Their minimum must contain both since it has unit constant term and all remaining available roots have modulus one.
Every other monic irreducible factor is cyclotomic by Kronecker.
For bounded degree and bounded measure there are finitely many monic polynomials by the elementary symmetric coefficient bounds.
The approach to \(\theta\) from strictly below therefore forces the degrees to tend to infinity, giving actual Salem minima eventually.
Removing the poles of the original equation can remove roots at \(1,-1\) only, since \(P,Q\) are coprime.
All nontorsion conjugates are thus solutions and every other nonzero solution is torsion, verifying the remaining requirement of Theorem 7.3.
The unique conjugate of largest modulus ensures degree preservation under powering, and the two limiting measures are \(\log\theta,\ p\log\theta\).

There are at most eight terms in the full completion.
The sector estimate for it and its complementary arcs gives a two-sided bounded centered count.
The multiplicity-sensitive sparse factor decomposition represents the full cyclotomic factor by a bounded number of signed rotated grids, each of which has centered arc count bounded absolutely.
Subtracting these signed counts gives \(\|N_{R_n}\|_\infty=O_f(1)\) and hence \(w_p(R_n)\le\|D_p(R_n)\|_\infty=O_f(p+1)\).
This example verifies bounded matching at fixed \(p\) for the initial and powered lists and supplies no claim of unbounded \(v_p(a)\) in a fixed measure interval.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Angular transfer](../../claims/Yin_C_G0914_v5.md#transfer) | Factor signs, complete counts, Hilbert normalization, signed layers and matching costs for both inputs. |
| [Finding](#finding) | [Restrictions on each input](../../claims/Yin_C_G0914_v5.md#input-degrees) | Powering depth, entropy inversion, projected moments, discriminant and the quantifiers in (3)–(5). |
| [Finding](#finding) | [Explicit sequence](../../claims/Yin_C_G0914_v5.md#actual-family) | Cubic signs, interlacing type, cleared equation, irreducibility, degree growth, sparse angle count and scope. |
| [Finding](#finding) | [Noncyclotomic core](../../claims/Yin_C_G0914_v4.md#core-moments) | One simple exterior pair for the complete input and output, and their cyclotomic complements. |
| [Finding](#finding) | [Semicircle pairing](../../claims/Yin_C_G0901_v575.md#circle) | Centered arc discrepancy for each complete circle-root list, including unmatched endpoints. |
| [Finding](#finding) | [Projection and Hilbert transform](../../claims/Yin_C_G0917_v2.md#angular) | Fourier sign, normalization in turns and zero-mean projected logarithms. |
| [Finding](#finding) | [Layer energy](../../claims/Yin_C_G0911_v8.md#layer-energy) | Exact covariance, orthogonality and extension to signed multiplicities. |
| [Finding](#finding) | [Circular transport](../../claims/Yin_C_G0917_v2.md#transport) | Unit mass at each occurrence and the infimum over constants. |
| [Finding](#finding) | [Radial error](../../claims/Yin_C_G0916_v1.md#projection) | Nonnegative radial correction and its integral for each of the two unit-constant polynomials. |
| [Finding](#finding) | [Power difference](../../claims/Yin_C_G0911_v7.md#difference) | Depth floor before removing the two radial corrections. |
| [Finding](#finding) | [Entropy upper bound](../../claims/Yin_C_G0917_v2.md#entropy) | Positive and negative parts after choosing a median. |
| [Finding](#finding) | [Input discriminant](../../claims/Yin_C_G0914_v4.md#upper) | Damping at \(e^{-1/k}\) and the energy of the compact roots. |
| [Finding](#finding) | [McKee–Smyth source unit](../literature/MS12b/Yin_U002.md#ms12b-u002) | Theorem 6.3 for consecutive quotients and the precise type IV requirement of Theorem 7.3, checked in the retained edition. |
| [Finding](#finding) | [Sparse sector estimate](../../claims/Yin_C_G0879_v1.md#angular-count) | Uniform centered counts with multiplicity for the eight-term completion. |
| [Finding](#finding) | [Sparse cyclotomic factors](../../claims/Yin_C_G0918_v2.md#sparse-values) | Full cyclotomic part represented by a bounded number of signed rotated grids. |
