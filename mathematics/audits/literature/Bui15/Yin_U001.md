---
author: Yin
---

# Buium's Fermat quotient on the unramified coefficient ring

<a id="bui15-u001"></a>
## Section 1, printed page 246

Let \(p\) be a prime and \(k=\overline{\mathbb F}_p\).
Buium takes \(R\) to be the \(p\)-adic completion of the ring obtained by adjoining all roots of unity of order prime to \(p\) to \(\mathbb Z_p\).
This is \(W(k)\), the complete unramified discrete valuation ring with residue field \(k\) and uniformizer \(p\).
Its arithmetic Frobenius \(\phi_p\) is the unique ring automorphism lifting \(x\mapsto x^p\) on \(k\).
For \(u\in R\) the source defines
\[
                 \delta_p(u)=\frac{\phi_p(u)-u^p}{p}\in R .
\]
Divisibility of the numerator by \(p\) follows from the residue-field identity.
The domain includes nonunits, and the operator is generally nonadditive. [Journal edition, p. 246, first paragraph](../../../literature/pdf/Bui15.pdf#page=2)

In the expansion \(u=\sum_{i\ge0} c_i p^i\), take \(c_i\) to be zero or the Teichmüller representative of its nonzero residue.
Then \(\phi_p(u)=\sum_{i\ge0}c_i^p p^i\).
At \(p=2\), uniqueness of these digits uses roots of unity of odd order, since the unrestricted phrase “roots of unity” on the printed page would also allow \(-1\), whose residue equals that of \(1\).
This choice gives the canonical digits for all \(p\).

In particular the formulas restrict to \(W(\mathbb F_{p^f})\), the ring of integers of a finite unramified extension of degree \(f\), because its Teichmüller digits are stable under the indicated \(p\)-th power map.
There \(\phi_p^f\) is the identity, whereas the operator in the numerator uses the single Frobenius \(\phi_p\).
On \(\mathbb Z_p\) it specializes to \((u-u^p)/p\).
For a unit in \(\mathbb Z_p\) this equals \(-u\,(u^{p-1}-1)/p\), fixing the sign and factor relative to the usual normalized unit quotient.
These restrictions to finite unramified extensions follow from the displayed digit formula. [Inspected edition](readme.md#edition)
