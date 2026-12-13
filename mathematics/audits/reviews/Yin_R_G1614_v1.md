---
author: Yin
---

# Consecutive cyclotomic orders, prediction energy and Euler prefixes in C917 v81

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T02:49 UTC a Codex agent for Sheng Yin independently reviewed the entire [fixed candidate](../../claims/Yin_C_G0917_v81.md#statement), SHA-256 `64A413B06EB19427C517D2DE17B8B45A65F9875669127FC07CCAADB9884B0CED`.
I took no part in the proof development and received the object and review requirements without proposer discussion.
I checked the statements, reconstructed the proofs and assessed the premises in the cited materials before consulting their review findings.

**Mathematical verdict.**
I recommend acceptance of the unchanged mathematics at its stated scope.
I found no gap in (1)–(6), the determinant consequence or the finite and single-germ examples.
The tail estimate for signed blocks uses unit signs, whereas survival of the primitive nodes allows arbitrary nonzero integral exponents.
The attribution findings below are separate from mathematical validity.
This review makes no adoption and gives no completion finding for the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Inputs, degree and determinant conventions

The comparison described as pending at line 13 now has a [proved decision](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) selecting [R1613](Yin_R_G1613_v1.md#finding).
I checked the v80 proof at the interfaces below and used that independent whole-proof review for the underlying comparison.
Removing the assessment and reversing just the three attribution edits in memory from v80 with SHA-256 `73C34AF6F6784C90AAACB08CC0FD8AA07559AE6E0CBE69B5AB7CB7B83169EF0C` reproduced the exact hash recorded in R1613.
The added Ptolemy, monomial divided-difference and Hadamard citations leave the estimates unchanged.

The full node set includes each order dividing some \(q_j\), with each point taken once.
Different primitive orders are disjoint, and the normalization at zero agrees with the product of \(1-\bar\zeta z\) over the nodes, including the factor \(1-z\) at order one.
For any finite set the distinct simple factors identify admissible products \(BD\) exactly with polynomials of degree at most \(M=N+r\), constant term one and zero at every node.
Probability length makes squared norm the sum of squared coefficient moduli, so \(E_N\ge1\) and nesting makes it nonincreasing.

At total degree \(\ell\ge r\) the matrix \(U\) of powers \(1,\ldots,\ell\) is the node diagonal times \(V_\ell\).
The first \(r\) columns of \(V_\ell\) give full row rank and \(\Delta_r=\prod_{i<j}|z_i-z_j|^2\).
The squared least norm of the nonconstant coefficients solving \(Uc=-\mathbf1\) is \(\mathbf1^*(UU^*)^{-1}\mathbf1\), by taking the solution perpendicular to the kernel.
Restoring the constant column gives \(E_{\ell-r}=\det(UU^*+\mathbf1\mathbf1^*)/\det(UU^*)=\Delta_{\ell+1}/\Delta_\ell\).
Thus the doubling average uses exactly the predictor degrees \(m-r,\ldots,2m-1-r\) for \(m\ge\max(1,r)\).
All empty determinants are one.

In [v80 (1)–(3)](../../claims/Yin_C_G0917_v80.md#comparison) the lower scale is \(128M\), with no separation hypothesis.
The disk radius \(k/M\) covers the selected chords of length at most \(2\pi k/(128M)\).
The logarithmic loss after translation and integration has coefficient \(2\log(128/(2\pi))-3-2\exp(-3)>11/5>1+2/(\exp(1)-1)\), sufficient for the stated lower constant.
For the upper scale let \(K\) be the sum of squared lengths of the occupied grid runs, measured in grid points.
Their disjoint arcs give \(r\le K\le\mathcal P_m\).
The same positive product of scaled within-run distances cancels between the two square-root Gram bounds, leaving \(\log(\Delta_{2m}/\Delta_m)\le r\log 2+14K\le15\mathcal P_m\).
The application to \(\log E_N\) in v80 (3) uses \(m=\lfloor M/2\rfloor\ge\max(1,2r)\).
The counterexample's different \(m\) uses only (2) of v80.

### Consecutive orders and disjoint arcs

Summing \(Q+j\) gives (1) and \(1/L\le S/N<2/L\le1\).
Both specified grid products have \(r\le S\).
For a larger allowed set, \(LtQ\le M\le2LtQ\) still holds.
For every reduced \(a/d\) in the stated range, \(aq\equiv-b\bmod d\) selects one residue class, including the unrestricted class at \(0/1\).
The \(t\) consecutive integers give at least \(k_d=\lfloor t/d\rfloor\) representatives.
The fractions \(a/d+b/(dq)\) decrease strictly and \(dp-aq=b\) makes them primitive for \(b=1\).
No coprimality for \(b>1\) is needed.

The offset from the left endpoint is positive and at most
\[
 \frac{bt}{dQ(Q+t)}<\frac1{1024dLQ}
 <\frac1{512dLQ}\le\frac{k_d}{128M}\le\frac1{128dLQ},
\]
using \(t/(2d)\le k_d\le t/d\).
Consecutive \(b\)'s start \(1/(d(Q+t))\) apart, greater than the last bound since \(Q+t<2Q\).
Even the last right endpoint is less than \(1/(dt)\) beyond \(a/d\), by \(J\le Q/(1024Lt)\) and the upper length bound.
Distinct ordered reduced fractions are at least \(1/(dd')\ge1/(dt)\) apart in this direction, including comparison with \(1/1\).
Thus the lifted fractions are distinct modulo one within each arc, the arcs do not wrap or overlap, and each required count is at most \(r\).
These are admissible half-open arcs for the actual enlarged \(M\).

Sorting \(j/n\) by reduced denominator gives \(n=\sum_{d\mid n}\varphi(d)\) including \(\varphi(1)=1\).
Division by \(n^2\) and summation through \(t\) give the displayed harmonic identity.
The inner sum is at most two by integral comparison, so \(\sum_d\varphi(d)k_d^2\ge t^2H_t/8\).
The arcs for \(b=1\) give \(t^2H_t/(1024M)\), and \(Q=1024Lt\) gives \(M\le2048L^2t^2\), hence the denominator \(2^{21}L^2\) in (2).
For full grids all \(J\) layers contribute, so \(J\ge Q/(2048Lt)\) and \(M\le2LtQ\) give the denominator \(2^{22}L^2\) in (3).
This includes \(t=1\), \(J=1\) and arbitrarily large \(Q\) in (3).

For the chosen \(L\), \(H_t\ge\log(t+1)\), \(L^2\sim\sqrt{\log t}\) and \(S/N\to0\) uniformly in the indicated range.
The logarithmic minima therefore diverge for both asserted sequences.
With \(m=\lfloor N/2\rfloor\) one has \(r=o(m)\) for these products and eventually \(m\ge\max(1,r)\).
The average dominates \(\log E_{2m-1-r}\ge\log E_N\), since \(0\le2m-1-r\le N\).
This disproves the proposed uniform doubling estimate as well.

### The discriminant bound for arbitrary orders

Partitioning the roots of \(z^q-1\) by exact order and dividing by the monic integral factors for proper divisors proves integrality inductively, starting with \(z-1\).
Their constant terms are integer units since their product over all divisors is \(-1\).
The grid operations in the proof preserve unions of complete primitive classes, so the monic gcd, quotient and lcm used there are integral.

For monic squarefree \(F\), evaluation at its roots diagonalizes multiplication modulo \(F\) over \(\mathbb C\).
For integral \(F,C\) its matrix for multiplication by \(C\) in the power basis is integral.
Hence \(\prod_{F(x)=0} C(x)\) is a nonzero integer for disjoint roots.
Taking \(C=F'\) gives \(D(F)=|\prod_{F(x)=0}F'(x)|\), because each unordered pair contributes twice to the absolute derivative product.
For monic squarefree \(C\) disjoint from \(F\), splitting the pairs for \(FC\) gives the squared absolute cross product in addition to \(D(F)D(C)\).

In the lcm step \(A=G(A/G)\), the new \(C\) is disjoint from all of \(A\).
The squared cross product with \(A/G\) is at least one, so
\[
 \frac{D(AC)}{D(A)}
 \ge D(C)\left|\prod_{G(x)=0}C(x)\right|^2
 =\frac{D(GC)}{D(G)}.
\]
The numerator is \(q^q\) since all \(q\) derivative moduli equal \(q\).
For \(s=\deg G=q-k>0\) the square Vandermonde has squared row norms \(s\le q\), giving \(D(G)\le q^s\).
The gain is at least \(q^k\), including \(q=1\), \(G=1\) and a redundant order with \(C=1\) and \(k=0\), using empty products.

The increments sum to \(r\), so \(k_j\le q_j\) and convexity of \(x\log x\) extended by zero give
\[
 \log\Delta_r\ge\sum_j k_j\log q_j\ge\sum_j k_j\log k_j\ge r\log(r/t).
\]
The \(r\) row norms squared at length \(N+r+1\) are \(N+r+1\).
Telescoping from \(\ell=r\) through \(N+r\) gives \(N+1\) log energies, each at least \(\log E_N\).
Together these bounds give (4) even at \(N=0\).
With \(x=r/(N+1)>0\) its right side is \(x\log t+x\log(1+x)+x\log(1/x)\), tending to zero under \(r\log(2t)=o(N)\).
For a general positive-degree squarefree cyclotomic product, integrality alone gives \(\Delta_r\ge1\) and hence the stated weaker upper bound.
The stronger gain used complete grids.

### Arithmetic progressions and the line count

Take any subset of the full grids of \(q_j=q_0+hj\) with \(q_0,h,t\) positive integers.
For integer \(m\ge8tR\), \(r\le S\le tR\) permits the occupancy definition.
Disjoint singleton arcs cost at most \(r\).
For each other arc choose exactly its prescribed \(k\ge2\) distinct nodes, even if it contains more, and one representing order for each.
Since \(k/m\le1/8\), the lift starting at \(0\le\alpha<1\) is unique, with numerator \(p_0\) or \(p_0+q_j\) as required at zero.
Grid spacing gives at most \(1+q_j k/m\) points from grid \(j\), so
\[
 k\le t+Sk/m,\qquad k\le8t/7,\qquad Rk/m\le1/7.
\]
Thus no index repeats, as its lifted numerators would differ by an integer of absolute value strictly between zero and one.

The strip in \((j,p)\) has width \(t\) and vertical thickness \(Rk/m\), so its area is at most \(k/8\) independently of the shear.
A noncollinear hull with \(v\) extreme vertices starts with \(v-2\) triangles.
Inserting a point on a boundary edge adds one, on an interior edge adds two, and inside a triangle adds two.
With all \(k\) points inserted, the nonzero integer edge determinants force area at least \((k-2)/2>k/8\) for \(k\ge3\).
This verifies directly the argument compared with [C345 v351](../../claims/Yin_C_G0345_v351.md#area) and [its review](Yin_R_G0562_v352.md#carrier-density-review).
It uses no theorem about the polynomial in that claim.
Two distinct points already determine a line, and \(t=1\) precludes even this case.

The primitive direction \((d,a)\) with \(d>0\) exists because the indices are distinct.
Coprimality makes every integral difference a whole multiple, giving \(1\le d<t\).
Subtracting the strip offsets and dividing by the absolute value of the nonzero integer multiplier yields \(|a-\alpha hd|<Rk/m<1\).
As \(0\le\alpha<1\), every allowed integer satisfies \(0\le a\le hd\), with both endpoint slopes included in the count.
The constant \(dp-aj\) gives \(b=h(dp-aj)-aq_0\), with \(b\equiv-aq_0\bmod h\).
The formula \(p/q_j=a/(hd)+b/(hdq_j)\) excludes \(b=0\) by distinctness.
The extreme indices differ by \(\ell d\) with \(\ell\ge k-1\).
Their orders differ by \(h\ell d\), so the angular difference is \(|b|\ell/(q_-q_+)<k/m\).
Consequently \(0<|b|<2R^2/m\) since \(k/(k-1)\le2\).

Since \(g=\gcd(h,q_0)\) divides \(b\) by the congruence, both signs together give at most \(2\lfloor2R^2/(mg)\rfloor\) nonzero multiples of \(g\).
For fixed \(d,b\), division by \(g\) specifies one class of \(a\) modulo \(h/g\) since \(\gcd(q_0/g,h/g)=1\), with no restriction for modulus one.
There are at most \(gd+1\le2gd\) choices even with both endpoints, giving at most \(8dR^2/m\) triples for that \(d\).
For each admissible triple, \(dp-aj=(b+aq_0)/h\) has integral right side and fixes \(j\) modulo \(d\) since \(\gcd(a,d)=1\), including the vacuous case \(d=1\).
Each such \(j\) then fixes \(p\).
There are at most \(\lceil t/d\rceil\le2t/d\) such pairs.
Each pair gives just one circle point, so disjoint arcs assigned to this triple cannot reuse it, regardless of other possible representations or lifts.
Their sum of counts is at most \(2t/d\), hence their sum of squares is at most \((2t/d)^2\).
Summation gives \(r+32t^2R^2H_{t-1}/m\) with the empty sum zero, proving (6) with \(H_t\) after taking the supremum.

For the empty subset \(E_N=1\).
Otherwise \(N\ge32S\) gives \(m=\lfloor(N+r)/2\rfloor\ge N/2\ge16S\ge8tR\) and \(m\ge2r\), since \(2S=t(q_0+R)\).
The \(15/m\) factor in v80 (3) gives \(15r/m+480t^2R^2H_t/m^2\).
Using \(m\ge N/2\) and \(tR\le2S\) gives precisely \(30\) and \(7680\) in (5).
When \(S=o(N)\) the threshold holds eventually and \(H_t\le1+\log t\) gives the absolute big-O estimate.
On the consecutive blocks the quadratic term has order \(H_t/L^2\), diverging for the chosen \(L\) even as \(r/N\to0\).
The upper bound still requires \(N\ge32S\).
For sparse selections the width \(t\) and the sum \(S\) refer to the containing progression throughout.

### Prefixes of integral Euler products

In [v22](../../claims/Yin_C_G0917_v22.md#euler), dividing out the assigned factors leaves an integral unit whose coefficient at the next degree \(q\) is \(-e_q\).
Both signs preserve integrality and only finitely many factors matter in any degree.
This proves existence and uniqueness in the required formal ring, consistent with [R1522](Yin_R_G1522_v1.md#finding).
For \(H\) the sum is finite, and \(-z\) times the logarithmic derivative gives \(e_q qz^q/(1-z^q)\) per factor.
The geometric series gives exactly the sum of \(qe_q\) over \(q<N\) dividing \(n\).

At a primitive \(d\)-th root \(\zeta\) put \(s_d=\sum_{q<N,\ d\mid q}e_q\).
Every contributing binomial vanishes simply, so the local expression for \(-zH'/H\) is \(-zs_d/(z-\zeta)-zU'/U\) with \(U\) a local unit.
Thus the residue is \(-\zeta s_d\), and cancellation is exact when \(s_d=0\).
There are no other finite poles.
In particular
\[
 B_H=\prod_{s_d\ne0}\frac{\Phi_d(z)}{\Phi_d(0)},\qquad
 \deg B_H=\sum_{s_d\ne0}\varphi(d).
\]
This covers \(d=1\) and an empty prefix, including \(N=1\).
The sign is opposite to the positive logarithmic derivative in [v79](../../claims/Yin_C_G0917_v79.md#powers), with exactly the same surviving nodes as in [R1609](Yin_R_G1609_v1.md#finding).
No hypotheses on a rational power model or estimates for its discrepancy are imported.

For the isolated block, \(Q+t-1<2Q\le N\), so distinct occupied orders cannot divide one another.
At each such order \(q\) the sum is \(e_q\ne0\) regardless of its sign or size.
Other surviving nodes raise the degree to at most \(S\), within (2).
For the unit signs at lines 313–324 the triangle inequality gives the uniform bound \(S/n\le S/N\) after division by \(n\ge N\).
The extension \(G=H(1-z^N)\) has \(G-H=-z^NH\), with first coefficient \(-1\) at \(N\).
Its additional logarithmic derivative term contributes \(N\) there, so the normalized coefficient is \(1+O(S/N)\).
This conclusion uses the preceding unit-sign bound.
It would fail for unrestricted sizes, for example with \(e_Q=N/Q\) and all other block exponents one, since \(Q\mid N\) then gives a normalized contribution of one from \(Q\) alone.

In the single product both \(Q_i\) and \(N_i\) tend to infinity with the selectable \(t_i\).
The finite previous support and sum therefore allow both recursive conditions simultaneously with \(t_i\to\infty\).
Each block ends before \(N_i\), and the next begins after \(N_i\).
This gives coefficientwise stabilization and exactly the indicated Euler orders by uniqueness.
At the cut before \(N_i\), the total occupied weight is
\[
 W_i=S_i+\sum_{j<i}(S_j+N_j),\qquad W_i/N_i\le S_i/N_i+1/(i+4)\longrightarrow0.
\]
All exponents are one, so even coincident roots from earlier blocks cannot cancel.
Thus the current primitive block survives, \(\deg B_{H_i}\le W_i\le N_i\) eventually, and (2) applies with the entire prefix.
The normalized tail for \(H_i\) is bounded by \(W_i/N_i\) uniformly for \(n\ge N_i\).
At \(N_i\) the new factor contributes exactly \(N_i\) and later factors contribute zero.
A polynomial clearing the finite poles must contain \(B_{H_i}\), hence the diverging minimum excludes squared norm \(1+o(1)\) at the specified total degree.
This obstruction concerns formal prefixes with torsion divisors and supplies neither a sequence of positive Mahler measures tending to zero nor a uniform gap.

### Source completeness

The fixed text identifies the project arguments.
For source attribution the following classical steps lack explicit external locators in v81.
The identifications below are available for the responsible author's citation and bibliography follow-up.

- [Bell, *Cyclotomic polynomials*, pp. 3 and 6, Theorem 7](../literature/Bel17/Yin_U001.md#bel17-u001) covers the divisor factorization and monic integrality at positive integer orders in lines 134–138.
  I used the recorded inspection, with no need for irreducibility or a field discriminant formula.
- [Milne, *Fields and Galois Theory*, v5.10, p. 58, Propositions 4.35(b) and 4.36](https://www.jmilne.org/math/CourseNotes/FT.pdf#page=58) identifies the product in lines 144–151 as the monic resultant and the absolute derivative product as the absolute discriminant.
  The leading factor is one and the sign disappears in absolute value.
  The integral multiplication matrix is verified locally.
- The two row bounds at lines 162 and 172 follow from [Hadamard's inequality, Lin and Sinnamon, arXiv:2007.13155v1, §1, (1), p. 1](https://arxiv.org/pdf/2007.13155v1#page=1).
  Both nonempty row Gram matrices are Hermitian positive definite by the square minor, and orthogonalizing rows can only decrease each residual length.
- For the integral Euler expansion used via v22, [Sokal, arXiv:1106.1003v2, §1, p. 3, immediately before Conjecture 1.4 and footnote 1](https://arxiv.org/pdf/1106.1003v2#page=3) states the unique factorization with \(c_q=-e_q\).
  The conjecture itself plays no role.

I checked the latter three source statements at the indicated passages.
The local arguments and the reviewed inputs above suffice independently of these attributions.
I found no unresolved external mathematical premise.
I did not audit whole external works, establish priority, verify subsequent applications or undertake proof-assistant formalization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Entire v81 statement](../../claims/Yin_C_G0917_v81.md#statement) | All hypotheses and conclusions (1)–(6), the determinant consequence, both Euler examples and their limits. |
| [Finding](#finding) | [Grids](../../claims/Yin_C_G0917_v81.md#grids) | Full and primitive sets, normalization, harmonic numbers and total degree for enlarged sets. |
| [Finding](#finding) | [Consecutive blocks](../../claims/Yin_C_G0917_v81.md#block) | Parameters, two ranges of orders, extra nodes, both divergence assertions and doubling argument. |
| [Finding](#finding) | [Disjoint arcs](../../claims/Yin_C_G0917_v81.md#arcs) | Congruences, primitive survival, lifted counts, lengths, separation and endpoints. |
| [Finding](#finding) | [Totient sum](../../claims/Yin_C_G0917_v81.md#totient) | Denominator one, harmonic identity, floor estimates and both constants in (2)–(3). |
| [Finding](#finding) | [Arbitrary orders](../../claims/Yin_C_G0917_v81.md#discriminant) | Full statement and proof of (4), sufficient limit, integral factors and weaker squarefree estimate. |
| [Finding](#finding) | [Absolute discriminant](../../claims/Yin_C_G0917_v81.md#absolute-discriminant) | Resultant and derivative products, empty products, lcm increments, convexity and exact telescoping. |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G0917_v81.md#progression) | All subsets, threshold and constants in (5), uniform asymptotics and comparison with (3). |
| [Finding](#finding) | [Lift and collinearity](../../claims/Yin_C_G0917_v81.md#lines) | Statement of (6), spacing, wraps, distinct indices, strip area and triangulation. |
| [Finding](#finding) | [Counting lines](../../claims/Yin_C_G0917_v81.md#count) | Direction, offsets, signed congruence, common divisors, endpoints, disjoint use of pairs, summation, passage to (5) and sparse limitation. |
| [Finding](#finding) | [Euler germs](../../claims/Yin_C_G0917_v81.md#euler) | Entire Euler application, including pole clearing at the stated degree and the scope of the obstruction. |
| [Finding](#finding) | [Finite prefixes](../../claims/Yin_C_G0917_v81.md#prefix) | Formal coefficients, residues, cancellation, arbitrary signed survival, unit signs, first mismatch and normalized coefficient. |
| [Finding](#finding) | [Single germ](../../claims/Yin_C_G0917_v81.md#single-germ) | Recursive choice, stabilization, all previous weights, extra nodes, uniform tails, discrepancy and limits for Lehmer's question. |
| [Finding](#finding) | [v80 statement](../../claims/Yin_C_G0917_v80.md#statement) | Distinct circle nodes and the comparison used by v81, with underlying independent coverage in R1613. |
| [Finding](#finding) | [v80 energy](../../claims/Yin_C_G0917_v80.md#energy) | Probability length, constant constraint, complex multipliers and total degree. |
| [Finding](#finding) | [v80 node matrices](../../claims/Yin_C_G0917_v80.md#vandermonde) | Exponent range, Gram determinant and empty convention. |
| [Finding](#finding) | [v80 occupancy](../../claims/Yin_C_G0917_v80.md#occupancy) | Half-open arcs, prescribed count, excess nodes, disjointness and supremum at both scales. |
| [Finding](#finding) | [v80 comparison](../../claims/Yin_C_G0917_v80.md#comparison) | Exact inequalities (1)–(3), constants, both choices of m and their degree restrictions. |
| [Finding](#finding) | [v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Vanishing equivalence, monotonicity, square determinant, least norm and successive ratios. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Existence and uniqueness by successive removal in integral formal series only. |
| [Finding](#finding) | [v79 earlier factors](../../claims/Yin_C_G0917_v79.md#powers) | Comparison of surviving primitive classes only, with the opposite derivative sign in v81. |
| [Finding](#finding) | [C345 v351 lattice area](../../claims/Yin_C_G0345_v351.md#area) | Triangulation with all selected lattice points only, checked directly in the new strip. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Recorded divisor factorization and integrality for attribution only. |
