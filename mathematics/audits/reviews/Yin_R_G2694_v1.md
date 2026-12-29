---
author: Yin
---

# Independent review of simultaneous irreducibility for a fixed reciprocal polynomial

<a id="finding"></a>
## The trace criterion and the density of integral directions

At 2026-12-29T15:52 UTC I completed the mathematical review for Sheng Yin of all six sections of [version 13](../../claims/Yin_C_G0980_v13.md#statement), including (1)–(5).
The file before assessment had SHA-256 `CA5F84D91C9C61F902316423D261EB2834BF97A7F585CB6CEFFE06D8052AD393`.
I worked as an isolated Codex agent outside proof development and received no proof discussion or author defense.
I reported my initial findings from the candidate and the necessary mathematical inputs before consulting prior assessments or review findings.
I find both implications, the local positive lower proportion and the example valid for the stated hypotheses.
The denominator cutoff \(D\) is fixed before choosing the intervals and directions.

### Necessity on the original polynomial

The trace polynomials for \(z^j+z^{-j}\), \(1\le j<n\), together with \(1\), form an integral basis through degree \(n-1\) by triangularity with diagonal one.
Thus the free integer coefficients give exactly the integral \(J\), with \(v_n\) entering as the constant summand.
For \(x=p/u\) in (1), the nonzero integer \(E=u^nT(x)\) gives a unique rational parameter in (3) of reduced denominator at most \(|E|\).
If this parameter is in the positive interval, the conjugate pair supplies the proper quadratic factor there.

Writing \(R=B/A=b/a\) gives \(Y=2(R+1)/(R-1)\), so \(Y\to X>2\) along any sequence approaching the maximum.
The monic member at \(Y+2\) bounds \(hV\) in each coefficient, since its roots have modulus one and \(P\) is fixed.
Fix any convergent subsequence of \(hV\).
For every \(-2\le w\le2\), continuity of the roots at \(t=Y+w\) along this subsequence gives only circle roots at the limiting parameter \(X+w\).
The limiting direction must be nonzero since \(m(P)>0\).
The limiting interval has length four, so equality in the slit bound fixes that direction as \(V_0\) without a further scale factor.
All subsequential limits agree, giving convergence of the normalized directions.

At either point of trace \(x\) in (1), \(P(z)\ne0\) excludes a zero of \(C\), and stability excludes zeros of \(B_0,B_0^\sharp\) on the circle.
Dividing the maximizing identity by \(V_0\) gives \(-P/V_0=X-U-U^{-1}=X-2\operatorname{Re}U\).
If \(U\ne\pm1\), this parameter is strictly interior.
The nearby parameters \(-P/(hV)\) are real by the trace identity and eventually interior as well.
The change \(q=1/(ht)\) then puts (3) in the original interval, contradicting irreducibility.
One offending trace suffices, even if the full set in (1) is infinite.

### Counting on a fixed box

Simplicity persists uniformly by local uniqueness under inverse conjugation and compactness of the parameter interval.
The finitely many circle zeros of \(P\) remain disjoint from the zeros of every direction in a small closed box.
The compact set of occurring traces therefore avoids the zeros of \(T\), giving one lower bound \(\gamma>0\).
Only denominators with \(u^n\le D/\gamma\) could still yield (1), and the corresponding finite exclusions persist on a smaller box.
Dividing \(qP+V\) by \(K\) transfers the conclusion to \([KA,KB]\) for \(V/K\) in that box.

For any reduced trace that can occur, \(E\equiv p^n\bmod u\) gives \(\gcd(E,u)=1\).
In the class (5), \(u^nJ(p/u)\equiv u^n\bmod l\), which prevents any cancellation against \(E\) for \(u\le U_0\).
For \(U_0<u\le Y\), solvability of the divisibility for \(c\) forces \(\gcd(E,l)\mid c\).
The permitted indices in the \(v_n\) progression then form one class modulo \(|E|/\gcd(E,cl)\), since the step is \(clu^n\).
The bound \(\gcd(E,cl)\le c\gcd(E,l)\le c^2\) allows the choice of \(U_0\) independently of the subsequent modulus.
At fixed \(Y,l\) the rounding errors vanish as \(K\to\infty\), and summing over \(p,u,c\) costs under \(1/4\) by the convergent tail of \(\sum u^{1-n}\), including \(n=3\).

Primes dividing \(l\) cannot divide \(v_n\), and the other fixed primes have limiting proportions \(p^{-n}\) for divisibility of the entire vector.
For nonzero vectors of size \(O(K)\) only \(p=O(K)\) can occur, giving \(O((K/p)^n)\) vectors per prime even without the congruence.
With \(l\) fixed, the normalized tail thus tends to zero as the prime cutoff increases.
The total loss is below \(1/4\) since \(\sum_{j\ge2}j^{-3}<2^{-3}+\int_2^\infty x^{-3}\,dx=1/4\).
A common prime divisor of the coefficients of \(aP+cV\) would divide \(a\) and be coprime to \(c\), contradicting the resulting primitivity of the vector.

After clearing a rational factorization and removing contents, Gauss's lemma gives a primitive integral product, so the remaining scalar is one with positive leading coefficients.
The roots \(1,-1\) would have even multiplicity by the trace identity and hence are absent.
Pairing conjugates makes each factor reciprocal of even degree with constant coefficient equal to its leading coefficient.
The coefficient bounds leave \(O_n(u^r v^s)\) pairs with no coprimality assumption on \(u,v\).
For fixed \(c\) each pair determines \(a=uv\) and \(V\), so summing over \(uv\le DBK\) already accounts for all numerators.
For \(r\ge2\) the sum over \(v\) leaves the exponent \(r-s-1\le-1\) on \(u\) and \(s+1\le n-1\) on \(K\).
For \(r=1\) primitivity identifies \(u\) with the reduced trace denominator, leaving only \(u>Y\) and exponent \(1-n\).
The resulting tail divided by the size of the congruence class tends to zero as \(Y\to\infty\) after the upper limit in \(K\), with \(l\) fixed.
The class itself has limiting proportion \(l^{-n}>0\) in each fixed open box, proving the asserted positive lower proportion among all vectors there.

### Sufficiency and the example

The quotient \(U\) vanishes at zero and has unit modulus on the circle, so its two rational equations \(U=\pm1\) have only finitely many solutions.
Under (2) all exceptional traces therefore form a finite set and occur for the maximizing pencil only at the two extreme parameters.
Their exclusion is open on any closed interior interval.
I checked the even-degree approximation in version 12 directly, including repeated fixed traces.
After removing \(C\), the two distinct interior target values and the positive angular derivative give simple roots.
At each insertion, the affine value \(H_t(c)\) has at most one zero unless it vanishes throughout the interval, in which case simplicity keeps the derivative sign constant.
Thus a single sign of the perturbation splits all collisions, and at \(c=\pm2\) the fixed nonzero endpoint sign moves the added root inward.
Compactness gives one tolerance per insertion and the finite list allows arbitrarily small total error.
The direction \(z^n\) avoids every root of \(P\), so each common-root condition defines a proper subspace that can be avoided while preserving simplicity and the finite exclusions.
Inverting a rational interior interval preserves its ratio, and the density result applies for every sufficiently large integer scale with that interval fixed.
Taking successively closer interior endpoints and sufficiently large scales gives rational endpoints with arbitrarily large lower endpoint.

With one disk root, \(B_0=1\) gives \(U=\sigma z\), excluding \(U=\pm1\) at every trace strictly between \(-2\) and \(2\).
In the example, expansion by the trace recurrence gives the displayed \(T\), with values \(-1,3/32,-1,3,-1,-1\) at \(-2,-3/2,-1,0,1,2\), respectively.
The four distinct interior roots and one root beyond two exhaust the degree, so the circle roots are simple and there is exactly one disk root.
The trace \(1\) has \(E=-1\), forcing \(z^2-z+1\) at an integral parameter for all sufficiently close approaches.
For the comparison with version 10, choose the ratio threshold below the maximum and fix \(D\).
All sufficiently large multiples \(L\) of twelve then allow \(h=\ell=1\) since \(D^2\le 2^{5L/2}\) eventually.
Substitution preserves total measure by the root product, giving the same limiting ratio.

### Source evidence and limits

I checked the decisions and independent findings for versions 9, 10 and 12 at the uses below.
Version 12 had no assessment when I first checked it, and its subsequent decision selected the independently reviewed argument with the same mathematical text.
I accept the recorded inspections of Deninger, Section 1, for total logarithmic measure including circle roots, and Hungerford, Lemma III.6.11, for products of primitive polynomials over \(\mathbb Z\).
I found no unresolved source issue for these uses.
I did not re-audit the original publications, independently reconstruct the logarithmic-form bound behind the power-substitution comparison, or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0980_v13.md#statement) | Every stated fixed integral target of degree \(2n\), \(n\ge3\), arbitrary multiplicities, each fixed positive \(D\), both requirements, equivalence, rational endpoints, scale and one disk root. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_G0980_v13.md#necessity) | Formula (3), compactness, normalized rigidity and each interior exceptional trace. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0980_v13.md#density) | All three hypotheses, uniform lower bound, (4)–(5), order of cutoffs, congruences and primitivity. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_G0980_v13.md#factors) | Every degree split, count for unrestricted coefficients, quadratic tail and positive lower proportion in each sufficiently small fixed box. |
| [Finding](#finding) | [Sufficiency](../../claims/Yin_C_G0980_v13.md#sufficiency) | Finite trace exclusions, approximation on closed interior intervals, inversion and dilation. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0980_v13.md#example) | Trace identity, signs, root count, forced quadratic and comparison after substitution. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, root product and multiplicities. |
| [Finding](#finding) | [Gauss's lemma](../literature/Hun74/readme.md#primitive-products) | Primitive products over the integers after clearing denominators. |
| [Finding](#finding) | [Stable transform](../../claims/Yin_C_G0980_v2.md#bound) | Stability and strict degree bound in (2) for the normalized disk factor. |
| [Finding](#finding) | [Summand](../../claims/Yin_C_G0980_v2.md#equality) | Sign, circle multiplicities and reversal in the maximizing formula. |
| [Finding](#finding) | [Ratio](../../claims/Yin_C_G0980_v9.md#interval) | Optimal ratio with multiplicities for the real pencil. |
| [Finding](#finding) | [Slit map](../../claims/Yin_C_G0980_v9.md#slit) | Upper bound and uniqueness of the normalized direction at equality. |
| [Finding](#finding) | [Maximizer](../../claims/Yin_C_G0980_v9.md#direction) | Formula (5), stable factor, unit modulus, sign and parameter interval. |
| [Finding](#finding) | [Interior roots](../../claims/Yin_C_G0980_v9.md#rational) | Positive angular derivative and simple-root persistence under reciprocal perturbations. |
| [Finding](#finding) | [Power substitution](../../claims/Yin_C_G0980_v10.md#statement) | Example with simple circle roots, ratio before the multiple of twelve, fixed cutoff and sufficiently large scale. |
| [Finding](#finding) | [Coefficient bounds](../../claims/Yin_C_G0980_v10.md#count) | Circle-root bounds alone for the unrestricted factor count. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0980_v10.md#quadratic) | Monic recurrence, integral change of basis and middle coefficient without prescribing \(v_1\). |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0980_v12.md#statement) | Arbitrary fixed circle multiplicities, even degree, arbitrarily close coprime directions and closed interior intervals. |
| [Finding](#finding) | [Insertion](../../claims/Yin_C_G0980_v12.md#insertion) | Uniform choice at isolated and persistent collisions and at both trace endpoints. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0980_v12.md#approximation) | Repeated insertions, simplicity on the whole interval and avoidance of common roots in even degree. |
| [Finding](#finding) | [Interval decision](../../claims/Yin_C_G0980_v9.md#decision-interval) | Selected maximum, rigidity and direction. |
| [Finding](#finding) | [Interval review](Yin_R_G2690_v1.md#finding) | Independent coverage of the optimal ratio, slit map, construction and persistence. |
| [Finding](#finding) | [Substitution decision](../../claims/Yin_C_G0980_v10.md#decision-simultaneous) | Selected simultaneous result for the comparison and the two elementary interfaces. |
| [Finding](#finding) | [Substitution review](Yin_R_G2691_v1.md#finding) | Independent coverage of the substituted theorem, factor estimates and trace arithmetic. |
| [Finding](#finding) | [Splitting decision](../../claims/Yin_C_G0980_v12.md#decision-insertion) | Selected approximation in even degree. |
| [Finding](#finding) | [Splitting review](Yin_R_G2693_v1.md#finding) | Independent coverage of the insertion argument, uniform approximation and coprimality. |
