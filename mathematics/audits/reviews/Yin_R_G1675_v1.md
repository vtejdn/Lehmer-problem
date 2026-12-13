---
author: Yin
---

# Independent whole-proof review of trace coordinates, cyclotomic padding and the Witt jet test

<a id="finding"></a>
## Finding on C928 v5

**The proof supports acceptance of the stated calibrations at their precise scopes.**
I found no unresolved mathematical premise in [Yin_C_G0928_v5](../../claims/Yin_C_G0928_v5.md#statement).
The repeated-label obstruction concerns a repeated **target**, and the local saving precedes tensor transport.
The degree estimate alone does not control the valuation of a leading coefficient across different inputs.
I give the precise prime dependence below.

At `2026-12-13T06:37` UTC I completed the mathematical review for Sheng Yin as a separate Codex reviewer outside proof development.
I received the fixed candidate and the review instructions, with no proposer discussion, development account or prior verdict on v5.
I checked the 522-line working file with SHA-256 `C5D2A413A159DB579D6F9A811F900568D98110F8B8AF42D9616F51535F702F86`.
I read the statement, proof, necessary project arguments and source passages and formed my findings before comparing the earlier dependency reviews.
The mathematical texts through lines 357 of C928 v4, 239 of C910 v16 and 96 of C147 v200 reproduce the respective candidate hashes in [R1674](Yin_R_G1674_v1.md#finding), [R1668](Yin_R_G1668_v1.md#finding) and [R1474](Yin_R_G1474_v1.md#finding).
This finding makes no Claim or Task decision.

### Normalization, parameters and counts

The [individual](../../tasks/Yin_T_G0001_v1.md#contract) and [common](../../tasks/Yin_T_G0002_v1.md#contract) questions use total measure.
I checked [Den09, arXiv v1, §1](../literature/Den09/Yin_U001.md#mahler-measure) against pp. 1–2 and use the Haar probability integral and its one-variable Jensen formula including circle zeros.
Each root contributes \(\log\max(1,|\alpha|)\), with the separate term \(\log|\operatorname{lc} F|\).
Thus full positive powers multiply monic measure by \(a\), even with collisions, and multiplying by a cyclotomic product preserves measure.
The [normalized height correction](../literature/Den09/Yin_U001.md#height-normalization-finding) applies throughout.

I checked the [S12 order](../../strategies/Yin_S_G0012.md#calibration-gates) and [S15 tests](../../strategies/Yin_S_G0015.md#next-step).
The input, orders, labels, matrices and multiplier are fixed before the certificate prime varies.
The conventions agree with [Ope26l, §§2.1–2.3](../../literature/pdf/Ope26l.pdf#page=9), pp. 9–12, for \(s\ge2\).
Length one follows directly by ordinary addition with \(P=1\) and energy zero.
All counts concern formal polynomials.

For each positive level, distributing \(k_j\) among \(f\) slots gives \(\binom{k_j+f-1}{f-1}\).
A slack variable for the remaining integral weight gives the base binomial in (1).
The energy constraint omits precisely the base, and removing that constraint with degree bound \(LP\) counts all increment coefficients through weight \(LP\), including the constant.
Each row has \(rM_p\) unknowns and at most \((a+\sum_i\operatorname{cols}(D_i))J_p\) equations, with the inhomogeneous target included.
This yields neither independence nor consistency.

For \(c=\min(D,E,L)/(fs^2)\) the proposed lower box uses at most \(fscP\) in degree and \(fcs(s-1)P/2\) in energy.
Both bounds fit, and the product of the side counts has exponent \(f\sum_{j=0}^{s-1}(s-1-j)=fs(s-1)/2\), matching the individual upper bounds even when the last slots allow only zero.
For \(s=f=2\) the doubled quadratic coefficients are \(36+50+48+36=170\) and \(4+2+0=6\), giving \(85/3\).
No estimate uniform in growing \(f,s\) follows.

### Substitution, traces and divisibility

I checked [C928 v4](../../claims/Yin_C_G0928_v4.md#witt) and [Ope26l, Lemma 2.2 and (2.3)](../../literature/pdf/Ope26l.pdf#page=11).
The ghost recursion gains one digit per powering of congruent slots and gives integral laws, homogeneous addition and separately homogeneous multiplication.
The difference of ghost \(j\) for \(pX\) and the shifted slotwise powers is \(p^{j+1}X_j\), giving the integer map modulo \(p^s\).
The pure-slot expansion sums the individual ghost terms exactly.
For a pure product at level \(h\ge i+j\) both ghosts equal \(p^{i+j}a^{p^{h-i}}b^{p^{h-j}}\).
Below that range their difference is divisible by \(p^{h+1}\), which gives the formula also when the product truncates to zero.
The surviving energy is \((i+j)p^{i+j}\).
Addition in slot \(j\) uses only levels at most \(j\), hence costs at most \(jp^j\).
Expansion of ring monomials now proves energy preservation as an upper bound and the factor \(k\) in weighted degree.

In the Witt difference every ring term contains an increment.
Separate homogeneity forces at least \(p^j\) of increment weight in slot \(j\), also after summation.
Thus a pulled-back coefficient of weight \(w<u\) uses only substituted invariant derivatives of weights at most \(w\).
This gives (2) in the indicated direction, and applying the inverse gives equality.
At corresponding points the same reasoning works with \(w\le u\) for jets through \(u\).
Taking ordinary slot differences instead could introduce smaller weights.

Successive division in \(1+z\mathbb Z[[z]]\) determines the signed Euler exponents with diagonal coefficient \(-1\).
The negative Euler derivative of the logarithm gives (3), and multiplying back by \(F^\vee\) gives (4).
I checked [Mas12, Problem 7(a)](../literature/Mas12/readme.md#newton-identity-selected-attribution), p. 2, with \(a_j=(-1)^j\sigma_j\) through degree \(d\).
The extension by zeros follows from the local calculation.
Symmetric completion imposes no further condition up to and including the middle coefficient at \(K=g\) before the orbit restrictions.
On a divisor-closed menu the matrix has diagonal the indices, so the determinant is \(K!\) on the prefix.

Subtracting the divisor sums leaves exactly the divisors with valuation \(e+v_q(n)\).
Conversely at \(q^e\Vert j\) the already determined divisors of \(j/q\) account for \(T_{j/q}\), and all other proper-divisor terms vanish modulo \(q^e\).
This proves the induction including the free first integer.
For (6), \(x^q\equiv x\bmod q\) and the binomial gain give precision \(q^{i-h}\) before the factor \(q^h\) in each previous term.
This matches [Hesselholt, Lemma 1 (Dwork), pp. 1–2](https://math.mit.edu/~larsh/papers/s03/wittsurvey.pdf#page=1) on the truncation set of \(q\)-powers with identity lift on \(\mathbb Z\).
[C926 v24](../../claims/Yin_C_G0926_v24.md#powers) supplies attribution only.

The chain diagonals \(q^i\) are units for \(p\ne q\), while \(p>K\) suffices for the simultaneous prefix.
Both triangular inverses are ring polynomial substitutions.
Overlaps require a single coordinate per common index.
The automorphism (7) fixes \(X_0\) and hence every ideal \((X_0^b)\) for integer \(b\ge0\), giving both divisibility equivalences.
Setting the whole \(X\) to zero still leaves the automorphism \(Y=qZ\) on the other vector.
I checked [Ope26m, (6.3) and Lemma 6.2](../../literature/pdf/Ope26m.pdf#page=38), pp. 38–41.
There the underlying divisibilities of the internal integers precede \(U_i=G^{e_{\nu i}}Y_i+\Delta_i\).
The additive trace correction supplies no such common divisor, and the free-coordinate calculation leaves further orbit equations open.

### Prefix cancellation and the two integral families

To supply an exponent \(-c_j\), use \(\Phi_u(z^j)\) for each negative copy and \(\Phi_{uv}(z^j)\) for each positive copy.
The tails start beyond \(K\).
The orders within a block are \(mt\), \(t\mid j\), for \(m=u\) or \(uv\), since \((m,j)=1\).
Roots are simple, and fresh primes separate the blocks as in [C345 v148](../../claims/Yin_C_G0345_v148.md#labels) and [its review](Yin_R_G0562_v148.md#capped-prefix-degree).
This concerns the multiplier, with no bound here on its chosen degree.
Grouping signed binomials into two products also gives the [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) truncation, leaving the next surviving order unspecified.

For the original-degree comparison I checked [C345 v138](../../claims/Yin_C_G0345_v138.md#statement), including its construction and [degree cost](../../claims/Yin_C_G0345_v138.md#cost), then [R562 v138](Yin_R_G0562_v138.md#cyclotomic-prefix-length).
The input is separable, monic and integral with bounded positive \(\mu\).
The [reflected discriminant estimate](../../claims/Yin_C_G0345_v108.md#phases) uses \(|\operatorname{disc}F|\ge1\) and weights at least \(e^{-2}\) through \(d\).
Reflection costs at most \(2\sinh(j\mu)\) in trace \(j\).
I verified the [Smy08 benchmark](../literature/Smy08/Yin_U001.md#smy08-u001) directly in [Dob79, Theorem 1](../../literature/pdf/Dob79--published.pdf#page=1), printed p. 391.
Taking \(\epsilon=1/2\) and a logarithm gives \(\mu\gg\log^{-3}(2d)\) here.

Thus the displayed floor \(k\) is \(O(\log^4(2d))\).
The high-index geometric cost is at most \(e^{k\mu}/(1-e^{-\mu})\le d e^{-d^{-1/4}}\).
The reflected sums by Cauchy–Schwarz and the low-index cost \(O(k e^{k\mu/2}(1+\log k)^2)\) together are \(o(d^{3/4})\).
The remaining degree exceeds \(k\), allowing the final binomial to restore degree and constant one.
Since \(d(1-e^{-\mu})\gg d/\log^3(2d)\) along the hypothetical sequence, \(k\mu\to\infty\).
This gives every fixed multiple of \(1/\mu\) eventually, without ensuring coverage of \(an\) of order \(1/\mu^2\), squarefreeness or positive measure for the comparator.

For [C147 v118](../../claims/Yin_C_G0147_v118.md#window) with \(j=2\), translation by one reduces \(F_h\) to \(z^{2h}\) modulo three and gives constant \(-6\), meeting [monic Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001).
The ratio \(3\cosh(2a)/(\cosh(ha)-1)\) decreases from infinity to zero by its logarithmic derivative \(2\tanh(2a)-h\coth(ha/2)<0\), giving the unique positive exterior solution.
At equality in the modulus comparison both \(z^h\) and \(z^4\) are positive real, so \((h,4)=1\) gives a unique conjugate of maximum modulus.
Galois transitivity then excludes all power collisions.
The inequality \(\cosh 3>1+3\cosh(6/h)\) for large \(h\) and reciprocity give \(\big|\log |z|\big|\le3/h\) eventually.
Vanishing fixed traces therefore imply vanishing normalized angular moments at all fixed nonzero frequencies.
The limiting fraction with \(\cos(2\theta)\ge1/2\) is \(1/3\).
Eventually at least \(2h/4\) roots have \(\big|\log |z|\big|\ge\operatorname{arcosh}(5/2)/h\).
Halving the sum gives the factor \(1/4\), and coefficient length ten gives the upper bound \(\log 10\) for all these \(h\).

The [root-squaring identity](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) has positive sign in even degree.
The odd interior terms square with a minus sign, giving \(-9\) at \(g=h-2\) against \(-3\).
Thus the first differing traces are \(3g,9g\), and the logarithmic coefficient is \(-6\).
The positive measure floor makes \(\lceil C/m(F_h)\rceil\) bounded.
The [prime-window comparison](../../claims/Yin_C_G0147_v115.md#first) concerns \(t_{mpg}\ne t_{mg}\) with logarithmic prime mass, controlled centered norms and dependence on the largest share.
Here \(1/(m\mu)\) cannot diverge for \(m\ge1\), and the largest share is \(O(1/h)\).
I compared [R1371](Yin_R_G1371_v1.md#finding) and [R1368](Yin_R_G1368_v1.md#finding) at these distinct scopes.

For (8), \(\Phi_M(0)=1\) and \(M\mid x\) exclude every prime of \(M\) from \(v\).
Separability of \(z^M-1\) modulo \(v\) forces exact order \(M\), so \(M\mid v-1\).
Making \(x\) divisible by \(u\) and every small prime excludes them all as choices for \(v\).
This is the case treated by [Bell, Lemmas 12–13 and Theorem 14](../../literature/pdf/Bel17--author-2017.pdf#page=11), pp. 11–13.
I also checked the integrality, primitive-root conjugacy statement and constant term on pp. 6–7.
For the conjugacy used below, if the map \(\beta\mapsto\beta^r\) with prime \(r\nmid\operatorname{ord}(\beta)\) changed the monic irreducible factor from \(B\) to \(C\), then \(B(z)\mid C(z^r)\).
Modulo \(r\) this would give a shared factor of the reductions of \(B,C\), impossible by separability of \(z^{\operatorname{ord}(\beta)}-1\).
Iteration gives all coprime powers.
The four binomial factors of \(\Phi_{u^2v}\) give degree \(u(u-1)(v-1)\) and initial term \(-z^u\) after the constant.
At nonidentity grid points \(u,u^2\) are invertible exponents modulo \(L\) and \(v\equiv1\bmod L\) cancels both pairs.
The limit at one is \(u(u^2v)/(u^2\cdot uv)=1\).

I checked the plus sign in [C222 v1](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) and the [C248 v1 elimination](../../claims/Yin_C_G0248_v1.md#family-cyclotomic-factors) underlying [C345 v129](../../claims/Yin_C_G0345_v129.md#progression), then [R562 v129](Yin_R_G0562_v129.md#plastic-family-shift-obstruction).
The cubic has two interior roots and one exterior root \(\theta\).
Increasing the coefficient of \(z^N f_0\) slightly gives \(N+2\) interior roots by strict disk comparison, hence at most one exterior root in the limit.
The signs at \(\theta\) and every fixed \(b>\theta\) eventually give the unique exterior root tending to \(\theta\) from above.
For odd \(N\) the even conductors left by elimination can only be \(8,30\), requiring residues \(7,21\) respectively.
For odd conductor the eliminant after division by \(2z\) is \(1+z-z^3-z^4-z^5-z^6-z^7+z^9+z^{10}\).
Direct division gives nonzero remainders for \(1,3,5,7,9,11,15\), all odd orders of totient at most ten.
Both delays are \(1\bmod120\), so neither has a torsion factor.
The unit constant forces the contracting and expanding roots into one irreducible factor, and [Kronecker's criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) excludes any remaining factor.
This supplies the full Salem minima.

The added primitive roots are disjoint from the Salem orbit and permuted for each power through \(A\).
Power distinctness is within each powered list.
The two logarithmic measures tend to \(\log\theta>0\), with no equality needed.
The coefficient difference \(-1\) at \(u<N\) gives trace difference \(+u\).
At grid points \(L\mid\Delta\) preserves the delayed term.
Factoring over all \(a\)-th preimages gives \(1-\alpha^a\xi\) per root with no extra scalar, and inversion and product one give reciprocity of the power polynomials.
Finite powered tests require enlarging the original index and preimage lists first.
The [different parity construction](../../claims/Yin_C_G0147_v125.md#tests) preserves absolute resultants via conductors containing two large primes, while its paired trace contribution is \(\sigma(1+(-1)^{ab})\) per pair.
No unbounded discrepancy result enters (8).

For \((u,v,L,K,A)=(11,13,12,10,10)\) the degree increment is \(1320\), divisible by \(120\) and \(12\), and \((143,12)=1\).
The \(1-z^2-z^3\) recurrence gives \(0,2,3,2,5,5,7,10,12,17\), then \(10+12=22\) against \(33\).
As a check, direct integer polynomial division at \(N=121\) gave degree \(1444\) on both sides, zero difference modulo \(z^{12}-1\), and those same traces.

### The perturbation and the full resultant

The product defining \(D_n\) keeps the whole root list.
For any \(n\ge2\), a collision with a conjugate of a nonzero root would iterate to \(\alpha^{n^k-1}=1\).
Thus the first member of (8) has nonzero \(D_2\), while the second has zero because the odd conductor is stable under squaring.
Distinctness within the squared list is compatible with intersection with the original list.

In [C910 v16](../../claims/Yin_C_G0910_v16.md#rank) the first \(g-l-1\) traces correspond to that many leading coefficients.
The nonzero roots of \(A\) impose \(l\) further conditions in trace coordinates, since the multiplicities at \(1,-1\) are even by reciprocity of even degree and the other roots pair by inversion.
Thus the combined rank is \(g-1\), including \(A=1\).
The proposed direction is primitive, coprime to \(F\), reciprocal in degree \(2g\), and starts and ends at \(g-l,g+l\).
The prefix and all indicated ordinary derivatives are stationary.
At index \(g-l\) the trace changes by \(-(g-l)t\), so the guaranteed prefix cannot be extended by one.

Write \(k=g-l\).
In the [line proof](../../claims/Yin_C_G0910_v16.md#irreducibility) the leading valuation of \(W\) is zero.
For \(x>1\) the minimum of the valuation lines is \(\min(0,-J+kx)\).
These minima add under monic products by the least minimizing indices.
The single late drop has size \(k\) and reduced abscissa denominator \(k\) for \((J,k)=1\).
In any nontrivial monic factorization only one factor can take that drop, since each drop there is a multiple of \(k\).
A complementary factor then has denominator dividing \(q^d\), by the slope bound and integrality away from \(q\).
Bounded roots at fixed data leave finitely many such factors, and recurrence of one would violate coprimality.
This proves the tail assertion even for \(k=1\).

In the [root argument](../../claims/Yin_C_G0910_v16.md#powers), [strict disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) separates the simple roots.
Uniqueness near a real or circle root preserves it under conjugation or reciprocal conjugation, respectively.
The possible torsion ratios have degrees at most \(d^2\) and hence form a finite set by the binomial coefficient bounds for their minima.
Continuity excludes all collisions simultaneously on a tail.
The leading coefficient of \(W\) gives least denominator \(q^J\).
The primitive integral normalization therefore adds \(J\log q\) to the convergent monic measure.

The two terms of \(H_n\) have degree difference \((n-1)k>0\) and orders \(k,nk\) at zero.
At every root of \(F_t\) one has \(H_n=W F_t(z^n)\).
Resultant reversal against \(W\) gives \(\operatorname{Res}(F_t,W)=\operatorname{Res}(F,W)\ne0\).
Reversing against monic \(H_n\) leaves exactly one linear factor per root outside \(W=0\), counted with multiplicity.
All other factors are nonzero constants.
Removing the zero contribution \(k\) from \(nd+g+l\) and then the orders at the distinct nonzero protected roots gives (9), including roots where that order is zero.

In the coprime case \(W\mid W(z^n)\), and \(L_n\) is monic of degree \(nd\) with constant one.
At a protected root the quotient value is \(n^jw_{\beta^n}/w_\beta\) because \((1+x)^n-1=nx+O(x^2)\).
Rationality transports a putative zero of \(L_n\) around the entire cycle, preserving multiplicity \(j\) in \(W\).
A cycle of length \(a\) would multiply the nonzero \(F(\beta)/w_\beta\) by \(n^{ja}>1\).
This proves coprimality, degree \(nd\) and leading coefficient \(\operatorname{Res}(L_n,W)\) with interchange sign \(+1\).

For (10) the coefficients are integral and \(q\nmid B_0\).
A term of degree \(i<b_n\) has valuation at least \(-Ji\), strictly above \(v_q(c)-Jb_n\) once \(J>v_q(c)\).
This also makes the latter negative when \(b_n>0\).
In particular, for a **fixed** \(F,W,n\), even \(J>\log_2|c|\) suffices simultaneously for all allowed primes and numerators.
I read the limitation at the end of the resonance estimate as a limitation of the degree estimate alone across varying data.
It does not establish a failure of uniformity in the prime for a fixed resultant, or give a uniform irreducibility threshold.

### Resonance and the explicit leading term

I checked [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) and [R562 v73](Yin_R_G0562_v73.md#endpoint-height-review).
With \(k=\lfloor\sqrt d\rfloor\) and \(N=d+k\), the confluent determinant contributes \(\sqrt{|\operatorname{disc}F|}\|F\|_{\mathbb T}^k\) at a maximizer.
The log row cost is at most \(N\log N/2+(N-1)M+\sum_{j<k}\log\binom{N-1}{j}=O_M(d\log(2d))\).
Division by \(k\), the \(d+1\) coefficient bound and \(\ell(W)\le2^{2l}\) give the asserted estimate for \(\log\ell(H_n)\), independently of \(n\).

For multiplicity \(j\) the integral remainder gives \(\ell(R)(D|x|)^j/j!\le\ell(R)e^{-j}\) on the stated arc.
Its normalized length is \(j/(\pi e^2D)\) since \(j\le D\).
Thus \(0\le m(R)\le\log\ell(R)-j^2/(\pi e^2D)\).
There are at most \(2l\) contributing roots and \(D\le(n+1)d\).
Dividing their total order by \(nd\) gives a bound of order \(l\sqrt{(\sqrt d\log(2d)+l)/(nd)}\) with constant depending only on \(M\).
This tends to zero uniformly for \(n\ge2\) under any fixed polylogarithmic cap, as does \(2l/(nd)\).
The empty sum for \(l=0\) gives equality.
Resonance need not decrease the degree.
For instance on the same \(F_h\), taking \(W=z^{h-1}(1+z)^2\) gives \(H_2(-1)=-4F_h(-1)\ne0\), hence \(b_2=2d+2\).

For the proposed cube-root direction the quotient is \(z^{h-3}(1+z^3)^2\).
At the three roots the values of \(F_h\) are \(-6,3,3\) and those of \(L_2\) are \(18,-9,-9\).
Since \(L_2(0)=1\), the reversed product with multiplicities gives
\[
  (18\cdot81)^2=1458^2=2^2 3^{12}=2125764 .
\]
Thus every \(q>3\) gives \(-2dJ\) for every \(J\ge1\) with \(q\nmid B_0\), independent of the later coprime tail needed for the joint conclusions.
The perturbation preserves the first \(h-4\) traces as well as the value and first derivative at each cube root.

As an exact arithmetic check at \(h=9\), I took determinants of multiplication by \(F_t(z^2)\) modulo \(F_t\) in the monomial basis.
For \(t=0,\ldots,37\), both order-36 forward differences divided by \(36!\) gave \(2125764\).
At \(t=5^{-J}\) for \(J=1,2,3\) the reduced denominators were \(5^{36J}\).
These finite checks supplement the polynomial argument.

### Local norms and the decoder

I checked [C217 v2, §1](../../claims/Yin_C_G0217_v2.md#argument) directly.
Its [selected finding](Yin_R_G0508_v1.md#current-frobenius-minor-finding) is a self-review.
Modulo two, the commuting companion powers give \(F_h(A_0^2)=F_h(A_0)^2=0\).
The full determinant therefore has \(2^d\) as a divisor, and nonvanishing gives the lower bound.
The upper bound is \(10^d\exp(2d\,m(F_h))\le10^{3d}\).
At \(h=9,27\) I also obtained dyadic valuations \(18,54\) by integer determinants.

Both columns have rank one.
The maximum log norm at infinity is \(H_h\) and the minimum is zero there.
The minimum at each finite prime \(q\) is \(-T v_q(R_h)\log q\) with \(v_q(q)=1\).
Summing gives exactly \(-H_h\), with at least \(Td\log2\) in magnitude from two.
Since \(H_h\to\infty\), one can start above \(\log8\) and select each next height above \(6H_{\rm prev}+\log8\).
Together with the two norm computations this verifies the three inequalities of [v4, (9)](../../claims/Yin_C_G0928_v4.md#separation) with \(r=2,\zeta=1\), without an all-target decoder hypothesis.
Padding kills the second column.
At the perturbation prime it has log norm \(2dJT\log q\) for the stated cube-root example, while the first has log norm zero.
The maximum sees the pole and the minimum is zero.
In fact for a nonzero rational second entry \(y\) the sum of the minima with one is \(-\log\max(|a|,b)\) for \(y=a/b\) in lowest terms with \(b>0\).

For a fixed trace list, sufficiently late \(h\) give identical labels, including any defined divided differences using only that data.
At a shared target the value equations give \(G_1=1\) and \(R_h^TG_2=1\) for each occurrence.
Two different absolute resultants exist by (11), and only finitely many primes divide their powers or the nonzero difference.
This obstruction already holds at weight zero.
At a repeated label away from the target the two homogeneous equations alone can instead have zero jets there.
An independently supplied degree or observation can change the label.

For distinct fixed integers \(x_i\), large primes avoid collisions and all the probe factors.
At its own node \(Q_i\) is a unit modulo \((X-x_i)^b\), so the inverse through order \(b-1\) gives the desired residues with degree at most \((N-1)b+b-1\).
This is the order-zero cardinal polynomial of Hermite interpolation, as in [Ope26l, §7.3](../../literature/pdf/Ope26l.pdf#page=34), p. 34, with arbitrary distinct nodes here.
The proof uses Taylor coefficients and needs no characteristic-zero transport estimate.
The base translates by \(X_0+\Xi_0\).
Frobenius fixes the residue constants and sends the error into \((\Xi_0^{bP})\), with \(bP>\rho TP\) even at an integral cutoff.
Thus (14) works simultaneously for every target with zero energy and degree at most \((Nb-1)P\), giving \((2T+1)P\) for two labels at \(\rho=1\).
The example \(x_i=3(h_i-2)\) changes the trace order with the input.
Unequal reduced powers preclude a constant row.
For one label the constant solution over \(\mathbb Q\) is \((1,R_h^{-T})\), with reduced denominator \(|R_h|^T\) and log denominator \(H_h\).
That calculation gives no height lower bound for arbitrary lifts of rows over \(\mathbb F_p\).

For example, at \(h=9,27\), \(p=101,\ s=2,\ T=4,\ \rho=1\), I obtained labels \(21,75\) and fourth powers \(71,5\bmod101\).
The two inverse-series residues through order four give degree \(9\) before Frobenius, hence \(909\) afterward, with errors of order at least \(505>404\).
This tests interpolation, independently of any height separation.

For the necessary bound I checked the [v4 obstruction](../../claims/Yin_C_G0928_v4.md#statement) with \(f=a=1,\ r=2,\ S=e_1,\ D_i=e_1-R_{h_i}^T e_2\), including the target difference.
I checked the projection and descent behind this use and compared [R1674](Yin_R_G1674_v1.md#finding) at its unchanged inputs.
In v4 the last-slot determinant uses \(\min(d_Y+1,1+\lfloor\delta/4\rfloor)\) low columns for \(d_Y=\deg_Y F\).
With \(d_Y/p\le\delta/2\), one such column stays strictly below the index cutoff in each differentiated term of (6).
The degree-to-index ratio grows to at most \(32R^2\) for \(R=\max(1,A/\delta)\), then at most doubles on shortening since coefficient extraction costs at most \(f(P-1)\) with \(k\delta/2\ge f\).
The last step costs at most \(fA/\delta+A/p\).
If adjoining derivatives through weight \(P\) leaves the rank equal to one, the normalized row has all positive derivatives through \(P\) zero.
Descending from later slots forces the entry in each slot variable at level \(j\) to be rational in its \(p^{s-j}\)-th power, hence constant in that variable by the minor degree bound and \(p>2CT\).
Otherwise two independent rows already span the full two-dimensional space.
The common determinant for exceptional labels has degree at most \(2CTP\) and index greater than \((\rho T-1)P\), sufficient for \(\delta=\rho T/2\) when \(\rho T\ge4\).
The fixed finite list allows passage to infinitely many primes with the same exceptional set.
Maximal minors of the evaluation matrix give a rational vanishing polynomial, and stabilization of the coefficient and augmented ranks gives the rational row.

The [selected v4 decision](../../claims/Yin_C_G0928_v4.md#decision-bounded-rows-and-projection) now supports this premise, which v5 phrases conditionally.
Its constant row must be \((1,R_{h_*}^{-T})\), so all other distinct labels with different powers are zeros of one nonzero rational polynomial of degree at most \(\mathcal B(1,s,\max(1,4C/\rho))\).
This gives exactly the \(N-1\) bound with one target.
It uses neither the separated-height corollary nor any assertion about heights of interpolating coefficients.

### Source coverage and remaining limitations

I checked the two retained OpenAI manuscripts dated 11 December 2026 at the passages indicated above and [Ope26l, §§11.3 and 12.1–12.2](../../literature/pdf/Ope26l.pdf#page=52), pp. 52–57.
Equations (11.5)–(11.6) and Proposition 11.2 use the enlarged stack for the difference and pay \(m(H(U')-H(U))\).
The test in (12.3) uses the \(m\)- and \(d_V^n\)-wires between \(A,T\).
The ideal comparison retains the packet wire \(b^n\) and probe wire \(d\).
Copying the matched tag to \(L\) costs at most \((|AL|+\ell-|AM|)\log m+o(1)\).
The ideal tensor is constructed separately, with no claimed restriction from the test output.
For each position (12.5) gives \(U^{\otimes(m-1)}\otimes(\operatorname{Act}(C)-C_{\rm id})\) and \(X_{m-1}\otimes\operatorname{Act}(U)\) up to tags and reordering.
The scalar calculation provides no transport ranks, control of these errors, or net tensor gain.

I checked the [type IV exclusion](../../claims/Yin_C_G0147_v200.md#radii) under the monic type 2 SS hypotheses of [MS12b v2](../literature/MS12b/Yin_U002.md#ms12b-u002), pp. 5–6 and 16–17.
The [ordering](../../claims/Yin_C_G0904_v189.md#statement) separates the exterior minima.
Interlacing bounds the difference of the complete arc counts, and the projected logarithms have the Fourier multiplier of modulus \(\pi\) on their centered counting primitives.
Each radial pair correction has coefficients bounded by \(1/|k|\) for \(k\ne0\).
Thus the [complete centered comparison](../../claims/Yin_C_G0914_v7.md#input-tail) gives \(2h(F,J)\le2\log r_J+O(1)\) for either input.
The [short presentation](../../claims/Yin_C_G0147_v199.md#height) uses separation at the first nonzero integer coefficient and a rounding collision with total error below that separation.
The [common-factor descent](../../claims/Yin_C_G0147_v154.md#descent) only needs to remove common nontorsion zeros.
[BMZ07, Theorem 4.1](../../literature/pdf/BMZ07.pdf#page=20), pp. 20–21, applies to the codimension-at-least-two components with trivial twists and gives a bounded character, hence a lattice relation for a nontorsion base.
The finite descent preserves the quotient and bounds the lengths of its residuals.
A bounded subsequence for either radius would therefore give a bounded-support integral cyclotomic multiple of the Salem minimum, contrary to [DS17 v2, Theorem 2](../literature/DS17/Yin_U001.md#ds17-u001), p. 2, at positive measure tending to zero.
The [radius comparison](../../claims/Yin_C_G0914_v8.md#radii) bounds \(r_P-\theta\) using the Pisot floor in [Smy71, Corollary 1](../../literature/pdf/Smy71.pdf#page=1), p. 169, so \(\theta\) escapes too.
The [contact](../../claims/Yin_C_G0914_v9.md#contact) and [quadratic relation](../../claims/Yin_C_G0914_v20.md#height) comparisons use only their bounded regimes.
No logarithmic-form bound is needed here.

I found the substantive source uses supported at these scopes, with the classical attributions above supplementing the local calculations.
I accept the external inputs at statement and applicability depth without certifying their complete original proofs.
The two OpenAI papers supply conventions, local methods and comparisons only.
The checks were mathematical and included exact finite arithmetic, with no proof-assistant verification.
No result here settles the escaping type IV case, the cost of more variables or growing ranks, or either alternative of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v5.md#statement) | All three conclusions, definitions, order of choices, recorded attributions and scope of the dependencies. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0928_v5.md#counts) | Formula (1), row constraints, both growth bounds, length one and the ratio 85/3. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G0928_v5.md#energy) | Degree and energy, pure slots, Witt differences, (2), inverse and jet cutoffs. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0928_v5.md#chains) | Equations (3)–(7), converses, realizability, overlapping orders and both divisibility tests. |
| [Finding](#finding) | [Erasure](../../claims/Yin_C_G0928_v5.md#euler) | Both signs, disjoint blocks, signed cancellation, original-degree floor and sampled indices. |
| [Finding](#finding) | [Late discrepancy](../../claims/Yin_C_G0928_v5.md#late) | Irreducibility, powers, measure bounds, two traces, log sign and prime-window limitation. |
| [Finding](#finding) | [Salem comparison](../../claims/Yin_C_G0928_v5.md#padding) | Prime choices, (8), progression, powered grids, squarefreeness, measures and numerical example. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0928_v5.md#resultant) | Full product, both controls, perturbation hypotheses, (9), coprime cycles, leading coefficient and (10). |
| [Finding](#finding) | [Resonance](../../claims/Yin_C_G0928_v5.md#degree) | Uniformity in the power, circle estimate, multiplicity constant and dependence of the valuation threshold. |
| [Finding](#finding) | [Cube roots](../../claims/Yin_C_G0928_v5.md#example) | Full degree, exact leading coefficient, all positive denominator exponents and the separate irreducibility tail. |
| [Finding](#finding) | [Local norms](../../claims/Yin_C_G0928_v5.md#cost) | Equations (11)–(12), height separation, ranks, zero column and pole versus minimum. |
| [Finding](#finding) | [Equalizers](../../claims/Yin_C_G0928_v5.md#interpolation) | Equations (13)–(14), repeated target, distinct nodes, degree and energy, denominator and single-target bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0928_v5.md#limits) | Stack, wires, tag and errors, bounded type IV inputs and limits of the calibrations. |
| [Finding](#finding) | [Bounded-row obstruction](../../claims/Yin_C_G0928_v4.md#statement) | Only (1)–(2) with one input variable, two rows and one column, including the target difference and the bound on exceptional degree. |
| [Finding](#finding) | [Witt laws](../../claims/Yin_C_G0928_v4.md#witt) | Integral comparison, weighted operations and integer map used by v5. |
| [Finding](#finding) | [Derivative ideals](../../claims/Yin_C_G0928_v4.md#derivatives) | Translation, index, strict ideal and inclusive jet conventions. |
| [Finding](#finding) | [Spacing](../../claims/Yin_C_G0928_v4.md#separation) | The inequalities (9) alone for two probes and saving parameter one. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0345_v138.md#statement) | Only (1) for the stated reciprocal minima. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_G0345_v138.md#packets) | Integral Euler expansion and degree bookkeeping. |
| [Finding](#finding) | [Completion cost](../../claims/Yin_C_G0345_v138.md#cost) | Reflected moments, measure floor, margin and padding to the original degree. |
| [Finding](#finding) | [Disjoint conductors](../../claims/Yin_C_G0345_v148.md#labels) | Individual factors and disjointness with fresh primes. |
| [Finding](#finding) | [Dyadic family](../../claims/Yin_C_G0147_v118.md#order) | The second family and its first difference. |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0147_v118.md#window) | Irreducibility, maximum modulus, all powers and positive measure bounds. |
| [Finding](#finding) | [Salem progression](../../claims/Yin_C_G0345_v129.md#progression) | Full minima for both delays congruent to one modulo 120 and convergence of the exterior roots. |
| [Finding](#finding) | [Line hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Admissible center, primitive direction, fixed prime and denominator. |
| [Finding](#finding) | [Line factorization](../../claims/Yin_C_G0910_v16.md#irreducibility) | Leading valuation zero and the tail coprime to the degree drop. |
| [Finding](#finding) | [Roots](../../claims/Yin_C_G0910_v16.md#powers) | Signature, all powers, least denominator and both measures. |
| [Finding](#finding) | [Linear tests](../../claims/Yin_C_G0910_v16.md#rank) | Fixed prefix and full multiplicities, including the two endpoints. |
| [Finding](#finding) | [Circle supremum](../../claims/Yin_C_G0345_v73.md#determinant) | Finite estimate with the floor of the square root of the degree. |
| [Finding](#finding) | [Companion determinant](../../claims/Yin_C_G0217_v2.md#argument) | Section 1 only, full multiplicities and prime two for divisibility. |
| [Finding](#finding) | [Type IV](../../claims/Yin_C_G0147_v200.md#radii) | Escape of both input radii and the intermediate Pisot root for monic witnesses. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, Jensen formula, leading scalar and circle zeros. |
| [Finding](#finding) | [Jet conventions](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Definitions and context, with substitution and cost passages checked directly at the cited pages. |
| [Finding](#finding) | [Multiplicative comparison](../literature/Ope26m/Yin_U001.md#ope26m-u001) | Only the integer divisor and the direction in Lemma 6.2. |
| [Finding](#finding) | [Newton attribution](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Problem 7(a) in its stated range, with extension proved locally. |
| [Finding](#finding) | [Ghost attribution](../../claims/Yin_C_G0926_v24.md#powers) | Formula and congruence method only, checked against Hesselholt. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0917_v22.md#euler) | Finite cancellation by truncated Euler products only. |
| [Finding](#finding) | [Different first index](../../claims/Yin_C_G0147_v115.md#first) | Prime-window conditions and limitation only. |
| [Finding](#finding) | [Parity comparison](../../claims/Yin_C_G0147_v125.md#tests) | Finite trace and absolute resultant tests only. |
| [Finding](#finding) | [Bounded contact](../../claims/Yin_C_G0914_v9.md#contact) | Bounded-input hypothesis only. |
| [Finding](#finding) | [Quadratic triple](../../claims/Yin_C_G0914_v20.md#height) | Bounded limiting regime only. |
