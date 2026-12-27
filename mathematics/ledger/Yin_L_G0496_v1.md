---
author: Yin
---

# Near equality for return degrees and a short cofactor on two residue classes

<a id="question"></a>
## Can the sharp examples occur on shrinking records?

I tested the equality case of [the adjusted degree sum](../claims/Yin_C_G0345_v1017.md#statement) for Sheng Yin on 27 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
These are exploratory deductions without independent review of the extension to records.
They use the earlier [two-class gap](../claims/Yin_C_G0345_v910.md#statement) at its stated scope.

Let \(P\) be a hypothetical strict record of degree \(d\) and sufficiently small positive total natural logarithmic Mahler measure \(\mu\), with root \(\alpha\).
Use [irreducibility, reciprocity, the unit property and preservation of degree on all positive powers](../claims/Yin_C_G0345_v1010.md#images).
For \(q\ge5\) and \(1\le j<q\), let \(R=U/V\) attain the minimum adjusted degree \(e_j\) in C345 v1017, with \(U,V\) coprime over \(\mathbb Q\) and jointly primitive over \(\mathbb Z\).
Write
\[
             F(T)=U(T^q)-T^j V(T^q),\qquad
             F_0(T)=T^{-\operatorname{ord}_0 F}F(T).
\]
Its two classes are disjoint, so it is primitive and
\[
                      \deg F_0=q e_j .                               \tag{1}
\]
Indeed the only common factor of \(U^q\) and \(Z^jV^q\) is a power of \(Z\), up to scalars.
Its degree is \(\min(q\operatorname{ord}_0U,j+q\operatorname{ord}_0V)\).
The maximum of the two degrees before this cancellation is the largest exponent of \(F\).
This gives (1).
Since \(F_0(\alpha)=0\), monic division gives \(F_0=P Q\) with \(Q\) integral and primitive.

<a id="short"></a>
## Low degree and the shape of the cofactor

If \(q e_j<2d\), then \(\gcd(j,q)=1\).
Otherwise every exponent of \(F_0\) is a multiple of \(g=\gcd(j,q)>1\), giving a polynomial of degree less than \(d\) vanishing at \(\alpha^g\).
For \(d>10\) we also have
\[
            \deg R\le e_j+j/q<2d/q+1<d/2 .
\]
This follows from multiplication by \(Z^j\) in the adjusted function.
Reciprocity gives \(R(\alpha^{-q})=\alpha^{-j}\), so
\(R(Z)R(Z^{-1})=1\) identically.
Indeed the cross difference after clearing the reversal has degree at most \(2\deg R<d\).
In the rational Laurent ring the two reduced pairs \((U(Z^{-1}),V(Z^{-1}))\) and \((V(Z),U(Z))\) are proportional by a unit \(c Z^a\).
Inverting twice gives \(c^2=1\).
Hence \(F(T^{-1})=-cT^{qa-j}F(T)\).
In particular \(F_0\) and \(Q\) equal their reversals up to sign.

I obtain the candidate restriction
\[
          q e_j<2d\quad\Longrightarrow\quad
          \deg Q\ge2,\qquad m(Q)\ge c_0-\mu                           \tag{2}
\]
for an absolute \(c_0>0\).
In fact the two classes in \(F_0\) have effective order \(q\), since their difference is congruent to \(\pm j\).
If the constant coefficient has modulus at least two the measure is at least \(\log 2\).
Otherwise adjust the sign and use [C345 v910](../claims/Yin_C_G0345_v910.md#statement) with the class containing the constant term first.
In the exception \(F_0=A(T^q)(1\pm T^b)\) the nontorsion root must annul \(A(T^q)\).
This is impossible since \(\deg A<2d/q<d\).
Thus the measure of \(F_0\) is bounded below, giving the second inequality by additivity.
A primitive constant has measure zero and a primitive linear polynomial equal to its reversal up to sign has root \(1\) or \(-1\) and measure zero.
This excludes degrees zero and one for sufficiently small \(\mu\).

<a id="slack"></a>
## From the sum to one cofactor

Suppose \(q=2t+1\ge5\) and put
\[
          S=\sum_{i=1}^{q-1}e_i,\qquad
          \Delta=qS-t(t+1)d\ge0 .
\]
In the range \(\Delta<d/4\) the [extreme representative argument](../claims/Yin_C_G0345_v1017.md#odd) forces the case with exactly \(t\) unequal sums.
Indeed each other case gave \(S\ge qd/4\).
Take the index \(k\) of the greatest lift and write \(a=e_k\).
We have
\[
       t(d-a)\le S,\quad (t+1)a\le S,\qquad
      -\frac{\Delta}{qt}\le a-\frac{td}q
                         \le\frac{\Delta}{q(t+1)} .
\]
In the negative class the sum of the nonnegative errors \(e_i+e_{k-i}-(d-a)\) is
\[
                         S-t(d-a)\le 2\Delta/q .
\]
The term \(i=-k\) is in this class and equals \(2a+e_{2k}-d\), using residues modulo \(q\).
Thus for \(j=2k\bmod q\ne0\),
\[
                  q e_j\le d+(2+2/t)\Delta\le d+3\Delta<2d .
\]
In particular equality \(\Delta=0\) would violate (2).
More generally a small defect forces an integral cofactor of degree at most \(3\Delta\) and measure bounded away from zero.

This is only a restriction near the sharp universal lower bound.
It gives no reason for a record to approach that bound.
Even when \(\Delta\) is small, a bound on the degree of \(Q\) alone does not bound its coefficients or show \(m(Q)=o(1)\).
A further test is whether the specific return determines any upper estimate for \(m(Q)\) when its support is restricted by \(P Q\) lying in these two classes.
