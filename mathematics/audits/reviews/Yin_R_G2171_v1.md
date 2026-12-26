---
author: Yin
---

# Independent review of the rational two-block construction in C345 v963

## Finding

At 2026-12-26T13:20 UTC I independently reviewed the entire [working candidate](../../claims/Yin_C_G0345_v963.md#statement) for Sheng Yin as a Codex agent in a separate context with no role in proof development.
The SHA-256 of the file reviewed was `E80290EE79BC8E42EEF470F4386357D73F2B8305AC7EC083325706C5517F14F2`.
I first formed my findings from the candidate and the mathematical passages of its cited inputs.
These passages included the source units' own qualifications and a reference in v959 to a review of a different irreducibility argument.
I then checked the relevant source evidence, selected decisions and review findings at the scopes below.
I received no development dialogue, author defense or earlier verdict on v963.

I find (1), all three additional assertions and both asymptotic examples proved for every power of two \(n\ge4\), every integer \(2\le r<n\), every odd prime \(p\) and independently prescribed \(H,\epsilon>0\).
The observation about bounds on line 155 needs the uniform interpretation detailed below.
This qualification affects no assertion in the statement.
This is an intermediate proof review and makes no Claim or Task decision.

### Exact gap and coefficient

Under \(\nu\), the polynomials \(D_j\) correspond to \(2\cos jt\), including the nonzero constant \(D_0=2\).
They form an orthogonal basis through degree \(n\) by triangularity and Fourier orthogonality.
Thus the first \(b=n-r\) vanishing moments kill exactly the coordinates of degrees below \(b\), and monicity fixes the coefficient of \(D_n\) at one.
Each remaining term lifts to \(a_j(z^j+z^{2n-j})\).
Since \(b\ge1\) and \(a_r\ne0\) as checked below, exactly \(2b-1\) consecutive coefficients vanish between the blocks, including the single central zero for \(r=n-1\).

The weight \((2-x)^r\,d\nu\) is positive on every interior interval, so its moment matrix on degrees below \(b\) is positive definite.
If the monic orthogonal \(T_b\) changed sign at fewer than \(b\) interior points, the product of the linear factors at just those points would be an admissible test polynomial giving an integral of strict sign.
All \(b\) roots are therefore simple and interior, so \(T_b(2)>0\).
The factor \((-1)^r\) in \((x-2)^r\) preserves the vanishing moments.
Since \(2\cos t-2=-t^2+O(t^4)\), the order at zero is exactly \(2r\).

For \(u_j=(n-j)^2\) and \(Q(X)=\prod_{i=0}^r(X-u_i)\), the even derivatives give the rows \(u_j^\ell\) for \(0\le\ell<r\) after removing \(2(-1)^\ell\).
Interpolation of \(X^\ell\) at the \(r+1\) distinct nodes gives \(\sum_j u_j^\ell/Q'(u_j)=0\) by comparing the coefficients of \(X^r\).
Any \(r\) columns have full rank, so normalization gives \(a_j=Q'(u_0)/Q'(u_j)\).
The nodes decrease, giving sign \((-1)^j\).
In particular cancellation of the two factorials gives
\[
 a_r=(-1)^r\prod_{i=1}^r\frac{2n-i}{2n-r-i+1}.
\]
The smallest denominator is \(2b+1\).
For \(2\le r<n\), each \(t_i=(r-1)/(2n-i)\) lies strictly between zero and one and \(-\log(1-t_i)>t_i>(r-1)/(2n)\).
Hence the initial logarithm exceeds \(r(r-1)/(2n)\), leaving strict room for the claimed \(r(r-1)/(4n)\).
At \(r=1\) this strict estimate would fail, and at \(r=n\) the two central terms would coincide.

### Separation and approximation

The system for the lower coefficients of \(T\) has entries \(\int x^{k+\ell}W\,d\nu\) for \(0\le k,\ell<b\) and right side \(-\int x^{k+b}W\,d\nu\).
At \(W=(x-2)^r\) the matrix is \((-1)^r\) times the invertible matrix above.
Continuous dependence therefore preserves opposite signs at the ends of \(b\) disjoint closed intervals inside \((-2,2)\) around the roots of \(T_b\).
The degree forces one simple root in each.

To check the simultaneous choices, take the roots of \(W\) to be \(2+s\) and \(2-ks\) for \(1\le k<r\).
For small \(s>0\) the lower roots lie strictly between all those intervals and \(2\), and \(s<2\cosh\epsilon-2\).
Then \(S(2)=-(r-1)!\,s^r T(2)<0\) tends to zero, so \(0<|S(2)|<e^{-H}\) holds together with the coefficient bound and sign.
Fix such an \(s\) before choosing new disjoint sign intervals around all \(n\) roots, each closed inside its required open range.
The signs and strict inequalities persist in the full coordinate space \((a_1,\ldots,a_r)\) of (2) by continuity.
This requires no assertion that the map from \(W\) has open image.
Rounding each coordinate to a multiple of \(2/p^h\) costs at most \(p^{-h}\) per coordinate, so a single sufficiently large \(h\) works with \(a_0=1\) unchanged.
The gap is built into these coordinates throughout.

### Roots, fields and integral cost

Each trace root \(x\) gives the factor \(z^2-xz+1\).
Avoiding both endpoints gives distinct roots in each pair, and different traces give disjoint pairs.
There are \(n-1\) nonreal unit pairs and the pair \(e^{\pm u}\) with \(0<u<\epsilon\).
For \(P,A,DP\) the constant terms are nonzero.
The centered Jensen formula counts interior roots with weight \(-\log|\alpha|\) and allows integrable logarithmic singularities on the circle.
Substituting the product formula for the constant term gives the displayed leading-coefficient formula, so \(m(P)=u\) and \(m(A)\ge\log|a_r|\) in natural logarithms without degree normalization.

Since \(p\) is odd, all \(a_j\) with \(j>0\) reduce to zero modulo two, giving \(P(z)\equiv 1+z^{2n}\).
In \(\mathbb Z_{(2)}[z]\) the translate \(P(1+z)\) reduces to \(z^{2n}\) by the power-of-two hypothesis, and \(P(1)=2(1+\sum_{j=1}^r a_j)\) has valuation one.
The minimum coefficient valuation is additive because after scaling both inputs to minimum zero their reductions have nonzero product in \(\mathbb F_2[z]\).
In a monic rational factorization both minima are nonpositive and sum to zero, hence both vanish.
Positive-degree factors would reduce to monic powers of \(z\) of positive degree, giving constant term valuation at least two in the product.
This proves irreducibility since translation is invertible.
A common nonconstant factor of the blocks would divide \(P\) with degree at most \(r<2n\).

For each \(j\ge1\) the power map on the \(2n\) roots is equivariant for the splitting-field Galois group.
Transitivity transports the singleton fiber over \(e^{ju}\), unique by modulus, bijectively to every other fiber over the image.
Thus each \(\alpha^j\) has \(2n\) conjugates and the inclusion \(\mathbb Q(\alpha^j)\subseteq\mathbb Q(\alpha)\) is equality.
The polynomial was fixed before \(j\) was chosen.

The least denominator is a power of \(p\) by taking the least common multiple of the reduced denominators.
Since \(1\le |DP(1)|=D|S(2)|<De^{-H}\), it satisfies \(\log D>H\) regardless of cancellation in rounding.
Any common integer divisor greater than one of the coefficients of \(DP\) would divide its leading coefficient \(D\) and contradict minimality.
Thus even the primitive integral polynomial has \(m(DP)=\log D+u>H\).
In fact \(D>1\) forces \(D\ge p\ge3\), so even varying \(H\) cannot give arbitrarily small positive measures for these integral polynomials.

### Scope of the concluding observation

For \(r=\lfloor n^{3/4}\rfloor\) the lower bound is asymptotic to \(\sqrt n/4\) while \(r/(2n)\to0\).
For \(r/n\to c\in(0,1)\) it is asymptotic to \(c^2n/4\).
In particular \(r=n/2\) fixes the relative separation \((2n-2r)/(2n)=1/2\), and one can still take \(\epsilon=1/n\).
The count of missing coefficients divided by the degree is then \((n-1)/(2n)\), also bounded away from zero.
Thus no uniform upper bound for \(m(A)\) follows from that relative separation and any fixed positive upper bound on \(m(P)\).

The broader literal reading of line 155, excluding every finite function of the exact value \(u=m(P)\), would be false on the asserted monic irreducible class.
Indeed \(P\) is the minimal polynomial of \(e^u\), so \(2n=[\mathbb Q(e^u):\mathbb Q]\).
On the circle \(|A|\) is bounded by the sum of the absolute coefficients of \(P\), at most \(\prod_\alpha(1+|\alpha|)\le 2^{2n}e^u\) by expansion over its roots.
Consequently \(u+[\mathbb Q(e^u):\mathbb Q]\log 2\) is a finite pointwise bound on this class.
It need not remain bounded as \(u\downarrow0\).
The uniform statement above captures the obstruction established by (1).

### Source and local evidence

I accept the centered formula at the scope of Hay59, Part I, §1.2, printed pages 1–4, especially (1.2), using the unit's account of the boundary proof and the defective electronic theorem display.
Theorems 2.1 and 4.1 in Con26d on pages 2–4 concern monic integral input.
The translated rational polynomial need not be integral, and clearing its denominator loses monicity.
The citation identifies the classical argument, while the local valuation proof supplies the required extension.
I found the source evidence adequate for these uses through the cited units and did not reinspect the original publications or the Conrad appendix.

The statements in v332 and v337 concern integral inputs and serve only for comparison.
The only parallel with v959 used in the proof is the argument about the orbit of the powers.
I checked that inference directly without importing its separate construction or irreducibility criterion.
The decisions and earlier findings below were checked only for these interfaces and supply no review of v963.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v963 statement](../../claims/Yin_C_G0345_v963.md#statement) | All parameters, (1), the three additional assertions and both width regimes. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0345_v963.md#trace) | Equivalence (2), support, weighted moments and interior simple roots. |
| [Finding](#finding) | [Last coefficient](../../claims/Yin_C_G0345_v963.md#coefficient) | Derivatives, normalized interpolation, sign and strict logarithmic estimate. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0345_v963.md#open) | Invertibility, disjoint intervals, both endpoints and simultaneous strict inequalities. |
| [Finding](#finding) | [Arithmetic and conclusion](../../claims/Yin_C_G0345_v963.md#arithmetic) | Approximation, lifting, measures, irreducibility, coprimality, powers, primitive denominator and the uniform interpretation of line 155. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2), multiplicities, boundary zeros and sign conventions. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Classical Eisenstein attribution and the monic integral hypothesis. |
| [Finding](#finding) | [Conrad statements](../literature/Con26d/Yin_U001.md#source-and-inspection) | Theorems 2.1 and 4.1 and the reduction of monic factors. |
| [Finding](#finding) | [Conrad locator correction](../literature/Con26d/Yin_U001.md#actual-statement-locator-correction) | Monic theorem distinguished from the separate nonmonic remark. |
| [Finding](#finding) | [C345 v959](../../claims/Yin_C_G0345_v959.md#orbit) | Equal power fibers and field degrees only. |
| [Finding](#finding) | [v959 decision](../../claims/Yin_C_G0345_v959.md#decision-integral-prefix-rational-example) | Selection of the orbit argument and R2166. |
| [Finding](#finding) | [R2166](Yin_R_G2166_v1.md#finding) | Singleton exterior fiber and simultaneous validity for all powers in v959. |
| [Finding](#finding) | [C345 v332](../../claims/Yin_C_G0345_v332.md#statement) | Integral rows and relative width in the introductory comparison. |
| [Finding](#finding) | [v332 decision](../../claims/Yin_C_G0345_v332.md#decision-primitive-relative-band-gap-reviewed) | Selected comparison and its review scope. |
| [Finding](#finding) | [R562 v332](Yin_R_G0562_v332.md#primitive-relative-band-gap-review) | Scope of the integral comparison and phase-zero gap. |
| [Finding](#finding) | [C345 v337](../../claims/Yin_C_G0345_v337.md#statement) | Integral end blocks, relative width and irreducible threshold for comparison. |
| [Finding](#finding) | [v337 decision](../../claims/Yin_C_G0345_v337.md#decision-sharp-two-band-threshold-reviewed) | Selected threshold and its review scope. |
| [Finding](#finding) | [R562 v337](Yin_R_G0562_v337.md#sharp-two-band-threshold-review) | Integral hypothesis and the narrow-width irreducible lower limit. |
