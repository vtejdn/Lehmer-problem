---
author: Yin
---

# Primitive triples from two full resultants of Lehmer's polynomial

<a id="scope"></a>
## Question and scope

For \(p=2,3\) and \(n=1,10\), how large is the radical after removing the common factor from the two positive squares \(D_{p,n}\)?
A research delegate for Yin developed this exact calibration on 2026-12-13 UTC for [G0001](../../../tasks/Yin_T_G0002_v1.md#contract).
The same delegate first tested it interactively and wrote and ran the retained verifier.
The two algorithms below cross-check the four resultants within one calculation.

Take the degree-ten polynomial \(P=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1\) from [McM02, published Table 6, p. 180, row 1](../../../audits/literature/McM02/Yin_U002.md#small-canonical-spectrum).
Only the polynomial identification is used from that source.
The [integral example in C928 v2](../../../claims/Yin_C_G0928_v2.md#example) gives its trace polynomial \(f=t^5+t^4-5t^3-5t^2+4t+3\), irreducibility, preservation of power degrees and \(0<m(P)<1/6\).
The second index \(n=10\) equals the original degree.

## Files

[verify.py](verify.py) contains both inputs, the indices, the two determinant algorithms, complete trial division and the expected calibration values.
The polynomial tuples are in descending order.
The program verifies \(P(X)=X^5 f(X+X^{-1})\) by binomial expansion before using the two separate inputs.
No external data files are needed.

<a id="reproduction"></a>
## Reproducing the two resultant calculations

Run the following command at the project root.

~~~text
python -B mathematics/computations/programs/Yin_J_G0206/verify.py
~~~

The retained program was run with Python 3.13.15 and its standard library, also with the option `-O`.
The calculations use integers and exact rational arithmetic with no tolerances or random choices.
The program needs no prerequisite runs or output directories, writes no files and prints its results only after both cases pass.
A failed check raises an exception even with assertions disabled.

<a id="methods"></a>
### Two calculations of every resultant

Use the [full-root convention of C231 v1](../../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) and \(D_{p,n}=\operatorname{Res}(P_{[pn]},P_{[n]})\).
The first calculation starts from \(P\).
For \(A(z)=z^{10}P(1/z)=\sum_{j=0}^{10}a_jz^j\), the formal identity
\[
           -z A'(z)=A(z)\sum_{j\ge1} T_j z^j,
           \qquad T_j=\sum_{P(\alpha)=0}\alpha^j
\]
follows by differentiating the product of the ten factors \(1-\alpha z\).
Coefficient comparison determines \(T_1,\ldots,T_{300}\) successively.
Replacing \(T_j\) by \(T_{kj}\) in that identity recovers the descending coefficients of \(P_{[k]}\) through degree ten, checking each exact division.
For the classical identities through degree ten see [Mas12, p. 2, Problem 7(a)](../../../audits/literature/Mas12/readme.md#newton-identity-selected-attribution).
The power-one reconstruction is checked against \(P\).

The twenty rows of the Sylvester matrix are the ten shifts of each polynomial, starting with the highest shift of \(P_{[pn]}\), in descending monomial order.
Elimination with rational pivots tracks row swaps.
Equivalently, reducing the last ten rows modulo the first monic polynomial leaves multiplication by \(P_{[n]}\) modulo \(P_{[pn]}\) in the last ten columns.
The first ten pivots in this reduction are one.
Evaluation at the ten distinct powered roots diagonalizes that multiplication, giving precisely the product of differences defining \(D_{p,n}\).

The second calculation starts from \(f\).
It computes multiplication by \(C_k(t)\) on the ascending basis \(1,t,\ldots,t^4\) modulo \(f\), using \(C_0=2,\ C_1=t,\ C_{k+1}=tC_k-C_{k-1}\).
Write this matrix as \(A_k\).
On ordered pairs of basis indices it forms \(A_{pn}\otimes I_5-I_5\otimes A_n\).
Evaluation at pairs of distinct or equal roots of \(f\) gives the 25 diagonal entries \(C_{pn}(t_i)-C_n(t_j)\) in the evaluation basis, since \(f\) has five simple roots.
Thus the [folded product identity in C929 v2](../../../claims/Yin_C_G0929_v2.md#square) makes the square of this determinant equal to the first calculation.
Euclidean row subtraction and interchange triangularize the integer matrix, decreasing the absolute lower entry at each division and tracking the sign change at each swap.
The program checks equality of the two answers, positivity and divisibility by \(p^{10(1+v_p(n))}\) for each pair.

<a id="radicals"></a>
### Prime factors after removing the common divisor

Let \(U_p\) be the absolute value of the second determinant.
Divide \(U_2,U_3\) by their gcd and sort the quotients as \(x<y\).
The verifier checks coprimality and the positive primitive triple \((a,b,c)=(x^2,y^2-x^2,y^2)\).
It factors \(x,y,y-x,y+x\) by trial division until the candidate divisor squared exceeds the remaining integer.
For every returned factor it checks the absence of divisors from two through its integer square root.
It reconstructs each input and then \(abc\) with all exponents, taking twice the exponents from \(x,y\).
Multiplying the distinct primes in this combined factorization gives the radical even when the last two factors overlap.

<a id="results"></a>
## Results and limits

Both calculations agreed for all four pairs.
The following are exact integers.

| \(n\) | \(U_2\) | \(U_3\) | \(\gcd(U_2,U_3)\) | \(x\) | \(y\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 32 | 243 | 1 | 32 | 243 |
| 10 | 30643035136 | 214223000246829 | 49 | 625368064 | 4371897964221 |

| \(n\) | Distinct prime divisors of \(abc\) | \(\operatorname{rad}(abc)\) | \(c\) |
| --- | --- | ---: | ---: |
| 1 | 2, 3, 5, 11, 211 | 69630 | 59049 |
| 10 | 2, 3, 5, 29, 461, 9421, 9511, 21059, 109073, 636569, 996967, 8017609 | 420019552458419291860784274372415775787330 | 19113491809559724196136841 |

In both cases the radical exceeds \(c\).
This only tests the indicated scalar construction at two indices of one genuine positive-measure input.
It gives no estimate on a shrinking sequence, on other exponents or on other primitive triples.
