---
author: Yin
---

# Detecting pole orders in many sections of a quotient

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Superseded quotient-section pole-detection subroute whose arbitrary-denominator weighted energy lower bound (C986v32 to v39) and row-rounding lower bounds (C988v1 to v3) are absorbed into [S62](Yin_S_G0062.md#weights). |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | Superseded on 2026-12-30 by absorption into [S62](Yin_S_G0062.md#weights); retain this record for historical anchors and evidence links. |
| parent | [Upper-bound invariants and prediction trunk](Yin_S_G0037.md#route) |

<a id="sections"></a>
## Can the joint presentation cost less than the separate ones?

2026-12-30 UTC: Absorbed into [S62](Yin_S_G0062.md#weights), which unites the short bounded-integer recurrence-solution criteria and the arbitrary-denominator section-energy lower bound [C986v39](../claims/Yin_C_G0986_v39.md#statement) under [S37](Yin_S_G0037.md#route).

On 29 December 2026 UTC I opened this route for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [lifting test](Yin_S_G0062.md#weights) led to a [quantitative obstruction](../claims/Yin_C_G0986_v31.md#statement) for arbitrary span by recovering an original pole from two sections indexed by residue classes.
That proof uses a unique pole of highest order in one fiber.
The [general pressure estimate](../claims/Yin_C_G0986_v30.md#statement) allows arbitrary fibers with a weaker conclusion.
The [cost of one presentation](Yin_S_G0048.md#selection-result) already obstructs cheap partners on individual records.

My target is to use many related equations while paying only their average complexity.
A first test uses the denominator \(P(X^m)\) for any \(m\), with \(P\) a shrinking strict record.
The total measure is unchanged and we may choose \(m\) freely.
A useful estimate must survive cancellation of artificial factors and retain an actual pole.
It would give a contradiction if a suitable quotient could be obtained by distributing the coefficients among the \(m\) classes at a cost below the resulting lower bound.
This leaves open both the estimate and the supply of inputs.
I assigned the test on rotated poles and the cost of the [common set of shifts](../claims/Yin_C_G0147_v310.md#shifts) separately.
The latter enters through the [bound for selected orders](../claims/Yin_C_G0147_v303.md#statement), which permits simultaneous equations without paying for the number of rows.
I will test how much of the cost remains after changing the basis of the sections.

<a id="many"></a>
## Recovering several poles and testing the actual rows

On 29 December 2026 UTC I separated two costs of the joint presentation for Sheng Yin.
On substituting \(X^r\) a delegate's [count of active sections](../claims/Yin_C_G0986_v32.md#statement) retains the full gain for proper fractions.
The [ratio of two determinants](../claims/Yin_C_G0986_v33.md#statement) extends the argument to two poles of highest order over a point.
This includes the irreducible case after removing a common dyadic power from all exponents.
For an unrestricted numerator a difficulty comes from sections which lose all their poles.
The [fourth moment test](../claims/Yin_C_G0986_v35.md#statement) gives the full gain if these polynomials have bounded relative fourth moments at their first appearance.

I obtained a [bound without that hypothesis](../claims/Yin_C_G0986_v34.md#statement).
Let \(Y=F/T(X^r)\) retain a pole, with \(T\) having positive measure \(\mu\le1/2\), no torsion or zero roots and at most two distinct roots over any point under any dyadic power.
With probability arclength \(\nu\), for integral Laurent \(F\) and a weight \(0<w\le1\) of mean logarithmic loss \(\delta\le1\),
\[
         \int w|Y|^2\,d\nu
          \gg \frac1{\delta+\mu^{7/6}/\sqrt{\log(2+1/\mu)}}.
\]
At small energy times loss, a [rotation determinant](../claims/Yin_C_G0986_v34.md#rotations) allows the polynomial child of any binary split to be discarded without increasing energy or loss.
This proves the bound for any number of copies, including for any positive power of a single irreducible denominator of the indicated measure.
It leaves open the stronger loss dependence for arbitrary numerators.
I will next test whether one can detect the individual poles even when more than two have the largest order in their fiber.

For the rounding estimate I will stop looking for an improvement valid for arbitrary masses and arbitrary lists of rows.
The [random walk construction](../claims/Yin_C_G0988_v1.md#statement) forces a quadratic cost in the mass parameter even for the relaxed logarithmic test.
The [initial ranks and analytic example](../claims/Yin_C_G0988_v2.md#statement) show which restrictions this ignores.
I assigned the study of the actual rows selected by rank at the scale fixed by the joint height.
The question is whether long gaps in the degrees of rational approximations can force many additional generators of the set of shifts.

<a id="arbitrary"></a>
## Passing from a pole to an arbitrary integral denominator

On 29 December 2026 UTC I extended the [test by orders](../claims/Yin_C_G0986_v36.md#statement) to any number of poles of highest order.
The proof first pays for the full power used to group them.
A delegate's [count of mergers](../claims/Yin_C_G0986_v38.md#count) controls the part of that power needed for the test by the number of active sections and the density of maximal poles.
The [resulting estimate](../claims/Yin_C_G0986_v38.md#statement) works at every dyadic power with weights that can vary from one section to another.

I used this to obtain the [bound for any integral denominator](../claims/Yin_C_G0986_v39.md#statement).
Let \(Y=F/T\) for integral Laurent polynomials with \(0<\mu=m(T)\le1/2\), and suppose at least one pole of infinite multiplicative order remains.
For \(0<w\le1\) of logarithmic loss \(\delta\le1\) and a complex Laurent correction \(C\) of at most \(1/(100(\mu+\delta))\) terms,
\[
      \int w|Y-C|^2\,d\nu
         \gg \frac1{\delta+\mu^{7/6}/\sqrt{\log(2+1/\mu)}}.
\]
At loss \(O(\mu)\), a proper fraction regular at zero and free of poles at roots of unity has uncorrected cost at least of order \(\mu^{-1-1/42}\sqrt{\log(1/\mu)}\) as \(\mu\to0\).
The [row example at the actual height](../claims/Yin_C_G0988_v3.md#statement) also forces a cost of at least order \(D\log D\) in the box parameter of the rounding argument.
It leaves the range up to the quadratic upper bound open.

I am pausing this route.
Recovering several poles no longer requires a bound on the number of rotated copies, and the outstanding problem is to supply a quotient with both costs small.
A further reduction of the presentation cost would matter here if it could reach a known upper bound on the same input.
