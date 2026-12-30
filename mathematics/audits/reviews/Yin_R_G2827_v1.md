---
author: Yin
---
# Independent review of odd Euler exponents on moving intervals

## Finding

I found no remaining mathematical gap in the full argument of C979 v9 at the hypotheses and thresholds stated there.
In particular, (3) and (4) hold throughout their indicated late ranges, with no upper cutoff.
Growth at $N=d$ for hypothetical shrinking strict records and the passage to the measure of a third line remain open here.

I performed this initial review at 2026-12-30T07:38 UTC as a separate Codex reviewer for Sheng Yin in a fresh context.
I had no role in developing the proof.
I checked the entire working file [Yin_C_G0979_v9.md](../../claims/Yin_C_G0979_v9.md#statement) with SHA-256 `CAB22D29C2A9BA9010154069DC860A038FFB50CC413024AE900BC0A69E155B05`.
The assignment supplied the objective, record hypotheses, fixed input, scope and questions to check.
I formed my first findings from the candidate and the mathematical portions of its cited inputs with decisions and prior findings withheld.
I then checked the relevant selections, the detailed passages following the histories in C230 and C231, the source evidence and the earlier findings listed below.
I used no development dialogue or author defense.
This review concerns the intermediate claim alone and makes no adoption or Task decision.

### Conventions and finite comparisons

I used the total natural logarithm with the leading coefficient included.
For $F(0)=1$ the linear factors are $1-\gamma X$ with $\gamma$ the inverse of a root, counted with multiplicity.
Reciprocity permits using the roots themselves for $P$.
Division through order $j-1$ determines the negative of the next residual coefficient as $a_j$, with integer coefficients preserved even for inverse factors.
Finite binomial expansions also give continuity in each fixed truncation over the reals.
Logarithmic differentiation gives (5) with the indicated sign.

Summing $c_v(n)$ over $v\mid j$ sums all $j$ roots and yields $j\mathbf1_{j\mid n}$.
For odd $n$ the prediction thus removes exactly the terms with $j\le N$.
Inverting on the remaining divisors works because $j\mid m\mid n$ with $j,n\in I_N$ implies $m\in I_N$.
Both directions of (6) use only odd $k<16$, even for real $N$ with $n=16N$.
For $w=1$ the factor $w(kj)/k$ is at most one.
For $w=\varphi$ it equals $\varphi(j)$ times the product of $1-1/l$ over primes $l\mid k$ with $l\nmid j$.
The eight possible multipliers give both bounds in (2).
For integer input their least common multiple $L$ clears $R_N(n)/n$, so every nonzero term counted in (7) costs at least $\delta N/L$ in the weighted middle sum.

With $\Psi_1=1-X$, inversion of the constant-one factorization gives $a_j(\Psi_m)=\mu_{\rm M}(m/j)$ for $j\mid m$ and zero otherwise.
The prime factors give $\varphi(jr)\ge\varphi(j)\varphi(r)$ even for shared primes, and only the exact prime power $2^1$ contributes below one in $\varphi(b)^2/b$.
For $x=m/N$ the relevant $r=m/j$ lie in $[x/16,x)$.
Expanding $r/\varphi(r)$ over squarefree divisors bounds the reciprocal totient sum there by $16\sqrt2\sum_{b\ge1}b^{-3/2}\le48\sqrt2$.
Thus every cancelling product pays at least $B_N/(48\sqrt2)$ in degree.
In the reverse construction the sum over $n\mid m\mid j$ gives exactly the desired negative exponent.
For odd $n,m$, divisibility by $n$ is unchanged on doubling $m$, $\mu_{\rm M}(2m/n)=-\mu_{\rm M}(m/n)$ whenever $n\mid m$, and the degree stays $\varphi(m)$.
Each $j$ pays for at most eight divisors $m$ in the interval with $\varphi(m)\le\varphi(j)$.
All affected odd indices divide some such $m$, proving the support assertion and the upper bound even when the empty product suffices.

For (8) the harmonic sum gives the lower bound and the prime valuations of $\lfloor x\rfloor!$ give $\sum_{l\le x,\ l\ {\rm prime}}(\log l)/l\le2\log x$.
Comparison with the product at $1+1/\log x$ costs at most four in the logarithm and the remaining series is at most $1+\log x$.
With $x=2+\log j$ the larger prime divisors cost at most $2\log j/(x\log2)<4$.
This proves the factor $e^8\ell(16N)$ in (1), and $\varphi(j)\le j\le16N$ gives its other side.

### Negation and the prescribed coefficient

The surviving factor is $f_j^{-a_j}$ at each odd $j>N$, so $-\log f_j$ contributes $2/k$ at $jk$ for odd $k$.
This gives (9), and $B_N(F)\le8\sum\varphi(n)|R_N(n,F)|/n$ gives the factor four in (10) for $F=P^2Q_1Q_2$.
The other term follows by charging the degree of $Q_1Q_2$.
The cofactors may share factors.
Under the exact prescription the ratio at $X$ is $W U_N(P)/f_N$.
At $-X$ the even factor stays fixed and both remaining factors invert.
This gives the square in (10a), whose first correction is $4X^N$.
For odd $k$ the added coefficient in one quarter of its logarithm is $1/k$ at $n=kN$.
For odd integral $N$ the only such multipliers in the interval are $3,5,\ldots,15$.
The reverse triangle inequality and $w(kN)/k\le w(N)$ give (10b) for both weights, including $N=1$.

### Arithmetic inputs and the singular values

For strict records, the coefficient bound at multiplicative measure at most two gives finiteness in each bounded degree.
Below $\log 2$, a zero root or a proper positive-measure factor contradicts strict decrease, and the leading and constant coefficients have absolute value one.
I checked the use of Smy71 at $e^\mu<\theta_0$ for the monic irreducible minimizer with root different from zero and one.
The theorem gives positive reciprocity, and inversion has no fixed root.
If $L'=\mathbb Q(\alpha^a)$ has smaller degree, all extensions of an embedding of $L'$ give the same modulus of $\alpha$.
For $\gamma=\mathrm N_{\mathbb Q(\alpha)/L'}\alpha$ their positive log moduli add to the positive log modulus of the image of $\gamma$.
Thus $m(P)=[L':\mathbb Q(\gamma)]m(\gamma)$, where the latter measure uses the minimal polynomial.
This gives a lower-degree positive competitor even at equality.
The argument applies separately to every positive exponent on each sufficiently small record.

For (11), even $K$, coprimality of $M$ to $K$, $8N<M\le16N$ and $M-2K(d-1)>N$ put every sampled index in $I_N$ and make each divisor coprime to $K$.
Each antidiagonal is a partial permutation, giving $\|E\|\le M A(J)$ without an extra multiplicity.
The inverse powers $\alpha_l^{-K}$ give the same multiset as the positive powers, and preservation of degree makes them distinct.
The monic integral full power polynomial has nonzero integral discriminant, so $|\det V|\ge1$.
Taking reciprocals in reverse order gives $2\sum_j z_j=2\sum_j\log^+\sigma_j(V)-2\log|\det V|$.
The squared volume spanned by the columns of the stack of $I,V$ is bounded by the product of their squared lengths, with total inverse depth $\mu$.
This proves (12) with $L_K=d\log(1+d)+2K(d-1)\mu$.

For each proper-divisor term in (5), averaging over all $q$ roots of $\lambda^q=\alpha_l$ imposes $q\mid n_{ij}$ and supplies the power $\alpha_l^{n_{ij}/q}$ there.
The $q=1$ contribution is $T$.
The ordinary transpose in (14) gives the required exponent and the functional has norm $\|v(\lambda)\|_2$.
All $M-2Ki$ are positive, so each term before division by $q$ has norm at most $d\exp(Mh_l/q)$ even inside the circle.
Removing the first $j-1$ positions of the common list removes rank at most $j-1$ for every $1\le j\le d$.
Ties, zero Möbius coefficients and positions with $M<q\le16N$ cause no difficulty since each position corresponds to at most one summand.
There are at most $dq$ remaining summands per order, and division by $q$ leaves a cost at most $d^2\exp(My_j)$ per order.
Including $E$ gives the stated remainder norm.
The kernel of the removed part meets the span of the first $j$ right singular vectors in positive dimension, bounding $\sigma_j(T)$ by that norm.
On the $r$th exterior power the singular values are products indexed by $r$-subsets.
Ordinary transposition preserves them, so applying the product bound to $V^{-1}T(V^{-1})^{\mathsf T}$ yields (13) for $1\le r\le s$.
For (14a), summing with successive differences of $h_r^{p-1}$ gives the weights $h_j^{p-1}$ by telescoping.
Hölder applies since the full $p$th power sum of the replicated list is at most $\theta_{p,K}^p\sum h_i^p$.
The positive norm permits division for every real $p>2$ with $\theta_{p,K}<1$.

### Ranks, steps and endpoints

At any maximizing rank, interpolation from zero and concavity give $H(t)\le H_r(t/r)^\beta$.
Choosing $k_q$ entries from order $q$ costs at most $H(k_q/q)$ with $k_q/q\le s$.
Hölder with $1/\beta,p$ produces $q^{1-p}$ in (15).
For the indicated $K_\epsilon$ every eligible $q$ exceeds $Z$, so $Z^{2-p}/(p-2)\le2^{-p}$ suffices.
Here $\beta=1/2+\epsilon/(1+2\epsilon)$, $H_r\ge\mu(r/s)^\beta$ and $H_r/r\ge\mu/s$, giving (4) and its weaker degree threshold.
For $K=2$ and $p=5/2$ the midpoint estimates on intervals with disjoint interiors give $\theta_{p,K}^{5/2}\le1/\sqrt2$, hence $\theta_{p,K}\le2^{-1/5}<7/8$ and $\beta=3/5$.

For (16) the chosen $u$ exceeds $h_r/3$, excluding excess from every later root at odd $q\ge3$.
The convex midpoint integral for the first $r$ roots gives $(h_l-2u)_+^2/(4u)$ per root.
Using full squares gives $2ru-H_r+Q_r/(4u)=(\sqrt{2\chi_r}-1)H_r$, at most $H_r/2$ for $\chi_r\le9/8$.
For fixed $C\ge1$ and $\chi_r\le C$, (8) gives $\varphi(b)/b\le1/(128C)$ and $b\mid K(C)$.
No eligible order is at most $b$.
For $x>b$ the complete and partial periods give a sum of orders at most $2x^2\varphi(b)/b$.
This bounds the number above $t>0$ from the first $r$ roots by $2Q_r\varphi(b)/(bt^2)$ including all copies.
Summing the resulting bounds for the first $r$ positions costs at most $2\sqrt{2rQ_r\varphi(b)/b}\le H_r/4$.
The selected entries from later roots cost at most $rh_r/(b+1)\le H_r/4$.
Thus one even step works for every rank with $\chi_r\le C$.

For (17) each prime power dividing the central binomial coefficient at $b=64d^2$ is at most $b$ by the factorial floors.
Since $\log_2 b\le5d$ and $1+(4d+1)5d<64d^2$ for $d\ge2$, the coefficient exceeds $b^{4d}$, giving a prime $4d<l\le64d^2$.
The full power polynomial has degree $d$, is irreducible and has measure $l\mu\ne\mu$, ensuring disjoint simple nodes.
Frobenius gives $P_{[l]}=P+lB$ with integral $B$, so the cross product has modulus at least $l^d$.
Both internal Vandermonde factors have modulus at least one.
The $2d$ column norms yield the exponent $(2d-1)(1+l)\mu$ and factor $(2d)^d$, giving $\mu\ge d\log2/((2d-1)(1+64d^2))\ge1/(512d^2)$.

In both rank choices $M>8N$ and $Y_r\le7H_r/8$ give (18).
At $T_0=64Kd\log(2d)/H_r$ the bound $H_r\ge1/(512d^3)$ gives $32T_0d^2\le2^{20}Kd^6\log(2d)$.
Its logarithm is at most $(27+K)\log(2d)$.
Together with $L_K\le(1+2K)d\log(2d)$ and $r\le d$, the inequality $28+3K\le32K$ proves (19) at equality of the threshold.
The derivative of the right side of (19) minus its left side is $H_r/2-r/N>0$ throughout the remaining range.
Subtracting the allowances gives $d^2+A(J)\ge2d^2\exp(NH_r/(2r))$.
For every real $N\ge T_0$ we have $N\ge Kd$.
In each reduced class the smallest index exceeds $16N-K(2d-1)\lfloor4N/(Kd)\rfloor\ge8N$.
The blocks of $2d-1$ indices are disjoint, and the floor gives at least $2N/(Kd)$ blocks per class.
Consequently $A(J)\ge d^2\exp(NH_r/(2r))$ on each of them, giving precisely the prefactor $2\varphi(K)Nd/K$ in (3).
For fixed $K$, $B_N/N\ge A_N/\sqrt{2N}$ and the degree lower bound give both asserted divergences.

### Controls and the remaining range

For the odd primorial, $t=P_*(x)/2$ grows and $t/2\le x$ eventually.
Removing square multiples from the odd count leaves at least $t/48-1-\sqrt{t/2}\ge t/96$ choices for large $t$.
Each gives a distinct $Q/r$ in $[2N,8N]$ with unit absolute exponent.
Since $\ell(16N)\le3\log x$ eventually and $t\ge(\log x)/2$, the constant $1/576$ follows.
The correction $\Phi_{2Q}$ costs $N$, so (1) bounds $B_N/N$ while $A_N$ grows on the indicated scale.

In the one-place example (8) ensures termination and the last prime gives $h\le Q/\varphi(Q)<2h$.
Every prime factor exceeds $h^2$, so every proper divisor is below $2\varphi(Q)/h<d$, and $\varphi(Q)\ge h^2$ gives $16d<Q<d^4$ eventually.
The real even factor has only even Euler indices and exterior roots of total log modulus $2/h$.
Truncation deletes exactly the final divisor term for every proper $v\mid Q$, leaving $b_v=-1$ there and zero elsewhere.
This gives $V_d=Q-\varphi(Q)$ and zero odd sums on both windows.
At the original polynomial opposite roots have identical inverse squares.
For each fixed $h$ the finite Euler lists, root multiset, measure and absolute determinant are continuous by recursion and compactness of bounded root lists.
First perturbing the negative pair separates the largest modulus, and sufficiently close reciprocal approximations then preserve this gap and all strict bounds in (20).
No uniform perturbation radius is required.

The degree is even and reflection preserves the prescribed binomial parities.
The paired contributions to $D(1)$ are even, so the middle class modulo four has the required even parity and combines with $1\bmod3$ into one class modulo twelve.
The error at the middle is at most six before rescaling.
The same coefficient makes $D$ primitive and the denominator exactly $3^f$.
Reduction of $D(X+1)$ gives $X^d$ modulo two and the constant is two modulo four, so both factors in any nontrivial primitive factorization would have even constant terms, an impossibility.
Transitivity and the unique largest modulus exclude a torsion quotient of distinct roots, proving all power degrees.
Both roots and inverses are integral away from three, while $m(D)=f\log3+m(F)$.
The bounds in (20) give $V_d/d\to\infty$, vanishing sums on the two windows and $m(F)\to0^+$.
Since $1/m(F)\le h\le\sqrt d$ and $s\le d$, the specialized threshold is at most $128d^{21/10}\log(2d)<d^4$ eventually.
The rational example therefore violates the proposed extension even this late.
Distinct squares give $0<|\det V(F)|<e^{-d^3}$, forcing the inverse positive log sum above $d^3$ and locating the failure of (12).

For the integral family at $n=3^j$, $j\ge1$, the reduction of $P_n$ modulo two is $\Phi_{3^{j+1}}$ and $v_3(4^a-1)=1+v_3(a)$ gives a full Frobenius orbit.
I checked the strict convexity in $\cos\phi$ from $\tanh(nu)>\tanh u$ and the strict decrease of $(1+4\cosh u)/\cosh(nu)$, giving the unique largest root.
The coefficient square sum is eleven, so the fixed-arc estimate applies at bounded measure.
The discriminant bound for reflected roots and the triangular Fourier test give an error tending to zero at fixed width for monic irreducible units.
In the arc with $\cos\phi>3/4$, reciprocal conjugation pairs a positive proportion of the roots with $|u|>\operatorname{arcosh}(2)/n$, giving a positive measure floor.
For the logarithm through $32n$ both the expansion order and the inversion multiplier are at most $48$, including $n=3$.
The coefficient norm six and the factor $1/q$ in inversion give the displayed uniform bound on $A_d$.

For odd indices the discrepancy bases are distinct by degree preservation for the square, absence of torsion and injectivity of squaring on odd-order roots of unity.
Their coefficients are all nonzero after the stated omissions.
The Vandermonde system on consecutive shifts proves both minimality of the displayed recurrence order and exclusion of a zero run of that length.
The order includes the full earlier primitive support.
At $N=d$ the left side of (13) is at most $16d\mu$ while the allowance includes $d\log(1+d)$.
More generally $M H_r\le16N\mu$ stays below this allowance for bounded $N/d$ as $\mu\to0^+$.
The initial segment bounds allow their full lower estimates to come from indices at most $N$.
Divergence of the count in (7) would force $D_N/N\to\infty$ and, by (2) and (10b), divergence of the weighted logarithm sum divided by $N$ under the prescription.
It would also force divergence of the unweighted logarithm sum since $B_N/N\le16A_N$ and (10b) loses at most seven for unit weights.
The proof establishes neither this count on near-degree record windows nor a measure estimate for the third line.

### Evidence and limits

I checked the source interfaces through the local inspections identified below.
I accepted the one-variable measure formula, the cyclotomic factorization and Smyth's strict reciprocity theorem at their recorded scopes.
The endpoint qualification in the Smy71 inspection concerns a constant case outside the theorem's applications.
I checked the discriminant and full power resultant calculations directly.
Williams supplies a fixed-modulus comparison only.
I did not re-audit the external originals or rely on earlier review verdicts to supply a proof step.
The earlier review rows below document the scope comparison made after my initial findings.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C979 v9 statement](../../claims/Yin_C_G0979_v9.md#statement) | I checked the quantifiers, both weights, the arithmetic assumptions and all ranges of (1) through (4). |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0979_v9.md#origin) | I checked the common input and the distinction between initial sums and moving intervals. |
| [Finding](#finding) | [Divisor inversion](../../claims/Yin_C_G0979_v9.md#divisors) | I checked the reversal convention, both convolutions and the lattice bound in (5) through (7). |
| [Finding](#finding) | [Degree comparison](../../claims/Yin_C_G0979_v9.md#degree) | I checked the unrestricted minimum, the signed construction and the support and cost of doubling. |
| [Finding](#finding) | [Totient cost](../../claims/Yin_C_G0979_v9.md#primes) | I checked (8) and the uniform loss in (1). |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0979_v9.md#negation) | I checked (9), (10), the even factor, the sign and both weights in (10a) and (10b). |
| [Finding](#finding) | [Sampled matrices](../../claims/Yin_C_G0979_v9.md#matrices) | I checked the progression conditions, reversal, antidiagonals and discriminant in (11) and (12). |
| [Finding](#finding) | [Proper divisors](../../claims/Yin_C_G0979_v9.md#ranks) | I checked all divisor averages, the rank removal and the exterior and norm bounds in (13) through (14a). |
| [Finding](#finding) | [Maximizing rank](../../claims/Yin_C_G0979_v9.md#selection) | I checked interpolation, the replicated entries in (15) and both specializations in the exponent parameter. |
| [Finding](#finding) | [Direct depth bounds](../../claims/Yin_C_G0979_v9.md#depths) | I checked (16), the endpoint 9/8 and the uniform step for each fixed concentration bound. |
| [Finding](#finding) | [Input measure](../../claims/Yin_C_G0979_v9.md#size) | I checked the prime range, full resultant and constants in (17). |
| [Finding](#finding) | [Disjoint progressions](../../claims/Yin_C_G0979_v9.md#windows) | I checked (18), (19), the endpoint, monotonicity and the complete count over reduced classes. |
| [Finding](#finding) | [Primorial example](../../claims/Yin_C_G0979_v9.md#primorial) | I checked the squarefree count, the correction and the scale of the loss. |
| [Finding](#finding) | [One missing place](../../claims/Yin_C_G0979_v9.md#mesh) | I checked the order of perturbations, (20), rounding, irreducibility, power degrees and the failure at the later window. |
| [Finding](#finding) | [Near the degree](../../claims/Yin_C_G0979_v9.md#limits) | I checked the integral family, inversion bound, minimal recurrence and conditional implications of (7). |
| [Finding](#finding) | [C979 v6](../../claims/Yin_C_G0979_v6.md#statement) | I checked that the common rotated product has order zero at the origin and drops out of the comparison of orders. |
| [Finding](#finding) | [C933 v210](../../claims/Yin_C_G0933_v210.md#euler) | I checked the initial weighted range in (22) as context. |
| [Finding](#finding) | [C979 v5 cutoff](../../claims/Yin_C_G0979_v5.md#statement) | I checked the cutoff defining the earlier support in (2). |
| [Finding](#finding) | [C979 v5 count](../../claims/Yin_C_G0979_v5.md#indices) | I checked the initial index count in (10) as context. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and leading coefficient in Section 1 of the first preprint version. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | I checked the constant-one recursion and uniqueness at each finite order. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), eventual reciprocity and the degree drop contradiction at equality. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the recorded strict threshold from printed page 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on pages 169–175 and the endpoint qualification. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm and embedding multiplicities in (17) and (18) used in the record argument. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive factors, degrees and integrality on pages 3 and 6–7 of the 2017 notes. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | I checked inversion for one cyclotomic factor after fixing its sign at zero. |
| [Finding](#finding) | [Wil74 U001](../literature/Wil74/Yin_U001.md#prime-product) | I checked the comparison with Theorem 1 on page 356 at modulus and class one. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic discriminant product in Section 9 of the second preprint version. |
| [Finding](#finding) | [C917 v83](../../claims/Yin_C_G0917_v83.md#matrix-sums) | I checked the product of the largest singular values as an exterior power norm. |
| [Finding](#finding) | [C230 v1 hypotheses](../../claims/Yin_C_G0230_v1.md#statement) | I checked degree preservation at the selected prime with both parameters equal to one. |
| [Finding](#finding) | [C230 v1 determinant](../../claims/Yin_C_G0230_v1.md#confluent-arithmetic-lower-bound) | I checked the two simple blocks and the cross resultant with all conjugates. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | I checked the correction at Section 4.2 on printed page 326 and the Frobenius divisibility. |
| [Finding](#finding) | [C904 v28](../../claims/Yin_C_G0904_v28.md#contraction) | I checked continuity of the measure for monic polynomials of fixed degree. |
| [Finding](#finding) | [C917 v31](../../claims/Yin_C_G0917_v31.md#mesh) | I checked the rounding precedent and the change to binomial parities for arbitrary even degree. |
| [Finding](#finding) | [C345 v142 bounds](../../claims/Yin_C_G0345_v142.md#statement) | I checked the family and the positive measure bound selected from (2). |
| [Finding](#finding) | [C345 v142 family](../../claims/Yin_C_G0345_v142.md#family) | I checked irreducibility, the maximal conjugate, torsion exclusion in both applications and the arc argument. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | I checked the fixed-width use of (3) and (4) for monic irreducible units of bounded measure. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the prior coverage of strict records and the norm equality in C933 v35. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the scope of the earlier self-review of norm descent. |
| [Finding](#finding) | [R562 v142](Yin_R_G0562_v142.md#prefix-house-perron-family) | I compared the earlier inspection of the Perron family and its measure floor. |
| [Finding](#finding) | [R562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) | I compared the earlier short-arc finding at fixed width. |
