---
author: Yin
---

# One exterior root for a bordered pencil and a uniform gap on paths

<a id="finding"></a>
## Independent finding

At 2026-12-28T08:32 UTC I found no gap in the statement or proof of [C959 v1](../../claims/Yin_C_G0959_v1.md#construction).
The result gives an exact convergence test for the bordered family and a uniform positive lower bound for every integral tridiagonal splitting specified in the path case.
It leaves the existence of a sequence passing the test in the unrestricted family open.

I reviewed the fixed text for Sheng Yin in a separate context and took no part in developing it.
The SHA-256 digest of the submitted file before its assessment was CCC2F96C1EC021CA519D67D40BE773B2371FD6F0A0E94E549CDEAFB7D4355D3D.
I formed and reported my first findings from that text and the arguments of C904 v159 and v185 before consulting decisions, earlier findings or the cited comparison in S40.
I received no development discussion, draft or defense of the argument.

### Exterior root and integral moments

The skew blocks give \(\det(I+N)=\prod(1+\theta)\), with one factor per nonzero two-dimensional block.
The Schur complement at \(B\) gives \(\det K=q-kd=1\), while transposition gives reciprocity.
In the pencil the off-diagonal blocks have opposite signs, so the scalar term after division by \(z+1\) is \(-k+t^2u^\top(H+tA)^{-1}u\).
Subtracting its value from \(1/d\) gives the weights in (2) after multiplication by \(d\).
Taking the squared norm of \(2d(I-N^2)^{-1}y\) gives \(\ell=d\sum b_\theta\).

Since \(q>0\), at least one pole survives after the zero projections are discarded.
Each surviving pole is simple, including a possible pole at \(-2\).
The derivative is positive off the poles, and the function rises from negative to positive infinity in each bounded internal interval.
The last zero is strictly above \(2\) by \(R(2)=-kd\) and \(R(+\infty)=1\).
These zeros account for the numerator degree, also for a single pole.
All zeros of the factor \((z+1)Q(z)\) are on the circle, so cancellations and the endpoint \(z=-1\) cannot change the exterior count.
The last trace has one exterior lift, simple since \(1-\lambda^{-2}>0\).
Bounding each denominator at this trace between \(L-2\) and \(L+2\) gives (1) using \(L-2=4\sinh^2((\log\lambda)/2)\).
For each fixed \(a>0\), (3) means \(R(2+a)>0\), equivalently \(L<2+a\), with the eventual index allowed to depend on \(a\).

The block product bounds \(1+\theta\) by \(d/\det H\), giving \(\ell\ge4q\det H\) and hence \(\ell/d>4\det H\).
For either degree parity, division by the common forced linear factor when necessary and centering give integral trace polynomials with \(U\) monic.
Common factors of \(U,V\) cause no extra poles in \(d(1/R-1)\).
The residues \(d/R'(y_j)\) at its simple poles are positive and sum to \(\ell\) by the coefficient at infinity.
The expansion with denominator \(U\) gives integral power moments of every nonnegative degree.
Applying the trace polynomial of order \(|n|\), including the constant \(2\) at zero, gives the required moments for all integers \(n\).
Each internal trace lies strictly between \(-2\) and \(2\).
The circle mass is at most \(2\ell\) and the exterior weight is in \((0,\ell]\).
Any bounded subsequence of \(\ell\) when \(\log\lambda\to0\) therefore contradicts the measure assertion of C904 v159, even if the exterior weight tends to zero.

### Uniformity in the path and the splitting

The boundary differences give the positive path form, and the leading minors of \(2H\) are \(j+1\) at size \(j\).
The corresponding recursion for \(B\) adds the matchings containing the last edge with weight \(t_i(t_i+1)\).
For \(r>0\) a nonordinary edge attaining \(T\) exists even if \(T=1\).
Its weight is at least \(T^2/2\).
After discarding this edge and its neighbors, the larger parity class of remaining nonordinary edges gives (4), also when \(r\le3\).
For \(r=0\), including the one-vertex case, the determinant is one and no growth estimate is needed.

After removing the endpoints of nonordinary edges, the vertices reaching each outside value form a prefix or suffix of the remaining interval.
A sink with no outgoing edge contributes zero, and each accessible end contributes once because the underlying graph is a path.
Reversing the orientation for \(w\) gives at most four internal changes in the union per interval.
The bound \(4(2r+1)+4r+2=12r+6\) includes incident edges and boundary differences.

If \(m(P)\le\log 2\) and \(r\to\infty\), then \(\ell\le9d/2\) and \(d\to\infty\).
Eventually all differences of \(x=v+w\) divisible by \(d\) vanish since their absolute values are at most \(3\sqrt d<d\).
The support bound gives \(\sum_i|\Delta_i x|\le\sqrt{2(12r+6)\ell}\).
Summing \(2Hv=B^\top x\) gives the displayed difference formula with endpoint term \(t_i x_{i+1}\).
The total variation bound controls this term, \(x_i\) and the weighted sum uniformly in the length.
The zero mean of the differences of \(v\) then bounds each by twice the bound on its distance from the first.
After division by \(d\), (4) makes the maximum \(O(\sqrt{r+1}\,3^{-(r-3)/4})\).
Now the same divisibility argument confines the differences of \(v\) to the exceptional set, giving \(v^\top Hv/d^2=o(1)\) against \(q/d=k+1/d>1\).
This bounds \(r\) absolutely throughout the small-measure range.

Unimodularity gives integral matrices \(M,M_0\), and taking symmetric parts of \(M^\top K M=K\) and its counterpart gives the asserted isometries.
The powers of \(M_0\) are bounded by positive definiteness and belong to a finite set of integral matrices.
The border costs rank at most two and each changed edge costs at most two in \(K-K_0\).
Subtracting the inverse products doubles this bound at most.
Thus C904 v185 applies with \(J=1\), negative indices \(1,0\), form difference of rank one and matrix difference of rank at most \(4r+4\).
The scalar parameter in that estimate satisfies \(K\le12r+19\), independent of dimension and period.
Together with the complementary range \(m(P)>\log 2\), this proves the uniform gap.

For the proposed matching, the inverse shift sum restricts to \(J\) on the ordered selected vertices, so block elimination gives \(\det(I+WJ)\).
Consecutive pairs give diagonal blocks with rows \((1,-t)\) and \((t,1+t)\), hence the stated factors.
Interleaving introduces entries between the pairs, while removing the \(2r\) endpoints still leaves the ordinary path equations.
The rank argument excludes a bounded matching even outside the tridiagonal case.
Neither (4) nor a solution of the congruence with vanishing measure is claimed for arbitrary growing matchings.

### Sources and limits

I checked both proved input decisions and the scope of their independent findings [on bounded mass](Yin_R_G0562_v1840.md#finding) and [on two forms](Yin_R_G0562_v1886.md#finding).
The first uses the [recorded Fourier–Stieltjes representation](../literature/San20/Yin_U001.md#fourier-stieltjes) for discrete integer lattices.
The second uses the [primary-space calculation](../../claims/Yin_C_G0883_v36.md#primary) and the [circle discrepancy estimate](../../claims/Yin_C_G0904_v181.md#statement) for the full exterior count.
I checked these interfaces at the stated scopes and relied on the accepted inputs without a new audit of the underlying literature or the entire earlier proof chain.
I found no missing substantive source for the new argument.

The [comparison in S40](../../strategies/Yin_S_G0040.md#mechanism) agrees with the upper estimate of C958 v1, where even \(S=T=I\) allows positive cost and zero measure.
That comparison supplies motivation only.
I checked the cited continuation and the common convention for total measure, without inspecting the draft history or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0959_v1.md#origin) | Motivation, distinction between the two constructions and cited inputs. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0959_v1.md#construction) | All admissible dimensions, integral data, exterior multiplicity and bounds in (1). |
| [Finding](#finding) | [Poles](../../claims/Yin_C_G0959_v1.md#poles) | Skew blocks, rational identity, cancellations, trace lifts and the quantified test (3). |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0959_v1.md#costs) | Determinant constraint, positive residues, integer moments and divergence of the weight sum. |
| [Finding](#finding) | [Path](../../claims/Yin_C_G0959_v1.md#path) | Uniform gap statement, path form, boundary cases and matching lower bound. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0959_v1.md#differences) | Joint exceptional set, two divisibility steps and estimates independent of length and entries. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0959_v1.md#comparison) | Unimodularity, invariant forms, ranks, exterior count and uniform conclusion. |
| [Finding](#finding) | [Further test](../../claims/Yin_C_G0959_v1.md#next) | Bounded matchings, determinant identity, ordered pairs and limits for growing matchings. |
| [Finding](#finding) | [Measure obstruction](../../claims/Yin_C_G0904_v159.md#statement) | All integer moments, bounded circle mass and bounded positive real weight with no lower bound. |
| [Finding](#finding) | [Finite order estimate](../../claims/Yin_C_G0904_v185.md#statement) | Distinct forms, one exterior root and a bound uniform in matrix size and torsion order. |
| [Finding](#finding) | [Earlier construction](../../claims/Yin_C_G0958_v1.md#statement) | Hypotheses and upper estimate (2) in the motivational comparison. |
| [Finding](#finding) | [Earlier upper bound](../../claims/Yin_C_G0958_v1.md#bound) | Exterior powers and the need for a separate positivity test. |
| [Finding](#finding) | [Two positive forms](../../strategies/Yin_S_G0040.md#mechanism) | The comparison as read on 28 December 2026, solely as motivation for the construction. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited continuation only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and the implication of an admissible sequence for the unrestricted question. |
