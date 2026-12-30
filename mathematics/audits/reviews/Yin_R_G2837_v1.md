---
author: Yin
---

# Independent review of the translated arithmetic mean in C979 v12

## Finding

At 2026-12-30T08:43 UTC I found no mathematical gap in the full [C979 v12 argument](../../claims/Yin_C_G0979_v12.md#statement) under its stated hypotheses.
The translated family satisfies (1), the comparisons (3) through (8) hold with the stated uniformity, and (12) is sufficient for divergence in its stated range.
This finding covers the entire working file with SHA-256 `46A5E06D8468005F9D94D1B52DCA0433397A307664E7CBF3699F76DF8C139939`, including the examples and limitations.
It concerns an intermediate Claim and makes no adoption or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no part in developing or repairing the proof.
I received the fixed candidate, review instructions, objective and startup facts.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories, prior findings and author defenses withheld.
I then checked the relevant decisions, the two cited reviews and the local source evidence at the interfaces below.

### Logarithmic derivative and cancellation

For a quotient of polynomials of degrees at most \(n\), each occurrence of a root contributes its signed \(z/(z-\rho)\).
For \(|\rho|\ge1\) the remaining term after extracting \(1/2\) is \(-P(z/\rho)/2\), and for \(|\rho|<1\) it is \(\overline{P(\bar\rho z)}/2\) on the circle.
For \(\rho=0\) the two halves add to one.
Keeping both lists with multiplicities allows common roots and unequal degrees.
The constant group and four sums by sign and radial range have nonnegative real parts in the disk and total value at zero at most \(2\) after normalization by \(n\).
Cauchy–Schwarz bounds the squared modulus by five times the sum of squares.
The product gives the required majorant since each squared factor dominates \(1+5|Z_j|^2\).
Jensen on the reduced numerator and denominator of each \(1+\sqrt5 Z_j\) is valid at the nonzero center values and handles boundary zeros and poles.
Concavity gives \(K=5\log(1+2/\sqrt5)\).

Both low factors and the phase disappear from \(f=Y(\partial R/\partial Y)/R\).
Each offset contributes \(-2u_d YX^d/(1-Y^2X^{2d})\), so a single denominator factor per distinct offset suffices.
The constant coefficient of \(Df/Y\) in \(Y\) is \(-2S\), which is nonzero since \(S(1)=\lambda>0\).
Thus \(R\) is nonconstant in \(Y\), every \(C_\xi\) is nonzero, and fiber Jensen gives \(m_2(f)\ge\log2+m(S)\) since \(m_2(D)=0\).
The integer coefficients and the maximum modulus bound on the torus give \(0\le m(S)\le\log\lambda\) after a monomial shift.

Applying the same logarithmic derivative to \(V/C_\xi\) and \(C_\xi/U\) gives \(f/(1+R)\) and \(Rf/(1+R)\).
Taking the logarithm of their maximum modulus gives the signed identity for \(h_2-m_2(C_\xi)\), including the addition of \(\log2\) and subtraction of \(m_2(f)\).
The maximum of the two log moduli is integrable.
Outside a finite set of \(X\) each row is nonzero in \(Y\) and has degree at most \(\lambda\), even if coefficients vanish for the chosen phase.
Applying (9) twice costs \(2K\) above \(\log\lambda\).
The \(\log2\) in (10) cancels the normalization of the mean.
Pointwise the ratio of the maximum to the modulus of the unhalved sum is at least \(1/2\), so adding \(\log2\) to its logarithm dominates its positive part.
This proves both sides of the loss estimate with the stated sign.

### Fourier coefficients and the progression

Integration in \(Y\) leaves the means \(m(F),m(G)\), giving \(2(h_2-\beta)=\|\log|V/U|\|_1\).
The constant Fourier coefficient of the logarithm is \(\log|G/F|\).
The Fourier coefficients at positive frequencies of \(\log|1-e(t)|\) are \(-1/(2q)\) by the radial series with square summable coefficients.
Subtracting the half translate leaves \(-1/q\) at odd \(q\) and zero at even \(q\).
Translation by \(dx\) contributes \(e(qdx)\), with every copy included in \(S\).
The fiber norm bounds all these absolute coefficients simultaneously, allowing the countable supremum before integration and the separate bound by \(J\).

For either sign of \(v\ne0\), \(t=vx\) has Haar distribution and the initial shift of the progression has unit modulus.
The perturbation costs at most \(\Delta/q\) pointwise even when it depends on the chosen preimage of \(t\).
The one-sided arcs of length \(Q/b\) at the reduced fractions are disjoint on the circle since \(Q^3<b\), including the arc at zero.
On an arc of denominator \(q\) the geometric sum divided by \(q\) has modulus at least \(|\sin(\pi bq\delta)|/(\pi q^2\delta)\).
Substituting \(u=bq\delta\) gives the lower bound \(1/(\pi q^2)\) times the integral of \(|\sin(\pi u)|/u\) up to \(qQ\).
Each whole unit interval ending at \(j\) contributes at least \(2/(\pi j)\).
The divisor identity restricted to odd integers bounds the odd harmonic sum above by \(2\sum_{q\le Q,\ q\ {\rm odd}}\varphi(q)/q^2\), and the sum of odd reciprocals is at least \((\log Q)/2\).
This gives exactly \((\log Q)^2/(2\pi^2)\) as a lower bound before subtracting at most \(\Delta Q^2/b\).

For the upper comparison the geometric majorant integrates to \(1+\log b\) at every frequency by dilation.
Through \(b^2\) the paired frequencies cost at most \(2(1+\log b)(1+2\log b)\).
Parseval bounds each remaining tail in \(L^2\) by \(\sqrt2/b\), so the triangle inequality costs at most \(\sqrt2\) for the combined tail.
An extra copy costs at most two, also at an occupied exponent.
Taking \(Q=\lfloor b^{1/4}\rfloor\) for large \(b\) proves the matching order for \(\mathcal B(S)\).
The maximum of \(J\) and this bound controls their sum up to a factor of two, and \(\log(b+1)+2K=o((\log b)^2)\).
This proves (7) uniformly after subtracting \(\beta\), with no size restriction on either low factor.

### Varying support, phase and shifts

Taking extreme \(X\)-powers over the domain \(\mathbb C[Y]\) gives the common changes of the two minima and maxima, hence \(W=W_0+\sum_d u_d|d|\).
There are at most \((W+1)(\lambda+1)\) exponent pairs.
For \(H>W\) a collision requires \(H\mid i-i'\), hence \(i=i'\) and then equal \(Y\)-exponents.
I checked the specialization on the surviving support of each \(C_\xi\) after combining coefficients.
An entire end coefficient may vanish, as in the two phases giving \(1\) and \(Y\) for \(F=G=S=1\).
Width zero gives equality by powering, including a single term.
Two surviving terms give equality by the nonconstant quotient character.

For positive actual width \(w\) and \(k=s_\xi\ge3\), C345 v161 applies after exchanging variables with exponents \(H,1\) and substitution phase zero.
The coefficients already include \(\xi\).
Reflecting each exterior fiber root extracts exactly its Jensen factor, and averaging over the \(H\) preimages multiplies the remaining factors for each root into a single binomial of modulus at most two.
This gives the upper error \(w\log2/H\), counting repeated roots separately.

I checked the reverse estimate with \(B_0\) the sum of the surviving coefficient moduli.
Noncollision and Parseval give supremum at least \(B_0/\sqrt{k}\).
If the modulus \(D_i\) of a folded factor is below \(1/(4w)\), the distance to the actual root is at most \(2D_i\), also for an exterior root since its reflected modulus is at least \(1-D_i\).
The segment derivative is at most \(e^{1/2}w B_0\).
The measurable-set bound on one period therefore gives \(\Pr(D_i<t)\ll (C_0 w\sqrt{k}\,t)^{1/(k-1)}\) with absolute constants, extended to larger \(t\) by the bound one.
All frequencies are distinct and purely imaginary in the exponential representation.
For \(\alpha=1/(k-1)\le1/2\), the layer integral for \(\log(1+\epsilon/D_i)\) costs at most an absolute multiple of \((C_0w\sqrt{k}\,\epsilon)^\alpha(1/\alpha+1/(1-\alpha))\).
Choosing \(\epsilon=H^{-(k-1)}/(C_0w\sqrt{k})\) gives \(O(k/H)\) per root.
The regularized product costs at most \(w\log(1/\epsilon)/H=O(wk\log(2H)/H)\) since \(w<H\).
These estimates justify one absolute \(\kappa\) even as coefficients tend to zero or the support changes.

Replacing \(w,k\) by \(W,s\) yields the common interval in (4).
The phase infima are finite by (3) and the uniform comparison.
Jensen in the phase gives the height minus \(\log2\) for each mean, including equal moduli, and the joint Laurent logarithms are integrable for Fubini.
Averaging preserves the same interval.
The largest loss after specialization uses the upper error for height and the lower error for measure, giving \(E_++E_-\) in (5).

The example \(F=1,\ G=X^H,\ S=1\) has negative lifted mean by integrating in \(X\), and specialized measure \(\log((1+\sqrt2)/2)>0\) by the two roots.
For \(F=1-X^H,\ G=1+X^H,\ S=1\) both specialized rows equal \(1-X^{2H}\), giving the zero sum at phase \(-1\) and infimum \(-\infty\) over the remaining phases.
Removing independent monomials preserves the heights, \(\beta\) and \(J\).
For (8) the reduced width is at most \(2A_0 b^p\), so the height error tends to zero.
When \(|D|\le H^{1/3}\), restoring the relative shift enlarges this width by at most \(H^{1/3}\), giving error \(O((b+2)H^{-1/3}\log(2H))\).

For larger \(|D|\), \(G_0/F_0=T/|F_0|^2\) with \(T=G_0F_0^*\).
Each imaginary binomial ratio contributes \(-1\) on division by its conjugate, so the doubled phase includes \((-1)^\lambda\xi^2X^{2D}T/T^*\).
Both signs of \(D\) are covered by the Laurent exponent in \(Z\).
Its width is at most \(2w\), its term count at most \(2(2w+1)\), and its lifted measure equals \(m(T)\).
At \(2|D|\) the reverse error is \(O(w(2w+1)\log(4|D|)/|D|)=o(1)\) uniformly by the exponential separation.
The specialized \(Z\) is nonzero and \(2|\sin\theta|=|Z(X,X^{2|D|})|/|T^*|\) almost everywhere.
Projection perpendicular to each summand gives a nonzero polynomial sum and loss at most \(2\log2+o(1)\).
This proves (8), including divergence under \(\beta\ge0\).

### The translated family and the placement test

The odd part of the formal logarithm through \(N\) contains only the original negative progression.
The square of the odd sum is even, and both \(3(4r+1)\) and \(12r+4r+1\) exceed \(N\).
No occupied exponent has a proper odd multiple through \(N\), so the Euler recursion gives the stated signs, including \(c_N=-1\).
A common root of \(P_r(X),P_r(-X)\) would have \(z^{12r}=-1\) and \(z^{4r}=1\).
For torsion of order divisible by four, conjugacy would make the negative a root as well.
After excluding \(\pm1\), the remaining orders reduce by conjugacy to \(\pm e(1/n)\) for odd \(n>1\).
The telescoped identity (12) of v10 bounds the centered residue \(t\) of \(4r\) by \(4|t|\le8\pi\).
The finitely many resulting Laurent polynomials have nonzero lowest coefficients, including \(t=0\) and \(t<0\).
Choosing \(r\) divisible by all their torsion orders forces \(t=0\) and \(e(2/n)=1\), impossible.
This verifies the unbounded choice of \(r\).

A sign change between zero and one gives an interior positive root, whose reciprocal forces positive measure.
Multiplication by \(1-X^2\) preserves it and leaves six terms of modulus one, so DS17 gives \(\eta_6>0\) and the coefficient sum gives \(\log6\) as upper bound.
Even \(L\) and the odd bases give \(v_2(M_j)=3\), and the divisibility of \(L\) gives \(2j\mid M_j\) for odd \(j\), with \(2j\mid8\) at \(2,4\).
For either sign the divisor in \(D_j\) divides \(1-X^{M_j}\), the leading signs multiply to one, and inversion contributes two minus signs.
Cancellation of \(1+X^j\) in \(\mathbb F_2[X]\) verifies the parity needed for the mean.
The orders of the two cofactor root sets have respective 2-adic valuations four and at most three.
Disjoint nontorsion input roots then give coprimality, which passes to each pair with the mean.
The endpoint coefficients, reciprocity and common degree survive averaging.

Clearing by \(T\) uses \(1-X^N\) in \(F\) and \(1+X^N\) in \(G\).
It yields \(TA,TB,TC\), preserves measures and height since \(m(T)=0\), and cancels in the loss.
The bases other than \(N\) form the progression from \(4r-1\) to \(8r+1\) in steps of two.
Thus the lifted progression has length \(2r+2\), step \(16\) and one extra term.
I get \(\sum j=12r^2+12r+7\) and \(\sum a_j=12r^2+24r+1\), giving \(W=108r^2+216r+15\) and \(s=O(r^3)\).
The error \(O(r^5\log(2H)/H)\) tends uniformly to zero for \(H\ge8e^r\).
The \(2r\) low progression terms cost \(O(\log^2(2r))\) by the same truncation, and the three single ratios cost at most six.
The even multiplier gives a log modulus of nonnegative mean bounded above by \(\log6\) for each input, so the quotient costs at most \(4\log6\).
This gives the required upper bound on \(J\), completing the measure and loss estimates of (1).
The \(\lambda\) simple first-row grids each have at least \(H\) points and pairwise intersections of size at most \(8N\) by division of their equations.
Subtracting the pair intersections loses \(O(r^3)\), negligible against \(\lambda H\).
The degree upper bound and \(M_*=H+8N\) give the asserted order for \(\delta/M_*\).

For general placements the low ratio \((1-\epsilon_j X^j)/(1+\epsilon_j X^j)=b_j^{\epsilon_j}\) raised to \(l_j\) gives \(b_j^{c_j}\).
All coincident offsets add with positive multiplicity in \(S\).
The resulting width is \(\deg P+\sum_j l_j(j+|M_j-H|)\), and a change of \(H\) multiplies \(S\) by a monomial.
The lower bound in (5) gives (12) up to the fixed cost \(2K\).
The lower bound alone uses just the surviving support of the lifted mean when its width is less than \(H\).
An alternative common multiplier adds its own measure to the specialized height and mean, which must be subtracted on returning to the original pair.
With \(\Delta\le b^{1-\varepsilon}\) and \(Q=\lfloor b^{\varepsilon/4}\rfloor\) the perturbation costs at most \(b^{-\varepsilon/2}\).
Since \(\mu,m(S)\ge0\) and \(\lambda\le b+\Delta\), the stated smaller error suffices for divergence.

The two mandatory placements can coincide at \(M\), and an active odd index admits an arbitrarily large placement \(M'\) of the required form.
Their contributions alone give \(W\ge2(H-M)+(M'-H)\ge H\) when \(M'\ge2M\), for every \(H>0\).
This excludes the full-width test on those placements.
The weighted-sum condition with bounded error is sufficient by (12) and remains unproved for unrestricted offsets.
The positive input gap excludes the translated example from shrinking records.
Divergence for arbitrary placements on shrinking records remains open in this argument.

### Evidence and limits

I checked the applicable input decisions and the scopes of R562 v161 and R2828 v1 after deriving the estimates above.
The v10 text preceding its assessment history with one final LF matches the SHA-256 recorded by R2828.
The earlier reviews supply context for the specialization and family interfaces.
I accept the external statements at the editions and passages in the linked local source records.
For Jensen I used the centered corollary supported by the derivation in Hay59, including the treatment of boundary singularities.
The BS13 evidence establishes the stated inequality at the level of its hypotheses and text, and the DS17 record checks the isolation argument with its cited foundations retained.
The total measure includes the leading coefficient and uses Haar probability without division by degree.
The source checks here cover applicability and recorded evidence, with no fresh audit of the original external proofs or of unrelated results in the cited files.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C979 v12 context](../../claims/Yin_C_G0979_v12.md#origin) | I checked which features of the earlier dense example support the new comparison. |
| [Finding](#finding) | [Translated family](../../claims/Yin_C_G0979_v12.md#statement) | I checked all hypotheses, normalizations, polynomial assertions and the uniform bounds in (1). |
| [Finding](#finding) | [Independent variable](../../claims/Yin_C_G0979_v12.md#lift) | I checked (2) and (3) for arbitrary nonzero complex low factors, positive weights and every phase. |
| [Finding](#finding) | [Specialization errors](../../claims/Yin_C_G0979_v12.md#comparison) | I checked the widths, support counts, both errors, infima and loss in (4) and (5). |
| [Finding](#finding) | [Progression statements](../../claims/Yin_C_G0979_v12.md#progression) | I checked the parameter ranges, perturbations, uniformity and shift hypotheses in (6) through (8). |
| [Finding](#finding) | [Five groups](../../claims/Yin_C_G0979_v12.md#groups) | I checked the two root formulas, multiplicities, boundary poles and the value of the constant in (9). |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0979_v12.md#loss) | I checked (10), both quotient derivatives and the signed integral including the factor of two. |
| [Finding](#finding) | [Fourier coefficients](../../claims/Yin_C_G0979_v12.md#fourier) | I checked the constant coefficient, the sign and normalization in (11) and the countable supremum. |
| [Finding](#finding) | [Reduced fractions](../../claims/Yin_C_G0979_v12.md#arcs) | I checked circular separation, the sine integrals, odd denominators and the full perturbation cost. |
| [Finding](#finding) | [Upper estimates](../../claims/Yin_C_G0979_v12.md#upper) | I checked the geometric majorant, the tail norms and an insertion at an occupied exponent. |
| [Finding](#finding) | [Changing support](../../claims/Yin_C_G0979_v12.md#transfer) | I checked specialization after cancellations, zero width, simultaneous bounds and phase integration. |
| [Finding](#finding) | [Separate shifts](../../claims/Yin_C_G0979_v12.md#shifts) | I checked both boundary examples, the small shift error and the large shift projection for both signs. |
| [Finding](#finding) | [Polynomial construction](../../claims/Yin_C_G0979_v12.md#family) | I checked the signs, roots, parity, clearing factor, exact width, low ratio and radical count. |
| [Finding](#finding) | [Other placements](../../claims/Yin_C_G0979_v12.md#test) | I checked weighted offsets, the actual mean support option, denominator correction and criterion (12). |
| [Finding](#finding) | [Shrinking records](../../claims/Yin_C_G0979_v12.md#limits) | I checked the sufficient conditional estimate, the obstruction for every translation and the unresolved scope. |
| [Finding](#finding) | [C979 v10 inputs](../../claims/Yin_C_G0979_v10.md#statement) | I matched (1), (2) and (4) to the allowed placements, powers, mean and loss. |
| [Finding](#finding) | [C979 v10 quotients](../../claims/Yin_C_G0979_v10.md#loss) | I checked the two derivative identities used with the phase and the independent variable. |
| [Finding](#finding) | [C979 v10 family](../../claims/Yin_C_G0979_v10.md#family) | I checked (11) and (12) for the original input, the telescoping multiplier and the earlier radical comparison. |
| [Finding](#finding) | [C979 v10 root orders](../../claims/Yin_C_G0979_v10.md#torsion) | I checked disjointness and the finite set of orders used to select arbitrarily large indices. |
| [Finding](#finding) | [C979 v10 signs](../../claims/Yin_C_G0979_v10.md#indices) | I checked the odd logarithm, the Euler recursion and the signs before translation. |
| [Finding](#finding) | [C979 v10 costs](../../claims/Yin_C_G0979_v10.md#costs) | I checked (13), the even multiplier estimate and the scope of the earlier grid count. |
| [Finding](#finding) | [C979 v10 records](../../claims/Yin_C_G0979_v10.md#growth) | I checked the shrinking hypothesis and the role of growing multiplicity as context for the final question. |
| [Finding](#finding) | [C979 v10 scope](../../claims/Yin_C_G0979_v10.md#limits) | I compared the unbounded placement question with the sufficient test in v12. |
| [Finding](#finding) | [C979 v10 selection](../../claims/Yin_C_G0979_v10.md#decision-height-under-placement) | I verified the selection of the family, root, sign and cost arguments used here. |
| [Finding](#finding) | [C979 v7 cofactors](../../claims/Yin_C_G0979_v7.md#construction) | I checked both signs, repeated factors, reduction modulo two and separation of the two order ranges. |
| [Finding](#finding) | [C917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | I checked the integral recursion for the formal Euler exponents used in v10. |
| [Finding](#finding) | [C147 v199 convention](../../claims/Yin_C_G0147_v199.md#height) | I checked the integral definition and the pointwise maximum identity extended here to complex rows. |
| [Finding](#finding) | [C917 v94 grouping](../../claims/Yin_C_G0917_v94.md#green) | I compared the five groups and the concavity constant in the proof of (7). |
| [Finding](#finding) | [C992 v2 comparison](../../claims/Yin_C_G0992_v2.md#loss) | I checked the complex root calculation and the extension in v12 to zero roots. |
| [Finding](#finding) | [C147 v130 series](../../claims/Yin_C_G0147_v130.md#coordinates) | I checked the radial limit and positive coefficient convention for the single binomial. |
| [Finding](#finding) | [C917 v81 divisor sum](../../claims/Yin_C_G0917_v81.md#totient) | I checked the divisor count including denominator one and its restriction to odd integers. |
| [Finding](#finding) | [C345 v926 comparison](../../claims/Yin_C_G0345_v926.md#endpoint) | I compared (5) with the odd totient sum derived directly in v12. |
| [Finding](#finding) | [C345 v161 comparison](../../claims/Yin_C_G0345_v161.md#statement) | I checked (1) with coprime exponents and the actual width for both substitutions. |
| [Finding](#finding) | [C345 v161 fiber product](../../claims/Yin_C_G0345_v161.md#norm) | I checked noncollision, exceptional fibers, the binomial case and the upper error. |
| [Finding](#finding) | [C345 v161 reverse bound](../../claims/Yin_C_G0345_v161.md#layers) | I checked the derivative, normalization, measurable sets and scale with varying term counts. |
| [Finding](#finding) | [C345 v161 selection](../../claims/Yin_C_G0345_v161.md#decision-residue-progression-measure-reviewed) | I verified the selected comparison and its two supporting sections. |
| [Finding](#finding) | [C345 v159 fiber identity](../../claims/Yin_C_G0345_v159.md#series) | I checked reflection of exterior roots and integrability of the fiber mean used in v161. |
| [Finding](#finding) | [C345 v214 projections](../../claims/Yin_C_G0345_v214.md#phase) | I checked the geometric inequality applied here with the actual relative argument. |
| [Finding](#finding) | [R562 v161](Yin_R_G0562_v161.md#residue-progression-measure) | I checked the earlier coverage of averaging, regularization and uniformity for C345 v161. |
| [Finding](#finding) | [R2828 v1](Yin_R_G2828_v1.md#finding) | I checked the prior coverage and digest of the C979 v10 family and its limits. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the record of Section 1 of arXiv 0905.0604v1 for total measure, Laurent integrability and the root formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) of Part I in the TIFR electronic edition for boundary zeros and the quotient use. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | I checked the recorded statement of Theorem 2.1 on printed page 556 for measurable sets, imaginary frequencies and an absolute base constant. |
| [Finding](#finding) | [DS17](../literature/DS17/Yin_U001.md#ds17-u001) | I checked the recorded statement of Theorem 2 on page 2 of arXiv 1606.04376v2 for the nonzero six-term integer product of positive measure. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the recorded statement of Theorem 5.10 on pages 83–84 of the Kea Books edition for conjugacy at each primitive order in v10. |
