---
author: Yin
---

# Joint trace-orbit evaluations in characteristic seven

<a id="certificate"></a>
## Two finite certificates

The [verifier](seven_trace_orbits.py) takes displacements \(n=509253,1018443\) and respective candidate reciprocal degrees \(32760,65520\) from the [archimedean degree bound](../../../claims/Yin_C_G0901_v579.md#degree).
It first verifies that the given degree occurs among the allowable Frobenius and inversion orbit degrees at each of \(2,3,5,7\).
It then enumerates all degree-compatible subsets of the actual trace factors over \(\mathbb F_7\) and computes each subset's values at the seven field elements in the order \((-2,-1,0,1,2,-3,3)\).
For an endpoint divisor \(h\equiv23\bmod24\), the required initial five values are \((1,1,1,1,-h)\).
The [split eighth-root condition](../../../claims/Yin_C_G0901_v579.md#split) prescribes the sixth value \((-1)^{(h+1)/24}\).

| \(n\) | \(h\) | Degree patterns | Orbit subsets | Subsets with five required values | Last two values on survivors | Subsets with sixth required value |
| ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 509253 | 169751 | 3 | 5280 | 2 | \((5,5),(3,2)\), once each | 0 |
| 1018443 | 47 | 2 | 156 | 0 | empty | 0 |
| 1018443 | 7223 | 2 | 156 | 0 | empty | 0 |

Run from the repository root with Python, NumPy, python-flint and SymPy.

~~~powershell
python -B mathematics/computations/programs/Yin_J_G0185/seven_trace_orbits.py
~~~

<a id="method"></a>
## Computing all conjugate evaluations on one orbit

Put \(v=n+15\).
The allowed orders over the four coefficient fields follow from the [original reductions](../../../claims/Yin_C_G0901_v327.md#degrees), with \(u=1\).
For the seventh characteristic the period \(v-1\) is prime to seven in both cases and the identity is removed.
For each divisor \(m>1\) of \(v-1\), put \(f=|\langle7,-1\rangle\bmod m|\).
A choice at order \(m\) ranges over \(\varphi(m)/f\) distinct reciprocal orbits, each of original degree \(f\).
The program enumerates the possible counts at each order before computing any evaluations.

For one order \(m\), take the cyclic group algebra \(\mathbb F_7[X]/(X^m-1)\) and its subalgebra fixed by \(X\mapsto X^7,X^{-1}\).
The orbit sums of its monomial basis form a basis of this subalgebra.
Over the algebraic closure, evaluation identifies the full algebra with functions on the distinct \(m\)-th roots of unity.
The invariant functions are constant on geometric Frobenius and inversion orbits and their values lie in the prime field.
Conversely there are as many monomial orbits as geometric orbits, since both are indexed by the residues modulo \(m\) under multiplication by \(7,-1\).
The invariant algebra is consequently the full product of one copy of \(\mathbb F_7\) per geometric orbit.
For each prime \(l\mid m\), the sum of \(X^{jm/l}\) for \(0\le j<l\) evaluates to \(l\) at the roots of order dividing \(m/l\), and to zero at the others.
Taking the common kernel of multiplication by all these sums retains precisely the primitive orbit coordinates.

At a field element \(c\) form the product of the first \(f/2\) Frobenius translates of \(c-X-X^{-1}\) by successive doubling with cyclic polynomial multiplication.
On each primitive geometric orbit its value is the product of \(c-u\) over the distinct traces \(u\) of that orbit.
The element is invariant on all \(m\)-th roots, since \(7^{f/2}=1\) or \(-1\bmod m\).
Multiplication by this element on the primitive subspace is diagonal in the evaluation coordinates.
For each of the seven nodes the program splits every current subspace into kernels for the seven possible eigenvalues.
After the last node each subspace dimension is the exact multiplicity of that entire ordered value vector.
Taking subsets of these orbit vectors and multiplying their coordinates therefore preserves every required evaluation on one and the same polynomial.
All polynomial operations use integer residues modulo seven, and all kernels are computed over \(\mathbb F_7\).
