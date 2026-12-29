---
author: Yin
---

# Independent review of odd winding and the costs of trace remainders

## Finding

At 2026-12-29T06:13 UTC I found the full argument of [C966 v3](../../claims/Yin_C_G0966_v3.md#statement) valid at its stated scope, including (1)–(7) and the conditional application to records.
Both lower bounds are uniform over all nonzero complex multipliers of every degree, with no coprimality condition.
They supply no upper bound and leave the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair.
I checked the entire candidate before assessment at SHA-256 `D447728DDB261082A085C26687FE619FF6A4876F6F265FABE575EAC2D50794B5`.
I formed and reported my initial findings from the candidate and the cited mathematical passages before consulting dependency decisions, earlier findings, source inspections and the provenance locators.
I received no prior verdict on the candidate, development discussion or author defense.

### The two circle estimates

Since \(F(0)=a(0)^2\ne0\), the order \(b\) is the order of the nonzero polynomial \(a^2-F\) and lies between one and \(D\).
On each permitted circle avoiding the finitely many exceptional radii, the signed order sum of \(R\) inside equals twice the difference of the counts for \(a,M\) minus the count for \(S\).
Cancellation preserves this odd integer.
The image therefore leaves the open disk of radius one about one, and integrating \(R'/R\) around the same circle gives \(\sup|R'/R|\ge1/r\ge1\).
The closed interior lies in \(|z|\le1-t\) by convexity.

For (4), depths \(u<t/2\) and \(u>16t\) give the bounds \(O(u/t)\) and \(O(t/u)\) by the reverse triangle inequality.
At comparable depths the numerator inside the Green kernel is \(O(t^2)\), and the smallest distance to the circle is \(\bigl|r-|v-w|\bigr|\).
Integrating \(\min(1,2te^{-s}/\ell)\) over positive \(s\) costs at most \(1+\log^+(2t/\ell)\), also for disconnected measurable sets of radii.
The minimum of the two depth ratios is then at least \(1/16\).

The polynomial \((a^2-F)/z^b\) has nonzero constant term.
Poisson extension bounds its log modulus from above, whereas subtracting \(\log|F|\) adds the interior Green terms with multiplicity.
For an interior root \(w\), reflection preserves the boundary modulus, and the original log modulus is the reflected one minus \(G_w\).
The single-factor series has square-summable coefficients up to a circle zero, so the boundary logarithms and their differences are integrable even with common zeros.
The factor \(z^b\) contributes at most \(-bt\), and probability normalization preserves \(\log 2\) while the remaining nonnegative boundary term costs at most \(2/t\) times its mean.
The point with \(|R-1|\ge1\) and (4) now give \(bt\le\log 2+O(KH/t)\) since \(\log(1/|w|)\ge u\).
For \(bt\le2\log 2\) even one enclosed root contributes at least \(t\) to \(\delta(F)\), proving the same lower bound for \(H\).

For the second inequality in (3), a single disk factor for each distinct interior pole of \(Y=R'/R\) cancels that pole whatever its residue.
The absolute residues sum to at most \(D\) by the unreduced degrees.
On \(|z|\le1-t/2\) the remaining denominator \(|1-\bar w z|\) for an interior pole and the distance \(|z-w|\) for any other pole are at least \(t/2\).
All other disk factors have modulus at most one.
Since \(R(0)=1\) and \(W(0)\ne0\), the order of \(WY\) at zero is exactly \(b-1\).
Applying the maximum principle to \(WY/z^{b-1}\) gives the displayed decay because \((1-t)/(1-t/2)\le e^{-t/2}\).
At a point where \(|Y|\ge1\), the loss in removing \(W\) is the sum of Green kernels over distinct points.
Averaging gives the claimed term \(O(KW_t)\).
For \(bt\ge C_0\log(2D)\) with \(C_0\) sufficiently large, \(1/t\le b\le D\) bounds \(\log(2D/t)\) by \(2\log(2D)\) and permits absorption together with \(t/2\).
Finally \(t\min(u/t,t/u)\le u\) gives \(tW_t\le V\).

### The individual roots and the radial count

Full degree under powering makes both power orbits simple and irreducible, and their different positive measures exclude a common root.
Their reciprocal traces have degree \(g\) and distinct simple roots, so \(Q_2Q_4\) is nonsquare even over \(\mathbb C\).
Positive measure and reciprocity give a disk root of \(S\).
Every such root has odd signed order in \(R\), so \(H,V,J(S)\) are positive.
For \(t=t_x/4\) the interval of radii about \(x\) has \(t/\ell=\max(1,t_x/(2\Delta_x))\).
It isolates the simple root even in the singleton convention.
Failure of the second threshold gives \(bt_x^2\ll\log^2(2D)/b\), as needed before maximizing in (5).

For \(0<\mu\le1/4\), distinct real exterior moduli follow from injectivity of squaring on the root set.
Conjugate nonreal pairs contribute evenly, and inversion at radius \(e^{-4s}\) gives precisely the strict cutoffs \(s,2s\) before powering.
Both indicators vanish at and above \(\mu\), including the possible endpoint equality.
On the selected set \(s\le1/4\), concavity gives \(1-e^{-4s}\ge2s\) and the absolute radial derivative is at least \(4/e\).
Thus \(K\le1+\log(1/\eta_q(T))\) for positive density, and rearranging (3) gives (6) for the two indicated ranges.

The parity identity telescopes modulo two after finitely many doublings for each \(s>0\).
For each \(T>0\) the sum is uniformly finite on \([T,2T]\), and changing variables cancels the scale factor in the normalized averages.
Every larger scale retains the threshold for \(V\).
Summing the exponential tail for exponents at least one and using the unit bound otherwise proves the same estimates for \(\eta_f\).
Integrating \(2s\) on the alternating intervals gives \(E(P)\), including zero for an empty list.
The sums of \(T^2\) below \(\sqrt{X/b}\) and of \(T^2 e^{-cbT^2/X}\) above it are both \(O(X/b)\) on dyadic scales.
For \(V\) the discarded scales contribute only \(O((\log(2D)/b)^2)\) before multiplication by \(b\).
Taking the maximum with (5) proves (7), with (5) alone sufficient above \(1/4\).

### Trace substitution and the record consequence

Truncation preserves the leading coefficient of \(U\), and multiplying the negative-power tail by the complementary factor gives \(\deg B<N\).
Nonsquareness excludes \(B=0\).
The lift gives \(b=2N-\deg B>N\) since \(B^\sharp(0)=\operatorname{lc}B\ne0\).
Both \(a^2\) and \(SM^2\) have degree \(4N\), giving \(D=8N\) here and \(d=4N\) in C966 v1, including constant multipliers and constant remainders.
Dividing both entries \(a,M\) by \(M(0)\) scales their squares and the error by \(M(0)^{-2}\).
The joint height becomes \(H\), the multiplier measure becomes \(\rho(U)\), and removing the initial monomial and scalar from the error gives \(\delta(C)=\rho(B)\) in the notation of C966 v1.
Its complex estimate (3) allows common factors and has absolute error since \(4N/b<4\) and \(m(S)\le6\).
Dropping its nonnegative term and applying (7) proves (1).
Each distinct point counted by \(V\) occurs at least once in \(aMS\), giving the upper side of (2) by the root formula.
The lower side follows since \(\log^2(2D)/b\ll\log^2(2N)/N\) for \(N\ge1\).

For fixed \(P\) the positive coefficient \(L(P)\) persists even when every root of \(U\) lies in \([-2,2]\), in which case every lifted root has modulus one and \(\rho(U)=0\).
With \(\mu\le1/4\) and just one real exterior root, \(E(P)=\beta^2\) independently of the nonreal pairs.
On shrinking strict records the unit and reciprocity conditions eventually hold, and a degree drop under a positive power would give a lower-degree norm of positive measure at most the record minimum.
In the Salem case \(\beta=\mu\).
At \(d=2g\) the determinant in C933 v186 has \(d\) shifts, so (1) there gives \(\log(4g)+2\mu\gg\mu^{-1/3}\).
Since \(\mu^{-1/3}\) dominates \(\log(1/\mu)\), \(N\ge g\) gives \(N\mu^{2+A}\to\infty\) for every fixed \(A>0\), uniformly in \(U\).
No existence of such a sequence follows.

### Sources and limits

I found no missing substantive source for these uses.
I checked the opening comparison and the three project locators for provenance only, without reconstructing the development history.
The pre-assessment bodies of C966 v1 and C933 v35 and v186 with LF endings and one final newline reproduce the respective review digests.
The corresponding body of C345 v956 differs from the digest in R2163 and R2164.
Its selected decision records prose clarifications about the radius and integer inputs.
I checked the current circle and Poisson formulas directly and used the earlier findings only for comparison on those formulas.
I used the linked source inspections for normalization, boundary zeros and the strict reciprocity threshold without rereading the original publications or auditing their proofs anew.
I checked the applications of the cited project results without repeating their full upstream proofs or conducting a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0966_v3.md#origin) | Opening comparison, scope of both estimates and provenance links. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0966_v3.md#statement) | All input hypotheses, scales, distinct points, complex multipliers and both bounds. |
| [Finding](#finding) | [Contours](../../claims/Yin_C_G0966_v3.md#contours) | General polynomials, arbitrary measurable radii, cancellation, winding, Green averages and (3)–(4). |
| [Finding](#finding) | [Real roots](../../claims/Yin_C_G0966_v3.md#real) | Individual circles, parity recovery, thresholds, dyadic sums and (5)–(7). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0966_v3.md#consequences) | Normalization, both inequalities, fixed inputs, single real root and conditional record growth. |
| [Finding](#finding) | [S53](../../strategies/Yin_S_G0053.md#remainder) | Remainder topic and continuation link only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Referenced individual research scope only. |
| [Finding](#finding) | [Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and unrestricted objective only. |
| [Finding](#finding) | [Trace notation](../../claims/Yin_C_G0966_v1.md#statement) | Power polynomials, trace lift, measures, root costs and truncation. |
| [Finding](#finding) | [Trace identity](../../claims/Yin_C_G0966_v1.md#trace) | Degree and nonvanishing argument, lifted identity and order for complex multipliers. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0966_v1.md#wronskian) | Comparison in the opening and (3) with normalized complex entries, unrestricted common factors and degree ratio. |
| [Finding](#finding) | [Circle formula](../../claims/Yin_C_G0345_v956.md#statement) | Normalization, multiplicities and joint height identity only. |
| [Finding](#finding) | [Poisson extension](../../claims/Yin_C_G0345_v956.md#radial) | Formula (5), sign, kernel normalization and polynomial upper bound. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Strict minimum, eventual reciprocity and all-power degree preservation. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0933_v186.md#statement) | Both sides of (1) on shrinking sequences of degree twice the trace degree. |
| [Finding](#finding) | [Power orbits](../../claims/Yin_C_G0933_v8.md#powers) | Distinctness and trace degrees at exponents two and four. |
| [Finding](#finding) | [Derivative moment](../../claims/Yin_C_G0345_v902.md#derivatives) | Uniform common degree bound in (5) for the Wronskian argument. |
| [Finding](#finding) | [Reflected factors](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual boundary logarithm series including circle zeros. |
| [Finding](#finding) | [Length convention](../../claims/Yin_C_G0933_v181.md#statement) | Power hypotheses and determinant parameters in (7). |
| [Finding](#finding) | [Linear length](../../claims/Yin_C_G0933_v181.md#linear) | Lower determinant estimate with an even parameter asymptotic to the indicated cube root. |
| [Finding](#finding) | [Width convention](../../claims/Yin_C_G0345_v989.md#statement) | Gram matrix of successive shifts. |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0345_v989.md#width) | Upper estimate (9) at width equal to the degree. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, probability measure and monomial shifts. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) and integrable boundary zeros. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published page 169, strict multiplicative threshold in the record reduction. |
| [Finding](#finding) | [Trace decision](../../claims/Yin_C_G0966_v1.md#decision-cost) | Selection of the complex Wronskian estimate and trace calculation. |
| [Finding](#finding) | [Circle decision](../../claims/Yin_C_G0345_v956.md#decision-rational-prefix) | Selection of the radial formulas and recorded prose clarifications. |
| [Finding](#finding) | [Records decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected strict record argument only. |
| [Finding](#finding) | [Determinant decision](../../claims/Yin_C_G0933_v186.md#decision-angular-moment-separation) | Selected determinant estimate (1) only. |
| [Finding](#finding) | [R2592](Yin_R_G2592_v1.md#finding) | C966 v1 complex Wronskian estimate and trace algebra. |
| [Finding](#finding) | [R2163](Yin_R_G2163_v1.md#finding) | Comparison on the circle and reflection formulas only. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | Comparison on the same formulas and scope of the introductory qualifications. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict record properties and norm descent only. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | C933 v186 determinant normalization, estimates and hypotheses in (1). |
