---
author: Yin
---

# Information in second differences of translated integer minimizers

<a id="statement"></a>
## Recovery with and without the direction

Use the [unit and powers of v4](Yin_C_G0927_v4.md#statement).
Thus \(\alpha\) is an algebraic unit of degree \(d\) with \(\deg(\alpha^a)=d\) for every positive integer \(a\).
Write \(P_a\) for the monic minimum of \(\alpha^a\) and assume \(\mu=m(P_1)>0\) in the [total logarithmic normalization](../tasks/Yin_T_G0002_v1.md#contract).
For a nonempty finite set \(A\) of positive integers and a positive integer \(b\notin A\), put
\[
 H=(X-1)\prod_{a\in A}P_a,\quad P=P_b,\quad Q=HP,\quad
 D=\deg H,\quad s=\deg Q,\quad
 \sigma=m(H)=\mu\sum_{a\in A}a,\quad \nu=m(P)=b\mu .
\]
The complete conjugate lists give these measures and distinguish the factors.
Use the [recurrence tori](Yin_C_G0927_v1.md#torus) \(X_U=\ker U(S)\) on bilateral sequences in \(\mathbb T=\mathbb R/\mathbb Z\), with \((Sx)_j=x_{j+1}\) and \(e(t)=\exp(2\pi it)\).
All logarithms are natural.

Take independent Haar points \(Y,Z\) of \(X_P\).
For \(N>D\) use the same measurable choice \(x_N(y)\in X_H\) of a minimizer of
\[
       N^{-1}\sum_{0\le j<N}\|y_j+x_j\|_{\mathbb T}^2
\]
at all \(y_i=Y+iZ\), where the norm denotes distance to the nearest integer.
Put \(r_i=y_i+x_N(y_i)\in X_Q\).
Use the [integer lifts and Gram classes](Yin_C_G0927_v4.md#gram) with \(T=T_H\) the matrix of the \(N-D\) shifts of the coefficients of \(H\) in ascending order, \(G=TT^t\) and \(\Gamma_N=\mathbb Z^{N-D}/G\mathbb Z^{N-D}\).
For separate measurable real lifts of \(Y,Z\) on the window use \(\widetilde Y+i\widetilde Z\) and the corresponding minimizing integer vector \(n_i\).
For \(m\ge3\) define
\[
 \begin{split}
 D_i&=[n_i-n_0],\qquad \mathbf D=(D_i)_{0\le i<m},\\
 C_i&=[n_{i+2}-2n_{i+1}+n_i],\qquad
 \mathbf C=(C_i)_{0\le i<m-2},\\
 w_i&=r_{i+2}-2r_{i+1}+r_i\in X_H .
 \end{split}                                                     \tag{1}
\]
Denote Shannon entropy in nats by \(\mathcal H\).
Conditional entropy of finite data given \(Z\) averages the entropy of the law obtained by integrating over \(Y\) with \(Z\) fixed.

The candidate bounds are
\[
 \boxed{\begin{aligned}
 \lim_{m\to\infty}\liminf_{N\to\infty}N^{-1}\mathcal H(\mathbf C)&\ge 2\nu,\\
 \lim_{m\to\infty}\liminf_{N\to\infty}N^{-1}\mathcal H(\mathbf C\mid Z)&\ge \nu,\\
 \lim_{m\to\infty}\liminf_{N\to\infty}N^{-1}\mathcal H(\mathbf C\mid Z,D_1)&\ge \nu-2\sigma .
 \end{aligned}}                                                 \tag{2}
\]
The limits in \(m\) exist by inclusion of prefixes, allowing infinity.
The middle bound also holds for \(\mathbf D\), which determines \(\mathbf C\).
In particular it implies the proposed supremum over \(m\ge2\) for \(\mathbf D\).

Here is a stronger assertion for the first two bounds.
Let a finite message determine approximations to all \(w_{i,j}\), \(0\le i<m-2,\ 0\le j<N\), to circle error at most \(m^{-3}\).
In the conditional case the decoder may also use \(Z\).
For \(h=2\) without side information and \(h=1\) with \(Z\), a list of at most \(\exp((h\nu-\tau)N)\) messages has probability tending to zero of containing the true message, for every \(\tau>0\).
The list may use the stated side information.
Convergence means that the limit in \(m\) of the upper limit in \(N\) is zero, uniformly in those lists.
The same conclusion holds for lists of possible arrays of approximations, with success meaning that some array attains the stated accuracy.
The input is fixed throughout both limits.

**Provenance.**
Yin's research delegate developed this candidate project deduction on 2026-12-13 UTC for the [translation question in S6](../strategies/Yin_S_G0006.md#translated-minimizers).
The algebraic agent-S delegate proposed recovery given \(Z,\mathbf D\) by averaging along one direction and paying for \(D_1\) to pass to second differences.
The conceptual inspiration reported there is Sheng Yin's [A455, equations (15)–(16)](https://github.com/vtejdn/yin-math-research/blob/82ef391448f4d159cbd53e4298fb36c4531dddfd/mathematics/claims/Yin_C_A0455_v1.md#a-further-phase-estimate).
No statement or review from that repository is a premise.
The argument below recovers a short list for the unknown linear phase as well, so it can count both Haar inputs directly from second differences.

<a id="gram"></a>
## What the classes determine

Put \(L=T^tG^{-1}\).
By [v2, integer minimization](Yin_C_G0927_v2.md#lifting) and [v4, Gram classes](Yin_C_G0927_v4.md#gram), the centered real residual on the window is
\[
                    z_i=L\big(T(\widetilde Y+i\widetilde Z)+n_i\big).
\]
Indeed every centered choice for an optimal correction must be orthogonal to \(\ker T\) by least squares.
No coordinate can be a half-integer modulo one, since changing its representative by one at such a tie would give two centered choices whose difference is not orthogonal to the constant vector in \(\ker T\).
A measurable rule exists by minimizing over the countable lattice with a fixed enumeration for ties on a fixed section of the torus.
Changing the lift by an integer vector \(u\) subtracts \(Tu\) from the corresponding \(n\).

The map \(\iota_N([v])=Lv\bmod1\) is injective, since \(LG=T^t\) and the last \(N-D\) columns of \(T\) are unimodular.
Its image satisfies \(T\iota_N([v])=0\bmod1\), hence extends uniquely to \(X_H\).
On the window
\[
 r_i-r_0=iLT\widetilde Z+\iota_N(D_i)\pmod1,\qquad
 w_i=\iota_N(C_i).
\]
Thus \(\mathbf C\) is independent of the choice of lifts in (1).
The first identity also verifies directly the observation proposed for \(\mathbf D\).

<a id="bias"></a>
## Fourier coefficients on long blocks

Write \(\Delta_N\) for the expected minimum, including lengths \(N\le D\).
The [superadditivity proof in v2](Yin_C_G0927_v2.md#distortion) uses stationarity and restriction of corrections, so \(\Delta_N\to\Delta=\sup_N\Delta_N\) here.
There is a fixed \(\delta>0\) with \(\Delta\le1/12-\delta\).
For the [small-measure powers](Yin_C_G0927_v3.md#statement) take \(\delta=c_*\sigma\) by [v3, (A)](Yin_C_G0927_v3.md#correction).

For general \(A\) the following variation of the same finite product suffices.
Take a root \(\lambda\) of \(H\) outside the unit circle and a positive integer \(a\) with \(|\lambda|^a\ge2\).
Use \(I=\{j<N:a\mid j,\ j\ge0\}\).
The largest term dominates all preceding terms in any nonempty signed sum of \(\lambda^j\) on \(I\).
Consequently \(\prod_{j\in I}(1+t\Re e(y_j+x_j))\) is a probability density on \(X_H\) for \(0<t\le1\) by character integration.
In the mean of \(e(y_j+x_j)\) the formal cancellation contributes \(t/2\) for \(j\in I\).
Every other surviving term uses at least three factors.
Indeed the corresponding nonzero multiple of \(H\) has balanced coefficients by \(H(1)=0\), and a difference of two distinct powers cannot vanish at \(\lambda\).
The total absolute contribution of these other terms is at most \(t^3\), since at \(t=1,y=0\) the sum of all surviving weights is an integral of a character against a probability density.
Thus the expected average real part is at least \(t/(2a)-t^3>0\) for small fixed \(t\).
Adding a common phase with density \(1+\Re e(u)\) gives the asserted saving by the [last integral in v3](Yin_C_G0927_v3.md#correction).

Set \(c_{j,\ell}=\mathbb E e(\ell r_{0,j})\), depending on the input, rule and \(N\).
Partition the window into full blocks of length \(B>D\) and a remainder.
Call a full block good if its expected cost under the global rule is at most \(1/12-\delta/2\).
Each full block has expected cost at least \(\Delta_B\), and each bad block exceeds that minimum in expectation by at least \(\delta/2\).
Thus the upper limit in \(N\) of the fraction of coordinates in bad blocks is at most \(2(\Delta-\Delta_B)/\delta\), tending to zero as \(B\to\infty\).

Choose \(l_0\) with \(\sum_{\ell>l_0}1/(\pi^2\ell^2)<\delta/8\) and put \(\eta=\delta/8\).
For every sufficiently large \(B\), each good block has more than \(K_Q\) positions with \(|c_{j,\ell}|\ge\eta\) for some \(1\le\ell\le l_0\), where \(K_Q\) is from [v2, spanning](Yin_C_G0927_v2.md#span).
Otherwise the [squared-distance series](Yin_C_G0927_v2.md#distortion) bounds the saving by \(\delta/8+\eta+K_Q/B<\delta/2\), since the absolute coefficient sum is less than one.
The spanning proof applies because \(Q\) is monic with unit endpoints and every positive power of its roots remains pairwise distinct, by the [power separation in v4](Yin_C_G0927_v4.md#orders).
Choose deterministically \(s\) such positions with independent columns \(X^{j-j_0}\bmod Q\), where \(j_0\) is the block start, and one qualifying harmonic at each.
These choices use the law, independently of the realized inputs.

<a id="recovery"></a>
## A bounded list for two phases

The points \(y_i,y_{i'}\) for distinct indices are independent Haar points.
On the free initial coordinates the map from \((Y,Z)\) to the pair is integral with nonzero determinant, hence surjective by real inversion and Haar preserving by translation.
The same rule at each point therefore gives pairwise independent, identically distributed residuals.
At a chosen position and harmonic write
\[
 a_i=\ell r_{i,j},\qquad \theta=a_1-a_0,\qquad c=c_{j,\ell}.
\]
For every integer \(1\le u\le m\),
\[
             \mathbb E\left|u^{-1}\sum_{i<u}e(a_i)-c\right|^2
                         =(1-|c|^2)/u.                           \tag{3}
\]
In particular with \(\mathbf D,Z\) the mean of the observed \(e(a_i-a_0)\) estimates \(ce(-a_0)\) with the same squared error, without assuming independence conditional on \(Z\).

From approximations to \(w\) one can instead compute numbers \(f_i\) of modulus one with
\[
              |f_i-e(a_i-a_0-i\theta)|\le \pi l_0/m .
\]
Indeed sum the approximate \(\ell w_{t,j}\) with weights \(i-1-t\) for \(0\le t\le i-2\), then apply \(e\).
The sum of the weights is \(i(i-1)/2\).
Put \(M=\lceil16\pi m/\eta\rceil\) and retain those \(v\in\{0,1/M,\ldots,(M-1)/M\}\) for which
\[
                  |F(v)|=\left|m^{-1}\sum_{i<m} f_i e(iv)\right|
                                    \ge\eta/2 .
\]
Expanding the squares and summing the geometric series gives \(\sum_v|F(v)|^2=M/m\) over the whole grid.
Hence at most \(J=\lceil4(16\pi/\eta+1)/\eta^2\rceil\) choices survive.
Whenever the mean in (3) at \(u=m\) differs from \(c\) by at most \(\eta/4\), the grid point nearest \(\theta\) survives for all sufficiently large \(m\).
The approximation and grid errors together are at most \(\pi l_0/m+2\pi m/M\).

Now take \(u=\lfloor\sqrt m\rfloor\).
For each retained \(v\), form
\[
                         c^{-1}u^{-1}\sum_{i<u}f_i e(iv).
\]
For the nearest grid point this differs from \(e(-a_0)\) by at most
\[
 \eta^{-1}\left(\left|u^{-1}\sum_{i<u}e(a_i)-c\right|
                       +\pi l_0/m+2\pi u/M\right).
\]
Take the nearest unit complex number, using a fixed choice at zero, and recover the corresponding candidate for \(a_0\) on the circle.
Use \(v\) as candidate for \(\theta\).
For every fixed tolerance the list contains a pair within that tolerance of \((a_0,\theta)\) except on an event of probability tending to zero with \(m\), uniformly in \(N\) and the chosen position.
This follows from (3) at both lengths and the fact that unit complex numbers at chordal distance tending to zero have circle arguments at distance tending to zero.
The exceptional event uses just the two true means, so the assertion holds simultaneously for every admissible approximation of the observed array.
The shorter average allows arbitrary fixed accuracy with \(J\) independent of that accuracy.

<a id="blocks"></a>
## From local lists to one common multiple

In a good block, make an \(s\times s\) integer matrix \(U\) with rows the transposes of the chosen columns multiplied by their chosen harmonics.
The exact lists of readings \(a_0,\theta\) at those positions equal \(U\) times the initial \(s\) coordinates there of \(r_0,r_1-r_0\), respectively, on the torus.
For fixed \(B\) take \(L_B\ge1\) divisible by all nonzero absolute determinants of these matrices for the possible offsets and harmonics.
There are finitely many, independently of \(N\).
Then \(L_BU^{-1}\) is integral.
Use this matrix, extend by \(Q\) through the block and apply \(H(S)\) at the first \(B-D\) positions.
This gives a list of at most \(J^s\) pairs of approximations to
\[
                       L_B H(S)Y,\qquad L_B H(S)Z .              \tag{4}
\]
Indeed \(H(S)\) kills both \(x_N(y_0)\) and \(x_N(y_1)-x_N(y_0)\).
All maps after the list selection are among finitely many integer matrices at fixed \(B\), so a sufficiently small fixed tolerance for the \(s\) pairs gives any prescribed error \(\epsilon>0\) throughout these \(B-D\) positions.
By a union bound the expected fraction of positions lost to failures of the two means on good blocks tends to zero as \(m\to\infty\), uniformly in \(N\) at fixed \(B,\epsilon\).
Counting also the bad blocks, the remainder and \(D\) end positions per block costs in upper limiting expected fraction at most
\[
                   2(\Delta-\Delta_B)/\delta + D/B
\]
after taking the limits in \(N\) and \(m\).
The two points in (4) are independent Haar on \(X_P\).
In fact \(H(S)\) is surjective there by [v2, distribution of the target](Yin_C_G0927_v2.md#lifting) since \(P,H\) are coprime, and multiplication by \(L_B\) is surjective as well.
The first point remains Haar given \(Z\).

<a id="volume"></a>
## Counting words at a fixed resolution

Choose an integer \(q>\max(2,\sum_j|p_j|)\), writing \(P=\sum_j p_jX^j\).
Partition the circle into \(q\) equal half-open intervals.
For \(N\ge d\) every prescribed length \(N\) word for a Haar point of \(X_P\) has probability at most \(K e^{-\nu N}\), with \(K\) depending on \(P,q\).
Indeed subtract a point in the word from all others, using real differences in the same intervals.
The differences have modulus at most \(1/q\), so the recurrence readings are integers of modulus less than one.
They vanish over the reals.
The first and last \(d\) real coordinates are bounded, and the latter vector is the \((N-d)\)-th shift of the former.
In fixed real eigenvalue and conjugate-pair coordinates for the shift, each initial block for a root \(\beta\) is therefore bounded by a constant times \(\max(1,|\beta|)^{-(N-d)}\).
The shift is diagonalizable since \(P\) is squarefree.
Taking volume in the free initial coordinates counts a complex pair twice and gives the bound, including roots on the unit circle.
This uses the reverse volume estimate to the [observation cover in v1](Yin_C_G0927_v1.md#weights).
For both points together the bound is \(K^2 e^{-2\nu N}\), and for the first given \(Z\) it is \(K e^{-\nu N}\).

Quantize the candidate lists in (4) at this resolution, filling missing positions arbitrarily and using a dummy list if necessary.
In addition to the losses just counted, a correct approximation can give a wrong symbol only within \(\epsilon\) of an interval endpoint.
The expected fraction of such positions for either of the \(h\) points is at most \(2hq\epsilon\) by their uniform marginals and a union bound.
These failure bounds apply to the true inputs, independently of how the approximating array is selected.

Fix \(0<\rho<1/2\).
For each array, allowing \(\rho N\) erroneous positions gives at most
\[
   (J^s)^{\lfloor N/B\rfloor}
   \exp\big(N(\mathcal H_2(\rho)+h\rho\log q)\big)
\]
possible words of \(h\)-tuples, with \(\mathcal H_2(t)=-t\log t-(1-t)\log(1-t)\).
Indeed the number of error sets is at most \(\exp(N\mathcal H_2(\rho))\) by summing their probabilities under independent flags of parameter \(\rho\), and each error has at most \(q^h\) choices.
Choose \(\rho\) small and then \(B\) large so that the total exponent per coordinate here is below \(\tau/2\).
For any list in the statement, summing the word bounds over the list costs at most \(K^h e^{-\tau N/2}\), conditionally on the side information when present.
The probability that the fraction of failures exceeds \(\rho\) has upper limit, first in \(N\) then in \(m\), bounded by
\[
         \rho^{-1}\big(2(\Delta-\Delta_B)/\delta+D/B+2hq\epsilon\big).
\]
This follows by the first moment bound, averaged over both inputs also in the conditional case.
At fixed \(\rho\) the last display can be made arbitrarily small by choosing \(B\) large and \(\epsilon\) small before the limits.
This proves the list assertion.

<a id="entropy"></a>
## Entropy and the first step

Messages of conditional probability at least \(\exp(-(h\nu-\tau)N)\) form an allowed list for each value of the side information.
The expected negative log probability of the realized message, conditional on that information, is thus at least \((h\nu-\tau)N\) times the probability of missing the list for \(0<\tau<h\nu\).
Use the list assertion and let \(\tau\) decrease to zero.
Taking the message \(\mathbf C\) gives the first two bounds of (2) by [the Gram identity](#gram).

The [orbit Gram determinant, parts A and B](Yin_C_G0209_v1.md#statement) for the monic squarefree \(H\) identifies \(\det G\) and gives
\[
                       N^{-1}\log|\Gamma_N|\longrightarrow2\sigma.
\]
Here the index is the volume of the parallelepiped of the integral basis \(G\), and the [limiting calculation](Yin_C_G0209_v1.md#fixed-input-limiting-consequence) fixes \(H\).
Since \(D_0=0\), successive additions recover all of \(\mathbf D\) from \(D_1,\mathbf C\).
The entropy chain rule therefore gives
\[
       \mathcal H(\mathbf C\mid Z,D_1)
       =\mathcal H(\mathbf D\mid Z)-\mathcal H(D_1\mid Z)
       \ge\mathcal H(\mathbf C\mid Z)-\log|\Gamma_N|.
\]
This proves the last bound.
Likewise a list given \(Z,D_1\) can be combined over all first steps, so lists of size at most \(\exp((\nu-2\sigma-\tau)N)\) given these data have vanishing success probability.

The argument gives no input-independent bound on the number of translates needed to approach these rates.
In particular the block length, interpolation coefficients and threshold in the shorter average may all depend on the input.
These information requirements alone give neither alternative of the [unrestricted contract](../tasks/Yin_T_G0002_v1.md#contract).

## Assessment history

### Decision second-difference-information

| Field | Value |
| --- | --- |
| date | 2026-12-13T13:17 |
| status | proved |
| reason | The second differences retain the rates in the two-stage limit at each fixed input. Conditional list probabilities are averaged over the conditioning inputs. No translate threshold uniform in the input has been shown. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Entropy and lists](#statement) | Full statement with fixed-input quantifiers, two Haar inputs and three entropy lower bounds. |
| argument | [Gram classes](#gram) | Definitions and identities for prescribed lifts. |
| argument | [Bias](#bias) | Distortion control for the residuals. |
| argument | [Recovery](#recovery) | Finite lists of possible phases at observed coordinates. |
| argument | [Blocks](#blocks) | Common translates and error sets. |
| argument | [Volume](#volume) | Haar probability of the fitted lists. |
| argument | [Entropy](#entropy) | List and averaged conditional bounds. |
| dependency | [Tori](Yin_C_G0927_v1.md#torus) | Bilateral recurrence conventions. |
| dependency | [Observation volume](Yin_C_G0927_v1.md#weights) | Direction of the comparison for counting words. |
| dependency | [Contracting product](Yin_C_G0927_v1.md#density) | Gaussian entropy gain and shattering used in v3. |
| dependency | [Lifts](Yin_C_G0927_v2.md#lifting) | Integer lifts in the actual window. |
| dependency | [Spanning](Yin_C_G0927_v2.md#span) | Point and window approximation. |
| dependency | [Distortion](Yin_C_G0927_v2.md#distortion) | Minimization comparison. |
| dependency | [Fourier bound](Yin_C_G0927_v3.md#statement) | Available bias. |
| dependency | [Correction](Yin_C_G0927_v3.md#correction) | Balanced product and common shift giving the Fourier bias. |
| dependency | [Input](Yin_C_G0927_v4.md#statement) | Powers of the same unit. |
| dependency | [Gram quotient](Yin_C_G0927_v4.md#gram) | Identification of classes and projected minimizers. |
| dependency | [Powers](Yin_C_G0927_v4.md#orders) | Separation of the powers for the spanning argument. |
| dependency | [Gram determinant](Yin_C_G0209_v1.md#statement) | Parts A and B identifying the order and rate of the quotient. |
| dependency | [Gram proof](Yin_C_G0209_v1.md#argument) | Kernel and determinant for the window. |
| dependency | [Finite sections](../audits/literature/Den09/Yin_U002.md#finite-section-determinant) | Nonnegative symbol with isolated zeros through C209. |
| dependency | [Gaussian entropy](../audits/literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Lemma 9 for the v1 density bound used through v3. |
| dependency | [Last index](../audits/literature/PS91/Yin_U001.md#ps91-u001) | Normalization in the spanning proof. |
| dependency | [Fixed-input limit](Yin_C_G0209_v1.md#fixed-input-limiting-consequence) | Volume exponent at large windows. |
| support | [Agent-S suggestion](../strategies/Yin_S_G0006.md#translated-minimizers) | Origin of the translated test. |
| review | [R1766](../audits/reviews/Yin_R_G1766_v1.md#finding) | Independent full proof, conditional scope and order of limits. |

## Current assessment

[Selected decision](#decision-second-difference-information)
