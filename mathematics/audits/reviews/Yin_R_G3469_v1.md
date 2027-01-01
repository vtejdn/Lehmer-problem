---
author: Yin
---

# Independent review of the two Vandermonde windows and the relative discriminant deficit

## Finding

At 2027-01-01T21:45 UTC I found no mathematical gap in (1)–(8) or their stated consequences in [C933 v253](../../claims/Yin_C_G0933_v253.md#statement).
This finding covers the whole working candidate of 30,378 bytes with SHA-256 `6CA966374F2248BC24DA992B6EE9CBC789C3E9ABC6FB65C0663785C35C5EE33A`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed locator, digest, mathematical objective, scope and review instructions.
I formed my initial findings from the candidate and the cited mathematical sections of the direct Claim inputs with assessment histories withheld.
I then checked the relevant decisions, the older norm calculation behind the record argument, the source evidence and the applicable review findings.
I used no development dialogue, author defense or other open candidate.

The result gives an absolute gain for small total height under the distinctness of the indicated powers.
The application to strict records is uniform in the subset and the positive integer power.
The example has fixed positive total measure.
The review is confined to this intermediate argument and makes no Claim assessment or Task decision.

### Counting and approximation over a field

Fixing the second set of positions $J$ forces a choice of $k-|J|$ identity columns.
Their complement $I$ gives the determinant of $A_{I,J}$ up to sign, so every row basis is counted once, including the empty basis.
After exposing $H=V\cap J$, independence of the columns on $H$ in $A_{S,V}$ gives $T$, and independence of the columns on $T$ in $B_{U,S}$ gives $U'$.
Both choices can be fixed as functions of $H$.
For $G=U'\setminus J$, row independence in $B_{U',T}$ gives $T'$ with $B_{G,T'}$ invertible.
The rows on $T'$ are independent on $H$.
If $y=A_{*,J}w$ is supported on $T'$, then $By$ vanishes on $G$, so $B_{G,T'}y_{T'}=0$ forces $y=0$ and $w=0$.
This proves full column rank off $T'$.
Every subset of $T'$ can therefore be completed using only complementary rows, and its intersection with $T'$ distinguishes the resulting basis.
Disjointness of $U,V$ leaves the $|H|$ membership choices on $U'$ independent and fair, even when $S$ overlaps either set.
The conditional mean of $2^{|G|}$ is $(3/2)^{|H|}$ and its mean over $H$ is $(5/4)^r$.

In $XY$ the three unwanted products reduce to blocks of $BA$ on disjoint index pairs, leaving $I_L$.
At $a$ outside $S$, the two enlarged determinants in the appended orders are the original determinants times $X_{i,a}$ and $Y_{a,j}$.
The row elimination in the second determinant subtracts $A_{a,V}(A_{S,V})^{-1}A_{S,j}$ from $A_{a,j}$.
For distinct $i,j$ in $L$, the two enlarged outer sets remain disjoint, so maximality forbids a nonzero product.
The vanished blocks on $S$ give the same conclusion there.
For every $j$ some summand of $(XY)_{j,j}=1$ is nonzero over any field.
Its $X$ factor forces the corresponding row of $Y$ to vanish at every other column.
Thus the chosen $a_j$ are distinct and lie outside $S$.

The prescribed matches from $L$ to $T$, $U$ to $S$ and $V$ to $R$ occupy each row exactly once.
On the retained rows and columns the lower block is $A_{T,V}(A_{S,V})^{-1}$ times the upper block, of rank $r$.
Restoring $r$ rows and $r$ columns gives $t\le3r$.
At $r=0$ the matches give $A=M$ and at $L=\varnothing$ the retained block is just $A_{S,V}$.

For a minimizing monomial matrix, restricting to any invertible minor costs at most $t$ in rank.
The rank remaining in that monomial submatrix is $|I\cap\pi(J)|$, so at most $t$ replacements of elements of $\pi(J)$ suffice.
Counting removals and insertions gives the upper sum in (1).
The lower estimate forces $r=o(k)$ and then $t=o(k)$ whenever the logarithmic excess is $o(k)$.
Conversely for $p=t/k>0$, weighting each binomial coefficient by $p^j\ge p^t$ up to $t$ bounds the log excess divided by $k$ by $2p(1-\log p)$.
This tends to zero as $p$ tends to zero, and $t=0$ gives zero excess exactly.

### Consecutive windows and powers

The Vandermonde determinant has the stated sign by its coefficient of $\prod_i z_i^{i-1}$.
Every shifted window is the initial one multiplied on the left by a diagonal matrix that is invertible for nonzero nodes.
Replacing the first $n$ positions leaves exactly the consecutive powers starting at $n$.
Expansion in the untouched identity columns gives the invertible initial minor, hence at least $n-t$ usable indices in (10).

For $n=k-s$, both $i$ and $\pi(i)$ in the initial interval admit the forward shift by $s$.
The commutator has rank at most $2t$ by subtracting the commuting $A=C^k$.
Each of the two displayed row locations is injective as a function of $i$, so a row basis of the restricted matrix meets at most $4t$ columns.
Every nonzero retained column meets a basis row.
Vanishing says exactly that the displacement and coefficient agree at both indices, since both coefficients are nonzero.
Summing the lower bounds $\max(0,n-5t)$ counts each agreeing pair at most once by distance and smaller endpoint.
This gives (11), including the empty sum of positive contributions.

For a class of size $b_\nu$ the kernel on its span has dimension at least $b_\nu-t$.
The identity $C^he_i=e_{i+h}$ holds within the interval also for $h<0$ by inverting the forward shift there.
Factoring out $C^h$ and conjugating by $W$ gives exactly the multiplicity at exponent $k-h$ in (12).
Bounding the doubled pair count by $k(b_*-1)$ gives $b_*\ge k-10t+(25t^2+5t)/k$ when $k>5t$.
The weaker $b_*\ge k-10t$ holds throughout.
Since $b_*\le k-|h|$, this one class supplies both bounds in (2), with nonzero scalar and exponent between $1$ and $2k-1$.

Conversely the diagonal form gives rank $k-b(m,\lambda)$ for $A-\lambda C^{k-m}$.
Extending the partial shift to a permutation changes at most $|k-m|$ columns of the scaled shift.
Thus the two sublinear errors suffice for sublinear $t$, and (1) gives the count.
In the forward direction (1) gives sublinear $t$ and (2) gives both sublinear errors for the same choices.
Any integer $m=k+o(k)$ lies in the permitted interval eventually.

With distinct powers, (12) bounds every class by $t+1$.
For $t=0$ this contradicts (11) already at $k=2$.
For $k>8t>0$, integrality gives $k-5t-1\ge3t$ and $k-5t>3k/8$.
Their product exceeds $kt$, the upper bound for the doubled pair count.
Hence $k\le8t\le24r$, giving precisely the exponent in (4).

### Embeddings, volume and the zero node

Removing the zero roots leaves a polynomial nonvanishing at the center for Jensen's formula.
The interior corrections cancel precisely the negative root logarithms, and each boundary logarithm is integrable with zero correction.
This retains $\log|a|$ and counts roots with multiplicity, with an empty root sum for a constant.
Each successive generator in a field extension gives one extension of an embedding per distinct root of its transported minimal polynomial.
The product of these counts is the relative degree.
Thus uniform averaging counts both complex embeddings, gives $h(y)=m(P_y)/d_y$ for algebraic integers including zero, and gives (13) for nonzero $y$ by the constant coefficient.
The monic factor property gives $P_y\in\mathbb Z[X]$.
For the ring generated by the nodes the bounded monomials span over the integers.
Writing each product with a generator as one row of coefficients gives an integer matrix with the vector of generators as a nonzero eigenvector, even if they are dependent.

Monic division therefore makes every remainder minor integral in the algebraic sense.
Evaluation of the remainders gives $Z=WR$ for $2k$ columns and degree $k$, including a node at zero.
Each determinant factors before taking absolute values, and $|\sigma\det W|^2=|\sigma(\operatorname{disc}Q_z)|$.
Injectivity preserves precisely the same $N(z)$ nonzero minors in every embedding.
Expansion with the adjoint taken after embedding pairs each determinant with its complex conjugate.
Applying the arithmetic and geometric mean inequality to the positive squared moduli gives $\log N(z)$ and the mean of their logs.
The latter contributes a nonnegative amount after averaging by (13), without any individual lower bound at a single embedding.

The first window gives full row rank, so the Gram matrix is positive definite.
Orthogonalizing the rows preserves its determinant and bounds it by the product of their initial squared lengths.
The exponent in each squared length is at most $2(2k-1)$.
Subtracting the lower bound from $k\log(2k)+(4k-2)H(z)$ gives (5) with $\log(2^k)=k\log2$.
For nonzero nodes (4) now supplies $\delta$.

Distinct nodes allow just one zero.
Removing it keeps the height sum and leaves the required power range through $2k-3$ for $k\ge3$.
The new differences in the full discriminant contribute exactly twice the sum of the mean log moduli of the surviving nodes.
Their cost is at most $2H(z)$, which combines with $(4k-6)H(z)$ to give $(4k-4)H(z)$ before division by $k$.
The term $k\log k-(k-1)\log(k-1)$ is at least $\log k>\delta$.
For $k=2$ the direct lower bound $\log2-H(z)$ also implies (6).
The coefficient of $H(z)$ in (6) is bounded by four, giving both the $\delta/8$ threshold and the uniform lower limit.

### Strict records and the exact example

The minimum defining a strict record includes all integer competitors.
At multiplicative measure at most two, the coefficient bound $2\binom ji$ in degree $j$ gives finiteness at each degree bound.
Below $\log2$, the extreme coefficients have modulus one after strict decrease excludes a zero root.
A nontrivial factorization would give a smaller degree competitor of positive measure at most the minimum, by additivity and nonnegativity.
The strict Smyth threshold eventually applies to this monic irreducible polynomial, since positive measure excludes the root one.
Reciprocity is consistent with the reduction and the degree argument only needs the unit and minimality properties.

For any $n\ge1$ put $K=\mathbb Q(x)$, $L=\mathbb Q(x^n)$ and $\gamma=\mathrm N_{K/L}x$.
Over each embedding of $L$ the moduli of the images of $x$ agree, so the sum of their positive log parts equals the positive log part for the norm.
Counting the embeddings of $\mathbb Q(\gamma)$ gives $\mu=[L:\mathbb Q(\gamma)]m(P_\gamma)$.
If $L$ is proper, the norm is a lower degree unit whose positive total measure is at most $\mu$, contradicting strict decrease even at equality.
Consequently any two embeddings distinguished by $x$ remain distinguished by $x^{qm}$ for every positive $q,m$ on the same tail.
In a common field, $h(x_i^q)=q\mu/d$ gives $H=qk\mu/d$.
Rearranging (6) gives (7), the strict bound $q\mu\ge\delta d/(4k-2)>\delta/4$ at the indicated floor and the lower limit when $qk\mu/d\to0$.

For powers of two $k=2^a$ with integral $a\ge1$, the translate reduces to $X^{2n}$ modulo two and has constant coefficient $-2$.
Two proper monic factors would both have even constant coefficients by reduction and monic integrality.
This proves irreducibility, so the selected roots really are conjugate units.
There are $n=k^2$ outside roots of modulus $\alpha$, giving total measure $\log\gamma$ in the notation of the example and height sum $\log\gamma/(2k)$.
The outside and inside moduli distinguish all column directions, and the window argument applies at every starting exponent.
The selected outside nodes share their $k$-th power, giving collisions for $k\ge4$, and $\alpha^n=\gamma$ has degree two.

After scaling, the ratio of the two last entries in the column identity is $(b-1)b^j$ with $0<b<1$.
This gives the stated rank-one perturbation.
The principal determinants are at least $b^k$, a single replacement gives $\pm(b-1)b^j$, and two or more replacements leave a rank deficiency.
The ordered removed and added indices leave exactly $2^{k-2}$ free choices of membership, giving (8).
Scaling changes the log discriminant by $-k(k-1)\log|\sigma\alpha|$ with zero mean.
The derivative product gives $k^k$ for the whole grid and deleting one removes $k^2$.
All differences of $b$ with the remaining roots of unity are nonzero algebraic integers because $\alpha$ is a unit and $0<b<1$.
Their mean logarithms are nonnegative, so $E(z)\le2\log k/k$.
The lower bound $-(4-2/k)H(z)$ from (5) tends to zero as well.

### Boundary checks and source scope

For $(0,1)$ each basis pairs the first column with one of the last three, giving three bases.
For $(1,-1)$ there are four bases and $t=0$.
For $(1,2,4)$ the columns have the form $(1,2^j,(2^j)^2)^{\mathsf T}$ and all twenty triples work.
In the scaled example the first $k-1$ rows depend only on residues modulo $k$.
Their $k$ residue columns have the sole relation given by their sum, by the rank of the first window on these rows.
With all residues present the positive last entries break this relation.
With one residue missing, the duplicate columns differ in the last entry by $b^j(b^k-1)\ne0$.
Two missing residues leave too few independent columns even after restoring the last row.
Enumerating the position sets by missing residues gave $6$, $64$ and $3840$ bases at $k=2,4,8$ respectively.

As a finite check I enumerated all invertible matrices over the two-element field in sizes $2$, $3$ and $4$, numbering $6$, $168$ and $20\,160$ respectively.
I counted independent position sets by binary elimination, maximized over disjoint outer sets and a common middle set using the inverse, and minimized the difference rank over all permutation matrices.
All three bounds in (1) held, with basis counts ranging from $4$ to $5$, $8$ to $16$ and $16$ to $56$ respectively.
These tests serve only as checks on the proof.

I found the cited source evidence adequate for these uses.
I reused the local inspections of the stated editions and checked the hypotheses and conversions without a new audit of the original source proofs.
I accept the centered Jensen formula, monic factor property and strict nonreciprocal threshold at the scopes below.
Den09 supplies the normalized integral and Hay59 supplies the centered formula used to compute it.
The height division agrees with Smy08 and avoids the degree issue recorded for Den09.
The Vandermonde, complex minor expansion, diagonal determinant bound and translated Eisenstein argument are verified locally.
I checked the norm calculation directly and used R1890 only for the coverage of the record reduction.
The comparison with C933 v245 uses a Galois invariant set of nontorsion units, for which the discriminant modulus is constant over embeddings.
Its divergence conclusion has no role in (1)–(8).
Since $N(z)\le\binom{2k}{k}\le4^k$, the count term alone is bounded by $\log2$.
The proof gives no reason that a hypothetical shrinking record must contain a subset reaching the floor in (7).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0933_v253.md#origin) | I checked the two mathematical comparisons and the distinction between counting positions and controlling the sizes of minors. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v253.md#statement) | I checked all hypotheses, constants, quantifiers and conclusions in (1)–(8), including the separate ranges for zero nodes. |
| [Finding](#finding) | [Counting completions](../../claims/Yin_C_G0933_v253.md#count) | I checked complementary minors, both rank conditions, adaptive choices and the two conditional averages. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0933_v253.md#rank) | I checked the residual product, both enlarged minors, the disjointness constraint, the matching and the rank bound at both endpoints. |
| [Finding](#finding) | [Rank upper bound](../../claims/Yin_C_G0933_v253.md#upper) | I checked the number of replacements, the binomial estimate and both asymptotic implications for matrices. |
| [Finding](#finding) | [Initial minors](../../claims/Yin_C_G0933_v253.md#windows) | I checked the determinant sign, all consecutive windows, negative shifts and the initial minor argument in (10). |
| [Finding](#finding) | [Equal labels](../../claims/Yin_C_G0933_v253.md#shift) | I checked the restricted commutator, the row support bound and the sum over distances in (11). |
| [Finding](#finding) | [Common powers](../../claims/Yin_C_G0933_v253.md#powers) | I checked (12), the largest class, completion of the partial shift, both directions in (3) and the integer threshold in (4). |
| [Finding](#finding) | [Embedding averages](../../claims/Yin_C_G0933_v253.md#heights) | I checked the total measure, multiplicities, field independence, integrality and the nonzero condition in (13). |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0933_v253.md#volume) | I checked monic division, invariant support, squared moduli, both determinant estimates and the normalization in (5). |
| [Finding](#finding) | [Zero node](../../claims/Yin_C_G0933_v253.md#zero) | I checked the failure of the two-basis premise, the cross differences and the two size cases in (6). |
| [Finding](#finding) | [Selected conjugates](../../claims/Yin_C_G0933_v253.md#records) | I checked simultaneous distinctness after powering and the error, floor and limiting implication in (7). |
| [Finding](#finding) | [Calibration](../../claims/Yin_C_G0933_v253.md#example) | I checked irreducibility, degree loss, simplicity, the rank-one expression, the exact count and both limits in (8). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v253.md#limits) | I checked the scope of the Galois invariant comparison and the ceiling on the count contribution. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full domain and total measure convention for context only. |
| [Finding](#finding) | [C958 v6](../../claims/Yin_C_G0958_v6.md#statement) | I checked the equal absolute values of nonzero maximal minors in first-basis coordinates as a comparison. |
| [Finding](#finding) | [C904 v288 determinant](../../claims/Yin_C_G0904_v288.md#statement) | I checked the orthogonal projection used in the comparison determinant. |
| [Finding](#finding) | [C904 v288 height](../../claims/Yin_C_G0904_v288.md#height) | I identified the finite contribution in the phase comparison. |
| [Finding](#finding) | [C904 v288 corollary](../../claims/Yin_C_G0904_v288.md#corollary) | I checked which finite cost the bounded-rank comparison controls. |
| [Finding](#finding) | [C933 v234](../../claims/Yin_C_G0933_v234.md#statement) | I checked the degree denominator and uniform embedding average for the relative deficit. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the relative extension count for complex embeddings. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#hankel) | I checked the evaluation identity leading to (9) at degree k and length 2k. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, the strict reduction and the norm contradiction for every positive exponent. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent finding and binding for the record reduction in C933 v35. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at the norm product and degree loss used by C933 v35. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope for the product over embeddings in C231 v1. |
| [Finding](#finding) | [C933 v245](../../claims/Yin_C_G0933_v245.md#statement) | I checked the squarefree unit hypotheses and the divergence consequence of (1) for the comparison only. |
| [Finding](#finding) | [R2921](Yin_R_G2921_v1.md#finding) | I checked the relationship and statement coverage of the cited comparison in C933 v245. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked Sections 1–4 of math/0701397v2 for total measure, division by degree and the value at zero. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked Section 9 of the same version for the squared differences of a monic polynomial. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Russian Lemma 4 on page 417 at multiplicities one with rows in node order. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the logarithmic convention in Section 1 of 0905.0604v1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the attribution of the root sum to the local deduction using centered Jensen. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked TIFR Part I, Section 1.2, formula (1.2) on pages 3–4 for the center condition, signs and boundary zeros. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked Theorem 2.1 on pages 2–3 for monic rational factors and Theorem 4.1 on pages 3–4 for the monic translate at two. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked (1) and Corollary 8 on pages 1 and 16 of 1306.0062v3 for the transpose convention and conjugation in the application. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked Theorem 1.1 on page 2 of 1704.05421v2 for the positive definite comparison with singleton blocks. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the eventual monic irreducible record. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the extent of the recorded inspection of printed pages 169–175 used by C933 v35. |
| [Finding](#finding) | [Smy71 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the endpoint qualification in the coefficient lemma leaves this threshold applicable. |
