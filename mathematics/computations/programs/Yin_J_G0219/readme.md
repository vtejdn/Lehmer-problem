---
author: Yin
---

# Two rows of powers for 72 small Salem numbers and binomials of comparable degree

<a id="statement"></a>
## Inputs and comparison

I ran this finite comparison for Sheng Yin on 28 December 2026 UTC under [S19](../../../strategies/Yin_S_G0019.md#pullbacks) and [S37](../../../strategies/Yin_S_G0037.md#mechanisms) for the [common question](../../../tasks/Yin_T_G0002_v1.md#contract).
Use the 72 coefficient lists from [Mossinghoff's table](../../../audits/literature/Mos26b/readme.md) in rank order, with cutoff \(49/37\).
[J174](../Yin_J_G0174/readme.md#powers) checks primitivity for these inputs.
All powers preserve degree by the [unique largest conjugate argument](../../../claims/Yin_C_G0345_v392.md#local).
This test uses the polynomials exactly and neither assumes a complete list at arbitrary degree nor treats each entry as a strict record.

For each \(q=3,5,7\) and each input of degree \(d\), use all \(1\le j<q\).
Also use \(Z^D-2\) once for each distinct \(D=d\) if \(q\nmid d\) and \(D=d+2\) otherwise.
This gives \(\gcd(D,q)=1\) and permits a direct check against the [sharp examples](../../../claims/Yin_C_G0345_v1017.md#sharp).
Below, \(d\) is always the degree of the actual polynomial being tested.

With \(P(\alpha)=0\), \(x=\alpha^q\), use the [ordinary and adjusted minima](../../../claims/Yin_C_G0345_v1017.md#statement) \(n_j=\min\deg R\), \(qe_j=\min\deg(R(Z)^q/Z^j)\) over \(R(x)=\alpha^j\).
Define
\[
  \Delta=\sum_{j=1}^{q-1}qe_j-d\lfloor q^2/4\rfloor,\qquad
  \bar n=\frac1{q-1}\sum_{j=1}^{q-1}n_j .
\]
On \(S_l=\{iq,iq+j:0\le i\le l\}\) take \(l=\min(\lfloor\sqrt d\rfloor,\lfloor(d-1)/4\rfloor)\).
This keeps a square root scale subject to retaining at most \(d/2+1\) columns for the even degrees in the test.
Measure the [full modulus](../../../claims/Yin_C_G0948_v5.md#statement) \(Q\), allowing a separate locally primitive relation for each prime power, and the maximum gcd degree \(d\Delta_p\) at \(p=2,3,5,7,11,13\).
Use \(Q=0\) in the file to denote no finite bound.
The calculation of \(Q\) covers all primes.

<a id="results"></a>
## Results

The two minima in each row of the first table occur at the same rank.
The last column counts Salem inputs for which every \(n_j=d/2\).

| \(q\) | Minimum \(\Delta/d\) | Minimum \(\bar n/d\) | Rank | \(d\) | \(n_j\) in target order | All maximal |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 0 | 13/40 | 14 | 20 | 7, 6 | 18 |
| 5 | 1/5 | 19/60 | 28 | 30 | 6, 12, 13, 7 | 25 |
| 7 | 7/3 | 19/54 | 16 | 18 | 3, 6, 9, 9, 7, 4 | 48 |

At rank 14 the polynomial \(Z^{20}-Z^{18}-Z^{15}-Z^5-Z^2+1\) already occupies two classes modulo three.
Both widths equal 20.
At rank 28, \((1-Z)P\) occupies classes zero and one modulo five, and the four widths are \(31,62,62,31\).
For Lehmer's number at rank one, the three lists of ordinary degrees are \((4,3)\), \((5,3,4,5)\) and \((5,5,4,5,5,5)\), with \(\Delta=2,24,82\).
Every binomial input has \(\Delta=0\).

The second table counts individual targets.

| Inputs | \(q\) | \(Q=1\) | \(Q=2\) | \(Q=3\) | Unbounded |
| --- | --- | --- | --- | --- | --- |
| Salem | 3 | 144 | 0 | 0 | 0 |
| Salem | 5 | 287 | 0 | 0 | 1 |
| Salem | 7 | 428 | 0 | 2 | 2 |
| Binomial | 3 | 28 | 0 | 0 | 0 |
| Binomial | 5 | 37 | 16 | 0 | 11 |
| Binomial | 7 | 4 | 66 | 0 | 32 |

The unbounded Salem cases are rank 3 at \((q,j,l)=(5,3,3)\) and rank 16 at \((7,1,4),(7,6,4)\).
The cofactor \(Z^4+1\) works in the first two cases, and multiplying the second relation by \(Z^6\) gives the third.
These have rational dependence at the test length, so they cannot be used with a premise of independence on longer rows.
The two finite values \(Q=3\) occur at ranks 41 and 69 for \((7,1,2)\) and \((7,6,4)\), respectively.

All 540 Salem targets with \(d\ge20\) have \(Q=1\).
Among them the only \(\Delta_p\ge2/3\) at the six inspected primes are \(16/24\), \(24/28\), \(14/20\) at \((\text{rank},q,j,p)=(17,5,4,3),(72,5,1,3),(64,7,3,5)\), respectively.
The adjusted sum can thus attain its floor even in the Salem table, while a large gcd at one prime need not yield any full modulus.
The lengths here are only 1 through 6.
There is no inference about the frequency of such events at growing \(q,l\) or about the existence of shrinking records.

<a id="method"></a>
## Exact checks

The [main program](returns.py) extends the vectors of powers in the monomial basis modulo \(P\) by a one-step shift and subtraction.
It checks the rank of the first \(d\) powers of \(x\).
In increasing order on the two classes let \(E_j\) be the exponent at the first dependent column.
Then \(n_j=\lfloor E_j/q\rfloor\), since a relation exists at \(l=d/2\) by dimension and the two separate rows are independent through that length.
The [width calculation](../../../ledger/Yin_L_G0496_v1.md#question) gives \(qe_j=\min(E_j,E_{q-j})\).
Indeed the width after removal of the lowest monomial equals the adjusted degree times \(q\) for a coprime numerator and denominator.
Cancelling any common polynomial can only decrease this width.
A relation starting in class \(j\) shifts to classes \(0,q-j\), and the complementary map \(R\mapsto Z/R\) preserves the adjusted degree.
The minimum width is attained within the two prefix tests since it is at most \(q(d/2)+q-1\).
After shifting, both row degrees are therefore less than \(d\), so a nonzero denominator cannot vanish at \(x\).

For full column rank, \(Q\) is the largest diagonal entry in [Smith normal form](../../../audits/literature/Sta16b/readme.md#smith).
Indeed invertible integer changes preserve the local test and the diagonal form admits a primitive kernel modulo \(p^b\) exactly when \(p^b\) divides the last entry.
This reduction applies to the rectangular matrix by Euclidean row and column operations, clearing a pivot that divides the remaining block before proceeding recursively.
If it fails to divide an entry, adding that row to the pivot row allows a further gcd reduction of the pivot.
A missing pivot gives rational dependence and unbounded moduli.
For the partial test the program enumerates monic divisors of \(\bar P\), retaining multiplicities, and checks when the columns of powers become dependent modulo the divisor.

For the binomials let \(1\le v<q\) satisfy \(vd+j\equiv0\bmod q\) and put \(a=(vd+j)/q\).
Two powers become proportional precisely when their exponents agree modulo \(d\).
The first collisions in the two directions give \(n_j=\min(a,d-a)\) and \(qe_j=d\min(v,q-v)\).
Before any collision the columns are distinct coordinate vectors scaled by powers of two, so \(Q=2^{\lfloor(lq+j)/d\rfloor}\).
The program checks these formulas in every control row.

The [second program](check_returns.py) computes powers by polynomial remainders and checks both maximal shifted windows at the proposed minimum width and one less.
It tests the ordinary length and its predecessor directly.
For a full rank matrix the rows generate a lattice in the test coefficient space.
The least common multiple of the denominators of the inverse of its Hermite basis is the least integer sending the whole coordinate lattice into this row lattice, hence the same largest Smith entry.
For each partial maximum it verifies factor reconstruction and checks every potentially improving divisor using the complementary columns of the multiplication matrix.
A multiple of the divisor with the prescribed support exists exactly when vanishing in the holes leaves a nonzero multiplier.
This second computation shares the parser and arithmetic library with the first and was written by the same agent.

<a id="reproduction"></a>
## Reproduction

Use the [native table and recovery command](../Yin_J_G0173/readme.md#reproduction) at the fixed revision there.
From the repository root with Python 3.14.3 and python-flint 0.9.0, run with assertions enabled.

~~~sh
python -B mathematics/computations/programs/Yin_J_G0219/returns.py
python -B mathematics/computations/programs/Yin_J_G0219/check_returns.py
~~~

The first program regenerates `mathematics/computations/outputs/Yin_J_G0219/returns.tsv` with columns for rank (zero for a binomial), degree, input power, target, ordinary degree, width, slack, test length, full modulus and six gcd degrees.
The second verified all 1,058 rows and 6,348 gcd maxima and prints the extrema and exceptional cases above.
