---
author: Yin
---

# Sparse stationary corrections and the cost of a biased character

<a id="origin"></a>
## Question and method

I developed this proof for Sheng Yin on 27 December 2026 UTC under the [individual Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract), its [active decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S30](../strategies/Yin_S_G0030.md#mechanism) is whether a small entropy rate for corrections to independent impulses is compatible with a visible bias in a stationary torus character.
The obstruction for [uncorrected independent impulses](Yin_C_G0319_v1.md#statement) concerns the neutral directions.
Here we build a stationary real solution using only a few integer corrections per block, even with neutral directions.
The boundary state is the sum of two uniform vectors, one in the coordinates of the next boundary.
This gives a construction in both time directions and an explicit formula to test for bias.
A separate pressure argument measures how much bias any stationary correction can retain.

<a id="statement"></a>
## The assertions

Use the forward shift \((Sx)_j=x_{j+1}\) on bilateral sequences.
Let \(P\in\mathbb Z[X]\) be monic irreducible of degree \(d\), with \(|P(0)|=1\) and [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\(\mu=\sum_{P(\alpha)=0}\log^+|\alpha|>0\).
It has simple roots and no root of unity among them.
Write \(e(t)=\exp(2\pi i t)\), use natural logarithms and take Shannon entropy \(H\) in nats.
For a stationary integer process \(C\) with \(\mathbb E|C_0|<\infty\), write \(h(C)=\lim_{N\to\infty} H(C_{[0,N-1]})/N\).
The one-coordinate entropy is finite by comparison with weights proportional to \(\exp(-|k|)\) on the integers.
Subadditivity and stationarity give the limit, equal to the infimum, by dividing into blocks of each fixed length and a remainder.
For countable laws with finite entropy the [weight bound](Yin_C_G0933_v152.md#image) and the [entropy rules](Yin_C_G0933_v76.md#masked) follow by finite truncation, as in the [rounding argument](Yin_C_G0933_v157.md#rounding).

Let \(W_j\) be independent differences of independent Poisson variables of mean \(\mu/4\) each.
Suppose \(A\in\mathbb Z[X]\) is not divisible by \(P\) and
\[
                        P(S)Y=A(S)W+C                              \tag{1}
\]
holds almost surely for jointly stationary processes with \(Y\) real, \(\mathbb E|Y_0|<\infty\), and \(C\) integer.
Then \(C_0\) is integrable by (1).
The corrections may depend on the input and additional randomness.

For the ascending coefficient columns \(v_j\) of \(X^j\bmod P\), put
\[
 Z_N(t)=\int_{\mathbb T^d}\exp\left(t\sum_{j=0}^{N-1}
                  \cos(2\pi v_j^{\mathsf T}z)\right)dz,\qquad
 p_P(t)=\sup_{N\ge1}N^{-1}\log Z_N(t),
\]
using \(\mathbb T=\mathbb R/\mathbb Z\) and normalized Haar measure.

**Character bound.**
For every \(t>0\),
\[
 t\sup_{\substack{B\in\mathbb Z[X]\\ P\nmid B}}
       \big|\mathbb E e((B(S)Y)_0)\big|
                  \ \le\ h(C)+p_P(\mu)+p_P(t).                       \tag{2}
\]
In particular along any shrinking sequence \(\mu\to0^+\),
\[
               \sup_{P\nmid B}\big|\mathbb E e((B(S)Y)_0)\big|
                               \le h(C)/\mu+o(1)                      \tag{3}
\]
by the [one-frequency pressure theorem](Yin_C_G0933_v136.md#statement) at \(t=\mu\).
There is no bound on the degrees or coefficients of \(A,B\), or a uniform bound assumed on the moment of \(Y_0\).
The limit in the entropy rate is taken at each fixed input first.

**Construction.**
For \(A=1\), let \(r\) be the number of roots of \(P\) on the unit circle.
For every \(L>r\) there is a jointly stationary realization of (1) with corrections confined to \(r\) consecutive positions per block of length \(L\), with a uniform random choice of the block origin.
For fixed \(P\) it has
\[
                      h(C)=O_P(\log(2L)/L).                          \tag{4}
\]
For \(r=0\) there is no correction.
In particular the entropy rate alone can be made arbitrarily small at each input.
The construction gives a [finite block test for a character](#test), including its losses from the correction and the hyperbolic directions.
It does not ensure the simultaneous bias that would contradict (3).

<a id="input"></a>
## Information from the independent steps

Fix \(B\) not divisible by \(P\).
Replace \(Y,A,C\) in (1) by \(B(S)Y,BA,B(S)C\).
Irreducibility gives \(P\nmid BA\), the new lift is integrable and the new correction has entropy rate at most the old one.
Indeed a length \(N\) block of the new correction is determined by \(N+\deg B\) entries of the original correction.
It suffices to prove (2) for the observation \(Y_0\) after this change.
We keep the names \(Y,A,C\).

Write \(a=\deg A\), let \(N\ge1\), \(m=N+a\), \(I=[0,N-1]\) and \(J=[-a,N-1]\), using integer intervals.
For \(U=P(S)Y\) put
\[
           R_J=\sum_{j\in J}U_j X^{-j}\pmod P
                   \quad\text{in }\mathbb Z[X,X^{-1}]/(P).
\]
The indeterminate is a unit already in \(\mathbb Z[X]/(P)\) because \(P(0)=\pm1\).
Then
\[
          H(R_J)+H(C_J)\ \ge\ N\mu-\log Z_N(\mu).                   \tag{5}
\]
To see this, condition on the finitely many \(W\)'s outside \(I\) that enter \((A(S)W)_J\).
After subtracting their known contributions and the correction, the residue is the product of \(A\) and \(\sum_{j\in I} W_j X^{-j}\) modulo \(P\).
Every term from \(I\) lies in \(J\).
Multiplication by \(A\) is injective there, by irreducibility and monic division.
By independence the input residue has the same entropy with and without this conditioning.
Multiplication by \(X^{N-1}\) and reversal of the independent list show it has the law, up to a bijection, of the residue with exponents \(0,\ldots,N-1\).
The probability that two independent copies agree is
\(\exp(-N\mu)Z_N(\mu)\), by [the collision calculation of C933 v148, (9)](Yin_C_G0933_v148.md#averaging).
In fact the character of one digit has expectation \(\exp((\mu/2)(\cos(2\pi s)-1))\) at frequency \(s\), and integrating the product of the squared moduli at \(s=v_j^{\mathsf T}z\) tests equality.
The entropy is at least the negative logarithm of this probability by Jensen's inequality for \(-\log\) applied to the mass of the realized atom.
This proves (5) by subadditivity and decrease under conditioning.
All the input blocks have finite entropy by their finite first moments.

<a id="separation"></a>
## An upper bound from two ends of a lift

For a fixed phase \(\theta\in\mathbb R\) use the sum
\[
          D_m(z)=\sum_{j=0}^{m-1}\cos(2\pi(v_j^{\mathsf T}z-\theta)).
\]
Let \(z\) denote the initial \(d\) entries of \(Y\) starting at \(-a\), reduced modulo one.
Since \(P(S)Y\) is integral, \(v_j^{\mathsf T}z=Y_{-a+j}\bmod1\).
Let \(K\) be the vector of the floors of \(2Y_i\) at the first and last \(d\) positions of \([-a,N+d-1]\).
Its entropy is bounded in \(N\) at fixed \(P,Y\), by subadditivity and the first moment.
We prove
\[
          H(R_J,K)+t\mathbb E D_m(z)
                   \le m\mu+\log Z_m(t)+O_{P,Y,t}(\log(2m)).        \tag{6}
\]

Here are the changes to the [end separation in C933 v148](Yin_C_G0933_v148.md#separation).
Let \(G=\sum_{j=0}^{m+d-1}v_jv_j^{\mathsf T}\), \(\rho=1/16\) and \(V=\{s\in\mathbb R^d:s^{\mathsf T}Gs\le\rho^2\}\).
It projects injectively to the torus since \(G\ge I_d\).
For a fixed end record, translates \(z+V\) from two realizations with different residues are disjoint.
Indeed if they intersect, a real solution \(h\) of \(P(S)h=0\) with initial vector the difference of the two offsets in the appropriate order satisfies
\[
        h_i=Y_i-Y'_i\bmod1,\qquad |h_i|\le2\rho
                         \quad(-a\le i\le N+d-1).
\]
Then the integral sequence \(b_i=Y_i-Y'_i-h_i\) on this interval vanishes at its first and last \(d\) positions by the equal end records.
Extend \(b\) by zero.
On \(J\) we have \(P(S)b=U-U'\), while outside \(J\) the left side vanishes by the zero ends.
Thus the difference of the Laurent sums defining the residues equals \(P(X)\sum_i b_i X^{-i}\), a contradiction.

By the [volume calculation of C933 v148](Yin_C_G0933_v148.md#volume) for \(m+d\) rows,
\[
           \operatorname{vol}(V)\ge
          (8\sqrt d)^{-d}(m+d)^{-d/2}\exp(-(m+d)\mu).
\]
It uses the nonzero integral discriminant of the simple roots of \(P\).
For \(s\in V\) the sum of the two costs \(D_m(z\pm s)\) is at least \(2D_m(z)-4\pi^2\rho^2\), by the addition formula.
Therefore the integral of \(\exp(t D_m)\) on \(z+V\) is at least \(\operatorname{vol}(V)\exp(t D_m(z)-2\pi^2 t\rho^2)\).
Its integral on the full torus is at most \(Z_m(t)\).
Indeed expand each exponential using the power series in the two characters with coefficients \(t/2\).
The series is absolutely convergent and the shift by \(\theta\) multiplies the terms remaining after integration by scalars of modulus one.
Dropping the phases gives the claimed bound.

At fixed end record \(k\) of positive probability, choose one realization for each occurring residue with \(D_m(z)\) arbitrarily close to or above its mean conditional on that residue and \(k\).
For any finite set of these residues, disjointness and the last integral comparison bound the sum of the exponentials of \(t\) times the conditional means by
\[
                        Z_m(t)e^{2\pi^2 t\rho^2}/\operatorname{vol}(V),
\]
on letting the approximation errors tend to zero.
Hence the bound holds for the whole sum.
Using these exponentials as weights gives an upper bound by the logarithm of the last display for \(H(R_J\mid K=k)+t\mathbb E[D_m(z)\mid K=k]\).
Average and add \(H(K)\) to obtain (6).

Combining (5) and (6), dividing by \(N\) and sending \(N\) to infinity gives
\[
            t\Re\big(e(-\theta)\mathbb E e(Y_0)\big)
                            \le h(C)+p_P(\mu)+p_P(t)
\]
by stationarity and \(m/N\to1\).
Choosing the phase proves (2).

<a id="state"></a>
## Companion coordinates for the construction

Write \(P(X)=X^d+\sum_{j=0}^{d-1}p_j X^j\).
Let \(T\) act on real columns by
\[
        T(y_0,\ldots,y_{d-1})^{\mathsf T}
              =(y_1,\ldots,y_{d-1},-\textstyle\sum_j p_j y_j)^{\mathsf T}
\]
and put \(b=(0,\ldots,0,1)^{\mathsf T}\).
A bilateral state process \(s_j\) with
\[
                        s_{j+1}=Ts_j+bU_j                              \tag{7}
\]
has \(s_j=(Y_j,\ldots,Y_{j+d-1})^{\mathsf T}\) for its first coordinate process \(Y\), with \(P(S)Y=U\).
The matrix is integral and invertible over the integers.
For each root \(\alpha\), the vector \((1,\alpha,\ldots,\alpha^{d-1})^{\mathsf T}\) has eigenvalue \(\alpha\).
These vectors form a basis over \(\mathbb C\).
Group the eigenvectors with conjugates to obtain real invariant spaces \(E_-,E_0,E_+\) according to modulus less than, equal to or greater than one, with corresponding projections \(b_-,b_0,b_+\) of \(b\) along the other summands.
Write \(R=T|_{E_0}\).
All integer powers of \(R\) are bounded at fixed \(P\) by diagonalization.
Define real columns
\[
       G_j=\begin{cases}
              T^j b_- & j\ge0,\\
              -T^j b_+ & j<0 .
            \end{cases}
\]
They decay exponentially at both ends.
For input \(U\) with uniformly bounded expected absolute values the sum
\(\sum_i G_{j-1-i}U_i\) converges absolutely almost surely and in first mean at each \(j\).
It solves (7) on \(E_-\oplus E_+\) by subtraction of the two consecutive sums.
Thus it remains to realize (7) on \(E_0\).
For \(r=0\) omit all central coordinates and take \(C=0\).

Suppose \(r=\dim E_0>0\).
Let \(D:\mathbb R^r\to E_0\) have columns
\[
                    R^{r-1}b_0,\ R^{r-2}b_0,\ldots,b_0 .
\]
This is an isomorphism.
Indeed \(b,Tb,\ldots,T^{d-1}b\) form a basis by their successive leading nonzero entries moving one place to the left.
Consequently \(b\) has nonzero component along each simple eigendirection.
For the \(r\) neutral eigenvalues the projected columns give an invertible Vandermonde matrix with these nonzero row factors.

<a id="boundary"></a>
## Two uniform vectors at each boundary

First construct a solution on blocks \(kL,\ldots,(k+1)L-1\), \(k\in\mathbb Z\), for one input \(W^+\) made of independent Poisson variables of mean \(\mu/4\).
The corrections \(C^+\) are supported at the positions \(kL+L-r+j\), \(0\le j<r\).
Put
\[
   Q=D^{-1}R^L D,\qquad
   f_k=D^{-1}\sum_{i=0}^{L-1}R^{L-1-i}b_0 W^+_{kL+i}.
\]
Denote reduction coordinate by coordinate into the cube \([-1/2,1/2)^r\) by brackets.
Take a pair of independent uniform vectors \(a_k,b_k'\) in the cube at a boundary and set
\[
              s^0_{kL}=D a_k+R^{-L}D b_k' .
\]
To move forward, choose \(b_{k+1}'\) uniform independently and let
\[
    a_{k+1}=[Q a_k+b_k'+f_k-Q^{-1}b_{k+1}'],\qquad
    c_k=a_{k+1}+Q^{-1}b_{k+1}'-Q a_k-b_k'-f_k\in\mathbb Z^r.          \tag{8}
\]
Put the \(r\) entries of \(c_k\) at the indicated correction positions in order.
They add \(D c_k\) to the central state at the next boundary.
Hence (7) with driving input \(W^++C^+\) on the central space gives the prescribed next boundary state after filling the block by forward recursion.

To justify a stationary chain of boundaries, condition first on the whole input, so the \(f_k\) are fixed.
In (8), conditional on \(a_k,b_{k+1}'\), the vector \(a_{k+1}\) is uniform by translation of \(b_k'\) on the unit torus.
Thus the pair at \(k+1\) again consists of independent uniform vectors.
The reverse transition takes \(a_k\) fresh uniform and sets
\[
                       b_k'=[a_{k+1}+Q^{-1}b_{k+1}'-Q a_k-f_k].
\]
Indeed \(a_k,a_{k+1},b_{k+1}'\) were independent uniform vectors in the forward law, and the congruence determines the missing \(b_k'\).
The two descriptions therefore give exactly the same joint law at adjacent boundaries for every fixed input.

Start with an independent pair at zero, using independent uniform innovations forwards and backwards.
On every finite interval of boundaries the conditional law is equivalently given by starting with the uniform pair at its left end and using the forward rule throughout.
This follows by changing the starting boundary one step at a time using the adjacent joint law and the independent choices on the two sides.
In particular each boundary pair is independent of the entire input.
The construction is equivariant in law under block shifts because the rule for the conditional law on an interval uses just the corresponding input blocks.
The original independent input is invariant under those shifts.
This constructs a bilateral process directly.

Make an independent copy with superscript minus and subtract the two solutions.
Write \(W=W^+-W^-\), \(C=C^+-C^-\).
For each copy use the absolutely convergent sum above for the other two spaces.
The required moment bound holds since (8) bounds the expected size of every correction by a finite constant depending on \(P,L\), and the intervening central recursion has only \(L\) steps from a bounded boundary state.
Finally shift both copies by the same independent uniform number of positions from \(0,\ldots,L-1\).
Block invariance gives joint stationarity, the \(W_j\) remain independent with the stated law, and the first coordinate of the difference satisfies (1) with \(A=1\).

<a id="rate"></a>
## Cost of the corrections

Let \(\|\cdot\|_\infty\) on a matrix denote its maximum absolute row sum.
For \(r>0\) put
\[
  K_L=2+\|Q\|_\infty+\|Q^{-1}\|_\infty
      +\max_{0\le j<r}\left(\frac{\mu}{2}\sum_{h=0}^{L-1}
                           |(D^{-1}R^h b_0)_j|^2\right)^{1/2}.
\]
Each entry of the difference of the two correction vectors has first absolute moment at most \(K_L\).
Indeed the cube differences have maximum norm at most one, and the difference of the two \(f_k\)'s is centered, with coordinate variance given by the square under the last maximum since the input differences have variance \(\mu/2\).
Comparison with weights \(\exp(-|j|/K_L)\) gives entropy at most \(1+\log(1+2K_L)\) per correction entry, since their sum is \(1+2/(\exp(1/K_L)-1)\).
Condition first on the random origin, which costs at most \(\log L\) for the entire observation.
A block of \(N\) positions meets at most \(N/L+2\) of the construction blocks.
Thus
\[
              h(C)\le\frac rL\big(1+\log(1+2K_L)\big).                \tag{9}
\]
Use zero on the right for \(r=0\).
For fixed \(P\), bounded powers on the neutral space give \(K_L=O_P(1+\sqrt L)\) when \(r>0\), proving (4).
The bound is not asserted to be uniform in \(P\).

<a id="test"></a>
## A test at interior times with no sign cancellation

Let \(\ell\in\mathbb Z^{1\times d}\) be any nonzero row.
This observes a polynomial \(B\) of degree less than \(d\) on the first coordinate process, so \(P\nmid B\).
All formulas in this section before the final averaging use the block origin zero.
The two copies before the final shift have identical laws and are independent.
Averaging over the origin therefore gives the exact nonnegative number
\[
      \mathbb E e((B(S)Y)_0)=
                   \frac1L\sum_{j=0}^{L-1}|\mathbb E e(\ell s_j^+)|^2.       \tag{10}
\]
Take \(0\le j\le L-r\) with \(j<L\), before any correction can affect the state in this block.
Define \(\operatorname{sinc}(t)=\sin(\pi t)/(\pi t)\) for \(t\ne0\) and \(\operatorname{sinc}(0)=1\), and set
\[
 \begin{split}
   J_j&=\prod_{a=0}^{r-1}
          \left|\operatorname{sinc}((\ell R^jD)_a)
           \operatorname{sinc}((\ell R^{j-L}D)_a)\right|^2,\\
   H_{ji}&=\ell G_{j-1-i}
       +\mathbf1_{\{0\le i<j\}}\ell R^{j-1-i} b_0,\qquad i\in\mathbb Z,\\
   T_j&=\sum_{i\in\mathbb Z}(1-\cos(2\pi H_{ji})),\\
   E_j&=2\pi K_L\sum_{k\in\mathbb Z}\sum_{a=0}^{r-1}
                \big\|\ell G_{j-1-(kL+L-r+a)}\big\|_{\mathbb T}.
 \end{split}                                                         \tag{11}
\]
Here \(\|t\|_{\mathbb T}\) is distance to the nearest integer.
On the zero-dimensional space take \(J_j=1\), omit the second term in \(H_{ji}\) and put \(E_j=0\).
The infinite tails converge by exponential decay.

We have
\[
 \left|\,|\mathbb E e(\ell s_j^+)|^2
                         -J_j\exp(-\mu T_j/2)\right|\le E_j.           \tag{12}
\]
Indeed compute the expectation for the difference of the two copies.
Temporarily omit the hyperbolic contribution from \(C\).
The central part of the state at \(j\) in each copy consists of the translated boundary pair and the sum of its inputs at \(0,\ldots,j-1\).
The pair at zero is independent of every input digit of \(W^+\) and \(W^-\).
Integrating the translated linear forms over the two independent uniform cubes for each copy gives \(J_j\).
The coefficient of \(W_i\) is \(H_{ji}\).
Independence gives the exponential in (12), first for finite sums and then by bounded convergence.
Restoring the omitted term changes the phase expectation by at most \(E_j\).
For an integral digit \(c\), the inequality \(|e(tc)-1|\le2\pi |c|\|t\|_{\mathbb T}\) allows the distance modulo one here.
Apply the triangle inequality and the first moment bound on the differences of the two correction vectors.
No independence from those corrections is used.

Together (2), (9), (10) and (12) impose the following necessary condition for all \(L>r\):
\[
 \boxed{
 \frac1L\sum_{\substack{0\le j<L\\ j\le L-r}}
       \max\{0,J_j\exp(-\mu T_j/2)-E_j\}
        \ \le\ \frac{2p_P(\mu)}{\mu}
                     +\frac r{L\mu}(1+\log(1+2K_L)) .}               \tag{13}
\]
The term on the right with \(r=0\) is again zero.
For \(r=0\) the left side equals \(\exp(-\mu\sum_h (1-\cos(2\pi\ell G_h))/2)\), with no dependence on \(L\).
For \(r>0\), the sum of \(E_j\) over the indicated positions divided by \(L\) is at most
\[
                      \frac{2\pi r K_L}{L}
                             \sum_{h\in\mathbb Z}\|\ell G_h\|_{\mathbb T}.
\]
For each fixed \(a\), allowing all \(0\le j<L\) in (11) gives every integer index of \(G\) once.
Thus the mean loss tends to zero at fixed \(P,\ell\).

<a id="limit"></a>
## The limit at fixed input

For fixed \(P\) with \(r>0\) and fixed \(\ell\ne0\), the actual expectation in (10) tends to zero as \(L\to\infty\).
Indeed the terms of \(T_j\) from \(0\le i<j\) give
\[
            T_j\ \ge\ \sum_{h=0}^{j-1}
            \big(1-\cos(2\pi(\ell R^h b_0+\ell T^h b_-))\big).
\]
Write \(z_h=\ell R^h b_0\).
The sequence \(z_h\) is a sum of exponentials with distinct nontorsion bases on the unit circle, with at least one nonzero coefficient.
In fact \(b\) has nonzero component along each neutral eigenvector and \(\ell\) on the eigenvector at \(\alpha\) is \(B(\alpha)\ne0\) by irreducibility.
Some \(z_h\), \(h\ge0\), is nonintegral.
Otherwise boundedness would give only finitely many values.
The recurrence on the \(r\) distinct bases would give only finitely many successive \(r\)-tuples, hence eventual periodicity.
Taking a period difference would then give a zero exponential sum for \(r\) consecutive indices, impossible by the Vandermonde determinant and absence of torsion.

There are arbitrarily large positive \(k\) for which all the neutral bases raised to \(k\) approach one simultaneously.
Indeed take an increasing subsequence of powers converging in their product of circles and take positive differences between indices arbitrarily far apart in that subsequence.
Thus the nonintegral value just found recurs within any prescribed tolerance infinitely often.
As \(\ell T^h b_-\to0\), the partial sums on the right tend to infinity.
The averages of \(\exp(-\mu T_j/2)\) therefore tend to zero.
Now \(|J_j|\le1\), the mean loss in (12) tends to zero and the omitted at most \(r\) positions in (10) have negligible weight.
This proves the assertion.

Hence a test of (13) on shrinking inputs has to choose the block length and the character together with the polynomial.
A strictly positive lower bound for the left side in excess of the correction term on the right, along a subsequence of every [hypothetical shrinking strict record sequence](Yin_C_G0933_v35.md#records), would prove the unrestricted gap by (3) and (13).
The existence of a stationary lift with arbitrarily small correction entropy by itself supplies no such excess.

## Assessment history

### Decision stationary-corrections

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:54 |
| status | proved |
| reason | I accept the proof after R2266. Conditioning on the end records permits arbitrary dependence of the integer correction on the input. The two boundary transitions give the same conditional joint law and allow a construction on the whole line. Subtracting two copies with the same block origin gives the nonnegative average in (10). The entropy rate can be arbitrarily small at fixed input, with no assertion of a sufficiently large bias on shrinking inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C319 v3](#statement) | The character bound, existence with sparse corrections, explicit test and fixed-input limit. |
| argument | [Entropy of the input](#input) | Independent residues before adding a correction. |
| argument | [End records](#separation) | Volume and conditional entropy for a real lift. |
| argument | [Real decomposition](#state) | The stable, neutral and unstable spaces and the impulse. |
| argument | [Stationary construction](#boundary) | Forward and reverse boundary laws and independent copies. |
| argument | [Entropy rate](#rate) | The correction allowance per block. |
| argument | [Characters](#test) | The two copies, their phase expectation and the cost of the omitted terms. |
| argument | [Fixed input](#limit) | Decay at fixed polynomial and character in the presence of neutral roots. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure convention. |
| dependency | [C933 v152](Yin_C_G0933_v152.md#image) | Discrete entropy with probability weights. |
| dependency | [C933 v76](Yin_C_G0933_v76.md#masked) | Entropy identities. |
| dependency | [C933 v157](Yin_C_G0933_v157.md#rounding) | Countable truncation. |
| dependency | [C933 v136](Yin_C_G0933_v136.md#statement) | One-frequency pressure at the critical intensity. |
| dependency | [C933 v148](Yin_C_G0933_v148.md#averaging) | Collision probability of the independent word. |
| dependency | [C933 v148](Yin_C_G0933_v148.md#separation) | Separation with records of two ends. |
| dependency | [C933 v148](Yin_C_G0933_v148.md#volume) | Volume for a simple monic polynomial. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The reduction used in the conditional implication. |
| support | [C319 v1](Yin_C_G0319_v1.md#statement) | Comparison for uncorrected independent forcing. |
| review | [R2266](../audits/reviews/Yin_R_G2266_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-stationary-corrections)
