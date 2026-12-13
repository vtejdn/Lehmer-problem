---
author: Yin
---

# Independent review of the degree count for Witt equalizers in Yin_C_G0928_v11

<a id="finding"></a>
## Whole-proof finding

**Pass for (6) and its stated consequences under (1)–(5).**
For the maximum ranks attainable at arbitrarily large primes under the successive degree count, I obtain
\[
                \sum_{i=1}^{N}a_i\le \frac{20r}{\zeta}
                                      \left(\frac{9C}{\eta}\right)^f .
\]
I found no unresolved mathematical premise or gap in the specified argument.
This finding supports adoption at that scope and makes no assessment decision.

Yin is the record author.
At `2026-12-13T06:19` UTC I completed an independent mathematical review as a Codex agent outside proof development, with no proposer discussion or development account.
I reviewed the entire [fixed candidate](../../claims/Yin_C_G0928_v11.md#statement), SHA-256 `C560D3773C011A94FA593E58D5ACAD03D6900C798F3369FCFBBCBC1105D7397D`.
I formed findings from the candidate, the actual Witt definitions and the original source passages before consulting the [source unit](../literature/Ope26l/Yin_U001.md#ope26l-u001).
I used no earlier proof verdict as support.

### Scope and source check

The same fixed integral menus must satisfy (3) and supply (4).
The [placewise choice](../../strategies/Yin_S_G0014.md#placewise-adelic-gluing) and [Witt recovery](../../strategies/Yin_S_G0015.md#target-and-mechanism) describe the motivation.
Neither a construction realizing these hypotheses nor a tensor estimate enters the argument.
For each target the differences run through its own prefix, including the target, and recovery is a full jet identity there.
All data through (3) precede the choice of prime.
The prime, decoder and row map may vary with the target, and both matrices may vary with the prime.
The maximum defining \(a_i\) ranges over finitely many possible ranks, with the specified zero convention.
If \(r<d\), even the value of the recovery identity is impossible.

I checked the [registered 11 December 2026 edition](../literature/Ope26l/readme.md) of OpenAI, *The abc conjecture*, directly at [§§2.1–2.3, pp. 9–11](../../literature/pdf/Ope26l.pdf#page=9).
The slot laws, scalar degree, integer map, inclusive jets and height normalizations match at their stated scope.
Theorem 2.1 chooses sufficiently large integral \(k\) before the dimension and aspect bounds \(F,A_0\), then specifies a length and height thresholds.
Its conditions (i)–(iii), including (2.1)–(2.2), require a totally imaginary field, full column rank and disjoint row blocks, matrices for every sufficiently large multiple of \(T_0\), and arbitrarily large primes with a common degree-one unramified place for all targets.
At each target the difference equations cover the whole list.
It puts no condition (5) on the decoder.
Here the base is \(\mathbb Q\), \(T\) is fixed, and the conclusion bounds ranks subject to (5).
I did not use or audit the general impossibility proof.
The extraction in [§3.3, Lemma 3.4, pp. 15–16](../../literature/pdf/Ope26l.pdf#page=16), identified in [v4](../../claims/Yin_C_G0928_v4.md#origin), is related.
It selects a nonzero component after taking a power, whereas v11 must preserve a prescribed constant in the zero component.
The attribution is adequate for the uses checked here.
Neither that lemma nor the fixed-row and derivative-ideal results of v4 supply a premise.

### Translation, elimination and repeated projection

For the [Witt conventions](../../claims/Yin_C_G0928_v4.md#witt), the \(j\)-th ghost sum differs from the substituted preceding sum by \(p^j(X_j+Y_j)\).
For \(h<j\), the congruence \(\phi(Z_h)\equiv Z_h^p\bmod p\) gains at least \(j-1-h\) powers of \(p\) on raising to \(p^{j-1-h}\) by binomial expansion.
The factor \(p^h\) gives the required precision \(p^j\), including \(h=j-1\).
Thus the recursion is integral and homogeneous of weight \(p^j\), with just \(X_j+Y_j\) involving slot \(j\).
Truncation preserves addition and the unit \((1,0,\ldots,0)\), hence the integer labels, including negative integers.
Their base is ordinary reduction.
Translation over \(\mathbb F_p\) has a triangular polynomial inverse and commutes with coordinatewise Frobenius.

At length \(j+1\), every last-slot total degree lies between zero and \(CT\).
For \(p>CT\) the Euler eigenvalues of positive degrees are invertible, so (7) kills each such monomial and fixes the entire degree-zero part, also for an empty product.
For the chosen degree set this linear operator commutes with constant matrix products.
After translation its Euler operator is \(\sum_u\Phi_{u,j}(\Delta)\partial_{\Delta_{u,j}}\), since only the corresponding last coordinate depends on that last increment.
The multiplier can have weight zero.
On an error of order strictly greater than \(A p^j\), each factor therefore leaves order strictly greater than the preceding cutoff minus \(p^j\).
Constants survive unchanged.
This costs at most one normalized unit per distinct positive degree across the matrix.
The result is independent of the last increments and uses exactly the shorter translation.

Now let \(A p^j\) denote the cutoff **after** elimination and subtract the required constant.
In the free basis \(\Delta^\beta\) over \(\mathbb F_p[\Delta^p]\), different residues have disjoint monomials.
Since \(\operatorname{wt}\beta\le f(p-1)\sum_{h<j}p^h=f(p^j-1)\), every coefficient has actual order
\[
                 > A p^j-f(p^j-1).
\]
Translation maps the coefficient subring onto itself in both directions, so the translated monomials also form a basis.
The inverse basis matrix has polynomial entries of nonnegative weights, preserving this strict inequality.
The coefficient of the zero tuple in the translated basis is \((F_0-c)(\Phi(\Delta^p))\), since \(\Phi(\Delta)^p=\Phi(\Delta^p)\).
Dividing by \(p\) gives order \(>(A-f)p^{j-1}+f/p\).
This proves the inclusive cutoff even at integral endpoints, in agreement with [v4's jet convention](../../claims/Yin_C_G0928_v4.md#derivatives).
An index merely at least the cutoff would not in general express that convention.

This projection is linear over \(\mathbb F_p\), fixes constants and divides the retained weights by \(p\).
Thus the next degree ceiling is \(CTp^{j-1}\), the same prime works throughout, and the successive sets are exactly those counted on \(LG\) in (5).
The two right sides stay \(0,L\).
The final cutoff is at least
\[
   \rho T-b(LG)-(s-1)f\ \ge\ \eta T-(s-1)f\ \ge\ 3\eta T/4
\]
by \(T\ge4fs/\eta\).
All intermediate normalized cutoffs suffice, and (8) follows.
At \(s=1\) no operation is needed and \(\eta=\rho\) is allowed.
At \(\eta=\rho\) condition (5) requires zero counted degrees.

### Rank gain and one minor at every place

The space of polynomial rows has dimension \(rQ\), with \(Jd\) Taylor coordinates per map.
Let \(D_i\) stack the difference maps through \(i\) and put \(U_i=B_i(S_{i,1})\).
The entries are integral because the Taylor coefficients use binomial integers and integral labels.
For each of \(D_i\) and \(\begin{pmatrix}D_i\\U_i\end{pmatrix}\) with positive rank, fix one nonzero minor of that rank.
When \(a_i>0\), choose a witnessing \(p>CT\) avoiding the finitely many prime divisors of the chosen minors.
Larger minors vanish identically, so both ranks persist.
Rank-nullity now gives \(c_i=\operatorname{rank}(U_i|_{\ker D_i})\) over that field.
Multiplying each row of \(G_0\) by \((X-z_i)^\alpha\), \(|\alpha|\le l_0\), preserves vanishing of every difference jet at its own label \(z_b\) for \(b\le i\) by the ideal property, even for coincident labels.
The degree is at most \(\lfloor CT\rfloor+l_0\le n\).
The images are \(\Delta^\alpha\) times the rows of \(L\), independent by the truncated monomial basis and full row rank.
This proves \(c_i\ge a_iJ\), trivially also at zero.
Only difference rows persist, so \(\sum_i e_i\le rQ\).

For each \(i\) the retained difference basis and the \(c_i\) additional independent rows admit a nonzero square minor on fixed columns.
For any alternative, each replacement changes its row by a rational combination of the retained difference rows through \(i\), still so on these columns.
Simultaneous replacement acts by a block unitriangular matrix of determinant one.
The resulting integer is identical for all alternatives at this step.
No denominator from the rational combinations enters a local bound, since the bounds use the actual integral replacement rows.
The minor may change with \(i\).

For an input monomial \(X^\gamma\) the scalar Taylor factor is \(\binom{\gamma}{\alpha}z_i^{\gamma-\alpha}\) when \(\alpha\le\gamma\), zero otherwise.
It has modulus at most \(2^n\exp(2nH_i/k)\) at infinity and at most one at every prime.
There are \(rQ\) entries per row.
With \(f\le T/4,\ n\le2CT,\ Q\le2^{n+f}\), the three logarithmic costs satisfy
\[
 \tfrac12\log r\le\zeta TH_i/8,\qquad
 \tfrac12\log Q+n\log 2\le(25/8)CT\log 2\le4CT\le\zeta TH_i/8,
 \qquad 2nH_i/k\le\zeta TH_i/8 .
\]
These use (2), \(H_i\ge H_1\ge32C/\zeta\) and \(k\ge32C/\zeta\), respectively.
Their sum is at most \(\zeta TH_i/2\).
A selected difference row at \(b\) therefore costs at most \(3TH_b+\log 2+\zeta TH_b/2\le5TH_b\).

For the appended rows choose an alternative minimizing the matrix norm at the place under consideration.
At infinity the product of Euclidean row lengths bounds the absolute determinant by orthogonalization.
At \(q\) each determinant term has \(c_i\) factors bounded by \(\min_l\|S_{i,l}\|_q\) and all remaining factors bounded by one.
The ultrametric inequality preserves the bound.
These local minima can be chosen independently because the integer is unchanged.
Each menu is finite and all matrices are nonzero, so only finitely many primes contribute.
Prime factorization gives zero for the sum of the log moduli of this integer, including the empty determinant \(1\).
Thus (3) gives (10), also when \(c_i=0\).
Dividing yields \(c_i\le(10/\zeta)\sum_{b\le i}e_bH_b/H_i\).
For each \(b\) the sum of \(H_b/H_i\) over \(i\ge b\) is at most \(\sum_{h\ge0}2^{-h}=2\).
Finally \(\eta T\ge4\) gives \(l_0\ge\eta T/4\), and \(n+f\le9CT/4\).
Each factor \((n+j)/(l_0+j)\) of \(Q/J\) is at most \(9C/\eta\).
Together these establish exactly (6).

### Consequences and limits

Taking \(L=I_d\) gives the full-output count, since every qualifying target contributes \(d\).
For \(0<\theta\le1\), every index with \(a_i\ge\theta d\) costs at least \(\theta d\) in (6), giving the stated exceptional count.
At any other index, a violation on arbitrarily large primes using any \(\lceil\theta d\rceil\) changed rows would witness that rank in (5).
This allows the basis, rows and decoder to change each time.
The exceptional primes form a finite union for the fixed list, with the conclusion vacuous wherever decoders eventually cease to exist.
For \(s=2\), remove any set of at most \((\rho-\eta)T\) positive last-slot degrees.
Take the span of coefficient vectors over all monomials of the **remaining positive degrees** and all input columns.
If its dimension were at most \((1-\theta)d\), its annihilator would contain \(\lceil\theta d\rceil\) independent rows.
Their product with \(G\) would satisfy (5), proving the strict span inequality by contradiction.

For fixed heights, polynomial growth of \(r\) in \(T\) gives \(\log r=O(\log T)\), hence the row condition eventually holds.
Bounded \(r/d\) controls the full-output count.
The exponential dependence on \(f\) describes a sufficient list length, with no necessity or optimality result.
In (1) the \(k\) threshold is independent of \(f\) while the \(T\) threshold depends on it.
The count concerns the successive projected matrices, with each last-slot degree bounded by \(CT\) at fixed parameters.
For \(s\ge2\) this argument gives no corresponding bound on targets whose decoders evade (5) in every positive rank.
Application to the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) still requires a construction meeting the joint hypotheses and exceeding the bound, or a further argument.
This review establishes no Task completion or proof-assistant verification.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v11.md#statement) | Entire proposition (1)–(6), quantifiers, numerical bound, full-output case and source scope. |
| [Finding](#finding) | [Decoder and degree count](../../claims/Yin_C_G0928_v11.md#degrees) | Inclusive prefix jets, successive projections, varying row spaces and arbitrarily large primes. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0928_v11.md#translation) | Ghost recursion, Euler elimination (7), zero component, all repeated losses and (8). |
| [Finding](#finding) | [Ranks](../../claims/Yin_C_G0928_v11.md#ranks) | Both ranks under reduction, truncated multiplication, independent images and (9). |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0928_v11.md#determinant) | Common minor, placewise estimates, (10), height sum and all constants in (6). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0928_v11.md#consequences) | Exceptional targets and primes, strict two-slot span estimate, parameter order and limits. |
| [Finding](#finding) | [Witt conventions](../../claims/Yin_C_G0928_v4.md#witt) | Formal slots, weights, addition, truncation and integer labels used by v11 only. |
| [Finding](#finding) | [Jet convention](../../claims/Yin_C_G0928_v4.md#derivatives) | Strict error order for inclusive jets only. |
