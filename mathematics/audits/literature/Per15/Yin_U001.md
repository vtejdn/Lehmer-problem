---
author: Yin
---

<a id="per15-u001"></a>
# Prime-power radical degrees in a cyclotomic extension

<a id="divisibility"></a>
## Divisibility modulo roots of unity

Fix a number field \(K\) and an odd prime \(p\).
In [Definition 7, page 4](../../../literature/pdf/Per15.pdf#page=4), Perucca calls \(b\in K^\times\) strongly indivisible at \(p\) if no product of \(b\) with a root of unity in \(K\) is a \(p\)-th power in \(K\).
Testing only the roots of unity of \(p\)-power order is equivalent, since taking a \(p\)-th power permutes the roots of a given order coprime to \(p\).
For a nontorsion algebraic unit \(a\) there is a largest integer \(d\ge0\) for which \(a=\xi b^{p^d}\) with \(b\in K^\times\) and \(\xi\) a root of unity in \(K\).
Indeed such \(b\) are units, and the image of \(a\) in the free abelian group of units modulo torsion is nonzero.
At maximal \(d\) every such \(b\) is strongly indivisible.
Lemma 8 on pages 4–5 describes the untwisted and twisted cases, including absorption of the prime-to-\(p\) part of the twist.

<a id="odd-degree"></a>
## Theorem 11 with the full \(p\)-primary torsion absorbed

Write \(K_{p^m}=K(\mu_{p^m})\) and take integers \(m\ge n>0\).
In [Theorem 11(1), Section 4.2, page 6](../../../literature/pdf/Per15.pdf#page=6), the relative degree obtained by adjoining any \(p^n\)-th root of \(a=b^{p^d}\) to \(K_{p^m}\), for \(b\) strongly indivisible, is \(p^{\max(0,n-d)}\).
For case (2) assume \(\mu_p\subseteq K\), write \(p^k\) for the largest order of a \(p\)-power root of unity in \(K\), and take \(m\ge k\).
The theorem treats \(a=b^{p^d}\xi\) with \(d>0\) and \(\xi\) of order \(p^r\) where \(r>\max(0,k-d)\).
It gives relative degree \(p^{\max(0,n-d,n+r-m)}\).
The [proof on page 7](../../../literature/pdf/Per15.pdf#page=7) deduces this degree from the strongly indivisible case and the cyclotomic contribution of the twisting root of unity.

For \(n=e\), \(m=e+k\), one has \(r\le k\) and the term \(n+r-m\) is nonpositive.
The degree is \(p^{\max(0,e-d)}\) in both cases.
Equivalently, every root of unity in \(K\) has a \(p^e\)-th root in \(K_{p^{e+k}}\), so case (1) applied to \(b^{p^d}\) gives the same formula directly.
When \(k=0\), the untwisted case suffices.
These statements concern the Kummer degree for each fixed \(K,a\).
Converting this degree to a relative prime-ideal density uses the Chebotarev density theorem, with the comparison field and splitting condition specified by the consumer.

The inspection covered the cited definitions, the alternatives of Lemma 8 and both parts of Theorem 11 in the [preprint edition](readme.md#edition).
The supporting Kummer-theoretic lemmas and the paper's subsequent densities for the order of a reduction were outside the proof inspection.
