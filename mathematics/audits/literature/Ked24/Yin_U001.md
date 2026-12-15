---
author: Yin
---

<a id="ked24-u001"></a>
# The angle and the real-part test in Lemma 4.1

I checked [the two editions](readme.md#editions) on 15 December 2026.
The root-location assertion of Lemma 4.1 concerns a real monic polynomial \(Q(z)=\sum_{j=0}^k a_j z^j\) with all roots in the closed disk of radius \(\sqrt2\).
For \(n\ge0\) the polynomial \(\sum_j a_j g_{n,j}\) is claimed to have all roots in \([3-2\sqrt2,3+2\sqrt2]\), with distinct roots under the open-disk hypothesis.
The relevant source identities are [the trace identities (2.2)–(2.4)](../../../literature/pdf/Ked24.pdf#page=5).
Use the explicit rational formulas in the indeterminates, without any further assertion about the presentation of the coefficient ring.

<a id="angle"></a>
## The angular parametrization

The [journal proof, printed p. 49](../../../literature/pdf/Ked24.pdf#page=8) and the [preprint v3, p. 5](../../../literature/pdf/Ked24--arxiv-v3.pdf#page=5) use an angle \(\theta\) from \(-2\pi\) to \(2\pi\).
The given real \(x\) satisfies \(x+x^{-1}-4=2\cos\theta\), as follows by squaring the expression for \(x-2-\cos\theta\).
The displayed \(y=e^{2\pi i\theta}\) does not give \(y+y^{-1}=2\cos\theta\).
For example at \(\theta=1\) it gives \(2\), whereas \(2\cos1<2\).

Using \(y=e^{i\theta}\) for the angle in radians also requires attention to the two values specified separately for \(s=(xy+1)/(x-1)\).
For \(\theta\) near \(\pi\), \(x<1\) to the left and \(x>1\) to the right by the prescribed branches.
The identity \((x-1)^2=2x(1+\cos\theta)\) gives \((x-1)/(\theta-\pi)\to1\).
Consequently \(s=-1+x(y+1)/(x-1)\to-1-i\).
At \(-\pi\) the limit is \(-1+i\) by conjugation.
The two special values in the display are interchanged relative to these limits.

<a id="phase"></a>
## The zero count

In [(4.3) and its use on printed p. 49](../../../literature/pdf/Ked24.pdf#page=8), also [preprint v3, p. 6](../../../literature/pdf/Ked24--arxiv-v3.pdf#page=6), the factor whose argument is being counted is \(y^n Q(s)\).
It is nonzero on the proposed circle in the open-disk case.
Its real part vanishes at arguments \(\pi/2+j\pi\), \(j\in\mathbb Z\).
The printed odd multiples of \(\pi\) give strictly negative real part.
Moreover a displacement of \((4n+2k)\pi\) starting at argument zero passes only \(2n+k\) different odd multiples of \(\pi\).
The last sentence using the displacement prints the same endpoint \(2\pi\) twice.
The earlier interval starts at \(-2\pi\).

These local errors affect the given proof, without providing a counterexample to its lemma.
The [review of the integer construction](../../reviews/Yin_R_G1881_v1.md#finding) identified the phase issue in the preprint.
The [root count needed there](../../../claims/Yin_C_G0345_v938.md#proof) is direct, using imaginary-axis crossings of a different polynomial.
It does not invoke Lemma 4.1 for a polynomial with roots outside the disk.
The [related published argument in Ked26](../Ked26/Yin_U001.md#ked26-u001) uses the same parametrization.
I inspected the indicated algebraic and winding passages, without auditing the abelian variety construction or the rest of the paper.
