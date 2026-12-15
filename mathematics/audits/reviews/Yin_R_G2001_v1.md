---
author: Yin
---

# Independent review of the two binary carry comparisons in C933 v61

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T23:39 UTC I found the full [C933 v61 statement](../../claims/Yin_C_G0933_v61.md#statement) and argument supported at the stated scope.
This covers (1)–(17) with (14) as a proposed condition, the conditional implication, both Salem families, the two strict records under the stated catalogue coverage and the torsion comparison.
For each of \(\rho=3/4\) and \(\rho=1/2\) the examples refute the logarithmic test imposed across all eligible degrees.
They leave its eventual version open.
I make no Claim assessment or Task completion decision.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed path, digest, review instructions, Task context and authorized source boundary.
Before inspecting the candidate I verified the working-file SHA-256 `E4F7C9426ACCD27350206BE54E6CB5771808B2823AC9FAC3602C92680F85214B`.
I reviewed lines 1–564, all 33,021 bytes before any decision append.
I read the applicable rules and Task materials, checked the exact argument, necessary mathematical inputs and source passages, and formed my first findings before consulting prior project verdicts.
The candidate itself identifies earlier checks.
I then compared the selected decisions, findings, relationships and bindings with the uses below.
The mathematical prefixes of v55 and v35 match the digests in R1995 and R1890 respectively.
I found no local `mathematics/erratum.md` or relevant pending objection.

### The two signs and the terminal carry

The last multiplication column determines every nonleading coefficient of the monic \(P\).
Its restriction to the reciprocal perturbations is injective of rank \(g=d/2\) at even degree.
This retains the required data before reduction and implies no estimate by itself.
The norm index follows from the determinant on the order even for \(I=R\).
In particular \(B_s\ne0\), its absolute norm is \(|P(2s)|\), and the indices multiply without any coprimality condition.

For \(s=-1\), complementing the odd bits in all four words sends each odd coefficient difference to its negative and preserves their joint law.
Thus for each fixed ideal the same collision probability can be computed at \(\beta=s\alpha\).
Evaluation at \(X=2s\) presents \(R/B_sR\) as \(\mathbb Z/M_s\mathbb Z\) with \(\beta\mapsto2\).
This works also for \(M_s=1\).

The polynomial of incoming carries equals \(XC(X)-c_N X^N\), so (6) includes the terminal bit with the indicated sign.
Each low bit has probability \(1/2\) given the past.
Agreement with the incoming carry permits either even column sum with equal conditional probability, and disagreement forces the odd sum and preserves the carry.
The path weights therefore factor as \(2^{-N}\) times the conditional transitions.
For two paths independent given one low word, equal carries are both refreshed with probability \(1/2\), giving each nonzero difference probability \(1/8\).
For unequal carries exactly one refreshes, giving agreement with probability \(1/2\) and otherwise preserving the difference.
This gives \(T\) from zero without conditioning on either terminal bit.
In particular \(K_{I,s}\) averages the sum of squared masses of the conditional law of \(C(\beta)\bmod I\).
The sum of squares bound applies to each of these laws and to the law of \(W(\alpha)\bmod I\), giving \(K_{I,s},p_I\ge1/Q\).

For the unrestricted collision each pair \((u,e)\) has weight \(2^{-N}\nu_{u,e}\) with the terminal probability still included in the subprobability.
Each residue of \(u(2)+2^Ne\) occurs at most \(J=\lceil2^{N+1}/M_s\rceil\) times, even counting impossible pairs.
Cancellation of \(B_s\) identifies its fiber with \(R/I\), where (6) translates each subprobability.
Pointwise Cauchy–Schwarz costs \(J\), translation preserves squared norms and nonnegativity permits combining the two terminal masses after summation.
Consequently for each \(s=\pm1\),
\[
 p_{B_s I}\le J2^{-2N}\sum_{u,e}\|\nu_{u,e}\|_2^2
 \le J2^{-2N}\sum_u\|\nu_{u,0}+\nu_{u,1}\|_2^2
 =J2^{-N}K_{I,s}\le(2/M_s+2^{-N})K_{I,s}.
\]
There is no assertion that the two \(K_{I,s}\) coincide.

### Fourier estimates and the order pairing

Finite character orthogonality contributes \(1/Q\) to each inversion.
The four independent bits give \(\cos^4(\pi x_i)\), while the coupled law in (7) puts \(A(s^ix_i)\) after the transition, on the outgoing state.
The latter expectation is a conditional squared modulus averaged over the low word.
The bound \(\sin^2(\pi t)\ge4\|t\|^2\) gives \(\cos^4(\pi t)\le e^{-8\|t\|^2}\).

In column zero of \(TA(t)T\) the two path weights can be chosen as \((9/16,1/16)\) in row zero and \((3/8,1/4)\) in either other row.
Their loss in absolute value is at least \(2ab\sin^2(\pi t)/(a+b)\ge\sin^2(\pi t)/16\).
All remaining terms cost at most their weights, which gives the claimed absolute row sum bound.
For the terminal column \(TA(t)\mathbf 1\) the corresponding pairs are \((3/4,1/8)\) and \((1/2,1/2)\).
Within either parity the chosen pairs of transitions are disjoint, with this terminal estimate when needed and norm at most one for unused factors.
Taking the geometric mean gives \(\exp(-\sum_i\sin^2(\pi s^ix_i)/32)\le\exp(-\sum_i\|x_i\|^2/8)\), including \(N=1\).
This proves (8) for all three laws.
Dropping the nonnegative tail energy and applying Hölder with \(r\) equal exponents gives (9), since a power of the unit permutes the characters in each block.
For \(r=1\) no Hölder step is needed.
The common bound is \(Q\max(p_I,K_{I,1},K_{I,-1})\le\sum_\chi e^{-rE(\chi)/8}\).

The centered lifts are rational because the group is finite, and their recurrence errors are integers because \(F(\alpha)=0\).
Each shifted subvector has norm at most \(\sqrt{E(\chi)}\), proving (10) with \(L^2\).
Interpolation gives the top coefficient functional \(\ell(w)=\operatorname{Tr}(w/P'(\alpha))\).
Reversing the columns of its integral product pairing gives a triangular matrix with unit diagonal.
Thus the dual of the order for this pairing is \(R\), and triviality on \(\lambda R\) is equivalent to \(\lambda\gamma\in R\) in (11).

Equal error vectors imply \(b_{i+1}=\alpha b_i\) through \(i=n-D-1\), using actual differences of lifts and no digit beyond \(n-1\).
In (12), evaluating \(F/(X-\alpha)\) at the other conjugates gives zero and at \(\alpha\) gives \(P'(\alpha)H(\alpha)\).
The integral discrepancies of the lifts contribute elements of \(R\).
Hence \(b_0\equiv H(\alpha)\gamma\bmod R\) and \(\lambda b_0\in R\), including when \(H(\alpha)=0\).
The high coefficient sum for \(|w|\le1\) and the negative low sum for \(|w|\ge1\) both give \(|\sigma q_h|\le L\), since \(w=\sigma\alpha\ne0\).
With \(|u_i|\le1\), the two endpoints give
\[
 |\sigma b_0|\le DL\min(1,|w|^{-(n-D)}).
\]
Multiplying over all embeddings gives \(|N_{K/\mathbb Q}b_0|\le(DL)^d e^{-(n-D)\mu}<1/Q\) by (2), impossible for nonzero \(b_0\).
Multiplication by \(\lambda\) transports the resulting kernel condition on \(\lambda^{-1}R/R\) to \(R/I\).
Every error vector therefore has at most \(\kappa_I(H)\) preimages, even for a noninjective multiplier.
Summing the majorant \(e^{-r\sum z_i^2/(8L^2)}\) with this multiplicity over all integer vectors gives \(\kappa_I(H)\Theta(r/(8L^2))^{n-D}\) in (3).
No maximal-order identification, strict separation from the unit circle or independence between blocks is needed.

### Faithfulness and the conditional saving

Each conjugate of a difference of sums is bounded by \(2N\max(1,|\sigma\alpha|)^{N-1}\).
Nonzero membership in \(I\) costs absolute norm at least \(Q\).
Thus the strict inequality (4) makes the collision event exact in \(R\) for \(I\) and both smaller ideals.
Dividing (1) by \(p_I>0\) gives \(K_{I,s}/p_I\ge M_s/(2+2^{-N}M_s)\) for each sign.

For \(N=3d^2\) and \(0<\mu<\log\theta\), every \(|s\sigma\alpha|<\theta<\sqrt2\).
The identity used for (13) gives \(|2-z|^2>2|1-z|^2\) at each such \(z\).
The nonzero integer norm of \(1-s\alpha\) gives the lower bound in (13), and \(|2-z|<4\) gives the upper bound.
In particular \(2^{-N}M_s\le1\).
At every chosen step (14) now costs at most \(3\cdot2^{-(1-\rho)d/2}\) in the ratio of successive collision probabilities.
The existence of a sign at every pair below \(J\) suffices to iterate starting from \(p_R=1\).
All four words in one largest exact fiber have probability \(e^{-4Nh_N}\) and force a collision.
This proves (15), with limiting lower bound \(\eta(1-\rho)\log2/24\) for \(J=\lceil\eta d\rceil\).
The contribution of \(\log3\) tends to zero, and taking \(J=\lceil16\log_2 d\rceil\) alone gives a vanishing lower bound.

I checked the two uses of v55 (29) under its general unit hypotheses.
The centered norm grid gives at most \((4N)^d e^{(N-1)\mu}\) binary values, so \(h_N\le\mu+d\log(4N)/N\).
For (26) use characteristic zero, \(h=d\), fixed \(k,b_0,\tau\), \(r_0=\min(k,b_0)\), and allow the equation and offsets to depend on the pair.
For \(k=1\) the gap is infinite.
With \(w=\lceil\sqrt{Nd\log(4N+1)}\rceil\) and \(m_0=\lceil\tau N/(r_0w)\rceil\), one has \(d\log(4N+1)=o(w)\), \(w=o(N)\) and \(m_0r_0w+(k-1)w\le N\) eventually.
The two boundary carries per marked part cost at most \((4N+1)^{2dm_0}\) choices by integral norm separation.
Equal boundaries for two words relative to one reference give equal block evaluations by subtraction of prefixes.
The common index in the block fiber then gives equal digits.
For each of the first \(m_0r_0w\) starts, some shift in \(0,w,\ldots,(r_0-1)w\) sends that start into a marked part, where the difference carry vanishes.
Thus \(Z_1\cdots Z_{r_0}\) is a nonzero polynomial of allowed degree witnessing (26).
Concatenation gives \(A(w)^{\lfloor N/w\rfloor}\le A(N)\).
Thus the color count is at most \(A(w)^{m_0}(4N+1)^{2dm_0}\), giving \(\gamma-N^{-1}\log C_N^*\ge(\tau/r_0)h_N-o(1)\).
The lower bound from (15) therefore gives a saving at least \(\tau\eta(1-\rho)\log2/(24r_0)-o(1)\) under the proposed linear-depth condition.
The errors vanish along the stated sequences, without assuming shrinking measure in these two estimates.

The record reduction uses the ceiling \(M\le2\), which bounds all coefficients at fixed degree and includes the constant two.
Failure of the gap forces infinitely many strict decreases to zero.
Below \(\theta\), removing zero roots and factoring exclude reducibility at a strict decrease, and both extreme coefficients have modulus one.
Smyth's strict bound applies to the monic irreducible minimizer.
For a degree drop to \(L'=\mathbb Q(\alpha^n)\), all extensions of an embedding of \(L'\) have equal modulus on \(\alpha\).
The product of their values is the image of \(\gamma'=\mathrm N_{K/L'}\alpha\) under that embedding.
Counting each embedding of \(\mathbb Q(\gamma')\) with its extension multiplicity gives \(m(P)=[L':\mathbb Q(\gamma')]m(\gamma')\), contradicting strict minimality since \(\gamma'\) has smaller degree and positive measure.
Hence a shrinking sequence would supply the required records, contradicting (15) and the upper bound on \(h_N\) under the linear-depth hypothesis.

### Family membership and uniform bounds

For either delay \(m=d+1,d+2\), the cubic has one real root \(\theta>1\) and a conjugate pair of modulus \(\theta^{-1/2}\).
On the unit circle \(|tg|<|X^mf|\) for \(0<t<1\).
The disk comparison gives \(m+2\) interior roots of \(X^mf-tg\), so at most one exterior root survives at \(t=1\), counting multiplicity.
Signs at any fixed point of \((1,\theta)\) for large \(m\) and at \(\theta\) give convergence from below.
For \(m=60h+2\) the derivative \(7-m<0\) at one gives existence already for \(h=1\) and all larger \(h\).
The inverse is the only interior root by anti-reciprocity of the numerator.
The constant term of each monic irreducible factor has modulus one, so both off-circle roots belong to one factor.
Kronecker's theorem makes every other factor cyclotomic.

For \(d\in\{d_0,2d_0\}\) in C162 v3 the terms in its formula (3) occupy the disjoint classes \(0,1,5\bmod6\), giving height one and degree \(d\).
For every prime \(p\le T\), each nonzero element of degree at most \(6T^2+12\) over \(\mathbb F_p\) is a zero of \(X^d-1\) of multiplicity at least \(p^3>4\).
The quotient therefore takes value one even at the zeros of \(H\) in this range.
For an odd delay the substitutions \(\zeta^2,-\zeta^2,-\zeta\) in the three order classes of C162 give the stated nonzero equations of degree at most twelve by clearing \(g/f\).
The constants or linear terms at zero distinguish the sides.
Reduction at two thus excludes every remaining cyclotomic factor.
The later choice between the two degrees in C162 serves a separate resultant estimate.
In particular the exclusions at three and seven hold for both choices eventually.
Since \(H(2)=21\) and \(H(-2)=9\), \(H(\alpha)\) is invertible modulo each \(B_sR\).
Multiplying the two Bézout identities with the specified repetitions proves invertibility modulo their product with powers, and the trivial quotient also has kernel size one.

For \(d=60h\) I checked the three even-delay eliminants in C345 v131 by integer polynomial multiplication and the residues \(1,2,4,6\) for orders \(3,5,12,30\) by division.
Of the possible orders \(1,3,5,12,30\) only one and five occur at \(m=60h+2\).
The quotient takes values \(1-12h\) and \(1+12h(3\pm\sqrt5)/2\) there, so \(X^5-1\) removes them exactly.
The terms \(X^{5j+5}-X^{5j+3}-X^{5j+2}\) and the initial constant give height one.
Both quotients are therefore the claimed irreducible Salem inputs.
A collision of positive powers of distinct conjugates would persist on moving one to the unique exterior root by an automorphism, which is impossible.
The fixed degree-ten value lies strictly below the common limiting measure, so neither family supplies unbounded strict records.

For these choices \(L=6\), \(D=d+4\) or \(d+5\), and eventually \(\mu\ge\mu_0\).
The floor plus one makes (2) strict.
For \(j=a+b\le cd/\log d\), using \(\log Q\le dj\log4\), \(DL\le12d\) and eventually \(\log d\le cd/\log d\), I obtain
\[
 n\le C_0d(j+\log d)\le d^2/(1000\log d),\qquad
 r\ge3000\log d-1\ge2880\log d.
\]
Hence \(r/(8L^2)\ge10\log d\).
The geometric tail \(2e^{-t}/(1-e^{-t})\) bounds \(\Theta(t)-1\), so the logarithm of its power in (3) is \(O(d^2d^{-10})\).
Together with \(\kappa_I(H)=1\) and the three lower bounds this gives \(1+O(d^{-8})\) uniformly on the first family.

On the second family the kernel and cokernel have equal size, bounded by \(\prod_{\zeta^5=1}|P(\zeta)|\le(d+1)^5\) by quotienting \(R/H(\alpha)R\).
For the sharper estimate, equal errors force the character differences to be five-periodic since \(H=X^5-1\).
The first five values distinguish them.
If two vectors were closer than \(1/(d+1)\), applying \(P(S)\) to the centered lift of their difference would give an integral vector by \(P(\alpha)=0\), with sup norm strictly below one by \(\|P\|_1\le d+1\).
It must vanish, and \(P(S)\) is invertible by the exclusion of fifth roots.
With a minimum energy representative the torus triangle inequality gives
\(\lfloor n/5\rfloor |v|_\infty^2\le2E(\chi)+2E(\chi_*)\le4E(\chi)\).
Splitting (9) equally gives the pointwise bound behind (17),
\[
 e^{-rE(\chi)/8}\le
 e^{-r\sum_i z_i^2/(16L^2)}
 e^{-r\lfloor n/5\rfloor |v|_\infty^2/64}.
\]
The second coefficient is at least \(N/1280=3d^2/1280\) since \(r\ge N/(2n)\) and \(\lfloor n/5\rfloor\ge n/10\).
The disjoint cubes around centered lifts give at most \((2k+3)^5\) vectors in shell \(k\), with weight at most \(e^{-3k^2/5120}\) each.
This series converges independently of the ideal.
Summing the first factor over \(z\) costs at most \(\Theta(r/(16L^2))^{n-D}=1+O(d^{-3})\) because the theta argument is at least \(5\log d\).
This proves (16).
The lower bound on \(p_I\) and (13) give (14) for both signs at each fixed \(0<\rho<1\) in that range, which eventually includes the logarithmic test.

### Exact obstructions and quantifiers

At a fixed \(P,a,b,\rho\), failure of (14) means \(K_{I,1}>M_1^\rho p_I\) **and** \(K_{I,-1}>M_{-1}^\rho p_I\) at that same pair.
The negation of the sufficient linear-depth assertion requires, for every \(\eta>0\), \(0\le\rho<1\) and degree cutoff, an eligible record above the cutoff and some \(a,b\ge0\) with \(a+b<\eta d\) failing both comparisons.
For the eventual logarithmic test at fixed exponent the cutoff must likewise be arbitrary, with the specified logarithmic depth instead.
The argument does not deduce a sequence of positive measures tending to zero from these failures.

Write \(T_N=d\log(2N)+(N-1)\mu\).
At \(j=\lfloor2T_N/(d\log2)\rfloor+1\), one has \(\log Q\ge jd\log2/2>T_N\) for every split, and likewise at all larger depths.
Along a hypothetical shrinking record sequence this \(j=O(\log d+d\mu+1)=o(d)\).
Then \(M_s/3>M_s^\rho\) eventually for each fixed \(\rho<1\).
This is an implication from the hypothetical sequence.
On the two Salem families the nonzero values \(f(2)=5,f(-2)=-7\) and fixed nonzero denominators give \(\log M_s=d\log2+O(1)\).
Thus at \(\lceil\xi d\rceil\) the leading constants in \(\log Q\) and \(T_N\) on scale \(d^2\) are \(\xi\log2\) and \(3\log\theta\), uniformly over all splits.
Choosing \(3\log\theta/\log2<\xi<\eta\) puts the obstruction strictly inside the proposed range for large \(d\).
At depth \(\lceil\eta d\rceil\) for smaller positive \(\eta\), including equality at the threshold, (2) forces \(n-D\gg_\eta d^2\).
If feasible, \(1\le r=O_\eta(1)\), so for \(L=6\) the theta power in (3) has logarithm of order \(d^2\).
Using \(p_I\ge1/Q\) with this bound cannot yield the desired order-\(d\) logarithmic comparison.

I checked the Mos26 coefficient rows through degree ten, accepting the reported exhaustion below \(1.3\) at the MRW08 scope.
Line 152 gives \(P_8(-X)\) as the sole row through degree nine.
Reflecting the halves on lines 154–160 and independently squaring roots over the integers gives signs \(-,+,+,+,+,+,+\) relative to \(6/5\), with \(P_{10}\) first.
I used the coefficient sum upper bound and the binomial coefficient lower bounds against \((6/5)^{2^k}\) after \(k\) squarings.
Sign substitution and \(X\mapsto X^q\) preserve measure for positive integers \(q\), and factorization gives an irreducible competitor of positive logarithmic measure and no larger measure or degree.
Since \(f(13/10)<0\), the entire interval \(1<M<1.3\) lies below Smyth's threshold.
This establishes strict records subject to that external classification.
I did not reproduce the exhaustive search.

The two trace polynomials in ascending coefficient order are \((1,-1,-4,0,1)\) and \((3,4,-5,-5,1,1)\).
Their signs alternate respectively at \((-2,-17/10,-3/5,2/5)\) and \((-2,-9/5,-7/5,-1/2,1)\).
The original polynomials change from negative to positive across \((1.280,1.281)\) and \((1.176,1.177)\) respectively.
These exact signs account for all trace roots, proving the Salem signatures and the strict upper bounds independently of tabulated decimals.

I recomputed the following by integer evaluation and division, with \(m_0=\min_s M_s\) and upper endpoint \(t/1000\).
\[
\begin{array}{c|c|c|c|c|c}
 d&N&(M_1,M_{-1})&t&
 \left\lfloor\dfrac{1000^N m_0^{18}}{(2N)^d t^{N-1}}\right\rfloor&
 \lceil16\log_2d\rceil\\ \hline
 8&192&(201,281)&1281&1741&48\\
 10&300&(1291,599)&1177&11220&54
\end{array}
\]
Both floors exceed \(1000\), so every split at depth at least eighteen satisfies (4).
Since \(M_s>81\), (5) gives \(K_{I,s}/p_I\ge M_s/3>M_s^{3/4}>M_s^{1/2}\).
Depth eighteen is inside both initial ranges.

For powers of two \(d\ge2\) the translated torsion polynomial reduces to \(X^d\) modulo two but its constant term is two, excluding any nontrivial monic integral factorization.
Here \(M_s=2^d+1\).
Each folded coordinate of \(W\) has \(3d\) signed terms with range of width \(6d\).
The support bound gives \(\log p_I\ge-d\log(6d+1)\), incompatible with the iterated upper bound \(-4d\log d+O(\log d)\) at the logarithmic cutoff.
This comparison uses (1) without positivity and lies outside the record class.

### Sources and limits of verification

I found the source identification and evidence adequate for these uses.
The published DF09 §1, (H1) and two-addend matrix on p. 788 and the preprint's (H1)–(H2) on p. 1 give the single binary carry transition probabilities \(3/4,1/4\) for staying and switching.
I checked both pages.
The shared low bits and three-state difference law are derived in v61.
The primitive quotient, parity filter and hyperbolic-unit comparisons do not supply the new estimates.

I checked Ope26u-U001 (J) at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` against the relative Jacobian declaration and its defining interfaces at the authorized literature scope.
The equal-field substitution has relative degree one and zero relative ramification charge.
A fixed positive rate \(u\) suffices since \(d_l^u(1+\log|\operatorname{disc}K_l|/d_l)=o_{\mathcal U}(H_l)\) absorbs each fixed \(C(u)\).
The specialization uses a finitely generated field over \(\mathbb Q\) and \(H_l\to\infty\) along the nonprincipal ultrafilter.
The evaluation identities are eventual for each fixed operation and the absolute height bound is \(O_{x,\mathcal U}(H_l)\) for every field element.
The normalized height computed over the generated field agrees with that in \(K_l\) by the embedding multiplicities and the local degree sum.
Applying the evaluation identities to each element and its inverse preserves nonvanishing eventually for the entire fixed list.
For the fixed finite nonempty list with nonzero determinants of \(df/f\) in the chosen basis, each \(\varepsilon>0\) gives an eventual upper bound \(\varepsilon H_l\) for the weighted sum of log determinant magnitudes minus penalties, simultaneously for every place selection.
The absolute value at a finite place has logarithm \(-v_{\mathfrak p}(z)\log p/e_v\) on a nonzero element \(z\).
The finite weight \(e_v f_v/d_l\) times the step \(\log p/e_v\) gives \(\log N\mathfrak p/d_l\) once if the selected tuple has any nonunit entry.
The infinite penalty vanishes.
The solution invokes this declaration, while the external checks inspected concern the final `sharp_higher_abc` theorem.
I found no separate comparison for (J) in that evidence.
I performed no transitive Lean proof audit or local replay.
The probabilistic argument applies no Jacobian estimate and assumes no such specialization.
The independent review concerns v61 and its actual interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v61.md#origin) | Opening claims, two roles credited in the candidate and the conditional coloring objective. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_G0933_v61.md#statement) | All hypotheses, order, total measure, two signs, (1)–(5) and the scope of the subsequent assertions. |
| [Finding](#finding) | [Laws and ideals](../../claims/Yin_C_G0933_v61.md#laws) | All principal ideals, indices, depth, four words, transition order, common length, multiplier and kernel. |
| [Finding](#finding) | [Coupling](../../claims/Yin_C_G0933_v61.md#proof) | Complementation, fiber bijection, (6), both terminal masses, transition law, the two lower bounds and (1). |
| [Finding](#finding) | [Fourier estimates](../../claims/Yin_C_G0933_v61.md#fourier) | Both formulas (7), every row and terminal column, even and odd grouping, (8) and the equal-block inequality (9). |
| [Finding](#finding) | [Recurrence errors](../../claims/Yin_C_G0933_v61.md#defects) | Integrality, (10)–(12), endpoint norms, kernel multiplicity, strict threshold (2) and full theta bound (3). |
| [Finding](#finding) | [Exact collisions](../../claims/Yin_C_G0933_v61.md#faithful) | Strict norm separation (4), equality for both smaller ideals and ratio (5). |
| [Finding](#finding) | [Conditional implication](../../claims/Yin_C_G0933_v61.md#transfer) | Both estimates (13), choice of sign in (14), iteration (15), largest fiber, rates and record quantifiers. |
| [Finding](#finding) | [Two Salem families](../../claims/Yin_C_G0933_v61.md#salem) | Exact polynomials and degrees, powers, limiting measures, block choice, common constants and first-family conclusion of (16) for all three probabilities. |
| [Finding](#finding) | [Five-periodic differences](../../claims/Yin_C_G0933_v61.md#periodic) | Polynomial kernel bound, separation, minimum energy, both exponents of (17), packing and uniform (16) on the second family. |
| [Finding](#finding) | [Large depths](../../claims/Yin_C_G0933_v61.md#failure) | Shrinking-sequence implication, all splits, strict family threshold and limitation of (3) at linear depth. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v61.md#finite) | Signatures and record status, both integer divisions, logarithmic cutoffs and simultaneous failure at depth eighteen. |
| [Finding](#finding) | [Torsion comparison](../../claims/Yin_C_G0933_v61.md#torsion) | Irreducibility, range of folded coordinates, iteration and scope outside the hypotheses. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0933_v61.md#inputs) | Direct dependencies, historical comparisons, addition attribution, Jacobian comparison and limits of the claim. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment and original scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives, without completion review. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain, positive total logarithm and both completion criteria. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 arithmetic observation requirement, for context only. |
| [Finding](#finding) | [C910 observations](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rank on the reciprocal perturbations. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank criterion only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation space and rank. |
| [Finding](#finding) | [C901 v400 domain](../../claims/Yin_C_G0901_v400.md#statement) | Original coordinate setting, distinguished from the general pairing calculation. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_G0901_v400.md#coordinate) | Top coefficient, trace denominator and integral dual in the monogenic order. |
| [Finding](#finding) | [Pairing selection](../../claims/Yin_C_G0901_v400.md#decision-full-coordinate-trace-profile) | Adoption of the coordinate calculation only. |
| [Finding](#finding) | [R1517](Yin_R_G0562_v1517.md#finding) | Independent coverage of the trace pairing in the coordinate order. |
| [Finding](#finding) | [C933 v55 domain](../../claims/Yin_C_G0933_v55.md#statement) | Word, evaluation, cut, embedding and gap conventions. |
| [Finding](#finding) | [Binary support](../../claims/Yin_C_G0933_v55.md#proof) | Support estimate for a unit, without the shrinking assumption in the final part of (8). |
| [Finding](#finding) | [Carry count](../../claims/Yin_C_G0933_v55.md#growing) | Integral norm separation for actual returns. |
| [Finding](#finding) | [Coloring](../../claims/Yin_C_G0933_v55.md#color-cost) | Characteristic zero option of (26), arbitrary units, fixed parameters and minimum over colorings. |
| [Finding](#finding) | [Marked intervals](../../claims/Yin_C_G0933_v55.md#upper-cost) | Lengths, offsets, rounding, legal starts and product equation. |
| [Finding](#finding) | [Largest evaluation fiber](../../claims/Yin_C_G0933_v55.md#largest) | Definitions and only the upper bound on \(h_N\) and lower bound on \(\sigma_N\) in (29). |
| [Finding](#finding) | [Eligible records](../../claims/Yin_C_G0933_v55.md#records) | Minimum through the same degree, strict decrease, threshold, powers and consequence of failure of the gap. |
| [Finding](#finding) | [C933 v55 selection](../../claims/Yin_C_G0933_v55.md#decision-incidences-on-one-return) | Adoption covering the two coloring estimates and the record reduction. |
| [Finding](#finding) | [R1995](Yin_R_G1995_v1.md#finding) | Independent v55 finding and bindings on support, (26), (29), marked blocks and strict records. |
| [Finding](#finding) | [R1995 rates](Yin_R_G1995_v1.md#the-exact-coloring-rate) | Boundary costs, index recovery, concatenation and support bound. |
| [Finding](#finding) | [R1995 records](Yin_R_G1995_v1.md#strict-records-and-the-scope-of-the-equivalence) | Strict decreases, reciprocity, degree preservation and distinction from the coloring equivalence. |
| [Finding](#finding) | [C933 v45 returns](../../claims/Yin_C_G0933_v45.md#returns) | Subtraction of prefixes in (17) and the two embedding bounds. |
| [Finding](#finding) | [C933 v45 packing](../../claims/Yin_C_G0933_v45.md#counting) | Half-unit cells and the integral norm argument only. |
| [Finding](#finding) | [C933 v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Adopted finite identities independent of the height inequality. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent v45 coverage of the cut identity and packing. |
| [Finding](#finding) | [C281 support](../../claims/Yin_C_G0281_v1.md#statement) | All nonzero algebraic integers and all positive lengths. |
| [Finding](#finding) | [C281 proof](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Centered real and complex cell counts with the factor four. |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Adopted grid estimate. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the support bound. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Attainment and all-power conclusion in (9) for unrestricted competitors. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adoption of the record reduction. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent review and binding to v35 records. |
| [Finding](#finding) | [R1890 descent](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Only strict decreases, Smyth and norm descent. |
| [Finding](#finding) | [C231 part D](../../claims/Yin_C_G0231_v1.md#statement) | Norm at any degree drop, positive total measure and unit preservation. |
| [Finding](#finding) | [C231 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding multiplicities and possible equality of the two measures. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adopted relative norm identity. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm product and degree decrease. |
| [Finding](#finding) | [C162 v3 family](../../claims/Yin_C_G0162_v3.md#statement) | Height, Salem signature, degree preservation, measure limit and small-prime exclusions. |
| [Finding](#finding) | [C162 degrees](../../claims/Yin_C_G0162_v3.md#choice) | Both multiples of the prescribed least common multiple, identity (3) and reductions at two, three and seven. |
| [Finding](#finding) | [C162 irreducibility](../../claims/Yin_C_G0162_v3.md#salem) | Exterior root, torsion exclusion and all positive powers for either degree. |
| [Finding](#finding) | [C162 degree choice](../../claims/Yin_C_G0162_v3.md#adaptive-return) | Distinction between the two available degrees and the separate choice for the half-turn estimate. |
| [Finding](#finding) | [C162 selection](../../claims/Yin_C_G0162_v3.md#decision-adaptive-returns-reviewed) | Proof and review selected for the first family. |
| [Finding](#finding) | [R387 v4](Yin_R_G0387_v4.md#salem-local-review) | Independent binding to both degrees, coefficient calculation, root count and residue exclusions. |
| [Finding](#finding) | [C345 v286 family](../../claims/Yin_C_G0345_v286.md#statement) | Formula (1), every positive integer \(h\), height, degree and measure limit. |
| [Finding](#finding) | [C345 v286 factor](../../claims/Yin_C_G0345_v286.md#salem) | Exact cyclotomic removal and geometric expansion. |
| [Finding](#finding) | [C345 v286 selection](../../claims/Yin_C_G0345_v286.md#decision-salem-local-zero-valuations-reviewed) | Adopted Salem family and its proof. |
| [Finding](#finding) | [R286](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) | Independent family verification and bindings to both even-delay inputs. |
| [Finding](#finding) | [C345 v131 root count](../../claims/Yin_C_G0345_v131.md#minus) | Negative completion, location, simplicity, monotonicity and limit. |
| [Finding](#finding) | [C345 v131 eliminants](../../claims/Yin_C_G0345_v131.md#torsion) | All primitive order classes, signs, factorizations and residues. |
| [Finding](#finding) | [C345 v131 selection](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Adopted completion and torsion calculations only. |
| [Finding](#finding) | [R131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent verification of the negative completion and torsion table. |
| [Finding](#finding) | [C901 v377 pair](../../claims/Yin_C_G0901_v377.md#statement) | Both coefficient lists and the external condition on strict records. |
| [Finding](#finding) | [C901 v377 records](../../claims/Yin_C_G0901_v377.md#records) | Catalogue use, degree reduction, signatures and rational intervals only. |
| [Finding](#finding) | [C901 v377 selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Adoption of the finite record identification. |
| [Finding](#finding) | [R1494](Yin_R_G0562_v1494.md#finding) | Independent catalogue row checks and signatures under the reported exhaustion. |
| [Finding](#finding) | [C901 v163 reduction](../../claims/Yin_C_G0901_v163.md#rows) | Strict degree improvements, unit factors and reciprocity. |
| [Finding](#finding) | [C901 v163 selection](../../claims/Yin_C_G0901_v163.md#decision-two-point-test-on-adjacent-record-degrees) | Adopted record reduction only. |
| [Finding](#finding) | [R1223](Yin_R_G0562_v1223.md#finding) | Independent coverage of the elementary record reduction. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | Coefficient inputs, rational cutoff and interval checks. |
| [Finding](#finding) | [Record verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Read the record comparisons and trace tests, checked independently without executing the quotient and lift code. |
| [Finding](#finding) | [Comparison helper](../../computations/programs/Yin_J_G0188/radial_cores.py) | Integer bounds and squaring of the cutoff in compare_measure. |
| [Finding](#finding) | [Mos26 coverage](../literature/Mos26/readme.md#complete-small-cores) | 31 May 2026 full list, sign convention and stated completeness below 1.3. |
| [Finding](#finding) | [Mos26 data](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header and coefficient rows 152 and 154–160 through degree ten. |
| [Finding](#finding) | [MRW08](../literature/MRW08/Yin_U001.md#mrw08-u001) | Author manuscript pp. 2–3 and §3 at recorded scope, primitivity and exhaustion only as needed through degree ten. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | Survey edition and Kronecker characterization on irreducible monic unit factors. |
| [Finding](#finding) | [Total logarithm](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities, all embeddings and distinction from absolute height. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Extent of the recorded proof check and endpoint qualification. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict subplastic bound for a monic irreducible minimum. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict domination and multiplicities for the perturbed completions. |
| [Finding](#finding) | [C272 comparison](../../claims/Yin_C_G0272_v1.md#short-binary-faithful-primitive-quotient) | Strict norm separation for a different alphabet and quotient. |
| [Finding](#finding) | [R533 binary](Yin_R_G0533_v1.md#current-primitive-binary-finding) | Self-review of the original binary comparison only. |
| [Finding](#finding) | [C275 comparison](../../claims/Yin_C_G0275_v1.md#primitive-fourier-setting) | One-word binary Fourier product on the primitive quotient. |
| [Finding](#finding) | [R533 Fourier](Yin_R_G0533_v1.md#current-primitive-fourier-finding) | Self-review of the primitive Fourier input for comparison. |
| [Finding](#finding) | [C530 comparison](../../claims/Yin_C_G0530_v1.md#parity-carry-fixed-scope) | Parity of a two-sided polynomial filter, distinct from addition with a common low word. |
| [Finding](#finding) | [R793](Yin_R_G0793_v1.md#parity-carry-current-independent) | Independent coverage of the filter law only. |
| [Finding](#finding) | [C345 v679 domain](../../claims/Yin_C_G0345_v679.md#statement) | Hyperbolic units and equal-length blocks in the original result. |
| [Finding](#finding) | [C345 v679 blocks](../../claims/Yin_C_G0345_v679.md#blocks) | Permutation and equal-exponent Hölder comparison, rechecked for arbitrary principal quotients. |
| [Finding](#finding) | [R816](Yin_R_G0562_v816.md#finding) | Independent review on the older hyperbolic-unit domain. |
| [Finding](#finding) | [DF09 editions](../literature/DF09/readme.md#edition) | Identification and scope of ordinary addition. |
| [Finding](#finding) | [DF09 publication](../../literature/pdf/DF09.pdf#page=1) | Page 788, §1, (H1) and the two-addend matrix specialized to base two. |
| [Finding](#finding) | [DF09 preprint](../../literature/pdf/DF09--arxiv-v1.pdf#page=1) | arXiv 0806.3583v1, (H1)–(H2) for independent uniform digits. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identification of the cited source editions and the DF09 entry. |
| [Finding](#finding) | [Ope26u revision](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision, direct Jacobian input and final theorem. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Source identification and distinction between the two statements. |
| [Finding](#finding) | [Relative Jacobians](../literature/Ope26u/Yin_U001.md#jacobian) | All assumptions and quantifiers of (J), including the list fixed before eventual place selection. |
| [Finding](#finding) | [Jacobian normalization](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Identity extension, rate, absolute heights, differential basis, place weights and one finite charge. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Statement and applicability depth, no separate comparison asserted. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Discriminant and vanishing of the relative charge only. |
| [Finding](#finding) | [Height conventions](../literature/Ope26u/Yin_U001.md#normalization) | Embedding multiplicities, finite normalization and one degree division. |
| [Finding](#finding) | [Comparison limits](../literature/Ope26u/Yin_U001.md#evidence) | Scope of the external evidence for the final solution. |
| [Finding](#finding) | [Jacobian declaration](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, declared proposition and direct proof entry. |
| [Finding](#finding) | [Relative statement](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, field cost, relative degree, fixed functions, determinants and selector quantifiers. |
| [Finding](#finding) | [Evaluation and penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, eventual operations, prime step and all-unit test. |
| [Finding](#finding) | [Differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, the logarithmic differential at nonzero functions. |
| [Finding](#finding) | [Height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 31–47, normalized height of the pair with one. |
| [Finding](#finding) | [Places](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, absolute values, degrees and weights. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge for the identity extension. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, logarithm of the absolute discriminant divided by the degree. |
| [Finding](#finding) | [Final solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, use of the Jacobian declaration in the final proof entry. |
| [Finding](#finding) | [Local degrees](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 degree sum for the height comparison under extension. |
| [Finding](#finding) | [Mathlib conventions](../literature/The26c/readme.md#edition) | Edition for the height conventions reused through Ope26u. |
| [Finding](#finding) | [Sut26](../literature/Sut26/readme.md#edition) | Reported verification edition and evidence locators. |
| [Finding](#finding) | [Comparison target](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Named final theorem and permitted axioms. |
| [Finding](#finding) | [Judge evidence](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16, reported kernel checks of the solution. |
| [Finding](#finding) | [Comparator evidence](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, challenge warning, separate exports, acceptance and exit status. |
