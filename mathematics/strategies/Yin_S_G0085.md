---
author: Yin
---

# Coupled equations for traces on a cycle

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Construct integral reciprocal polynomials of small positive total measure from simultaneous equations, testing individual irreducible factors as well as the complete coordinate equations. Reallocated to the critical value and trace tests pending a covered representation or a new candidate in the mixed cases. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Seek a covered equation on arbitrary records or a positive small factor construction with mixed interactions before resuming. |

<a id="mechanism"></a>
## From the largest modulus to the average

On 1 January 2027 UTC I chose a strategy delegate's proposal under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
Write \(T(z)=z+z^{-1}\) and \(C_j(T(z))=T(z^j)\).
On a cycle of length at least three, use either \(C_{d_i}(x_i)=x_{i-1}+x_{i+1}\) or \(C_{d_i}(x_i)=x_{i-1}x_{i+1}\) at each vertex.
Monic reduction gives an integral multiplication matrix at every coordinate without prescribing the roots.
The equations involve two neighbors and the test keeps track of each factor after division, unlike the [complete fixed point equation](../claims/Yin_C_G1019_v1.md#statement).

The object sought is a nontorsion lift \(T(z_i)=x_i\) for which the degree of \(z_i\) times its absolute logarithmic height tends to zero.
Uniformly small logarithms of all moduli would still allow the total measure to stay large.
I asked for a test on the ratio of height to the largest absolute logarithm over the conjugates.
A torsion translate relating a power of one lift to a single neighbor could propagate a small ratio while increasing the maximum.
The equation \(C_d(x_i)=x_{i-1}x_{i+1}+x_{i-2}\) admits a local cancellation on two independent characters.
I will test it against the simultaneous restrictions from the neighboring vertices before allocating a search for small factors.

<a id="bounds"></a>
## Factor estimates and the remaining constructions

The [sum and product equations](../claims/Yin_C_G1021_v1.md#statement) have a gap on each nontorsion factor when the minimum local degree is sufficiently large.
The [three-neighbor equation](../claims/Yin_C_G1021_v2.md#statement) with equal large exponents allows a cancellation at one position.
Two neighboring equations force an additional relation on a fixed torus, and the character restrictions exclude this cancellation.

For additive equations, [an integral equation over the torus](../claims/Yin_C_G1021_v3.md#statement) requires every branch at every parameter to occur in the simultaneous limit set.
I used polynomial tests in both directions along the cycle.
In the [additive cycle theorem](../claims/Yin_C_G1021_v4.md#statement) the first correction at infinity cannot occur in an integral expansion or cancel between the two neighbors.
This proves a lower bound for the ratio of height to the largest absolute logarithmic modulus at every nontorsion vertex.
It is uniform in all local degrees at least two and the length for bounded integral constant terms.
Consequently every individual positive factor has a uniform gap.
When the local degrees are also bounded above, the absolute height itself has a positive lower bound.

In the same comparison of alternatives a separate strategy delegate tested [the index of simultaneous power remainders](../claims/Yin_C_G0926_v61.md#statement).
Truncation preserves a precise sufficient condition in terms of divisibility of minors.
On the reciprocal control there the logarithmic index per column stays bounded in the stated growing range.
I have no mechanism forcing the much larger value on a shrinking sequence and retain [the filtration strategy](Yin_S_G0016.md#threshold) at its pause.

I pause the cyclic construction on 1 January 2027 UTC.
There is no reduction from arbitrary records and no candidate with controlled factor degree and positive shrinking total measure in the remaining mixed equations.
Reconsider this construction with such a candidate at small or mixed exponents, or an arithmetic reason forcing a covered equation on a general record.
I transferred the coefficient construction to [critical values](Yin_S_G0086.md#mechanism) and the test over the torus to [short corrections of power traces](Yin_S_G0087.md#mechanism).
