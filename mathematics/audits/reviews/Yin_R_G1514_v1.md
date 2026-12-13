---
author: Yin
---

# Simultaneous parity bounds for full powers and the three-power test

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T20:10 UTC I found the [fixed candidate](../../claims/Yin_C_G0917_v20.md#statement) mathematically sound throughout, including (1)–(21).
I recommend acceptance at the stated scope.
The test gives a necessary consequence of a shrinking family and sufficient conditions for a gap.
It supplies no upper bound meeting those conditions and settles neither alternative of the [common contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).
This finding makes no adoption or Task decision.

Yin is the record author.
I am a separate Codex reviewer who took no part in the proof development and received no proposer discussion, defense or earlier verdict on this candidate.
I checked the statement, argument, mathematical inputs and cited passages, formed my findings, then compared the relevant earlier project reviews below.
The reviewed working file has SHA-256 `87E2FF8607F9B32804D60CD59A138CA587611B0CD7DF5A3A2AB03EAB61819BA4`.
Line numbers refer to those bytes.
The review covers the whole mathematical argument and its actual dependency interfaces, without proof-assistant verification.

### Costs, rotations and the comparison to be proved (lines 15–141)

[Deninger, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) gives probability Haar measure and the natural logarithm.
I use the total root product in [Smyth, §1, p. 322, (1)–(2)](../../literature/pdf/Smy08.pdf#page=1), with no division by the degree of the polynomial.
The average in the candidate divides by the field degree, counting both conjugate embeddings separately.
Each embedding repeats equally often on field extension.
Products of nonzero polynomials add costs and powers of \(z\) have cost zero.
Only the bookkeeping convention applies to a zero form.

[Hayman, Part I, §1.2, pp. 3–4, corollary (1.2)](../../literature/pdf/Hay59--tifr17.pdf#page=8) gives boundary minus center equal to the positive zero sum after removing \(z^l\).
Restoring it adds \(-ls\).
The electronic display of the general formula discussed in [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) is unnecessary.
Boundary zeros are logarithmically integrable and have weight zero.
For an integral polynomial over \(K\), the mean log modulus of its first nonzero coefficient is the log absolute norm divided by the field degree, hence nonnegative.
This proves the inequality in (4) and nonnegativity of the averaged cost.
Every nontrivial pair maximum has integrable logarithm by comparison below with one nonzero entry and above with a constant on each circle.

Symmetry gives integral full powers, with constant one, full degree since \(P(0)\ne0\), and measure \(j\mu\) by summing \(j\log^+|\alpha|\) with multiplicity.
Distinct conjugates collide under some power exactly when their quotient is torsion.
For the unit example \(R>1\) follows already from positive measure and the cyclotomic padding.
Equivalently the irreducible case of Kronecker's criterion on Smyth p. 322 applies, since bounded conjugates of all powers would give finitely many monic integral power polynomials of that degree and hence finitely many powers.
Poles at radius \(R^{-b}\) survive because \(R^b>R^a>1\).
Equality of degrees at \(b,nb\) forbids a collision between distinct bases upon raising to \(n\), even if some original \(b\)-th powers repeat.
This excludes rotation invariance of that pole multiset, including opposites at \(n=2\).
For an even polynomial the negation pairing persists under odd powers, verifying the two zero forms in the excluded parity example.

### Spherical area and the missing third count (lines 143–241)

I checked Ahlfors, *Zur Theorie der Überlagerungsflächen*, Acta Math. 65 (1935), [no. 7, p. 162](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=6) for the area ratio and [no. 21, (B₁), p. 181](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=25) for the simple interior point count.
For the precise finite disk scope I checked [Zhang, arXiv:2307.04623v1, Definitions 1.2–1.3 and Theorem A, (1.1)–(1.2), pp. 2–4](https://arxiv.org/pdf/2307.04623v1#page=2) and [Lin, Chen and Zhang, arXiv:2305.13526v2, Definition 1.1 and Theorem 1.3, pp. 2–3](https://arxiv.org/pdf/2305.13526v2#page=2).
A nonconstant meromorphic map past a closed disk extends to a slightly larger disk with compact closure in its domain.
Its fibers there are finite by isolation, the map is open and orientation preserving with branching, and its spherical boundary speed is bounded.
The disk is a Jordan domain.
For three values, division by \(4\pi\) gives \(S(r)\le n+kL(r)\), with \(k\) uniform for the two fixed triples.
Area and length count multiplicity, whereas \(n\) may count distinct preimages in the open enlarged disk.

The Laplacian of \(\tfrac12\log(1+|f|^2)\) away from poles is \(2|f'|^2/(1+|f|^2)^2\).
Changing charts at poles and factoring common vanishing orders gives exactly (6), including a constant map or one identically zero component.
The squared boundary speed integrates in arclength to \(4\pi S'(r)\), so one may take \(C^2=8\pi^2k^2\) in (7).
When \(S(d)>n\), integrating the negative derivative of \(1/(S-n)\) gives \(\log(1+\eta)/C^2\le1/(S(d)-n)\).
Constant maps need no fiber count.

After cancellation, a preimage of \(0,\infty,1\) still forces a zero of a product or its difference.
For each row quotient the third value is \(-1\), so (7) from \(4E\) to \(6E\) and the common atoms in (6) cost only \(O(1+n_0(64E))\).
The disk formula in [G0345 v904, lines 206–217](../../claims/Yin_C_G0345_v904.md#area) applies with [Cherry and Eremenko, arXiv:math/0607743v2, §3, pp. 4–5, Theorems 3.1–3.2](https://arxiv.org/pdf/math/0607743v2#page=4).
Their \(2dd^c u\) is \(\Delta u/(2\pi)\) in measure notation.
The Green kernel is the harmonic extension minus the logarithm because the numerator has no interior zero and the boundary ratio has modulus one.
The chosen circle avoids the atoms and the remaining density is smooth.
On the inner quarter disk, \(|R^2-\bar w z|/R\le R+|z|<8d\).
Integrating the majorant over \(|z-w|<8d\) costs \(32\pi d^2\) per unit mass.

At a point of bounded combined loss both normalized row norms are at least \(\exp[-O(1+n_0(64E))]\).
Each row has two entries at least half its maximum by the triangle inequality, and its maximum is at least its two-entry norm divided by \(\sqrt2\).
Distinct indices across rows therefore give a cross-product of at least the product of those norms divided by eight.
The radius \(2d\) disk about the point lies inside the normalization circle since \(2+1/4<3\).
On \(E\) the distance is at most \(5d/4\), giving Jensen weight at least \(\log(8/5)\), against boundary log norm at most \(\log(2\sqrt2)\).
The common analytic normalization contributes only a harmonic term.
This proves (8) even with common zeros elsewhere.
Applying (7) to the other two maps gives precisely two determinant counts in (9).
Only the sum inequality is integrated, so a measurable choice of pair is unnecessary.

### Center, integration and exceptional sets (lines 243–403)

I checked (12) for the two constructions in the candidate.
In particular (11) must be available again after substitution, as it is for the row and cross-product quotients.
Each pair mean decreases weakly with \(s\) by subharmonicity and dominates \(\log|X_l(0)|\).
Its embedding average is nonnegative, even though a single mean can be negative.
The Euclidean log norm exceeds the log maximum by at most \(\tfrac12\log2\).
At zero (10) gives either equal constants or \(Y_l(0)=0\), so the averaged central term is at most \(\mathcal M_K(X_l)+\tfrac12\log2\).
Continuity at the center gives the limit of the inner circle means.
Thus Jensen with (6) gives (13), with positive weight \(t-s\) at \(t>s\).
The common atoms contribute at most \(Z_{X_l}(0)\), controlled after averaging by (4).

Under \(z\mapsto z^h\) each nonzero root has \(h\) distinct lifts at depth divided by \(h\), with unchanged individual multiplicity.
Both counting conventions therefore give the old weighted sums at \(hs\).
Circle means transform the same way, costs stay fixed and the orders scale by \(h\).
For each finite input the substituted vectors converge uniformly on the fixed inner disk to nonzero vectors, simultaneously for every embedding and pair.
One can therefore achieve both central requirements in line 310 with no uniform bound on \(h\).
For \(t\ge1/2\), the weight is at most \(2(t-1/4)\), so (13) costs at most two per pair there.
This yields (14) with the origin excluded.
Returning at depth \(s/h\) preserves \(Js\) and also transports the half-depth term exactly.

The exponential identifies one period with the punctured disk.
The largest lifted radius is \(64\eta t<t/8<\pi\), so neither a seam nor the origin duplicates a zero.
For \(h=\rho\eta\le1/8\), the possible centers at a point of depth \(v\) have area at most \(\pi h^2v^2/(1-h)^2\).
There \(t^{-2}\le(1+h)^2/v^2\) and \(3(1-h)/4\ge1/2\), giving (15).
For \(s\le v\le1/2\) the inner disk of centers of radius \(\eta v/(1+\eta)\) lies in \(3s/4<t<1\).
There \(t-3s/4\ge(v-s)/(1+\eta)\) and \(t^{-2}\ge(1-\eta)^2/v^2\), giving (16).
The factor \(\pi\eta^2t^2\) uses ordinary angular length.
All exchanged integrands are nonnegative, the relevant sets are measurable, and for each point the equality defining a moving boundary has planar measure zero.
The upper comparison at \(64\) is absolute and integrates the row counts to \(O(M)\) by (4), also on restricted sets.

Shallow centers have mass at most \(2\eta^{-2}\log(64/(3Js))\).
A deeper center with an \(X_l\) zero in \(4E_c\) charges its constant to a row zero in \(64E_c\).
For the rest, the [common denominator calculation](../../claims/Yin_C_G0147_v199.md#separation) applies after scaling the circle to radius one.
For an interior root \(\alpha\) the reflected squared modulus exceeds the original by \((1-|\alpha|^2)(1-|z|^2)\).
Exterior factors have harmonic logarithms, and circle factors have the integrable boundary limit given by the square-summable logarithm series.
Positivity of the Poisson kernel gives the common majorant even at shared boundary zeros.
Only the modulus estimate is needed for complex coefficients.
Dividing the bounded difference or second function by its vanishing power and taking the maximum principle on increasing subdisks gives (17), also for odd \(J\).

The mean of \(B_l\) is \(h_s(X_l,Y_l)-m_t(X_l)\).
The sum of its upper bounds, averaged over embeddings, is at most \(W(s)\) since the constant coefficients have nonzero integral norm.
The union bound and Markov therefore give the stated fraction without a field-degree factor.
With \(u=Jt/16\) its integrated cost is at most
\[
  2\eta^{-2}\int_1^{J/16}\min(1,W(s)/u)\,\frac{du}{u}
  \le 2\eta^{-2}(1+\log(2+W(s))).
\]
It vanishes for \(W(s)=0\).
On good disks \((1-4\eta)t>s\), and the losses are nonnegative harmonic on \(4E_c\).
The half-radius Poisson ratio is three, so division by \(x_l\) costs at most \(e^{3Jt/16}\) on \(2E_c\).
The remaining decay exponent is \((1-2\eta-1/16)/2-3/16=9/32-\eta>1/4\).
The Cauchy bound \(2e^{-Jt/4}/(\eta t)\) gives area at most \(4e^{-Jt/2}\) per pair on \(E_c\).
Its integral costs \(O_\eta(1)\) since \(Jt>16\).
Using (11) only off this good set proves (12) without multiplying the determinant term by \(C_\eta\).

### All orders and contraction (lines 405–472)

In the order \(12,13,23\) the minors are \(D,D,-D\), so each cross pair has at least one nonzero function.
At zero the two nonzero rows are proportional, and at most one coordinate vanishes in either row.
Dividing by a common nonvanishing coordinate \(i\) gives the negative of the ordered minor over \(L_iN_i\) for the difference in line 413.
Truncation at \(J\) thus gives equal orders, allowing unequal orders at or above \(J\) and infinity.

At or above \(J/2\) both rows have the same high coordinate \(j\).
The third target for the quotient of entries indexed by \(i,j\) is \(-1\) for the unordered pair \(12\) and \(1\) for \(13,23\).
The remaining entry is nonzero at zero.
Thus (7) needs only row zeros and (12) with \(\kappa=0\) closes by logarithmic absorption.
An identically zero high entry instead gives just \(m_{1/J}\) of the other entry, bounded above by its boundary mean.
Both high entries cannot be identically zero since the corresponding minor is nonzero.
The sum relation costs at most \(\log2\) per row to control its entire maximum, proving (5) for every pair.

Otherwise the shared orders give \(r_{ij}<J/2\), since at most one is positive.
Removing \(z^{r_{ij}}\) gives equal nonzero constants, difference order \(J-r_{ij}\), unchanged quotients and total pair cost \(2M\).
In (18) the multiplicity count of nonzero roots is unchanged by removal.
Solving (4) for that count adds \((J-r_{ij})s/2\le1/2\) and subtracts the mean log modulus of \(d_J\), a nonnegative mean.
The triangle inequality costs \(\log2\).
Averaging the three bounds supplies the divisor three.

More explicitly, with \(h=(1+\eta)\eta\), the coefficient on \(W(s/2)\) before absorption is bounded by
\[
 \frac23\frac{(1+\eta)^5(1+h)^2}{(1-\eta)^2(1-h)^3}.
\]
At \(\eta=1/1024\) this is at most \(\frac23(513/512)^7(512/511)^5<3/4\).
Absorbing \(W(s)/8\) leaves a coefficient below \(6/7\).
For each tuple the remainder is bounded by \((6/7)^kW(0)\to0\), and the geometric sum with linear cost \(k\log2\) is uniform.
Each averaged normalized pair is nonnegative, and restoring the monomial subtracts \(r_{ij}/J\).
This completes (5) including \(J=1\).

### Congruence, discrepancy and application (lines 474–530)

[Mazur and Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) applies with the integral companion matrix of \(P_{[a/p^{v_p(a)}]}\) and exponent parameter \(1+v_p(a)+j\) for \(0\le j<r\).
Triangularization retains multiplicities, and reversal preserves coefficientwise congruence.
I checked the [closed-walk proof](../../claims/Yin_C_G0345_v206.md#congruence) as well.
After taking nonnegative representatives, all based closed walks of length \(p^k\) except repetitions from length \(p^{k-1}\) have full rotation orbit.
Exterior powers supply every signed coefficient.
The [coefficient version](../../claims/Yin_C_G0911_v1.md#digits) also follows from [G0904 v244, lines 46–52](../../claims/Yin_C_G0904_v244.md#digits), since the coefficient map is \(c_i^p+pH_i(c)\) with integral \(H_i\), gaining one digit for each congruence modulo \(p^u\), \(u\ge1\), including at two.

Telescoping preserves the smallest modulus \(q\), and \(F_b(0)=1\) permits division in the integral series ring.
All terms of \(R\) below \(g\) with nonzero coefficient have index divisible by \(n\), so they cancel in \(R-R(\xi z)\).
The sign of \(C-E\) gives \(c_g(1-\xi^g)\) in (19).
[Bell, pp. 6–7, after Theorem 7](../../literature/pdf/Bel17--author-2017.pdf#page=6) identifies the primitive roots as the conjugates.
Thus \(g\) is common to all embeddings.
The nonzero algebraic integer \(1-\xi^g\) has geometric mean modulus at least one, so its arithmetic mean is at least one, exactly two at order two.
No lower bound uniform at a single embedding is needed.

I checked the first bound of [G0917 v5, (1), lines 10–51](../../claims/Yin_C_G0917_v5.md#coefficient) with \(F=E^\sigma(e^{-1/g}z)\), \(G=C^\sigma(e^{-1/g}z)\).
These are distinct complex polynomials of degree \(2\deg P\) and constant one.
In that proof the rational factors \(B_\gamma\) have boundary modulus \(|\gamma|\) for \(|\gamma|>1\).
With \(c=[z^g]\bigl(G-F\bigr)\), the germ \(zB_FB_G(\log(G/F))'\) has initial term \(gc z^g\).
Writing \(M'=m(F)+m(G)\), the two terms differentiating \(B_F,B_G\) together cost at most \(e^{M'}\) after division by \(g\), by the weights \(1-2j/g\) and Parseval.
The other weights \(1-j/g\) for \(0\le j<g\) come from convolution with \(|\sum_{j=0}^{g-1}e^{ijt}|^2/g\), nonnegative of mean one.
The positive Fourier coefficients of the boundary log difference are half the analytic coefficients, including circle roots by the \(L^2\) limit of the series with coefficients \(-w^k/k\).
Its absolute integral is \(2H-M'\), where \(H=h_{1/g}(C^\sigma,E^\sigma)\).
Thus \(e^{-M'}|c|\le1+4H-2M'\).
Now \(0\le M'\le2(a+b)\mu\) by constant terms, radial monotonicity and unit rotations.
The discrepancy loses exactly \(e^{-1}\), giving (20) after averaging.

Removing the common power of \(z\) preserves the costs, including zero forms, and makes both row vectors nonzero at zero.
Their determinant is \(UV(C-E)\), so two zero third entries are impossible.
With \(k=\operatorname{ord}_0(UV)\), \(J=g+k\ge g\) gives \(h_{1/g}\le h_{1/J}\).
Subtracting \(\mathbb E m_{1/J}(UV)\) costs at most \(k/J\le1\) by (4), even with shared factors on the circle.
The row cost is exactly \(2(a+b)\mu+2\mathcal M_K(U)+2\mathcal M_K(V)+\mathcal M_K(T_a)+\mathcal M_K(T_b)\).
This yields (3) with absolute constants, then (1) at \(n=2\).
The sum and difference forms are \(2A_j(z^2)\) and \(2zB_j(z^2)\).
Each nonzero form adds \(\log2\), and \(e^{-2(a+b)\mu}\ge e^{-2C}\) gives (2) under the same noninvariance hypothesis.

### Lehmer scope and sources (lines 532–559)

For \(0<m(F)<\log2\), removing zero roots and factoring leaves unit content and all nonconstant factors with leading and constant coefficients of modulus one.
At least one has positive measure.
In [G0231 v1, (17)–(19)](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent), a degree drop of index \(e>1\) gives a norm unit \(\gamma\).
The \(e\) extensions of each base embedding give equal moduli since the powers coincide.
Their product and the \(f\)-fold repetition of embeddings of \(\mathbb Q(\gamma)\) yield degree \(d/(ef)\) and positive log measure \(m(\alpha)/f\).
Strict degree decrease terminates the existence descent.
At the endpoint [Smyth 1971, p. 169, Theorem](../../literature/pdf/Smy71.pdf#page=1), also [Smyth 2008, §5.1, pp. 327–328, (15)](../../literature/pdf/Smy08.pdf#page=7), gives reciprocity because the unit is neither zero nor one and eventually \(e^\mu<\theta_0\), the real root of \(x^3-x-1\).
This does not require reciprocity to persist through arbitrary norm steps.

Without padding, the full powers reverse the minimal polynomials and preserve degree under further powering.
The constant one ensures a nonzero even part, and a zero odd part would force an opposite pair.
Eventually \(u\le a\mu<2u\), so the three measures lie in \([u,8u)\), with largest pair sum \(6a\mu<12u\).
The moduli for the pairs in increasing lexicographic order are \(2a,2a,4a\).
For each parity at most one index falls below half of \(2ac_{12u}-O_{12u}(1)\).
The union excludes at most two indices, proving (21) at one common index since \(a\ge u/\mu\).
The pair inequalities allow opposite exceptional parities at two prescribed indices.

A uniform bound on the smaller part across the window or the stated subsequential bound at all three indices would contradict (21).
A common pair of targets of total cost \(o(a)\) along a subsequence of every hypothetical shrinking family contradicts (1) since the left side is at least \(2ae^{-12u}\).
One arbitrary index with a small part would not contradict (21).
Line 557 describes loss of a guarantee when targets vary independently.
In general the two multipliers become \(U_aV_b\) and \(V_aU_b\), which agree for proportional choices.
Likewise \(q/N\) with \(p\nmid N\) illustrates the failure of archimedean control from localized divisibility.

I found no unresolved source or applicability issue at the scope used.
I accept the external statements above at statement and hypothesis depth, without a new full audit of their original proofs.
The radial estimates in [G0345 v904](../../claims/Yin_C_G0345_v904.md#height) and [v906](../../claims/Yin_C_G0345_v906.md#area) motivate the method.
Their restricted conclusions are unnecessary, as are the matching bound and later applications in G0917 v5.
There is no circular dependence on a gap or on the present estimate.
After my direct checks I compared the [disk calculation](Yin_R_G1503_v1.md#finding), [majorant](Yin_R_G1473_v1.md#finding), [coefficient bound](Yin_R_G1162_v1.md#finding), [matrix congruence](Yin_R_G0562_v206.md#uniform-radical-bound), [digit contraction](Yin_R_G0562_v1967.md#finding), [reduction](Yin_R_G1126_v1.md#finding) and [norm descent self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding).
My conclusion relies on the checked arguments at the specified interfaces, with no transfer of verdicts across versions.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v20.md#statement) | Full hypotheses, cost conventions, (1), both parts of (2) and their derivation. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0917_v20.md#rotations) | Uniform averaged (3), collisions, maximal bases, padding and invariant example. |
| [Finding](#finding) | [Two triples](../../claims/Yin_C_G0917_v20.md#determinant) | Jensen signs, integrality, nonzero rows and every minor in (4)–(5). |
| [Finding](#finding) | [Area](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), spherical normalization, Ahlfors hypotheses, constants, cancellation and poles. |
| [Finding](#finding) | [Local comparison](../../claims/Yin_C_G0917_v20.md#local) | (8)–(9), row potentials, disk selection, one pair free of determinant counts. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | (10)–(12) for both actual applications, costs and uniform constants. |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), common atoms, power substitution and return to the original depths. |
| [Finding](#finding) | [Disk averaging](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), both kernel bounds, measurability and averaged zero costs. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | (17), common denominator, bad fractions, Harnack and integrated derivative bound. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0917_v20.md#orders) | High, zero and low entries, (18), contraction and recovery of (5). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0917_v20.md#powers) | (19)–(20), first discrepancy, embeddings, monomial shifts and proof of (3). |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0917_v20.md#window) | Unit reduction, three dyadic pair bounds, common index in (21) and sufficient tests only. |
| [Finding](#finding) | [Disk kernel](../../claims/Yin_C_G0345_v904.md#area) | Lines 206–217, potential subtraction and area integral under the stated normalization. |
| [Finding](#finding) | [Boundary majorant](../../claims/Yin_C_G0147_v199.md#separation) | Lines 33–38, reflection and circle zeros extended to complex coefficients by disk scaling. |
| [Finding](#finding) | [Coefficient input](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1) with its proof for the two scaled complex polynomials. |
| [Finding](#finding) | [Powering and reduction](../../claims/Yin_C_G0911_v1.md#digits) | Lines 31–40 and 53–58, full power congruence and small-measure unit reduction. |
| [Finding](#finding) | [Matrix argument](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence at every prime and positive depth. |
| [Finding](#finding) | [Coefficient lift](../../claims/Yin_C_G0904_v244.md#digits) | Lines 46–52, integral symmetric coefficient contraction only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | (17)–(19), degree, unit and total-measure control in existence scope. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Probability integral and total logarithmic measure. |
| [Finding](#finding) | [Centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, (1.2) with the center removed as needed and boundary zeros allowed. |
| [Finding](#finding) | [Cyclotomic embeddings](../literature/Bel17/Yin_U001.md#bel17-u001) | Minimal polynomial and primitive conjugates for every order greater than one. |
| [Finding](#finding) | [Root product](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and the irreducible nonzero case of Kronecker's criterion. |
| [Finding](#finding) | [Nonreciprocal gap](../literature/Smy08/Yin_U002.md#smy08-u002) | Section 5.1, (15), at the descended unit. |
| [Finding](#finding) | [Primary theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict product threshold for reciprocity at the endpoint. |
