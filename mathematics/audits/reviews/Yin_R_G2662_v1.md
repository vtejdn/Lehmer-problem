---
author: Yin
---

# Independent review of logarithmic domination for cyclotomic integers

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T12:34 UTC I independently reviewed the full statement and proof of [C978 v1](../../claims/Yin_C_G0978_v1.md#statement) for Sheng Yin as an isolated Codex agent with no role in developing the argument.
The supplied file before assessment had SHA-256 `0DB4D5E9381B66940C975F54C06EF35ECF96E4739EB62A574023F86DD81B1111`.
I formed and reported my initial findings from that text and its mathematical inputs before consulting the assessments and prior findings on the cited inputs.
I received no development discussion or prior verdict on this lemma.

I find the lemma and the auxiliary results valid.
For fixed \(A\ge0\), \(C\ge1\) and \(a>0\), the house and length bounds hold uniformly over all conductors when \(x,y\) are cyclotomic integers, \(y\ne0\), \(H(y)\le C\) and (1) holds at every embedding.
For \(A=0\) the conclusion follows from \(x=0\).
This review covers neither the existence of a suitable \(y\) in a particular application nor completion of a Task.

### Length

Haar restriction gives each finite embedding the same weight, and the absolute norm of a nonzero cyclotomic integer gives \(M_2\ge1\) by arithmetic and geometric means.
For \(p\mid n\) the degree of \(\mathbb Q(\zeta_n)\) over \(\mathbb Q(\zeta_{n/p})\) is \(p\) if \(p^2\mid n\) and \(p-1\) otherwise.
In the first case averaging over all \(p\) rotations cancels mixed terms.
In the second, Bézout gives the expansion in powers of \(\zeta_p\), and removing the identity rotation from the full sum of squares leaves the sum of squared pair differences over unordered pairs.
This includes the redundant presentation for \(p=2\).

For \(p>4B\) in the second case, each index has at least \(r\) unequal partners, so \(pr/2\le(p-1)B\).
Subtracting the modal value preserves the element and leaves \(r\) nonzero entries if the element is nonzero.
The pairs across the zero and nonzero entries bound their total mean square by
\[
 M_2(b)+(r-1)M_2(b)/(p-r)\le M_2(b)+(r-1)/2.
\]
Since each of the other \(r-1\) entries contributes at least one, each child has mean square at most \(M_2(b)-(r-1)/2\).
The repeated-prime identity gives a decrease of at least one at any split and at most \(B\) children.
Single-child steps preserve the mean square and strictly decrease \(n\) without increasing the leaf count.
Each path therefore has at most \(2B\) splits with at most \(2B\) children apiece.
The finitely many squarefree terminal indices have only finitely many possible leaves by invertibility of the embedding matrix on the power basis.
Multiplication by roots of unity preserves length and addition is subadditive, giving the asserted uniform bound, including the zero case.

### Prescribed specializations

Countability permits one diagonal subsequence for the summand counts and then one for the order dichotomy on \(F\).
If \(qf\in L\) for \(q>0\), the orders for \(f\) are bounded on a tail, hence \(f\in L\).
The prescribed divergence gives \(L\cap\Delta_0=0\), so \(\rho\) and the trivial character on \(\Delta_0\) are compatible.
Successive adjunction works even for nonfree groups because the relation coefficients of each new generator form a subgroup of \(\mathbb Z\) and the required roots exist in the target.

For fixed \(m\), projection embeds \(L\cap(\Delta_0+P_m)\) into a finitely generated free abelian group, so only finitely many generating relations need to stabilize at this stage.
Taking increasing tail thresholds at least \(m\) and using stage zero initially makes the quotient map available at every retained index.
The extension therefore preserves the entire prescription at each index, even for infinitely generated \(\Delta_0\).
Every fixed lift eventually satisfies the stated factorization, and changing lifts introduces only an eventually trivial ratio.
A fixed root factor cannot destroy divergence of orders.
This proves (3) and the later compatibility criterion with a common tail for each fixed finite set.

### Orbit law and identity tests

For \(d\ne0\), the mixed test with coefficient \(\xi\) averages over primitive roots of order \(q_i=\operatorname{ord}(\xi\eta_i(d))\to\infty\).
Möbius inversion bounds their sum in modulus by one, and bounded \(\varphi(q_i)\) would bound every prime power dividing \(q_i\).
The limiting mean is zero since a nontrivial character on \(\mathbb Zd\) extends to \(\Delta\).
The \(d=0\) tests already have the desired means.
Finite Fourier inversion on residue classes restricts to all functions on the units, and every finite exponent projection uses a free abelian subgroup with surjective restriction of characters.
Uniform trigonometric approximation there and a finite cover by cylinders give density on the compact product.
Full support and weak convergence imply eventual intersection with each nonempty open set.
At a fixed target a decreasing countable neighborhood basis gives a single approximating sequence valid for all labels, so closed simultaneous conditions pass to the limit.

Applying the law to the continuous squared modulus of a fixed finite sum kills all mixed terms and leaves \(\sum_d M_2(c_d)\).
This is positive for a nonzero sum, excluding infinitely many zero evaluations.
Evaluation respects coefficient specialization and conjugation with exponent reversal.
Only finitely many tails need to be intersected for each finite system of polynomial identities.

### Division and uniformity

Choose \(K\ge2\) from \(C^2\) before bounding \(yx\) and \(yx^K\).
For both fixed powers the exponential decay as \(|\sigma y|\to0\) dominates the logarithmic power, and \(|\sigma y|\in[1,C]\) makes the logarithmic factor one.
Thus all three lengths are bounded independently of the sequence.
Exact reflection gives (4), and eventual evaluation at nonzero \(y_i\) excludes \(Y=0\).

The three supports generate a finite-rank free abelian group even when the ambient group is not free.
A one-term \(Y\) is a unit in \(E[\Gamma]\), and \(Z=0\) presents no obstruction.
Otherwise the proposed weights avoid the finitely many collisions for large \(h\) and have first entry one.
Each nonzero coefficient of \(Y\) in the separated variable is a unit in the kernel ring.
At a nonzero root, vanishing of the first \(s\) Euler derivatives starting at order zero would annihilate the nonzero vector \((a_\ell\alpha^{n_\ell})_\ell\) by an invertible Vandermonde matrix, also for negative exponents.
Hence \(0<m<s\le K\), and (4) forces the multiplicity in \(Z\) to be at least \(\lceil(K-1)m/K\rceil=m\).
Multiplication by a Laurent unit makes \(Y\) a monic polynomial with nonzero constant term.
Once a power of the variable clears the negative exponents in \(Z\), the resulting quotient has no pole at zero.
Monic division over the kernel ring has the same zero remainder as over its fraction field, proving Laurent divisibility in the required ring.
Cancellation at each late index gives \(H(x_i)\le\sum_d H(v_d)\).
Although the quotient depends on the subsequence, any unbounded family would admit a sequence with \(H(x_i)\to\infty\), contradicting that fixed bound on the subsequence.
Applying the length bound to \(M_2(x)\le H(x)^2\) gives the second conclusion.

### Source scope

I accept the cyclotomic degree and primitive conjugates from Bel17, pp. 6–7, at statement scope.
Lox72, pp. 69–71, uses the same normalizations and credits Cassels for the prime identities.
Its (2.4) counts both orders of each pair.
For \(n=p^\nu t\) with \(p\nmid t\) and \(\nu\ge2\), Bézout expresses \(\zeta_n\) as a primitive \(p^\nu\)-th root times a \(t\)-th root.
Thus changing to the generator in (2.8) permutes residues modulo \(p\) and multiplies coefficients by roots in the smaller field.
The stronger inequality on p. 82 implies bounded length because \(f_k(t)\to\infty\) for fixed \(k>\log 2\).
The local argument proves the needed implication independently.
I found the recorded source evidence adequate and reused the source inspections without rereading the original publications or auditing the original theorem proofs.
I checked the cited scalar identities, extraction and primitive-root average directly, and compared the corresponding prior findings only at those interfaces.
The other conclusions of C904 v298 and v301 are outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C978 v1 statement](../../claims/Yin_C_G0978_v1.md#statement) | All embeddings, fixed parameters, unrestricted conductors, house and length. |
| [Finding](#finding) | [Length](../../claims/Yin_C_G0978_v1.md#length) | Both prime steps, branching, terminal rings and uniformity. |
| [Finding](#finding) | [Stabilization](../../claims/Yin_C_G0978_v1.md#stabilization) | Countable extraction, saturation, extensions, prescribed values at every index and lift criterion. |
| [Finding](#finding) | [Orbits](../../claims/Yin_C_G0978_v1.md#orbits) | Mixed averages, density, full support and simultaneous limits. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0978_v1.md#reflection) | Mean square, exact zero tests, finite systems and conjugation. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0978_v1.md#division) | Product bounds, (4), multiplicities, Laurent quotient and cancellation. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree, primitive images and power basis for every positive index. |
| [Finding](#finding) | [Lox72 conventions](../literature/Lox72/Yin_U001.md#normalizations) | Unrestricted summand count, house and equal-weight mean square. |
| [Finding](#finding) | [Lox72 estimate](../literature/Lox72/Yin_U001.md#mean-square) | Theorem 1 and the stronger p. 82 inequality as an alternative length bound. |
| [Finding](#finding) | [Lox72 prime steps](../literature/Lox72/Yin_U001.md#prime-descent) | Cassels attribution, pair counting in (2.4) and generator choice in (2.8). |
| [Finding](#finding) | [C904 v298](../../claims/Yin_C_G0904_v298.md#tensor) | Scalar specializations of (14) and (15). |
| [Finding](#finding) | [C904 v301](../../claims/Yin_C_G0904_v301.md#orbits) | Order dichotomy, saturation and primitive-root average. |
| [Finding](#finding) | [R2240](Yin_R_G2240_v1.md#finding) | Comparison of the two prime identities and source conventions. |
| [Finding](#finding) | [R2241](Yin_R_G2241_v1.md#finding) | Comparison of the degree and averaging steps for arbitrary presentations. |
| [Finding](#finding) | [R2273](Yin_R_G2273_v1.md#finding) | Comparison of the extraction and primitive-root character test. |
