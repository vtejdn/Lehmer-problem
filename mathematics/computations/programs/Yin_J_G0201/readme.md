---
author: Yin
---

# Enumerating negative cyclotomic returns of Pisot minima at delays at least four

<a id="run"></a>
## Reproducing the sixteen pairs

Run the [enumeration program](long_delay_table.py) from this directory with Python 3.

~~~text
python long_delay_table.py
~~~

The program takes no external data and uses only standard-library integer arithmetic.
Its input domain is \(4\le h\le7,\ 2\le d\le10-h,\ |f(0)|=1\), with a monic parent of degree \(d+h\), one or three copies of \(z-1\) and every other cyclotomic factor simple.
The [degree restriction](../../../claims/Yin_C_G0147_v146.md#long), [delay and root bound](../../../claims/Yin_C_G0147_v146.md#seven), and [root multiplicities](../../../claims/Yin_C_G0147_v142.md#sign) justify these limits for the stated Pisot class.
The program constructs the cyclotomic polynomials by exact monic division of \(z^n-1\), enumerates the permitted products, solves the linear coefficient conditions and checks the entire parent identity.
The only free coefficient other than the constant ranges from \(-10\) to \(10\) at \(d=6,\ h=4\).
After removing candidates sharing any parent factor, it counts exterior roots by coefficient dominance under Graeffe iteration.
The [proof of completeness and exact root counts](../../../claims/Yin_C_G0147_v148.md#enumeration) explains the coefficient range and termination.

The completed run printed each surviving seed as its integer coefficient tuple in ascending powers, followed by the delay and cyclotomic order list at every return.
The final lines were

~~~text
coefficient candidates [(4, 988), (5, 30), (6, 5), (7, 1)]
coprime candidates [(4, 930), (5, 25), (6, 4), (7, 1)]
seeds 9 pairs 16
~~~

The [complete table](../../../claims/Yin_C_G0147_v148.md#table) gives all sixteen factorizations for \(h\ge4\).
The program tests the whole parent including repeated roots, and every root count uses a strict integer comparison.
