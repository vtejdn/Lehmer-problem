---
author: Yin
---

# Independent review of short integer presentations from complete pullbacks

## Finding

I found no mathematical gap in either theorem of [C345 v993](../../claims/Yin_C_G0345_v993.md#statement), the common criterion or the converse estimate in the final section.
Theorem 1 allows removal of the full integer content and gives a length bound depending only on \(M_0,M\).
Theorem 2 gives the bound after one integer translation, with both the length bound and the threshold for the distinct root count depending only on \(M\).
In both assertions the short pair can have a common polynomial factor, and the conclusions impose no bound on its exponents.

Sheng Yin is the record author.
I completed this review at 2026-12-27T14:43 UTC as a delegated AI reviewer in a fresh isolated context with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0345_v993.md` with SHA-256 `3E599687AA211F5A4FB14CBAD1CCEEF66D8B5C4F2368D6844CF16597BDCA6AA0`.
I formed my initial findings from the candidate and the relevant mathematical arguments in the fixed Claims with assessment histories and selectors withheld.
I then checked the applicable input decisions, review passages and source records.
No development dialogue, defense or earlier judgment on this candidate entered my review.

### Normalization and common factors

Applying the circle formula to \(G(rz)\) contributes \(\deg(G)\log r\) from dilation of the leading coefficient and replaces each root by \(\beta/r\).
This gives exactly the sum of \(\log\max(r,|\beta|)\) in the statement, with multiplicity.
In particular an initial monomial of order \(j\) costs \(js\) at \(r=e^{-s}\) in a lower bound from the first nonzero coefficient.
A circle zero has locally integrable logarithm.

Coprimality over \(\mathbb Q\) rules out a common complex zero by the polynomial Bézout identity.
It also gives \(U\mid A\) and \(V\mid B\) over \(\mathbb Q\) from \(AV=BU\), with the same multiplier \(C\).
At any prime dividing the least denominator \(t\) of \(C\), the reduction of \(tC\) is nonzero and joint primitivity gives a nonzero reduction of at least one row.
Their product would be zero since \(tA,tB\) both reduce to zero.
Thus \(C\) is integral even when either row separately has content greater than one.
The substitution \(U\mapsto U-aV\) is invertible over the integers and preserves these hypotheses.
The joint height of the multiplied pair equals the original joint height plus \(m(C)\ge0\), including when the multiplier vanishes at points of the circle.
This proves the height assertion in (2).
For the converse after (1), the measure of \(B^dP(A/B)\) equals \(m(T_0)+\log c+d\,m(C)\).
Bounding each factor by \(L\max(1,|y_i|)\) gives the claimed upper bound \(d\log L+m(P)\) for \(m(T_0)\).

The maximum \(\mathcal M\) is positive and continuous.
Jensen on a row attaining \(\mathcal M(0)\) gives \(H(s)\ge\log\mathcal M(0)\ge0\).
The phase average of \(\log|U-\xi V|\) is \(\log\mathcal M\), including at zeros of a single row.
On fixed circles the positive part is bounded and this average is continuous, so the negative part has finite double integral.
Nonconstancy excludes a zero polynomial at any phase.
Interchanging the integrals and using the root formula proves monotonicity in the stated direction even for nonunit \(U_0\).
Continuity holds also at \(s=0\).

### The primitive pullback

Signed powers in both orientations have length two.
If \(U_0=0\), reversal and division by \(P(0)=\pm1\) preserve monicity, irreducibility, integrality and measure, and change \(T\) only by a sign after the row swap.
Applying the root formula to \(P\) and its reversal, both with leading coefficient of modulus one, bounds all root moduli between \(e^{-M_0}\) and \(e^{M_0}\).
For \(d\ge2\) no root is rational, so each constant \(U_0-y_iV_0\) is nonzero, including when \(V_0=0\).
Their product is the nonzero integer \(T(0)\), giving exactly the sum condition in (3).

I checked (2) of v919 using the first nonparallel coefficient at \(b\).
For a valuation over \(\ell\) normalized by \(v_\ell(\ell)=1\), let \(t_i\) be the minimum valuation of the coefficients of \(P_i\).
Monicity gives \(t_i\ge0\), and dividing each factor by a coefficient of minimal valuation leaves nonzero reductions whose product is nonzero.
Thus \(\sum_i t_i=v_\ell(c)\), with no extension degree factor.
Elimination using \(V_0,V_b\) gives \(t_i\le v_\ell(\Delta)\).
If some minimum is positive, joint primitivity forces a unit coefficient of \(V\), so subtraction there gives \(v_\ell(y_i-y_j)\ge\min(t_i,t_j)\).
For the count \(q_\ell(u)\) of depths at least \(u\), integration over \(0<u\le v_\ell(\Delta)\) with weight \(\log\ell\) gives total mass \(\log|\Delta|\) across primes.
The integral of \(q_\ell\) is \(\log c\) after summation, and that of \(q_\ell(q_\ell-1)\) is at most \(\log|\operatorname{disc}P|\) by ordered pairs.
Cauchy–Schwarz applied to \(q_\ell\le1+\sqrt{q_\ell(q_\ell-1)}\) gives both terms of the content bound, including fractional depths and the empty case \(|\Delta|=1\).

Hadamard's inequality on the Vandermonde rows gives \(\log|\operatorname{disc}P|\le d\log d+2(d-1)M_0\) after squaring.
The first coefficient of \(U_0V-V_0U\) gives \(\log|\Delta|-bs\le\log2+2H(s)\).
Hence for \(bs\le1\) the two content terms divided by \(d\) cost respectively
\[
 O((1+H(s))/d),\qquad O_{M_0}\big(\sqrt{(1+H(s))\log(2d)/d}\big).
\]
This proves (5) at \(b\) independently of the later order used for a different estimate in v919.

I checked the range of v919 (8) through v113 (4) and v108 (4).
Reflection and smoothing at \(\rho=e^{-1/d}\) cost \(d-1\) on ordered unequal pairs and at most \(d\log d\) on the diagonal, in addition to the radial term \(2(d-1)m(P)\) and the nonpositive term \(-\log|\operatorname{disc}P|\).
The angular argument applies to every monic irreducible unit polynomial, including torsion inputs.
With \(\epsilon=d^{-1/2}\) and \(\tau=d^{-1/4}\), Cauchy–Schwarz on the reflected series costs \(O_{M_0}(\sqrt d\log(2d))\) since \(1-(1-\epsilon)/\rho\gg\epsilon\) for large \(d\).
Replacing reflected powers by phases costs at most \(2M_0/\epsilon\) in the logarithmic series.
The radial deletion costs at most \(2M_0/\epsilon\) indices and the triangular test of half-width \(2\pi\tau\le1\) bounds the angular deletion by \(O_{M_0}(d^{3/4})\) uniformly in its center.
For the unit phases \(u_i=y_i/|y_i|\) in the chart \(|V|>|U|\), the identity \(|U/V-u_i|=|1-\overline{U/V}u_i|\) uses \(|u_i|=1\).
The retained smoothed distances are at least \(\tau\), so the \(O(\epsilon)\) perturbation costs \(O(\epsilon/\tau)\) per logarithm, and discarding a smoothed logarithm costs at most \(\log2\).
These estimates give the stated retained sum even at \(M_0=0\).
Bounding all deleted deficits by the pointwise maximum before integrating avoids any choice of a measurable subset.
Since \(m_{e^{-s}}(T)\le m(T_0)+\log c\), (4) follows with \(p=d,\ B_0=M\) and \(C_0\) depending only on \(M_0\).

### The translation for a general monic source

Every original fiber has constant coefficient one, so even a constant fiber has nonnegative measure.
The full multiplicities in \(F\) therefore give \(\sum_{\mathcal Y}\mu_y\le Mn\) on the distinct set.
Its monic product is integral by Galois invariance and integrality of the roots.
The discriminant inequality applies to this entire set before any restriction.

I checked that v991 (9) holds for each triple on its own.
For the two diameter fibers \(X,Y\) and third fiber \(Z\), write \(D'\) for the diameter, \(\delta\) for the minimum separation, \(L'=\max(|X|,|Y|)\) and \(W\) for the sum of their three measures.
Interpolation gives \(|Z|\le2L'\) and bounds the middle modulus below by \(\delta L'/(2D')\).
Pairing the smallest modulus with an endpoint at distance at least \(D'/2\) bounds the endpoint determinant by four times that smallest modulus times \(L'\) times the largest logarithmic derivative difference.
Its initial coefficient has modulus \(D'b|V_b|\), where \(|V_b|\ge1\) and \(b=\operatorname{ord}_0 V\).
Thus the radial Jensen bound cancels \(\log(D'b)\) in the product estimate.
The pairs satisfy v991 (8) with constant terms one and majorant \(2L'\).
Averaging and iterating with \(\log(1+h)\le h/2+O(1)\) bounds the joint height of \(X,Y\) at depth \(1/b\) by \(O(1+W+\log^-\delta)\).
At this depth the coefficient of order \(b\) in the dilated quotient \(Y/X\) is the first after the constant and has modulus \(D'|V_b|/e\).
In v991 (5) with weight one the earlier log coefficients vanish, the reflected factor term is bounded by Parseval and the Fejér mean has norm at most the exponential of the sum of the two dilated measures.
The mean of the absolute log modulus of the ratio is at most twice the joint height.
Hence (6) there gives the bound used in v993 with exponential \(e^W\), for either initial sign and with no smallness condition on \(W\).

At least \(n/2\) labels have \(\mu_y\le2M+1\).
For a label outside both unit disks at the diameter endpoints of this set, the triple has minimum separation at least \(\min(1,D)\).
Taking logs of the triple bound costs \(O_M(1+\mu_y+\log(1+\log^-D))\) for that label.
Inside either disk the bound \(1+D\) on distance to the first endpoint suffices.
Summing through that endpoint uses \(O(n\sum_y\mu_y)\) for the measure terms, giving (7) for all ordered pairs.
For \(D<1\), a positive fraction of the pairs contributes at least \(\log^-D\) each, which bounds \(\log^-D\) by comparison with \(1+\log(1+\log^-D)\).
For large \(D\) the triple estimate on the low measure set forces each third label within \(e^{-c_MD}\) of an endpoint.
If this set has size \(q\ge4\), the two disks contain at least \(q^2/2-q\ge q^2/4\) ordered distinct pairs within disks.
Their cost grows linearly in \(D\) per pair while (7) allows only \(O_M(1+\log D)\) on average.
Thus the constants controlling (7) are uniform.

The row sum cutoff removes at most \(n/4\) labels, giving \(p\ge n/4\) and \(4C_M n\le16C_Mp\).
Conjugation preserves the low measure set, so \(|\Im u|\le D/2\) before the cutoff.
The floor in the translation leaves \(D+1\le\Re u-a<D+2\), giving both bounds on the translated labels in (8).
The translated fibers have the same measures and constant terms.
For \(|V|\le\mathcal M/(2Y)\) the triangle inequality gives \(|P_i|\ge\mathcal M/2\).
Otherwise a nearest label leaves every other ratio \(|P_j|/\mathcal M\) at least \(|y_j-y_i|/(4Y)\).
The one remaining deficit costs at most \(E(s)/p\) after averaging, so (4) follows with fixed constants depending only on \(M\).

### The simultaneous derivative estimates

At the common auxiliary radius in (10), the identity for the absolute difference of real logarithms and the two Jensen sums both give the bound \(2B_s-h_U-h_i\).
The sum of these bounds is at most \(2pB_s\) since \(h_U\ge0\) and \(\sum_i h_i\ge0\).
An individual \(h_i\) can be very negative.
Removing the zeros and poles by disk factors preserves the boundary log modulus and leaves a zero-free holomorphic function on a slightly larger disk.
For \(3s/4\le x\le5s/4\) we have \(5s/12\le x-t\le s\), so the kernel mean \(2u/(1-u^2)\) integrates to \(O(1)\) in depth.
For a disk factor with \(|\alpha|\ge1/4\), the part \(|\theta|\ge s\) costs \(O(s\int_s^\pi\theta^{-2}d\theta)=O(1)\) for the reciprocal distance product.
On the other part the inverse first distance integrates to \(O(s)\) in radius and angle by the integrability of \(1/|w|\) on a disk of radius \(s\) and the area bound on the remainder.
The inverse second distance costs \(O(1/s)\).
Smaller \(|\alpha|\) have both distances bounded below since \(u\ge e^{-1}\).
The numerator leaves a cost at most a constant times \(\log(1/|\alpha|)\) per occurrence.
This proves (9) with unnormalized depth integration, even across a zero radius.

A lift within \(4vs\) of the center for \(v<1/16\) has Jensen weight at least \(5s/12\).
Thus \(O(pB_s/s)\) locations each affect angular probability \(O(vs)\) modulo one period.
Each strip point lies in the averaging disks for angular probability \(O(s)\), canceling the \(1/s\) in \(Z(\theta)\).
Integrating the first tail in (12) from \(\log(16pB_s)\) onward and applying concavity to \(Z\) bound both logarithmic means by \(O(\log(2pB_s))\).
Off the finite exceptional set the disks of radius \(h_\theta\) about points within \(h_\theta\) stay free of poles and inside the averaging disk.
Their mean bound is \(O(sZ(\theta)/h_\theta^2)\) simultaneously for every \(R_i\).
Conjugating \(\partial\) by multiplication by \(Z_i\) gives \(\partial+R_i\).
Shrinking by \(h_\theta/k\) at each step costs \(k/h_\theta\) for differentiation.
Since \(Js\le1\), the common factor in the proof dominates one and controls every order through \(k\).
This gives (11) on each circle, including the asserted interval bound by monotonicity of \(H\).

### Rounding and the two orders

The even continuous boundary logarithm at \(r=e^{-\sigma}\) gives real Taylor coefficients for \(O\), with \(O(0)=e^{H(\sigma)}\).
Its modulus extends positively and continuously to the boundary, so the two quotients have disk norm at most one.
Parseval on increasing radii gives combined squared coefficient norm at most two.
For \(j<N_1\) the rescaling \(e^{j\sigma-1}\le1\) preserves this bound and restores the common germ \(e^{-1}/O(z/r)\) multiplying the integer rows in the order \(V,U\).

I checked C147 v203 (2) for the actual mass in (14).
With \(l\) generators the doubled box is covered by \(2^l\) translates, so the successive size ratios in v203 include one at most \(3/2\).
Every failure of the mass bound gives \(x\notin T\) with mass greater than \(\epsilon\) on \(x-S\).
This set misses the smaller box \(B_b\) containing all previous sets because \(S+B_b\subseteq T\) in that construction.
The enlarged box contains the new set and all previous ones.
There are at most \(\lceil2/\epsilon\rceil\) additions, giving a cardinality bound independent of the locations.
Translating both sets together permits nonnegative shifts.

For \(q=e^{-K-1}/4\), the second and fourth moment bounds for a digit sum of squared weight \(v\) give bounds \(4(m/q)^2v\) and \(48(m/q)^4v^2\) on the rounded second moment.
Comparison with discrete Gaussian weights at parameters \((q/m)^2\) and \(\log(1+v^{-2})\) gives the two entropy bounds in v203 (3), since \(\sqrt v\log(1+v^{-2})\) is bounded for \(0<v\le2\).
At zero weight the digit sum is deterministic.
The coefficients of \(\log m\) in the strict entropy inequality are \(3/2\) and \(2\), so \(m\) and then \(\epsilon\) can be fixed from \(K\) alone.
Each coordinate uses distinct shifts and independent digit lists, giving \(v_j\le2\) and \(\sum_j v_j\le2|I|\).
Comparison with the product of the marginals allows dependence between output coordinates.
Since \(v_j^{3/2}\le\sqrt\epsilon\,v_j\) off \(I'\), the cost there is at most \(|I|\).
The cost on \(I'\) is at most \(3|I|(\log(m/q)+C_1)/2\), giving a strict entropy deficit and a collision with combined length at most \(4m|I|\).

The error bound \(q\) holds at every coefficient, so dividing the differences by their common power of \(z\) preserves it even if one entry vanishes.
Apply (14) to the divided pair.
A first nonzero coefficient of \(AV-BU\) below \(N_1\) gives an integer of modulus at least one times \(e^{-1-H(\sigma)}\ge4q\) in \(Af-Bg\).
This proves the congruence without any integrality assumption on the quotient series.
If \(A(0)=0\), then \(U_0\ne0\) forces \(B(0)=0\), contradicting the division.
Truncation preserves both the congruence and this nonvanishing, with \(B=0\) still allowed.

At the first order, \(V/U-V_0/U_0\) begins with \(\Delta z^b/U_0^2\).
Multiplication of its Euler derivative by \(U^2/b\) leaves \(\Delta\) as the first nonzero coefficient at order \(b\), so \(m_{e^{-s}}(W)\ge-1\) for \(bs\le1\).
The identity with \(Z_i\) gives \(|W|\le Y\mathcal M|P_i|D_{1,b}\).

At the second truncation the union of supports contains zero and has at most \(L=L_K\) entries by integrality.
Appending \(N_1\) gives a gap of length at least \(N_1/L\).
Truncating below its right endpoint \(v\) keeps the congruence modulo \(z^v\).
If equality holds, \(A(0)\ne0\) and \(V\ne0\) force \(B\ne0\).
Otherwise \(J\ge v\) and all remaining exponents satisfy \(l\le u\), so \(1-l/J\ge(v-u)/v\ge1/L\).
The product of shifted Euler operators annihilates both entries, including a zero second entry.
Each differentiation raises the needed denominator power by at most one, so \(U^{k+1}\) clears all denominators in \(z\).
The series of \((AV-BU)/U\) starts with \((\delta/U_0)z^J\).
Consequently the coefficient of order \(J\) after clearing and scaling is
\[
 U_0^k\delta\prod_{l\in\Lambda}(1-l/J),
\]
of modulus at least \(L^{-k}\).
This gives the full lower bound \(-k\log L-Js\) in (16), with no loss from a nonunit \(U_0\).

For the upper bound, annihilating \(A\) replaces the differentiated input by \(-AZ_i/y_i\).
Commuting past \(z^a\) gives shifts \((a-l)/J\) of modulus at most one, so the modulus of \(J^{-k}\mathcal D(z^aZ_i)\) is at most \(2^k|Z_i|D_{k,J}\) on the circle.
Summing with \(\ell(A)\le L\) leaves \(|W|\le2^kLY\mathcal M^k|P_i|D_{k,J}\).
In both bounds on \(W\) the extra factor \(1+Y\) in the resulting ratio estimate permits taking positive logarithms because \(|P_i|\le(1+Y)\mathcal M\).
At each order the same \(W\) works for every \(i\), allowing the maximum before integration.
Equation (11), \(\log B_s\ll_Y1+H(s/4)\) and \(k\le L\) give (15) independently of \(J/b\).

### Uniform choice and scope

Fix \(K=B_0+2\) and then \(L_K\) before choosing the threshold for \(p\).
One can use the larger constant in (15) for both orders.
For \(\eta<1\), every depth \(s/4^j\) remains admissible and the remainder \(\eta^m H(0)\) vanishes for each fixed input.
Summing the terms \(j\log4\) gives \(\eta^2\log4/(1-\eta)^2\) in (17).
The resulting estimate is uniform since \(H(0)\) has disappeared and \(\eta\log(2p)\to0\).
First \(J=b,\ s=1/b\) gives \(H(1/b)<K\).
If \(H(0)\le K\), v203 (1) on Haar probability gives combined length at most \(2D_K\).
Otherwise continuity gives \(0<\sigma<1/b\) with \(H(\sigma)=K\).
For a finite discrepancy at the second order, \(s=\min(\sigma,1/J)\) is admissible and \(Js\ge1/L_K\) by \(N_1\sigma\ge1\).
Thus (17) gives \(K\le H(s)\le B_0+o(1)\), impossible above a threshold fixed by \(Y,B_0,C_0\).
The combined length is bounded by \(\max(2,2D_K,L_K)\).
The choices \(p=d\) and \(p\ge n/4\) give the two required thresholds with no dependence on map degrees or on multiplicities.

### Source evidence and limitations

I found the source evidence adequate for these uses.
I accept Den09, arXiv:0905.0604v1, §1, pp. 1–2, for total logarithmic measure with Haar probability and Hay59, TIFR electronic edition, Part I §1.2, pp. 1–4, for centered Jensen (1.2).
The disputed height sentence in Den09 and the malformed general display in Hay59 are unused.
I used the source inspection in R1610 for CGHR23, §4, pp. 154–155, as attribution for the differentiated formula.
The uniform bounds follow from the integrations above.
That inspection also identifies Mah64, Theorem 1, p. 261, for the discriminant estimate and Mil20b, v3.08, Proposition 8.1, pp. 135–136, for extension of a prime valuation to the finite separable splitting field.

I compared the selected decisions and the relevant passages in [R1610](Yin_R_G1610_v1.md#finding) and [R2318](Yin_R_G2318_v1.md#finding) for content, orbit estimates and the three fibers.
I checked the angular and energy inputs against [R562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) and [v113](Yin_R_G0562_v113.md#rational-trace-height).
I compared [R1473](Yin_R_G1473_v1.md#finding) and [R1480](Yin_R_G1480_v1.md#finding) on separation, entropy and the Haar restriction, [R1553](Yin_R_G1553_v1.md#finding) on division by a monomial and [R2322](Yin_R_G2322_v1.md#finding) on the local disks and Euler operator.
I checked the adaptations in v993 directly.
I used the cited local source inspections without reopening the original publications or auditing their full proofs.
The review covers the two intermediate results for complete pullbacks.
An application to one factor still needs control of the complement.
I make no Claim assessment decision or Task completion judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v993 question](../../claims/Yin_C_G0345_v993.md#origin) | The two earlier lower bounds motivate the question about complete products. |
| [Finding](#finding) | [C345 v993 statements](../../claims/Yin_C_G0345_v993.md#statement) | I checked the quantifiers in both theorems, the measures, the translation, common factors and the height consequence. |
| [Finding](#finding) | [Common criterion](../../claims/Yin_C_G0345_v993.md#common) | The phase integral, first order and sum of initial logarithms give the required setting for (3) and (4). |
| [Finding](#finding) | [Primitive reduction](../../claims/Yin_C_G0345_v993.md#primitive) | Reversal, full content and the orbit estimate give (4) at every required depth. |
| [Finding](#finding) | [Translated labels](../../claims/Yin_C_G0345_v993.md#labels) | I checked (6)–(8), multiplicities, both diameter bounds and the nearest label estimate. |
| [Finding](#finding) | [First derivatives](../../claims/Yin_C_G0345_v993.md#annulus) | The two bounds in (10) control the kernel and disk factors in the entire strip of (9). |
| [Finding](#finding) | [Higher derivatives](../../claims/Yin_C_G0345_v993.md#circle) | The lift count, area average and shrinking disks prove (11) and (12) simultaneously in the labels. |
| [Finding](#finding) | [Interior rounding](../../claims/Yin_C_G0345_v993.md#rounding) | I checked (13) and (14) through the last retained index, including zero components and nonunit constants. |
| [Finding](#finding) | [Two orders](../../claims/Yin_C_G0345_v993.md#orders) | Both determinant estimates give (15), with the full coefficient and lower bound in (16). |
| [Finding](#finding) | [Uniform threshold](../../claims/Yin_C_G0345_v993.md#threshold) | I checked (17), both choices of depth and the order of selection of all constants. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0345_v993.md#scope) | I checked the converse with content and the common multiplier and the limitation concerning individual factors. |
| [Finding](#finding) | [C345 v919 statement](../../claims/Yin_C_G0345_v919.md#statement) | I checked the scope of the comparison for unit sources outside the signed powers. |
| [Finding](#finding) | [C345 v919 pullback](../../claims/Yin_C_G0345_v919.md#pullback) | The product, joint gcd and primitive part agree with Theorem 1. |
| [Finding](#finding) | [C345 v919 content](../../claims/Yin_C_G0345_v919.md#content) | I checked both terms of (2) with one normalized valuation per prime. |
| [Finding](#finding) | [C345 v919 determinant](../../claims/Yin_C_G0345_v919.md#first-determinant) | The first nonparallel coefficient exists for each nonconstant map. |
| [Finding](#finding) | [C345 v919 scale](../../claims/Yin_C_G0345_v919.md#scale) | I used the Vandermonde bound and checked the determinant estimate at the first order. |
| [Finding](#finding) | [C345 v919 orbit](../../claims/Yin_C_G0345_v919.md#orbit) | The pointwise deletion count and (8) hold uniformly in both charts. |
| [Finding](#finding) | [C345 v919 initial values](../../claims/Yin_C_G0345_v919.md#annulus) | The product of the constants controls their summed logarithmic deficit. |
| [Finding](#finding) | [C345 v991 product](../../claims/Yin_C_G0345_v991.md#statement) | I compared the complete product, constant fibers, multiplicities and the scope of its lower bound. |
| [Finding](#finding) | [C345 v991 coefficients](../../claims/Yin_C_G0345_v991.md#coefficients) | I checked (5) and (6) for the first differing coefficient used in the triple estimate. |
| [Finding](#finding) | [C345 v991 annulus](../../claims/Yin_C_G0345_v991.md#annulus) | I checked radial comparison, the normalized pair estimate (8) and the change to depth integration. |
| [Finding](#finding) | [C345 v991 triple](../../claims/Yin_C_G0345_v991.md#triple) | The proof of (9) applies to any three distinct labels under the generator assumptions. |
| [Finding](#finding) | [C345 v991 diameter](../../claims/Yin_C_G0345_v991.md#diameter) | I checked the change from vanishing average to bounded average in the discriminant argument. |
| [Finding](#finding) | [C345 v108 phases](../../claims/Yin_C_G0345_v108.md#phases) | The triangular Fourier estimate (4) covers all the unit sources used in v919. |
| [Finding](#finding) | [C345 v113 energy](../../claims/Yin_C_G0345_v113.md#energy) | I checked (4) with monic input and the actual discriminant sign. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | The common analytic denominator gives real coefficients and the two norm bounds. |
| [Finding](#finding) | [C147 v199 digit sums](../../claims/Yin_C_G0147_v199.md#entropy) | The Gaussian comparison and two moment estimates apply to the real weights in v203. |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | The product of marginal laws bounds the entropy of the dependent output list. |
| [Finding](#finding) | [C147 v203 length](../../claims/Yin_C_G0147_v203.md#estimate) | The Haar case of (1) gives separate length bounds for the two nonzero integer entries. |
| [Finding](#finding) | [C147 v203 translates](../../claims/Yin_C_G0147_v203.md#shifts) | I checked (2) for mass at most two with support positions unrestricted. |
| [Finding](#finding) | [C147 v203 rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Both bounds in (3) hold with the chosen mesh and yield the required strict deficit. |
| [Finding](#finding) | [C917 v243 disks](../../claims/Yin_C_G0917_v243.md#circle) | I checked the adaptation of (5) and (6) to the summed first derivative bound. |
| [Finding](#finding) | [C917 v243 gap](../../claims/Yin_C_G0917_v243.md#gap) | I checked the Euler annihilation method with a gap in the union of both supports. |
| [Finding](#finding) | [C917 v28 shift](../../claims/Yin_C_G0917_v28.md#entropy) | The estimate at every order survives removal of a common monomial. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the cited preprint supplies the total logarithmic measure on Haar probability. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula (1.2) covers boundary zeros after removal of the initial monomial. |
| [Finding](#finding) | [R1610 source inspection](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) | I used the recorded scope of CGHR23 for the method and checked the supporting Mah64 and Mil20b references there. |
