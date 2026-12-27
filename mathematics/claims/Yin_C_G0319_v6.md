---
author: Yin
---

# Information in stationary corrections and the response of a Salem character

<a id="origin"></a>
## Question and provenance

I developed this argument as a research delegate for Sheng Yin in the assignment of 2026-12-27T06:09 UTC under the [individual Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract), its [active decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S30](../strategies/Yin_S_G0030.md#mechanism) is whether a small information cost for correcting independent impulses can coexist with a nonvanishing character expectation.
The coordinating agent proposed changing the representatives of one sequence of uniform vectors and conditioning on that sequence.
Here we calculate the saving, explain the dependence between the two sequences and give a direct obstruction for Salem polynomials.

The [character estimate of C319 v3](Yin_C_G0319_v3.md#statement) charges the entropy rate of the correction.
We replace it by the mutual information rate between the original input and the correction.
The [neutral boundary obstruction of C319 v4](Yin_C_G0319_v4.md#statement) concerns a lower estimate with uniform cubes and bounded exterior count.
Our separate Salem argument treats the actual expectation by isolating a finite interval of input digits in the contracting direction.
It uses neither a pressure estimate nor a choice of boundary law.

<a id="statement"></a>
## Two bounds for the same information rate

Let \(P\in\mathbb Z[X]\) be monic irreducible of degree \(d\), with \(|P(0)|=1\) and total logarithmic Mahler measure \(\mu=\sum_{P(\alpha)=0}\log^+|\alpha|>0\).
Use natural logarithms, \(e(x)=\exp(2\pi\mathrm i x)\) and the forward shift \((SY)_j=Y_{j+1}\) on bilateral sequences.
Let \(W_j\) be independent differences of two independent Poisson variables of mean \(\mu/4\) each.
Suppose that \(Y,W,C\) are jointly stationary, \(Y\) is real with \(\mathbb E|Y_0|<\infty\), \(C\) is integer valued and
\[
             P(S)Y=A(S)W+C,\qquad A\in\mathbb Z[X],\quad P\nmid A.       \tag{1}
\]
Put \(I_N=\{0,\ldots,N-1\}\) and
\[
        \mathcal I(W;C)=\lim_{N\to\infty}
            \frac{I(W_{I_N};C_{I_N})}{N}.
\]
All length limits are taken at fixed input and fixed law.

Let \(v_j\) be the ascending coefficient column of \(X^j\bmod P\) and use Haar probability on \(\mathbb T^d=(\mathbb R/\mathbb Z)^d\).
Set
\[
 Z_N(t)=\int_{\mathbb T^d}\exp\left(t\sum_{j=0}^{N-1}
           \cos(2\pi v_j^{\mathsf T}z)\right)dz,\qquad
 p_P(t)=\sup_{N\ge1}N^{-1}\log Z_N(t).
\]
For every \(t>0\), the following form of C319 v3, (2) holds.
\[
 \boxed{\quad t\sup_{\substack{B\in\mathbb Z[X]\\ P\nmid B}}
       |\mathbb E e((B(S)Y)_0)|
        \le \mathcal I(W;C)+p_P(\mu)+p_P(t).\quad}                      \tag{2}
\]
In particular, at \(t=\mu\) the [pressure theorem of C933 v136](Yin_C_G0933_v136.md#statement) for monic polynomials gives an upper bound \(\mathcal I(W;C)/\mu+o(1)\) for the supremum along every sequence with \(\mu\to0^+\).

For the second bound take \(A=1\) and suppose that the roots off the unit circle consist of the Salem number \(\exp(\mu)\) and its inverse, with all remaining roots on the unit circle.
For \(s_j=(Y_j,\ldots,Y_{j+d-1})^{\mathsf T}\), fixed \(0<\eta<1<M\) and \(m=\lceil\log(M/\eta)/\mu\rceil\), we have as \(\mu\to0^+\)
\[
 \boxed{\quad
 \sup_{0\ne\ell\in\mathbb Z^{1\times d}}|\mathbb E e(\ell s_0)|
 \le \pi\eta+
 \exp\left(-\frac12\int_\eta^M\frac{1-\cos(2\pi x)}{x}\,dx\right)
 +2\sqrt{m\,\mathcal I(W;C)}+o_{\eta,M}(1).\quad}                     \tag{3}
\]
In particular \(\mathcal I(W;C)=o(\mu)\) forces the supremum to tend to zero.
Both suprema allow the observing character to vary with the polynomial.
Indeed division of \(B\) by the monic \(P\) leaves an integral remainder of degree less than \(d\), and the quotient applied to \(P(S)Y\) gives an integer sequence.
Thus the nonzero remainders give exactly the rows in (3).

<a id="information"></a>
## Conditioning on independent information

For a countable variable \(X\) with masses \(p_x\) use \(H(X)=-\sum_x p_x\log p_x\), with zero terms omitted.
For countable conditioning variables use the average of the conditional entropies and write
\[
 I(X;Z\mid F)=H(X\mid F)-H(X\mid Z,F)
\]
with \(F\) constant for ordinary mutual information.
The digits of \(C\) are integrable by (1).
An integer variable \(V\) with \(\mathbb E|V|\le K\), \(K>0\), satisfies
\[
             H(V)\le 1+\log(1+2K).                                    \tag{4}
\]
Indeed the weights \(\exp(-|v|/K)\) have sum \(1+2/(\exp(1/K)-1)\le1+2K\).
Apply concavity of the logarithm to the ratio of weight to probability under the law restricted and normalized on a finite set and then increase the sets to the support.
This gives \(H(V)\le\mathbb E|V|/K+\log(1+2K)\).
Consequently all the discrete blocks in (1) involving \(W,C\) have finite entropy.
For such variables the chain rule follows by factoring joint probabilities, and conditioning decreases entropy by concavity of \(-x\log x\) applied to mixtures of laws.
These are the [entropy rules used in C933 v76](Yin_C_G0933_v76.md#masked), with the same argument for countable laws by summing the nonnegative entropy terms.
The chain rule gives symmetry and the chain rule for mutual information by subtraction.
For each of \(W,C,(W,C)\) stationarity and subadditivity give an entropy rate equal to the infimum of normalized block entropies, by division into fixed lengths and a remainder.
Taking the sum of the first two rates minus the third proves existence of \(\mathcal I(W;C)\).

Let \(\mathcal M\) denote any auxiliary information independent of the whole \(W\) sequence.
For a finite interval \(I\) and any finite-valued observation \(F\) of \(\mathcal M\),
\[
 \begin{split}
 I(W_I;C_I)
 &\le I(W_I;C_I,F)
  = I(W_I;C_I\mid F)\\
 &=H(C_I\mid F)-H(C_I\mid W_I,F)\le H(C_I\mid F).
 \end{split}                                                         \tag{5}
\]
The equality on the first line uses \(I(W_I;F)=0\).
For a countable \(X\) of finite entropy define \(H(X\mid\mathcal M)=\inf_F H(X\mid F)\), and allow additional countable conditioning variables inside the infimum.
Finite observations are ordered by refinement and any two can be combined.
Thus the limit of the difference on the last line of (5) is the difference of the two infima, since a common refinement approximates both simultaneously.
The middle mutual information increases under refinement by the first line.
This proves
\[
 I(W_I;C_I)\le I(W_I;C_I\mid\mathcal M)
              \le H(C_I\mid\mathcal M),                               \tag{6}
\]
where the conditional mutual information is the supremum over those finite observations.
In particular a countable observation \(D\) of \(\mathcal M\) with finite entropy may be used for the upper bound.
Keeping finitely many atoms of \(D\) and grouping the rest gives \(F_n\) with \(H(D\mid F_n)=H(D)-H(F_n)\to0\), and \(H(C_I\mid F_n)\le H(C_I\mid D)+H(D\mid F_n)\).

If a time shift acts on the auxiliary data by an invertible reindexing preserving the joint law with the shifted processes, the conditional block entropies are translation invariant.
They are subadditive by the common refinement argument.
Hence (6) gives
\[
 \mathcal I(W;C)\le\mathcal I(W;C\mid\mathcal M)
                   \le h(C\mid\mathcal M),                            \tag{7}
\]
where the rates are normalized limits on \(I_N\).
For the middle limit use the conditional entropy rates of \(W,C,(W,C)\) and the chain rule.
Without independence the first line of (5) incurs the additional term \(I(W_I;F)\).

<a id="pressure"></a>
## The original input in the character estimate

Fix \(B\) from (2) and put \(\widetilde Y=B(S)Y\), \(\widetilde A=BA\), \(\widetilde C=B(S)C\).
Irreducibility gives \(P\nmid\widetilde A\).
The transformed equation has an integrable lift and integer forcing.
Set \(a=\deg\widetilde A\), \(b'=\deg B\), \(J=[-a,N-1]\) and \(E=[-a,N-1+a]\) in integer indices.
Since \(b'\le a\), the digits of \(\widetilde C_J\) are functions of \(C_E\), and the input to \((\widetilde A(S)W)_J\) lies in \(W_E\).
Write
\[
 X_N=\sum_{j\in I_N} W_j X^{-j}\bmod P,\qquad
 R_J=\sum_{j\in J}(P(S)\widetilde Y)_j X^{-j}\bmod P,
 \qquad F=W_{E\setminus I_N}.
\]
Here \(X\) is a unit modulo \(P\) since \(P(0)=\pm1\).
Given \(F,\widetilde C_J\), subtracting their contributions from \(R_J\) leaves \(\widetilde A X_N\bmod P\).
Every digit in \(I_N\) enters with its full coefficient because \(j-i\in J\) for \(j\in I_N\) and \(0\le i\le a\).
Multiplication by \(\widetilde A\) is injective in \(\mathbb Z[X]/(P)\) by monic division and irreducibility over the rationals.
Consequently
\[
 \begin{split}
 H(R_J)&\ge H(R_J\mid F,\widetilde C_J)
       = H(X_N\mid F,\widetilde C_J)\\
       &= H(X_N)-I(X_N;\widetilde C_J\mid F)\\
       &\ge H(X_N)-I(W_{I_N};C_E\mid F)
        \ge H(X_N)-I(W_E;C_E).
 \end{split}                                                          \tag{8}
\]
Here \(F\) is independent of \(X_N\).
The last line uses the chain rule first for functions of the two variables and then for adjoining \(F\) to \(W_{I_N}\).

By the [input calculation of C319 v3](Yin_C_G0319_v3.md#input), \(H(X_N)\ge N\mu-\log Z_N(\mu)\).
Indeed multiplication by \(X^{N-1}\) and reversal give the positive powers in the definition of \(Z_N\).
The characteristic function of one digit is \(\mathbb E e(xW_j)=\exp(-\mu(1-\cos(2\pi x))/2)\) by the Poisson series.
Integrating the product of the squared moduli over the torus gives the probability \(\exp(-N\mu)Z_N(\mu)\) of equal residues for two independent words by orthogonality.
Jensen's inequality for the negative logarithm of the realized mass gives the entropy bound.

Apply the [two-end estimate of C319 v3, (6)](Yin_C_G0319_v3.md#separation) to \(\widetilde Y\) and length \(n=N+a\).
Its hypotheses hold because \(P(S)\widetilde Y\) is integral and \(\widetilde Y\) is stationary and integrable.
Dropping the end record from the joint entropy and using stationarity in its cosine sum gives for every real \(\theta\)
\[
 H(R_J)+nt\Re\big(e(-\theta)\mathbb E e(\widetilde Y_0)\big)
 \le n\mu+\log Z_n(t)+O_{P,\widetilde Y,t}(\log(2n)).
\]
Insert (8), divide by \(N\) and let \(N\) increase.
The information term divided by \(N\) tends to \(\mathcal I(W;C)\) by stationarity and \(|E|=N+2a\).
Using the two defining pressure bounds and optimizing \(\theta\) gives (2) for the chosen \(B\).
Taking the supremum afterwards needs no uniform bound on its degree or coefficients.

<a id="state"></a>
## Companion coordinates

Use the [companion representation of C319 v3](Yin_C_G0319_v3.md#state).
For \(P(X)=X^d+\sum_{j=0}^{d-1}p_j X^j\), let
\[
 T(y_0,\ldots,y_{d-1})^{\mathsf T}
    =(y_1,\ldots,y_{d-1},-\textstyle\sum_j p_j y_j)^{\mathsf T},
 \qquad b=(0,\ldots,0,1)^{\mathsf T}.
\]
Thus \(P(S)Y=U\) is equivalent to
\[
                 s_{j+1}=Ts_j+bU_j.                                    \tag{9}
\]
Conversely the first \(d-1\) component identities in (9) identify every state with the length \(d\) window of its first coordinate process.
The matrix and its inverse are integral since \(|P(0)|=1\).
The eigenvectors \((1,\alpha,\ldots,\alpha^{d-1})^{\mathsf T}\) for the distinct roots \(\alpha\) of \(P\) form a basis.
Group them by moduli below, equal to and above one into real invariant spaces \(E_-,E_0,E_+\), with projections \(\Pi_-,\Pi_0,\Pi_+\) along the other summands.
Use the same subscripts on \(b\) for the projected columns.
Each eigenvector occurs with nonzero coefficient in \(b\) because \(b,Tb,\ldots,T^{d-1}b\) form a basis by their successive leading nonzero entries moving one place to the left.
Write \(R=T|_{E_0}\) and \(r=\dim E_0\).
All integer powers of \(R\) are bounded at fixed \(P\).

<a id="representatives"></a>
## Translated representatives at the block boundaries

Assume \(r>0\), \(A=1\) and \(L>r\) an integer.
As in [C319 v3, (8)](Yin_C_G0319_v3.md#boundary), take \(W^+\) with independent Poisson digits of mean \(\mu/4\) and blocks starting at \(kL\).
The matrix \(D\) with columns \(R^{r-1}b_0,\ldots,b_0\) is an isomorphism from \(\mathbb R^r\) onto \(E_0\) by the Vandermonde determinant on the neutral roots and the nonzero components of \(b\).
Put
\[
 Q=D^{-1}R^L D,\qquad
 f_k=D^{-1}\sum_{i=0}^{L-1}R^{L-1-i}b_0 W^+_{kL+i}.
\]
Write \([x]\) for coordinatewise reduction into the cube \(\mathcal Q=[-1/2,1/2)^r\).
Use arbitrary measurable integer vector translations \(g_k,h_k\) on this cube and set
\[
 \widetilde a_k=a_k+g_k(a_k),\qquad
 \widetilde b_k=b'_k+h_k(b'_k),\qquad
 s^0_{kL}=D\widetilde a_k+R^{-L}D\widetilde b_k .
\]
For stationary use one may take fixed functions \(g,h\) at all boundaries.
More generally let the translations depend measurably on a stationary sequence of auxiliary marks independent of the input and of the uniform innovations, using the same rule after each block shift.
Assume finite first absolute moments at a uniform cube argument independent of the marks.
The conditional recursion below also works for a fixed schedule of functions, although an arbitrary schedule need not give stationarity.

Condition on the entire input and the marks.
Start with independent uniform \(a_k,b'_k\) and choose \(b'_{k+1}\) fresh uniform.
The forward rule and the integer correction are
\[
 \begin{split}
 a_{k+1}&=[Q\widetilde a_k+b'_k+f_k-Q^{-1}\widetilde b_{k+1}],\\
 c_k&=\widetilde a_{k+1}+Q^{-1}\widetilde b_{k+1}
                    -Q\widetilde a_k-\widetilde b_k-f_k\in\mathbb Z^r .
 \end{split}                                                          \tag{10}
\]
Reduction modulo one removes \(g_{k+1}(a_{k+1})\) and \(h_k(b'_k)\) from the boundary equation because they occur without matrix factors.
In general \(Qg_k(a_k)\) and \(Q^{-1}h_{k+1}(b'_{k+1})\) cannot be omitted there.
Place \(c_k\) in order at the last \(r\) input positions of the block, with zero correction elsewhere.
The resulting central increment is \(Dc_k\), so the second line of (10) gives exactly the terminal state required by (9).

Conditional on \(a_k,b'_{k+1}\), translation of \(b'_k\) modulo one makes \(a_{k+1}\) uniform.
The triple \(a_k,a_{k+1},b'_{k+1}\) thus has product uniform law.
The reverse transition takes \(a_k\) fresh uniform and sets
\[
 b'_k=[a_{k+1}+Q^{-1}\widetilde b_{k+1}-Q\widetilde a_k-f_k].
\]
This recovers the missing variable from the triple and gives the same adjacent joint law.
Start at zero with a uniform pair and use independent innovations in both directions.
On a finite interval the law is the forward law from its left end, since one can move the starting pair one step at a time by the adjacent identity with the other innovations independent.
It follows that the law is equivariant under block shifts of the input and marks.

For any finite left endpoint \(p\), \(b'_k\) is independent of \(a_p,\ldots,a_k\) and these \(a\)'s are independent uniform vectors for every \(k\ge p\).
Indeed the assertion starts at \(p\), and conditional on that list and the fresh \(b'_{k+1}\), integration over \(b'_k\) gives the next uniform \(a_{k+1}\) independently of them all.
The second sequence \(b'_p,b'_{p+1},\ldots\) is itself independent uniform by the forward construction.
These conclusions hold for every fixed input and marks.
Thus the conditional law of each entire sequence separately is the same product uniform law for every input and marks.
The pair at any single boundary also has product uniform law independently of the input.

Fill the central states in each block by (9).
They have finite first moments uniformly in time at fixed parameters by the assumed moments, (10) and the finite block length.
For \(U=W^++C^+\), where \(C^+\) is the placed correction, add the other components
\[
      \sum_{i<j}T^{j-1-i}b_-U_i
        -\sum_{i\ge j}T^{j-1-i}b_+U_i .
\]
The powers on these projected columns decay exponentially in their indicated directions.
Since \(\sup_i\mathbb E|U_i|<\infty\), both sums converge absolutely almost surely and in first mean, and subtraction of consecutive sums verifies (9) on \(E_-\oplus E_+\).

Make an independent copy with superscript minus and subtract the two realizations, including their input and correction sequences.
Use a single independent uniform \(\Theta\in\{0,\ldots,L-1\}\) and take digit \(j+\Theta\) as digit \(j\) in both copies.
Block stationarity and the common uniform shift give joint stationarity under the one-step shift.
The difference \(W\) has the prescribed independent digit law for every \(\Theta\), and \(P(S)Y=W+C\).
For these identical independent copies the exact expectation is the average of squared moduli in [C319 v3, (10)](Yin_C_G0319_v3.md#test), by conditioning on the common shift.

<a id="saving"></a>
## The cost after disclosing one sequence

Let \(\mathcal M_a\) comprise \(\Theta\), the marks of both copies and both entire first sequences before shifting, and define \(\mathcal M_b\) by using both second sequences instead.
Each is independent of the shifted difference input by the conditional product laws just proved and the invariance of the input law under the shift.
A digit shift increases the phase by one and reindexes all block data by one when the phase wraps.
This is the invertible reindexing used in (7).

Write \(\Delta\) for the difference between the two copies at the same unshifted block index and put
\[
 G_k=\Delta(g_k(a_k)),\qquad H_k'=\Delta(h_k(b'_k)).
\]
In each unshifted block (10) gives
\[
 \begin{split}
 \Delta c_k
 &=G_{k+1}-QG_k+Q^{-1}H'_{k+1}-H'_k+V_k,\\
 V_k&=\Delta a_{k+1}+Q^{-1}\Delta b'_{k+1}
                -Q\Delta a_k-\Delta b'_k-\Delta f_k .
 \end{split}                                                          \tag{11}
\]
For the maximum absolute row sum norm put
\[
 K_L=2+\|Q\|_\infty+\|Q^{-1}\|_\infty+
       \max_{0\le i<r}\left(\frac{\mu}{2}\sum_{j=0}^{L-1}
                           |(D^{-1}R^j b_0)_i|^2\right)^{1/2}.
\]
Every coordinate of \(V_k\) has first absolute moment at most \(K_L\).
The cube differences are bounded by one in each coordinate, and the expression inside the square root is the variance of the corresponding coordinate of \(\Delta f_k\), as in the [rate calculation of C319 v3](Yin_C_G0319_v3.md#rate).

When \(h_k=0\) in both copies, subtract the nearest integer vector to \(G_{k+1}-QG_k\) at the correction positions, using a fixed tie rule.
Together with \(\Theta\) the resulting list of offsets on \(I_N\) is a countable observation of \(\mathcal M_a\) with finite entropy by the assumed moments and (4).
Conditional on these data, subtracting the offsets does not change the block entropy.
Drop the conditioning on the offsets after subtraction and retain the phase.
At each correction position the integer remainder has first absolute moment at most \(K_L+1/2\) given the phase, by (11) and independence of \(\Theta\) from the unshifted data.
There are at most \(r(N/L+2)\) such positions.
By (4), subadditivity and (7),
\[
 \boxed{\quad
 \mathcal I(W;C)\le h(C\mid\mathcal M_a)
       \le \frac rL\big(1+\log(2+2K_L)\big).\quad}                      \tag{12}
\]
This bound is independent of the magnitudes and entropies of the first translations.
For \(g_k=0\) the same reasoning with the nearest integer vector to \(Q^{-1}H'_{k+1}-H'_k\) gives (12) with \(\mathcal M_b\).
At fixed \(P\), \(K_L=O_P(1+\sqrt L)\) by bounded powers of \(R\).

With both translations present, one may retain \(\mathcal M_a\) and pay at most the additional \(H(H'_0)/L\) on the right of (12).
Indeed reveal \(H'_k,H'_{k+1}\) for all blocks meeting the interval, charging their joint entropy conditional on the phase, and round the entire translation sum in (11).
The list involves at most \(N/L+3\) distinct indices and each vector has the same finite entropy.
For fixed phase first condition on the list of \(G_k,G_{k+1}\) for every block meeting the interval, which is available from \(\mathcal M_a\).
Revealing the second list of \(H'_k,H'_{k+1}\) then costs at most the sum of its individual entropies.
Subtract the rounded offsets and drop the conditioning on both lists while retaining the phase, as in the proof of (12).
The symmetric additional allowance given \(\mathcal M_b\) is \(H(G_0)/L\).
These are upper bounds and need not be optimal.

<a id="joint"></a>
## Why the two disclosures cannot simply be combined

Together the two sets of data recover
\[
 [\Delta f_k]=[\Delta\widetilde a_{k+1}+Q^{-1}\Delta\widetilde b_{k+1}
                       -Q\Delta\widetilde a_k-\Delta\widetilde b_k]
\]
in every block by integrality of \(\Delta c_k\).
Conditional on the phase this is a function of the shifted difference input in that block.
Its entropy \(H_*=H([\Delta f_0])\) is finite and strictly positive.
Indeed \(L>r\) allows the zero word and a word with a single digit one having coefficient \(D^{-1}R^r b_0\), both with positive probability.
If this coefficient were integral, the definition of \(D\) would give a monic integer polynomial of degree \(r\) annihilating \(b_0\) under \(R\).
Every neutral root would then be a zero by the nonzero eigencomponents of \(b_0\), contradicting irreducibility of \(P\) and \(r<d\).

Given \(\Theta\), the recovered variables in complete blocks inside \(I_N\) are independent.
The phase is independent of \(W_{I_N}\), and given the phase these variables are determined by \(W_{I_N}\).
Consequently disclosing both sequences of both copies with the marks and phase gives at least \((N/L-2)H_*\) nats of information about \(W_{I_N}\), by the chain rule and the number of complete blocks.
The same lower bound holds for the supremum over finite observations by retaining the phase and truncating the countable recovered list as in (6).
This identifies a failure of simultaneous independence, without a lower bound of order \(\mu\) for arbitrary coarser observations of the representatives.

<a id="salem"></a>
## Recovering the phase outside one input interval

We now prove (3) directly from (1) with \(A=1\) and the stated Salem roots.
Only the [companion representation](#state) and elementary information estimates are needed.
In particular \(C\) may have any dependence on the input and auxiliary randomness compatible with the hypotheses of (1).

Fix a nonzero integral row \(\ell\).
On the contracting line write
\[
             u_h=\ell T^h b_-=c\exp(-\mu h),\qquad h\in\mathbb Z .
\]
Here \(c\ne0\) because \(b_-\ne0\) and the nonzero polynomial of degree less than \(d\) with coefficients \(\ell\) cannot vanish at the contracting root.
Set \(\Pi_{\ge}=\Pi_0+\Pi_+\) and \(U=W+C\).
Propagate the contracting component of (9) forward from zero and the other components backward from \(N\).
For \(j\in I_N\) this gives
\[
 \begin{split}
 \ell s_j={}&\ell T^j\Pi_-s_0+\ell T^{j-N}\Pi_{\ge}s_N
       +\sum_{0\le i<j}u_{j-1-i}U_i
       -\sum_{j\le i<N}\ell T^{j-1-i}(b-b_-)U_i\\
 \equiv{}&\ell T^j\Pi_-s_0+\ell T^{j-N}\Pi_{\ge}s_N
                   +\sum_{i\in I_N}u_{j-1-i}(W_i+C_i)\pmod1 .
 \end{split}                                                          \tag{13}
\]
The congruence uses \(\ell T^h b\in\mathbb Z\) even for negative \(h\) and \(U_i\in\mathbb Z\).

For any \(\epsilon>0\) record the coordinate floors of \(s_0/\delta,s_N/\delta\) in \(K\), with a sufficiently small mesh \(\delta>0\) depending on \(P,\ell,\epsilon\).
Substitute the two rounded states, multiplying the floors by \(\delta\) before applying the displayed projections.
The sum of the endpoint terms changes by at most \(\epsilon\), uniformly in \(N,j\), since \(T^j\Pi_-\) for \(j\ge0\) and \(T^{j-N}\Pi_{\ge}\) for \(j\le N\) are bounded by diagonalization.
Also \(H(K)=O_{P,\ell,Y,\epsilon}(1)\) uniformly in \(N\) by stationarity, integrability and (4).
Put \(Z=(C_{I_N},K)\).

Choose an integer \(q\) so that \(\eta\le|u_q|<\eta e^\mu\), possible since successive absolute values have ratio \(e^{-\mu}\) and range from infinity to zero.
For each \(j\in I_N\) put \(a_j=j-1-q\), \(b_j=a_j+m-1\), and retain the indices with \(J_j=[a_j,b_j]\subseteq I_N\).
Their number \(n_N\) satisfies \(n_N/N\to1\) at fixed \(P,\ell,\eta,M\), however large the displacement \(q\) is.
At a retained observation the initial input sum
\[
          L_j=\sum_{0\le i<a_j}u_{j-1-i}W_i
\]
is centered and has second moment at most
\[
       \frac{\mu}{2}|u_q|^2\sum_{v\ge1}e^{-2\mu v}
       \le \frac{\mu\eta^2e^{2\mu}}{2(e^{2\mu}-1)}=:\sigma_\eta^2.       \tag{14}
\]
This uses independence and \(\operatorname{Var}(W_i)=\mu/2\).
Only the input digits in this sum are omitted.
All correction digits, including those before \(a_j\), remain in \(Z\).

Set \(F_j=W_{[b_j+1,N-1]}\), with the empty list allowed.
By (13), after rounding the endpoints and omitting \(L_j\), the phase is
\[
          V_j(Z,F_j)+\sum_{i\in J_j}u_{j-1-i}W_i\pmod1 ,
\]
where \(V_j\) is the rounded endpoint sum plus the whole correction sum and the indicated future input sum.
The change in expectation of the character is at most \(2\pi(\epsilon+\sigma_\eta)\) by \(|e(x)-e(y)|\le2\pi|x-y|\) and Cauchy–Schwarz.

<a id="comparison"></a>
## Information at one observation

Write \(\mathcal J_j=I(W_{J_j};Z\mid F_j)\).
Let \(p\) be the joint law of \((W_{J_j},Z,F_j)\) and let \(p'\) be the product of the law of \(W_{J_j}\) and the joint law of \((Z,F_j)\).
By independence of the input interval and its future,
\[
       \sum_{p(x)>0} p(x)\log\frac{p(x)}{p'(x)}
            = I(W_{J_j};Z,F_j)=\mathcal J_j .
\]
The first equality follows by expanding the entropies of the marginals and the joint law, all finite.
The product law is positive on the support of \(p\).

Here is the elementary comparison through Hellinger affinity.
The total variation bound in terms of affinity is recorded in [Wu20, §5.2.1, after (5.4)](../audits/literature/Wu20/readme.md#edition) and used in [C926 v55](Yin_C_G0926_v55.md#reciprocity).
For completeness put \(\rho=\sum_x\sqrt{p(x)p'(x)}\).
Cauchy–Schwarz on the difference and the sum of the square roots yields
\[
 \sum_x|p(x)-p'(x)|\le\sqrt{(2-2\rho)(2+2\rho)}.
\]
Using \(-\log y\ge1-y\) at \(y=\sqrt{p'(x)/p(x)}\) on the support of \(p\) gives \(\mathcal J_j\ge2(1-\rho)\).
Thus the absolute change of an expectation of a function bounded in modulus by one is at most \(2\sqrt{\mathcal J_j}\).
These calculations apply directly to the countable laws, since both square root sequences have squared norm one.
For attribution see [van Erven and Harremoës, §I.B, (5) and (7)](../audits/literature/EH14/readme.md#hellinger) for the finite alphabet comparison with the normalization \(2(1-\rho)\).
The logarithm calculation above supplies the full inequality used here.

Under \(p'\) the input sum on \(J_j\) is independent of \(V_j\).
The Poisson series for the two independent counts in one digit gives \(\mathbb E e(xW_i)=\exp(-\mu(1-\cos(2\pi x))/2)\).
With \(f(x)=1-\cos(2\pi x)\) we conclude
\[
 |\mathbb E e(\ell s_j)|
 \le 2\pi(\epsilon+\sigma_\eta)
      +\exp\left(-\frac{\mu}{2}\sum_{v=0}^{m-1}f(|u_q|e^{\mu v})\right)
      +2\sqrt{\mathcal J_j}.                                           \tag{15}
\]
The interval starts at the same coefficient magnitude for every retained observation.

<a id="averaging"></a>
## Averaging the information and taking the limits

Expand the information by the chain rule from the last digit to the first.
For a retained \(j\),
\[
 \mathcal J_j=\sum_{i=a_j}^{b_j}
                 I(W_i;Z\mid W_{[i+1,N-1]}).
\]
Each index belongs to at most \(m\) of the intervals, because the left endpoint increases by one with \(j\).
Consequently
\[
 \sum_{j\ {\rm retained}}\mathcal J_j
   \le m I(W_{I_N};Z)
   \le m\big(I(W_{I_N};C_{I_N})+H(K)\big).                            \tag{16}
\]
The left side of (15) is independent of \(j\) by stationarity.
Average over the \(n_N\) retained indices and use Cauchy–Schwarz and (16) for the square roots.
Send \(N\to\infty\) before \(\epsilon\downarrow0\).
The endpoint entropy divided by \(n_N\) tends to zero at each fixed mesh, giving
\[
 |\mathbb E e(\ell s_0)|
 \le 2\pi\sigma_\eta+
     \exp\left(-\frac{\mu}{2}\sum_{v=0}^{m-1}f(|u_q|e^{\mu v})\right)
       +2\sqrt{m\,\mathcal I(W;C)} .
\]
Now \(2\pi\sigma_\eta\to\pi\eta\) by (14).
The logarithm of \(|u_q|/\eta\) lies in \([0,\mu)\), so the sum multiplied by \(\mu\) is a Riemann sum for \(f(\eta e^x)\) on \([0,\log(M/\eta)]\) with a sample in each interval of length \(\mu\) and terminal overshoot at most \(\mu\).
Uniform continuity on a fixed enlarged compact interval makes the error uniform in \(q\) and hence in \(\ell\).
The substitution \(y=\eta e^x\) gives the integral in (3).
The length limit has already removed the dependence on the row through the endpoint mesh and interval displacement.
This proves (3).

If \(\mathcal I(W;C)=o(\mu)\), then \(m\mathcal I(W;C)\to0\) for each fixed \(\eta,M\).
The integral in (3) diverges as \(M\to\infty\), since \(f\ge1\) on \([n+1/4,n+3/4]\) for every positive integer \(n\).
Let \(M\to\infty\) and then \(\eta\downarrow0\) to obtain the asserted vanishing.

<a id="scope"></a>
## Scope of the obstruction

For shrinking Salem inputs the conclusion applies whenever the conditional entropy rate \(h(C\mid\mathcal M)\) in (7) for either independent disclosure is \(o(\mu)\).
It also applies to correlated choices of representatives or other constructions whenever the resulting stationary lift satisfies (1) with \(A=1\) and the ordinary information rate is \(o(\mu)\).
The proof uses the actual state and keeps all hyperbolic effects of the correction.
It does not give the same direct calculation for several contracting roots, or rule out every comparison at information rate comparable to \(\mu\).
No existence of shrinking Salem inputs or resolution of the unrestricted Lehmer problem follows.

## Assessment history

### Decision separate-disclosures

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:39 |
| status | proved |
| reason | I accept the proof after R2270. The information estimate counts all correction digits and allows either independent disclosure. Disclosing both sets of boundary variables can reveal the input. The direct bound uses a single real contracting root and keeps the whole response. I corrected the comparison link to the location of the variation bound after (10) in C926 v55. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C319 v6](#statement) | The mutual information comparison, translated boundary construction and direct estimate for Salem inputs. |
| argument | [Conditioning](#information) | Costs for independent side observations. |
| argument | [Pressure](#pressure) | The two finite records and the full correction information. |
| argument | [Real coordinates](#state) | The state and neutral projections. |
| argument | [Representatives](#representatives) | Forward and reverse transitions for translated cubes. |
| argument | [Separate disclosures](#saving) | The information saving for one sequence. |
| argument | [Joint disclosure](#joint) | Leakage from revealing both sequences. |
| argument | [Contracting line](#salem) | A geometric progression and the boundary records. |
| argument | [One interval](#comparison) | Relative entropy and the conditional input law. |
| argument | [All intervals](#averaging) | The information chain rule and uniformity. |
| argument | [Limits](#scope) | The domain of the direct estimate. |
| dependency | [C933 v76](Yin_C_G0933_v76.md#masked) | Finite entropy rules. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#input) | Independent residue entropy. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#separation) | Pressure from two ends. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#state) | The companion basis. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#boundary) | Original transition. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#rate) | Block entropy. |
| dependency | [C319 v3](Yin_C_G0319_v3.md#test) | Stationary character comparison. |
| dependency | [C933 v136](Yin_C_G0933_v136.md#statement) | Uniform pressure bound. |
| support | [Wu20](../audits/literature/Wu20/readme.md#edition) | Attribution of the variation bound. |
| support | [C926 v55](Yin_C_G0926_v55.md#reciprocity) | The local variation comparison after (10). |
| support | [EH14](../audits/literature/EH14/readme.md#hellinger) | Attribution for the finite distance comparison. |
| review | [R2270](../audits/reviews/Yin_R_G2270_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-separate-disclosures)
