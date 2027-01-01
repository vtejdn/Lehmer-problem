---
author: Yin
---

# Independent review of interpolation on a Frobenius graph

## Finding

At 2027-01-01T17:40 UTC I independently reviewed the entire working version of [C1036 v3](../../claims/Yin_C_G1036_v3.md#statement) for Sheng Yin.
The SHA-256 digest of the complete file was `9791D452BF34E38AFC40A2BA549EA86BC5432D305DE3AAFC088A453D7879A416`.
I worked as an AI reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments before consulting the fixed input decisions, review findings and source inspections.
I received no proof-development discussion or author defense.

I find the argument for (1)–(7) valid at the stated scope, including the comparison at full width and the transposition in the final section.
The result is conditional on a sequence of strict records with positive total logarithmic measures tending to zero.
It gives an obstruction for an individual polynomial on one orbit.
The existence of such a sequence and the unrestricted gap question remain undecided by this argument.

### Records and orbit size

I checked the normalization against the common contract and the local inspections of Den09 and Hay59.
After removing the monomial at zero, Jensen's formula at radius one applies to a polynomial nonzero at the center.
The interior corrections cancel the negative logarithms in the constant term, and circle zeros give integrable logarithms with zero correction.
This leaves the leading coefficient and all positive root logarithms, including the empty sum for a constant.
The root formula is a deduction from the centered formula in Hay59 with the Haar normalization of Den09.

At bounded degree the coefficient bounds at multiplicative measure at most two give finiteness, so failure of a gap forces strict decreases with degrees tending to infinity.
At a strict decrease below two, the leading coefficient has modulus one, a zero root is impossible by strictness and the nonzero constant coefficient has modulus at most the multiplicative measure, hence exactly one.
Additivity and nonnegativity on integer factors force irreducibility.
Positive measure excludes torsion and the strict inequality \(e^\mu<\theta_0\) eventually permits Smy71 for the monic irreducible polynomial.
Thus inversion pairs the roots without fixed points.
For \(L=\mathbb Q(x^n)\) and \(K=\mathbb Q(x)\), the extensions of any embedding of \(L\) have a common modulus on \(x\).
Consequently \(\gamma=N_{K/L}x\) satisfies \(\mu=[L:\mathbb Q(\gamma)]m(\gamma)\).
A proper \(L\) would give a lower-degree integral unit of positive measure at most \(\mu\), even when the multiplicity is one.
This proves degree preservation for every \(n\ge1\) on each record in range.

A torsion quotient would identify two conjugates after powering.
A torsion product forces the second root to equal the inverse of the first by the same test.
Thus C345 v270 applies with \(M=1\), compressed degree \(d\) and \(d/2\) labels.
I checked the exponent in C345 v264 using AD99, Theorem 1.6, with both absolute heights equal to \(\mu/d\).
Two distinct labels give independent representatives since equal positive heights would force equal absolute exponents in a dependence, making a quotient or product torsion.
Inside a block their joint degree is at most \(2db\) and at most \(d^2\).
The rank-two exponent is \(2(3(3!)^2-2)=212\), giving the claimed lower scale for \(b\).

I used the reviewed primitive alternatives of v268 and the separate exclusion in v269 at this same bounded-measure scope.
In v270 the block kernel projects with index at most \(u!\) for \(u\) blocks, so \(b!/2>u!\) forces each projection to contain \(A_b\).
The derived group projects onto every factor.
In the subdirect induction a trivial last kernel identifies the last factor with a single earlier simple factor since the factor images commute and are normal.
The recovery of letters from three-cycle supports for \(b\ge9\) identifies point stabilizers across any linked factors.
Equality of stabilizers would then give a block of size between two and \(u\), below the uniform lower bound.
This checks the use of independent alternating actions.
I relied on the fixed reviews of the primitive classification and classical exclusion without rederiving those results.

In C926's stabilizer argument the row here is the fiber of the orbit above \(i\), hence invariant under the stabilizer of \(x_i\).
A lifted three-cycle avoiding the first label has square fixing \(x_i\) and inducing the inverse cycle.
As the cycle varies, these squares reach at least \(b-1\) different second labels even in the same block.
The argument uses no fixed-prime restriction from the later row estimate of C926.
Transitivity and counting \(dm\) pairs give multiplicity \(m\) in each projection.

### The local condition and the prime weights

For the chosen place, Tags 09EC and 09ED apply to \(\mathbb Z_{(p)}\) and the finite Galois splitting field with separable finite residue extension.
Surjectivity supplies a lift of residue Frobenius.
The nonzero discriminant modulo \(p\) distinguishes every root, so the resulting permutation is exactly \(\pi_p\).
Acting on \((i,\pi_p(i))\) gives \((\pi_p(i),\pi_p^2(i))\) in the same orbit.
Finiteness gives \(\pi_p(I_p)=I_p\), and irreducibility of each residue factor makes its roots one complete cycle.

In the complete free algebra \(B\), a residue inverse lifts by the geometric series and the Newton correction squares the error ideal.
For two lifts of the same simple residue root, the divided difference reduces to the invertible derivative, giving uniqueness even in this product algebra.
The lifted idempotents are orthogonal by uniqueness at zero and sum to one by uniqueness at one.
Each summand is separated and has no \(p\)-torsion.
Successive residue expansions span it over \(\mathbb Z_p\), and cancelling a common power of \(p\) proves independence of a lifted residue basis.
Its rank is \(f_g\).
Every nonzero element is \(p^t\) times a unit since the residue ring is a field.
Evaluation at a root reducing into \(g\) maps the corresponding idempotent to one and its units to integral elements with integral inverses.
The valuation therefore equals \(t\) at every root in the cycle, with zero belonging to every power ideal.

Squarefreeness makes the derivative invertible at \(\bar\xi^p\).
The lift defines an automorphism by its invertible reduction and fixes the lifted idempotents.
Evaluating the lift picks the unique root reducing to \(\bar x_i^p\), and the difference from \(\xi^p\) belongs to \(pB\).
This gives \(v_p(x_{\pi_p(i)}-x_i^p)\ge1\) in (8).
At precision \(s\) the exact lift gives the component condition, even when replacing that lift by the ordinary \(p\)-th power would lose precision.

With \(n=\lfloor u/2\rfloor\) the central binomial lower bound is \(u\log 2-O(\log u)\) on the logarithmic scale.
The factorial floor differences are at most one, and powers of exponent at least two cost \(O(\sqrt u\log^2 u)\).
The dyadic upper estimate gives \(\vartheta(d)=O(d)\).
Squaring the product of the Vandermonde row bounds gives exactly the discriminant estimate of Smy08 (33).
Its logarithm bounds the total weight of the excluded prime divisors since the discriminant is a nonzero integer.
The remaining constant \(8\log 2-1\) exceeds four.

The fixed and inverse matches contribute at least one each to the valuations of the respective nonzero norms of \(x^{p-1}-1\) and \(x^{p+1}-1\) by (8) and the unit condition.
The logarithms of the absolute norms sum to at most \(2d\log 2+2p\mu\), giving the uniform bound \(e_p/d\le 2\log 2/\log d+16\mu\).
Each good prime contributes \(d-e_p\) pairs exactly once across the allowed orbits.
Averaging with \(m_{\mathcal O}/(d-2)\) thus gives the lower bound in (2) for the maximizing weight.
The bound \(|I_p|\le d\) and eventually \(\log p\le2\log d\) give \(w_p\le W/m\), uniformly in \(s\).

### Nonvanishing and the shared determinant

The two powered coordinates generate the same pair field since each retains its original degree.
Restriction of splitting-field automorphisms identifies the embeddings of this field with the \(dm\) ordered pairs.
One zero would give \(m\) distinct powered second roots at the same first coordinate.
Since \(k-1<m\), all coefficients would vanish there, impossible for a nonzero coefficient of degree below \(d\).
This also proves that each vector \(u(F)\) used in the spans is nonzero.
The absolute pair norm is a positive integer.
The matched factors in (9) are distinct positions in its product and the other valuations are nonnegative.
Truncating each matched valuation at \(s\) and summing over rational primes bounds the total by \(\log R(F)/(dm)\) in the chosen normalization.
Each complex marginal occurs \(m\) times, giving the cost \(D\mu/d\) in (10) and hence (4).

Fix \(\epsilon\) and take the record late enough that \(D\mu/d\le\epsilon W/4\).
The height cutoff \(H=(1-\epsilon)W\) now forces (11) for every survivor.
The bounded integer coefficient sets are finite and nested.
Extending bases backwards from the last space, including an empty last basis, keeps the actual polynomials from each later set.
At a step of unchanged dimension every retained polynomial therefore satisfies the newly imposed congruence.
Uniqueness in the initial basis forces coefficients outside this retained set to vanish in the expansion of the witness.
One nonsingular minor of the initial rows clears every expansion by the adjugate over \(\mathbb Z[x]\).
The equality already holds in all \(k\) coordinates, so clearing on the chosen columns yields the full polynomial identity (13).

After applying \(\sigma_i\) and then substituting \(x_{\pi_{p_t}(i)}^c\), every term on the right of (13) has valuation at least \(s\) for \(i\in I_{p_t}\).
Integrality gives the positive-part bound on \(v_{p_t}(\sigma_i\Delta)\) and a nonnegative contribution elsewhere.
The determinant norm counts the \(d\) first embeddings once each.
The factor \(dm\) in (14) undoes the normalization of the deficit.
All these steps use distinct primes and the same nonzero integer \(|N_{K/\mathbb Q}\Delta|\).
The sum of absolute entries in each restricted row is at most \(e^H\max(1,|x_i|)^{a(d-1)}\) since the coefficient budget covers the whole polynomial.
The logarithmic norm bound divided by \(dm\) is at most \((r/m)(H+a(d-1)\mu/d)\le kW/m\).
Thus the steps preserving dimension cost at most \(4kW/(\epsilon m)\).
At most \(k\) drops cost at most \(kW/m\) altogether, proving (16) also when the final space vanishes.

### Selection, probability and index

A survivor has zero deficit on selected primes and total deficit at least \(3\epsilon W/4\).
The total weight \(W>0\) forces a new prime meeting (12) with positive weight.
This process terminates since a survivor after all primes would contradict (11).
The use of a closed height cutoff gives the strict inequality in (5).

While the random procedure continues, the unrevealed deficit exceeds \(\epsilon W/2\), so a qualifying prime can be selected using only revealed information.
Its bit remains fair and only retained primes change the constraints.
Deleting the zero-bit steps leaves a chain covered by (16) for each history.
For \(t=mw_p/W\in[0,1]\), convexity bounds the conditional multiplier \((e^{t/4}+e^{-3t/4})/2\) by one since the endpoint at one is below \((4/3+4/7)/2<1\).
Freezing \(Z=\exp((m/W)(U/4-A))\) at stopping gives final expectation at most one by finite iteration.
Survival on all retained primes implies survival at every earlier stage and hence \(U\ge\epsilon W/4\) at stopping.
The width restriction gives \(A\le\epsilon W/32\) by (16), so \(U/4-A\ge\epsilon W/32\).
On that event \(Z\ge\exp(\epsilon m/32)\), so the expectation bound proves (6) even when the surviving polynomial is selected after all bits are known.

For \(a=c=1\) the selected residue components have total rank \(\sum_g f_g=|I_p|\) over \(\mathbb Z_p\) before reduction modulo \(p^s\).
The evaluation map reaches every local tuple using only the coefficients of \(A_0\) by filling the other components with zeros and using the power basis.
Simultaneous lifting of each coefficient modulo the coprime \(p^s\) gives surjectivity onto the entire product.
The kernel is \(\Lambda_T\) with zero included, so the index is \(\prod_{p\in T}p^{s|I_p|}\), equal to one for empty conditions.
With \(N=dk\) and this index \(J\), the integer box with side coordinates from zero to \(\lfloor J^{1/N}\rfloor\) has more than \(J\) points even at a perfect power.
A nonzero difference in one coset has length at most \(NJ^{1/N}\), and \((\log J)/N=(m/k)W(T)\).
This gives (7) for every \(1\le k\le m\).

At \(k=m\), (4) gives the lower estimate with \(D=d+m-2\), and \(\log(dm)\le2\log d\le W/2\) gives the asserted upper estimate.
Thus \(W(T)=o(W)\) precludes the forcing conclusion for fixed \(\epsilon<1/2\) at full width.
Equation (5) permits weight \(o(W)\) for \(k=o(m)\).
The estimates allow growing common precision.
Transposition sends the selected first indices to \(\pi_p(I_p)=I_p\) on the inverse graph and exchanges the variables with their restrictions.
The argument supplies neither a construction of small inverse representatives nor an upper bound for the signed integral.

### Source scope

I found the cited mathematical inputs adequately identified and applicable at the scopes below.
I used the local source inspections for the stated editions and checked the specializations in the candidate.
The local Stacks Project inspection covers the short proof of Tag 09ED and leaves the proofs of its cited prerequisites outside that inspection.
R519 records a self-review of C241, and I checked the lifting and evaluation argument independently here.
The counting and norm arguments in C1030 v4 provide context only.
This review includes no fresh inspection of the original publications, recursive verification of the full classification proofs or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1036 v3 context](../../claims/Yin_C_G1036_v3.md#origin) | The coefficient count and single norm motivate the test. |
| [Finding](#finding) | [C1036 v3 statement](../../claims/Yin_C_G1036_v3.md#statement) | I checked (1)–(7), the quantifiers on the parameters, the order of the choices and the two width regimes. |
| [Finding](#finding) | [Pair orbits](../../claims/Yin_C_G1036_v3.md#pairs) | I checked the record hypotheses, the label action, the two projections and the lower bound on each fiber. |
| [Finding](#finding) | [Local algebra](../../claims/Yin_C_G1036_v3.md#local) | I checked the residue permutation, cycle selection, lifted idempotents, component valuations and both conclusions of (8). |
| [Finding](#finding) | [Prime weights](../../claims/Yin_C_G1036_v3.md#primes) | I checked the prime sum, both omitted types of pairs, the weighted average and the largest single weight. |
| [Finding](#finding) | [Pair norm](../../claims/Yin_C_G1036_v3.md#norm) | I checked nonvanishing throughout the powered orbit, the integral norm, truncation in (9) and the two marginal sums in (10). |
| [Finding](#finding) | [Shared determinant](../../claims/Yin_C_G1036_v3.md#minor) | I checked (11)–(16), including every change of dimension and the integral identity at all matched embeddings. |
| [Finding](#finding) | [Subset choice](../../claims/Yin_C_G1036_v3.md#selection) | I checked existence of a new positive weight, termination and the strict conclusion in (5). |
| [Finding](#finding) | [Random retention](../../claims/Yin_C_G1036_v3.md#probability) | I checked the history used to choose a prime, the retained chain, stopping and the exponent in (6). |
| [Finding](#finding) | [Coefficient lattice](../../claims/Yin_C_G1036_v3.md#index) | I checked simultaneous surjectivity, the exact index, the coefficient box and both estimates at full width. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1036_v3.md#limits) | I checked the comparison for fixed epsilon below one half, growing precision and the transposed graph. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | The unrestricted domain and total logarithmic measure fix the context of the record reduction. |
| [Finding](#finding) | [C1030 v4 counting](../../claims/Yin_C_G1030_v4.md#index) | The coset count is a comparison only. |
| [Finding](#finding) | [C1030 v4 norm](../../claims/Yin_C_G1030_v4.md#norm) | The earlier use of one norm for several positions is motivation only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded Haar convention and natural logarithms for arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 derivation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction for a polynomial with its leading coefficient and all root multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded boundary argument for (1.2) in the TIFR electronic edition, Part I, §1.2, pp. 3–4. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict degree descent, reciprocity and preservation of every positive power degree. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the recorded strict threshold from published p. 169 in the monic irreducible case. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I confirmed the scope of the recorded inspection of printed pp. 169–175. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the relative norm and the embedding multiplicity in (17)–(19) as used in the record argument. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I compared the C231 self-review at the norm descent only. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared the review of C933 v35 at the strict record and power argument. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I used (1) at measure ceiling one and compressed degree equal to the original degree. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the passage from natural block actions to independent factors in the label image. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked singleton compression and the identification of labels with inverse pairs. |
| [Finding](#finding) | [C345 v264 block bound](../../claims/Yin_C_G0345_v264.md#block) | I checked (2) for independent roots on distinct labels of the same block. |
| [Finding](#finding) | [AD99 U001](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the audited statement of the published Theorem 1.6 at rank two with absolute joint degree. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | I matched the two alternatives for the primitive action on a minimal block. |
| [Finding](#finding) | [C345 v268 diagonal factors](../../claims/Yin_C_G0345_v268.md#normal) | I checked the induction for a subgroup projecting onto all simple factors. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#statement) | I matched the exclusion of all three classical subspace cases at the same measure ceiling. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | I checked the recorded coverage of the label definition and the two-height estimate. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | I used the reviewed primitive alternatives at the stated uniform scope. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | I used the separate review of the classical exclusion, including the linear pairs and the even-characteristic cases. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I matched the partition proof and the dependence on the separate classical exclusion. |
| [Finding](#finding) | [C926 v29](../../claims/Yin_C_G0926_v29.md#blocks) | I checked the square of a lifted three-cycle for the stabilizer of the first root. |
| [Finding](#finding) | [R1826 v1](Yin_R_G1826_v1.md#finding) | I compared the block argument for an invariant row with its two possible block positions. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the recorded statements of Stacks Project Tags 09EC and 09ED from the snapshots of 15 October 2026 at the chosen place of the splitting field. |
| [Finding](#finding) | [C241 v1](../../claims/Yin_C_G0241_v1.md#direct-etale-frobenius-lift) | I checked lifting at squarefree reduction and the Frobenius automorphism on each factor. |
| [Finding](#finding) | [R519 v1](Yin_R_G0519_v1.md#current-prime-repetition-finding) | I verified the cited self-review covers the local decomposition and lift in C241 v1. |
| [Finding](#finding) | [C219 v9](../../claims/Yin_C_G0219_v9.md#selection) | I checked the elementary binomial and dyadic estimates in the opening paragraph. |
| [Finding](#finding) | [R1457 v1](Yin_R_G1457_v1.md#finding) | I compared the coverage of the prime estimates in C219 v9. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the audited polynomial discriminant inequality from arXiv v2, §9, (33), against the direct row bound. |
