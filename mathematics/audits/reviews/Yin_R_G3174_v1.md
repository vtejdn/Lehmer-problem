---
author: Yin
---

# Independent review of prices and local approximation for Latin squares on a rectangle

## Finding

At 2027-01-01T05:01 UTC I found no mathematical gap in the full conditional argument of C931 v5, including (1) through (11) and the Fourier consequences.
The reviewed working file was `mathematics/claims/Yin_C_G0931_v5.md` with SHA-256 `5030002D870035F257E740EED93F6A89BAA1BB078C91B6F8680EADE0EC3E7D7C`.
Sheng Yin is the record author under the key `Yin`.
I worked as a delegated agent in a fresh isolated context with no role in developing the argument.
I first examined the candidate and the relevant mathematical arguments of C928 v29 and C931 v2 and v3 with assessment histories excluded.
I formed my findings before consulting the selected input decisions, related findings and source records.
The appended input decisions left the mathematical bodies I read unchanged.
I checked the adaptations in v5 independently of the earlier findings.

### Determining indices and the single cell

Throughout, one price applies to every intermediate placement and every local map over $K$.
For $d\sigma=d\theta/2$ the integral of the absolute projection of a vector equals twice its length.
The absolute edge projections along each of the two monotone chains of a convex polygon sum to its projected length.
Opposite directions then give the semiperimeter as the integral of the maximum projection, with the same formula for a segment or a point.

In C928 v29 (9), write $r$ for the label count and $l$ for the number of readers.
The interpolation degree is $l(r-1)+g-h+(l-1)v_1-\sum_{i=2}^l v_i$, between zero and $2l(r-1)$.
Extracting the middle coefficient using distinct nonzero rational evaluation points imposes $g-h=\sum_{i=2}^l(v_i-v_1)$.
Each reader knows $h$, so the first local weights sum to $(g-h)^2$.
On its zero set $\sum_{i=2}^l v_i=(l-1)v_1$, making the second total $\sum_{i=2}^l(v_i-v_1)^2$.
At either extraction the nonnegative total on the current support gives only linearly many degrees on powers, so the sum cost per copy tends to zero.
The free common $v_i$ returns a diagonal on the old sites.
Applying the construction with $r^a$ labels and dividing by $a$ removes the constant size factor in interpolation and gives the width increment in (9).
A single reader can use a wire, a repeated site can duplicate locally and one value needs only a trivial leg.

For (3) I checked the chamber construction of C928 v29 (10).
Including the coordinate normals gives a sum of absolute projections at least one, and any different sign pattern loses strictly in a generic direction.
After dilation the maximizing pole $p$ projects above every original site $z_j$.
Local duplication preserves the price at the original sites and retains the coefficient of each tuple once.
At the poles the full tuple gives a common label of size $D_B=\#\operatorname{supp} B$, with an invertible coefficient adjustment at one pole.
Midpoint convexity and homogeneity bound the price at $tp+z_j$ by the sum of the prices at the two component placements, including coincidences.
The copying costs telescope as the reading sets grow.
At each outer pole the selected tuple determines the full tuple, so one pole can multiply by the reciprocal coefficient in $K$ and erasing the old legs leaves one contribution per label.
For leg $j$ the width integrand increment tends to $\mathbf1_{j\in J(g)}g\cdot(p-z_j)$ since competing poles lose a positive projection gap times $t$.
The sum of the maximum pole and site radii bounds every increment independently of $t$.
Integration is therefore valid, and $\sum_{j\in J(g)}\log d_j=\log D_B$ cancels the pole term.
This verifies the extension to arbitrary nonzero support coefficients, including the signed roots of unity used here.

The Latin condition makes each of $12,34,24$ a full determining pair.
Their position sums form a triangle of sides $2L,D,D$, giving (1).
For $Q$ the sum of the two largest projections integrates to the semiperimeter of the triangle with sides $L,D/2,D/2$ by symmetry and vanishing of the linear term.
Sharing $x$ on the opposite triangle and contracting at $O$ gives exactly $T$, at added cost $C/2$.
A pure decomposition on powers of size at most $N^t e^{o(t)}$ restricts from a common label, giving the matching bound for $Q$ after division by $t$.

I checked both limitations on the proposed upper bounds.
The cost through one point is convex and invariant under horizontal reflection, so projecting the point onto the horizontal axis cannot increase the cost.
Equality in the two radical estimates would require both $t=1/2$ and $t=1$, and coercivity gives a strict gap at the minimum.
The five displayed rows and columns are permutations.
A five-term decomposition would force common diagonalization of the slices because $M_0=I$ makes both outer factors and $D_0$ invertible.
The products in the two orders send $e_1$ to $e_4$ and $e_2$, respectively.
This obstruction concerns rank at one copy only.

### The three directions of the exact square

The word operation is Latin coordinatewise, including for composite $q=N^k$.
At a vertex $34$ reads $(u,w)$ directly, $12$ recovers $w$ then $u$, and $13$ recovers $u$ then $w$ by subtraction in the cyclic group.
These recoveries require no compatibility between the group and the cell operation.
Write $p_i=g\cdot X_i$.
The following strict differences check the actual dependencies of each output.

* For $J=12$, $p_1-p_3=p_2-p_4=L\eta>0$ and $p_1-p_4=L\eta-\xi>0$.
  Output $3$ uses only $1$ and output $4$ uses both inputs.
* For $J=34$, $p_3-p_1=p_4-p_2=-L\eta>0$ and $p_3-p_2=-L\eta-\xi>0$.
  Output $1$ uses only $3$ and output $2$ uses both inputs by inversion of the row permutation.
* For $J=24$ the four differences from inputs to outputs are $\xi,\xi+L\eta,\xi-L\eta,\xi$, all positive.
  The column permutation determines the common left symbol.

In the far-left chamber $\xi<-L|\eta|$, both left corners precede both right corners.
The first two cases compute the second left symbol from the first alone, so the unknown right input can wait.
Separate relabelings are inverted or applied on the individual legs, and signs enter the coefficient only after the symbols are determined.
Induction in decreasing vertex projection now computes every internally supplied input from earlier vertices, with arbitrary order at ties.
Each partial output agrees with the unique final cell completion.
Thus every external input tuple extends uniquely and every supported boundary tuple has a single contribution of modulus one at every place.

There are $2m-2n=2d$ external inputs and equally many outputs, giving $q^{2d}$ support entries for every choice of permutations.
The entry norm is $q^d$ at infinity and one elsewhere.
Counting each complex pair twice gives total infinite weight one and hence $h(B)=d\log q$ in (4).
Removing internal inputs subtracts the positions $c+X_i$ for each cell and $i\in I$ exactly once.
Central symmetry cancels both center sums in (5), leaving $-n\sum_{i\in I}p_i=n\sum_{j\in J}p_j$.
The same signed tensor permits every chamber reading.
Applying (3) with dimension $q$ yields $n(L+D)\log q=nkC$.
The translated cells cost $nkH(T)$ altogether, the vertices have price zero and each contraction is local.
This proves (6) and gives (7) for every finite $s,k\ge1$ when $H(T)=C$.

### Arbitrary errors and a fixed target

Failure of (2) gives an unbounded subsequence with a fixed discount $\delta>0$ from $C$.
Set $M=H(T)\ge C$ and fix $0<\tau<1$ with $\tau(M-C+\delta)\le\delta/2$.
The cell and boundary widths are $w_0=1+L$ and $W=sw_0$ since the boundary includes all four extreme vertices.
Subtraction costs at most $w_0\log 2$ beyond $kM$ for $E$.
With $r\le\tau n$ errors the excess over $nk(C-\delta)$ is at most $rk(M-C+\delta)+rw_0\log 2$.
Thus summing at most $2^n$ terms costs a further $nW\log 2$ and the lower bound in (6) suffices for (8), even if $M>C$.
All relabelings are price preserving by local invertibility and are fixed across the expansion at each cell.

At a finite place the exact cell and boundary have maximum norm one.
The ultrametric inequality bounds $Z_k$ by one and every discarded product has more than $\tau n$ small factors, giving (9) through both sums.
At infinity use only the vertical order.
The map $34\to12$ at a vertex is a permutation, and each cell can now be any matrix from $12$ to $34$.
Waiting input or output registers carry identities, so the initial identity has squared Frobenius norm $q^{2d}$.

For any cell matrix $A$, distinct input pairs differ at a leg whose independent signs kill their Gram entry in expectation.
Separate uniform permutations distribute each fixed pair uniformly on $q^2$ inputs, giving the diagonal $\operatorname{tr}(A^*A)/q^2$ in (10).
Transposing an input signed permutation preserves its law.
Conditioning on the processed map $S$ leaves the next two permutations and signs independent of $S$.
Inserting the averaged Gram matrix tensored with the identity between $S^*$ and $S$ multiplies the squared norm in conditional expectation by $\|A\|_v^2/q^2$.
This covers complex entries, nonuniform column norms and arbitrary support.
The exact cell has $q^2$ entries of modulus one, giving $\|P\|_v=q$, $\|E\|_v\le qe^{-ak}$ and $\|Z_k\|_v\le2q$.
For any particular set of $r$ errors the expected squared norm is at most $q^{2d}4^{n-r}e^{-2akr}$.
Taking first moments and summing gives $q^d3^ne^{-ak\tau n}$ since $\sum_r\binom{n}{r}2^{n-r}=3^n$.
One choice gives (11) together with the exact identities and (8).
Dependence among the expanded terms is harmless and the proof never decodes an error array.

The positive weight $n_v$ permits $s$ with $n_va\tau s^2/2>(2s+1)\log N$.
With $s$ fixed, the slopes in $k$ give both $G_k/2>2W\log 2$ and $n_v(\beta_k/2-2\log 2)>dk\log N$ for a single large available $k$.
Fixing the permutations now fixes the nonzero $B$, its placement and its height.
Subtraction gives $H(R)\le H(B)+W\log 2$ and the error bound gives $\|B'\|_v\le2\|B\|_v$.
In power $j$, the retained words contain at least $j/2$ copies of $B'$ and the discarded words contain more than $j/2$ copies of $R$.
The retained sum pays at most $2jW\log 2$ for the remaining factors and the number of words.
Multiplicativity of the entry norms and the triangle inequality cost at most $2j\log 2$ in the discarded log norm beyond the gain $j\beta_k/2$.
The resulting fixed discount $G_k/2-2W\log 2$ and rate $\beta_k/2-2\log 2$ violate the assumed implication for this $B$ as $j$ grows.
This establishes the liminf along every specified sequence.

### Fourier specialization and scope of the inputs

For addition the character sum gives exactly the indicator of $z=x+y$ with factor $1/N$.
Expanding the three vectors after taking power $t$ in a fixed extension basis and projecting the products of basis elements by a $K$-linear functional fixing $1$ gives at most $[K(\zeta):K]^3N^t$ terms.
The original entries lie in $K$, so the projection preserves the tensor.
This proves sharpness over the original field, also after the stated alphabet permutations and invertible factored weights.

The $(u,y)$ entry of $US_x$ is $\zeta^{u(x+y)}$, giving the stated input $U$ and output $U^{-1}$ on the right register.
These changes and their inverses act separately at the two right sites.
At each infinite place $U^*U=NI$, so the normalizing scalars cancel on every array, including differences and powers, and the exact phase has norm $N^k$ in power $k$.
At finite places with $|N|_v=1$ the integral maps in both directions are isometries of the maximum norm.
At primes dividing $N$ this argument leaves the inverse denominator.
The Latin square estimate itself applies there under the same one-place hypothesis.
C931 v3 treats the phase separately under its own assumptions.
In its transfer, a mismatched block admits $u=u'=0$ and $g=h$, and matched blocks admit every common $u=u'$.
A single unmatched coefficient can therefore occur many times, which explains the Euclidean norm issue in the motivation.

The cited local source evidence suffices for the stated comparisons.
Ope26af, Paper I of 30 December 2026, Theorem 2.2 on pages 14–15 gives the indicated singleton test for an extension of an admissible rational Euclidean price.
Here $V=\{v\}$, the field is $K$ and the same price is assumed for the geometry and the comparison with unrestricted arrays.
C928 v29 used the test only on signed targets, and v5 explicitly assumes it for the root-of-unity boundary needed here.
Ope26o, Theorem 2.2 on pages 6–10 of the 24 November 2026 edition, agrees at width one for the cyclic character table after multiplication by $\log 2$ to convert binary units.
I used the local records for these source interfaces and checked the deductions under the listed assumptions.
I did not audit the original papers or infer existence of a price satisfying all the assumptions.

The lower threshold for a general weighted Latin square is $C$.
If $H(T)>C$, savings with limiting price per copy in $[C,H(T))$ remain undecided by this argument.
This intermediate review makes no Task determination and establishes neither a uniform Mahler gap nor arbitrarily small positive total logarithmic Mahler measures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v5 statement](../../claims/Yin_C_G0931_v5.md#statement) | I checked all parameters, the two lower bounds, sharpness, the finite square and the one-place liminf. |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0931_v5.md#origin) | I checked the mathematical comparisons with the earlier transfer, character basis and box. |
| [Finding](#finding) | [Price assumptions](../../claims/Yin_C_G0931_v5.md#laws) | I checked the joint geometry, field, local norms, height and fixed-target implication. |
| [Finding](#finding) | [Determining indices](../../claims/Yin_C_G0931_v5.md#flux) | I verified (3), including the planar measure and arbitrary nonzero coefficients. |
| [Finding](#finding) | [One cell](../../claims/Yin_C_G0931_v5.md#upper) | I checked (1), the triangle contractions, the criterion on powers and both limitations. |
| [Finding](#finding) | [Exact square](../../claims/Yin_C_G0931_v5.md#square) | I checked all three sweeps, the far-left order and (4) through (7) for every signed choice. |
| [Finding](#finding) | [Arbitrary errors](../../claims/Yin_C_G0931_v5.md#errors) | I checked (8) through (11) with unequal cell matrices and a common realization of the signs and permutations. |
| [Finding](#finding) | [Fixed boundary](../../claims/Yin_C_G0931_v5.md#powers) | I checked the order of choices, both word estimates and the contradiction with the height test. |
| [Finding](#finding) | [Fourier phase](../../claims/Yin_C_G0931_v5.md#fourier) | I checked descent of the decomposition, the register order and both norm comparisons. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0931_v5.md#scope) | I checked the bad primes, unmatched entries and the remaining interval of prices. |
| [Finding](#finding) | [C928 v29 conventions](../../claims/Yin_C_G0928_v29.md#statement) | I compared the place weights and approximation quantifiers in (1). |
| [Finding](#finding) | [C928 v29 geometry](../../claims/Yin_C_G0928_v29.md#axioms) | I matched the geometric assumptions and identified the earlier signed-target scope. |
| [Finding](#finding) | [C928 v29 copying](../../claims/Yin_C_G0928_v29.md#copy) | I verified both quadratic extractions and the returned diagonal in (9). |
| [Finding](#finding) | [C928 v29 determining sets](../../claims/Yin_C_G0928_v29.md#flux) | I checked the replicated placements, decoding, domination and cancellation in (10). |
| [Finding](#finding) | [C928 v29 box](../../claims/Yin_C_G0928_v29.md#box) | I compared the original one-label sweep and subtraction of internal positions with the new square. |
| [Finding](#finding) | [C928 v29 averaging](../../claims/Yin_C_G0928_v29.md#error) | I verified the use of (15) with two independently transformed input legs. |
| [Finding](#finding) | [C928 v29 repetition](../../claims/Yin_C_G0928_v29.md#power) | I checked the fixed-target word argument with the new discount and error rate. |
| [Finding](#finding) | [C928 v29 source scope](../../claims/Yin_C_G0928_v29.md#sources) | I checked the conditional scope of the geometry and the arithmetic comparison. |
| [Finding](#finding) | [C931 v2 conventions](../../claims/Yin_C_G0931_v2.md#statement) | I compared the diagonal operator, left and right legs, weights and entry norms. |
| [Finding](#finding) | [C931 v2 price](../../claims/Yin_C_G0931_v2.md#axioms) | I compared the hypotheses for one price and the fixed-field height implication. |
| [Finding](#finding) | [C931 v2 addition](../../claims/Yin_C_G0931_v2.md#inverse) | I checked the character conjugation and its Euclidean normalization. |
| [Finding](#finding) | [C931 v3 scope](../../claims/Yin_C_G0931_v3.md#statement) | I checked the separate finite-place threshold and the earlier restriction at infinity. |
| [Finding](#finding) | [C931 v3 label transfer](../../claims/Yin_C_G0931_v3.md#transfer) | I checked the repeated outputs possible in (7) and (8) on unmatched entries. |
| [Finding](#finding) | [Ope26af Paper I](../literature/Ope26af/readme.md#price) | I matched Theorem 2.2 to the singleton hypothesis with a fixed target, field and positive local weight. |
| [Finding](#finding) | [Ope26o U001](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I compared Theorem 2.2 at unit width in characteristic zero and converted the logarithms. |
| [Finding](#finding) | [Ope26i copying](../literature/Ope26i/readme.md#copying) | I checked the exact-support condition and the limits of Proposition 5.2 for errors. |
| [Finding](#finding) | [Ope26i U001](../literature/Ope26i/Yin_U001.md#shapes) | I matched the interpolation size and two specializations used in C928 v29. |
| [Finding](#finding) | [Ope26j U001](../literature/Ope26j/Yin_U001.md#ope26j-u001) | I checked the distinction between the planar supremum in this source and the single assumed price. |
| [Finding](#finding) | [C928 v29 decision](../../claims/Yin_C_G0928_v29.md#decision-matrix-threshold-and-diagonal-images) | I checked the selected support for the conditional geometric arguments. |
| [Finding](#finding) | [R3163](Yin_R_G3163_v1.md#finding) | I compared the finding on (9), (10), (15) and repetition for a signed target. |
| [Finding](#finding) | [R3164](Yin_R_G3164_v1.md#finding) | I compared the exact-support and averaging checks and the scope of the Paper I test. |
| [Finding](#finding) | [C931 v2 decision](../../claims/Yin_C_G0931_v2.md#decision-matched-rectangle-rates) | I checked the selected price hypotheses and matched-label context. |
| [Finding](#finding) | [R3165](Yin_R_G3165_v1.md#finding) | I checked the earlier coverage of the price assumptions and Fourier conjugations. |
| [Finding](#finding) | [R3166](Yin_R_G3166_v1.md#finding) | I checked the recorded scope of the register maps and the source conventions. |
| [Finding](#finding) | [C931 v3 decision](../../claims/Yin_C_G0931_v3.md#decision-arbitrary-finite-errors) | I checked the selected scope for finite errors and the graph condition at infinity. |
| [Finding](#finding) | [R3168](Yin_R_G3168_v1.md#finding) | I checked the coverage of the transfer and its Euclidean limitation. |
| [Finding](#finding) | [R3169](Yin_R_G3169_v1.md#finding) | I compared the coordinate selection in the transfer and the finite inverse context. |
