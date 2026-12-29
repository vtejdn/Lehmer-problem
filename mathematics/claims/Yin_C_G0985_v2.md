---
author: Yin
---

# Which reflection congruences follow from integrality of a cyclic trace?

On 29 December 2026 UTC a delegate for Sheng Yin investigated in draft D213 the [cyclic trace construction](../strategies/Yin_S_G0061.md#cycle) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is how much of the reflection congruence at each denominator survives when the other matrices can be singular modulo the same prime.

Use the [trace polynomial](Yin_C_G0985_v1.md#product) and either of the [two coefficient fields](Yin_C_G0985_v1.md#reflection) with pairwise coprime denominator ideals.
Thus \(n=2m+1\ge3\), \(I=\mathbb Z/n\mathbb Z\), \(a_0=-1-\varepsilon\) with \(0<\varepsilon\le1\), and \(|a_i|<1\) for \(i\ne0\).
In the rational case \(a_i\in\mathbb Q\), and in the totally real cyclic field case the \(a_i\) are the successive conjugates of \(a_0\) under a generator of a group of order \(n\).
Write \(D\) for the least positive rational integer making every \(Da_i\) integral.
Put
\[
 B_j=\sum_{t\in I}a_ta_{t+j}\quad(1\le j\le m),\qquad
 U=\prod_{i\in I}(1+a_i),\qquad V=\prod_{i\in I}(1-a_i).
\]
All these numbers are rational by cyclic symmetry.
Let \(R\) be the least positive common denominator of the \(B_j\).
For an integral trace, \(U+V=F(1)\) is an integer, so \(U,V\) have the same reduced denominator \(q\).
We show that \(R\) clears every even dihedral orbit sum and that \(Rq\mid D\).
For odd prime lengths with nonzero parameters and \(F(1)<0\), these constraints require exponential growth of \(R\) and \(\liminf D^{1/n}>(3+\sqrt5)/2\).
For rational parameters a separate argument excludes certain families with nearby denominators at every odd length, even when some entries vanish.

<a id="local"></a>
## Exact congruences from the two outer matrices

Fix a prime ideal \(\mathfrak p\mid\mathfrak d_i\), write \(v=v_{\mathfrak p}\) and put \(e=-v(a_i)>0\).
The other parameters are integral at this prime.
Write
\[
       x_j=a_{i+j},\qquad y_j=a_{i-j},\qquad
       s_j=x_j+y_j,\qquad c_j=1+x_jy_j\quad(1\le j\le m).
\]
Then \(F\in\mathbb Z[z]\) if and only if at every such prime one has
\[
            v\left(s_j\prod_{h<j}c_h\right)\ge e
                     \qquad(1\le j\le m).                                      \tag{1}
\]
In particular, (1) imposes the full prime power on \(x_1+y_1\).
It imposes no further condition once the preceding factors \(c_h\) have exhausted that power.

For the proof put \(E=\operatorname{diag}(1,z)\), \(X=\left(\begin{smallmatrix}0&z\\1&0\end{smallmatrix}\right)\), so \(L(a,z)=E+aX\).
By the [local derivative condition](Yin_C_G0985_v1.md#remaining) it suffices to test the coefficients of
\[
 H_1=\operatorname{tr}\bigl(X L(x_1,z)\cdots L(x_m,z)L(y_m,z)\cdots L(y_1,z)\bigr)
\]
modulo \(\mathfrak p^e\).
Let \(P_j=L(x_j,z)\cdots L(x_m,z)L(y_m,z)\cdots L(y_j,z)\), with \(P_{m+1}\) the identity, and put \(H_j=\operatorname{tr}(XP_j)\).
The identity
\[
 L(y_j,z)X L(x_j,z)=z\bigl(s_j E+c_j X\bigr)
\]
and cyclic symmetry give
\[
 H_j=z\bigl(s_j\operatorname{tr}(EP_{j+1})+c_jH_{j+1}\bigr).
\]
The two traces on the right have constant coefficients \(1\) and \(0\), respectively.
For any integral local scalar \(b\), vanishing of \(b H_j\) modulo \(\mathfrak p^e\) therefore implies \(bs_j\equiv0\), by the coefficient of \(z\).
After imposing this condition the only requirement left is \(bc_jH_{j+1}\equiv0\).
Iterating from \(b=1\) and using \(H_{m+1}=0\) proves (1), with no division by two.

<a id="budget"></a>
## The least denominator of the orbit sums

Write \(p\) for the rational prime below \(\mathfrak p\).
In the cyclic case the decomposition group of \(\mathfrak p\) is trivial, since any nonidentity element fixing \(\mathfrak p\) would make it divide a second denominator ideal.
Thus \(p\) splits completely.
For both fields one has \(v(D)=v_p(D)=e\), since all primes over \(p\) are conjugate and conjugation permutes the entries.

At this prime put
\[
    r=e-\min\{e,v(s_1),\ldots,v(s_m)\}.
\]
Then \(v_p(R)=r\).
Indeed, the two terms in \(B_j\) containing \(a_i\) add up to \(a_i s_j\), and all other terms are integral here.
Whenever \(v(s_j)<e\), the valuation of \(B_j\) is exactly \(v(s_j)-e\).
This argument uses each unordered pair once, including at the prime two.
Primes outside \(D\) give no denominators.

More generally \(R\) is the least common denominator of the sums of \(\prod_{j\in S'}a_j\) over distinct sets \(S'\) in the dihedral orbit of any even subset \(S\subseteq I\).
Each \(B_j\) is such a sum.
For the reverse divisibility, apply the [reflection pairing](Yin_C_G0985_v1.md#reflection) to the sets containing \(i\), now modulo \(\mathfrak p^{e-r}\).
The paired products after deleting \(i\) sum to zero modulo that power by the definition of \(r\).
Restoring \(a_i\) costs \(e\) powers and multiplying by \(R\) supplies the remaining \(r\).
This also gives \(RA(S)\in\mathbb Z\) with the multiplicities in the cited construction.
These denominator identities do not require \(F\) to be integral.

Suppose now that \(F\in\mathbb Z[z]\).
Start with \(e_1=e\) and define
\[
   b_j=\min\{e_j,v(c_j)\},\qquad e_{j+1}=e_j-b_j .
\]
By (1) we have \(v(s_j)\ge e_j\), hence \(r\le\sum_{j=1}^m b_j\).
The identities
\[
       (1+x_j)(1+y_j)=c_j+s_j,\qquad
       (1-x_j)(1-y_j)=c_j-s_j
\]
show that each of these products has valuation at least \(b_j\).
In fact \(b_j\) also equals each of \(\min(e_j,v(1-x_j^2))\) and \(\min(e_j,v(1-y_j^2))\), since \(c_j-(1-x_j^2)=x_j s_j\) and likewise for \(y_j\).
Both \(1+a_i\) and \(1-a_i\) have valuation \(-e\), so
\[
             v(DU),v(DV)\ \ge\ \sum_{j=1}^m b_j\ \ge\ r .
\]
It follows that
\[
        R\mid\gcd(D,DU,DV)=D/q,\qquad
        R^2\mid D^2\prod_{j\in I}(1-a_j^2).                                   \tag{2}
\]
The divisibility for \(U\) and \(V\) separately gives a stronger estimate than the product alone.
If \(F(1)<0\), then \(U<0<V\), \(|U|\ge 1+V\) and \(V\ge1/q\).
Consequently
\[
 D\ge Rq\ge R/V\ge
 \frac{R}{\varepsilon(2+\varepsilon)\prod_{i\ne0}(1-a_i^2)}.                   \tag{3}
\]

<a id="sharp"></a>
## Two examples with an integral trace

The divisibility \(Rq\mid D\) in (2) can be sharp even when the reflections fail.
Take \(n=5\) and
\[
        (a_0,a_1,a_2,a_3,a_4)=(-2,2/11,4/13,4/17,13/30).
\]
The denominators are pairwise coprime and direct substitution gives
\[
    B_1=-1,\qquad B_2=-551/663,\qquad U=-301/110,\qquad V=81/110 .
\]
In degree five the constant and leading coefficients are one.
An isolated one gives the coefficient \(B_1\) of \(z\), and reciprocity determines the coefficient of \(z^4\) and equates those of \(z^2,z^3\).
Thus \(F(1)=-2\) gives \(F=1-z-z^2-z^3-z^4+z^5\).
Here \(D=72930=663\cdot110=Rq\).

For a prime power at two, use
\[
         (a_0,a_1,a_2,a_3,a_4)=(-2,2/3,1/5,3/8,7/13).
\]
Now \(B_1=-2,\ B_2=-13/30,\ U=-55/13,\ V=3/13\), so \(F=1-2z-z^2-z^3-2z^4+z^5\).
At \(i=3\) the values \(s_1=48/65,\ c_1=72/65,\ s_2=-4/3\) satisfy (1) with \(e=3\), while \(v_2(s_2)=2\).
The sum \(B_2\) detects the missing power of two even though \(2B_2\) is integral at two.
Both examples have \(\varepsilon=1\).

<a id="growth"></a>
## Growth at odd prime lengths

Assume \(n\) is an odd prime, all \(a_i\ne0\), \(F\in\mathbb Z[z]\) and \(F(1)<0\).
Some \(A(I\setminus J)\) with \(|J|=1\) or \(3\) is nonzero.
Indeed, [the Fourier argument for the complementary sets](Yin_C_G0985_v1.md#prime) derives a contradiction from their simultaneous vanishing using only the field, length and nonvanishing hypotheses.
Thus
\[
     1\le R\,|A(I\setminus J)|,\qquad
     \Delta=\sum_{i\ne0}(1-a_i^2)\le3+2\log(4nR),                               \tag{4}
\]
where we used the same upper bound for the products as in that argument.

First, \(R>\exp(n/100)\) for all sufficiently large \(n\).
Otherwise along an unbounded sequence (4) gives \(\delta=\sum_{i\ne0}(1-|a_i|)\le\Delta\le n/40\) for large \(n\).
The number \(h\) of negative ordinary parameters is less than \(n/4\), since for \(h\ge n/4\) the [endpoint estimate](Yin_C_G0985_v1.md#prime) would give
\[
       1\le 2^{n-1-h}(\delta/h)^h\le (8/10)^{n/4}.
\]
Take \(k=(n-1)/2\) and let \(W(x)\) be the signed sum from the same argument for any sign vector with \(k\) negative entries.
Here \(R W(x)\) is integral.
At least \(\ell=\lfloor n/4\rfloor-1\) factors in every product of \(W(x)\) are of the form \(1-a_i\) with \(a_i>0\).
Consequently
\[
       |R W(x)|\le 12n\exp(n/100)\,2^{n-1-\ell}(\delta/\ell)^\ell=o(1),
\]
since \(1/100+\tfrac14\log(8/10)<0\).
This forces vanishing for all these vectors.
On the other hand, in the [coefficient test for their sum](Yin_C_G0985_v1.md#prime) one has \(e_j/e_{j-1}\le\delta/(j-h)\le1/5\) for \(j=k,n-k\) and large \(n\).
Here \(e_j\) denotes the elementary symmetric sum in that test, unrelated to the local precision in (1).
Since \((2+\varepsilon)/\varepsilon\ge3\), both coefficients \(C_k,C_{n-k}\) are positive, contradicting the vanishing.

For any prime divisor \(p\) of \(D\), the quotient \(D/p\) is still divisible by at least one of \(R,q\) by (2).
Thus for large \(n\),
\[
        D/p\ \ge\ \min\bigl\{\exp(n/100),1/(\varepsilon(2+\varepsilon))\bigr\}.
\]
In particular a prime times a bounded factor cannot serve as \(D\) in a sequence with \(\varepsilon\to0\), however large the prime.
Indeed \(1\le\varepsilon 2^{n-1}\) forces \(n\to\infty\) in such a sequence.
When \(D\le C^n\) for a fixed \(C\), both \(R\) and \(q\) must grow exponentially.
To see this for \(q\), put \(S_2=\sum_{i\ne0}a_i^2\).
The nonzero orbit sum in (4) has at most \(2n\) summands, each with at least \(n-4\) ordinary factors.
Select \(n-4\) such factors in each summand and apply the arithmetic-geometric mean inequality to their squares.
This gives
\[
       1\le4nR\left(\frac{S_2}{n-4}\right)^{(n-4)/2}.
\]
Since \(R\le C^n\), we have \(S_2/n\ge C^{-2}-o(1)\).
The estimate \(q\ge1/|UV|\ge\exp(S_2)/3\) now gives the assertion.

Next, put
\[
       \rho=(3-\sqrt5)/2,\qquad \lambda=\rho^{5/2}/6 .
\]
For \(n\ge5\) one has
\[
     D^{1+2\lambda}\ \ge\
     \frac{\rho^{-(n-4)(1+2\lambda)}}
          {4n\varepsilon(2+\varepsilon)\,88^\lambda}.                          \tag{5}
\]
In particular \(\liminf D^{1/n}\ge(3+\sqrt5)/2\) along every sequence with \(n\to\infty\).

To see this, the rational number
\[
                D^2\prod_{i\in I}(3a_i^2-1)
\]
is an integer, since at most one entry has a denominator at each prime.
It is nonzero because \(K\) has odd degree and \(3a_i^2=1\) would give a quadratic subfield.
For \(0\le t\le1\) one has
\[
       \sqrt{t}(1-t)|3t-1|^\lambda\le \rho^{1+2\lambda}.                         \tag{6}
\]
Indeed, the value at \(1/3-u\) is at most that at \(1/3+u\) for \(0\le u\le1/3\), since the difference of \(t(1-t)^2\) at the right and left points is \(2u^3\).
On \(1/3<t<1\) the logarithmic derivative vanishes exactly when \((3t-1)^2=6\lambda t(1-t)\).
The logarithm is strictly concave there and \(t=\rho\) satisfies this equation because \(3\rho-1=\rho^2\) and \(1-\rho=\sqrt{\rho}\).
The maximum is therefore the right side of (6).

Multiply \(1\le R\,|A(I\setminus J)|\) by \(1\le D^{2\lambda}\prod_i|3a_i^2-1|^\lambda\) and apply (3).
In each summand of the orbit sum, at least \(n-4\) ordinary indices contribute all three factors on the left of (6), with \(t=a_i^2\).
Each omitted ordinary index contributes at most \(2^\lambda\), and the exceptional index contributes at most \(2\cdot11^\lambda\) apart from the factor \(\varepsilon(2+\varepsilon)\) already in (3).
There are \(2n\) terms, which gives (5).

The asymptotic inequality is strict.
Write \(P(t)=t^2-3t+1\) and let \(f(t)\) denote the left side of (6).
For some fixed \(\theta>0\),
\[
       H=\max_{0\le t\le1} f(t)|P(t)|^\theta
             <\rho^{1+2\lambda+4\theta}.
\]
Indeed, on a neighborhood of the unique maximizer \(\rho\) of \(f\) one has \(|P(t)|<\rho^4\).
On the compact complement \(f\) has maximum strictly less than \(\rho^{1+2\lambda}\), and \(|P(t)|\le1\) there, so a sufficiently small positive \(\theta\) works.
Also \(D^4\prod_i P(a_i^2)\) is a nonzero integer by the same denominator and odd degree arguments.
Include the absolute value of this integer to the power \(\theta\) in the preceding estimate.
Now each ordinary index present in an orbit product contributes at most \(H\), and \(|P(a_0^2)|\le5\).
This gives
\[
      \liminf_{n\to\infty}D^{1/n}\ \ge\
             H^{-1/(1+2\lambda+4\theta)}>\rho^{-1}.
\]

<a id="pencil"></a>
## Varying all rational denominators at once

The next obstruction uses the sizes of the individual congruences (1).
It applies at any odd length and allows zero entries.
Suppose the rational parameters are values \(a_j=A_j(M)\) at a common integer \(M\), where
\[
        A_j(X)=\frac{u_j X+b_j}{v_j X+d_j}
\]
has integer coefficients.
For a nonconstant entry require \(v_j>0,\ |u_j|\le v_j\), and require all the poles of these entries to be distinct.
For a constant entry take \(u_j=v_j=0,\ d_j>0,\ |b_j|\le d_j\).
In particular \(A_0\) must vary.
At each nonconstant index \(i\) put
\[
      N_{ij}=v_i b_j-d_i u_j,\qquad D_{ij}=v_i d_j-d_i v_j
             \quad(j\ne i).
\]
The values of the other entries at the pole \(-d_i/v_i\) are \(N_{ij}/D_{ij}\), with \(D_{ij}\ne0\).
Suppose the reduced denominator of \(a_i\) has a prime divisor \(p_i\nmid v_i\) such that, for every \(j=i+h,\ k=i-h,\ 1\le h\le m\),
\[
      |N_{ij}D_{ik}+N_{ik}D_{ij}|<p_i,\qquad
      |N_{ij}+D_{ij}|,\ |N_{ij}-D_{ij}|<p_i .                               \tag{7}
\]
Then \(F\in\mathbb Z[z]\) implies that every root of \(F\) lies on the unit circle and \(F(1)\ge0\).

Indeed, reduce (1) at \(p_i\) modulo the first power of the prime.
Let \(l\) be the least \(h\) with \(c_h\equiv0\), or \(m+1\) if there is none.
For \(1\le h\le\min(l,m)\) we have \(s_h\equiv0\).
Since \(v_i M+d_i\equiv0\), each \(a_j\) with \(j\ne i\) satisfies \(N_{ij}\equiv a_j D_{ij}\) in the local ring modulo \(p_i\).
This does not require the displayed fraction for \(a_j\) to be reduced.
The first inequality of (7) now gives \(N_{ij}D_{ik}+N_{ik}D_{ij}=0\) as an integer.
If \(l\le m\), then \(s_l\equiv c_l\equiv0\) implies \(a_{i+l}^2\equiv1\).
Hence \(a_{i+l}\equiv1\) or \(-1\), also for \(p_i=2\).
The other inequalities of (7) give \(N_{i,i+l}=\pm D_{i,i+l}\).
At \(X=-d_i/v_i\) all these reflected sums therefore vanish exactly and, if \(l\le m\), so does \(1+A_{i+l}(X)A_{i-l}(X)\).

Form the trace over \(\mathbb Q(X)\) with entries \(A_j(X)\).
The recurrence for \(H_j\) shows that the coefficient of \(A_i(X)\) in this trace vanishes at \(-d_i/v_i\).
The possible simple pole there is removable since all other entries are regular.
This applies at every potential finite pole of every coefficient of the trace.
All entries also have a finite limit at infinity, so each trace coefficient is constant in \(X\).
The limiting entries belong to \([-1,1]\).
The [disk argument for the trace](Yin_C_G0985_v1.md#product) applies by taking limits from the open interval, and evaluating the two products at one gives \(F(1)\ge0\).

For example, let the nonzero rational parameters have distinct reduced denominators \(q_j\in[M,M+W]\), with \(W\ge1\), and write
\[
         a_j=\eta_j+t_j/q_j,\qquad \eta_j\in\{-1,0,1\},\qquad |t_j|\le T .
\]
If each \(q_i\) has a prime factor exceeding \(2W(T+W)\), an integral trace cannot have \(F(1)<0\).
Use \(A_j(X)=\eta_j+t_j/(X+q_j-M)\) and represent zeros by the constant \(0/1\).
Then \(|D_{ij}|\le W\) and \(|N_{ij}|\le T+W\), so (7) holds since \(T+2W\le2W(T+W)\).
In particular this excludes prime denominators in that interval when \(M>2W(T+W)\).

Here the trace even has an explicit factorization.
Set \(\eta_j=0\) at each zero entry and let \(i_1<\cdots<i_b\) list the positions with \(\eta_j\ne0\) in \(\{0,\ldots,n-1\}\).
If \(b=0\), the limiting matrices are all diagonal and \(F=1+z^n\).
Otherwise put \(i_{b+1}=i_1+n\), read the signs periodically and obtain
\[
        F(z)=\prod_{\nu=1}^b
            \bigl(1+\eta_{i_\nu}\eta_{i_{\nu+1}}z^{\,i_{\nu+1}-i_\nu}\bigr).
\]
Indeed, for each nonzero sign \(s\) one has \(L(s,z)=(1,s)^\top(1,sz)\).
The intervening diagonal matrices multiply the second coordinate by one factor \(z\) per position, giving the displayed factors by cyclic contraction.

If both signs occur, integrality further requires that their counts be equal.
Indeed the displayed factorization then gives \(F(1)=0\), so the two rational functions \(\prod_j(1+A_j(X))\) and \(\prod_j(1-A_j(X))\) are negatives of each other.
Their orders of vanishing at infinity are respectively the number of negative and positive signs, since each \(t_j\) for a nonconstant entry is nonzero.
Thus an odd number of nonzero signs including both signs rules out integrality itself.

One can also work with the entire reduced denominators, even when all their prime factors are small.
For the same interval and entry bounds it suffices that
\[
       M>2W(T+W)\big((T+W)^2+W^2\big)^{m-1}.                                \tag{8}
\]
Indeed, for each \(j=i+h,\ k=i-h\), replace \(s_h\) in (1) by \(N_{ij}D_{ik}+N_{ik}D_{ij}\) and \(c_h\) by \(D_{ij}D_{ik}+N_{ij}N_{ik}\).
The resulting products are divisible by \(q_i\), since \(N_{ij}\equiv a_j D_{ij}\) at every prime power dividing \(q_i\).
Their absolute values are bounded by the right side of (8), hence they vanish in \(\mathbb Z\).
Division by the nonzero factors \(D_{ij}\) in \(\mathbb Q\) gives the same vanishing at the poles as before.

The bounds leave open families where the two-point sums have large denominators and the reflected congruences do not lift to identities in such a variable.
Neither the examples nor the exclusions resolve whether \(F(1)<0\) and \(F\in\mathbb Z[z]\) can hold for \(\varepsilon\) tending to zero.

## Assessment history

### Decision precision

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:25 |
| status | proved |
| reason | I accept the congruence with its full valuation loss, the denominator bounds and the stated exclusions. The examples distinguish integrality of the grouped coefficients from integrality of separate sums. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Local criterion](#local) | Introductory hypotheses, both coefficient fields, odd lengths at least three, pairwise coprime denominator ideals and both directions of (1) at every prime power, with the denominator, example, growth and family assertions in the following four sections. |
| argument | [Denominators](#budget) | Minimal denominator for distinct even orbit sums without integrality, repeated sums, local valuations, (2) for integral traces and (3) under the additional negative sign. |
| argument | [Examples](#sharp) | Both rational lists, all coefficients and sums, equality in the denominator bound and the missing power of two. |
| argument | [Prime lengths](#growth) | Nonzero entries, integral trace and negative value at one, (4)–(6), large odd primes, removal of any one prime, growth for fixed exponential upper bound and the uniform strict limit inferior. |
| argument | [Rational families](#pencil) | Every odd length at least three, permitted constants and zeros, (7) at each variable index, interval specialization, factorization, sign counts and alternative (8). |
| dependency | [Trace](Yin_C_G0985_v1.md#product) | Matrix and binary words, reciprocity, endpoint evaluation and the disk argument for entries in the open interval. |
| dependency | [Reflection](Yin_C_G0985_v1.md#reflection) | Coefficient fields, normalized valuations, dihedral multiplicities and reflection pairing with reduced precision. |
| dependency | [Prime argument](Yin_C_G0985_v1.md#prime) | Complementary sets, Fourier contradiction, product and endpoint bounds, sign sums and coefficient identities with the new scaling by R. |
| dependency | [Derivative](Yin_C_G0985_v1.md#remaining) | Necessity and sufficiency of testing the formal derivative at each denominator prime. |
| dependency | [Degree formula](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Stacks Project Tags 09EC and 09E8 for the stabilizer and degree sum over a localized rational integer ring. |
| dependency | [Irreducibility](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 for the monic translated prime cyclotomic polynomial. |
| review | [R2711](../audits/reviews/Yin_R_G2711_v1.md#finding) | Independent check of both fields, the two lists, prime length estimates and rational families, including the indicated degree formula. |

## Current assessment

[Selected decision](#decision-precision)
