---
author: Yin
---

# Independent review of a rational factor of an adjacent word at prime order

## Finding

I found no mathematical gap in (1)–(6), the descriptions of the relative factors and finite reductions, or the examples and limitations in C1017 v3.
The estimate is uniform over the allowed permutations for the uniform distribution on distinct attained matrices modulo \(\varpi^2\).
The count leaves open which exceptional reductions arise from words having a factor of the prescribed degree and small measure.

I performed this initial independent review for Sheng Yin at 2026-12-31T12:34 UTC as an isolated agent with no role in the proof development.
I checked the entire working file `mathematics/claims/Yin_C_G1017_v3.md` with SHA-256 `C621B22D945D026DD35DF732D1B470AF1C687A0B33533D16850E3E930394E0DC`.
The assignment supplied coordination and adoption information for surrounding work.
I formed my first findings from the candidate and the relevant mathematical arguments with assessment histories withheld, without proposer discussion, defenses or prior review texts.
I then compared the selected decisions and the indicated parts of the earlier findings on the five direct Claim inputs and checked the cited source units.
This finding concerns the intermediate Claim alone.

### Integral quotient and one rational factor

The two column sums are one and the letter fixes the pair \((1,q)\), so it preserves the sum and fixes \(v\).
Its determinant is the unit \(-q\), giving the same invariances for its integral inverse.
The first coordinate splits off \(\mathcal O v\) inside the sum kernel, so reduction preserves the quotient and its rank \(p-2\).
Using \(\varpi v\) as an integral generator would lose this splitting.
The constant line and the sum quotient remove exactly two factors \(X-1\) even for a single cycle of length \(p\).
The radical of the reduced sum kernel is precisely the constant line.
The geometric sums in both directions give \((1-q^a)=(\varpi)\) for \(1\le a<p\), whence \((p)=(\varpi)^{p-1}\) and the residue field is \(\mathbb F_p\).

A root in a twist pulls back to a root of \(F\) in the same rational conjugacy class.
Every root is a unit and a torsion root would force \(\mu=0\).
The minimum of \(q\) over \(\mathbb Q(\alpha)\) has all its roots in \(K\), so its coefficients lie in \(E\).
Consequently \([K(\alpha):\mathbb Q(\alpha)]=[K:E]=(p-1)/t\), and \([K(\alpha):K]=[\mathbb Q(\alpha):E]=e\).
Thus \(f\) is already the minimum over \(E\).
The \(t\) embeddings of \(E\) each extend \(e\) ways to \(\mathbb Q(\alpha)\) and \((p-1)/t\) ways to \(K\).
Their polynomials multiply to \(Q\), with disjoint root sets by separability, so their coefficients generate \(E\).
This also explains the repetition factor \((p-1)/t\) in the complete product of twists of \(f\).

For equal colors the partial sums in the form computation increase by \(a/p\) and cross exactly \(a\) half-integers, with no equality for odd \(p\).
Removing the plane through the isotropic vector gives indices \((p-1-a,a-1)\).
Inverse powers contract the whole expanding generalized eigenspace, forcing its pairing to vanish and bounding its dimension by both indices.
The identity embedding is definite, so \(t=1\) is impossible for positive measure, and both embeddings are definite at \(p=3\).
All embeddings in a coset give the same twist of \(f\), giving the minimum of the bounds in that coset.
The monic quotient \(F/f\) is integral by its roots, so a single specialization \(q\mapsto u\) preserves the common monic divisor of degree \(e\), including in characteristic two and with repeated reduced roots.

### Coefficient and height bounds

A generator \(\tau\) moves \(c\), since its fixed field is \(\mathbb Q\).
In the integral basis \(q,\ldots,q^{p-1}\) its action rotates the coset coordinates.
The differences sum to zero, so the frequency zero contributes nothing and the factor \(|H|\) cancels from the two sides of the Fourier identity.
At least two nonzero integral differences give the lower bound \(2p\) in (9).
This counts every embedding once, including both members of each nonreal pair.

The calculation in C345 v628 uses only distinct roots for its individual energy estimate.
The disk inequality follows by subtracting squared moduli to obtain \((1-|v|^2)(1-|w|^2)\), and smoothing gives the nonnegative difference \((1-\rho^2)(1-\rho^2|z|^2)\).
The series converges absolutely for \(\rho<1\).
The off-diagonal sum counts ordered pairs, producing \(2(e-1)m_\sigma-\log|\operatorname{disc}f^\sigma|\).
The product of the discriminants is a nonzero rational integer even when individual absolute values are small.
With \(\rho=\exp(-1/e)\) and \((1-\rho^2)^{-1}\le1+e/2\), this gives
\[
 \sum_\sigma D_\sigma\le 2(e-1)\mu+t(e-1)+d\log(1+e/2).
\]

The reversed polynomials agree through degree \(j-1\), so the coefficient of degree \(j\) in \(UzR'/R\) is \(j(\sigma c-\sigma\tau c)\).
The signed geometric series give (10) with the minus sign and the factor \(1/j\).
The lists are disjoint, have equal length and contain no zero.
For an exterior \(x\), cancellation leaves two copies of \((1-b(x)z)^{-1}\), each truncatable to \(j\) terms of squared circle norm at most \(j\).
Multiplication by \(|x-b(x)|\exp(B)/|x|\) after division by \(j\) thus costs at most \(2\exp(B)\log|x|\).
This checks the change from the direction in C967 v3 to the reflected point here.
For each list, \(\ell\rho^{-2\ell}\le j\exp(2)\) for \(1\le\ell\le j\), and the squared coefficient norm of \(U\) is \(\exp(2B)\).
Using the two list estimates and the total displacement \(2\exp(B)B\), squaring with three terms and summing gives
\[
 2pj\le 6\exp(4)\sum_\sigma D_\sigma+48\exp(2)j\mu^2 .
\]
Indeed \(B\le\mu\le1\) and \(\sum_\sigma B=2\mu\), also for \(t=2\).
Since \(j\le e\le d\), this proves the first bound of (1) throughout \(1\le j\le e\).

The root formula includes the leading coefficient and all multiplicities, with zero boundary correction at modulus one.
For the primitive monic minimum the absolute height is \(\mu/d\).
In AD07 the fixed base \(\mathbb Q(\sqrt5)\) has discriminant five, the compositum is abelian over that base and the new relative degree lies in \([e/2,e]\).
The positive log-log ratio stays bounded below even for \(e=1\).
The recorded last estimates retain the factor \(C\) in the denominator of the bound for \(A_\sigma\), the squared logarithm in the prime threshold and the degree multiplying height.
In particular the unramified estimate divides a lower bound of order \(B_0^5/b_0^4\) by an upper bound of order \(B_0^9/b_0^7\), where \(B_0=\log(2D)\) and \(b_0=\log\log(5D)\) for the new degree \(D\).
This yields \(D h\gg b_0^3/B_0^4\), with an unspecified absolute constant.
Hence \(\mu/t=e h(\alpha)\gg g(e)\), as required.

### Ramification and the shrinking sequence

The relevant ramification index is that of \(\mathbb Q_p(x)\).
If this field has index \(a_0\) and residue degree \(f_0\), and \(u\) has degree \(h_0\), the local factor contributes \(a_0f_0/h_0\) roots over \(u\).
Indeed the residue Frobenius lifts in the local normal closure even with ramification, and \(h_0\mid f_0\).
Thus \(a_0\le b_u\), also for several local factors above the same residue.
The derivative of \(X^{p^{h_0}-1}-1\) is a unit at \(u\), so the unique lift \(\xi_u\) is available in each individual field and \(v_p(x/\xi_u-1)\ge1/b_u\).
Extending the valuation to include \(K\) preserves this inequality.

The binomial expansion at exponent \(p\) gives depth at least \(\min(p/b_u,1)\) relative to \(\xi_u^p\).
Degree preservation keeps all powered conjugates distinct.
The \(b_u(b_u-1)\) ordered differences contribute to the discriminant, whose log absolute value is at most \(d\log d+2(d-1)p\mu\) by the Vandermonde row norms.
Dividing by \(d\log p\) and relaxing \((d-1)/d\) to one proves (11).

For \(p\nmid L\), the divisibility \(\widetilde f\mid\widetilde F\) and (7) give \(u^L=1\).
Injectivity on prime-to-\(p\) torsion gives \(\xi_u^L=1\).
Conversion to \(v_\varpi\) gives \(h_x\ge(p-1)/b_u\), and integrality of the divided matrix gives the separate bound \(h_x\ge1\).
Nontorsion ensures finiteness.
All coefficient automorphisms reduce trivially, so \(\widetilde Q=\widetilde f^{\,t}\) gives exactly \(b_u/t\) roots in this list above \(u\).
For \(b\le p\) the right side of the elementary inequality in the depth argument is \(b/(p-1)\), and for \(b>p\) it exceeds one.
Since \(et=d\), the weight of \(u\) is \((b_u/t)/e=b_u/d\).
Thus (11) gives
\[
 \frac1e\sum_{f(x)=0}\frac1{h_x}
 \le\frac1d\sum_u b_u\min(1,b_u/(p-1))
 \le\frac{1+\log_p d+2p\mu/\log p}{p-1}=\delta .
\]
At most \(e\delta\) terms have depth one.
All remaining terms give zero eigenvalues after reduction, counted by the characteristic polynomial even under collisions.

Bounded degree and measure bound all coefficients, so \(d\to\infty\), and \(d\le(p-1)(p-2)\) forces \(p\to\infty\).
A drop to \(L_0=\mathbb Q(\alpha^n)\) would give a lower-degree norm \(\gamma\) with \(m(\gamma)=\mu/[L_0:\mathbb Q(\gamma)]>0\), since all extensions of a given embedding have the same modulus on \(\alpha\).
Strict decrease excludes even equality of measures.
Now \(p\ll d\log p\) and \(d=et\ll p\log^4 p\) give the two logarithmic equivalences using \(t\ll\log^4 p\).
Dividing \(d\gg p/\log p\) by the full upper bound for \(t\) yields (3).
A \(p\)-cycle gives \(\widetilde Q=(X-1)^d\), so dividing (11) by \(\min(p,d)\) would give \(1-1/d\le O(1/\min(p,d)+\mu)\to0\).
Here \(p/d\ll\log p\) controls the case \(p>d\).
For the remaining permutations \(\delta\log p=(\log p+\log d+2p\mu)/(p-1)\to0\), which bounds the fraction of depths at most \(\log p\).
For \(\alpha=\beta^N\), the nontorsion eigenvalue has relative degree \(D\le p-2\) and \(h(\beta)=\mu/(Nd)\) at the common height normalization.
Positivity, continuity and eventual decrease give \(g(D)\gg g(p)\), yielding both inequalities in (4).

### Uniformity at a fixed permutation

Scaling the invariant form by \(\varpi/\mathrm i\) gives diagonal \(-(1+q)\) and off-diagonal entries \(\pm\varpi\).
It annihilates \(v\) against the sum kernel in both slots and reduces on the quotient to \(-2\) times the nondegenerate dot product.
Since \(\bar\varpi/\varpi=-q^{-1}\), the two linear terms for an identity-permutation word give \(-B^\dagger+B=0\) with the adjoint taken for this dot product.
Products add the first coefficients, giving a vector space over the prime field.

Squaring a letter gives the negative outer product of the corresponding coordinate difference after division and reduction.
Conjugation supplies every pair because adjacent swaps generate all permutations.
The off-diagonal entries then span freely, with the diagonal prescribed by the row sums.
Any symmetric form on \(V_0\) extends to the quotient of the full space by the constant line using a complement.
Pullback gives a symmetric matrix killing that line, so restriction realizes every self-adjoint operator on \(V_0\).
This also works in dimension one at \(p=3\).

For a fixed lift \(M_0\), the parameter \(B\) in \((I+\varpi B)M_0\) is unique modulo \(\varpi\) and runs through the whole space.
This uses the actual permutation of words even if the reduced action loses information.
Taking the \(L\)-th power sums the \(L\) conjugates by \(s\) and adds \(T_{M_0}\).
This offset belongs to the self-adjoint centralizer, and the sum maps onto it because its restriction there is multiplication by \(L\).
The fibers are translates of the kernel.
This proves uniformity without assigning probabilities to words.

### Frobenius orbits and zero multiplicity

The polynomial \(X^L-1\) is separable, so the eigenspaces split and orthogonality pairs each space perfectly with its inverse space.
A basis over the orbit field returns after one full Frobenius orbit.
For \(\pm1\) the free choice is self-adjoint for a nondegenerate symmetric form.
For two distinct inverse orbits one arbitrary matrix determines the other by adjunction and all translates by Frobenius.
For an orbit containing a distinct inverse, the inversion shift has order two and hence is the half-turn.
The pairing \(\langle x,\phi^a y\rangle\) on the representative over \(\mathbb F_{p^{2a}}\) is Hermitian since applying \(\phi^a\) to the value interchanges the arguments.
It is nondegenerate by perfect pairing, and self-adjointness is exactly the missing inverse-space condition.
The resulting product parametrization is bijective, so uniform choices are independent and the zero contributions are \(b,2ab,2ab\), respectively.

For an unrestricted matrix, killing a line costs probability \(r^{-n}\) and leaves the quotient uniform.
For the two forms, prescribing a zero first row and column in \(D(Tx,y)\) costs \(n\) or \(2n-1\) scalar coordinates over \(\mathbb F_r\).
For a nonisotropic line the orthogonal complement stays uniform, with one forced zero.
For an isotropic line \(J\), the image lies in \(J^\perp\) and the two outer actions in \(J\subset J^\perp\subset V\) vanish.
Specifying the form on \(J^\perp/J\) leaves exactly \(r^{n-1}\) symmetric or \(r^{2n-3}\) Hermitian extensions after killing \(J\), by the remaining last row and diagonal.
This gives a uniform middle operator and two forced zeros, including a single nilpotent block of length two with only one kernel line.

The isotropy polynomial is nonzero in odd characteristic, including for a split symmetric form, and in the Hermitian case its ordered monomials are distinct.
The induction on the last variable gives the asserted zero count, so division by the scalars on a line costs at most the factors \(2r/(r-1)\) and \(r/(r-1)\) on \(r^{n-2}\) and \(r^{2n-3}\), respectively.
Both factors are at most three.
For \(b=1\) the union bound gives \(2/r+3/r^2\le4/r\).
For \(b\ge2\) the two contributions divided by \((4/r)^b\) sum to at most \(1/2+3/16\).
The base cases \(b=0\) and \(b>n\) cover zero-dimensional quotients.
This checks algebraic multiplicity without requiring diagonalizability of \(T_M\).

Each block costs at most \((4/\sqrt p)^z\) for its contribution \(z\), since \(4^b p^{-ab}\le4^{2ab}p^{-ab}\) in the paired cases.
For total \(z\le p-2\), the allocation bound gives the constant \(8\exp(1)<24\).
At \(k\ge48\sqrt p\) the geometric ratio is at most \(1/2\), giving the factor two in (5), with an empty event if \(k>p-2\).
In particular all tests in (5) at \(p=3\) are empty.
The lower bound on \(e\) gives \(e/k_p\to\infty\), and \(k_p/\sqrt p\to\infty\).
The logarithm of the upper bound in (5) at \(k=k_p\) is \(\log 2+k_p(-\tfrac12\log p+5\log\log p+O(1))\), uniformly in \(S\).
As a stress test, a \((p-1)\)-cycle and one fixed point leave every nonidentity scalar of \(\mathbb F_p^\times\) once.
There are \((p-3)/2\) independent inverse pairs besides \(-1\).
For large \(p\), forcing any prescribed \(\lceil k_p/2\rceil\) of those scalar choices to vanish has probability \(p^{-\lceil k_p/2\rceil}\) and suffices to pass.
This agrees with the leading constant \(1/2\) in (6).

### Congruences and calibration

The binomial expansion gains at least one power of \(\varpi\) from depth \(u\ge1\), since \(v_\varpi(p)=p-1\) and \(2u\ge u+1\).
Taking arbitrarily large \(h\) with \(p^h\equiv1\bmod L\) preserves the permutation and gives test matrix zero, also for \(L=1\).
For \(A_1A_2^{-1}\) the inverse acts first, giving the displayed three-coordinate matrix with determinant one and trace \(2-q-q^{-1}\).
Removing the sum quotient leaves trace \(1-q-q^{-1}\).
The two-dimensional kernel on these coordinates injects because \(v\) has later nonzero entries, and the difference from the identity has image there, leaving \(p-4\) trivial characteristic factors.

The identity trace lies strictly between \(-2\) and \(2\), and the largest trace \(u_*=1+2\cos(\pi/p)>2\) occurs just once.
The latter gives a real conjugate off the circle and excludes torsion.
A real positive power at the identity would equal \(1\) or \(-1\), contradicting this exclusion.
On the traces above two the powered trace increases strictly, while the other traces remain in \([-2,2]\).
The unique maximum rules out any proper trace subfield by the extension count.
Hence \(x^N\) has degree two over \(K^+\) and rational degree \(p-1\).
A real embedding precludes containment of \(K\), so the intersection is exactly \(K^+\) and the relative degree is two.
Each conjugate power occurs once and \(m(Q_N)=N m(Q_1)\), with \(m(Q_1)\ge\log((u_*+\sqrt{u_*^2-4})/2)\) bounded below by the value at five.
At five the traces are \((3\pm\sqrt5)/2\), giving the stated quartic.
These examples have growing measure under powering and impose no small-measure condition on the exceptional reductions.
Equation (4) excludes \(N\ge p\) eventually on the specified shrinking sequences.
A common factor of the required size and measure on exceptional words remains unexcluded.

### Source scope

I used the recorded Den09 normalization, the centered formula in Hay59 and the absolute height convention in Smy08.
I accepted the cyclotomic degree and integer ring in Bel17, the local field and lifting statements underlying C901 v260, and AD07 at the recorded fixed-base scope.
I checked the applications and the stated corrections using the local units and did not re-audit the original proofs, including the general determinant and ramification arguments in AD07.
I recognize the general polynomial zero estimate in the counting section as the finite-field Schwartz–Zippel bound.
The candidate supplies the complete induction locally.
Its bibliographic attribution remains to be verified by the coordinating agent because the permitted citations do not identify a source for it.

### Grid attribution

At 2026-12-31T12:39 UTC I rechecked the attribution in [C1017 v3, counting zero eigenvalues](../../claims/Yin_C_G1017_v3.md#count).
The revised working file had SHA-256 `B9FFAB4F0380159AAB0A2CE35CA0AB64604B2B13E72D1B222D36038FD99DF99A`.
The specified insertion occurred exactly once.
Reversing it in memory removed 223 bytes and reproduced the original SHA-256 `C621B22D945D026DD35DF732D1B470AF1C687A0B33533D16850E3E930394E0DC` without any other change.

[Mos10, page 1](../literature/Mos10/readme.md#zeros) records the Schwartz–Zippel bound of \(d_0u^{n-1}\) zeros for a nonzero polynomial of total degree \(d_0\) in \(n\ge1\) variables on the full grid over \(\mathbb F_u\).
It applies to \((u,d_0)=(r,2)\) and \((r^2,r+1)\) in the two isotropy counts.
[Sch80, Lemma 1, page 702](../literature/Sch80/readme.md#edition) supports the attribution of the leading coefficient induction at the recorded inspection scope.
The candidate retains the full induction and its constants.
I compared the two local source accounts without a new inspection of the original papers.
This resolves the attribution question above.
My full independent finding remains valid for the revised digest with the same mathematical scope and limitations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1017 v3, scope](../../claims/Yin_C_G1017_v3.md#origin) | I checked the distinction between one rational factor and the complete product. |
| [Finding](#finding) | [C1017 v3, statement](../../claims/Yin_C_G1017_v3.md#statement) | I checked all hypotheses, (1)–(6), the sampling space and the example claims. |
| [Finding](#finding) | [C1017 v3, lattice](../../claims/Yin_C_G1017_v3.md#lattice) | I checked the saturated line, valuation normalization and (7). |
| [Finding](#finding) | [C1017 v3, factors](../../claims/Yin_C_G1017_v3.md#pieces) | I checked the field intersection, cosets, signatures, specializations, (8) and the height bound. |
| [Finding](#finding) | [C1017 v3, coefficient](../../claims/Yin_C_G1017_v3.md#coefficient) | I checked the exact Fourier count, energy sum, (9), (10) and the radial displacement. |
| [Finding](#finding) | [C1017 v3, depth](../../claims/Yin_C_G1017_v3.md#depth) | I checked (11), the individual lift, the averaging weights and characteristic multiplicity in (2). |
| [Finding](#finding) | [C1017 v3, records](../../claims/Yin_C_G1017_v3.md#sequence) | I checked degree preservation, cycle exclusion and the limits in (3) and (4). |
| [Finding](#finding) | [C1017 v3, image](../../claims/Yin_C_G1017_v3.md#image) | I checked the full first-order image and equal fiber sizes for each allowed permutation. |
| [Finding](#finding) | [C1017 v3, blocks](../../claims/Yin_C_G1017_v3.md#blocks) | I checked Frobenius descent, the three adjoint conditions and independence. |
| [Finding](#finding) | [C1017 v3, counting](../../claims/Yin_C_G1017_v3.md#count) | I checked line counts, conditional extensions, nilpotent blocks and the constants in (5) and (6). |
| [Finding](#finding) | [C1017 v3, powers](../../claims/Yin_C_G1017_v3.md#powers) | I checked (12), the explicit word, all power degrees, the intersection and the quartic at five. |
| [Finding](#finding) | [C1017 v3, limits](../../claims/Yin_C_G1017_v3.md#limits) | I checked the distinction between reduction counts and the remaining existence question. |
| [Finding](#finding) | [C1017 v1, statement](../../claims/Yin_C_G1017_v1.md#statement) | I specialized (1)–(3) and (7) to equal colors of prime order. |
| [Finding](#finding) | [C1017 v1, moves](../../claims/Yin_C_G1017_v1.md#moves) | I checked the invariant line over the field and the unit assertion. |
| [Finding](#finding) | [C1017 v1, form](../../claims/Yin_C_G1017_v1.md#form) | I checked the quotient signature, radical and scaling used before reduction. |
| [Finding](#finding) | [C1017 v1, expansion](../../claims/Yin_C_G1017_v1.md#expansion) | I checked the expanding generalized eigenspace bound with multiplicities. |
| [Finding](#finding) | [C1017 v1, height](../../claims/Yin_C_G1017_v1.md#height) | I checked the extension counts and relative height bound for both eigenvalues. |
| [Finding](#finding) | [C345 v628, energy](../../claims/Yin_C_G0345_v628.md#energy) | I checked the individual reflected energy estimate independently of the global signature assumptions. |
| [Finding](#finding) | [C967 v3, statement](../../claims/Yin_C_G0967_v3.md#statement) | I checked the normalized signed ratio and its first difference. |
| [Finding](#finding) | [C967 v3, radial identity](../../claims/Yin_C_G0967_v3.md#radial) | I checked the coefficient extraction and the scope of the subsequent change of argument. |
| [Finding](#finding) | [C901 v260, statement](../../claims/Yin_C_G0901_v260.md#statement) | I checked (1) for the original geometric multiplicities at exponent \(p\). |
| [Finding](#finding) | [C901 v260, discriminant](../../claims/Yin_C_G0901_v260.md#discriminant) | I checked the local degree count, common lift and discriminant comparison. |
| [Finding](#finding) | [C933 v35, records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), bounded-degree attainment and all-power descent. |
| [Finding](#finding) | [Den09, Haar measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability normalization in v1, pp. 1–2. |
| [Finding](#finding) | [Den09, root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction for leading coefficients and circle roots. |
| [Finding](#finding) | [Hay59, centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of Part I, §1.2, (1.2), including boundary zeros. |
| [Finding](#finding) | [Bel17, cyclotomic inputs](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the degree, integral basis and prime value at one at the recorded scope. |
| [Finding](#finding) | [Smy08, height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by degree and invariance under field extension. |
| [Finding](#finding) | [AD07, Theorem 1.3](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the unconditional degree and discriminant parameters in ESI 1848. |
| [Finding](#finding) | [AD07, rational base](../literature/AD07/Yin_U001.md#rational-base) | I checked the quadratic compositum and uniform comparison of the two relative degrees. |
| [Finding](#finding) | [AD07, final estimates](../literature/AD07/Yin_U001.md#fixed-base-estimates) | I checked the retained factors in both final cases at the fixed base. |
| [Finding](#finding) | [C901 v217, row estimate](../../claims/Yin_C_G0901_v217.md#statement) | I checked the general Vandermonde inequality used inside C901 v260. |
| [Finding](#finding) | [C231 v1, descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm product and restriction multiplicity used inside C933 v35. |
| [Finding](#finding) | [The26b, local degrees](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the Frobenius lift and ramification normalization behind C901 v260. |
| [Finding](#finding) | [Con26e, lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | I checked the simple-root case of Theorem 9.1 in the individual completion. |
| [Finding](#finding) | [R3105](Yin_R_G3105_v1.md#finding) | I compared the prior extension counts and the AD07 estimates for C1017 v1 after my initial findings. |
| [Finding](#finding) | [R562 v765](Yin_R_G0562_v765.md#finding) | I compared the prior disk and discriminant estimates for C345 v628. |
| [Finding](#finding) | [R2624](Yin_R_G2624_v1.md#finding) | I compared the prior signed coefficient calculation for C967 v3. |
| [Finding](#finding) | [R562 v1373](Yin_R_G0562_v1373.md#finding) | I compared the prior individual-field and powered-pair checks for C901 v260. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the prior strict-record descent for C933 v35. |
