---
author: Yin
---

# Independent review of scalar multiplication of periodic points in C933 v170

## Finding

At 2026-12-27T10:20 UTC I found no mathematical gap in the [statement and complete argument of C933 v170](../../claims/Yin_C_G0933_v170.md#statement) at the stated intermediate scope.
I checked all 538 lines of the working file `mathematics/claims/Yin_C_G0933_v170.md`, comprising 29,787 bytes with SHA-256 `C6DEFC05B9E5AFD06824B6F64E18842738CBF320FCDC43B5E718BD494E2D049C`.
The points obtained from the two derivatives have the claimed common order, and the centered energy of every indicated sequence of multiples of the first point diverges in the quartic example.
This finding makes no Task decision.

Sheng Yin is the human record author.
I worked in a fresh isolated Codex context and took no part in developing or repairing the proof.
I received the fixed input, the original question, the requested checks and the main agent's startup facts.
I read the candidate including its opening description and references, and the relevant mathematical bodies of its cited Claims, with assessment histories withheld.
I formed my initial findings before consulting the selected decisions, prior findings and source inspections.
I then checked their applicability and the cited passages in Xiao's retained preprint.
I used no development dialogue or separate defense.

### The maximizing class and the primary exponent

The trace of a root of \(P\) has degree at least \(d/2\) by the quadratic equation and at most \(g\) by pairing powers.
The same argument for a primitive \(n\)-th root gives degree \(s\) for its trace, since the nonreal root has degree two over its real trace field.
The two determinants in (1) therefore use all embeddings once.
Reversing the \(gs\) differences gives the sign, and a common complex root of the trace polynomials would give a torsion root of \(P\).
For an irreducible monic polynomial a torsion root forces all conjugates onto the circle and makes the total logarithmic measure zero.
Newton's identities give \(r<d\), since the exceptional polynomial \(z^d+1\) has measure zero.
The even degree makes \(c\) integral.

Every common divisor divides \(B\) by the integral resultant identity.
For each prime the highest attainable power is therefore finite, and the maximizing classes combine by the Chinese remainder theorem.
At every \(p^e\Vert M\), (2) makes \(2,d,n,a,d+a\) and the discriminant units.
Thus the first nonzero positive power sum modulo \(p\) occurs at the same \(r\), and the chosen sign is admissible at every such prime.
Both quadratic roots modulo \(p\) have order \(n\), since they kill \(\Phi_n\) and \(\Phi_n(1)=n\).
The trace map has nonzero derivative there, so simplicity of the two original polynomials gives units \(Q'(t),\Psi_n'(t)\).
Each new digit of the lift for \(\Psi_n\) is uniquely determined.
Any common root modulo \(p^{e+1}\) could be combined with the other prime powers to exceed \(M\).
In particular \(Q(t_*)\) has valuation exactly \(e\), and changing the representative of \(t_*\) preserves \(R\bmod M\).

In the quadratic algebra every difference of distinct powers among the first \(n\) powers of \(\xi\) is nonzero in each residual field, hence invertible even in the split case.
The \(n\) evaluations are consequently invertible as a system.
Each \(t_b\) for \(1\le b<n\) is scalar by the symmetric power recurrence and kills \(\Psi_n\) because \(\xi^b-1\) is a unit.
Thus \(Q(t_b)\) has valuation at most \(e\).
At precision \(e+1\) every numerator killed by \(P\) with sum zero has all evaluations in \(p\mathcal R\), including the evaluation at one.
Inverting the system and using the free scalar basis forces every coefficient to vanish modulo \(p\).
This rules out order \(p^{e+1}\) and all higher primary orders.
Conversely \(T_n/D\) at precision \(e\) is monic, vanishes at one and is killed cyclically by \(P\) because \(D\mid P\bmod p^e\).
It realizes order \(p^e\).

### The two projections and their signs

In v165 the two chosen simple eigenvalues are \(d\) and \(d+a\).
For the second length the opposite corner eigenvalue \(d-a\) is distinct, even if it is zero.
The period \(h\) of the residual roots is prime to \(p\) and divisible by \(n\).
The block congruence of v163 follows by summing \(p\) conjugates, since the linear correction contains \(\sum_{j=0}^{p-1}j\), divisible by the odd prime \(p\).
Translation through either offset preserves a whole block modulo \(p\).
The simple zeros in the length parameter thus lift one digit at a time to precision \(2e\).
Extending the normalized adjugate columns by the recurrence gives entries \(u_j\) and \(u_j+\sigma u_{j-r}\) modulo \(p\), with unit initial entries \(d,d+a\).

The extension matrix starts with the identity, so its transpose maps integral lists onto the integral state lattice.
The Gram test therefore gives exactly the projected numerators at the chosen denominator.
The orthogonal complement is spanned by the shifts of \(P\) fitting in the interval, and monic division gives \(Z_i=PJ_i\) before folding.
These steps require no auxiliary resultant exclusion from the one-list theorem of v163.
The internal equations remove the middle coefficients of \(PZ_i\).
Folding the second endpoint by \(n\mid k_i\) gives the bound \(d+s_i-1<n\) for \(F_i\).
Evaluation at \(\xi\) kills \(P^2J_i\) modulo \(p^{2e}\), so both ordinary divisions by \(D\) are exact.
In (6) the cross products give \(PY=DY=0\) in the cyclic quotient.
The second identity kills every evaluation except the inverse pair, including the sum at one.
The degrees of \(-N_1,N_0\) give the two stated ranges in that order.

For the derivative I checked the contribution \(a(1-z^{k_1})\) in v165 before folding.
The sole nonzero negative-index contribution to the shifted series is \(\sigma u_{-r}=a\) at zero.
In the parameter \(z/\eta-1\) the bracket in v165 (7) has constant term \(t_i+k_i=0\bmod p\) and linear term \(t_i(C_\eta+(1-t_i)/2)\), where \(t_0=d,\ t_1=d+a\).
The additional term contributes \(-ak_1=at_1\) to the second linear coefficient.
The weighted difference cancels \(C_\eta\) and leaves \(ad(d+a)(1-w_1(\eta)/2)=c(1-\sigma\eta^r)\).
Dividing by \(\eta D'(\eta)\) gives exactly (7) of v170 at each residual root.
The factors are units since \(0<2r<n\).

A unit minor of size \(d-1\) and the vanishing determinant leave a free kernel of rank one over \(A_{2e}\).
The primitive state generates it, and reversal preserves its image by the projection criterion and reciprocity.
Its scalar squares to one and is determined by reduction since \(p\) is odd.
The reduced indices are \(-j\) and \(r-j\) modulo the respective periods, giving signs \(1,\sigma\).
Cancellation of the monic factors in the reflected identities is valid, and the degree bounds make the reflected cyclic equality for each \(F_i\) ordinary.
The reflection exponents for the two terms of \(U\) reduce to \(r-2\bmod n\).
Both \(U\) and \(G\) consequently acquire the factor \(\sigma\xi^{2-r}\) under inversion.
An invariant \(b_0+b_1\xi\) has \(b_1=0\) since \(\xi-\xi^{-1}\) is a unit.
This proves (8) with one scalar reducing to one, and \(Y(\xi)\) has valuation exactly \(e\).
Together with the exponent bound this gives the order in (6).

### Orientations, congruences and energy

For split \(D\) the two linear outputs are \((z-\lambda^{-1})Y\) and \((z-\lambda)Y\).
Their difference has scalar \(\lambda-\lambda^{-1}\).
Their sum would require simultaneous inverses of opposite units modulo \(p^e\), since both components have valuation \(e\).
This is impossible for odd \(p\), and each individual output misses one component.

In both splitting cases the inverse evaluation uses \(\xi^{-i}\) at \(\xi\), in agreement with multiplication by \(z\) acting as \(S^{-1}\).
Combining \(\xi^g\) from \(P(\xi)\) with \(1/\xi\) from (7) and the inversion weight gives \(j=g-1-i\).
Adding the inverse evaluation supplies the negative powers in \(W_j-\sigma W_{j+r}\).
All coefficients of \(Y\) are divisible by \(p^e\) after cyclic reduction by (9), since \(n\) is a unit.
One factor \(m_p=M/p^e\) comes from \(Q(t_*)/p^e\), and another comes from expressing the local fraction with denominator \(M\).
The other primary numerators then vanish modulo \(p^e\).
This proves (10) with \(m_p^2\), giving one invertible \(k\bmod M\) and preserving the product order \(M\).
The two multipliers on the folds can also be combined coefficientwise at the original precisions \(p^{2e}\).
Periodicity follows from \(\xi^n=1\) at each prime power.
The permutation of the indices gives (3) with centering after addition and multiplication, including \(b=k^{-1}\bmod M\) for the unscaled sum.

Splitting off the simple root in the first determinant leaves \(CQ(t_*)-B\) divisible modulo \(M^2\) by \(Q(t_*)^2\).
Thus \(CR\equiv B/M\bmod M\) without dividing by the complementary determinant.
In the opposite direction the Taylor correction \(-Q(t_*)/Q'(t_*)\) gives the root of \(Q\) and the negative sign in the value of \(\Psi_n\) there.
Dividing the second determinant identity by \(M\) gives
\[
 -A\Psi_n'(t)R/Q'(t)\equiv(-1)^{gs}CR\pmod M .
\]
This proves (12) and both orders \(M/\gcd(M,B/M)\), including order one.
The complement has determinant one in rank zero, covering \(g=1\).

For the parameter \(vF\) the selected factor modulo \(M\) is \(vF(t)\), so only the constant complementary determinant contributes to \(A_F\).
Taking \(F=1\) identifies it with \(A\bmod M\).
The complex expansion with \(F=L_j\) gives (4) after cancelling \(cR\) by the specified unit.
For fixed \(P\) off the unit circle, the factor \(|\alpha_h|^s/|\alpha_h^n-1|\) is \(O_P(|\alpha_h|^{-s-1})\).
The squared bounds for \(W_j/\Psi_n\) sum geometrically over \([-s,s]\).
The real representatives for \(AW_j(t)/M\) therefore give the asserted upper bound after centering, since distance to an integer is at most absolute value.
Taking the signed difference with the translated list increases that bound by at most a factor of four.

### Fixed and varying periods

For C899 v5 the base polynomial is \(P\), the trace polynomial is \(Q\), the reciprocal parameter is \(b=2\) and the absolute resultant is \(|B|\).
The fixed-field estimate applies along all sufficiently large prime periods.
The unique maximal valuation in its local argument gives a Frobenius-fixed trace, while ties are covered by twice the sum of pairwise minima.
For independent conjugates the normalized finite-place bound applies to distinct pairs of powers of units in the fixed field.
Dependent conjugates from different inverse pairs have a nontrivial torsion twist, with bounded loss for large primes.
This yields (13) with the fixed-base quantifier.
Characteristic \(n\) would force \(n\mid P(1)\), and each other fixed excluded characteristic has only finitely many residual root orders.

Strict drops at measures tending to zero give \(d\to\infty\) by bounded-degree finiteness.
The endpoint and factor arguments of v35 give irreducible units and the strict Smyth threshold gives reciprocity eventually.
At bounded measure the exclusions of v163 cost \(O(d^2)\) periods.
The bound \(|u_r|\le d e^{r\mu}\) adds only \(O(d)\) prime divisors of \(a(d+a)\), each with at most \(d\) orders.
The prime count in C219 v9 dominates this loss at \(N=d^3\).
For v154 (21), \(\mu>2/\log^3(3d)\) gives \(W=O(\log\log(3d))\) and makes both terms of \(\eta_N\) tend to zero.
After the exclusions, (19) and the two real coordinates give
\[
 0\le\log(|B|/M)\le\tfrac12\log|N_1|=o(n\mu/W^2),
 \qquad 2\log|B|=\log|M_1|\sim n\mu .
\]
Here \(n\mu\) tends to infinity, so \(M>1\) eventually and the additional logarithmic loss from the gcd is at most \(\log(|B|/M)\).
This proves both density assertions on the intersection of the retained sets.
A constant of sum zero has order dividing \(n\), so the two growing orders coprime to \(n\) imply nonconstancy there.

### The quartic and the almost-unit equation

The quartic gives \(Q=T^2-7T+11\), with both roots greater than two and \(Q(2)Q(-2)=29\).
A rational number that is a square in \(\mathbb Q(\sqrt5)\) is a rational square or five times a rational square, excluding \(29\).
Conjugacy then rules out either individual discriminant being a square, and their product rules out equal square classes.
This gives degree four for \(\alpha\) over \(\mathbb Q\) and permits both separate inversions in the fixed splitting field.
The expanding roots give \(\mu=\log(\alpha\beta)\), and \(Q\) is positive throughout \([-2,2]\).

Here \(u_1=7,\ c=154,\ L_0=-1\) and \(B=\widetilde B>0\).
For every maximizing class and every allowed \(b_n\), (13) puts the real representative \(-154 b_nB/M^2\) strictly inside the centered interval eventually.
Hence \(Z=B y_{g-1}=-154 b_n(B/M)^2\) is a nonzero integer of logarithmic height \(o(n)\).
This equality is independent of any choices at ties in other coordinates.

On a bounded-energy subsequence the integer vector \(w=P(S^{-1})y\) satisfies \(\|w\|_2\le\|y\|_2\sum_i|[z^i]P|=O(1)\) by translation invariance of the norm.
Its support size and the possible integer entries are therefore bounded.
Multiplying the geometric polynomial in the inverse formula by \(z-\gamma\) gives \(z^n-\gamma^n\), fixing the denominator \(1-\gamma^n\).
The convolution recovers the actual real lift.
For either root over the first trace, multiplication by \(B\) cancels this denominator with a minus sign and leaves exponent \(n-1-k-s=s-k\) on \(\gamma\).
The other expanding root contributes exponent \(s+1\) or \(-s\), and the roles interchange for the second trace.
Thus every expanded term has an exponent of magnitude at least \(s\) and its nonzero coefficient belongs to a fixed finite set.

For \(U=\alpha^u\beta^v\), comparing with each separate inversion bounds \(h(U)\) below by \(\max(|u|h(\alpha),|v|h(\beta))\).
Both heights are positive.
Multiplication by the finite coefficient and division by \(Z\) lose at most \(O(1)+\log|Z|\), so every surviving coordinate has height \(\gg n\).
One finite set of places covers all archimedean places and the nonunit places of every possible coefficient.
Outside it the absolute logarithms come solely from \(Z^{-1}\), with sum at most \(\log|Z|\) by integrality and the product formula.
This checks the inequality separately for every coordinate.

In Zheng Xiao's arXiv:2110.01751v3 I checked Definition 1.2 on pages 1 and 2, Section 2.1 on page 7, Remark 2.9 on page 10 and [Lemma 2.11 on page 11](../../literature/pdf/Xia24--arxiv-v3.pdf#page=11) in the retained PDF.
The normalized local degrees give \(h(Z)=\log|Z|\) and \(\lambda_v(z)+\lambda_v(1/z)=|\log|z|_v|\).
Deleting zero subsums preserves the sum one and all individual bounds.
An infinite subsequence has fixed positive arity \(q\), and \(q=1\) contradicts height growth immediately.
For \(q\ge2\) the lemma's index is \(q-1\), so any fixed \(0<\delta<1/(q(q+1))\) works eventually in the Cartesian product of the scalar almost-unit sets.
The remaining tuple has no nonempty proper vanishing subsum.
I accept the lemma at this statement and hypothesis scope.
Xiao refers to Evertse for its proof, which I did not reaudit.
Finiteness contradicts the uniform growth of the individual heights, excluding every bounded-energy subsequence and proving (5).

### Scope and evidence

The inverse column has sum one by \(P(1)=1\).
Fourier diagonalization bounds its squared norm by \((\min_{|z|=1}|P(z)|)^{-2}\), finite since every root lies off the circle.
Integrality of one column would give an integral inverse by translation, impossible once the absolute determinant \(|P(1)|B^2\) exceeds one.
Reduction gives a nonzero point of \(H_n\), and the same value \(P(1)=1\) excludes a nonzero constant.
The quartic has no circle root, so the fixed-polynomial hypothesis of v160 fails.
The argument uses fixed arity and a fixed field and gives no energy comparison from equality of orders.
For shrinking records the cubic prime range eventually exceeds \(d\log^{22+\epsilon}(3d)\) for any fixed \(\epsilon>0\).
Thus the proposed nonconstant points of energy \(O(1/\mu)\) would violate v151 (1).
The estimates here supply no such points.

I checked the selected decisions of the cited Claims at the versions below.
The reviewed prefixes for v165, v154, v151 and v35 match the recorded SHA-256 digests at 21,085, 31,091, 22,856 and 27,255 bytes respectively.
I used the earlier reviews at their recorded interfaces, including the fixed-base rate, the varying overlap bound and the prime energy theorem.
I checked the cited source conventions and the applications here without repeating every upstream proof.
This review covers the fixed v170 argument and gives no conclusion on the unrestricted gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v170.md#origin) | I checked the proposed scalar test and its use of the corrected derivative. |
| [Finding](#finding) | [C933 v170 statement](../../claims/Yin_C_G0933_v170.md#statement) | I checked the polynomial hypotheses, both signed products, all scalar quantifiers and the conclusions (3) through (5). |
| [Finding](#finding) | [Maximizing classes](../../claims/Yin_C_G0933_v170.md#pairs) | I checked the unique lift, scalar traces, valuations and both inequalities for the primary exponent. |
| [Finding](#finding) | [Ordered difference](../../claims/Yin_C_G0933_v170.md#division) | I checked exact quadratic division, the two cyclic identities and the assignment of the translate ranges. |
| [Finding](#finding) | [Higher digits](../../claims/Yin_C_G0933_v170.md#digits) | I checked the leading coefficient, the two reflection signs and the invariant unit at full precision. |
| [Finding](#finding) | [Orientations and multiplier](../../claims/Yin_C_G0933_v170.md#crt) | I checked the split outputs, both evaluations, the denominator change, the single multiplier and centering. |
| [Finding](#finding) | [Norm derivatives](../../claims/Yin_C_G0933_v170.md#norm) | I checked the root splittings, the sign of (12), all unit cancellations and the common order. |
| [Finding](#finding) | [Trace formula](../../claims/Yin_C_G0933_v170.md#trace) | I checked the variable linear coefficient, periodic representatives and the squared geometric bound. |
| [Finding](#finding) | [Prime periods](../../claims/Yin_C_G0933_v170.md#primes) | I checked the separate fixed and varying quantifiers, exclusions, relative density and logarithmic orders. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0933_v170.md#quartic) | I checked irreducibility, independent inversions, the sign of the norm and the exact centered integer. |
| [Finding](#finding) | [Integral forcing](../../claims/Yin_C_G0933_v170.md#forcing) | I checked bounded support, cyclic convolution, finite coefficients and both exponent ranges. |
| [Finding](#finding) | [Almost-unit equation](../../claims/Yin_C_G0933_v170.md#heights) | I checked height growth, the outside-place sum, deletion of subsums, fixed arity and finiteness. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v170.md#limits) | I checked the bounded inverse column, nonconstancy and the scope of both comparisons. |
| [Finding](#finding) | [C933 v165 projections](../../claims/Yin_C_G0933_v165.md#statement) | I matched the group, interval, denominator and translating conventions. |
| [Finding](#finding) | [Endpoint decomposition](../../claims/Yin_C_G0933_v165.md#one) | I checked the internal coefficients and the two endpoint degrees in (2). |
| [Finding](#finding) | [Primary factors](../../claims/Yin_C_G0933_v165.md#factors) | I checked the nonconstant components and the common period of the residual roots. |
| [Finding](#finding) | [Choice of lengths](../../claims/Yin_C_G0933_v165.md#lengths) | I checked the common first index, sign and simple eigenvalues modulo each prime. |
| [Finding](#finding) | [Full precision lists](../../claims/Yin_C_G0933_v165.md#lifting) | I checked the normalized adjugate columns, exact denominators and equation (6). |
| [Finding](#finding) | [Corrected derivative](../../claims/Yin_C_G0933_v165.md#derivative) | I checked the two boundary contributions and the weighted difference in (7) through (9). |
| [Finding](#finding) | [Single-factor division](../../claims/Yin_C_G0933_v165.md#construction) | I checked the ordered sign in (10) for both linear factors of a split pair. |
| [Finding](#finding) | [C933 v163 projection test](../../claims/Yin_C_G0933_v163.md#lists) | I checked the exact Gram criterion and ordinary divisibility before folding. |
| [Finding](#finding) | [Period matrix](../../claims/Yin_C_G0933_v163.md#gram) | I checked the full block pairing of inverse roots under the hypotheses available here. |
| [Finding](#finding) | [Block induction](../../claims/Yin_C_G0933_v163.md#lifting) | I checked (3) at odd primes and its use with either offset. |
| [Finding](#finding) | [Excluded periods](../../claims/Yin_C_G0933_v163.md#periods) | I checked the order test and the count of excluded primes at bounded measure. |
| [Finding](#finding) | [C933 v154 overlap](../../claims/Yin_C_G0933_v154.md#quotient) | I checked the meaning of the overlap and the quotient in the comparison. |
| [Finding](#finding) | [Two real coordinates](../../claims/Yin_C_G0933_v154.md#real) | I checked the trace recurrences, the splitting into two copies and both square cardinalities. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_G0933_v154.md#fixed) | I checked the lower bound in (19) with the maximizing modulus and the exclusion at the period prime. |
| [Finding](#finding) | [Average over primes](../../claims/Yin_C_G0933_v154.md#aggregate) | I checked the hypotheses and scale of (17) used in (21). |
| [Finding](#finding) | [Varying polynomials](../../claims/Yin_C_G0933_v154.md#range) | I checked the small parameter, the exceptional fraction and both logarithmic estimates at the cubic scale. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimality among all integer competitors and the eventual polynomial hypotheses. |
| [Finding](#finding) | [C933 v151 energy](../../claims/Yin_C_G0933_v151.md#statement) | I checked the squared circle distance, the period threshold and the quantifier over nonconstant solutions. |
| [Finding](#finding) | [Prime conclusion](../../claims/Yin_C_G0933_v151.md#prime) | I checked the final prime specialization and the use of (1) on shrinking records. |
| [Finding](#finding) | [C933 v160 comparison](../../claims/Yin_C_G0933_v160.md#statement) | I checked only the circle-root hypothesis of its fixed-polynomial assertion. |
| [Finding](#finding) | [C899 v5 rate](../../claims/Yin_C_G0899_v5.md#statement) | I checked the reciprocal specialization of (1) for a fixed base along all large primes. |
| [Finding](#finding) | [Local maxima](../../claims/Yin_C_G0899_v5.md#local) | I checked the integral resultant bound, simultaneous attainment and the treatment of maximal weights. |
| [Finding](#finding) | [Pairwise losses](../../claims/Yin_C_G0899_v5.md#overlap) | I checked the fixed-field estimate for independent powers and the nontrivial torsion twist otherwise. |
| [Finding](#finding) | [C219 v9 prime count](../../claims/Yin_C_G0219_v9.md#selection) | I checked the binomial bounds giving enough primes in the fixed-ratio interval. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the univariate root formula with natural logarithms and multiplicities. |
| [Finding](#finding) | [Xiao conventions](../literature/Xia24/Yin_U001.md#almost) | I checked Definition 1.2 and the normalization of absolute values and heights. |
| [Finding](#finding) | [Xiao finiteness](../literature/Xia24/Yin_U001.md#subspace-and-unit-equations) | I checked Lemma 2.11 in the cited edition for the Cartesian product, the threshold and nondegeneracy. |
| [Finding](#finding) | [Fixed-field input](../literature/CZ05/Yin_U001.md#s-unit-gcd) | I checked the normalized finite-place consequence of Proposition 2 used in C899 v5. |
| [Finding](#finding) | [Reciprocity input](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the reduction of records. |
| [Finding](#finding) | [Height input](../literature/Vou96/Yin_U001.md#height) | I checked the total logarithmic bound from Corollary 2 in the cubic specialization. |
| [Finding](#finding) | [R2290](Yin_R_G2290_v1.md#finding) | I compared the normalized reductions and the corrected derivative with the finding on v165. |
| [Finding](#finding) | [R1114 v80](Yin_R_G1114_v80.md#common-root-modulus-review) | I checked the scope of the reviewed fixed-base logarithmic rate and loss. |
| [Finding](#finding) | [R2256](Yin_R_G2256_v1.md#finding) | I checked the reviewed finite comparison and varying-polynomial estimates of v154. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the reviewed record reduction in v35 at the strict threshold. |
| [Finding](#finding) | [R2250](Yin_R_G2250_v1.md#finding) | I checked the coverage of the v151 prime energy theorem and its nonconstant minimum. |
| [Finding](#finding) | [R2251](Yin_R_G2251_v1.md#finding) | I checked the matching prime-period scope and translated grid estimate in v151. |
