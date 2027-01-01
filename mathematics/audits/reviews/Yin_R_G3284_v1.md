---
author: Yin
---

# Independent review of coefficient limits at bounded joint height

## Finding

At 2027-01-01T11:08 UTC I found **no mathematical gap** in the [statement and proof of C1025 v7](../../claims/Yin_C_G1025_v7.md#statement).
This includes the version assuming a sparse representation directly and the divergence conclusion for the joint height.
I reviewed the entire working file `mathematics/claims/Yin_C_G1025_v7.md` at SHA-256 `F54E7090E7AE997DE6E2566B94E0C95A4BACE1D5D00A78582F8C0CEF0C550E93`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, scope, review questions and startup facts without development dialogue or author defenses.
I formed my initial findings from the candidate and the mathematical arguments for the sparse pair, denominator, translates and support bounds with assessment histories excluded.
Only then did I compare the relevant input decisions, R2221 and the source evidence with the uses below.

### The sparse pair over the original field

The coefficient \(1\) and integrality give \(C_{\mathfrak p}=1\) at every finite prime in C904 v284 (1).
The integral uses probability arclength and natural logarithms, with each complex embedding counted separately in the average over the field.
A common monomial shift clearing negative exponents preserves all circle moduli, finite maxima and support differences.
Thus a fixed upper bound \(H\ge0\) applies throughout, even though the fields and selected embeddings can vary.

I checked the one-variable proof of C904 v284 (2)–(3) for this pair.
For each embedding the boundary log maximum is continuous because the shifted second member has modulus one on the circle.
Exponentiating the analytic Poisson integral gives the zero-free denominator with value \(e^{L_\sigma}\) at zero.
Reflection of interior roots majorizes each log modulus since \(|1-\bar a z|^2-|z-a|^2=(1-|a|^2)(1-|z|^2)\).
Circle factors admit the radial logarithmic limit in \(L^2\) by square summability of their Fourier coefficients of size \(1/n\).
Both quotients therefore have modulus at most one, and orthogonality on increasing radii bounds each coefficient square sum by one.
This part of C147 v199 needs no real symmetry or integer separation.

Write \(B\) for the set of shifts in C904 v284 to distinguish it from the real scale \(S\).
The embedding average of the two squared coefficient lists is a single mass of total at most two.
For \(\ell\) generators in C147 v203 the doubled box is covered by \(2^\ell\) translates of the smaller box even if different tuples give the same integer.
Since \((3/2)^J>2^{d_0}\), one successive size ratio is at most \(3/2\).
A failure of the mass bound adds a set of mass greater than \(\epsilon\) disjoint from the previous box because \(B_{jb}+B_b\subseteq B_{(j+1)b}\).
The enlarged box contains all these disjoint sets, so at most \(d_0\) enlargements give \(|B|\le(4J(2J+1)^{d_0}+1)^{d_0}=N(H)/2\).
Translating the two sets together allows nonnegative shifts.

Under full column rank \(p=2|B|\), the first rank-increasing rows give a nonzero algebraic integer determinant \(M\).
Each earlier row lies in the span of earlier retained rows at the next retained index.
Division therefore acts on the retained rows by a triangular matrix with diagonal \(e^{-L_\sigma}\).
The nonzero integral field norm of \(M\) gives \(\mathbb E_\sigma\log|e^{-pL_\sigma}\sigma M|\ge-pH\).
At least \(p/4\) retained rows have mean squared norm at most \(\epsilon\) after division, since the exceptional set has size at most \(3|B|/2\).
All have mean squared norm at most two.
The product of row norms and concavity of the logarithm bound the same average divided by \(p\) by \((\log\epsilon)/8+(\log 2)/2<-H\).
Thus the columns are dependent over \(K\), and the signed minors from a basis and one further column give a nonzero relation with at most \(N(H)\) terms.
Both members survive because multiplication by either nonzero input preserves linear independence of distinct Laurent monomials.

Each connected component of overlapping contributions cancels separately and meets both members.
A simple path from a base term uses at most \(N(H)-1\) differences of input exponents, each of modulus at most \(2AS\).
Subtracting the base exponent and cancelling the common clearing monomial gives \(FV_0=U_0\) with exponents bounded by \(2ASN(H)\).
This uses the component argument of C904 v280 in one variable, with no specialization limit.
Embedding and substituting \(\zeta_i X\) preserve each nonzero denominator.
Their product has at most \(N(H)^m\) terms and the summed numerator has at most \(mN(H)^m\), with all exponents of modulus at most \(2mASN(H)\).
Cancellation can give \(U=0\), in which case \(D=0\).
The coefficient variation satisfies \(\sum_j|d_j|/S\le(\sum_i|b_i|)\sum_j|\iota(f_j)|/S\).
Only the sparse identity, rescaled support, variation bound and limit law are needed from this point.

### Coalescing nodes and weak convergence

Bounded counts and rescaled exponents allow one subsequence with fixed counts and converging ordered positions in both polynomials.
Within a denominator group the nodes are distinct at every index, so the Vandermonde matrix sends its nonzero coefficient vector to a nonzero moment vector.
The joint normalized moment vector has maximum modulus one, a property preserved on taking a convergent subsequence.

At node \(r+1\) the Newton update multiplies the monic product for the first \(r\) nodes by the coefficient of \(z^r\) in the new interpolant of degree at most \(r\).
For \(r>0\), subtracting this interpolant and applying Rolle's theorem \(r\) times identifies that coefficient with the \(r\)-th derivative divided by \(r!\) at an intermediate point for each real component.
For \(r=0\) it is the first value.
Uniform continuity of the derivatives on compact enlargements gives uniform convergence for \(x\) in the rescaled support, even when the two components use different intermediate points.
The monic products converge coefficientwise to \(z^r\).
Pairing the resulting monomial coefficients exactly with \(M_{\tau,r}/\rho\) proves (4) without bounding \(v_i/\rho\) or requiring any separation rate.

For a smooth test with compact support disjoint from \(E\), the numerator sum eventually vanishes because every rescaled position misses the support or the numerator list is empty.
Convolution tests the denominator at \(j/S+n_i/S\).
After division by \(S\rho\) the replacement error is at most \((\sum_j|d_j|/S)\) times the sum of the uniform errors in (4), hence tends to zero.
The remaining translated derivatives are fixed continuous compactly supported tests, so (2) gives (5).
No bound on the numerator coefficients enters this passage.

### Regularity and endpoints

In (6) the \(k=0\) case follows by continuity.
For \(k>0\), moving \(k-r\) derivatives off \(\psi^{(k)}\) cancels the sign \((-1)^{k-r}\) of each primitive in \(H\).
The \(G\) term contributes \(-\int_J G\psi\), so \(\int_J H\psi^{(k)}=0\).
For a test with moments zero through order \(k-1\), the \(k\)-fold primitive from the left has compact support because expanding \((x-t)^{k-1}\) makes it zero beyond the right edge of the support.
The moment matrix of the functions \(x^r\chi\) is positive definite over the reals by integration of polynomial squares on the interval where \(\chi>0\), hence invertible also over the complex numbers.
Matching moments therefore represents integration against \(H\) by a polynomial of degree below \(k\).
Continuity and testing near any point of disagreement give pointwise equality.
Solving for \(c_k h\) leaves only this polynomial and positive orders of integration.
Boundedness on the finite interval gives the first continuous extension to both ends, and each further use gains a derivative with finite endpoint limits.
This proves the local assertion by ordinary integration.

At least one group survives, so translating the test by the smallest surviving \(\tau_0\) leaves a nonzero operator at zero delay.
Changing variable to \(x+\tau-\tau_0\) gives \(f(x-s)\) with \(s=\tau-\tau_0\ge0\), and the excluded set becomes \(E-\tau_0\).
For a piece shorter than every positive delay, each delayed argument lies strictly to the left of the piece.
Cutting at shifted earlier endpoints, including the initial endpoint, puts each translated open subinterval entirely in one previous interval or in the zero region.
The other cuts ensure continuity of \(f\) and admissibility of every test in that subinterval.
After integration by parts the forcing term is \(G(x)=\sum_{s>0,r}(-1)^{r+1}c_{s,r} f^{(r)}(x-s)\), with all required endpoint limits by induction.
The largest nonzero order at zero delay supplies \(k\) in (6).
With no positive delay the forcing vanishes and one initial piece suffices.
Each of finitely many pieces adds finitely many cuts, and the two exterior intervals are in the zero region.

Finite endpoint limits bound every fixed derivative on each bounded piece.
At a cut inside an interval of smoothness, continuity of that derivative supplies its value there as well.
An unbounded derivative on such a bounded open interval therefore excludes every bounded-height subsequence, since (2) retains the same limit on each subsequence.
For the geometric sum, (1) has left side one and (2) is the Riemann sum on \([0,1]\).
The integrable majorant \(\log(2/|1-e^{it}|)\) away from \(t=0\) bounds the positive logarithm uniformly in \(n\), so the jumps are compatible with bounded height.

### Evidence and scope

The 14,548 bytes of C904 v284 through its last prose newline match the digest recorded in R2221.
The present C147 v199 and v203 bodies through the same boundary match the two digests rechecked there.
I checked the arguments used here directly and compared their selected decisions and R2221 only at those interfaces.

I checked the cited EP17 edition note and the local preprint `arXiv:1606.06572v1` for the text of Definition 4 on pages 2–3, Lemma 5 on page 3 and the row construction leading to (3) on page 4.
For \(r+1\) distinct nodes the weights in Lemma 5 are exactly the coefficients of \(z^r\) in the Lagrange basis, identifying the Newton scalar above.
This verifies the attribution for divided differences.
The candidate proves the limiting estimate directly without using the graph bound from EP17.
I found no unresolved source issue in the checked uses.

The result gives a necessary condition, with arbitrary values allowed at the partition points.
It gives no uniform rate of height growth and leaves (1) and (2) to be proved for any proposed rounding application.
This intermediate review makes no Task determination about the total logarithmic Mahler measure of integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v7 statement](../../claims/Yin_C_G1025_v7.md#statement) | I checked the sequence hypotheses, both formulations, the finite partition conclusion and the subsequence criterion for divergence. |
| [Finding](#finding) | [C1025 v7 sparse pair](../../claims/Yin_C_G1025_v7.md#sparse) | I checked the joint height, fixed modulation count, denominator product, coefficient variation and exponent bounds. |
| [Finding](#finding) | [C1025 v7 translations](../../claims/Yin_C_G1025_v7.md#translations) | I checked subsequences, Vandermonde normalization, uniform interpolation at merging nodes and the weak limit in (4)–(5). |
| [Finding](#finding) | [C1025 v7 local argument](../../claims/Yin_C_G1025_v7.md#local) | I checked (6), the signs of the primitives, moment matching, pointwise equality and extension of every derivative. |
| [Finding](#finding) | [C1025 v7 intervals](../../claims/Yin_C_G1025_v7.md#intervals) | I checked the earliest shift, excluded points, induction on earlier intervals and the case of zero delay alone. |
| [Finding](#finding) | [C1025 v7 limits](../../claims/Yin_C_G1025_v7.md#limits) | I checked the geometric sum, its integrable majorant, the permissible jumps and the limits on applications. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1)–(3) for the unreduced Laurent pair with second member one, uniformly in the field. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked complex analytic division, the rank filtration and the determinant lower bound for integral coefficients. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the common mass, row norm contradiction and sparse relation over the given field. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | I checked the one-variable component argument and support differences after the common monomial shift. |
| [Finding](#finding) | [C904 v279 normalization](../../claims/Yin_C_G0904_v279.md#statement) | I compared the embedding and finite prime weights in (1) with the explicit convention in v284. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked the disk bounds and square sums at each embedding for the shifted pair. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | I checked (2), the mass increments and the precise box size used for the common shifts. |
| [Finding](#finding) | [C904 v280 components](../../claims/Yin_C_G0904_v280.md#lift) | I checked the component cancellation and path bound reused in v284 with a bound on term counts. |
| [Finding](#finding) | [EP17 edition](../literature/EP17/readme.md#edition) | I checked the distinct-node divided differences in Definition 4, Lemma 5 and the construction before (3) in the cited preprint. |
| [Finding](#finding) | [C904 v284 decision](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows) | I checked the selection of the pair argument and its evidence for the inputs to (2)–(3). |
| [Finding](#finding) | [R2221 finding](Yin_R_G2221_v1.md#finding) | I compared the checked bodies and the earlier coverage of analytic division, shifts, determinants and component bounds. |
