---
author: Yin
---

# Relative and joint orders of weighted conjugates in C345 v975

## Finding

At 2026-12-26T17:37 UTC I found no mathematical gap in the full [C345 v975 argument](../../claims/Yin_C_G0345_v975.md#statement), including the general criterion, its quartic example and both Salem formulas.
I reviewed the 21,321-byte working candidate with SHA-256 `37BFB7576F4F8B37B15A82659386F47D75AE381B50AE285226CEC8B935014BD7`.
Both relative indices and the joint index can equal one at bounded input measure even when cubing has index five on each root.
This finding addresses the intermediate theorem only.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a separate context with no role in developing or repairing the proof.
I received the fixed locator, digest and scope without development dialogue or a defense.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting prior findings and source inspection records.
I confined mathematical file readings to the text before any assessment history.
The review concerns these arguments and does not select a Claim assessment or decide the Task.

### Traces and relative indices

The identities \(a^k=y^t/z\) and \(b^k=z^t/y\) hold in \(R\) because inverses of algebraic units belong to their generated orders.
The full degrees of the powers give \(\mathbb Q(y,z)=K\), so the index in \(T\) is finite even when generation by a single product is unknown.
Powering is injective on the conjugates and commutes with inversion.
Thus the \(n\) powered traces are distinct and conjugate.
The two Vandermonde ratios in (4) consequently compare full \(\mathbb Z\)-bases of the indicated monogenic orders.

For two different traces, multiplying over the two roots of the second quadratic gives \(r(s_i-s_l)\) at each root \(r\) of the first.
The two values of \(r\) multiply to one.
The powered ratio across the two pairs is therefore \(\Delta_j(s_i,s_l)^2\).
Inside each pair the quotient is \(U_{j-1}(s_i)\), by the quadratic recurrence also at \(j=1\).
This gives (5) with a nonzero integral norm, without replacing either order by its integral closure.
The trace composition for \(j\mid k\) gives \(J_j\mid J_k\).
At \(J_k=1\) the powered traces recover \(u,v\) in \(R\), and every integral factor of the signed trace determinant is a unit.
In particular \(\Delta_k(u,v)^{-1}\in S\) by the unit's integral polynomial.

For each involution \(\sigma\), the difference quotient against \(a-\sigma a\) lies in \(F_\sigma\).
Writing \(Q_j(r,s)=(r^j-s^j)/(r-s)\), I obtain \(e_\tau=abQ_{t-1}(a,b)\) and \(e_{\tau\iota}=(b/a)Q_{t+1}(a,b^{-1})\) for \(y\).
Both are integral by the geometric sum formula and nonzero by power injectivity.
The constant coefficient \(y-e_\sigma a\) is likewise integral and fixed.
The quadratic equations reduce all powers, and linear independence over the fixed field gives free bases over its integers.
The quotient of the orders is additively \(\mathcal O_{F_\sigma}/e_\sigma\mathcal O_{F_\sigma}\).
Thus \(L_\sigma=|N_{F_\sigma/\mathbb Q}(e_\sigma)|\), and \([K:F_\sigma]=2\) gives \(|N_{K/\mathbb Q}(e_\sigma)|=L_\sigma^2\).
Relative traces preserve the orders under \(\sigma\), and taking inverses preserves the generated orders, giving the comparisons with \(b,z\).

The pair in either geometric sum generates \(K\), so its images occur once each.
The complementary ordered pairs form a Galois invariant set whose product of quotients is a nonzero integer.
Both orders of each pair of traces occur in the full product, giving \(J_j^4\).
The prefactors have absolute norm one, so \(L_\sigma^2\mid J_j^4\) and \(L_\sigma\mid J_j^2\), with equality for the full orbit.
Both exponents divide \(k\), including \(t-1=1\) at weight two.

### The four generators

Under \(J_k=1\), one has \(a^{-1}=u-a\) and \(b=ya^{-t}\), and likewise \(b^{-1}=v-b\) and \(a=zb^{-t}\).
This gives both two-term module spans of \(T\), with no freeness assumption over \(R\).
The power recurrences for \(Aa,Bb\) then give \(AT+BT\subseteq R\).
The determinant argument for transferring coprimality is valid because each finite \(S\)-module in question contains \(S\) and is faithful.
The annihilating determinant must vanish in \(S\) although it is one modulo \((A,B)S\).

Writing \(w=ab+(ab)^{-1}\), expansion of \(y+y^{-1}\) gives \(U_{t-1}(u)w-U_{t-2}(u)v\).
Also \(Aw\in R\) since \(AT\subseteq R\).
Consecutive \(U\)'s generate the unit ideal and \(U_k(u)=U_{t-1}(C_t(u))U_{t-1}(u)\) since \(k+1=t^2\).
Thus the two multipliers recover \(w\).
Formal Laurent reduction gives the same coefficients at \((a,b)\) and \((a^{-1},b^{-1})\) in their respective four spanning monomials.
Consequently \(q+q^{-1}\) lies in the span of \(2,u,v,w\) for every monomial \(q\), even without a simultaneous inversion automorphism.
Subtracting \(c^{-1}(q+q^{-1})\) from \(cq+(cq)^{-1}\) and multiplying by \(c\) gives \((c^2-1)q\) in \(R\) for \(c=y,z\).
All four generators therefore send \(T\) into \(R\), proving sufficiency.

For odd \(t\), a common residue zero would give \(y^t/z=z^t/y=yz\) there.
These expressions already belong to \(R\), so reduction does not require reducing \(a,b\).
Equality of the powered traces and invertibility of \(\Delta_k\) force \(u=v\) in the residue field.
On the diagonal \(\Delta_k(u,u)=C'_k(u)=kU_{k-1}(u)\) by an integral polynomial identity.
The vanishing of \(A\) would therefore kill a unit in any residue characteristic.

### Necessity and the quartic test

Degree four over \(\mathbb Q(u,v)\) makes the four spanning monomials independent.
Monic reduction therefore gives exactly (9), including the absence of further integral relations that might obstruct a specialization.
If \(R=T\), reduction at a common zero agrees with its composite with simultaneous inversion on the generators \(y,z\), hence on \(a,b\).
The two reduced roots square to one since they are units fixed by inversion after reduction.
The recurrence gives \(U_{k-1}(2\bar a)=k\bar a^{k-1}\), so \(\bar A=0\) forces \(k=0\) in the field.
In the dual numbers the two infinitesimal factors \(1+\varepsilon,1-t\varepsilon\) preserve the traces of these signs and hence define a map by (9).
Their effects on \(y,z\) have linear coefficients \(t-t\) and \(1-t^2=-k\).
The map agrees with constant reduction on \(R\) but changes \(a\) by \(\bar a\varepsilon\ne0\).
This proves necessity with the stated degree hypothesis and uses no division by two.

At \(t=2\), a common zero of \(A,B\) in a residue field of \(S\) gives signs for \(u,v\).
Equal signs would annihilate \(\Delta_3\), so the signs are opposite and characteristic two is excluded.
In a field extension a root \(\gamma\) of the first quadratic satisfies \(\gamma^3=-\bar u\).
The specialization \((\gamma,-\gamma)\) in (9) makes \(y,z\) signs as well, so (3) fails.
This proves the claimed equivalence with coprimality.

In the quartic example \(u+v=3\) and \(uv=5\), so the discriminants \(-3v,-3u\) each have nonsquare norm \(45\), and their product \(45\) is a nonsquare in the imaginary quadratic trace field.
They give independent quadratic extensions, the quartic minimal polynomial displayed in v975 and total degree eight.
Nonreal traces exclude torsion, and the independent flips isolate each exponent of any torsion relation.
This verifies power stability and separates the eight signed, ordered products, with exchange induced by conjugating the traces and swapping the variables in (9).
Here \(\Delta_3=9-5-3=1\) while both denominators lie in \(3S\), proper since \(1/3\) is not integral.
Thus the two relative equalities coexist with a proper joint order.

### Salem specialization and the cubing index

The prime construction in v967 works because a prime divisor of \(\Phi_{30}(A)>1\) for \(A\) divisible by 30 and the listed primes divides neither \(A\) nor 30.
Separability of \(X^{30}-1\) forces order 30 at that new prime.
For the resulting \(60\mid N\), I checked the negative completion of v131.
The cubic has discriminant \(-23\) and its nonreal pair has modulus \(\theta^{-1/2}\).
Rouché on the unit circle for \(X^Ng-\lambda g^*\), \(0<\lambda<1\), leaves room for at most one exterior root at \(\lambda=1\) by continuity.
For \(F_N=X^Ng-g^*\), the simple root at one with derivative \(7-N<0\) and the sign \(F_N(\theta)>0\) locate the exterior root in \((1,\theta)\).
Its inverse belongs to the same factor by the unit norm, and Kronecker applies to every remaining factor.
The sign \(F_{N+1}(\alpha_N)=(\alpha_N-1)g^*(\alpha_N)<0\) gives increase, and \(g(\alpha_N)=\alpha_N^{-N}g^*(\alpha_N)\) gives the limit.

I checked the three eliminants by integer polynomial multiplication and reduced \(X^j g-g^*\) modulo the candidate cyclotomic polynomials for a full period.
The primitive substitutions have exponents \(2\) for odd order, \(1+d/2\) for \(4\mid d\) and \(2+d/2\) for \(d\equiv2\bmod4\), each coprime to its order \(d\).
The only possible orders besides one are \(3,5,12,30\), with unique residues \(1,2,4,6\), respectively.
None admits \(60\mid N\).
The root one is simple, giving precisely the irreducible \(P_N\) of degree \(2n\).

The unique exterior conjugate precludes torsion quotients by transitivity.
Compression is trivial and the transitive action on a prime number \(n\) of inverse pairs has no proper nonsingleton block.
Thus v270 at the fixed ceiling \(\log\theta\) supplies the natural \(A_n\) for sufficiently large \(n\).
Complex conjugation fixes the real pair pointwise and inverts the others.
Multiplying two Galois conjugates of complex conjugation with different exceptional pairs realizes any double flip.
There are enough spare labels both to correct permutation parity and to balance a sign.
All ordered pairs with independent signs occur, and exchange and simultaneous inversion restrict to commuting automorphisms of \(K\).
Sending any chosen representative to the exterior root puts all the other representatives on the unit circle, forcing its exponent in any torsion relation to vanish.
The two weight magnitudes therefore distinguish the ordered roots, giving \(4n(n-1)\) distinct conjugates of \(y\).
Exchange preserves the stabilizer, and the recovered cubes generate the original individual fields, proving both field equalities.
The four sign choices fixing \(u,v\) also give degree four over the trace field here, though sufficiency does not need it.

With \(F=F_N\) and a primitive cube root \(\zeta\), the relations \(\zeta^N=1\) and \(1+\zeta=-\zeta^2\) give
\[
 F(\zeta r)-F(r)=-(\zeta-1)r^2(r^{N-1}+\zeta^2).
\]
The roots of \(X^{N-1}+\zeta^2\) are \(\zeta w\) with \(w^{N-1}=-1\).
Since \((\zeta w)^N=-w\), one gets \(F(\zeta w)=(w^3-1)(1-w)+(\zeta+\zeta^2)w^2=-\Phi_{10}(w)\).
Interchanging the two monic root products in absolute value thus gives \(\prod_{F(r)=0}|r^{N-1}+\zeta^2|=\prod_{w^{N-1}=-1}|\Phi_{10}(w)|\).
Since \(10\mid N\), the last product is \(\prod_{\Phi_{10}(\xi)=0}|1+\xi^{-1}|=\Phi_{10}(-1)=5\).

Thus \(\prod_{F(r)=0}|F(\zeta r)|=5|\zeta-1|^{N+3}\) because the roots have product of modulus one.
In the expansion over ordered pairs the \(N+3\) diagonal factors contribute exactly \(|\zeta-1|^{N+3}\).
For a single rotation, the two ordered factors of each unordered off-diagonal pair multiply to \(-\zeta(r^2+rs+s^2)\).
This gives one copy of the cubing determinant.
The pairs involving one contribute \(|P_N(\zeta)P_N(\zeta^2)|=1\) since \(F(\zeta)=\zeta(\zeta-1)\).
Thus \(I_3=5\) for either root and \(J_3^2\mid5\) forces \(J_3=1\).

The product in the last section of v975 expands to \(1+uv+(u^2-2)+(v^2-2)=\Delta_3(u,v)\), confirming that the second relative coefficient is a unit.
The product of the integral factors \(r^2+r+1\) over the roots of \(P_N\) is a unit, so each factor is a unit.
Thus \(u+1=(a^2+a+1)/a\) and \(v+1=(b^2+b+1)/b\) are units with inverses in \(S\).
A common prime of the denominators would then give \(u=v=1\) in its residue field, contradicting the same unit \(\Delta_3\).
Multiplying \(Aa=a^3+u\) by \(z/y\) gives \(Ab\), and multiplying \(Bb=b^3+v\) by \(y/z\) gives \(Ba\).
A linear combination over \(S\subseteq R\) recovers both roots.

### Measure and scope of the comparison

Only the \(n-1\) supports meeting the real pair contribute.
Each contributes \(2\log(\alpha_N^2)+2\log\alpha_N=6\log\alpha_N\).
Dividing the total by \(2\sqrt{n(n-1)}\) gives the stated limit \(3\log\theta\).
The input measures tend to \(\log\theta>0\), so these examples do not test vanishing measures or strict minimality.

For the last implication in v975 I checked only the forward record construction and its use in v968.
At bounded degree the coefficient bound at multiplicative measure at most two gives attainment, including the constant competitor two.
Failure of a gap would yield arbitrarily large degrees of strict decrease with positive minima \(\mu\to0\).
Below \(\log\theta\), additivity, the extreme coefficients and strict decrease give an irreducible monic unit polynomial up to sign, and Smyth gives reciprocity.
For a degree drop to \(L=\mathbb Q(\alpha^j)\) the extensions of any embedding of \(L\) give the same modulus on \(\alpha\).
Thus the relative norm \(\gamma\) of \(\alpha\) has \(m(\gamma)=\mu/[L:\mathbb Q(\gamma)]>0\), contradicting the lower-degree minimum.
These records meet v270 and v274 at the fixed ceiling one.
For \(u_0\) blocks of size \(b_0\to\infty\), even flips or the two transported orientations give \(q=8\) or \(4\) products per edge, respectively.
The whole-block relation restriction separates their vectors since differences use at most four labels per block.
Hence \(D=q u_0 b_0(b_0-1)/2\) and \(d=2u_0 b_0\).
With \(h(y)\le3h(\alpha)\) this gives \(m(y)/(b_0-1)\le3q\mu/4\le6\mu\), sufficient for the stated implication with no bound on \(u_0\).
The order computations supply no such positive lower bound.

### Scope of the evidence

I matched the first 22,054 bytes of v967 and 22,949 bytes of v968 to the respective SHA-256 digests in R2190 and R2191.
The first 27,255 bytes of C933 v35 also match R1890.
I checked the earlier findings at the interfaces below, including the separate coverage of the primitive alternatives and the classical exclusion used by v270.
I used these established inputs at their reviewed scope without a fresh audit of the full classification chain.

The legacy C231 and C243 statements visible before the cutoff contain the determinant, recurrence and trace decomposition used here.
The four more specific legacy locators below come from the citations in v975 and C933 v35.
I did not inspect text beyond the cutoff at those anchors or read decision histories.
I verified the order formulas directly in v975 and the record norm calculation in C933 v35.
For source completeness I found adequate local evidence for the uses checked, including the Kronecker criterion for monic unit factors, total logarithmic measure and Smyth's strict threshold.
The qualification at the constant endpoint of the Smy71 coefficient lemma does not affect that theorem.
I used the indicated source units at their recorded editions and scopes without independently reviewing the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v975 question](../../claims/Yin_C_G0345_v975.md#origin) | Weighted products and the three order comparisons. |
| [Finding](#finding) | [C345 v975 statement](../../claims/Yin_C_G0345_v975.md#statement) | Full hypotheses and conclusions (1) and (2) for every choice of roots on distinct inverse pairs. |
| [Finding](#finding) | [C345 v975 criterion](../../claims/Yin_C_G0345_v975.md#criterion) | Power degrees, finite joint index, both relative bounds and the exact scope of (3). |
| [Finding](#finding) | [C345 v975 trace indices](../../claims/Yin_C_G0345_v975.md#trace) | Determinants (4) and (5), inverse pairs, divisibility and recovery of traces. |
| [Finding](#finding) | [C345 v975 relative orders](../../claims/Yin_C_G0345_v975.md#relative) | Integral bases, both coefficients in (6) and (7), orbit products and norm exponents. |
| [Finding](#finding) | [C345 v975 sufficiency](../../claims/Yin_C_G0345_v975.md#joint) | Both spans, (8), coprimality transfer, Laurent traces and all residue characteristics for odd weights. |
| [Finding](#finding) | [C345 v975 necessity](../../claims/Yin_C_G0345_v975.md#necessity) | Degree four, presentation (9), dual numbers and the two-sign specialization at weight two. |
| [Finding](#finding) | [C345 v975 quartic](../../claims/Yin_C_G0345_v975.md#quartic) | Field degrees, power stability, orbit, trace determinant and common prime. |
| [Finding](#finding) | [C345 v975 Salem computation](../../claims/Yin_C_G0345_v975.md#salem) | Prime family, ordered orbit, rotation, both monic products and removal of the simple root one. |
| [Finding](#finding) | [C345 v975 recovery](../../claims/Yin_C_G0345_v975.md#recovery) | Relative units, recovery over the integers, full measure and precise scope of the record comparison. |
| [Finding](#finding) | [C231 v1 statement](../../claims/Yin_C_G0231_v1.md#statement) | Part A at full power degree and the norm multiplicity in part D. |
| [Finding](#finding) | [C231 v1 determinant](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Locator cited for (4). Checked the stated identity by the local Vandermonde calculation. |
| [Finding](#finding) | [C243 v1 statement](../../claims/Yin_C_G0243_v1.md#statement) | Integral recurrences, equal powered degrees and the monogenic trace factorization. |
| [Finding](#finding) | [C243 v1 trace recurrences](../../claims/Yin_C_G0243_v1.md#reciprocal-trace-domain) | Cited convention for both sequences, checked by quadratic reduction in v975. |
| [Finding](#finding) | [C243 v1 trace index](../../claims/Yin_C_G0243_v1.md#reciprocal-trace-order-index) | Cited (5)–(6), checked by within-pair and cross-pair products in v975. |
| [Finding](#finding) | [C345 v967 prime trace family](../../claims/Yin_C_G0345_v967.md#salem) | Prime supply, negative completion, power stability and single alternating block at fixed ceiling. |
| [Finding](#finding) | [C345 v967 Salem signs](../../claims/Yin_C_G0345_v967.md#orbit) | Even inversions and independence modulo torsion by the unique exterior conjugate. |
| [Finding](#finding) | [C345 v967 weighted orbit](../../claims/Yin_C_G0345_v967.md#weighted) | All ordered positions, four signs and separation at weights two and one. |
| [Finding](#finding) | [C345 v967 exchange](../../claims/Yin_C_G0345_v967.md#exchange) | Equivariance and equality of the two product stabilizers. |
| [Finding](#finding) | [C345 v967 fields](../../claims/Yin_C_G0345_v967.md#normalization) | Individual field recovery from the two powers and equality of both product fields. |
| [Finding](#finding) | [C345 v131 negative completion](../../claims/Yin_C_G0345_v131.md#minus) | Exterior count, factorization, monotonicity and limit for every delay at least eight. |
| [Finding](#finding) | [C345 v131 cyclotomic exclusions](../../claims/Yin_C_G0345_v131.md#torsion) | Even delays, all three eliminants, (2) and the simple root at one. |
| [Finding](#finding) | [C345 v371 cubic](../../claims/Yin_C_G0345_v371.md#seed) | Discriminant and interior root moduli of the cubic only. |
| [Finding](#finding) | [C345 v371 rotation](../../claims/Yin_C_G0345_v371.md#salem) | Method of comparing rotated root products and removing one. Its seed and numerical index are different. |
| [Finding](#finding) | [C345 v968 forward comparison](../../claims/Yin_C_G0345_v968.md#forward) | Strict records, allowed orientations, degree count and the upper bound in (6). |
| [Finding](#finding) | [C345 v968 infimum](../../claims/Yin_C_G0345_v968.md#equivalence) | Passage from failure of the unrestricted gap to shrinking strict records only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Attainment for all integer competitors, (9), unit reduction and relative norm descent. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Locator in C933 v35. Checked the embedding multiplicities there against part D of the statement. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton quotient classes, ordinary inverse pairs and primitivity on a minimal block. |
| [Finding](#finding) | [C345 v264 block estimate](../../claims/Yin_C_G0345_v264.md#block) | Independent pair degree, block-size exponent and joint degree within one block. |
| [Finding](#finding) | [C345 v264 induced group](../../claims/Yin_C_G0345_v264.md#order) | Growth of the order at fixed measure ceiling with explicit dimension dependence. |
| [Finding](#finding) | [C345 v268 primitive actions](../../claims/Yin_C_G0345_v268.md#statement) | Natural alternating or symmetric action and the precise classical alternative. |
| [Finding](#finding) | [C345 v268 simple factors](../../claims/Yin_C_G0345_v268.md#normal) | Subdirect diagonal decomposition used by v270. |
| [Finding](#finding) | [C345 v268 bounded bases](../../claims/Yin_C_G0345_v268.md#standard) | Almost simple alternatives and the excluded subset and partition actions at their reviewed scope. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Uniform elimination of all three classical subspace alternatives used by v270. |
| [Finding](#finding) | [C345 v269 parameters](../../claims/Yin_C_G0345_v269.md#degrees) | Field convention, degree bound, outer factor and independent tuple estimates. |
| [Finding](#finding) | [C345 v269 affine configurations](../../claims/Yin_C_G0345_v269.md#patch) | Scope of the triple and binary quartet counts in the reviewed exclusion. |
| [Finding](#finding) | [C345 v269 subspaces](../../claims/Yin_C_G0345_v269.md#subspaces) | Linear pairs, isometry extensions, index losses and large singular spaces. |
| [Finding](#finding) | [C345 v269 even characteristic](../../claims/Yin_C_G0345_v269.md#refinements) | Refinement actions and the odd-dimensional polar radical case. |
| [Finding](#finding) | [C345 v270 theorem](../../claims/Yin_C_G0345_v270.md#statement) | Uniform threshold at bounded positive measure, including prime label degree. |
| [Finding](#finding) | [C345 v270 block action](../../claims/Yin_C_G0345_v270.md#partition) | Natural factors acting on their own blocks and the bound on the number of blocks. |
| [Finding](#finding) | [C345 v270 relations](../../claims/Yin_C_G0345_v270.md#rank) | A nonzero restriction fills a block, excluding sparse collisions for sufficiently large records. |
| [Finding](#finding) | [C345 v271 Salem flips](../../claims/Yin_C_G0345_v271.md#inversions) | Products of conjugates of complex conjugation with two different exceptions. |
| [Finding](#finding) | [C345 v274 sign choices](../../claims/Yin_C_G0345_v274.md#statement) | Alternatives for high-degree reciprocal units without torsion quotients. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Even signs or localized alternating lifts preserving the two selections. |
| [Finding](#finding) | [C345 v274 selections](../../claims/Yin_C_G0345_v274.md#fields) | Transitive transport of the two inverse selections per block only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | Recorded arXiv v2 inspection of pp. 322–327 and Kronecker for remaining monic unit factors. |
| [Finding](#finding) | [Smy08 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities, natural logarithms, height conversion and the irreducible case on p. 322. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded primary inspection of the published pp. 169–175. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on p. 169 for the monic irreducible nonzero unit input other than one. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The endpoint qualification does not enter the strict record application. |
| [Finding](#finding) | [AD99 U001](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 at rank two with absolute joint degree and logarithmic exponent 212 in the block estimate. |
| [Finding](#finding) | [Del09 U001](../literature/Del09/Yin_U001.md#del09-u001) | Theorem 1.6 with relative joint degree over the maximal abelian field and the explicit denominator on p. 984. |
| [Finding](#finding) | [GK00 U001](../literature/GK00/Yin_U001.md#gk00-u001) | Theorem I and corollary on pp. 744–745 for the automorphism bound in v268. |
| [Finding](#finding) | [LS99 bounded bases](../literature/LS99/Yin_U001.md#almost-simple) | Theorem 1.3, pp. 499–500, for the primitive alternatives. |
| [Finding](#finding) | [LS99 subspace actions](../literature/LS99/Yin_U001.md#subspace-action) | The three kinds of stabilizer in §1.1 matched to the scope of v269. |
| [Finding](#finding) | [LS99 least degree](../literature/LS99/Yin_U001.md#least-degree) | Faithful permutation degree on p. 501 and the unitary convention on p. 508. |
| [Finding](#finding) | [Byo15 classical groups](../literature/Byo15/Yin_U001.md#classical-outer) | Tables 1–2 and the uniform outer factor allowing the fixed exceptions. |
| [Finding](#finding) | [Tay92 extension](../literature/Tay92/Yin_U001.md#witt-extension) | Theorem 7.4 with zero ambient radical, including possibly degenerate restricted forms. |
| [Finding](#finding) | [Tay92 Witt indices](../literature/Tay92/Yin_U001.md#finite-indices) | Finite-field lower bounds and the even-characteristic radical qualification. |
| [Finding](#finding) | [Tay92 orthogonal index](../literature/Tay92/Yin_U001.md#orthogonal-index) | Reflection generation and the bound of four in large dimension. |
| [Finding](#finding) | [R2190 v1](Yin_R_G2190_v1.md#finding) | Independent coverage of v967 at the matched digest, including the prime Salem family and weighted field equalities. |
| [Finding](#finding) | [R2191 v1](Yin_R_G2191_v1.md#finding) | Independent coverage of v968 at the matched digest for the strict records and (6). |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Strict minima, reciprocity threshold and power stability in C933 v35 only. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Negative completion, exterior limit, full torsion test and degree only. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Inspection of compression, label independence, pair degree and local group growth. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Uniform primitive alternatives and the published bounded-base theorem at statement scope. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separate coverage of all classical cases deferred in the review of v270. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent alternating factors and global relations, with the classical exclusion as a separate input. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Supported lifts, double flips and transitive transport of oriented selections. |
