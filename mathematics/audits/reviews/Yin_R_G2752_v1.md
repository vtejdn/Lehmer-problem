---
author: Yin
---

# Independent review of the quadratic cost of controlling all short lists of rows

<a id="finding"></a>
## The lower bound and its scope

At 2026-12-29T20:57 UTC I found the full statement and proof of [C988 v1](../../claims/Yin_C_G0988_v1.md#statement) valid at SHA-256 `5452DB10D06E716A40A77CE6863B0111DD578E631116E8F6C31A73DC70B541D3`.
I worked as an isolated Codex reviewer for Sheng Yin and took no part in developing the argument.
I reported my initial findings from the unassessed text before reading the cited mathematical inputs, their assessments and reviews, the source notes or the route and Task references.
I received no draft, development discussion or author defense.

The probability depends on \(Q\) alone and works simultaneously for every nonempty finite \(S\subset\mathbb Z\) in the stated range.
The lower bound concerns a uniform estimate for arbitrary masses and all short lists of rows.
The proof gives no realization of the example by analytic coefficients and no requirement that the expensive rows increase rank.

### The walk and its energy

The exponential series for the commuting translations gives the asserted independent Poisson differences, whose joint law is invariant under negation.
For each \(0\le t\le T\), Markov's inequality at both signs bounds the probability of falling outside the coordinate box by \(2Ne^{-2T}\).
Successive reduction modulo \(2H+1\) recovers each digit in \([-H,H]\), so at most one vector in the box contributes to any single atom.
The nonnegative Fourier integrand bounds every coordinate atom by the central one, which is at most \(K t^{-1/2}\) for an absolute \(K\) by Gaussian integration.
At \(T\), both \((K T^{-1/2})^N\) and the exceptional probability are \(o(T^{-N/3})\) since \(N=O(\log T)\).
Below time one the one-jump event bounds the contribution to the logarithmic integral by
\[
 \int_{1/1000}^\infty e^{-2e^{-2}r}\,\frac{dr}{r}
        +2Ne^{-2T}\log(1000N).
\]
Above time one a single coordinate suffices, giving an integrable bound against \(dt/t\) and uniform decay of the flow from each finite set.

For these flows boundedness of the generator, summability and \(0\le u,v\le1\) justify the differentiations and edge reversals.
Conservation of mass and uniform decay make the terminal quadratic, cubic and mixed sums vanish.
The identity for \(e'\) follows by differentiating \(-\langle u,\Delta u\rangle\), and the terminal contribution \(-te(t)/2\) in the weighted integral is nonpositive.
Reversing the edges in the two terms from \(u(x+b)+u(x)\) gives the factor two in the cubic identity, hence \(F_S=s/6\).
The gradient commutes with convolution, so Jensen's inequality at half time and symmetry give \(E_U\le2F_U\), including \(E_S\le s/3\).
For the mixed derivative the absolute integral of the cross term after division by two is bounded by
\[
 \int_0^\infty\sum_x |\Gamma(v,u^2)(x)|\,dt
 \le 2\sqrt{(|U|/2)(s/2)}.
\]
This proves (5) with the stated intersection term.

### The boundary and the time interval

If \(x\notin S\) and \(x+b\in S\), symmetry puts \(x\) in \(B\).
Convolving the resulting indicator inequality controls every neighbor when both \(u\) and the flow from \(B\) are small.
The complementary region with the latter flow at least \(a\) costs at most \(F_B/a\) since \(B\cap S=\varnothing\).
The clipped gradient product is nonnegative on every edge and equals the squared gradient where both endpoints are at most \(2a\).
The primitive has Lipschitz derivative, so the error in its summed linearization is bounded by half the squared \(\ell^2\) increment.
Integrating its derivative therefore costs at most \(s\Phi(1)\).

The initial energy rate is at most \(2Ns\), and the terminal energy is at most \(sT^{-N/12}/2\) for \(s\le T^{N/4}\).
When \(|B|\le\delta s\), the remaining exterior energy is at least \((1/6-1/32-1/64-1/500-o(1))s>s/10\), uniformly in \(S\) in this size range.
For finite \(G\) this forces \(2\sqrt{|G|s}\ge s/10\), and infinite \(G\) already satisfies the cardinality bound.
By (4) at most \(2^{-18}s\) points fail the derivative test.
Cauchy–Schwarz with weights \(t\) and \(1/t\) bounds the oscillation at every other point by \(a/2\) over a logarithmic distance \(\eta\).
Since \(\log(T/t_0)>2\eta\), at least one side of any chosen time has room for that distance, including at the endpoints.
The surviving fraction relative to \(s\) is at least \(1/400-2^{-18}>\delta\).
This gives (7) with strict surplus in the number of points.

### A single probability and the logarithmic test

The atoms cover the case \(|B|>\delta s\), and otherwise (7) contributes at least \(a\eta/(8\log T)=1/Q\) at each selected point.
The heat term has total at most \(1/2\) and largest atom \(O(1/Q)\) by (3).
Truncation loses less than \(1/(2Q)\) on every translate because it loses less than that in total.
After adding the atom at \(L\), the normalizing mass lies between \(2N/Q\) and \(3/4+1/Q\), so normalization preserves the threshold and the order of the largest atom.
Translation sends surviving exterior witnesses injectively into \(A\).
The discarded witnesses lie in \((S-L)\setminus S\), whose size equals that of \((S+L)\setminus S\) by translating the intersection.
The added atom puts the latter set in \(A\), proving \(2|A|>\delta s\) even if the two counts overlap.
The geometric sum gives \(2L+1=(2H+1)^N\), and \(N\ge Q/16\) for large \(Q\) allows \(c=a\eta/512\) in (1).

Fix \(C>0\) before choosing \(J\) and then taking \(D\) sufficiently large for \(Q=D/(2J)\).
Truncating the exterior list to \(2s\) still leaves more than \(\epsilon s\) entries, each worth at least \(\log(1+J)\).
This contradicts the hypothesis of (2) whenever \(\log s\le cD^2/(4J^2)\).
The box conclusion follows from \(2\lfloor R\rfloor+1\le(2nR)^2\) for \(n,R\ge1\), regardless of coincidences in the image.

### Comparison and sources

The accepted [shift estimate](../../claims/Yin_C_G0147_v310.md#shifts) chooses one nonempty finite set before the list of rows, for every nonnegative mass of total at most two.
For \(D\ge2\) its parameter \(1/D\) gives \(d=\lceil2D\rceil\) and \(n\log(2nR)=O(D^2)\).
Its (2) bounds the logarithmic sum by \(D\sum_{x\in I\setminus S}w(x-S)=O(s)\), with an absolute constant.
I checked the Gaussian overlap, scale selection, integrated excess and truncation behind this comparison against the scope of [R2554](Yin_R_G2554_v1.md#finding).
The parity calculation gives the translate inequality by Cauchy–Schwarz.
Embedding the rotated pair of kernel lattices in the larger product lattice bounds the original overlap by the square of the overlap at the enlarged width.
The weighted average includes the residual batch, close pairs cost at most \(4\tau v\), and the remaining overlap series converges after multiplication by \(4^a\) at stage distance \(a\).
Truncation retains positive integrated cardinality even for an empty generator list.
The mathematical text preceding the assessment of C147 v310 matches the digest recorded in R2554.

I found no missing substantive source for the local lower bound.
For the Gaussian comparison I used the recorded RS17 v3 inspection and the local parity proof without reopening the paper.
The presentation references confirm the distinction between arbitrary lists and the at most \(2|S|\) selected rows, with a separate box allowed for each section.
I did not recheck the full polynomial presentation, pole estimates or the Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0988_v1.md#origin) | Motivation from the two presentations and the logarithmic entropy bound. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0988_v1.md#statement) | All quantifiers in (1) and (2), support and atom sizes, box cost, upper comparison and limits. |
| [Finding](#finding) | [Walk](../../claims/Yin_C_G0988_v1.md#walk) | Generator, Poisson laws, injective range, tails, maximum and integral in (3). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0988_v1.md#energy) | Differentiation, symmetry, time integrals, Jensen and mixed estimates in (4)–(5). |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0988_v1.md#boundary) | Clipping, two time tails, exterior cardinality and persistence through (6)–(7). |
| [Finding](#finding) | [Mass](../../claims/Yin_C_G0988_v1.md#mass) | Both boundary cases, truncation, translation losses, added atom and normalization. |
| [Finding](#finding) | [Shift set](../../claims/Yin_C_G0147_v310.md#shifts) | Universal short-list estimate (2), mass range and box size at \(\tau=1/D\). |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0147_v310.md#affinity) | Gaussian fibers, inclusion and change of scale for the upper bound. |
| [Finding](#finding) | [Stages](../../claims/Yin_C_G0147_v310.md#stages) | Mass removal, residual batch and choice of one stage. |
| [Finding](#finding) | [Excess](../../claims/Yin_C_G0147_v310.md#bounds) | Early contributions, separation of later pairs and integrated excess. |
| [Finding](#finding) | [Radius](../../claims/Yin_C_G0147_v310.md#cutoff) | Gaussian tail, averaging and translation for the finite box. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v310.md#rounding) | Entropy cost on the selected rows only. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0147_v293.md#digits) | Form of the analytic squared coefficient weights. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0147_v293.md#rows) | Rank selection, row count and logarithmic second moment bound. |
| [Finding](#finding) | [Two sections](../../claims/Yin_C_G0986_v31.md#rows) | Use of the box estimate for each presentation separately. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0345_v924.md#correlation) | Cosets modulo twice the lattice and the arithmetic mean inequality. |
| [Finding](#finding) | [RS17](../literature/RS17/readme.md#edition) | Recorded v3 normalization, Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Existing independent coverage of C147 v310 through the upper comparison and entropy interface. |
| [Finding](#finding) | [Sections](../../strategies/Yin_S_G0064.md#sections) | Identification of the presentation question only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited individual continuation only. |
| [Finding](#finding) | [Problem](../../tasks/Yin_T_G0002_v1.md#contract) | Distinction between the intermediate estimate and the full question. |
