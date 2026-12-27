---
author: Yin
---

# Congruences of conjugate products and the order of a single ratio

## Finding

I found no mathematical gap in the entire [working candidate C901 v617](../../claims/Yin_C_G0901_v617.md#statement) at SHA-256 `A3AC208713F48DA146A09813925F383CD087D88EB0BE747C33E7A66EFCA727B8`.
The factor of two holds for the full invariant ideal, and the two Salem families and the exact calculation at delay sixteen satisfy the stated bounds.
This is an intermediate proof review.
The proof supplies no upper bound \(T=O(d\log q)\) on a subsequence of every hypothetical shrinking record sequence and gives no Task verdict.

At 2026-12-27T04:26 UTC I independently reviewed this version for Sheng Yin in a fresh agent context outside proof development.
I formed my initial findings from the candidate and the relevant mathematical arguments of its cited inputs with assessment histories and selectors withheld.
I then compared the fixed input decisions, source evidence and earlier findings at the uses recorded below.
I received no proof-development dialogue or defenses.
I used the established primitive group results at their reviewed scope and checked the passage to the particular signed actions here.
I checked the literature statements and limits through the cited local inspections without a new review of the original papers.

### The objects and the two actions

The conjugates of a positive power are exactly the images of the original conjugates under that power map.
A collision is equivalent to a quotient killed by the power, so power stability leaves singleton torsion classes and reciprocity makes the labels exactly the inverse pairs.
All representatives of a class in \(\Gamma\) are units, and their reductions differ by elements of \(\overline U\).
Since \(R_I^\times\) is finite, some positive power of \(\overline{x_1}\) equals one, and \(x_1\) has infinite order modulo \(U\).
Thus the minimum in (1) exists even if the exponent map has relations.

For \(0<\mu\le M\) the compressed degree is the original \(d\).
The block bound uses two independent labels of joint degree at most \(2db\) and heights \(\mu/d\), with logarithmic exponent \(2(3(3!)^2-2)=212\).
The primitive alternatives and the classical exclusion concern these same minimal blocks.
The independent alternating factors in C345 v270 act on individual blocks, which is essential for fixing all other coordinates.
Here \(u\ll_M\log^{212}(3d)\) gives \(b=d/(2u)\to\infty\), including the possibility \(u=1\).

In the oriented case the supported lifts permute each half and its inverses together.
Every conjugate of a half is a whole half, so transport changes the signs uniformly on that block.
Its product \(\beta\) is a unit with at most \(2u\) images and \(h(\beta)\le b\mu/d\).
Consequently \(m(\beta)\le2ub\mu/d=\mu\), with degree at most \(2u<d\).
Strict decrease excludes even equality at positive measure.
Zero measure forces torsion, so every blockwise constant vector maps to the identity modulo \(U\).

In the other case the cube of a lift \(s\) of a supported three-cycle acts only by inversions.
Thus \(s^4\) has order three, induces that cycle and fixes each root over every fixed label.
The signs around the triple multiply to \(+1\), so correcting the negative signs at their targets requires zero or two inversions.
This produces a pure cycle for any initial choice of representatives.
In both cases the pure cycles generate a copy of \(A_b\) since the roots generate \(L\).
Swapping two letters of the cycle and two unused letters conjugates it to its inverse inside this copy.
Its abelianized order therefore divides both two and three, placing the copy in \(G'\).

The pure action is transitive on ordered distinct pairs by parity correction away from the images.
Across blocks, transitivity sends a ratio to a ratio or its inverse in the oriented case.
In the other case a spare pair lets one correct either target sign by a double flip without changing the other target.
Each automorphism preserves \(I\) and acts invertibly on \(R_I\), giving one common order \(T\) in \(R_I^\times\) before taking the quotient by \(\overline U\).

### The full ideal and the two differences

The action on the cyclic group \(U\) factors through an abelian group, so every \(g\in G'\) fixes the very same \(\zeta\) in \(x^a-\zeta\in I\).
It follows that \(g(x^a)-\zeta\in gI=I\).
Division by the unit \(g(x^a)\) gives \(x^{(1-g)a}\equiv1\pmod I\).
The second division is valid for every \(h\in G\) because \(h(1)=1\) and \(hI=I\).
These operations preserve all prime powers in the ideal, even if the automorphisms permute the primes or reduction identifies different roots of unity.
The first cancellation uses a single scalar across those primes.

For \(g=(i\,j\,k)\), the only possible nonzero entries of \((1-g)a\) are \(a_i-a_k,a_j-a_i,a_k-a_j\) on the triple.
With five distinct indices, \(h=(j\,\ell\,m)\) moves only the middle entry of this support, giving \((a_j-a_i)(e_j-e_\ell)\) after subtraction.
This proves \(T\mid a_j-a_i\) without assuming injectivity of the exponent map.
An admissible vector in the oriented case has a nonzero such difference by the torsion of every half product.
In the other case the flip of \(i,k\) lies in \(G'\), preserves admissibility and fixes \(j\), giving \(T\mid a_j+a_i\) as well.
For \(a_i\ne0\) the two multiples cannot both vanish, and their moduli are at most \(2\|a\|_\infty\).
Conversely \(T(e_i-e_j)\) reduces to one and gives a nontorsion product by power stability.
This proves both inequalities in (2), including \(T=1\).

### From order to height

For distinct labels in the block, \(x_i^T-x_j^T\) belongs to \(I\) by the common order and is nonzero in \(L\) by power stability.
For \(s=\binom b2\) the resulting determinant satisfies \((V)\subseteq I^s\), hence \(|\mathrm N_{L/\mathbb Q}V|\ge(\mathrm N I)^s\).
The \(D\) embeddings count each conjugate \(D/d\) times at each fixed coordinate.
The mean logarithm of the row norm bound is therefore at most \(\tfrac12\log b+(b-1)T\mu/d\) per row.
Summing the \(b\) rows and dividing by \(s\) gives \(\log b/(b-1)+2T\mu/d\) as an upper bound for \(\log\mathrm N I/D\).
The inequality \(T\le2\lambda(I)\) gives the coefficient four in (4).

The coefficient bound at multiplicative measure two makes every bounded-degree minimum attainable, including degree zero.
Failure of the gap forces infinitely many strict decreases to zero.
Below \(\log 2\) the minimizer is monic up to sign and has unit constant term after excluding a removable zero root.
Additivity rules out a proper factorization by the lower-degree minimum.
Let \(\theta>1\) be the real zero of \(X^3-X-1\).
Smyth's strict threshold applies eventually since \(e^\mu<\theta\) and the root \(\alpha\) of the minimizer is an algebraic integer distinct from zero and one.
If a power lowered the degree, the norm \(\gamma\) down to \(K_0=\mathbb Q(\alpha^n)\) would have smaller degree and measure \(\mu/[K_0:\mathbb Q(\gamma)]>0\).
Indeed the extensions of each embedding of \(K_0\) give the same modulus on \(\alpha\), so the positive parts of the logarithms add exactly under this norm.
This contradicts strictness and supplies power stability.

For the ideal \(q\mathcal O_L\) the norm is \(q^D\).
Dividing (4) by \(\log q\ge\log2\) gives (5) with an error in the parentheses tending uniformly to zero.
An admissible vector of size \(O(d\log q)\) would force \(T=O(d\log q)\) on that same subsequence, and the converse uses \(T(e_i-e_j)\).
The proof establishes this sufficient criterion only.

### The Salem calculation and the two signs of the plastic family

A torsion quotient of distinct roots would persist after carrying its numerator to the unique exterior conjugate, contradicting uniqueness of that modulus.
Transitivity and invariance give the common root order \(N\).
The conjugates \(c_i\) of complex conjugation invert precisely the pairs other than \(i\).
Their images in the abelianization coincide and have order dividing two, so \(c_i c_j\in G'\).
Dividing by this transform cancels the scalar and leaves \(x_i^{2a_i}x_j^{2a_j}\).
For \(v\ge3\), multiplying the relations for \(i,j\) and \(i,k\) and dividing by the one for \(j,k\) leaves \(x_i^{4a_i}\).
The exact identity case forces all \(a_i=0\), proving freeness.
Modulo \(I\) one gets \(N/\gcd(N,4)\mid a_i\), and \(Ne_i\) attains the stated upper bound.
For odd \(N\) this gives the full kernel \(N\mathbb Z^v\).
A ratio order \(t\) divides \(N\), and flipping \(i,k\) in \(x_i^t\equiv x_j^t\) gives \(N\mid2t\), hence \(t=N\) for odd \(N\).

For each sign the cubic has one exterior zero and two interior zeros, so the strict perturbation in C901 v166 gives at most one exterior zero at the limit.
At \(5/4\) and \(4/3\) the scaled pairs \((B,B^*)\) are \((-19,-161)\) and \((1,-85)\).
The inequalities \(19(5/4)^{16}>161\) and \((4/3)^{16}>85\) ensure opposite signs for both families throughout \(n\ge16\).
Reciprocity up to sign and the unit constant term force the minimum to contain the inverse root, and the trace strictly between two and three excludes degree two.
Coprimality follows from \(B+B^*=-X(X+1)\) and \(B(0)=B(-1)=-1\).
The nonzero integer resultant against \(B\) gives \(3^{n/5}<r^n<4\cdot3^{d-1}<3^{d+1}\), proving \(d>n/5-1\).
The bound \(|B(r)|<4r^{-n}\) gives \(r\to\theta\) and \(\mu\to\log\theta>0\).

For \(d>6\), reduction at any prime containing \(I\) retains all the geometric roots of \(\bar P\) by reducing its monic splitting into linear factors.
Every such root satisfies \(x^N=1\) because the order condition held on the full ideal.
In the derivative identity of C901 v471 the coefficient of degree six in \(W\) is \(-n\).
When \(p\mid n\), the remaining polynomial is \(-X^5-2X^4-X^3-2X^2-X\), still nonzero in characteristic two.
At a root of multiplicity \(a\) in \(\bar F\), the derivative identity forces \(W\) to vanish to order at least \(a-1\).
The total excess is therefore at most six, and monic divisibility gives at least \(d-6\) distinct roots of \(\bar P\).

For \(R=-\epsilon B^*/B\), its zeros and poles avoid zero and infinity.
A nonzero lattice vector with \(N\mid nh+k\) puts all these roots in the fiber of \(X^kR^h\) at one.
The disjoint divisor supports give pole degree \(3|h|+|k|\), bounding the distinct points even for inseparable maps and \(p\mid N\).
The coefficient of \(k\) gives lattice index \(N\).
The diamond of weighted radius \(t/2\) has area \(t^2/6\), so for \(t>\sqrt{6N}\) an overlap modulo this lattice gives a nonzero difference of weighted length less than \(t\).
Thus \(d-6\le\sqrt{6N}\) and \(\lambda(I)\ge N/4\ge(d-6)^2/24\).
Degrees four and six follow directly from positivity of \(\lambda(I)\).
This rules out a uniform linear bound even with freely chosen invariant ideals, and excludes \(O(d\log q)\) when \(\log q=o(d)\) on these families.
Larger moduli and shrinking measures lie outside that obstruction.

### Delay sixteen

I expanded the two integer products and all four binary identities using exact coefficient arithmetic.
The integer factors give \(X^{19}-X^{17}-X^{16}+X^3+X^2-1\), and multiplying the quartic by \(X^2+1\) gives \(X^6+1\).
Thus the exterior root belongs to \(S\).
With the candidate's \(Y,Z,W\) and \(f=S\bmod2\), the common exponent supports on the two sides of the binary identities, in order, are
\[
\begin{aligned}
X^{13}+Y &\quad\longmapsto\quad \{13,9,8,7,6,5,1\},\\
Y^2+Z &\quad\longmapsto\quad \{18,16,14,12,8,6,1,0\},\\
Z^2+W &\quad\longmapsto\quad \{20,16,12,11,9,7,5,3,2,1\},\\
WY+1 &\quad\longmapsto\quad \{20,19,16,14,13,12,11,10,6,4,2,1,0\}.
\end{aligned}
\]
Direct division of \(X^{13},X^{26},X^{52},X^{65}\) by \(f\) also gave remainders \(Y,Z,W,1\), respectively.
The derivative \(X^{64}\) is coprime to \(X^{65}-1\), so \(f\) has twelve distinct roots.
If all had order dividing five, the degree would be at most five.
A root with order divisible by thirteen has degree divisible by twelve since \(2^6\equiv-1\) and \(2^4\equiv3\pmod{13}\) exclude all proper divisors of twelve.
It exhausts the degree, proving irreducibility of \(f\) and hence of the monic \(S\).
The common order is \(65\) since \(Y\ne1\) excludes order thirteen.
For the product of the distinct primes above two, every residue factor gives this order, so the Chinese remainder theorem gives \(N=65\).
The odd case yields \(\lambda(I)=65\), ratio order \(65\), and kernel \(65\mathbb Z^6\) of index \(65^6=75\,418\,890\,625\).
The example uses precisely the radical ideal specified in the candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0901_v617.md#origin) | I checked the distinction between the strict record comparison and the examples from the two specific Salem families. |
| [Finding](#finding) | [Reduction map](../../claims/Yin_C_G0901_v617.md#quotient) | I checked the unit representatives, the single scalar for the entire ideal and the nonempty minimum in (1). |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0901_v617.md#statement) | I checked the hypotheses, orientation choices, common order in the full unit group and both inequalities in (2). |
| [Finding](#finding) | [Pure lifts](../../claims/Yin_C_G0901_v617.md#lifts) | I checked the supported cycles, correction of signs, commutator membership and transport between blocks. |
| [Finding](#finding) | [Two differences](../../claims/Yin_C_G0901_v617.md#differences) | I checked the two divisions and the nonzero sum or difference in (3) for both actions. |
| [Finding](#finding) | [Ideal norm](../../claims/Yin_C_G0901_v617.md#norm) | I checked the determinant, ideal containment, embedding average and constants in (4). |
| [Finding](#finding) | [Sufficient criterion](../../claims/Yin_C_G0901_v617.md#gap) | I checked the reduction to strict records and the uniform quantifiers for varying integer moduli in (5). |
| [Finding](#finding) | [Salem numbers](../../claims/Yin_C_G0901_v617.md#salem) | I checked the exact and modular identities, (6) and (7), the odd kernel and the ratio orders. |
| [Finding](#finding) | [Plastic families](../../claims/Yin_C_G0901_v617.md#plastic) | I checked (8) for both signs, all delays from sixteen, all invariant ideals and the stated asymptotic ranges. |
| [Finding](#finding) | [Delay sixteen](../../claims/Yin_C_G0901_v617.md#example) | I checked the integer and binary products, irreducibility, orders, radical ideal, kernel and index. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict decrease in (9) among positive measures up to the degree bound and the descent for every positive power. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | The bounded measure theorem supplies the canonical blocks and the independent natural alternating actions. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | The bound on every nontrivial block excludes competing partitions and diagonal links between blocks. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | The sign dichotomy applies to the reciprocal unit with no torsion quotient of distinct roots. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the double flips in the commutator and the supported action on each canonical half. |
| [Finding](#finding) | [C345 v274 products](../../claims/Yin_C_G0345_v274.md#fields) | The degree and height estimates apply to the product on every transported half. |
| [Finding](#finding) | [C901 v84](../../claims/Yin_C_G0901_v84.md#modules) | I checked the identification of labels, the common orientation sign and the torsion of block products at a strict record. |
| [Finding](#finding) | [C901 v85](../../claims/Yin_C_G0901_v85.md#depths) | I checked the Vandermonde row estimate with the present block of powers and its own embedding count. |
| [Finding](#finding) | [C345 v272](../../claims/Yin_C_G0345_v272.md#flips) | Only the conjugation vectors and their pairwise sums enter the direct Salem argument. |
| [Finding](#finding) | [C901 v166](../../claims/Yin_C_G0901_v166.md#roots) | The root count, interval, resultant and limit apply for either sign from delay sixteen. |
| [Finding](#finding) | [C901 v471 fibers](../../claims/Yin_C_G0901_v471.md#coset) | The single fiber at one with exponent \(N\) uses the lattice bound in every characteristic. |
| [Finding](#finding) | [C901 v471 multiplicities](../../claims/Yin_C_G0901_v471.md#reduction) | The excess bound of six applies before any coefficient conditions and survives passage to the monic factor. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm and embedding multiplicity in (17)–(19) at a degree drop. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton quotient classes and reciprocity identify the labels used in C345 v270. |
| [Finding](#finding) | [C345 v264 size](../../claims/Yin_C_G0345_v264.md#block) | The joint degree of a pair and the rank two height bound give the exponent 212. |
| [Finding](#finding) | [C345 v268](../../claims/Yin_C_G0345_v268.md#statement) | I used the reviewed primitive alternatives at bounded measure and large compressed degree. |
| [Finding](#finding) | [C345 v268 diagonals](../../claims/Yin_C_G0345_v268.md#normal) | The subdirect product induction applies to the simple alternating factors. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#statement) | I used the reviewed exclusion for the same three classical subspace actions. |
| [Finding](#finding) | [C383 v1](../../claims/Yin_C_G0383_v1.md#salem-kernel-class-population) | Equation (4) gives the sign vectors for general Salem degree. |
| [Finding](#finding) | [C901 v459](../../claims/Yin_C_G0901_v459.md#degree) | I checked the integral derivative identity and its extension to characteristic two in C901 v471. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | The root product and absolute height convention give the degree factor and the zero measure criterion. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on printed page 169 applies to the eventual monic irreducible minimizers. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | The retained inspection covers the published proof on pages 169–175. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The constant function endpoint issue leaves the application of the theorem intact. |
| [Finding](#finding) | [AD99 inspection](../literature/AD99/Yin_U001.md#ad99-u001) | The published Theorem 1.6 is accepted at statement and applicability depth. |
| [Finding](#finding) | [AD99 height product](../literature/AD99/Yin_U001.md#exact-selected-statement) | I checked dimension two, the absolute joint degree and the product of individual heights. |
| [Finding](#finding) | [LS99 terminology](../literature/LS99/Yin_U001.md#subspace-action) | I matched the three types in Section 1.1 across the primitive alternatives and the exclusion. |
| [Finding](#finding) | [CM10 attribution](../literature/CM10/readme.md#cm10-salem-kernel-attribution) | The retained manuscript inspection identifies Proposition 2.3 on pages 4–5 as background for the sign calculation. |
| [Finding](#finding) | [CM10 scope](../literature/CM10/readme.md#exact-use-and-limits) | Only the even inversions are needed here and the candidate obtains them directly. |
| [Finding](#finding) | [Hir06 inspection](../literature/Hir06/Yin_U001.md#hir06-u001) | The published Section 3.1 supplies the Salem–Boyd context for the separate local root count. |
| [Finding](#finding) | [Hir06 scope](../literature/Hir06/Yin_U001.md#exact-retained-construction-attribution) | The general construction leaves the endpoints and degree estimates to the explicit calculation in C901 v166. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I compared the prior independent check of C933 v35 only for the record descent. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I compared the self-review of the equal modulus calculation in C231 v1. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | The prior finding covers the label convention and the product of two heights in the block estimate. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | The prior independent finding covers the primitive alternatives and the subdirect product argument. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | The prior independent finding covers the uniform exclusion of all three classical cases. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the recorded coverage of uniqueness, localized alternating actions and exclusion of linked blocks. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked the recorded coverage of the sign alternatives, supported lifts and descent of half products. |
| [Finding](#finding) | [R562 v1144](Yin_R_G0562_v1144.md#finding) | I checked the match to C901 v84 on the strict record and its two actions. |
| [Finding](#finding) | [R562 v1145](Yin_R_G0562_v1145.md#finding) | I compared the normalized determinant estimate in the earlier depth calculation. |
| [Finding](#finding) | [R562 v272](Yin_R_G0562_v272.md#finding) | I compared the derivation of the even flips by conjugation. |
| [Finding](#finding) | [R562 v1226](Yin_R_G0562_v1226.md#finding) | I compared the interval, resultant and convergence checks for both signs. |
| [Finding](#finding) | [R562 v1588](Yin_R_G0562_v1588.md#finding) | I compared the earlier checks of the power fibers, lattice constant and multiplicities at every prime. |
