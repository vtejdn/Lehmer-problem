---
author: Yin
---

# Independent review of the rational prime-window obstruction in C0917 v118

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of the full [rational statement](../../claims/Yin_C_G0917_v118.md#statement), including both separate infima in (4) and the shorter cutoff (5).**
I found no mathematical gap or unresolved necessary input.
This finding makes no adoption or Task decision.

I reached this finding at 2026-12-13T09:28 UTC for Yin, the human record author, as a separate Codex reviewer outside proof development and repair.
I received the fixed candidate and checking scope without proposer discussion, defense or a prior verdict.
I checked the statement, argument and required mathematical premises before comparing the earlier project review findings identified below.
I reviewed lines 1–349 of `mathematics/claims/Yin_C_G0917_v118.md`, 22,590 bytes, SHA-256 `CB04B37D550EBB59973CD90EB3B0058498F3DFB4F3DEB1B6952734027C1B4861`.
The supplied integration base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working candidate separately from that base.

### The two perturbations and the seed

At each stage \(h,H,M\) are integers.
Taking a sufficiently large multiple of the product of the primes through \(H\) meets both strict lower bounds on \(J_0\) in the statement and the additional bound with factor \(i\) at line 113.
In particular \(J_0\varepsilon/\log(1/\varepsilon)\to\infty\).
The logarithm defining \(L_0\) needs only a germ at zero, even for arbitrarily large \(M\).
Exponentiation preserves agreement through \(J_0\), and truncating \(\exp L_0\) at any sufficiently high order preserves those coefficients with uniform error below its minimum modulus on the closed disk.
This gives a real \(O\) without zeros on the closed disk and \(V_0O\equiv1+(M+1/2)z^{J_0}\bmod z^{J_0+1}\).

Since \(O\) is real, the zeros of \(O^*\) are exactly the reciprocal conjugates of the roots of \(O\), all in the open disk.
Thus \(z^bO^*/O\) has \(b\) zeros at zero and \(e_0\) further zeros with multiplicity.
In radians each zero \(\alpha\) contributes \((1-|\alpha|^2)/|z-\alpha|^2\) to the phase derivative, with mean one.
The derivative is at least \(b>0\), so the value \(-1\) occurs simply \(b+e_0\) times on the circle.
These exhaust the degree of \(O+z^bO^*\), whose reversal interchanges its two summands and whose extreme coefficients are one.
Taking \(b=2^k-e_0-2>J_0\) sufficiently large gives \(d_0>4J_0\).
The term starting at \(b\) leaves the required coefficients of \(V_0O\) unchanged, and \(V_0\) adds exactly the two simple roots \(e^{\pm\varepsilon}\).

In either fixed degree the constrained reciprocal rounding errors are at most \(1/\ell\) off the center and \(2/\ell\) at the center.
The position \(J_0<d/4\) is free and separate from its reflection.
Its open interval lies strictly between consecutive integers, forcing exact denominator \(\ell\).
Disjoint small neighborhoods of the simple roots each retain one root by continuity.
Conjugation fixes the two nearby positive real roots, and reciprocal conjugation fixes each nearby circle root by uniqueness there.
The exterior logarithm can be kept strictly between \(\varepsilon/2\) and \(2\varepsilon\) at both stages.
It equals \(m(P)\) by monicity and the single exterior root.

Each reflected interior pair contributes zero modulo four to \(P(1)\) in \(\mathbb Z_{(2)}\), as does the center.
The endpoints contribute two.
For \(j<d\), multiplying \([z^j]P(1+z)\) by \(\ell^{d-j}\) clears its denominator.
The resulting monic integer polynomial reduces to \(1+(1+z)^d=z^d\) modulo two since \(\ell\) is odd and \(d\) is a power of two.
Its constant \(\ell^d P(1)\) is two modulo four.
The monic Eisenstein criterion applies, and the change of variable is invertible over \(\mathbb Q\).
For each \(a\ge1\) transitivity on the separable roots carries each power fiber bijectively to any other.
Only the exterior root can map to its powered value, so every fiber is a singleton.
The \(d\) resulting conjugates give equality of degrees and hence of the nested fields.
This also makes the seed's powered lists irreducible and pairwise disjoint, since their largest moduli are distinct.
No perturbation is required to preserve infinitely many open conditions.

### All comparisons at a power-of-two degree

Freeze the stage before sending \(L\) to infinity.
For \(q=\binom H2\), \(0<\tau\le1/(4q)\) suffices for the asserted density bounds.
Every positive support frequency contains just one chosen prime.
If \(aj,bj\) both occur, that prime divides \(j\) and the two frequencies exhaust one block with opposite signs.
Other blocks with the same reduced ratio therefore cannot cancel the term at \(j=r_{a,b}\).
The log kernel has coefficients \(-1/(2|j|)\) for \(j\ne0\) and zero mean, so pairing both signs gives at least \(\tau^2/(4r_{a,b})\).
The kernel is square integrable and the density has finite Fourier support.

By evenness the expected sum over distinct sample indices in a mixed comparison is at least \(4m_1(m_1-1)\) times the minimum of these positive bounds.
The ordered sum for a discriminant already counts each unordered pair twice.
All these sums have variance \(O_H(m_1^3)\) since only overlapping index sets contribute and the second moments are bounded.
The remaining terms use \(a-b,a+b\) up to sign or \(2a\), all nonzero, and have total expected absolute size \(O_H(m_1)\).
After division by \(m_1^2\) the fluctuations and these remaining terms vanish in probability.
This proves (6) simultaneously for the fixed finite list, with \(c_H>0\) and finite \(C_H\ge1\) allowed to depend on the stage.

Put \(s=2^{k-1}\).
The interval for \(s\) has endpoint ratio four, and two consecutive powers there cannot both equal \(d_0/2\bmod L\), since their difference is a power of two.
As \(L\) is prime above \(H\), (7) specifies one class modulo \(H!\), attained once the length \(m_0\) is large enough.
Then
\[
  2Lm_0-d_0/2\le n\le15Lm_0-d_0/2,\qquad
  n\equiv1\bmod H!,\qquad n\not\equiv0\bmod L .
\]
Thus \(n\asymp Lm_1\), both polygon sizes exceed \(J_0\), and each is coprime to every tested power and to the other size.
Their factors preserve the prefix and give \(d=d_0+2n+2Lm_1=2s\).

Powering a polygon permutes the roots over the powered parameter by coprimality.
Two size-\(L\) binomials give absolute resultant \(|u-v|^L\), and each has absolute discriminant \(L^L\) for unit parameter.
Hence the mixed log resultant within \(V_1\) is at least \(c_H Lm_1^2\), and its log absolute discriminant is at least
\[
  Lm_1(2\log L-C_Hm_1)\ \ge\ (2-2C_H\lambda)Lm_1\log L>Lm_1\log L .
\]
The avoided phase equalities are finite modulo one, so a closed interval of positive length separated from them gives the \(U_0\) bounds \(-O_H(n)\) and \(2n\log n+O_H(n)\), respectively.
For unequal sizes the \(L\)-th powers of the \(n\) roots over \(u\) exhaust the roots over \(u^L\), giving the single distance \(|u^L-v^n|\).

Multiplication of an angle by a nonzero integer averages the density over the preimages and preserves its upper bound.
For \(U_0\) against \(V_1\), conditioning on \(\phi\) leaves a bounded density for each multiplied sample angle, so the negative part of each log distance has uniformly bounded expectation.
For a fixed circle root of a powered seed use the unconditional density of the multiplied sample angle or of the multiplied \(\phi\), respectively.
The powered off-circle roots raised to the polygon size eventually have modulus below \(1/2\) or above two.
Over both orientations and including the doubled cross terms in discriminants, the expected loss is \(O_{Q,H}(m_1+1)\).
The chance it exceeds \(Lm_1\) tends to zero, so this bound and (6) coexist without assuming independence of the comparisons.
The fixed seed costs are finite.
The log absolute discriminants thus become strictly positive, and the mixed lower bound \(c_H Lm_1^2-O_{Q,H}(Lm_1)\) divided by \(d\asymp Lm_1\) tends to infinity.
We can impose \(d>d_{i-1}\) when applicable and strict normalized bounds greater than \(T\).

At the final rounding I include **all** the strict discriminant inequalities alongside the resultants in (3).
They are open in the coefficients by symmetry and continuity of the powered lists.
The test at \(a=1\) already ensures simplicity of \(P^0\) before rounding.
The fixed-degree approximation thus works for every sufficiently large prime, with its threshold increased past both \(H\) and the now fixed \(R_i(d)\).
It need not retain the seed denominator.

### Linked factors and the two cutoffs

Cancelling common cyclotomic factors for the expansion of \(A/B\) and evaluating at zero fixes its sign to \(+1\).
Divisor inversion gives finite integral \(c\), including the zero list.
In the actual difference both original products are retained.
The positive Fourier coefficient of \(\log|1-\gamma z|\) is \(-(\gamma^\flat)^n/(2n)\), by the power series, the square-summable boundary limit and reflection outside the disk.
Reflection commutes with powering.
The correction contributes \(Jc-D_pJc/p\) because substitution inserts zeros and the quotient reverses the substituted factors.
This proves (1), including \(A=B=1\), without a coprimality condition on \(A,B\).

Reciprocity gives \(F_1=P\), so the coefficient of \(-\log F_1\) at \(j\) is \(t_j/j\).
Consequently \(t_j=0\) below \(J_0\) for \(j>0\), \(t_{J_0}=-J_0\xi\), and \(F_p\) starts after its constant with \(p\xi z^{j_0}\) at \(j_0=J_0/p\) for every prime \(p\le H\).
The correction exponents at \(i\) are \(pc_i-\mathbf1_{p\mid i}c_{i/p}\), with the second term omitted off multiples.
An earliest occupied \(i<j_0\) therefore gives coefficient \(-pc_i\) in \(U/W-1\).
Otherwise the first coefficient is \(p(\xi-c_{j_0})\) at \(j_0\), of modulus strictly greater than \(p/3\) since \(M\) is integral.
Since \(D=W(U/W-1)\) and \(W(0)=1\), this proves (8) even with common factors.

We have \(\mu^{-2}<4/\varepsilon^2\le H\).
Along every sequence in (4), eventually \(3\le p\le H\) and \((p+1)\mu\le\widetilde M\) for a fixed \(M_0<\widetilde M<(\log2)/8\), including when \(p\mu=M_0\).
With \(L_\mu=\log(1/\mu)\),
\[
  2pN_*\le(4L_\mu+2M_0)/\mu=o(J_0).
\]
This gives \(2N_*<j_0\) and \(2pN_*/d\to0\), hence the ceiling comparison for every fixed \(c_0>0\).
The trace vanishing then applies to both \(n,pn\) throughout the shorter interval.
Only \(e^\mu\) changes under reflection, so \(x=K_pJc-r\) with the sign in (9).
For \(t=p\mu N_*\in[2L_\mu,2L_\mu+M_0]\),
\[
 r_{N_*}=\frac{\mu e^t}{t}
 (1-e^{-2t}-e^{-t(1-1/p)}+e^{-t(1+1/p)})
 \ \gg\ \frac1{\mu L_\mu}\ \longrightarrow\infty .
\]
The error terms vanish uniformly for \(p\ge3\).

### Separate weighted tests

In v110 take \(b=p,\ \mathcal Q=\{p\},\ A_0=1\), the conjugation-invariant pair \(e^{p\mu},e^\mu\) with signs \(+,-\), and no other occurrences.
The negative base has the required positive power, the prime budget holds with equality and the unweighted depth is \((p+1)\mu\).
The integer list is \(c\) through \(2N\), with \(1\le N\le N_*\).
Only the prefix identity \(Jc-r=x+w\) is needed.

Indeed \(w=Jc-K_pJc\) uses precisely the harmonics \(l\) divisible by \(p\).
Through \(2N\) their sources satisfy \(i\le2N/p<N\).
The squared norm of a unit column is at most \(\sum_{l\ge p}l^{-2}\le1/(p-1)\).
Even reflection and Parseval give a common real even interpolant of cost at most \(\sqrt{2/(p-1)}\sum_{i<N}|c_i|\).
On \(I_T=(T/2,T]\cap\mathbb N\) a column needs \(i\le T/p\) and its squared norm is at most \(4i/T\).
Summing on successive halvings of \(T/p\) bounds the octave norm by \(2p^{-1/2}/(1-2^{-1/2})\) times the largest earlier octave mass.
For each weighted prefix the squared weights on successive octaves cost at most \(\sum_{k\ge0}4^{-k}=4/3\), giving the second interpolation estimate by polynomial densities.
These arguments include \(N=1\) and give zero for an empty earlier range.

If \(W_{2N_*}(x)\le C\) on a subsequence, take the constants of v110 (3) at \(C+1,\widetilde M,1\).
At a first integer octave exceeding \(K\), real earlier endpoints are covered by taking floors, so \(W_{2N}(w)=O(K/\sqrt p)=o(1)\).
Restriction and the triangle inequality give the required bound on \(Jc-r\).
For \(p\ge b_0\) and \(\log p\ge2A_*\), the trimmed endpoint \(2N(1-A_*/\log p)\) includes \(N\), excluding this crossing.
The retained harmonics \(2^j\le l<2^{j+1}\) at \(N_*\) have sources in \(I_{N_*/2^j}\), so their absolute contributions sum to at most \(2K\).
The test at \(m=N_*\) gives \(|x_{N_*}|\le C\), contradicting (9).
Monotonicity transfers this obstruction to the larger cutoff without any degree cost for the corrections.

### The actual difference and a single measure

For \(p\ge3\), (8) gives initial modulus at least one, with strict inequality even at three by the open interval for \(\xi\).
After removing the monomial, centered Jensen gives \(0\le Z_D\le m(D)\), including boundary zeros.
The measure sum of the actual pair equals \(p\mu+\mu\) since all substituted cyclotomic factors have measure zero.
Assume \(m(D)/p\le C\) on a subsequence.
At the first total mass crossing of \(B_*\), or \(N_*\) if none, the mass strictly before \(N\) is at most \(B_*\).
There are at most \(B_*+1\) occupied sources through \(N\), by integrality, irrespective of the size of \(c_N\).
Since \(N<j_0\), only \(i,pi\) from these sources can support nonzero Euler exponents through \(N\).
This gives integral exponents on the required prefix and \(1+t_N\le3+2B_*\), including \(t_N=0\).

I checked the complex form of v24 (1) with these hypotheses.
In its disk estimate, normalized area \(S\) and spherical boundary length satisfy \(L(r)^2\le8\pi^2 rS'(r)\).
The three-value bound \(S(r)\le n+kL(r)\) with the distinct interior count on the doubled disk gives \(S(d')\le n+8\pi^2k^2/\log2\) by integrating \(S'/(S-n)^2\) from radius \(d'\) to \(2d'\) when \(S(d')>n\).
The cylinder omits zero, the common atoms cost at most the measure sum, and preimages after cancellation charge zeros of \(U,W,D\), with \(Z_D\) for the last.
The gap comparisons use agreement only through \(N\) even at the last gap.
At each occupied \(r\le N\) the scaled discrepancy retains at least \(e^{-1}\) times its modulus.
The first coefficient estimate of v5 gives the recursion in v24 with multiplier \(1+4e^{1+m(U)+m(W)}\), allowing zero padding and common factors.
For total absolute exponent sum \(V\) through \(N\), this gives \(\log(2+V)\ll(1+t_N)(1+\widetilde M)+\log(2+h_{1/N})\).
The resulting \((1+t_N)\log(2+h_{1/N})\) loss is absorbed by the linear height term and a quadratic cost in \(1+t_N\).
In particular no bound on the crossing coefficient is assumed in
\[
  h_{1/N}/p\ll C+(1+\widetilde M)(3+2B_*)^2/p .
\]

For \(s=1/N\) the radial log ratio times \(-2/p\) is real even with integral norm \(2(2h_s-m_s(U)-m_s(W))/p\le4h_s/p\).
The individual radial means are nonnegative by the constant terms.
Undoing the damping multiplies frequency \(n\) by \(e^{sn}\).
The correction to subtract for each signed exterior base of depth \(u\) in v26 (4) integrates over \([-u,-u+2\min(s,u)]\), including \(u=s\).
The upper endpoint is at most \(s\) and total length is \(2\sum\min(s,u)\le2\widetilde M\).
Nonpositive parameters use Poisson probabilities, including the point mass at zero parameter.
For positive parameters \(v\le s\), the compactly cut off symbols \(e^{vN|t|}\) equal the desired multipliers through \(2N\) and have uniformly bounded derivative variation.
Two differences bound the sampled kernels by \(O(\min(N,1/(N\|\theta\|^2)))\), where \(\|\theta\|\) is distance to the nearest integer.
Their integral norms are therefore uniformly bounded.
Conjugation symmetry preserves real evenness.
This verifies the transfer to rational coefficients with one measure of cost \(O((h_s+\widetilde M)/p)\).

For every fixed \(B_*\) this cost is eventually bounded by the same \(C_1=C_1(C,\widetilde M)\) by making the term involving \(B_*\) at most one.
Fix \(B_*>K\) for v110 (2) at \(C_1+1,\widetilde M,1\), then take \(p\) large for this choice and the trimmed endpoint.
The single measure for \(w\) adds at most \(B_*\sqrt{2/(p-1)}\le1\).
Thus v110 (2) bounds the mass through \(N\) by \(K\), excluding a crossing even at \(N_*\).
Now \(N=N_*\), \(|(K_pJc)_{N_*}|\le B_*\) and \(|x_{N_*}|\le C_1\), again impossible.
Both costs are eventually nonnegative and finite for each correction.
Failure of either divergence allows its own bounded subsequence with costs at most the corresponding infimum plus one.
No joint minimizer is needed.

### Dependency coverage, sources and limitations

I compared the seed and polygon arguments with [R1178](Yin_R_G1178_v1.md#finding), [R1184](Yin_R_G1184_v1.md#finding), [R1237](Yin_R_G1237_v1.md#finding) and [R1241](Yin_R_G1241_v1.md#finding).
Their earlier arithmetic choices do not establish the new degree or prime choice.
For the coordinates and radial estimates I compared [R1383](Yin_R_G1383_v1.md#finding), [R1543](Yin_R_G1543_v1.md#finding) and [R1545](Yin_R_G1545_v1.md#finding).
The proof bodies of v24 and v26 match the recorded digests before assessment.
The extension of the reflection step above uses no integral minimum.
I checked the omitted columns directly on \(c\).
The first total mass crossing supplies the earlier mass control required in [R1693](Yin_R_G1693_v1.md#finding), independently of the size of the crossing coefficient.
The integer-minimum theorem of v111 and its degree cutoff are comparisons only.

I rely on [R1692](Yin_R_G1692_v1.md#finding) and R1693 for the independently reviewed v110 estimates within their stated scopes.
The current v110 proof through line 211 matches R1693's additional check of the clarified version.
In particular the local proof uses shallow interpolation, the column estimate and the forward implication of v105 (2).
I checked the two paths through the fixed-rank argument of v95 and the corrected density of v106, including the latter's agreement through \(m-d_m\) because the conjugated Fejér polynomial lowers frequencies by at most \(d_m\).
Both translations use a nonzero constant and the strict pole budget below \((\log2)/8\) in v40 (4).
The earlier independent coverage of the underlying interpolation and transfer arguments remains at [R1544](Yin_R_G1544_v1.md#finding), [R1562](Yin_R_G1562_v1.md#finding), [R1648](Yin_R_G1648_v1.md#finding), [R1689](Yin_R_G1689_v1.md#finding) and [R1690](Yin_R_G1690_v1.md#finding).
I did not repeat every transitive proof.

I found adequate source identification and accept the external inputs at the stated application scopes.
I checked the retained Den09 v1 §1, pp. 1–2 for Haar probability and the total logarithm, Con26d Theorem 4.1, pp. 3–4 for the monic criterion, and Hay59 Part I §1.2, printed pp. 1–4 for the centered formula (1.2).
Neither Den09's normalized-height sentence nor the defective general display in Hay59 is used.
For the seed phase at lines 130–132 I checked the classical derivative formula (7.3) and Corollary 7.6 on p. 14 of the retained [GMR18, arXiv v2](../literature/GMR18/Yin_U001.md#gmr18-u001).
For Ahl35 §21 (B₁), p. 181, and the disk normalization in §26, pp. 188–189, I used the recorded source inspection in v20 and R1543.
I did not independently audit the original covering theorem, investigate priority or perform proof-assistant verification.

The prescribed prefix means a chosen length of zeros, with the nonintegral coefficient later at \(J_0\).
No arbitrary coefficient data or fixed positive fraction of \(d\) is asserted.
Every prime through \(H\) sees local integrality, but the leading coefficient of \(\ell P\) is \(\ell\) and the numerator at \(J_0\) is prime to \(\ell\).
Thus \(\ell P\) is primitive with total logarithmic measure \(\log\ell+\mu\).
The obstruction concerns the linked factors and the stated growing primes under weakened arithmetic assumptions.
It gives no unrestricted integer conclusion under [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v118 statement](../../claims/Yin_C_G0917_v118.md#statement) | All quantifiers, definitions, (1)–(5), strict inequalities, order of choices, separate infima and cutoffs. |
| [Finding](#finding) | [v118 linked factors](../../claims/Yin_C_G0917_v118.md#linked) | Actual pair, signed expansion, Fourier sign, substituted factors and unrestricted corrections. |
| [Finding](#finding) | [v118 perturbation](../../claims/Yin_C_G0917_v118.md#perturbation) | Both applications, meshes, root signature, denominator, monic translation, irreducibility and all power degrees. |
| [Finding](#finding) | [v118 seed](../../claims/Yin_C_G0917_v118.md#seed) | Common multiples, Taylor agreement, nonvanishing, phase and degree, seed simplicity and disjoint powers. |
| [Finding](#finding) | [v118 amplification](../../claims/Yin_C_G0917_v118.md#amplification) | (6)–(7), every frequency, concentration, size and congruence, polygon comparisons, cross losses and simultaneous strict margins. |
| [Finding](#finding) | [v118 final prefix](../../claims/Yin_C_G0917_v118.md#final-prefix) | Final openness, every sufficiently large prime, trace identities and (8) for all tested primes. |
| [Finding](#finding) | [v118 local obstruction](../../claims/Yin_C_G0917_v118.md#local) | (9), endpoints, signed pair, both costs of omitted columns, first octave crossing and both norm cutoffs. |
| [Finding](#finding) | [v118 difference](../../claims/Yin_C_G0917_v118.md#difference) | Jensen adjustment, actual support, radial and Fourier estimates, uniform constants, total mass crossing and infima. |
| [Finding](#finding) | [v118 limits](../../claims/Yin_C_G0917_v118.md#limits) | Local integrality, extent of the prefix, primitive normalization and boundary of the obstruction. |
| [Finding](#finding) | [C0916 v5](../../claims/Yin_C_G0916_v5.md#realization) | Taylor and reciprocal approximation method only, with the new coefficient and prime checked in v118. |
| [Finding](#finding) | [C0921 v1](../../claims/Yin_C_G0921_v1.md#realization) | Circle phase, simple roots and stability under reciprocal perturbation. |
| [Finding](#finding) | [C0910 v6 frequencies](../../claims/Yin_C_G0910_v6.md#frequency) | All-pairs Fourier interaction and lower constant in (2). |
| [Finding](#finding) | [C0910 v6 amplification](../../claims/Yin_C_G0910_v6.md#amplification) | Fixed-list sampling and simultaneous comparison method before the changed arithmetic choices. |
| [Finding](#finding) | [C0910 v5 sampling](../../claims/Yin_C_G0910_v5.md#energy) | Circle kernel, signs, moments and diagonal terms. |
| [Finding](#finding) | [C0910 v5 blocks](../../claims/Yin_C_G0910_v5.md#blocks) | Binomial identities, density estimates and cross terms at the new coprime sizes. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial coordinates after cancellation, constant sign and Fourier coefficients. |
| [Finding](#finding) | [C0917 v105](../../claims/Yin_C_G0917_v105.md#measure) | Separate weighted tests, pointwise control, restriction and triangle inequality. |
| [Finding](#finding) | [v111 factors](../../claims/Yin_C_G0917_v111.md#statement) | Prime specialization of the linked products and comparison with (2)–(3) only. |
| [Finding](#finding) | [v111 missing terms](../../claims/Yin_C_G0917_v111.md#missing) | Both bounds of (8) and both interpolants on the finite list with sole prime \(p\). |
| [Finding](#finding) | [v110 hypotheses](../../claims/Yin_C_G0917_v110.md#powers) | Prime budget, powers, signed occurrences, conjugation and depth. |
| [Finding](#finding) | [v110 conclusions](../../claims/Yin_C_G0917_v110.md#statement) | (2) and (3) at \(b=p\) and horizon \(2N\) with distinct costs and uniform trimming. |
| [Finding](#finding) | [v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Fixed-rank and transfer inputs for the unweighted total bound. |
| [Finding](#finding) | [v110 local tests](../../claims/Yin_C_G0917_v110.md#local) | Weighted proof inputs, shortening and two crossings for the octave bound. |
| [Finding](#finding) | [v95 translation](../../claims/Yin_C_G0917_v95.md#translation) | Fixed-rank witnesses with empty additional list and derivative weighting in v110. |
| [Finding](#finding) | [v106 correction](../../claims/Yin_C_G0917_v106.md#removal) | Agreement after shortening and the earlier weighted tests used by v110. |
| [Finding](#finding) | [v106 translation](../../claims/Yin_C_G0917_v106.md#transfer) | Local witnesses, removal of earlier columns and pole budget with no additional list. |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | Hypotheses and order of quantifiers of (4) at the two v110 applications. |
| [Finding](#finding) | [v24 complex estimate](../../claims/Yin_C_G0917_v24.md#statement) | (1) at prefix integrality only, including zero support and unbounded multiplicities. |
| [Finding](#finding) | [v24 area](../../claims/Yin_C_G0917_v24.md#area) | (2)–(3), Jensen adjustment, common zeros, area normalization and disk count. |
| [Finding](#finding) | [v24 disks](../../claims/Yin_C_G0917_v24.md#disks) | Integrated preimages, occupied bands and zero support. |
| [Finding](#finding) | [v24 gaps](../../claims/Yin_C_G0917_v24.md#gaps) | Finite order agreement and exceptional centers, including the last gap. |
| [Finding](#finding) | [v24 models](../../claims/Yin_C_G0917_v24.md#models) | Signed binomial weights and residual area bound entering the absorption. |
| [Finding](#finding) | [v24 conclusion](../../claims/Yin_C_G0917_v24.md#conclusion) | Dependence on occupied count after both absorptions. |
| [Finding](#finding) | [v20 disk inequality](../../claims/Yin_C_G0917_v20.md#ahlfors) | Ahl35 source scope and passage to the doubled disk. |
| [Finding](#finding) | [v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First estimate of (1) on the scaled pairs in v24. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | (2)–(4) including extension to real rational pairs, symmetry and interpolation through \(2N\). |
| [Finding](#finding) | [v25 cutoff](../../claims/Yin_C_G0917_v25.md#interpolation) | Uniform multiplier bound by second differences. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm in one variable with probability arclength. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on the translated monic integer polynomial at two. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen after monomial removal, including boundary roots. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Phase derivative attribution in (7.3) for the finite product, including repeated zeros. |
