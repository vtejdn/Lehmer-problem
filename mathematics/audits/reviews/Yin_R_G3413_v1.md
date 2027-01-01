---
author: Yin
---

# Independent review of mixed tensor powers of simultaneous Frobenius representatives

## Finding

I found no mathematical gap in the full argument of [C928 v30](../../claims/Yin_C_G0928_v30.md#statement) under its stated hypotheses.
The formal comparison gives the translation of absolute error sets in (5) and (6).
The matrix test gives eventual equality of the normalized arrays of maximal minors in (7).
This finding concerns an intermediate Claim and makes no decision on the Lehmer problem.

I conducted this review for Sheng Yin at 2027-01-01T18:41 UTC as an isolated agent with no role in developing the proof.
I checked the entire working candidate with SHA-256 `7061724FCB99C3044B2140108A5DDEFB06FCE8A236B1154646EB6809BC971A05`.
I first read the mathematical text of the candidate and the relevant arguments in C1036 v4 and v6, C928 v29 and C345 v436 with assessment histories withheld.
I formed my findings before consulting the fixed input decisions and the cited local source evidence.
I used no proposer discussion, defense or earlier review verdict to establish the argument.
The hash identifies the entire working file and the mathematical scope ends with the discussion of the two tests.

### Coefficients and equality

A nonzero scalar and its inverse act at one site, so scaling preserves price.
Extraction and insertion give price zero for a nonzero simple tensor.
Folding the two blocks at every site sends a full direct sum to the ordinary sum because every mixed entry is zero.
Thus \(\phi\) is subadditive and the price of a sum of \(l\) terms is bounded by the maximum price plus \(w\log l\).
Extraction and expansion in the entry basis give the interval \([0,w\log N]\) for a nonzero array of \(N\) entries.

The grid of \(kD+1\) nonzero rational values in each variable interpolates each entry of the whole power.
In particular the nonzero polynomial has an admissible nonzero value.
Interpolation bounds each coefficient price by \(kC+w\log N_k\), and evaluation followed by the supremum gives the other half of (8).
Here \(N_k=(kD+1)^q\) has subexponential growth for the fixed data.
Maximizers have a convergent subsequence of normalized exponents, and diagonal selection with increasing powers gives closedness of \(E\).
Failure of a uniform discount on a closed set away from \(E\) would yield a point of \(E\) there by (8).

For the upper side of a cutoff, convolution, grouping and the price laws give \(U_{k+l}\le U_kU_l\) for the weighted sums in the proof.
The normalized logarithms have a finite lower bound from (8) and \(e_i\le kD\).
Splitting into blocks gives a limit, so the lower bound \(C-t\alpha\) for \(w\log U_k/k\) along a minimizing sequence holds in the limit over all powers.
The largest weighted term loses at most \(w\log N_k/k\).
Combining this with (8) gives \(e_i/k\le\alpha+o(1)/t\) and \(H(A_{k,e})/k\ge C-tD-o(1)\).
Choosing \(t\) before \(k\) defeats each proposed discount for every sufficiently large power when \(a>\alpha\).
The argument makes no assertion at \(a=\alpha\).

Every surviving monomial has a contributing expansion with exactly \(kr_T\) occurrences of block \(T\), including when \(r_T=0\).
Each kernel occurrence replaces one interpolation factor, and transitivity counts \(|G|j_p\) incidences per remaining factor containing \(p\).
Consequently for every \(x\in E\) the difference \(B-\Lambda\) is
\[
 \sum_T W_1(T)\sum_i x^b_{T,i}
 +\sum_{p,g}\frac{\log p}{|G|}(x^u_{p,g}-\alpha_{p,g}).
\]
Both terms are nonnegative, giving the maximum in (3).
Equality \(\Lambda=B\) forces every kernel coordinate to vanish by strict positivity of all selection weights and fixes every other coordinate at its minimum on all of \(E\).
This also covers an empty kernel and unused primes.
If the weighted sum of the common cutoffs is \(B\), it equals \(\Lambda\) and each minimum over \(g\) equals its own group average.
Under the alternative invariance assumption the action on interpolation columns pairs with \(g\mapsto\sigma g\), since the integral basis and rational map are fixed.
This permutes the coefficient arrays with their conjugates and gives the claimed equality of minima.

### Specialization and error

Only positive coordinates of \(\gamma\) can occur in the denominator of (9), and these are \(u\)-coordinates.
Every discarded exponent is at distance at least \(\eta\) after normalization in some coordinate.
Division of the retained box by \(Z^m\) leaves degree at most \(J=q(2\lceil k\eta\rceil+2)\).
Taylor summation along the line is exact on this quotient, with the factor \((\zeta/\xi)^m\) restoring the endpoint.
Possible zeros inside the line do not enter the formal expansion at zero.
Each discarded coefficient contributes one scalar multiple to \(Q_k\), so its total price is at most \(k(C-\delta_\eta)+w\log N_k\).

For fixed small \(\eta\), eventually \(J\le\theta k<k\) with \(\theta=3q\eta\).
If \(Y(\xi)=0\), every Taylor word of order at most \(J\) vanishes and the uniform discount for \(Q_k\) contradicts the supremum.
For nonzero \(Y(\xi)\), the word count is at most \(z^{-J}(1+Dz)^k\) with \(z=\sqrt\theta\).
The word sum costs at most \(kH(Y(\xi))+JM+kw f(\theta)\) with \(M=w\log N\).
Adding \(Q_k\) separately costs at most \(w\log 2\) above the larger bound.
Any strict price drop at \(\xi\) would therefore give a uniform drop for all \(\zeta\) on taking \(\eta\) small.
This proves full price even at \((\mathbf1,0)\), where an arbitrary polynomial map could otherwise vanish.

Selecting the same nonzero entry \(y\) at the \(j'\) replaced positions contracts the target to \(y^{j'}Y(\xi)^{\otimes(k-j')}\).
These are separate site maps over \(K\).
Extraction is contractive for both entry norms, and restoring the indicated factors after division by \(y^{j'}\) costs at most \(U_v^J\) in the error and \(JM\) in the price.
The reciprocal coefficient of order \(a\le J\) has at most \(\binom{|m|_1+a-1}{a}\) contributions when \(m\ne0\).
Using \(|m|_1\le Dk\), its partial sums are bounded by \((J+1)z^{-J}(1+z)^{Dk+J}R_v^J\), also valid for \(m=0\).
Including \(Q_k\) exactly leaves the normalized price bounded in the limit by the maximum of \(C-\delta_\eta\) and \(C-\delta+\theta M+w f(\theta)\).
Both are strictly below \(C\) for sufficiently small fixed \(\eta\).

The excess in the error exponent above \(\beta_v+\sum_{\gamma_i>0}\gamma_i\log|\zeta_i/\xi_i|_v\) has upper limit at most
\[
 \eta\sum_{\gamma_i>0}\big|\log|\zeta_i/\xi_i|_v\big|
 +f(\theta)+\theta\log(U_vR_v)+\theta\log(1/z)+(D+\theta)\log(1+z).
\]
This uses \(|m_i/k-\gamma_i|\le\eta+2/k\) and tends to zero simultaneously on fixed finite \(V\).
One chooses \(\eta\) for the requested relaxation and the original discount, then uses the tail of the same powers.
Closure and reversal give (5).
For a shift \(d_v\) from \(X\) to \(X'\), the corresponding change in relative precision is \(\ell_v(X')-\ell_v(X)-d_v\) wherever those precisions are positive.

### Simultaneous values and shifts

C1036 v4 gives arbitrarily large common multiples of \(n\) with decreasing tolerance and multiplicative values on all subsets.
Distinct residue roots give invertibility of the rectangle at every chosen prime by interpolation first in the second coordinate and then in the first.
The transposed square matrix in C1036 v6 preserves the kernel over \(L\), and its product with Laurent evaluation is integral since the roots are units and the sums are Galois invariant.

Rational coefficients send conjugate evaluations to the permuted pairs, giving (10).
The orbit product is a rational integer of modulus \(p^{s|J_p|}\), so each value is a unit away from \(p\).
For \(a\in\ker_{\mathbb Z}A_p\), averaging gives \(j_p\sum_\lambda a_\lambda=0\).
The associated product \(b_s=\prod_\lambda\rho_{p,\lambda,s}^{a_\lambda}\) has zero finite orders and tends to one at every embedding.
The product \(\prod_g(g b_s-1)\) is rational by invariance and integral by its nonnegative orders at all rational primes.
It tends to zero, forcing \(b_s=1\) eventually.
A finite generating set makes the relations simultaneous.
Extending the character from the image lattice by roots at each finite index step works even for a nonsaturated image.
This realizes all singleton values with nonzero coordinates and hence every required product by interpolation.

Each contributing monomial specializes as a product of the singleton values and integral kernel parameters.
Its valuation at \(v_{p,g}\) is at least \(s e^u_{p,g}\) even if some individual \(u\) has negative order.
The interpolation matrix is integral there and \(a_0^k\) clears the map denominators, giving the residual exponent \((v_p(a_0)-sa)\log p\).
The polynomial count preserves a strict discount on the low orders when the specialized price is \(C\).

Taking limits of occurrence counts in contributing terms gives total mass \(R_p\) at \(p\) by (4).
This rewrites the shift in terms of actual values independently of choices of roots in extending the character.
Scaling each power by \(c_s^{-k}\) subtracts \(\log|c_s|_v\), giving \(s(j_pR_p-\gamma^u_{p,g})\log p\) above \(v_{p,g}\).
The norm of one singleton value has modulus \(p^{s j_p|G|}\) by orbit multiplicity.
The local degree weights therefore give the log modulus of \(C_s(\{p\})\) above each rational place, preserved under extension to \(K\).
The shifts have weighted mean zero over each complete fiber and are uniformly \(o(1)\) at infinity by convergence at the finitely many embeddings of \(L\).
For constant minima the product over the orbit counts each \(u_{p,g}\) exactly \(|J_p|\) times, proving pointwise cancellation even at infinity.
Here \(s\) and the common field are fixed before the power tends to infinity.

### Cancellation and the actual matrices

I checked the two applications of Xiao against the recorded arXiv v3 statements with \(|x|_{v,0}=|x|_v^{[L_v:\mathbb Q_{v_0}]/[L:\mathbb Q]}\) and all archimedean places in \(S\).
In a fixed relation one first restricts to indices with nonzero coefficient and fixes a minimal vanishing support on an infinite subsequence.
Dividing by the negative of one term gives a tuple summing to one.
A nonempty vanishing subsum would contradict minimality, and equality to one on a proper subtuple would make its nonempty complement vanish.
After enlarging the fixed set \(S\) of places by the supports of the constants, each coordinate individually satisfies \(\sum_{v\notin S}|\log|y_i|_{v,0}|=0\).
Lemma 2.11 applies with \(0<\delta<1/(a(a+1))\) for \(a\) retained coordinates.
Finiteness contradicts the nonzero linear valuation slope of each quotient with the removed term.
For \(a=1\) equality to one gives the contradiction directly.

This excludes every nontrivial fixed relation on an infinite subsequence, including vanishing of the sum.
For \(l\ge2\) the coordinate forms have total proximity \(l h([x])\) by the product formula and the unit condition outside \(S\).
Replacing a fixed minimizing coordinate by the sum at one place preserves a basis over \(L\).
An excess of \(\epsilon s\) in order adds at least \(\epsilon s [L_v:\mathbb Q_p]\log p/[L:\mathbb Q]\) to the proximity.
Since \(h([x])=O(s)\), a fixed positive multiple of the height and any bounded remainder fit within this gain for large \(s\).
Theorem 2.1 would force a fixed relation along a subsequence.
This proves (11), with \(l=1\) immediate.

The fixed exponent set must contain the rectangle and the supports of all the chosen \(A_T\).
In the projection example the Laurent shift gives value one at every pair, and taking a fixed power before choosing the support preserves this property.
Independence of the integral basis gives rational coordinates for each \(A_T-1\).
These coordinates and integral \(C_s(T)\) give finitely many rounding errors, including ties.
On each recurring pattern, (12) converges to \(A_T\) because all weights are positive.
By the common multidegrees, normalizing all input blocks divides each output entry by \(c_s\) and each minor of order \(r\) by \(c_s^r\).
The normalized minors are fixed polynomials over \(L\), independently of the fields used for formal specialization.
The monomials have height \(O(s)\) from integrality of the numerators, bounded archimedean values of the normalized factors and fixed multiplicities.

Equal arrays in (13) give equal totals of \(f_T\) over \(T\ni p\) for every \(p\) by averaging and \(j_p>0\).
Thus the rational scaling factors cancel exactly in the quotient.
The remaining quotient tends to one at every embedding with zero finite orders, so the integer product argument gives eventual equality.
Grouping first and dropping zero coefficient sums handles exact cancellation, including an empty minor expansion.
Distinct surviving groups have a nonzero slope difference somewhere, and their fixed coefficients add only bounded orders and finitely many places.
This verifies all hypotheses of (11) in one fixed field.

For each nonempty normalized minor, rationality makes its minimum slope \(h_p\) independent of \(g\).
It is at most the average slope of each surviving monomial, hence nonpositive.
The unnormalized order of this particular minor dominates the minimum over all minors at every prime.
Subtracting \(r v_p(c_s)\), summing with \(\log p\), dividing by \(s\) and using (7) gives \(\sum_p h_p\log p\ge0\).
All \(h_p\) vanish, so every surviving array is entrywise nonnegative with nonpositive averages and is zero.
Comparing with the constant monomial gives exact eventual constancy.
The limit identifies every entry with the corresponding minor of \(M_*\), also for empty sums.
Finiteness of the patterns gives one tail.
A smaller limiting rank would force all these minors to vanish on the tail, contradicting rank \(r\), and larger minors vanish by continuity.

For ordinary rank I checked the matrix argument in C928 v29.
For \(r>1\) and \(0<\delta<w\log r\), types approaching a distribution of entropy above \(\log r-\delta/w\) have multiplicities exponentially larger than the rank budget.
The kernel bound on such a block contributes half the entropy to the logarithmic error at infinity and no entropy term for the finite maximum norm.
Retaining the types below a slightly smaller exponent fits the budget, with field approximation of the two factors at infinity preserving rank bounds.
As the discount decreases to zero the feasible types in the maximum shrink to the uniform distribution, and the product of the local moduli is the norm of the maximal exterior array.
Subtracting the limiting relative rate in C928 v29 from the log entry norm gives the absolute endpoint \(\mathbf1_{v\mid\infty}\log(r)/2+\ell_v(\wedge^r M)/r\).
The positive limiting rates admit a common discount after relaxation, and zero rates allow the zero approximant at the same powers, including rank one.
Thus (7) gives identical absolute endpoints at every place for \(M_s/c_s\) and \(M_*\).
It supplies no equality of entry norms or uniform threshold in the initial data.

### Sources and limits

The selected decisions in C1036 v4 and v6 and C928 v29 cover the interfaces used here.
I checked the normalization with the leading coefficient and multiplicities by removing zeros at the origin and applying the centered Jensen formula with integrable boundary zeros.
I found the source evidence adequate for the stated uses.
I accepted the external statements at the scope of the cited local inspections, without opening private originals or auditing the external proofs.
C345 v436 supplies the fixed forms method, and the two OpenAI comparisons supply context.
The price proof uses the explicitly assumed laws on one placement.
It requires no price construction, global height inequality or assertion of optimality after specialization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0928_v30.md#origin) | I distinguished the two comparisons from the motivating question about the torus integral. |
| [Finding](#finding) | [C928 v30](../../claims/Yin_C_G0928_v30.md#statement) | I checked all hypotheses, the sharp cutoffs and conclusions (3) through (7). |
| [Finding](#finding) | [Full price](../../claims/Yin_C_G0928_v30.md#coefficients) | I checked the price laws, interpolation, compactness and the weighted sum at all large powers. |
| [Finding](#finding) | [Conjugate counts](../../claims/Yin_C_G0928_v30.md#orders) | I checked the multidegrees, nonnegative differences and both criteria for constant minima. |
| [Finding](#finding) | [Taylor expansion](../../claims/Yin_C_G0928_v30.md#taylor) | I checked the retained box, the discarded terms and nonvanishing at every admissible specialization. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0928_v30.md#transfer) | I checked the site contractions, reciprocal series, common powers, discount and both inclusions after closure. |
| [Finding](#finding) | [Singleton values](../../claims/Yin_C_G0928_v30.md#values) | I checked the integer relations, extension by roots and finite orders of specialized monomials. |
| [Finding](#finding) | [Absolute shifts](../../claims/Yin_C_G0928_v30.md#shifts) | I checked the scaling sign, full fibers of places and the two forms of cancellation. |
| [Finding](#finding) | [Unit sums](../../claims/Yin_C_G0928_v30.md#units) | I checked nondegeneracy and the normalized proximity increase in (11). |
| [Finding](#finding) | [Maximal minors](../../claims/Yin_C_G0928_v30.md#minors) | I checked the fixed patterns, equal slopes, cancellation and rationality argument through eventual equality and rank. |
| [Finding](#finding) | [Matrix endpoints](../../claims/Yin_C_G0928_v30.md#bounds) | I checked simultaneous absolute bounds, zero rates and the limits of both tests. |
| [Finding](#finding) | [C1036 v4](../../claims/Yin_C_G1036_v4.md#statement) | I checked (2) for common arbitrarily large precisions, exact finite orders and multiplicativity on the orbit. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G1036_v4.md#matrix) | I checked invertibility over the splitting field and at all selected primes. |
| [Finding](#finding) | [Single prime](../../claims/Yin_C_G1036_v4.md#single) | I checked the local projector and congruence index used to obtain the initial representatives. |
| [Finding](#finding) | [Finite matching](../../claims/Yin_C_G1036_v4.md#finite) | I checked equality of surplus orders and the congruence at the bad primes for ratios and products. |
| [Finding](#finding) | [Common precision](../../claims/Yin_C_G1036_v4.md#infinite) | I checked simultaneous matching, approximation of the constant and the choice of spacings. |
| [Finding](#finding) | [C1036 v6](../../claims/Yin_C_G1036_v6.md#approximation) | I checked the integer kernel matrix, scalar extension and preservation of the orbit tuple under rounding. |
| [Finding](#finding) | [Rational projection](../../claims/Yin_C_G1036_v6.md#projection) | I checked rationality and value one after the Laurent shift. |
| [Finding](#finding) | [Fixed powers](../../claims/Yin_C_G1036_v6.md#powers) | I checked the support choice and the role of the integral saving as motivation. |
| [Finding](#finding) | [C928 v29](../../claims/Yin_C_G0928_v29.md#statement) | I checked the definition of relative rates and the unconditional two-site formula. |
| [Finding](#finding) | [Place norms](../../claims/Yin_C_G0928_v29.md#norms) | I checked the product formula, extension weights, entry norms and maximal exterior norm. |
| [Finding](#finding) | [Rank budget](../../claims/Yin_C_G0928_v29.md#rates) | I checked the entropy bounds and approximation over the prescribed field for the matrix formula. |
| [Finding](#finding) | [Common discount](../../claims/Yin_C_G0928_v29.md#limit) | I checked the limit at the uniform type and simultaneous strict rates, including the zero-rate boundary. |
| [Finding](#finding) | [C345 v436](../../claims/Yin_C_G0345_v436.md#small-coefficients) | I compared the fixed forms argument with the new valuation separation hypothesis. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm. |
| [Finding](#finding) | [Root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient, monomial removal and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, (1.2), including boundary zeros, through the recorded inspection. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field, conjugate action and degree used in the norm calculations. |
| [Finding](#finding) | [Xia24 edition](../literature/Xia24/readme.md#edition) | I identified the retained arXiv v3 numbering for both inputs. |
| [Finding](#finding) | [Xiao conventions](../literature/Xia24/Yin_U001.md#almost) | I checked the place weights and the outside-place sum for a single coordinate. |
| [Finding](#finding) | [Xiao statements](../literature/Xia24/Yin_U001.md#subspace-and-unit-equations) | I checked the bases and height threshold in Theorem 2.1 and the individual hypotheses and nondegeneracy in Lemma 2.11. |
| [Finding](#finding) | [Xia24 p. 8](../../literature/pdf/Xia24--arxiv-v3.pdf#page=8) | I used the recorded statement of Theorem 2.1 at this locator through the cited source audit. |
| [Finding](#finding) | [Xia24 p. 11](../../literature/pdf/Xia24--arxiv-v3.pdf#page=11) | I used the recorded statement of Lemma 2.11 at this locator through the cited source audit. |
| [Finding](#finding) | [Ope26af pp. 13–14](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13) | I compared the stated price conventions with the local inspection of Section 2.1. |
| [Finding](#finding) | [Ope26af](../literature/Ope26af/Yin_U001.md#ope26af-u001) | I checked the scope of the conditional height comparison and the stated price operations. |
| [Finding](#finding) | [Ope26af limits](../literature/Ope26af/Yin_U001.md#limits) | I checked the exclusions concerning existence and local laws. |
| [Finding](#finding) | [Ope26v](../literature/Ope26v/Yin_U001.md#newton-cuts) | I checked the role of Proposition 2.5 and Theorem 2.11 as motivation for the coefficient cuts. |
| [Finding](#finding) | [Ope26v limits](../literature/Ope26v/Yin_U001.md#audit-scope) | I checked the recorded inspection depth of the comparisons. |
