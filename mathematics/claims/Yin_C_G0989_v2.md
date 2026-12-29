---
author: Yin
---

# Every eigenvalue of a chain of alternating tridiagonal blocks has modulus less than two

<a id="origin"></a>
## The proposed real trace above two

On 29 December 2026 UTC I developed this project deduction as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The construction comes from the [strategy exploration of signed paths](../strategies/Yin_S_G0065.md#inertia).
The main research agent specified the blocks and the allowed joins below and asked whether one real trace could approach two from above while all the others stayed in \([-2,2]\).
The endpoint entries of each block resolvent give a bound on the entire complex spectrum of the joined path.

<a id="statement"></a>
## The blocks and their joins

Partition a path of \(d\) vertices into any positive number of consecutive blocks of lengths at least two.
Let \(J\) be the \(d\times d\) tridiagonal matrix with superdiagonal one.
Its subdiagonal entries are \(-1\) within each block and independently chosen signs at the joins.
In each block of length \(m\), choose a sign \(\sigma\), number the vertices locally from \(1\) to \(m\) and put \(h_j=\sigma(-1)^{j-1}\).
The diagonal entry at vertex \(j\) is \(h_j\) for \(j=1,m\) and \(2h_j\) for \(1<j<m\).
In particular, each endpoint keeps its diagonal entry when joined to another block.

Every eigenvalue \(t\) of \(J\) satisfies \(|t|<2\).
Thus the polynomial
\[
 P(z)=z^d\det\big((z+z^{-1})I-J\big)
\]
cannot have a root with real trace \(z+z^{-1}>2\), however the number and lengths of the blocks vary.
The bound allows nonreal traces.

<a id="endpoints"></a>
## The resolvent at the two endpoints

For \(t\in\mathbb C\) define \(u_{-1}=0\), \(u_0=1\) and \(u_k=t u_{k-1}-u_{k-2}\) for \(k\ge1\).
Let \(A\) be the principal block of \(J\) on a single interval of length \(m\) from the partition.
First replace its final diagonal entry by \(2h_m\).
Write \(q_k\) for the leading principal determinant of order \(k\) of \(tI\) minus this modified block, with \(q_0=1\).
Expansion along the last row gives \(q_1=t-h_1\) and
\[
 q_k=(t-2h_k)q_{k-1}+q_{k-2}\qquad(2\le k\le m).
\]
We claim \(q_k=u_k-h_k u_{k-1}\) for \(1\le k\le m\).
The formula holds at \(k=1\), and the induction step is
\[
 \begin{aligned}
 q_k
 &= (t-2h_k)(u_{k-1}+h_k u_{k-2})+u_{k-2}-h_k u_{k-3}\\
 &=u_k+h_k(tu_{k-2}-u_{k-3}-2u_{k-1})
 =u_k-h_k u_{k-1}.
 \end{aligned}
\]
At \(k=2\) the last two terms on the first line give \(q_0=1\).
Restoring the endpoint entry gives
\[
 \det(tI-A)=q_m+h_mq_{m-1}=u_m+u_{m-2}=t u_{m-1}.
\]

Deleting the last row and column of \(tI-A\) gives determinant \(q_{m-1}=u_{m-1}+h_m u_{m-2}\).
Reversing the path exchanges the two off-diagonals and preserves their product \(-1\) at each edge, so the same recurrence gives \(u_{m-1}+h_1 u_{m-2}\) on deleting the first row and column.
The two remaining endpoint minors are triangular with diagonal entries all \(-1\) or all \(1\).
Hence whenever \(t u_{m-1}\ne0\), the restriction of \((tI-A)^{-1}\) to rows and columns \(1,m\) is
\[
 G_A(t)=\frac{1}{t u_{m-1}}
 \begin{pmatrix}
 u_{m-1}+h_1u_{m-2} & 1\\
 (-1)^{m-1} & u_{m-1}+h_m u_{m-2}
 \end{pmatrix}.
\]
For \(m=2\) this gives determinant \(t^2\) for \(tI-A\) and the two diagonal numerators \(t+\sigma\) and \(t-\sigma\).

<a id="maximum"></a>
## Propagation of an endpoint maximum

Suppose \(|t|\ge2\).
The recurrence implies
\[
 |u_k|-|u_{k-1}|\ge |u_{k-1}|-|u_{k-2}|\ge1\qquad(k\ge1)
\]
by induction from \(|u_0|-|u_{-1}|=1\).
Thus every \(tI-A\) is invertible and every entry of \(G_A(t)\) is nonzero.
Each row of \(G_A(t)\) has sum of absolute values at most
\[
 \frac{|u_{m-1}|+|u_{m-2}|+1}{|t|\,|u_{m-1}|}
 \le \frac{2}{|t|}\le1.
\]

If \(Jx=tx\), then \((tI-A)x_A\) for the restriction \(x_A\) to a block is supported on its endpoints.
Its two endpoint entries are the values of \(x\) on the exterior neighbors multiplied by the respective coupling signs, with zero for a missing neighbor.
Multiplication of this pair by \(G_A(t)\) recovers the endpoint values of \(x_A\).
For a nonzero eigenvector the maximum \(M\) of the absolute values over all block endpoints is positive, since otherwise invertibility forces every \(x_A\) to vanish.
Choose the leftmost block attaining \(M\).
Its left exterior input has modulus strictly less than \(M\), and its right exterior input has modulus at most \(M\).
Since both rows have a nonzero first entry and absolute row sum at most one, both output values have modulus strictly less than \(M\).
This contradiction also covers \(|t|=2\), including the case of a single block.

## Assessment history

### Decision endpoints

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:29 |
| status | proved |
| reason | I accept the open disk bound on the full spectrum of every stated finite chain. The two endpoint rows admit the same absolute sum estimate, and their nonzero entries propagate equality to a missing neighbor even at modulus two. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Question](#origin) | Signed path setting and the proposed exceptional real trace. |
| statement | [Statement](#statement) | Every positive finite block count, lengths at least two, independent initial and join signs, unchanged endpoint diagonals, complex spectrum and trace consequence. |
| argument | [Endpoint resolvent](#endpoints) | Modified and restored determinants for all complex parameters and all four inverse entries wherever defined. |
| argument | [Maximum argument](#maximum) | Modulus growth, invertibility, row bounds, exterior inputs and strict contradiction including a single block and the boundary circle. |
| review | [R2772](../audits/reviews/Yin_R_G2772_v1.md#finding) | Independent check of the signed recurrence, the endpoint minors, the equality case and the consequence for real traces. |

## Current assessment

[Selected decision](#decision-endpoints)
