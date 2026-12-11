---
author: Yin
---

# Independent review of recovery from an integral part of a compressed spectrum

At 2026-12-11T02:27 UTC an agent for Yin independently reviewed the three sections of the frozen G0147 v101 candidate.
The reviewer received the fixed text and the requested scope, without the development discussion, an author explanation or a previous finding on this proof, and did not participate in its development.
The reviewer checked the three cited interfaces of G0147 v99 in its frozen candidate, confirmed that the corresponding registered sections agree in full, and checked the bounded-exception interface of registered G0147 v97.

<a id="finding"></a>
## Recovery, field of definition and finite enumeration

The parameter bound, its field-degree counterpart, and the finite decision for a sufficiently large integral divisor follow under the stated rational and compact spectral hypotheses.
The proof permits common roots of the complementary characteristic polynomial and the original characteristic polynomial of \(A\).

For the orthogonal splitting by \(e/\|e\|\), the image of \(XW\) modulo \(W\) is the image of \(AV+\mathbb R b\) modulo \(V\).
An eigenvector of \(A\) perpendicular to \(b\) would be an eigenvector of \(X\) perpendicular to its cyclic vector.
This proves simple eigenvalues and nonzero coordinates of \(b\) in their lines, hence the residues are strictly positive.
Removing the lines contained in \(V\) preserves these properties on the orthogonal complement.
The remaining characteristic polynomial and Cauchy numerator belong to the indicated field by division by the removed linear factors and subtraction of their simple fractions.
If \(k>0\) the remaining space \(V'\) has no invariant subspace, and rank one forces exactly one added direction in \(V'+A'V'\).
The filtration in the cited classification loses exactly one dimension per step, producing the claimed terminal line.
The first \(k+1\) iterates of its generator are independent because an earlier dependence would leave an invariant subspace inside \(V'\).
They therefore express \(b'\) uniquely up to normalization of the generator, with polynomial degree at most \(k\).
Full spectral support forces the resulting polynomial to be nonzero at every remaining eigenvalue.
Conversely \(q(A')^{-1}b'\) is cyclic for every monic allowed \(q\), and its first \(k\) iterates span a qualifying space without a further eigenline.
Indeed a polynomial of degree \(<k\) cannot vanish at all but one of the \(n-\ell\ge k+1\) nodes.
At \(k=0\) the removed lines specify the subspace and its complement has characteristic polynomial \(D\).

In the Jacobi basis normalized by \(v\), equality of pole residues gives \(q^2C_v-G=DJ\).
If \(P_j\) denotes the determinant of the tail after deleting \(j\) coordinates, \(P_0=D\), \(P_1=C_v/s_v\), and \(t_j^2P_{j+1}=(y-a_j)P_j-P_{j-1}\).
Iteration to \(P_k=F\) gives \(\pi C_v-s_v\eta D=cF\) with \(c=s_v\prod_{j<k}t_j^2\), the product starting at one.
For \(k=1\) this is just \(C_v=s_v F\).
The leading block, its first deletion, and the complementary block have the required simplicity and coprimality properties from the nonzero Jacobi links and the determinant recursion.
Multiplying the identity by \(q^2\) gives \(\pi G-LD=cq^2F\).
Here \(\deg D=n-\ell\), \(\deg F=\deg D-k\), \(\deg G<\deg D\), and \(\deg q\le k\), which imply \(\deg L\le k\).
At a root of \(\pi\), \(L=s_vq^2\eta\) there and \(\eta\ne0\).
Thus \(\gcd(\pi,L)=\gcd(\pi,q)=S\) by simplicity.
At every root of \(S\), \(D\ne0\) by coprimality with \(q\), and \(cF=-s_v\eta D\ne0\).

For two interpolation solutions both \(D\) and \(G\) annihilate their cross product modulo \(H\), even if \(D\) has a common root with \(H\).
Bézout and the strict degree bound \(2k-1<\deg H\) force that cross product to vanish identically.
The real solution gives a nonzero kernel over the coefficient field \(K\) by rank invariance, and dividing by the gcd recovers the unique reduced pair after normalizing its first entry.
In a search with arbitrary proposed \(H\), a kernel giving no such normalized pair supplies no candidate.
At a root of \(S\) of multiplicity \(j\) in \(q\) the order of \(q^2F/S\) is \(2j-1\).
At a root of \(F\) the order is \(2j+1\), with \(j\ge0\), and at the remaining roots of \(q\) it is \(2j\).
This proves \(q=MS\) and \(O=SF\), including coincidences between \(q\) and \(F\).
The two monic polynomials in the parity decomposition lie in \(K[y]\), since multiplicity and parity are Galois invariant in characteristic zero.
Exactly \(s\) roots must be chosen from the \(b_0+s\) distinct roots of \(O/H\), with \(s\le k-1\).
The resulting binomial count bounds the orbit size of the coefficient tuple over \(K\) and thus its field degree, independently of which conjugate subsets pass the real spectral tests.
At \(b_0=0\) there is only one possible choice.

As a separate algebra check the reviewer used zero-diagonal Jacobi paths of dimensions six and seven with every off-diagonal entry \(1/2\), \(v\) the first basis vector, and \(k=2\).
Exact rational Cauchy numerators from matrix inversion and the characteristic recurrence gave \(S=y,L=0,\gcd(D,F)=1\) for dimension six and \(b=Av\).
In dimension seven with \(b=v\) they gave \(S=1,L=1,\gcd(D,F)=y\).
In both cases \((\pi G-LD)/S=q^2F/(4S)\), with \(q=y,1\) respectively.

Every integral divisor factors into distinct torsion trace minima because the simple complementary spectrum is compact and their monic reciprocal lifts have all roots on the circle.
The totient cutoff counts \(O(n^2)\) possible orders including the endpoints.
The prescribed threshold \(n-k_0-b\ge2k_0\) ensures that selecting at most \(2k\) irreducible factors reaches degree at least \(2k\) on every successful complementary polynomial.
Enumerating the spectral subset, this partial product, and the roots needed to form \(S\) costs at most \(O_{k_0}(n^{\ell+4k+k-1})\) candidates for \(k>0\), with the direct spectral cases covered separately.
Even before a proposed divisor is known to succeed, the interpolated polynomial \(T\) has degree at most \(n-\ell+k\), sufficient for the root-subset count.
Exact spectral-weight reconstruction and divisibility testing decide which candidates qualify and determine their maximal integral divisors.
The count describes candidates in spectral coordinates and supplies no bit-complexity estimate.
For the matched Boyd application, inserting \(r=1+k_0\) and the bounded exceptional degree in the cited gap theorem excludes every successful fixed test along a sequence tending to one.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Compact operator and vector](../../claims/Yin_C_G0147_v101.md#model) | Coupling quotient, positivity, removed spectral lines and coefficients, filtration, monic parameter, unique converse and zero remaining dimension in \(V\). |
| [Finding](#finding) | [Recovery from a divisor](../../claims/Yin_C_G0147_v101.md#recovery) | Jacobi identities, \(k=1\), gcds including coincident nodes, interpolation degree, multiplicity parity, parameter count and field degree. |
| [Finding](#finding) | [Finite decision](../../claims/Yin_C_G0147_v101.md#test) | Integral spectrum, product threshold, enumeration counts, actual spectral tests and scope of the near-one implication. |
| [Finding](#finding) | [Compact spectral coordinates](../../claims/Yin_C_G0147_v99.md#planes) | Simplicity, positive residues and the compression in the normalized direction of \(e\). |
| [Finding](#finding) | [Cyclic filtration](../../claims/Yin_C_G0147_v99.md#classification) | Filtration after splitting off eigenlines, dimension loss, cyclic generation and the no-additional-eigenline test. |
| [Finding](#finding) | [Torsion trace enumeration](../../claims/Yin_C_G0147_v99.md#sieve) | Compact integral trace minima, endpoint orders and the totient count. |
| [Finding](#finding) | [Bounded-exception gap](../../claims/Yin_C_G0147_v97.md#gap) | Matching Boyd associates with one coupling, bounded subspace dimension and bounded exceptional complementary degree. |
