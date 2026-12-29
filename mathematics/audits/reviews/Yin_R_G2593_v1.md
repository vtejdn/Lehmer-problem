---
author: Yin
---

# Limiting zeros and costs for powers of a fixed trace multiplier

<a id="finding"></a>
## Independent review of the complete argument

At 2026-12-29T06:05 UTC I reviewed the [second version](../../claims/Yin_C_G0966_v2.md#cost) for Sheng Yin as an isolated agent with no role in its development.
The inspected file before assessment had SHA-256 `7177BE937391A228CB0BFD29F5EE97AE9ACF3F3A753D0091ED6D247F96A452A8`.
I formed and reported my initial findings from the argument and necessary mathematical passages before consulting assessments, source inspections or the strategy context.
I then checked the cited interfaces, provenance and sources without relying on an earlier review verdict.

I find the statements and proofs valid for each fixed admissible \(D,Q,V\) and for the extension with each fixed monic integral \(W\).
The lower bound on \(I_R\) is absolute.
The asymptotics concern \(h\to\infty\) after fixing the input and multiplier factors.
They give no uniform onset along shrinking records and leave both the cost at \(h=0\) and the unrestricted gap open.

### Radius and coefficients

The recursion for \(Y\) has zero constant term and determines each next integral coefficient from lower ones.
Squaring the congruence for the polynomial part gives the required congruence modulo four.
Squarefreeness excludes a rational square root, and the truncation error contains only negative powers.
In the interpolation formula the monic germ is single valued near infinity, so permuting the large nodes leaves the coefficients invariant.
Their polynomial growth permits only a finite principal part at zero.
The powers \(j-dk\) for \(0\le j<d\) are distinct, and triangular comparison gives integral \(F_k\) starting at \(-\lfloor g/d\rfloor\).
A finite expansion would be rational.

Every component of \(\{|V|>r\}\) must reach the connected exterior of a large disk by the maximum principle.
Thus the substituted series squares to \(D\) throughout \(\{|V|>R\}\), excluding each simple zero there.
Conversely the fixed contours around a fiber give holomorphic interpolation even at multiple nodes whenever the germ extends there.
This proves the minimal radius description.
A singularity on the convergence circle requires a zero of \(D\) or a critical node, giving the other side of (1).

At multiplicity \(m_0\) the worst exponent is \(-(m_0-1)/m_0>-1\).
Consequently a genuine singularity has a nonintegral power, and the least such exponent over all boundary singularities gives \(b>0\).
Removing the principal part and the stated fractional powers leaves \(a\) continuous angular derivatives, since each remaining fractional exponent exceeds \(a\).
Integration by parts gives \(O(R^k k^{-a})\).
For a removed exponent \(\gamma\), successive coefficients after rescaling by \(k^{\gamma+1}\) and removing the location factor have ratio \(1+O(k^{-2})\) and never vanish.
This verifies (5) with all ties retained and rules out \(R=1\) by integrality.

### Cancellation and limits

The matrix with entries \(\eta_j^l\) for \(1\le l\le q\) is a Vandermonde matrix times an invertible diagonal matrix.
For all sufficiently large \(h\) at least one of \(F_{h+1},\ldots,F_{h+q}\) therefore has norm at least a fixed positive multiple of \(R^h h^{-b}\).
The first nonzero term in that block gives a power loss between \(1\) and \(dq\), and the factor \(-2V^hf\) in \(4B_h\) gives the sign and factor in (7).
The first nonzero term need not be the large one.

On any convergent phase subsequence, reduction modulo each denominator in (8) precludes an identically zero sum, including at a fiber with repeated nodes.
The interior terms with \(k<h/2\) together decay exponentially up to a polynomial factor on each compact subset.
The two remaining geometric sums have ratios \(V/(R\eta_j)\) and \(R\eta_j/V\), respectively, with the latter starting at exponent one.
This explains the opposite signs in (9).
Inside the level curve the term \(DV^{2h}/K_h^2\) tends to zero, while outside it \(E_h/V^h\) tends to zero.
The resulting limits \(H^2/4\) and \(Hf/2\) under the two normalizations give (10) away from the level set and finitely many zeros.

On compact sets the exponential upper bound controls the positive parts.
The individual negative logarithms have bounded second moments uniformly in the root, by disk integration for area and by the \(O(r)\) arc bound applied to both reciprocal factors on the circle.
The triangle inequality, integrality of the nonzero leading coefficient and bounded degree divided by \(h\) give uniform integrability in both measures.
The exceptional set is null for both, and every subsequence has a further subsequence with convergent phases and the same logarithmic limit.
This verifies full \(L^1\) convergence and (2).
The distributional flux is \(2\pi\) per zero.
The same local logarithm bounds justify integrating over bounded fibers, with multiplicities, after testing against a smooth function.
Convergence of total masses to \(d\) prevents loss at infinity, and the real interval receives zero limiting mass since only two phases can contribute.

For \(V=t-2\) the large block entries are scalars and attain the leading coefficient rate infinitely often, or eventually at every index with a unique farthest root.
For \(t^2-4\) the only additional candidate is the modulus of \(V(0)\).
The two lifts are \((z-1)^2\) and \((z^2-1)^2\).
Multiplication by \(W\) preserves the extension radius since division off its zeros has square \(D\) and hence stays locally bounded there.
The extra zeros can change local powers but preserve the exponent bound and nonrationality.
Finally the phase inequality follows by squaring and bounding both \(1\) and \(|v|\) by their maximum.
The constant term of \(1+v\) is two, and the averaged logarithm in the subtraction is strictly less than \(\log 4\) since \(d\ge1\).

### Inputs and source completeness

I found the cited sources adequate for their uses.
Strict degree minimality excludes power degree loss since the relative norm would have smaller degree and positive total logarithmic measure at most the record value.
Below Smyth's threshold the irreducible minimizer is reciprocal, so the two powers give distinct irreducible traces by degree preservation and unequal positive measures.
The congruence of the constant-one reversals descends by the highest Laurent power, giving \(D\equiv Q_2^2\bmod 4\).
I checked these passages without using the earlier Wronskian bound.

I used the recorded Den09, Hay59 and Smy71 inspections at the indicated scopes without reauditing the original proofs.
For Jensen's formula the same mean is obtained from \(R-V(t)z\) by reversing the circle parameter.
Its center value is \(R>0\), including when \(V(t)=0\), and boundary zeros are allowed.
I checked the title, edition and printed pages 436–437 of Flajolet and Sedgewick's electronic edition of 26 June 2009 directly.
Theorem VI.14, (77), and the subtraction in (79)–(80) establish the attribution.
The last sentence of the proof on page 436 prints the weaker \(o(n^k)\) where (77) gives \(o(n^{-k})\).
The preceding integration by parts with angular derivatives already supplies the \(O(n^{-k})\) estimate proved locally after rescaling.
I did not review other transfer results, unrelated parts of the input Claims or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0966_v2.md#origin) | Fixed factors and comparison with varying records. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0966_v2.md#cost) | All input hypotheses, integrality, nonvanishing, degree, (1)–(3) and exterior count. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0966_v2.md#expansion) | Interpolation, integral expansion, both radius bounds, extension criterion, fractional powers, (5) and strict radius. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0966_v2.md#cancellation) | Equations (6)–(9), tied phases, bounded degree loss and both locally uniform limits. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0966_v2.md#limits) | Equation (10), both integrability arguments, circle mean, Laplacian, weak convergence and interval mass. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0966_v2.md#examples) | Endpoint cases, scalar equality and limit, fixed prefactor, multiplier measure, absolute bound and order of limits. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the stated continuation only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison with the unrestricted total measure problem only. |
| [Finding](#finding) | [Remainder test](../../strategies/Yin_S_G0053.md#remainder) | Origin of the trace construction and multiplier question only. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima, reciprocity threshold, degree descent and the conditional sequence. |
| [Finding](#finding) | [Power traces](../../claims/Yin_C_G0966_v1.md#statement) | Trace lift, root cost and admissible second and fourth powers. |
| [Finding](#finding) | [Trace congruence](../../claims/Yin_C_G0966_v1.md#trace) | Descent modulo four and selection of the monic square root. |
| [Finding](#finding) | [Trace fields](../../claims/Yin_C_G0933_v8.md#powers) | Distinct irreducible integral traces of the two powers. |
| [Finding](#finding) | [Dyadic levels](../../claims/Yin_C_G0858_v4.md#construction) | Reversal identity and congruence of levels one and two. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding count and total measure in (17)–(18). |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169, strict threshold for the nonzero algebraic integer of positive measure. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded edition, scope and endpoint qualification. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability convention, total logarithm, integrability and root formula. |
| [Finding](#finding) | [Jensen's formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2), nonzero center and zeros on the circle. |
| [Finding](#finding) | [Darboux attribution](../literature/FS09/readme.md#edition) | Edition and scope of the method attribution. |
| [Finding](#finding) | [Theorem VI.14 and example](../../literature/pdf/FS09--author.pdf#page=452) | Electronic edition, PDF pages 452–453, printed pages 436–437, (77) and (79)–(80). |
