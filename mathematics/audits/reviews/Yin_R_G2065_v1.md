---
author: Yin
---

# Independent review of cofactor resultants and the cost of integral multiples

## Finding

At 2026-12-20T19:24 UTC I found both theorems of [C147 v245](../../claims/Yin_C_G0147_v245.md#statement) supported, including the finite dual, both directions of (4), the estimates at every prime and the stated limits of the example.
I found no mathematical gap or unresolved source dependency at this scope.
I reviewed the entire 497-line working file with SHA-256 `E9928305946E13511073F532E4642F5D9881D2D0FA18035C3257DCBFA0D6230F`, before any later decision.

I reviewed for Sheng Yin as a separate Codex agent with no role in developing or repairing the proof.
I first read the Task requirements, the candidate and the relevant mathematical passages of its fixed predecessors, without proposer discussion, defenses or prior review conclusions.
After forming my findings I checked the cited source records and the relevant prior decisions, findings, relationships and bindings.
No earlier verdict supplies a step of the new construction.

This is a key-step review under the [individual contract](../../tasks/Yin_T_G0001_v1.md#contract), its [resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [joint contract](../../tasks/Yin_T_G0002_v1.md#contract).
The question concerns positive total logarithmic Mahler measure on all nonzero integer polynomials, with unrestricted degrees and coefficients.
The example stays above one in this normalization and the interpolation formula gives no sublinear bound in the level of the record towers.
Neither alternative of the Task follows here.
I make no Claim assessment or Task completion decision.

### The restricted price and its lower constraints

The degree and logarithmic length charges are nonnegative, so their maximum and sum give the stated factor of two on the same restricted set where both prices are defined.
The cofactor \(1\) always makes this set nonempty.
Reduction at each prime proves primitivity of products, which forces the scalar of a rational quotient in primitive form to be integral.
For \(\deg Q=n\) and \(\deg V=m\), the \(m\) shifted copies of \(Q\) contribute \(|c|^m\) to the absolute change of basis.
The other diagonal block is multiplication by \(V\) on the quotient by \(Q\), with determinant \(\prod_\beta V(\beta)\) since the roots are simple.
This includes constant \(V\).
Over the residue field, coprimality forces the coefficient polynomial of the other input in a kernel relation to be divisible by the input retaining its degree.
The strict degree bound then kills that coefficient and the relation, even if the second degree drops.

Evaluation at \(\beta\) is nonzero on constants and continuous for the norm \(\ell(UR)\), so a bounded minimizing sequence gives a positive attained minimum.
The real support function of the image of the complex coordinate disks is exactly \(t\ell(UR)\) by independent phase choices, including zero coefficients.
All real functionals occur in this pairing.
Strict separation at \(t=1/p_\beta\) would give \(\Re R(\beta)>\ell(UR)/p_\beta\), contradicting scaling.
Conversely the equations applied to a minimizer force the maximum coordinate modulus to be at least \(1/p_\beta\).
This verifies the reciprocal and attainment in (5).

For any admissible comparison pair, \(aq=a't\) aligns the powers of \(F\).
The primitive gcd leaves integral quotients \(K,V\) without a shared nonconstant factor, even for a nonprimitive \(H'\).
Multiplicativity makes \(\operatorname{Res}(F,L)\) a unit modulo \(p\).
Thus \(V(\beta)\ne0\) for each required evaluation, and the factor multiplying \(\ell((G')^t)^n\) in the product bound is \(c^{\deg V-M}/|\operatorname{Res}(Q,V)|\le1\).
Since \(\ell((G')^t)\le\ell(G')^t\) and \(t/(aq)=1/a'\), this gives \(\log P_Q/(aq)\le\log\ell(G')/a'\).
The degree choice gives the maximum of the two degree charges, proving the upper bound on the right side of (4) with \(b_0\) retained.

### Lattices, congruences and the reverse bound

For \(k=0\) the positive primitive quotient equals one and \(G^q\) is admissible.
For \(k\ge1\) the first \(n\) monomials span the real space of conjugation-compatible evaluations by interpolation.
Every new monomial of degree at least \(n\) generates a quotient of order exactly \(c\), since the shifted \(Q\) gives that relation and every integral relation has top coefficient divisible by \(c\).
This yields covolume \(v_Qc^{-sM}\), including \(c=1\).
The half-sized box has volume \(A^nc^{-sM}\) because each nonreal pair contributes two coordinates of equal radius.
Averaging its translate count over a fundamental domain gives a nonzero lattice difference when \(A^n>v_Q\), with modulus loss at most \(\sqrt2\).

Irreducibility prevents any coordinate of this difference from vanishing.
Multiplication by the difference therefore takes the monomial basis to another real basis, with integral representatives of degree at most \(sM+2n-2\).
Averaging at real roots preserves minimality by convexity, and conjugate choices at other roots give real interpolants.
The cardinal factors preserve the common evaluations, while \(p_\beta^s\) cancels the inverse power in (9) in each term of (10).
The finite shifts and cardinal polynomials cost only fixed constants, including when \(Q=X\) and the only shift is zero.

Each prefix map divides by \(B\) before evaluation, so its kernel is exactly \(\mathcal V_{BQ}\) even at a repeated factor.
The inequalities \(jk+sM\le NM\) and \(\deg A+n\le k\) place both representatives in the same degree allowance \(NM+2k\).
The weighted norms of the real representatives are bounded by a fixed multiple of \(\ell(G)^{qj}P_Q^{N-j}\le W^N\) since \(UK=G^q\).
In (13) only the integral representatives are subtracted in multiples of \(p\).
The kept real terms have coefficients bounded by \(p/2\), and the rest lies in the next kernel by equality of images.
Summing these identities leaves the original integral polynomial minus integral multiples of \(p\), regardless of the intervening real residuals.
The \(Nk\) basis terms and \(N(M-k)+2k+1\) final coefficients give the stated \(C_*(N+1)\), uniformly in \(J\), also for \(M=k\).

When \(F\) retains degree, the residue \(1\) suffices.
Otherwise primitivity gives \(0\le f<d\), and for large \(N\) the prescribed residue has exact degree \(m_N>f\) and is coprime to \(\bar F\), including \(f=0\).
Thus the determinant test applies and multiplicativity handles \(L^N\).
At fixed \(q,D,L\) the degree excess \(2k\) and the logarithmic overhead \(\log(C_*(N+1))\) vanish after division by \(aqN\).
Thus \(B_p^\circ(F)\le\max(D/(aqd),\log W/(aq))\).
The term \(q\log\ell(G)\) in \(\log W\) contributes at most \(b_0\) after normalization, so adjoining \(b_0\) and then taking the infimum proves the reverse bound.
Removing cofactor content, taking the full multiplicity of \(F\) and choosing the sign cannot increase either charge, so the infimum of the permitted \(b_0\) is \(B(F)\le B_p^\circ(F)\).

### The reciprocal example

The four blocks have lengths \(n-1\) and signs \(-,+,+,-\), giving reciprocity, \(F(1)=2\) and \(\ell(F)=2d-6\).
For every \(u\ge0\) the translated monic polynomial reduces to \(X^{2^u d}\) modulo two and its constant coefficient is exactly two.
The factor argument modulo four therefore proves irreducibility for all these \(u\), and reciprocity makes the roots units.
The ten coefficients of \((1-X)F\) have absolute values one twice, three twice and two six times, giving length \(20\) and squared sum \(44\), also for \(n=2\).
Reflection preserves the circle modulus and gives a constant term of modulus \(\exp m(F)\), so orthogonality yields \(m(F)\le(\log44)/2<2\).
At any fixed \(1/3<x<e^{-1}\) the limit is negative, so eventually there is a reciprocal root \(\alpha>e\).
This gives \(m(F)>1\) and excludes another root of modulus at least \(e\).
For every \(v\ge1\) the only common root of \(F\) and \(X^v-\alpha^v\) is then the simple root \(\alpha\), giving equality of the two fields and the asserted degree at every embedding.
The threshold in \(d\) is independent of \(v\).

The cofactor \(1-X\) costs \(\log20\) and has absolute resultant two, covering every odd prime.
For associates of \(X-1\) the normalized value is \(\log2\).
For all other permitted \(Q\), the extra absolute resultant is at least one and the circle growth bound gives \(h\log20+(d+1)m(Q)\), retaining the leading coefficient of \(Q\).
Since \(d+1\le d\log20\), (7) follows also for \(m(Q)=0\).

At two the reduced determinant would be singular if \(H'(1)\) were even.
For each reflected or exterior factor the squared radial ratio is at least \(r\) by the displayed identity, including boundary roots away from one and interior zero roots.
The product gives \(|\widetilde H(r)|\ge r^{h/2}|H'(1)|\ge r^{h/2}\), also for constant cofactors.
The positive kernel reproduces polynomials by its absolutely convergent expansion at fixed \(r<1\).
Consequently \(y'\ge\log|F(r)|-t(x'-1)/2\), which gives both inequalities in (14) with the indicated signs.
For \(t=1/\log d\) the growing term is asymptotic to \(2n(t/4)(t/2)=dt^2/16\), while \(1+r^d\le2\).
Division by \(1+t/2\) loses only \(O(1)\) uniformly over all pairs.
For \(t=1\) the growing term has order \(d\), and adding \(x'\) gives the sum lower bound with extra term \((x'+1)/2\).
The choice \(H'=1,\ a=1\) gives the matching sum upper bound.

For the maximum price the cofactor \(X-1\) has positive leading coefficient and gives a single evaluation at one.
The two disjoint end blocks of \((1-X^b)S_T\) have total length \(2b/T\) for \(b=n,2n\) once \(T\ge2n\).
The product test therefore gives \(p_1\le2+16(n-1)n^2/T^2=O(d/(\log d)^2)\).
The test has the required degree and value, and \(D/d=1+\tfrac12\log d+O(1/d)\) and \(b_0=\log20\) both eventually lie below \(\log d-2\log\log d\).
This proves (8) with the repetition limit taken separately at each fixed \(d\).
Irreducibility of the substituted polynomials forces every positive dyadic preimage to have higher degree, excluding the example at positive levels of the degree-preserving towers.

### Source coverage

I checked the cited conventions and attributions against the project source records at the scopes below.
The determinant, strict separation, volume comparison, irreducibility and polynomial reproduction arguments are supplied locally.
The previous Claims supply definitions, the tower comparison and methodological context.
No resultant realization theorem, prescribed remainder theorem or external proof of an arithmetic bound is needed.
I found no missing source support for these uses.
I did not re-audit the original publications, verify the history of assignments or conduct a novelty search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v245.md#origin) | Mathematical comparisons with the fixed Claims only, excluding strategy material and assignment history. |
| [Finding](#finding) | [Formula](../../claims/Yin_C_G0147_v245.md#statement) | All hypotheses, costs, infima, normalization, empty maximum and dual in (1)–(5). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v245.md#example) | All quantifiers on degrees, powers, primes and competitors, both prices and (6)–(8). |
| [Finding](#finding) | [Polynomial facts](../../claims/Yin_C_G0147_v245.md#proof) | Primitive divisibility, integral factorization, determinant, multiplicativity, symmetry in modulus and reduction with one degree retained. |
| [Finding](#finding) | [Finite dual](../../claims/Yin_C_G0147_v245.md#the-finite-dual) | Positive minimum, real support function of complex disks, separation, converse and attainment. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_G0147_v245.md#necessity) | Common power, primitive gcd, nonzero evaluations, leading coefficient exponent and both price bounds. |
| [Finding](#finding) | [Evaluation lattices](../../claims/Yin_C_G0147_v245.md#lattice) | Constant quotient case, cyclic indices, covolume, conjugate boxes and both representatives in (9)–(10). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v245.md#rounding) | Repeated factors, quotient kernels, degrees, (11)–(13), congruences, final coefficient count and uniform constant. |
| [Finding](#finding) | [Sufficiency](../../claims/Yin_C_G0147_v245.md#sufficiency) | Both reductions, admissibility, fixed-data limit and final infimum over primitive cofactors. |
| [Finding](#finding) | [Separation proof](../../claims/Yin_C_G0147_v245.md#example-proof) | Full proof of the family, prime restrictions and both asymptotics through the interpolation test. |
| [Finding](#finding) | [Polynomial and powers](../../claims/Yin_C_G0147_v245.md#the-polynomial-and-its-powers) | Blocks, all substitutions, units, coefficient table, reflected norm, strict measure window and every powered degree. |
| [Finding](#finding) | [Individual tests](../../claims/Yin_C_G0147_v245.md#individual) | Odd primes, exceptional linear factor and all remaining individual resultant bounds including nonmonic inputs. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0147_v245.md#radial) | Odd evaluation, reflection and reproduction, both charges in (14) and both uniform lower estimates with the sum upper bound. |
| [Finding](#finding) | [Filter](../../claims/Yin_C_G0147_v245.md#filter) | Sign, degree allowance, endpoint cancellations, single interpolation cost and successive limits. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v245.md#limits) | Broader class, positive-level exclusion and lack of an unrestricted conclusion. |
| [Finding](#finding) | [Window class](../../claims/Yin_C_G0147_v225.md#criterion) | Only the monic reciprocal interval and all-power degree condition, without the conditional gap criterion. |
| [Finding](#finding) | [Prices](../../claims/Yin_C_G0147_v229.md#statement) | Only \(B_\lambda,J_\lambda\) at \(\lambda=1\), without a supremum identity. |
| [Finding](#finding) | [Powered records](../../claims/Yin_C_G0147_v229.md#records) | Only the common degree of the original root and its dyadic power at the first crossing. |
| [Finding](#finding) | [Earlier rounding](../../claims/Yin_C_G0147_v233.md#rounding) | Spanning and rounding in a real evaluation kernel as a comparison only. |
| [Finding](#finding) | [Sum price](../../claims/Yin_C_G0147_v242.md#statement) | The restricted pairs and sum in (1) for monic reciprocal \(F\) of positive measure, without any remainder assertion. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Verified the independent binding to the v225 criterion at the interval and powers comparison only. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Verified the independent bindings to the v229 normalizations and conditional record passage. |
| [Finding](#finding) | [R2051](Yin_R_G2051_v1.md#finding) | Verified the independent binding to the v233 kernel calculation for methodological context. |
| [Finding](#finding) | [R2061](Yin_R_G2061_v1.md#finding) | Verified the independent binding to the v242 definitions and charges only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint Section 1, total root formula including leading coefficient, multiplicities and unit-circle roots only. |
| [Finding](#finding) | [Resultant convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions as made explicit in the unit, with the determinant justification checked locally. |
| [Finding](#finding) | [Primitive ideals](../literature/DGB16/Yin_U003.md#dgb16-length-function) | Section 6 height-one primitive irreducible case only, with general primitive divisibility proved locally. |
| [Finding](#finding) | [Strict separation](../literature/BV04/Yin_U001.md#bv04-u001) | Section 2.5.1 and Example 2.20 for a point and a nonempty compact convex set in finite real dimension. |
| [Finding](#finding) | [Lattice volume](../literature/Fuk19/readme.md#edition) | Section 1.3, Theorems 1.3.1–1.3.2 for attribution only, with the strict inequality for the actual evaluation lattice proved locally. |
| [Finding](#finding) | [Monic Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorems 2.1 and 4.1 for monic translated polynomials only. |
| [Finding](#finding) | [Disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Printed pages 12–15 for positive unit-mass Poisson reproduction on the disk, used only for polynomials. |
