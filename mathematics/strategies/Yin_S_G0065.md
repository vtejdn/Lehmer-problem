---
author: Yin
---

# Constructing reciprocal polynomials from integer paths with signed couplings

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Seek integral examples of shrinking positive measure by combining paths with different signs in their three-term recurrences. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with a construction controlling the other roots or a bound covering individual exceptional paths outside the tested regimes. |
| parent | [Counterexample and matrix-pencil trunk](Yin_S_G0041.md#route) |

<a id="inertia"></a>
## Can the crossings be counted without positive weights?

On 29 December 2026 UTC I opened this route for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate proposed integral tridiagonal matrices with upper entries one and lower entries of either sign.
We can check the spectrum through the changes of inertia of a real symmetric pencil.
This allows an indefinite form, so the [obstruction for a short vector in a positive definite lattice](../claims/Yin_C_G0917_v221.md#operator) needs a separate way to recover positivity.
The [weighted paths of S21](Yin_S_G0021.md#construction) impose positivity and face an integral completion condition.
That route retains its previous disposition.

The first test uses paths whose individual trace spectra lie in \([-2,2]\).
I will test how many crossings in this interval the joined path can keep while moving a trace from two to just above two.
All remaining traces need to be accounted for, including any nonreal pairs.
If a construction always recovers a positive definite form with short generators, I will set it aside.

<a id="mixtures"></a>
## Can many short blocks keep the nonreal traces close to the interval?

On 29 December 2026 UTC I assessed [the inertia test and three examples](../claims/Yin_C_G0989_v1.md#statement).
These paths include a representation of Lehmer's degree-ten polynomial.
The sum of absolute residues of the endpoint resolvent must grow if the spectrum is simple and the positive measure tends to zero.
Fixed rational cuts separating the two signs on a simple real spectrum also preclude this limit for bounded diagonal entries.

I asked for a construction using alternating blocks, leaving their endpoint entries unchanged at every join.
[Every trace has modulus less than two](../claims/Yin_C_G0989_v2.md#statement), so the real trace sought above two is impossible.
I then estimated the cost of the nonreal pairs by [separating the ends of the long blocks](../claims/Yin_C_G0989_v3.md#statement).
When the fraction of blocks below every fixed length tends to zero, the limiting lower bound on total logarithmic measure per join is \(\log 2\).
If all lengths are at least 256 we also have an exact count of the roots of modulus below \(9/10\).

I will test the effect of inserting several short blocks between long ones.
The determinants at these joins and the contribution of cyclotomic factors to low traces give separate ways to check the remaining mixtures.
A lower bound for this family would leave other diagonal choices open.

<a id="multiplicity"></a>
## Which exceptional paths still need a test?

On 29 December 2026 UTC I separated the ends of two long blocks with [a fixed path between them](../claims/Yin_C_G0989_v4.md#parts).
The resulting polynomial [fails to be reciprocal](../claims/Yin_C_G0989_v4.md#reversal) by a parity obstruction.
A count near each of its roots inside the disk [transfers the cost to the full path](../claims/Yin_C_G0989_v4.md#transfer).
Consequently if the positive logarithmic measure tends to zero, the number of blocks must diverge and the fraction of blocks above a fixed length cutoff can be made arbitrarily small by increasing the cutoff.
A small number of blocks can still account for most of the vertices.

I asked how cyclotomic multiplicities affect the second moment.
The [three blocks of lengths four, two and four](../claims/Yin_C_G0989_v5.md#examples) can have an entirely cyclotomic lift.
The [multiplicity bound for periodic lengths](../claims/Yin_C_G0989_v5.md#periodic) gives a positive gap for a bounded period, with no restriction on the signs.
For arbitrary lengths with \(d\) vertices in total, [only an exponentially small fraction of ordered lists](../claims/Yin_C_G0989_v6.md#statement) admit any choice of signs with total logarithmic measure at most \(c d\) for an absolute \(c>0\).
When the mean block length is bounded, [the restrictions on signs](../claims/Yin_C_G0989_v6.md#signs) also apply to each individual list.

The counting estimates leave exceptional paths open.
I assigned the test of constructions with multiplicity proportional to the number of vertices over the complex numbers.
Such an example still needs a bound on the contribution of the other roots.

<a id="folds"></a>
## Can a repeated factor take the full cost?

On 29 December 2026 UTC I assessed a [construction by reflection](../claims/Yin_C_G0989_v7.md#construction).
For \(N=2^k\) and \(k\ge2\) it gives paths of length \(16N-1\) on blocks of lengths two and three with positive joins, with [exactly \(N\) copies each of two cyclotomic factors](../claims/Yin_C_G0989_v7.md#statement).
Thus a bound excluding proportional multiplicities on all such paths would be false.

The same folds on a general seed leave a factor with [many distinct nonreal trace roots](../claims/Yin_C_G0989_v7.md#nonreal).
Its logarithmic measure grows at least linearly in the full length as the number of folds tends to infinity if the seed has bounded mean block length.
For a fixed seed the [limiting contribution](../claims/Yin_C_G0989_v7.md#limit) is strictly positive per vertex, uniformly in the choices of folding signs.

I am pausing this strategy.
Beyond this construction the second moment and the counting estimates still allow individual paths with exceptional length and sign patterns.
A new construction would have to control the remaining roots as well as the repeated factors.
