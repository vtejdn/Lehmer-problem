---
author: Yin
---

# Volume at the first nonzero restriction to powers of conjugates

A prime average gives a lower bound for the coefficient length of an integral polynomial that first becomes nonzero after changing a prescribed number of coordinates.
Can a large space of such polynomials give a competing upper bound by volume?
We bound the maximum geometric mean of the coefficient lengths on a symmetric convex body of sufficient volume.
At the scale of the prime average, the lower bound gains the fourth root of the dimension over the coefficient field, with absolute constants per changed coordinate.
The body may couple the different embeddings.
We also give a sufficient condition for an individual short multiple in terms of consecutive values of a recurrence with biased initial data.

<a id="origin"></a>
## The search for an upper bound

On 31 December 2026 UTC I proposed and developed this argument as a delegate for Sheng Yin in [the investigation of independent power substitutions](../strategies/Yin_S_G0078.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [the common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The input for that investigation is a hypothetical sequence of [strict records as in C933 v35, (9)](Yin_C_G0933_v35.md#records) with positive total logarithmic Mahler measures tending to zero.
The [integral splitting in C1014 v1](Yin_C_G1014_v1.md#division) identifies the first restrictions that can detect a given polynomial.
The [common prime average in C1014 v2, (1) and (2)](Yin_C_G1014_v2.md#statement) bounds the cost of each such polynomial.
Here we apply the underlying estimates to a determinant in which the rows can detect different restrictions.
The [integral for a sum of absolute linear forms in C933 v203, (3)](Yin_C_G0933_v203.md#determinants) then converts a bound for coefficient minors into a volume obstruction.

<a id="statement"></a>
## A lower bound for the maximum on a convex body

Let \(P\in\mathbb Z[X]\) be the monic minimal polynomial of a nontorsion algebraic unit \(\alpha\) of degree \(d\ge2\).
Suppose \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for every positive integer \(n\).
Write \(\Omega\) for its roots and \(Z_n=\{\beta^n:\beta\in\Omega\}\).
Use natural logarithms and put
\[
 \mu=m(P)=\sum_{\beta\in\Omega}\log^+|\beta|,\qquad
 \log^+ x=\log\max(1,x)\quad(x\ge0).
\]
The integral uses [Haar probability measure as in Den09 v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) follows from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
The term for the leading coefficient vanishes by monicity.

Fix \(1\le t\le k\) and integers \(L_i\ge d\) for \(i\in[k]=\{1,\ldots,k\}\).
Put
\[
 w_i=L_i-d,\qquad u_i=L_i\mu/d,\qquad N_i=\lfloor1/u_i\rfloor,\qquad
 \mathcal P_i=\{p\text{ prime}:N_i\le p\le2N_i\},\qquad q_i=|\mathcal P_i|.
\]
Assume the size conditions of [C1014 v2](Yin_C_G1014_v2.md#statement) separately in every coordinate,
\[
       0<u_i\le u_0,\qquad
       L_i/d\le c_0/(u_i\log(1/u_i)).
\]
We take the absolute constants \(u_0,c_0>0\) sufficiently small throughout.
In particular \(q_i\gg N_i/\log N_i\) and \(w_i\le q_i d/2\) by [the prime count in C1014 v2](Yin_C_G1014_v2.md#energy), using [JY22, Theorem 1.1 and the interval deduction](../audits/literature/JY22/readme.md#error).

Let \(K\) be any number field of degree \(D\) and \(W\) an \(r\)-dimensional \(K\)-linear space of polynomials in \(X_1,\ldots,X_k\) of separate degrees at most \(L_i\), with \(r\ge1\).
In the unique expansion
\[
 F=\sum_{S\subseteq[k]} a_S(F)P_S,\qquad P_S=\prod_{i\in S}P(X_i),
 \qquad
 \deg_{X_i}a_S(F)\le
 \begin{cases}
 w_i&i\in S,\\
 d-1&i\notin S,
 \end{cases}                                                     \tag{1}
\]
assume \(a_S(F)=0\) for all \(F\in W\) and \(|S|<t\).
Equivalently, all these polynomials vanish on every product obtained by changing fewer than \(t\) coordinates of \(\Omega^k\) to \(Z_{p_i}\), allowing all choices \(p_i\in\mathcal P_i\).
Order the subsets by increasing cardinality with arbitrary fixed order among ties.
Let \(W_S\) be the subspace of \(W\) on which all the earlier coefficients in (1) vanish, and let
\[
 m_S=\dim_K W_S-\dim_K(W_S\cap\ker a_S).
\]
Then \(\sum_S m_S=r\) and \(m_S=0\) for \(|S|<t\).

Take any full \(\mathbb Z\)-lattice \(\Lambda\) in \(W\) whose members have coefficients in \(\mathcal O_K\).
Its rank is \(R=Dr\).
Give \(W_{\mathbb R}=W\otimes_{\mathbb Q}\mathbb R\) volume \(\operatorname{vol}_\Lambda\) for which \(\Lambda\) has covolume one.
For an embedding \(\sigma:K\to\mathbb C\), let \(F_\sigma\) be the real-linear extension of the coefficient embedding to \(F\in W_{\mathbb R}\).
Use \(\|\cdot\|_1\) for the sum of absolute coefficients and count both embeddings of every complex pair.
For a compact convex body \(C=-C\subset W_{\mathbb R}\) define
\[
 H(C)=\max_{F\in C}\left(\prod_\sigma\|F_\sigma\|_1\right)^{1/D}.
\]
There are absolute \(c,c_1>0\) such that
\[
 \boxed{\quad
 \operatorname{vol}_\Lambda(C)\ge2^R
 \quad\Longrightarrow\quad
 H(C)\ge c_1 r^{1/4}\prod_S B_S^{m_S/r},\qquad
 B_S=\exp\left(-\sum_{i\notin S}u_i\right)
                    \prod_{i\in S}cN_iq_i^{1/4}.
 \quad}                                                         \tag{2}
\]
All fields, dimensions and separate degree bounds can vary together.
The volume threshold is the one at which [Minkowski's bound in Hen02, Theorem 1.3](../audits/literature/Hen02/Yin_U001.md#minima) gives a nonzero lattice vector in \(C\).
Indeed the product of successive minima is at most one in the indicated lattice coordinates, so the first minimum is at most one.
We use this theorem at the inspected statement scope only to interpret the threshold.

For a common degree bound \(L\) write \(u,N,q\) for the common parameters.
By reducing \(u_0\) so that \(cNq^{1/4}e^u\ge1\), (2) implies
\[
       \boxed{\qquad
       e^{(k-t)u}H(C)\ge c_1 r^{1/4}(cNq^{1/4})^t .
       \qquad}                                                   \tag{3}
\]
For \(d\le L<2d\) the size conditions hold for all sufficiently small \(\mu\), uniformly in \(L\).
For the full space in (1) with the prescribed vanishings,
\[
 r=\sum_{j=t}^k\binom{k}{j}(L-d+1)^j d^{k-j},\qquad
 r^{1/(4t)}\ge(L-d+1)^{1/4}d^{(k-t)/(4t)} .
\]
This follows by counting the coefficients in each summand of (1).
For \(t=k\) the space consists of multiples of \(\prod_iP(X_i)\).

For an individual polynomial, the [biased recurrence test below](#recurrence) would force a nonzero integral multiple of degree at most \(d+h-1\) and length less than \(64h\) from a probability at least \(4^{-h}\).
For \(h=\lfloor1/\mu\rfloor\) on shrinking strict records the prime average excludes this probability eventually.
Whether the record property independently forces such concentration remains unresolved.

<a id="rows"></a>
## Choosing evaluation rows for each quotient

Division by the monic \(P\) in coordinate \(i\) gives the direct sum of the space of degree less than \(d\) and \(P(X_i)\) times the space of degree at most \(w_i\).
Taking products of the resulting bases gives (1) over \(K\) and preserves integral coefficients as in [C1014 v1](Yin_C_G1014_v1.md#division).
For each \(i\) put \(U_i=\bigcup_{p\in\mathcal P_i}Z_p\).
The [disjointness argument in C1014 v1](Yin_C_G1014_v1.md#division) gives \(|U_i|=q_i d\) and \(U_i\cap\Omega=\varnothing\).
Indeed the full conjugate sets \(Z_n\) have size \(d\) and their sums of positive logarithms are \(n\mu\).

For \(F\in W_S\), setting the coordinates outside \(S\) to any elements of \(\Omega\) leaves precisely the specialization of \(a_S(F)P_S\).
Every term indexed by a set not contained in \(S\) vanishes there, and every proper subset of \(S\) comes earlier.
The grid with \(U_i\) in \(S\) and \(\Omega\) elsewhere detects every nonzero \(a_S(F)\).
Indeed its separate degrees are strictly below the respective grid sizes, so successive univariate interpolation applies, and \(P_S\) has no zeros on this grid.
These facts prove the equivalence in the statement by induction in the chosen order.
When \(w_i<d\), any single \(Z_{p_i}\) suffices in place of \(U_i\) for interpolation in that coordinate.
For larger widths we use the whole union.

Choose a finite splitting field \(E\subset\mathbb C\) over \(\mathbb Q\) containing all images of \(K\) and all the roots of \(P\).
We use the [finite splitting field facts in Mil22, Chapters 2 and 3](../audits/literature/Mil22/readme.md#finite-splitting-field) and [Theorem 5.1, p. 78](../audits/literature/Mil22/readme.md#simple-extension) at the inspected statement scope.
In particular \(\Gamma=\operatorname{Gal}(E/\mathbb Q)\) has fixed field \(\mathbb Q\), acts transitively on \(\Omega\) and permutes the embeddings of \(K\).
For a generator \(\theta\) of \(K/\mathbb Q\) the matrix \((\sigma(\theta)^j)_{\sigma,\,0\le j<D}\) is invertible by its Vandermonde determinant.
Applying this in each member of a \(K\)-basis of \(W\) shows that the map
\[
           W\otimes_{\mathbb Q}E\longrightarrow
           \bigoplus_\sigma W^\sigma_E
\]
given by all coefficient embeddings is an isomorphism, where \(W^\sigma_E\) is the \(E\)-span of the embedded space.
All kernel dimensions defining \(m_S\) are preserved in each summand, since (1) commutes with the embeddings and extension of scalars preserves matrix ranks.

Let \(A\) have as columns the coefficient vectors of a \(\mathbb Z\)-basis of \(\Lambda\) stacked over the \(D\) embeddings, in the same monomial order within each block.
The columns give a basis of the displayed direct sum and each block has rank \(r\).
Write
\[
                  \Delta(A)=\sum_{|I|=R}|\det A_I| ,
\]
where \(A_I\) selects the rows in \(I\) in order.
Each nonzero minor uses exactly \(r\) rows in each embedding block, since there are \(Dr\) selected rows and any larger block selection is dependent.

Within each summand choose \(m_S\) evaluation rows from the grid for \(S\) whose restrictions to \((W_S)^\sigma_E\) form a basis of the dual of the quotient by \((W_S\cap\ker a_S)^\sigma_E\).
Such rows exist since their common kernel there is exactly \((W_S\cap\ker a_S)^\sigma_E\) by interpolation.
Use the rows in the chosen subset order.
The common kernel after each group is the next filtered space, starting with \(W^\sigma_E\) and ending at zero.
Thus the \(r\) rows in each summand together give a basis of its dual.

Index these \(R\) rows by \(\rho\), with block \(\sigma_\rho\) and subset \(S_\rho\).
Keep the unchanged roots \(\beta_{\rho i}\in\Omega\) fixed for \(i\notin S_\rho\).
Replace every changed entry by its own indeterminate \(Y_{\rho i}\), and denote by \(\mathcal D(Y)\) the determinant of these evaluations on the columns of \(A\).
It lies in \(\mathcal O_E[Y]\) and is nonzero at the original grid choices.
The number of indeterminates is
\[
                         T=D\sum_S m_S|S|.
\]

<a id="factors"></a>
## Integral factors of the determinant

Fix a row \(\rho\) in the group for \(S\) and an index \(i\in S\).
For any root assigned to \(Y_{\rho i}\), the row now annihilates \((W_S)^{\sigma_\rho}_E\), by the factor \(P_S\) in the restriction.
All rows of earlier groups in the same block also annihilate this space, even with arbitrary values of their indeterminates.
Their number is its codimension in the block, namely \(\sum_{S'\text{ earlier than }S}m_{S'}\).
Together with the indicated row they are dependent over the field of rational functions in the remaining entries.
This argument needs no independence at the new values of the earlier rows.
Thus \(P(Y_{\rho i})\) divides \(\mathcal D\).
Distinct indeterminates give relatively prime factors over \(E\), and successive division by monic polynomials keeps all coefficients integral.
Each indeterminate occurs in just one row.
We have proved
\[
 \mathcal D(Y)=Q(Y)\prod_{\rho}\prod_{i\in S_\rho}P(Y_{\rho i}),
 \qquad 0\ne Q\in\mathcal O_E[Y],\qquad
                  \deg_{Y_{\rho i}}Q\le w_i .                       \tag{4}
\]

Let \(\mathbb P_0\) be the law of independent uniform pairs \((p_{\rho i},\beta_{\rho i})\in\mathcal P_i\times\Omega\) for all changed entries, with \(Y_{\rho i}=\beta_{\rho i}^{p_{\rho i}}\).
Use \(p_{\rho i}=1\) for the unchanged entries.
Choose a second law \(\nu\) by visiting the changed entries in a fixed order and retaining at each step exactly the choices that keep \(Q\) nonzero as a polynomial in the remaining entries.
Sample uniformly from those retained.
Given a retained history, some coefficient in the remaining variables is a nonzero polynomial of degree at most \(w_i\) in the current variable.
All excluded choices are among its roots, and the \(q_i d\) possible values are distinct.
The retained fraction is at least \(1/2\), so the density of \(\nu\) relative to \(\mathbb P_0\) is at most \(2^T\).
The retained values of \(\mathcal D\) are nonzero by (4) and disjointness.

For each retained tuple, reduction in \(\mathcal O_E/p_{\rho i}\mathcal O_E\) gives \(P(\beta_{\rho i}^{p_{\rho i}})\equiv P(\beta_{\rho i})^{p_{\rho i}}=0\) for every changed entry.
The product in (4) accounts for all repetitions of a prime.
Hence \(\mathcal D/\prod_{\rho,i}p_{\rho i}\) at this tuple is a nonzero algebraic integer in \(E\).
The product of its \(\Gamma\)-images is a nonzero rational integer by the fixed field property, as in [C1014 v1](Yin_C_G1014_v1.md#primes).
It follows that
\[
       \mathbb E_{\tau\in\Gamma}\log|\tau(\mathcal D(Y))|
                  \ge\sum_\rho\sum_{i\in S_\rho}\log N_i .           \tag{5}
\]

<a id="radial"></a>
## Averaging the radial cost after the deletions

For \(\tau\in\Gamma\) let
\[
 \mathcal D_\tau^*=
    \tau(\mathcal D(Y))
    \prod_{\rho,i}\max(1,|\tau\beta_{\rho i}|)^{-p_{\rho i}L_i}.
\]
Here \(\tau\) acts on the evaluated algebraic number before the real normalization.
It sends the block for \(\sigma\) to that for \(\tau\sigma\) and transports all roots together.
For each fixed retained tuple,
\[
 \mathbb E_\tau p_{\rho i}L_i\log^+|\tau\beta_{\rho i}|
             =p_{\rho i}u_i
             \le\begin{cases}
              2N_i u_i\le2 & i\in S_\rho,\\
              u_i & i\notin S_\rho .
             \end{cases}                                           \tag{6}
\]
Indeed every conjugate of the fixed root occurs equally often, and the unchanged case gives equality.
At a single embedding the conditional mean of a nonnegative function under a deletion step is at most twice its unrestricted mean.
Applied directly to a changed radial cost this gives only \(4N_i u_i\le4\), as in [C1014 v2, (10)](Yin_C_G1014_v2.md#choices).
In (6) the average is over the group for the same tuple, so the factor two from deleting choices is unnecessary.
Averaging (5) and (6) in \(\nu\), then using concavity of the logarithm and the density bound, gives
\[
 \begin{split}
 \prod_{\rho}\left(
   e^{-\sum_{i\notin S_\rho}u_i}\prod_{i\in S_\rho}e^{-2}N_i
             \right)^2
 &\le \exp\left(2\mathbb E_\nu\mathbb E_\tau\log|\mathcal D_\tau^*|\right)\\
 &\le \mathbb E_\tau\mathbb E_\nu |\mathcal D_\tau^*|^2
 \le 2^T\mathbb E_\tau\mathbb E_0|\mathcal D_\tau^*|^2 .
 \end{split}                                                       \tag{7}
\]
For a fixed \(\tau\), independent uniform choices remain independent uniform choices after transport.
The unchanged roots have been permuted and the embedding blocks can be reordered without affecting the squared modulus.
We next give an upper estimate uniform in these fixed choices.

<a id="grams"></a>
## Removing the diagonal in every changed coordinate

Use normalized evaluation rows
\[
 b_i(j,\beta)_a=\beta^{ja}\max(1,|\beta|)^{-jL_i},
                       \qquad 0\le a\le L_i .
\]
Let \(B_i=\mathbb E_\beta b_i(1,\beta)^*b_i(1,\beta)\) and \(M_i=\mathbb E_{p,\beta} b_i(p,\beta)^*b_i(p,\beta)\) under uniform sampling on \(\Omega\) and on \(\mathcal P_i\times\Omega\), respectively.
The [one-variable estimates preceding (7) and (8) in C1014 v2](Yin_C_G1014_v2.md#sample) apply with \(L=L_i\), \(N=N_i\), \(q=q_i\).
They give
\[
 (B_i)_{aa}\ge1-4u_i,\qquad 0\le(M_i)_{aa}\le1,\qquad
 |(B_i)_{ab}|+|(M_i)_{ab}|\ll q_i^{-1/2}\quad(a\ne b).
\]
Here \(q_i\le2N_i\) and \(u_i\le1/N_i\) absorb the unpowered bound \(O(N_i^{-1/2})+4u_i\).
The diagonal matrix \(J_i\) with entries \((M_i)_{aa}/(B_i)_{aa}\) is uniformly bounded for \(u_0\le1/8\).
Set
\[
             M_i'=M_i-\tfrac12(J_iB_i+B_iJ_i).
\]
Its diagonal vanishes and every entry is bounded in absolute value by \(C_0 q_i^{-1/2}\) with \(C_0\) absolute.

For a fixed \(\tau\), write the normalized evaluation matrix before multiplication by \(A\) in block order.
Its row \(v_\rho\) is supported on one embedding block and is a tensor product of the \(b_i\) on that block.
Write \(G_\rho=\mathbb E_0 v_\rho^*v_\rho\).
Within the block its factors are \(M_i\) for \(i\in S_\rho\) and the fixed \(b_i(1,\beta)^*b_i(1,\beta)\) for \(i\notin S_\rho\), using the transported roots.
The mean squared determinant is multilinear in the \(G_\rho\).
Indeed, in the two permutation expansions of the determinant and its conjugate, independence pairs the two entries from each row into a single entry of \(A^*G_\rho A\).
Equivalently, on inputs \(G_\rho=x_\rho^* y_\rho\) for arbitrary complex rows, the multilinear expression is
\[
                 \overline{\det((x_\rho)_\rho A)}
                               \det((y_\rho)_\rho A).                 \tag{8}
\]

We claim the expression is unchanged when all \(M_i\) in the changed coordinates are replaced by \(M_i'\).
Expand the expression for the replacements using the definition of \(M_i'\).
In a term containing a correction, take a block containing one and the first corrected row there, say in group \(S\).
Expand \(B_i\) in a corrected factor into rows \(b=b_i(1,\beta)\).
The two possible products are \((bJ_i)^*b\) and \(b^*(bJ_i)\).
In at least one of the two determinants in (8) the row therefore evaluates one changed coordinate at an original root, up to normalization.
Other changed factors may be expanded as sums of arbitrary pairs of rows.
All unchanged factors still evaluate at their specified roots.
The row on the indicated side annihilates the corresponding embedded \(W_S\), because after fixing the unchanged variables all its polynomials are divisible by \(P(X_i)\) in the indicated coordinate.
This holds for arbitrary linear functionals on the other changed variables by coefficientwise divisibility.
All rows in strictly earlier groups of this block are uncorrected and may be expanded into their original evaluation pairs.
On the same side of (8) they annihilate the embedded \(W_S\) and already number its codimension in that block.
The determinant on this side is zero.
Thus every term containing a correction vanishes, including terms with corrections in several slots of a single row.
This argument uses no positivity of \(M_i'\).

<a id="minors"></a>
## Bounding the sum over coefficient minors

Denote the modified row matrices by \(G_\rho'\).
Each has entries bounded by
\[
                    \delta_\rho=\prod_{i\in S_\rho} C_0 q_i^{-1/2}
\]
since every unchanged entry has modulus at most one.
Expand both determinants in (8) in maximal minors of \(A\) and extend by multilinearity to \(G_\rho'\).
For fixed row sets \(I,J\) of nonzero minors of \(A\), the two selected evaluation matrices split into blocks of size \(r\), up to column permutations.
Within one block let \(a_1,\ldots,a_r\) and \(b_1,\ldots,b_r\) denote the selected column indices on the conjugated and unconjugated sides.
With the block rows in order \(\rho_1,\ldots,\rho_r\), the coefficient from this block, up to sign, is
\[
   \sum_{\pi\in\mathfrak S_r}\operatorname{sgn}(\pi)
       \det\left[(G_{\rho_j}')_{a_{\pi(j)},b_l}\right]_{j,l=1}^r .
\]
This follows by summing the second permutation in (8) first.
Each determinant has absolute value at most \(r^{r/2}\prod_j\delta_{\rho_j}\), since orthogonalizing the rows bounds the volume by the product of their Euclidean lengths.
There are \(r!\) first permutations in each of \(D\) blocks.
Summing the absolute products of the two coefficient minors gives
\[
       \mathbb E_0|\mathcal D_\tau^*|^2
       \le (r!\,r^{r/2})^D \Delta(A)^2\prod_{\rho}\delta_\rho.       \tag{9}
\]
All blocks here use the same coefficient matrix \(A\) after reordering.
In particular no field degree occurs inside the factorial.

Combining (7) and (9), taking the \(2R\)-th root and using \(r!\le r^r\) yields
\[
              \Delta(A)^{1/R}\ge
                    r^{-3/4}\prod_S B_S^{m_S/r} .                  \tag{10}
\]
Indeed each group occurs \(Dm_S\) times, and the density factor \(2^T\) costs \(\sqrt2\) per changed coordinate before taking the \(R\)-th root.
We may take \(c=e^{-2}/\sqrt{2C_0}\) in (2), increasing \(C_0\) if necessary.

<a id="means"></a>
## Comparing the geometric mean with individual mean lengths

Use the lattice basis as real coordinates on \(W_{\mathbb R}\), so \(\operatorname{vol}_\Lambda\) becomes ordinary Lebesgue volume.
Let \(X\) be uniform in \(C\).
For a nonzero real linear functional \(f\), put \(Y=|f(X)|\), \(m=\mathbb E Y\) and \(S(x)=\Pr(Y>x)\) for \(x\ge0\).
We need the uniform inequality
\[
                        \mathbb E\log Y\ge\log m-O(1).              \tag{11}
\]

First \(S\) is log concave.
For attribution see [Prékopa, Theorem 6, printed p. 342](../audits/literature/Pre73/readme.md#edition).
We justify the application to a uniform body by the [integration argument in C933 v200](Yin_C_G0933_v200.md#tail).
Write \(\|v\|_C=\inf\{a>0:v\in aC\}\), a norm since \(C\) is symmetric, convex, bounded and has interior.
Approximate the indicator of \(C\) by \(g_n(v)=\exp(-n\max(\|v\|_C-1,0))\) for positive integers \(n\).
These functions are even, positive, continuous and log concave.
They decrease to the indicator of \(C\) and are dominated by \(e^{1-\|v\|_C}\).
Choose coordinates with \(f(v)=y\) and write \(y=x+z\) in the integral over \(y>x\).
The resulting function of \(x,z\) and the other coordinates is jointly log concave.
Integrate in those other coordinates and \(z>0\) over fixed intervals.
At each step the sections are positive and continuous with finite integrals, by the exponential bound locally uniformly in the parameters.
Thus the one-dimensional quantile argument in C933 v200 applies successively and gives log concavity in \(x\).
Divide by the total integral of \(g_n\) and multiply by two for the two signs.
Dominated convergence gives the assertion for \(S\), since the defining inequalities for log concavity pass to the limit.

Now \(S(0)=1\) and \(0<m<\infty\).
For \(0<s<m\) we have \(S(s)>0\).
If \(S(s)<1\), log concavity gives \(S(x)\le S(s)^{x/s}\) for \(x\ge s\).
It follows that
\[
 m=\int_0^\infty S(x)\,dx\le s+\frac{s}{-\log S(s)},\qquad
 \Pr(Y\le s)\le-\log S(s)\le\frac{s}{m-s}.
\]
The probability bound also holds when \(S(s)=1\).
Integrating \(\Pr(Y<m e^{-v})\) over \(v\ge0\), using \(2e^{-v}\) for \(v\ge\log2\), proves (11).

For every embedding let \(\ell_\sigma\) be the sum of the absolute real and imaginary parts of all coefficients in that block, and set \(b_\sigma=\mathbb E\ell_\sigma(X)>0\).
For a complex pair the two values of \(\ell_\sigma\) coincide.
We have \(\|F_\sigma\|_1\le\ell_\sigma(F)\le\sqrt2\|F_\sigma\|_1\).
Omit identically zero real rows in the sum for \(\ell_\sigma\).
For each remaining absolute linear form \(Y_j\) with mean \(m_j\), apply concavity of the logarithm with weights \(m_j/b_\sigma\) to \(Y_j/m_j\).
Taking expectations and using (11) gives
\[
 \mathbb E\log\frac{\ell_\sigma(X)}{b_\sigma}
          \ge\sum_j\frac{m_j}{b_\sigma}\mathbb E\log\frac{Y_j}{m_j}
          \ge-O(1).
\]
All logarithms here are integrable by (11) and boundedness of \(C\).
Averaging over the embeddings and using \(\prod_\sigma\ell_\sigma(X)\le(\sqrt2 H(C))^D\) gives
\[
                    \left(\prod_\sigma b_\sigma\right)^{1/D}
                               \ll H(C).                            \tag{12}
\]
This step permits arbitrary dependence between embeddings under the uniform law on \(C\).

<a id="volume"></a>
## Passing to real coordinates and volume

Divide each block of \(A\) by \(b_\sigma\) and call the result \(\widetilde A\).
Every nonzero maximal minor uses \(r\) rows per block, hence
\[
                     \Delta(\widetilde A)
                          =\Delta(A)\prod_\sigma b_\sigma^{-r}.
\]
Form a real matrix \(V\) from \(\widetilde A\) by keeping each real block and taking the real and imaginary parts of one block of each complex pair.
We have \(\widetilde A=UV\) up to row order, where the real blocks use identities and each pair of corresponding rows uses \(\left(\begin{smallmatrix}1&i\\1&-i\end{smallmatrix}\right)\), with \(i=\sqrt{-1}\).
Each column of \(U\) has absolute sum at most two.
For any fixed \(R\) columns, the sum of the absolute \(R\)-row minors of those columns is at most \(2^R\), by the permutation expansion bounded by the product of column sums.
Expanding the minors of \(UV\) over intermediate row sets gives
\[
                     \Delta(\widetilde A)\le2^R\Delta(V).           \tag{13}
\]

Each real embedding and one representative of each complex pair contribute one apiece to \(\mathbb E\|VX\|_1\), so the expectation is at most \(D\).
Thus \(\{x:\|Vx\|_1\le2D\}\) has volume at least \(\operatorname{vol}_\Lambda(C)/2\ge2^{R-1}\).
The rows of \(V\) span the real dual space by the rank of \(A\) and the invertible change in (13).
Omit zero rows and use [C933 v203, (3)](Yin_C_G0933_v203.md#determinants) in dimension \(R\).
With \(V_1=\operatorname{vol}\{x:\|Vx\|_1\le1\}\) this gives
\[
 \Delta(V)R!V_1
      =\Delta(V)\int_{\mathbb R^R}e^{-\|Vx\|_1}\,dx
      \le(2\sqrt e)^R,\qquad
             (2D)^R V_1\ge2^{R-1}.
\]
The integral identity follows by integrating the sublevel volumes \(s^R V_1\) against \(e^{-s}\,ds\) on the positive half-line.
Since \(R!\ge(R/e)^R\), we have \(\Delta(V)^{1/R}\ll D/R=1/r\).
Combining (12) and (13) yields \(\Delta(A)^{1/R}\ll H(C)/r\).
This and (10) prove (2).

<a id="recurrence"></a>
## A concentration test for an individual short multiple

For this finite implication let \(P\) be any monic integer polynomial of degree \(d\ge1\) and take an integer \(h\ge1\).
Let \(v_j\in\mathbb Z^d\) be the ascending coefficient vector of the remainder of \(X^j\) modulo \(P\).
The first \(d\) vectors are the coordinate vectors.
For \(x\in(\mathbb R/\mathbb Z)^d\), the entries \(v_j\cdot x\) follow the recurrence with characteristic polynomial \(P\), since \(X^j P(X)\) has zero remainder.

Put \(z=15/16\) and give the coordinates of \(x\) independent densities
\[
 K_z(y)=\frac{1-z^2}{|1-ze^{2\pi i y}|^2}
       =\sum_{n\in\mathbb Z}z^{|n|}e^{2\pi i n y}
\]
relative to Haar probability on the circle.
The series identity follows by summing two geometric series and gives integral one.
Use \(\|y\|_{\mathbb R/\mathbb Z}\) for distance to the nearest integer.
The sufficient condition is
\[
 \Pr\left(\|v_j\cdot x\|_{\mathbb R/\mathbb Z}\le1/64
                   \text{ for all }d\le j<d+h\right)\ge4^{-h}.       \tag{14}
\]
It implies the existence of \(0\ne F\in\mathbb Z[X]\) with
\[
                 P\mid F,\qquad \deg F\le d+h-1,\qquad
                                 \|F\|_1<64h .                     \tag{15}
\]

To prove this, let \(dx\) denote uniform probability on the \(d\)-torus.
Absolute convergence and integration of the characters give
\[
 \begin{split}
 \Theta&=\int\prod_{j=0}^{d+h-1} K_z(v_j\cdot x)\,dx
       =\mathbb E\prod_{j=d}^{d+h-1}K_z(v_j\cdot x)\\
       &=\sum_{a\in\mathcal L} z^{\|a\|_1},\qquad
 \mathcal L=\left\{a\in\mathbb Z^{d+h}:
                        \sum_{j=0}^{d+h-1}a_jv_j=0\right\}.
 \end{split}                                                       \tag{16}
\]
The expectation uses the biased law because the first \(d\) factors are its density.
The lattice consists of the coefficient vectors of multiples of \(P\) and has rank \(h\) by monic division, with basis the first \(h\) shifts of \(P\).

For \(\|y\|_{\mathbb R/\mathbb Z}\le1/64\),
\[
 K_z(y)\ge\frac{31/256}{1/256+4(15/16)(\pi/64)^2}
             =\frac{1984}{64+15\pi^2}>9 ,
\]
using \(|\sin s|\le|s|\) and \(\pi^2<10\).
Thus (14) gives \(\Theta\ge(9/4)^h\).
If all nonzero lattice vectors have length at least \(64h\), the open balls of radius \(32h\) in the induced coefficient norm about distinct lattice points are disjoint in the real span.
For \(j\ge1\) those centered at vectors of length in \([64jh,64(j+1)h)\) lie in the ball of radius \(32h(2j+3)\) about zero.
The volume ratio in dimension \(h\) bounds their number by \((2j+3)^h\).
Since \(z\le e^{-1/16}\) and \(2j+3\le5^j\) for \(j\ge1\), we obtain
\[
 \Theta-1\le\sum_{j\ge1}(2j+3)^h e^{-4jh}
       \le\sum_{j\ge1}(5e^{-4})^{jh}<1.
\]
This contradicts \((9/4)^h>2\) and proves (15).

For the control \(P=X^d-1\) and \(1\le h\le d\), the last \(h\) entries repeat the first \(h\) distinct coordinates.
Each falls in the interval with probability greater than \(9/32\) by the displayed kernel bound and the interval length \(1/32\).
Independence gives probability greater than \((9/32)^h>4^{-h}\).
This control has logarithmic Mahler measure zero and serves only to check the scale of (14).

<a id="limits"></a>
## Consequences for strict records and remaining gap

On a hypothetical sequence of [shrinking strict records](Yin_C_G0933_v35.md#records) use \(h=\lfloor1/\mu\rfloor\).
The degree tends to infinity by finiteness at bounded degree and bounded measure.
The nontorsion roots satisfy [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) with [\(d h_{\rm abs}(\alpha)=\mu\)](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), so \(h<\tfrac12\log^3(3d)=o(d)\).
This uses the inspected statement of the height bound.
At \(L=d+h-1<2d\) we have \(u\sim\mu\), \(N\sim h\) and \(q\to\infty\).
By [C1014 v2, (1) with one variable over \(\mathbb Q\)](Yin_C_G1014_v2.md#lower), every nonzero integral multiple in that degree range has length at least a constant times \(Nq^{1/4}\).
Its cofactor is integral by monic division.
Consequently (15) and hence (14) fail eventually on every such sequence.

The maximum in (2) bounds the cost of obtaining a uniform length guarantee throughout a convex body of the indicated volume.
In (3) the extra dimensional factor per changed coordinate is \(r^{1/(4t)}\), which need not diverge when \(t\) varies.
An individual lattice vector can have length much smaller than the maximum on the body.
The volume argument supplies no construction of such a vector.
The recurrence test would require an independent argument forcing (14) on the hypothetical records, and the cyclic example supplies none.

## Assessment history

### Decision volume

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:01 |
| status | proved |
| reason | I adopt (2), (3), the dimension and concentration statements, and the limitations after R3096. I checked that rows can be chosen for each successive quotient, that the Gram replacements remove only terms with a dependent row, and that the full tuple is transported through all embeddings before averaging. I also checked the conversion to real coefficients, the power of the dimension and the separation between a maximum on a convex body and a single short integral vector. This is a restriction on volume arguments. The biased recurrence test still needs an independent estimate on actual records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1014 v3](#statement) | A convex body reaching the indicated volume threshold has an additional dimension cost beyond the product of the prime estimates, even for different widths and varying fields. Concentration of the indicated biased recurrence would produce an exceptionally short multiple. |
| argument | [Filtration](#rows) | Evaluation rows detecting the successive quotients. |
| argument | [Determinant](#factors) | Vanishing after undoing one replacement and integral division. |
| argument | [Radial loss](#radial) | Choices avoiding zero and their full conjugate averages. |
| argument | [Gram matrices](#grams) | Exact cancellation when the diagonal is removed. |
| argument | [Coefficient minors](#minors) | Bound from the determinant expansion. |
| argument | [Lengths](#means) | Logarithmic mean over a convex body. |
| argument | [Volume](#volume) | Real coordinates and the determinant integral. |
| argument | [Concentration](#recurrence) | Poisson density and short multiples by packing. |
| argument | [Scope](#limits) | Failure on shrinking records and the remaining barrier. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records. |
| dependency | [C1014 v1](Yin_C_G1014_v1.md#division) | Integral division in each slot. |
| dependency | [C1014 v1](Yin_C_G1014_v1.md#primes) | Simultaneous divisibility. |
| dependency | [C1014 v2](Yin_C_G1014_v2.md#statement) | One common prime sample. |
| dependency | [C1014 v2](Yin_C_G1014_v2.md#energy) | Size of the prime interval. |
| dependency | [C1014 v2](Yin_C_G1014_v2.md#choices) | Deleting specializations giving zero. |
| dependency | [C1014 v2](Yin_C_G1014_v2.md#sample) | Bounds for the two Gram matrices. |
| dependency | [C1014 v2](Yin_C_G1014_v2.md#lower) | Geometric norm comparison. |
| dependency | [C933 v203](Yin_C_G0933_v203.md#determinants) | Integral with a sum of absolute linear forms. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [JY22](../audits/literature/JY22/readme.md#error) | Number of primes. |
| dependency | [Hen02](../audits/literature/Hen02/Yin_U001.md#minima) | Successive minima and threshold. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Conjugates. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#simple-extension) | Basis of a simple extension. |
| dependency | [Pre73](../audits/literature/Pre73/readme.md#edition) | Logarithmic concavity of marginals. |
| dependency | [C933 v200](Yin_C_G0933_v200.md#tail) | Counting vectors by disjoint translates. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Height lower bound. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure and absolute height. |
| review | [R3096](../audits/reviews/Yin_R_G3096_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-volume)
