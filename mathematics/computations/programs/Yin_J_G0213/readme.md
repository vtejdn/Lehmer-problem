---
author: Yin
---

# Two failed reflection identities at prime-square conductors

<a id="statement"></a>
## Question and scope

For [G0001](../../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../../../tasks/Yin_T_G0002_v1.md#contract) and [S20](../../../strategies/Yin_S_G0020.md#multipliers), test the [necessary coefficient identity of C933 v34](../../../claims/Yin_C_G0933_v34.md#square) at \(p=1093,3511\).
The research delegate who developed the argument for Yin wrote and ran both programs on 2026-12-15 UTC.
The two primes are the entire input list.

For each odd prime \(p\) put \(f=p^2\) and \(L=\lfloor f/8\rfloor\).
The programs first check primality by trial division and \(2^{p-1}\equiv1\bmod f\).
For \(p\nmid a\) put \(q_p(a)=(a^{p-1}-1)/p\bmod p\).
In \(\mathbb F_2[X]/(X^p-1)\) compute
\[
 C(X)=\sum_{\substack{1\le a\le L\\p\nmid a}}X^{-q_p(a)},
 \qquad C(X)^p=\sum_{i=0}^{p-1}b_iX^i .
\]
The exponents in the first sum are reduced modulo \(p\).
We test \(b_0=b_{p-1}\), which [the common matching at level eight](../../../claims/Yin_C_G0933_v34.md#eight) would require.

<a id="programs"></a>
## Files

* [fibers.py](fibers.py) lists the units by their residue modulo \(p\) and uses integer bit operations for polynomial multiplication and binary exponentiation.
* [direct.py](direct.py) scans the interval in order and multiplies the required Frobenius powers by cyclic convolution of coefficient arrays.

Each program contains both inputs and its own checks.
They share no code and need no data files, packages outside the Python standard library or earlier runs.
Each returns both polynomials as byte strings of length \(p\) in increasing exponent order through its function `coefficients(p)`.
The main routine raises an exception if the two tested coefficients differ from the observed ordered pair \((0,1)\).

<a id="run"></a>
## Reproduction

Run these commands from the repository root with Python 3.8 or later.
The two standalone runs may be made in either order.
The last command recomputes both pairs of arrays and compares them in full.

~~~text
python -B mathematics/computations/programs/Yin_J_G0213/fibers.py
python -B mathematics/computations/programs/Yin_J_G0213/direct.py
python -B -c "from runpy import run_path; d='mathematics/computations/programs/Yin_J_G0213/'; f=run_path(d+'fibers.py')['coefficients']; g=run_path(d+'direct.py')['coefficients']; print([(p, f(p)==g(p)) for p in (1093,3511)])"
~~~

All arithmetic is integral or binary, without random choices or tolerances.
All three commands use only memory for intermediate values and print to standard output.
The retained programs suffice to reconstruct both finite witnesses from empty outputs.

<a id="arithmetic"></a>
### Enumeration and cyclic products

The first program writes \(a=r+tp\) uniquely with \(1\le r<p\) and \(0\le t\le\lfloor(L-r)/p\rfloor\).
Modulo \(p^2\) this equals \(r(1+pt r^{-1})\), with the inverse taken modulo \(p\).
The [quotient calculation](../../../claims/Yin_C_G0933_v34.md#normalization) gives
\[
                  -q_p(a)\equiv -q_p(r)+t r^{-1}\pmod p.
\]
Computing \(r^{p-1}\) modulo \(p^2\) before subtracting one and dividing by \(p\) preserves the quotient modulo \(p\).
The program checks that the number of terms is \(L-\lfloor L/p\rfloor\).
It toggles the corresponding bit for each term.
In a product, each set bit of one factor shifts the other factor by its exponent, and exclusive OR sums the shifts.
The ordinary product has degree at most \(2p-2\), so folding the high bits down by \(p\) once gives the reduced product.
Starting with result one and power \(C\), the program multiplies the result by the current power for each set bit of \(p\), squaring the power after each bit from low to high.

The second program omits exactly the multiples of \(p\) and evaluates the quotient separately at each remaining integer.
Since \(p\) is odd, \(L=(p^2-1)/8\) and the number of omitted multiples is \(\lfloor p/8\rfloor\).
The program checks the resulting unit count.
It toggles one byte per term and forms
\[
              C(X)^p=\prod_{i:\,\text{bit }i\text{ of }p\text{ is set}}C(X^{2^i})
\]
by repeated squaring in characteristic two.
For each factor every pair of occupied indices \(j\) in the running product and \(a\) in \(C\) toggles the byte at \((j+2^ia)\bmod p\) in a fresh array.

<a id="outcome"></a>
## Results and limits

Both standalone commands ran with Python 3.13.15 and printed the same rows.
The columns give \(p,f\), the numbers of nonzero coefficients of \(C,C^p\), and \(b_0,b_{p-1}\), in that order.

~~~text
1093 1194649 579 533 0 1
3511 12327121 1730 1774 0 1
~~~

The respective interval bounds were \(149331,1540890\), with \(149195,1540452\) units.
Both runs completed the primality, doubling, count and coefficient checks.
The full comparison printed `[(1093, True), (3511, True)]`.
Thus both computations give the discrepancy used in [C933 v34](../../../claims/Yin_C_G0933_v34.md#exclusions).
The same delegate performed both calculations.
The comparison covers both complete arrays at each of these two primes and supplies no independent review.
It does not classify the primes satisfying the doubling congruence, test other conductors or estimate the cost of the ideals in S20.
