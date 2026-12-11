---
author: Yin
---

# Residual mass on the Salem orbit of a filtered integral measure

<a id="finding"></a>
## Independent proof review

A separate agent working for Yin reviewed the complete fixed argument on 2026-12-11T11:38 UTC.
The reviewer had no part in developing the proof and received the fixed text, its cited inputs and the requested scope without development discussion, author explanations or earlier findings on this candidate.

For every positive integer \(b\), the unique exterior conjugate gives \([\mathbb Q(\tau):\mathbb Q(\tau^b)]=1\) by counting its occurrences among the embeddings.
The powered orbits have distinct exterior elements for distinct exponents, so they are disjoint, even on the unit circle.
Thus the filter preserves every Salem weight with its coefficient on a separate orbit, and cancellation of torsion leaves exactly \(N=d|A|\) nodes and variation \(HV\).
This holds again after the prime pushforward, and \(pA\cap A=\varnothing\) ensures disjointness between the two supports.
For either support polynomial \(D\), multiplication of the integral moment expansion by \(D\) gives an integral numerator with value \(v_xD'(x)\) at each node.
Its resultant has absolute value
\[
 |\operatorname{disc}D|\prod_x|v_x|\ge1.
\]
The arithmetic-geometric mean bound on the weight product gives the asserted square-root discriminant factor for each set of nodes.
Taking \(p\)-th powers of all roots preserves the elementary symmetric coefficients modulo \(p\), so multiplication by \(G\) on \(\mathbb Z[X]/(F)\) is a matrix divisible by \(p\), of size \(N\) and nonzero determinant.
Multiplication of both internal Vandermondes by this cross resultant gives the stated lower bound.
In the upper bound the row at \(x\) has norm at most \(\sqrt{2N}\max(1,|x|)^{2N-1}\), and the exterior logarithms over the two polynomials sum to \((p+1)E\mu\).
Dividing the logarithmic comparison by \(N\) first gives the coefficient \(2-1/N\), which implies inequality (1).

For a fixed filter any bounded subsequence of \(V\) contradicts (1) at a fixed prime larger than both \(\max A\) and twice the bound on \(HV\).
Consequently \(V\to\infty\), and primes \(p\sim2eHV\) give \(\log(p/(2HV))\to1\) and \((p+1)/V\to2eH\), proving (2).
Bertrand's open interval at the stated integer \(J\ge2\) ensures \(p>\max A\), \(p>4HV\) and \(p+1<2J+1\), as required for the strict finite bound.
For the matched return the weights are positive on all Salem roots and invariant under inversion, the positive-index ordinary moments of \(2\lambda\) are the integral coefficients of the kernel, and the zeroth sum is \(2(q+1)\).
Thus \(V=2R\) and the undoubled limit constant is \(1/(8eHE)\).

On the original support the same numerator formula gives \(w_\zeta=D_0'(\zeta)^{-1}H_0(\zeta)\) with \(D_0,H_0\in\mathbb Z[X]\), which proves membership in the cyclotomic field and equivariance.
For each occurring order \(r\), the hypothesis supplies a prime \(\ell\in P\) coprime to \(r\), possibly a different prime for each orbit.
The permutation induced by \(\sigma_\ell\) on the conjugates of the weight has every cycle length at most \(s\), hence dividing \(u=\operatorname{lcm}(1,\ldots,s)\).
The corresponding power pushforward therefore fixes the weighted orbit, and the commuting product kills the sum of all orbits, including an empty torsion set or an order-one orbit.
Distinct subset products of the prime powers give \(H=2^{|P|}\) and \(E=\prod_{\ell\in P}(1+\ell^u)\).
This proves the sufficient criterion for orders with at most \(j\) prime divisors as well as the \(1/(48e)\) specialization for rational weights of odd orders.
For each fixed squarefree \(Q>1\), infinitely many indices having no order divisible by \(Q\) would furnish one filter from its fixed prime factors and the fixed degree bound along that subsequence, contradicting \(R\mu\to0\).
The conclusion allows the witnessing order to vary with the index and with \(Q\).
In the uniform measure on all \(\ell\)-th roots, character summation gives moments \(1_{\ell\mid n}\), including \(n=0\), while the Salem moments are integral power sums.
The added torsion degree is \(\ell\) and the least period is \(\ell\), with the Salem degree fixed.
The estimate holds for each fixed annihilating filter in the stated generality.
The root-of-unity example realizes the asserted integral moment data.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Residual mass](../../claims/Yin_C_G0147_v182.md#mass) | Exact filter hypothesis, complex weights, finite and limiting estimates, and matched-return normalization. |
| [Finding](#finding) | [Filtered determinants](../../claims/Yin_C_G0147_v182.md#determinant) | Exact powered supports and variation, integer moments, norm divisibility, Hadamard and both prime choices. |
| [Finding](#finding) | [Torsion filters](../../claims/Yin_C_G0147_v182.md#filter) | Galois equivariance, orbitwise cancellation, constants, examples and the eventual-divisibility quantifiers. |
| [Finding](#finding) | [Powered Salem orbit](../../claims/Yin_C_G0904_v160.md#powered) | Full degree, injectivity and the unique exterior root for every positive exponent. |
| [Finding](#finding) | [Matched kernel weights](../../claims/Yin_C_G0147_v177.md#weights) | Positive retained weights, reciprocal symmetry, total mass and residual mass. |
| [Finding](#finding) | [Kernel moments](../../claims/Yin_C_G0147_v177.md#integer) | Integer germ and coefficient formula for all positive powers. |
| [Finding](#finding) | [Matched ordinary moments](../../claims/Yin_C_G0147_v178.md#returns) | Factor two and the zeroth moment for the full measure. |
| [Finding](#finding) | [Integral numerator](../../claims/Yin_C_G0147_v178.md#determinant) | Integer numerator, discriminant bound and the power congruence on the full-degree supports. |
| [Finding](#finding) | [Prime asymptotic](../../claims/Yin_C_G0904_v71.md#size) | The relative prime interval consequence of the prime number theorem, applied to a diverging positive real scale. |
| [Finding](#finding) | [Bertrand's postulate](../literature/Erd32/Yin_U001.md#erd32-u001) | Open interval at both endpoints for every integer threshold at least two. |
