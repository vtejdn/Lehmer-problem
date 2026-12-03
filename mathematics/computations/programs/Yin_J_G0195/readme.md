---
author: Yin
---

# Fourth homology torsion for the 45 Salem polynomials in Boyd's table

<a id="boyd-quartets"></a>
## Exact signed quartet products

The [trace-quartet formula](../../../claims/Yin_C_G0904_v89.md#statement) gives the fourth homology torsion order of each base toral mapping torus as \(D_4(f)^2\).
On the [45 fixed Boyd rows](../Yin_J_G0164/readme.md#inputs), the only unit values are as follows.

| Boyd row | Salem degree | \(D_4(f)\) |
| --- | ---: | ---: |
| 1 | 10 | \(-1\) |
| 5 | 10 | \(1\) |
| 19 | 10 | \(-1\) |
| 22 | 8 | \(1\) |
| 38 | 10 | \(-1\) |

Among the 45 integers, 42 are odd and 10 share a factor with 30.
Thus 30 of the 40 nonunit fourth torsion orders have no prime factor in \(\{2,3,5\}\).
For example rows 3 and 4 of Salem degree 14 have quartet products \(-97\) and \(127\).
Row 31 of degree 44 has a 441-digit absolute product.
The signed integers and precision for every row are reproduced by the program below.
These are finite counts for this table of small Salem numbers.
The unbounded strict-record lower bound and the existence of a fixed list supplying a cubic contribution remain open.

<a id="verification"></a>
## Certified evaluation

The [program](quartets.py) reads the [shared coefficient input](../Yin_J_G0164/inputs/boyd.tsv), converts each reciprocal polynomial to its monic trace polynomial via \(C_{j+1}=TC_j-C_{j-1}\), and adopts the positive orientation of row 39.5 specified at the input home.
It isolates as many distinct real roots as the trace degree by rational arithmetic in SymPy.
For \(S=2^k\) it refines each box and places the true root within \(2/S\) of its dyadic center in \([-3,3]\).
At each four-tuple of centers it evaluates both the two-quadratic resultant and the elementary symmetric expression with common denominator \(S^6\), checking exact agreement.

For \(\mathcal R=(B-D)^2+(C-A)(BC-AD)\) put \(A=ab\), \(B=a^2+b^2-4\), \(C=ce\), \(D=c^2+e^2-4\).
On this box \(|A|,|C|\le9,\ |B|,|D|\le14,\ |B-D|,|C-A|\le18\).
Differentiating in \(a\) gives \(4a(B-D)-b(BC-AD)+(C-A)(2aC-bD)\), of magnitude less than 4096, and symmetry gives the same bound for the other variables.
The mean-value bound \(32768/S\) for a quartet therefore covers all arguments in their certified boxes.
The program multiplies these rational enclosures, rounding both mantissas outward while retaining their common power of two.
When the final enclosure contains exactly one integer, integrality of \(D_4(f)\) identifies it uniquely, including its sign.
If the enclosure is too wide the calculation doubles its precision from an initial 96 bits.
The largest precision used in the complete run was 1536 bits.
An independent reviewer repeated the complete calculation and used exact integer determinants for all seven inputs of degree at most twelve. [Independent examination](../../../audits/reviews/Yin_R_G0562_v1739.md#finding)

## Reproduction

From the repository root run the following with Python and SymPy.

~~~powershell
python -B mathematics/computations/programs/Yin_J_G0195/quartets.py mathematics/computations/programs/Yin_J_G0164/inputs/boyd.tsv
~~~

The complete result replaces `mathematics/computations/outputs/Yin_J_G0195/quartets.json` only after all rows certify.
Row labels are strings so Boyd's decimal row identifiers retain their original spelling.
