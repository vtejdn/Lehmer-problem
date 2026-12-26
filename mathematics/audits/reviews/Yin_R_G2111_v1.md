---
author: Yin
---

# Independent review of coefficient rounding, first crossings and endpoint information

## Finding

I found no mathematical gap in Proposition 1, Theorem 2 or Theorem 3 of [C475 v2](../../claims/Yin_C_G0475_v2.md#statement), including the statement in [the endpoint section](../../claims/Yin_C_G0475_v2.md#code) and the concluding application.
The conclusion uses the two external theorems at the source scope specified below.
An observation of rate below \(\mu\) cannot force all pairs sharing the indicated data to have the same endpoint.
This leaves open the choice of a particular favorable pair and gives no verdict on the unrestricted Mahler measure problem.

I completed this review for Sheng Yin at 2026-12-26T03:25 UTC as an isolated reviewing agent with no role in developing the proof.
I checked the entire working file with SHA-256 `E8947B10DD0FAC1D015521D1EB64C4AE4BF057AD6726F7B3E1F3A592BA0F97F5`, including (1)–(15).
I formed my initial findings from the candidate and the cited mathematical passages.
The start of the source unit's acceptance note for finite columns was visible with the GFL26 statement.
I consulted the selected input Claim decisions, the relevant portions of earlier project reviews and the remaining source evidence after forming those findings.
I received no proof-development discussion or author defense.
This review covers the identified text and its input interfaces, with no transfer of the earlier reviews to the new argument.

### Coefficient rounding and the two lower bounds

For (6), restricting a translate of \(T\) to finitely many rows can only decrease its Euclidean norm.
For \(T\ne0\), division by \(\|T\|_2\) therefore meets the signing hypothesis on every nonempty subset of columns.
At denominator \(2^r\) a step changes each odd numerator by one, stays in the original closed rounding interval and costs at most \(2^{-r}\kappa\).
The geometric sum costs at most \(\kappa\).
With an increasing exhaustion of the rows, dyadic approximation leaves only finitely many possible integer vectors on the fixed support.
A constant subsequence gives the inequality on every row, with integer entries fixed.
The zero tail requires no signing.
Adding the diagonal costs at most one.

At a disk zero \(w\), the first \(J+1\) coefficients of \(Ab\) in the Taylor test are \(\epsilon,0,\ldots,0\).
The bound \(c<1\) and \(\epsilon<\min(c,1-c)\) force those entries of \(n\) to vanish successively.
The tail of \(A(b-n)\) can offset at most \(c|w|^{J+1}/(1-|w|)\) at \(w\).
This contradiction works uniformly for a fixed finite set of nonzero integer multipliers after rescaling \(\epsilon\), even if \(n\) has unrestricted degree.
Exclusion of errors at most \(c\) suffices for an infimum at least \(c\).
For \(A_r\), the nonconstant coefficients have absolute sum one.
The numerator of \(b_J\) vanishes at one, and convolution of the average of \(J\) monomials with \(G\) costs at most \(1/(J(1-r))\) in supremum norm.
The numerator \(1-(1-X)n\) takes value one at one, so its first nonzero integer coefficient survives multiplication by \(G\).
Together with nearest rounding this gives exactly \(R(A_r)=1\).

In (1), reflection replaces each exterior \(\beta\) by \(1/\bar\beta\) in \(O\).
The corresponding quotient has circle modulus \(|\beta|\), and the other factors cancel.
Thus \(\|A-1\|_2^2=e^{2\mu}-1\) by Parseval and \(A(0)=1\).
For \(B=e^{-\mu}A\), the new shifted column is orthogonal to each past column and vanishes before the current time.
Restricting the past output to its remaining tail preserves this orthogonality.
Adding \(uB\) and deleting its combined first output gives precisely the energy increment \(u^2-s^2e^2\), where \(s=e^{-\mu}\) and the emitted value is \(se\).
It is positive for nonzero integral \(u\) under the stated strict threshold.

### Approximation, recurrence and reversal

Irreducibility in characteristic zero gives simple roots, and positive measure and the unit constant exclude torsion and zero.
The only nondecaying terms of \(1/O\) are the simple circle modes.
A common return makes each factor \(1-\xi^{-M}\) small with \(M\) arbitrarily large, including the vacuous case of no such modes.
After truncation to \(D\), the error in replacing \(D\) by \(AJD\) is at most \(\|A\|_1\|J-A^{-1}\|_1\|D\|_\infty\) using the Laurent inverse at the circle.
Shifting clears negative powers and gives \(E\le2\epsilon\).
Equality \(E=0\) would force \(Pb=Q\), impossible at a root of \(P\).

For every allowed \(L,n\), coprimality of \(P\) and \(Q\) and \(P\nmid L\) give \(QL-Pn\ne0\), and \(O(0)=1\) preserves the first nonzero integer coefficient.
The error after multiplication by \(L\) is at most \(E\|L\|_1\).
In (2) the cutoff example respects the bound on both halves of a period by oddness and periodicity.
For \(f=bL\), the two rounding choices for \(f-h(f)\) coincide at a nearby integer within the identity interval and otherwise lie between the integers bracketing \(f\).
Thus the diagonal costs at most \(1-\delta\) and (6) bounds the remaining tail apart from \(Th(f)\).
These give both lines of (3).

For \(a/(X-r)\), the coefficient at index \(i\) in the outer expansion minus that in the inner expansion is \(ar^{-i-1}\) for every integer \(i\).
The Taylor expansion of \(Q/P\) is integral, giving (7).
On the indicated annulus multiplication gives \(Ag=Q/O\) coefficientwise.
The bounded sequence \(g\) has a decaying negative tail, so convolution by the absolutely summable bilateral inverse gives \(\|g-b\|_\infty\le CE\).
This step requires no summability of the Taylor inverse of \(A\).

The identity \(P R_c=R_{c+d}P\) gives \(R_{c+d}Q=-Q\) at \(c=2N+M-d\).
Inverting the Vandermonde matrix on translated windows leaves only unit modes in \(g+R_cg\).
Simultaneous phase returns recover its supremum arbitrarily far to the right, where the reflected tail tends to zero and \(b\) vanishes.
This proves the \(CE\) bound in (8), hence the bounds \(3CE\) and \(3CE/2\) and the stated additional error after convolution.
A common shift by \(a\) adds \(2a\) to the reflection index.

Convolving \(g\) and \(-R_cg\) modulo one gives the factors \(L(r)\) and \(L(1/r)\) in (9).
The respective errors for \(bL\) are at most \(CE\|L\|_1\) and \(2CE\|L\|_1\).
All amplitudes are nonzero by irreducibility and reciprocity, and conjugation makes both sums real.
Translated windows exclude boundedness at the growing end even if different modes cancel at some times.
At the first forward crossing \(q\), every value \(u_{q-j}\) with \(j>0\) is in the identity interval.
Each mode then contributes its value at \(q\) times \(T(r)=A(r)-1=-1\).
At the last backward crossing the future terms give the same multiplier for \(T^*\).
Periodicity and the Lipschitz bound give (4) simultaneously for all admissible \(L\) at the same \(Q,b\), with crossing times allowed to vary.
Reversing the product uses the sum \(c+\deg L\) of the reflection indices.
Oddness supplies the minus sign for \(b_0'\), and removing a monomial on double reversal preserves the norm and divisibility test.

### Single exterior root and the fixed-time estimate

For the single root, \(\|T\|_1=(\beta-r)/(1-r)=\beta+1\) and \(A^{-1}(X)=\beta^{-2}A(X^{-1})\) on the circle.
The distance of \(u_i-v_i\) to the integers is bounded by \(D\) directly from \((g+R_cg)L\).
At the first \(|u_i|\ge1/3\), the preceding strict inequality and \(\beta\le3/2\) give \(|u_i|<1/2\).
Consequently \(|v_i|\ge1/3-D\ge1/4\) for the base case.
In the product the factor from \(Q\) and the powers of \(r\) is
\[
 |Q(r)|^2 r^{-c-2}=r^{d-2}(\beta^M+\beta^{-M}-2).
\]
Differentiating reciprocity gives \(P'(r)=-r^{d-2}P'(\beta)\), yielding the denominator in (10).
Multiplication by \((1-X)^k\) preserves admissibility, costs at most \(2^k\) in coefficient norm and multiplies the product by \(((\beta-1)^2/\beta)^k\).
The nonzero integer resultant has its other \(d-2\) factors bounded by \(W\) apiece.
This verifies the simultaneous finite-budget conclusion without a bound on the waiting time for a return.

For (11), reciprocity converts \(P(S^{-1})\) to \(S^{-d}P(S)\).
The two endpoint coefficients make any \(d\) successive circle coordinates free and \(X\) invertible in \(\mathbb Z[X]/(P)\).
This free additive group has no torsion, so the common nonzero Fourier frequency cancels from the character relation, also at negative indices.
Oddness removes the constant term and offsets change only phases.

In a minimal zero subsum of \(s\) labeled positions, division by the negative of one signed term gives a nondegenerate equation over \(\overline{\mathbb Q}\) in the tuple group \(\langle\alpha\rangle^{s-1}\) of rank \(s-1\).
Nontorsion makes the relative integer exponents unique for each tuple.
Distinct labeled positions can have the same exponent and opposite signs, so blocks of size two must be retained here.
For each fixed shape the sum over common translations costs at most \(\|b\|_2^s\), by Cauchy–Schwarz on two factors and the supremum bound on the rest.
Overcounting by all partitions is harmless for these absolute majorants.
The ESS02 count and the number of partitions depend only on \(l\) after bounding \(s\le2l\).
Summing Fourier norms gives (11).
For fixed \(P\), absolute summability of \(T\) and boundedness of \(h\) give uniform convergence from finite truncations.
Markov's inequality then bounds the probability by
\[
 (2C_l\|\widehat h\|_1/\delta)^{2l}(e^{2\mu}-1)^l.
\]
Since \(e^{2\mu}-1\le(e^2-1)\mu\) for \(0<\mu\le1\), this proves (5) uniformly in the degree, time and deterministic offsets.
It does not estimate the probability of a supremum over time.
For fixed \(P,L\), the error in (4) tends to zero with \(E\), whereas \(\kappa>0\) is fixed, so the first crossing eventually gives the required peak in (3).
Along shrinking records \(\kappa=3\sqrt{2\pi}\sqrt{e^{2\mu}-1}\) tends to zero without any uniform estimate of \(C\|T\|_1\) from this argument.

### Entropy and equality of the entire observation

In (12), \(p_0=1\) gives the displayed sign of the carry and the characteristic polynomial is \(X^d P(X^{-1})=P(X)\).
Iteration gives the stated integer vector \(Z_N\).
For a fixed endpoint value, the expanding projection of \(M_P^N s_0\) is in a translate of a bounded set.
The expanding determinant in absolute value is \(e^{N\mu}\), counting two real dimensions for a complex pair.
The complementary projection of \(s_0\) stays bounded.
Haar volume on the initial cube therefore bounds every atom probability by \(C_Pe^{-N\mu}\).

The spectral boxes in the proof number at most \(C_P N^{2d}e^{N\mu}\).
Points in a box stay within \(O_P(N^{-2})\) modulo one through time \(N\), including on rotation blocks.
A union bound over the \(N+d\) coordinates gives cut probability \(O_P(1/N)\).
Away from that event the centered lifts are close, forcing identical integer carries in each box.
One binary flag and the exceptional probability times \(N\) times the log alphabet size cost \(O_P(1)\).
This proves (15), since \(Z_N\) is a function of the word.

Write \(R_N=r_{[0,N)}\).
For fixed \(m,N\), the conditional chain rule and joint stationarity give
\[
 k\mathcal H(R_N\mid F_m)
 \ge \mathcal H(R_{kN})-\mathcal H(r_{[-m,0)})-\mathcal H(C_{[-m,kN+m)}).
\]
Each block has at least its preceding \(m\) carries and its translated observation window available.
Dividing by \(k\) and letting \(k\) tend to infinity gives the lower bound \(N(\mu-r_C)\) for every \(m\).
The loss in passing to \(Z_N\) is at most \(\mathcal H(R_N\mid Z_N)=O_P(\log(2N))\).
Equal bins of width \(1/N^2\) cost at most \(2(B_N+d)\log(N^2)\) in total.
After the additional entropy \(\mathcal H(D_N)=o(N)\), a positive lower bound remains for all sufficiently large \(N\), uniformly in \(m\).

Fix such an \(N\) and suppose that the full data determine \(Z_N\) on some conull set.
Compact inner approximations to the finitely many cells of each of the countably many maps, with summable losses, give a common compact subset of probability at least \(1-\epsilon\) on which all maps are continuous, including \(Z_N\).
On this compact set the nested closed sets of pairs agreeing on the bins, \(D_N\) and \(F_m\) but disagreeing in \(Z_N\) would have empty intersection.
Some finite stage would already have empty pair set.
The conditional entropy at that stage would be at most \(H_2(\epsilon)+\epsilon\log|\operatorname{range}(Z_N)|\) for \(0<\epsilon<1/2\), using binary entropy in nats.
Letting \(\epsilon\) decrease at fixed \(N\) contradicts the uniform lower bound.
The chosen pair may depend on \(N\) and the conull set.
The threshold in \(N\) need not be uniform in \(P,C\) or the sequence of labels.

### Neutral roots, forced discrepancy and the last application

A nontrivial character relation on two distinct coordinates would make a nonzero power of the unit \(\alpha\) rational, hence \(\pm1\), impossible.
Thus the two coordinates are jointly Haar.
For each root of modulus one, the weighted mean of the centered past coordinates has second moment \(1/(12m)\).
Along the squares the deviation probabilities are summable for each positive rational tolerance, and boundedness fills gaps of relative length tending to zero.
There are finitely many such roots, so the pair can be chosen in the given conull set intersected with this common full-measure set.

Equality of past carries makes \(w_j=\bar x_j-\bar y_j\) for \(j<0\) a homogeneous solution, extending uniquely from the \(d\) initial entries.
Boundedness at negative infinity removes contracting modes.
For \(|\lambda|=1\), averaging \(u_{-j}\lambda^j\) isolates its coefficient because for each other remaining root \(\nu\) the averages of \((\lambda/\nu)^j\) tend to zero.
That coefficient vanishes by the imposed limits.
The surviving expanding modes have coefficients \(O_P(\eta)\) by inversion on the initial window.
They give the uniform past bound and satisfy \(Au=0\) term by term since \(A(1/\lambda)=0\) for each expanding \(\lambda\).
With equal bilateral carries the solution would also be bounded at positive infinity and hence zero.
Together with (12) and (15), this proves the claimed sharpness at rate \(\mu\).

The two buffers and \(\eta\|P\|_1<1\) force the stated support of \(K\).
The endpoint difference is \(M_P^{N-1}K(M_P^{-1})e_d\ne0\), whereas \(P(M_P^{-1})=0\) by reciprocity.
For each allowed correction \(n\), the nonzero \(K-Pn\) remains supported on \([B_N,N-B_N)\).
Until its first nonzero index \(\ell\), the recurrence forces \(w-n=u\).
At \(\ell\) the difference from \(u\) is the corresponding nonzero integer, unchanged by \(A\) because its constant is one and \(Au=0\).
For nearest rounding on the block, the last \(B_N+d\) and first \(B_N\) entries round to zero.
The discrepancy at \(\ell\) forces \(|u_\ell|\ge1/2\), including ties.
Smallness before \(B_N\) places the first \(\delta\)-crossing in \([B_N,\ell]\).
At every \(j<i\) before that crossing, \(w_j-u_j\) is integral and \(|u_j|<\delta\), hence \(h(w_j)=u_j\).
It follows that \((Th(w))_i=(Tu)_i=-u_i\), and omitting the past changes this output by at most \(H\|T\|_1\sup_{j<0}|u_j|=O_{P,h}(\eta)\).
This proves (14) at one common index.

Each lag \(j\) contributes at most \(j\eta|p_j|\) from each end to \(\|Pb-K\|_1\).
Bounded Taylor coefficients of \(1/O\) give (13).
For arbitrary polynomial \(n\) with integer coefficients, the reverse error uses \(X^{-d}(Pb-K)/O(X^{-1})\).
The highest coefficient of \(K-Pn\) thus survives at its index minus \(d\) up to the same error as the forward first coefficient.
For the second approximant,
\[
 A(b'K-Qb)=(Ab'-Q/O)K-Q(Ab-K/O).
\]
Since \(\|Q\|_1=2\), the two costs are at most \(C_P\eta\) and \(2C_P\eta\), respectively.
The bilateral inverse gives \(\|b'K-Qb\|_\infty\le3CC_P\eta\), and \(M>N\) leaves the first copy's crossing undisturbed by the second.
The output at the shifted index changes by at most \(3H\|T\|_1 CC_P\eta\) on replacing \(Qb\) by \(b'K\).

The last indicator is measurable because the convolution is a uniform limit of continuous finite sums.
The Fourier condition in (5) holds directly for Lipschitz \(h\).
Parseval on bounded difference quotients gives \(\sum k^2|\widehat h(k)|^2<\infty\) by taking limits on finite frequency sets, and Cauchy–Schwarz gives absolute summability.
For fixed \(h,\delta\), (5) with \(l=2\) gives \(p=O_{h,\delta}(\mu^2)\).
The entropy rate is at most \(H_2(p)\le p\log(e/p)=o(\mu)\), with value zero at \(p=0\).
This use is conditional on sufficiently small positive measure.
It asserts neither the existence of shrinking records nor a frequency law for a different arithmetic selection.

### Source scope

I accept Guo, Fang and Lu, Theorem 1.1 in the retained first arXiv edition, and Evertse, Schlickewei and Schmidt, Theorem 1.1, at the exact statement and applicability scopes of the cited source units.
I checked the local deductions, including dyadic rounding, the infinite output and the repeated-index moment estimate.
I relied on the units' primary-source inspections and did not independently audit the original proofs.
The GFL26 use is confined to (6) and its consequences, including the upper bound in Proposition 1 and the second line of (3).
The crossing proof of (4) and the carry argument do not need signing.
ESS02 enters (11), (5) and the indicator application.
I found no missing substantive source input at these interfaces.
The denominator in the separation argument has constant one here, and the total logarithmic measure has no division by degree.
The older fixed Salem and hyperbolic comparisons supply no assumption on neutral directions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C475 v2 provenance](../../claims/Yin_C_G0475_v2.md#origin) | The two normalizations, first-coefficient method and fixed Salem comparison. |
| [Finding](#finding) | [C475 v2 statement](../../claims/Yin_C_G0475_v2.md#statement) | Definition of the distance, Proposition 1, all hypotheses of Theorem 2, (1)–(5) and the simultaneous quantifiers. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0475_v2.md#rounding) | Finite and infinite rows in (6), both lower tests, finite multiplier choice and terminal energy. |
| [Finding](#finding) | [Approximation and separation](../../claims/Yin_C_G0475_v2.md#separation) | Arbitrarily small positive error, unrestricted correction degree and both inequalities in (3). |
| [Finding](#finding) | [Shift orbit](../../claims/Yin_C_G0475_v2.md#crossing) | Laurent expansions, (7)–(9), both crossings in (4), antisymmetry, reversal and monomial shifts. |
| [Finding](#finding) | [Single exterior root](../../claims/Yin_C_G0475_v2.md#single) | Norms, derivative, product, multiplier cost in (10) and the uniform finite-budget comparison. |
| [Finding](#finding) | [Haar moments](../../claims/Yin_C_G0475_v2.md#haar) | Character expansion, repeated indices, rank, translation sums, (11) and uniformity in (5). |
| [Finding](#finding) | [Scope of the tests](../../claims/Yin_C_G0475_v2.md#scope) | Fixed-input limit, vanishing signing cost on shrinking records and the distinction between fixed and selected times. |
| [Finding](#finding) | [Theorem 3 and endpoint data](../../claims/Yin_C_G0475_v2.md#code) | State and carry conventions, (12), all quantifiers and conclusions including (13), (14) and sharpness. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0475_v2.md#information) | Both bounds in (15), conditional block argument, entropy costs and full observation on any conull set. |
| [Finding](#finding) | [Interior crossing](../../claims/Yin_C_G0475_v2.md#interior) | Elimination of neutral modes, injectivity, support, nondivisibility, all corrections, truncation and the second approximant. |
| [Finding](#finding) | [Indicator application](../../claims/Yin_C_G0475_v2.md#limit) | Measurability, Fourier condition, binary entropy rate and limits of the pair conclusion. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv:0905.0604v1, natural logarithms and the monic root sum including circle zeros. |
| [Finding](#finding) | [Den09 normalization finding](../literature/Den09/Yin_U001.md#height-normalization-finding) | The warning concerns the normalized height and does not change the root sum used here. |
| [Finding](#finding) | [GFL26 U001](../literature/GFL26/Yin_U001.md#signing) | First arXiv edition, p. 1, Theorem 1.1, finite real matrices with column two-norm at most one and strict discrepancy bound \(3\sqrt{2\pi}\). |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 of arXiv:2610.33631v1, monic resultant product and coefficient length only. |
| [Finding](#finding) | [ESS02 U001 inspection](../literature/ESS02/Yin_U001.md#ess02-u001) | Retained arXiv:math/0409604v1, printed pp. 807–808 and 810, theorem and rank inspection limits. |
| [Finding](#finding) | [ESS02 Theorem 1.1](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Nondegeneracy and uniformity for tuple rank and variable count both equal to \(s-1\). |
| [Finding](#finding) | [ESS02 specialization](../literature/ESS02/Yin_U001.md#ess-normalized-power-shapes) | Labeled integer exponents, fixed signs, minimality, translations and size two. |
| [Finding](#finding) | [C475 v1](../../claims/Yin_C_G0475_v1.md#statement) | Unit-modulus normalization and polynomial isometry. The bilateral Laurent coefficients here differ from the Taylor coefficients of the same inverse there. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | First nonzero coefficient after division, with the denominator constant evaluated anew. |
| [Finding](#finding) | [C927 v1](../../claims/Yin_C_G0927_v1.md#torus) | General two-sided recurrence, free initial coordinates, dual quotient and character integration. No all-powers degree hypothesis is needed here. |
| [Finding](#finding) | [C927 v1 setting](../../claims/Yin_C_G0927_v1.md#statement) | Distinction between the extra degree assumption of the surrounding result and the general recurrence description. |
| [Finding](#finding) | [C933 v87](../../claims/Yin_C_G0933_v87.md#statement) | Removal of minimal signed subsums only. The restriction to distinct exponents does not carry over to (11). |
| [Finding](#finding) | [C933 v87 partition argument](../../claims/Yin_C_G0933_v87.md#partition) | Checked the role of distinct occupied positions. No weighted partition bound is used here. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Meaning of a shrinking sequence of strict degree records in the scope comparison. |
| [Finding](#finding) | [C798 v2](../../claims/Yin_C_G0798_v2.md#mp3-actual-integral-seeds-in-every-fixed-salem-degree) | Reciprocal trace seed at fixed Salem degree, for comparison only. |
| [Finding](#finding) | [C303 v1](../../claims/Yin_C_G0303_v1.md#two-endpoint-carry-lower-entropy) | Earlier endpoint identity using the stable and expanding splitting, for comparison only. |
| [Finding](#finding) | [R687](Yin_R_G0687_v1.md#whole-compression-independent-finding) | C475 v1 normalization and Parseval isometry only. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | First surviving coefficient with the denominator of C147 v199. |
| [Finding](#finding) | [R1506](Yin_R_G1506_v1.md#finding) | Two-sided character and Haar argument of C927 v1. |
| [Finding](#finding) | [R2037](Yin_R_G2037_v1.md#finding) | Inherited signs, distinct positions and normalization in C933 v87. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Conditional degree records in C933 v35. |
| [Finding](#finding) | [R1019](Yin_R_G1019_v1.md#whole-v2-multiple-neutral-packet-finding) | Fixed-degree integral trace construction in C798 v2, comparison only. |
| [Finding](#finding) | [R543](Yin_R_G0543_v1.md#current-coding-entropy-finding) | Self-reviewed hyperbolic scope of C303 v1, comparison only. |
