---
author: Yin
---

# Integral recovery from a late interval of power sums and a Salem factor in reciprocal sums

<a id="origin"></a>
## Recovering the nodes without algebraic labels

On 30 December 2026 UTC I developed this project deduction for Sheng Yin from my delegated [strategy test](../strategies/Yin_S_G0072.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
[The preceding recovery result](Yin_C_G1006_v1.md#statement) starts with labels from a common integer polynomial of controlled degree and measure.
Here a late interval of integer observations determines a recurrence, even with isolated observations missing.
A Laurent expansion then identifies which part of the list contributes to that recurrence.
The [shifted determinant in C1004 v2](Yin_C_G1004_v2.md#shift) enters after this first recurrence has been found.
The [fixed degree conclusion there](Yin_C_G1004_v2.md#statement) concerns exact agreement on a prefix.
Here the degree may grow, and an exterior contribution can survive.

<a id="statement"></a>
## Recovery, reciprocal sums and strict records

Use natural logarithms, count multiplicities and write \(\log^+ x=\log\max(1,x)\) for \(x\ge0\).
Use the [total logarithmic Mahler measure of Den09, Section 1](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
       m\left(a\prod_i(z-x_i)\right)=\log|a|+\sum_i\log^+|x_i|,
                  \qquad a\ne0.
\]
Write \(\|F\|_1=\sum_j|[z^j]F|\), \(R_jF=z^j F(1/z)\) for \(\deg F\le j\), and \(\theta=z\,d/dz\).
For a polynomial \(B\) of degree \(t\) with \(B(0)=1\), call the roots of \(R_t B\) its reciprocal parameters.
Expanding each linear factor gives their power sums \(p_j(B)=-[z^j](\theta B/B)\) for \(j\ge1\).
Put \(p_0(B)=t\).
They contribute \(\sum_i\log^+|x_i|=m(B)\) when \(B=\prod_i(1-x_i z)\), as follows by including the leading coefficient.
Extra zero parameters used for padding leave the positive power sums and measure unchanged.

**Recovery on an interval.**
Fix \(0<\rho<v_0<v_1<1\).
Along any sequence of integers \(M\to\infty\), take a list \(y_1,\ldots,y_s\) of arbitrary complex numbers, possibly empty, such that
\[
  \sigma=\sum_i\log^+|y_i|,\qquad
  \Lambda=(s+1)\log(2M)+M\sigma=o(M).
\]
In the integer interval \([M,3M]\) omit any set of indices whose distinct elements differ by at least \(2s+2\).
At all remaining indices suppose
\[
              S_j\in\mathbb Z,\qquad
        |S_j-Y_j|\le\rho^M,\qquad Y_j=\sum_i y_i^j .                  \tag{1}
\]
Eventually there exist \(v\in[v_0,v_1]\) and \(B\in\mathbb Z[z]\) with constant term one and leading coefficient a sign such that, writing
\[
       B_v=\prod_{|y_i|>v}(1-y_i z),\qquad t=\deg B_v,
\]
we have
\[
 \begin{split}
 \deg B&=t,\qquad p_j(B)=S_j\quad\text{at every observed index},\\
 \|B-B_v\|_1+
      \max_{0\le j\le3M}\left|p_j(B)-\sum_{|y_i|>v}y_i^j\right|
       &\le e^{-cM}.
 \end{split}                                                         \tag{2}
\]
For \(t>0\) the reciprocal parameters of \(B\) can be matched with the selected list, with repetitions, within \(2t e^{-cM/t}\).
In particular \(|m(B)-\sigma|\le 2t^2 e^{-cM/t}\), with zero error for \(t=0\).
The positive constant \(c\) depends only on the three fixed radii and may decrease between estimates.

**Reciprocal sums.**
Fix \(0<u<1\).
Take the [real stable construction of C980 v1](Yin_C_G0980_v1.md#construction) with \(D\ge0\) and arbitrary positive integer delays \(k,\ell\),
\[
 \begin{split}
 A(z)&=\prod_{i=1}^{D}(1-a_i z)\in\mathbb R[z],\qquad 0<|a_i|<1,\\
 Q(z)&=(1-\lambda z^k)A(z),\qquad N=D+k+\ell,\\
 P(z)&=Q(z)+R_N Q(z)\in\mathbb Z[z],\qquad \lambda>1 .
 \end{split}                                                         \tag{3}
\]
Allow any complex conjugate pairs and repetitions.
Suppose along a sequence that
\[
       \lambda\longrightarrow1^+,\qquad
       r=\#\{i:|a_i|>u\},\qquad r\log(D+2)=o(D).                      \tag{4}
\]
Then \(D\to\infty\) and eventually there is a monic reciprocal \(B\in\mathbb Z[z]\) of degree \(t\le r+k\) with
\[
 \boxed{\begin{aligned}
     P&=B(z)(1+z^{N-t}),\qquad B(z)=C(z^k)J(z),\\
     \|Q-B\|_1+|\lambda-\tau|&\le e^{-c_uD},\qquad m(P)=\log\tau,\\
                   k(\deg C-1)&\le r .
 \end{aligned}}                                                      \tag{5}
\]
The positive constant \(c_u\) depends only on \(u\) and may decrease between estimates.
Here \(J\) is a product of cyclotomic polynomials, possibly the empty product, and \(C\) is the minimal polynomial of a [Salem number](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number) \(\tau\).
We use the convention that \(\tau>1\) is a real algebraic integer of degree at least four, conjugate to \(\tau^{-1}\), with its other conjugates on the unit circle.
In (5) we have \(\deg C\to\infty\), so bounded \(r\) is impossible.

Conversely, given any sequence of Salem numbers \(\tau\to1^+\) and any prescribed sequence of positive integers \(k\), for each fixed \(u\) as above one can realize (3)–(4) with \(P=C(z^k)(1+z^{kh})\) for suitable integers \(h>\deg C\) and \(m(P)=\log\tau\).

**Strict records.**
Let \(P\) run through [strict records of degree \(N\)](Yin_C_G0933_v35.md#records) with \(m(P)\to0^+\).
Thus \(P\) is monic integral and attains the least positive logarithmic measure among all nonzero integer polynomials of degree at most \(N\), strictly below the minimum through degree \(N-1\).
For every choice of \(Q\in\mathbb R[z]\) with
\[
   Q(0)=1,\qquad \deg Q<N,\qquad P=Q+R_N Q,\qquad m(Q)\to0,
\]
write \(Q=\prod_{i=1}^N(1-a_i z)\), padding by zeros.
Then for each fixed \(0<u<1\) we have eventually
\[
                 \#\{i:|a_i|>u\}\gg_u N/\log(N+2).                   \tag{6}
\]
This assertion allows arbitrary arguments and moduli of the reciprocal parameters subject to the given hypotheses.

<a id="minors"></a>
## A short relation from one observed block

We first prove (2).
For \(s=0\), every observation in (1) is zero eventually and \(B=1\) works with any \(v\).
Assume \(s\ge1\).
All estimates below apply for sufficiently large \(M\), with \(s=o(M)\).
Every interval of \(4s+2\) indices in the given range contains \(2s+1\) consecutive observed indices.
Indeed if its first \(2s+1\) positions contain a hole, the next \(2s+1\) positions after that hole are available.

We will use determinants of size \(d\le s+1\) with entries \(S_{l_i+h_j}\), all indices observed in \([M,3M]\).
In each column expand the entries into their \(s\) node terms and an error.
Two columns choosing the same node are proportional, since their successive entries have the same factors \(y^{l_i}\) after a common shift of the indices to make the offsets nonnegative.
More explicitly, one can take the row offsets \(l_i-\min_i l_i\) and the column offsets \(h_j+\min_i l_i\).
A zero node gives a zero column.
In a nonzero term each node therefore occurs in at most one column.
The permutation expansion bounds the determinant by
\[
                 d!(s+1)^d e^{3M\sigma}\le e^{O(\Lambda)}.           \tag{7}
\]
If \(d=s+1\) an error column is necessary, giving the extra factor \(\rho^M\).
The same bound for \(d\le s\) applies when individual columns come from different shifts of a common row list.
This accounts for the growth of all the nodes together even if individual observations are large.

Choose an observed run \([p,p+2s]\) in the first \(4s+2\) positions.
By (7) the integer determinant of \((S_{p+i+j})_{0\le i,j\le s}\) vanishes.
Choose a nonsingular minor of maximal size and adjoin one more column on its rows.
The signed maximal minors give a nonzero integral dependence on these rows by expansion with a duplicated row, hence on all rows by maximality.
For rank zero take a coordinate vector.
After inserting zeros in unused positions and deleting initial and terminal zero coefficients, we obtain
\[
   F(X)=\sum_{i=0}^d F_i X^i\in\mathbb Z[X],\qquad
   d\le s,\quad F_0F_d\ne0,\quad\|F\|_1\le e^{O(\Lambda)}.
\]
If \(l_0\) initial zeros were deleted, put \(n=p+l_0\).
Then \(M\le n\le M+3s+1\), the interval \([n,n+s]\) is observed and
\[
                   \sum_{i=0}^d F_i S_{j+i}=0
                             \qquad(n\le j\le n+s).
\]
All indices here lie in the chosen run because \(l_0+d\le s\).

<a id="holes"></a>
## Continuing the relation across omitted indices

Let \(E\) denote forward shift and put \(V_j=F(E)Y_j\).
Its first \(s\) values from \(n\) have modulus at most \(\rho^M e^{O(\Lambda)}\).
The polynomial \(G(X)=\prod_i(X-y_i)\) annihilates \(Y\) and \(V\) under \(X=E\).
Consequently \(\sum_{j\ge0} V_{n+j}z^j\) has denominator \(R_sG=\prod_i(1-y_i z)\) and numerator of degree below \(s\).
Multiplication by this denominator of length at most \(2^s e^\sigma\) bounds the numerator length by \(\rho^M e^{O(\Lambda)}\).
The series \(1/(R_sG)\) has coefficient of degree \(0\le j\le3M\) bounded in modulus by
\[
                       \binom{j+s-1}{s-1}e^{j\sigma}
                          \le e^{O(\Lambda)}
\]
by multiplying the geometric series.
Thus \(|V_j|\le \rho^M e^{O(\Lambda)}\) through \(n\le j\le3M\).

Retain \(U_j=S_j\) on the observed part of \([n,3M]\).
At a missing index \(j\) put
\[
                  U_j=-F_d^{-1}\sum_{i=0}^{d-1}F_i S_{j-d+i}.
\]
The sum is empty for \(d=0\).
All the preceding indices used are observed since the run starts with at least \(s+1\) observations and the holes have spacing at least \(2s+2\).
Subtracting the expression for \(V_{j-d}\) and using \(|F_d|\ge1\) gives
\[
         |U_j-Y_j|\le \rho^M e^{O(\Lambda)}
                         \qquad(n\le j\le3M).                        \tag{8}
\]
Every \(F_d U_j\) is integral on this interval.
For \(n\le j\le3M-d\), the integer \(F_d F(E)U_j\) has modulus at most \(\rho^M e^{O(\Lambda)}<1\) by (8) and the bound on \(V_j\).
Thus the exact recurrence holds throughout the filled interval.
For \(d>0\) extend uniquely in both directions over \(\mathbb Q\) using \(F_0F_d\ne0\).
For \(d=0\) extend by zero.

<a id="powers"></a>
## The primitive polynomial and the cost of powering

Let \(f\) be the monic polynomial of least degree over \(\mathbb Q\) annihilating the bilateral sequence \(U\), and put \(b=\deg f\le d\).
We have \(f(0)\ne0\) since the shift is invertible.
For \(U=0\) take \(f=1\), so the integrality and root bounds below hold with an empty root set.
Assume first that \(b>0\).

Choose an observed run of length \(2s+1\) in the last \(4s+2\) positions, starting at \(n+q\).
Then \(q\ge M\) eventually.
For \(j=0,q\) put \(H_j=(U_{n+j+i+l})_{0\le i,l<b}\).
The first square lies in the initial run since \(n+2b-2\le p+2s\) by \(l_0+b\le s\).
The second lies in the last run, so both matrices have integer entries.
The first square is nonsingular.
Indeed a rational column dependence gives a combination of consecutive shifts of \(U\) vanishing on \(b\) consecutive indices.
The combination satisfies the recurrence of \(f\), hence vanishes everywhere in both directions, contradicting minimality.
With \(T\) the companion matrix sending each basis vector except the last to its successor and the last to the combination prescribed by \(f\), we have \(H_q=H_0T^q\).
As in [C1004 v2, (4)](Yin_C_G1004_v2.md#shift), triangularizing \(T\) gives
\[
  D_q(X)=\det(XH_0-H_q)=\det H_0\prod_{f(\gamma)=0}(X-\gamma^q)
                                  \in\mathbb Z[X]\setminus\{0\}.     \tag{9}
\]
Expanding column by column gives at most \(2^b\) determinants as in (7), with the same row offsets.
Therefore \(\log\|D_q\|_1=O(\Lambda)\).

Write \(af\) primitive integral with \(a>0\).
The [primitive powering argument](Yin_C_G1004_v2.md#shift), also used with variable degree in [C1006 v1](Yin_C_G1006_v1.md#powers), gives
\[
                         a^q\prod_\gamma(X-\gamma^q)
                             \quad\text{primitive in }\mathbb Z[X].
\]
Indeed multiplication by \(af(W)\) modulo \(W^q-X\) has this determinant up to sign, by evaluation at the \(q\) roots over an algebraic closure of \(\mathbb Q(X)\).
Modulo each prime the primitive polynomial remains nonzero and is coprime to \(W^q-X\) over the rational function field in \(X\), since its roots are algebraic over the constant field.
Thus the determinant remains nonzero modulo every prime, including those dividing \(q\).
By (9) the scalar \(\det H_0/a^q\) is a nonzero integer, since it multiplies a primitive coefficient vector into integers.
The [centered Jensen formula, Hay59, Part I, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) applies to \(D_q\) at radius one since \(D_q(0)\ne0\), including boundary zeros.
It gives
\[
 q\,m(af)=q\log a+q\sum_\gamma\log^+|\gamma|
             \le m(D_q)\le\log\|D_q\|_1=O(\Lambda).                  \tag{10}
\]
In particular \(a=1\) eventually.
Now \(|f(0)|\) is a positive integer bounded by \(e^{m(f)}=1+o(1)\), hence equals one.
The sum of the negative parts of the logarithms of the root moduli therefore equals the sum of their positive parts.
It follows that
\[
 e^{-O(\Lambda/M)}\le|\gamma|\le e^{O(\Lambda/M)},\qquad
                   \|f\|_1\le 2^b e^{O(\Lambda/M)} .
\]
Since the constant and leading coefficients of \(f\) are units, its recurrence extends \(U_n,\ldots,U_{n+b-1}\) to integers \(U_j\) on the whole line.
The same integrality holds for the zero sequence.

<a id="circle"></a>
## A Laurent coefficient for each earlier index

Choose \(v\in[v_0,v_1]\) at distance at least \((v_1-v_0)/(4(s+1))\) from all \(|y_i|\).
The excluded intervals have total length less than \(v_1-v_0\).
For each integer \(a\) let
\[
        L_a(z)=\sum_{j\ge0}U_{a+j}z^{-j-1}
\]
as a Laurent expansion at infinity.
It is rational with denominator \(f(z)\) and numerator of degree below \(b\), by the recurrence.
For \(b=0\) take \(L_a=0\).
Set
\[
       R(z)=L_n(z)-\sum_i\frac{y_i^n}{z-y_i}.
\]
The numerator over \(fG\) has degree below \(b+s\).
Its coefficients are obtained by multiplying the first \(b+s\) terms at infinity by \(fG\) and retaining the polynomial part.
These terms satisfy (8) since \(n+b+s-1\le3M\) eventually.
The length of the numerator is at most \(\rho^M e^{O(\Lambda)}\).
On \(|z|=v\) the factors of \(f\) have moduli at least \((1-v_1)/2\) eventually by (10), and the factors of \(G\) have the lower bound in the choice of \(v\).
Consequently
\[
                      \max_{|z|=v}|R(z)|\le\rho^M e^{O(\Lambda)} .    \tag{11}
\]

All \(L_a\) are regular on the closed disk of radius \(v\).
The rational identity \(L_a=z L_{a-1}-U_{a-1}\) follows from the expansions at infinity.
Iterating it shows that the Taylor coefficient of degree \(h-1\) of \(L_n\) is \(-U_{n-h}\) for every \(h\ge1\).
On the same circle the expansion of \(y_i^n/(z-y_i)\) has only negative powers for \(|y_i|<v\).
For \(|y_i|>v\) its coefficient of degree \(h-1\) equals \(-y_i^{n-h}\) by the geometric series.
Thus for \(0\le j<n\), extracting degree \(n-j-1\) by integration against the corresponding circle character gives
\[
       \left|U_j-\sum_{|y_i|>v} y_i^j\right|
          \le v^{j+1-n}\rho^M e^{O(\Lambda)}
          \le (\rho/v_0)^M e^{O(\Lambda)} .
\]
Indeed the coefficient of degree \(n-j-1\) of \(R\) is the negative of the difference on the left, and \(n=M+O(s+1)\).
For \(n\le j\le3M\) the same difference is bounded by \(\rho^M e^{O(\Lambda)}+s v_1^n\) by (8).
Both estimates are at most \(e^{-cM}\).
In particular \(U_0=t\) by integrality.
At observed indices \(M\le j<n\) the integer \(S_j-U_j\) has modulus at most \(\rho^M+s v_1^M+e^{-cM}<1\), proving equality there too.

<a id="multiplicity"></a>
## Recovering the multiplicities by a finite Taylor expansion

Put
\[
       W(z)=\exp\left(-\sum_{j\ge1}U_j z^j/j\right)
                    =\sum_{j\ge0}w_jz^j .
\]
Differentiation gives \(jw_j=-\sum_{i=1}^j U_i w_{j-i}\), the coefficient form of [Newton's identities, Mas12, Problem 7(a)](../audits/literature/Mas12/readme.md#newton-identity-selected-attribution) for a polynomial.
Here it holds formally for all \(j\ge1\), so \(j!w_j\) is integral by induction from \(w_0=1\).

Work modulo \(z^{t+b+1}\) with the length of the truncated coefficient vector, which is submultiplicative.
The logarithm of \(W/B_v\) has length at most \((t+b)e^{-cM}\) by the preceding estimates.
Expanding the exponential and using \(\|B_v\|_1\le2^t e^\sigma\) gives
\[
                  \sum_{j=0}^{t+b}|w_j-[z^j]B_v|\le e^{-cM}
\]
after decreasing \(c\).
Since \(\log((t+b)!)=O(\Lambda)\), the coefficients \(w_{t+1},\ldots,w_{t+b}\) vanish exactly.
The truncation \(B=\sum_{j=0}^t w_jz^j\) has degree \(t\), since \(|[z^t]B_v|\ge v_0^t\).
The fractions
\[
              -\theta B/B,\qquad
            \sum_{j\ge1}U_j z^j
\]
agree through degree \(t+b\) by the formal identity for \(W\).
The second fraction has denominator \(R_b f\) and numerator of degree at most \(b\), by multiplying the series by the reversed recurrence.
Clearing both denominators gives a polynomial of degree at most \(t+b\) vanishing through that degree.
The fractions agree identically.

Each nonzero reciprocal parameter \(x\) of \(B\) of multiplicity \(m_x\) contributes \(m_x xz/(1-xz)\), with a genuine pole at \(1/x\).
Thus \(f(x)=0\), and \(R_t B\) divides \(f^t\) over \(\mathbb Q\) when \(t>0\).
By [Gauss's lemma, Hun74, III.6.11](../audits/literature/Hun74/readme.md#primitive-products), a monic rational factor of a monic integral polynomial is integral.
Indeed removing contents from both rational factors gives a primitive integral product, forcing its rational scalar to be a sign and both leading coefficients to be units.
Since \(f(0)=\pm1\), the constant coefficient of \(R_tB\) is a sign too.
For \(t=0\) the polynomial is one and the rational identity forces the positive moments to vanish.
This proves (2), including the case \(U=0\).

<a id="matching"></a>
## Matching the two lists with repetition

For \(t>0\) interpolate linearly from \(R_tB_v\) to \(R_t B\) through monic polynomials.
If \(w\) is any root along this interpolation then
\[
              \prod_{|y_i|>v}|w-y_i|\le e^{-cM}\max(1,|w|)^t .
\]
All \(|y_i|\le2\) eventually since \(\sigma=o(1)\).
For \(|w|\ge4\) the left side is at least \((|w|/2)^t\), impossible since \(t=o(M)\).
Hence \(w\) is in a closed disk of radius \(\eta=e^{-cM/(2t)}\) about some selected node, using \(4^t\le e^{cM/2}\).

Each connected component of this fixed union of disks retains its total root count.
Indeed at any interpolation parameter choose small disjoint disks around the distinct roots, each avoiding all other components and with no boundary zero.
For nearby parameters the coefficient change makes the polynomial change strictly smaller on these boundaries than the original modulus there.
[Disk Rouché, Sha23, Corollary 7.44](../audits/literature/Sha23/Yin_U001.md#rouche-disk) preserves each count with multiplicity.
These counts exhaust the degree, so the component counts are locally constant and hence constant on the parameter interval.
Each component has diameter at most \(2t\eta\) by a chain of intersecting disks.
Match within each component.
The function \(x\mapsto\log^+x\) on the nonnegative axis is Lipschitz with constant one, and the discarded nodes contribute zero to \(\sigma\).
This gives the asserted measure estimate after decreasing \(c\).
In particular \(t^2\eta\) is smaller than every fixed negative power of \(M\) since \(t\log(2M)=o(M)\).

<a id="interval"></a>
## Producing the observed interval in both applications

In (3), \(A(1)>0\) by stability and \(A(0)=1\).
Thus the nonzero integer \(P(1)=2(1-\lambda)A(1)\) gives
\[
           2^D\ge A(1)\ge\frac{1}{2(\lambda-1)}\longrightarrow\infty .
                                                                         \tag{12}
\]
In particular \(D\to\infty\).
By [C980 v1, (1)–(2)](Yin_C_G0980_v1.md#construction), \(0<m(P)\le\operatorname{arcosh}\lambda\), since \(A\) is real and has no zero on the closed disk.

For (6) suppose provisionally that \(r\log(D+2)=o(D)\) with \(D=N\) and \(r\) counting the padded parameters of \(Q\) above \(u\).
Use \(A=Q\) and \(k=\ell=0\) in this case alone.
By [C933 v35, (9) and the ensuing reduction](Yin_C_G0933_v35.md#records), these records eventually have degree tending to infinity, are irreducible and reciprocal, and have constant term one.
In particular \(P(1)\ne0\).
We have \(\sum_i\log^+|a_i|=m(Q)=o(1)\), so all \(|a_i|\le2\) eventually.

For both cases write \(Q=HA\), with \(H=1-\lambda z^k\) in (3) and \(H=1\) for the records.
As in the [expansion of C980 v15](Yin_C_G0980_v15.md#moments), put
\[
       W=\frac{R_N Q}{Q}
         =z^\ell\frac{R_k H}{H}\prod_{i=1}^D\frac{z-a_i}{1-a_i z}.
\]
Here \(W(0)=0\) by \(\deg Q<N\), including the padded case.
Choose \(0<h_0<1/4\) depending only on \(u\) so that \((u+h_0)/(1-u h_0)<1\).
On \(|z|\le h_0\) all denominators are nonzero eventually, \(|R_kH/H|\) is bounded absolutely since \(\lambda\le3/2\) in (3), and
\[
       |W|\ll
         \left(\frac{u+h_0}{1-u h_0}\right)^{D-r}
         \left(\frac{2+h_0}{1-2h_0}\right)^r
         \le e^{-aD}
\]
with a fixed \(a>0\) depending only on \(u\), decreasing it to absorb the constant.
In particular this argument needs no sign condition on any power sum.

Fix \(u<\rho<v_0<v_1<1\) in terms of \(u\).
Choose \(0<\delta<1/4\) with \(3\delta\log(1/h_0)<a/4\) and \(\delta\log(1/\rho)<a/4\), and set \(M=\lfloor\delta D\rfloor\).
Series division at constant term one gives integers \(S_j=p_j(P)\).
Using \(P=Q(1+W)\) and extracting coefficients of \(\log(1+W)\) on \(|z|=h_0\) gives
\[
 \begin{split}
 S_j&=\sum_i a_i^j+T_j+E_j,\qquad
 |E_j|\le 2j h_0^{-j}e^{-aD}\le e^{-aD/2}\quad(1\le j\le3M),\\
 T_j&=\begin{cases}
          k\lambda^{j/k} & k>0\ \text{and}\ k\mid j,\\
          0 & \text{otherwise}.
       \end{cases}
 \end{split}                                                         \tag{13}
\]
Indeed \(E_j=-j[z^j]\log(1+W)\) and the logarithm has modulus at most \(2|W|\) by its power series.
For \(k>0\) the parameter list of \(H\) consists of all \(k\) roots of \(X^k-\lambda\), giving the displayed \(T_j\).

Put
\[
      L=\log(D+2),\qquad K=\left\lceil\sqrt{D(r+L)/L}\right\rceil .
\]
Then \(KL=o(D)\) and \(K/(r+L)\to\infty\) by \((r+L)L=o(D)\).
Take as nodes the \(r\) parameters with \(|a_i|>u\).
For \(0<k\le K\) adjoin the parameters of \(H\).
For \(k>K\) omit all multiples of \(k\) from the observations and leave the node list unchanged.
In this last case \(s=r\) and \(k\ge2s+2\) eventually.
For \(k=0\) use every observation and the original \(r\) nodes.
In all cases \(s\le r+K\), \(s\log(2M)=o(M)\) and \(\sigma=o(1)\), since the extra growth from \(H\) is at most \(\log\lambda\) when present.
At the observed indices (13) gives error at most \(D u^M+e^{-aD/2}\le\rho^M\) eventually.
Apply (2) to obtain \(v,B,t\), with \(m(B)=o(1)\) by the matching estimate.

<a id="prefix"></a>
## Recovering the small powers and bounding the discarded product

Write
\[
             A_0=\prod_{|a_i|>v}(1-a_i z),\qquad A_1=A/A_0 .
\]
Then \(B_v=HA_0\) for \(k\le K\) and \(B_v=A_0\) for \(k>K\).
Call an index available if it is positive and at most \(3M\), excluding multiples of \(k\) only when \(k>K\).
For all such indices, (2) and (13) give
\[
  \Delta_j=S_j-p_j(B)\in\mathbb Z,\qquad
           \left|\Delta_j-\sum_{|a_i|\le v}a_i^j\right|
                                  \le e^{-c_uD}.                      \tag{14}
\]
Take \(J_0=\lceil C_u L\rceil\) with \(C_u\) large enough that \(D v_1^{J_0}<1/4\) eventually.
Thus \(\Delta_j=0\) for all available \(j\ge J_0\).

For \(1\le j<J_0\), use primes \(L^2<p\le2L^2\).
Then \(J_0\le pj\le3M\) eventually.
When \(K<k\le3M\) discard the prime divisors of \(k\), whose product is at most \(3M\).
Since \(j<J_0<k\) in that case, every remaining \(pj\) is available.
When \(k>3M\) there is no multiple to avoid.
By [Ked07, Theorem 4, p. 3](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus one and error exponent two, the original interval contains \(\gg L^2/\log L\) primes by subtraction at the endpoints.
The logarithm of the remaining product is therefore \(\gg L^2\).

For \(F=P,B\), [C1004 v2, (5)](Yin_C_G1004_v2.md#classes) gives \(p_{pj}(F)\equiv p_j(F)\pmod p\) since \(F\in1+z\mathbb Z[[z]]\).
The minus sign in our definition affects both sides equally.
Thus every remaining prime divides \(\Delta_j\), whose absolute value is at most \(D+1\) by (14).
This forces \(\Delta_j=0\) simultaneously throughout the early range.

Set \(h=3M+1\) for \(k\le K\) and \(h=\min(k,3M+1)\) otherwise.
For \(1\le j<h\) all powers are available, so (14) bounds the sum from \(A_1\) by \(e^{-c_uD}\).
The series of \(\log A_1\) at zero consequently satisfies
\[
             \|\log A_1\|_1\le 3M e^{-c_uD}+
                                     D v_1^h/(1-v_1).
\]
Here the tail uses \(|a_i|\le v_1\) on this list.
Exponentiating in the absolutely summable coefficient norm gives \(\|A_1-1\|_1\le\exp(\|\log A_1\|_1)-1\).
Using \(\|A_0\|_1\le3^r\), \(\|H\|_1\le 5/2\) and (2) proves
\[
 \begin{array}{ll}
  \|Q-B\|_1\le e^{-c_uD} & (k\le K),\\
  \|A-B\|_1\le e^{-c_u\min(k,D)} & (k>K).
 \end{array}                                                         \tag{15}
\]
In the second line \(r+L=o(\min(k,D))\), so both the factor \(3^r\) and the factor \(D\) in the tail are absorbed.

<a id="shifts"></a>
## The two shifted terms and the strict record obstruction

For \(k\le K\) we have \(t\le r+k=o(D)\).
Both \(P\) and \(B+R_N B\) are integral and their difference has length at most \(2e^{-c_uD}\) by (15).
Hence \(P=B+R_N B\) and \(B(1)=P(1)/2\ne0\).
For \(k>K\) we also have \(B(1)\ne0\) by (12) and (15).
In both cases \(B(0)=1\), the leading coefficient is a sign, and \(m(B)=o(1)\).
Every monic irreducible factor has measure at most \(m(B)\) by integral factorization and nonnegativity.
Its roots are algebraic integers different from zero and one.
[Smy71, main theorem, p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) makes every such factor reciprocal eventually, since its multiplicative measure is below the real root greater than one of \(X^3-X-1\).
Thus \(R_t B=B\), and the constant term forces monicity, including \(B=1\).

If \(k>K\), we have \(t\le r<k\) eventually and \(N-k-t=D+\ell-t>0\).
Replacing \(A\) by \(B\) in (3) gives
\[
       P-(B+R_N B)=-\lambda(z^k+z^{N-k-t})B+\mathcal E,\qquad
                    \|\mathcal E\|_1\le e^{-c_u\min(k,D)}
\]
by (15) and reversal of the full summand.
At degree \(\min(k,N-k-t)\) only the constant term of \(B\) in the earlier shift contributes, or both constant terms when the shifts coincide.
The left side has integral coefficients, so either \(\lambda\) or \(2\lambda\) lies within the error bound of an integer.
Since \(\lambda\to1^+\), this forces \(\lambda-1\le e^{-c_u\min(k,D)}\).
But \(A(1)\le 2^r+o(1)\) by \(A_0(1)\), the bound on \(\|\log A_1\|_1\) and \(r=o(\min(k,D))\).
This contradicts (12), excluding the omitted case eventually.

For \(k\le K\) the identity already obtained reads
\[
                         P(z)=B(z)(1+z^{N-t}).                       \tag{16}
\]
For the records \(k=0\), \(t\le r=o(N)\).
If \(t=0\) this gives \(m(P)=0\), and if \(t>0\) both factors have positive degree, contradicting irreducibility.
This proves (6) with a constant depending only on \(u\).
Indeed if no such constant worked eventually along every sequence, for each positive integer \(j\) one could choose a violation with \(r\log(N+2)/N<1/j\), \(N>j\) and \(m(P),m(Q)<1/j\), giving the excluded sequence.

<a id="exterior"></a>
## Identifying all the exterior roots

Return to (3) with \(1\le k\le K\).
Here \(k\le t\le k+r\), \(t\log(D+2)=o(D)\), and \(m(B)=m(P)>0\) by (16).
The matching estimate gives
\[
           |m(B)-\log\lambda|\le 2t^2 e^{-c_u D/t},
\]
since all the parameters from \(A_0\) are in the open disk.
Take an irreducible factor of \(B\) with positive logarithmic measure.
Its degree \(d\) lies between two and \(t\), since every rational root of the monic integral \(B\) with constant term one lies in \(\{1,-1\}\).
Its roots are nonzero and nontorsion.
By [Vou96, Corollary 2, author manuscript pp. 1, 3–4](../audits/literature/Vou96/Yin_U001.md#height) its total logarithmic measure is greater than \(2/\log^3(3d)\).
The matching error is smaller than every fixed negative power of \(D\).
Thus \(\log\lambda\gg 1/\log^3(3D)\).

The roots \(x\) of \(X^k-\lambda\) have distance at least \((\log\lambda)/k\) from the closed unit disk, and for \(k\ge2\) their mutual distances are at least \(2\sin(\pi/k)\ge4/k\).
The matching therefore supplies \(k\) distinct exterior roots \(\beta_x\) of \(R_t B=B\).
The real summand \(Q\) in (3) has no circle zeros and has exactly \(k\) open disk zeros.
The [signed count of C980 v2, (5)–(6)](Yin_C_G0980_v2.md#crossing) gives at most \(k\) open disk zeros of \(P\).
By reciprocity and (16) the matched roots exhaust the exterior list of \(B\), with each occurring once.

At each \(\beta_x\), (2) gives
\[
             |(R_tB_v)(\beta_x)|\le 3^t e^{-c_u D}
\]
since \(|\beta_x|\le3\) eventually.
All factors except \(\beta_x-x\) in this monic product have modulus at least \(D^{-2}\) eventually by the preceding distances and the matching error.
Consequently
\[
                   |\beta_x-x|+|\beta_x^k-\lambda|\le e^{-c_u D},    \tag{17}
\]
using \(t\log D=o(D)\) and the difference of powers bound \(k3^{k-1}|\beta_x-x|\).

<a id="salem"></a>
## A discriminant after taking powers

Take the monic squarefree part of \(\prod_{B(\beta)=0}(X-\beta^k)\).
The product is integral by symmetry in the roots and the squarefree part is integral by Gauss's lemma.
Write \(b\le t\) for its degree and \(q\ge1\) for its number of exterior roots.
All these exterior roots lie within \(e^{-c_uD}\) of \(\lambda\).
The Vandermonde matrix on the \(b\) distinct roots has absolute determinant at least one, since its square is the nonzero integral discriminant.
Use the [Vandermonde row estimate of Smy08, Section 9, (33)](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) with an additional subtraction.
Keep one exterior row and subtract it from each other exterior row.
The \(b-q\) rows on or inside the circle have Euclidean norm at most \(\sqrt b\), and the retained row has norm at most \(\sqrt b\,2^b\) eventually.
By differencing each power, the changed rows have norm at most \(2b^{3/2}2^b e^{-c_uD}\).
Bounding the volume by the product of these norms gives
\[
                    1\le \exp\{O(t\log(2D))+O(qt)-c_uD(q-1)\}.
\]
For \(q\ge2\) the exponent is negative eventually since \(q\le2(q-1)\).
Thus \(q=1\).

Write \(\tau\) for this unique exterior power.
It is real by conjugation and positive by (17), and \(\tau>1\).
The \(k\) exterior roots of \(B\) form the entire set of roots of \(X^k-\tau\).
Let \(C\) be the monic minimal polynomial of the algebraic integer \(\tau\).
Writing \(B(z)=\sum_{j=0}^{k-1}z^j B_j(z^k)\) gives a polynomial \(\sum_{j=0}^{k-1}z^j B_j(\tau)\) of degree below \(k\) vanishing at all \(k\) points.
Hence each \(B_j(\tau)=0\) and \(C\) divides each \(B_j\) in \(\mathbb Z[z]\) by monic division.
Thus \(C(z^k)\) divides \(B\).

All conjugates of \(\tau\) occur among the powers just considered, so \(m(C)=\log\tau\to0\).
Smy71 again gives reciprocity.
Every remaining conjugate besides \(\tau,\tau^{-1}\) is on the unit circle by inversion and uniqueness of the exterior conjugate.
An odd degree reciprocal irreducible polynomial would have root \(-1\), and in degree two \(\tau+\tau^{-1}\) would be an integer strictly above two tending to two.
Thus eventually \(\tau\) is Salem, and \(\deg C\to\infty\) by finiteness of the bounded-degree monic integer polynomials with all roots of modulus at most two.

The quotient \(J=B/C(z^k)\) is a monic integer polynomial with no exterior root and nonzero constant term.
It is cyclotomic by [Kronecker's theorem in Smy08, p. 322](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), allowing products and repetitions.
Indeed the monic polynomials on the positive powers of its roots have integral coefficients by symmetry and lie in a fixed coefficient box for this \(J\).
Each nonzero root has only finitely many powers, hence is torsion.
Since the \(k\) exterior roots of \(B\) have modulus \(\tau^{1/k}\), (16) gives \(m(P)=\log\tau\).
Finally \(k\deg C\le t\le k+r\), proving (5).

<a id="calibration"></a>
## Starting with a supplied Salem number

Fix a Salem number \(\tau\), its minimal polynomial \(C\) of degree \(d\), any \(k\ge1\) and any integer \(h>d\).
Put
\[
 \begin{aligned}
 R(z)&=C(z^k),\qquad P(z)=R(z)(1+z^{kh}),\qquad N=k(d+h),\\
 Q_\epsilon&=(1-\epsilon)R+\epsilon(P-\theta P/N),\qquad 0<\epsilon<1 .
 \end{aligned}
\]
The roots of \(C\) occur in distinct inverse pairs by the Salem property and complex conjugation, so \(C\) is reciprocal with constant term one.
The substitution gives a reciprocal \(R\) with simple roots since each nonzero root has \(k\) distinct preimages.
No root of \(R\) is torsion, since its \(k\)-th power would be a torsion conjugate of \(\tau\).
Thus the two factors of \(P\) have no shared root and every circle zero is simple.
The identity \(R+R_N R=P\) and differentiation of \(R_NP=P\) give \(Q_\epsilon+R_N Q_\epsilon=P\).
We have \(Q_\epsilon(0)=1\) and \(\deg Q_\epsilon<N\) by cancellation at degree \(N\).
As \(kh>kd\), the coefficient at degree \(kh\) is exactly \(\epsilon d/(d+h)\ne0\).

At each circle zero \(\xi\) of \(R\) the ratio \(-Q_\epsilon(\xi)/(\xi P'(\xi))\) equals \(\epsilon/N\).
At a zero of \(1+z^{kh}\) we have \(\xi P'(\xi)=-khR(\xi)\), so the ratio equals \((1-\epsilon)/(kh)+\epsilon/N\).
Thus [C980 v2, (7)](Yin_C_G0980_v2.md#crossing) shows that \(Q_\epsilon\) has no circle zeros and has exactly as many open disk zeros as \(P\), namely \(k\).

All exponents of \(Q_\epsilon\) are multiples of \(k\).
In the variable \(w=z^k\) it has precisely one disk zero counted with multiplicity, since the constant term is one and each nonzero disk zero in \(w\) gives \(k\) in \(z\).
This single zero is simple and real by conjugation.
As \(\epsilon\downarrow0\) this zero tends to \(\tau^{-1}\) by disk Rouché on arbitrarily small circles isolating that simple zero of \(C(w)\).
For small \(\epsilon\) write it as \(1/\lambda_\epsilon\) with \(\lambda_\epsilon>1\).
Dividing \(Q_\epsilon\) by \(1-\lambda_\epsilon z^k\) leaves a real stable \(A\) of constant term one and degree \(D\ge k(h-1)\).
The second delay is \(\ell=N-\deg Q_\epsilon\ge1\).

For fixed \(\tau,k,h\) the monic \(R_N Q_\epsilon\) tends coefficientwise to \(z^{kh}R\).
On any circle about zero of radius strictly between zero and \(\min(u,\tau^{-1/k})\), the limit has no zero and the perturbation is uniformly smaller than its modulus for small \(\epsilon\).
Disk Rouché gives exactly \(kh\) roots inside, including the padding zeros.
At most \(kd\) parameters can therefore exceed \(u\) in modulus, and \(k\) of these come from \(1-\lambda_\epsilon z^k\).
Hence \(r\le k(d-1)\).

Along the prescribed sequence choose \(h>d\) at each index so that \(h\to\infty\) and
\[
                   \frac{k(d-1)\log(k(d+h)+2)}{k(h-1)}\to0 .
\]
This is possible for each fixed input pair \(d,k\) by increasing \(h\) before choosing \(\epsilon\).
Next take \(\epsilon\) sufficiently small for the preceding conclusions and \(|\lambda_\epsilon-\tau|\to0\).
Since \(k(h-1)\le D<N\), (4) follows.
The exterior roots of \(P\) are the \(k\) roots of \(X^k-\tau\), giving exactly \(m(P)=\log\tau\).

<a id="limits"></a>
## Scope of the recovery

The observations recover integral power sums on the stated interval and a nearby polynomial on a sublist selected by modulus.
For example take \(s=1\), \(y=1+2^{-M^2}\) and \(S_j=1\).
Then \(0<y^j-1\le 3M\,2^{-M^2}\exp(3M\,2^{-M^2})\) for \(1\le j\le3M\), so (1) holds eventually for every fixed choice of the radii.
The original rational node is never an algebraic integer.
The prefix argument uses the prime congruences of the actual integral polynomial.
The identification of all exterior roots in (5) also uses the real summand in the signed crossing count.
The construction with supplied Salem numbers leaves their existence near one open.
The lower bound (6) leaves the aggregate power sums of the many remaining parameters uncontrolled.

The proof uses the cited local source inspections at their recorded scope.
In particular the inputs from Ked07 and Vou96 are their inspected statements, with the original proofs outside those inspections.
The [Smy71 inspection](../audits/literature/Smy71/Yin_U001.md#smy71-u001) covers the nonreciprocal bound and its proof.
The Newton formula and the discriminant row calculation above include their elementary derivations.

## Assessment history

### Decision late-interval-and-salem

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:37 |
| status | proved |
| reason | I adopt (1)–(6) and the calibration after R2984. I checked the observed run, the common denominator for omitted indices, the shifted determinant, the power sum continuation and the coefficient length estimates before imposing integrality. The real reciprocal sum application uses the crossing count and all conjugates of the powered roots. Its converse begins with a supplied shrinking sequence of Salem numbers. The strict record estimate treats any real summand of the stated measure and leaves cancellation among the surviving parameters open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1006 v2](#statement) | Recovery on a late interval, the Salem factorization and its converse at the stated sparse exception count, and a necessary lower count for strict records. |
| argument | [Short relation](#minors) | Expansion by the individual nodes and error columns. |
| argument | [Missing positions](#holes) | Controlled filling and exact rational continuation. |
| argument | [Primitive recurrence](#powers) | Detecting denominators and small total radial cost. |
| argument | [Earlier indices](#circle) | Recovery inside the separating circle. |
| argument | [Multiplicities](#multiplicity) | Integral polynomial after a finite expansion. |
| argument | [Matching](#matching) | Preservation of counts with repetition. |
| argument | [Applications](#interval) | Producing the required observed moments. |
| argument | [Small powers](#prefix) | Prime congruences and the discarded product. |
| argument | [Delays](#shifts) | Exclusion at large first delay and the strict record application. |
| argument | [Exterior roots](#exterior) | Identification from real crossing and measure. |
| argument | [Powered list](#salem) | Discriminant bound and complete conjugacy classes. |
| argument | [Converse](#calibration) | Construction from supplied Salem numbers. |
| dependency | [C1004 v2](Yin_C_G1004_v2.md#shift) | Primitive powering. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [C980 v1](Yin_C_G0980_v1.md#construction) | Real reciprocal sum and upper estimate. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number) | Salem number convention. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record properties. |
| dependency | [C1006 v1](Yin_C_G1006_v1.md#powers) | Comparison of shifted determinants. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen circle formula. |
| dependency | [Mas12](../audits/literature/Mas12/readme.md#newton-identity-selected-attribution) | Newton recursion. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Preservation of a root count. |
| dependency | [C980 v15](Yin_C_G0980_v15.md#moments) | Logarithmic derivative comparison. |
| dependency | [Ked07](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) | Primes at modulus one. |
| dependency | [C1004 v2](Yin_C_G1004_v2.md#classes) | Prime congruences of an integral logarithmic derivative. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Positive nonreciprocal gap. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Height lower bound for the irreducible factor. |
| dependency | [C980 v2](Yin_C_G0980_v2.md#crossing) | Signed crossing calculation. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Vandermonde normalization. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unit-circle criterion. |
| review | [R2984](../audits/reviews/Yin_R_G2984_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-late-interval-and-salem)
