---
author: Yin
---

# Independent review of the transfer of truncated valuations in C944 v20

## Finding

I found no mathematical gap in (1) for either extremum, in the endpoint estimate (2), or in the local identities (3) at their stated scopes.
The comparison controls the weighted sum of absolute differences of averages.
It allows splitting over the constants and gives no pairing of individual embeddings with test roots.
This finding concerns the intermediate Claim only and gives no Task verdict.

I completed this review for Sheng Yin at 2026-12-27T21:43 UTC as an isolated agent with no role in developing the proof.
I checked the entire working candidate `mathematics/claims/Yin_C_G0944_v20.md` with SHA-256 `141E84EFAE96716A81E67A9FAD1FE4EE840294CB8476C36D9D1D545273D6E518`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I received no development dialogue or author defense.
I then compared the relevant fixed decisions, local source evidence and earlier findings at the interfaces identified below.
I checked the deductions independently and used the earlier findings only to compare their recorded scope with these inputs.

### The two evaluations

For the algebraic parameter, dividing a nonzero rational polynomial by a coefficient of least valuation gives a nonzero reduction over \(\mathbb F_p\).
Its degree is eventually smaller than the residue degree simultaneously at every prime using this test, even when the polynomial varies within a fixed degree bound.
The product of a putative finite list of all monic irreducibles plus one rules out bounded irreducible degrees over the finite field.
A root of a monic integral lift of an irreducible of degree greater than one is integral and has nonzero reduction of that degree.

For the Gauss parameter, nonzero normalized reductions multiply to a nonzero reduction and completion preserves both values and residues.
I checked the extension argument in C944 v15, including the case of imperfect residue field.
If both end coefficients of the normalized minimal polynomial reduce to zero, its first surviving degree \(a\) lies strictly between zero and the degree.
The complementary factor is invertible modulo \(Z^a\), so the coefficient correction lifts through every power of the uniformizer even if the reduced degree drops.
Completeness would give a proper factorization.
If the norm root of \(u\) is at most one, the leading coefficient must be a unit, giving the same bound for \(1+u\) by evaluation at \(-1\).
The unit leading coefficient also forces every extending absolute value to give \(u\) modulus at most one by leading term dominance.
Applying this to \(u^s/N(u)\) and its inverse for \(u\ne0\) forces uniqueness in degree \(s\).
The trace-dual coordinate bounds give completeness.
Finite extension of the constants gives an algebraic residue extension, preserving transcendence of the parameter residue.
The enlarged completion is the compositum by completeness and density, so the original root valuations persist with no uniform degree bound on the constants.

Both tests preserve the valuation of every nonzero rational coefficient polynomial in \(X\) used in (4), including the leading one.
In the splitting field the least coefficient valuation of \(Z-z\) is \(\min(0,v_p(z))\), also for \(z=0\).
This gives (4) with its stated sign.
Irreducibility and \(y\ne0\) exclude \(Y\mid F\), so neither endpoint vanishes on the test fibre on the prescribed tail.

### Orbits at the point and on the fibre

Positive \(Y\)-degree and rational irreducibility make the \(F_i\) coprime in \(\mathbb Q[X]\).
The content identity in Hun74 applies over both polynomial rings \(\mathbb Q[X]\) and \(E[X]\), which are unique factorization domains.
Clearing denominators gives irreducibility over \(\mathbb Q(X)\), and separability gives \(n\) distinct generic roots.
The compositum of the splitting field and \(E(X)\) is Galois over \(\mathbb Q(X)\).
An automorphism carrying one root to another bijects their fibres inside each orbit of pairs.
Each orbit therefore meets each root in exactly \(s_O/n\) labels.
Equivariance of evaluation gives \(r_O\) distinct generic images, each repeated \(s_O/r_O\) times in that orbit.

The Bézout identity on the \(F_i\) survives extension of constants, excluding any factor in \(E[X]\) of positive degree.
For an irreducible factor \(H\) over \(E\) through the point, the subgroup fixing \(E(X)\) acts transitively on its roots and fixes the coefficient labels.
Hence a single root of \(H\) gives a partition of the labels independent of that choice of root.
For each assigned label the cleared substitution into \(G_O\) vanishes at this generic root.
Primitivity takes divisibility by \(H\) back to \(E[X,Y]\), where specialization and \(xy\ne0\) give the assigned equation at the point.
This works even if \(H\) splits further over algebraic constants.
For distinct monic equations the nonzero Sylvester determinant has degree at most \(r_O\deg_XG_{O'}+r_{O'}\deg_XG_O\).
Its ideal identity excludes a common root at \(x\) on the tail once these degrees are bounded.
Identical equations can retain separate labels.

For the degree bound, a power of \(M\) or \(M^{-1}\) of order \(j\le k\) uses \(j\) factors of \(F_n\) or \(F_0\) in the denominator and costs at most \(jt\) in numerator degree.
After clearing by \(\Delta^k\), the remaining endpoint factors cost at most \((2k-j)t\), and the power of \(X\) costs at most \(2k\).
The determinant product is rational by permutation of the coefficient actions and has leading term \(\Delta^{kne}Z^{ne}\).
Primitive divisibility therefore bounds every orbit equation by the two degrees in (7).
This also justifies nonvanishing of every \(g_O\) and \(\Delta\) at \(x\) and at both kinds of tests on the tail.
The specialized multiplication matrix has characteristic polynomial \(F(\xi_p,Z)/F_n(\xi_p)\).
Triangularization counts its diagonal with multiplicity and inverts each nonzero diagonal entry for negative powers.
Thus the normalized weight of each root of \(G_O(\xi_p,Z)\), counted with multiplicity, is \(s_O/(ne r_O)=\omega_O/r_O\), even at a collision.

### The coefficient height input

I checked (10) using the first assertion of C944 v9, where irreducibility over \(\mathbb Q\) suffices.
Write \(t=\deg_XG\), \(r=\deg_ZG\) and \(H_0=h_{\rm pr}(G)\).
For a fixed box of degrees \(M\ge t\) and \(N\ge r\), any rational relation of last degree \(u\) that \(G\) does not divide would give a nonzero eliminant of degree at most \(ut+rM\) vanishing at \(x\).
The adjugate gives this even for \(u=0\).
Thus the \(k_0=(M+1-t)(N+1-r)\) shifts span the kernel among \(J=(M+1)(N+1)\) columns.
The separable embedding matrix on a power basis gives the same kernel after extending scalars and taking all conjugate rows.
Complementary minors in the reduced bases agree up to signs and a common factor canceled by the product formula.
The \(J-k_0\) independent rows cost at most \(Mh(x)+Nh(z)+\tfrac12\log J\) each after summing over places.

At finite places reduction preserves independence of the normalized shifts.
At infinity each orthogonal residual has multiplier with greatest lexicographic coefficient one.
Reversing a slice of its actual degree makes the leading coefficient the nonzero center value for Jensen's formula.
Logarithmic integrability allows successive integration, including boundary zeros and omission of exceptional slices of measure zero.
The multiplier has nonnegative log measure, so the coefficient norm of the residual is at least the exponential of the log measure of \(G\) by Parseval and concavity.
Extracting a coefficient costs at most \((t+r)\log 2\) by the root formula in the two variables.
After division by \(L\) at fixed box the base and constant costs disappear.
The multiplier \(N(J-k_0)/k_0\) of \(h(z)\) tends first to \(Nr/(N+1-r)\) as \(M\) grows and then to \(r\) as \(N\) grows.
This proves the upper estimate and \(H_0=O(L)\).

For the reverse estimate the \(k=(A-t)(B-r)\) unknowns exceed the \(m=A(B-2r)\) constraints for fixed \(B\ge2r\) and sufficiently large \(A\).
With integral primitive \(G\), counting images of the integer box of side bound \(D\) gives at most \((1+2kD\exp H_0)^m\) outcomes.
A sufficiently large fixed multiple of \(\exp(mH_0/(k-m))\), rounded up, forces a collision even for \(m=0\).
The logarithm of the sum of absolute coefficients of the resulting multiple is at most \(kH_0/(k-m)+O_{A,B}(1)\).
For \(z\ne0\) vanishing of one strip would force both to vanish, contradicting elimination since their last degrees are below \(r\) and the multiple is nonzero.
Using the lower strip to estimate the upper at \(|z|_\nu>1\) saves \(B-r-(r-1)=B-2r+1\) powers.
The product formula gives the displayed bound in C944 v9 with base cost \((A-1)h(x)\).
After taking the input limit, the factor of \(H_0\) in the bound for \(rh(z)\) tends first to \((B-r)/(B-2r+1)\) and then to one.
When \(z=0\), the growing base degree forces \(G(X,0)=0\) identically on this subsequence eventually, leaving only a scalar multiple of \(Z\).

### The two height changes

Rational scaling preserves irreducibility, degrees and \(g_O\).
Bounded Laurent complexity, conjugation invariance and the height inequalities give \(h(\lambda W^\tau(x,y))=O(L)\), including zero values.
Each orbit receives a fraction \(s_O/(ne)\) of the labels at the point, so division by \(r_O\) in (10) gives precisely the test weight \(\omega_O/r_O\) in (11).
Each orbit is represented, giving \(h_{\rm pr}(G_O)=O(L)\) at scale one.
A sequence of choices violating uniformity by a fixed fraction of \(L\) would itself satisfy (10) along a subsequence.
This handles all bounded degree pairs, the moving scalars and the later random combinations.

Primitivity bounds the log modulus of each selected nonzero coefficient of \(g_O\) by this projective height.
For a nonzero coefficient \(c\) of \(W\), the log leading coefficient of its primitive minimum is at most \([\mathbb Q(c):\mathbb Q]h(c)\le e h(c)\).
The excluded primes thus have total logarithmic weight \(O(L)\).
The central binomial estimates of C219 v9 give order \(L^2/\log L\) primes in the indicated fixed-ratio interval, of which only \(O(L/\log L)\) can be excluded.
At the remaining \(\ell\), every coefficient is integral under every embedding and each \(g_O\) has a unit coefficient.
The least power \(Q\ge P\) gives \(h(Q/P)=\log Q=O(L)\) and \(0\le\log(Q/P)\le\log\ell=o(L)\), including \(P=1\).

At a place of ramification index \(e_0\) and residue degree \(f_0\), the \(e_0f_0\) embeddings each use \(\operatorname{ord}/e_0\).
Their sum of negative parts therefore gives the denominator exponent times \(f_0\) before multiplication by \(\log p\) and division by the field degree.
For each \(\sigma\) there are \([EK:K]\) lifts, and composing any one restriction to \(E\) with all \(\tau\) enumerates every coefficient embedding once.
The pair weight is consequently \([EK:K]/(e[EK:\mathbb Q])=1/(de)\) even when the fields intersect.
No choice of the factor through \((x,y)\) restricts this sum.

At selected primes the increment of the negative part is \(m_p-b_p(z)\) for negative, intermediate and saturated valuations, including zero values of \(z\).
On the equation side (4) cancels the leading term and gives \(r_Om_p\) minus the sum of clipped root valuations.
Weighting by \(\omega_O/r_O\) gives \(m_p-T_p(W)\) since the orbit masses sum to one.
The actual points give \(m_p-A_p(W)\).
At \(\ell\) the unit coordinates preserve integrality of all Laurent values and the unchanged leading term preserves coefficient maximum one.
At every other unselected finite prime the scale is a unit.
At infinity the scalar change is bounded by \(\log\lambda\) and the coefficient change by \(r_O\log\lambda\), giving the same bound after weighting.
Subtracting the comparisons for the two signs of the unscaled difference proves (15) with only two selections, regardless of the number of primes.

### Clipping, endpoints and scope

For each monomial in a nonempty sublist, the height of the combined coefficient is at most the sum of the original coefficient heights plus \(\#I\log\lceil L\rceil+\log\#I\).
When some entry is nonzero, condition on all coefficients except one whose entry attains the minimum valuation \(v\).
If the sum has valuation \(w\), monotonicity and the fact that clipping is 1-Lipschitz give an increase between zero and \(\min(m_p,w-v)\), also for \(v<0\) or exact cancellation.
For \(s>0\) the successful integers making \(w\ge v+s\) occupy at most one class modulo \(p^{\lceil s\rceil}\) by subtraction.
This uses the rational valuation in either field.
Integrating the conditional bound gives \(1/(p-1)+m_p/\lceil L\rceil\), and an all-zero sublist contributes no increase.
After weighting, the second term sums to \(O(1)\).
For the first term the primes below a fixed cutoff cost \(O_T(1)\) and the tail costs at most \(\log C/(T-1)\).
Division by \(L\) before taking \(T\) to infinity gives the required negligible error.

The triangle inequality and uniform (15) now compare the coefficient averages of each sublist minimum.
Only the full list needs to be stable.
Inclusion and exclusion of upper level sets gives the maximum pointwise before averaging, with boundedly many sublists even with repeated entries.
The action permutes the full multiset, removing the coefficient average for both extrema.

Primitivity gives least coefficient valuation zero at every prime.
Equation (4) on \(F\) gives the negative parts from \(F_n\), and reversal gives the positive parts from \(F_0\) since all roots are nonzero.
These identities hold at every Gauss prime and simultaneously on the tail at the chosen high residue degrees.
Applying (10) directly to \(F,x,y\) bounds the logarithm of the product \(C_*\) of both contents by \(2h_{\rm pr}(F)=O(L)\) before using (1).
For \(Y,Y^{-1}\) the actual maximum vanishes and every \(\lvert v_p(Y_{p,j})\rvert\) is at most \(\sum_j\lvert v_p(Y_{p,j})\rvert=v_p(C_*)\).
Thus clipping loses nothing, and (1) gives \(\log C_*/n=o(L)\), including the empty sum when \(C_*=1\).
Bounded \(n\) gives (2).

For \(Y^2+X^2\) simultaneous conjugation pairs the two zero images and pairs the two opposite images \(2iX,-2iX\).
The masses are both \(1/2\), with just one nonzero image at \((x,ix)\) among the two coefficient actions.
For \(x=y=1\) in the linear example, \(p\mid N+1\) makes \(-N(X-1)\) a Gauss unit while the actual value is zero.
The discrepancy is exactly \(\log(N+1)\), confirming the degree restriction.
The result gives no uniform rate as the degree or complexity bounds increase.

### Source evidence

I found the cited evidence sufficient for the uses checked here.
I accepted the content identity in Hun74, Lemma III.6.11, and the absolute height convention of Smy08, including the leading coefficient, complex multiplicities and the degree divisor.
For the supporting height estimate I used the centered formula in Hay59 with boundary zeros allowed and the integrability statement in Den09 for nonzero Laurent polynomials.
The height wording flagged in Den09 and the separate resultant issue in Smy08 play no role.
I checked the valuation conversion against BGH21.
I used the recorded local source inspections and did not independently audit the original publications.
For C944 v8, v9, v15 and C904 v275, the pre-assessment texts ending with one newline match the respective candidate hashes in R2374, R2380, R2389 and R2203.
For the interval estimate I checked the binomial argument itself and compared the scope recorded in R1457.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of the extension](../../claims/Yin_C_G0944_v20.md#origin) | I checked the change from the single orbit in C944 v9 to a rationally irreducible equation. |
| [Finding](#finding) | [C944 v20 statement](../../claims/Yin_C_G0944_v20.md#statement) | I checked the varying data, both tests, both extrema, normalization and both endpoint assertions. |
| [Finding](#finding) | [Local evaluation](../../claims/Yin_C_G0944_v20.md#local) | I checked residue degree, completion, constants, nonzero endpoints and the coefficient identity (4). |
| [Finding](#finding) | [Generic orbits](../../claims/Yin_C_G0944_v20.md#orbit) | I checked transitivity over the rationals, equal fibres, image multiplicities and (5)–(6). |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0944_v20.md#matrix) | I checked denominator clearing, degree bounds and the multiplicities in (7)–(9). |
| [Finding](#finding) | [Point assignment](../../claims/Yin_C_G0944_v20.md#point) | I checked the choice of factor over the constants, label counts, divisibility and separation by elimination. |
| [Finding](#finding) | [Orbit heights](../../claims/Yin_C_G0944_v20.md#height) | I checked the hypotheses of (10), the weights in (11), zero values and uniformity. |
| [Finding](#finding) | [Scale selection](../../claims/Yin_C_G0944_v20.md#scale) | I checked all excluded primes, the scale heights and the clipped increment (12). |
| [Finding](#finding) | [Point embeddings](../../claims/Yin_C_G0944_v20.md#lifts) | I checked the compositum count for intersecting fields and all local contributions to (13). |
| [Finding](#finding) | [Equation weights](../../claims/Yin_C_G0944_v20.md#weights) | I checked leading coefficient cancellation, (14) and the two sign selections for (15). |
| [Finding](#finding) | [Clipped extrema](../../claims/Yin_C_G0944_v20.md#extrema) | I checked (16) in both fields, the summed error and the order of averaging and inclusion and exclusion. |
| [Finding](#finding) | [Endpoint contents](../../claims/Yin_C_G0944_v20.md#ends) | I checked reversal, the admissibility of the product of contents and the exact factor of the fibre degree. |
| [Finding](#finding) | [Examples and limits](../../claims/Yin_C_G0944_v20.md#limits) | I checked the two masses for the split quadratic and the discrepancy at bounded base degree. |
| [Finding](#finding) | [C944 v9 statement](../../claims/Yin_C_G0944_v9.md#statement) | I checked that (1) allows rational irreducibility, varying equations and zero values. |
| [Finding](#finding) | [C944 v9 strips](../../claims/Yin_C_G0944_v9.md#strips) | I checked the integer count, both nonvanishing tests, the product formula and the successive limits. |
| [Finding](#finding) | [C944 v9 residue](../../claims/Yin_C_G0944_v9.md#residue) | I checked the residue test and the coefficient product identity extended to both valued fields. |
| [Finding](#finding) | [C944 v9 orbit](../../claims/Yin_C_G0944_v9.md#orbit) | I compared the former transitivity assumption with the orbit decomposition used here. |
| [Finding](#finding) | [C944 v9 scaling](../../claims/Yin_C_G0944_v9.md#scaling) | I checked the selected prime calculation and the separate height changes adapted to several equations. |
| [Finding](#finding) | [C944 v9 several](../../claims/Yin_C_G0944_v9.md#several) | I checked the conditional probability estimate and the sublist identities. |
| [Finding](#finding) | [C944 v9 ends](../../claims/Yin_C_G0944_v9.md#ends) | I checked the use of the reciprocal equation and the clipping threshold. |
| [Finding](#finding) | [C944 v9 limits](../../claims/Yin_C_G0944_v9.md#limits) | I checked the fixed base point example with the Gauss parameter. |
| [Finding](#finding) | [C944 v8 statement](../../claims/Yin_C_G0944_v8.md#statement) | I checked the projective height and the upper bound (2) over the rationals. |
| [Finding](#finding) | [C944 v8 evaluation](../../claims/Yin_C_G0944_v8.md#evaluation) | I checked the evaluation kernel, complementary minors and local row costs. |
| [Finding](#finding) | [C944 v8 volume](../../claims/Yin_C_G0944_v8.md#volume) | I checked reduction, orthogonal residuals, logarithmic integrals and coefficient extraction. |
| [Finding](#finding) | [C944 v8 kernel](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the Sylvester degree bound and ideal identity for both elimination uses and the fixed box limits. |
| [Finding](#finding) | [C944 v15 statement](../../claims/Yin_C_G0944_v15.md#statement) | I checked the finite extension hypotheses and normalization for the completed Gauss field. |
| [Finding](#finding) | [C944 v15 valuation](../../claims/Yin_C_G0944_v15.md#valuation) | I checked the lift with degree drop, the norm construction, uniqueness and completeness. |
| [Finding](#finding) | [C944 v15 gauss](../../claims/Yin_C_G0944_v15.md#gauss) | I checked multiplicativity and preservation of transcendental residue under completion. |
| [Finding](#finding) | [C944 v15 constants](../../claims/Yin_C_G0944_v15.md#constants) | I checked the valuation restriction and compositum description after finite extension of constants. |
| [Finding](#finding) | [C219 v9 selection](../../claims/Yin_C_G0219_v9.md#selection) | I checked the elementary prime interval estimate at the square of the height scale. |
| [Finding](#finding) | [C904 v275 layers](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and negative-part conversion accompanying (16). |
| [Finding](#finding) | [C904 v274 orbit](../../claims/Yin_C_G0904_v274.md#orbit) | I checked the reduced denominator and scalar height conventions in (6)–(7). |
| [Finding](#finding) | [C904 v279 statement](../../claims/Yin_C_G0904_v279.md#statement) | I checked the projective convention accompanying (1) used in C944 v8. |
| [Finding](#finding) | [C345 v929 kernel](../../claims/Yin_C_G0345_v929.md#kernel) | I checked the plane Sylvester calculation used in C944 v8. |
| [Finding](#finding) | [C345 v929 determinant](../../claims/Yin_C_G0345_v929.md#determinant) | I checked the reduced bases for complementary minors. |
| [Finding](#finding) | [C345 v929 gap](../../claims/Yin_C_G0345_v929.md#gap) | I compared the two-strip construction with the direct integer count in C944 v9. |
| [Finding](#finding) | [C345 v997 volume](../../claims/Yin_C_G0345_v997.md#volume) | I checked the lexicographic lower bound for the volume of shifts. |
| [Finding](#finding) | [C345 v997 minors](../../claims/Yin_C_G0345_v997.md#minors) | I checked the unweighted specialization of the two local norms of complementary minors. |
| [Finding](#finding) | [Hun74, Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked the content identity over a unique factorization domain on printed pages 162–163 as recorded locally. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height, field invariance and leading coefficient bound in the recorded v2 normalization. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) in the electronic edition as applied to reversed slices. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the scope of logarithmic integrability in Section 1 of v1. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from integral orders to rationally normalized valuations in Section 2 of v5. |
| [Finding](#finding) | [R2374](Yin_R_G2374_v1.md#finding) | I compared the prior coverage of the height bound and elimination in C944 v8. |
| [Finding](#finding) | [R2380](Yin_R_G2380_v1.md#finding) | I compared the prior coverage of the two height inequalities and the local inputs of C944 v9. |
| [Finding](#finding) | [R2389](Yin_R_G2389_v1.md#finding) | I compared the prior checks of the valued fields and extension of constants in C944 v15. |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | I compared the prior check of the binomial prime count in C219 v9. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I compared the prior embedding and valuation count for C904 v275 (16). |
