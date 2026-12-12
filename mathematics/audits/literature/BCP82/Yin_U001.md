---
author: Yin
---
# Restricted composition factors and primitive group orders

<a id="bcp82-u001"></a>
<a id="composition-factors"></a>
## The exponent in the 1982 result

Theorem 1.1 fixes a positive integer \(c_0\) and gives \(|G|\le n^{c(c_0)}\) for a primitive permutation group \(G\) of degree \(n\) whose composition factors belong to the simple-group list on p. 161.
That list includes cyclic groups of prime order, alternating groups \(A_k\) with \(5\le k\le c_0\), classical groups of dimension at most \(c_0\), exceptional groups of Lie type, and all nonabelian simple groups of order at most \(c_0\).
The theorem states the existence of the exponent for this class. [Journal edition](readme.md) · [Definition on p. 161](../../../literature/pdf/BCP82.pdf#page=1) · [Theorem 1.1 on p. 162](../../../literature/pdf/BCP82.pdf#page=2)

For \(C\ge6\), Lemma 2.2 bounds the order of a permutation group of degree \(n\) by \(C^{n-1}\) when it has no alternating composition factor of degree greater than \(C\).
For a primitive group of degree \(n>C\), the hypothesis excludes containment of \(A_n\), allowing the proof to use the order bound \(4^n\).
The imprimitive and intransitive cases split into induced actions and kernels in the induction. [Lemma 2.2 on p. 163](../../../literature/pdf/BCP82.pdf#page=3)

Proposition 2.5 uses this estimate on the permutation quotient acting on the \(m\) simple direct factors of a nonabelian socle.
Taking \(c_0\ge6\), the bound \(c_0^{m-1}\) on this quotient is polynomial in \(n\) because \(m\le\log_5 n\).
In the linear case, Theorem 3.2(b) uses the estimate on the permutation group induced on the subspaces of an imprimitivity decomposition, giving the factor \(c_0^{\ell-1}\) for \(\ell\) subspaces in condition (3).
In the primitive linear case, the action on the simple factors of \(H^\ell\) similarly gives the factor \(c_0^\ell\) in the bound for \(\lvert\operatorname{Aut}_G(H^\ell)\rvert\).
The paper completes Theorem 1.1 using Proposition 2.5 and the linear-group order bound of Corollary 3.3. [Proposition 2.5 on p. 164](../../../literature/pdf/BCP82.pdf#page=4) · [Theorem 3.2(b) on p. 166](../../../literature/pdf/BCP82.pdf#page=6) · [Case (c2) and Corollary 3.3 on pp. 167–168](../../../literature/pdf/BCP82.pdf#page=7)

Liebeck and Shalev's 2003 survey states the consequence for a primitive group with no \(A_d\) section and reports an exponent \(O(d\log d)\) obtainable from the 1982 proof.
Immediately after Theorem 3.1 they credit an unpublished proof of the linear exponent to Pyber.
Their own 1999 Theorem 1.4 proves the linear bound for the size of a base, which also proves the linear order exponent. [Survey, §3, p. 3](../../../literature/pdf/LS03--author.pdf#page=3) · [Liebeck–Shalev base-size theorem](../LS99/Yin_U001.md#base)
