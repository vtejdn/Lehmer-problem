---
author: Yin
---

# Independent review of clustered inverse pairs in C901 v631

## Finding

I found no gap in (1), its extension under (2), or the transfer to half integer centers at the source scopes below.
For every permitted rational Laurent polynomial and every nonzero nontorsion root $\alpha$, the proof gives $m(P_\alpha)\ge\kappa$.
The factor sentence in the statement needs the primitive integer normalization introduced for $P_\alpha$.
Read as a bound for the total measure of every irreducible rational factor, it is false.

I completed this intermediate review for Sheng Yin (Yin) at 2026-12-27T22:56 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I reviewed the entire 10,881-byte working file `mathematics/claims/Yin_C_G0901_v631.md` at SHA-256 `C9222D9FC9E6CF45999592E9B0FA7966266BB4FD98312AA46385AF12AFE1CA40`.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings and local source records.
I used no development dialogue or author defense.
This finding makes no Claim adoption or Task decision.

### Which factor is measured

Fix any proposed $\sigma>0$ and choose an integer $N>2$ with $2\le\sigma N$.
The positive positions $N-2,N-1,N$ meet the width condition and translation by $2-N$ permits support $\{0,1\}$.
For integers $h\ge1$ the parent $T-(h+1)/h$ is itself monic and irreducible over $\mathbb Q$ and its root is nontorsion.
Its total logarithmic measure is $\log(1+1/h)\to0$, and its primitive integer representative $hT-(h+1)$ has measure $\log(h+1)$.
Even fixing the rational factor to be monic would therefore fail.
The primitive integer representative of any irreducible rational Laurent factor with root $\alpha\ne0$ agrees with $P_\alpha$ up to sign and a power of $T$, by clearing the monomial and using irreducibility over $\mathbb Q$.
Those units preserve the measure.
A rational scalar $a\ne0$ changes it by $\log|a|$.
Every such primitive representative and each of its nonzero integral multiples satisfy the bound.

### Uniform reduction and the base monomials

Failure for a fixed number of pairs and fixed $\rho$ when required would supply counterexamples at $\sigma=\kappa=1/j$.
The common divisor $g$ can vary freely.
A minimal dependent list has a one-dimensional rational kernel with full support.
C901 v625 at the original $\alpha$ excludes up to five terms.
The extreme coefficient bounds give a unit, and Smyth's theorem applies once $\exp\mu$ is below the plastic number.
Hence inversion preserves vanishing at every conjugate.

In C901 v630 the span $W$ and the gcd $g_0$ of differences belong to the selected signed exponents of $\alpha$.
The ratio degree is one, and minimality supplies the nonvanishing subsums required in C944 v7.
C944 v6 and v7 give $L_0\gg_s\log D$, $Wh(\alpha)=D^{o(1)}$ and $D\le W/g_0\le D^{1+o(1)}$, with the lower degree bound coming from $\alpha^{g_0}$.
Thus $M\ge D/2$ even before full pairing.

For $s>3$ with no pair, adjoining the negative row sum and restoring signs lifts a relation on the primitive differences to one on the original list at a loss of at most $t-1$ in the maximum norm.
With a pair, the gcd after dividing by $G$ divides every $2n_i$, and clustering gives $W\ge GN$ eventually.
In either case an unpaired variable gives an irreducible affine linear equation in that variable after inversion if needed, with a nonzero constant term in the Laurent ring of the other variables.
The maximal layers of it and its inverse have sizes one and $t-1$, so these equations are coprime.
Their proper intersection in dimension $u$ starts with bounded total degree and dimension $u-2$.
The primitive character basis cuts out the parametrized torus exactly, and the separated exponents keep the restriction nonzero.
Each successive proper section multiplies the degree bound by at most $\sqrt u$ times the row length.
Dividing by the product along each branch bounds the total weight even when different components use different rows.
At least one length $\ge D^{\rho/2}$ is unused, giving $o(D)$ points against at least $D$ conjugates.
For three pairs the six-term minimum already forces full pairing.

Reversal on the kernel squares to the identity, so its scalar is a single sign.
The positive half is a proper subsum and the Euler derivative weights the coefficients by distinct signed exponents, giving both nonvanishings.
Now $W=2GN$ and $g_0/G$ is one or two.
The signed maximal minors of independent embedding rows bound $L$ above by $(2r-1)Wh(\alpha)+O_r(1)$.
Across each gap of size $u$, the nonzero upper block divided by its first power is integral and its norm gives $uh(\alpha)\le L+\log(2r)$.
Thus $Nh(\beta)\asymp L$.
The power basis over $\mathbb Q(\alpha^l)$ separates residue classes, so $l\mid g_0\mid 2G$.
For $l'=l/\gcd(l,2)$ the degree bounds in the tower multiply to $l$ and hence are attained.
Thus $\alpha^{l'}$ generates a field containing $K$ of degree $d'\ll D(\log D)^4$ with $d'h(\alpha^{l'})=\mu$.
Since $D\le d\le d'$ and $N=D^{1+o(1)}$, the power basis determinant and tower give $\delta_K\le\log d'+2\mu=\log N+o(L)$.

For $s>3$ a row on the retained $n$ extends by zeros, giving $\nu(n)\ge M^\rho\ge d^{\rho/2}$ even if $r=3$.
In C944 v25 the irreducible Laurent polynomials $A$ and $B$ have opposite simplex supports that differ by more than a translation, giving order $-1$ at $A$ for $-\epsilon B/A$.
Thus $AY^2+\epsilon B$ is irreducible over the Laurent ring even over the algebraic closure, and a relation in the ratios alone has zero $Y$-width.
The same section count gives $O_{r,b}(N/d^{\rho/2})=o(d)$ for a fixed box against $d$ distinct conjugates by primitivity.
For $s=3$ a bounded perpendicular row would recur along a subsequence.
Its fixed integral kernel basis gives two directions of bounded partial degrees with distinct specialized signed exponents, contrary to C901 v628 (1) at $\alpha$.
Thus $\nu(n)\to\infty$.
A collision in a fixed box of radius $b$ on the differences would give a row of norm at most $4b$.
C901 v628 (2) now gives indexed independence at degree bound $2b$ with trivial phases and the two exponents $G(n_i-n_3)$.
Neither use requires shrinking total measure for $\beta$.

### Content at every prime

I checked C901 v629 with $v_p(p)=1$.
For a partial sum containing all coefficient units, multiplication by the full $B$ gives $B\mathcal D f_I=yQ_I$ at each conjugate.
The distinct off-diagonal entries and the collected diagonal imply (5) there by eliminating $d_j a_j$ against one unit.
Thus nonunit entries satisfy $v_p(n_i a_i)\ge c_p-v_p(2)$ and $c_I\ge c_p-v_p(2)$.
When $c_I-s_I>v_p(2)$ the diagonal forces a second unit and the other off-diagonals exclude a third.
The squares determine the sign up to the stated loss $2v_p(2)$.
One unit gives $p^{c_p}\mid 2n_i$ and two give $p^{c_p}\mid n_i+n_j$.
Consequently $\log C=O_r(\log N)$.
Any appreciable deficiency forces $L\asymp\log D$, where $N/d\ll L^5$ follows from the compressed height bound and $\beta^2=(\alpha^l)^{2G/l}$.

For the uniform valuation test in v629, $k$ distinct translates are independent modulo $p$ by cancellation in the Laurent domain.
A unit minor persists modulo every $p^a$, giving simultaneous index $M^{s-k}$ in a box of size $s$.
The resulting small nonzero coefficient vector evaluates nontrivially by indexed independence.
The logarithm of the absolute norm of that evaluation divided by $d$ is at most $(1-k/s)\log M+\log s+2\sum B_i h(x_i)$, with $B_i$ the box radii.
First fixing the box and then increasing it makes the clipped sum $o(L)$ uniformly even for different tests at different primes.

For fixed $\eta$ the bounded multiplicities below $Y=L/\sqrt{\log L}$ cost $O_\eta(Y)$ by the binomial prime sum.
Large multiplicities with $p^c\le L^{A_0}$ cost $O_\eta(\sqrt L\log L)$.
In the remaining large range the empty interval among coefficient valuations separates the retained block.
If $c_I-s_I<b/10$, dividing exponents by the common $p^k$ leaves a derivative valuation at most $b/10+2b/100<b/8$.
Otherwise exactly two terms survive in the positive half and the factorization uses $n_i+n_j$ with the sign above.
The discarded binomial tests bound $v(W(\gamma))$ by $b/1000\le q/32$ even for $q=b/20$.
These calculations also cover $p=2$ since $b>10^4$.

The logarithmic derivative, a sum over roots counted with multiplicity plus an integer, gives $v(\gamma^{p^k}-\zeta)\ge27q/32$ for some root $\zeta$ of $\Phi$.
For two deficient embeddings assigned to that root, extraction at depth $m+2$ with $m=\lfloor q/2\rfloor$ works also at two.
I checked the compositum bound in C901 v626 by the inertia coset sum and the uniformizer distance estimate $1/e_i+1/(p-1)$.
It gives $\partial_E<c-2b\le k-m$ here.
In (12) of v629 the cross products cancel modulo $p^{m+2}$ before differentiation because $(1+p^2V)^{p^m}\equiv1$ at that precision.
The two root derivatives have valuation at least $c-2b$ and the third is $W_1W_2D_2/U$ of valuation $a_*\le3q/16$.
The representative derivation modulo the different therefore gives $v(\dot\xi)\ge\partial_E-a_*$.
The cyclotomic derivative gives $j\le a_*+1$ for order $p^j$, with the trivial root and order two satisfying this bound directly.
Hence $m-j\ge q/4$ and Frobenius modulo $p$ gives distance valuation at least $p^{-k+q/4}$.
At most $2N/p^k$ groups and the ordered-pair discriminant of the monic minimum give $\theta^2\ll (N/d)(1+L/\log p)p^{-q/4}=o(1)$ uniformly, since $p^{q/4}>L^9$.
Here $d\le2N$ makes the Vandermonde upper bound $O(L)$ after division by $d$.

For bounded multiplicity at $p\ge Y$, the sumsets in (16) have size at most $(J+1)^t$ for fixed $J$.
Their small representative cannot vanish by C944 v6 at the original $\alpha$, since its span times height is $O_J(\sqrt{\log L})$.
The $O_{J,t}(1+L/p)$ costs sum to $o(L)$ and the coefficient loss tends to zero after division by $L$ and then $J\to\infty$.
At $h_0=p^{\lambda-1}$ an off-diagonal difference of binomials reduces to $(n_i+n_j)/h_0$ modulo $p^2$ when the sum is divisible by $p^\lambda$.
A unit pair attaining $\lambda$ suffices, including the exceptional choice in (17).
With at least three units two other exponents opposite to a minimal one modulo $p^{\lambda+1}$ have a sum attaining $\lambda$ because $p$ is odd.
In the absence of such a pair the diagonal works for one unit or two opposite exponents with unequal coefficient squares modulo $p$.
The fixed-box tests thus give (19).
The reduced equation at the unramified lift has valuation at least one, using the binomial test to remove the other factor in (17).
All reduced exponents are multiples of $h_0$, so (16) excludes $h_0a\ge\eta/5$ up to negligible weight.
The weighted Gauss valuation of $H$ is then at most $1+2\eta/5<2$.
Its monic local factor contributes the positive integer $ea$, forcing $ea=1$.
The cofactor has a unique minimizing index since its valuation is below one and the unramified coefficients have integral orders.
The derivative at this uniformizer therefore gives $\partial_F\ge c-3\eta/5$.

The two ranges leave total weighted deficiency at most $\eta\log C+o_\eta(L)$ before sending $\eta$ to zero.
Each place contributes $ef$ embeddings times its different exponent divided by $e$.
This proves (4) with coefficient one, allowing exceptional embeddings and the empty set when $C=1$.

### The direction and the two height bounds

Choose $\tau$ after fixing the sequence so that $\exp L\ge d^{2\tau}$ and $\tau<\rho/2$ when required.
The separated case includes equality and permits $U$ since the two expressions for the half-sum give decay on opposite sides of the unit circle.
In the remaining case $s=r=3$.
The reduced basis has area $\|n\|_2$ and product of lengths $O(N)$.
Thus the sine is bounded below, $\ell_1\ge\sqrt N$, and projection of a shortest maximum-norm relation gives $\ell_2\ll\nu(n)<d^\tau$.
The short row $t_2$ is primitive and generates the common perpendicular of $n$ and the long row's dual column $v$.
A shift $v\mapsto v+jn$ preserves both pairings and changes $D_v,Q_v$ by $jR,jQ_n$ respectively.
If necessary one of the shifts by $\pm n$ keeps the longitudinal coefficient of modulus at most one and makes $D_v$ nonzero.
The column still has length $O(N)$.

I checked the three-index criterion of C944 v26 in the independent Laurent variables.
The pair sums determine the weight vector and the Newton hexagon of $Q_n$ contains the support of $Q_v$, excluding divisibility by all of $Q_n$.
Inversion makes the entire gcd polygon centrally symmetric.
The six primitive edges split by zero-sum selections, leaving opposite triangles or a segment and a parallelogram for a proper nontrivial splitting.
Symmetry excludes a triangle.
A parallelogram would put both quotients on the same primitive segment, where inversion invariance of their ratio forces proportionality by cross multiplication.
On the remaining binomial $X_i/X_j=t$, the two outer coefficients for $n$ imply $t=t^{-1}=-\sigma$.
The constant and outer terms then force $(a_i,-\sigma a_j,a_i-\sigma a_j)$ perpendicular to both weights, with $|a_i-\sigma a_j|=|a_k|$.
This row is primitive and would give $\|t_2\|_\infty=\exp L$, contradicting $\|t_2\|_\infty\ll d^\tau$.
Thus the required Laurent coprimality holds after the shift.
No coprimality after specialization is needed.

For C944 v24 the support is fixed at the $t=2r$ signed coordinate vectors.
Its differences span the ambient space and its specialized exponents are distinct.
For each used row the complementary lattice has covolume comparable to $M_i=N/\ell_i$.
The binomial determinant bounds the critical order by $t-1$.
A nonzero transverse derivative gives an isolated intersection by the order of the graph.
After removing the common factor the Sylvester rank drops by at least the number of distinct such points over a projected value, since the quotient image vanishes at those coordinates.
The two projection minors therefore count $O(M_i)$ points and bound the height sums in opposite variables by $O(P_2\mathcal L)$ and $O(P_1\mathcal L)$.
The bounded monomial basis and fractional ideal determinant in v1 give total normalized field discriminant cost $O(M_i\mathcal L)$.
All coefficient dependence here fits $\mathcal L=1+L+\log N=O(L)$.
For $S_z\ne1$, the radical costs at most twice the sum of coordinate heights.
The parameter $\max(4,\lceil(1+N/d)\log d\rceil)$ in ND26 gives $o(dL)$ since every used $M_i$ saves a fixed power of $d$ and $N/d=d^{o(1)}$.
In (17) only the long row is used.

For $W=U$ at a contributing finite place, expansion of the all-ones vector in the integral basis gives a transverse derivative of valuation at most $v(U)$ since $v(R)>v(U)$.
At infinity its expansion in the normalized directions has bounded coefficients, so either $R/N$ or a transverse derivative has modulus at least a fixed multiple of $|U|$ at the embedding.
At finite places the binomial adjugate uses a unit coefficient and the rescaling gives an integral graph with derivative $-aR_\gamma$ at zero.
C940 v1 bounds the remaining loss by the sum of the valuations of at most $t-2$ deep zeros counted with multiplicity, including the open disc at $E=0$.
A good first-order contact gives $v(R_\gamma)=(1-1/j_z)\log p$ by comparing the constant and order $j_z$ terms and then differentiating.
Since $R_\gamma$ belongs to the chosen local field, $j_z\mid e$.
Such a positive contribution requires $p\nmid J$ and is counted once per embedding and prime, costing at most $(e-1)\log \mathrm N\mathfrak P$ over that place.
For the remaining contacts the translated primitive polynomial has unit Gauss norm even after removing a central zero.
Its constant term charges $v(L_z)$ when $S_z=1$ and $v(A_z)+v(S_z-1)$ otherwise.
Counting each critical orbit with its full degree cancels the normalization of the height and excess bounds.

At infinity the bounded frequencies and the scaled Vandermonde determinant give a coefficient of size at least $\exp(-O(E))$.
The contraction and Cauchy estimates pass it to the derivative of the graph.
A circle between one and two times the chosen radius avoids zeros of the normalized truncation uniformly by compactness, allowing the tail estimate and Jensen's formula.
The first-order expansion in $\xi$ has relative error $O(N^3 e^{O(E)}|\xi|)$, made small by fixing the radius exponent sufficiently large.
The comparison (16) then puts all displacements for a given critical point on the same disc of radius $N^{-2}$.
Simplicity excludes the center when $S_z=1$.
The grouped Jensen costs sum to $o(dL)$ by the same height and excess estimates.

For $W=U^2D_v$ integrality gives $v_p(D_v)\le v_p(W)$ and the complex decay exponent is $2\min_i n_i-N\ge N/2$ eventually.
Either $|R_\gamma|\ge |(D_v)_\gamma|/2$ or the normalized transverse derivative has modulus at least $\ell_1|(D_v)_\gamma|/2$.
This verifies both local uses of the same column.
With the notation of v24, $V^M\mid J$ and a fixed sufficiently large odd $k$ absorb the finite loss.
Subtracting $\log q$ pays for all denominator primes, and choosing $q$ one above a sufficiently large multiple of $J$ handles every complex embedding with $\log(Jq)=O(L)$.

For the lower bound, $y^2=-\epsilon B/A$ gives $U=2Ay$ and $D_v=yQ_v/B$.
For fixed positive odd $k$ the numerators in (6) of v25 are $(AB)^{(k+1)/2}$ times respectively $2^k(-\epsilon)^{(k-1)/2}$ and $(-4\epsilon)^k(-\epsilon)^{(k-1)/2}Q_v^k$.
Reduction modulo $A$ and $B$ excludes both from $Q_n$ by distinctness of the $n_i$.
The denominator in both cases is $Q_n$, with constant coefficient $2\sum n_i a_i^2\ge N\exp(2L)$ eventually.
A single common monomial shift clears negative powers and leaves an irreducible equation linear in the value.
At primes dividing $q$ the numerator has a unit coefficient by Gauss's lemma, $2C'\mid J$ and coprimality of the scales.
At every other prime the equation content divides $C$ locally.
For C944 v8 (2) the fixed-box independence excludes every extra equation by the bounded resultant, the base heights are $o(L)$ and the value height is $O(L)$.
The complementary minors and translated columns there give coefficient one on the value height by taking the base box limits first with last degree one.

Choose $C'$ after the column shift, then prescribe $J_0=2CC'$.
The coefficient sizes give $\log J_0=O(L)$.
For the very same $J,q,k,W$, the lower bound is $\log N+2L-\log C-o(L)$ and the upper bound is at most $\log N-\log C+o(L)$ by (3), (4) and $C\mid J$.
This forces $2L\le o(L)$.
The contradiction uses a fixed support size on the subsequence and allows arbitrary variation of the original coefficients, omitted positions, common divisor and degree.

### Centers and scope

A nonzero root of a translated parent gives a dependence after removing its common monomial and inserting zeros at omitted positions.
For $\theta^2=\alpha$ divide the doubled relation by $\theta^{2c}$.
The positions become $\pm2u_i$, with the same ratios and, under (2), the same primitive vector after clearing the common denominator and dividing by the gcd.
The root $\theta$ is nontorsion, $h(\theta)=h(\alpha)/2$, and the relative degree is at most two.
Thus $m(P_\theta)\le m(P_\alpha)$ and the same threshold works for every primitive integer factor at these centers.
The argument gives nonexplicit constants for the specified support classes and supplies no reduction of arbitrary supports to these classes.

### Evidence and limits

I checked the component proofs in C901 v629 and v630, C944 v24 and v25 and the part of v26 through the three-index criterion.
The mathematical bodies through the final newline before assessment agree with the digests in R2409, R2410, R2411 and R2413 for their respective inputs.
For v630, substituting the former final heading `Scope` for `Limits of the reduction` in memory reproduces the digest of the 14,937-byte input in R2412.
The explicit scope anchor remains in place.
I checked the current text directly.
I used the proved five-term, two-direction and span estimates at their fixed interfaces, including the hypotheses of the comparisons they assemble.
I did not re-audit every earlier supporting proof.

I found the local source evidence sufficient for these uses.
C944 v7 applies C933 v53 (2) to bounded lists of units at $H\gg D^\epsilon$ with $[E:\mathbb Q]\le D^{2r}$ and $\delta_E=O_s(\log D)$, so $u=\epsilon/(4r)$ suffices.
The arithmetic Jacobian inequality permits the place choices after a fixed finite list is specified.
I used the statement and applicability evidence at Ope26u revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The external comparison of the final theorem supplies no separate challenge comparison for that declaration.

For Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, the absolute estimate counts only positive orders of $x-1$ once in the subtraction and retains the parameter power on $\delta_E$.
R2337 uses a sufficient covering bound independently of the precise attribution of the sharper bound.
The two Witt steps retain the transcription and external evidence in Ser26 and R2334 at revision `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`.
They depend on the reported build and kernel checks, their trusted foundations and faithful release and export correspondence.
The intermediate declarations lie outside the direct challenge targets and reference traversal supplies no type check.
I used the cited local evidence without reopening private originals, replaying formal checks or independently establishing the external theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C901 v631 statement](../../claims/Yin_C_G0901_v631.md#statement) | I checked (1), (2) and the ambiguity about rational factors. |
| [Finding](#finding) | [C901 v631 origin](../../claims/Yin_C_G0901_v631.md#origin) | I distinguished the role of the two directions from the derivative comparison. |
| [Finding](#finding) | [C901 v631 data](../../claims/Yin_C_G0901_v631.md#data) | I checked the diagonal sequence, sublist and power field in (3). |
| [Finding](#finding) | [C901 v631 charge](../../claims/Yin_C_G0901_v631.md#charge) | I checked indexed independence and the primes and normalization in (4). |
| [Finding](#finding) | [C901 v631 direction](../../claims/Yin_C_G0901_v631.md#direction) | I checked both ranges, the column shift, coprimality and (5). |
| [Finding](#finding) | [C901 v631 comparison](../../claims/Yin_C_G0901_v631.md#comparison) | I checked the same scales and both occurrences of the content. |
| [Finding](#finding) | [C901 v631 extension](../../claims/Yin_C_G0901_v631.md#extension) | I checked the doubled positions, degree and height for both assertions. |
| [Finding](#finding) | [C901 v631 limits](../../claims/Yin_C_G0901_v631.md#limits) | I checked the uniformity and inherited evidence limits. |
| [Finding](#finding) | [C901 v630 statement](../../claims/Yin_C_G0901_v630.md#statement) | I matched the primitive exponents, arbitrary dilation and all outputs of the reduction. |
| [Finding](#finding) | [C901 v630 selection](../../claims/Yin_C_G0901_v630.md#selection) | I checked minimality, reciprocity and the two span bounds. |
| [Finding](#finding) | [C901 v630 cut](../../claims/Yin_C_G0901_v630.md#cut) | I checked the unused character and the count of conjugates. |
| [Finding](#finding) | [C901 v630 unpaired](../../claims/Yin_C_G0901_v630.md#unpaired) | I checked both patterns of missing partners. |
| [Finding](#finding) | [C901 v630 sign](../../claims/Yin_C_G0901_v630.md#sign) | I checked the kernel involution, simplicity and exclusion of bounded rows. |
| [Finding](#finding) | [C901 v630 heights](../../claims/Yin_C_G0901_v630.md#heights) | I checked the minors and the successive gap norms. |
| [Finding](#finding) | [C901 v630 field](../../claims/Yin_C_G0901_v630.md#field) | I checked the factor two and the containing field discriminant. |
| [Finding](#finding) | [C901 v630 scope](../../claims/Yin_C_G0901_v630.md#scope) | I checked the limits of the reduction. |
| [Finding](#finding) | [C901 v629 statement](../../claims/Yin_C_G0901_v629.md#statement) | I checked (A) and (3) for the actual power and the full integer content. |
| [Finding](#finding) | [C901 v629 coefficients](../../claims/Yin_C_G0901_v629.md#coefficients) | I checked partial sums, the unit counts and both losses at two. |
| [Finding](#finding) | [C901 v629 scale](../../claims/Yin_C_G0901_v629.md#scale) | I checked the reduction to comparable logarithms. |
| [Finding](#finding) | [C901 v629 translations](../../claims/Yin_C_G0901_v629.md#translations) | I checked the index for simultaneous prime powers and the norm estimate. |
| [Finding](#finding) | [C901 v629 boxes](../../claims/Yin_C_G0901_v629.md#boxes) | I checked uniform clipping for varying tests on fixed boxes. |
| [Finding](#finding) | [C901 v629 ranges](../../claims/Yin_C_G0901_v629.md#ranges) | I checked the discarded weights and the cutoff order. |
| [Finding](#finding) | [C901 v629 factor](../../claims/Yin_C_G0901_v629.md#factor) | I checked both auxiliary factorizations and their derivative bounds. |
| [Finding](#finding) | [C901 v629 groups](../../claims/Yin_C_G0901_v629.md#groups) | I checked the root count and extraction in the compositum. |
| [Finding](#finding) | [C901 v629 equation](../../claims/Yin_C_G0901_v629.md#equation) | I checked divisibility before differentiation and all three partials. |
| [Finding](#finding) | [C901 v629 different](../../claims/Yin_C_G0901_v629.md#different) | I checked the derivation modulo the different and the torsion order. |
| [Finding](#finding) | [C901 v629 count](../../claims/Yin_C_G0901_v629.md#count) | I checked the ordered pairs and the uniform discriminant bound. |
| [Finding](#finding) | [C901 v629 reduced](../../claims/Yin_C_G0901_v629.md#reduced) | I checked the sumset estimate at the original number. |
| [Finding](#finding) | [C901 v629 taylor](../../claims/Yin_C_G0901_v629.md#taylor) | I checked the off-diagonal and diagonal alternatives modulo the prime square. |
| [Finding](#finding) | [C901 v629 residue](../../claims/Yin_C_G0901_v629.md#residue) | I checked the lift in the unramified field and the exceptional sign. |
| [Finding](#finding) | [C901 v629 gauss](../../claims/Yin_C_G0901_v629.md#gauss) | I checked the local factor, the unique minimum and the derivative. |
| [Finding](#finding) | [C901 v629 total](../../claims/Yin_C_G0901_v629.md#total) | I checked the weighted limit and local degree count. |
| [Finding](#finding) | [C944 v24 statement](../../claims/Yin_C_G0944_v24.md#statement) | I matched (2) at the chosen separation exponent and prescribed integer. |
| [Finding](#finding) | [C944 v24 pairs](../../claims/Yin_C_G0944_v24.md#pairs) | I checked decay and nonvanishing of the positive half-sum. |
| [Finding](#finding) | [C944 v24 places](../../claims/Yin_C_G0944_v24.md#places) | I checked both complex embeddings and the cost of the denominator. |
| [Finding](#finding) | [C944 v24 sections](../../claims/Yin_C_G0944_v24.md#sections) | I checked the basis, dual columns and isolated critical orders. |
| [Finding](#finding) | [C944 v24 fields](../../claims/Yin_C_G0944_v24.md#fields) | I checked the projection ranks and the field estimates with varying coefficients. |
| [Finding](#finding) | [C944 v24 excess](../../claims/Yin_C_G0944_v24.md#excess) | I checked the parameter and the orbit sums for the rows actually used. |
| [Finding](#finding) | [C944 v24 finite](../../claims/Yin_C_G0944_v24.md#finite) | I checked the graph rescaling and the coefficient bound at the origin. |
| [Finding](#finding) | [C944 v24 first](../../claims/Yin_C_G0944_v24.md#first) | I checked the cost of a good first order in the chosen root field. |
| [Finding](#finding) | [C944 v24 groups](../../claims/Yin_C_G0944_v24.md#groups) | I checked the Gauss norm and the remaining finite groups. |
| [Finding](#finding) | [C944 v24 complex](../../claims/Yin_C_G0944_v24.md#complex) | I checked uniformity of the graph and the derivative zero count. |
| [Finding](#finding) | [C944 v24 discs](../../claims/Yin_C_G0944_v24.md#discs) | I checked the radius comparison and the sum over critical points. |
| [Finding](#finding) | [C944 v24 scales](../../claims/Yin_C_G0944_v24.md#scales) | I checked the choice of a single coprime pair at all places. |
| [Finding](#finding) | [C944 v24 one-plane](../../claims/Yin_C_G0944_v24.md#one-plane) | I checked (17) for the shifted column using just the long row. |
| [Finding](#finding) | [C944 v24 scope](../../claims/Yin_C_G0944_v24.md#scope) | I checked the external assumptions of the upper estimates. |
| [Finding](#finding) | [C944 v25 statement](../../claims/Yin_C_G0944_v25.md#statement) | I matched both numerators, the order of quantifiers and the lower bound (2). |
| [Finding](#finding) | [C944 v25 algebra](../../claims/Yin_C_G0944_v25.md#algebra) | I checked the two signs, the denominators and the constant coefficient. |
| [Finding](#finding) | [C944 v25 height](../../claims/Yin_C_G0944_v25.md#height) | I checked irreducibility, content and the degree-one height estimate. |
| [Finding](#finding) | [C944 v25 independence](../../claims/Yin_C_G0944_v25.md#independence) | I checked the separated case in every retained rank. |
| [Finding](#finding) | [C944 v25 three](../../claims/Yin_C_G0944_v25.md#three) | I checked the collision test and the two-direction substitution. |
| [Finding](#finding) | [C944 v26 statement](../../claims/Yin_C_G0944_v26.md#statement) | I used (2) only for three indices and the actual primitive perpendicular. |
| [Finding](#finding) | [C944 v26 newton](../../claims/Yin_C_G0944_v26.md#newton) | I checked the product rule and cancellation of support functions. |
| [Finding](#finding) | [C944 v26 forms](../../claims/Yin_C_G0944_v26.md#forms) | I checked the injective weight map and exclusion of divisibility. |
| [Finding](#finding) | [C944 v26 edges](../../claims/Yin_C_G0944_v26.md#edges) | I checked primitive displacements and the exposure of summand vertices. |
| [Finding](#finding) | [C944 v26 hexagon](../../claims/Yin_C_G0944_v26.md#hexagon) | I checked the complementary zero-sum selections. |
| [Finding](#finding) | [C944 v26 common](../../claims/Yin_C_G0944_v26.md#common) | I checked inversion of the entire gcd and placement of both quotients. |
| [Finding](#finding) | [C944 v26 binomial](../../claims/Yin_C_G0944_v26.md#binomial) | I checked both exceptional signs and primitivity of the resulting row. |
| [Finding](#finding) | [C944 v26 limits](../../claims/Yin_C_G0944_v26.md#limits) | I used only the gcd before evaluation. |
| [Finding](#finding) | [C901 v628 statement](../../claims/Yin_C_G0901_v628.md#statement) | I matched (1) and (2) over the rationals with both phases one. |
| [Finding](#finding) | [C901 v628 rational](../../claims/Yin_C_G0901_v628.md#rational) | I checked the plane inputs for a nonzero specialization. |
| [Finding](#finding) | [C901 v628 comparison](../../claims/Yin_C_G0901_v628.md#comparison) | I checked the upper and lower scales at the same slope. |
| [Finding](#finding) | [C901 v628 scope](../../claims/Yin_C_G0901_v628.md#scope) | I retained the external limits of the two-direction estimate. |
| [Finding](#finding) | [C901 v625 statement](../../claims/Yin_C_G0901_v625.md#statement) | I used (1) for arbitrary rational coefficients on at most five positions. |
| [Finding](#finding) | [C944 v6 statement](../../claims/Yin_C_G0944_v6.md#statement) | I matched the fixed term cap and ratio degree one in (1). |
| [Finding](#finding) | [C944 v6 compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked the minimizing power, its height and the degree bounds. |
| [Finding](#finding) | [C944 v7 statement](../../claims/Yin_C_G0944_v7.md#statement) | I checked both upper bounds with no proper vanishing subsum. |
| [Finding](#finding) | [C944 v8 statement](../../claims/Yin_C_G0944_v8.md#statement) | I checked (2) over the rationals for a linear last variable. |
| [Finding](#finding) | [C901 v622 basis](../../claims/Yin_C_G0901_v622.md#basis) | I checked the product of lengths and exact character equations. |
| [Finding](#finding) | [C901 v622 cuts](../../claims/Yin_C_G0901_v622.md#cuts) | I checked the proper section degree count. |
| [Finding](#finding) | [C901 v622 field](../../claims/Yin_C_G0901_v622.md#field) | I checked the tower and determinant bound for the containing power. |
| [Finding](#finding) | [C901 v618 basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the representative derivative and power basis formula. |
| [Finding](#finding) | [C901 v618 derivative](../../claims/Yin_C_G0901_v618.md#derivative) | I checked (4) and the order two exception. |
| [Finding](#finding) | [C901 v618 lifting](../../claims/Yin_C_G0901_v618.md#lifting) | I checked extraction at depth two above the requested levels. |
| [Finding](#finding) | [C901 v618 sum](../../claims/Yin_C_G0901_v618.md#sum) | I checked the small prime sum. |
| [Finding](#finding) | [C901 v626 fields](../../claims/Yin_C_G0901_v626.md#fields) | I checked the compositum inequality (5). |
| [Finding](#finding) | [C901 v626 coset](../../claims/Yin_C_G0901_v626.md#coset) | I checked the maximizing coset calculation. |
| [Finding](#finding) | [C901 v626 distance](../../claims/Yin_C_G0901_v626.md#distance) | I checked the conjugate distance bound. |
| [Finding](#finding) | [C901 v626 average](../../claims/Yin_C_G0901_v626.md#average) | I checked the local embedding multiplicities. |
| [Finding](#finding) | [C944 v1 fields](../../claims/Yin_C_G0944_v1.md#fields) | I checked the bounded monomial basis and fractional ideal determinant. |
| [Finding](#finding) | [C940 v1 statement](../../claims/Yin_C_G0940_v1.md#statement) | I checked the closed disc hypotheses and multiplicities. |
| [Finding](#finding) | [C940 v1 application](../../claims/Yin_C_G0940_v1.md#application) | I checked the limiting radii in (3), including zero local loss. |
| [Finding](#finding) | [C933 v53 statement](../../claims/Yin_C_G0933_v53.md#statement) | I checked the unit specialization of (2) in the upper span bound. |
| [Finding](#finding) | [C933 v53 jacobian](../../claims/Yin_C_G0933_v53.md#jacobian) | I checked the fixed list and subsequent place choices in (12). |
| [Finding](#finding) | [Den09 U001 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability, scalar factor and Laurent shift. |
| [Finding](#finding) | [Smy08 U001 smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive integer minimum and absolute height. |
| [Finding](#finding) | [Smy71 U001 smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked reciprocity at the unit after exponentiating the measure. |
| [Finding](#finding) | [AD07 U001 rational-base](../literature/AD07/Yin_U001.md#rational-base) | I used the recorded abelian lower bound with an unspecified positive constant. |
| [Finding](#finding) | [Ope26u U001 jacobian](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the equal-field statement with a varying absolute degree. |
| [Finding](#finding) | [Ope26u U001 jacobian-evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the specific limits of the external evidence for (J). |
| [Finding](#finding) | [ND26 independent](../literature/ND26/readme.md#independent) | I checked which source reviews supply the height and local inputs. |
| [Finding](#finding) | [ND26 U001 nd26-u001](../literature/ND26/Yin_U001.md#nd26-u001) | I matched Theorem 2.1, the prime sums and the absolute constant. |
| [Finding](#finding) | [ND26 U001 witt](../literature/ND26/Yin_U001.md#witt) | I checked the order of the two tests and the width of the atlas. |
| [Finding](#finding) | [ND26 U001 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the parameter range and the scope of acceptance. |
| [Finding](#finding) | [Ser26 U001 chain](../literature/Ser26/Yin_U001.md#chain) | I checked that the point and valuation sets precede the polynomial tests. |
| [Finding](#finding) | [Ser26 U001 verification](../literature/Ser26/Yin_U001.md#verification) | I retained the transcription, release and external verification limits. |
| [Finding](#finding) | [ND26 U002 nd26-u002-different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the primewise lower bound for the different. |
| [Finding](#finding) | [ND26 U002 nd26-u002-tame](../literature/ND26/Yin_U002.md#nd26-u002-tame) | I compared the simple contact and its multiplicity. |
| [Finding](#finding) | [ND26 U002 nd26-u002-infinity](../literature/ND26/Yin_U002.md#nd26-u002-infinity) | I checked the local graph comparison. |
| [Finding](#finding) | [ND26 U002 nd26-u002-base-change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the unramified base change used in the compositum. |
| [Finding](#finding) | [ND26 U003 nd26-u003-discriminant-use](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked monotonicity of the normalized discriminant in a tower. |
| [Finding](#finding) | [Con26g U001 con26g-u001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the norm of the different and residue degree weights. |
| [Finding](#finding) | [LLL82 U001 reduction](../literature/LLL82/Yin_U001.md#reduction) | I checked the product bound from the diagonal inequalities. |
| [Finding](#finding) | [Hay59 U001 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and boundary zeros. |
| [Finding](#finding) | [Vak25 edition](../literature/Vak25/readme.md#edition) | I matched the draft used for the proper section calculation. |
| [Finding](#finding) | [Hun74 primitive-products](../literature/Hun74/readme.md#primitive-products) | I checked multiplicativity of content by reduction modulo each prime. |
| [Finding](#finding) | [GL01 edition](../literature/GL01/readme.md#edition) | I checked the recorded attribution of the product rule proved locally. |
| [Finding](#finding) | [R2334 finding](Yin_R_G2334_v1.md#finding) | I checked the reported scope of the two intermediate Witt declarations. |
| [Finding](#finding) | [R2337 finding](Yin_R_G2337_v1.md#finding) | I checked the scope of the asymmetric estimate and the covering qualification. |
| [Finding](#finding) | [R2340 finding](Yin_R_G2340_v1.md#finding) | I checked the independent source scope for the local estimates. |
| [Finding](#finding) | [R2338 finding](Yin_R_G2338_v1.md#finding) | I checked the source scope of the relative discriminant inequality. |
| [Finding](#finding) | [R2409 finding](Yin_R_G2409_v1.md#finding) | I compared the inspected content argument with its fixed review input. |
| [Finding](#finding) | [R2410 finding](Yin_R_G2410_v1.md#finding) | I compared the upper estimates with the reviewed input. |
| [Finding](#finding) | [R2411 finding](Yin_R_G2411_v1.md#finding) | I compared the lower estimates with the reviewed input. |
| [Finding](#finding) | [R2412 finding](Yin_R_G2412_v1.md#finding) | I checked the normal form input and the final heading change. |
| [Finding](#finding) | [R2413 finding](Yin_R_G2413_v1.md#finding) | I checked the reviewed input for the three-index criterion. |
