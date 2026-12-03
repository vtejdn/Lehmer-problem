---
author: Yin
---

<a id="lou97-u001"></a>
# Cyclotomic resultants and the linear factors

Write \(\Phi_m\) for the monic cyclotomic polynomial and use \(\operatorname{Res}(F,G)=\prod_{F(\alpha)=0}G(\alpha)\) for monic \(F\), counting roots with multiplicity.
For \(m>n>1\), the theorem on p. 75 gives
\[
 \operatorname{Res}(\Phi_m,\Phi_n)=
 \begin{cases}
 p^{\varphi(n)},&m=np^a\quad(p\text{ prime},\ a\ge1),\\
 1,&\text{otherwise}.
 \end{cases}
\]
Louboutin attributes the theorem to Apostol and Diederichsen. [Theorem and product formula, p. 75](../../../literature/pdf/Lou97.pdf#page=1)

For \(m>1\), the proof of Lemma 1 gives \(\Phi_m(1)=p\) when \(m\) is a positive power of \(p\), and \(1\) otherwise.
This is \(\operatorname{Res}(\Phi_1,\Phi_m)\) since \(\Phi_1=X-1\).
Reversing the arguments multiplies the resultant by \((-1)^{\varphi(m)\varphi(n)}\).
Thus the absolute-value formula extends to \(m>n\ge1\), with the unique negative ordered value \(\operatorname{Res}(\Phi_2,\Phi_1)=-2\).
Equal indices give zero. [Lemma 1, p. 76](../../../literature/pdf/Lou97.pdf#page=2)

On 3 December 2026 UTC the inspecting agent checked the theorem, both lemmas and the final exponent in the publisher's edition.
In the last line of the proof of Lemma 2, with \(n=Np^b\), \((N,p)=1\), and \(m=np^a\), the number of admissible \(v\) for each admissible \(u\) is \(\varphi(n)/\varphi(N)=\varphi(p^b)\).
Indeed, the congruence fixes one unit class modulo \(N\), and the class modulo \(p^b\) can be any unit.
The printed identification of this count with \(\varphi(p^{a+b})\) is a typographical error.
The stated count in Lemma 2 is correct, and on p. 77 the exponent is \(\varphi(m)\varphi(n)/(\varphi(N)\varphi(p^{a+b}))=\varphi(n)\), since \(m=Np^{a+b}\). [Lemma 2, p. 76](../../../literature/pdf/Lou97.pdf#page=2) · [Final exponent, p. 77](../../../literature/pdf/Lou97.pdf#page=3)
