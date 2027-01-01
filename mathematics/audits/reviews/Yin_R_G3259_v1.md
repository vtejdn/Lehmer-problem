---
author: Yin
---

# The degree of \(u\) when two inverse images multiply to \(u^r\)

## Finding

At 2027-01-01T09:53 UTC I found no mathematical gap in the full argument of [C1024 v5](../../claims/Yin_C_G1024_v5.md#statement).
For every triple in (1) with nontorsion \(u\), the proof establishes \(d\ge br/800>N/2000\).
The conclusion \(m(P_u)\ge c_0/2000\) holds for each \(c_0>0\) subject to \(Nh(u)\ge c_0\).
This intermediate review makes no Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1024_v5.md` with SHA-256 `1155DFE4185C9D729AFD1B1DA94180C8C88EE35E9C0C2A7D8E15704A10AAF869`.
I received the fixed input, the review instructions, the mathematical objective and the main agent's startup facts.
The candidate itself identifies earlier evidence for its inputs.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories excluded, before consulting the input decisions, earlier findings or source inspection records.
I received no proof-development discussion or author defense.

### Inversion and the radial estimate

The nonzero value of \(G(w)\) forces \(B(w)\ne0\) for each argument, so the reversed denominator at \(1/w\) stays nonzero even in the presence of a common factor.
Simultaneous inversion reciprocates both images and preserves the product equation.
At each finite place the chosen orientation gives \(1\le |u|\le R^{2/r}\).
For \(R>1\) both top terms dominate strictly since \(a,c<b\), forcing \(|u|=R^{b+1}\) with \(b+1>2/r\).
Thus \(R=1\), and the product forces all three finite absolute values to be one in either orientation.

At a complex embedding the two oriented moduli lie in \([R^{-1},R]\), and their product is \(\exp(r|\log|\sigma u||)\).
This proves both absolute bounds in (4), including ties and \(|\sigma u|=1\).
Dividing \(|G(X)|\,|B^*(X)|\) by \(R^{b+1}\) gives \(|B(X)|\le3R^{2/r-1}\).
Since \(B(X)+1=X^b(1-X^{-c})\) and \(1-1/b\ge2/3\), the right side of the second bound in (5) follows.
For \(\lambda\ge1\) its left side is at least \(1-e^{-1/Q}\ge1/(Q+1)\ge1/(2Q)\), and \(L>1\) covers the remaining range.
The reverse triangle inequality bounds the distance from a nonzero number to its phase by its distance to one.
The phase of \(X^{-c}\) is the phase of \(\sigma(w^c)\) or its conjugate, so the factor two in (7) covers both signs.
A positive threshold forces \(R>1\), excluding a torsion witness.

### The two inputs and the powers

For each \(z\) the extension count in characteristic zero repeats every conjugate exactly \([K:\mathbb Q(z)]\) times.
In particular the square of the raw norm in (8) is \(D^2\mathbb E[(\log|\sigma z|)^2]\) for a unit, with \(D=\deg z\) and both embeddings of every complex pair counted.
I checked the use of C855 v2, part A, against (SC16)–(SC20) and the scope of R1086.
With the indices \(e,f\) in (SC18), the sum of squared logs changes by \(e/f\) and the degree by \(1/(ef)\), so the raw norm is multiplied by \(1/f\le1\).
The identity \(\gamma^n=(\alpha^n)^e\) preserves nontorsion, and the degree strictly drops.
At a reciprocal endpoint the common disk comparison counts both squared and fourth-powered endpoints of every original root.
The integral nonrational germ has infinitely many nonzero integer shifted Hankel determinants, giving (SC9) by the capacity bound.
Using (SC14) at \(s=1,\ t=1/D\) for endpoint degree \(D\) gives \(DE_2\ge1/20\), hence raw norm squared at least \(1/10\) by reciprocal pairing.
At a nonreciprocal endpoint the accepted Smyth estimate, the product formula and Cauchy–Schwarz give raw norm at least \(2\log\theta_0>2/5\).
These alternatives require no lower bound for \(Nh(u)\).

For C904 v271, (3), the base field \(\mathbb Q\) has one embedding, so the square is taken after averaging the phases of all \(D\) conjugates.
For the units used here the difference of distinct conjugates is a nonzero algebraic integer.
Its norm gives a nonnegative sum of archimedean log distances, and the two normalizing factors cost \(2h(z)\) per ordered pair on average.
For conjugates \(\beta_i\) put \(v_i=\beta_i/\max(1,|\beta_i|)^2\).
The disk identity bounds the normalized distance by \(|1-v_i\overline{v_j}|\) for two moduli on the same side of one, with equality in the mixed case.
For \(D\ge2\) take \(t=1-1/D\) in the absolutely convergent logarithm series.
The diagonal contributes at most \((\log D)/D\), and the factor \(\sqrt t\) off the diagonal costs at most \(-(D-1)\log t/(2D)\).
After division by \(t\), the squared modulus of the reflected mean is at most \((2\log D+1)/D+2h(z)\).
Passing to phases costs at most twice the mean absolute log modulus, equal to \(4h(z)\) for units.
This gives (9) since \(2\log D+1\le3\log(2D)\), and \(D=1\) follows directly.

For \(s\ge18\), if the tail is nonempty then \(Q\ge e^{2s/3}/8\).
The decrease of \(\log(8Q)/Q\) gives \(jL/Q\le8s e^{-s/2}\) for every \(1\le j<k\).
This bounds both the height and the root mean square of the log moduli of the conjugates of \(z_j=w^{cj}\).
Each \(z_j\) is a nontorsion unit for a fixed nontorsion \(w\), so (8) bounds its own degree below by \(D_*(s)\), even if taking the power lowers the degree.
For \(s\ge18\) this lower bound increases from a value exceeding two.
Using the decrease of \(\log(2t)/t\) there and \(\log(2D_*)\le s/2\) in (9) yields (11) since \(48/s+12\sqrt{10}<49\).

### The probability space and the conclusion

For each fixed nontorsion argument the expectation in (12) runs over all embeddings of \(K\).
Since \(k=\lfloor e^{s/6}\rfloor\), the diagonal weight is \(1/k\le2e^{-s/6}\).
The off-diagonal weights sum to \((k-1)/k\), and (11) gives \(|\mathbb E\xi^j|\le7s e^{-s/4}\) for each required frequency.
On its arc the telescoping bound gives \(|1-H_k|\le8e^{-s/2}<1/2\), so the indicator is bounded by \(4|H_k|^2\).
Taking the union over at most two fixed arguments handles the varying maximizer without conditioning any phase mean on that choice.
Coincident arguments only repeat an event, and \(Q<e^{2s/3}/8\) makes the tail empty.

The second moment concerns the nonnegative \(\lambda\) on this finite embedding space for each fixed triple.
Averaging the integral of \(2s\) up to \(\lambda\) costs at most \(18^2\) below the threshold.
Extending only the positive majorants of the remaining integrals to zero gives \(18^2+32\cdot36+112\cdot128=15812<16000\), uniformly even for \(c=1\).
Applying (8) to \(u\) itself and using (4) gives \(br\le2\sqrt{10\cdot16000}\,d=800d\).
Since \(0<N\le7br/3\) and \(7/6000<1/800\), the strict comparison in (2) follows.
The torsion example has \(B(1)=B^*(1)=-1\) and degree one for unbounded \(br\).

The moment estimate supplies an upper bound on the root mean square of \(\log|\sigma u|\).
The proof uses \(Nh(u)\ge c_0\) only to bound the last factor in \(m(P_u)=(d/N)Nh(u)\).
A uniform lower bound for \(Nh(u)\) and a reduction of arbitrary integer polynomials to (1) both lie outside the conclusion.

### Source scope

I found the cited evidence sufficient for the uses in v5.
Den09 supplies normalized Haar measure, and the centered Jensen formula in Hay59 supplies the root calculation with multiplicity and integrable boundary zeros.
Removing any zero at the origin leaves the integral unchanged.
The Smy08 normalization gives \(m(P_z)=\log A_z+\sum_\beta\log^+|\beta|=(\deg z)h(z)\), retaining the leading coefficient and the degree factor.
The DTU17 attribution agrees with \(k|H_k|^2\) at index \(k-1\), and the probability estimate follows by direct expansion.
I used the local source inspections and the fixed input reviews at their recorded scopes, including the classical capacity, Hankel and nonreciprocal inputs of C855.
I did not re-audit the original external proofs.
The earlier versions of C1024 provide the shared equations and the comparison involving \(1+\log(b/c)\) only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1024_v5.md#origin) | I checked the comparison with the earlier largest-modulus estimate. |
| [Finding](#finding) | [C1024 v5 statement](../../claims/Yin_C_G1024_v5.md#statement) | I checked all parameters, the domain in (1), the degree in (2) and the quantified implication in (3). |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G1024_v5.md#units) | I checked simultaneous inversion, strict dominance and the unit conclusion. |
| [Finding](#finding) | [Radial estimates](../../claims/Yin_C_G1024_v5.md#radial) | I checked (4)–(7) for both orientations and the choice of a nontorsion witness. |
| [Finding](#finding) | [Embedding averages](../../claims/Yin_C_G1024_v5.md#inputs) | I checked the weight of each conjugate and the precise specializations in (8) and (9). |
| [Finding](#finding) | [Powers at a fixed threshold](../../claims/Yin_C_G1024_v5.md#powers) | I checked (10) and (11) at each actual power degree throughout the frequency range. |
| [Finding](#finding) | [Counting embeddings](../../claims/Yin_C_G1024_v5.md#tail) | I checked (12) and (13) on the full embedding space, including the empty event and repeated arguments. |
| [Finding](#finding) | [Second moment and degree](../../claims/Yin_C_G1024_v5.md#degree) | I checked the finite average, the integrals, the raw norm of the image and both constants in (2). |
| [Finding](#finding) | [Total measure](../../claims/Yin_C_G1024_v5.md#scope) | I checked the extra height premise, the boundary example and the limits of (3). |
| [Finding](#finding) | [C855 v2 part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the raw square norm bound for all nontorsion units. |
| [Finding](#finding) | [C855 v2 reciprocal case](../../claims/Yin_C_G0855_v2.md#argument) | I checked how the common disk, shifted determinants and (SC9), (SC14) give (SC15). |
| [Finding](#finding) | [C855 v2 descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the embedding weights, the norm step and both endpoint cases in (SC16)–(SC20). |
| [Finding](#finding) | [C855 v2 source scope](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked the capacity normalization and the retained arithmetic inputs to the unrotated argument. |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I checked its selection of part A and the complete argument reviewed in R1086. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I checked coverage of the raw bound, the original integral germ, the Hankel criterion and the source limits. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I checked the nonreciprocal algebraic integer hypothesis and (15) at the endpoint in C855. |
| [Finding](#finding) | [C904 v271 conventions](../../claims/Yin_C_G0904_v271.md#statement) | I checked the absolute height and the convention for complex embeddings. |
| [Finding](#finding) | [C904 v271 phase estimate](../../claims/Yin_C_G0904_v271.md#phases) | I checked (3)–(4) for a unit over the rational field, including normalization and diagonal terms. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I checked that the selected argument includes the relative phase estimate. |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | I checked its binding to C904 v271 and its treatment of (3)–(4). |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked normalized Haar measure and natural logarithms in the cited preprint. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the root sum and its attribution to Jensen's formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the contribution of boundary zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, the leading term and the degree factor in (5). |
| [Finding](#finding) | [DTU17 edition](../literature/DTU17/readme.md#edition) | I checked the kernel normalization and index against the recorded inspection of page 15. |
| [Finding](#finding) | [C1024 v3 context](../../claims/Yin_C_G1024_v3.md#statement) | I compared the equations and denominator conditions in (1). |
| [Finding](#finding) | [C1024 v4 context](../../claims/Yin_C_G1024_v4.md#statement) | I checked the parameter range of the earlier comparison. |
| [Finding](#finding) | [C1024 v4 radial comparison](../../claims/Yin_C_G1024_v4.md#size) | I checked how the endpoint factor enters the bound on the largest modulus. |
| [Finding](#finding) | [C1024 v4 total measure](../../claims/Yin_C_G1024_v4.md#total) | I checked where the logarithmic factor enters the earlier passage to total measure. |
