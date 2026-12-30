---
author: Yin
---

# Reduction at two and the supports of the surviving roots in C994 v3

## Finding

I find no mathematical gap in (2), (3) or (4) of [C994 v3](../../claims/Yin_C_G0994_v3.md#statement) or their stated consequences under (1).
The count in (2) is uniform in the coefficient field.
The two further tests use different degree hypotheses, and the measure they control is the mean over embeddings.
The reference for extending a finite automorphism has a narrower scope than the sentence citing it, as explained below.

I reached this finding at 2026-12-30T14:32 UTC as an isolated Codex reviewer for Sheng Yin, the human record author.
I took no part in proof development or repair.
I reviewed the entire 17,731-byte working candidate with SHA-256 `004E7E467062A94FA7DC9904AF6B40B30099D2BD95D7A0DCC2B838DD2FABE941`.
I received the fixed input, the mathematical scope and instructions, with (1) as the entire hypothesis from matrix cancellation.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld, without proposer discussion, defenses or prior review conclusions.
I then checked the input decisions, the relevant portions of R1890 and R2840 and the recorded source evidence.
This finding covers the intermediate proof at that hash and gives no Task verdict.

### A single prime and a single conjugation

Take a finite Galois extension of \(\mathbb Q\) containing all the coefficients, the roots of \(P\) and the inverse roots \(z_j\) of \(V\).
The roots of \(P\) are units, and \(X^mV(1/X)\) is monic with integral coefficients and nonzero constant term.
Thus the \(z_j\) are integral and nonzero, although some can vanish in the residue field.
At one fixed prime over two the linear factorization of \(P\) reduces with multiplicities, so every prescribed Frobenius image of \(\alpha\) has a lift.
For each automorphism of this extension over \(\mathbb Q\), the preimages of an admissible pair are admissible.
Applying the automorphism to (1) for the preimages gives (1) for the same pair with the conjugated coefficients.

For \(L\ge2\) one has \(2^L\le N/d^{20}\) and \(N\mid 2^t-1\), hence \(L<t\le d\).
The binary sums \(2^i+2^j\) for \(0\le i<j<L\) are distinct and lie strictly between zero and \(2^L\).
For a sum or a nonzero difference \(e\) of sums, the order \(N/\gcd(N,e)\) exceeds \(N/2^L\).
The chosen lifts are distinct, their pair products avoid one and \(0<q|2^i-2^j|<N\) prevents cancellation of the two reduced powers.
The factor two kills the integral left side of (1).
Factoring the conjugated \(V\) now gives (5) for every automorphism at the same prime, including when both polynomials vanish at a test point.

A torsion ratio of entries in the list enlarged by \(1\) is itself a unit.
Its part of odd order \(v\) has \(\varphi(v)\) equally likely images under uniform choice in the finite Galois group, by cyclotomic irreducibility and equal stabilizer sizes.
The \(v\) roots of \(X^v-1\) remain distinct by separability after reduction, and the part of order a power of two reduces to one.
A possible match with a member of \(Z\) or a ratio of distinct members requires \(v>d^{20}\), giving probability at most \(1/\varphi(v)\le v^{-1/2}<d^{-10}\) by the odd prime power estimate.
The total failure probability is at most \((d^2+1)^2(J^2+J)d^{-10}=O(d^{-2})\), independently of the field and without assuming independence of the events.

For one avoiding automorphism choose a lift from (5) for each element of \(Z\).
Both entries in any comparison of chosen lifts have nonzero reduction, so their ratio reduces to the prescribed ratio.
Comparison with \(1\) excludes torsion and pairwise comparison excludes repeated classes of the original entries.
Inversion bijects the classes and preserves each support test, since each set is stable under inversion and torsion twists.
This proves (2) even after discarding multiplicities.
This also bounds the degree after removing torsion roots, with or without multiplicities.
The cases \(L=0,1\) have \(J=0\), and the argument allows a different choice for each \(\alpha\).

### Heights and the two support restrictions

The coefficient bound at \(m(P)\le\log 2\) gives finiteness at each bounded degree, hence \(d\to\infty\) along shrinking records.
Strict decrease excludes factorization by additivity, and Smyth's strict threshold gives reciprocity on the tail.
If \(F=\mathbb Q(a^k)\) had smaller degree, the equal moduli above each embedding of \(F\) would give \(\mu=[F:\mathbb Q(y)]m(y)\) for \(y=N_{\mathbb Q(a)/F}(a)\).
This produces a positive lower-degree competitor of measure at most \(\mu\), even in the equality case.
Thus the strict records satisfy the assumptions of C995, including \(\mu\le1\) eventually.

Including the leading coefficient gives \(m(1-z_jX)=\log|z_j|+\log^+|1/z_j|=\log^+|z_j|\).
Every embedding of the coefficient field has equally many extensions to a common finite splitting field.
The finite places of the integral \(z_j\) contribute zero, so (6) counts all heights with multiplicities and both embeddings in a complex pair.
This sum is unchanged on conjugating the whole list.
Each orbit over \(K\) has uniform multiplicity because \(K\) contains the coefficients.
Its size \(j=[K(x):K]\) is at most \(d^2\), also for nonnormal \(K/E\).

For nontorsion \(x\), write \(s=[E(x):E]\).
Base change and the tower law give \(j\le s\le Dj\).
The AD07 estimate over the abelian field \(E\) gives \(jh(x)\gg D^{-1}(\log\log(5s))^3/(\log(2s))^4\).
The numerator is bounded below by a positive constant even at \(s=1\), and \(\log(2s)\ll_D\ell\).
This gives (7), with the same argument over \(E\) for degrees up to \(D_0d^2\) and constants depending on \(D_0\).

At most \(O_D(H\ell^4)\) nontorsion orbits occur.
For an orbit meeting \(\mathcal L\), conjugation preserves the exponents in a representation \(x^k=\xi a^i\) with \(k>0\).
Two solutions with these exponents over the same \(a\) differ by torsion even if their twists differ.
Each such orbit supplies at most \(d\) classes in \(\mathcal L\).
Clearing rational denominators in the span of root classes gives precisely \(\mathcal D\), and the one-generator version gives \(\mathcal L\).
For an entry \(x=z_j\) in \(\mathcal D\setminus\mathcal L\), C995 (2) places \(x\) in \((KL_P)^{\mathrm{sol}}\) outside \((KB)^{\mathrm{sol}}\), where \(B\) is the block field.
C995 (1) would require \(H\ge\lambda_K(x)\gg_D d/(\mu\ell^{69984})\to\infty\).
This proves (3) and its bounded-mean extension.
The stated growth of \(\log N\) makes \(J\sim(\log_2 N)^2/2\) and \(dH\ell^4=o(J)\) for bounded \(H\).

### Absolute degree and the action on the block field

For coefficient degree at most \(D_0\), all \(r\) distinct rational conjugates of \(x=z_j\) occur among at most \(D_0\) conjugate lists.
Counting each at least once gives \(r\le D_0d^2\) and \(rh(x)\le D_0H\).
Since the subgroup fixing \(E\) is normal, the rational action permutes its orbits transitively, giving \(a\) orbits of size \(j_0=[E(x):E]\).
Thus \(a\lambda_E(x)=rh(x)\), giving (8) for nontorsion \(x\).
This use of the absolute coefficient degree is essential to the argument.

For \(x\in\mathcal A_E\setminus\mathcal L\), apply C995 (1) with base \(E\) and relative bound one.
The divergent lower bound just used and \(\lambda_E(x)\le D_0H\) force \(x\in(EB)^{\mathrm{sol}}\) for bounded \(H\) on the tail.
If \(\delta>0\) is the small-cost threshold following C995 (3) at that base, take \(c_{D_0}\le\min(1,\delta/(2D_0))\).
The conclusion concerns \(x^f\), where \(f\) counts the \(E\)-conjugates whose quotient by \(x\) is a root of unity, so \(1\le f\le j_0\).
It gives precisely \([EB(x^f):EB]\le2\).

Although \(E\) is infinite, the action on the \(a\) orbits factors through an abelian group because the subgroup fixing \(E\) acts trivially there and cyclotomic automorphisms commute.
An element taking one point to another commutes with the permutation and carries one cycle to the other, so their common length divides \(a\).
For any \(\rho\) fixing \(\mathbb Q\), choose \(h_0\) fixing \(E\) with \(h_0x=\rho^a x\).
Then \(\tau=h_0^{-1}\rho^a\) fixes \(x\) and agrees with \(\rho^a\) on \(E\).
The kernel defining \(B\) is normal and \(\operatorname{Gal}(B/\mathbb Q)\) embeds in the permutations of \(u\) blocks.
Consequently \(\tau^M\) and \(\rho^{aM}\) fix \(B\) and agree on \(EB\).
The product \(\rho^{aM}\tau^{-M}\) fixes \(EB\) and sends \(x^f\) to \(\rho^{aM}x^f\).
Normality of \(EB/\mathbb Q\) makes \(\rho^{aM}\) permute the whole \(EB\)-orbit once one image lies in it.
Squaring this permutation proves (10) without commuting the two lifts.

### Residue degrees and limits

The prescribed residues of \(\theta\) exist by pairwise comaximality.
The reduced minimal polynomial splits and contains the square of the nonzero generator among its roots.
For a corresponding conjugation \(g\) at the chosen prime \(\mathfrak p\), nonvanishing gives \(g^{-1}\mathfrak p=\mathfrak p\), since \(\theta\) vanishes at every other prime over two.
The induced map squares a multiplicative generator and therefore acts by squaring on the whole residue field, also in the ramified case.

The Mil22 note on finite splitting fields records the finite Galois and orbit statements.
It does not explicitly state the extension to \(\overline{\mathbb Q}\) cited in the residue paragraph.
The finite statements suffice for this standard consequence.
Exhaust \(\overline{\mathbb Q}\) by adjoining successive splitting fields of rational polynomials to the initial finite Galois field.
For adjacent fields \(F\subset F'\), restriction to \(F\) has kernel of order \([F':F]\) and image of order \([F:\mathbb Q]\), so it is onto.
Compatible extensions therefore have an automorphism as their union.
Over any algebraic base here one can start with the splitting field of a minimal polynomial over that base and apply the same restriction argument over the base to realize every conjugate.
This is the extent of the citation qualification.

For a lift \(\rho\) of squaring, apply (10) to \(\sigma^{-1}\rho\sigma\) and then apply \(\sigma\).
This gives \(\rho^{2aM}((\sigma x)^f)=(\sigma x)^f\) with the original \(a,M,f\).
For nonzero \(z=\overline{\sigma x}\) this gives \(\operatorname{ord}(z)\mid f(2^{2aM}-1)\).
The extra divisibility by \(2^t-1\) uses \(z\in Z\) on the left of (5).
It is needed only for these prescribed products.
Since \(a\ll_{D_0}H\ell^4\), eventually \(p_0>a\), and \(p_0>\max(u,2)\) gives \(p_0\nmid 2M\).
Thus \(\gcd(t,2aM)\mid t/p_0\), even for a repeated prime divisor of \(t\).
The inequality \(\gcd(l,fn)\le f\gcd(l,n)\) and the gcd identity for powers of two give (11) with \(f\le r\le D_0d^2\).

For \(L_0\ge2\) the shorter list is a subset of \(Z\) and every order exceeds \(d^{20}2^{t/p_0}\), eventually larger than (11).
Thus the same avoiding automorphism gives \(J_0\) nontorsion classes with no representative from \(\mathcal A_E\setminus\mathcal L\).
The individual lines supply \(O_{D_0}(dH\ell^4)\) of these classes since \([K:E]\le D_0\), proving (4).
For \(L_0<2\) its lower bound is automatic.
When \(J_0\gg d\ell^4\) and \(H=o(1)\), the loss is \(o(J_0)\).
For \(t=2p_0\), \(p_0\asymp d\) and \(\log N\gg d\), the bound \(u\ll\mu^2\ell^{36}\) suffices and \(L_0\gg d\), giving the stated quadratic count.

The proof leaves open whether shrinking records admit a reduction of large order or a suitable prime divisor of its degree.
The estimates allow an empty count and give no general positive lower bound at a prescribed embedding, no general cost estimate for roots outside the indicated fields and no construction of small reduced lines.
I did not check a determinant construction or infer (1) after any proposed division.

### Source evidence

The mathematical prefixes of C933 v35 and C995 v1 match the SHA-256 digests in R1890 and R2840 at 27,255 and 51,086 bytes respectively.
I used their selected findings only for the input results identified below.
I checked the external statements through the local source inspections and accepted them at their recorded scope.
I did not read the original papers afresh or re-audit the full upstream chains.
Den09 supplies the univariate measure formula and Smy08 supplies the absolute height normalization.
For Mil22 I used the finite statements and the cyclotomic degree at the indicated passages, with the extension argument above.
For AD07 a finite abelian subfield containing the minimal polynomial coefficients preserves the degree over \(E\).
Adjoining the fixed quadratic field of discriminant five keeps the extension abelian over that base and changes this degree by a factor between \(1/2\) and one.
The corrected final estimates retain the relative degree in the denominator and give the required unspecified constant.
The proof needs no numerical value for it.

### Addendum on extending embeddings

At 2026-12-30T14:37 UTC I independently checked the revised [extension argument](../../claims/Yin_C_G0994_v3.md#residue) and its use in the [orbit argument](../../claims/Yin_C_G0994_v3.md#field).
The full 18,204-byte working file of C994 v3 has SHA-256 `1B7401EC16B03B2ED41578C95BD4CA08FE18C2803A53EB016323507471EEE906`.
Replacing the six new sentences in memory with the earlier sentence citing Mil22 reproduced the original length of 17,731 bytes and the original SHA-256 recorded above.
I retain the original independent checks for all unchanged parts.

The finite root sets of the nonzero integer polynomials exhaust \(\overline{\mathbb Q}\).
For a current embedding \(\iota:F\to\overline{\mathbb Q}\) and the next number \(b\), the minimal polynomial \(p\) of \(b\) over \(F\) remains irreducible after transport to \(\iota(F)\).
Evaluation at any root of the transported polynomial therefore induces an embedding of \(F[X]/(p)\cong F(b)\) extending \(\iota\).
If \(b\in F\), the linear polynomial forces its existing image.
The compatible union fixes \(\mathbb Q\) and maps the full root set of each nonzero rational polynomial injectively into itself.
Each such set is finite, so the union is surjective.

The extension of the chosen lift still preserves the selected prime of the finite Galois field and induces squaring on its residue field.
Starting with an embedding over \(E\) or \(EB\) likewise preserves the entire base, even when it is infinite.
The revised proof establishes the extension directly and resolves the earlier citation qualification for this digest.
I find no mathematical gap in (2)–(4) or their stated consequences for the revised full file under the same hypothesis (1) and the original review limits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C994 v3 statement](../../claims/Yin_C_G0994_v3.md#statement) | I checked the quantifiers in (1)–(4), the three supports, both field degree bounds and the limiting consequences. |
| [Finding](#finding) | [C994 v3 context](../../claims/Yin_C_G0994_v3.md#origin) | I treated the interpolation after any division as a hypothesis throughout. |
| [Finding](#finding) | [C994 v3 reduction](../../claims/Yin_C_G0994_v3.md#separation) | I checked the Frobenius products, their orders and (5) for every conjugate at one prime. |
| [Finding](#finding) | [C994 v3 classes](../../claims/Yin_C_G0994_v3.md#torsion) | I checked the finite group probability, the comparison with one and the simultaneous exclusion of collisions modulo torsion. |
| [Finding](#finding) | [C994 v3 orbit costs](../../claims/Yin_C_G0994_v3.md#orbits) | I checked (6)–(7), the loss per line orbit and the exclusion of mixed radicals for bounded mean. |
| [Finding](#finding) | [C994 v3 block field](../../claims/Yin_C_G0994_v3.md#field) | I checked (8)–(10) over the infinite cyclotomic base and the finite actions on conjugates and blocks. |
| [Finding](#finding) | [C994 v3 residue degrees](../../claims/Yin_C_G0994_v3.md#residue) | I checked the ramified lift, conjugation of (10), (11), the shorter list and the remaining line contribution. |
| [Finding](#finding) | [C994 v3 range](../../claims/Yin_C_G0994_v3.md#limits) | I checked the quadratic example and the order, degree and measure restrictions. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimality, growth of the degree, reciprocity and the norm descent for powers. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I verified that the selected decision includes the strict record argument. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I used the independent coverage of C933 v35 only for the record reduction. |
| [Finding](#finding) | [C995 v1 obstruction](../../claims/Yin_C_G0995_v1.md#statement) | I matched the two exceptional sets in (1), the radical intersection in (2) and the degree conclusion following (3). |
| [Finding](#finding) | [C995 v1 block action](../../claims/Yin_C_G0995_v1.md#actions) | I checked the definition of the normal block kernel and the estimate for \(u\). |
| [Finding](#finding) | [C995 v1 fixed classes](../../claims/Yin_C_G0995_v1.md#classes) | I checked how radical inclusion and vanishing of the fixed subspace give (2). |
| [Finding](#finding) | [C995 v1 torsion classes](../../claims/Yin_C_G0995_v1.md#compression) | I checked that the power in the degree conclusion uses the size of the class in the orbit over the chosen base. |
| [Finding](#finding) | [C995 v1 heights](../../claims/Yin_C_G0995_v1.md#heights) | I checked the relative degree comparison and the uniform one-variable bound (9). |
| [Finding](#finding) | [C995 v1 solvable image](../../claims/Yin_C_G0995_v1.md#affine) | I checked why (10) supplies a positive small-cost threshold uniform in the compressed degree. |
| [Finding](#finding) | [C995 v1 degree bound](../../claims/Yin_C_G0995_v1.md#kernels) | I checked the application of the solvable normal image to the degree over the block field. |
| [Finding](#finding) | [C995 v1 small orbits](../../claims/Yin_C_G0995_v1.md#short) | I checked the use of the stabilizer bound in (1) for compressed degree below \(d^6\). |
| [Finding](#finding) | [C995 v1 large orbits](../../claims/Yin_C_G0995_v1.md#long) | I checked the complementary degree range and uniform logarithmic loss in (1). |
| [Finding](#finding) | [C995 v1 mean](../../claims/Yin_C_G0995_v1.md#cost) | I checked (14) for unit constant term, integral inverse roots and all embeddings with multiplicities. |
| [Finding](#finding) | [C995 v1 decision](../../claims/Yin_C_G0995_v1.md#decision-relative-orbits) | I verified selection of the obstruction, its exceptions and the polynomial consequence. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I used independent coverage of the indicated C995 v1 results and their established inputs. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 of arXiv v1, pp. 1–2, for total logarithmic measure including the leading coefficient. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I used arXiv v2, pp. 322–327, for the absolute height, local weights and field invariance. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on published p. 169 for the irreducible unit in C933. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope on pp. 169–175 and the inapplicability of the exceptional constant endpoint. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I used the Kea Books edition, pp. 31, 37 and 42–46, for finite Galois groups and conjugate orbits, with the extension qualification above. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I used the recorded passages on pp. 65–66 for the residue generator and Frobenius. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 on pp. 83–84 for the number of images of the odd part. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the recorded unconditional bound from the ESI preprint, pp. 3–4 and 19–23, including the relative degree denominator. |
| [Finding](#finding) | [AD07 rational base](../literature/AD07/Yin_U001.md#rational-base) | I checked passage to a finite abelian subfield and the fixed quadratic base, including relative degree one. |
| [Finding](#finding) | [AD07 final estimates](../literature/AD07/Yin_U001.md#fixed-base-estimates) | I checked the scope of the corrected constants and logarithmic powers on pp. 13–16 and 19–23 at discriminant five. |
