---
author: Yin
---

# Two peaks for integer columns and the effect of shifting a long return

A family of integer columns can have a sharp change in mean length and two peaks at a common intensity.
The [restricted second moment](Yin_C_G0987_v1.md#statement) can have the order of the square of the mean length even when the columns admit reversal, any \(d\) are independent in dimension \(d\), and each end is an integral basis.
In the example almost every long return at the transition can be shifted one place within the window, but the shifted word almost always fails to return.

On 29 December 2026 UTC I developed this project deduction as a research delegate for Sheng Yin on [S63](../strategies/Yin_S_G0063.md#critical) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [integer columns of C933 v101](Yin_C_G0933_v101.md#columns) separate the zero distribution of a binary generating polynomial from closure of relations under shifts.
Here we test closure under one shift in the distribution of signed returns itself.

<a id="statement"></a>
## The finite windows

Let \(d\to\infty\) through even integers, \(n=d^9\), \(a=n\mu\), where
\[
             \mu>0,\qquad \mu\to0,\qquad d^4\log n=o(\mu a).          \tag{1}
\]
For example \(\mu=1/\log d\) works, and (1) would also hold for the measures of [shrinking strict records](Yin_C_G0987_v1.md#records) by [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height), which gives \(\mu>2/(\log(3d))^3\) for these nonzero nontorsion roots of degree \(d\).
The scale \(\mu\) is prescribed independently of any polynomial.
Use the [definitions in C987 v1](Yin_C_G0987_v1.md#statement) of \(I,J,\mathcal S(J),S(J),N_A(J),q(J),Z(t)\), the signed return law \(\mathbb P_t\) and its length \(K\).
In particular, each ordered list with one valid signing specified carries weight \((t/2)^K/K!\) before division by \(Z(t)\).

For all sufficiently large \(d\) there are columns \(v_j\in\mathbb Z^d\), \(0\le j<n\), with the following simultaneous properties along the sequence.

**Columns.**
Each column is primitive and any \(d\) distinct columns are linearly independent.
The first \(d\) columns and the last \(d\) columns each form an integral basis.
An integral involution carries \(v_j\) to \(v_{n-1-j}\) for all \(j\).
The consecutive columns beginning at label \(d\) and ending at \(2d-1\) have absolute determinant greater than one.

**Size and pressure.**
With \(V=(v_0,\ldots,v_{n-1})\) and \(B,B'\) independent vectors of \(n\) independent fair bits,
\[
 \log\sqrt{\det(VV^{\mathsf T})}=(1+o(1))a,\qquad
 -\log\Pr(VB=VB')=\log|\{Vb:b\in\{0,1\}^n\}|+o(a)=(1+o(1))a .         \tag{2}
\]
The logarithmic partition function satisfies
\[
 \sup_{1/2\le\lambda\le3}
 \left|a^{-1}\log Z(\lambda\mu)-(\lambda-1)_+\right|=O(\mu).         \tag{3}
\]

**Two peaks.**
There is a common intensity \(t_*\) satisfying \(|t_*/\mu-1|\le 8\mu\) with \(\mathbb P_{t_*}(K\ge a/2)=1/2\).
For \(\rho=\mu^{1/3}\),
\[
 \mathbb P_{t_*}(K\le\rho a)\to\tfrac12,\qquad
 \mathbb P_{t_*}(|K-a|\le\rho a)\to\tfrac12,\qquad
 \operatorname{Var}_{t_*}K=(1/4+o(1))a^2.                             \tag{4}
\]

**One shift.**
Let \(F\) be the event that the list avoids \(n-1\) and the word with every label increased by one and every sign unchanged **fails** to return.
For every \(t/\mu\to1\),
\[
             \mathbb P_t(K\ge a/2,\ F^c)=o(1).                       \tag{5}
\]
Thus at \(t_*\) the conditional probability of \(F\) given \(K\ge a/2\) tends to one.

**Two colors.**
For the [two interleaved returns of C987 v1](Yin_C_G0987_v1.md#statement), use \(u_*=\log(t_*/\mu)\), \(k=K_1+K_2\), \(D=K_1-K_2\).
Let \(G\) require one color of length at most \(\rho a\) and the other of length within \(\rho a\) of \(a\), with \(F\) holding for the latter.
For any family of tests \(\mathcal A\) and any \(r\) satisfying [C987 v1, (3)](Yin_C_G0987_v1.md#statement), use the corresponding classes \(\mathcal C,\mathcal H\).
Then \(|u_*|\le r^4\) eventually and
\[
 \mathbb E_{u_*}^{(2)}[D^2\,1_{\mathcal C\cap G}]
           =(1/2+o(1))a^2
           =\mathbb E_{u_*}^{(2)}D^2+o(a^2).                           \tag{6}
\]
At \(t_1=\mu e^{r^4}\), \(t_2=\mu e^{-r^4}\), the event \(\mathcal H\) with \(D>0\) and \(F\) for the first color has probability tending to one.
These are statements about one window per dimension.
They make no claim of an underlying companion action.

<a id="construction"></a>
## Choosing the columns

Set \(N=n/2\), \(g=d/2\), \(\bar j=n-1-j\) and write \(\mathbb Z^d=\mathbb Z^g\oplus\mathbb Z^g\) with basis vectors \(e_i^+,e_i^-\) for \(1\le i\le g\).
Let \(R\) fix the first summand and negate the second.
Choose representatives \(v_j\) for \(0\le j<N\) and set \(v_{\bar j}=Rv_j\).
Use the integers
\[
               M=n^{2d},\qquad H=\lceil e^{a/2}\rceil .
\]
For \(d\le j<N\) choose all entries independently, uniform on \(\{1,\ldots,H\}\) in the two coordinates \(e_1^+,e_1^-\), and on \(\{1,\ldots,M\}\) elsewhere.
Call these labels and their reflections the interior.

For the first \(d\) columns choose an independent matrix \(U\) of determinant one.
We describe its distribution so every specified minor of order \(d\) of \(V\) can be tested by a nonzero polynomial.
An elementary shear is \(I_d+xE_{ij}\), \(i\ne j\), with \(E_{ij}\) the single-entry matrix having a one in row \(i\), column \(j\).
Use an ordered product of at most \(4d^2\) such shears with separate parameters, each uniform on \(\{1,\ldots,M\}\) and all independent.
Choose the product to allow the following specializations when the parameters are permitted to take arbitrary real values.

1. Starting from the identity, permute the axes in any specified order up to signs.
2. Then for any \(0\le p\le g\) send \(e_i^+\) to \(e_i^++e_i^-\) for \(1\le i\le p\), fixing the other basis vectors.

Indeed \(d\) sweeps through adjacent pairs, each allowing an optional interchange, suffice to sort any ordering by moving its largest remaining entry to the end of the remaining segment.
Reversing the sequence gives the required permutations from the identity.
On each pair three shears with parameters \(1,-1,1\), alternately upper, lower and upper, realize the signed interchange, and three zeros give the identity.
Append the \(g\) optional shears of the second step, taking products in order of action on vectors.
This specifies a single product with the stated number of parameters.

Take any \(d\) labels, comprising \(p\) reflected pairs and \(d-2p\) single labels.
Assign the representatives for the pairs to \(e_i^++e_i^-\) for \(1\le i\le p\), and those for the singles to all the remaining axes indexed by \(i>p\), up to signs.
For representatives among the first \(d\), the assigned axes before step 2 are distinct, so the partial permutation extends to a permutation.
The other representatives are free variables.
Reflection now gives a nonsingular selection, proving that the determinant polynomial is nonzero.
The degree is at most \(4d^3\).

For independent variables uniform on finite sets of size at least \(M\), a nonzero polynomial of total degree \(b\) vanishes with probability at most \(b/M\).
This is the real case of the [generalized Schwartz–Zippel lemma](../audits/literature/BCPS18/readme.md#grid), Theorem 4.2 on p. 319.
To see this, condition on all but the last variable, of degree \(l\) in the polynomial.
The leading coefficient vanishes with probability at most \((b-l)/M\) by induction and otherwise there are at most \(l\) roots in the last variable.
The constant case starts the induction.
Here \(H\ge M\) eventually by (1).
The union bound over at most \(n^d\) determinants therefore has error tending to zero.
The determinant on labels \(d,\ldots,2d-1\) is homogeneous of positive degree in the interior coordinates, so subtracting either \(1\) or \(-1\) also gives a nonzero polynomial.
We may exclude both values with probability tending to one.

The endpoint bases are integral by construction.
For any interior representative, the probability of a common divisor greater than one among the \(d-2\) small entries alone is at most
\(\sum_{l\ge2}l^{-(d-2)}=O(2^{-d})\), by comparison of the tail with an integral.
Thus primitivity also holds simultaneously with probability tending to one.

<a id="weights"></a>
## Two independent restrictions on the net counts

For any signed word write \(c_j\) for the sum of its signs at label \(j\).
Define the two vectors indexed by \(d\le j<N\),
\[
             p_j=c_j+c_{\bar j},\qquad q_j=c_j-c_{\bar j}.
\]
The vector \(q\) here is distinct from the repetition count \(q(J)\).
For a fixed word with \(p,q\ne0\), its probability of returning under the choice of columns is at most \(H^{-2}\le e^{-a}\).
Indeed after fixing the ends, the two large rows impose separate affine equations with coefficient vectors \(p,q\), each determining at most one value of a selected coordinate given all the others.
This argument applies to any prescribed integer vector \(c\).

In particular take \(c=B-B'\) for the fair bits in (2).
For each reflected pair, either prescribed equality \(c_j=\pm c_{\bar j}\) has probability at most \(1/2\), by independence and the largest atom of \(c_j\).
Hence the mean collision probability over the random columns is at most \(e^{-a}+2\cdot 2^{-(N-d)}\).
By Markov's inequality the collision probability is at most \(e^{-a+\mu a}\) with probability tending to one.

For signed words use their weights before normalization and write \(W_t\) for their sum over any indicated conditions, imposing return only when specified.
Over all words of length \(k\) the weight is \((nt)^k/k!\).
The mean weight at \(\mu\) of returning words with \(p,q\ne0\) is at most \(e^{-a}e^a=1\).
Restricting to \(k\le(1-\rho)a\) makes the bound at most
\[
 e^{-a}\sum_{k\le(1-\rho)a}\frac{a^k}{k!}
 \le \exp\big(a[-1+\rho(1-\rho)+e^{-\rho}]\big)
 \le e^{-\rho^2a/2},                                                  \tag{7}
\]
by multiplying the summands by \(e^{\rho((1-\rho)a-k)}\).
By Markov's inequality, with probability tending to one the corresponding two realized weights are at most \(e^{\mu a}\) and \(e^{-\rho^2a/4}\), respectively.

For the other words we need a bound independent of the columns.
For a fixed net vector \(c\) the unrestricted weight is
\[
 \prod_{j<n} f_{c_j}(t),\qquad
 f_l(t)=\sum_{\substack{b,h\ge0\\b-h=l}}\frac{(t/2)^{b+h}}{b!\,h!}.
\]
This follows by counting the orders of the occurrences at each label and sign.
We have \(f_{-l}=f_l\), \(\sum_l f_l(t)=e^t\) and
\[
      \sum_l f_l(t)^2=f_0(2t)=\sum_{b\ge0}\frac{t^{2b}}{(b!)^2}
                      \le e^{t^2}.
\]
The convolution identity follows by multiplying the two Laurent series for \(\exp((t/2)(z+z^{-1}))\) on the unit circle.
Thus
\[
     W_t(p=0\text{ or }q=0)\le 2\exp\big(2dt+(N-d)t^2\big) .          \tag{8}
\]
The endpoint labels are free and each interior pair must have equal or opposite net counts, with the choice common to all pairs.
For \(k\ge\rho a\) at intensity \(\mu\), compare with (8) at \(t=\mu^{3/4}\), using the multiplier \((\mu/t)^k\le\mu^{\rho a/4}\).
Thus
\[
 \begin{split}
 W_\mu(p=0\text{ or }q=0,\ k\ge\rho a)
  &\le 2\exp\big(2d\mu^{3/4}+n\mu^{3/2}/2-(\rho a/4)\log(1/\mu)\big)\\
  &\le e^{-\rho^2a}
 \end{split}                                                         \tag{9}
\]
eventually, since \(d=o(\mu a)\) and \(\sqrt\mu=o(\rho)\).
For \(a/2\le k\le2a\) the same comparison with \(\rho\) replaced in the exponent by \(1/2\) gives a bound \(e^{-a}\) eventually.

<a id="shift"></a>
## Returns that survive one shift

We estimate the weight of words of length \(a/2\le k\le2a\) avoiding label \(n-1\) which return both before and after the shift.
It suffices by (9) to treat \(p,q\ne0\).
The shifted net counts are \(c'_j=c_{j-1}\) for \(j>0\), \(c'_0=0\), and the corresponding first vector is
\[
                       p'_j=c_{j-1}+c_{\bar j-1}\qquad(d\le j<N).
\]
If \(p,p'\) are independent, their two equations determine at most one pair of entries in the first large row upon fixing the others, using a nonzero minor of order two.
The equation for \(q\) in the other large row remains independent.
The total mean weight at \(\mu\) in this case is at most \(H^{-3}e^a\le e^{-a/2}\).

Otherwise \(p'=A p\) with \(A\) a ratio of integers of absolute value at most \(2a\), since \(p\ne0\) and the length is at most \(2a\).
There are \(O(a^2)\) possibilities.
Fix \(A\) and all the counts outside labels \(d,\ldots,N-3\).
For \(j=N-2,N-3,\ldots,d+1\), the equations
\[
            c_{j-1}=A(c_j+c_{\bar j})-c_{\bar j-1}
\]
determine the omitted counts successively.
Both right-hand indices \(\bar j,\bar j-1\) lie in the fixed half.
Since \(f_l(\mu)\le e^{\mu^2/2}\) by the sum of squares bound, the unrestricted weight for this \(A\) is at most
\[
          \exp\big((N+d+2)\mu+(N-d-2)\mu^2/2\big)=e^{a/2+o(a)}.
\]
For each of these words with \(p,q\ne0\), the two original restrictions already give a probability at most \(H^{-2}\) of returning.
After summing over \(A\) their mean weight with both returns is at most \(e^{-a/2+o(a)}\).
Markov's inequality and the estimate after (9) now show that, with probability tending to one, the entire weight at \(\mu\) of words in the specified length range returning both times is at most \(e^{-a/4}\).

<a id="pressure"></a>
## Volume, support and the transition

For each sufficiently large \(d\) choose a realization satisfying all preceding conditions of probability tending to one.
Their intersection still has probability tending to one.
The unrestricted bound (8) at \(\mu\) and the two weight bounds from (7) give
\[
 \begin{split}
 \log Z(\mu)&\le \mu a+\log 3,\\
 W_\mu(\text{return},\ \rho a\le k\le(1-\rho)a)&\le2e^{-\rho^2a/4}.
 \end{split}                                                         \tag{10}
\]
Here \(2d\mu+(N-d)\mu^2\le\mu a\) eventually, and the second estimate also uses (9).

Write \(D_i\ge1\) for the largest absolute entry in row \(i\) of \(V\).
The endpoint matrix has entries bounded by \((1+M)^{4d^2}\), since each shear increases the maximum norm by a factor at most \(1+M\).
The two large rows are bounded by \(H\) eventually, so
\[
                  \sum_i\log D_i\le a+O(d^4\log n)=a+o(\mu a).
\]
The support of \(VB\) has at most \(\prod_i(2nD_i+1)\) points.
Its size is at least the reciprocal collision probability by Cauchy–Schwarz.
These bounds give the second assertion of (2).
The row norm bound \(\sqrt n D_i\) gives the upper volume estimate in (2) by the Gram determinant inequality.

For a matching lower estimate, the ellipsoid \(x^{\mathsf T}VV^{\mathsf T}x\le1/16\) projects injectively onto its image in the torus.
Indeed two points differing by an integer vector have the same \(U^{\mathsf T}x\) modulo one and these vectors lie in \([-1/4,1/4]^d\).
Its volume is at least \((2\sqrt d)^{-d}/\sqrt{\det(VV^{\mathsf T})}\) by inscribing a cube in the ball of radius \(1/4\).
The sum of cosines there is at least \(n-\pi^2/8\) by \(1-\cos y\le y^2/2\).
Consequently
\[
        \log Z(t)\ge nt-\log\sqrt{\det(VV^{\mathsf T})}
                          -d\log(2\sqrt d)-t\pi^2/8 .                 \tag{11}
\]
This is the [ellipsoid estimate of C987 v1](Yin_C_G0987_v1.md#records) with an arbitrary integral basis at the start.
Combining (11) at \(\mu\) with (10) gives the lower volume estimate in (2).
Conversely the row norm bound and (11) give
\(\log Z(\lambda\mu)\ge(\lambda-1)a-o(\mu a)\) uniformly on the interval in (3).
Also \(Z(t)\ge1\) and \(Z(t)\) increases by the nonnegative series.
Above \(\mu\) the cosine sum is at most \(n\), giving
\(\log Z(\lambda\mu)\le\log Z(\mu)+(\lambda-1)a\) there.
These estimates prove (3).

<a id="peaks"></a>
## Equal masses and the failure of translation

For any \(t>0\), changing the common field to \(te^h\) gives
\[
  \mathbb E_t e^{hK}\le \exp\big(nt(e^h-1)\big)\qquad(h\ge0),
\]
by the integral for the partition function.
In particular for \(t\le2\mu\) and \(0<z\le1\),
\[
             \mathbb P_t(K>nt+za)\le e^{-z^2a/8}                      \tag{12}
\]
by \(h=z/4\) and \(e^h-1-h\le h^2\).
The factorial moments through order four are at most \((nt)^l\) at order \(l\), since differentiating the integral \(l\) times inserts a factor bounded above by \(n^l\).
Thus the fourth moment is \(O(a^4)\) at these intensities.
The expected count at the last label is at most \(t\) by the same differentiation in its single field.

For \(t/\mu\to1\), on \(a/2\le K\le2a\) passage from \(\mu\) to \(t\) multiplies the weight of each word by at most \(e^{o(a)}\).
The [bound for two returns under a shift](#shift) therefore gives probability \(o(1)\) of a successful shift in this length range, since \(Z(t)\ge1\).
The probability of using the last label is at most \(t=o(1)\), and \(K>2a\) has vanishing probability by (12).
This proves (5).

For \(t=\mu(1-8\mu)\), the probability of \(K\ge a/2\) is at most \((1-8\mu)^{a/2}Z(\mu)=o(1)\) by (10).
For \(t=\mu(1+8\mu)\), the probability of \(K<a/2\) is at most
\[
              (1+8\mu)^{a/2}Z(\mu)/Z(t)=o(1)
\]
by (10) and the lower bound \(\log Z(t)\ge8\mu a-o(\mu a)\) from (11).
Continuity of the series gives \(t_*\) between the two with the required equal masses.
For \(\rho a\le K\le(1-\rho)a\) the weight multiplier relative to \(\mu\) is at most \(e^{8\mu a}\), negligible against the decay in (10) since \(\mu=o(\rho^2)\).
The probability of \(K>(1+\rho)a\) tends to zero by (12) with \(z=\rho/2\).
This gives both length assertions in (4).
The normalized first and second moments of \(K/a\) both tend to \(1/2\) by Cauchy–Schwarz on the excluded events and the fourth moment bound.
This proves the variance assertion.

<a id="pairs"></a>
## The contribution of the two peaks

Independence, (4) and (5) give probability \(1/2+o(1)\) for \(G\).
On \(G\) we have \(|D|=(1+O(\rho))a\) and \(|k-a|\le2\rho a\).
The condition on \(r\) gives \(\mu=o(r^{24})\), hence \(\rho=o(r^8)\) and \(|u_*|\le r^4\) eventually.
Thus \(G\) implies the requirements of \(\mathcal C\) on length, overlap and the shorter color, since \(ra\to\infty\) as well.

By the [label and repetition estimates of C987 v1, (9)–(10)](Yin_C_G0987_v1.md#counts), outside an event of probability \(o(1)\), there are at most \(r^{10}a\) repetitions in the combined list and each color has at most \(t_*\#A+r^{10}a\) occurrences in \(A\), simultaneously for \(A\in\mathcal A\) and their complements.
Adding the short color on \(G\) to the estimate for the long color, and using the complement for a lower bound, even gives
\[
            |N_A(J)-\mu\#A|
                \le (2\rho+r^{10}+8\mu)a\qquad(A\in\mathcal A).
\]
At equal intensities, conditionally on the list and the first signing the other signing is uniform by [C987 v1, (7)](Yin_C_G0987_v1.md#weights).
For \(k\le2a\) the number of choices with a color of length at most \(\rho a\) is bounded by
\[
         2\sum_{l\le\rho a}\binom{k}{l}
          \le 2\rho^{-\rho a}(1+\rho)^k
          =\exp(o(ra)).
\]
Thus the probability of \(G\) with \(\log S(J)>ra\) tends to zero.
We have proved \(\Pr(\mathcal C\cap G)=1/2+o(1)\), giving (6) because the unrestricted second moment is twice the variance in (4).
The unequal-intensity assertion follows from (3), the [unequal-intensity conclusion of C987 v1](Yin_C_G0987_v1.md#unequal) and (5), since \(\mathcal H\) and \(D>0\) force \(K_1\ge a/2\) eventually.

<a id="comparison"></a>
## What translation preserves for polynomial returns

For the [powers modulo a shrinking record](Yin_C_G0987_v1.md#records), the columns start with the identity.
Multiplication by \(X\) is an integral automorphism because the constant coefficient is one, so every consecutive block of \(d\) columns is an integral basis and every column is primitive.
Reciprocity also gives the integral involution \(f(X)\mapsto X^{n-1}f(X^{-1})\) in the quotient.
These facts do not assert independence of arbitrary \(d\) columns there.
In the model the interior determinant rules out even a real linear transformation advancing the columns by one.
Indeed the absolute determinants of consecutive blocks would form a geometric progression with the same nonzero values at both ends, so they would all equal one.

More directly, for the polynomial columns increasing every label by one simply multiplies the signed polynomial by \(X\).
Divisibility is preserved whenever the translated list fits, so \(F\) is impossible for these columns.
By (5) and (6) the model fails this property on the long returns carrying the large second moment.
Thus primitivity, linear independence, the endpoint bases and reversal, even together with (2) and (3), do not suffice to bound that moment by \(O(a)\) or to exclude the class at unequal intensities.
The example supplies no polynomial of small positive Mahler measure.

## Assessment history

### Decision shift

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:43 |
| status | proved |
| reason | I accept the construction and both distribution tests. The one window preserves the end bases and reversal, yet loses almost all of the long relations after translation. It excludes using those finite conditions alone and does not model a common shift operator. I added the attribution for the elementary grid estimate identified during review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite windows](#statement) | Every prescribed sequence in (1), simultaneous column properties, (2)–(6), both intensity choices and all admissible tests and rates. |
| argument | [Columns](#construction) | Fixed shear product, paired and single specializations, finite grids, simultaneous determinants, primitivity and reversal. |
| argument | [Net counts](#weights) | Fair bit collisions, ordered word weights, independent rows, both exceptional vectors and (7)–(9). |
| argument | [One shift](#shift) | Avoidance, both ranks, recursion endpoints, zero ratio, weight and probability bounds. |
| argument | [Pressure](#pressure) | Common realization, (10)–(11), size, torus projection, both volume bounds and uniform error. |
| argument | [Two peaks](#peaks) | Field derivatives, (12), all nearby intensities in (5), exact split, concentration and variance. |
| argument | [Two colors](#pairs) | Both classes, joint sign law, all count restrictions, restricted and full moments and unequal intensities. |
| argument | [Translation](#comparison) | Quotient automorphism, reversal, consecutive blocks, impossibility of a linear shift and limits of the example. |
| dependency | [C987 v1](Yin_C_G0987_v1.md#statement) | Ordered returns, pressure error, test quantifiers, (3), both classes and the probability conclusion at unequal intensities. |
| dependency | [Record columns](Yin_C_G0987_v1.md#records) | Degree, total measure, powers modulo a strict record and the ellipsoid estimate. |
| dependency | [Interleaving](Yin_C_G0987_v1.md#weights) | Occurrence bijection, (7) and conditional uniformity at equal intensities. |
| dependency | [Label tails](Yin_C_G0987_v1.md#counts) | Single fields, combined factorial moments, (9)–(10) and the union over prescribed sets. |
| dependency | [Endpoints](Yin_C_G0987_v1.md#ends) | Length estimates at the two tilted intensities. |
| dependency | [Position count](Yin_C_G0987_v1.md#equal) | Short color count in (12) and its use at a smaller cutoff. |
| dependency | [Unequal law](Yin_C_G0987_v1.md#unequal) | Likelihood, count and signing restrictions and high probability with positive difference. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, units, reciprocity and parity only. |
| dependency | [Power basis](Yin_C_G0917_v192.md#statement) | Polynomial hypotheses, quotient and powers. |
| dependency | [Monic division](Yin_C_G0917_v192.md#arithmetic) | Integral basis, unimodular multiplication and divisibility. |
| support | [Binary zero law](Yin_C_G0933_v101.md#statement) | Comparison with plane convergence to the uniform circle law. |
| support | [Binary sign law](Yin_C_G0933_v101.md#signs) | Common first coordinate, reciprocal probability polynomial and collision mass. |
| support | [Forward implication](Yin_C_G0933_v101.md#limit) | Vanishing collision cost gives the plane law for arbitrary columns with first coordinate one. |
| support | [Earlier example](Yin_C_G0933_v101.md#columns) | Fixed block limit, diagonal sequence and failure under translation by one less than the block length. |
| support | [Voutier edition](../audits/literature/Vou96/readme.md#edition) | Author manuscript v1, Section 1, pages 1 and 4. |
| dependency | [Voutier bound](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 for the total measure of a nonzero nontorsion root of degree at least two. |
| support | [Smyth threshold](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative bound on printed page 169 giving reciprocity. |
| support | [Smyth inspection](../audits/literature/Smy71/Yin_U001.md#smy71-u001) | Recorded source coverage and scope of the endpoint qualification. |
| support | [Circle mean](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered corollary (1.2) with integrable boundary zeros in the earlier comparison. |
| support | [Fejér kernel](../audits/literature/Tao10/Yin_U001.md#fejer-rate) | Qualitative uniform approximation in the earlier comparison only. |
| support | [Grid source](../audits/literature/BCPS18/readme.md#edition) | Journal edition, printed pages 310–333. |
| support | [Finite grids](../audits/literature/BCPS18/readme.md#grid) | Condition (D) on page 311 and Theorem 4.2 on page 319 for the real grids in the local argument. |
| review | [R2750](../audits/reviews/Yin_R_G2750_v1.md#finding) | Independent review of the construction and probability estimates at the final text including the source attribution, and of the comparison with genuine powers. |

## Current assessment

[Selected decision](#decision-shift)
