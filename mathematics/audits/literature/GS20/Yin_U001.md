---
author: Yin
---

# Irreducibles with prescribed leading coefficients and a coprime finite residue

<a id="gs20-u001"></a>
<a id="hayes-characters"></a>
## The Hayes character estimate used here

I checked §2.1.1–2.1.5 of [Gorodetsky and Sawin, arXiv v2, pp. 7–9](../../../literature/pdf/GS20--arxiv-v2.pdf#page=7).
For a prime power \(q\), a nonnegative integer \(l\) and a nonzero monic \(M\in\mathbb F_q[T]\), their equivalence relation remembers the first \(l\) coefficients below the leading coefficient of a monic polynomial and its residue modulo \(M\).
The finite modulus may have repeated factors.
By (2.1), the group of invertible classes has order \(K=q^l\Phi(M)\), where \(\Phi(M)=|(\mathbb F_q[T]/M)^\times|\) and \(\Phi(1)=1\).
Each combination of the \(l\) coefficients and a unit residue is one class.
Characters are extended by zero on polynomials having a common factor with \(M\). [Definitions and character orthogonality (2.4), pp. 7–8](../../../literature/pdf/GS20--arxiv-v2.pdf#page=8)

Write \(\Lambda_q(P^e)=\deg P\) for \(P\) monic irreducible and \(e\ge1\), taking zero elsewhere.
For every nonprincipal character of this group and every \(n\ge1\), equation (2.9) bounds the absolute value of \(\sum_{\deg f=n}\Lambda_q(f)\chi(f)\), over monic polynomials, by \((l+\deg M-1)q^{n/2}\).
The principal character has generating function \(L(u,\chi_0)=(1-qu)^{-1}\prod_{P\mid M}(1-u^{\deg P})\), with distinct monic irreducible divisors in the product. [Euler products and estimate (2.9), p. 9](../../../literature/pdf/GS20--arxiv-v2.pdf#page=9)

I use the absolute bound (2.9), including for characters induced from smaller moduli.
In reading (2.7)–(2.8), finite Euler factors omitted on induction can give reciprocal roots of modulus one other than one.
For instance over \(\mathbb F_3\) the nonprincipal character of the constant term modulo \(T\) has \(L=1\); when extended by zero at \(T+2\) its \(L\)-function is \(1+u\).
For the claimed estimate, the primitive character bound and the omitted factors \(1-\chi^*(P)u^{\deg P}\) bound every reciprocal root in absolute value by \(\sqrt q\).
The degree is at most \(l+\deg M-1\) by character orthogonality.
Logarithmic differentiation gives (2.9) with this bound also in the imprimitive case.
I accepted the primitive Riemann hypothesis used in §2.1.5 at theorem-statement scope and checked this passage to imprimitive characters and the counting deduction below.

<a id="prescribed-irreducibles"></a>
## An irreducible in every sufficiently large degree

Fix \(q,l,M\) as above.
For every sufficiently large integer \(n\), **every** prescribed list of \(l\) next-to-leading coefficients together with **every** invertible residue modulo \(M\) occurs on a monic irreducible polynomial of degree exactly \(n\).
The threshold is uniform in the list and the residue; these may change with \(n\).
More precisely, if \(\pi_C(n)\) counts such irreducibles in one specified class \(C\), then
\[
   \left|n\pi_C(n)-\frac{q^n}{K}\right|
    \le \bigl(\max(0,l+\deg M-1)+2\bigr)q^{n/2}
           +\frac{\deg M}{K}.
\]
This is a direct consequence of [§2.1, (2.4), (2.6) and (2.9)](../../../literature/pdf/GS20--arxiv-v2.pdf#page=9).
Indeed orthogonality expresses the sum of \(\Lambda_q\) on \(C\) as the average of the twisted sums with character coefficients of modulus one.
The principal term before averaging is \(q^n-\sum_{P\mid M,\,\deg P\mid n}\deg P\), and the nonprincipal terms satisfy (2.9).
The weighted contribution of proper powers of irreducibles in any class is at most \(\sum_{d=1}^{\lfloor n/2\rfloor}q^d\le2q^{n/2}\), since there are at most \(q^d/d\) degree-\(d\) monic irreducibles and the exponent of any contributing power of such a polynomial is determined by \(n\).
Subtracting those terms leaves precisely \(n\pi_C(n)\).
For fixed data the main term eventually exceeds this error in every degree.

In particular, to prescribe also the first \(s\ge1\) coefficients starting at the constant term, use their residue modulo \(T^s\) with nonzero constant coefficient.
An additional unit residue modulo a fixed \(M_0\) coprime to \(T\) combines with it by the Chinese remainder theorem into the finite modulus \(M=T^sM_0\).
This permits a fixed Taylor jet at other finite points, or a residue modulo the square of a fixed polynomial, provided that residue is invertible.
The statement uses one irreducible in a single progression and a sufficiently large degree for the selected constraints.
