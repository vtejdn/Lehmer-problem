---
author: Yin
---

# Three relaxations of the requirement of one integral polynomial

<a id="question"></a>
## Which cost survives?

For [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) on 2026-12-26 UTC, research delegates for Sheng Yin proposed the rational projection, continuous representative and full-field residue tests below.
I checked the estimates and compared their order of choices as coordinating researcher.
This is a record of exploration without independent review of the synthesis.
We use total logarithmic Mahler measure \(m\), natural logarithms and Haar probability \(\omega\) on the circle.

Let \(P\) be a [strict record](../claims/Yin_C_G0933_v35.md#records) below the reciprocal threshold there, with \(\mu=m(P)>0\), degree \(d\) and root \(\alpha\).
Thus \(P\) is monic irreducible reciprocal with constant one, and distinct conjugates have nontorsion quotient.
There are two different targets.

* For [S22](../strategies/Yin_S_G0022.md#next-step), use the first \(j\) with \(1\le 2^j\mu<2\), and let \(F\) be the minimal polynomial of \(\alpha^{2^j}\).
  A nonzero integer multiple \(G\) of \(F^k\) must pay
  \[
               (\deg G)\log\|G\|_1\ge k^2 d c_j,
               \qquad c_j=(j+1)\log 2/3 ,
  \]
  by [C147 v252](../claims/Yin_C_G0147_v252.md#statement), where \(\|\cdot\|_1\) is coefficient one-norm.
  The proposed upper construction needs an asymptotically smaller product on a subsequence of every shrinking sequence.
* For the original polynomial it would suffice to find \(A\in\mathbb Z[z]\), \(P\nmid A\), with
  \[
       h(P,A)=\int\log\max(|P|,|A|)\,d\omega
             =\mu+\int\log^+|A/P|\,d\omega
  \]
  bounded on such a subsequence.
  Indeed divide \(P,A\) by the [analytic denominator](../claims/Yin_C_G0147_v199.md#separation) with boundary modulus \(\max(|P|,|A|)\).
  Each quotient is bounded by one on the disk.
  The quotient with numerator \(P\) has value \(e^{-h(P,A)}\) at zero.
  Normalize it to one there and truncate its coefficients through each order \(N\).
  Multiplication by \(A/P\) through the same order gives the second quotient with the same scaling.
  Parseval gives \(H_N(A/P)\le h(P,A)+\tfrac12\log 2\) in [C934 v12](../claims/Yin_C_G0934_v12.md#statement).
  Its gap (3) on the reduced denominator with the identity substitution contradicts \(\mu\to0\).

<a id="projection"></a>
## Short projected columns and matching the two components

For fixed \(P\) and fixed \(x>1\), let \(k\to\infty\), \(N=\lceil kdx\rceil\).
In \(\mathbb R^N\) let
\[
  \Lambda=F^k\mathbb Z[z]_{<N-kd},\qquad V=\mathbb R\Lambda .
\]
Choose any rational subspace of \(V\), even depending on \(k\).
Let \(T_1,T_2\) be the two complementary orthogonal projections within \(V\).
One might apply [finite column signing](../audits/literature/GFL26/Yin_U001.md#signing) after projecting to small columns.
We tested a counting argument even granting every short projected vector in each component.

For \(H=e^{kh}\) put
\[
 C=\{u+v:u\in T_1\Lambda,\ v\in T_2\Lambda,\
                  \|u\|_2,\|v\|_2\le H\},\quad
 D=\mathbb Z C,\quad L=D\cap\Lambda,\quad M=[D:L].
\]
The projections are rational, so their images here are discrete with a common bounded denominator for each fixed input.
The lattice \(\Lambda\) spans \(V\) over the reals and is full in its rational span.
Hence \(C\) is finite and \(M\) is finite.
For \(r=\operatorname{rank} D>0\),
\[
 \log(|C|/M)=r\log H-\log\operatorname{covol}L+O(r\log(2r))
\]
in their common span.
Indeed \(D\cap B(H)\subseteq C\subseteq D\cap B(\sqrt2 H)\) for centered Euclidean balls.
A translate of \(B(H/2)\) contains at least its volume divided by the covolume of \(D\) many lattice points, by averaging over a cell.
Subtract one of these points for the lower bound.
For the upper bound select \(r\) independent members of \(C\), tile separately in each coset of the sublattice they generate and enclose the corresponding cells in \(B((r+1)\sqrt2 H)\).
This gives \(|C|\le\operatorname{vol}B((r+1)\sqrt2 H)/\operatorname{covol}D\).
Use \(M=\operatorname{covol}L/\operatorname{covol}D\) and bound the unit ball between cubes of side \(2/\sqrt r\) and \(2\).

More directly every nonzero vector in \(L\) has norm at least \(e^{kc_j/x}/\sqrt N\) by the product cost, since \(N-1<kdx\).
Disjoint half-radius balls give the corresponding lower bound on \(\operatorname{covol}L\).
Consequently
\[
 (|C|/M)^{1/r}\le 2\sqrt{2N}(r+1)e^{k(h-c_j/x)} .
\]
Thus \(|C|>M\) cannot certify a difference lying in \(\Lambda\) at \(xh<c_j\) for large \(k\), even in deficient rank.
Rank zero gives only zero.
Concentration in a special residue class requires information beyond that count.

As a check, let \(T_2\) project onto the subspace in \(V\) of multiples of \(P_{j-1}\), the preceding minimal polynomial, for \(j\ge1\).
Every nonzero \(g=T_1(F^k H_0)\), \(H_0\) integral of the allowed degree, has the original evaluations at the roots of \(P_{j-1}\).
The values cannot vanish since that would imply divisibility of \(F^k H_0\) by \(P_{j-1}\).
Thus [C147 v252, (7)](../claims/Yin_C_G0147_v252.md#proof) and the nonzero integer resultant with \(H_0\) give
\[
 2^{kjd}\le\prod_{P_{j-1}(\beta)=0}|g(\beta)|
            \le(\sqrt N\|g\|_2)^d e^{kdxm(P_{j-1})}.
\]
This particular projection already retains the preceding level charge before matching.

<a id="real"></a>
## A continuous representative with an integral residue

Fix \(P\) before \(k\to\infty\).
Allow real coefficient corrections in the second target, retaining the nonzero integral residue \(z^k\bmod P\).
Then
\[
            \inf_{\substack{B\in\mathbb R[z]\\\deg B<2k}}
                      h(P,z^k-PB)\longrightarrow\mu .
\]
In the simple fractions of \(1/P\), approximate each \(1/(z-\beta)\) on the circle by a Laurent polynomial supported in \([-k,k-1]\).
For \(|\beta|<1\) truncate the negative powers with remainder \((\beta/z)^k/(z-\beta)\).
For \(|\beta|>1\) truncate the nonnegative powers with remainder \((z/\beta)^k/(z-\beta)\).
On the boundary average the negative-power truncations of lengths \(1,\ldots,k\), with remainder
\[
                    \frac1{z-\beta}\frac1k\sum_{j=1}^k(\beta/z)^j .
\]
All remainders tend to zero almost everywhere and their absolute values are bounded by \(1/|z-\beta|\).
Conjugate pairing and multiplication by \(z^k\) give real \(B\) of the stated degree.
The positive logarithm of the error is bounded by an integrable function since there are finitely many simple fractions with fixed coefficients and logarithmic singularities are integrable.
Dominated convergence gives the assertion.

Omitting exceptional sample points without charging them would be unsafe even for exact integral representatives.
For \(D_r=1+\cdots+z^{r-1}\), \(A_M=D_r(1+MP)\) with \(M\ge1\) integral has nonzero residue \(D_r\bmod P\) and vanishes at all but one of the \(r\)-th roots of unity.
Yet \(h(P,A_M)\ge m(A_M)\ge\log M\) by the leading coefficient.

<a id="residue"></a>
## Integral residues at every pole

The [bounded-degree residue comparison](../claims/Yin_C_G0147_v217.md#statement) suggests testing integrality without any degree restriction.
For \(A\in\mathbb Z[z]\), \(P\nmid A\), choose \(M\ge1\) with \(\alpha^M=1\bmod P'(\alpha)\mathbb Z[\alpha]\).
This is possible since multiplication by \(P'(\alpha)\) has nonzero determinant on the order and \(\alpha\) is a unit.
For \(k\ge1\) set
\[
     Q_k=z^k(1-z^M)A,\qquad
     w_\beta=Q_k(\beta)/(\beta P'(\beta))\quad(P(\beta)=0).
\]
Every \(w_\beta\) is nonzero and belongs to \(\mathbb Z[\beta]\), and the list is Galois equivariant.
In fact \(w_\beta=\beta^k c_\beta\) with \(c_\beta\ne0\) fixed.
Equality of two distinct labels would prescribe \((\beta/\gamma)^k=c_\gamma/c_\beta\), excluding at most one \(k\) per pair by the degree hypothesis.
Thus outside finitely many \(k\) the weights themselves generate the respective root fields.

On the circle \(|1-z^M|\le2\) and \(m(1-z^M)=0\).
The first fact gives \(h(P,Q_k)\le h(P,A)+\log2\).
Multiplying the first entry \(P\) as well by \(1-z^M\) gives \(h(P,A)\le h(P,Q_k)+\log2\).
Full-degree integral weights can therefore be imposed at bounded additional cost without yielding a new upper bound.

If \(R_k\) is the remainder of \(Q_k\bmod P\), then
\[
          \frac{R_k(z)}{P(z)}=\sum_{P(\beta)=0}\frac{\beta w_\beta}{z-\beta}.
\]
Even at fixed \(P\) with \(A=1\), this proper part need not have bounded pair height.
At an exterior root \(\beta\),
\[
  |\beta|^k|1-\beta^M|=|R_k(\beta)|
                 \le(1+|\beta|)^{d-1}e^{m(R_k)}
\]
by factoring \(R_k\).
Thus \(m(R_k)\to\infty\) although \(h(P,Q_k)\) is bounded in \(k\).
This also holds with the finitely many exceptional exponents excluded.

The first test requires more than the index of the group of possible residues.
The second and third leave the same selection question.
The polynomial part that makes the circle logarithm small must be controlled simultaneously with its integer coefficients.
