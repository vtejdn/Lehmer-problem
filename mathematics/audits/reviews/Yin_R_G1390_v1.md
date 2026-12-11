---
author: Yin
---

# Independent review of the complete progression obstruction for binomial exponents

At 2026-12-11T05:27 UTC a reviewer for Yin independently checked the full fixed proof for G0147 v137 and the uses of prior estimates and source statements.
The reviewer had independently checked v134 and had worked on a separate quartic construction.
The v137 input was the statement and proof without its author's derivation dialogue, explanations or prior review conclusions.

<a id="finding"></a>
## Compact limits at bounded step and ordered coefficients at divergent step

I find the uniform finiteness assertion and its consequence for the numerator and denominator traces proved.
The conclusion requires a complete occupied progression, with arbitrary nonzero signed integer coordinates.

Dividing both the first frequency and the step by their gcd is an exact common circle dilation and preserves the full norm.
The number of coordinates through twice the minimum, including both endpoints, is the lesser of \(t\) and \(1+\lfloor m/q\rfloor\).
The v134 bound at \(L=2\) therefore bounds \(m/q\) on the tail of the sequence.
Bounded \(q\) leaves only finitely many possible pairs of positive normalized integers \(m,q\).

Each normalized rational quotient with a fixed such pair is analytic and zero-free inside the disk, as is its reciprocal, even when some coordinates are negative.
For each signed binomial the logarithmic modulus in the disk is the Poisson extension of its real \(L^1\) boundary values, and finite addition preserves this equality.
The supremum bound for the Poisson kernel on every smaller disk gives locally bounded moduli and reciprocal moduli.
Normal-family compactness and the constant coefficient one then give a nonzero holomorphic limit without zeros in the open disk.
For each radius the positive logarithmic mean of the limit is at most \(H_0\) by the radial Poisson estimate and convergence on that circle.
This is Cantor's bounded-characteristic criterion with the probability normalization, for a holomorphic function with integral Taylor expansion.
The integral coefficients follow from Cauchy convergence and the discreteness of the integers, coefficient by coefficient.
The criterion makes the limit rational.
The v104 denominator classification only uses rationality, integral Taylor coefficients and analyticity in the unit disk at this step.
Those hypotheses hold for both the limit and its formal reciprocal, the last integrality following from the unit constant.
The resulting normalized signed binomial product has finite support.
The triangular relation of coefficient \(z^k\) to the \(k\)-th exponent and the earlier exponents stabilizes each fixed exponent, not just each Taylor coefficient.
Every member of the same infinite progression would then have a nonzero limiting coordinate, a contradiction.

In the case \(q\to\infty\), the sign of the modulation in the pushforward gives precisely \(\widehat G(m+jq)\) at \(j\in\mathbb Z\), and its total variation is at most \(H_0\).
The minimum contributes \(-c_0/2\) at its own frequency, bounding \(|c_0|\) uniformly.
For fixed \(j\ge0\), the progression contributes its first harmonic at \(i=j\) eventually.
Every other possible positive harmonic is \(1\bmod q\) since \(m\) is a unit modulo \(q\), so its input frequency is at most \((m+jq)/(q+1)=O_{H_0,j}(1)\).
At most the coordinate \(i=0\) is that small for large \(q\), and the target fixes its harmonic uniquely.
Its error is \(O(H_0/q)\), even if \(m\) itself is unbounded.
For fixed \(j<0\), a positive target lies strictly below \(m\), a zero target sees zero mean, and a negative target requires positive harmonic of absolute frequency congruent to \(-1\bmod q\).
The bound \(h\ge q-1\) again leaves at most the initial coordinate.
This proves the vanishing of the finitely many negative Fourier coefficients needed at any fixed truncation.

The Fejér kernel is positive with integral one and its multiplier on \([-B,B]\) is \(1-|j|/(B+1)\).
Its convolution with the complex pushforward has \(L^1\) norm at most the total variation.
For fixed \(B\), deleting the negative tail adds at most the sum of the magnitudes of its \(B\) vanishing coefficients, hence \(o(1)\) along the chosen sequence.
From index zero to \(\lfloor B/2\rfloor\) the Fejér multiplier is at least one half, the initial harmonics have magnitude at least one half, and the finitely many errors tend to zero.
The uniform lower magnitude \(1/8\) on this initial interval is therefore justified.
With all negative indices removed, these consecutive occupied indices have the first ranks in the ordered Littlewood inequality regardless of the coefficients in the upper half of the polynomial.
It gives a constant times \(\log(B+1)\), while the limiting upper bound after sending \(q,t\) to infinity at that fixed \(B\) is still \(H_0\).
The proof only then lets \(B\) grow, so no estimate uniform in \(B\) for an individual negative-frequency error is required.

Bounded \(t\) and the v130 endpoint estimate bound the total integer weight.
For coprime numerator and denominator the recovered complete binomial divisors then bound every individual normalized trace by \(3^tW\).
This yields the stated obstruction to the v129 test.
It does not assert an effective value for \(T(H_0)\), nor cover arbitrary subsets of a progression.
The external Littlewood and Cantor theorems were used at their established statement and applicability scope.
This review did not re-prove those two external theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform statement](../../claims/Yin_C_G0147_v137.md#statement) | Positive frequencies, common dilation, occupancy through twice the minimum, bounded ratio and exhaustive step subsequences. |
| [Finding](#finding) | [Bounded normalized step](../../claims/Yin_C_G0147_v137.md#bounded) | Signed Poisson integrals, compact zero-free limit, integral series, characteristic, rational classification and stabilized binomial coordinates. |
| [Finding](#finding) | [Divergent step](../../claims/Yin_C_G0147_v137.md#moving) | Pushforward sign, all three signs of the target, surviving fundamental harmonic and low-frequency errors, Fejér mass, negative deletion and ordered initial ranks. |
| [Finding](#finding) | [Trace consequence](../../claims/Yin_C_G0147_v137.md#traces) | Coprimality, bounded integer weight and normalized trace estimates. |
| [Finding](#finding) | [Initial frequency estimate](../../claims/Yin_C_G0147_v134.md#scales) | Fixed ratio \(L=2\), preserving its degree-independent constants. |
| [Finding](#finding) | [Poisson compactness](../../claims/Yin_C_G0345_v104.md#disk) | Signed linearity and uniform two-sided compact-disk bounds. |
| [Finding](#finding) | [Rational classification](../../claims/Yin_C_G0345_v104.md#classification) | Denominators of both holomorphic integral expansions and triangular stabilization. |
| [Finding](#finding) | [Cantor's theorem](../literature/Can63/Yin_U001.md#can63-u001) | Radial integral form at a holomorphic limit and rationality of an integral Taylor series. |
| [Finding](#finding) | [Ordered Littlewood inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Integer frequencies, signed or complex coefficients, unweighted period-one norm and increasing ranks after deletion. |
| [Finding](#finding) | [Coordinate weight](../../claims/Yin_C_G0147_v130.md#tail) | Uniform upper bound at bounded \(H_0,t\). |
| [Finding](#finding) | [Two reduced parts](../../claims/Yin_C_G0147_v130.md#parts) | Bound \(3^tW\) for all normalized traces of both coprime parts. |
| [Finding](#finding) | [Fixed-window transfer](../../claims/Yin_C_G0147_v129.md#factor) | Effect of bounded first numerator trace on the proposed construction. |
