---
author: Yin
---

# Seven parity tests for primitive quadratic characters on odd denominators

<a id="statement"></a>
## Question and scope

This project computation supplies the [seven witnesses for C933 v29](../../../claims/Yin_C_G0933_v29.md#witnesses) under [G0001](../../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../../../tasks/Yin_T_G0002_v1.md#contract) and [S20](../../../strategies/Yin_S_G0020.md#tower).
The research delegate who developed the reduction for Yin wrote and ran both programs on 2026-12-15 UTC.
The question is whether each candidate primitive quadratic homomorphism in the [five-prime family](../../../claims/Yin_C_G0933_v29.md#family) has an auxiliary odd integer \(t>1\) for which the two sides of the [necessary identity (A)](../../../claims/Yin_C_G0933_v29.md#test) disagree for either choice of the constant on the angular side.

For every nonempty subset of \(3,5,17,257,65537\), form the product \(d\) and the sum \(\lambda\) modulo two of the local nonsquare indicators on the units.
Keep precisely those subsets with \(\lambda(-1)=\lambda(2)=0\).
For each retained \(d\) we specify one \(t\) prime to \(d\) with odd order of two modulo \(t\).
The [arithmetic reduction in v29](../../../claims/Yin_C_G0933_v29.md#coefficients) explains the bits \(P,Q,P_1,Q_1\) and why \(P\ne Q\) with \(P_1=Q_1=0\) suffices.
No enumeration of dyadic levels is involved.

<a id="programs"></a>
## Files

* [verify.py](verify.py) reconstructs the cases, checks the prime and order facts, evaluates the sums by blocks and checks the first two products by cyclic convolution.
* [direct.mjs](direct.mjs) scans every integer of every half interval using a separate construction of the character and the unsimplified residue formulas.

Both programs contain their inputs, including the selected tests and expected bits.
No modules from the other implementation, data files, saved results, packages outside the standard libraries or output directories are required.

<a id="run"></a>
## Reproduction

Run from the repository root with Python 3.10 or later for the first command and Node.js 22 for the second.
The commands can be run separately in either order.

~~~text
python -B mathematics/computations/programs/Yin_J_G0212/verify.py
node mathematics/computations/programs/Yin_J_G0212/direct.mjs
~~~

Both write only to standard output on success and raise an error on a failed check.
The block calculation is the fast reproduction.
The direct check takes \(143165576\) iterations for the largest case alone.

<a id="arithmetic"></a>
## Exact sums and order of updates

For \(1\le k\le h=(d-1)/2\) take least nonnegative residues and put
\[
 V(a)=\lfloor \rho_d(a)/2\rfloor\bmod2,\qquad
 S_k=\sum_{\ell=1}^{k} V((2\ell-1)t),\qquad S_0=0 .
\]
All retained \(d\) are one modulo eight.
With sums in \(\mathbb F_2\), use
\[
 B_k=S_k+V(kt),\qquad
 C'_k=(V(k)+V(2k))(\lfloor kt/d\rfloor\bmod2).
\]
The four sums, in the order printed, add
\[
             \big(B_k\lambda(2kt),\ C'_k\lambda(k),\ B_k,\ C'_k\big)
\]
only for \((k,d)=1\).
In particular \(S_k\) includes every preceding increment and the current one, even at nonunits.
The root sum uses the permutation of sign pairs by \(2t\), while the angular sum uses \(k\) itself.
The two control sums use the complete primitive class.

<a id="blocks"></a>
### Periods inside a block

The Python program uses integers throughout.
Starting at \(L=1\), put \(u=\lfloor(2L-1)t/d\rfloor\) and \(v=\lfloor Lt/d\rfloor\).
The last index with both quotients unchanged is
\[
 R=\min\left(h,\left\lfloor\frac{(u+1)d-1+t}{2t}\right\rfloor,
                  \left\lfloor\frac{(v+1)d-1}{t}\right\rfloor\right).
\]
This follows by imposing both strict upper inequalities on the integer numerators.
The next block starts at \(R+1\).

Within this interval \((2k-1)t-ud\) increases by \(2t\), so its half rounded down alternates in parity.
Every four consecutive increments of \(S\) sum to zero.
Thus \(S_k\) repeats at distance four within the block, with initial value supplied by \(S_{L-1}\).
Also \(kt-vd\) changes by \(4t\) at that distance, and \(k,2k\) do not wrap modulo \(d\) on the half interval.
Hence \(B_k,C'_k\) each have period four there.
One representative from each occurring progression suffices.
The final value \(S_R\) is obtained from \(S_{L-1}\) by processing the first \((R-L+1)\bmod4\) increments.
This update is independent of all unit restrictions.

<a id="progressions"></a>
### Character sums along a progression

For the progression starting at \(k_0\) of step four through \(R\), use inclusion-exclusion over all divisors \(b\mid d\) to retain only units.
For \(b\mid k\) write \(k=bm\).
The first \(m\) is the smallest integer at least \(\lceil k_0/b\rceil\) congruent to \(bk_0\bmod4\), since \(b^2\equiv1\bmod4\).
The step in \(k\) becomes \(4b\).
Use the integer sign \((-1)^{\#\{p\ {\rm prime}:p\mid b\}}\) for the unit count and XOR for the character sum because both signs become one modulo two.
For each fixed \(k\) the divisor weights sum to \(\prod_{p\mid\gcd(k,d)}(1-1)\), one for units by the empty product and zero otherwise.

For this calculation alone, extend each local nonsquare bit by zero at residue zero and sum these extensions on all integers.
The value agrees with \(\lambda\) at units, and inclusion-exclusion cancels every nonunit.
A prime \(p\mid b\) contributes zero on this progression.
For \(p\nmid b\) the step \(s=4b\bmod p\) is a unit.
The bits at residues \(is\bmod p\) have period \(p\) and total parity zero since \((p-1)/2\) is even.
Two periods of prefix sums suffice for any starting position, using the offset \(k_{\rm first}s^{-1}\bmod p\) and the progression length reduced modulo \(p\).
The program forms the local tables by marking the squares.
It recovers the twisted sum from \(\lambda(2kt)=\lambda(2t)+\lambda(k)\) on units.
The total unit count must be \(\frac12\prod_{p\mid d}(p-1)\), using the primes dividing \(d\).

For \(d=17,257\) the additional calculation forms each coefficient at \(a\) of the cyclic product by summing \(V(j)V(a-tj)\) over all \(j\bmod d\).
It adds \(V(a/2)\), with division modulo \(d\), and sums with the original label \(a\) over the angular half.
This checks the recurrence and its permutation without using the block calculation.

<a id="scan"></a>
### Direct calculation and integer ranges

The JavaScript program checks that the successive powers of three visit all \(p-1\) nonzero residues exactly once at each retained prime.
Their exponent parities therefore mark the nonsquares.
The sentinel at zero excludes nonunits after the prefix update.
It evaluates \(V(a)=g_d(a/2)+g_d(a)\) by modular halving and \(g_d(a)=\rho_d(a)\bmod2\).
It forms the angular multiplier as \(g_d(kt)+g_d(k)\) and looks up the two character arguments separately.

Every argument and product used as an integer is below \(2^{35}\), including \(2kt\le(d-1)t\) for \(d\le286331153,\ t\le73\).
JavaScript numbers therefore represent these integers exactly.
Remainders use positive integers and division by two is applied to an even integer.
Only bits enter bitwise arithmetic.
There is no rounding tolerance or random input.

<a id="outcome"></a>
## Results and limits

At 2026-12-15T12:45 UTC the authoring delegate ran the retained programs with Python 3.13.15 and Node.js 22.22.2 and compared their output lines.
Both completed and returned exactly the following rows.

~~~text
d t ord_t(2) P Q P1 Q1
17 7 3 1 0 0 0
257 23 11 0 1 0 0
4369 47 23 0 1 0 0
65537 47 23 1 0 0 0
1114129 23 11 0 1 0 0
16843009 49 21 0 1 0 0
286331153 73 9 1 0 0 0
~~~

The block and direct methods reproduce the seven witnesses originally found with in-memory integer residue calculations by the same delegate.
The order test includes the composite auxiliary index \(49\).
All seven discrepancies persist for both choices of the angular constant.
The two implementations supply a calculation check by one authoring agent.
The [reduction and its limits](../../../claims/Yin_C_G0933_v29.md#scope) govern the passage to unbounded exponents.
The programs supply no general classification outside this family and no estimate on the norm of an ideal.
