---
author: Yin
---

# Depth of a cycle of power maps at one unramified prime

<a id="statement"></a>
## Local depth and path congruences

Let \(P\in\mathbb Z[X]\) be the monic minimal polynomial of an algebraic unit of infinite multiplicative order, and let \(\ell\) be an odd prime with \(\ell\nmid\operatorname{disc}P\).
Work in the integer ring \(\mathcal O\) of a finite unramified splitting extension of \(\mathbb Q_\ell\), with valuation \(v(\ell)=1\).
For any prime \(q\), define the integral polynomial
\[
 \delta_q P(X)=\frac{P(X^q)-P(X)^q}{q}.
\]
At a root \(\alpha\) this has value \(P(\alpha^q)/q\).

Choose \(r\geq1\) roots \(\alpha_0,\ldots,\alpha_{r-1}\) of \(P\) in \(\mathcal O\) and primes \(q_0,\ldots,q_{r-1}\) different from \(\ell\), with \(\bar\alpha_i^{\,q_i}=\bar\alpha_{i+1}\) at every index, read modulo \(r\).
The primes may differ along the cycle.
Put
\[
 m_0=1,\qquad m_j=\prod_{0\leq i<j}q_i,\qquad Q=m_r,\qquad
 t_i=1+v(\delta_\ell P(\alpha_i)),\qquad
 t=\min_i t_i,\qquad h=\min_i v(\delta_{q_i}P(\alpha_i)).
\]
Then
\[
 h=\min\!\left(v(\alpha_0^{\,Q-1}-1),
                \min_{1\leq j<r}v(\alpha_0^{\,m_j}-\alpha_j)\right),
 \qquad t\leq h\leq t+v_\ell(Q-1).
 \tag{1}
\]
The minimum over an empty index set is \(+\infty\).
In particular \(h=t\) whenever \(\ell\nmid Q-1\).
Writing \(\omega_i\) for the Teichmüller lift of \(\bar\alpha_i\), the linear map on \(\mathcal O^r\) which compares the logarithms of \(\alpha_i/\omega_i\) along the edges has Smith normal form \(\operatorname{diag}(1,\ldots,1,Q-1)\), up to multiplication of its entries by units.
Both bounds in (1) can be attained on the same reciprocal quadratic polynomial, with the same positive value of \(v_\ell(Q-1)\) and two distinct prime labels on each cycle.

## Inputs

- [The full mixed-power resultant](Yin_C_G0231_v1.md#mixed-power-resultant-identities) gives noncoincidence of different positive powers among the conjugates of a nontorsion algebraic unit.
- [Unramified Frobenius quotients](Yin_C_G0241_v1.md#frobenius-repetition-hypotheses) describe \(P(\alpha^{\ell^a})/\ell\) on each residue component.
- [Simple-root depth and the Teichmüller lift](Yin_C_G0904_v244.md#local) identify the distance to the Teichmüller point at a good prime from the powered-root polynomial.
  Below the same depth is computed directly for \(\delta_\ell P(\alpha)\), and the other primes act at this single place.

<a id="argument"></a>
## Proof

The congruence \(P(X^q)\equiv P(X)^q\bmod q\) gives integrality.
The roots of \(P\) are units and have distinct residues in \(\mathcal O\).
If the \(b\)-th power of one of its roots were a conjugate of itself for \(b>1\), iteration of a Galois automorphism taking the root to that power would make the root a root of unity.
In particular all edge values and the local Frobenius quotients in (1) are nonzero.

Write \(\alpha_i=\omega_i(1+z_i)\), so \(s_i=v(z_i)\geq1\).
Each \(s_i\) is finite since \(\omega_i\) is a root of unity.
Let \(\sigma\) be arithmetic Frobenius of the unramified splitting field, inducing the \(\ell\)-th power map on its residue field.
The root \(\sigma\alpha_i\) is the unique root of \(P\) with residue \(\bar\alpha_i^\ell\).
Consequently \(v(P(\alpha_i^\ell))=v(\alpha_i^\ell-\sigma\alpha_i)\).
After division by \(\omega_i^\ell=\sigma\omega_i\), this difference is \((1+z_i)^\ell-1-\sigma z_i\).
The binomial expansion puts \((1+z_i)^\ell-1\) in \(\ell^{s_i+1}\mathcal O\), whereas \(v(\sigma z_i)=s_i\).
This proves \(t_i=v(P(\alpha_i^\ell))=s_i\).

Likewise \(\alpha_{i+1}\) is the unique root congruent to \(\alpha_i^{q_i}\) modulo \(\ell\).
Since \(q_i\) is a unit in \(\mathcal O\),
\[
 v(\delta_{q_i}P(\alpha_i))=v(\alpha_i^{q_i}-\alpha_{i+1}).
 \tag{2}
\]
Fix an integer \(k\geq1\).
The \(r\) edge congruences \(\alpha_i^{q_i}\equiv\alpha_{i+1}\bmod\ell^k\) imply \(\alpha_0^{m_j}\equiv\alpha_j\bmod\ell^k\) for \(1\leq j<r\), and \(\alpha_0^{Q}\equiv\alpha_0\bmod\ell^k\).
Conversely these path congruences and the last congruence imply every edge congruence by raising each preceding congruence to \(q_i\).
Because \(\alpha_0\) is a unit, the last congruence is equivalent to \(\alpha_0^{Q-1}\equiv1\bmod\ell^k\).
Taking the largest such \(k\) proves the equality in (1).

The Teichmüller lifts satisfy \(\omega_i^{q_i}=\omega_{i+1}\) exactly.
Since all \(1+z_i\) are \(1\bmod\ell^t\), (2) gives \(h\geq t\).
For odd \(\ell\), the convergent logarithm on \(1+\ell\mathcal O\) is additive on products and satisfies \(v(\log(1+z))=v(z)\) for \(0\neq z\in\ell\mathcal O\).
Indeed every term \(z^n/n\) with \(n\geq2\) has valuation \(nv(z)-v_\ell(n)>v(z)\), and the formal logarithm identity holds on this domain of convergence.
As \(\omega_i^{Q-1}=1\), this gives \(v(\alpha_i^{Q-1}-1)=t_i+v_\ell(Q-1)\).
Start the path computation at a vertex with \(t_i=t\) to obtain the upper bound in (1).
The valuation estimate for the logarithm applies at \(\ell=3\) as well.

For \(\xi_i=\log(\alpha_i/\omega_i)\), (2) and the logarithm identity give \(v(\delta_{q_i}P(\alpha_i))=v(q_i\xi_i-\xi_{i+1})\).
The determinant of \(x\mapsto(q_i x_i-x_{i+1})_i\) is \(Q-1\).
When \(r>1\), its minor on rows \(0,\ldots,r-2\) and columns \(1,\ldots,r-1\) is triangular with diagonal \(-1\).
Its determinant is a unit, proving the stated Smith normal form over the discrete valuation ring \(\mathcal O\).
For \(r=1\) the matrix is \((q_0-1)\).
This Smith form concerns the map on one variable per vertex occurrence.
Formula (2) specifies which values of that map the actual conjugates supply.

<a id="sharp"></a>
## Sharp examples

Take \(P(X)=X^2-5X+1\) and \(\ell=5\).
Its discriminant is \(21\), so \(P\) is irreducible over \(\mathbb Q\), and its real root \((5+\sqrt{21})/2>1\) is a nontorsion unit.
The reductions of its two reciprocal roots at \(5\) are \(2,3\), both of order four.
For either root \(\alpha\), the equality \(\alpha^2+1=5\alpha\) and the fact that \(\alpha^2-1\) is a \(5\)-adic unit give \(v(\alpha^4-1)=1\).
By the logarithm identity with exponent four, each \(t_i=1\).
Every prime \(q\equiv-1\bmod4\) with \(q\neq5\) interchanges the residual roots, so
\[
 v(\delta_qP(\alpha))=v(\alpha^q-\alpha^{-1})
       =v(\alpha^{q+1}-1)=1+v_5((q+1)/4).
\]
The two-edge cycle labeled \(3,7\) has \(h=1\) and \(v_5(3\cdot7-1)=1\).
Labeling the same two edges \(19,59\) instead gives \(h=2\) and \(v_5(19\cdot59-1)=v_5(1120)=1\).
Thus a closed residual cycle can attain either endpoint even when the upper and lower bounds differ.
These fixed-polynomial examples determine local depths and give no estimate for the frequency of cycles or their Archimedean cost along a sequence of small Mahler measure.

## Assessment history

### Decision power-cycle

| Field | Value |
| --- | --- |
| date | 2026-12-10T07:35 |
| status | proved |
| reason | The independent review verified the exact aligned path depth, both bounds, and both sharp cases at the same good prime. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Local cycle](#statement) | Exact path minimum and depth interval at an odd unramified prime. |
| argument | [Power congruences](#argument) | Teichmüller coordinates, local logarithms and Smith form. |
| argument | [Sharp endpoints](#sharp) | Two pairs of labels on the same quadratic unit. |
| review | [Independent examination](../audits/reviews/Yin_R_G1120_v1.md#finding) | Statements and arguments at the linked scopes. |

## Current assessment

[Selected decision](#decision-power-cycle)
