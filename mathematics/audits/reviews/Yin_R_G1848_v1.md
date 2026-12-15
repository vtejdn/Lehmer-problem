---
author: Yin
---

# Quadratic signatures of dyadic trace quotients and the scope of the clique comparison

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T10:32 UTC I found the full [C933 v9 argument](../../claims/Yin_C_G0933_v9.md#statement) supported at its stated scope.
The transfer (3) uses Ope26u at the external scope below.
Condition (1) suffices for (2) and remains an unproved hypothesis.
The fiber and clique results (4)–(5) hold for \(N>32k\), and (13) is equivalent to the restriction of (9) to one rational prime and constant signature.
I found no blocking defect.
This finding makes no Claim or Task decision.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `3429F18B971A40FFB63A548B05EABDA936F240759C1F99265088B9B044255C13` before opening the working file.
I reviewed lines 1–490, all 30,573 bytes before any assessment append.
I read the current rules and Task context, examined the statement, proof, mathematical dependencies and source interfaces, and formed my first findings before consulting prior project verdicts.
I then compared the applicable decisions, reviews and bindings with the actual uses.
There was no local `mathematics/erratum.md`.

### Field, signs and observation

The half-conductor in C917 v42 and v49 is \(N/2\).
The translated cyclotomic polynomial is Eisenstein at two, so the full field has degree \(2D\), one prime over two and \(v_2(1-\zeta_N)=1/(2D)\) for \(v_2(2)=1\).
The power basis has absolute discriminant \((2D)^{2D}\), excluding odd index factors, and the distinct valuation fractions of the powers of \(1-\zeta_N\) exclude a dyadic index factor.
Conjugation fixes precisely the first summand in the expression \(c+d\zeta_N\) with \(c,d\in\mathbb Z[t_N]\).
This proves the real integral basis and degree \(D\) also at \(N=8\), independently of the size conditions on polynomials in the earlier grid arguments.
Since \(v_2(2-t_N)=1/D<1\), one has \(v_2(t_N)=1/D\).
In odd characteristic the primitive roots stay distinct, with equal traces precisely on inverse pairs.
The monogenic quotient therefore gives one prime per rational trace and complete splitting exactly for \(p\equiv\pm1\bmod N\).

The two lifts in each quadratic step have opposite trace, giving \(1-(2+\sigma_a(t_{N/2}))=-\sigma_a(u_{N/2,1})\) in (6).
The lower degree is even, so the field norm to \(\mathbb Q\) stays \(-1\) from \(N=8\) onward.
The valuation of \(3^{2^j}-1\) is \(j+2\) for \(j\ge1\), and reduction modulo eight rules out \(-1\) among the powers.
Thus \(3\) generates the quotient by signs.
The negative-sign vector of the unit orbit has odd sum, hence is invertible modulo \((1+T)^D\).
Its cyclic shifts are all rows in the power ordering, possibly in reverse order.
This proves invertibility, and odd row sums give \(S_N\mathbf1=\mathbf1\).
DDK19 identifies the method with a different unit, of exponent five.
The proof for the orbit in v9 is internal.

Irreducibility and positive measure exclude torsion roots, so neither powered value can vanish at a primitive trace.
Full degree gives distinct conjugates of every power, grouped in inverse pairs with no fixed point.
Thus \(F_e\) is minimal, \(m(F_e)=e\mu\) and triangularity gives a monic integral \(Q_e\).
These identities in v8 do not use its restriction \(\mu\le1\).
For \(D>g\) evaluation in the power basis retains all of \(Q_1\).
The rational rank in C910 v16 is \(\min(g,\varphi(N)/2)=g\) with no prefix and a single primitive orbit.
The full value at the original degree determines the input to the construction.
There is no recovery assertion for the bits alone.

### Orders, labels and weight

For each odd prime ideal in the support of \(y_{e,N}\), reducing the full list of roots gives \(w^e=z\) with \(P(w)=0\) and \(\operatorname{ord}(z)=N\).
The odd part of \(\operatorname{ord}(w)\) must be one and its dyadic exponent is \(r+v_2(e)\).
The common root forces \(p\) to divide the nonzero resultant with \(\Phi_{eN}\), the norm of \(\Phi_{eN}(\alpha)\).
At some prime of the original field this gives order exactly \(eN\), by separability in odd characteristic.
This step requires no identification of that prime with a prime of the trace field.

In v6 take \(q=2,\ b=1\) and power parameter two on \(\alpha\).
For each exceptional ideal, the decomposition group argument there gives two distinct conjugates, after inversion if needed, with equal squares after reduction.
The divided difference for the order power reduces to a unit since the residue characteristic is prime to the order.
Consequently the valuation of the derivative of \(F_2\) at \(\alpha^2\) dominates the exceptional valuation, with the ramification factor cancelled on descent.
The resulting bound on the total exceptional weight over the tower is \(\log|\operatorname{disc} F_2|\).
Each exceptional ideal costs at least \(\log 2\), so eventually both shifts \(4N,8N\) yield \(p\equiv\pm1\bmod eN\).
In particular both satisfy the required modulus \(4N\).

The distinct measures of \(F_4,F_8\) and their irreducibility exclude any common trace root in characteristic zero.
An odd prime ideal dividing both values would force \(p\mid\operatorname{Res}(Q_4,Q_8)\) with \(p\ge4N-1\), eventually impossible.
Different ideals above the same rational prime remain possible.
Each polynomial is monic of degree \(g\) modulo that prime and accounts for at most \(g\) distinct traces, so \(w_p\le2g\).
Odd negative orders from the denominator survive separately.

For the limits one applies v2 and v6 at order \(N\) to \(\alpha^e\), separately for \(e=4,8\).
These are the labels of \(F_e\) itself, while powering a primitive order-\(N\) root of \(P\) would lower its order.
Both \(\alpha^e\) and \(\alpha^{2e}\) have degree \(d\).
The v6 parameter is still two, \(N\ge d^2\) eventually and \(2d=o(\varphi(N))\) for fixed \(P\).
No bound on \(e\mu\) is needed.

In this dyadic application the auxiliary squarefree divisor in v2 is eventually two and the only twist is \(x=-(\alpha^e)^{N/2}\).
Here \(1-x=\Phi_N(\alpha^e)\), the field is fixed, and the height scale is \(T=\varphi(N)e\mu/d\to\infty\).
For fixed positive rates the field cost is constant in \(N\), and the two terms of \(\Phi_N\) give \(R_K(1-x)\le L_K(1-x)\le T+O(1)\) in the degree-normalized notation of v2 with \(K=\mathbb Q(\alpha^e)\).
The lower limit of \(R_K(1-x)/T\) is at least \(1/(1+\varepsilon)\) for every fixed \(\varepsilon>0\).
Taking the limit before decreasing \(\varepsilon\) shows that both ratios tend to one.
The simple-divisor squeeze in v2 and omission of primes over two cost \(o(T)\) on the normalized scale.

In v6 the residue-field layers count every ideal with its residue degree even if the power order is nonmaximal.
An inverse pair with rational trace gives two linear roots or one quadratic orbit.
After deleting ideals dividing \(F_{2e}'(\alpha^{2e})\), simplicity of the squared roots forces simplicity of the originals.
A surviving pair then contributes two in total residue degree, with equal valuations of \(1-\alpha^{eN}\) on the two ideals in the split case by inversion.
The fixed derivative loss is at most \(\log|\operatorname{disc} F_{2e}|\).
This checks the factor two in v6 (10) and the asymptotic (4).
In \(K_N\) each rational label of \(F_e\), counted once, gives one ideal of norm \(p\), so \(2W_{e,N}\sim\varphi(N)e\mu\).
Independently, inverse pairing on the complex orbit gives \(2L_{e,N}\sim\varphi(N)e\mu\) by v2 (2).
The trace-field squeeze \(2W_{e,N}-L_{e,N}\le W^{(1)}_{e,N}\le O_{e,N}\le W_{e,N}\) allows a nonnegative dyadic contribution to \(L_{e,N}\).
It avoids transporting a valuation-one condition between fields.
Since \(\varphi(N)=2D\), disjointness of the odd ideal supports gives the positive asymptotic \((4+8+o(1))D\mu\), hence eventual nontriviality.

### Local symbols and angular order

The integral coefficient contraction gains one digit per squaring after the initial congruence modulo two, even with repeated residue roots.
For exponent four it gives \(F_8-F_4\in8\mathbb Z[z]\), hence \(Q_8-Q_4\in8\mathbb Z[X]\).
For \(D>g\) the fractional parts \(j/D\) in the nonzero terms of \(Q_4(t_N)\) are distinct.
The monic term bounds the minimum by \(g/D\), so \(v_2(x_N-1)\ge3-g/D>2\).
This gives a local unit and a square by the strong Hensel inequality at one with derivative two, including when both trace values have positive dyadic order.
The symbol there is therefore \(+1\).

With Milne's order of arguments, \((u,x)_v=1\) tests whether \(x\) is a norm from adjoining \(\sqrt u\).
At odd places a square residue of the unit \(u\) lifts.
For nonsquare residue, removing the common uniformizer power from the two coefficients of a nonzero norm leaves a unit norm, so its order is even.
Every unit occurs since the two residue sets of size \((|\kappa|+1)/2\) intersect and a nonzero coordinate has a unit partial derivative.
Multiplying by the norm of \(\pi^j\) covers all even orders, including negative ones.
Thus the local factor is exactly \(\chi_\kappa(\bar u)^{v_{\mathfrak q}(x)}\).
At a real place the negative case requires both entries negative.
The real product for row \(a\) is therefore \((-1)^{(S_Ns)_a}\), while the finite product is \((-1)^{c_N(I_N)_a}\).
The product formula gives \(S_Ns=c_N(I_N)\) over \(\mathbb F_2\), with no change of sign convention or transpose.
In angular order the traces strictly decrease and neither polynomial vanishes at a sample.
The quotient has the sign of their product, so disjoint open intervals witnessing changes require distinct roots of a polynomial of degree \(2g\).
There is no closing interval.
This proves the jump bound and completes membership in \(\mathcal I_N(d)\).

### Uniformity and negation

In (1) the same \(\delta\) works for every \(k\).
Fixing \(P\) first allows \(k=d\) and discarding finitely many conductors depending on \(P\).
The remaining good dyadic conductors are unbounded, giving \(12\mu\ge\delta\).
Content, a primitive factor's leading coefficient or its nonzero constant coefficient of magnitude at least two already costs at least \(\log 2\).
Removing zero roots and using additivity with multiplicities thus supplies a positive-measure unit factor below this threshold whenever \(0<m(f)<\log 2\).
This also accounts for constants and nonprimitive inputs.

For a degree drop under power \(n\), put \(L=\mathbb Q(\alpha^n)\), \(a=[\mathbb Q(\alpha):L]>1\), \(\gamma=N_{\mathbb Q(\alpha)/L}(\alpha)\) and \(b=[L:\mathbb Q(\gamma)]\).
Equal moduli in each embedding fiber give \(m(\gamma)=m(\alpha)/b>0\) and the degree falls to \(d/(ab)\).
The norm stays a unit, so iteration terminates with all positive powers preserving degree.
Smyth's strict threshold applies at this endpoint below \(\log\theta_0\).
Inversion then has no fixed root, giving even degree and the reciprocal polynomial needed for (3).
The complementary range includes equality at either threshold and yields exactly (2).

Failure of (1) requires for every \(\varepsilon>0\) one \(k\) for which only finitely many dyadic conductors are good.
The resulting strict witnesses at every sufficiently large dyadic conductor give exactly (9).
If the gap fails, one may first obtain a fixed endpoint with \(12\mu<\varepsilon\), then use (3) on the entire tail.
The reverse implication lacks a realization of these ideals by such polynomials.

### Constant signatures and subgroup orders

At \(\sigma_{3^i}\mathfrak q\) the character at \(3^j\) uses the index \(j-i\) at \(\mathfrak q\).
This gives the convolution \(Av\), with constancy equivalent to annihilation by \(1+T\).
The norm gives \((-1)^{v(1)}=\chi_p(-1)\).
For \(p\equiv-1\bmod4N\) this makes \(v\) a unit, forcing the nonempty support of \(A\) to be all \(D>k\) primes.
Only \(p\equiv1\bmod4N\) remains.

The stabilizer of size \(b\) acts freely, so \(b\mid w\).
It is the restriction kernel for \(M=N/b\), and all fibers have size \(b\) by complete splitting.
Descent leaves a nonempty support with trivial stabilizer.
The product of characters along a fiber uses the relative norm, and every sign from (6) disappears since \(\chi_p(-1)=1\).
Thus the lower character vector is constant by surjectivity, and the same norm argument pulls a constant vector back for any allowed fiber.

A singleton gives \(h=b\).
Otherwise \(B=D_M=D/b\) and the exponent \(\nu\) of \(1+T\) in the descended indicator is below \(B/2\), since a larger or equal exponent would give invariance under the involution.
Cancelling its unit factor gives \((1+T)^{\nu+1}v'=0\), hence \((1+T^{B/2})v'=0\).
This pair of primes is a complete fiber to \(K_{M/2}\) with zero character below.
Here \(h=2b\le w\), and the replacement at the original conductor costs at most \(w\log p\).
Together with pullback this proves equality of the infima in (4).

For \(h\le k,\ M=N/h>32\), both \(-1\) and all \(M\)-th roots are squares.
Hence \(f(-j)=f(j)\), and the factor \(z^{-a}\) in (12) contributes one.
A clique gives zero character.
For either constant character, multiplying an odd index by \(3\) multiplies \(f\) by the same sign.
The involution \(1+M/2\) represents \(3^{D_M/2}\) modulo signs with \(D_M/2\) even, so the two factors in the formula for \(f(2a)\) agree for odd \(a\).
If \(2a\ne0\bmod M\), then \(a\) and \(a+M/2\) have the same dyadic valuation.
Induction therefore gives one at every nonzero even index, making \(H_{M/2}(p)\) a clique.
The new index \(2h\le2k\) still has \(M/2>16\) and retains \(p\equiv1\bmod4N\).
This proves (5), also with empty infima.

For each threshold, first use the restricted (9) with half that threshold and enlarge the cutoff to ensure \(N>32k\).
Then (5) gives (13) with the fixed bound \(2k\).
Conversely (13) bounds \(\lambda_N(k)\) directly on a tail.
A strict bound on an infimum gives an actual witness.
The cost \(h\log p/D_N=\log p/D_{N/h}\) permits \(h,p\) to vary with \(N\) under this fixed bound on \(h\).
Sporadic conductors do not suffice.
The convolution uses a single rational prime, and the annihilation uses constancy.
No extension to mixed primes or positive jump counts follows.
Even a proof of (13) would negate only the proposed sufficient condition and would leave the unrestricted problem unresolved.

### Evidence and reuse

I accept Ope26u relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` for the equal-field unit triple.
At \(n=2,\ b=1\) the exceptional polynomial is one, the relative charge vanishes, and the constant for fixed positive rates precedes the fields and tuple.
For \((x,-1,1-x)\) all coordinates are nonzero and the finite height factor is one.
The archimedean product uses embedding multiplicities and a single division by the absolute degree after taking logarithms, giving at least \(h(x)\).
The normalized radical charges exactly the distinct prime ideals dividing \(1-x\), once each.
I compared the declaration, definitions, immediate proof interfaces and retained verification evidence.
The two challenge files have identical hashes.
The placeholder belongs to the challenge, and the solution entry supplies a proof term.
The reported successful comparison concerns SharpHigherABC, separately from the four-term minimality issue.
The reported per-module replay is distinct from the bundled reader that could not read the export.
I did not run Lean, replay kernels, verify the build environment or audit the entire external proof.
The other external theorems are used at statement and applicability depth without a new audit of their underlying proofs.

The mathematical prefixes of C933 v2, v6 and v8 through lines 192, 263 and 446 match the respective digests in R1812, R1817 and R1822.
The Ope26u unit matches the digest in R1812.
The 12,017-byte C917 v42 mathematical text matches R1571, while R1565 records a different earlier candidate.
I checked the present field calculation directly and used R1565 only for comparison and its source checks.
R1573 covers the field argument including the smallest conductor.
R515 is self-review for C231, and R1126 independently checks the descent in its application.
The bindings below distinguish these earlier checks from the present finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Angular signatures](../../claims/Yin_C_G0933_v9.md#statement) | All definitions, domains, unit and rank assertions, common threshold in (1) and conditional conclusion (2). |
| [Finding](#finding) | [Polynomial transfer](../../claims/Yin_C_G0933_v9.md#transfer) | Fixed reciprocal input, degree preservation, full observation, both powers and all assertions of (3). |
| [Finding](#finding) | [Single-prime comparison](../../claims/Yin_C_G0933_v9.md#comparison) | Both constant vectors, admissibility, infimum conventions, replacement, (4) and (5). |
| [Finding](#finding) | [Field and signature matrix](../../claims/Yin_C_G0933_v9.md#proof) | Conductor convention, integral basis, ramification, trace primes, norm sign (6), generator and invertibility. |
| [Finding](#finding) | [Odd support](../../claims/Yin_C_G0933_v9.md#support) | Full-power identities, rank, original order, both resultant arguments, (7) and number of ideals per prime. |
| [Finding](#finding) | [Four weights](../../claims/Yin_C_G0933_v9.md#weights) | Norm factors, rational labels of each powered polynomial, both limits, simple and odd valuations and (8). |
| [Finding](#finding) | [Square at two](../../claims/Yin_C_G0933_v9.md#dyadic) | Three coefficient digits, valuation fractions, unit and strict Hensel inequality. |
| [Finding](#finding) | [Local product](../../claims/Yin_C_G0933_v9.md#symbols) | All places, norm test, negative orders, sign orientation and angular changes without wraparound. |
| [Finding](#finding) | [Gap and exact negation](../../claims/Yin_C_G0933_v9.md#gap) | Order of choices, all integer polynomials, existence descent, strict thresholds, (2) and (9). |
| [Finding](#finding) | [Complete fibers](../../claims/Yin_C_G0933_v9.md#fibers) | Translation action, two residue classes, stabilizer, norm signs, (10)–(11) and both directions of (4). |
| [Finding](#finding) | [Subgroup cliques](../../claims/Yin_C_G0933_v9.md#cliques) | Character ratio (12), involution, induction, retained prime modulus and index change in (5). |
| [Finding](#finding) | [Scope of (13)](../../claims/Yin_C_G0933_v9.md#limits) | Tail quantifiers, strict witnesses, threshold loss, cost and limits of the restricted equivalence. |
| [Finding](#finding) | [C917 v42 conventions](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor, normalized valuation and distinction from the grid-size hypotheses. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Full and real fields, power basis, ramification, valuation and Galois action. |
| [Finding](#finding) | [C917 v49 conventions](../../claims/Yin_C_G0917_v49.md#statement) | Half-conductor starting at four. |
| [Finding](#finding) | [C917 v49 basis](../../claims/Yin_C_G0917_v49.md#field) | Integral real trace basis and degree, independent of the later class-number argument. |
| [Finding](#finding) | [C933 v8 conventions](../../claims/Yin_C_G0933_v8.md#statement) | Full root lists, integral recurrence and location of the measure restriction. |
| [Finding](#finding) | [C933 v8 traces](../../claims/Yin_C_G0933_v8.md#powers) | First paragraph on inverse pairs, degree, total measure, trace polynomial and distinct powers only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original degree, reciprocity and preservation of degree. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank on the free coefficient space counting all coordinates. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with one orbit and no prefix, triangularity and exact reconstruction. |
| [Finding](#finding) | [Resultant convention](../../claims/Yin_C_G0919_v1.md#finite-quotient) | Multiplication determinant for monic coprime polynomials and the common-root test, as a cross-check. |
| [Finding](#finding) | [C933 v6 decision](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Selection of the exceptional-order and trace-weight arguments and R1817. |
| [Finding](#finding) | [C933 v6 exceptions](../../claims/Yin_C_G0933_v6.md#statement) | Dyadic specialization of (1)–(2) at the shifted original orders. |
| [Finding](#finding) | [C933 v6 labels](../../claims/Yin_C_G0933_v6.md#labels) | Inverse pairs with rational trace and (3)–(4) for each fixed powered unit at the original conductor. |
| [Finding](#finding) | [C933 v6 inputs](../../claims/Yin_C_G0933_v6.md#inputs) | Use of v2 for weight and separate unconditional discriminant argument. |
| [Finding](#finding) | [C933 v6 derivative](../../claims/Yin_C_G0933_v6.md#collision) | Dyadic Frobenius, decomposition groups, lift, descent and disjoint summation of exceptional ideals. |
| [Finding](#finding) | [C933 v6 count](../../claims/Yin_C_G0933_v6.md#count) | Residue layers, split and nonsplit multiplicity, (9)–(10) and the bounded loss for fixed powers. |
| [Finding](#finding) | [C933 v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Adopted simple-divisor and norm asymptotics with R1812. |
| [Finding](#finding) | [C933 v2 estimates](../../claims/Yin_C_G0933_v2.md#statement) | Degree normalization and (1)–(2) at each fixed powered unit. |
| [Finding](#finding) | [C933 v2 external input](../../claims/Yin_C_G0933_v2.md#inputs) | Unit specialization in (3) and field cost. |
| [Finding](#finding) | [C933 v2 scale](../../claims/Yin_C_G0933_v2.md#size) | Fixed positive height, coefficient bound and dyadic norm upper bound. |
| [Finding](#finding) | [C933 v2 twist](../../claims/Yin_C_G0933_v2.md#twists) | Eventual auxiliary divisor two, fixed field and the single twist. |
| [Finding](#finding) | [C933 v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Prescribed factor, relative error and order of limits at fixed field. |
| [Finding](#finding) | [C933 v2 multiplicity](../../claims/Yin_C_G0933_v2.md#simple) | Exact order away from two, valuation squeeze and primitive-orbit product. |
| [Finding](#finding) | [C933 v2 scope](../../claims/Yin_C_G0933_v2.md#limits) | Signed logarithm and absence of a gap conclusion. |
| [Finding](#finding) | [C911 v1 setting](../../claims/Yin_C_G0911_v1.md#window) | Meaning of degree preservation only. |
| [Finding](#finding) | [C911 v1 digits and reduction](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at prime two and exponent four, integer factor reduction and endpoint selection. |
| [Finding](#finding) | [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient polynomials, signs, multiplicities and digit gain. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree drop, positive total measure, preservation of units and existence only. |
| [Finding](#finding) | [Sut21c factorization](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Monogenic hypothesis and prime ideals of the real trace field. |
| [Finding](#finding) | [Sut21c principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7, p. 4, compatibility with field norm and multiplicativity. |
| [Finding](#finding) | [Sut21c prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11, p. 5, residue degrees and extension. |
| [Finding](#finding) | [Sut21c factor ideals](../../literature/pdf/Sut21c.pdf#page=9) | Theorem 6.14, p. 9, distinct linear factors in the monogenic case. |
| [Finding](#finding) | [DDK19 attribution](../../literature/pdf/DDK19.pdf#page=8) | Proposition 3 and following paragraph, p. 291, Weber's rank theorem and Hasse's exponent-five example only. |
| [Finding](#finding) | [Con26e Hensel criterion](../literature/Con26e/Yin_U001.md#con26e-u001) | Strong inequality and simple residue-root form in complete extensions. |
| [Finding](#finding) | [Con26e original](../../literature/pdf/Con26e.pdf#page=18) | Theorem 9.1, p. 18, strict derivative comparison. |
| [Finding](#finding) | [Mil96 Hilbert symbol](../literature/Mil96/Yin_U002.md#mil96-u002) | Order of arguments, real place and global product with quadratic roots of unity. |
| [Finding](#finding) | [Mil96 edition](../literature/Mil96/readme.md) | Identification of version 4.03 and the source unit. |
| [Finding](#finding) | [Mil96 local criterion](../../literature/pdf/Mil96--v4.03.pdf#page=122) | Chapter III, Theorem 4.4(a), (b), (d), pp. 113–114, multiplicativity, inversion and norm criterion. |
| [Finding](#finding) | [Mil96 real place](../../literature/pdf/Mil96--v4.03.pdf#page=124) | Chapter III, Remark 4.8, p. 115, real quadratic symbol. |
| [Finding](#finding) | [Mil96 product](../../literature/pdf/Mil96--v4.03.pdf#page=188) | Chapter V, Example 5.4, p. 179, Kummer hypothesis and product over all places. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and scope of the existing source inspection. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Monic minimal polynomial, strict inequality, excluded roots and reciprocal equality. |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses and main theorem in product notation. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 at two for the monic translated polynomial. |
| [Finding](#finding) | [Cyclotomic conventions](../literature/Bel17/Yin_U001.md#bel17-u001) | Monic primitive polynomial, degree and integral factorization. |
| [Finding](#finding) | [Decomposition groups](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8 for residue lifts and degree sums in v6. |
| [Finding](#finding) | [Finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius, fixed field and separability. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root product, multiplicities and one division by the degree for absolute height. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9, (33), squared Vandermonde convention in v6. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 in the uniform background estimates, unnecessary for a fixed positive height. |
| [Finding](#finding) | [Ope26u source unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Digest comparison with R1812 and identity of the external result. |
| [Finding](#finding) | [Equal-field theorem](../literature/Ope26u/Yin_U001.md#equal-field) | Triple case, relative degree one, no exceptional equation, zero charge and constant before the field. |
| [Finding](#finding) | [Triple normalization](../literature/Ope26u/Yin_U001.md#normalization) | Unit ideal of coordinates, embedding weights, height domination and distinct ideal radical. |
| [Finding](#finding) | [Ope26u acceptance](../literature/Ope26u/Yin_U001.md#evidence) | Immediate interfaces, recorded external verification and its limitations. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and separation of specification and solution. |
| [Finding](#finding) | [Challenge](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Definitions and statement through line 64, placeholder in specification. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Imports, declaration and proof term through line 25. |
| [Finding](#finding) | [Height inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, field of ratios and quantifiers. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, base cost and relative charge. |
| [Finding](#finding) | [Discriminant normalization](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, single absolute-degree divisor. |
| [Finding](#finding) | [Radical definition](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, unequal valuations and tuple height. |
| [Finding](#finding) | [Implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, use of the relative Jacobian input through the generic estimate and reduction. |
| [Finding](#finding) | [Relative inequality](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, immediate transfer and joint radical input. |
| [Finding](#finding) | [Transfer conventions](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 8–33, roles of the relative and base degrees. |
| [Finding](#finding) | [Toolchain](../../literature/pdf/Ope26u/lean-toolchain) | Declared Lean version only. |
| [Finding](#finding) | [Manifest](../../literature/pdf/Ope26u/lake-manifest.json) | Mathlib revision pin only. |
| [Finding](#finding) | [The26c edition](../literature/The26c/readme.md#edition) | Correspondence to the manifest pin. |
| [Finding](#finding) | [Mathlib tuple height](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, nonzero tuple product and logarithm. |
| [Finding](#finding) | [Mathlib local factors](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133 and 197–201, infinite multiplicities and finite product for integral tuples. |
| [Finding](#finding) | [Sut26 edition](../literature/Sut26/readme.md#edition) | Date and identity of retained external checks. |
| [Finding](#finding) | [MIT report](../../literature/pdf/Sut26/index.html#SharpHigherABC) | Revision, theorem, pristine Mathlib comparison, reported checks and reader limitation. |
| [Finding](#finding) | [Checked challenge](../../literature/pdf/Sut26/SharpHigherABC.lean) | Byte digest against the retained Ope26u challenge. |
| [Finding](#finding) | [Comparator configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Single theorem, modules, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41, reported acceptances and status. |
| [Finding](#finding) | [Standalone comparison](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, challenge warning, package warnings, separate exports and recorded outcome. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities for the cited primary passages, Ope26u revision and Mil20b registration. |
| [Finding](#finding) | [C917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field selection and original review locator only. |
| [Finding](#finding) | [C917 v49 decision](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Selection of the field argument and its review. |
| [Finding](#finding) | [C933 v8 decision](../../claims/Yin_C_G0933_v8.md#decision-selection-on-trace-labels) | Selection of the powered-trace argument and its review. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the rank calculation and its review. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of the coefficient and reduction arguments and their review. |
| [Finding](#finding) | [C904 v244 decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selected coefficient contraction and independent review. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the retained norm argument and self-review. |
| [Finding](#finding) | [C919 v1 decision](../../claims/Yin_C_G0919_v1.md#decision-common-ideal-loss) | Resultant convention and its review locator. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier candidate only, field calculation and source attribution for comparison. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | C917 v42 field interface and matching 12,017-byte mathematical prefix. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent field check for C917 v49 and its v42 input at half-conductors at least four. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Independent coverage of v8 power identities within its stated assumptions. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank calculation and basis convention. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | Independent coverage of v6 exceptions, residue multiplicities and label weights, including reliance on v2. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent coverage of both v2 limits and the external triple input, without local replay. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent C911 application of the coefficient contraction and all-power reduction. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent check of the coefficient gain with arbitrary residue multiplicities. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed C231 norm descent at existence scope. |
| [Finding](#finding) | [R1150](Yin_R_G1150_v1.md#finding) | Independent verification of the monic multiplication determinant convention. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research context only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives, for scope. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial domain, total measure, multiplicities and completion boundary. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement, for context. |
