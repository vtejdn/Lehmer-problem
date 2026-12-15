---
author: Yin
---

# Independent review of the uniform polar derivative estimate and the criterion for one factor

<a id="finding"></a>
## Finding on C934 v22

At 2026-12-15T20:37 UTC I found the [two theorems and applications](../../claims/Yin_C_G0934_v22.md#statement) supported by the full argument at their stated scope.
The estimate (3) is uniform for \(0<\mu\le1/5\), with no common margin below one for the norms.
The equivalence concerns one prescribed eligible factor, all its disk nodes together and unrestricted rational coefficients.
The septic has least cost two on the degree-ten record and least direction denominator \(18424037\) for the unpadded input at the stated strict cutoff.
The uniform assertions (18) and (19) remain open, and the argument settles neither alternative of the unrestricted Task.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or proposer defense.
I received the task scope, fixed path, digest and requested checks.
Before inspecting the candidate I verified SHA-256 `13B801D01EE5D8229E1F64C791180637718085C33992EB6D11A75FB70386E4EC` for its 40,485 working-file bytes before any assessment append.
I read the current rules and Task materials, the fixed candidate and the relevant mathematical inputs.
The candidate itself names earlier reviews, and the navigation and allocation identify their subject matter.
I formed my first findings from the argument and exact calculations before consulting earlier verdicts.
I then compared the dependency decisions, findings and bindings with the passages used and completed the source checks.
I found no local erratum file or relevant outstanding source objection.
This finding records mathematical scrutiny without proof-assistant verification, adoption or Task completion.

### Reflection, multiplicities and uniformity

For either monic input the coefficient at grade \(N-1+\ell\) is \(N-ts_F\) because the leading terms in \(NF-zF'\) cancel and the next coefficient is \(-s_F\).
The trace bound for \(H\) and the closed-disk roots for \(\widehat H\) give \(|s_F|\le N\).
Thus the coefficient has positive real part even at equality, since \(|t|<1\).
Larger grades contribute only zeros at zero.

For \(F=\widehat H\) the displayed real-part identity gives \(\Re L_F>N/2\) outside and \(\Re L_F\ge N/2\) at regular boundary points.
In particular \(F'\) cannot vanish there.
On the circle the difference \(|L_F|^2-|N-L_F|^2\) is nonnegative.
At a boundary root of multiplicity \(h\) the ratio \(F/F'\) has a simple zero with first coefficient \(1/h\), so \(B_F/A_F\) extends with value \(-\xi\).
At infinity its value is \(-s_F/N\), including zero.
The maximum modulus principle after inversion now bounds the quotient by one throughout the exterior.
Together with the strict disk norm this excludes an exterior zero of \(Y_{\widehat H}\) and gives (5).

On the circle each reflected exterior summand changes by \(1-2\Re(z/(z-x))=(|x|^2-1)/|z-x|^2\).
Invariance under \(\iota\) gives \(\Re L_H=N/2\), so the change \(\Delta\) is real and strictly positive because \(\mu>0\).
With \(v=z\phi(1/z)\), the imaginary part of \(L_H\) contributes zero to \(\Re((1-v)\overline{J_H})\).
The remaining contribution is \(N(1-|v|^2)/2\), proving the strict sign in (6).
The modulus ratio of the two monic inputs is \(e^{r\mu}\) away from their circle zeros.
Logarithms are integrable even at those zeros, so strict comparison almost everywhere gives strict comparison of the integrals.
The multiplicity drop in differentiation gives \(G=P^{r-1}C/J\), leaving exactly \(\mu\) after subtraction of \(m(G)\) from \(r\mu\).
Subtracting the log modulus of the original leading coefficient puts the reflected coefficient in the numerator of (2).
For \(t=0\) the ratio is one for every allowed \(\mu\).

For positivity I checked the count in v20.
Writing \(L=H/G\), one has \(A(\xi)=a_\xi L'(\xi)\ne0\) at each distinct root of multiplicity \(a_\xi\) in \(H\).
Coprimality and reversal up to the sign \(L(0)\) give equal nonzero boundary moduli for \(A,B\).
The strict disk comparison of \(B+\phi A\) with \(B\) and reversal preserve the exterior count of \(A\).
For \(0<\tau<1\), \(NL-\tau B=zA+(1-\tau)B\) has the exterior count of \(zA\) by strict boundary comparison and equal degree.
As \(\tau\downarrow0\) disjoint small circles isolate one zero near each simple root of \(L\).
For a circle root the displacement divided by \(\tau\) tends to \(-a_\xi\xi/N\), giving strictly negative first variation of squared modulus.
The exterior roots left are exactly as numerous as those of \(P\), including when \(C=1\).

Pairing exterior and interior moduli and using superadditivity of \(\sinh\) on the positive half-line gives both estimates preceding (3).
The two signs in \(|P(\epsilon)|^2\ge1\) give \(2|s|\le\sum_j|x_j|^2\) since the sum \(s\) is real.
Consequently
\[
 |N-t(rs+s_C)|\ge r(d-|s|)\ge r(d/2-2\sinh^2\mu)\ge rd\,263/576
\]
on the small-measure range, using \(d\ge2\) and \(\sinh\mu\le25\mu/24\le5/24\).
The numerator differs by \(tr(s-\widehat s)\), of modulus at most \(2r\sinh\mu\).
The resulting logarithmic loss is bounded by \((1200/263)\mu/d<5\mu/d\).
The estimate cancels the repetition count before taking any supremum.
No step passes to a direction of norm one or claims this uniform denominator estimate at arbitrary \(\mu\).

### Covariance, simultaneous interpolation and padding

An eligible \(D\) has nonzero constant coefficient, since an irreducible polynomial vanishing at zero has no exterior root.
Its reversal is irreducible and separable.
A circle zero forces a common root by conjugation and hence proportionality with sign by double reversal.
This is excluded, and the reversal also shares no root with \(P\) or any cyclotomic factor.
All nodes are distinct and the list is nonempty.
The involution preserves the averaging measure and swaps the two arguments after conjugation, giving Hermitian symmetry.

Multiplying the left side of the identity before (7) by \((u_i-x)(\bar u_j-1/x)\) leaves \(1-u_i\bar u_j\).
This denominator in (7) never vanishes.
The mean is \(p_i=H'(u_i)/(NH(u_i))\), since all multiplicities enter.
If it vanishes then \(A(u_i)=0\), \(B(u_i)=NL(u_i)\ne0\) and \((\Gamma_H)_{ii}=1/(1-|u_i|^2)>0\).
When all means are nonzero, \(p_i v_i=u_i p_i-1\) gives
\[
 p_i\bar p_j-(u_i p_i-1)(\bar u_j\bar p_j-1)
 =-(1-u_i\bar u_j)(\Gamma_H)_{ij}.
\]
Thus the sign in (8) is negative and the congruence is invertible when all means are nonzero.

The disk kernel is positive definite by its power series and separation by the first \(k\) powers at the distinct nodes.
Strict positivity at one persists at some smaller positive cutoff by compactness, and increasing a cutoff adds a positive multiple of that kernel.
For necessity a witness can be scaled at an intermediate cutoff, giving semidefiniteness by Pick's theorem and strict positivity at the larger cutoff.
For sufficiency I checked v20's finite Gram isometry at the smaller scale, the contractive lower block and the rational interpolant.
Boundedness excludes residual boundary poles, and averaging with the conjugate reflection preserves all data.
Nonvanishing of \(A\) gives coprimality with \(D^*\) over \(\mathbb Q\), so a rational polynomial representative exists by Bézout.
The difference from the interpolant divided by \(D^*\) is regular across all simple disk nodes and on a neighborhood of the closed disk.
Uniform geometric approximation on the closed disk followed by finite coefficient rounding within the strict slack gives a rational polynomial in the same class modulo \(D^*\).
This enforces divisibility at every conjugate by full-grade reversal.
No common approximation degree, prime set or cutoff is required.

For nonconstant padding the two averages have weights \(\lambda=rd/N\) and \(1-\lambda\).
Expanding the product of the mixed means gives the positive sign of the rank-at-most-one term in (9).
The roots of \(C\) are fixed by \(\iota\), so the centered ordinary covariance there is positive semidefinite even with multiplicity.
For every nonzero vector the quadratic form of \(\lambda\Gamma_P\) is therefore at most that of \(\Gamma_H\), and \(\lambda>0\).
When \(C=1\) repetition leaves every average unchanged.
The converse uses \(H=P\) directly.
This proves the existence equivalence for unrestricted rational coefficients.
It gives no preservation of a fixed smaller cutoff or prescribed set of denominator primes.

### Records, rounding and the two examples

The coefficient bounds \(2\binom ji\) at \(M\le2\) give attainment at every bounded degree.
At a strict decrease through the stated threshold, a nonunit content or leading modulus costs too much, a zero root is removable and a proper factorization leaves a lower-degree competitor of positive measure no larger than the minimum.
The nonzero constant coefficient is a unit.
Smyth applies since \(e^{1/5}<5/4<\theta\), and the absence of roots at \(1,-1\) gives even degree.
The root sum is integral with modulus at most \(d+e^\mu-1<d+1\).

I checked the catalogue reduction in C901 v377 and read the original coefficient rows through degree ten.
The external exhaustion is used only through that degree, with signs restored and power substitutions preserving measure.
I independently squared roots by multiplying \(F(z)F(-z)\) and reading the coefficients in \(z^2\).
At step \(j\) the coefficient lower bounds \(|a_i|/\binom di\) and length upper bound enclose \(M(F_{\rm original})^{2^j}\).
At step 14 they certify the intervals \((1280,1281)/1000\) and \((1176,1177)/1000\) on rows 152 and 154.
Against \(6/5\) the seven degree-ten signs starting at row 154 are \(-,+,+,+,+,+,+\) within eight steps.
Thus all records under consideration have \(d\ge10\) and \(\mu<\log(6/5)\).
For a passing factor, additivity of \(e\) and (3) give \(0<e(D)\le3\mu/2\).
If monic, it would have \(M(D)<(6/5)^{3/2}<33/25<\theta\).
The difference of the squares in the middle comparison is \(9/625\) in favor of \(33/25\), and the cubic there has numerator \(-313\) over \(25^3\).
Smyth excludes such a nonreciprocal factor.

In (11) the leading floor equals \(q\), so primitive division gives \(c(D)\mid q\).
For \(m=bd+c\), \(0\le c<d\), the increment over \(b\) occurs exactly for \(h\ge d-c\), including negative \(m\) and the empty case \(c=0\).
No jump occurs inside an offset interval.
The average with repetitions gives \((q/d)P'\), recovering the entire input since \(P(0)=1\).
Differentiation has trivial kernel on \(\mathcal V_g\), so this rational observation has rank \(g\).
The individual floor map has no assigned linear rank, and the covariance uses the original roots.

I checked the finite identities with exact integers and fractions.
For \(P_0\) the trace evaluations at the five points of v13 are \(-1,3/32,-1,3,-1\).
The signs at \(1,6/5\) account for the remaining inverse pair.
Both offsets \(1/3,3/10\) give the ascending row \((0,0,-1,-1,-1,-1,-2,0,2,2)\).
The reversal sum differs from \(2P_0\) by \(-z^7-z^3\).
In v19 the correction with constant two has \(h=2\), and the term involving \(1-z^2\) changes sign at grade ten.
This excludes precisely the representation tested in (13).

Recomputing (14) gives the leading differences \(3,5,-11,-6120,407\), the divisors \(1,1,1,30,11\) and the zero orders \(2,1,1,1,1\).
Any circle zero or distinct nonzero inverse pair would survive down to \(31+37z\), which has neither.
The dominant boundary term is the original row for positive difference and its reversal for negative difference.
Including the removed zeros gives interior count \(n_j-n_{j+1}^+\) for the difference and exterior counts \(0,0,3,1,1,1\) backwards from the last row.
The endpoint numerators are \(-1286438\) over \(10^7\) and \(856721\) over \(9^7\).
The one exterior zero is simple and its irreducible factor has no inverse pair.
If monic it would violate Smyth since \(\beta<10/9<9/8<\theta\).
Its leading coefficient must divide two and therefore equals two.
The remaining monic integral factor has nonzero constant term and every root strictly inside, forcing it to be constant.

I recovered both shifted rows in the node test.
At \(h=1/10\) the first two terms of \(A\) already give \(1/5>0\), whereas \((7A+3B)(10/9)=-880341137/9^9<0\).
Strict increase gives \(B(\beta)<-7A(\beta)/3<0\).
Reversal at grade nine therefore gives \(A(u)\ne0\) and \(0<-A(\beta)/B(\beta)<3/7\), a strict scalar test at \(1/2\).

### Exact denominators and approximation

I found \(14!\equiv57\pmod{223}\) and \(287!\equiv25114\pmod{82619}\).
Each remainder is coprime to its modulus and the factorial arguments are the respective square-root floors.
Thus the moduli are prime and multiply to \(b=18424037\).
I verified all sixteen coefficients of \(bB+U_0A=D^*V_0\).
Cancellation of \(A\) modulo \(D^*\) takes place over \(\mathbb Q[w]\) by irreducibility and \(A(u)\ne0\).
The divisor has leading coefficient \(-1\), so the remainder of an integral polynomial is integral.
The remainder of \(m\phi\) is \(mU_0/b\), and \(16015726\) has residues \(89,70259\) at the two primes.
Thus \(b\mid m\), and (16) gives the reverse divisibility for the ideal generator.
There is no inversion of \(b\) at a prime dividing it or assumption of modular coprimality of \(A,D^*\).

The numerator of \(g\) vanishes at the sole simple disk zero of \(D^*\).
I verified \(w^7V(w+w^{-1})=D(w)D^*(w)\) and all forty coefficients after the five rational substitutions.
Each substitution increases between its endpoints, with positive denominator, and the top coefficient certifies the endpoint at infinity.
This gives \(|D^*|>1/50\) on the circle.
The absolute coefficient sums for \(D^*,(D^*)',U_0\) are \(10,30,42810943\).
At \(R_0=4001/4000\) I checked \(30R_0^6/4000<1/100\) and \(42810943R_0^6/b<5/2\) by rational comparison.
Radial integration leaves modulus greater than \(1/100\) throughout the annulus, and \(100(3/7+5/2)<300\).
The canceled rational function thus has poles strictly beyond \(R_0\).
Uniform geometric expansion on that circle justifies termwise Fourier extraction, giving \(|g_j|\le300R_0^{-j}\) with real coefficients.

With \(n=32\cdot4000\), strict binomial growth gives \(R_0^n>2^{32}\).
Rounding contributes at most \(n/(2b)\) before multiplication and the tail at most \(300\cdot4001/R_0^n\).
The displayed upper estimate with \(2^{32}\), including the multiplier ten, equals \(371240348193875/9891329546911744<1/20\).
The remaining slack \(1/2-3/7-1/20\) is \(3/140>0\).
Equation (17) preserves the congruence, gives degree at most \(n+6\) and attains denominator \(b\).
I checked the formula and uniform error bound without generating the coefficient list.

For the least denominator \(m\) of any such unpadded witness, \(m\phi\) has a coefficient nonzero modulo each \(p\mid m\).
Since \(A(0)=1\), the product \((m\phi)A\) is nonzero over \(\mathbb F_p[w]\), where \(mB\) vanishes.
Full reversal at grade \(9+\ell\) preserves nonvanishing despite a possible degree drop.
The integral quotient of \(mW_\phi\) by the primitive \(D\) therefore has some coefficient prime to \(p\).
This preserves the full exponent of each \(p\mid m\) in the least denominator of \(W_\phi/D\), including when \(m\) has repeated prime factors.
For (17) the necessary and sufficient prime set condition follows.

### Two nodes and the conditional implications

For the quartic the only rational root candidates fail, and the quadratic factorization would require an integer square equal to two or six.
The two exterior moduli give \(M(P)=2+\sqrt3\).
The primitive quadratic has discriminant \(24\) and \(x_->1\), with product \(19/10\).
Both denominators \(2x_\pm^2-1\) are positive.
In \(\mathbb Q(\sqrt6)\) I obtained \(v_\pm=(-91\pm136\sqrt6)/920\), with absolute values below \(431/920<1/2\) and product \(-893/7360\).
The distance denominators are positive and \(d_u^2=8/27<1\).
I get \(d_v/d_u=1088/917\) and \(\det\mathcal K_1=-1302849/1354240\).
Thus the separate scalar inequalities hold but simultaneous interpolation fails for the unpadded input and hence for all paddings and repetitions.

For (18) the zero direction at \(H=P\) supplies a nonreciprocal exterior factor by v13.
The costs form a nonempty set of positive integers.
A minimizing witness lies below some \(\rho<1\), and every fixed-cutoff witness is admissible for the unrestricted minimum.
This gives the asserted minimum over \(\rho\) without interchanging it with the quantifier over records.

In v13 the pair \(D,D^*\) is coprime and has height \(\log c(D)+e(D)\le\log K+1\) when \(c(D)\le K\) and \(0<e(D)\le1\).
I checked the passage from bounded height to the short presentation, including the first surviving integer coefficient, the small-energy band and the strict collision estimate \(c/4+c/2<c\) at separation \(c=e^{-H_0}\).
The bounded character on a geometric component of codimension at least two gives an exact relation before taking its primitive quotient.
Restricting both original forms preserves the specialization and lowers rank.
Removal of signed contents leaves the primitive leading coefficient in the short cyclotomic multiple.
The saturated eventual relations give a fixed Laurent support and the required growth of the shortest relation.
The limiting logarithm equals the log leading modulus.
For any one retained specialization the uniquely leading term keeps that modulus under every twist.
Integration of both logarithmic parts gives equality on average, contradicted by persistence of an exterior root on a positive-measure open set.
This yields a positive degree-independent \(\delta(K)\), capped at one for larger exterior sums.

Thus (18) gives \(\mu\ge2\delta(K)/3\) on the records by (10), or \(\mu\ge2\delta(K)/7\) using only \(d\ge2\) in (3).
For \(0<m(f)\le1/5\) the earliest attaining degree for the bounded-degree minimum is positive since \(\mathfrak m_0=\log2\).
It gives a strict record of no larger measure.
Taking the minimum with \(1/5\) covers all other positive measures with no degree normalization.
A shrinking sequence would supply shrinking records, so even a bounded-cost infinite subsequence for each such sequence would suffice.

Changing sign of the variable preserves the record, transforms the nodes by the same sign and negates both centered vectors in (4).
Together with \(c(D)\mid q\) this gives (19) implying (18).
Every individual record passes at \(q=d,h=0\) with the positive sign.
Negating (19) requires for each \(K\) one record of degree above \(K\) defeating both signs, every allowed \(q,h\) and every eligible divisor, including empty divisor lists.
Negating (18) requires for each \(K\) one record defeating every eligible factor of cost at most \(K\) regardless of its degree or origin.
Neither negation supplies an upper bound tending to zero for the measures.
Attainment would end all strict decreases and make the record class finite.
The divergence result in C147 v217 concerns whole primitive outputs and gives no such conclusion for one factor.

### Dependency and source limits

The pre-assessment texts of C934 v20 and v13, C933 v35, C910 v16 and C917 v207 match the digests in R1963, R1951, R1890, R1668 and R1915 respectively.
For C934 v19 and C147 v217 I reproduced the R1961 and R1962 digests in memory by omitting the later source sentences at (5) and (16) and the repeated simple-pole qualification in the opening sentence, respectively.
The compared passages are unchanged.
The historical source qualifications in R1961 and R1915 do not affect the reversal identity or the finite Gram argument.
I compared C901 v377 with R562 v1494 by passage.
The complete C147 v199 matches the digest in R1938.
I relied on the current argument and its coverage in R1938 and R1951 for that estimate, without assuming byte identity with the earlier candidate of R1473.

I found the source identifications and applicability adequate at the scopes below.
I checked the cited external statements directly or through the indicated source inspections and used the reported catalogue exhaustion without repeating its enumeration.
The [polar comparison](https://arxiv.org/pdf/1303.0068#page=5) in RG13, Corollary 1.8, applies with equal boundary moduli, \(k=1,\ \beta=0\) and \(\alpha=1/a\) at each nonzero direction value \(a\).
Multiplication by \(|a|\) gives the weak comparison, with the value at zero by continuity of \(aD_{1/a}F=F'+aB_F\).
The leading coefficient \(c_F(N\alpha-s_F)\) is nonzero for both inputs.
In [LJS17, Lemma 2.3 and (6), p. 1846](https://doiserbia.nb.rs/img/doi/0354-5180/2017/0354-51801707843L.pdf#page=4), the real numerator agrees with the row operation when the leading coefficient dominates.
Applying it to the reversal in the other case negates that numerator.
Both references serve attribution and comparison.
I did not re-audit external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C934 v22](../../claims/Yin_C_G0934_v22.md) | Whole working file at the verified digest, including its opening description and scope. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0934_v22.md#statement) | All hypotheses and quantifiers in (1)–(4), both theorems, the eligible class and applications. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0934_v22.md#proof) | Both leading coefficients, removals, (5)–(6), strict integration, multiplicities and positivity in (2). |
| [Finding](#finding) | [Polar comparison](../../claims/Yin_C_G0934_v22.md#polar-source) | [RG13, p. 2](https://arxiv.org/pdf/1303.0068#page=2) and Corollary 1.8 on p. 5, pointwise substitution, degree and zero-value limit. |
| [Finding](#finding) | [Uniform estimate](../../claims/Yin_C_G0934_v22.md#uniform) | Both trace bounds, the denominator, small-measure range and constant in (3). |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_G0934_v22.md#covariance) | Involution, zero means, sign and conjugation in (7)–(9), both cutoff implications and removal of arbitrary repetitions and padding. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0934_v22.md#records) | Threshold, finite classification, leading coefficient exclusion and exterior bounds in (10). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0934_v22.md#rounding) | Leading coefficient, primitive division, all signed floors, endpoints, (11)–(12) and full rank. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0934_v22.md#septic) | Choice of record and offset, (13), scope of the linear comparison and minimal cost. |
| [Finding](#finding) | [Septic count](../../claims/Yin_C_G0934_v22.md#count) | All rows of (14), circle and inverse pairs, strict comparisons, multiplicities, endpoints and irreducibility. |
| [Finding](#finding) | [Node](../../claims/Yin_C_G0934_v22.md#node) | Both shifted expansions, signs, reversal and strict inequality (15). |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0934_v22.md#denominator) | Both primes, (16), integral remainders, all interval coefficients, analytic radius, rounding, tail, (17) and full cofactor denominator. |
| [Finding](#finding) | [Two nodes](../../claims/Yin_C_G0934_v22.md#simultaneous) | Both irreducibilities, measures, scalar inequalities, distances, determinant and exclusion for every padding. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0934_v22.md#transfer) | Minimum over cutoffs, (18)–(19), both gap constants, sequences, signs, exact negations and whole-cost distinction. |
| [Finding](#finding) | [Source scope](../../claims/Yin_C_G0934_v22.md#sources) | Project inputs, [LJS17](https://doi.org/10.2298/FIL1707843L) attribution, catalogue limit, direct finite evidence and scope of previous reviews. |
| [Finding](#finding) | [C934 v20 selection](../../claims/Yin_C_G0934_v20.md#decision-polynomial-directions) | Selected operator, criterion, count and R1963. |
| [Finding](#finding) | [Polynomial directions](../../claims/Yin_C_G0934_v20.md#statement) | Strict cutoffs, all disk nodes, unrestricted rationals and positive generator in (5). |
| [Finding](#finding) | [Earlier bound](../../claims/Yin_C_G0934_v20.md#comparison) | Exterior count and growth of the earlier norm-dependent factor. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0934_v20.md#proof) | Reduced sign, degree, nonzero nodes, possible degree drop and (8)–(9). |
| [Finding](#finding) | [Ideal](../../claims/Yin_C_G0934_v20.md#ideal) | Primitive division, field cancellation, ideal generator and prescribed prime sets. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0934_v20.md#strict) | Strict Pick test in both directions, symmetric rational interpolation and approximation within the exact class. |
| [Finding](#finding) | [Exterior count](../../claims/Yin_C_G0934_v20.md#harmonic) | Strict disk comparisons and the first variation at circle roots. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0934_v20.md#separation) | Original quartic and its signature only. |
| [Finding](#finding) | [Fixed cutoffs](../../claims/Yin_C_G0934_v20.md#transfer) | Record class, minima and sense of the earlier uniform assertion (17). |
| [Finding](#finding) | [C934 v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Selection of the two theorems and R1951. |
| [Finding](#finding) | [Exterior gap](../../claims/Yin_C_G0934_v13.md#statement) | Theorem 1 for primitive nonreciprocal irreducibles with nonzero constant term and bounded leading coefficient. |
| [Finding](#finding) | [Short multiples](../../claims/Yin_C_G0934_v13.md#proof) | Uniform presentation, rank descent and nonmonic normalization in (5). |
| [Finding](#finding) | [Leading term](../../claims/Yin_C_G0934_v13.md#face) | Eventual relations, specialization, twists, integration and persistence in (6)–(7). |
| [Finding](#finding) | [Factor gap](../../claims/Yin_C_G0934_v13.md#gap) | Height of the coprime reversed pair and the positive constant depending only on the cost bound. |
| [Finding](#finding) | [Zero direction](../../claims/Yin_C_G0934_v13.md#polar) | Theorem 2 at zero for existence of eligible factors. |
| [Finding](#finding) | [Reduced derivative](../../claims/Yin_C_G0934_v13.md#harmonicity) | Gcd, reversal, coprimality, exterior root and nonreciprocity at zero. |
| [Finding](#finding) | [Repetitions](../../claims/Yin_C_G0934_v13.md#records) | Threshold, root sum, exact common multiplicities and measure. |
| [Finding](#finding) | [Trace signs](../../claims/Yin_C_G0934_v13.md#calibration) | Degree-ten trace, signature and measure bounds independent of catalogue exhaustiveness. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction and R1890. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree attainment, (9), reduction for every integer input and shrinking sequences only. |
| [Finding](#finding) | [C901 v377 selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selected record identification and coverage in R562 v1494. |
| [Finding](#finding) | [Record pair](../../claims/Yin_C_G0901_v377.md#statement) | Two polynomial identities and consecutive record status only. |
| [Finding](#finding) | [Catalogue reduction](../../claims/Yin_C_G0901_v377.md#records) | Restoration of signs, substitutions and factors, strict numerical intervals and external limits. |
| [Finding](#finding) | [Earlier reduction](../../claims/Yin_C_G0901_v163.md#rows) | Subplastic reduction of strict improvements only. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the affine convention and R1668. |
| [Finding](#finding) | [Rank context](../../claims/Yin_C_G0910_v16.md#statement) | Distinction between the perturbation theorem and its observation space. |
| [Finding](#finding) | [Free coefficients](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal space of dimension \(g\). |
| [Finding](#finding) | [C934 v19 selection](../../claims/Yin_C_G0934_v19.md#decision-stable-deletion) | Selected comparison and the source additions after R1961. |
| [Finding](#finding) | [Deletion convention](../../claims/Yin_C_G0934_v19.md#statement) | Correction term and its constant coefficient. |
| [Finding](#finding) | [Linear deletion](../../claims/Yin_C_G0934_v19.md#linear) | Anti-invariant term of (18) at grade ten, for comparison only. |
| [Finding](#finding) | [C147 v217 selection](../../claims/Yin_C_G0147_v217.md#decision-short-quotient-residues) | Whole-cost comparison and wording clarification after R1962. |
| [Finding](#finding) | [Entire output](../../claims/Yin_C_G0147_v217.md#polar) | Cost domain and scope of divergence, using R1962 for its upstream argument. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0147_v217.md#attainment) | Same record set and the implication from attainment to finiteness. |
| [Finding](#finding) | [C917 v207 selection](../../claims/Yin_C_G0917_v207.md#decision-two-functions) | Selection of the finite interpolation argument and R1915. |
| [Finding](#finding) | [Gram construction](../../claims/Yin_C_G0917_v207.md#representation) | Finite-dimensional realization, block inverse, rationality, norm and conjugation symmetry only. |
| [Finding](#finding) | [Pair height selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Scope of (2) and the historical adoption of R1473. |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Short integral presentation of an arbitrary pair at bounded height. |
| [Finding](#finding) | [Analytic normalization](../../claims/Yin_C_G0147_v199.md#separation) | Majorants, energy and separation by the first nonzero integer coefficient. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Both rounded entropy bounds and the order of the parameter choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform cardinality and intermediate energy band. |
| [Finding](#finding) | [Exact collision](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit and strict restoration estimate for both nonzero differences. |
| [Finding](#finding) | [Descent selection](../../claims/Yin_C_G0147_v154.md#decision-short-power-quotients) | Monic scope and R1408. |
| [Finding](#finding) | [Pair descent](../../claims/Yin_C_G0147_v154.md#descent) | Common residual factors through terminal specialization before the nonmonic extension in v13. |
| [Finding](#finding) | [Character selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Bounded relation and lattice restriction as covered by R562 v236. |
| [Finding](#finding) | [Character input](../../claims/Yin_C_G0345_v236.md#source) | Algebraic components, dimension and trivial twists. |
| [Finding](#finding) | [Geometric restriction](../../claims/Yin_C_G0345_v236.md#descent) | Geometric coprimality, saturation of the primitive rank-one subgroup and preserved specialization. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | Record comparison and scope of the registered verifier. |
| [Finding](#finding) | [Record verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Coefficient inputs and verify_records comparisons, with independent arithmetic in this review. |
| [Finding](#finding) | [J188 helper](../../computations/programs/Yin_J_G0188/radial_cores.py) | Integer cutoff comparisons in compare_measure only. |
| [Finding](#finding) | [Catalogue scope](../literature/Mos26/readme.md#complete-small-cores) | Full list dated May 31, 2026, used through degree ten. |
| [Finding](#finding) | [Original rows](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header, one sign convention, line 152 and lines 154–160. |
| [Finding](#finding) | [Published range](../literature/MRW08/Yin_U001.md#degree) | Primitivity and exhaustive range below 1.3, distinct from later per-degree minima. |
| [Finding](#finding) | [MRW08 in C901](../literature/MRW08/Yin_U001.md#mrw08-u001) | Same unit under the selected C901 locator, Theorem 1 and Section 3 at statement depth. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Probability measure, natural logarithms, integrability and circle zeros. |
| [Finding](#finding) | [Root product](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading modulus, multiplicity, product formula and distinction from absolute height. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, integral monic factors, torsion roots and irreducibility. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on monic minimal polynomials of algebraic integers other than zero and one. |
| [Finding](#finding) | [Disk count](../literature/Sha23/Yin_U001.md#rouche-disk) | Multiplicity and strict boundary comparison for the disk uses. |
| [Finding](#finding) | [Rouché](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44 for holomorphic functions near the closed disk. |
| [Finding](#finding) | [Maximum modulus](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52 after removal of singularities, with constants immediate. |
| [Finding](#finding) | [Primitive products](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–13, printed pp. 162–163 for integers and rationals, including primitive irreducibility. |
| [Finding](#finding) | [Field Bézout identity](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 in the polynomial ring over the rational field. |
| [Finding](#finding) | [Distinct nodes](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 for separating evaluations at distinct complex nodes. |
| [Finding](#finding) | [Pick necessity](../../literature/pdf/McC03.pdf#page=1) | Theorem 1 and (2), printed p. 36, strict disk map and transpose convention. |
| [Finding](#finding) | [Mahler integral](../../literature/pdf/Den09.pdf#page=1) | Haar probability and log integrability of nonzero Laurent polynomials. |
| [Finding](#finding) | [Specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Lawton's limit including polynomials with torus zeros. |
| [Finding](#finding) | [Relation norm](../../literature/pdf/Den09.pdf#page=12) | Theorem 14, fixed Laurent support and divergence of the least sup norm of a nonzero relation. |
| [Finding](#finding) | [Bounded character](../../literature/pdf/BMZ07.pdf#page=20) | Theorem 4.1 on pp. 20–21 applied to a geometric component with twists one. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, each nonnegative Borel part on the product of probability spaces. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of [RG13, Corollary 1.8](https://arxiv.org/pdf/1303.0068#page=5) and [LJS17, Lemma 2.3](https://doiserbia.nb.rs/img/doi/0354-5180/2017/0354-51801707843L.pdf#page=4) for the two attribution checks. |
| [Finding](#finding) | [R1963](Yin_R_G1963_v1.md#finding) | Reversal, localization, simultaneous strict rational interpolation, exterior count and prior cutoff scope. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Exterior separation, upstream height and specialization arguments, ordinary derivative, records and degree-ten trace. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Attainment and reduction to strict records through (9) only. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Finite catalogue and record comparisons only, excluding quotient and lifting assertions. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Strict improvement and subplastic reduction in C901 v163. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Affine rank convention and free reciprocal coordinates. |
| [Finding](#finding) | [R1961](Yin_R_G1961_v1.md#finding) | Scope of the inverse-pair identity (18) for the comparison with (13). |
| [Finding](#finding) | [R1962](Yin_R_G1962_v1.md#finding) | Divergence for entire primitive polar outputs and equivalence with attainment. |
| [Finding](#finding) | [R1915](Yin_R_G1915_v1.md#finding) | Finite isometry construction and symmetric interpolation only. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Current C147 v199 through the exact relation and its complete-file digest. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Earlier coverage of the short pair presentation by passage only. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Descent to residuals with common torsion factors and the monic restriction. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Geometric intersection and finite restriction argument. |
| [Finding](#finding) | [Bounded-character scope](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Field of definition and exact quantifiers in BMZ07. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected question and participation only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, unrestricted polynomial question and completion criteria. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common objective only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted quantifiers and both alternatives for comparison. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15, 2026 single-factor question, norm margin, cofactor primes and full arithmetic observation as context only. |
