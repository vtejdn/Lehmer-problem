---
author: Yin
---

# Review of power orders and full Frobenius resultants for two signs of a reciprocal unit

On 2026-12-10T17:32 UTC a reviewer outside the development of G0905 physical version 8 independently examined the prepared argument, including its final section on the two complete resultants.
The reviewer checked the three mathematical inputs below and recomputed the root counts, integer order comparisons and two-sign evaluations.
After checking the third section the reviewer clarified its heading to identify the odd-prime valuations of doubling resultants.
At 17:34 UTC the reviewer compared all four sections with the registered G0905 physical version 8 and confirmed that the mathematical text agrees.

<a id="finding"></a>
## The orders agree at all powers and the complete resultants separate at the first doubling

Modulo two the given polynomial has as roots all the primitive \(3^{r+1}\)-th roots.
The orders of two modulo these conductors are \(2\cdot3^r\).
Indeed the exponent must be even, and for \(s=3^j h\) with \(3\nmid h\), \(v_3(4^h-1)=1\) by the geometric sum and each of the next \(j\) cubings adds exactly one.
The full Frobenius orbit thus has the degree of the reduction, giving irreducibility over \(\mathbb Q\).
After division by \(z^m\) the polynomial is \(C_m(x)-A C_{m-2}(x)+1\) at \(x=z+z^{-1}\).
At the listed \(m-1\) points from \(2\) to \(-2\) the term of modulus \(2A\) determines the alternating sign.
There is a zero in each of \(m-2\) open intervals and one on each exterior side by the endpoint signs and the monic odd leading term.
This exhausts degree \(m\) and works also at \(m=3\).
The lifts consist of \(d-4\) compact roots and two distinct real reciprocal pairs.
At the positive exterior root \(\lambda\), evaluation at \(-\lambda\) removes \(2\lambda^m\); the unique negative exterior root consequently has larger modulus.
Testing \(t>1\) on both sides of \(\sqrt A\) in \(P_m(\pm t)/t^{2m-2}\) proves both limits for fixed \(A\), and the sum of the two exterior logarithms tends to \(\log A\).
For any positive exponent, the unique conjugate of largest modulus has a singleton power fiber, since any other preimage would have the same modulus.
All fibers over conjugates have equal size, so every positive power has degree \(d\).

The equation of the root expresses \(\alpha^m\) as an integral polynomial in \(\alpha^2\).
The inverse of \(\alpha^2\) belongs to its own integer order by the unit constant term of its minimum.
Multiplication by \((\alpha^2)^{-(m-1)/2}\) recovers \(\alpha\), proving the first global index equality.
The coefficient map for the full powered root list has integer polynomial coordinates by symmetric functions, so it commutes with reduction modulo the possibly composite \(A\).
It fixes \(\Phi_{3m}\) for each positive exponent prime to three because the exponent permutes all primitive roots in characteristic zero.
For distinct \(a,b\) the maxima of the powered moduli differ, hence the irreducible powered minima are coprime.
Writing their difference as \(A\) times an integer polynomial and multiplying its evaluations at all \(d\) conjugates yields \(A^d\mid R_{a,b}\).
The remaining factor is an integer by the norm or resultant formula.
For \(3\nmid a\) and \(p\ne3\), the coefficient congruence for a Frobenius power supplies the simultaneous modulus \(p^{1+v_p(a)}\), so the least common multiple of this modulus and \(A\) can be used before taking the \(d\)-fold product.
At every \(\ell\mid A\), \(\ell\ne3\), the two reductions are separable because \(z^{3m}-1\) is separable there.
Both discriminants are \(\ell\)-units, and their ratio is the square of the index of the displayed power orders by degree preservation.
This gives \(v_\ell(I_{a,p})=0\), including the allowed case \(\ell=p\).

Changing the sign of the generator leaves each individual power order unchanged, and hence leaves every adjacent index unchanged.
When \(a\) is coprime to six, the negative lower polynomial reduces to \(\Phi_{3m}(-z)=\Phi_{6m}(z)\), whereas the upper reduction is \(\Phi_{3m}(z)\).
For odd \(\ell\mid A\) different from three the corresponding roots have the distinct exact orders \(6m\) and \(3m\) in the residue algebraic closure.
This gives valuation zero on the negative side and the previously proved lower bound on the positive side.
There are two invertible classes in each block of six consecutive exponents, with bounded discrepancy on incomplete blocks, so the density \(1/3\) is uniform in the starting point.
For \(A=10\), combining the separate lower bounds at two and five gives the stated full lower bound at every \(3\nmid a\).
The sign comparison on that density evaluates the specific contribution at five.

To check the full separation at \(a=1\), let \(2c=z^m+z^{-m}\) for an original root \(z\).
The trace equation gives \(A(z^{m-2}+z^{-(m-2)})=2c+1\).
Squaring each of these traces and subtracting two gives
\[
 V=4c^2+2A-2-(2c+1)^2/A
   =\frac{4(A-1)}{A}\left(c-\frac1{2(A-1)}\right)^2+2A-2-\frac1{A-1}.
\]
The number \(c\) is real on both the real pairs and the compact roots, so \(V>1\) throughout.
At the negative squared argument, \(z^m\) in the trace lift and the terms of both odd trace frequencies reverse sign, giving \(P_m(-z^2)=z^{2m}(V-1)\) alongside \(P_m(z^2)=z^{2m}(V+1)\).
The complete upper lists of squares for \(\alpha\) and \(-\alpha\) coincide.
Thus the ratio of the full absolute resultants is the product of \((V+1)/(V-1)\) over all \(d\) original conjugates.
All factors exceed one, and \(|c|\le1\) at the \(d-4\) compact roots gives \(V\le2A+2\).
Monotonic decrease in \(V\) gives the lower factor \((2A+3)/(2A+1)\) at each of those roots.
Taking logarithms gives exactly the stated degree factor \(1-4/d\).
This full comparison holds for each allowed \(A,m\) at the first doubling, with a positive lower limit for the normalized difference at fixed \(A\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Irreducible reciprocal family](../../claims/Yin_C_G0905_v8.md#family) | Exact order modulo powers of three, all compact and real roots, dominant modulus, limiting measures and preservation under all powers. |
| [Finding](#finding) | [Global and local power orders](../../claims/Yin_C_G0905_v8.md#square) | First order equality, composite coefficient modulus, full resultant divisibilities and local discriminant units. |
| [Finding](#finding) | [Two signs](../../claims/Yin_C_G0905_v8.md#signs) | Every power order, odd-prime local valuations, uniform exponent density and the positive-side full lower bound. |
| [Finding](#finding) | [Two complete resultants](../../claims/Yin_C_G0905_v8.md#full) | Signed evaluation at the common squared list, exact global quadratic minimum and lower product over all compact roots at the first step. |
| [Finding](#finding) | [Discriminants and power orders](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equal embedding fibers, full degrees and the discriminant ratio for the two actual orders. |
| [Finding](#finding) | [Frobenius coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | Precise modulus at an arbitrary exponent, combined with the independent modulus \(A\). |
| [Finding](#finding) | [Power orders under a sign change](../../claims/Yin_C_G0905_v3.md#sign-data) | Equality of the individual orders and the use of the two distinct conjugate signs. |
