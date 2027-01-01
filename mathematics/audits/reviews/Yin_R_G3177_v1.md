---
author: Yin
---

# Independent review of prices and local approximation for weighted Latin squares

## Finding

At 2027-01-01T05:02 UTC I found the full argument of [C931 v5](../../claims/Yin_C_G0931_v5.md#statement) valid at its stated conditional scope.
For every fixed Latin square with root of unity weights in $K$ and every fixed $L>0$, the geometric laws give $H(T)\ge C=(L+\sqrt{1+L^2})\log N$ and the finite boundary estimates.
Under the additional one-place implication for the same price, any $K$-arrays with relative error at most $e^{-ak}$ for fixed $a>0$ satisfy $\liminf_{k\to\infty}H(Z_k)/k\ge C$ along the available powers.
This excludes every fixed saving from $H(T)$ when $H(T)=C$.
For $H(T)>C$, the estimate leaves savings with lower limiting price in $[C,H(T))$ unresolved.

I reviewed the working file `mathematics/claims/Yin_C_G0931_v5.md` with SHA-256 `5030002D870035F257E740EED93F6A89BAA1BB078C91B6F8680EADE0EC3E7D7C`.
I worked as a separate agent for Sheng Yin in a fresh context and took no part in developing this proof.
I formed my initial findings from the complete candidate and the cited mathematical sections of C928 v29 and C931 v2 and v3 with assessment material withheld.
I then compared the relevant decisions, the two cited literature records and the applicable parts of the earlier input reviews.
The earlier reviews cover their own inputs, and I checked the new argument independently.

### Exact support and the price projection

Integration with $d\theta/2$ gives twice the length for the absolute projection of a vector.
Half the sum of those absolute projections along the polygon edges is its projected length.
The integral of the maximum is half the integral of the projected length by reversal of direction, giving the semiperimeter and the stated values for a segment and a point.

I checked both limits in the copying argument of C928 v29.
With $p\ge2$ readers and $r$ labels the local exponents sum to $p(r-1)+g-h-\sum_{i=2}^p v_i+(p-1)v_1$ in the interval $[0,2p(r-1)]$.
Rational interpolation over $K$ therefore imposes the required equation with one shared evaluation index.
On that support the first total weight equals $(g-h)^2$.
Once it vanishes the equation gives $\sum_{i=2}^p v_i=(p-1)v_1$, so the second total weight equals $\sum_{i=2}^p(v_i-v_1)^2$.
For each fixed alphabet the exponent of an entry on a power of order $l$ lies between zero and $lB_0$ for a fixed bound $B_0$ at the given extraction.
Thus the constant term selects precisely the power of the zero-weight part, and the sum cost divided by $l$ tends to zero even with negative individual weights.
The free common $v_i$ returns a diagonal on the old readers.
Only after those extractions does replacing $r$ by $r^l$ give $\log(2p(r^l-1)+1)/l\to\log r$ for $r>1$.
This yields the width increment without any uniform interpolation estimate in the alphabet.
One reader uses a wire, an existing reader permits local duplication, and a singleton alphabet uses a trivial leg.

For the projection inequality the signed sums of normals separate chambers, and the coordinate normals ensure that the scaled maximizing point $p$ projects strictly beyond every original site $z_j$.
The replicated tuple at the original sites is reversibly obtained by local duplication.
At the auxiliary sites a complete tuple identifies its coefficient, and at each outer point the determining subtuple identifies that same tuple.
A single multiplication or division there accounts for the coefficient carried once by the replicated tensor.
Erasing the old indices has multiplicity one for each decoded tuple.
This works for any nonzero coefficient in $K$, including a character value.
It makes the lower estimate independent of the phases and leaves room for the actual price to depend on them.

Convexity at the midpoint and dilation by two give the bound for adding the two lists of positions, including coincidences.
The successive copying costs telescope for each leg.
For almost every direction $g$ each competing auxiliary point loses a strictly positive projection gap multiplied by the dilation parameter.
The difference of support functions therefore tends to $\mathbf1_{j\in J_p}g\cdot(p-z_j)$ and is bounded between zero and the sum of the two maximum radii.
The circle has finite measure, so this bound justifies integration despite arbitrarily small gaps near chamber walls.
The product of the determining dimensions is the support size in every chamber, giving the exact cancellation in (3).

### Single cell and sharpness

The pairs $12,34,24$ are bijective coordinates by the Latin property.
Their position sums give the triangle with sides $2L,D,D$.
For $Q$ the sum of the top two projections integrates to the semiperimeter of the triangle with sides $L,D/2,D/2$.
Sharing $x$ on the opposite triangle and contracting at the center costs another $C/2$.
If $Q^{\otimes t}$ admits at most $N^t e^{o(t)}$ pure terms along unbounded $t$, mapping a common label to their three vectors realizes each such decomposition.
Division by $t$ gives the asserted sufficient upper bound.

I checked both limitations on the proposed constructions.
The cost through a point is convex and reflection invariant, so averaging with its reflection reduces the minimization to the horizontal axis.
The equality conditions for the two radical estimates require respectively $t=1/2$ and $t=1$, and coercivity gives a strict gap for that construction at each fixed $L>0$.
In the five-symbol example the displayed columns are correct.
An identity slice in a five-term decomposition forces invertible common factors and simultaneous diagonalization.
Direct evaluation gives $M_1M_2e_1=e_4$ and $M_2M_1e_1=e_2$, contradicting commutativity.
This rules out five terms at one copy only.

### Directional evaluation and boundary size

The three vertex input pairs $34,12,13$ give linear maps of $(u,w)$ of determinant one modulo $q$.
They determine the vertex even for composite $q$.
The $13$ reading needs no inverse from its outputs $(-w,w)$.
The vertical reading from $34$ to $12$ is a permutation, as required later for norms.

For cell inputs $12$ the projection drop to output $3$ from $1$ is $L\eta>0$.
The drops to $4$ from $1,2$ are $L\eta-\xi$ and $L\eta$.
For inputs $34$ the drop from $3$ to $1$ is $-L\eta>0$, and the drops to $2$ from $3,4$ are $-L\eta-\xi$ and $-L\eta$.
In these chambers the repeated left label allows its output to be assigned before the other input arrives.
For $24$ the smallest drop to a left corner is $\xi-L|\eta|>0$.
Separate permutations change only the decoding of individual symbols.
Every actual dependence thus decreases projection strictly, including when unrelated vertices tie.
Later assignments preserve the earlier partial outputs, and the same signed maps work in all chambers.

There are $2m-2n=2d$ external input legs and as many output legs.
Each external input has one completion, so each supported entry has a single root of unity as coefficient.
This gives support size $q^{2d}$, Euclidean norm $q^d$ and finite maximum norm one.
The real embeddings and conjugate pairs counted with multiplicities one and two give total infinite weight one and $h(B)=d\log q$.
In (5) the vertex and center sums separately vanish by symmetry.
The remaining negative sum over $I$ becomes the sum over $J$ because the four corner vectors sum to zero.
Integration gives $nkC$ as a lower bound, and the actual local contractions give the upper bound $nkH(T)$ since every vertex has price zero.
These bounds hold also at $s=1$ and give (7) when $H(T)=C$.

### Arbitrary errors

Failure of the lower limit yields one fixed $\delta>0$ on an unbounded subsequence.
The norm condition excludes $Z_k=0$.
With finite $M=H(T)\ge C$, subtraction costs at most $w_0\log 2$ beyond $kM$.
For $r\le\tau n$ the retained price before summing is bounded by
$$
nk(C-\delta)+rk(M-C+\delta)+rw_0\log 2
\le nk(C-\delta/2)+nw_0\log 2 .
$$
Indeed $0<\tau\le\delta/(2(M-C+\delta))$ suffices for every $s,k$.
The signed maps preserve each cell price, and using identical maps in every term preserves the expansion.
The boundary contains all four outer corners, so its semiperimeter is $W=s(1+L)$.
The sum costs at most $nW\log 2$, and the lower side of (6) alone gives (8).

At finite places each omitted monomial has more than $\tau n$ factors of size at most $e^{-ak}$ and all remaining factors have size at most one.
The maximum bound survives all sums, even at primes dividing $N$.
At infinity the vertical order uses two whole inputs before either output at every cell.
Unused incoming and completed outgoing registers pass through identities, starting with squared Frobenius norm $q^{2d}$.
For two distinct input pairs some differing leg supplies independent signs of mean zero to the off-diagonal Gram entry.
Each diagonal entry samples all $q^2$ columns uniformly.
With the conjugate transpose at complex places this gives (10), also if the action on input indices is written with the transposed signed permutation.

The next input maps are independent of the preceding partial contraction.
Inserting the conditional Gram matrix tensored with the identity between that map and its adjoint in the trace gives the squared norm multiplier $\|A\|_v^2/q^2$.
The vertices preserve the norm.
The multipliers are at most $e^{-2ak}$ and $4$ for $E$ and $Z_k$ respectively since $\|P\|_v=q$.
Taking the square root of the second moment bounds each first moment.
Summing gives at most $q^d3^ne^{-ak\tau n}$ for the expected residual norm even with shared random choices across terms.
The exact norm $q^d$ and the price bounds hold for every choice, so a single choice realizes (11) together with (8).
Only the exact support is decoded in the price proof.

### Fixed target and the one-place input

After fixing $v,a,\delta,\tau$, the positive weight $n_v$ permits $s$ with $n_v a\tau s^2/2>(2s+1)\log N$.
At fixed $s$ the costs involving $W$ and $n$ are constant in $k$.
Thus one available large $k$ gives both $\eta=G_k/2-2W\log 2>0$ and $n_v b>h(B)$ for $b=\beta_k/2-2\log 2$.
Fixing the permutations now fixes the entire target and placement.
Subtraction gives $H(R)\le H(B)+W\log 2$, and (11) gives $\|B'\|_v\le2\|B\|_v$.
In power $j$ the retained words save at least $jG_k/2$ before the two charges of at most $jW\log 2$ for the other factors and the sum.
The discarded words have more than $j/2$ residuals.
By multiplicativity their relative norms are at most $2^j e^{-j\beta_k/2}$, and summing at most $2^j$ words gives relative error at most $e^{-jb}$.
The positive constants are fixed as $j$ grows, contradicting the assumed implication for this one $K$-tensor.
The choices need no uniformity across places, geometries, discounts or targets.

### Addition, Fourier conjugation and sources

For addition the finite geometric sum produces $N$ pure terms over $K(\zeta)$.
After taking the power, expanding the three vectors in a fixed field basis costs at most $[K(\zeta):K]^3$ terms per term.
Applying a $K$-linear functional fixing $1$ to the products of basis scalars preserves every entry of $Q^{\otimes t}$.
The constant factor disappears after division of the logarithm by $t$.
This proves equality over $K$, and invertible relabelings and separate nonzero scalings give the stated variants.

When $\zeta\in K$, the $(u,y)$ entry of $US_x$ is $\zeta^{u(x+y)}$.
Consequently precomposition by $U$ on the second input and postcomposition by $U^{-1}$ on the second output implement the addition table from the phase.
Both maps are local and invertible.
At infinity $U^*U=NI$ and the scalar factors cancel on all arrays and their powers.
The phase has norm $N^k$ in power $k$, so the relative precision transfers exactly.
At a finite place with $|N|_v=1$ the integral maps in both directions give a maximum norm isometry.
For $|N|_v<1$ the inverse can amplify a basis vector by $|N|_v^{-1}$ in maximum norm, and v3 treats a separate finite-place threshold under its own assumptions.
In the v3 transfer a mismatch in one block permits $g=h$ and $u=u'=0$ there, with free common wire values on the matched blocks.
Thus many outputs may use the same old entry, explaining why a maximum norm estimate there supplies no general Euclidean estimate here.

I found the source identifications adequate for their stated uses.
The Ope26af record for Paper I of 30 December 2026, Theorem 2.2 on pages 14–15, gives the singleton implication for an extension of an admissible rational Euclidean price with the specified local weights and entry norms.
The Ope26o unit for 24 November 2026, Theorem 2.2 on pages 6–10, gives the comparison value over an algebraically closed field for the cyclic character table at width one after multiplying the base-two price by $\log 2$.
The candidate proves this value under its own assumptions.
I used the cited local source evidence and did not re-audit the original papers or establish existence of a price satisfying all the assumptions together.

I compared the copying, projection and error arguments with [R3163](Yin_R_G3163_v1.md#finding) and [R3164](Yin_R_G3164_v1.md#finding).
I checked the conventions and basis changes against [R3165](Yin_R_G3165_v1.md#finding) and [R3166](Yin_R_G3166_v1.md#finding) and the transfer limitations against [R3168](Yin_R_G3168_v1.md#finding) and [R3169](Yin_R_G3169_v1.md#finding).
This intermediate finding leaves open the general matching upper bound and gives no Task verdict or uniform Mahler measure bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v5 statement](../../claims/Yin_C_G0931_v5.md#statement) | I checked all quantifiers, both local norms, the geometric bounds and the conditional lower limit for arbitrary arrays. |
| [Finding](#finding) | [C931 v5 motivation](../../claims/Yin_C_G0931_v5.md#origin) | I checked the mathematical distinction between repeated entries in the earlier transfer and two inputs per cell. |
| [Finding](#finding) | [C931 v5 assumptions](../../claims/Yin_C_G0931_v5.md#laws) | I checked the operations over the fixed field, local degree weights and the singleton implication for the same price. |
| [Finding](#finding) | [C931 v5 projection](../../claims/Yin_C_G0931_v5.md#flux) | I checked the integral normalization, copying, coefficient recovery and convergence in (3). |
| [Finding](#finding) | [C931 v5 single cell](../../claims/Yin_C_G0931_v5.md#upper) | I checked the pair projections, center contraction, rank criterion, point minimization and five-symbol example. |
| [Finding](#finding) | [C931 v5 finite square](../../claims/Yin_C_G0931_v5.md#square) | I checked the three directional orders, unique completion and the support, height and price formulas (4) through (7). |
| [Finding](#finding) | [C931 v5 errors](../../claims/Yin_C_G0931_v5.md#errors) | I checked the retained fraction for arbitrary finite cell price, ultrametric sums, conditional moments and common choice in (8) through (11). |
| [Finding](#finding) | [C931 v5 powers](../../claims/Yin_C_G0931_v5.md#powers) | I checked the successive choices of square, power and permutations and both estimates for repetition of a fixed target. |
| [Finding](#finding) | [C931 v5 Fourier phase](../../claims/Yin_C_G0931_v5.md#fourier) | I checked field descent, the character identity, leg order and both norm transfers. |
| [Finding](#finding) | [C931 v5 limits](../../claims/Yin_C_G0931_v5.md#scope) | I checked the bad-prime distinction and the remaining interval of prices for general Latin squares. |
| [Finding](#finding) | [C928 v29 geometric laws](../../claims/Yin_C_G0928_v29.md#axioms) | I matched the planar width, common labels, local operations and convexity used in the proof. |
| [Finding](#finding) | [C928 v29 copying](../../claims/Yin_C_G0928_v29.md#copy) | I checked the interpolation, successive nonnegative total weights and returned diagonal in (9). |
| [Finding](#finding) | [C928 v29 determining indices](../../claims/Yin_C_G0928_v29.md#flux) | I checked the auxiliary placements, exact decoding, domination and sign dependence in (10). |
| [Finding](#finding) | [C928 v29 box](../../claims/Yin_C_G0928_v29.md#box) | I compared the directional order and subtraction of internal inputs with the two-input construction. |
| [Finding](#finding) | [C928 v29 signed averaging](../../claims/Yin_C_G0928_v29.md#error) | I checked the input averaging and conditional trace calculation of (15) for use with two incoming legs. |
| [Finding](#finding) | [C928 v29 repetition](../../claims/Yin_C_G0928_v29.md#power) | I checked the fixed-target word estimates with the new savings and error exponent. |
| [Finding](#finding) | [C931 v2 conventions](../../claims/Yin_C_G0931_v2.md#statement) | I matched the rectangle, local degrees, entry norms and height normalization. |
| [Finding](#finding) | [C931 v2 price hypotheses](../../claims/Yin_C_G0931_v2.md#axioms) | I compared the geometric laws and unrestricted fixed-target implication with the assumptions in v5. |
| [Finding](#finding) | [C931 v2 basis change](../../claims/Yin_C_G0931_v2.md#inverse) | I checked the character conjugation and the order of the input and output transforms. |
| [Finding](#finding) | [C931 v3 label transfer](../../claims/Yin_C_G0931_v3.md#transfer) | I checked how an unmatched word can have many output occurrences under (7) and (8) of v3. |
| [Finding](#finding) | [C931 v3 finite places](../../claims/Yin_C_G0931_v3.md#statement) | I checked the scope of the separate conditional bound at primes dividing the order. |
| [Finding](#finding) | [Ope26af Paper I](../literature/Ope26af/readme.md#price) | I matched the recorded Theorem 2.2 to the singleton, fixed field, weighted rate and fixed discount used conditionally. |
| [Finding](#finding) | [Ope26o U001](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I checked the rectangle and logarithm conventions of Theorem 2.2 for the cyclic character comparison. |
