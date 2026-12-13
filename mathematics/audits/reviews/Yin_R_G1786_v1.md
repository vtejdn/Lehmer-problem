---
author: Yin
---

# Cyclic quotients and nearest-vector transitions in C0927 v7

<a id="finding"></a>
## Independent whole-proof finding

**The proof supports (1)–(10) and the stated information, volume and rank conclusions at fixed input.**
I found no blocking mathematical defect or unresolved proof input.
There is one wording qualification at [the closing discussion](../../claims/Yin_C_G0927_v7.md#rank), line 413.
The primary readings are of the second difference in (7) modulo one.
A single value of the periodic derivative generally has no rational denominator.
I support adoption at the scope of (7) and the explicit primary test.
I would reject any assertion that the derivative values themselves belong to the finite cyclic group.

At 2026-12-13T13:31 UTC I reviewed [Yin_C_G0927_v7](../../claims/Yin_C_G0927_v7.md#statement) for Sheng Yin as a separate Codex reviewer outside proof development, with no proposer discussion or defense.
The fixed working file through line 417 had SHA-256 `EC2BC428675E2F950099C4E2215C7EACEFC5F6B5F646834AFC1AB2D908FC06E1`.
I checked the statement, whole argument, quantitative bounds, dependency proofs at their uses and primary arithmetic statements before comparing earlier project findings.
This finding makes no Claim or Task decision.

### Input, integral index and order

Use the total logarithmic measure, a unit of positive measure \(\mu\) preserving degree \(d\) at every positive power, and the extra inverse conjugacy.
For each positive integer \(r\), the complete powered lists have simple entries within each factor and distinct measures \(ar\mu\) across \(a\in A\cup\{b\}\).
The root one has measure zero and all other roots are nontorsion.
Thus \(Q\) is squarefree, its roots stay distinct under every positive power, and \(H\) has just one unpaired root, namely one.
The other roots of \(H\), and all roots of \(P\), occur in inverse pairs.
Here \(D=1+d\#A=2q+1\), \(q\ge1\), \(\sigma=\mu\sum_{a\in A}a\) and \(\nu=b\mu\).
In particular no order of the positive exponents beyond their distinctness is needed.

For \(N>D\), the last \(N-D\) columns of \(T\) are unimodular.
The free initial block gives \(\ker_{\mathbb Z}T=V^t\mathbb Z^D\), and monic division gives \(\ker_{\mathbb Z}V=T^t\mathbb Z^{N-D}\).
For \(Tu=n\) over the integers, changing \(u\) changes \(Vu\) by a column combination of \(W\), and adding \(Ga\) to \(n\) allows adding \(T^ta\) to \(u\) with unchanged image.
Conversely \(Vu=Wz\) gives \(u-V^tz=T^ta\) and \(n=Ga\).
The initial identity columns of \(V\) give surjectivity.
This verifies [v6 (2)](../../claims/Yin_C_G0927_v6.md#presentation), including the use of \(u=V_{P,N}^tc\) for \(n=v\).
Quotienting by its image gives exactly (3).
The column lattice contains \(W\mathbb Z^D\), and each independent selection of \(D\) columns spans a sublattice of index divisible by \(I_N\) in \(\mathbb Z^D\).

The two presentations give \(g_N=\det G=\det W>0\).
For [C0209 A–B](../../claims/Yin_C_G0209_v1.md#statement) the autocorrelation section has length \(N-D\) and symbol \(|H|^2\).
It is bounded, nonnegative, positive outside finitely many points and has integrable logarithm of mean \(2\sigma\), including the zero at one.
The nonnegative-symbol determinant limit and \((N-D)/N\to1\) give \(\log g_N=2\sigma N+o(N)\).
This step fixes \(H\).

### The determinant pair and every progression

Evaluation gives rows \((\lambda_i^{\pm j})_{0\le j<N}\) for \(E_\pm V\).
In the expansion of the real recurrence lift of \(c\), the first \(d\) entries recover the \(a_\gamma\) uniquely.
The splitting-field automorphisms permute these coefficients transitively with the roots of the irreducible \(P\).
One vanishing coefficient would force \(c=0\).
Summing the geometric series gives (4), with diagonal \(N\) and no zero denominator elsewhere since \(P,H\) are disjoint and \(H\) is reciprocal up to sign.
Left multiplication of (3) by \(E_+\) and right multiplication by \(\operatorname{diag}(E_-^t,1)\) give \([M\mid z]\).
All multipliers are integral over \(\mathbb Z\), so multilinearity puts both selected determinants in \(I_N\mathcal O_K\), even at primes dividing the Vandermonde determinants.

In the finitely generated root group choose lifts of a basis modulo torsion.
Killing torsion by \(h\) gives precisely \(\xi^a (u^{h e_\xi})^n\) for \(\xi^N\) on \(N=a+hn\).
Equality of exponent vectors would make a quotient torsion, excluded by power separation.
An integral weight outside finitely many proper hyperplanes therefore gives the stated ordering, opposite weights on paired roots and a unique maximum \(l_*>0\) for \(P\).
This construction incorporates all multiplicative relations, including relations between powers of the same unit.
The column replaced is the first in the resulting order on \(H\).

For (5), fixing the \(D-k\) diagonal factors leaves \(k\) labels in \(F\).
After cancelling common monomial row and column labels the two surviving sets have size \(r\) with \(2r\le k\), so their weight difference is at most \(2S_r\).
For \(k=2u>0\) attaining \(2S_u\) uses all labels, with precisely the top \(u\) rows going by monomials to the bottom \(u\) columns.
The reverse block uses constants.
For \(J\), column one cannot supply a diagonal term, so \(j_0=0\).
A constant in the extra column leaves the same \(k\)-label bound.
A monomial there retains the extra label, giving \(2r\le k+1\) and the bound \(l_*+S_r+S_{r-1}\).
Its successive increments are \(l_r+l_{r-1}>0\) for \(2\le r\le q+1\).
At \(k=2u-1\) this beats the constant bound by \(l_*+l_u>0\), even for \(u=q+1\).
Equality forces the maximizing \(\gamma\), the top \(u\) rows and the extra column together with the bottom \(u-1\) columns.
The complementary constant block uses the bottom \(u-1\) rows and top columns other than one.
In particular \(k=2u\) permits at most \(r=u\) in either branch for \(J\), giving the maximum in its even bound.
For \(F\) the odd bound uses \(r\le u\) at \(k=2u+1\).

For the asserted equalities the surviving signed sums factor, up to a common sign, into the two block determinants.
Indeed for column point \(\eta=\lambda_j\) or \(\gamma^{-1}\) the constant and monomial coefficients come from \(-\eta/(\lambda_i-\eta)\) and \(\lambda_i^a\eta^{1-a}/(\lambda_i-\eta)\), with the additional nonzero \(a_\gamma\) in the extra column.
After row and column scaling each block is Cauchy with distinct disjoint lists.
A combination of \(s\) such fractions vanishing at all \(s\) row points has numerator of degree at most \(s-1\), so all residues vanish.
This excludes cancellation and covers \(u=1\) with an empty complementary block in \(J\).
Also \(f_0=1\).

Any common nonunit can be made monic of positive degree in \(x\) because the leading coefficients in a factorization of \(F\) multiply to one.
It survives \(X_j=y^{w_j}\) for \(y>0\), so a common complex root would exist for arbitrarily large \(y\).
For bounded \(x\), degree \(l_*+2S_q\) of \(j_D\) strictly dominates all other coefficients of \(J\).
For \(|x|\to\infty\), odd terms of \(F\) are \(O(A_u/|x|)\) for the preceding scale \(A_u\) of v7.
The decreasing ratios \(A_u/A_{u-1}=y^{2l_u}/|x|^2\) force a subsequence with \(|x|\asymp y^{l_s}\), since otherwise a further subsequence has just one dominant even term.
At that scale \(D'_{u+1}/D'_u\) tends to infinity for \(u<s\) and to zero for \(u\ge s\), including \(s=q\) with \(l_{q+1}=0\).
Also \(D'_s/A_s=y^{l_*-l_s}|x|\asymp y^{l_*}\) and \(A_s\asymp\max_u A_u\).
Every even term of \(J\) is thus negligible by \(O(A_u+D'_u/|x|)\) for \(u\ge1\).
The unique leading odd term excludes a common root without requiring \(l_*>l_1\).

### Arithmetic specialization and prime ranges

The change \(x=a+hn\) is invertible over \(K\).
The map from Laurent monomials to exponential bases in the independent \(u_j^h\) is injective, and distinct bases have nontorsion ratios.
On polynomials times \(\beta^n\), shift minus \(\beta\) lowers polynomial degree and shift minus any different base is invertible at bounded degree.
This proves independence after collection, so neither sequence is identically zero.
A nonunit over the subgroup of occurring bases has either polynomial dependence on \(n\) or more than one exponent and remains a nonunit in the larger ring.
Thus coprimality is in exactly the recurrence ring required by Xiao.

All finite places occur outside Xiao's \(S_0\) since every base is an algebraic unit.
The finite sum of \(-\log^-\max(|F_N|_w,|J_N|_w)\) is at least
\[
 \sum_p\sum_{w\mid p}\frac{[K_w:\mathbb Q_p]}{[K:\mathbb Q]}
                 v_p(I_N)\log p=\log I_N .
\]
Theorem 4.2 gives \(o(n)\) on each progression for this nonnegative sum.
Here \(F_N\ne0\) for \(N>D\), so a vanishing value of \(J_N\) causes no indeterminacy.
There are finitely many progressions, hence \(\log I_N=o(N)\) along all lengths.
The cyclic subgroup has order \(g_N/I_N\), and the largest Smith factor lies between this order and \(g_N\).
The fixed direction is essential to the recurrence coefficients.
For example \(c_N=g_N e_1\) would give \([Bc_N]=0\) and index \(g_N\).

At a fixed \(w\mid p\), Lemma 4.1 applies to the collected nondegenerate \(F_N\) with all bases of modulus one there.
The factor \((\det E_+)(\det E_-)\) in \(F_N\) is fixed and nonzero.
Letting the lemma's \(\epsilon\) decrease to zero gives \(v_p(g_N)=o(N)\) at each fixed prime on all lengths.

For the growing cutoff I checked the separate [v6 congruence proof](../../claims/Yin_C_G0927_v6.md#congruences).
The augmented affine update of \(W_N\) is integrally invertible since multiplication by \(X\) is unimodular, and the tensor power has the determinant as an integral linear reading.
On each progression with step matrix congruent to the identity modulo three the initial independent orbit vectors give a nonzero projected determinant \(\Delta_a\).
For a primitive annihilator the binomial series has degree-\(i\) coefficient of valuation at least \(i/2\), from \(j-v_3(j!)\ge j/2\) at \(j\ge i\).
The adjugate bounds some initial reading's valuation by \(v_3(\Delta_a)\).
Division at a root lowers the last maximal coefficient index by one, so more than \(2v_3(\Delta_a)\) offsets span.
This uses the orbit span even at repeated tensor frequencies.
For too many divisibility hits, the offset determinant \(\Delta'\) clears the coordinates of the integral backward iterate in that span.
Applying the forward reading forces the full modulus \(Q'\) to divide the nonzero \(\Delta'\det W_a\), of size at most \(e^{c_H L'}\) for interval length \(L'\).
Taking \(L'=\lfloor\log Q'/(2c_H)\rfloor\) for large \(Q'\) proves the stated \(O_H(1/\log Q'+1/M)\) proportion on a dyadic window.

Summing at \(Q'=p^j\) up to \(j\le C_HM/\log p\) costs \(O_H(\log(2M))\) per prime after weighting by \(\log p\).
For \(T_M=\max_{M\le N<2M}t_N=o(M)\), the prime count through \(T_M\) is at most \(\sqrt M\) if \(T_M\le\sqrt M\) and \(O(T_M/\log M)\) otherwise.
Indeed the product over \(a<p\le2a\) divides \(\binom{2a}a\le4^a\), so dyadic summation bounds the sum of prime logarithms up to \(x\) by \(O(x)\), and primes above \(\sqrt x\) have logarithm at least \((\log x)/2\).
Thus the count is \(o(M/\log M)\).
The expected combined log order is \(o(M)\), and a square-root threshold on the normalized expectation loses only \(o(M)\) lengths per interval.
Summation including a partial final interval gives density one for each prescribed cutoff separately.

### Character, ties and the scalar observation

Symmetry of \(G\) makes \(q_N\chi_N=0\) equivalent to \(q_NG^{-1}v\) integral, with least positive \(q_N=\operatorname{ord}([v])\).
Changing the representative by \(Gk\) adds the integer \(v^tk\).
The image is cyclic of order \(q_N\), so the kernel has size \(I_N\).
Restriction to \(\langle[v]\rangle\) gives
\[
 \frac{g_N}{I_N^2}\le\operatorname{ord}(\chi_N([v]))
     =\operatorname{den}(v^tG^{-1}v)\le q_N .
\]
This proves the claimed logarithmic rate also for the reduced self-pairing.

The lift from the free initial coordinates is \(V_{P,N}^tu\).
For a fixed integer \(n\) the least-norm residual is \(T^tG^{-1}(Bu+n)\).
All integral changes of its coordinates are allowed in the full problem, and the finite congruences extend bilaterally by the two unit endpoints.
Thus \(f\) equals \(N/2\) times the minimum mean squared circle error.
For an optimal correction every centered lift must already be least-norm for its induced integer.
A half-coordinate tie would give two such lifts differing in one coordinate, impossible since both are orthogonal to the constant vector in \(\ker T\).
Equal classes of two minimizing integers give residuals differing by \(T^tk\) integral, hence identical by strict centering, forcing the same integer.
Uniqueness for the chosen correction now gives (6) with the minus sign and makes \(f\) periodic.

Comparison with zero and positive definiteness bound all competing integers on compact sets.
Common quadratic parts leave affine comparisons.
Away from proper comparison faces, persistent ties satisfy \(B^tG^{-1}(n-n')=0\), so all minimizers have the same character and there are at most \(I_N\) of them.
Differentiation on each region gives
\[
 \partial_c f(u)=(Bc)^tG^{-1}Bu+v^tG^{-1}n(u).
\]
Each of the finitely many translated arguments avoids the exceptional set almost surely, even for a fixed \(Z\) and random start.
The affine term cancels under the second difference and the remaining term reduces to \(\chi_N(C_i)\) modulo one.
Changing the separate lifts adds an affine sequence to the integers and leaves \(C_i\) unchanged.
For first increments I use the prescribed lifts throughout.

This also explains the qualification at line 413.
For \(N-D\ge d\) the initial \(d\) rows of \(B\) represent \(H(S)\) on real \(P\)-recurrences.
Its eigenvalues \(H(\gamma)\) are nonzero, so \(v\ne0\).
On every open region the derivative itself has slope \(v^tG^{-1}v>0\) in direction \(c\).
Its rational levels have Haar measure zero in total.
Only after the cancellation in (7) is there a common denominator \(q_N\) for the scalar readings, and individual reduced denominators may divide it properly.

### Lists, conditioning and both limits

I checked [v5](../../claims/Yin_C_G0927_v5.md#statement) for independent Haar \(Y,Z\) and a common measurable rule at each \(N\).
Restriction to adjacent blocks makes \(N\Delta_N\) superadditive.
For any allowed \(A\), the exterior-root spacing in v5 gives a strictly dominant last term in every nonempty finite signed sum on the selected indices, even at spacing ratio two.
The finite product therefore has integral one.
After inserting a character, balance and power separation leave the formal cancellation and other terms using at least three factors.
Their absolute weights sum to at most \(t^3\) by setting the phases to zero and \(t=1\) before restoring those powers.
The gain \(t/(2a)-t^3>0\) for small \(t\), divided by \(2\pi^2\) by the common phase average, suffices here.
No quantitative small-measure gain is required.

At block length \(B_0>D\) the upper limit of the bad fraction is bounded by \(2(\Delta-\Delta_{B_0})/\delta\).
The Fourier tail and threshold \(\eta=\delta/8\) cost at most \(\delta/8+\eta+K_Q/B_0<\delta/2\) for large \(B_0\) if there are at most \(K_Q\) qualifying positions.
More positions give the necessary independent columns by the [v2 interpolation](../../claims/Yin_C_G0927_v2.md#span), since powered-root separation gives a nonzero Vandermonde on each progression.
For distinct indices the two-translate map has determinant \((i'-i)^d\ne0\) and hence product Haar image.
This gives the unconditional variance \((1-|c_{j,\ell}|^2)/u\) for either averaging length in v5.
Summing the \(m^{-3}\) errors twice costs at most \(\pi l_0/m\) in chord length.
For grid size \(M'=\lceil16\pi m/\eta\rceil\) the grid error is at most \(\eta/8\), and orthogonality leaves at most \(4M'/(m\eta^2)\) candidates.
The shorter average of length \(\lfloor\sqrt m\rfloor\) resolves the initial phase at any fixed tolerance with that same list bound.
Both failure events can be measured on the true means uniformly over approximations.

The fixed block determinant multiple clears each inverse, and \(H(S)\) kills the corrections while mapping \(X_P\) onto itself by nonsingularity on initial coordinates.
The two scaled targets are independent Haar, the first still Haar given \(Z\).
At resolution \(q'>\max(2,\sum_j|p_j|)\) differences within a word satisfy the real recurrence.
The initial and terminal \(d\)-blocks constrain each root block to radius \(O_{P,q'}(1)\max(1,|\gamma|)^{-(N-d)}\), counting complex pairs twice.
This gives the single-word bound \(K e^{-\nu N}\).
For \(h'=1,2\) the choice of lists and errors costs at most \(s\log J/B_0+\mathcal H_2(\rho)+h'\rho\log q'\) per coordinate in v5's notation.
Choose \(\rho\) small and \(B_0\) large to put this below half the strict margin.
The excess-error bound \(\rho^{-1}(2(\Delta-\Delta_{B_0})/\delta+D/B_0+2h'q'\epsilon)\) can then be made arbitrarily small before the ordered limits.
This verifies the uniform list estimate with success averaged over the side information.
Taking the heavy atoms gives the entropy bounds, and union over \(D_1\) costs at most \(g_N\) in list size.

Write \(L=m-2\), \(X=(\chi_N(C_i))_{i<L}\).
For any conditioning data \(S\),
\[
 0\le \mathcal H(\mathbf C\mid S)-\mathcal H(X\mid S)
      =\mathcal H(\mathbf C\mid X,S)\le L\log I_N .
\]
Replacing a conditioned \(D_1\) by its image increases conditional entropy by at most \(\log I_N\).
For lists one takes at most \(I_N^L\) preimages per entry and absorbs this loss into any strict margin at fixed \(m\).
Thus the rates \(2\nu,\nu,\nu-2\sigma\) hold in their respective regimes.
A scalar list need not determine the full residual array uniquely.
A common rule supplies the comparison law even if persistent ties are resolved differently, since all projected terms agree off the exceptional faces.

For [v6 (5)](../../claims/Yin_C_G0927_v6.md#innovation), translation of \(Y\) preserves the conditional law given \(Z\), and the starting lift change cancels in increments.
From \(D_1,C_0\) one recovers the shifted first increment \(D_1+C_0\).
Dropping earlier data after shifting thus gives nonincreasing successive conditional entropies in each regime.
For rate \(a_0\) among the three above and \(2\sigma r<a_0\), choose a fixed length \(L_0>r\) whose block lower rate exceeds \((a_0+2\sigma r)/2\).
Charging the first \(r\) positions \(r\log g_N\) gives lower rate at least \((a_0-2\sigma r)/(2(L_0-r))\) for the next position.
Projecting that position loses at most \(\log I_N\) nats.
Projecting its past only weakens conditioning, and the free small-prime data cost \(o(N)\) for fixed \(m\) on retained lengths.

The numerator with common denominator \(q_N\) is a class modulo \(q_N\), recovered from its residues modulo the full prime powers.
Since \(q_N\mid g_N\), the removed factors have combined log order \(b_N=o(N)\) on the specified lengths.
There are \(o(N)\) prime divisors since their number \(u\) satisfies \(u!\le g_N\) and \(\log g_N=O(N)\).
Even the full choice of subsets costs at most \(uL\log2=o(N)\).
Given subsets, the log count is bounded by the sum of counts times log component orders, without any independence assumption.
For [v6 (4)](../../claims/Yin_C_G0927_v6.md#budget), conditional descriptions of mass at least \(e^{-(a_0-\tau)N}\) give at most \(e^{(a_0-\tau)N}\) decoded scalar vectors per side-information value.
For \(0<\tau<a_0\) the scalar list bound makes their total probability tend to zero when decoding failure tends to zero, also after union over the free readings.
On the complement the negative log probability is at least \((a_0-\tau)N\).
Averaging and sending \(\tau\) to zero gives the same lower budget with the cyclic component orders, and nonnegativity suffices for \(a_0\le0\).
Alternatively, an encoder can specify the missing preimage labels with at most \(L\log I_N\) extra nats, usable whenever scalar decoding succeeds.

In particular
\[
 \log\#\operatorname{range}(\mathcal A)\le L b_N+uL\log 2+R\log q_N
                            \le 2\sigma RN+o(N).
\]
Subtracting this bound with \(Z,D_1\) already given yields \(\kappa=\nu-2\sigma(R+1)\), vacuous when nonpositive.
The argument takes the lower limit in retained \(N\) first, then in \(m\).
Fixed cutoffs allow all lengths by the placewise estimate.

### Volume test and the shrinking regime

Given \(Z\), the start is Haar.
The finite partitions have positive realized masses almost surely, and \(\operatorname{vol}(U')/\operatorname{vol}(U)\) is precisely the realized conditional mass of \(X\) given \(Z,D_1,\mathcal A\).
With the lexicographic convention the finite comparisons on a lifted cube give polyhedral cells for all translates.
Selecting indices from those finite data and \(Z\) preserves the finite union description up to boundaries.
General measurable selections require only the mass identity.

At \(0<\tau<\kappa\) there are at most \(e^{(\kappa-\tau)N}\) heavy vectors per transcript.
Union over the transcripts at fixed \(Z,D_1\) gives log size at most \((\nu-2\sigma-\tau)N+o(N)\).
For each fixed \(m\), the margin \(\tau/2\) is therefore available eventually.
The uniform scalar list estimate gives the asserted zero limit of the upper probabilities, first in \(N\) and then in \(m\).
This is stronger than an inference from mean entropy alone and does not require uniformity in \(Z\).

For a shrinking family, eventually the positive measure is below \(\log 2\).
After removing zero roots the leading and constant coefficients force unit factors and multiplicativity supplies one of positive measure no larger.
At a degree drop to \(K'=\mathbb Q(\xi^n)\), extensions of each embedding have a common modulus on \(\xi\).
The relative norm \(\gamma\) remains a unit with \([K':\mathbb Q(\gamma)]m(\gamma)=m(\xi)>0\) and smaller degree.
Descent terminates with degree preserved under every positive power.
Smyth applies at \(0<\mu\le1/16\) since \(e^{1/16}\le16/15\) by the geometric series and \(x^3-x-1\) is negative at \(16/15\) and increasing thereafter.
Thus inverse conjugacy holds at the required endpoints.

For the [v2 powers](../../claims/Yin_C_G0927_v2.md#statement), \(k\ge2\) is dyadic with \((2k)^{-4}<\mu\le k^{-4}\), \(2\sigma=k(k+1)\mu\), \(\nu=k^3\mu\) and \(R=k/2\).
Consequently
\[
  \frac{\kappa}{\nu}=1-\frac{(k+1)(k/2+1)}{k^2}
                   =\frac12-\frac{3}{2k}-\frac1{k^2}.
\]
For dyadic \(k\ge16\) this exceeds \(1/3\), so use \(\tau=\kappa-\nu/3\) at that fixed input.
A positive probability of a ratio at least \(e^{-\nu N/3}\) persisting through the ordered limits at even one such input would contradict the estimate.
No positive probability uniform over inputs is needed.
The argument supplies no persistence, simultaneous limit or answer to the unrestricted contract.

### Jumps, fibers and exact queries

On the real cover, \(p(u+a)=p(u)-\pi([Ba])\).
Thus the jumps and increments descend under integral translation even when \(p\) itself changes.
The lexicographic minimum is translation equivariant, and for arbitrary measurable choices the character removes persistent ties.
Both properties survive further primary projection.
The locally finite affine comparisons give finitely many relevant faces modulo translation.
A perturbed polygonal path between interiors crosses successive open facets and avoids lower-dimensional intersections, treating coincident comparisons as one wall.
All interior differences therefore belong to \(J_\pi\), including \(-\pi([v])\) by translation by \(c\).
For full classes this gives order at least \(q_N\), and for the character at least \(q_N/I_N\).
The upper bound \(g_N\) proves the stated rate in both cases.
No such rate is asserted for each further primary projection.

Near zero the unique minimizer is zero.
For fixed \(N,m\), take \(m\|z_0\|_2\) less than the radius there and those of the finitely many selected two-sided neighborhoods.
Tangency to any of the chosen facets excludes just one hyperplane through zero in the direction space.
For a remaining direction, starting at a face point minus \((t-1/2)z_0\) produces a single step \(a\) at time \(2\le t\le m-1\) on an open set.
Thus \(\pi(D_1)=0\), and the second differences are \(a(e_{t-2}-e_{t-1})\) with the out-of-range term omitted.
The final singleton and backward addition give every coordinate of every generator, also for \(L=1\).
Starts near zero give the zero response with positive probability.
Almost surely the observations avoid boundaries, so all increments and hence all second differences belong to \(J_\pi\).
This proves both inclusions in (8), including the trivial subgroup case.

For general \(Z\), coincidence of a parallel supporting hyperplane at another time imposes a proper affine equation because \(i-t\ne0\).
There are at most countably many translates, and the remaining noncoincident intersections have zero relative measure on the chosen facet.
Crossing at time \(t\) alone preserves the two initial values.
The difference of responses is \(a(e_{t-2}-2e_{t-1}+e_t)\) after truncation, again triangular with leading coefficient one.
This generates the product using pairs from possibly different first-increment fibers, for almost every direction.
A homomorphism fixed given \(Z\) kills all these differences if its value is constant within each fiber.
With dependence on the first increment, the zero response and (8) suffice on that particular fiber.
For a nonzero jump the zero branch of an exact coordinate decoder must hit every support in (9).
The even starting indices give \(\lceil L/2\rceil\) disjoint supports including the terminal singleton for odd \(L\).
The bound requires the specified information and exact recovery.
The neighborhood size and positive masses may shrink with \(N,m\).

### Restricted lattice and rank in the original problem

For \(N-D\ge d\), the rank calculation above makes \(B\mathbb Z^d\) a lattice of rank \(d\).
It contains every \(Ba\), so the lexicographic translation law, ambient classes, element \([v]\), local comparisons and jump proof persist.
For any competing lattice vector \(a\), comparison in both signs bounds the absolute metric pairing of the residual with \(a\) by \(\|a\|_{G^{-1}}^2/2\).
The affine target cancels and the absolute coefficients sum to four, yielding (10).
Two possible integer differences \(w,w'\) with \(w-w'=5a\) then give \(5\|a\|_{G^{-1}}^2\le4\|a\|_{G^{-1}}^2\).
So reduction modulo five times the lattice is injective on the possible differences, giving at most \(5^r\) values in rank \(r\).
The restricted vector has entropy at most \(Ld\log5\), of zero rate at fixed \(m\).

As a direct check, take the larger root of \(X^2-3X+1\), \(A=\{1\}\), \(b=2\), \(N=5\).
The discriminant is five and the inverse conjugates have distinct moduli at every power.
Here \(H=X^3-4X^2+4X-1\) and \(P=X^2-7X+1\), so the two shifted coefficient rows and the recurrence \(y_{j+2}=7y_{j+1}-y_j\) give
\[
 B=\begin{pmatrix}-4&24\\-24&164\end{pmatrix},
 \qquad G=\begin{pmatrix}34&-24\\-24&34\end{pmatrix}.
\]
Since \(\det B=-80\), choose \(Bu=(1,0)^t\).
The full minimum is zero.
For every restricted integer \(n\), \(Bu+n\) has odd first entry, whereas \(G\mathbb Z^2\subset 2\mathbb Z^2\).
Zero circle cost would make \(T^tG^{-1}(Bu+n)\) integral, which by the unimodular block would force \(Bu+n\in G\mathbb Z^2\).
This confirms the distinction even after reduction to circle coordinates.

For the original lattice, (10) on a basis bounds the integer range by positive definiteness.
In any rank \(r\) coset one can use the same test on the difference subgroup, giving at most \(5^r\) possibilities.
The class \(C_0\) is a function of the integer value.
Taking \(a_0=2\nu\) and \(r=0\) in the successive entropy estimate gives lower rate at least \(\nu/L_0>0\) for \(C_0\).
Hence a subgroup carrying all positive-mass values needs rank at least \((\nu/L_0+o(1))N/\log5\).
A prescribed union of \(\exp(o(N))\) cosets of uniformly sublinear ranks has log count \(o(N)\) on these values.
If its exceptional probability were \(\epsilon_N\to0\), the class entropy would be at most \(\log2+o(N)+\epsilon_N\log g_N=o(N)\), a contradiction.

### Source completeness and prior evidence

I checked [Xiao, arXiv:2110.01751v3](../literature/Xia24/readme.md#edition), §§2.1–2.3, pp. 7–10, Lemma 4.1 on pp. 23–24 and Theorem 4.2 on pp. 24–26.
I accept the lemma and the final same-index coprime clause at statement scope.
The proof strips Laurent monomials and uses the outside-\(S\) Corollary 3.4 on p. 18, which has no nonvanishing-at-the-origin condition.
The exceptional polynomial on the independent bases gives a nondegenerate recurrence after collection.
I checked the application against [the local gcd record](../literature/Xia24/Yin_U001.md#gcd), without re-auditing the underlying Diophantine theorems.
I also accept [Smyth, 1971, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) at the strict product threshold and [Deninger, arXiv:0905.0604v1, Theorem 2, p. 3](../literature/Den09/Yin_U002.md#finite-section-determinant) at the nonnegative symbol above.
I checked those statements in the respective source texts, without a new full review of their proofs.

For attribution, [C0926](../../claims/Yin_C_G0926_v1.md#transverse) and the [R1491 source check](Yin_R_G1491_v1.md#finding) identify Krattenthaler, arXiv:math/9902004v3, §2.1, p. 6, (2.7), with the column list negated.
I reused that identification and checked nonsingularity directly.
I checked the normalization of [van der Poorten and Schlickewei, Lemma 1, pp. 217–218](../literature/PS91/Yin_U001.md#ps91-u001) for the locally proved last-index argument.
The binomial product and dyadic estimate in [C0901 v296](../../claims/Yin_C_G0901_v296.md#orders) also appear in [Erdős, 1932, §§1–2, p. 195, (1)–(3)](../../literature/pdf/Erd32.pdf#page=2), checked directly for attribution.
The strategy question and A455 are motivation only.

After checking the premises I compared [R1766](Yin_R_G1766_v1.md#finding) and [R1767](Yin_R_G1767_v1.md#finding) with the [v5](../../claims/Yin_C_G0927_v5.md#decision-second-difference-information) and [v6](../../claims/Yin_C_G0927_v6.md#decision-primary-observation-budget) selections.
Omitting only each assessment suffix and its separating blank line in memory recovers the respective reviewed SHA-256 values.
Their independent coverage applies to the unchanged lists, Gram presentation, congruences, budgets and innovation estimates used here.
I also compared [R1519](Yin_R_G1519_v1.md#finding) on separation and integer classes and [the v296 review](Yin_R_G0562_v1410.md#finding) on the elementary prime estimate.
I found no missing substantive source at the scope used.
This is a mathematical proof review, with no machine formalization or claim of uniformity in the input, the fixed vector \(c\) or the sampled direction \(Z\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v7 statement](../../claims/Yin_C_G0927_v7.md#statement) | Entire fixed claim, hypotheses, (1)–(2), order of limits, two choices of projection and scope of the summary. |
| [Finding](#finding) | [Index and determinants](../../claims/Yin_C_G0927_v7.md#minors) | Integral quotient, column replacement, expansion of the nonzero direction, (3)–(4) and divisibility. |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G0927_v7.md#weights) | Actual root group, torsion, distinct exponents, weight ordering and all residue classes. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0927_v7.md#coefficients) | All four estimates in (5), equality patterns, endpoint indices, nonzero Cauchy products and empty block. |
| [Finding](#finding) | [Coprimality](../../claims/Yin_C_G0927_v7.md#coprime) | Monic specialization, bounded roots and every unbounded scale including the last positive weight. |
| [Finding](#finding) | [Arithmetic deductions](../../claims/Yin_C_G0927_v7.md#gcd) | Recurrence ring, common valuations, Smith order, fixed primes and prescribed growing cutoffs. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0927_v7.md#derivative) | Character order, kernel, reduced self-pairing, tie classes, (6)–(7), scalar list, entropy and budget transfers. |
| [Finding](#finding) | [Primary readings](../../claims/Yin_C_G0927_v7.md#scalar-test) | Common denominator, adaptive indices, full prime powers, transcript cost, conditional lower rate and length sets. |
| [Finding](#finding) | [Volume test](../../claims/Yin_C_G0927_v7.md#volume-test) | Realized conditional masses, polyhedral scope, strict list margin, ordered limits and shrinking-family quantifiers. |
| [Finding](#finding) | [Small directions](../../claims/Yin_C_G0927_v7.md#walls) | Equivariance, full or projected jumps, order, transversality, positive support and both inclusions in (8) via (9). |
| [Finding](#finding) | [Almost every direction](../../claims/Yin_C_G0927_v7.md#directions) | Translated hyperplanes, within-fiber differences, triangular generation, homomorphisms and exact query bound. |
| [Finding](#finding) | [Restricted lattice](../../claims/Yin_C_G0927_v7.md#control) | Real rank, translations, quadratic part, ambient quotient, (10), finite count, entropy and circle-cost distinction. |
| [Finding](#finding) | [Rank and limitations](../../claims/Yin_C_G0927_v7.md#rank) | Finite integer range, positive linear rank, coset unions, denominator qualification at line 413 and final limits. |
| [Finding](#finding) | [v6 model](../../claims/Yin_C_G0927_v6.md#statement) | Component and side-information conventions, fixed input, same rule and two limit stages. |
| [Finding](#finding) | [v6 presentation](../../claims/Yin_C_G0927_v6.md#presentation) | Integral isomorphism (2), Gram order, fixed-input asymptotic and component count. |
| [Finding](#finding) | [v6 divisibility](../../claims/Yin_C_G0927_v6.md#congruences) | Unimodular tensor orbit, interpolation and short intervals for arbitrary moduli. |
| [Finding](#finding) | [v6 prime removal](../../claims/Yin_C_G0927_v6.md#large-primes) | Entire valuations, dyadic exceptional sets and fixed-length information and list costs. |
| [Finding](#finding) | [v6 budget](../../claims/Yin_C_G0927_v6.md#budget) | Weighted observations, (4), index sets, missing preimages and vanishing decoding error. |
| [Finding](#finding) | [v6 innovation](../../claims/Yin_C_G0927_v6.md#innovation) | Stationarity and (5) with projected past, small primes and unconditional first position. |
| [Finding](#finding) | [v5 model and bounds](../../claims/Yin_C_G0927_v5.md#statement) | Inputs and (1)–(2), coherent lifts, entropy and uniform list conclusions with averaged side information. |
| [Finding](#finding) | [v5 classes](../../claims/Yin_C_G0927_v5.md#gram) | All minimizers, centered residuals, lift law, injection and the exact second differences. |
| [Finding](#finding) | [v5 block bias](../../claims/Yin_C_G0927_v5.md#bias) | General positive saving, good blocks, finite harmonics and spanning at fixed input. |
| [Finding](#finding) | [v5 recovery](../../claims/Yin_C_G0927_v5.md#recovery) | Pairwise Haar law, both averaging lengths, approximation error and bounded phase lists. |
| [Finding](#finding) | [v5 block maps](../../claims/Yin_C_G0927_v5.md#blocks) | Common integral multiple, error control and independent Haar targets. |
| [Finding](#finding) | [v5 word probability](../../claims/Yin_C_G0927_v5.md#volume) | Endpoint volume, error sets, uniformity in lists, rates and order of limits. |
| [Finding](#finding) | [v5 first increment](../../claims/Yin_C_G0927_v5.md#entropy) | Heavy atoms, reversible recursion and entropy and list losses given the first increment. |
| [Finding](#finding) | [v4 input](../../claims/Yin_C_G0927_v4.md#statement) | Unit, powers and outside exponent at general positive measure. |
| [Finding](#finding) | [v4 separation](../../claims/Yin_C_G0927_v4.md#orders) | Full degree and distinct powers across all factors, including one. |
| [Finding](#finding) | [v4 Gram classes](../../claims/Yin_C_G0927_v4.md#gram) | Correspondence of minimizers and integral triangular block. |
| [Finding](#finding) | [v4 quadratic unit](../../claims/Yin_C_G0927_v4.md#quadratic) | Polynomial, inverse roots and second power used for the finite check only. |
| [Finding](#finding) | [v3 common shift](../../claims/Yin_C_G0927_v3.md#correction) | Phase integral and finite-product method for the general fixed-input saving only. |
| [Finding](#finding) | [v2 schedule](../../claims/Yin_C_G0927_v2.md#statement) | Small-measure hypotheses, dyadic powers and both logarithmic measures. |
| [Finding](#finding) | [v2 cost](../../claims/Yin_C_G0927_v2.md#distortion) | Superadditivity and squared-distance Fourier coefficients used through v5. |
| [Finding](#finding) | [v2 least squares](../../claims/Yin_C_G0927_v2.md#lifting) | Finite recurrence lifts and surjectivity on the coprime input torus. |
| [Finding](#finding) | [v2 spanning](../../claims/Yin_C_G0927_v2.md#span) | Powered Vandermonde and local series bound used in v5 and v6. |
| [Finding](#finding) | [v1 descent](../../claims/Yin_C_G0927_v1.md#statement) | Reduction of any hypothetical shrinking family to units preserving degree under all powers. |
| [Finding](#finding) | [v1 tori](../../claims/Yin_C_G0927_v1.md#torus) | Free initial coordinates, Haar probability, recurrence characters and constant shifts. |
| [Finding](#finding) | [C0209 A and B](../../claims/Yin_C_G0209_v1.md#statement) | Gram identity and rate for the fixed squarefree H. |
| [Finding](#finding) | [C0209 Gram proof](../../claims/Yin_C_G0209_v1.md#argument) | Integral kernel and Toeplitz section with coefficient autocorrelations. |
| [Finding](#finding) | [C0209 limit](../../claims/Yin_C_G0209_v1.md#fixed-input-limiting-consequence) | Conversion from section length to window length. |
| [Finding](#finding) | [C0231 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm, unit property, degree decrease and measure multiplicity. |
| [Finding](#finding) | [C0901 prime count](../../claims/Yin_C_G0901_v296.md#orders) | Dyadic binomial upper bound only. |
| [Finding](#finding) | [C0924 interpolation](../../claims/Yin_C_G0924_v1.md#congruences) | Last-index division and short-interval argument used in v6. |
| [Finding](#finding) | [C0926 Cauchy identity](../../claims/Yin_C_G0926_v1.md#transverse) | Identification of the double alternant for distinct disjoint lists only. |
| [Finding](#finding) | [Xiao Theorem 4.2](../literature/Xia24/Yin_U001.md#gcd) | Same-index coprime clause, torsion-free bases, normalization and finite places. |
| [Finding](#finding) | [Xiao Lemma 4.1](../literature/Xia24/Yin_U001.md#arch) | Fixed finite place and nondegenerate polynomial-coefficient sequence. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict product bound giving reciprocity at the small-measure inputs. |
| [Finding](#finding) | [Deninger measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic normalization and circle zeros. |
| [Finding](#finding) | [Deninger Theorem 2](../literature/Den09/Yin_U002.md#finite-section-determinant) | Nonnegative symbol, positive on a set of positive measure. |
| [Finding](#finding) | [Local zero bound](../literature/PS91/Yin_U001.md#ps91-u001) | Lemma 1 normalization of the locally proved last-maximal-index count. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Normalization and comparison with the unrestricted question only. |
