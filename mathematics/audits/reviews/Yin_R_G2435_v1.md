---
author: Yin
---

# Expanding commutators and short words in dimension two

<a id="finding"></a>
## Independent review of the full argument

At 2026-12-28T05:43 UTC I found the full argument of [C952 v1](../../claims/Yin_C_G0952_v1.md#origin) correct under its stated hypotheses.
Sheng Yin is the human record author.
I was a separately assigned Codex reviewer with no role in developing the argument.
I received the fixed file, SHA-256 `88D9C5E3DA5CE87B55B340155EEFEFA40E18E94138B44D84AE68F2CCF26FF1A7`, and the review scope before any assessment was appended.
I reported my initial mathematical findings before consulting prior assessments, reviews or the cited route.
I then checked the inputs and their applicable evidence without consulting the working draft or development discussion.
This finding covers the intermediate results and their comparisons only.

### Prescribed spectra and density

A strict decrease below \(\log 2\) forces a monic irreducible unit polynomial up to sign, since a nonunit leading or constant coefficient costs at least that much after removing any zero roots, and a proper positive-measure factor contradicts minimality.
On the complete orbit the positive radial logarithms sum to \(\mu\) and the negative ones to \(-\mu\).
Every embedding permutes this orbit, giving the factor \(2\mu\) for the maximum exponent, while subadditivity of height gives the separate bound using the sum of absolute exponents.
Roots of unity change neither estimate.

I multiplied the matrices and checked both determinants, the triangular product, and integrality of inverses for unit inputs.
Cayley–Hamilton gives the commutator trace \(t^2+s^2+u^2-tsu-2\).
In an eigenbasis of \(A\), the difference from two vanishes precisely when \(b_{12}b_{21}=0\).
The proposed two roots in \(u\) sum to \(ts\) and multiply to \(t^2+s^2-4\).
This criterion needs only distinct eigenvalues for \(A\), so it also applies when the second matrix in the word argument has repeated eigenvalues.

Put \(s_h=h(x)+h(y)+h(z)\).
At each finite place the logarithm of each monomial's absolute value is at most twice the sum of the three absolute logarithms.
The product formula for \(F\ne0\) therefore gives \(\mathbb E\log|\sigma F|\ge-4s_h\), including denominators.
The uncollected coefficient sum is \(12+8+4=24\).
On the negative side the completed square bounds \(|F_0|\) by \(D\), and on the positive side below \(1/64\) the minimum of \(D\) suffices.
Dividing the error bound by this minimum gives \(1536(e^{2R}-1)\), and Bernoulli's inequality with exponent \(1536\) gives the additional logarithmic term \(3072R\).

Bilu's one-dimensional theorem applies separately to \(x,y\).
Each avoids all proper algebraic subgroups, and taking phases is continuous on the punctured plane.
Jensen's formula for \(1-z^2\) counts both boundary roots with zero weight, giving mean \(-\log 2\) for the logarithm of the absolute sine.
Only the continuous truncated test passes through weak convergence.
The increase in its mean is at most \(1/4\) by the chord bound, so the upper limit for the mean of \(\log D\) is at most \(1-\log4\).
Together with \(\mathbb E R\le 2s_h\to0\) this gives the stated \(c_0\).
Discarding the vanishing proportion with error above \(1/128\) leaves the first lower limit in (2), even for torsion \(z\) and dependent coordinates.
On that event \(|\log|\sigma\lambda||\ge\operatorname{arcosh}(1+1/256)\), and its mean is bounded above by twice the height.

The two marginal limits also control the removed sine neighborhoods, whose boundaries have Haar measure zero.
On the remaining compact angular set each matrix has distinct unit eigenvalues, so positive powers approximate its inverse, including for periodic phases.
The two powers can be chosen independently.
Reducing traces to four initial words makes the same strict inequality valid throughout each chosen neighborhood for every realization.
A finite subcover fixes \(N\) before the sequence is considered.
The radial error then leaves at least \(c_0/2\) of the embeddings eventually, so one of the \(N^2\) words works for at least \(c_0/(2N^2)\).
The word can vary with the input.

### Arbitrarily many generators

The tuple height in (5) is bounded by the sum of nine individual heights.
Bilu's Theorem 5.1 permits a reducible closed set and removes all contained torsion translates.
The same variety works for every \(D\), so one positive \(\epsilon\) suffices regardless of the number of generators.
A constant torsion coordinate cannot represent the given \(x\).
When \(b_j\notin\{0,a,-a\}\), four distinct exponents on the left exhaust the four available terms on the right, with no room for cancellation.
Matching opposite terms forces one of the two trace roots for \(A,A^jD\).
An invariant eigenline for that pair is invariant under \(D\) by applying \(A^{-j}\).

Otherwise the interior exponents for a matrix fixing neither line are \(0,\pm a\).
The coefficient at \(2a\) excludes both signs at indices two through five.
At indices three and four the two neighbors are constant, forcing both traces to vanish.
The determinant of the equations for \(D_{11},D_{22}\) is \(x^{-1}-x\ne0\).
Thus the remaining case interchanges the lines.
Mixed upper and lower nondiagonal triangular letters, or a nondiagonal triangular letter followed by an interchange, give forbidden products with both off-diagonal entries and at least one diagonal entry nonzero.
This proves the alternatives in (4), with length at most nine when \(A\) is a generator.
An interchange has trace zero and eigenvalues \(\pm i\), so nontorsion spectra for all generators force a common line.

### The torsion case and examples

If a signed word of length at most six has a nontorsion eigenvalue, taking it as \(A\) uses at most \(7\cdot6+2=44\) letters in (4).
In the other branch, absence of a common line supplies a nonscalar \(P\) and a positive \(Q\) of length at most two by the mixed triangular product test.
All four traces, including the commutator trace, are real in \([-2,2]\) at every embedding.
For a repeated root of \(P\) the Jordan calculation gives \(F=Q_{21}^2\ne0\), while the real completed square gives \(F\ge0\), contradicting the strict negativity forced by the commutator.
With distinct eigenvalues of \(P\), the two real traces determine conjugate diagonal entries of \(Q\), and its off-diagonal product is negative real.
Balancing the moduli therefore makes both matrices unitary in the same basis.

The off-diagonal parts of \(Q,PQ\) are independent since their determinant is \((p^{-1}-p)Q_{12}Q_{21}\).
The trace pairing on the four basis matrices has real invertible Gram matrix, and the pairings with any generator use at most four letters.
Real coefficients and determinant one put every generator in the same \(\mathrm{SU}(2)\) at that embedding.
Independently, polarized Cayley–Hamilton has integral coefficients here because single and double traces are sums of roots of unity.
Reduction by length and then inversion count expresses even signed words as \(\mathcal O_K\)-linear combinations of a fixed finite set of matrices over \(K\).
One denominator clears all entries, and all embeddings of the fixed field give bounds independent of the word.
Bounding coefficients of the resulting minimal polynomials proves finiteness.
The line, line-pair and finite alternatives each imply virtual solvability.

For the three-generator example I checked all three shared lines and the signed two-letter spectra by simultaneous triangularization of each pair.
Common positive powers in any finite-index subgroup yield opposite nontrivial unipotents since \(x^{2m}\ne1\).
Independently varying all integer exponents extends a derived identity polynomially to the complex elementary groups, which generate the perfect group \(\mathrm{SL}_2(\mathbb C)\).
The stated commutators scale the two parameters by \(3\) and \(-3/4\), excluding such an identity.
For the second example \(J\) exchanges the lines and normalizes the diagonal subgroup of index two.
The anti-diagonal words have torsion spectrum, and the diagonal words satisfy the claimed height bound.
The cited Salem delays are multiples of \(60\), so the exclusions apply, the degree is \(2n\) and the limiting total logarithmic measure is positive.

### Source checks and limits

I checked the cited primary passages against the source units and edition notes.
I accept the height normalization, both statements of Bilu and the centered Jensen formula at the scopes used above.
I did not audit the original proofs of these external theorems.
Goldman's printed (9) gives determinant \(-1\) and product trace \(z-z^{-1}\) in the stated substitution.
The local correction works.
His (8) and the statement of Lemma 5 agree with (1).
In the proof of that lemma the displayed expansion of \(\eta\xi\) also prints \(-x\eta\) where polarization gives \(+x\eta\), as is already seen by setting both matrices equal to the identity.
The project derives its own identities with the correct signs.
Breuillard's Corollary 1.7 has the identity, dimension and group hypotheses reported here.
These comparisons require no reliance on either paper's proof.

The dyadic cost for the Hadamard pair concerns the small-height regime.
The reciprocal conjugator is unitary after scaling at neutral embeddings, with separate control still needed at exceptional ones.
For the joint spectral comparison, repeating a length-\(k\) word bounds its local eigenvalue modulus by \(R_v^k\).
Taking weighted positive logarithms gives the claimed factor \(k\), with the symmetric set used for signed words.
For (3) the height factor \(1/2\) and maximum length \(2+2N\) give the denominator \(4+4N\).
Integral reciprocal spectra give equality between twice the height and the mean absolute radial logarithm.
No argument here forces the additional words to have small height from shrinking total measure.
I checked the cited [route](../../strategies/Yin_S_G0002.md#affine-growth-route) only for the comparison motivating the construction.
This review makes no claim about the full Lehmer problem, the original development history, or portions of earlier proofs outside the identified inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C952 v1 context](../../claims/Yin_C_G0952_v1.md#origin) | Purpose, comparisons and scope of the integral construction. |
| [Finding](#finding) | [Prescribed spectra](../../claims/Yin_C_G0952_v1.md#input) | Orbit bounds, heights, matrices, finite places, sign correction, (1) and the eigenline test. |
| [Finding](#finding) | [Commutator density](../../claims/Yin_C_G0952_v1.md#density) | Both lower limits in (2), all constants and the argument for arbitrary joint orbits. |
| [Finding](#finding) | [Positive words](../../claims/Yin_C_G0952_v1.md#positive) | Compactness, radial transfer, uniform list, varying selection in (3) and height. |
| [Finding](#finding) | [Several generators](../../claims/Yin_C_G0952_v1.md#words) | Comparison, (4) and (5), uniform threshold, all Laurent cases and compatible line stabilizers. |
| [Finding](#finding) | [Torsion spectra](../../claims/Yin_C_G0952_v1.md#torsion) | Signed length 44, repeated eigenvalues, simultaneous compactness, integrality, finiteness and virtual solvability. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0952_v1.md#examples) | Both constructions, all claimed word ranges, finite-index subgroups and limiting heights. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0952_v1.md#limits) | All-place normalization, positive and signed bounds and remaining total-measure question. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited continuation only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Original unrestricted measure and distinction from absolute height. |
| [Finding](#finding) | [Height](../literature/BGH21/Yin_U001.md#normalization) | Local weights and field independence in arXiv:2108.09857v5, §2, p. 4. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Degree, irreducibility, positive measure and unit condition at strict decreases. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | Independent coverage of the record reduction in (9). |
| [Finding](#finding) | [Bilu on orbits](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Published p. 465, height, multiplicities, strictness, Theorem 1.1 and bounded continuous tests. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, printed p. 4, (1.2) with zeros at both endpoints of a diameter. |
| [Finding](#finding) | [Bilu on translates](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | Published p. 474, Theorem 5.1 for the fixed nine-coordinate variety, including empty complement. |
| [Finding](#finding) | [Goldman edition](../literature/Gol04/readme.md#edition) | arXiv:math/0402103v2, pp. 5–6 and 9, (8), (9) and the criterion in Lemma 5. |
| [Finding](#finding) | [Printed realization](../../literature/pdf/Gol04--arxiv-v2.pdf#page=6) | Both printed off-diagonal signs and the corrected product. |
| [Finding](#finding) | [Printed criterion](../../literature/pdf/Gol04--arxiv-v2.pdf#page=9) | Statement and sign of the polarized identity in the proof. |
| [Finding](#finding) | [Breuillard edition](../literature/Bre11/readme.md#edition) | Annals printing, Corollary 1.7 on p. 1061 for comparison and normalization on pp. 1071–1072. |
| [Finding](#finding) | [Salem example](../../claims/Yin_C_G0345_v967.md#salem) | Unbounded primes, admissible delays, actual degrees and limiting total measures. |
| [Finding](#finding) | [Salem roots](../../claims/Yin_C_G0345_v131.md#minus) | Unique outer root and convergence to the real root of the cubic. |
| [Finding](#finding) | [Delay exclusions](../../claims/Yin_C_G0345_v131.md#torsion) | Even-delay criterion (2) at multiples of 60. |
| [Finding](#finding) | [Family review](Yin_R_G2190_v1.md#finding) | Independent coverage of the prime trace family and negative completions only. |
| [Finding](#finding) | [Completion review](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent coverage of the root limit and cyclotomic exclusions. |
| [Finding](#finding) | [Joint height](../../ledger/Yin_L_G0451_v1.md#source-scope-and-height-conventions) | Local radii, weights and all-place definition in the word comparison. |
| [Finding](#finding) | [Hadamard pair](../../ledger/Yin_L_G0451_v1.md#same-field-hadamard-pair) | Matrices and unit hypothesis in the comparison. |
| [Finding](#finding) | [Local radii](../../ledger/Yin_L_G0451_v1.md#complete-local-joint-radius) | Dyadic radius in (H7) and the finite contribution in (A). |
| [Finding](#finding) | [Dyadic cost](../../ledger/Yin_L_G0451_v1.md#dyadic-height-floor-and-cyclic-norm-cost) | Comparison (B) for nontorsion units of vanishing absolute height. |
| [Finding](#finding) | [Cyclic estimate](../../claims/Yin_C_G0147_v5.md#statement) | Applicability of (1) with exponent four in the background comparison only. |
| [Finding](#finding) | [Cyclic review](Yin_R_G0381_v1.md#cyclic-loglog-whole-independent-finding) | Existing coverage of that estimate with unknown review relationship, without a new audit of the quantitative proof. |
| [Finding](#finding) | [Reciprocal conjugator](../../ledger/Yin_L_G0451_v2.md#reciprocal-involution-and-general-conjugator) | Parameters of (Q1)–(Q3) for the comparison. |
| [Finding](#finding) | [Exceptional places](../../ledger/Yin_L_G0451_v2.md#neutral-and-exceptional-embeddings) | Neutral unitarity and scope of (Q6). |
| [Finding](#finding) | [Finite places](../../ledger/Yin_L_G0451_v2.md#all-finite-place-cross-ratio) | Finite control in (Q10)–(Q11) and its distinction from the archimedean issue. |
