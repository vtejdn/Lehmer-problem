---
author: Yin
---

# Coefficient bounds at rational places for ordinary algebraic power series

<a id="conventions"></a>
## Definitions and conventions

I inspected the [journal edition](readme.md#edition) on 28 December 2026 UTC for Sheng Yin.
Use the absolute values on \(\mathbb Q\) with \(|p|_p=p^{-1}\) and the ordinary modulus at infinity, extended to the algebraic closure and then the completion.
For \(P(z,w)\) write \(|P|_v\) for the largest coefficient modulus at \(v\).
The paper calls \(P\) \(w\)-separable when no square of a polynomial of positive \(w\)-degree divides \(P\).
The normalization here requires \(P(0,w)\) to be monic and nonzero.
Write \(R=\operatorname{Res}_w(P,P_w)\ne0\), and \(\gamma\) for the coefficient of its lowest nonzero power of \(z\).
These conventions occur in [§2, p. 161](../../../literature/pdf/BB13.pdf#page=4) and [§4, p. 167, (4.5)–(4.7)](../../../literature/pdf/BB13.pdf#page=10).

For a number field \(K\), an effective \(M_K\)-divisor is a family of positive reals \(A_v\ge1\), one for each place, equal to one except at finitely many places.
With absolute local degrees \(d_v\) and \(d=[K:\mathbb Q]\), its height is \(d^{-1}\sum_v d_v\log A_v\).
These are the conventions of [p. 159](../../../literature/pdf/BB13.pdf#page=2) and [§6, p. 170](../../../literature/pdf/BB13.pdf#page=13).
For the application over \(\mathbb Q\) all these weights are one.

<a id="regular"></a>
## Regular series at a single place

I accept the following established external input at statement scope from [Corollary 4.6, p. 168](../../../literature/pdf/BB13.pdf#page=11).
At any of the indicated places let \(f(z)=\sum_{k\ge0}a_k z^k\) be a formal power series over the completed algebraic closure with \(P(z,f(z))=0\).
Assume \(P\) is \(w\)-separable of positive \(w\)-degree \(n\), is not divisible by \(z\) and has the normalization above.
Then
\[
  |a_k|_v\le
  \begin{cases}
     3|P|_v\max(2|R/\gamma|_v,(6|P|_v)^n)^k & v=\infty,\\
     |P|_v\max(c(p,n)|R/\gamma|_v,|P|_v^n)^k & v=p,
  \end{cases}
\]
where \(c(p,n)=1\) for \(p>n\) and \(c(p,n)=np\) for \(p\le n\).
The latter is the convenient enlargement in (4.5), not the radius constant before enlargement.

I checked the normalization, small prime convention and the passage from the minimum nonzero root modulus to \(R/\gamma\) on rendered pp. 167–168.
I also inspected rendered pp. 169–171 for the distinction between ordinary and ramified series, the height factors in Theorem 6.1 and the normalization in Theorem 6.3.
This is not a review of the original proof of the local convergence theorem or its references.
The regular assertion suffices after a substitution \(z=u^e\) whenever the series in \(u\) has no pole.
For a rational polynomial separable over \(\mathbb Q(z)\), the nonzero resultant stays nonzero under this substitution.
The coefficient norms of the equation and the normalized resultant are unchanged, since the nonzero coefficients have merely been reindexed.
Consequently the displayed local estimate applies with the same constants for each positive \(e\) and every extension of the rational place.
The application must still supply the nonzero specialization and control the actual ramification indices.
