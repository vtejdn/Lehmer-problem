---
author: Yin
---

# Recovery of missing lengths and sign constraints for alternating blocks of small measure

<a id="origin"></a>
## Which choices can give small measure without a period in the lengths?

On 29 December 2026 UTC I investigated [the mixed lengths in S65](../strategies/Yin_S_G0065.md#mixtures) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked how much a repeated cyclotomic factor restricts the choices of lengths and signs.
The [second moment estimate of v5](Yin_C_G0989_v5.md#statement) forces a large multiplicity at small measure when the mean block length is bounded.
Here a common divisor modulo two determines any sufficiently short missing interval of the length pattern.
Divisibility modulo four then separates two sets of sign variables.
These two recovery arguments apply directly to prescribed divisors and require no periodicity or bound on the mean length.

<a id="statement"></a>
## Linear growth outside exponentially small sets

Use the [signed paths of C989 v5](Yin_C_G0989_v5.md#statement).
A list of \(r\) lengths \(m_j\ge2\) has sum \(d\).
In block \(j\) use the alternating signs starting with \(\sigma_j\), multiplied by two on the interior diagonal and left unchanged at the endpoints.
The tridiagonal matrix \(J\) has superdiagonal one, subdiagonal minus one inside blocks and subdiagonal \(b_j=\pm1\) at the join from block \(j\) to block \(j+1\).
Write
\[
  Q(t)=\det(tI-J),\qquad P(z)=z^d Q(z+z^{-1}),\qquad \mu=m(P)
\]
with [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and natural logarithms.
All lists are ordered.
A proportion means a fraction of the finite set specified in each assertion.

**Lengths.**
For some absolute \(c,C,\eta>0\), among all lists of lengths of sum \(d\), at most a proportion \(C\exp(-\eta d)\) admit even one choice of signs with \(\mu\le cd\).
Thus for every other list the lower bound holds simultaneously for all signs.
The same assertion holds among lists with all lengths at most a fixed \(M\ge3\), with constants allowed to depend on \(M\).

**Conditioning on the number of blocks.**
Fix \(0<\alpha\le1/2\) and take \(r\ge\alpha d\).
There are \(c,C,\eta>0\) depending only on \(\alpha\) such that among the lists with these \(d,r\) the proportion admitting any signs with \(\mu\le cd\) is at most
\[
                         C\exp(-\eta(d-2r)).                         \tag{1}
\]
If instead the multiset of lengths is prescribed and no length occurs more than \((1-\epsilon)r\) times, the proportion among its distinct orderings is at most \(C_\epsilon\exp(-\eta_\epsilon d)\), with constants also allowed to depend on \(0<\epsilon<1\).

<a id="signs"></a>
### Sign choices for each individual list

For the same \(\alpha\) and \(c\), fix **any** list with \(r\ge\alpha d\).
Write
\[
              \tau_j=\prod_{i<j} b_i,\qquad
              \xi_j=\tau_j\sigma_j \qquad(1\le j\le r).
\]
The two vectors \(\tau,\xi\) vary freely subject only to \(\tau_1=1\).
There are sets of \(\tau\)'s and of \(\xi\)'s, each of proportion at most \(C\exp(-\eta d)\) in its own space, such that \(\mu\le cd\) requires membership in **both** sets.
As in (1), \(C,\eta\) can be chosen uniformly in the list.

In particular, except for an exponentially small proportion of the join vectors \(b\), all initial signs give \(\mu>cd\).
For every fixed \(b\), even an exceptional one, the proportion of initial signs giving \(\mu\le cd\) is exponentially small.
For every fixed vector of initial signs, the proportion of joins giving \(\mu\le cd\) is also exponentially small.
The exceptional set of the untransformed initial signs in the fixed-\(b\) assertion can depend on \(b\).

<a id="divisors"></a>
## Grouping the paths by a finite list of factors

Fix \(\alpha\) as in (1).
Choose \(0<\lambda<1\) with
\[
              \tfrac12\lambda\log(4\mathrm e/\lambda)
                              <\alpha^2/(32\mathrm e^4).
\]
For \(r\ge\alpha d\) and \(\mu\le \alpha^2d/(32\mathrm e^4)\), the [second inequality of v5, (1)](Yin_C_G0989_v5.md#trace) forces the largest root multiplicity of \(Q\) to exceed \(\lambda d\).
The corresponding monic irreducible factor \(G\) over \(\mathbb Q\) is integral by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products), has degree at most \(1/\lambda\) and has all roots of modulus less than two by [v2](Yin_C_G0989_v2.md#maximum).
Only finitely many monic integral \(G\)'s satisfy these degree and root bounds, by the elementary symmetric sums.

For each such \(G\) put \(P_G(z)=z^{\deg G}G(z+z^{-1})\).
Choose \(0<c\le\alpha^2/(32\mathrm e^4)\) so small that \(c/\lambda\) is below every positive \(m(P_G)\) on this finite list.
Then \(\mu\le cd\) forces the indicated \(G\) to satisfy \(m(P_G)=0\), by multiplicativity of Mahler measure with the full multiplicity included.
By [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), \(P_G\) is a product of cyclotomic factors since it has constant term one.
Thus for all sufficiently large \(d\) it suffices to study finitely many groups of paths, each subject to
\[
                    G^{2h}\mid Q,\qquad
                    h=\lfloor\lambda d/2\rfloor\ge1.                \tag{2}
\]
The groups can overlap.
For small \(d\) the counting bounds follow on increasing the constants.

<a id="recovery"></a>
## Recovery of a missing interval from divisibility modulo two

In this section let \(D\in\mathbb F_2[t]\) be any monic polynomial of degree \(k\ge1\).
Reduce \(Q\) modulo two, writing \(\bar Q\).
Use the [binary transfer matrices of v5](Yin_C_G0989_v5.md#transfer).
The diagonal word \(\delta\) is obtained by concatenating \(1\,0^{m_j-2}\,1\), and
\[
     L_a=\begin{pmatrix}t+a&1\\1&0\end{pmatrix},\qquad
     M=L_{\delta_d}\cdots L_{\delta_1}
                   =\begin{pmatrix}\bar Q&b\\ c&e\end{pmatrix}.
\]
It has determinant one.
The positions of the ones in the full word determine the list uniquely by the [pairing rule of v5](Yin_C_G0989_v5.md#words).
All signs disappear.

**Recovery.**
If \(D^2\mid\bar Q\), knowing the word outside any specified interval of at most \(k+1\) consecutive vertices determines the entire word within this class.
In fact, for two different such words of the same length, let \(a\) and \(z\) be their first and last differing positions.
Then
\[
                              z-a\ge k+1 .                           \tag{3}
\]

To prove this, the upper left entry of [v5, (10)](Yin_C_G0989_v5.md#differentiation) gives
\[
                b+c=t(t+1)\bar Q'+d(t+1)\bar Q .
\]
This identity uses only the even number of ones and the product rule for the letter matrices.
Since \((D^2)'=0\), we have \(b+c\equiv0,\ bc\equiv1\pmod{D^2}\).
Thus \((b+1)^2\equiv0\pmod{D^2}\) and \(b\equiv c\equiv1\pmod D\).
For the two matrices \(M,\widetilde M\) this gives
\[
                          D^2\mid\det(M+\widetilde M).
\]

Let \(I\) be the set of differing positions.
Its cardinality is even, so \(a<z\).
The telescoping difference of the matrix products in characteristic two is
\[
 M+\widetilde M=\sum_{i\in I} x_i y_i^{\mathsf T},\quad
 x_i=L_{\delta_d}\cdots L_{\delta_{i+1}} e_1,\qquad
 y_i^{\mathsf T}=e_1^{\mathsf T} L_{\tilde\delta_{i-1}}\cdots L_{\tilde\delta_1},
\]
where \(e_1\) is the first coordinate vector.
Expanding the two columns of the determinant gives the sum of \(\det(x_i,x_j)\det(y_i,y_j)\) over \(i<j\) in \(I\).
Both determinants are monic of degree \(j-i-1\).
Indeed removing the common determinant-one product leaves the lower left or upper right entry of a product of \(j-i\) letter matrices, with a possible sign immaterial in characteristic two.
The pair \(a,z\) uniquely gives the highest degree, so the determinant has degree \(2(z-a-1)\).
Divisibility proves (3).

For (2) we use \(D=\bar G^h\), with reduction of coefficients denoted by a bar.
Thus \(k=h\deg G\ge\lambda d/3\) for large \(d\).
The recovery applies even if \(\bar G\) itself has repeated roots.
For any prescribed \(D\), (3) is independent of the measure and of any lift to an integer divisor.

<a id="mod-four"></a>
## Separate equations for the signs modulo four

Fix any list of lengths and any monic nonconstant \(G\in\mathbb Z[t]\), \(h\ge1\).
Continue to write \(D=\bar G^h,\ k=\deg D\).
We give an exact test for
\[
            Q\bmod G^{2h}\quad\text{to have every coefficient divisible by four}.       \tag{4}
\]
The remainder is computed by monic division in \(\mathbb Z[t]\).
First require \(D^2\mid\bar Q\), which is necessary even for divisibility of the remainder by two.

Define the binary polynomials
\[
       v_0=0,\quad v_1=1,\quad
       v_{i+1}=(t+\delta_i)v_i+v_{i-1}\qquad(1\le i\le d).
\]
Thus \(v_{d+1}=\bar Q\).
For a block with vertex interval \(I_j\), put
\[
      S_j=\sum_{i\in I_j}v_i,\qquad
      E_j=v_{\min I_j}+v_{\max I_j}.
\]
Write \(\tau_j=(-1)^{x_j},\ \xi_j=(-1)^{y_j}\) with \(x_j,y_j\in\mathbb F_2\), \(x_1=0\).
Use \(Q_*\) for the all-positive choice of initial and join signs.
Let \(W\) be the representative of degree less than \(2k\) of
\[
           v_d\,\overline{\left(\frac{Q_*\bmod G^{2h}}{2}\right)}
                         \pmod{D^2}.
\]
The division by two here is integral by the first requirement.
Split the even and odd powers uniquely as \(W=W_0^2+tW_1^2\).
Then (4) is equivalent, under that requirement, to the two affine equations
\[
        \boxed{\quad \sum_j x_j S_j=W_1\pmod D,\qquad
                      \sum_j y_j E_j=W_0\pmod D .\quad}              \tag{5}
\]
In particular these are necessary for the actual divisibility in (2).

To prove the test, work in the ring \(\mathcal R=\mathbb F_2[t]/(D^2)\).
For \(v=(v_1,\ldots,v_d)^{\mathsf T}\), the reduction of \(tI-J\) annihilates \(v\).
The entry \(v_d\) is a unit, since it is the lower left entry of \(M\) with upper left entry zero in \(\mathcal R\).
The adjugate of the reduced matrix is
\[
                             vv^{\mathsf T}/v_d .
\]
Indeed each column is a multiple of \(v\) by the row recurrence starting with its first coordinate.
The last column is \(v\) since the cofactor giving its first coordinate is one by triangularity.
Symmetry then gives all the multipliers.

All matrix changes from the baseline defining \(Q_*\) are even over the integers.
After dividing the determinant difference by two and reducing modulo two, only terms linear in the changes survive, with their corresponding cofactors.
Changing the initial sign of a block contributes at both endpoints, since the interior entries change by multiples of four.
Changing a join sign contributes on its single subdiagonal entry.
With \(a_j=\max I_j\), multiplication by \(v_d\) gives in \(\mathcal R\)
\[
 v_d\,\overline{\left(\frac{Q-Q_*}2\right)}
   =\sum_{j=1}^r(x_j+y_j) E_j^2
       +\sum_{j=1}^{r-1}(x_j+x_{j+1})v_{a_j}v_{a_j+1}.
\]
To simplify the second sum, multiply the recurrence by \(v_i\) and sum over a block.
The interior products cancel, leaving the two boundary products, with zero at the outer ends of the path because \(v_0=v_{d+1}=0\) in \(\mathcal R\).
The sum over that block of \((t+\delta_i)v_i^2\) is \(t S_j^2+E_j^2\).
Weighting these identities by \(x_j\) gives
\[
 v_d\,\overline{\left(\frac{Q-Q_*}2\right)}
     =t\left(\sum_j x_j S_j\right)^2+
                          \left(\sum_j y_j E_j\right)^2 .
\]
Reducing coefficients of a monic division by \(G^{2h}\) gives the division by \(D^2\) over \(\mathbb F_2\).
By linearity of the remainder, (4) therefore holds exactly when this last expression equals \(W\) in \(\mathcal R\).
Since \(D^2\) has only even powers, the two parities of exponents can be compared separately.
The divisibility \(D^2\mid Z^2\) is equivalent to \(D\mid Z\), proving (5).

<a id="independence"></a>
## Local independence and sign recovery

Within any interval of at most \(k+1\) vertices, take three disjoint, successively ordered nonempty groups of whole blocks.
In at least one group both families \((S_j)\) and \((E_j)\) are separately linearly independent over \(\mathbb F_2\) modulo \(D\).
In particular, for a group selected in this way, knowing \((x_j,y_j)\) outside the group determines all its bits among solutions to (5).
The group can be chosen using only \(D\) and the lengths.

Indeed, put \(l\) equal to the first vertex of the interval and write \(v_i=u_i^{\mathsf T}(v_l,v_{l-1})^{\mathsf T}\) within it, using the row vectors obtained by the recurrence.
For \(i<j\) in the interval, \(\det(u_i,u_j)\) is monic of degree \(j-i-1\).
This follows by removing the common determinant-one transfer up to \((v_i,v_{i-1})\) and taking the upper right entry of the next \(j-i\) steps.
If two ordered groups both had a nontrivial dependence for the same family, each would give a nonempty selection of vertices whose \(v_i\)'s sum to zero modulo \(D\).
For the first family select every vertex of the indicated blocks, and for the second family select their endpoints.
The corresponding two sums of rows annihilate \((v_l,v_{l-1})^{\mathsf T}\) modulo \(D\).
Its entries generate the unit ideal since the recurrence is invertible and starts with \(1,0\).
The determinant of the row sums is therefore divisible by \(D\), by multiplication with the adjugate.
Yet its expansion has a unique term of highest degree from the first and last selected vertices.
That degree is at most \(k-1\).
Thus at most one group can have a dependence for each family, proving the assertion.

<a id="sign-count"></a>
### Counting signs for fixed lengths

Choose a fixed integer \(q\ge6/\lambda\).
Split the blocks after the first into \(q\) disjoint consecutive groups of \(a=\lfloor(r-1)/q\rfloor\) blocks each, leaving any remainder aside.
One group occupies at most \(d/q\) vertices.
For large \(d\) under \(r\ge\alpha d\) and (2) this is at most \(k\).
Within it take three successive groups of \(\lfloor a/3\rfloor\) blocks each.
The preceding argument gives that many independent columns for each map in (5), even with \(x_1\) fixed.
Thus for each choice of \(G\) the admissible proportions of \(x\) and of \(y\) are separately at most \(2^{-\lfloor a/3\rfloor}\).
Taking the union over the finite list of \(G\)'s separately in each sign space proves the [sign assertions](#signs), since \(b\mapsto\tau\) is a bijection and \(\sigma\mapsto\xi\) is a bijection for each fixed \(b\).
For any fixed initial signs one can simply use the restriction on \(\tau\).

This proof also applies to the occurrence of a **prescribed** \(G^{2h}\) in \(Q\), with no size restriction on \(\mu\), whenever \(k\ge\delta d\) for a fixed \(\delta>0\) and \(r\ge\alpha d\).
Use \(q\ge1/\delta\) in place of \(6/\lambda\), increasing it to at least two if needed.
The separate exponential estimates apply even to solutions of (4).
Likewise the length counts below in the range \(r\ge\alpha d\) use only \(D^2\mid\bar Q\) and \(k\ge\delta d\) for that application, with the corresponding choice of \(q\).

<a id="counts"></a>
## Counting lengths with the number of blocks fixed

Let \(D_0=d-2r\).
The number of lists is \(\binom{D_0+r-1}{r-1}\), by distributing \(D_0\) excess vertices among \(r\) blocks.
Use the same \(q\) as in the sign count and form \(q\) successive groups of \(a=\lfloor r/q\rfloor\) blocks, again ignoring any remainder.
At least one group has total length at most \(d/q\le k\).
Fix its position and fix all other lengths.
The missing length sum is determined by \(d\), so the missing interval of vertices is specified.
By (3) there is at most one completion for a given \(D\).
The number of choices of the other lengths is at most \(\binom{D_0+r-a}{r-a}\) by allowing any sum of excesses up to \(D_0\).
For \(a\ge2\) the resulting proportion for this position and \(D\) is at most
\[
  \frac{\binom{D_0+r-a}{r-a}}{\binom{D_0+r-1}{r-1}}
        =\prod_{i=r-a+1}^{r-1}\frac{i}{D_0+i}
        \le \exp\big(-(a-1)D_0/d\big).
\]
Since \(a-1\ge \alpha d/(2q)\) for large \(d\), summing over \(q\) positions and the finitely many possible factors gives (1).

<a id="orderings"></a>
### Permutations of a fixed multiset

Suppose no length has multiplicity greater than \((1-\epsilon)r\).
Increase \(q\) if necessary to have \(q\ge4/\epsilon\).
Use the same groups of \(a\) positions as above and fix one such group.
Choose \(\lfloor a/2\rfloor\) disjoint pairs of its positions.
For a uniform random ordering let \(Z\) count the pairs with unequal lengths.
Under arbitrary swaps within these pairs, an ordering has \(2^Z\) distinct images, with the same group sum and the same outside lengths.
For fixed \(D\), whenever that sum is at most \(k\), at most one image qualifies by (3).
Thus the proportion qualifying with this small group sum is at most \(\mathbb E[2^{-Z}]\), by partitioning into these orbits.

Reveal the paired lengths successively by sampling without replacement.
After the first position of a pair is revealed, the conditional probability of an equal second length is at most
\[
                    \frac{(1-\epsilon)r}{r-a}\le1-\epsilon/2.
\]
Each pair therefore contributes a conditional factor at most \(1-\epsilon/4\) to the expectation of \(2^{-Z}\), so
\(\mathbb E[2^{-Z}]\le(1-\epsilon/4)^{\lfloor a/2\rfloor}\).
Summing over the groups and the finitely many factors proves the assertion.

<a id="all-lengths"></a>
## Counting lists with unrestricted block count

For all lengths at least two write \(N_d\) for the number of lists of sum \(d\), including the empty list when \(d=0\).
Then \(N_1=0,\ N_2=N_3=1\), and \(N_d=N_{d-1}+N_{d-2}\) for \(d\ge3\), by separating the first block of length two from longer first blocks.
Thus \(N_d\) is bounded above and below by positive constant multiples of \(\varphi^d\) for \(d\ge2\), where \(\varphi=(1+\sqrt5)/2\), by induction.

Take \(\alpha=1/16\).
The number of lists with \(r<\alpha d\) is at most
\[
         \sum_{r\le\alpha d}\binom dr\le 2^{\alpha d}(3/2)^d
\]
by recording the last vertex of each block and using the binomial theorem.
The base \(2^\alpha(3/2)\) is less than \(\varphi\).
For all other lists use (2) and fix \(D\).
The first \(d-k\) letters determine the word by (3).
Such a prefix consists of complete blocks, possibly followed by a single one and then zero or more zeros from an incomplete block.
Hence the number of prefixes is at most \(\sum_{i=0}^{d-k}N_i\ll\varphi^{d-k}\).
As \(k\ge\lambda d/3\), summing over the fixed factors proves the absolute estimate.

For the restriction \(2\le m_j\le M\) with \(M\ge3\), take \(\alpha=1/M\).
Use the number \(\rho>1\) determined by \(\sum_{i=2}^M\rho^{-i}=1\), which exists uniquely by continuity and strict decrease.
The restricted counts are positive for every \(d\ge2\) since two and three are allowed.
For \(d\ge M+2\) each count is the sum of those at \(d-i,\ 2\le i\le M\), by the first length.
Induction from \(2\le d\le M+1\) thus bounds them above and below by positive multiples of \(\rho^d\).
The prefix argument with \(\rho\) gives the asserted exponential proportion.

The exceptional sets need not be empty, as shown by [the three-block cyclotomic example](Yin_C_G0989_v5.md#examples).
The affine sign tests characterize (4), while exact integral divisibility can impose further conditions.
The estimates do not decide whether some exceptional paths can have positive measure tending to zero.

## Assessment history

### Decision recovery

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:02 |
| status | proved |
| reason | I accept the proof and R2781 with the clarified pairing sentence. Decoding uses the whole word including its zero runs. The determinant degree forces recovery of short missing intervals. Reduction modulo four gives separate affine equations in the transformed sign variables. The counts apply in the indicated spaces and allow exceptional lists. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [C989 v6 motivation](#origin) | Multiplicity under bounded mean length and recovery for prescribed divisors without periodicity. |
| statement | [C989 v6 statement](#statement) | All nonempty lists, fixed cap, feasible block counts with \(r\ge\alpha d\), distinct orderings, recovery from the full word, both sign spaces, the exact remainder test, local independence, prescribed divisors, uniformity over signs and parameter dependence. |
| argument | [Sign assertions](#signs) | Each list, separate exceptional sets, both fixed-sign conditionings and the uniform threshold. |
| argument | [Divisors](#divisors) | Multiplicity, finite choice, lift, common constants and (2). |
| argument | [Recovery](#recovery) | Full word, arbitrary monic binary divisor of positive degree, determinant and the inclusive interval bound in (3). |
| argument | [Modulus four](#mod-four) | All nonconstant monic integral \(G\), positive \(h\), binary prerequisite, adjugate, cofactors, parity splitting and equivalence in (4)–(5). |
| argument | [Independence](#independence) | Ordered disjoint groups of whole blocks, both families and recovery of both bit vectors. |
| argument | [Sign count](#sign-count) | Ranks with first bit fixed, unions and prescribed divisors of linearly growing degree. |
| argument | [Length count](#counts) | Missing interval, excess count and (1), including zero excess. |
| argument | [Multiset orderings](#orderings) | Swap orbits, conditional probabilities and uniform decay for fixed \(\alpha,\epsilon\). |
| argument | [All lengths](#all-lengths) | Sparse block counts, both recurrences, prefix bounds, exceptional example and limits. |
| dependency | [C989 v5 statement](Yin_C_G0989_v5.md#statement) | Matching signed paths and the admissible range of \(L\) in (1). |
| dependency | [C989 v5 second moment](Yin_C_G0989_v5.md#trace) | Trace, lifts, squarefree layers, damping, constants and both inequalities in (1). |
| dependency | [C989 v5 transfer](Yin_C_G0989_v5.md#transfer) | Binary letters, product order, determinant and off-diagonal degrees. |
| dependency | [C989 v5 derivative](Yin_C_G0989_v5.md#differentiation) | Letter identity and (10) for every complete block word. |
| dependency | [C989 v5 decoding](Yin_C_G0989_v5.md#words) | Pairing in the full word including zero runs and the all-ones case. |
| support | [C989 v5 comparison](Yin_C_G0989_v5.md#examples) | The three-block example with both joins positive and either middle sign. |
| dependency | [C989 v2 maximum](Yin_C_G0989_v2.md#maximum) | Strict disk bound at every sign choice including the boundary circle. |
| dependency | [Hun74 content](../audits/literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, and integrality for monic rational factors. |
| dependency | [Smy08 normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, p. 322, total logarithmic measure, multiplicativity and Kronecker with multiplicities. |
| review | [R2781](../audits/reviews/Yin_R_G2781_v1.md#finding) | Independent review of both recovery arguments, each class of length and sign counts, and the precise use of the earlier pairing rule. |

## Current assessment

[Selected decision](#decision-recovery)
