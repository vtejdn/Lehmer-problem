---
author: Yin
---
# Independent review of determinant tensors and packet recovery in C928 v13

<a id="finding"></a>
## Whole-proof finding

**The argument is valid at its stated scope.**
I found no unresolved mathematical premise in [C928 v13](../../claims/Yin_C_G0928_v13.md#statement), including (1)–(10), the one-line test and the order of choices.
The evidence supports adoption of the bound \(N_0(f,s,kC/\rho)\) on recoverable separated targets and its stated specializations.
The packet conclusion requires the specified coefficient functionals and projection.
This finding makes no Claim or Task decision.

At `2026-12-13T06:57` UTC I reached this finding for Yin as an independent Codex reviewer outside proof development, with no proposer discussion.
I inspected all 298 lines of the working candidate, SHA-256 `30BBAA329D6B06DEA4450C4E59EF7C71C05C847E3CE9A5462B251960871B23E9`.
I first examined the fixed statement and argument, the scalar and arithmetic proofs and the original packet definitions and equations.
I formed my findings before consulting the corresponding assessment decisions, review findings and source unit.
This is a mathematical review without proof-assistant verification.

### From matrices to one scalar pair

At each target the degree and order scales are \(CTP,\rho TP\), with \(P=p^{s-1}\), \(T\) integral and \(\rho T\ge2\).
A rational coordinate of a label goes through \(\mathbb Z_{(p)}\to W_s(\mathbb F_p)\), whereas the probes and scalar ratios reduce in \(\mathbb F_p\).
For a fixed prefix the finitely many denominators, required nonzero minors and scalar differences exclude only finitely many primes.
Even if rationality of the fixed \(I_a\) is read implicitly, it follows from (1) by inverting the two rational factors.
The symmetric algebra action is functorial by substitution, so \(\rho_t(A^{-1})\) inverts \(\rho_t(A)\).
There are \(\binom{t+k-1}{k-1}=D\) monomials, and a nonsingular target minor allows selection of \(D\) output rows at each good prime witnessing recovery.

In the alternating tensor before taking the power, the coefficient at ordered indices \(r_1,\ldots,r_k\) after applying \(A\) is \(\det(A_{r_u,v})_{u,v=1}^k\).
This vanishes for a repeated row and otherwise equals the signed determinant of \(A\).
Multiplication in each symmetric algebra gives (4) over the integers for all \(k\ge2,\ t\ge1\).
The only product giving \(e_1^t\otimes\cdots\otimes e_k^t\) uses the identity in every copy.
Its coefficient remains one even in characteristic two, when \(p\le k\), or when \(p\mid t!\).
For \(k=2\) choosing the reversed term \(j\) times gives \((-1)^j\binom tj\) at \((j,t-j)\) in the stated basis.
No division by a factorial or nonsingularity of a flattening is needed.
Determinant-one factors on either side leave the scalar unchanged.

Modulo increment monomials of weight \(>\rho TP\), right cancellation of the common \(B_j\) gives \(G_a\rho_t(A_{ja})=G_0\rho_t(A_{j0})\).
Tensoring over this quotient ring preserves equality, so (5) indeed yields
\[
 F_a\equiv(\lambda_{j0}/\lambda_{ja})F_0
 \quad\text{at }z_j .
\]
Here \(\lambda_{ja}=(\det A_{ja})^t\), irrespective of the dimension of the symmetric power.
At \(i\), \(G_0(z_i)\) has a left inverse, and tensoring that inverse shows \(G_0(z_i)^{\otimes k}\Omega_t\ne0\).
One coordinate works for all alternatives and labels at that prime.
Each summand in that coordinate has \(k\) polynomial factors of degree at most \(CTP\), giving degree at most \(kCTP\) with no loss of order.

The row \(v=(x^{a-1})_{1\le a<b}\) separates the target from its predecessors for rational \(x\) outside finitely many roots, including the case \(b=2\).
Fix it before varying \(p\).
Thus \(h=F_0\) has nonzero target value and \(g=\sum_{a>0}v_aF_a\) satisfies \(\operatorname{ind}_{z_j}(g-(v\eta_j)h)>\rho TP\) on the entire prefix.
The coordinate can change with \(p\) because the ratios remain fixed.
This meets [v12 (1)](../../claims/Yin_C_G0928_v12.md#statement) with \(A=kC\) and \(T_i=T\).
Its target-dependent ratios, scales and unbounded prime sets allow all the variations in v13.
For a fixed list with repetitions, selecting one successful occurrence per distinct tuple and keeping their order preserves the jets and restores the required separation.
Coincident labels with different ratios already prevent the later recovery at weight zero for large \(p\).

### Scope and constants of the scalar input

I checked the descent supplying [v12 (9)](../../claims/Yin_C_G0928_v12.md#recursion) at the scalar scope.
In [v4](../../claims/Yin_C_G0928_v4.md#witt) the ghost recursion gives joint homogeneity for addition, separate homogeneity for multiplication and the shift by one slot with Frobenius for multiplication by \(p\).
The unit has order \(p^s\), giving the asserted integer map, also at \(s=1\).
Associativity adds extraction weights, hence a derivative of weight \(w\) loses at most \(w\) in index.

For [projection](../../claims/Yin_C_G0928_v12.md#projection), the penultimate derivation has \(p\)-th iterate \(\partial_Y\).
A first dependence of its iterates through \(b=\deg_Y F<p\) would give a stable span containing \(b+1\) independent ordinary derivatives.
The shifted coefficient determinant stays nonzero by triangularity.
With degree and index bounds \(aP,\delta P\), the first \(\min(b+1,1+\lfloor\delta/4\rfloor)\) columns retain index at least \(\delta P/4\) for \(b/p\le\delta/2\).
This gives the update \(x\mapsto32x^2\) for \(x\ge\max(1,a/\delta)\), using \(b+1\le2a\) when the minimum is shorter.
After all \(l\) removals, the truncated increment basis costs at most \(l(P-1)\) in weight.
The power \(\lceil2l/\delta\rceil\) with the updated \(\delta\) therefore permits Frobenius extraction with at most a doubling of the ratio.
At length one \(\lceil lp/\delta\rceil\delta>l(p-1)\) gives the final degree bound \(\lceil lx+1\rceil\) for large \(p\).

In the notation of v12, monic division gives rank \(D\) and degree shifts \(|I|-|I'|\) cancelling in determinants.
The simple fibres keep \(\Delta\) invertible at all retained points.
The finite coefficient minor of a rational simple branch excludes every smaller-degree factor after reduction, so a class stays on one component for all sufficiently large primes.
The inverse Jacobian costs at most \(2DL+1\) by the two adjugates and the inverse symbol.
Solving Witt levels with the entrywise Frobenius twists gives \(C_j=dC_{j-1}+2DL+1\).
Taking Witt differences and using the invertible Jacobian at the translated base preserves minimum increment weights.
For \(c=d+2DL+1\) the recursive change in a dependent base coordinate costs at most \(c(2u-1)\) in positive order \(u\), since nonlinear terms use at least two increments.
Together with the reciprocal series for \(\Delta^{-1}\) this gives the derivative cost \(2cw\).

Clearing a representative of bound \(M\) by \(\Delta^{\lfloor M\rfloor}\) gives component norm degree at most \(e(2DL+1)\lfloor M\rfloor\) for component degree \(e\le D\).
The monic characteristic factors share the full degree bound according to their degrees, and splitting on the simple fibre includes the labelled branch with all other factors regular.
For \(M=C_{s-1}ATP\) the bound is below \(pP\) eventually.
Vanishing of the positive derivatives of \(g/h\) through \(P\) passes to its characteristic coefficients by translating a basis.
Descending in slot level \(j\), the pure orders through \(p^{s-1-j}\) force a reduced fraction in powers \(p^{s-j}\) of that slot, exceeding its individual degrees.
The coefficients are constant, and the rational branch forces any algebraic constant in the component to lie in \(\mathbb F_p\).

At the last target of a class, \(h\) is nonzero on the component by specialization.
A constant quotient equals the target ratio, forcing high index for \(h\) at each earlier point by separation.
Otherwise some \(h\partial^{[\alpha]}g-g\partial^{[\alpha]}h\) of positive derivative weight at most \(P\) is nonzero.
Indeed, if all vanished, formal division by \(h\,\tau_\Xi h\) in the generic field would make \(\tau_\Xi(g/h)-g/h\) zero through weight \(P\), forcing constancy.
Replacing \(g\) by \(g-\xi_{ij}h\) in this cross product preserves it and avoids division at earlier zeros of \(h\).
The remaining index exceeds \((\rho T-1)P\ge\rho TP/2\).
The expression bound is at most \((2C_{s-1}AT+2c)P\) in both cases.
The norm degree divided by \(\rho TP/2\) is therefore at most
\[
 D(2DL+1)(4C_{s-1}A/\rho+2c),
\]
since \(4c/(\rho T)\le2c\).
This verifies v12 (8), including the endpoint.
A full rational evaluation minor would survive reduction, so the exceptional equation of degree at most \(B_*\) descends to \(\mathbb Q\).
Multiplicity and the simple factor of a directional derivative give at most \(B_*^2\) groups.
On a generic line through a simple point, inverting the line parameter preserves primality or makes the factor a unit, and the omitted root at zero is simple and avoids \(\Delta\).
Avoiding the finitely many bad specializations gives distinct projections and full simple fibres over every new base root.
Hence each of at most \(D\) classes contributes one last target and at most \(B_*\) earlier points in dimension one, or at most \(B_*^2\) smaller problems of added degree at most \(B_*\) otherwise.
This gives exactly (9) starting from the empty cover, without intersecting prime sets.
The separate matrix span assertions of v12 are unnecessary.

### Powered probes and local minima

For [v2 (4)](../../claims/Yin_C_G0928_v2.md#probes) the dimensions are \(3(t+1)\) by \(t+1\).
The full powered coefficient list is integral for integral input, so its first maximal-denominator entry is the leading one.
Thus \(V_{ja}(e_2-e_1)=R_{ja}e_2\) and \(\det V_{ja}=R_{ja}\).
Testing on \((e_2-e_1)^t\), nonzero by its pure term, leaves \(G_a e_2^t\) multiplied by \((u_{ja}R_{ja})^t\).
Target rank again supplies a coordinate nonzero at the target for the zeroth alternative.
This gives the ratios \((u_{j0}R_{j0}/(u_{ja}R_{ja}))^t\) at cost \(CTP\).
The determinant method instead uses \(\det(u_{ja}V_{ja})=u_{ja}^2 R_{ja}\) and survives loss of this common line.

For \(\ell=2,3\) the coefficient operation raising all roots to the \(\ell\)-th power has components \(x_r^\ell+\ell Q_r(x)\) with integral \(Q_r\), by symmetric polynomials and reduction.
It fixes residues and improves congruence modulo \(\ell^u\) by one digit for \(u\ge1\), including \(\ell=2,u=1\) by binomial expansion.
Taking the negative next-to-leading coefficient in [C911 (3)](../../claims/Yin_C_G0911_v1.md#digits) at exponent \(\ell^{H_j-1}\) gives divisibility by \(\ell^{H_j}\).
The positive representative modulo \(\ell^{2H_j}\) gives \(H_j\le e_{j\ell}\le2H_j\), including the zero class at the upper endpoint.

Monicity and constant term one make all roots local units.
Each reduced root has degree \(r\le d\), so its order divides \(\ell^r-1\) and hence \(L_d\).
Without torsion every factor at \(s_aL_d\) is nonzero and the geometric quotient at \(s_aH_j\) reduces to \(H_j/L_d\), prime to both 2 and 3.
Taking the product with multiplicities proves (6) even at ramified primes, independently of any archimedean estimate.
The respective valuations of the determinant and line ratios for alternative \(\ell\) are
\[
 t(c_{\ell0}-c_{\ell\ell}-2e_{j\ell}),\qquad
 t(c_{\ell0}-c_{\ell\ell}-e_{j\ell}).
\]
Both strictly decrease since \(H_{j+1}\ge100m_*H_j>2H_j\) and \(t\) is common within the prefix.
This verifies (3) with last argument \(2C/\rho\) or \(C/\rho\), respectively, also for \(T=t\) in the allowed range.
For torsion the prime-to-\(\ell\) order survives reduction by the geometric sum test.
The two surviving parts have least common multiple the original order, so it divides \(L_d\).
Every \(R_{ja}\) then vanishes, and the nonzero image line has a one-dimensional symmetric power, precluding rank \(t+1\).
The [denominator test](../../claims/Yin_C_G0928_v2.md#denominator) supplies no step of this argument.

For (7), the disjoint coordinate embeddings and identity right factor let us read the entries of \(\rho_t(A_{ja})\) directly in the probe.
Taking the pure coefficient in (4) bounds \(|\lambda_{ja}|_v\) by the \(k\)-th power of the maximum entry norm at finite places and by \((k!)^t\) times that power at infinity, since there are at most \((k!)^t\) signed products before collecting terms.
Integrality of the probes therefore forces each nonzero rational \(\lambda_{ja}\) to be integral.
Taking minima and summing gives the lower endpoint \(k\zeta h_j-t\log(k!)\).
The product formula gives invariance under common scaling, and removing one minimum per place leaves only \(b-1\) possible positive contributions, each at most \(3kh_j+t\log(k!)\).
Thus the interval depends on the height bounds while \(H_j^-\) depends only on the tuple.
For \(h_j=tH'_j\) the displayed starting condition gives lower and upper estimates \(k\zeta h_j/2\) and \((b-1)k(3+\zeta/2)h_j\).
Thus \(H'_{j+1}/H'_j>2(b-1)(3+\zeta/2)/\zeta\) makes successive intervals disjoint.
The comparisons in [v16](../../claims/Yin_C_G0928_v16.md#square) and [v17](../../claims/Yin_C_G0928_v17.md#probe) concern dimensions of intersections of left kernels and are independent of this proof.

### What the actual decoder implies

I checked [Ope26l, OpenAI, 11 December 2026](../literature/Ope26l/readme.md) directly in the retained 82-page PDF.
The [sign encoding](../../literature/pdf/Ope26l.pdf#page=23) is additive over Witt vectors.
In [§§6.1–6.3, pp. 28–31](../../literature/pdf/Ope26l.pdf#page=28), step \(w\) retains slots \(0,\ldots,w-1\).
Left multiplication by \(\iota(y)\) changes just the central entry, since the last row of the increment is the last coordinate row.
The central step is \(s\), so no truncation occurs.
The packet is precisely the span of the stated coefficient tests through small weight \(aqP\) on the Carnot cutoff \(L_0qP\), \(L_0=4s^2\).
Every test defining \(\pi\) fits since \(saqP\le L_0qP\).
The inverse section has this image by Lemma 6.2, also seen here by ordering the tests by Carnot degree, since translation preserves the leading monomial and adds lower degrees.

The [box in (7.3)](../../literature/pdf/Ope26l.pdf#page=32) contains the identity.
In [Definition 8.1 and Proposition 8.3, pp. 37–40](../../literature/pdf/Ope26l.pdf#page=37), \(F^+_{ju,\delta}=F_{\iota(y_{ju})\delta}\), so all identity symbols give exactly the images in v13.
Equation (8.6) acts on the entire sum of products allowing at most \(\lfloor\beta n\rfloor\) arbitrary factors, including their projections in the target output.
It requires every mask tuple and all labels.
Restricting to this tuple and to prefix differences gives (8) after relabelling.
Here \(D\) is the probe column count, distinct from the source transport dimension.
The output coordinate count \(b_{\rm pkt}\) can vary with \(p\) since (9) selects only the constant coordinate and leaves exactly \(D\) rows.

In (9) the argument of the resulting matrix lies in \(k_p^R\).
Central evaluation kills all monomials involving a noncentral variable, leaving degree at most \(L_0qP/s\) per channel.
Witt-linear encoding by the fixed integer matrix preserves the slot homogeneities by addition and bihomogeneity with the multiplier fixed.
The tensor product therefore costs at most \(nL_0qP/s\), even with shared variables.
All these evaluations are formal polynomial vectors.

At \(z_j+\Xi\) the new central increment is exactly \((\mathcal A\Xi)_u\) by Witt additivity.
Setting all noncentral increments to zero selects actual packet generators.
Substitution cannot bring terms of greater weight into the cutoff, since the level \(r\) increment has minimum weight \(p^r\) or vanishes.
This uses the Witt increment itself, avoiding an order loss from ordinary slot differences.
In a product contributing through weight \(\beta anqP\), \(m>0\) factors above \(aqP\) would cost strictly more than \(maqP\), hence \(m<\beta n\).
This suffices at integral as well as fractional cutoffs, including \(\beta=1\) and \(\beta n<1\).
The coefficient is a sum of such products in \(\mathcal G_j\).
Applying (8) term by term kills each difference, and the constant test evaluates to one on every channel, giving \(GS_{i0}\equiv I_D\) through that same weight.
Only containment of the central generators in the section images is needed for this step.
Neither polarization nor a converse from scalar pairs to packets is used.

A two-label check isolates the limitation on abstract sections.
Take \(n=1,\ \beta=1/2,\ a=1/4,\ q=16,\ s=2\), two equal zero labels and probes \(S_{j0}x=(x,0)\), \(S_{j1}x=(0,jx)\) with \(x\in k_p^2,\ j=1,2,\ p>2\).
These have the form (1) with \(k=2,t=1\).
For abstract sections use a two-dimensional space with projection sending both basis vectors to one and section \(1\mapsto e_j\) at label \(j\).
There are no arbitrary channels.
For target \(i\) the decoder sending \(e_i\otimes(x,y)\) to \(x+y/i\) and killing the other basis summand satisfies the decoding equations.
But (2) at the second label would require the two column blocks of \(G(0)\) to satisfy \(G_0=G_1=2G_1\), contradicting rank.
This tests just the section and decoder conditions, without the other transport hypotheses of Definition 8.1.

### Parameter order and limits

With the source integers \(n\ge1,q\ge2\), the choice \(T=nq,\ C=L_0/s,\ \rho=\beta a\) meets the scalar threshold when \(\beta anq\ge2\).
Consequently (10) has last argument \(kL_0/(s\beta a)\).
For \(\gamma nq\le t\le2\gamma nq\), the upper degree estimate uses \(nq\le t/\gamma\) and the lower order estimate uses \(nq\ge t/(2\gamma)\).
The matrix parameter of the source remains \(t\).

The [choice after Theorem 2.1](../../literature/pdf/Ope26l.pdf#page=10) and [(8.7)–(8.10)](../../literature/pdf/Ope26l.pdf#page=39) permit fixing the packet constants and \(B\) before the digit parameter, denoted here by \(k_{\rm dig}\).
In particular \(a=\min(1,\rho_{\rm src}\gamma)/4,\ \beta=a/L_0\) are independent of \(n\).
The [v2 digit comparison](../../claims/Yin_C_G0928_v2.md#order) in its range \(\mu\le1/6\) gives \(f\le1+12(4k_{\rm dig}+1)\).
Indeed at \(t=1\) the entry bound \(e^{3.6H_j}\) is below the chosen base raised to \(4k_{\rm dig}\), and the starting height absorbs rounding.
The source heights \(5H_j/4\) preserve spacing.
The base \(\lceil e^{H_j/k_{\rm dig}}\rceil\) and its digits fit the cap \(e^{2(5H_j/4)/k_{\rm dig}}\) once \(H_1/k_{\rm dig}\ge\log 2\).
The size in the determinant argument stays \(k=2\).
After taking the finite maximum of (10) over allowed \(f\), one may choose a power of two \(Q\ge\max(2,1+12(4k_{\rm dig}+1))\) and enlarge \(n\) among multiples of \(Q^2\) with \(n\ge\log A_0\).
Then \(N=\lceil\exp(1000nB)\rceil\) can exceed this maximum.
The spacing and initial threshold may be increased in v2 (3) after fixing \(N,m_*\).
The list precedes sufficiently large \(q\), an allowed \(t\) and the rational transports, all fixed before \(p\).

For each such fixed separated list and choice of data, at least one target has no decoder satisfying (8) at any sufficiently large prime.
The failed index need not be common to different choices of the data.
There is no exclusion from this count alone below or at the bound.
The v12 helper example has degree \(\lfloor\rho TP\rfloor+1\le2\rho TP\) and target value one for \(h\) while its earlier jets vanish on the indicated hyperplane.
It illustrates only scalar success.
The exact subspace equations are independent of the rational transports with the packets held fixed.
In [§12, pp. 54–57](../../literature/pdf/Ope26l.pdf#page=54), (12.2) retains the discrepancy and (12.5) separates the tested target error from the difference error.
An approximate final test need not supply (8).
There is no uniform conclusion here for unbounded underlying size or arbitrary growing probes, and no resolution of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Dependency evidence and source completeness

The first 508 lines of [v12](../../claims/Yin_C_G0928_v12.md#decision-uniform-scalar-interpolation) and 357 lines of [v4](../../claims/Yin_C_G0928_v4.md#decision-bounded-rows-and-projection) reproduce the respective reviewed hashes in [R1679](Yin_R_G1679_v1.md#finding) and [R1674](Yin_R_G1674_v1.md#finding).
Their independent coverage agrees with the scalar uses above.
I also compared the [v2 decision](../../claims/Yin_C_G0928_v2.md#decision-powered-coefficient-probes) and [R1672](Yin_R_G1672_v1.md#finding).
The inspected v2 file has SHA-256 `68D2F05C853C7D34BEEC12D9F5244EB0BFA43A705B463BDC8C2C35560E90EFD5`.
Its first 340 lines through the proof do not reproduce the hash recorded in R1672.
I could not establish the historical byte difference and rely on my direct checks of the present passages for every v2 premise here.
This finding does not reassess the other results of v2 or the later uses of v13.

I found the source identifications adequate for this argument.
The [Witt conventions and jet model](../../literature/pdf/Ope26l.pdf#page=9) and [projection method](../../literature/pdf/Ope26l.pdf#page=15) agree with the uses in v4 and v12.
I used the source comparisons in R1679 for the elementary lift and norm constructions and in R1672 for the coefficient congruence at their recorded scopes.
The [source unit](../literature/Ope26l/Yin_U001.md#ope26l-u001) records limited coverage of §§3–8.
I checked the packet passages above directly, including the distinction between the forward construction and the necessary condition proved here.
No proof of the existence of transports or decoders, external obstruction theorem, tensor comparison theorem or full source audit is assumed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v13 statement](../../claims/Yin_C_G0928_v13.md#statement) | All hypotheses and conclusions (1)–(3), target dependence, arbitrarily large primes, repeated tuples and rank. |
| [Finding](#finding) | [v13 tensor](../../claims/Yin_C_G0928_v13.md#invariant) | Full proof of (4)–(5) over all characteristics and sizes, extraction, scalar interpolation and one-line alternative. |
| [Finding](#finding) | [v13 arithmetic](../../claims/Yin_C_G0928_v13.md#arithmetic) | (6), both ratio formulas at both primes, strict separation, torsion, measure and denominator limits. |
| [Finding](#finding) | [v13 heights](../../claims/Yin_C_G0928_v13.md#heights) | Both endpoints of (7), scale invariance, spacing constants and comparison scope. |
| [Finding](#finding) | [v13 packets](../../claims/Yin_C_G0928_v13.md#packets) | Actual identity-mask sections and projection, (8)–(10), shared increments, all weights, degree, target identity and both parameter scales. |
| [Finding](#finding) | [v13 scope](../../claims/Yin_C_G0928_v13.md#scope) | Source roles, choice order, length exclusion and limits for helpers, arbitrary probes and approximate tests. |
| [Finding](#finding) | [v12 statement](../../claims/Yin_C_G0928_v12.md#statement) | Scalar theorem (1), rational data, separate targets, repetitions and helper example. |
| [Finding](#finding) | [v12 projection](../../claims/Yin_C_G0928_v12.md#projection) | Pointwise degree bound (2) and all ratio updates. |
| [Finding](#finding) | [v12 cover](../../claims/Yin_C_G0928_v12.md#cover) | Monicity, degree shifts, full simple fibres and separating form in the scalar descent. |
| [Finding](#finding) | [v12 stability](../../claims/Yin_C_G0928_v12.md#stable) | Rational branch and component persistence for the selected labels. |
| [Finding](#finding) | [v12 field](../../claims/Yin_C_G0928_v12.md#field) | Field degree, localization and inverse Jacobian bound. |
| [Finding](#finding) | [v12 lift](../../claims/Yin_C_G0928_v12.md#lift) | Witt specialization, (4), translation and index preservation. |
| [Finding](#finding) | [v12 derivatives](../../claims/Yin_C_G0928_v12.md#derivatives) | Composition, branch evaluation and expression bounds (5)–(6). |
| [Finding](#finding) | [v12 norm](../../claims/Yin_C_G0928_v12.md#norm) | Component degree, order at a branch and quotient constancy under (7). |
| [Finding](#finding) | [v12 last target](../../claims/Yin_C_G0928_v12.md#one-target) | Both quotient cases, (8), order loss and descent to rational equations. |
| [Finding](#finding) | [v12 projection directions](../../claims/Yin_C_G0928_v12.md#next-cover) | Group count, simple roots and new fibres. |
| [Finding](#finding) | [v12 recursion](../../claims/Yin_C_G0928_v12.md#recursion) | Exact bound (9) with scalar cost \(kC\) or \(C\), prime thresholds and separate prime sets. |
| [Finding](#finding) | [v4 Witt laws](../../claims/Yin_C_G0928_v4.md#witt) | Integer map, formal slots, homogeneity and truncation. |
| [Finding](#finding) | [v4 derivatives](../../claims/Yin_C_G0928_v4.md#derivatives) | Strict jet convention, product and composition laws. |
| [Finding](#finding) | [v4 projection](../../claims/Yin_C_G0928_v4.md#projection) | Pointwise use of (5) in v12, including low determinant columns and Frobenius shortening. |
| [Finding](#finding) | [v4 constancy](../../claims/Yin_C_G0928_v4.md#span) | Rational slot descent only. |
| [Finding](#finding) | [v2 conventions](../../claims/Yin_C_G0928_v2.md#statement) | Full powers with multiplicity, reciprocity, traces and measure range for the comparison. |
| [Finding](#finding) | [v2 parameters](../../claims/Yin_C_G0928_v2.md#parameters) | Residue exponents, prime-to-six quotients and spacing in (3). |
| [Finding](#finding) | [v2 probes](../../claims/Yin_C_G0928_v2.md#probes) | Matrix and basis conventions, (4), positive representatives, disjoint supports and dimensions. |
| [Finding](#finding) | [v2 valuations](../../claims/Yin_C_G0928_v2.md#height) | Trace estimate (8) for integral inputs at every label. |
| [Finding](#finding) | [v2 size](../../claims/Yin_C_G0928_v2.md#archimedean) | Entry bound at power one for the digit choice. |
| [Finding](#finding) | [v2 torsion](../../claims/Yin_C_G0928_v2.md#torsion) | Rank dichotomy and valuation equality preceding the measure-dependent bound in (12). |
| [Finding](#finding) | [v2 order](../../claims/Yin_C_G0928_v2.md#order) | Digit bound and list, power and prime quantifiers for the source comparison. |
| [Finding](#finding) | [C911 congruence](../../claims/Yin_C_G0911_v1.md#digits) | (3) at the preceding prime power and the trace coefficient. |
| [Finding](#finding) | [C904 contraction](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient congruence without a simple-root requirement, including two. |
| [Finding](#finding) | [C910 residue degrees](../../claims/Yin_C_G0910_v8.md#finite-primes) | Residue exponent of a unit of degree at most \(d\) only. |
| [Finding](#finding) | [Ope26l inspection](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Recorded source scope and model, with the original packet and parameter passages checked directly above. |
