---
author: Yin
---

# Reversal of the automatic approximating pair

<a id="question"></a>
## The scalar before cancellation

I checked this identity for Sheng Yin on 27 December 2026 UTC for the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and the [initial approximation test](../strategies/Yin_S_G0025.md#rank).
This is an exploratory calculation without independent review.
It supplements the [dimension count](Yin_L_G0493_v1.md#question) and uses the equations before dividing out any common factors.

For an integral monic reciprocal \(P\) of degree \(2m\), \(m\ge1\), take a nonzero integral solution
\[
           PD=A+z^{2m+1}B,\qquad
           \deg A,\deg D\le m,\qquad \deg B\le m-1 .
\]
Write \(A^*,D^*,B^*\) for reversals padded to degrees \(m,m,m-1\), respectively.
The zero polynomial is allowed for \(B\).
Reversing the identity to degree \(3m\) gives \(PD^*=z^{2m}A^*+B^*\).
Eliminating \(P\) gives
\[
               AD^*-B^*D=z^{2m}(A^*D-zBD^*).
\]
Since the left side has degree at most \(2m\), the bracket is a constant \(c=A_mD(0)\), where \(A_m\) is the coefficient at index \(m\).
Multiplication by \(P\) followed by the two original identities gives
\[
                   AA^*-zBB^*=cP .
\]
Thus on the circle the difference \(|A|^2-|B|^2\) equals \(c z^{-m}P(z)\).

If \(c\ne0\), then \(A,D\) are coprime over the rationals.
A shared root would be nonzero and would also kill \(B\), contradicting the constant bracket.
For another solution the cross difference of the two ratios is divisible by \(z^{2m+1}\) and has degree at most \(2m\), so it vanishes.
Coprimality and \(\deg A=m\) then give uniqueness up to a common scalar.

For \(P=1+z^{2m}\) the coefficient at \(2m\) forces \(D(0)=0\), so cancellation is essential.
For \(P=1-3z^m+z^{2m}\) the choice \(D=3+z^m\) gives \(A=3-8z^m\), \(B=z^{m-1}\), and \(c=-24\).
The second example has fixed positive logarithmic measure, since substitution by \(z^m\) preserves the circle integral.
Neither example models a shrinking sequence.
Even in the unique case the identity gives no bound on the scalar after primitive normalization or on the two measures for the actual records.
