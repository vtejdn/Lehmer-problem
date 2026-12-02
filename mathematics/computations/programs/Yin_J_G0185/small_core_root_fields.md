---
author: Yin
---

# Roots of unity in the 944 listed small-measure fields through degree 45

<a id="certificate"></a>
## Simple roots at small rational primes

The [verifier](small_core_root_fields.py) reads the [registered coefficient file](../../../literature/pdf/Mos26/AllSmallMeasures_200.txt) with the existing [reciprocal-row reader](pole_catalogue.py).
It takes all rows of degree at most 45, checks reciprocity and the gcd of their support exponents, and compares their full integral coefficient vectors up to \(X\mapsto-X\).
There are 944 distinct representatives.
For each it processes odd primes in increasing order through 199.
It skips a prime when \(p-1\) cannot lower the current gcd, initialized to zero.
Otherwise it evaluates the polynomial and its derivative by Horner's rule on the nonzero residues, and retains the prime and first simple root if one exists.
The test on a row ends once the gcd of \(p-1\) for the retained primes is two.

A simple root gives an embedding of the number field in \(\mathbb Q_p\).
For odd \(p\) the roots of unity of \(\mathbb Q_p\) inject into \(\mathbb F_p^\times\).
Indeed a prime-to-\(p\) torsion element reducing to one is one by the geometric sum, and a primitive \(p\)-th root would have \(v_p(\zeta-1)=1/(p-1)\), impossible in the integer value group.
Thus each retained \(p-1\) is divisible by the order of every root of unity in the field.
This proves that all 944 fields have precisely the roots of unity \(\pm1\).
Using two to four primes per row avoids any assumption about the smallest splitting prime of an arbitrary field.

<a id="run"></a>
## Complete run

From the repository root, the Python standard-library computation

~~~text
python -B mathematics/computations/programs/Yin_J_G0185/small_core_root_fields.py
~~~

gave

~~~text
distinct reciprocal inputs up to variable reflection: 944
lengths of prime certificates: [(2, 722), (3, 217), (4, 5)]
largest final prime and its input lines: 199 [391]
~~~

The [published degree range](../../../audits/literature/MRW08/Yin_U001.md#degree) and [registered table scope](../../../audits/literature/Mos26/readme.md#complete-small-cores) supply the completeness input for the application.
The prime certificates use the exact coefficients, independently of the printed decimal measures.
