---
author: Yin
---

# Review of local power cycles, angular matchings and simultaneous cyclotomic resultants

On 10 December 2026 at 07:26 UTC, a reviewing agent outside the development of the three proofs examined their complete fixed statements and arguments for Yin.
The review used the three v1 texts and the cited mathematical inputs at the passages identified below.
The reviewer received no development discussion, exploration notes, author explanations or previous verdicts about these three proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local cycle statement](../../claims/Yin_C_G0906_v1.md#statement) | All hypotheses, the path formula, the two depth bounds and the Smith form. |
| [Finding](#finding) | [Local cycle proof](../../claims/Yin_C_G0906_v1.md#argument) | Frobenius depth, edge comparison, return at the shallowest vertex and invariant factors. |
| [Finding](#finding) | [Local cycle examples](../../claims/Yin_C_G0906_v1.md#sharp) | Both sharp endpoints for the same reciprocal quadratic and the same valuation of the return exponent. |
| [Finding](#finding) | [Angular norm bound](../../claims/Yin_C_G0907_v1.md#powered-orbit-norm-bound) | Norm and mean inequalities, equality example, totally positive endpoint and nearest-grid transport. |
| [Finding](#finding) | [Cyclic power matchings](../../claims/Yin_C_G0907_v1.md#cyclic-power-matchings) | Permutation iteration, finite lower bound, positivity threshold and equality example. |
| [Finding](#finding) | [Small powered points](../../claims/Yin_C_G0907_v1.md#small-powered-points) | Own degrees, equidistribution, angular mean, liminf and the uniform conditional gap. |
| [Finding](#finding) | [Finite pool statement](../../claims/Yin_C_G0908_v1.md#finite-pool-statement) | Simultaneous nonzero resultant growth at zero and prescribed logarithmic Mahler measure. |
| [Finding](#finding) | [Prime-index and diagonal formulas](../../claims/Yin_C_G0908_v1.md#prime-index-factor) | Cyclotomic resultant and power-map multiplicity, including order one. |
| [Finding](#finding) | [Subset construction](../../claims/Yin_C_G0908_v1.md#parity-and-directed-edges) | Noncollision, directed factors, degree budget, prime blocks and the degree-five example. |
| [Finding](#finding) | [Adjoining a nontorsion factor](../../claims/Yin_C_G0908_v1.md#irreducible-boundary) | Nonzero cross factors, normalized growth, squarefreeness and the irreducibility boundary. |
| [Finding](#finding) | [Translations of a primitive layer](../../claims/Yin_C_G0908_v1.md#single-primitive-layer) | Choice of order, translation invariance, positivity and the exact resultant. |

<a id="finding"></a>
## Conclusions of the three examinations

The arguments establish all three fixed statements under their respective hypotheses.

### Depth of a local power cycle

The distinct residue roots isolate a single nonunit factor in each evaluation of \(P\).
For the Frobenius edge this gives \(v(P(\alpha_i^\ell))=v(\alpha_i^\ell-\sigma\alpha_i)\).
Writing \(\alpha_i=\omega_i(1+z_i)\) makes the two error terms \((1+z_i)^\ell-1\) and \(\sigma z_i\) have respective valuations at least \(v(z_i)+1\) and exactly \(v(z_i)\).
Thus \(t_i=v(z_i)\), also for \(\ell=3\).
For an edge labeled \(q_i\ne\ell\), division by \(q_i\) preserves its valuation.
An exact power collision would force torsion by iteration of a finite-order Galois automorphism, so all the stated depths are finite.
These identifications agree with the [mixed-power noncollision](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities), the [unramified quotient](../../claims/Yin_C_G0241_v1.md#frobenius-repetition-hypotheses) and the [simple-root depth computation](../../claims/Yin_C_G0904_v244.md#local).

Modulo each \(\ell^k\), composing edges gives all prefix congruences and the final return.
Conversely, two successive prefix congruences imply the intervening edge, including the closing edge from the final return.
The equivalence is valid for a single edge and for repeated vertex occurrences.
All Teichmüller lifts match exactly on the edges, giving the common lower bound.
Starting the cycle at a vertex of least \(t_i\) gives the required upper bound because \(\omega_i^{Q-1}=1\) and the logarithm preserves valuation on \(1+\ell\mathcal O\).
For \(r>1\) the indicated triangular minor is a unit and the determinant is \(Q-1\).
These determine all invariant factors over the discrete valuation ring, with one independent variable for each vertex occurrence.
For \(r=1\) the only entry is \(q_0-1\).

The quadratic example has reciprocal roots with residue order four and \(v_5(\alpha^4-1)=1\), since \((\alpha^2-1)(\alpha^2+1)=(\alpha^2-1)5\alpha\).
The edge valuations at \(3,7\) are \(1,1\), and at \(19,59\) they are \(2,2\).
The two return exponents \(20\) and \(1120\) both have valuation one at \(5\).
This verifies sharpness at a single place.

### Angular displacement and cyclic matchings

In the field \(\mathbb Q(\alpha)\), the unit product formula gives \(d^{-1}\sum_i N|y_i|/2=Nm/d\).
The product of the normalized distances in the polar identity is the absolute nonzero integer norm of \(1-\alpha^N\), including when the powered point has smaller degree.
The elementary inequality follows by bounding the Euclidean length of the pair \((\sinh u_i,\sinh v_i)\) by its sum and then using the addition formula.
All logarithms have positive arguments.
Concavity of \(\log(2\sinh t)\), followed by concavity of \(\operatorname{arsinh}\) and of \(\sin(t/2)\) on the respective domains, gives the stated directions of both bounds.
The positive reciprocal conjugates \(\varphi^{\pm2}\) give equality.
The alternative endpoint follows because all conjugates of a square root of a totally positive unit are real, and its height is half that of the unit. [Reported totally real bound, equation (22)](../literature/Smy08/Yin_U002.md#smy08-restricted-height-gap)

Nearest-grid transport has cost \(\delta(N\theta_i,0)/N\) for each atom and attains the lower bound because the target masses are free.
Iterating the angular errors around a permutation of order dividing \(L\) gives coefficients \(p^{L-1-j}\).
A permutation preserves the uniform counting measure, so their mean yields \(F_N\le (p^L-1)\bar e/(p-1)\).
The explicit positive lower bound holds precisely up to the strict threshold \(b<\pi/3\), since \(\sinh(\log\varphi)=1/2\).
The example \(p=2,L=1\) recovers equality.

For varying powers the height tending to zero is the height of \(\beta_j=\alpha_j^{N_j}\).
The bounded-degree coefficient estimate and positivity of the height of every nontorsion point exclude a bounded-degree subsequence. [Northcott coefficient argument](../../claims/Yin_C_G0852_v1.md#fixed-function-own-degree-divergence)
Every \(\beta_j\) lies outside every proper algebraic subgroup of the one-dimensional torus.
The angular test function is bounded and continuous on \(\mathbb C^\times\), each conjugate of \(\beta_j\) has the same number of extensions to \(\mathbb Q(\alpha_j)\), and the Haar integral of the test is \(\pi/2\).
These facts verify the use of Bilu's theorem and the liminf for the scaled matching error. [Theorem 1.1 and orbit conventions](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures)
For \(N\le Ad\), a sequence with \(m\to0\) would satisfy the small-height hypothesis, which proves the nonquantitative gap at every fixed \(b_0<\pi/2\).
Neither gap supplies the required matching for a given orbit.
Bilu's theorem was used at its recorded statement and applicability scope.
The original proof of that theorem was outside this inspection.

### Simultaneous cyclotomic resultant growth

For \(q\nmid u\), evaluating the quotient \(\Phi_u(X^q)/\Phi_u(X)\) at each primitive \(u\)-th root by differentiation gives absolute product \(q^{\varphi(u)}\), since the derivative values are permuted.
The formula includes \(u=1\).
If \(p\mid s\), the map from primitive \(s\)-th roots to primitive \(s/p\)-th roots has constant fiber size \(\varphi(s)/\varphi(s/p)\), giving the induction and the diagonal contribution at every order divisible by \(p\). [Cyclotomic resultant and linear endpoints](../literature/Lou97/Yin_U001.md#lou97-u001)

The primes outside \(S\) distinguish the subsets, including after a primitive root is raised to \(p\).
Within the same subset the exponent of \(p\) drops by one, so every ordered factor is a nonzero integer.
For a toggle of \(q\in B_p\), the odd endpoint has \(p\)-adic exponent two and its powered roots cover the lower order exactly \(p\) times.
The target and powered-source orders are \(u,qu\) in either order.
The edge contributes \(p\varphi(u)\log q\), and the sum of the endpoint degrees is either \((1+p(q-1))\varphi(u)\) or \((q-1+p)\varphi(u)\), both at most \(pq\varphi(u)\).
For each \(q\) the pairs partition the subsets, and different toggles determine different ordered pairs disjoint from the diagonal.
The resulting sum of lower bounds therefore counts each chosen factor once.
Finite disjoint prime blocks of any required weight exist by divergence of the prime reciprocal sum after removing a finite set.
For \(\Phi_2\Phi_{12}\) at \(2\) the diagonal, directed and reverse contributions have absolute values \(32,9,1\), respectively.

After adjoining \(G\), torsion and nontorsion remain distinct under positive powers.
The cross resultants are therefore nonzero, and the internal resultant of \(G\) is nonzero by the [finite-order Galois argument](../../claims/Yin_C_G0217_v2.md#argument).
The normalized degree factor is at least \(1/(1+\deg G)\), so the lower bounds diverge simultaneously over the fixed finite pool while \(m(GF)=m(G)\).
These polynomials have cyclotomic factors.
Finally, \(\operatorname{rad}(N)\mid N/Q\) makes every allowed translation preserve coprimality of primitive exponents at each prime of \(N\).
Independent reindexing then gives the same absolute resultant, and complex conjugation pairs every primitive root for \(N>2\), giving the asserted positive sign.
One layer has normalized logarithm \(\log p\), whereas the unbounded contributions in the construction use distinct layers.
