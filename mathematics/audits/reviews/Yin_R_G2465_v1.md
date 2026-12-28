---
author: Yin
---

# Independent review of the cost for prescribed integral involutions

<a id="finding"></a>
## Finding and scope

At 2026-12-28T08:33 UTC I found no mathematical gap in the full statement and argument of [C958 v7](../../claims/Yin_C_G0958_v7.md#question) through [the restrictions modulo two](../../claims/Yin_C_G0958_v7.md#gluing).
The working file before assessment had SHA-256 `B4CFE484F69EDFED138BD6DC9948A33DEF6400591D3D8E15F87CD7C75E9E4EA8`.
Sheng Yin is the human record author.
I reviewed the mathematics in a separate Codex context outside proof development, with no draft, development discussion or author defense.
I first read the candidate at SHA-256 `D07E1AD202B911E3EFA997AF84BF08D21B19A79B3ABEDEE80B3D3486EC518C84` and the necessary mathematical inputs, then reported my initial findings before consulting earlier assessments, reviews or source inspections.
I checked the dependency evidence and reread the full revised candidate.
The revisions make the integral coefficient and positive even degree restrictions explicit and explain why either parity of list length works in the example.
Both clarifications agree with the scope I checked initially.

### Necessity and rational splitting

For \(A=ST\), the two metric identities give (1) with \(w=T^\top v\).
On an exterior eigenspace the left side equals \((|\lambda|^2-1)H\) as a restricted form, whereas the right side is nonpositive on the kernel of \(v^\top\).
On an eigenspace with \(|\lambda|=1\) the two linear functionals have identical absolute values, so both vanish or they differ by a scalar of modulus one.
If both vanish at \(y\) in this eigenspace, left multiplication in (1) gives \(\bar\lambda y^*H(A-\lambda I)=0\).
When \(y\) is also in the image of \(A-\lambda I\), this gives \(y^*Hy=0\).
The intersection therefore injects into a line and has precisely one dimension per block of size at least two.

Transposition preserves the block sizes.
Each irreducible factor is a unit polynomial, so one root off the circle forces an exterior root.
The first Jordan condition and equality of the ranks of \(B-\lambda I\) at conjugate roots give one block per root of that factor, including any conjugates on the circle.
On the remaining ordinary eigenspaces the powers of \(B\) are bounded and preserve a full lattice, so \(B\) has finite order there.
The simple zeros of \(X^r-1\) give \(E=\ker N\) and count just the longer blocks in \(E\cap NV\).
Conjugation takes \(N\) to \(-B^{-r}N\), so kernel and image are invariant.
On the kernel and the quotient by the image the two involutions generate groups of order at most \(2r\).
Averaging gives the required rational complements.
In particular \(U\) injects into the quotient, and the complementary preimage contains \(NV\) and meets \(E\) exactly in \(E\cap NV\).
This leaves a cyclic summand and a finite order summand, allowing either to vanish.

### Centered lists and the exact infimum

On the generating quotients at \(1\) and \(-1\) the two signs multiply to the eigenvalue.
Even if both quotients occur, exactly one choice of reflection matches the common sign at \(1\) on the quotient at \(-1\).
At distinct inverse roots the reflected component lies in the other generalized eigenspace and cannot cancel the chosen quotient image.
At a self-inverse root the projection to the chosen sign acts as the identity on the quotient.
Each quotient map therefore has proper kernel on the rational sign space.
Since \(\mathbb Q\) is infinite, one can choose a vector outside the finite union of these kernels.
Polynomial projections recover a generator in each block, so this vector is cyclic.
Clearing denominators and dividing out the content preserves cyclicity, and unimodularity preserves primitivity for positive and negative powers.

Using \(S^\top=T^\top B\) and \(T^\top=BS^\top\) gives the two pairs of index reflections in the table.
Each first reflection preserves the original interval and each second reflection preserves the interval with the extra endpoint.
Finite orbits on \(U\) supply separately labelled invariant columns for both sums.
The resulting lists span for all sufficiently large \(k\), and the change to a column basis cancels in the ratio of determinants even when the lattice does not split integrally.
The restriction to \(W\) preserves its full lattice and is conjugate to its inverse, so the power remainders have the reciprocal or antireciprocal unit polynomial required in C958 v1.
The increments of the logarithmic Gram determinants are nonincreasing because inversion reverses the order of positive forms.
The Jordan growth bound makes their limiting average at most \(2m(\chi_{B|_W})\) even with repeated roots.
The exterior power inequality bounds each increment below by the same number because at most one singular value exceeds one in the given metric and its square is at most the determinant ratio.
The finite part contributes zero measure, including when it is the entire space and \(v=0\) suffices.

For positive measure \(e^{2\mu}\) is an algebraic unit larger than one, whereas \(1+v^\top H^{-1}v\) is rational.
Thus each given integral realization admits a strictly cheaper common list for the same pair.
The tree example in C958 v2 obstructs a common list for prescribed data by a cycle contribution of order \(m^3\) exceeding \(O(m^2 k^2)\) for \(m=2^k-1\).
Its product is unipotent and the present approximation can change the data.

### Simultaneous congruences and content

For given feasible data the bilinear annihilator of \(L_\lambda\) is the image of \(B-\lambda I\).
Thus the nonzero restrictions on exterior eigenspaces and their rational conjugates give full generating components in every noncyclotomic block.
At a root of unity the nonzero restriction on the bottom vector of a long block gives the generating coordinate of its transpose block.
Applying \(B-\lambda I\) removes all simple components there and generates the image of that operator by successive powers.
This proves \(NW=NV\) for \(W=\mathbb Q[B]v_0\).
Proportionality on each eigenspace at a root of unity puts the corresponding component of \(T^\top v_0\) in \(W_\mathbb C\), also when both quotient images vanish.
Rationality and inversion give stability of \(W\), and \(NW=NV\) gives \(V=W+E\), allowing the invariant complement in \(E\).

On this \(W\) any symmetric bilinear form annihilating the two fixed tensor spaces changes sign under each reflection by averaging.
It is \(B\)-invariant, so reflecting the two orbit indices and shifting by their sum makes its value the negative of its transpose.
The spanning orbit and symmetry force the form to vanish.
Writing the cross tensor as \(D_S+D_T\) in the two fixed spaces gives \(F=-D_S\) and \(F+D_S+D_T=D_T\), exactly the linear coefficients needed in the two invariances.

In the infinite order case \(v_0\ne0\) and \(B|_W\) has infinite order, so its cyclic space has dimension at least two.
Consecutive orbit columns are independent, allowing arbitrarily large \(k\) with \(v_k\) independent of \(v_0\).
For this \(k\), take \(t\) divisible by both \(q\) times a denominator of \(F\) and \(g|a|\).
The congruences hold, and a common prime divisor of \(v/g\) divides the unchanged minor \(a\), hence \(t/g\) and all coordinates of \(v_0/g\), which is impossible.
Scaling by \(t^{-2},t^{-1}\) gives eventual positivity and cost convergence for fixed \(k\).
Choosing \(k\) before \(t\) requires no uniform approximation.
For finite order, adding arbitrarily large multiples of \(q\) times the invariant positive integral form to \(H_0\) leaves \(v_0\) unchanged, including zero, and sends the cost to zero.
The congruence assertion requires a feasible representative for each prescribed modulus \(q\ge1\) and makes no simultaneous common list assertion.

### Complementary lattices and signs

Self-adjointness gives \(2H_{12}=PC\) and \(QD=2H_{21}+2zu^\top\), confirming both parity constraints and the stated Schur complement.
Eliminating the lower block of \(XI-ST\) gives the numerator \((X+1)^2I_a-XCD\) in the upper block after clearing \(X+1\).
The resulting polynomial identity includes \(X=-1\), unequal ranks by interchange, and the empty smaller block.
The two lifts of a trace value have product one and both lie on the circle exactly for a value in \([0,4]\).
When \(F(4)\ne0\), its sign records the parity of the number of real roots above \(4\) with multiplicity.
The negative determinant test is sufficient for an exterior root and does not detect every positive measure.

For \(C=I_n\) the diagonal operator \(B+B^{-1}+2I\) and \(Bx\) generate the successive power bases of the first and then the second block from the orbit.
The unit constant term of \(\chi_B\) permits both directions of the recurrence, so \(2n\) consecutive columns give an integral basis even at repeated roots.
The Laurent recurrence followed by the shift by two gives a monic integral \(F\) for every stated reciprocal polynomial.
Direct multiplication gives \(L^{-1}(-S)L=S\) and the lower left block \(4I-D\) in \(L^{-1}TL\).
The map \(-S^\top\) still permutes the original columns up to signs, and applying \(L^\top\) to the columns preserves the determinant ratio.
The polynomial in L462 v150 takes values \(-1,1\) at \(1,-1\), so both endpoint determinants are units.
Neither generating quotient at a self-inverse root occurs, allowing both parities of sufficiently long lists and the same cost for the two signs at each such length.

### The unrestricted comparison and source evidence

The quartic of C958 v1 changes sign three times between \(-2\) and \(1\), with a fourth change between \(2\) and \(269/130\), where \(130^4R_0(269/130)=39127721\).
Its lift places the infimum below \(\log\theta\) since \(13/10<\theta\).
For each positive competitor below this threshold the first degree attaining the bounded-degree minimum supplies an irreducible monic unit polynomial by the coefficient bound and removal of content, zero roots and proper factors.
This uses only the finite minimum argument in C933 v35 and needs no assumption that the unrestricted infimum is zero.
I accept Smyth's published theorem on page 169 at the scope of the retained primary-source inspection.
The chosen root is an algebraic integer other than zero or one and the multiplicative measure is strictly below \(\theta\), giving positive reciprocity and even degree by the absence of roots \(1,-1\).
The constant-function qualification in the source inspection does not affect this theorem.
Approximating each such lift separately and using the exterior power bound in the opposite direction gives equality of the two infima.

### Ranks modulo two and limits

The kernel of \(y\mapsto(R-I)y\bmod2\) consists precisely of sums of integral eigenvectors by the two half projections, giving the stated index.
The block reductions give the ranks of \(C,D\), with \(n-1\) independent shift columns in \(D^\top\) for the companion example.
On the saturated noncyclotomic lattice both reduced differences square to zero and \(I+A_0\) has rank at most \(r_S+r_T\) modulo two.
Lifting elementary row additions and swaps gives the asserted power of two in its nonzero determinant.

The normalized Taylor columns in C230 v1 cancel the within-node Vandermonde factors without a factorial.
The roots of each irreducible \(p\) are distinct and avoid \(-1\), and the nonzero integral discriminant has absolute value at least one.
The \(j\) derivative columns contribute at most \(h^{j^2/2}\) to the product of column norms in Hadamard's inequality.
Dividing the estimate by \(js\) gives \(\log|p(-1)|/s=O((\mu+\log s)/\sqrt{s})\) uniformly as the least degree goes to infinity.
That least degree must diverge by bounded-degree finiteness and positivity for each noncyclotomic factor.
Summing with multiplicities gives a total deficiency \(o(l)\), which controls both nonnegative individual deficiencies.
Saturation preserves the lower bounds on ambient ranks but does not control the proportion of cyclotomic padding.
If one reduction is the identity, squaring twice gives the stated congruence modulo four.
No eigenvalue of \(A_0\) has fourth power one, so the determinant bounds imply \(4\mu\ge l\log2\), excluding this case along a shrinking sequence.

I checked the indicated earlier findings and bindings at their actual scopes, including the self-reviewed determinant formula, and found the recorded source evidence sufficient.
I did not re-audit the original external proof, reconstruct development history, or perform formal verification.
This review covers the intermediate Claim only.
The fixed-spectrum approximations supply no sequence with positive measure tending to zero and leave the unrestricted problem open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0958_v7.md#question) | Fixed involutions, integral coefficient domain, positive even degrees and remaining question. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0958_v7.md#criterion) | Both Jordan conditions, necessity, exact infimum and strict improvement for positive measure. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_G0958_v7.md#splitting) | Rational invariant complements, finite order and all block counts. |
| [Finding](#finding) | [Orbit](../../claims/Yin_C_G0958_v7.md#orbit) | Generating quotients, both parities, primitive columns, finite orbits and fixed-input Gram limit. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0958_v7.md#residues) | Each feasible representative and positive modulus, prescribed cyclic space and finite order case. |
| [Finding](#finding) | [Cross term](../../claims/Yin_C_G0958_v7.md#cross) | Symmetric tensors, both congruences, unchanged content, positivity and order of choices. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0958_v7.md#blocks) | Integral equations, trace polynomial, companion realization and unrestricted comparison. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0958_v7.md#signs) | Basis change, endpoints, unimodularity and both length parities. |
| [Finding](#finding) | [Gluing](../../claims/Yin_C_G0958_v7.md#gluing) | Eigenlattice index, saturated restriction, uniform estimates with multiplicities and split obstruction. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and unrestricted domain for comparison only. |
| [Finding](#finding) | [C958 v1 setup](../../claims/Yin_C_G0958_v1.md#statement) | Integral involutions, cost and multiplicity conventions. |
| [Finding](#finding) | [C958 v1 bound](../../claims/Yin_C_G0958_v1.md#bound) | Exterior powers and strictness for positive measure with rational data. |
| [Finding](#finding) | [C958 v1 lists](../../claims/Yin_C_G0958_v1.md#columns) | Labelled signed permutations of one list and its extension. |
| [Finding](#finding) | [C958 v1 limit](../../claims/Yin_C_G0958_v1.md#chain) | Power remainders and convergence including repeated roots and either reciprocal sign. |
| [Finding](#finding) | [C958 v1 sign](../../claims/Yin_C_G0958_v1.md#sign) | Negative determinant criterion and its scope. |
| [Finding](#finding) | [C958 v1 unrestricted infimum](../../claims/Yin_C_G0958_v1.md#contract) | Quartic, strict threshold and finite degree reduction for all integer inputs. |
| [Finding](#finding) | [C958 v2 tree](../../claims/Yin_C_G0958_v2.md#tree) | Comparison with the obstruction at fixed data of measure zero. |
| [Finding](#finding) | [Degree-ten polynomial](../../ledger/Yin_L_G0462_v150.md#lehmer) | Coefficients and evaluations at the two endpoints only. |
| [Finding](#finding) | [C230 v1 determinant](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Normalized formula (2) for arbitrary distinct nodes with multiplicities. |
| [Finding](#finding) | [C926 v1 singular values](../../claims/Yin_C_G0926_v1.md#statement) | Norm of each exterior power, including degree zero. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Finite minimum, minimal degree, irreducibility and reciprocal reduction below the strict threshold. |
| [Finding](#finding) | [Smyth statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published page 169, hypotheses and conversion between multiplicative and total logarithmic measures. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded edition, direct inspection and scope of the endpoint qualification. |
| [Finding](#finding) | [R2452](Yin_R_G2452_v1.md#finding) | Independent coverage of the bound, fixed-polynomial limit, lists, sign and reduction in C958 v1. |
| [Finding](#finding) | [R2455](Yin_R_G2455_v1.md#finding) | Independent coverage of the tree and its cycle obstruction in C958 v2. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-finite-confluent-finding) | Self-review of the normalized determinant in C230 v1. |
| [Finding](#finding) | [R2462](Yin_R_G2462_v1.md#finding) | Independent coverage of the exterior norm identity in C926 v1. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of bounded-degree minimization and the strict threshold in C933 v35. |
