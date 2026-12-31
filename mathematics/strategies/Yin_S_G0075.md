---
author: Yin
---

# Finite free multiplication before the reciprocal lift

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Seek integral spectra near the trace interval by multiplicative convolution and test whether the small exterior roots can be retained in an integral factor. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with control of the full scattered zero count, an example reaching its critical scale or an integral construction independent of a prescribed output. |

<a id="mechanism"></a>
## Positive spectra and zero roots

On 31 December 2026 UTC I selected this construction test under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
I asked for a construction without a prescribed small input as the [integer-valued method](Yin_S_G0074.md#defer) still needs a threshold in advance.
A strategy delegate proposed changing the operation in the [finite additive test](Yin_S_G0070.md#inputs).
The [exclusion for addition](../claims/Yin_C_G1003_v5.md#statement) leaves multiplication open.
The elementary [degree two examples](../audits/literature/MSS15/Yin_U001.md#degree-two-integer-counterexamples) already require checking denominators.

Take monic integer polynomials of degree \(n\) with nonnegative real roots and with \(r,s\) positive roots \(a_i,b_i\), respectively, counting multiplicities and taking \(1\le r\le s\le n\).
After removing zero roots the [symmetric multiplicative convolution](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) has the form
\[
             f(X)=\sum_{j=0}^r(-1)^j
                 \frac{e_j(a)e_j(b)}{\binom nj}X^{r-j}.
\]
Here \(e_j\) is the elementary symmetric polynomial, with \(e_0=1\).
Test the lift \(z^r f(2+z+z^{-1})\).
The omitted factors give only roots at minus one in the full lift.
The candidate must pay the leading coefficient after clearing denominators, unless a separate monic integral factor can retain a small positive contribution.
A scalar nonzero input of full rank can simply copy or rescale the other polynomial.
The direct construction seeks two nonscalar inputs.

<a id="first"></a>
## The first arithmetic test

The first proposal uses two short lists of positive roots and many zeros to make the exterior overshoot small by integral scaling.
I requested a proof with the ranks equal, including the cost at the constant coefficient and the fate of factor extraction at the proposed prime parameters.
For the general test one rank can be much smaller than the other and a whole-lift estimate may not control an individual factor.
I will compare the spectral restrictions and the divisibility of the same output in those regimes.

<a id="inverse"></a>
## What an inverse multiplication can realize

The [equal-rank trial](../claims/Yin_C_G1011_v1.md#statement) with positive ranks tending to infinity and negligible compared with the dimension has exponential denominator cost near four.
The [scaled example](../claims/Yin_C_G1011_v1.md#scale) gives rational polynomials with small positive exterior cost.
[No monic integral factor can retain an exterior root](../claims/Yin_C_G1011_v3.md#statement) in this family, even at the composite parameters.

Removing the rank balance changes the problem.
[Every squarefree monic integer polynomial with positive real roots](../claims/Yin_C_G1011_v7.md#inverse) of degree at least two can occur as the entire reduced output, with one input a projection of sufficiently large rank.
The freedom to let the original dimension grow arbitrarily therefore recovers the [positive real trace question](../claims/Yin_C_G1011_v7.md#gap).
A small output in this construction is supplied in advance.
For general shrinking whole integral outputs with \(r=o(n)\), [the extreme-root bounds](../claims/Yin_C_G1011_v7.md#statement) give \(r=o(s)\).
The proof also controls the ordered roots and the influence of a single large entry, with a separate [residual distribution](../claims/Yin_C_G1011_v7.md#residual) for repeated roots.

<a id="projections"></a>
## Normalized derivatives

Projection onto \(s\) positions is normalized differentiation of order \(n-s\), apart from zero factors.
The [fixed-order argument](../claims/Yin_C_G1011_v5.md#statement) compares traces at moving times, and the [sublinear-order exclusion](../claims/Yin_C_G1011_v6.md#statement) uses two coefficients and [prime divisibilities](../claims/Yin_C_G1011_v6.md#distribution).
I then reversed the divisibilities when very few roots remain.
For the [entire integral derivative](../claims/Yin_C_G1011_v8.md#statement) to have its largest root tending to four from above, all three conditions
\[
           s/n\to0,\qquad \max_i a_i\to\infty,\qquad
                   n/d^B\to\infty\quad\text{for each fixed }B
\]
are necessary.
Here \(a_i\) are the original roots being differentiated and \(d\) is the number of distinct roots of the derivative.
The construction with prescribed output leaves exactly this issue of dimension.

<a id="exceptions"></a>
## Two positive rank fractions

At positive limiting rank fractions the [law of the product](../claims/Yin_C_G1011_v4.md#statement) together with the [arithmetic of near-central coefficients](../claims/Yin_C_G1011_v2.md#statement) forces almost all the entries of at least one list to be equal to a positive integer.
The [translated coefficient minors](../claims/Yin_C_G1011_v9.md#matrix) and their [full rank](../claims/Yin_C_G1011_v9.md#rank) imply a uniform spectral separation if either input has a bounded number of distinct roots and both are nonscalar.
In a sequence approaching four from above both numbers of distinct roots must tend to infinity.
Ordering the lists by increasing number of entries away from one gives counts \(k,l\) with \(k\to\infty,\ k=o(l)\).
The second law is purely atomic along each convergent subsequence and must charge zero unless it is the unit mass at one.

When both lists concentrate at positive integers, [the full coefficient restriction](../claims/Yin_C_G1011_v10.md#statement) forces \(n=O(k^{10})\) and a power separation of the two exceptional counts in its notation.
Its [prime bound](../claims/Yin_C_G1011_v10.md#limits) still leaves larger exceptional sets.
I assigned the [weighted count of modular zeros](../claims/Yin_C_G1011_v9.md#limits) as the test for an arbitrary moving spectrum.
A failure of this estimate would identify a way the coefficient argument could lose its saving.
A proof would exclude this range of ranks for the whole product.
Neither conclusion alone would settle the inverse case or every extraction.

<a id="scattered"></a>
## The spacing of modular zeros

The [Pascal relations](../claims/Yin_C_G1011_v11.md#triangles) restrict long runs of modular zeros.
The [conditional count](../claims/Yin_C_G1011_v11.md#blocks) also limits how many coefficient blocks can give a large weighted count when the tail and the range of residues have been fixed.
This still allows an exceptional block at every degree.
The [moving root construction](../claims/Yin_C_G1011_v11.md#inputs) realizes prescribed scattered zeros on the selected primes while retaining an exterior root arbitrarily close to four.
Its [whole product](../claims/Yin_C_G1011_v11.md#cost) is nonintegral.
The selected primes reach order \(k^2\), leaving the factor \(\log(n/k)\) in the required scale.

I pause the route at the [total weighted count (23)](../claims/Yin_C_G1011_v9.md#limits) for the actual moving spectra and the [unaccounted primes](../claims/Yin_C_G1011_v11.md#limits).
A further bound for consecutive runs or a count with a prescribed tail would still allow this obstruction.
Resume with an estimate for scattered zeros across enough primes without prescribing the tail, a counterexample reaching the entire weighted scale under the stated hypotheses, or a construction controlling the integral output without specifying it in advance.
The [exact inverse](../claims/Yin_C_G1011_v7.md#statement) at very unequal ranks still requires the output polynomial as input.
