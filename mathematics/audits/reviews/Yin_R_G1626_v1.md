---
author: Yin
---

# Independent review of the finite least-squares test for a reflected root

<a id="finding"></a>
## Whole-proof finding

**I support adoption of (9), the sharpened form of (12), the divergence assertions and the sufficient criterion in [C0917 v86](../../claims/Yin_C_G0917_v86.md#statement) at their precise stated scopes.**
I found no missing mathematical premise or failed proof step for these assertions.
There is one qualification to the opening summary at line 12 and a source attribution follow-up below.
The construction of bounded witnesses and the unrestricted gap remain open.
This finding makes no adoption or Task decision.

At 2026-12-13T03:43 UTC I completed this review as a separate Codex agent for Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion or defense.
I examined lines 1–220 of the 12,687-byte working file, SHA-256 `F78D13FDA5B413E6D2648B4328384634C381BE6745BD7596B262F2A9C62AE7AC`.
I formed my findings from the argument and the requisite mathematical inputs before consulting their project reviews.
The checks below are mathematical inspection, with earlier evidence reused at the indicated scopes and no proof-assistant verification.

### What the comparison measures

Line 12 must be read with the additive errors of (12).
I would reject a uniform two-sided multiplicative comparison of \(\log\rho_{4r}\) with \(t\) alone over the full finite domain.
Take \(X=1-z,\ Y=1\) and let \(b\to\infty\).
Here \(r=1,\ M_-=0\) and \(t=b^{-1}\int\log^+|1-\zeta|\,d\nu(\zeta)>0\) tends to zero.
Both \(q\) and \(T_4(O)q\) have constant coefficient one, so \(\log\rho_4\ge\tfrac12\log2\).
This example is allowed for the finite estimates.
In the divergence application \(t\to\infty\) and \(M_-\) is bounded, so \(1/2-o(1)\le(\log\rho_N)/t\le1+o(1)\) for \(N\ge4r\).
The responsible author should qualify the summary accordingly.

The motivation in lines 10–11 can be seen with \(b=2,\ X=1+cz-z^2,\ Y=1-cz-z^2\) for a positive integer \(c\).
Writing \(a=(c+\sqrt{c^2+4})/2\) gives \(X=(1+az)(1-z/a)\) and \(Y=(1-az)(1+z/a)\).
The only possible common zero would be zero by \(X-Y=2cz\), and both constants are one.
Both reflections equal \(a(1-z^2/a^2)\).
Thus \(O=1\), while \(G\) has simple branching over the two interior divisor points and \([z]G=c\), giving \(J_N(G)\ge\sqrt{1+c^2}\) for \(N\ge2\) by its first column and the largest singular value.
Only a germ of the branching factor is required.
The [earlier square root](../../claims/Yin_C_G0858_v21.md#exterior-germ) explains the normalization in the origin section.
No theorem about a cover, Green function or capacity enters the proof.

### Divisors, constants and boundary values

The primitive gcd \(H\) over the integers can be signed so that \(H(0)=1\), since \(H(0)\) divides both constant terms.
Then \(X=HP,\ Y=HQ\) with both cofactors integral of constant one.
Coprimality over the rationals gives a polynomial Bézout identity over that field and hence coprimality over \(\mathbb C\).
The total measures are additive, with \(m(H),m(P),m(Q)\ge0\).
In particular \(M_-=m(Q)=m(Y)-m(H)\).

For an exterior occurrence the inner factor is \(-(\gamma/|\gamma|)(z-1/\gamma)/(1-z/\bar\gamma)\).
Its denominator vanishes only outside the closed disk and the factor has modulus one on the circle.
Reflection replaces \(1-\gamma z\) by \(|\gamma|(1-z/\bar\gamma)\).
The centered logarithmic mean gives \(B_D(0)=e^{-m(D)}\) and \(D^\#(0)=e^{m(D)}\), also for empty products.
Consequently
\[
 w(0)=e^{(m(Q)-m(P))/b},\qquad O(0)=e^{(m(P)-m(Q))/b},\qquad w(0)O(0)=1 .
\]
The nonzero radicands admit local logarithms at zero, and the specified center values fix the roots uniquely.
Each reflected linear factor admits the analytic log series in the open disk.
This proves the claimed zero-free continuation of \(O\) and the germ identity \(P/Q=BO^b\).
The common occurrences contribute the same \(B_H\) and \(H^\#\) in both entries and cancel exactly, even with repetitions.
The identity for \(u\) holds off the finite boundary divisor, with only integrable logarithmic singularities and no need for single-valued continuation of \(G\).

### The analytic estimates at every positive integer length

For \(|\beta|<1\) continuous harmonic reproduction applies directly to \(\log|1-\beta z|\).
For \(|\beta|=1\) the difference of the two squared moduli in line 111 is
\[
 |1-\lambda\beta\zeta|^2-\lambda|1-\beta\zeta|^2=(1-\lambda)^2.
\]
Thus for \(1/2\le\lambda<1\) the positive part of the logarithm is at most \(\log2\), and its negative part is at most \((-\log|1-\beta\zeta|)_++\tfrac12\log2\).
This gives the \(L^1\) limit.
At each fixed \(z\) the kernel is bounded by \((1+|z|)/(1-|z|)\), so the identity passes to that limit before taking the signed sum and dividing by \(b\).
This includes poles on the circle.
For the general analytic assertion in lines 98–142, the identity \(\log|O|=\mathcal P u\) in the disk is an explicit hypothesis.

The analytic kernel is \(1+2\sum_{n\ge1}(z/\zeta)^n\), locally uniformly convergent, and has the displayed Poisson real part.
The integral against \(u_+\) therefore defines the analytic exponent, and positivity gives \(|q_*|,|Oq_*|\le1\) and \(q_*(0)=e^{-t}\).
For either multiplier \(f\), monomial orthogonality at radius \(s<1\) gives
\[
 \sum_{j\ge0}|[z^j]\big(fp\big)|^2s^{2j}\le\sum_{j\ge0}|[z^j]p|^2s^{2j}.
\]
Monotone convergence on the left and the finite polynomial sum on the right give the contraction after truncation.
This argument needs no square integrability of \(O\) itself.
The trial polynomial \(q=[e^t q_*]_{<N}\) has constant term one and \(T_N(O)q=[e^t Oq_*]_{<N}\), so each norm is at most \(e^t\) by using \(p=1\).
The Gram matrix \(I+T_N(O)^*T_N(O)\succeq I\) ensures coercivity and strict convexity on the real affine space of complex coefficients with that constant term.
Hence the minimum exists uniquely, including \(N=1\), and \(\rho_N\le\sqrt2\,e^t\).

The \(j\)-th exterior power in singular bases has norm \(\prod_{i=1}^j s_i\).
Taking the maximum over \(j\) retains exactly the factors greater than one, with ties harmless, order zero contributing one and vanishing products allowed.
Submultiplicativity at each order gives the claimed subadditivity of \(\Lambda\).
For an invertible contraction all inverse singular values are at least one, so their log sum is \(-\log|\det E|\).
The map \(T_N\) preserves products and inverses of units by reduction modulo \(z^N\), with determinant the \(N\)-th power of the constant coefficient.
In particular \(T_N(q_*)\) has determinant \(e^{-Nt}\), while \(T_N(Oq_*)\) is contractive.
This gives (9) for \(O\), and the same construction for \(1/O\) with datum \(-u\) gives the other bound, each at most \(N\delta\).
No individual coefficient bound for \(O\) enters.

### Graph volume and the lower estimate

Row and column graphs have the same volume since the two Gram determinants are products of \(1+s_j^2\).
For \(s\ge0\), \(\max(1,s)^2\le1+s^2\le2\max(1,s)^2\), giving the two log bounds with total loss \(N(\log2)/2\).
Right multiplication of the column graph by \(T_N(q)\) has determinant cost \(|q(0)|^N=1\).
Column \(j\) of the product is the truncated \(j\)-fold shift of both members of \((q,T_N(O)q)\).
Truncation and then orthogonal projection away from earlier columns can only shorten it.
The product of residual lengths thus yields \(J_N(O)\le\rho_N(O)^N\).

For the [v77 corner](../../claims/Yin_C_G0917_v77.md#corner) put \(k=N-2r\ge0\).
A dependence of the \(2r\) padded columns gives \(aP+cQ=0\) with both multipliers of degree below \(r\).
Every solution is a multiple of \((Q,-P)\), and one of these entries has degree \(r\).
Thus the integral determinant has modulus at least one, including unequal degrees and a constant shorter entry.
In the last \(r\) rows of each half the first \(k\) columns vanish.
On the other columns the entries \(P_{r+i-j}=P_{(2r-1-j)-(r-1-i)}\) for \(0\le i<r,\ 0\le j<2r\) and their \(Q\) counterparts give the transpose of the padded matrix up to reversals.
Choosing any \(k\) other rows gives this determinant times the corresponding full column minor of untruncated multiplication on degrees below \(k\), up to sign.
Both outputs have degree below \(N-r\).
The sum of squares over these choices is the squared determinant modulus times the full squared volume of that multiplication by expansion in coordinate wedges.

For each shift \(j<k\), subtracting earlier columns ranges over the outputs on all monic \(f\) of degree \(j\).
By orthogonality the output norm satisfies
\[
 \|(Pf,Qf)\|_2=\left(\int |f|^2(|P|^2+|Q|^2)\,d\nu\right)^{1/2}
 \ \ge\ \exp(m(f)+h_2)\ \ge\ e^{h_2},
 \qquad h_2=\int\log\sqrt{|P|^2+|Q|^2}\,d\nu .
\]
The geometric mean bound and monicity apply also for \(j=0\) and after stripping any zero roots.
The product of distances contributes \(e^{kh_2}\), with empty minor and product one at \(N=2r>0\).
The stacked pair equals the column graph in order \((T_N(P/Q),I)\) times \(T_N(Q)\), whose determinant is one.
Since the pointwise log maximum is \(\log|Q|+b u_+\) almost everywhere, \(h_2\ge M_-+bt\).

Both \(B_P,B_Q\) are contractive in the disk by their individual factors, since \(|1-\bar a z|^2-|z-a|^2=(1-|a|^2)(1-|z|^2)\) for \(a=1/\gamma\).
The determinant of \(T_N(B_Q)\) is \(B_Q(0)^N=e^{-NM_-}\), so \(\Lambda(T_N(B_P)T_N(B_Q)^{-1})\le NM_-\).
Subadditivity applied to \(T_N(B)T_N(O)^b\) contributes at most \(NM_-+b\Lambda(T_N(O))\).
Thus the two bounds for \(\Lambda(T_N(P/Q))\) give
\[
 b\Lambda(T_N(O))\ \ge\ (N-2r)bt-2rM_{-}-\tfrac N2\log2 .
\]
Division by \(bN\) yields precisely the improved loss \((2rM_-/N+\tfrac12\log2)/b\).
As \(2r/N\le1\) and \(M_-\ge0\), this implies (12), with \(1-2r/N\ge1/2\) at \(N\ge4r\).
No arithmetic lower bound is used on the reflected pair, which can even have zero resultant as in the example above.
At \(r=0\) one has \(P=Q=1\) even if \(X=Y\) has high degree.
The empty Sylvester determinant is one, \(t=M_-=0,\ T_N(O)=I\), and the minimizing \(q=1\) gives \(\rho_N=\sqrt2,\ J_N=2^{N/2},\ \Lambda=0\) for every \(N\ge1\).

### The indispensable use of v41

Lines 83 and 182–184 retain \(G^b=X/Y,\ G(0)=1\) for the integral pair of constant one and all the hypotheses preceding [v41 (2)](../../claims/Yin_C_G0917_v41.md#statement).
Along the sequence of positive integers \(b\to\infty\), all coefficients of \(G\) must be integral, the two original measures must sum to at most one fixed \(M_0<(\log2)/8\), and a nontorsion divisor in \(\mathbb C^\times\) must survive reduction.
The common integer \(p\ge2\) may vary between inputs.
Each negative exterior occurrence must have its \(p\)-th power somewhere on the positive list before cancellation, with neither injectivity nor distinctness imposed.
The unsigned mass counts common factors twice.
The proof never assumes that cancellation preserves the specified power relation.

I checked how v41 obtains its conclusion at these hypotheses.
A bounded subsequence of \(m(X-Y)/b\) supplies the fixed cost bound there.
The surviving divisor forces infinitely many occupied Euler exponents by the [integral recursion](../../claims/Yin_C_G0917_v22.md#euler).
In [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) the deletion \(k_0\) is independent of the tested rank.
At \(n=n_{k_0+1}\) an empty retained list would bound the absolute mass of \(k_0+1\) occupied entries by \(k_0\).
Thus some \(nu_j\ge(\log b)/10\), giving \(D=n/\log b\ge1/(10M_0)>1\) for a positive bound chosen within the strict window, since \(10\log2/8<1\).
By [v29 (18)](../../claims/Yin_C_G0917_v29.md#ranks) every fixed \(T>k_0\) has \(0\le n_T-n\le C_TD\) eventually, since \(n_T\le2n\) eventually for that \(T\).
The fixed count satisfies [v28 (2)](../../claims/Yin_C_G0917_v28.md#statement), so (3) and (6) there give bounded mass through \(n\) and interpolation through \(2n\).
Subtracting the reflected measure from the bounded sum of [harmonic columns](../../claims/Yin_C_G0147_v130.md#coordinates) interpolates the signed exterior data through \(n\).

In [v41 (7)–(9)](../../claims/Yin_C_G0917_v41.md#witness) the horizon \(h=\lfloor\sqrt{nD}\rfloor\) is \(o(n)\) with \(h/D\to\infty\).
Subtracting earlier harmonics leaves exactly the translated integers through \(n+h-1<2n\).
The [two Poisson modulations](../../claims/Yin_C_G0917_v26.md#test) cost at most \(2M_0 b^{\alpha_0(1+h/n)-1}=o(1)\) for the discarded terms at any fixed \(0<\alpha_0<1\).
The negative logarithmic derivative \(-zD_j'/D_j\) has coefficient \(\gamma_j^l-\bar\gamma_j^{-l}\) at \(l>0\) and zero constant.
The shift by \(z^{-n}\) is therefore regular and yields the weight \(1+j/n\) on \(e_{n+j}\) for \(0\le j<h\).
Conjugation preserves reality, the [cutoff kernel](../../claims/Yin_C_G0917_v25.md#interpolation) has bounded integral norm, and each [boundary logarithmic derivative](../../claims/Yin_C_G0917_v29.md#derivative) has absolute mean one.
At cutoff \(1/2\) there are at most \(2M_0D\) factors, the center modulus is at least \(e^{-M_0}\), the numerator has bounded \(H^1\) norm and the actual pole mass is at most \(M_0\).

For a rectangle of real parts in \([v_-,v_+]\subset(0,\infty)\) and imaginary parts bounded by \(T_0\), the aperture in turns can be any positive number at least \(T_0/(2\pi v_-)\).
The threshold for [v34 (2)](../../claims/Yin_C_G0917_v34.md#statement) is \(L=v_-n/R\).
On every subsequence with \(1\le R=o(D)\) the ratio \(L/\log b\to\infty\), and at \(R=D\) it equals \(v_-\), sufficient when \(v_->1\).
The angular bound tends to zero uniformly in the common power.
For \(v_+<1\), replacing the cutoff by \(v_+<\alpha_0<1\) excludes poles there and preserves the same integer list and horizon.
This is the permitted replacement in [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement).
Its bound \(L_*\) is independent of every fixed interval multiple \(C\).
Taking \(T>k_0+L_*\) first and then \(C>1+C_T\) contradicts the \(T-k_0\) occupied orders in that interval.
This verifies the application without a simultaneous threshold for unbounded ranks or an assumption of a positive gap.

The surviving divisor implies \(r\ge1,\ X-Y\ne0\).
Although \(X-Y\) vanishes at zero, removing just the factor \(z^{\operatorname{ord}_0(X-Y)}\) preserves the boundary modulus and retains the first nonzero coefficient.
Using the original \(Y\) gives
\[
 t\ \ge\ m(X-Y)/b-(m(Y)+\log2)/b
\]
by integrating \(|X-Y|\le2\max(|X|,|Y|)\).
It is v41 (2) that forces the right side to infinity.
The inequality alone gives no lower bound for the difference from a large \(t\).
Since \(0\le M_-\le m(Y)\le M_0\), (12) forces all three quantities \(\Lambda/N,\ (\log J_N)/N,\ \log\rho_N\) for the reflected germ to diverge for **every** varying choice \(N\ge4r\).
There is no use of v41 in the finite inequalities.

### Dyadic specialization and the original question

For any fixed \(0<u_0<(\log2)/48\) and any sequence in lines 196–202, \(b=2^k\to\infty\).
Eventually the preceding dyadic power fails the crossing, so \(u_0\le b\mu<2u_0\) and \(3b\mu<6u_0<(\log2)/8\).
Symmetry gives integral \(F_j\) of constant one, and summing \(\log^+|\beta^j|\) on the full list gives \(j\mu\) even at collisions.
The [congruence in v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) uses the companion matrix at exponent parameter \(k+1\) for the prime two and coefficient reversal.
Thus \(F_{2b}\equiv F_b\bmod 2^{k+1}\).
Division by a constant-one series preserves this congruence to one for the ratio in either orientation.
For \(k\ge1\) and \(1+2^{k+1}Z\) with \(Z\in z\mathbb Z[[z]]\), the binomial coefficient multiplier at order \(l\ge1\) has valuation
\[
 v_2\left(2^{(k+1)l}\binom{1/b}{l}\right)=l-v_2(l!)\ge1
\]
since every \(1-ib\) is odd for \(k\ge1\) and \(\sum_{j\ge1}\lfloor l/2^j\rfloor<l\).
Each coefficient involves finitely many terms, and at odd primes the recursion divides by the unit \(b\).
The unique rational root with constant one is integral, as is its inverse.
When \(b=1\) no extraction is needed.
Multiplication by \(A/D\) gives the correct root for \(X/Y\).

The cyclotomic products contribute zero measure and no exterior bases.
The original measures are \(2b\mu,b\mu\), and the square \(\beta^{2b}\) of every negative exterior occurrence \(\beta^b\) occurs on the positive list.
A constant-one torsion quotient would have zero mean logarithm, contradicting the difference \(b\mu>0\).
All hypotheses thus hold uniformly with \(M_0=6u_0\), as in [v41's application](../../claims/Yin_C_G0917_v41.md#applications).
The correction degrees count in \(b\deg A+\deg F_{2b}\) and \(b\deg D+\deg F_b\) before subtracting the common degree and taking the maximum.
The choices may vary without bound.
For each of the three infima the choice set is nonempty, and a bounded subsequence allows choices within one of each infimum.
Their newly computed \(O,r,N=4r\) contradict the preceding divergence, separately for each quantity.
No attainment or common minimizing pair is required.

Failure of the full gap would supply \(0<m(f)\to0\) for nonzero integral polynomials.
Below \(\log2\), the absolute leading and lowest nonzero coefficients are positive integers bounded by \(e^{m(f)}<2\).
Removing a power of \(z\) and fixing the sign leaves a monic polynomial with unit constant term.
Its monic irreducible factors are unit minima of nonnegative total measure, and some factor has positive measure at most \(m(f)\), hence is nontorsion.
This also handles content, reducible inputs and unrestricted multiplicities.
Thus a bound on \(\rho_{4r}\) for some corrections along a subsequence of every shrinking family at one such fixed \(u_0\) would yield the gap.
The [v25 reduction](../../claims/Yin_C_G0917_v25.md#dyadic) needs only its first unit step here.
Neither degree preservation, reciprocity, a rotated comparison nor an exterior signature condition is required.
No bounded choices are constructed and there is no completion finding.

### Evidence and source completeness

I compared the following fixed decisions and their selected findings with the mathematical passages.

- The proof through line 240 of [v41](../../claims/Yin_C_G0917_v41.md#decision-fixed-positive-window) matches the 13,546-byte input of [R1563](Yin_R_G1563_v1.md#finding).
  I reuse that independent review for the underlying fixed-rank, angular and meromorphic results at its explicit bindings, including the source limits there.
  I checked the v41 argument and its interfaces above without repeating every upstream proof.
- The first 35,016 bytes of [v25](../../claims/Yin_C_G0917_v25.md#decision-integral-determinant) match [R1544](Yin_R_G1544_v1.md#finding).
  I checked the needed full-power and unit arguments directly, including the [congruence](../../claims/Yin_C_G0911_v1.md#digits), [matrix proof](../../claims/Yin_C_G0345_v206.md#congruence) and [root test](../../claims/Yin_C_G0858_v4.md#root-test).
  The theorem of Mazur and Petrenko in [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) applies to the integral companion matrix.
  The witness-one specialization of Pomerat and Straub, PS24 v1, Theorem 1.1 and Proposition 1.2, pp. 1–2, has the source check in [R1497](Yin_R_G1497_v1.md#finding).
  For the local proof reduce each exterior power matrix to nonnegative residues modulo \(2^{k+1}\) and count based closed walks of length \(2^{k+1}\).
  All walks other than doubled walks have full orbit length under rotation, giving the trace congruence and hence every signed characteristic coefficient.
  The local root calculation above suffices independently of the general extraction theorem.
- The [selected v77 decision](../../claims/Yin_C_G0917_v77.md#decision-finite-taylor-volumes) records clarifications after [R1607](Yin_R_G1607_v1.md#finding).
  I checked the actual file, SHA-256 `A03EBC05B0CAE63DB2E6B419E3FE6F7756AED7BFF254C1865CF555E2B195FE4D`, also inspected in [R1609](Yin_R_G1609_v1.md#finding).
  The relevant full column minors and degree endpoints are justified above.
  The spectral upper bound and the scalar denominator theorem in v77 supply no premise here.

For the direct external inputs I checked the following passages against the retained editions and their stated applications.
I accept [ABR01, pp. 12–15, (1.15)–(1.16), 1.17, 1.20 and 1.21](../literature/ABR01/readme.md#selected-poisson-attribution) in real dimension two for positive unit mass and continuous harmonic reproduction.
I accept [Hay59, Part I, §1.2, p. 4, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) at a nonzero center value including boundary zeros, with the sign given by the centered formula.
The [Den09 v1, §1, p. 1](../literature/Den09/Yin_U001.md#mahler-measure) convention is total logarithmic measure against Haar probability.
Its normalized-height sentence is unused.
[Par88, p. 15, Definition 2.2 and Lemma 2.3](../literature/Par88/Yin_U001.md#hardy-spaces) agree with the locally proved coefficient estimate.
The [v85 convention](../../claims/Yin_C_G0917_v85.md#singular-sums) supplies \(\Lambda\) only.
The definition of \(J_N\) in v86 agrees with [C0858 v21](../../claims/Yin_C_G0858_v21.md#coefficient-volume) and the graph in v77.

**Attribution follow-up.**
These checked references supply primary locators missing from v86 for the indicated steps.

- For lines 26–27 and 217–218 I checked [Hun74, III.6.11–14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) on primitive products, irreducibility over the fraction field and unique factorization over \(\mathbb Z\).
- For lines 130–132 the square singular products are [Tro22, §2.5, Proposition 2.36, p. 18](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf#page=31), checked in [R1615](Yin_R_G1615_v1.md#review-correspondence-and-source-completeness).
  The fixed-order product inequality is Horn's inequality, KT18 v2, §6.1, Theorem 6.1, p. 30.
  At line 154 the column Gram matrix is positive definite since the stacked matrix has invertible top block \(T_N(q)\).
  Hadamard's inequality for this Gram matrix is the diagonal bound in Nay18 v2, §1, Theorem 1.1, pp. 1–2.
  I used the [two source locators in v83](../../claims/Yin_C_G0917_v83.md#matrix-sums) and [R1622's statement checks](Yin_R_G1622_v1.md#finding).
  The exterior bases and successive orthogonal projections give the local proofs.

No change to an established mathematical premise is needed.
The fixed candidate has no selected assessment.
A decision covering the criterion should record v41 (2) as a logical dependency alongside the v77 lower estimate and the full-power arithmetic of v25, with the disk and polynomial mean inputs at the scopes above.
The conventions, motivation and attribution references do not impose further hypotheses.
I checked the external statements and their applicability at the indicated depth without a full review of source proofs or any priority judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v86 statement](../../claims/Yin_C_G0917_v86.md#statement) | Entire finite comparison and sharpened loss, every length and degree case, and the sequence assertion with the full v41 hypotheses. Line 12 is qualified above. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Multiplicities, inner factors, both center constants, cancellations, continuation and boundary logarithms. |
| [Finding](#finding) | [v86 least squares](../../claims/Yin_C_G0917_v86.md#least-squares) | Objective, affine constraint, unique minimum, (12), all endpoints and the general divergence assertion. |
| [Finding](#finding) | [v86 origin](../../claims/Yin_C_G0917_v86.md#origin) | Mathematical provenance and distinction between motivation and logical inputs. |
| [Finding](#finding) | [v86 analytic proof](../../claims/Yin_C_G0917_v86.md#outer) | General Poisson hypothesis, singular factors, both contractions, upper bound and both parts of (9). |
| [Finding](#finding) | [v86 comparison proof](../../claims/Yin_C_G0917_v86.md#comparison) | Graphs, column shifts, integral determinant, inverse cost and all constants in (12). |
| [Finding](#finding) | [v86 criterion](../../claims/Yin_C_G0917_v86.md#criterion) | All sequence and power quantifiers, original and reduced lists, first crossing, the three infima, gap implication and open witness problem. |
| [Finding](#finding) | [v86 title](../../claims/Yin_C_G0917_v86.md#a-finite-least-squares-test-after-removing-the-exterior-branches-of-a-formal-root) | Entire fixed proof, with the finite test applied to the reflected germ. |
| [Finding](#finding) | [v86 introductory section](../../claims/Yin_C_G0917_v86.md#comparison-with-the-positive-boundary-logarithm) | Scope of detection, graph conventions, germ normalization and integral reduction. |
| [Finding](#finding) | [v86 scope](../../claims/Yin_C_G0917_v86.md#origin-and-scope) | Role of the square-root construction and absence of a capacity hypothesis. |
| [Finding](#finding) | [v86 multiplier section](../../claims/Yin_C_G0917_v86.md#two-contractive-multipliers) | Lines 98–142 including the singular boundary limit and all exterior orders. |
| [Finding](#finding) | [v86 determinant section](../../claims/Yin_C_G0917_v86.md#from-the-rational-determinant-to-one-polynomial) | Lines 147–177 including the empty determinant and the quantitative transfer. |
| [Finding](#finding) | [v86 application section](../../claims/Yin_C_G0917_v86.md#the-finite-test-for-unrotated-powers) | Lines 182–220 including the original difference, unbounded corrections and the direction of sufficiency. |
| [Finding](#finding) | [v77 volumes](../../claims/Yin_C_G0917_v77.md#statement) | Taylor section, stacked volume, padded determinant and lower half of (1). |
| [Finding](#finding) | [v77 corner](../../claims/Yin_C_G0917_v77.md#corner) | Coprimality, reversed indices, full column minors and untruncated monic distances. |
| [Finding](#finding) | [v77 singular values](../../claims/Yin_C_G0917_v77.md#singular) | Exterior norm computation in singular bases only. |
| [Finding](#finding) | [v85 convention](../../claims/Yin_C_G0917_v85.md#singular-sums) | Definition of the sum of positive log singular values. |
| [Finding](#finding) | [C0858 v21 exterior germ](../../claims/Yin_C_G0858_v21.md#exterior-germ) | Analogy of normalized factors only. |
| [Finding](#finding) | [C0858 v21 row graph](../../claims/Yin_C_G0858_v21.md#coefficient-volume) | Equality of the two graph determinant conventions. |
| [Finding](#finding) | [v41 statement](../../claims/Yin_C_G0917_v41.md#statement) | (1)–(4) with the full signed occurrence condition and strict window. |
| [Finding](#finding) | [v41 starting order](../../claims/Yin_C_G0917_v41.md#indices) | Fixed-rank spacing and both interpolation lengths. |
| [Finding](#finding) | [v41 witness](../../claims/Yin_C_G0917_v41.md#witness) | (7)–(9), weights, Taylor agreement, pole mass and analytic bounds. |
| [Finding](#finding) | [v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Subsequence scales, replacement witnesses and order of choices in the contradiction. |
| [Finding](#finding) | [v41 application](../../claims/Yin_C_G0917_v41.md#applications) | Unrotated full powers at two, torsion corrections, measures and first crossing. |
| [Finding](#finding) | [v25 powers](../../claims/Yin_C_G0917_v25.md#mixed) | (16) with full multiplicities and integral root in the needed orientation. |
| [Finding](#finding) | [v25 reduction](../../claims/Yin_C_G0917_v25.md#dyadic) | Unit reduction and dyadic convention only. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | (3) and unit factor selection before any norm descent. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence, including the prime two. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one and the valuation for dyadic extraction. |
| [Finding](#finding) | [v22 Euler products](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion used in v41. |
| [Finding](#finding) | [v29 deletion](../../claims/Yin_C_G0917_v29.md#bounds) | First part of (A) at fixed rank and nonempty retained list. |
| [Finding](#finding) | [v29 rank ratios](../../claims/Yin_C_G0917_v29.md#ranks) | (18) converted to additive spacing. |
| [Finding](#finding) | [v28 fixed count](../../claims/Yin_C_G0917_v28.md#statement) | (2) and the mass bound from (3). |
| [Finding](#finding) | [v28 interpolation](../../claims/Yin_C_G0917_v28.md#reflection) | Real even measure in (6) at twice the endpoint. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Positive Fourier coefficients of the harmonic columns. |
| [Finding](#finding) | [v26 modulations](../../claims/Yin_C_G0917_v26.md#test) | (8) and integrated variation for the omitted terms. |
| [Finding](#finding) | [v25 cutoff](../../claims/Yin_C_G0917_v25.md#interpolation) | Continuous compact cutoff with derivative of bounded variation only. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Single factor and its boundary mean. |
| [Finding](#finding) | [v34 arcs](../../claims/Yin_C_G0917_v34.md#statement) | (1)–(2) for the signed interpolation and the required apertures. |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | Inputs of (4), fixed rectangles, pole threshold and uniformity in the interval multiple. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability convention and total measure with multiplicity. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including boundary zeros. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, unit mass and continuous harmonic reproduction. |
| [Finding](#finding) | [Par88](../literature/Par88/Yin_U001.md#hardy-spaces) | Coefficient and radial norm convention. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14 for primitive integral factorization and passage to the fraction field. |
| [Finding](#finding) | [MP10](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii) on the integral companion matrix. |
| [Finding](#finding) | [v83 matrix references](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Identification of the fixed-order product inequality and the positive definite Gram bound. |
| [Finding](#finding) | [Yin's polynomial question](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison to the unrestricted polynomial objective only. |
| [Finding](#finding) | [Full gap](../../tasks/Yin_T_G0002_v1.md#contract) | Scope and direction of the conditional implication, without completion review. |
