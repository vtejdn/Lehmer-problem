---
author: Yin
---

# Independent review of the removal of one record in the field of a unit

<a id="finding"></a>
## Descent of the differences and the projected unit

At 2026-12-29T09:53 UTC an isolated agent for Yin reviewed the complete [statement and proof of C971 v1](../../claims/Yin_C_G0971_v1.md#statement) before its assessment, at SHA-256 `F04BEF862938C31FC9EFD78906E0A2B64089A3117FC5BD0B1571E32CDC245DA7`.
The reviewer took no part in development and received the fixed argument without proposer discussion or prior conclusions.
The reviewer formed and reported initial findings from the mathematics before consulting the selected assessments and earlier reviews of the inputs.

The argument establishes (1), (2) and all the assertions about the actual unit \(w\).
For each fixed \(M>0\) the degree threshold concerns the reciprocal strict record alone.
The proof applies to every finite Galois \(L_0/\mathbb Q\) satisfying the relative action hypothesis and every unit with the stated decomposition and \(v\ne0\), without a bound on the torsion in the compositum.
Strictness excludes both reduction of degree at unchanged positive measure and a smaller positive measure in the original degree.
Thus compression leaves the reciprocal unit unchanged, the labels are the inverse pairs, and the two coordinate models in C901 v84 apply with \(b\ge9\) eventually.
The oriented zero sums give exactly the block relations, so the sum-zero coordinates are unique.
The \(J\)-fixed space on the coordinate module vanishes by even flips or by transitivity and zero sums.
The other summand is fixed by the normal subgroup \(\operatorname{Gal}(L/L_0)\), whose fixed space is \(G\)-invariant.
This proves uniqueness and its compatibility with \(G\), without assuming that \(v_0\) has a representative in \(L_0\).

The commutator of \((1\,2)(4\,5)\) and \((1\,3)(4\,5)\) gives a three-cycle, and relabelling gives all three-cycles, which generate the alternating group.
Commuting a three-cycle with an even flip involving one moved and one spare position gives a flip on a prescribed pair.
This proves perfection also for the group enlarged by even flips, and hence for the relevant direct products.
Their action on roots of unity is trivial, so any torsion multiplier of a fixed class is a homomorphism to an abelian group and vanishes.

In (3) the first difference retains twice the coefficients at \(i,j\) and the second doubles the \(i\)-term alone.
In (4) the first difference has \(i\)-coefficient \(q_i-q_k\), and \(i\) is the only letter common to the two cycles.
The complementary groups on \(b-1\) or \(b-2\) letters fix the resulting class and therefore its representative.
They can correct the images of two or three designated extra positions by an even permutation, with at least two spare positions for parity.
In (3) a spare position also corrects flip parity, while in (4) fixing \(a_i\) preserves the entire chosen half.
The adjusted automorphism \(\sigma\) commutes with both group elements on the record roots and on \(L_0\), which together generate \(L\).
The first difference of \(\sigma\gamma/\gamma\) has zero class because the relevant coordinates are fixed and \(\sigma v_0-v_0\) is \(J\)-fixed.
The second difference thus equals one, proving invariance under the adjusted and original stabilizers.
Thus the representatives in (3) and (4) belong to \(\mathbb Q(a_i)\) and \(\mathbb Q(a_i,a_l)\), respectively, even for a zero isolated coefficient.
A reduced denominator \(t>1\) on the first line would give a unit of class \([a_i]/t\) by Bézout and hence positive measure at most \(\mu/t\) in degree at most \(d\).
This proves \(4q_i\in\mathbb Z\) and the primitivity used again below.

In (4) any ordered difference is available by choosing three auxiliary letters.
Transitivity on halves and double transitivity within a half transport its representative to the same ordered pair in \(K=\mathbb Q(a_i,a_l)\).
The integer span of \(1\) and all the differences is \((1/s)\mathbb Z\), since after multiplying by \(s\) the integers have greatest common divisor one.
Their unit representatives therefore give \(\xi\) in that field.
The stabilizer of \(a_i\) permutes the other \(b-1\) roots of its half transitively and has no further image of \(a_l\).
The relative norm sums the differences over precisely those roots, giving \(((b-1)[a_i]-\sum_{j\ne i}[a_j])/s=b[a_i]/s\) within this half.
Primitivity gives \(s\mid b\), including \(s=1\).

For any \(x^s=a_i\), the classes of \(x,\xi\) are independent since a relation supported on two letters cannot be a nonzero block constant.
The degree of \(K(x)\) over \(K\) is at most \(s\), and the height sum is at most \((1+2)\mu/(sd)\).
Writing \(D=sd(b-1)\), the monomials through degree \(N=\lceil\sqrt{2D}\rceil\) outnumber \(D\) without any conjugacy hypothesis.
A vanishing rational irreducible factor is nonconstant and has no coordinate factor, so its homogenization defines the projective closure and gives \(\delta\le N\).
Independence excludes every proper torsion coset, including torsion points.
The projective height is bounded above by the sum of the two heights by the local maximum inequality.
The lower bound decreases with \(\delta\), and ambient dimension two and curve dimension one give \(935\cdot2^5=29920\) and exponent \(18\).
With \(F=(29920\log(8d^{3/2}))^{36}\), the bounds \(N\le2\sqrt D\le2d^{3/2}\) thus give \(sd\le36\mu^2(b-1)F\), which implies (1).

The oriented exponents are sums of two integral scaled differences and reverse sign under negation of the block because maximum and minimum exchange.
Their common shift changes the class by zero and the sign rule ensures equivariance of the actual monomial, just as integral signed exponents do in (3).
Consequently the stabilizer of \(\gamma\) fixes \(w\), and \(J\) fixes \(w\) by perfection and \([w]=Qv_0\).
The \(n\) different images of \(v\) yield distinct images of \(\gamma\) over \(\mathbb Q(w)\).
On an occupied block a proper nonempty support or color class has at least \(b\) images since parity can be corrected inside the subset or its complement.
Full signed support gives \(2^{b-1}\ge b\) images.
The \(J\)-average kills \(v\) at each embedding, so the triangle inequality followed by uniform averaging over \(G\) gives \(h(w)\le Qh(\gamma)\) by the unit product formula.
Multiplication by degrees gives (2), even when \(v_0=0\) and \(m(w)=0\).
The oriented bound is \(n/Q\ge b/(2s)\ge d/(72\mu^2 F)\).
In the signed case C901 v150 (2) applies with two roots per label and gives \(n/Q\ge d/(8u)>d/(128\mu^2 F)\).

### Sources and limits

The cited inputs suffice at the checked scopes.
I used the recorded inspection of Smyth's arXiv version 2, pp. 322–327, for the normalization and accepted Amoroso and Viada's published Theorem 1.1, p. 357, and Definition 2.1(iii), p. 360, at the statement and applicability level.
I checked the curve argument and its extension here using the recorded source evidence without a fresh inspection of the original papers or a review of the external theorem's proof.
The earlier splitting fields in C901 v159 illustrate the group hypothesis for increasing record degrees, since smaller compressed degrees cannot match the new record.
The assertion for general \(L_0\) assumes the indicated subgroup inclusion.
I checked the cited project arguments at their uses and reused existing independent coverage for the underlying block and relative action results.
This review covers the whole intermediate proof, with no new audit of the full chains behind those results or of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C971 statement](../../claims/Yin_C_G0971_v1.md#statement) | Both coordinate models, record and relative action hypotheses, all units and nonzero projections, (1), (2) and the torsion endpoint. |
| [Finding](#finding) | [Stabilizers](../../claims/Yin_C_G0971_v1.md#stabilizers) | Perfection, both difference identities, parity corrections, descent of representatives and primitivity. |
| [Finding](#finding) | [Oriented differences](../../claims/Yin_C_G0971_v1.md#oriented) | Transport, common denominator, norm, joint degree, independent point, curve and numerical bounds. |
| [Finding](#finding) | [Removal](../../claims/Yin_C_G0971_v1.md#removal) | Equivariance, actual fields, relative degree, orbit lower bound, height averaging and both constants. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Minimality through degree \(d\) and strict decrease in (9), including degree descent. |
| [Finding](#finding) | [Block hypotheses](../../claims/Yin_C_G0901_v84.md#statement) | Reciprocal strict units at fixed measure ceiling and sufficiently large degree. |
| [Finding](#finding) | [Coordinate modules](../../claims/Yin_C_G0901_v84.md#modules) | Compression, signed basis, canonical halves, common signs and full kernel. |
| [Finding](#finding) | [Relative setting](../../claims/Yin_C_G0901_v159.md#statement) | Earlier splitting fields for distinct increasing record degrees under its size hypotheses. |
| [Finding](#finding) | [Relative action](../../claims/Yin_C_G0901_v159.md#orbits) | Pure alternating permutations and even flips in the example, and the occupied block count for any admissible \(J\). |
| [Finding](#finding) | [Primitive line](../../claims/Yin_C_G0901_v101.md#fields) | Saturation in the actual field, specialized by strictness and checked directly. |
| [Finding](#finding) | [Two-root bound](../../claims/Yin_C_G0901_v150.md#statement) | Equation (2) with compressed degree \(d\), two roots per label and block size \(b\). |
| [Finding](#finding) | [Plane curve](../../claims/Yin_C_G0901_v150.md#curve) | Joint degree argument, height inequality and extension to independent coordinates of different degrees. |
| [Finding](#finding) | [Earlier isolation](../../claims/Yin_C_G0901_v70.md#denominators) | Power by the splitting field's torsion order for comparison only. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, embedding weights and total logarithmic measure. |
| [Finding](#finding) | [Theorem 1.1](../literature/AV12/Yin_U001.md#av12-u001) | Proper rationally irreducible curve, torsion locus, projective height and constants. |
| [Finding](#finding) | [Definition 2.1](../literature/AV12/Yin_U001.md#degree-of-definition) | Set-theoretic degree of definition of the projective closure. |
| [Finding](#finding) | [Block review](Yin_R_G0562_v1144.md#finding) | Existing coverage of the v84 block models and their hypotheses only. |
| [Finding](#finding) | [Relative review](Yin_R_G0562_v1219.md#finding) | Existing coverage of the v159 relative group and occupied block calculation only. |
| [Finding](#finding) | [Curve review](Yin_R_G0562_v1210.md#finding) | Earlier primary statement check and the v150 plane curve and block estimates only. |
