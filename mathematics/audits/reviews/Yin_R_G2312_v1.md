---
author: Yin
---

# Independent proof review of the reciprocal family with one fractional coefficient

## Finding

I found no mathematical gap in the full argument of [C933 v187](../../claims/Yin_C_G0933_v187.md#statement) for each fixed positive odd \(M\).
The construction gives the comparisons through degree \(d\) for the rational family, with the additional lower bound (5) for \(M=1\).
The primitive integer representative has measure \(\log\ell+\mu\).
This finding concerns the intermediate Claim alone and leaves the integer record question and the unrestricted gap undecided.

I performed this review for Sheng Yin at 2026-12-27T12:36 UTC as a separate Codex reviewer with no role in developing the proof.
I checked the entire 29,641-byte working file `mathematics/claims/Yin_C_G0933_v187.md` with SHA-256 `3ACFCFB58C4F3F3F74FFAAE93F0A7F4115ED8CFC09B3A74D468A9EE303B16A46`.
I first read the fixed proof and the mathematical portions of its cited inputs with assessment histories withheld.
I formed my initial findings before consulting the relevant decisions, earlier findings and source inspections.
I received no development dialogue or author defense.
The introductory Task and strategy links describe the question and provenance and supply no mathematical premise.

### Trace and prediction conventions

All the chosen orders are distinct and exceed two.
Their primitive roots form nonreal conjugate pairs, so every pair contributes one to the constant term and a positive factor at both endpoints \(1,-1\).
The values of the integral product at those endpoints are at least two because of \(\Phi_4\).
The optional quadratic factor toggles the parity of \(r\), so \(r\) and \(n=Mr\) are odd.
The Laurent recurrence with initial terms \(2,x\) gives the monic integral trace \(A\) without any irreducibility hypothesis on \(C\).
Each pair gives a distinct trace in \((-2,2)\), and \(i,-i\) give the trace zero.
Thus \(S_u(-2)=-C(-1)^M+u<0<C(1)^M+u=S_u(2)\) throughout the closed parameter range.
An interior real root gives two circle lifts.
Differentiation removes the added constant, and the retained multiplicities and the zeros between distinct roots account for the full degree at each application of Rolle's theorem.
The leading factor of \(S_u^{(j)}\) is \(j!\binom nj\), so all the indicated monic lifts and the lifts of monic divisors have logarithmic measure zero.

At length \(d+j+1\) the last \(j\) shift columns have the Gram matrix at length \(d+j\).
Projecting the first column off them gives squared distance \(E_j\), including \(j=0\).
Thus \(D_{d+j+1}/D_{d+j}=E_j\) by the Gram determinant formula.
The shifts are independent and averaging the logarithm gives \(\log E_j\ge2\mu\) since \(U(0)=1\).
The excesses decrease weakly by nesting, so their partial sums divided by \(d\) increase weakly and the first \(d\) average to \(G\ge q\ge0\).
This argument applies to every \(P_u\).

### The disk estimate and the block

For the interior radial bound, reflection increases each interior factor since \(|1-\bar a z|^2-|z-a|^2=(1-|a|^2)(1-|z|^2)\).
The logarithmic series for a boundary factor converges in radial \(L^2\) by square summability, with the boundary value identified away from its zero.
A power of \(z\) contributes a nonpositive interior logarithm, so reversal to degree \(D\) also works when \(\deg Y<D\).
Convexity against Poisson probability gives (8) even for \(0<p<1\), and reversal contributes \(\rho^{Dp}\) outside.
Rotating both variables leaves the radius at most \(1+j/D\), so \(e^{-2pj}(1+j/D)^{Dp}\le e^{-pj}\).

The designated distances are at most \(2\pi/128\) times the disk radius.
The loss from circular mean to center is at least \(j\log(128/(2\pi))\), counting multiplicity, and the normalization of \(U_j\) subtracts \(2j\) from this loss.
At a center zero the left side is \(-\infty\), and boundary zeros have integrable logarithms.
Each \(U_j\) is continuous and positive, and the remaining part of \(\log U\) is integrable.
Disjointness at a given count permits one whole circle bound per \(j\).
Adding the complement gives the factor \(1/(1-e^{-p})\), and \(m(Y)\ge0\) gives precisely (7) with \(c_0>0\).

For \(L=2\) in C917 v81, \(Q=2048t\) gives \(J=1\) and \(N=4096t^2\).
The extra factors have total degree at most four, so \(2t\le2r\le N\) and \(N\le R\le8192t^2\).
The congruence \(a_0q\equiv-1\bmod l\) gives at least \(k_l\) orders, including all \(t\) at \(0/1\).
The fractions with \(lp-a_0q=1\) are distinct and primitive.
Their offsets from the left endpoint are at most \(t/(lQ(Q+t))<k_l/(128R)\), using \(k_l\ge t/(2l)\).
The right endpoints lie less than \(1/(lt)\) beyond \(a_0/l\), which excludes overlap even at the endpoint one.
The divisor sum for \(\varphi\) gives \(H_t\le2\sum_{l\le t}\varphi(l)/l^2\), hence the lower bound \(t^2H_t/8\) for the squared counts.

For \(Y=C^MU\), the choice \(D=MR\ge2d\) covers every allowed complex multiplier.
The counts \(Mk_l\) preserve the arc lengths and give the gain \(c_0Mt^2H_t/(1024R)\ge c_0MH_t/2^{23}\).
At \(p=1/5\) the remaining loss is an absolute constant.

### Transfer and selection of the parameter

In a gap of angular length \(l_0\) the left endpoint term alone gives \(f''\le-M/l_0^2\) in radians.
On an interval of length \(v\) in either monotone branch, integrating from the end of smaller absolute slope gives a change of at least \(Mv^2/(2l_0^2)\).
The reverse triangle inequality on \(|P_u|\le\varepsilon u\) puts \(f\) in a band of width at most \(4\varepsilon\) around \(\log u\).
Each branch costs at most \(l_0\sqrt{8\varepsilon/M}\) in length, and the gap lengths sum to \(2\pi\).
This also covers a level through the maximum.
For \(y\ge2\), the tail of \(u/|P_u|\) is \(O(y^{-1/2})\), giving an integrable bound \(O(y^{-5/4})\) in the moment of order \(1/4\).
The inequality \(|C^M/P_u|\le1+u/|P_u|\) gives the other quarter moment, uniformly even at parameters with multiple circle zeros.
Hölder with \(5,5/4\), followed by the fifth power, gives \(\|C^MU\|_{1/5}\ll\|P_uU\|_1\le\|P_uU\|_2\).
Squaring doubles the logarithmic gain to \(c_0MH_t/2^{22}\) up to an absolute additive loss.
For each fixed \(M\), \(\log d\le3\log t\) eventually, so an absolute positive multiple of \(M\log d\) survives in (11).

I checked the zero competitor in C933 v183 and the common density in v180 at the same parameter \(100d\).
Reality and reciprocity pair reflected exterior occurrences with the matching interior occurrences and leave circle singletons.
In v176 the diagonal divergence and the linear penalty give an interior minimizing list, and tied indices have equal coordinate derivatives.
The row sums of \(H_{ij}\) are at most \(101d\), with equality for positive displacement.
A nearest point bounds the sum of Poisson kernels by four times that row bound, giving \(\|\phi\|_\infty\le404\) after division by \(d\).
Summing the differentiated geometric series before taking moduli and using \(s_j\le1-e^{-2s_j}\) for \(0\le s_j\le0.04\) bounds the weighted square sum by \(101d\sigma\).
Cauchy–Schwarz gives \((100d)^2\sigma^2\le4d\cdot(101d)\mathcal A\sigma\), hence \(\sigma\le\mathcal A/20\) also at zero.

For distinct interior points the determinant of the finite evaluation Gram matrix divided by the squared Vandermonde is the shift determinant by orthogonal projection.
The infinite geometric Gram matrix dominates the finite one, and its Cauchy determinant cancels that same squared Vandermonde, leaving \(e^{d\mathcal A}\).
Continuity extends the bound across coincidences.
The factor inequality \(|P_u|\le e^{\mu_u+\sigma/2}|D_b|\) costs \(e^{(2\mu_u+\sigma)d}\) in the determinant at length \(2d\).
Consequently \(G\le\mathcal A+\sigma\), and the Poisson mean of \(\log|D_b|\) against \(\phi\) is \(-\mathcal A\).
With \(g=\log|P_u|-\mu_u\) this gives \(39\mathcal A/40\le-\int\phi g\,d\nu\le404\|g\|_1\).
Thus the absolute constant in the required direction of v183 (11) applies throughout the real perturbation.

The negative part of the uncentered logarithm has integral at most \(\log(1/u)+O(1)\) by (10).
Since \(g\) has mean zero, \(\|g\|_1\le2(\mu_u+\int\log^-|P_u|\,d\nu)\).
Combining with (11) and \(q\le G\) proves (12) uniformly in \(0<u\le1\).
In particular \(\mu_1\) diverges and \(\mu_0=0\).
For each fixed degree, continuity of the monic root product supplies \(w\) with \(\mu_w=\rho_d\), and (12) forces \(w\to0\).
Integrating the two directed logarithmic differences using the quarter moment gives (13).
On \(I\) the relative error is at most \(h/(1-h)\), so \(h=\rho_d^8\) gives the asserted absolute \(O(\rho_d^2)\) error and eventual positivity.
Subtracting \(2\mu_u\) in (11) and \(\mu_u\) in (12) proves (3) there.
The factor \(1/8\) in \(\rho_d\) yields \(k\sim16^{1/3}\log d/\log\log d\) and \(\tau\sim16^{1/3}\log d\), also with even rounding.
Thus \(q/k\) diverges and the lower bound for \(\liminf G/\tau\) is an absolute positive multiple of \(M\).
The threshold may depend on the fixed \(M\).

### All integer competitors

Content and primitive factors have nonnegative additive measures, with positive content cost or positive linear cost at least \(\log2\).
This includes constants and permits any multiplicity at zero.
A positive primitive irreducible contribution of degree \(j\ge2\) has nonzero nontorsion roots by irreducibility and the cyclotomic characterization.
Voutier applies to its total \(j\,h(\alpha)\), including the leading coefficient of a nonmonic factor.
For \(2\le j\le15\) Corollary 2 gives \(j\,h(\alpha)>2/(\log(3j))^3\ge2/(\log45)^3\).
For \(16\le j\le d\), the derivative of \((\log x)/x\) is negative at \(x\ge\log16>e\), giving the bound \(2\rho_d\) from the theorem.
One positive contribution suffices, so eventually the same strict comparison holds for every nonzero integer polynomial of positive measure through degree \(d\), including degree \(d\) itself.
Increasing degrees and decreasing measures can be selected successively since \(d\to\infty\) and \(\mu\to0^+\).

### Discriminant and choice of denominator

At \(M=1\) Bell's formula loses only \(O((\log\log t)^2)+O(\log l/\sqrt{\log t})\) per degree from \(\log l\) throughout the block.
The first term follows by summing over integers and the second by \(\sum_{p\mid l}\log p\le\log l\).
The block accounts for \(d-O(1)\) degrees and all cross resultants are nonzero integers.
Using \(d\le4096t^2\) now gives (14).
The polynomial \(Z=zC'-nC\) has no common zero with \(C\) since \(C\) is squarefree with nonzero constant term.
At roots of \(P_u\) one has \(Z=zP_u'\), so the absolute resultant is the absolute discriminant, including simultaneous vanishing.
Evaluation in the other order cancels \(n^d\) between numerator and denominator and gives (15) with each zero of \(Z\) counted with multiplicity.

For \(|w_\xi|\ge4w\), one has \(|u/w_\xi|\le1/2\) throughout \(I\).
Otherwise \(|u-w_\xi|\ge|u-\operatorname{Re}w_\xi|\), and the extra positive logarithm integrates to \(2\int_0^{wh}\log(wh/x)\,dx=2wh\).
Thus the sum of negative parts has average at most \(d(\log(4/h)+1)\).
A point strictly below twice this bound avoids every singularity and has an open neighborhood with that strict bound.
The loss per degree is \(O(\log\log d)=o(\log d)\), proving (5) on the smaller interval.
This use of the initial discriminant requires \(M=1\).

For every allowed \(M\), \(A(0)=0\) gives leading coefficient \(a\) and constant coefficient \(\ell\) in \(L\).
In \(a^{n-1}L(X/a)\) the leading coefficient is one and each coefficient of degree \(j<n\) is multiplied by \(a^{n-1-j}\).
All are divisible by \(\ell\), and \(\ell^2\) does not divide the new constant \(\ell a^{n-1}\).
This meets the monic Eisenstein criterion.
Scaling and reversal preserve irreducibility here because the scaling is invertible and both end coefficients are nonzero.
A real trace root \(x\) in the open interval generates a real field of degree \(n\), over which \(X^2-xX+1\) has negative discriminant and is irreducible.
Either lift recovers \(x\) and has degree \(2n=d\), proving irreducibility of \(P_u\).
Positive measure supplies an exterior root and excludes torsion by irreducibility.

A torsion ratio of distinct roots lies in the compositum of their fields, of degree at most \(d^2\) over \(\mathbb Q\).
The prime power product for \(\varphi(l)^2/l\) has only the possible loss \(1/2\) at \(2^1\), hence \(l\le2d^4\).
For each nontrivial candidate ratio, identical vanishing in (16) would force invariance of the roots of \(C\) under multiplication by an element of prime order \(p\mid l\).
Two consecutive orders already supply one coprime to \(p\), so the new order is at least \(2Q\) and is absent.
Each nonzero root of the resulting nonzero polynomial determines a single exceptional parameter.
After the finite exclusions a fixed open interval remains for this \(t,M\).
Every prime \(\ell>n\) with mesh \(1/\ell\) smaller than its length admits an interior \(a/\ell\) in lowest terms.
The \(d\) conjugates stay distinct under every positive power simultaneously, giving the asserted field degrees for every root.

For all allowed \(M\) the term \(uz^n\) cancels from \(Z=zP_u'-nP_u\).
The multiplication determinant modulo the monic \(P_u\) makes the signed resultant integral as a polynomial in \(u\).
The leading and constant coefficients of \(Z\) are \(n,-n\), so evaluation at its roots gives a term in \(u^d\) of absolute coefficient \(n^d\).
After multiplication by \(\ell^d\) the value reduces modulo \(\ell\) to \(\pm n^d a^d\ne0\).
Thus the exact denominator of the absolute discriminant is \(\ell^d\) even when its size satisfies (5).

### The explicit directions and the resultant constraint

Dividing \(A^M\) by \(x\) gives a monic integer polynomial of degree \(n-1\).
Since \(z+z^{-1}=(z^2+1)/z\), its lift is \(F=C^M/(z^2+1)\) of degree \(d-2\), with measure zero and \(T_{V_*}=(z^2-1)F\).
At every remaining root occurrence of \(F\) one has \(|P|=u\), proving (17) after including \(1,-1\) for \(T_{V_*}\).
The endpoint factors contribute \(O(1)\) after division of their logarithms by \(d\), by \(|C|\le2^{2r}\) on the circle and (6).
Thus the normalized logarithmic resultant tends to \(-\infty\), and the removed pair itself gives \(J_P(z^2+1)=u^2\).
Cauchy–Schwarz combines (10) with the integrable inverse quarter power of the two simple factors at \(i,-i\), giving (4).
Multiplication by \(z^2-1\) or \(z-2\) costs a bounded factor on the circle.
The latter gives a monic integer competitor of degree \(d-1\) and measure \(\log2\), with the extra resultant factor \(|P(2)|\le3^d+2^n\).

Differentiating the trace gives \(T_{V_0}/P=zP'/(nP)-1\).
In C345 v902 the two sums for outside or boundary roots and reflected interior roots have positive real part when nonempty.
For each sum the principal square root has real part at least its modulus divided by \(\sqrt2\).
Taking interior means and then Fatou's inequality gives a bound by the square root of twice its root count for the half moment.
Since \(d/n=2\), (5) there bounds the half moment of the displayed trace quotient uniformly.
On a probability space this also bounds the moment of order \(1/8\).
Subadditivity and \(\log(1+y^2)\ll y^{1/8}\) give (18).
At the prescribed \(\delta\), \(\delta^{1/8}=2^{1/16}e^{-\tau/24}=o(k^{-3})=o(\mu)\).
The real and imaginary boundary traces give \(|P-T_{V_*}|^2=|P|^2+|T_{V_*}|^2\).
This verifies the measure identity for \(B=2F+uz^n\), and evaluation at the roots of \(P\) gives its stated resultant.

For a single numerator of span \(s\le d\), removal of a monomial preserves the boundary modulus and the absolute resultant.
For \(s_i=0\) the point is already interior and the ordinary Poisson majorant suffices.
For \(s_i>0\) the two Poisson evaluations at radial factor \(e^{-s_i/2}\) compose to the displaced point, at cost \(s s_i/2\), and reversal at exterior roots costs \(s\mu\) in total.
Subtracting the denominator mean thus gives at least \(\log J_P(Y)/d-2\mu+\mathcal A-\sigma\) when \(J_P(Y)>0\).
The inequalities \(G\le\mathcal A+\sigma\) and \(\sigma\le\mathcal A/20\) give \(\mathcal A-\sigma\ge19G/21\).
Adding \(\log\delta\) and bounding the positive part using the density ceiling proves (19).
Since \(G/k\to\infty\), an \(o(k)\) integral forces the stated negative normalized logarithm.
The fractional moments make these integrals bounded for \(F,F_+\).

For any monic integral \(V\) of degree \(n-1\), \(T_V\) has degree \(d\), leading coefficient one and constant term \(-1\), excluding a common root by irreducibility of \(P\).
The triangle inequality and \(\log^+ y\le\frac12\log(1+y^2)\) bound the integral by \(\log2\) plus the two indicated \(\Lambda_\delta\) terms.
Under the given error hypothesis the bound is absolute, so (19) gives \(\log J_P(T_V)/d\le\tau/3-19G/21+O(1)\).
For \(G\ge2\tau\) the coefficient is at most \(-31/21\), giving the eventual bound \(-\tau\).
For monic integral inputs the multiplication matrix has integer entries, so every nonzero resultant against an integer polynomial has modulus at least one.

In the reversal equation the constant term gives \(b=D(0)\) and the central coefficient forces \(\ell\mid b\).
Thus \(m(D)\ge\log|b|\ge\log\ell\ge\log(1/u)\), and clearing \(B\) incurs the stated cost.
Only the middle coefficient of \(P\) is nonintegral.
The numerator of this coefficient reduces to \(a\) modulo \(\ell\), so \(\ell P\) is primitive and is the integer minimal polynomial up to sign.
The strict record condition requires equality with the integer minimum through the same degree, which (2) excludes.
The large prediction cost therefore coexists with the stated comparisons outside the integer class.

### Evidence and limits

I checked the cited mathematical interfaces directly and then checked the selected decisions and relevant earlier findings.
I compared each mathematical body up to its assessment history using one terminal newline.
The digests for C933 v180, v181, v183 and C345 v902 match those in [R2305](Yin_R_G2305_v1.md#finding), [R2306](Yin_R_G2306_v1.md#finding), [R2307](Yin_R_G2307_v1.md#finding) and [R1493](Yin_R_G1493_v1.md#finding) respectively.
The corresponding digests for C917 v81 and C345 v956 differ from those in [R1614](Yin_R_G1614_v1.md#finding) and [R2163](Yin_R_G2163_v1.md#finding).
Their decisions describe subsequent attribution or prose edits.
I verified the current arc, discriminant and Poisson calculations directly and used the earlier findings only for comparison.
The attribution question in R2305 is addressed by the Kra99 note cited in the v180 decision.
I found no unresolved source issue affecting these uses.

I used the local source inspections at their recorded editions and passages.
The total logarithm comes from Den09 Section 1 with the degree normalization checked separately against Vou96.
Hay59 (1.2) supplies the centered formula, and JT26 Section 2 supplies the resultant convention.
Bell's power basis identifies the field and polynomial discriminants, with the attribution correction recorded in the two units.
The monic hypothesis in Conrad's Theorem 4.1 holds after the scaling above.
I accepted the established statements at the indicated scope without reopening the original papers or auditing their proofs anew.
This review makes no adoption decision and covers no subsequent changes to the mathematics.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v187 Scope](../../claims/Yin_C_G0933_v187.md#origin) | I checked the proposed relaxation of integrality and the role of the block. |
| [Finding](#finding) | [v187 Theorem](../../claims/Yin_C_G0933_v187.md#statement) | I checked all quantifiers, normalizations and conclusions (1) through (5). |
| [Finding](#finding) | [v187 Trace](../../claims/Yin_C_G0933_v187.md#trace) | I checked parity, endpoint signs, multiplicities and all derivative lifts. |
| [Finding](#finding) | [v187 Disk estimate](../../claims/Yin_C_G0933_v187.md#arcs) | I checked (7) and (8) for every positive exponent, including boundary zeros. |
| [Finding](#finding) | [v187 Consecutive orders](../../claims/Yin_C_G0933_v187.md#block) | I checked the primitive counts, disjointness and the constant in (9). |
| [Finding](#finding) | [v187 Perturbation](../../claims/Yin_C_G0933_v187.md#transfer) | I checked curvature, the two moment bounds, Hölder exponents and the squared minimum in (10) and (11). |
| [Finding](#finding) | [v187 Parameter selection](../../claims/Yin_C_G0933_v187.md#measure) | I checked (12), (13), the relative interval and both asymptotic scales. |
| [Finding](#finding) | [v187 Integer competitors](../../claims/Yin_C_G0933_v187.md#comparison) | I checked simultaneous comparison through degree \(d\) for all contents and factors. |
| [Finding](#finding) | [v187 Discriminant bound](../../claims/Yin_C_G0933_v187.md#discriminant) | I checked (14), (15) and the open interval giving (5) at multiplicity one. |
| [Finding](#finding) | [v187 Rational parameters](../../claims/Yin_C_G0933_v187.md#rational) | I checked the monic scaling, quadratic lift, exceptional set and all powers. |
| [Finding](#finding) | [v187 Trace comparison](../../claims/Yin_C_G0933_v187.md#direction) | I checked both integer competitors, (17), (18) and the identities for \(B\). |
| [Finding](#finding) | [v187 Resultant obstruction](../../claims/Yin_C_G0933_v187.md#resultants) | I checked (19), both applications and the divisibility in the reversal equation. |
| [Finding](#finding) | [v187 Limits](../../claims/Yin_C_G0933_v187.md#limits) | I checked the exact denominator, primitive measure and distinction from strict records. |
| [Finding](#finding) | [C933 v181 statement](../../claims/Yin_C_G0933_v181.md#statement) | I checked the indexing of the finite determinants, minima and excesses. |
| [Finding](#finding) | [C933 v181 shifts](../../claims/Yin_C_G0933_v181.md#shifts) | I checked the first shift distance and the average bound for the next excess. |
| [Finding](#finding) | [C933 v181 linear](../../claims/Yin_C_G0933_v181.md#linear) | I checked where the arithmetic comparison requires integral inputs. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict decrease and same degree minimum in the definition. |
| [Finding](#finding) | [C933 v137 statement](../../claims/Yin_C_G0933_v137.md#statement) | I checked the Laurent recurrence used for the integral product. |
| [Finding](#finding) | [C904 v28 statement](../../claims/Yin_C_G0904_v28.md#statement) | I checked the monic derivative normalization and the degree of the lift. |
| [Finding](#finding) | [C904 v28 contraction](../../claims/Yin_C_G0904_v28.md#contraction) | I checked bounded degree continuity at the monic family, including repeated roots. |
| [Finding](#finding) | [C917 v80 lower](../../claims/Yin_C_G0917_v80.md#lower) | I checked the disk geometry and the centered logarithmic formula extended in v187. |
| [Finding](#finding) | [C345 v956 radial](../../claims/Yin_C_G0345_v956.md#radial) | I checked the Poisson majorant for reversals with vanishing constant term. |
| [Finding](#finding) | [C917 v81 block](../../claims/Yin_C_G0917_v81.md#block) | I checked the admissibility of the enlarged node set with the specified orders. |
| [Finding](#finding) | [C917 v81 arcs](../../claims/Yin_C_G0917_v81.md#arcs) | I checked the residue class with offset one, both endpoints and separation. |
| [Finding](#finding) | [C917 v81 totient](../../claims/Yin_C_G0917_v81.md#totient) | I checked denominator one, the harmonic sum and the floor loss. |
| [Finding](#finding) | [C917 v81 absolute-discriminant](../../claims/Yin_C_G0917_v81.md#absolute-discriminant) | I checked the derivative product and the squared cross resultants. |
| [Finding](#finding) | [C933 v183 statement](../../claims/Yin_C_G0933_v183.md#statement) | I checked the real reciprocal domain and the normalization of the excess. |
| [Finding](#finding) | [C933 v183 approximation](../../claims/Yin_C_G0933_v183.md#approximation) | I checked the zero competitor in (10) and the first bound of (11). |
| [Finding](#finding) | [C933 v168 statement](../../claims/Yin_C_G0933_v168.md#statement) | I checked the differentiated trace identity directly for rational coefficients. |
| [Finding](#finding) | [C345 v902 derivatives](../../claims/Yin_C_G0345_v902.md#derivatives) | I checked the uniform half moment in (5) at the full degree. |
| [Finding](#finding) | [C933 v180 statement](../../claims/Yin_C_G0933_v180.md#statement) | I checked (1) and (2) for one numerator of weight one and span at most the degree. |
| [Finding](#finding) | [C933 v180 weights](../../claims/Yin_C_G0933_v180.md#weights) | I checked the weighted series and displacement bound at parameter 100 times the degree. |
| [Finding](#finding) | [C933 v180 series](../../claims/Yin_C_G0933_v180.md#series) | I checked the geometric Gram determinant upper bound through collisions. |
| [Finding](#finding) | [C933 v180 finite](../../claims/Yin_C_G0933_v180.md#finite) | I checked the boundary comparison at length twice the degree. |
| [Finding](#finding) | [C933 v180 transfer](../../claims/Yin_C_G0933_v180.md#transfer) | I checked the signs of both logarithmic means and the span penalty. |
| [Finding](#finding) | [C933 v176 statement](../../claims/Yin_C_G0933_v176.md#statement) | I checked the reflected pairs, circle singletons and allowed ties. |
| [Finding](#finding) | [C933 v176 minimum](../../claims/Yin_C_G0933_v176.md#minimum) | I checked existence, the row derivatives and the nearest point bound. |
| [Finding](#finding) | [C933 v176 charge](../../claims/Yin_C_G0933_v176.md#charge) | I checked summation of the weighted geometric series before absolute values. |
| [Finding](#finding) | [C933 v177 evaluation](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked composition of the two Poisson kernels and the half displacement cost. |
| [Finding](#finding) | [C933 v177 complement](../../claims/Yin_C_G0933_v177.md#complement) | I checked the individual factor inequality used for the Gram comparison. |
| [Finding](#finding) | [C933 v177 product](../../claims/Yin_C_G0933_v177.md#product) | I checked exterior reversal and the Poisson mean of the displaced product. |
| [Finding](#finding) | [C345 v901 boundary](../../claims/Yin_C_G0345_v901.md#boundary) | I checked the two sums in the logarithmic derivative on the circle. |
| [Finding](#finding) | [C147 v201 transform](../../claims/Yin_C_G0147_v201.md#transform) | I checked the square root inequality and mean value estimate. |
| [Finding](#finding) | [C917 v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked the boundary logarithm series at modulus one. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithm, Haar probability and circle zeros in Section 1. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the factorization, integrality, irreducibility and degree on pages 3 and 6–7. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) on page 4 for multiplicity, sign and bounding circle zeros. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked the theorem and Corollary 2 on pages 3–4 for both degree ranges and height normalization. |
| [Finding](#finding) | [Bel17 U002](../literature/Bel17/Yin_U002.md#bel17-u002) | I checked the page 7 discriminant formula and its use for the polynomial. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient power and multiplicities in both resultant orders. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic version of Theorem 4.1 on pages 3–4. |
| [Finding](#finding) | [Kra99 attribution](../literature/Kra99/readme.md#cauchy) | I checked the substitution in (2.7) recorded for the determinant in v180. |
