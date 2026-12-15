---
author: Yin
---

<a id="ked26-u001"></a>
# Equal indices and the winding proof of Lemma 5.1

I checked the [published edition](readme.md#edition) on 15 December 2026.
In [(4.3), printed p. 8](../../../literature/pdf/Ked26.pdf#page=9), \(w^2-(X-1)w+X=0\).
With \(s=w-1\) this gives \(X=3+s+2/s\) and \(X-w-2=2/s\).
In particular \(g_{j,j}=s^j+(2/s)^j\), including \(2\) at \(j=0\).
For a monic real \(Q(z)=\sum_{j=0}^k a_j z^j\) and \(n\ge k\), [Lemma 5.1, (5.2)](../../../literature/pdf/Ked26.pdf#page=10) uses \(P_n=\sum_{j=0}^k a_j g_{n-k+j,j}\).
At \(n=k\) this is exactly \(Q(s)+Q(2/s)\).
The lemma assumes the roots of \(Q\) are strictly inside the disk of radius \(\sqrt2\).
The conclusions concern the real simple roots on \([3-2\sqrt2,3+2\sqrt2]\), interlacing and the endpoint ratios.

<a id="phase"></a>
## Angle and interlacing

The [proof on printed p. 10](../../../literature/pdf/Ked26.pdf#page=11) refers back to the [angle in Ked24](../Ked24/Yin_U001.md#angle).
With the displayed choice \(w=e^{\pi i\theta}\sqrt{x(\theta)}\) and positive real square root, at \(\theta=0\) one has \(x=3-2\sqrt2\) and \(w=\sqrt2-1\).
But the quadratic at that \(x\) has the repeated root \(1-\sqrt2\).
The test \(n=1,k=0,Q=1\) in (5.4) therefore gives opposite signs on its two sides.
In the radian parametrization with \(y=e^{i\theta}\), \(s=(xy+1)/(x-1)\) gives \((s+1)^2=xy\) by \(x+x^{-1}-4=y+y^{-1}\).
The branch \(s+1\) starts positive at \(-2\pi\) and is negative at zero.
It consequently equals \(-e^{i\theta/2}\sqrt x\) for the continuous parametrization.

The use after (5.4) of odd multiples of \(\pi\) to count real-part zeros fails for the same reason as in [the earlier proof](../Ked24/Yin_U001.md#phase).
A nonzero number at any of those arguments is negative real.
The later interlacing argument on the same page also uses these phase levels.
Neither the incorrect levels nor the printed choice of \(w\) enters the algebraic specialization above.

<a id="specialization"></a>
## The display after (5.7)

In [Remark 5.6, printed p. 11](../../../literature/pdf/Ked26.pdf#page=12), (5.7) itself follows at once from \(s=-x\) in \(g_{n,n}\).
In the next display take \(k=1\) and \(Q(z)=z\), with root zero as allowed.
Then \(P_1(X)=X-3\) and the left side is \(x^2+2\), but the displayed right side is \(3x\).
In fact the summand before multiplication by \(a_j\) must be \((-x)^{k-j}(x^{2j}+2^j)\) by (5.7).
This discrepancy does not affect (5.2).
I also inspected [Remark 5.9, printed p. 12](../../../literature/pdf/Ked26.pdf#page=13) on the integral image.
The [reconstruction in C345 v938](../../../claims/Yin_C_G0345_v938.md#reconstruction) uses the invariant Laurent coefficients directly.

The [independent review of the construction](../../reviews/Yin_R_G1881_v1.md#finding) identified the real-part and post-(5.7) problems.
They are local errors in the argument and a displayed formula.
They do not refute the root-location conclusion.
No extension of the lemma to two exterior roots is being accepted on the authority of this source.
I have not audited the irreducibility, abelian variety or other sections outside these uses.

<a id="zero"></a>
## Sign of the value at zero for higher indices

The opening parenthesis on [printed p. 10](../../../literature/pdf/Ked26.pdf#page=11) asserts \(P_n(0)=(-1)^nQ(-2)\) for \(n>k\).
By (4.3) and (5.2), the two terms being added have the form \((1+s)^{n-k}Q(s)\) for the two choices of \(s\) over \(X\).
At \(X=0\) they correspond to \(s=-1,-2\).
The first vanishes and the second is \((-1)^{n-k}Q(-2)\).
For \(Q(s)=s,\ k=1,\ n=2\) the resulting value is \(2\), whereas the printed expression gives \(-2\).
For even \(k\) the two signs agree.
This additional source issue was identified in [R1886](../../reviews/Yin_R_G1886_v1.md#finding) and checked here by direct substitution.
