---
author: Yin
---

# Review of Pisot norm reduction at the fourth roots of unity

<a id="finding"></a>
## The fourth-root weights determine the full range of integer subtractions

At 2026-12-11T10:11 an agent for Yin independently reviewed all four sections of G0147 v176.
The reviewer took no part in developing the proof and received the fixed candidate and review assignment without development discussion, author explanations or a previous finding on v176.
The reduction preserves the Salem factor throughout the stated range, and its threshold is necessary for this particular transformation.

Theorem 7.1 in the retained McKee–Smyth text assigns \(z^2+1\) to the positive sign and \(z-1\) to the negative sign, with a separate Pisot polynomial for each choice.
For a witness \(A=z^k f\) its reversal is \(f^*\), so the effective delay is \(k+1\).
The left side has measure exactly \(\tau\).
The uniform higher-delay gap therefore excludes every positive \(k\) sufficiently close to one.
The degree of a linear or reciprocal quadratic seed return is too small to contain a Salem minimum of degree at least four.
For the remaining nonreciprocal seeds the opposite-sign return has an exterior root above the seed, and the least Pisot number gives a uniform lower bound greater than one.
Thus the sign selects the indicated constant term for every remaining witness.

Writing \(d=\deg T\), degree comparison gives \(\deg A=d+1\) and \(\deg P_a=d+2\).
Reversal at this last degree gives \((1-z)A^*+az(1+z)T\), so the terms containing \(a\) cancel in \(zP_a-P_a^*\).
Coprimality of \(T\) and \(A\) and the sign of \(T(1)\) show that for \(a>0\) the only possible circle zeros are \(i,-i\).
At \(i\), solving \(P_a(i)=0\) gives \(a=A(i)/(iT(i))\).
The numerator \(A^*-zA\) of \(J\) takes the value \(-2i A(i)\) there.
Division first by the derivative \(2iT(i)\) of its denominator and then by the kernel residue \(-2i\) gives \(w=A(i)/(2iT(i))\).
The individual-seed angular derivative calculation gives \(w>0\) at any norm under these matched-return hypotheses.
Thus \(b=2w\) is real and lies in \(\mathbb Q(i)\), proving rationality.

At \(a=0\) the simple root at one has velocity \(-2T(1)/A(1)<0\), so it enters the open disk on the positive real radius.
All other roots of \((z-1)A\) start strictly off the circle.
The fixed return precludes any additional crossing for \(0<a<b\).
At \(b\), continuity bounds the strict exterior count by one, and \(P_b(1)<0\) forces a real exterior root.
Both circle roots there are simple because a multiple circle root of a real polynomial is also a multiple root of its reversal, whereas the fixed return is simple at \(\pm i\).
For integral \(0<a\le\min(q-1,b)\), the polynomial after possible endpoint division is monic with nonzero constant \(a-q\), exactly one exterior root of multiplicity one and all its other roots in the open disk.
Any further monic factor would have constant term a nonzero integer of modulus strictly less than one.
This proves irreducibility and the new absolute norm, and the remaining return is \((z-1)(z^2+1)T\) in the interior and \((z-1)T\) at the endpoint.
At zero the factor \(z-1\) reverses with sign minus, recovering the original positive normalized quotient.
At \(b\) the factor \(z^2+1\) reverses with sign plus, preserving the negative normalization.

The difference of the two \(J\)-transforms is \(2az(1+z)/((1-z)(1+z^2))=aH_1-B_a\).
Consequently each fourth-root weight drops by \(a/2\), while the weight at one increases by \(a\).
For \(b<a\le q-1\) there is no common circle zero and both fourth-root weights are negative, contradicting the positive kernel weights required of a matched Pisot minimum.
The identity \(2zK^0=1-z^2-(1-z)^2J\) gives \(K_a^0-K^0=-B_a\).
Since \(B_a\) is regular at \(1/\tau\), the complete principal part is preserved.
The smallest attainable norm on this range is \(q-\min(q-1,\lfloor b\rfloor)=\max(1,\lceil q-b\rceil)\).
Along any sequence of Salem numbers tending to one a bounded subsequence of these new norms would violate the fixed-norm gap, since each new matched return has measure precisely that same \(\tau\).
This proves divergence of \(q-b\) for every choice of the positive-sign representations.

As an exact endpoint check take \(T=z^4-z^3-z^2-z+1\) and \(A=z^5-4z^4-z^3-z^2+z+3\).
The roots of the trace polynomial \(u^2-u-3\) lie respectively in \((-2,2)\) and \((2,\infty)\).
Modulo two \(T\) becomes the irreducible quartic \(\Phi_5\), so \(T\) is a Salem minimum.
Direct multiplication gives the required positive-sign return, and evaluation gives \(q=3,\ b=1\).
At \(a=1\) the transformed polynomial equals \((z^2+1)(z^4-4z^3+2z^2+2z-2)\).
For \(A\), this quartic, and \(P_2\) respectively, the first columns of the Routh tables after substituting \(z=(1+x)/(1-x)\) and clearing the denominator have signs \(++----,\ ++---,\ ++-+++-\).
All entries of these columns are nonzero and none of these polynomials vanishes at \(-1\).
Thus the first two each have one exterior root and the excluded subtraction at \(a=2\) has three.

Here the measure represents \(K\) itself, so the original mass is \(q+1+t/2\).
The residue multiplier at \(\xi\) is \(1+t/2-\Re\xi\), giving original mass \((1+t/2)b/2\) at each fourth root.
The rational Herglotz transform has purely imaginary boundary values off its simple circle poles, so its measure consists exactly of their kernel weights.
Combining the changes in \(K^0\) and \(J\) yields the measure change \(-(1+t/2)\beta_a+(ta/2)\delta_1\) in \(K_a\).
Both this corrected measure and \(\mu-\beta_a\) have mass \(q-a+1+t/2\) and are positive on \(0\le a\le b\).
The moments of \(\beta_a\) are \(a\cos(n\pi/2)\), including the zeroth moment.
The Salem minimum has no torsion root, so the remaining mass is \(m_{\rm nt}=q+1+t/2-(1+t/2)b\).
Rearrangement gives the stated divergence of \(m_{\rm nt}+(t/2)(q-1)\) and, when \(tq\) stays bounded, of \(m_{\rm nt}\) itself.

In the negative-sign branch the sole possible torsion point is one and the \(J\)-weight there is positive.
Every dominated positive measure is supported on the same finite set of circle poles as \(\mu\).
If it or its double has integer moments, the finite exponential sum of these moments satisfies a linear recurrence with nonzero first and last coefficients.
Finitely many bounded integer states and reversibility give bilateral periodicity.
The Vandermonde matrix of the distinct bases applied to differences at a period forces each positive-weight base to be a root of unity.
Thus the dominated measure is \(c\delta_1\).
For \(c>0\) subtracting \(cH_1\) from \(K^0\) adds \(2cz(1+z)/(1-z)^3\) to \(J\).
Its cubic pole at one survives addition of the original simple pole and is impossible for a matched Pisot return carrying this Salem factor.
This rules out the proposed dominated positive integer-moment subtractions and the stated doubled variant, without constraining all other representations of the Salem number.
Boyd's association theorem was checked at statement and application depth in the cited McKee–Smyth edition.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Norm reduction](../../claims/Yin_C_G0147_v176.md#reduction) | Whole assertion, signs in Boyd's theorem, every permissible integer, necessity for this transformation, genuine return, optimal norm in the range and divergence along all choices. |
| [Finding](#finding) | [Roots and reduced minimum](../../claims/Yin_C_G0147_v176.md#roots) | Degree and coefficient signs, derivative at one, residues at both fourth roots, continuous crossing count, endpoint multiplicities, cyclotomic division and irreducibility. |
| [Finding](#finding) | [Remaining mass](../../claims/Yin_C_G0147_v176.md#mass) | Individual kernel weights, changes to all three transforms, full principal part, exact masses, necessary fourth-root threshold and both divergence consequences. |
| [Finding](#finding) | [Negative-sign obstruction](../../claims/Yin_C_G0147_v176.md#negative) | Finite support, integral or doubled-integral Fourier moments, periodicity, Vandermonde argument, survival of a triple pole and scope of the subtraction. |
| [Finding](#finding) | [Boyd's two signs](../literature/MS12b/Yin_U001.md#ms12b-u001) | Theorem 7.1 and its Pisot polynomial convention, compared with the retained preprint, including the distinct cofactors at the two signs. |
| [Finding](#finding) | [Higher-delay gap](../../claims/Yin_C_G0345_v30.md#statement) | Exclusion of positive monomial powers in every Boyd witness sufficiently close to one. |
| [Finding](#finding) | [Sign and root calculation](../../claims/Yin_C_G0147_v76.md#completion) | The opposite sign has an exterior root above the nonlinear nonreciprocal seed. |
| [Finding](#finding) | [Least Pisot seed](../../claims/Yin_C_G0914_v8.md#radii) | Uniform separation of the positive Pisot seeds from one in the sign reduction. |
| [Finding](#finding) | [Positive angular derivatives](../../claims/Yin_C_G0147_v155.md#measure) | Simplicity and positive Herglotz weights at the circle solutions for an actual matched return. |
| [Finding](#finding) | [Normalization at general norm](../../claims/Yin_C_G0147_v157.md#density) | Applicability to either sign of the seed constant, positive measure of \(K\), and its mass. |
| [Finding](#finding) | [Return transform identities](../../claims/Yin_C_G0147_v164.md#window) | Exact algebra between the integral germ, \(J\), and the positive transform, with the normalization \(t/2\). |
| [Finding](#finding) | [Bounded-norm gap](../../claims/Yin_C_G0147_v174.md#gap) | Uniform separation for the actual reduced Pisot minima when the smallest attainable norm stays bounded. |
