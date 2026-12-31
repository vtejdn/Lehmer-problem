---
author: Yin
---

# Complete norms of polynomial families evaluated at conjugates

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether an integral equation in two variables obtained from a shrinking record can have small total measure and a local parametrization giving a fixed lower bound. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume for a transverse component with small total cost or a bound for large parameter degrees or individual factors. |

<a id="mechanism"></a>
## From a record to an equation

For [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract) I requested a way to use the [local disk estimate](../claims/Yin_C_G1013_v5.md#statement) on the original [strict records](../claims/Yin_C_G0933_v35.md#records).
On 31 December 2026 UTC I chose a test of the complete norm proposed by a strategy delegate.
The [modular unit comparison](Yin_S_G0077.md#disk) controls a full equation, and the [independent substitutions](Yin_S_G0078.md#support) impose a cost on integral multiples.
The missing construction has to convert small total measure in one variable into small total measure of an integral equation with a nonzero transverse coefficient on an adequate disk.

Use \(P\) of degree \(d\) with roots \(\alpha_i\), and a primitive irreducible family \(F(T,X,Y)\) of positive degree \(r\) in \(T\) genuinely involving output variables.
Take the product of \(F(\alpha_i,X,Y)\) over the entire orbit and remove its integer content.
Compare this measure with \(d\,m(F)+r\,m(P)\).
The test allows a common rational scalar before taking the norm and arbitrary output widths.
It extends the [one-parameter point calculation](../claims/Yin_C_G0904_v290.md#energy) by using two independent copies in a resultant at the finite places and a derivative resultant to measure close approaches of moving roots.

<a id="test"></a>
## What has to be controlled

First test a bound uniform on the full parameter circle after the common scalar is included.
Then allow an estimate only at the given conjugates.
I assigned the two resultant arguments and the tests at parameter degree \(d-1\).
A lower bound that requires a width in both output variables would leave open constructions with one output variable of very large degree.
The next question is whether the contact estimate for the actual conjugates can be made independent of both output widths while retaining the whole integral normalization.
The [degree and prime tests](Yin_S_G0019.md) and [conditional width route](Yin_S_G0038.md) retain their own restart conditions.
Neither a numerical identity at a selected input nor a small norm which splits into one-variable factors supplies the required disk.

<a id="loss"></a>
## Measuring the content and the approaches to the orbit

The [content estimate](../claims/Yin_C_G1016_v1.md#statement) uses independent copies of the output variables at each prime.
For support dimension at least two the [directional width comparison](../claims/Yin_C_G1016_v1.md#width) rules out the proposed estimate uniform on the parameter circle with total cost tending to zero.
At the actual conjugates the first estimate leaves a logarithmic dependence on one output width.
The [split norm example](../claims/Yin_C_G1016_v1.md#split) gives arbitrarily small measure on hypothetical records at parameter degree \(d-1\), but every component of the result fixes a coordinate.
A mixed family before specialization does not force the disk needed afterward.

I chose two tests of the remaining width.
The [initial derivative resultant](../claims/Yin_C_G1016_v2.md#statement) gives a lower bound using information about the first terms only.
In particular, suppose the initial polynomial has at least two parameter exponents and the first coefficient not proportional to it has nonzero formal resultant with it.
Then no later output degree enters the estimate.
This rules out small primitive norms for \(r=O(1/m(P))\) under those initial conditions.
The [monomial example](../claims/Yin_C_G1016_v2.md#limits) prevents just dropping the condition on the initial polynomial.
I separately requested a bound on the derivative resultant normalized by the entire output width, with no restriction on the first terms.

<a id="uniform"></a>
## Both output widths removed

The [full derivative resultant](../claims/Yin_C_G1016_v3.md#statement) recovers the logarithm of the largest output width in the root speed product.
The [projected determinant](../claims/Yin_C_G1016_v3.md#volume) and the [directions on a short interval](../claims/Yin_C_G1016_v3.md#intervals) control how often a parameter root can stay near a prescribed value.
Thus the [complete primitive norm estimate](../claims/Yin_C_G1016_v3.md#norm) is uniform over both output widths and all coefficients.
For support dimension at least two and parameter degree at most a fixed power of \(\log d\) up to a constant, the total measure of this norm tends to infinity on shrinking records.
This includes the proposed degree range of order \(1/m(P)\) by the [relative height estimate over the rational base](../audits/literature/AD07/Yin_U001.md#rational-base), applied with the trivial extension and relative degree \(d\).
The [split example](../claims/Yin_C_G1016_v1.md#split) still prevents a general conclusion at parameter degree \(d-1\).

There is also a restriction after specializing, independent of the parameter degree.
Write \(G=F(\alpha,X,Y)\ne0\) over \(\mathbb Q(\alpha)\).
With the [absolute height convention](../claims/Yin_C_G0904_v285.md#statement), \(m(D_0)=d\,\mathfrak m(G)\).
Indeed the infinite contributions sum over precisely the \(d\) embeddings.
At each rational prime the minimum valuation of the product is the sum of the minima by multiplicativity of the Gauss norm, so removing its content includes precisely the finite contributions.
If a geometric factor has support dimension two, [additivity, nonnegativity and the bound in any positive width](../claims/Yin_C_G0954_v4.md#statement), applied in [its difference lattice](../claims/Yin_C_G0954_v4.md#lattice), give
\[
                        m(D_0)\gg \frac{d}{\log(256 W)}
\]
for each of its positive integral projection widths \(W\).
Thus all these widths must be exponentially large in \(d/m(D_0)\) if the complete product is small and retains such a factor.
The calculation does not force any upper bound on them.

I pause the route until there is an actual mechanism producing the required transverse component with small total cost, or an estimate reaching large parameter degrees or an individual selected factor.
