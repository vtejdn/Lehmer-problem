---
author: Yin
---

# Sparse quotients for rational roots of a specialized equation

<a id="fmz18-u001"></a>
## Theorem 2.2 and the nonzero specialization

Let \(d,\ell\ge 1\), and let \(f\in\mathbb C[t_1,\ldots,t_\ell,Y]\) have degree at most \(d\) in each variable, including \(Y\).
For integers \(n_1,\ldots,n_\ell\), suppose the specialized polynomial
\[
  P(X,Y)=f(X^{n_1},\ldots,X^{n_\ell},Y)\in\mathbb C[X,X^{-1}][Y]
\]
is nonzero and \(P(X,g(X))=0\) for some \(g\in\mathbb C(X)\).
Theorem 2.2 gives polynomials \(U,V\in\mathbb C[X]\) with \(V\ne0\) and \(g=U/V\), each having at most \(B_4(d,\ell)\) nonzero terms.
The coefficients of \(f\) may be arbitrary complex numbers, and \(f\) need not be monic in \(Y\).
The bound is uniform over those coefficients and over the integers \(n_i\).
The authors describe their bounds as effective in §1.7 and give no explicit numerical value for \(B_4\). [Inspected edition](readme.md#edition) · [Theorem 2.2 and §1.7, pp. 8–9](../../../literature/pdf/FMZ18.pdf#page=8)

The warning immediately before Theorem 2.2 allows \(U\) and \(V\) to share a factor, even when \(g\) is a polynomial.
For \(N\ge2\), \((X^N-1)/(X-1)\) has a representation with two terms in each polynomial, while its reduced numerator \(1+X+\cdots+X^{N-1}\) has \(N\) terms.
The theorem bounds term counts in a chosen representation and gives no bound for coefficient heights. [Warning and discussion, pp. 8–9](../../../literature/pdf/FMZ18.pdf#page=8)

The printed statement assumes \(f\notin\mathbb C\) but leaves \(P\ne0\) implicit.
For \(f=(t_1-t_2)Y\) and \(n_1=n_2=1\), the specialized equation reads \(0=0\) for every rational function.
In §2.2 the authors select the highest coefficient of \(Y\) that survives specialization, which requires \(P\ne0\).
Given a rational root, this surviving degree \(e\) is at least one. [Reduction to Proposition 2.5, p. 10](../../../literature/pdf/FMZ18.pdf#page=10)

To check the reduction, first replace \(t_i\) by its inverse and multiply by \(t_i^d\) for each \(n_i<0\), so that the new exponents are nonnegative and the separate degrees remain at most \(d\).
Write \(f_1=\sum_{j=0}^e h_j(t)Y^j\) after dropping higher terms that vanish upon specialization, and write \(h=h_e(X^{|n_1|},\ldots,X^{|n_\ell|})\ne0\).
The polynomial \(h_e^{e-1}f_1(t,Y/h_e)\) is monic in \(Y\), has separate degrees at most \(d^2\), and after specialization has root \(u=hg\).
Thus the original root is \(g=u/h\).
The sentence following the displayed construction on page 10 reverses this last operation in words.
If Proposition 2.5 supplies \(u=A/B\), multiplying \(B\) by \(h\) recovers \(g\) and gives the stated bound \(B_4(d,\ell)=(d+1)^\ell B_6(d^2,\ell)\), since \(h\) has at most \((d+1)^\ell\) terms.
This inspection accepts Proposition 2.5 at statement scope and checks the deduction of Theorem 2.2 from it on the stated nonzero domain.
The proof of Proposition 2.5 itself lies outside the inspection. [Proposition 2.5, p. 9](../../../literature/pdf/FMZ18.pdf#page=9) · [Deduction of Theorem 2.2, p. 10](../../../literature/pdf/FMZ18.pdf#page=10)
