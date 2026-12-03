---
author: Yin
---

<a id="gt10-u001"></a>
# Simultaneous prime values of affine-linear forms of complexity at most two

Corollary 1.7 on [printed p. 1763](../../../literature/pdf/GT10.pdf#page=13) of the [published edition](readme.md#published) proves the asymptotic in Conjecture 1.2 unconditionally for systems of complexity at most two.

<a id="complexity"></a>
## Size and complexity

Write \(\psi_i(x)=a_i\cdot x+b_i\) for \(1\le i\le t\), where \(a_i\in\mathbb Z^d\setminus\{0\}\) and \(b_i\in\mathbb Z\).
Definition 1.1 on p. 1755 excludes systems in which two of the affine forms are rational multiples of one another.
For \(\Psi=(\psi_1,\ldots,\psi_t)\), its size at scale \(N\) is \(\|\Psi\|_N=\sum_{i,j}|a_{ij}|+N^{-1}\sum_i|b_i|\).
In Definition 1.5 on pp. 1759–1760 the complexity is the least integer \(s\ge0\) such that, for every \(i\), the other forms can be covered by \(s+1\) classes and \(a_i\) lies outside the rational linear span of the coefficient vectors in each class.
The complexity is infinite if no such \(s\) exists.
Lemma 1.6 on p. 1761 shows that pairwise nonproportional coefficient vectors give complexity at most \(t-\operatorname{rank}(a_1,\ldots,a_t)\).
The [first and second moments in G0901 v524](../../../claims/Yin_C_G0901_v524.md#moments) use \(1+2j\) such forms of rank \(1+j\) for \(j=0,1,2\), giving complexity at most \(j\) for each fixed residue class and modulus.

<a id="factors"></a>
## Real volume and local factors

Let \(K\subset[-N,N]^d\) be a convex body.
Equations (1.4) and (1.6) on pp. 1756–1757 give the volume and the normalized residue counts
\[
 \beta_\infty=\operatorname{vol}_d\{x\in K:\psi_i(x)>0\text{ for all }i\},
 \qquad
 \beta_p=\left(\frac p{p-1}\right)^t
 \frac{\#\{x\in\mathbb F_p^d:\psi_i(x)\ne0\text{ for all }i\}}{p^d}.
\]
For pairwise nonproportional \(a_i\), Lemma 1.3 on pp. 1757–1758 gives \(\beta_p=1+O_{t,d,L}(p^{-2})\) when \(\|\Psi\|_N\le L\).
Thus a fixed system has a positive singular product \(\mathfrak S=\prod_p\beta_p\) precisely when every prime admits a residue vector at which all the forms are nonzero.

<a id="count"></a>
## Weighted and unweighted counts

Fix \(t,d,L\) and suppose \(\|\Psi\|_N\le L\) and \(\Psi\) has complexity at most two.
With the [von Mangoldt function](../Vau77/Yin_U001.md#prime-exponential-sum) extended by zero on nonpositive integers, formula (1.7) on p. 1757 reads
\[
 \sum_{x\in K\cap\mathbb Z^d}\prod_{i=1}^t\Lambda(\psi_i(x))
   =\beta_\infty\mathfrak S+o_{t,d,L}(N^d).
\]
The passage to formula (1.8) on pp. 1758–1759 removes higher prime powers and the logarithmic weights.
For fixed \(\Psi\) with \(\mathfrak S>0\) and bodies \(K=K_N\) with \(\beta_\infty\asymp N^d\), the number of lattice points at which all \(t\) values are prime is asymptotic to \(\beta_\infty\mathfrak S/(\log N)^t\).
This is a count of parameter vectors in the full body.
An estimate for an individual slice would require additional information since the weighted error is measured on the scale \(N^d\).
I accept Corollary 1.7 at this scope after checking the statements, the normalizations and the passage to the unweighted count.
I did not independently review the proof of the main theorem or its inverse-theorem and Möbius estimates.
