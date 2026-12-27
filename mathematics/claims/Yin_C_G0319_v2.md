---
author: Yin
---

# Recovering an integral residue from the exterior of a block and the entropy of stationary corrections

A root on the unit circle lets us recover the residue of an unobserved block of integer forcing from the surrounding digits.
For a power of the polynomial we recover all the required derivatives at this one root.
This gives a lower bound for the entropy rate of a correction to independent digits when the corrected process has finite mutual information between its past and its future.

<a id="origin"></a>
## Question and origin

I proposed this obstruction as a strategy delegate for Sheng Yin on 27 December 2026 under the [individual Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract), its [active decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
I began this proof at 2026-12-27T05:33 UTC when the coordinating researcher asked for recovery by finite exterior observations.
The [obstruction for decaying real sequences](Yin_C_G0316_v1.md#statement) concerns a single forcing, and the [stationary lift obstruction for independent digits](Yin_C_G0319_v1.md#statement) uses the failure of tightness of rotated sums.
Here the correction can depend on all the digits and on additional randomness.
We compare conditional averages with and without the missing block and apply the [collision identity for the original polynomial](Yin_C_G0933_v148.md#averaging).

<a id="statement"></a>
## Recovery and the cost of a correction

Let \(P\in\mathbb Z[X]\) be monic and irreducible of degree \(d\), with \(|P(0)|=1\), a root \(b\) of modulus one and positive total logarithmic Mahler measure
\[
             \mu=m(P)=\sum_{P(\beta)=0}\log^+|\beta|.
\]
All logarithms are natural.
Write \(S\) for the forward shift on bilateral sequences, so \((Sy)_j=y_{j+1}\).
Fix an integer \(s\ge1\).
Here and below stationarity means invariance of all finite-dimensional distributions under common shifts of the indices.
Let \(Y\) be a stationary real process on \(\mathbb Z\) with \(\mathbb E|Y_0|<\infty\) such that
\[
                         U=P^s(S)Y
\]
is integer valued almost surely, where \(P^s(S)=(P(S))^s\).
For a nonempty finite integer interval \(J=[\ell,r]\) write \(J^c=\mathbb Z\setminus J\) and define
\[
 B_J(u)=\sum_{j=\ell}^r u_jX^{r-j},\qquad
 R_J(u)=[B_J(u)]\ \text{in }\mathbb Z[X]/(P^s)
\]
for integer sequences \(u\).

For a discrete variable \(D\) with probabilities \(p_x\) use Shannon entropy \(H(D)=-\sum_x p_x\log p_x\) in nats, with \(0\log0=0\).
For finite index sets \(F,G\) let \(I(U_F;U_G)=H(U_F)+H(U_G)-H(U_F,U_G)\).
For arbitrary index sets take the supremum over finite subsets of the two sets.
Put
\[
                K=I(U_{(-\infty,-1]};U_{[0,\infty)}).
\]
We allow \(K=\infty\).

**Recovery.**
For each fixed \(J\) there are functions of \(U_{[-m,m]\setminus J}\) that equal \(R_J(U)\) with probability tending to one as \(m\to\infty\).
In particular \(R_J(U)\) is measurable up to null sets with respect to the exterior digits and
\[
          \boxed{H(R_J(U))=I(R_J(U);U_{J^c})
            \le I(U_J;U_{J^c})\le 2K.}                         \tag{1}
\]
Here the information with a single discrete variable on one side uses the same supremum over finite observations on the other side.

**Corrections.**
Suppose now that \(Y,W,C\) are jointly stationary and
\[
                U=A(S)W+C,\qquad A\in\mathbb Z[X],\qquad P^s\nmid A,
                                                                    \tag{2}
\]
where the \(W_j\) are independent, each the difference of two independent Poisson variables of mean \(\mu/4\).
The process \(C\) is integer valued by (2).
For the [pressure of the original character](Yin_C_G0933_v136.md#statement) use the ascending coefficient columns \(v_j\) of \(X^j\bmod P\) and Haar probability on \(\mathbb T^d\), with \(\mathbb T=\mathbb R/\mathbb Z\).
Thus
\[
       Z_n(t)=\int_{\mathbb T^d}
           \exp\left(t\sum_{j=0}^{n-1}\cos(2\pi v_j^{\mathsf T}z)\right)\,dz,
       \qquad p_P(t)=\sup_{n\ge1}\frac{\log Z_n(t)}n\quad(t\ge0).
\]
For \(a=\deg A\), \(n\ge1\) and \(J=[-a,n-1]\) we have
\[
       \boxed{H(C_J)+2K\ \ge\ H(R_J(C))+H(R_J(U))
                      \ \ge\ n\mu-\log Z_n(\mu).}                    \tag{3}
\]
Consequently if \(K<\infty\), then
\[
     \boxed{h(C)=\lim_{N\to\infty}\frac{H(C_{[0,N-1]})}{N}
                      \ \ge\ \mu-p_P(\mu).}                         \tag{4}
\]
Along any such sequence with \(\mu\to0\) this gives \(h(C)\ge(1-o(1))\mu\).
No uniform bound on the coefficients of \(P,A\), the multiplicity \(s\), the first moment of \(Y_0\) or the finite value of \(K\) is required.

<a id="averages"></a>
## Comparing two finite observations

For \(0\le i\le s\) set
\[
     Q_i(X)=\frac{P(X)^s}{(X-b)^i},\qquad V_{i,j}=(Q_i(S)Y)_j.
\]
These are integrable complex variables since the \(Q_i\) are polynomials.
We have \(V_{0,j}=U_j\) and
\[
                     V_{i,j+1}-bV_{i,j}=V_{i-1,j}\qquad(1\le i\le s).
                                                                    \tag{5}
\]
For finite \(F\subset\mathbb Z\) let \(\Pi_F V\) be the mean of \(V\) on each event \(U_F=u\) of positive probability, with value zero on the remaining null set.
This uses only countably many events.
Averaging absolute values gives \(\|\Pi_F V\|_1\le\|V\|_1\).

For every \(\epsilon>0\) there is an integer \(q\ge0\) such that whenever \([j-q,j+q]\subseteq F\subseteq G\) for finite sets \(F,G\), we have
\[
         \|(\Pi_G-\Pi_F)V_{i,j}\|_1\le\epsilon
                            \qquad(0\le i\le s).                     \tag{6}
\]
Indeed, first take \(j=0\) and replace \(V_{i,0}\) by a bounded truncation \(T\) with \(\|V_{i,0}-T\|_1<\epsilon/4\).
The mean of \(\Pi_GT\) on every atom of \(U_F\) of positive probability is \(\Pi_F T\) there.
Expanding the square therefore gives
\[
       \|(\Pi_G-\Pi_F)T\|_2^2=\|\Pi_G T\|_2^2-\|\Pi_F T\|_2^2.
\]
The numbers \(\|\Pi_{[-q,q]}T\|_2^2\) increase to the supremum over all finite sets, since each such set lies in some interval and all these squared norms are bounded by \(\|T\|_2^2\).
Choose \(q\) so that the difference from the supremum is less than \(\epsilon^2/4\).
The \(L^1\) norm of the difference for \(T\) is then at most \(\epsilon/2\), and the two truncation errors contribute at most \(\epsilon/2\).
Joint stationarity of \(U\) and the \(V_i\) gives the same choice at every \(j\), and we take the largest radius for the finitely many \(i\).

<a id="ends"></a>
## Propagating the comparison to both ends

Fix \(J=[\ell,r]\) and take \(G_m=[-m,m]\) containing \(J\), \(F_m=G_m\setminus J\).
Write
\[
                D_{i,j}^{(m)}=(\Pi_{G_m}-\Pi_{F_m})V_{i,j}.
\]
The same linear operators at all indices preserve (5).
For \(j\in F_m\) we have \(D_{0,j}^{(m)}=0\), since both observations include \(U_j\).
For \(j\in J\) we have \(D_{0,j}^{(m)}=U_j-\Pi_{F_m}U_j\).

For every \(1\le i\le s\) and each fixed \(j\le\ell\) or \(j\ge r+1\) we claim
\[
                       \lim_{m\to\infty}\|D_{i,j}^{(m)}\|_1=0.       \tag{7}
\]
On the left choose a fixed \(k<j\) with \(k+q<\ell\), where \(q\) is from (6).
For all sufficiently large \(m\) we have \(\|D_{i,k}^{(m)}\|_1\le\epsilon\).
Iterating (5) and using \(|b|=1\) gives
\[
        \|D_{i,j}^{(m)}\|_1\le\epsilon+
                         \sum_{t=k}^{j-1}\|D_{i-1,t}^{(m)}\|_1.
\]
On the right choose \(k>j\) with \(k-q>r\) and iterate backwards to obtain the same bound with the sum from \(j\) to \(k-1\).
In either case all summation indices lie outside \(J\).
For \(i=1\) the terms vanish for large \(m\), and for \(i>1\) they tend to zero by induction.
The indices \(k,j\) stay fixed while \(m\to\infty\), so the upper limit is at most \(\epsilon\).
Letting \(\epsilon\) tend to zero proves (7) without accumulating errors over an interval growing with \(m\).

<a id="residue"></a>
## Recovering the residue with high probability

Put \(L=r-\ell+1\) and \(B_i^{(m)}=\sum_{j=\ell}^r D_{i,j}^{(m)}X^{r-j}\).
Summing (5) with these weights after taking the two averages gives
\[
           B_{i-1}^{(m)}=(X-b)B_i^{(m)}
                      +D_{i,r+1}^{(m)}-X^L D_{i,\ell}^{(m)}.
\]
Indeed the shifted sum includes the new last value with weight one and omits the first value with weight \(X^L\).
Substituting successively yields
\[
 B_0^{(m)}=(X-b)^s B_s^{(m)}
        +\sum_{i=1}^s (X-b)^{i-1}
                \big(D_{i,r+1}^{(m)}-X^L D_{i,\ell}^{(m)}\big).       \tag{8}
\]
For a complex polynomial \(B\) put \(T(B)=(B^{(k)}(b)/k!)_{0\le k<s}\).
The first term in (8) vanishes under \(T\) because it has a zero of order at least \(s\) at \(b\).
The remaining terms involve only fixed vectors times the endpoint errors from (7).
It follows that
\[
  \widehat T_m=T\left(\sum_{j=\ell}^r(\Pi_{F_m}U_j)X^{r-j}\right)
                \longrightarrow T(B_J(U))\quad\text{in }L^1,
                                                                    \tag{9}
\]
using the Euclidean norm on \(\mathbb C^s\).

On integer polynomials equality of the vectors \(T\) is equivalent to equality modulo \(P^s\).
In fact \(P\) is the minimal polynomial of \(b\) and has a simple zero there by irreducibility in characteristic zero.
Factoring the largest power of \(P\) from a nonzero integer difference leaves a polynomial nonzero at \(b\), since division by monic \(P\) preserves integer coefficients.
The order of vanishing at \(b\) is therefore exactly the exponent of \(P\) in the difference.
Thus each residue has a well-defined vector and distinct residues have distinct vectors.
We use this equivalence only for the true integer polynomials, since the conditional means in (9) may be nonintegral.

Let \(\mathcal D\) be a finite nonempty set of possible residues with probability at least \(1-\eta\), for \(0<\eta<1\).
Such sets exist because the quotient is countable.
Among their distinct vectors \(T\) choose a nearest one to \(\widehat T_m\), breaking ties in a fixed order.
If the true residue lies in \(\mathcal D\), an error requires a distance from the true vector of at least half the minimum pairwise separation in this finite set, with no error possible there for a singleton.
By (9) the upper limit of the error probability is at most \(\eta\).
Taking \(\eta=2^{-h}\) for positive integers \(h\) and switching to the corresponding rule at increasing thresholds \(m_h\) where its error stays below \(2^{1-h}\) proves recovery in probability.
Along \(m_h\) the sum of error probabilities is finite, so the union bound shows that the probability of any error among the indices \(m_t\) with \(t\ge h\) tends to zero as \(h\to\infty\).
The almost sure eventual value along that subsequence gives an exterior measurable version.

<a id="information"></a>
## Information at the two cuts

All entropies of finite digit blocks used here are finite.
Indeed \(U_0\) is integrable by the assumption on \(Y_0\), and in (2) both \(W_0\) and \(C_0\) are integrable since \(\mathbb E|W_0|\le\mu/2\) and \(A\) has finite support.
For an integrable integer variable with law \(p\), take \(q_k=e^{-|k|}/\sum_{j\in\mathbb Z}e^{-|j|}\).
On \(p_k>0\) the inequality \(p_k\log(q_k/p_k)\le q_k-p_k\) first bounds finite partial sums of the entropy by the finite cross entropy plus one.
Summing over the whole support then gives \(H(p)\le\sum_k p_k(-\log q_k)<\infty\).

We use the discrete chain rule, obtained by factoring joint probabilities into a marginal and conditional probabilities and summing their negative logarithms.
Concavity of \(-x\log x\) shows that mixing conditional laws increases entropy relative to their average entropy.
Thus conditioning reduces entropy on average, joint entropy is subadditive and a function of an observation cannot increase its information about another variable.
These statements apply to countable variables here by summing the nonnegative entropy terms.
In particular \(H(R_J(U))\le H(U_J)<\infty\).
No entropy of the real process \(Y\) is used.

For clarity, let \(R=R_J(U)\) and merge all but finitely many of its values into one symbol to get \(R'\) with at most \(M\) values.
Apply the same map to the estimator of \(R\) to estimate \(R'\) from \(U_{F_m}\), with error probability \(e_m\to0\).
This is a weak form of [Fano's inequality, Scarlett and Cevher, Theorem 1, (6)](../audits/literature/SC21/readme.md#finite), cited for attribution.
The estimate here uses the whole observation and counts every label on failure.
Recording the error indicator and then the value only on failure gives
\[
 H(R'\mid U_{F_m})\le -e_m\log e_m-(1-e_m)\log(1-e_m)+e_m\log M
                    \longrightarrow0
\]
as \(m\to\infty\).
Consequently \(I(R;U_{J^c})\ge H(R')\).
As the finite sets exhaust the support, the retained entropy terms increase to \(H(R)\) and the entropy term for the merged mass tends to zero.
The opposite bound follows from \(I(R;U_{F_m})\le H(R)\).
This proves the equality in (1), and the first inequality follows because \(R\) is a function of \(U_J\).

For finite sets \(F_-\subset(-\infty,\ell-1]\) and \(F_+\subset[r+1,\infty)\), the chain rule gives
\[
 \begin{aligned}
 I(U_J;U_{F_-},U_{F_+})
  &= I(U_J;U_{F_-})+ I(U_J;U_{F_+}\mid U_{F_-})\\
  &\le I(U_J;U_{F_-})+I(U_{J\cup F_-};U_{F_+})\le 2K.
 \end{aligned}
\]
The enlargement in the second term adds \(I(U_{F_-};U_{F_+})\ge0\).
Stationarity places the first cut just before \(\ell\) and the second just after \(r\).
Taking the supremum proves (1).

<a id="correction"></a>
## The original polynomial after filtering

Take \(I=[0,n-1]\), \(J=[-a,n-1]\) as in (3) and write \(W^I\) for the sequence equal to \(W\) on \(I\) and zero elsewhere.
For \(A=\sum_{k=0}^a A_kX^k\) each digit \(W_i\) with \(i\in I\) occurs with coefficient \(A_k\) at \(i-k\in J\).
Its weight there is \(X^{n-1-i+k}\), so
\[
 B_J(A(S)W)=A B_I(W)+B_J(A(S)(W-W^I)).                              \tag{10}
\]
The last summand depends only on finitely many digits outside \(I\) and is independent of \(W_I\).
Conditioning on it translates the first residue by a known amount.
It follows that
\[
  H(R_J(A(S)W))\ge H([A B_I(W)]\bmod P^s)
                   \ge H([B_I(W)]\bmod P).                          \tag{11}
\]
For the last inequality write \(A=P^t A_0\) with \(0\le t<s\) and \(P\nmid A_0\).
If \(P^s\mid A(B-B')\), irreducibility over \(\mathbb Q\) forces \(P^{s-t}\mid B-B'\), with integral quotient for integral inputs by monicity.
Thus the residue on the right of (11) is a function of the preceding one.

Let \(p_z\) be the probabilities of \([B_I(W)]\bmod P\).
Reversing the \(n\) independent identically distributed digits leaves their law unchanged.
The [Poisson collision calculation in C933 v148, (9)](Yin_C_G0933_v148.md#averaging) therefore gives
\[
                  \sum_z p_z^2=e^{-n\mu} Z_n(\mu).
\]
Indeed the Poisson series gives \(\mathbb E e^{2\pi\mathrm i u W_0}=\exp((\mu/2)(\cos(2\pi u)-1))\).
For two independent copies, integrating the character of their difference of remainder columns over \(\mathbb T^d\) picks out equality of the columns.
Independence gives the product of the squared characteristic function moduli at \(u=v_j^{\mathsf T}z\), with the displayed integral as its average.
Convexity of \(-\log\) now gives
\[
              H([B_I(W)]\bmod P)\ge-\log\sum_z p_z^2
                                    =n\mu-\log Z_n(\mu).
\]
By (2) the residue on the left of (11) is \(R_J(U)-R_J(C)\), whose entropy is at most \(H(R_J(U))+H(R_J(C))\) without any independence of the correction.
Combining these inequalities with (1) proves (3).

<a id="limits"></a>
## Order of the limits and scope

By stationarity and subadditivity the sequence \(H_N=H(C_{[0,N-1]})\) satisfies \(H_{M+N}\le H_M+H_N\).
For a fixed \(k\) partitioning a long block into blocks of length \(k\) and fewer than \(k\) remaining digits gives \(\limsup_N H_N/N\le H_k/k\).
Taking the infimum over \(k\) proves existence of the limit in (4).
Since \(J\) in (3) has \(n+a\) positions, for finite \(K\) we obtain
\[
             \frac{H_{n+a}}{n+a}\ge
                    \frac{n(\mu-p_P(\mu))-2K}{n+a}.
\]
First let \(n\to\infty\) at each fixed polynomial, filter, multiplicity and law.
This proves (4).
Only then vary the inputs and apply [C933 v136, (1)](Yin_C_G0933_v136.md#statement), which gives \(p_P(\mu)=o(\mu)\) for all shrinking monic inputs.

The recovery argument uses a root of modulus one and gives no uniform rate in the exterior length.
If \(K\) is infinite, (1) still identifies the information needed to recover the residue, but the bound by \(2K\) supplies no restriction on the correction rate.
The result gives no construction of a stationary law or of a small integral impulse and leaves the unrestricted Lehmer problem open.

## Assessment history

### Decision exterior-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:50 |
| status | proved |
| reason | I accept the proof after R2265. Finite observations recover each derivative by successive passage from an exterior index that is fixed during the inner limit. The entropy estimate uses only discrete observations and requires finite mutual information across a cut for the rate conclusion. I added a verified attribution for the finite-alphabet error bound after review without changing the estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C319 v2](#statement) | Exterior determination of the forcing residue and the correction-rate bound for finite information across the cut. |
| argument | [Finite observations](#averages) | Comparison of conditional averages in first mean. |
| argument | [Two ends](#ends) | Propagation of each order across fixed distances. |
| argument | [Recovery](#residue) | The derivative conditions at a simple neutral root and the full residue. |
| argument | [Entropy](#information) | Finite label estimates and the information at two cuts. |
| argument | [Independent input](#correction) | Injectivity on the required residue and the collision estimate. |
| argument | [Limits](#limits) | The scope of the correction bound. |
| dependency | [C933 v148](Yin_C_G0933_v148.md#averaging) | Collision probability of the independent word. |
| dependency | [C933 v136](Yin_C_G0933_v136.md#statement) | Uniform estimate for the pressure as the measure tends to zero. |
| support | [C316 v1](Yin_C_G0316_v1.md#statement) | Comparison for decaying sequences. |
| support | [C319 v1](Yin_C_G0319_v1.md#statement) | Comparison for independent impulses. |
| support | [SC21](../audits/literature/SC21/readme.md#finite) | Attribution of the error-indicator bound. |
| review | [R2265](../audits/reviews/Yin_R_G2265_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-exterior-recovery)
