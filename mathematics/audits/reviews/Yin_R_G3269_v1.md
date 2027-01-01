---
author: Yin
---

# Independent review of the completion of two prescribed blocks

## Finding

I find the feasibility criterion, uniqueness assertion, support bound and estimates (3) and (4) of [C1025 v3](../../claims/Yin_C_G1025_v3.md#statement) valid under the stated hypotheses.
The four-coefficient example presupposes two distinct positions in each end block.
Its numerical inequalities alone allow a block of length one.
This qualification leaves the general theorem and the stated asymptotic comparison for admissible prescriptions intact.

Sheng Yin is the human record author.
At 2027-01-01T10:16 UTC I completed this review as a separate Codex agent in an isolated context with no part in developing the proof.
I checked the entire working file `Yin_C_G1025_v3.md` with SHA-256 `1FC4EC276946DC9F19C39389F81D29367797F18D39B849B99AAC45F108376F90`.
The digest identifies the candidate bytes alone.
I formed my initial findings from the candidate and the mathematical calculation in C904 v271 before consulting the selected input decision, prior review evidence and cited source records.
I received no development discussion or author defense.
This finding covers the intermediate proof and its applications in this file and makes no Task decision.

### Sizes, divisibility and norms

The end intervals are disjoint since \(a\le W-b+1\), and the intervening interval \([a,W-b]\) has size \(m\), possibly zero.
In quotient coordinates \(0,\ldots,n-1\), the equations fix \(q_i=U_i\) and \(q_{n-1-j}=V_j\) on their respective ranges.
Indeed, writing \(F=PQ\) gives \(X^WF(1/X)=P^*(X)X^{n-1}Q(1/X)\) even when the actual degree drops.
The two constant terms used for division are \(P(0)=\pm1\) and \(P^*(0)=1\).
Thus the truncated recursions determine integral entries in either coefficient domain, and multiplication back recovers exactly the desired blocks.

Entries of \(U\) or \(V\) with list index at least \(n\) must vanish.
Within the quotient the two blocks have sizes \(\min(a,n)\) and \(\min(b,n)\), with overlap of size \(\max(0,\min(a,n)+\min(b,n)-n)\).
Agreement there and the outside zeros exhaust the consistency conditions.
The number of free coordinates is \(\max(0,n-a-b)=\max(0,m-d)\).
This also covers \(W=d\), when only a constant quotient is allowed.
At \(m=d\) the blocks partition the quotient, so every prescription has a unique completion.
For \(m<d\) uniqueness requires feasibility, and for \(m>d\) every free coordinate can be chosen independently over the reals or integers.

The real constraints are closed linear and affine conditions in finite dimension, and the integer lattice is closed.
Intersecting with the norm sublevel set of any feasible point gives compactness and attainment.
A prescribed nonzero integer forces both norms to be at least one and the invertible recursions force \(T\ge1\).
Rounding just the free coordinates changes any one product coefficient by at most \(\sum_{k=0}^d |p_k|/2\), where \(p_k=[X^k]P\).
Applying this to a real minimizer proves (3).
The quotient obtained by zero filling counts each overlap entry only once, giving \(\|Q_0\|_1\le T\) and (5) by the triangle inequality for convolution.
In the middle, products from the left can reach only through \(a+d-1\), and products from the right begin at or after \(n-b=W-b+1-d\).
Their union has at most \(\min(m,2d)\) positions even if the two ranges meet.

### Uniform bound on the circle

Set \(M=4dJ\).
Excluding intervals of radius \(1/M\) about the \(d\) finite log moduli removes length at most \(1/(2J)\) from an interval of length \(1/J\).
For a remaining \(t\), the circle avoids all roots and \(|w_i|=\exp(-|\ell_i-t|)\le e^{-1/M}\).
Also \(\sum_i\log A_i'=\sum_i(\ell_i-t)_+\le\mu+d/J\le2\).
Here monicity makes the leading contribution to the total logarithmic measure zero.

The reflection inequality in C904 v271 applies pointwise to \(y_i=z_i/R\) without arithmetic hypotheses on \(R\).
For two interior points the identity \(|1-y_i\overline{y_j}|^2-|y_i-y_j|^2=(1-|y_i|^2)(1-|y_j|^2)\ge0\) gives the inequality.
For two exterior points reflection gives \(|w_i-w_j|=|y_i-y_j|/(A_i'A_j')\), so the disk calculation applies again.
For an interior \(y_i\) and exterior \(y_j\) both sides equal \(|1-y_i/y_j|\).
Interchanging the indices preserves the moduli.

The squared Vandermonde is symmetric over \(\mathbb Z\), and the elementary symmetric functions are signed integer coefficients of the monic polynomial.
Squarefreeness therefore gives \(\prod_{i\ne j}|z_i-z_j|=|\operatorname{disc}P|\ge1\).
Taking negative logarithms of the reflection inequality and summing over ordered distinct pairs gives the upper bound
\[
 -\log|\operatorname{disc}P|+d(d-1)t+2(d-1)\sum_i\log A_i'\le4d.
\]
The term \(d(d-1)t\) is nonpositive since \(R\le1\).
On the diagonal \(1-|w_i|^2\ge1-e^{-2/M}\ge1/M\), so each term costs at most \(\log M\).
Absolute convergence follows from \(|w_i\overline{w_j}|\le e^{-2/M}\).
Summing the real logarithm series over all pairs gives \(\sum_{k\ge1}|\sum_i w_i^k|^2/k\), proving (7) even when reflected points coincide.

For an exterior point, \(|e^{i\theta}-y_i|=|y_i||1-e^{-i\theta}/\bar y_i|\) by conjugation.
This gives the same phase convention as for an interior point after extracting \(A_i'\).
The constant \(dt+\sum_i\log A_i'\) has absolute value at most three.
With \(K=M^2\), Cauchy–Schwarz bounds the series through \(K\) by \(\sqrt{d(4+\log M)(1+2\log M)}\).
The remaining absolute sum is at most \((d/K)\int_K^\infty e^{-x/M}\,dx=(d/M)e^{-M}<1\).
These estimates are uniform in the angle and give both signs in (6) with an absolute constant.
The identity \(\prod_i|z_i|=1\) gives \(\sum_i\ell_i=0\), so inversion preserves the sum of positive log moduli.
The reciprocal polynomial retains distinct roots and becomes monic after a possible sign change, leaving its modulus unchanged.

### Recovery of both costs

Integrating each monomial against \(e^{-ij\theta}\,d\theta/(2\pi)\) over the full circle leaves just \(R^j[X^j]G\).
At \(J=d\) the inverse factor is at most \(e\) for \(0\le j\le d\).
Summing over \(d+1\) coefficients costs \(\log(d+1)\) after taking logs, giving (8) since \(\log(2d^2)\le2\log(2d)\).
By (3) the maximum norm ratio is at most \(1+\|P\|_1/2\le\|P\|_1\), using \(\|P\|_1\ge2\).
Equation (5) gives the upper sum bound, and the inclusions of the feasible sets give the intermediate inequalities.

At \(J=L\) the lower modulus bound controls \(Q=F/P\) by \(\exp(C_1\sqrt d\log(2dL))\|F\|_1\) on the chosen circle since \(R\le1\).
The inverse factor is again at most \(e\) through \(a-1\).
Reversing at nominal degree \(W\) preserves the coefficient sum norm and gives the corresponding bound through \(b-1\) on a separately chosen circle for \(P^*\).
Prescribed positions beyond either quotient list contribute zero.
Adding gives \(T\le(a+b)\exp(1+C_1\sqrt d\log(2dL))\|F\|_1\) for every real completion, including an attained minimum.
The term \(\log(a+b)\le\log(2L)\) is absorbed in (4).
The resulting additive logarithmic loss is uniform in the free length because the coefficient extraction uses only end indices.

### Applications and boundaries

The example with two nonzero entries per end requires \(\lceil\delta W\rceil\ge2\), equivalently \(\delta W>1\).
For \(P=X^2-1,\ W=3,\ \delta=1/4\) one has \(a=b=1\) and \(m=d=2\), so four such positions cannot be selected.
For fixed \(\delta>0\) the requirement holds eventually as \(W\ge d\to\infty\).
Once the positions exist and \(m\ge d\), zero filling preserves all four values with their signs and adds at most \(2d\) terms.
Under the hypotheses of (4), \(L\le W\) and the three nonnegative logarithms differ pairwise by \(O(\sqrt d\log(2dW))\).
Thus each of the three bounds implies the other two on the stated positive scale \(Y\).
The substitution \(Y=Wh\) requires the same scale comparison and the squarefree unit polynomial with total measure at most one.
The scale comparison uses no inference from small height to small total measure.

For \(P=X^2-1\) and the two length-\(a\) end blocks of \(X^{4a}-1\), both lists have ones exactly at the even indices and zeros elsewhere, so \(T=a\) for even \(a\).
The two prescribed absolute values already cost two and \(X^{4a}-1\) attains it by divisibility, ruling out an error depending on \(d\) alone.
With \(W=4,\ a=b=2\), vanishing at \(1\) and \(-1\) forces the even and odd coefficient sums separately to vanish.
This forces \(f_2=-2\) in the consistent case and excludes the change to \(f_3=1\).
The estimates leave the size of the forced lists uncontrolled by measure alone.
When \(\sqrt d\log(2dL)\) grows faster than \(Y\), the error bound alone cannot transfer \(\log M_{1,\mathbb R}=O(Y)\) to \(\log M_{1,\mathbb Z}=O(Y)\).
They do not resolve the unrestricted question about positive total logarithmic Mahler measures.

### Source evidence

I found adequate local evidence for the cited inputs at their actual uses.
Den09, §1, pp. 1–2 supplies the normalized Haar integral with natural logarithms.
The root sum is the local deduction using Hay59, Part I, §1.2, pp. 3–4, (1.2).
The polynomial is analytic across the closed disk and nonzero at zero.
Adding the interior corrections to \(\log|P(0)|\) cancels the negative root logarithms, retains the log absolute leading coefficient and counts multiplicities.
Boundary zeros have integrable logarithms and zero correction.
I used the centered formula with the boundary justification recorded in the Hay59 audit.

Smy08, §9 supplies the discriminant convention and Mil22, Theorem 5.36, p. 100 applies over \(\mathbb Z\) to its squared Vandermonde.
The Sha23 definition at the top of p. 97 agrees with the direct integration above.
The conflicting upper limits below (8.1) would already fail for constants.
I checked these interfaces against the cited local source evidence without reopening the original publications or auditing their proofs.
The selected C904 v271 decision and R2177 cover the reflection passage.
I verified that calculation directly and used no relative height or rank estimate from that work.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v3 statement](../../claims/Yin_C_G1025_v3.md#statement) | I checked the hypotheses, nominal degrees, prescriptions, feasibility, minima and both logarithmic comparisons. |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked both recursions, outside zeros, overlap, free dimension, rounding and the support and cost of zero filling. |
| [Finding](#finding) | [C1025 v3 circle](../../claims/Yin_C_G1025_v3.md#circle) | I checked the radius, reflection, discriminant, diagonal, series, tail and reciprocal argument in (6) and (7). |
| [Finding](#finding) | [C1025 v3 cost](../../claims/Yin_C_G1025_v3.md#cost) | I checked (8), extraction at both ends, positivity and the uniform constants in (4). |
| [Finding](#finding) | [C1025 v3 scale](../../claims/Yin_C_G1025_v3.md#scale) | I checked the required block sizes, four coefficients, scale implications, both examples and limits on the application. |
| [Finding](#finding) | [C904 v271 reflection](../../claims/Yin_C_G0904_v271.md#phases) | I checked the normalized distance inequality and logarithm expansion for the rescaled points. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I checked the selection of the phase argument and its review after forming initial findings. |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | I checked the recorded coverage of reflection and convergence in the selected phase argument. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability for the total measure. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction including the leading term and boundary roots. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center hypothesis, signs, multiplicities and boundary integrability in (1.2). |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the product normalization for the monic squarefree case. |
| [Finding](#finding) | [Mil22 symmetry](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 over the integers for the squared Vandermonde. |
| [Finding](#finding) | [Sha23 circle convention](../literature/Sha23/readme.md#fourier-scope) | I checked the full period and the sign of the extracting exponential. |
| [Finding](#finding) | [R1835 v1 on Sha23](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded distinction between the definition on page 97 and the conflicting integration limits. |
