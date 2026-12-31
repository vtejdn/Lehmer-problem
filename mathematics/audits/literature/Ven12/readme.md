# Venkataramana on monodromy of cyclic coverings

<a id="overview"></a>
## Unaudited discovery overview

Venkataramana studies the action of the pure braid group on homology for a cyclic cover of the projective line.
The arithmeticity theorem in the [abstract](../../../literature/pdf/Ven12.pdf#page=1) has restrictions on ramification and on the number of branch points compared with the covering degree.
The [contents](../../../literature/contents/Ven12.md) locate the free group action, the Gassner representation, the specialization to roots of unity and the geometric application.
I used [arXiv:1204.4778v3](https://arxiv.org/abs/1204.4778v3), dated 22 June 2013, following the first posting on 21 April 2012.
The 47-page [versioned original](https://arxiv.org/pdf/1204.4778v3) acquired on 31 December 2026 UTC has SHA-256 `cdc7d4f9a2a05a5f855a3832e26d065895f1ad973b5b208c3aca71c9ed2a2da7`.
The inspection below concerns the coordinate conventions.
I did not audit the arithmeticity argument or compare the printed journal edition.

<a id="moves"></a>
## Adjacent colors and the invariant line

I checked the notation and Lemma 13 on [pages 20 and 21](../../../literature/pdf/Ven12.pdf#page=20), including the calculation with the full braid generators in its proof.
The convention is \(e_i=(1-X_i)v_i\).
The action of \(s_i\) on coefficients interchanges \(X_i\) and \(X_{i+1}\).
On the basis it sends \(v_i\) to \((1-X_i)v_i+X_i v_{i+1}\), sends \(v_{i+1}\) to \(v_i\) and fixes the other basis elements.
If the old colors at these positions are \(t,u\), evaluate the new coefficients at \(u,t\).
The interchange in the coefficients then restores their old values \(x,y\), while \(X_i\) in the image of the basis vector takes the new value \(u\).
The resulting column of coordinates is \(((1-u)x+y,ux)\).

The differences \(\epsilon_i=v_i-v_{i+1}\) of [Lemma 14](../../../literature/pdf/Ven12.pdf#page=21) span the kernel of the coordinate sum.
Writing \(\pi_0=1\) and \(\pi_i=X_1\cdots X_i\), the vector in [equation (7)](../../../literature/pdf/Ven12.pdf#page=23) has coordinates \(\pi_{i-1}(1-X_i)\).
Their sum is \(1-\pi_{n+1}\), the last coefficient in [equation (10)](../../../literature/pdf/Ven12.pdf#page=24) in the basis ending in \(v_{n+1}\).
When the full product is one, the coefficients in the difference basis are \(1-\pi_i\).
This also gives the vector in the statement of [Lemma 20](../../../literature/pdf/Ven12.pdf#page=30) directly from (7).
In the later expanded display for \(v\) in the proof of that lemma, the coefficient of \(e_{n+1}\) is printed with a product through \(t_{n+1}\).
Here the product through \(t_n\) follows from (7).

I also compared the matrix of the skew Hermitian form on [page 25](../../../literature/pdf/Ven12.pdf#page=25) and the setting of the specialization on pages 30 and 31.
The matrices for varying colors, the Hermitian sign convention, the ranks and the spectral estimates used here require their own checks.
No irreducibility assertion for arbitrary lists of nonidentity roots follows from this comparison with the primitive specialization.
