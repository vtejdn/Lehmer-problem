---
author: Yin
---

# Independent review of the comparison over all positive exponents in C147 v279

## Finding

At 2026-12-20T22:45 UTC I found both theorems of [C147 v279](../../claims/Yin_C_G0147_v279.md#statement) supported under their stated hypotheses.
I found no mathematical gap or unresolved input in the uniform optimum, the stability assertion, their three variants or the arithmetic comparison.
Even with input-dependent choices, the supremum of this particular score differs from \(K(r)\) by \(o(1)\).

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working file before any later decision, with SHA-256 `85A2429DE76D10E980F2CAF6EB565C4D675107526C3C17C2B607DB79FC6BDE16`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial mathematical findings from the candidate and the necessary proof bodies before reading prior assessments or review findings.
I then compared the source records, selected decisions, review relationships and exact bindings with the uses below.

### Prime example and removal of large exponents

Both the numerator and the denominator of (1) are homogeneous of degree two in the weights.
For \(r>0\), \(\theta\) ranges up to \(\pi/2\), and \(\theta-\sin\theta\cos\theta\sim 2\theta^3/3\) as \(\theta\downarrow0\).
Thus \(\theta/\omega\to(2/3)^{2/3}\) and \(2rg/\omega^2\to K(0)\).
The sine divided by its argument tends to one uniformly over the shrinking range of angles, giving joint continuity of the profiles at \(r=0\).
Consequently \(K\) has a positive minimum and the profiles have a common bound and compact support.

For fixed \(t>0\), \(\beta^2\pi(tZ)\to gt\) since \(\beta^2Z=L\) and \(\log(tZ)/L\to2/3\).
A single endpoint costs at most \(\beta^2\), and \([0,h]\) has limiting mass \(gh\).
Step approximation on bounded intervals and rectangles gives the prime and product limits, with \(l\) bounded on the atoms and tending uniformly to \(1/g\) away from zero.
On any subsequence with \(r\to r_0\) the sampled prime quotient therefore tends to v277 (11) at \(f_{r_0}\), which equals \(K(r_0)\).
For \(b\) the prime count gives \(\sum b_p=O(\beta^{-1})\), \(\sum p b_p=O(Z/\beta)=O(L/\mu)\) and \(1\le\|b\|_2^2=O(1)\).
Distinct primes give no edges between them, and all edges starting at one have valuation factor one.
The cost involving one and the diagonal logarithms are each \(O(L)=o(M)\) before division, giving the uniform lower bound for all four scores.

With \(\sum a_n^2=1\), we have \(C\ge1\) and \(a_m\le1\).
The identity \(\sum_{p^k\mid n,\ k\ge1}\log p=\log n\) and \(v_p(n)\le\log n/\log 2\) give \(U_n\ll(\log n)^2\) for \(n\ge2\).
For \(n>\beta^{-6}=\mu^{-2}\) the ratio \((\log n)^2/n\) is \(O(\mu^2L^2)=o(\mu)\).
Thus half the cost with first index \(n\) covers the positive terms assigned to that larger endpoint, since \(B_r(n,m)\ge\max(n,m)\).
These charges use distinct ordered rows.

For \(n\le\beta^{-6}\) each fixed \(p,k\) gives a sum of products at most one by injectivity of \(m\mapsto mp^k\) and Cauchy–Schwarz.
There are \(O(L)\) powers per prime and \((1+v_p(m))\log p\le\log(mp^k)\le2L\).
The primes \(p\le\beta^{-1/2}\) therefore cost \(O(\beta^{-1/2}L^2)=o(M)\) in the upper bound, and the diagonal costs at most \(2L\).
For \(p>\beta^{-1/2}\) the exponent in \(n\) is at most 12, so the remaining \(U_n\) is at most \(12\log n\).
For fixed \(0<\kappa<\tfrac12\min K\), a score at least \(\kappa\) now forces \(C\ge c_0/\beta\) with an absolute \(c_0>0\).
For \(n>RZ\) this gives \(\mu nC>c_0RL\), sufficient with fixed large \(R\) to absorb the remaining positive terms there.
No cost with both indices at most \(Y=RZ\) has been spent, and no bound on the initial support was needed.

### Reduction to disjoint sets of indices

In (5), Cauchy–Schwarz at each \(n\) uses \(\log p\) as weight and costs at most \(\log Y\).
On reversing the summation, \(1+v_p(m)\ll1+\log m\) and \(\sum_{p^k\le X}\log p=\psi(X)\ll X\) give an upper bound \(O(Y\log Y\,\eta_J^2)\) for the squared norm.
Terms with \(m>Y\) are empty.
Since \(Y\log Y=O_R(M^2)\), pairing with \(a\) gives \(O_R(\eta_J M)\), with constant independent of \(J\).
For each fixed \(m\le J\), the \(O(\sqrt Y\log Y)\) proper prime powers have distinct larger endpoints and coefficients at most \(\log Y\).
Their total contribution over these \(m\) is \(O_J(Y^{1/4}(\log Y)^{3/2})=o_J(M)\).

For fixed \(J\) and small enough \(\mu\), every remaining prime exceeds \(J\).
It cannot divide any smaller endpoint, so \(mp=m'p'\) forces \(p=p'\) and \(m=m'\), and all such products exceed \(J\).
This gives disjoint sets \(\mathcal I_m\) with \(\sum_{m\le J}q_m\le1\).
Keeping the ordered costs between \(mp,mq\) in the same set, including \(p=q\), gives an upper bound since the discarded costs are nonnegative.
When \(a_m>0\), division of the weights at \(mp\) by \(a_m\) makes the group contribution after division by \(M\) exactly
\[
 q_m\,m^{-1/3}(1-\log m/L)\,
 \mathcal S_{m\mu,r}\big((a_{mp}/a_m)_p\big),
\]
where the prime vector is zero off the retained pairs.
This uses \(B_r(mp,mq)=mB_r(p,q)\), and \(m\mu\) lies in the analytic domain of v277 eventually for every \(m\le J\).
For \(a_m=0\) only a nonpositive contribution remains.
The uniform prime estimate and \(m^{-1/3}\le2^{-1/3}\) for \(m\ge2\) give (6), with the fixed-\(J\) errors uniform over all vectors under consideration.
Taking \(\mu\downarrow0\) first and then \(J\to\infty\) proves the upper bound, since scores below \(\kappa\) already satisfy it.
The same limits force \(q_1\to1\) at near equality because \(K(r)(1-2^{-1/3})\) is bounded away from zero and \(\mathcal I_1\) is independent of \(J\).

### Stability for near equality

Keeping the first group's actual contribution \(G_1\) after division by \(M\) leaves an upper bound \(O(1-q_1)+O(\eta_J)+o_J(1)\) for the rest.
Together with \(G_1\le q_1(K(r)+o(1))\), this gives \(G_1=K(r)+o(1)\) in the same order of limits.
The scaling \(a_p=\beta f(p/Z)\) on retained primes gives \(\beta L/M=\beta^2\) in the linear term and \(\mu\beta^2 Z/M=\beta^4\) in the quadratic term, yielding exactly (7).
Bounded mass, bounded \(l\) on the atoms and \(\int f^2\,d\nu\le1\) give \(G_1\le O_R(a_1)\), so \(a_1\) is bounded away from zero.

For \(F=f/a_1\) one has \(\Phi(F)=(G_1-K_\mu q_1)/a_1^2=o(1)\).
The maximum inequality applies to every nonnegative vector on these finitely many atoms, including any previously omitted primes.
Writing \(V=H_0-F\), the integrand \((l-TF-K_\mu F)V\) equals \(K_\mu V^2\) where \(l\ge TF\) and exceeds or equals it elsewhere since there \(V=-F\).
Symmetry and \(0\le B_r\le2R\) on the square give
\[
 \Phi(F+\epsilon V)-\Phi(F)
 \ \ge\ \big[2\epsilon K_\mu-\epsilon^2(K_\mu+2R\nu([0,R]))\big]
           \int V^2\,d\nu .
\]
A fixed sufficiently small \(\epsilon\in(0,1)\) preserves nonnegativity and makes the bracket uniformly positive.
Thus \(\|F-H_0\|_{L^2(\nu)}\to0\) without any assumption that \(F\) is a maximizer.

The choice of \(R\) is consistent because \(G_1\le4a_1^2\int F\,d\nu\le4\int F\,d\nu\) eventually for each fixed \(R\).
This gives an absolute positive lower bound for \(\int F\,d\nu\), so \(TF(z)\ge z\int F\,d\nu\) forces \(H_0=0\) near the right endpoint for sufficiently large fixed \(R\).
On \(0<z\le R\) the positive part bounds \(H_0\) uniformly, and on \([h,R]\) its Lipschitz constant is at most \((1/(hL)+\int F\,d\nu)/K_\mu\) for \(h>0\).
Along any subsequence with \(r\to r_0\) these bounds give a further locally uniform limit away from zero.
The uniform error in replacing \(TF\) by \(TH_0\) is at most \(2R\sqrt{\nu([0,R])}\|F-H_0\|_{L^2(\nu)}\).
For \(H_0\) the contributions from \([0,h]\) in the prime sums, or either such strip in the double sum, are \(O_R(h)\) in upper limit.
This proves the displayed limit equation for positive \(z\) and continuous extension at zero, without uniform convergence of \(l\) there.

The bounded norms and kernel also give \(\Phi(H_0)=o(1)\).
The limiting linear and quadratic terms have factors \(2\) and \(g^2\), respectively, and the denominator is \(1+g\int F_*^2\).
Hence the continuous extension by zero past \(R\) attains v277 (11).
I checked the uniqueness used here in the continuous nonnegative compactly supported class.
Combining the score identity with the variational equation integrated against the maximizer gives \(\int F_*=K(r_0)\), and monotonicity of the kernel gives a single positive interval.
Differentiation of the minimum integral gives \(K(r_0)F_*'(z)=-gK(r_0)+2r_0g\int_z^\infty F_*(u)\,du\) in the positive interval.
The slopes at its ends are \(-g(1-2r_0)\) and \(-g\).
For \(r_0>0\) the phase of the sine solution at the left endpoint lies in \((0,\pi/2]\), fixed by its cosine \(1-2r_0\), and the equation at zero gives \(\omega^3=g^3(\theta-\sin\theta\cos\theta)\).
At \(r_0=0\) the linear solution has support length cubed \(4/9\).
This identifies every such limit as \(f_{r_0}\).

The same small-interval bound and joint continuity now yield \(\int (F-f_r)^2\,d\nu\to0\) along the original sequence.
This controls the discrepancy on retained primes and the omitted sample on small primes, while all weights outside \(\mathcal I_1\) have squared mass \(1-q_1=o(1)\).
Thus \(\|a-a_1b\|_2\to0\), and the reverse triangle inequality gives \(a_1\|b\|_2\to1\), proving (3).
At \(r=0\), \(g\int f_0^2=g^3(4/9)/3=1/2\), so \(a_1^2\to2/3\).
Each weakened score is at most the full score pointwise by nonnegativity and has the same asymptotic lower example, so every near-maximizer for it also satisfies the full stability conclusion.

### Arithmetic comparison

The unit norm makes \(\sum_i\lambda_i=0\), so the total natural logarithmic measure is the mass of each sign.
Here \(\mu>0\) is explicit, and the argument in v272 also rules out zero by the finite set of monic power polynomials with bounded integral coefficients.
The diagonal contributes \(2\mu\) to \(2d\mu D\) and each strict-sign row at most \(\mu\), giving \(1/d\le D\le1/2\).
A rational unit would be torsion.
Full power degree gives simple complete lists of \(d\) conjugates and \(m(P_n)=n\mu\), so the irreducible polynomials at distinct exponents are coprime.
The monic resultant product is a nonzero integer since it is the norm of an integral value.
For C231 (1)–(3) the integral matrix changing to the powers of \(\alpha^n\) has determinant the ratio of the two Vandermonde determinants.
It is nonzero by full degree, so the absolute polynomial discriminant acquires the square of a positive integer index.

For \(n=mp^k\) write \(m=up^\ell\) with \(p\nmid u\).
The unit \(\alpha^u\) is nontorsion and its entire \(p\)-power tower has degree \(d\).
In v252 a residue of multiplicity \(b\) has initial depth at least \(1/b\) by the unique least term test after translation by its unramified representative.
The binomial iteration gives \(bH_\ell(b)=\min_{0\le j\le\ell}(p^j+b(\ell-j))\ge\ell+1\).
Frobenius transport preserves the depth multiset over conjugate residues, so the \(b^2\) matching pairs between levels \(\ell,\ell+k\) each contribute at least \(H_\ell(b)\) in valuation.
Summation gives \(v_p(\operatorname{Res}(P_m,P_n))\ge d(\ell+1)\), including at two and at ramified primes, with no restriction on \(k\ge1\).
The absolute nonzero integer resultant is therefore at least \(p^{d(\ell+1)}\), yielding \((\ell+1)\log p\) after taking the logarithm and dividing by \(d\), with no extra factor \(k\).

For the finite set of positive weights at depths \(nv\), the absolute series in v272 (3) is bounded by \((dC)^2\sum_{k\ge1}e^{-2kv}/k\).
The product and integral terms in v272 (7) give squared moduli, including when a logarithmic radius vanishes.
Neither primality of a label nor a positive weight at one is needed for this calculation.
For distinct labels write \(t=e^{-(s_A+s_B)}\) and use the relative complex number \(z\) in v272.
The identity \(\lvert1-tz\rvert^2-t\lvert1-z\rvert^2=(1-t)(1-t\lvert z\rvert^2)\ge0\) gives the upper bound on the negative logarithm with half the sum of depths, the larger logarithmic radius and the negative log distance.
All such distances are positive by simplicity and coprimality.

Put \(N=\sum_n a_n^2>0\).
After division by \(d\), the full depth cost is \(dvCH\), and the diagonal kernel costs at most \(N\log(2/v)-\sum_n a_n^2\log n\) since \(1-e^{-2s}\ge s/2\) for \(0<s\le1\).
The diagonal of the maxima sums to zero by the norm identity.
Using \(\max(x,y)=x^++y^+-J(x,y)\) and \(J(nx,my)\ge\min(n,m)J(x,y)\) bounds the full maximum sum on this scale by \(\mu\sum_{n,m}a_na_m B_r(n,m)\) for every \(0\le r\le D\).
The ordered log distances within an exponent give the log absolute discriminant, and between two exponents both orders give twice the log absolute resultant.
Their weighted sum on the same scale is therefore at least \(N(\log d-\delta)+2E(a)\).
Combining with energy nonnegativity and dividing by \(N\) yields (4), also for a single positive weight or \(a_1=0\).

Since \(CH\ge N\), the combined subtraction is at least \(\log(2/u)+u\) for \(u=dv>0\), minimized at \(u=1\) with value \(1+\log 2\).
For \(b\) and \(v=\mu/(dL)\) the largest depth is at most \(\max(v,R\beta/d)\) and hence admissible eventually.
The two costs are \(L+\log(2L)\) and \(O(1/\beta)\), both \(o(M)\) uniformly.
This verifies asymptotic attainment on the right of (4) along any such inputs.

### Source coverage and limits

I found the recorded sources adequate for the uses below.
I used Kedlaya's Theorem 4 at statement depth with \(q=a=1\) and error exponent two, enlarging the bound for \(\psi\) on bounded intervals.
The resultant source supplies the product convention, with integrality following here from monicity and integral coefficients.
I used the recorded local algebra statements at their specified depth and did not re-audit original literature proofs.
The pre-assessment proof bodies of v252, v272, v274 and v277 through their final line endings match the hashes in R2072, R2098, R2096 and R2101, respectively.
The sharpness issue recorded for C232 v1 concerns a bound unused here.
Only its convention of counting one \(\log p\) per increasing pair was compared.

The optimum concerns the guaranteed terms retained in (1).
It does not bound the omitted valuations, order indices, other resultants or angular energy from above, or show arithmetic sharpness for genuine units.
This key-step review supplies neither alternative for all nonzero integer polynomials and gives no full-chain review, Claim adoption or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, unrestricted alternatives and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the resumed question about powers. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, leading coefficient, multiplicities and both alternatives, for scope only. |
| [Finding](#finding) | [v279 origin](../../claims/Yin_C_G0147_v279.md#origin) | Opening claims, comparison with prime weights and distinction from the earlier pair count. |
| [Finding](#finding) | [v279 Theorem 1](../../claims/Yin_C_G0147_v279.md#statement) | All definitions and domains in (1), uniform supremum (2), normalized stability (3), the endpoint and all three weakened scores. |
| [Finding](#finding) | [v279 Theorem 2](../../claims/Yin_C_G0147_v279.md#arithmetic) | Unit and degree hypotheses, \(D\), parameters, (4), sign of the combined subtraction and asymptotic attainment. |
| [Finding](#finding) | [v279 normalization](../../claims/Yin_C_G0147_v279.md#proof) | Uniform lower example, both large exponent cutoffs, small primes, diagonal and the lower bound on \(C\). |
| [Finding](#finding) | [v279 smaller endpoints](../../claims/Yin_C_G0147_v279.md#parents) | Estimate (5), proper powers, disjointness, parameter \(m\mu\), zero base weights, (6) and order of limits. |
| [Finding](#finding) | [v279 stability](../../claims/Yin_C_G0147_v279.md#stability) | Equation (7), the admissible variation, compactness at both ends, uniqueness, full norm convergence and the weaker variants. |
| [Finding](#finding) | [v279 arithmetic proof](../../claims/Yin_C_G0147_v279.md#transfer) | Tower and order inputs, all finite weights, depths, ordered kernel costs and signs, normalization and limiting errors in (4). |
| [Finding](#finding) | [v279 scope](../../claims/Yin_C_G0147_v279.md#scope) | Discarded terms, arithmetic sharpness and limits for the unrestricted question. |
| [Finding](#finding) | [v277 coefficient](../../claims/Yin_C_G0147_v277.md#statement) | Formula for \(K\), endpoint values and continuity only. |
| [Finding](#finding) | [v277 prime score](../../claims/Yin_C_G0147_v277.md#score) | Theorem 2, base one, ordered prime costs, uniformity for real parameters, existence of a maximum and profiles (4). |
| [Finding](#finding) | [v277 compactness](../../claims/Yin_C_G0147_v277.md#proof) | Prime and product measures, rescaling (5), positive test, moment control and finite attainment for small parameters. |
| [Finding](#finding) | [v277 variation](../../claims/Yin_C_G0147_v277.md#variation) | Local uniform extraction, limit equation and normalization for the exact prime problem. |
| [Finding](#finding) | [v277 profile](../../claims/Yin_C_G0147_v277.md#profile) | Endpoint calculation, sampling limit (11) and uniqueness for continuous nonnegative compactly supported profiles. |
| [Finding](#finding) | [v277 decision](../../claims/Yin_C_G0147_v277.md#decision-optimal-radial-prime-weights) | Selection of the analytic theorem and R2101 only. |
| [Finding](#finding) | [v274 prime count](../../claims/Yin_C_G0147_v274.md#density) | Fixed interval calculation used in v277, including zero, independent of the lattice application. |
| [Finding](#finding) | [v272 dispersion](../../claims/Yin_C_G0147_v272.md#statement) | Signs, total measure, positivity, definition and range of \(D\). |
| [Finding](#finding) | [v272 energy](../../claims/Yin_C_G0147_v272.md#energy) | Ordered labels and series (3) at positive depths, with the wider exponent and weight domain checked in v279. |
| [Finding](#finding) | [v272 kernel](../../claims/Yin_C_G0147_v272.md#proof) | Decomposition (7), damping inequality, diagonal saving, maxima and ordered distances before discarding terms. |
| [Finding](#finding) | [v272 decision](../../claims/Yin_C_G0147_v272.md#decision-two-logarithmic-radii) | Selected kernel review and subsequent identification of the unit positivity argument. |
| [Finding](#finding) | [v252 tower](../../claims/Yin_C_G0147_v252.md#statement) | General prime, full degree at every level, normalized valuation and depths, without dyadic price hypotheses. |
| [Finding](#finding) | [v252 local proof](../../claims/Yin_C_G0147_v252.md#proof) | Depth iteration, residue transport and (6)–(7) at the two levels starting from \(\alpha^u\). |
| [Finding](#finding) | [v252 decision](../../claims/Yin_C_G0147_v252.md#decision-whole-preimage-tree) | Selection of the local argument and R2072 for (7). |
| [Finding](#finding) | [C231 statement](../../claims/Yin_C_G0231_v1.md#statement) | Part A for full power degree and the two orders only. |
| [Finding](#finding) | [C231 argument](../../claims/Yin_C_G0231_v1.md#argument) | Location of (1)–(3) within the proof covered by R515. |
| [Finding](#finding) | [C231 order index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full lists, integral power matrix and discriminant factor \(I_n^2\) in (1)–(3). |
| [Finding](#finding) | [C231 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the power basis argument and its self-review only. |
| [Finding](#finding) | [C232 v1 comparison](../../claims/Yin_C_G0232_v1.md#statement) | Part B edge convention only, without using any inequality or sharpness assertion. |
| [Finding](#finding) | [Ked07 Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime count and von Mangoldt sum at modulus one, at statement depth with ineffective constants. |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture, printed and PDF page 3, using the existing source inspection. |
| [Finding](#finding) | [Vau77 weight](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | Definition of the von Mangoldt function at every prime power only. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total logarithmic Mahler measure from the root product including circle roots. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2 convention as made explicit in the unit, specialized to monic polynomials and absolute values. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Preprint v2, Section 9, polynomial discriminant as the squared difference product for monic polynomials. |
| [Finding](#finding) | [Smy08 positivity](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Page 322 identification of Kronecker's theorem for irreducible units in v272, with positivity explicit in v279. |
| [Finding](#finding) | [Bui15 representatives](../literature/Bui15/Yin_U001.md#bui15-u001) | Section 1, page 246, unramified coefficient ring and canonical prime-to-\(p\) digits in v252, including odd order at two. |
| [Finding](#finding) | [The26b Frobenius](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Tags 09EC and 09ED, October 2026 snapshots, residue surjectivity for a finite Galois number field even at ramified primes, without recursive proof inspection. |
| [Finding](#finding) | [R2101](Yin_R_G2101_v1.md#finding) | Independent coverage of v277 Theorem 2, the uniform prime optimum, limiting equations and uniqueness in (11). |
| [Finding](#finding) | [R2096](Yin_R_G2096_v1.md#finding) | Independent coverage of the v274 interval count and its modulus-one input only. |
| [Finding](#finding) | [R2098](Yin_R_G2098_v1.md#finding) | Independent coverage of v272 signs, dispersion, kernel, ordered sums and power basis, including the attribution observation addressed in its decision. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent coverage of v252 through (7), including the two local algebra inputs. |
| [Finding](#finding) | [R515 on C231](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review covering C231 (1)–(3), independently rechecked here at full power degree. |
| [Finding](#finding) | [R515 on C232 v1](Yin_R_G0515_v1.md#initial-ceiling-sharpness-finding) | Self-review identifying the unsupported sharpness claim, outside the pair-count comparison. |
