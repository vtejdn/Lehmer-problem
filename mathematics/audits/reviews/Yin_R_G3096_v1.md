---
author: Yin
---

# Independent review of the volume and recurrence bounds in C1014 v3

## Finding

I found no mathematical gap in the full argument of Yin_C_G1014_v3, including (2), (3), the implication from (14) to (15) and the eventual failure of (14) on shrinking strict records.
The volume bound controls the maximum on the body.
Whether strict minimality forces the required concentration remains open.

I conducted this isolated review for Sheng Yin at 2026-12-31T09:59 UTC as a fresh agent with no part in developing the proof.
I checked the entire working file with SHA-256 `EC086879870C901A3E27B18D66B1074E1065ACE286493C88994A935FEAB3E75F`.
The delegation supplied the problem, the adoption history of earlier inputs and the requested checks.
I formed my first findings from the candidate and the cited mathematical arguments with assessment histories excluded.
I then checked the relevant input decisions, local source evidence and the scope of the [independent substitutions](../../strategies/Yin_S_G0078.md#mechanism) under the [individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
I used no earlier review verdict to establish a proof step.
This finding concerns intermediate mathematics only and gives no verdict on the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

### The filtration and the arithmetic determinant

Monic division gives an integral triangular change of basis in each variable, with the two degree ranges in (1).
The degree hypothesis makes each power orbit a full set of \(d\) conjugates.
Intersecting orbits would be equal, and the sums \(n\mu\) distinguish their exponents.
The prime interval estimate gives \(q_i\gg N_i/\log N_i\), so the small absolute constants ensure \(w_i\le q_i d/2\).
Consequently the simultaneous choices in the changed slots give a product of grids strictly wider than all the corresponding coefficient degrees.
On \(W_S\) only the term indexed by \(S\) can survive after fixing the complementary roots.
Interpolation on that product detects its coefficient, since the factors of \(P_S\) are nonzero there.
Induction in the prescribed order proves both directions of the vanishing criterion, including widths at least \(d\) where one prime need not suffice.

The successive kernels form one descending filtration ending at zero.
It follows that the actual quotient ranks sum to \(r\), including zero drops, and that \(\operatorname{codim}_W W_S=\sum_{S'<S}m_{S'}\).
These ranks are independent of bases and can depend on the ordering of ties.
For example, the line spanned by \(P(X_1)+P(X_2)\) assigns its sole drop to the earlier singleton.
The argument uses one fixed order throughout.
All the kernel equations commute with embedding and extension to \(E\).
In each block the grid evaluations on \(W_S\) span the dual of its quotient by the next kernel.
Choosing a basis there at every step gives a basis on the whole block by successive intersection of kernels.

A lattice basis is a rational basis of \(W\).
In a power basis of \(K\) times a \(K\)-basis of \(W\), the embedding map is the direct sum of \(r\) invertible Vandermonde maps.
Thus \(A\) has rank \(R=Dr\), each block has rank \(r\), and every nonzero maximal minor takes exactly \(r\) rows per block.
Changing the lattice basis multiplies each such minor by a common sign.
The chosen evaluations give a nonzero determinant at their original grid point.

If one changed entry in a row of group \(S\) is a root, that row and every strictly earlier group in the block kill \(W_S\) after scalar extension.
They restrict to more than \(\operatorname{codim} W_S\) forms in its annihilator, even over the remaining rational function field.
Block support makes their dependence a dependence of full rows on the columns of \(A\).
The \(d\) distinct roots give the factor \(P\) in that entry.
The factors in distinct indeterminates are relatively prime over \(E\), and monic division preserves integrality and leaves the separate bounds \(w_i\).

For every retained prefix, the excluded choices at the next step lie among the at most \(w_i\) roots of one nonzero coefficient polynomial.
This gives a single law avoiding all zeros with density at most \(2^T\), where \(T=D\sum_S m_S|S|\).
Each displayed factor \(P(Y_{\rho i})\) in (4) contributes its own prime in the ring of integers by reduction in characteristic \(p_{\rho i}\), including repeated primes.
Taking the norm of the resulting nonzero integral quotient proves (5).
For a fixed tuple, one common automorphism transports the coefficients and roots.
Transitivity gives the exact mean cost \(p_{\rho i}u_i\) for each entry, bounded by two for a change and equal to \(u_i\) otherwise.
The logarithmic average thus precedes the density estimate in (7).
Only the unrestricted product law needs independent rows for the upper bound.

### Cancellation and the powers of the dimension

The one-variable estimates apply separately at \(L_i\).
In C1014 v2 the reflected discriminant estimate covers differences through \(L_i\) and frequencies through \(4N_i\).
The positive kernel permits fixed masks before integration of the variable radial weights.
Cauchy–Schwarz on the \(q_i\) primes then gives the powered off-diagonal bound \(O(q_i^{-1/2})\).
The unit identity \(\sum_\beta\bigl|\log|\beta|\bigr|=2\mu\) controls the unpowered errors by \(4u_i\), and \(q_i\le2N_i\) absorbs the unpowered off-diagonal estimate.
In particular \(B_i\) has diagonal at least \(1/2\), so \(J_i\) is real diagonal with entries in \([0,2]\).
The symmetrized subtraction kills the diagonal and retains the required entry bound.

I checked the subtraction on both determinant copies before expanding in minors.
For fixed transport the blocks are permuted back into embedding order, and the independent row pairs give exactly (8).
In any term containing corrections, choose the first corrected row of an affected block.
In \((bJ_i)^*b\) the unaltered evaluation acts on the second determinant.
In \(b^*(bJ_i)\) it acts on the first determinant before complex conjugation.
On that side, fixing the unchanged roots leaves a factor \(P(X_i)\) coefficientwise on the embedded \(W_S\).
Arbitrary functionals in the other changed slots preserve this vanishing, even with corrections in several slots.
All strictly earlier groups there retain evaluation rows on both sides and already supply as many annihilating rows as the codimension.
The extra row forces a zero determinant on the chosen side.
This checks simultaneous replacements without a positivity assumption or an assumption that the embedded subspace is closed under conjugation.

For fixed nonzero coefficient minors on both sides, the two permutations separate into blocks of size \(r\).
Summing one permutation first leaves \(r!\) determinants per block, each bounded by \(r^{r/2}\) times the product of its row bounds.
The sum of absolute coefficient products is \(\Delta(A)^2\).
The \(2R\)-th root of \((r!\,r^{r/2})^D\) is at most \(r^{3/4}\).
Each changed slot contributes \(e^{-2}N_i q_i^{1/4}/\sqrt{2C_0}\) after accounting for the density and the entry bound.
Each unchanged slot contributes \(e^{-u_i}\).
The \(Dm_S\) occurrences of group \(S\) therefore give exactly the exponent \(m_S/r\) in (10).

### Coupled embeddings and real volume

Positive volume gives interior, and symmetry puts zero in the interior.
For the approximants \(g_n\) the norm bound gives integrable domination and locally uniform exponential tails for the successive sections after the translation \(y=x+z\).
The quantile substitution in C933 v200 has derivative \(f/g(T)\) for normalized positive sections, so the arithmetic and geometric mean inequality gives the marginal inequality at each integration.
Symmetry and dominated convergence then give log concavity of the absolute tail on the positive half-line.
A nonzero real form vanishes on a null set.
The tail estimate at \(s=me^{-v}\) bounds the expected negative part of \(\log(Y/m)\) by \(\log 2+1\), including the case \(S(s)=1\).
Weighting the remaining real forms by \(m_j/b_\sigma\) gives the same loss for each block.
Taking the mean of logarithms on the same random point and using the pointwise product bound proves (12) even for coupled embeddings.

The two members of a complex pair have equal \(b_\sigma>0\) and conjugate coefficient rows in lattice coordinates.
The two-by-two change of coordinates used for (13) has determinant \(-2i\), so \(V\) has real rank \(R\).
The earlier annihilator identities have already been used on the complex determinant pair.
Realification here only compares maximal minors.
For fixed intermediate columns the permutation expansion is bounded after summing absolute minors by the product of column sums, at most \(2^R\).
Every nonzero minor of \(A\) scales by \(\prod_\sigma b_\sigma^{-r}\), counting both complex embeddings.

Markov's inequality and the volume hypothesis give \(V_1\ge 1/(2D^R)\), since one real block or one complex representative contributes one in expectation.
The nonzero real rows span and meet C933 v203 (3) in dimension \(R\).
In that argument the determinant-one minimization is coercive by a row basis, and variation followed by scaling gives unit rows with positive weights resolving the identity.
The geometric Brascamp–Lieb inequality applies with Lebesgue integral two per one-dimensional input.
Cauchy–Binet and the sum of weights \(R\) give the additional factor at most \(e^{R/2}\).
Integration of sublevel volumes gives \(R!V_1\), hence \(\Delta(V)^{1/R}\ll D/R=1/r\).
Combining (12) and (13) gives \(\Delta(A)^{1/R}\ll H(C)/r\), yielding the gain \(r^{1/4}\) over (10).

For common bounds the group weight is \(e^{-ku}(cNq^{1/4}e^u)^{|S|}\), minimized among allowed sizes at \(t\) for small \(u_0\).
For \(d\le L<2d\) one has \(\mu\le u<2\mu\), which ensures the size hypotheses uniformly as \(\mu\) decreases.
Counting the coefficient boxes gives the stated full dimension, and the term \(j=t\) alone gives the claimed lower bound for \(r^{1/(4t)}\).
At \(t=k\) only the full product remains, with \(r=(L-d+1)^t\) in the full space.
Thus even growing \(r\) can leave a bounded gain per change when \(L=d+1\) and \(t=k\) grows.

### The biased recurrence and its boundary

For every monic \(P\) of degree \(d\ge1\), the first \(d\) remainder vectors are the coordinate vectors.
The first \(d\) kernels therefore give exactly the product density for the initial data.
Absolute Fourier convergence permits character integration in Haar probability, selecting precisely the zero remainder relations in (16).
Monic division identifies their integral lattice with the first \(h\) shifts of \(P\) as a basis, so the packing dimension is \(h\) for every \(h\ge1\).

At the closed interval endpoints the kernel is still at least \(1984/(64+15\pi^2)>9\).
Probability \(4^{-h}\) already gives \(\Theta\ge(9/4)^h>2\).
Under minimum length at least \(64h\), the open balls of radius \(32h\) are disjoint even at equality.
The shell count \((2j+3)^h\) gives \(\Theta-1\le (5e^{-4})^h/(1-(5e^{-4})^h)<1\), including \(h=1\).
This proves the strict length bound and the stated degree cutoff.
For \(X^d-1\) the repeated coordinates are distinct through \(h=d\).
The interval has Haar length \(1/32\), so independence gives probability greater than \((9/32)^h\) in this example of logarithmic Mahler measure zero.

For strict records, bounded-degree finiteness forces \(d\to\infty\).
Strict decrease excludes zero roots and factorization, and measure below \(\log 2\) gives unit constant term.
A degree drop for a positive power would give a lower-degree unit by relative norm, with positive measure at most \(\mu\) because all extensions above each embedding have equal modulus.
Thus the one-variable estimate applies without any further reciprocity requirement.
Voutier's strict bound \(\mu>2/(\log(3d))^3\) gives \(h=\lfloor1/\mu\rfloor<\tfrac12\log^3(3d)=o(d)\).
At \(L=d+h-1\), \(u\sim\mu\), \(N\sim h\) and \(q\to\infty\).
The integral cofactor has degree at most \(h-1\), so the lower bound of order at least \(Nq^{1/4}\) eventually exceeds \(64h\).
This excludes even equality at the probability threshold in (14) and supplies no independent lower bound for that probability.

### Source scope

I found the local source evidence sufficient at the stated interfaces and accepted the external results there at statement and applicability depth.
The total logarithmic measure uses Haar probability and the leading term \(\log|a_d|\), zero for monic \(P\).
The centered Jensen formula accounts for boundary zeros, and the height normalization is \(d h_{\rm abs}=\mu\) for the primitive minimal polynomial.
Minkowski's bound interprets the volume threshold, and the marginal theorem is credited alongside the local integration argument.
I did not independently audit the original external proofs or numerical inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1014 v3 context](../../claims/Yin_C_G1014_v3.md#origin) | I checked how the proposed volume comparison uses the first nonzero restriction and how it relates to the search for an individual short multiple. |
| [Finding](#finding) | [C1014 v3 statement](../../claims/Yin_C_G1014_v3.md#statement) | I checked all hypotheses, the equivalence in (1), the volume and common degree conclusions, the dimension and the separate recurrence assertion. |
| [Finding](#finding) | [C1014 v3 rows](../../claims/Yin_C_G1014_v3.md#rows) | I checked simultaneous interpolation, the filtered quotients, scalar extension, actual ranks and the nonzero grid determinant. |
| [Finding](#finding) | [C1014 v3 factors](../../claims/Yin_C_G1014_v3.md#factors) | I checked the annihilator dimension, the integral product in (4), sequential exclusions and the arithmetic norm in (5). |
| [Finding](#finding) | [C1014 v3 radial cost](../../claims/Yin_C_G1014_v3.md#radial) | I checked transport of a single retained tuple and the order of averaging and density comparison in (6) and (7). |
| [Finding](#finding) | [C1014 v3 Gram matrices](../../claims/Yin_C_G1014_v3.md#grams) | I checked the entry bounds, multilinearity in (8) and the vanishing of every mixed correction on at least one determinant copy. |
| [Finding](#finding) | [C1014 v3 coefficient minors](../../claims/Yin_C_G1014_v3.md#minors) | I checked both expansions, the block factorials and all exponents in (9) and (10). |
| [Finding](#finding) | [C1014 v3 embedding means](../../claims/Yin_C_G1014_v3.md#means) | I checked marginal log concavity, logarithmic integrability, weighted averaging and the dependence allowed in (11) and (12). |
| [Finding](#finding) | [C1014 v3 volume](../../claims/Yin_C_G1014_v3.md#volume) | I checked conjugate blocks, real rank, (13), the sublevel integral, the volume normalization and the final dimension gain. |
| [Finding](#finding) | [C1014 v3 recurrence](../../claims/Yin_C_G1014_v3.md#recurrence) | I checked (14) through (16), the lattice rank, the inclusive probability threshold, strict length and cyclic control. |
| [Finding](#finding) | [C1014 v3 limits](../../claims/Yin_C_G1014_v3.md#limits) | I checked the record hypotheses, the competing scales and the distinction between the body maximum and an individual vector. |
| [Finding](#finding) | [C1014 v1 division](../../claims/Yin_C_G1014_v1.md#division) | I checked monic splitting and disjoint power orbits, including the use of a larger grid in v3. |
| [Finding](#finding) | [C1014 v1 prime factors](../../claims/Yin_C_G1014_v1.md#primes) | I checked repeated prime divisibility and the norm of a single conjugated value in a splitting field. |
| [Finding](#finding) | [C1014 v2 statement](../../claims/Yin_C_G1014_v2.md#statement) | I matched the unit, full power degree and separate size hypotheses and the scope of the common prime comparison. |
| [Finding](#finding) | [C1014 v2 energy](../../claims/Yin_C_G1014_v2.md#energy) | I checked the interval count, the width constraint and the reflected discriminant estimate through frequency four times the prime scale. |
| [Finding](#finding) | [C1014 v2 weights](../../claims/Yin_C_G1014_v2.md#weights) | I checked the positive kernel estimate for masks and the integration of variable radial weights used in the sample bound. |
| [Finding](#finding) | [C1014 v2 sampling](../../claims/Yin_C_G1014_v2.md#sample) | I checked the diagonal and off-diagonal estimates before (7) and (8) and the one-variable square mean. |
| [Finding](#finding) | [C1014 v2 product law](../../claims/Yin_C_G1014_v2.md#product) | I checked the one-variable specialization of (9) needed by the lower estimate. |
| [Finding](#finding) | [C1014 v2 choices](../../claims/Yin_C_G1014_v2.md#choices) | I checked the retained fraction and the conditional radial cost in (10) used for comparison. |
| [Finding](#finding) | [C1014 v2 lower bound](../../claims/Yin_C_G1014_v2.md#lower) | I checked the bound before the final prime count substitution for one variable over the rationals. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), bounded-degree finiteness, the unit reduction and the relative norm argument for all positive powers. |
| [Finding](#finding) | [C933 v200 tail integration](../../claims/Yin_C_G0933_v200.md#tail) | I checked the quantile argument for positive continuous sections on fixed intervals and its use for the approximating densities. |
| [Finding](#finding) | [C933 v203 determinants](../../claims/Yin_C_G0933_v203.md#determinants) | I checked (3) for a finite spanning list of real rows, including repeated rows, in the full real dimension. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions of Section 1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum with the leading coefficient from the centered formula. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the scope of Part I, Section 1.2, (1.2) at radius one with nonzero center value and possible boundary zeros. |
| [Finding](#finding) | [JY22 interval estimate](../literature/JY22/readme.md#error) | I checked how Theorem 1.1 yields the required prime count after removing higher prime powers and bounding each prime weight. |
| [Finding](#finding) | [Hen02 successive minima](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 for a full lattice of covolume one and a symmetric convex body, including equality at the threshold. |
| [Finding](#finding) | [Mil22 splitting field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field, conjugate orbits and permutation of embeddings in characteristic zero. |
| [Finding](#finding) | [Mil22 generator](../literature/Mil22/readme.md#simple-extension) | I checked the separability hypotheses of Theorem 5.1 for the Vandermonde argument over the rationals. |
| [Finding](#finding) | [Pre73 marginal theorem](../literature/Pre73/readme.md#edition) | I checked the attribution to Theorem 6 on printed page 342 for the marginal inequality proved locally. |
| [Finding](#finding) | [BCCT08 geometric data](../literature/BCCT08/Yin_U001.md#geometric-data) | I checked the Lebesgue normalization and the identity for weighted unit rows in the input to C933 v203. |
| [Finding](#finding) | [BCCT08 projection inequality](../literature/BCCT08/Yin_U001.md#gaussian-frame) | I checked the constant one in Proposition 2.8 for the real spanning frame used in that determinant estimate. |
| [Finding](#finding) | [Vou96 height bound](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for nonzero nontorsion algebraic numbers of degree at least two and its strict logarithmic bound. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor relating total logarithmic measure and absolute height for a primitive minimal polynomial. |
