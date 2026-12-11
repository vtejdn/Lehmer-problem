---
author: Yin
---

# Review of the sixteen cyclotomic returns at delays of at least four

<a id="finding"></a>
## Exhaustion of the seeds and an independent exterior-root count

At 2026-12-11 06:56 UTC an agent for Yin independently reviewed the full statement and proof of G0147 v148, the reproduction instructions in J201 and the [enumeration program](../../computations/programs/Yin_J_G0201/long_delay_table.py).
The reviewer received the fixed mathematical and computational inputs and their locators, took no part in their development and received no proof-generation discussion or author explanations.
The enumeration is exhaustive for the stated class of Pisot minima, and all sixteen factorizations agree with an independent exact computation.

For a positive Pisot root the bounds in v146 apply to the same negative associate, including repeated circle roots.
They give \(4\le h\le7\), \(d+h\le10\), and \(\theta\le5/3\), which excludes a degree-one seed and makes the nonzero absolute norm an integer strictly below two.
The deficit calculation in v142 applies after adjoining the \(h-1\) zero roots to \(f\) and allows precisely the stated multiplicity choices at one and simple roots elsewhere.
For every remaining cyclotomic factor, \(\varphi(n)\le9\) and \(n\le162\), since \(\varphi(n)^2\ge n/2\) by the prime-power formula.
Computing these totients independently gave all seventeen listed orders.
Choosing distinct factors and either allowed power of \(z-1\) gave \(10,24,24,52,52\) parents in degrees six through ten, respectively.

The coefficients at powers \(h+j\) fix \(a_j\) directly for \(j>d-h\).
For \(t=d-h>0\), the equation at degree \(d\) fixes \(a_t\) once \(a_0\) is chosen.
The only remaining free middle entry is \(a_1\) for \((d,h)=(6,4)\), where the six terms of its elementary symmetric expression have moduli at most \(5/3\).
The independent enumeration constructed the cyclotomic polynomials in SymPy, used the upper coefficients of each parent, ranged over the possible lower coefficients and checked the full polynomial identity.
Direct polynomial gcd with the parent removed exactly the unit-root candidates, because a unit root of a real polynomial is also a root of its reversal.
The rerun of J201 and the independent enumeration agreed on every candidate, including its delay and parent, before and after this gcd test.
The initial totals by delay were \(988,30,5,1\), and the coprime totals were \(930,25,4,1\).

In J201 the even and odd parts give the monic polynomial of the squared roots with the displayed factor \((-1)^d\).
Once there are no unit roots, the product of the indexed exterior roots is the unique subset product of greatest modulus.
After enough squarings its contribution exceeds the sum of the moduli of all competing contributions, which implies strict coefficient dominance and the claimed Rouché count.
As a separate exact test, the reviewer counted roots inside two rational radii bracketing one by applying the Schur recursion to the scaled polynomial at each radius.
For a real polynomial \(p\) of degree \(m\), leading coefficient \(b\) and constant \(c\), when \(|b|>|c|\), the polynomial \((bp-cp^*)/z\) has one fewer interior root by Rouché's theorem.
For \(|b|<|c|\) reversal exchanges the interior and exterior counts.
Strict pivots down to degree zero exclude boundary roots, since a boundary root would survive every step.
The two counts agreed at radii \(1\pm1/100\) for 948 candidates and at \(1\pm1/1000\) for the remaining twelve.
Thus every one of the 960 Graeffe counts was checked individually.

Among the survivors \(f(1)<0\) forces an exterior positive root, and the nonzero integer constant term excludes any complementary monic factor with every root strictly inside.
Reciprocity up to sign would make this exterior root a zero of the cyclotomic parent.
In degrees \(2,3,4,5,6\) at delay four the survivor counts were \(1,2,1,3,2\).
At delay five they were \(0,2,1,1\) in degrees two through five, at delay six \(0,1,1\) in degrees two through four, and at delay seven \(0,1\) in degrees two and three.
Comparison of the exact coefficient tuples, delays and order multisets against every cell of v148 gave nine distinct minima and the sixteen stated pairs.
This review uses the established degree, delay and multiplicity results at their indicated interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Complete table](../../claims/Yin_C_G0147_v148.md#table) | All nine coefficient tuples, all sixteen order multisets with multiplicities, every empty entry and exclusion of higher delays. |
| [Finding](#finding) | [Parent and seed enumeration](../../claims/Yin_C_G0147_v148.md#enumeration) | Exhaustion of parent orders, multiplicities and degree pairs, coefficient recovery, finite ranges and full identity tests. |
| [Finding](#finding) | [Exterior roots](../../claims/Yin_C_G0147_v148.md#disk) | Unit-root divisibility, Graeffe iteration, rigorous termination, irreducibility, nonreciprocity and the final classification. |
| [Finding](#finding) | [Degree restriction](../../claims/Yin_C_G0147_v146.md#long) | Applicability of the bound \(d+h\le10\) to negative associates at every delay \(h\ge4\). |
| [Finding](#finding) | [Delay and root bounds](../../claims/Yin_C_G0147_v146.md#seven) | Maximum delay seven and the upper bound \(5/3\) on the positive exterior root. |
| [Finding](#finding) | [Multiplicity at one](../../claims/Yin_C_G0147_v142.md#sign) | Cyclotomic factorization with a simple or triple root at one and simple roots elsewhere for the shifted minimum. |
| [Finding](#finding) | [Totient list](../../ledger/Yin_L_G0462_v38.md#cycles) | The complete order list in totient degrees at most nine, checked by a separate finite calculation. |
| [Finding](#finding) | [Computational evidence](../../computations/programs/Yin_J_G0201/readme.md#run) | Full program and run instructions, exact rerun, independent generation of the candidates, and separate disk counts for every coprime case. |
