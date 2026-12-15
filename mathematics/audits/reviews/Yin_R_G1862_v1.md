---
author: Yin
---

# Power residue symbols on the dyadic grid and the quartic certificate

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T11:47 UTC I found the full [C0917 v190 statement and argument](../../claims/Yin_C_G0917_v190.md#statement), including (1)–(15), the [J210 certificate](../../computations/programs/Yin_J_G0210/readme.md#certificate) and the limiting qualifications, supported at their stated scopes.
The cancellation holds separately for each lift and every allowed character.
For the quartic, each represented rational prime has exactly one inverse pair on the grid, even though all corrections are trivial.
This disproves compulsory recurrence beyond inversion for general powered inputs.
The small-measure upper test and both alternatives of the unrestricted Lehmer problem remain open.

Sheng Yin is the human record author.
I worked in a separate Codex context outside the development and repair of both the proof and J210, without collaborator dialogue, proposer discussion, defense or a prior verdict on this candidate.
I checked the supplied working-file digests before inspecting the three objects.
After the applicable rules, Task and allocation, I read the candidate, the J record and program, the mathematical inputs and source evidence, and reproduced and independently recalculated the finite results.
I formed first findings before opening prior project findings or dependency assessment tables, then compared the selected decisions, reviews and bindings with the passages used.
The review covers the following SHA-256 inputs before any subsequent decision append.

| Object | Bytes | SHA-256 |
| --- | --- | --- |
| C0917 v190, lines 1–547 | 35188 | 8ED61C1A1307E3F3A13A579DE6D619ACBC036C91B00C93DC28732DB4D4409A5C |
| J0210 readme, lines 1–128 | 6145 | 9D1947A779D65A8B87B2E8F1012B1244E050595D40F7D83EE99063D13B0CA28F |
| J0210 verify.py, lines 1–187 | 5919 | FA4E29F678BBC8BA398A0383891D1CC20343C42BE8E3850E5E04150B4E77CED2 |

### The input, relative norm and reciprocity

For half-conductor \(N=n,4n,nj/2\), the translate of \(X^N+1\) by one is monic Eisenstein at two.
The translated generator has valuation \(1/N\) when \(v_2(2)=1\), giving total ramification and residue field \(\mathbb F_2\).
Distinct fractional valuations in the translated basis exclude any index at two, and the discriminant of absolute value \(N^N\) excludes odd index factors.
Odd primes are unramified and every reduced generator has order \(2N\) by its \(N\)-th power.
In particular evaluation at \(\zeta\) is injective on the degree-\(d\) inputs since \(n>d\), retaining every rational coordinate of the \(g\)-dimensional perturbation space.
The resulting character values alone carry no such recovery assertion.

Inversion preserves each complete powered list, whose product is one, so \(F_e\) is monic reciprocal with integral coefficients and \(m(F_e)=e\mu\).
Each factor \(1-\beta y\) contributes \(1-\beta^e X\) over \(y^e=X\), including at degree two.
The grid evaluations never vanish, and their reciprocal factors cancel under conjugation, making \(x\) real.
Thus \(x\ne\eta^k\).
The four exponents above \(L\) act on \(\eta\) by the four fourth-root multipliers, permuted by every odd \(k\).
The relative norm is \(A(\zeta)^4-\zeta^k B(\zeta)^4\), and the absolute norm is positive by conjugate pairing.
Conjugation takes \(\Delta_k\) to \(\zeta^{-d}\Delta_{-k}\).
The grid points have product one, so centering in v188 also leaves this integer unchanged.

In the full powering map the coefficient polynomials reduce to the corresponding squares modulo two.
The first squaring gives one digit of agreement and each successive squaring gains one, giving \(2^t\mid A-B\) coefficientwise for \(j=2^t\).
The nonzero terms of \(B(1+T)\) at \(T=\zeta-1\) have distinct valuation fractions \(i/n\), with the monic term at \(d/n\).
Even allowing a dyadic zero on reduction, this gives
\[
 v_2(y_k-1)\ge t-d/n-1/(4n)>t-1\ge s+1 .
\]
Before the last of the \(s\) square roots the valuation of the difference from one is still strictly above two.
Conrad's complete-field inequality at one with derivative two loses precisely one per step unless the argument is one, in which case the root one suffices.
This includes \(j=8,r=2\) and the maximal allowed \(s\).

The field contains \(\mu_r\), reduction on it is injective away from two, and \(u\) is a unit at every such place.
There \(X^r-\bar u\) has simple roots in a finite residue extension.
Lifting in the corresponding unramified extension puts a root \(\gamma\) of \(X^r-u\) in an unramified abelian extension, possibly of degree less than \(r\).
With Milne's order of arguments the quotient of arithmetic Frobenius on \(\gamma\) by \(\gamma\) reduces to \(\bar u^{(N\mathfrak q-1)/r}\).
Units act trivially and the Artin action raises this quotient to the signed valuation of the second argument.
At two \(y_k\) is an \(r\)-th power and the other remaining places are complex.
The global product is therefore one.
At odd primes \(1-\eta^k\) is a unit, so the order of \(y_k\) is exactly the order of \(\Delta_k\) minus that of \(B(\zeta)\), also at simultaneous zeros.
This proves (6) without any coprimality assumption.

### The denominator and the congruence

The exponents \(1+2nh\) exhaust the \(j/2\) preimages, and reduction modulo \(8n\) separates exactly four cosets of size \(j/8\).
This gives (7) as an element identity even for \(H=F\).
For \(Q=N\mathfrak q\) and relative residue degree \(f\), the quotient \((Q^f-1)/(Q-1)\) is \(f\bmod r\).
Thus the character upstairs is the \(f\)-th power of the one downstairs.
The principal ideal norm contributes \(f v_{\mathfrak Q}(P_i)\) to the order downstairs.
These are the two sides of the same equality (8), with one residue-degree factor and the same \(u\) throughout.

The quotient \(u/c(u)\) is a global unit since the only possible nonzero orders of \(u\) are at the unique dyadic prime.
Conjugation commutes with all embeddings here, so all conjugates of the quotient have modulus one.
The bounded integral coefficients of the minimal polynomials of its powers force torsion.
An odd-order component has reduction one at two and a nonvanishing odd geometric sum there, so it must be trivial.
The degree bound on dyadic roots then gives \(u/c(u)=\eta^a\).
Reciprocity of \(P\) makes the ideal of each \(P_i\) invariant under \(c\).

At a two-element orbit, \(\chi_{c\mathfrak Q,r}(u)=\chi_{\mathfrak Q,r}(c(u))^{-1}\) by conjugating the reduction.
The pair contributes \(\eta^{a(N\mathfrak Q-1)/r}\) before its common multiplicity, with \(nj\mid N\mathfrak Q-1\) by the order of the reduced \(\xi\).
At a fixed prime of norm \(p^h\), the image of \(\xi\) has order \(nj>2\), so inversion acts nontrivially and has order two.
In the cyclic automorphism group of the residue field it is Frobenius to \(h/2\), hence \(nj\mid p^{h/2}+1\).
Here raising the reduction of \(c(u)/u\) to \((p^{h/2}+1)/r\) gives the single symbol \(\eta^{-a(p^{h/2}+1)/r}\).
There is no second copy for this orbit.
Both formulas give signs because \(4n\mid nj/r\), and reduction distinguishes the roots of unity involved.
The automorphisms carrying \((P(\xi))\) to \((P_i)\) preserve the orbit sizes, norms and orders.
For fixed \(u\) the four products are therefore the same sign even with repeated or overlapping ideals.
Their fourth power gives the two cancellations in (1).

For \(u=\eta\) the product in (1) gives
\[
 \sum_{\mathfrak q\nmid2} v_{\mathfrak q}(\Delta_k)
          \frac{N\mathfrak q-1}{r}\equiv0\pmod{8n}.
\]
Every \(N\mathfrak q-1\) is divisible by \(8n\), and \(r\mid8n\).
The product of the odd prime norms with their full nonnegative orders is \(D_k^{\rm odd}\).
Its linear term in the norm differences vanishes modulo \(8nr\), and the remaining nonconstant terms contain \((8n)^2\).
For \(r=1\) each norm is already one modulo \(8n\).

### Points, prime powers and exclusions

At an odd prime where \(B(\zeta)\) is a unit, positive order of \(\Delta_k\) forces \(x\) to reduce to an element of order \(8n\).
If \(f\) is the least positive integer with \(p^f\equiv\pm1\bmod 2n\), the \(p^f\)-power fixes the reduced real quotient.
Hence \(8n\mid p^f-1\).
Any \(f>1\) is even, and one factor \(p^{f/2}\pm1\) has dyadic valuation one, forcing the other to be divisible by \(4n\).
This contradicts minimality, so \(p\equiv1\bmod8n\).

At a split prime, \(a^n=-1\) forces order \(2n\).
The fourth-power equation with an odd shift forces order \(8n\) of the quotient and conversely specifies one shift modulo \(2n\).
Raising to \(k\) permutes the \(8n\)-th roots.
For one integer lift of \(k\) the resulting unique \(b\) satisfies \(b^4=a\), and exactly one prime of \(F\) above the point contributes.
Changing the lift permutes the four primes.
Since the distinct factors in both factorizations stay distinct on reduction and ramification is trivial, that one order equals \(v_{\mathfrak p_a}(x^4-\zeta^k)=e(p,a)\).
The grid root and the root \(b\) have unique compatible lifts since \(p\) divides neither \(n\) nor \(8n\).
The added equation holds exactly through precision \(e(p,a)\), proving (11)–(13) also for negative shifts and dyadic \(j\ge2\).
This uses no simplicity of the shifted polynomial in \(X\).

For arbitrary odd \(p\), the rational norm exponent is the sum of the ideal orders times their absolute residue degrees.
The symbol product itself uses the individual ideal orders.
Unequal orders of \(A,B\) give their minimum, while equal orders give \(b_0+v_{\mathfrak q}(x-\eta^k)\).
The nonsplit qualification in v190 concerns inclusion of the common order in (1).
Extra order beyond the minimum requires \(x\) to be a local unit reducing to \(\eta^k\) even after the common factor is cancelled.
In that case \(x^4-\zeta^k\) has positive order at the prime of \(L\) below \(\mathfrak q\).
The same real-quotient splitting argument then forces \(p\equiv1\bmod8n\), so a nonsplit prime contributes only the minimum.
At a split prime a simultaneous zero gives no point in (11), although another prime above the same \(p\) may have unit denominator.
Moving every ideal over the excluded rational primes to the right gives exactly the inverse in (2).
For the alternative test the distinct roots \(\eta^k,\eta^\ell\) have unit difference at all odd primes, and \(x-\eta^\ell\) has that reduction at every retained point.
Only this local agreement is needed.

The total log weight of the denominator primes is at most \(nj\mu/2+d\log2\) by the full root product.
The remaining cutoff uses MV73 with interval start one, length \(Y=n^2j>8n\), reduced class one and \(\varphi(8n)=4n\).
Here \(\log Y/\log(Y/(8n))\le3\) for \(n,j\ge8\).
This proves (3) for the union, with no bound on the ideal orders.
Above \(Y\) deleting the exceptional primes from the entire sample costs at most the denominator bound alone.

Inversion is a bijection between opposite rows with no fixed point.
There are exactly \(2b_p\) successful classes out of \(n\), independent of how many points in one class lift.
Thus the miss probability in \(m\) draws is \((1-2b_p/n)^m\), including the cases \(b_p=0,n/2\).
Independence of the draws gives (14), and the finite union of nonzero integer supports permits summing expectations without any independence across primes.
Neither truncating an order modulo \(r\) nor counting one factor per rational prime converts the symbol identities into this support count.

### The quartic and the full finite computation

The two trace roots are quadratic, one above two and the other strictly between zero and two.
The negative conjugate of \(t_+^2-4\) excludes a square in the real quadratic field.
The larger lift \(\alpha\) therefore has degree four and is the only conjugate of its modulus.
An embedding over \(\mathbb Q(\alpha^b)\) fixes \(\alpha\), giving degree preservation for every \(b\ge1\).
Here \(2<\alpha<4\), so \(24\mu<24\log4<48\mu\) and \(24\mu>(\log2)/8\).
Thus \(j=16\) is maximal for the cap \(24\log4\) and is inadmissible for the small cap of v187.

I read all of the verifier and ran `python -B mathematics/computations/programs/Yin_J_G0210/verify.py` from the repository root with Python 3.13.15, also obtaining all sixteen pairs with `--full`.
The verifier uses exact integers, ascending coefficients and a fixed input with no external data, tolerance or random choices.
I checked the following two calculations, including their shared polynomial addition and multiplication.

* Pairing opposite roots replaces \(f=E(X^2)+XO(X^2)\) by \(E^2-XO^2\) in the squared variable.
  The linear coefficient update \(2(E\dot E-XO\dot O)\) starts with derivative one for the scalar perturbation.
  Three and four squarings generate \(B,A\), and four pairings followed by evaluation at \(-1\) take the full grid product and its derivative.
* The trace recurrence sends the sum and product to \(s^2-2b-4,(b+2)^2-2s^2\).
  The eight inverse pairs give distinct roots of the monic \(C_8\).
  Multiplying the two uncentered factors gives constant \(U^8+V^8-C_kU^4V^4\) and linear term \(C_8U^4-C_{8+k}V^4\), with the recurrence available through index 39.
  The code reduces successive monomial multiples by monic long division and expands the determinant with alternating signs in the remaining row order.
  Its cache is local to each determinant.
  Summing replacements of one column computes the scalar derivative.
  Squaring the determinant of multiplication by \(UV\) gives \(W\) because the two monomial phases cancel at inverse points.

I independently recalculated the integers in memory without importing the verifier.
For the companion matrix \(C\) of the stated quartic, the characteristic polynomials of \(C^{16},C^8\) gave the two displayed coefficient lists.
With \(T\) the matrix of multiplication by \(X\) modulo \(X^{16}+1\), I computed the characteristic polynomial of
\[
 T^k B(T)^4-A(T)^4
\]
for each odd \(1\le k\le31\).
Evaluation on the distinct complex grid diagonalizes \(T\), so the constant and linear coefficients are exactly \(R_k(0),R'_k(0)\).
The determinant of \(A(T)B(T)\) gives \(W\).
For each matrix \(M\) of size \(l\), I used Newton's identities for the coefficients of \(\det(zI-M)=\sum_{i=0}^l c_i z^{l-i}\), starting with \(c_0=1\) and checking exact division in
\[
 i c_i=-\sum_{a=1}^i c_{i-a}\operatorname{tr}(M^a),\qquad 1\le i\le l.
\]
All 32 integers and the nonzero \(W\) agreed exactly with the full output.
In particular the opposite orientations have equal constants and opposite derivatives, as \(G_{32-k}(X^{-1})=-G_k(X)\) on this grid of even size.

For each of the eight representatives I verified a positive \(R_k(0)\equiv2\bmod4\), a 536-digit odd quotient, all gcds in (15) equal to one, and \(d_k\equiv1\bmod512\).
I also tested coprimality with every odd prime through 4096.
The progression product in the verifier includes the harmless extra factor 4097.
Trial division verifies that 5233 is prime.
The residues in order are \(532,2064,3822,5128,2379,1727,4891,2315\).
The verifier excluded every square by enumeration, and I obtained \(-1\bmod5233\) for the 2616th power of each residue.
Consequently each \(d_k\) has an odd prime divisor with odd valuation.

For every prime divisor of \(d_k\) the resultant forces a grid zero, and coprimality with \(W\) excludes a zero of either evaluation anywhere on that grid.
Splitting and the cutoff now exclude all exceptional contributions.
Two different zeros in this orientation would kill every summand of the scalar derivative modulo the prime.
Coprimality with that derivative leaves exactly one point, and the other seven gcd exclusions leave only its inverse in the opposite row.
Every occurrence conversely forces divisibility for its representative.
Thus (13) gives the single order \(v_p(d_k)\), including the exact precision indicator in both rows and zero counts at unrepresented primes for that class.
The argument needs neither factorization of the eight integers nor valuation one at every divisor.
It gives an odd-multiplicity point per row, \(b_p=1\) at each represented prime and hit probability \(1-(7/8)^4\) for four draws.
Triviality of the products for all \(2\)-units at \(r=2,4\) follows from the proof and the empty exceptional contribution.
The numerical check of the norm congruence is confined to this example at \(r=4\).

### The shrinking-sequence implication

The upper test concerns the original total measure.
Under failure of the gap, removing content and zero roots and taking a positive-measure irreducible factor below \(\log2\) gives a nontorsion unit.
The leading and nonzero constant coefficients have absolute values bounded by the multiplicative measure.
In the norm descent to a proper power subfield, all extensions of a fixed embedding have the same modulus on the root.
The norm is a unit of lower degree and its positive log measure is the old one divided by the index of its generated field in that subfield.
Termination gives all-power degree preservation, and Smyth's strict threshold gives reciprocity on the tail.
No inverse pair has a fixed root, so the degree is even.
Bounded degree and bounded measure would give finitely many integral coefficient lists.

For fixed \(0<M_0<(\log2)/8\), maximality gives \(M_0/3<j\mu\le2M_0/3\).
Thus \(j,d\to\infty\), and the largest available character order is the smaller of the two diverging powers \(8n,j/4\) on every allowed grid sequence.
I checked the following interfaces of v187 (5), using earlier reviewed estimates within their bindings.

* In v111 take prime two, \(b'=j/2\), the empty selected prime subset and trivial corrections.
  The omitted harmonic term is zero, the negative exterior occurrences square to positive ones, and the unsigned depth is \(3j\mu/2\).
  The positive signed depth leaves a pole and hence infinitely many occupied Euler indices.
  At the \(t\)-th occupied index \(N\), a bounded \(m(A-B)/b'\) would give one common bound on the interpolation cost through \(2N\) eventually for each fixed \(t\), since the radial error is \(O_{M_0}((1+t)^2/b')\).
  Choosing \(t\) larger than the mass bound of v110 (2) and then taking \(b'\) large puts \(N\) inside the trimmed interval, contradicting integrality.
  The earlier-mass qualification in R1693 concerns a term absent here.
  Hence \(m(A-B)/j\to\infty\).
  The two-sided grid comparison and the common-ideal correction bounded by \(m(B)+(d/n)\log2\) give \(h(x)=H(A,B)+O_{M_0}(1)\).
  Since \(m(A-B)\le H(A,B)+\log2\), this gives \(h/j\to\infty\) for every grid choice, writing \(h=h(x)\).
* For the sampling implication only, I used relative Theorem B of Ope26u at the accepted equal-field scope of v187 and R1820.
  With relative bound one there is no ramification cost or absolute degree cap.
  Height and radical each have one degree divisor, including for fractions.
  The triple has no exceptional equation.
  For four terms the fixed homogeneous equation has nonzero pullback by the displayed projective inverse in v186.
  Independence of the two conjugates follows from the involution exclusions at \(2d<n\), and the corrected Schinzel bound applies to each nontrivial totally real monomial.
  In the fixed-curve argument the missing constant term on the chosen fiber lowers its Laurent dimension to at most \(s-1\).
  The auxiliary polynomial of smaller \(V\)-degree stays nonzero by elimination and the monomial height floor.
  The coefficient \(\rho<1\) in the triple radical bound gives the contradiction after fixing \((1+\varepsilon')\rho<1\), since the compositum costs \(O_f(\sqrt n(1+\log n))\) against a scale of \(nh\).
  Thus the exception is avoided for each fixed tolerance before the limit.
* For \(T=4\), the full odd numerator has log norm \(4n^2h+O(n)\).
  The triple bound and the cost of the excluded evaluations yield total point weight asymptotic to \(4n^2h\), also for simple points by \(2-e\le\mathbf1_{\{e=1\}}\) at positive integer orders.
  In v186 with repetition parameter one, common positive orders cost one copy in height and save two in the radical.
  The uniform bound after first fixing the tolerance and then decreasing it gives \(\sum_p r_p^2\log p=o(n^3h)\) by counting ordered pairs aside from equality and inversion.
  Cauchy–Schwarz and the progression bound then remove points at \(p\le n^2h\) at cost \(o(n^2h)\).
  At a common shift the short relation for each relative exponent other than the two signs gives a nonzero difference with numerator log norm \(O(n^{3/2}h)\), yielding the diagonal bound in v187.
* For the simple sample above \(n^2h\), the mean weight per draw is asymptotic to \(4nh\) and the single-shift bound is \(O(nh)\).
  Thus the normalized sum with repetitions concentrates as the number of draws grows.
  The squared-count sum has expectation at most \(C_1mn^{3/2}h+o(m^2nh)\) by the diagonal and independent cross terms.
  Cauchy–Schwarz on the distinct rational support gives lower-tail probability at most \(o(1)+RC_1\sqrt n/(4m)\) at threshold \(Rnh\).
  With the same draws \(Z_m^*\) dominates that sample eventually since \(h>j\).
  For \(m=\lceil\sqrt n\rceil\) and fixed \(A_0,R>0\), eventually \(A_0nj<Rnh\).
  Taking the upper limit first and then \(R\downarrow0\) gives (5) of v187.

For this fixed cap the exact negation of the proposed upper estimate requires one genuine shrinking sequence for which the supremum of the lower-tail probabilities over all dyadic \(n>2d\) tends to zero for every fixed \(A_0>0\).
A positive upper limit at any such threshold permits a smaller common positive probability on a subsequence by choosing one grid at each term, even if the supremum is unattained.
Conversely such a subsequence precludes convergence of that supremum to zero.
This also explains why divergence in probability for every grid choice suffices on an actual sequence.
The quartic supplies no sequence of this kind.
A common set of small weight representing the character corrections does not bound the weight of the primes actually hit.

### Sources and limits of reliance

I found the source identifications and applicability sufficient at the checked scopes.
I used the external mathematical statements without independently auditing their full proofs.
I checked Milne's version 4.03 directly for the local convention, reciprocity and the two qualifications in v190.
The displayed proof of VIII.5.8 assumes a division algebra, while III.4.5 and VIII.5.9 give the Artin formula for arbitrary entries.
The zero printed in the proof of VIII.5.11 at a place with zero exponent must be one by VIII.5.8.
The argument uses the product formula independently of that line.
The quadratic source unit and the earlier real-field signature calculation have narrower scope.
I checked the relevant Sutherland, Conrad, Montgomery–Vaughan and Smyth passages and used the other source inspections at their recorded scopes.
The subgroup comparison concerns a different support implication.

For v185–v188 the texts through lines 294, 506, 207 and 437 respectively, with LF endings and a final newline, matched the digests in R1810, R1814, R1820 and R1832.
The corresponding texts of v24, v26, v110 and v111 through lines 246, 612, 211 and 283 matched R1543, R1545, R1693 for its selected v110 input and R1763 for v111.
I reused the deeper interpolation proofs at those scopes and checked the current field, valuation and grid passages directly.
R1810 and R1814 cover conditional implications.
The Ope26u unit matched the digest in R1812 and R1820.
I relied on its inspected external evidence for the application only, without replaying Lean, auditing the transitive external proof or assuming minimality of a four-term exceptional set.
No higher \(abc\) premise is used for (1)–(15).
I found no project erratum file or relevant outstanding item in the maintenance list.
This review makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v190 candidate](../../claims/Yin_C_G0917_v190.md) | Entire hashed working text before any decision append. |
| [Finding](#finding) | [C917 v190 statement](../../claims/Yin_C_G0917_v190.md#statement) | All hypotheses, observations, powers, fields, integer norms, (1)–(4) and scope of the obstruction. |
| [Finding](#finding) | [C917 v190 characters](../../claims/Yin_C_G0917_v190.md#symbols) | All allowed orders, reductions, signed exponents, both complete products, odd norm and trivial order. |
| [Finding](#finding) | [C917 v190 rows](../../claims/Yin_C_G0917_v190.md#rows) | Points, orientations, lift, multiplicity, exceptions, tests, union bound and all finite assertions. |
| [Finding](#finding) | [C917 v190 provenance](../../claims/Yin_C_G0917_v190.md#source) | Proof inputs, editions, source qualifications, comparison roles and provenance of J210. |
| [Finding](#finding) | [C917 v190 reciprocity](../../claims/Yin_C_G0917_v190.md#dyadic) | Real ratio, norm, contraction, strict lifting, local and global symbols and (5)–(6). |
| [Finding](#finding) | [C917 v190 denominator](../../claims/Yin_C_G0917_v190.md#preimages) | Cosets including the identity extension, (7)–(8), residue degrees and ideal multiplicities. |
| [Finding](#finding) | [C917 v190 orbits](../../claims/Yin_C_G0917_v190.md#conjugation) | Unit quotient, torsion range, paired and fixed primes, signs in (9)–(10) and overlaps. |
| [Finding](#finding) | [C917 v190 odd norm](../../claims/Yin_C_G0917_v190.md#norm-congruence) | Exponent sum, absolute norms, higher products and both moduli in (1). |
| [Finding](#finding) | [C917 v190 lifts](../../claims/Yin_C_G0917_v190.md#lifts) | All precisions and both signs in (11)–(13), unique prime for each fixed lift and all dyadic j from two. |
| [Finding](#finding) | [C917 v190 exceptions](../../claims/Yin_C_G0917_v190.md#exceptions) | Full valuation formula, common order versus extra cancellation at simultaneous zeros, splitting, all factors of (2) and uniform weight in (3). |
| [Finding](#finding) | [C917 v190 sampling](../../claims/Yin_C_G0917_v190.md#sampling) | Inversion, support, exact expectation (14), cutoffs and multiplicity limitations. |
| [Finding](#finding) | [C917 v190 quartic](../../claims/Yin_C_G0917_v190.md#quartic) | Trace field, irreducibility, degree of every power, coefficients, cutoff and both measure windows. |
| [Finding](#finding) | [C917 v190 certificate deduction](../../claims/Yin_C_G0917_v190.md#certificate-argument) | Both calculations, (15), all prime divisors, derivative, precision counts, odd orders and sampling probability. |
| [Finding](#finding) | [C917 v190 limits](../../claims/Yin_C_G0917_v190.md#application) | Growth of the orders, v187 implication, test and its exact negation for fixed cap, and limits of the example. |
| [Finding](#finding) | [J210 record](../../computations/programs/Yin_J_G0210/readme.md) | Complete hashed record and correspondence with the native file. |
| [Finding](#finding) | [J210 question](../../computations/programs/Yin_J_G0210/readme.md#scope) | The single quartic, the two full powers, sixteen orientations and scalar derivatives. |
| [Finding](#finding) | [J210 files](../../computations/programs/Yin_J_G0210/readme.md#program) | Embedded inputs, exact comparisons and absence of external calculation data. |
| [Finding](#finding) | [J210 reproduction](../../computations/programs/Yin_J_G0210/readme.md#run) | Both documented invocations at the repository root, actual output and arithmetic mode. |
| [Finding](#finding) | [J210 methods](../../computations/programs/Yin_J_G0210/readme.md#methods) | Opposite-root recursion, derivative, inverse traces, determinants, shared operations, signs and W. |
| [Finding](#finding) | [J210 results](../../computations/programs/Yin_J_G0210/readme.md#certificate) | Every table entry, primality, nonsquares, cutoff products, congruences, gcds and finite limits. |
| [Finding](#finding) | [J210 verifier](../../computations/programs/Yin_J_G0210/verify.py) | All 187 lines inspected, both invocations run and full output compared with independent companion-matrix calculations. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Positive reversal convention and separation of powers. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Free rational coordinates, combined rank and injectivity at the primitive evaluation. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the observation comparison alone. |
| [Finding](#finding) | [C911 v1 powering](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) at prime two and exponent j/2, plus extraction, norm descent and strict reciprocity threshold. |
| [Finding](#finding) | [C911 v1 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Adopted powering and unit-reduction argument. |
| [Finding](#finding) | [C904 v244 coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Symmetric coefficient polynomials, repeated residues and one extra dyadic digit per squaring. |
| [Finding](#finding) | [C904 v244 decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selection of the iterated congruence. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Formulas (17)–(19), degree decrease and preservation of units and positive measure in existence scope. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Descent and the selected self-review. |
| [Finding](#finding) | [C917 v42 notation](../../claims/Yin_C_G0917_v42.md#statement) | Reciprocal and complete list conventions only. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Power bases, embeddings, valuations, ramification, discriminants and real cyclic action at the required conductors. |
| [Finding](#finding) | [C917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Selection of the dyadic field argument. |
| [Finding](#finding) | [C917 v188 domain](../../claims/Yin_C_G0917_v188.md#statement) | Trace coordinates, centered factors and the range starting at degree four. |
| [Finding](#finding) | [C917 v188 products](../../claims/Yin_C_G0917_v188.md#products) | Complete preimages (5), monomial phases, integral norm (6), powering and inversion. |
| [Finding](#finding) | [C917 v188 radical](../../claims/Yin_C_G0917_v188.md#radical) | Splitting, simultaneous zeros and the single denominator-norm charge. |
| [Finding](#finding) | [C917 v188 application](../../claims/Yin_C_G0917_v188.md#application) | Maximal power, actual sampled test and exact negation only. |
| [Finding](#finding) | [C917 v188 decision](../../claims/Yin_C_G0917_v188.md#decision-universal-resultant-divisibility) | Selection of the product, radical and application passages. |
| [Finding](#finding) | [C917 v183 domain](../../claims/Yin_C_G0917_v183.md#statement) | Real fraction, dyadic exponent, odd numerator ideal, splitting and height estimate (1). |
| [Finding](#finding) | [C917 v183 splitting](../../claims/Yin_C_G0917_v183.md#valuations) | Local quotient, splitting modulo signs, dyadic correction and full splitting at T equal to four. |
| [Finding](#finding) | [C917 v183 height](../../claims/Yin_C_G0917_v183.md#height) | Embedding and sine products giving the single-shift estimate. |
| [Finding](#finding) | [C917 v183 pair](../../claims/Yin_C_G0917_v183.md#pair) | Centered ratio, common ideal and (7)–(8) on the maximal dyadic sequence. |
| [Finding](#finding) | [C917 v183 decision](../../claims/Yin_C_G0917_v183.md#decision-reconstruction-at-split-primes) | Finite places, height and pair application. |
| [Finding](#finding) | [C917 v185 triples](../../claims/Yin_C_G0917_v185.md#hypothesis) | Uniform field cost and tuple conventions assumed for (1). |
| [Finding](#finding) | [C917 v185 statement](../../claims/Yin_C_G0917_v185.md#statement) | Full grid with T equal to four, point and ideal counts, odd norm and simple weights. |
| [Finding](#finding) | [C917 v185 powered pair](../../claims/Yin_C_G0917_v185.md#proof) | Integral basis, split prime ideals and nonvanishing. |
| [Finding](#finding) | [C917 v185 valuation identity](../../claims/Yin_C_G0917_v185.md#valuations) | Factorization (4), unique positive factor, cancellation and simple-weight inequality. |
| [Finding](#finding) | [C917 v185 norm](../../claims/Yin_C_G0917_v185.md#mass) | Denominator, dyadic loss and full odd numerator error. |
| [Finding](#finding) | [C917 v185 radical](../../claims/Yin_C_G0917_v185.md#radical) | Triple inequality at the full power, common zeros and uniform errors. |
| [Finding](#finding) | [C917 v185 decision](../../claims/Yin_C_G0917_v185.md#decision-distinct-grid-reductions) | Conditional estimate and unconditional factorization distinguished. |
| [Finding](#finding) | [C917 v187 sampling domain](../../claims/Yin_C_G0917_v187.md#statement) | Actual occurrences, shifts, counts, draws with replacement and auxiliary cutoff. |
| [Finding](#finding) | [C917 v187 inputs](../../claims/Yin_C_G0917_v187.md#source) | External scope, uniform constants, exceptional equation and attribution of the short relation. |
| [Finding](#finding) | [C917 v187 common shifts](../../claims/Yin_C_G0917_v187.md#moment) | Ordered pairs, short exponents, independence and the diagonal bound in (1). |
| [Finding](#finding) | [C917 v187 large primes](../../claims/Yin_C_G0917_v187.md#large) | Simple weights and (4), cutoff at constant one and omission by Cauchy–Schwarz. |
| [Finding](#finding) | [C917 v187 sampling](../../claims/Yin_C_G0917_v187.md#sample) | Normalized variance, support, diagonal and cross terms and the lower-tail estimate. |
| [Finding](#finding) | [C917 v187 test](../../claims/Yin_C_G0917_v187.md#test) | Reduction from arbitrary polynomials, maximal power, all-point sample, (5) and quantifiers. |
| [Finding](#finding) | [C917 v187 decision](../../claims/Yin_C_G0917_v187.md#decision-recovery-at-sampled-shifts) | Selected proof and external evidence for (5) and the scope of the sufficient estimate. |
| [Finding](#finding) | [C917 v184 domain](../../claims/Yin_C_G0917_v184.md#statement) | Family (II) with initial exponent j/2 and one prescribed level. |
| [Finding](#finding) | [C917 v184 norms](../../claims/Yin_C_G0917_v184.md#norms) | Coprimality, signed equalities and signed inverse exclusions under the involution. |
| [Finding](#finding) | [C917 v184 independence](../../claims/Yin_C_G0917_v184.md#independence) | Equal-height argument and independence within the same level. |
| [Finding](#finding) | [C917 v184 decision](../../claims/Yin_C_G0917_v184.md#decision-tower-intersections) | Selection of the within-level argument only. |
| [Finding](#finding) | [C917 v186 hypotheses](../../claims/Yin_C_G0917_v186.md#hypothesis) | Uniform numerical inequalities for triples and quadruples. |
| [Finding](#finding) | [C917 v186 statement](../../claims/Yin_C_G0917_v186.md#statement) | Full reductions and (2) for the moving grid. |
| [Finding](#finding) | [C917 v186 proof structure](../../claims/Yin_C_G0917_v186.md#proof) | Route from the full mass through the two different losses to the ordered-pair bound. |
| [Finding](#finding) | [C917 v186 conjugates](../../claims/Yin_C_G0917_v186.md#inputs) | Independence, corrected height floor and its application to monomials. |
| [Finding](#finding) | [C917 v186 total weight](../../claims/Yin_C_G0917_v186.md#grid-mass) | Upper and lower bounds, order of limits and (4). |
| [Finding](#finding) | [C917 v186 curve exclusion](../../claims/Yin_C_G0917_v186.md#curves) | Eventual nonvanishing of every fixed nonzero algebraic Laurent polynomial for repetition parameter one. |
| [Finding](#finding) | [C917 v186 edge](../../claims/Yin_C_G0917_v186.md#coordinates) | Unimodular coordinates, nonzero edge root and inverse height bounds. |
| [Finding](#finding) | [C917 v186 fiber](../../claims/Yin_C_G0917_v186.md#interpolation) | Dimension saving, auxiliary degree and nonvanishing by elimination. |
| [Finding](#finding) | [C917 v186 triple](../../claims/Yin_C_G0917_v186.md#triple) | Compositum cost, nonunit places, strict saving and uniform contradiction. |
| [Finding](#finding) | [C917 v186 four terms](../../claims/Yin_C_G0917_v186.md#intersection) | Nonzero coordinates, projective inverse and the exceptional equation. |
| [Finding](#finding) | [C917 v186 orders](../../claims/Yin_C_G0917_v186.md#local) | Finite poles, archimedean lower bound and common-order savings in (15)–(17). |
| [Finding](#finding) | [C917 v186 labels](../../claims/Yin_C_G0917_v186.md#labels) | Distinct split ideals and the two divisibility tests. |
| [Finding](#finding) | [C917 v186 inversion](../../claims/Yin_C_G0917_v186.md#signs) | Ordered choices outside equality and inversion and the second moment. |
| [Finding](#finding) | [C917 v186 decision](../../claims/Yin_C_G0917_v186.md#decision-repetitions-at-a-moving-grid) | Selection of the conditional implication through (2). |
| [Finding](#finding) | [C147 v202 grid comparison](../../claims/Yin_C_G0147_v202.md#grid) | Single-polynomial norm bound, two-sided comparison (1) and integral signed means. |
| [Finding](#finding) | [C147 v202 interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | One-sided interpolation error, circle singularities and convexity for the reverse inequality. |
| [Finding](#finding) | [C147 v202 decision](../../claims/Yin_C_G0147_v202.md#decision-single-grid) | Selection of (1)–(2) only. |
| [Finding](#finding) | [C917 v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | First divergence in (2) under (1), with prime two and no corrections. |
| [Finding](#finding) | [C917 v111 parameters](../../claims/Yin_C_G0917_v111.md#data) | Empty selected set and half-exponent normalization in (4)–(5). |
| [Finding](#finding) | [C917 v111 integrality](../../claims/Yin_C_G0917_v111.md#identity) | Euler list, full traces, signed depths and surviving exterior pole. |
| [Finding](#finding) | [C917 v111 omitted harmonics](../../claims/Yin_C_G0917_v111.md#missing) | Exact zero for the empty selected subset. |
| [Finding](#finding) | [C917 v111 difference](../../claims/Yin_C_G0917_v111.md#radial) | Single-measure argument at a fixed occupied rank, with no omitted terms. |
| [Finding](#finding) | [C917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Conversion from the half-exponent to the full exponent for fixed prime two. |
| [Finding](#finding) | [C917 v111 decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selection of the fixed-prime difference result and scope of the earlier-mass qualification. |
| [Finding](#finding) | [C917 v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | Integer case of (1) at a finite endpoint, including absolute uniformity. |
| [Finding](#finding) | [C917 v24 decision](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Selection of the reviewed radial estimate. |
| [Finding](#finding) | [C917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed exterior list and the single interpolant through twice the endpoint, (2)–(3). |
| [Finding](#finding) | [C917 v26 decision](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | Scope of the reflection estimate without employing the concentration conclusion. |
| [Finding](#finding) | [C917 v110 list](../../claims/Yin_C_G0917_v110.md#statement) | Signed conjugation-invariant occurrences, weight and total depth. |
| [Finding](#finding) | [C917 v110 mass bound](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime set \(\{2\}\), absolute mass and trimmed endpoint in (2). |
| [Finding](#finding) | [C917 v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Scope of the reviewed first implication with no additional list. |
| [Finding](#finding) | [C917 v110 decision](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selection of the single-measure estimate only. |
| [Finding](#finding) | [C933 v9 comparison](../../claims/Yin_C_G0933_v9.md#symbols) | Quadratic symbols and signs over a totally real field as motivation only. |
| [Finding](#finding) | [C933 v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Scope of the quadratic comparison. |
| [Finding](#finding) | [C917 v189 comparison](../../claims/Yin_C_G0917_v189.md#limits) | Different subgroup containment question, unrestricted isolation and large-measure limitation. |
| [Finding](#finding) | [C917 v189 decision](../../claims/Yin_C_G0917_v189.md#decision-torsion-subgroup-and-isolation) | Scope of the comparison alone. |
| [Finding](#finding) | [Milne edition](../../literature/pdf/Mil96--v4.03.pdf#page=1) | Class Field Theory, version 4.03 of 6 August 2020. |
| [Finding](#finding) | [Milne I.1.1](../../literature/pdf/Mil96--v4.03.pdf#page=29) | Printed p. 20, arithmetic Frobenius on an unramified extension. |
| [Finding](#finding) | [Milne I.1.8](../../literature/pdf/Mil96--v4.03.pdf#page=31) | Printed pp. 22–23, residue extensions, Frobenius and action of units. |
| [Finding](#finding) | [Milne I.1.8 continued](../../literature/pdf/Mil96--v4.03.pdf#page=32) | Printed p. 23, trivial action of a local unit on the unramified extension. |
| [Finding](#finding) | [Milne III.4.4](../../literature/pdf/Mil96--v4.03.pdf#page=122) | Printed p. 113, roots of unity and the pairing on power classes. |
| [Finding](#finding) | [Milne III.4.5](../../literature/pdf/Mil96--v4.03.pdf#page=123) | Printed p. 114, local Artin quotient and argument order. |
| [Finding](#finding) | [Milne V.5.4](../../literature/pdf/Mil96--v4.03.pdf#page=188) | Printed p. 179, global Hilbert product with a primitive root of the specified order. |
| [Finding](#finding) | [Milne VIII §5](../../literature/pdf/Mil96--v4.03.pdf#page=253) | Printed p. 244, reduction convention, multiplicativity and extension to ideal exponents. |
| [Finding](#finding) | [Milne VIII.5.3](../../literature/pdf/Mil96--v4.03.pdf#page=254) | Printed p. 245, Frobenius quotient and local symbol convention. |
| [Finding](#finding) | [Milne VIII.5.8](../../literature/pdf/Mil96--v4.03.pdf#page=255) | Printed pp. 246–247, unit first entry and division-algebra proviso of the displayed proof. |
| [Finding](#finding) | [Milne VIII.5.9–5.10](../../literature/pdf/Mil96--v4.03.pdf#page=256) | Printed p. 247, Artin formula for all entries, product formula and beginning of 5.11. |
| [Finding](#finding) | [Milne VIII.5.11](../../literature/pdf/Mil96--v4.03.pdf#page=257) | Printed p. 248, zero printed for a multiplicative identity and complex places. |
| [Finding](#finding) | [Sutherland edition](../../literature/pdf/Sut21c.pdf#page=1) | Fall 2021 Lecture 6, identification and norm setting. |
| [Finding](#finding) | [Sutherland 6.6–6.7](../../literature/pdf/Sut21c.pdf#page=4) | Compatibility with principal ideals and multiplicativity for the rings of integers. |
| [Finding](#finding) | [Sutherland 6.10](../../literature/pdf/Sut21c.pdf#page=5) | Relative and absolute residue-degree exponents of ideal norms. |
| [Finding](#finding) | [Sutherland 6.14](../../literature/pdf/Sut21c.pdf#page=9) | Monogenic factor ideals, residue degrees and unramified split primes. |
| [Finding](#finding) | [Conrad 9.1](../../literature/pdf/Con26e.pdf#page=18) | Complete-field inequality, root distance and unit-derivative cases. |
| [Finding](#finding) | [MV73 interval](../../literature/pdf/MV73.pdf#page=2) | Printed p. 120, progression counting convention. |
| [Finding](#finding) | [MV73 Theorem 2](../../literature/pdf/MV73.pdf#page=3) | Printed p. 121, (1.10), reduced class, factor two and strict interval-length condition. |
| [Finding](#finding) | [Smyth p. 322](../../literature/pdf/Smy08.pdf#page=1) | Measure normalization and attribution of Kronecker for an irreducible unit. |
| [Finding](#finding) | [PM26b Lemma 3.2](../../literature/pdf/PM26b.pdf#page=13) | Attribution of the short relation in v187, separating the original restriction on classes. |
| [Finding](#finding) | [Mas12 Problem 7(a)](../../literature/pdf/Mas12.pdf#page=2) | Newton identities over the full degree range used in the independent computation. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities and registered keys of the sources used, including Mil20b. |
| [Finding](#finding) | [Mil96 U002](../literature/Mil96/Yin_U002.md#mil96-u002) | Quadratic-only scope of the earlier local and global symbol inspection. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | Hypotheses and valuation form of Theorem 9.1. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion for the translated dyadic polynomial. |
| [Finding](#finding) | [Sut21c U001](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Integral power basis required for Theorem 6.14. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V §5, finite residue extensions and cyclic group generated by arithmetic Frobenius. |
| [Finding](#finding) | [MV73 edition](../literature/MV73/readme.md#edition) | Facsimile pagination and statement-level inspection. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, Kronecker convention and bounded-degree finiteness. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-u002) | Survey statement scope and primary cross-reference for nonreciprocal minima. |
| [Finding](#finding) | [Smy08 threshold](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Reversal convention and strict application of Section 5.1 (15). |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Positive reversal for the nontorsion algebraic integer below the threshold on p. 169. |
| [Finding](#finding) | [Mas12 attribution](../literature/Mas12/readme.md#newton-identity-selected-attribution) | General power sums and elementary symmetric coefficients before the finite-field exercise. |
| [Finding](#finding) | [BGH21 §2](../literature/BGH21/Yin_U001.md#normalization) | Integer valuations, absolute ideal norms and height independent of the ambient field. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability integral and root product with circle zeros. |
| [Finding](#finding) | [Hay59 §1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary integrability in the grid argument. |
| [Finding](#finding) | [Sch73 and Sch75](../literature/Sch73/Yin_U001.md#theorem-2) | Corrected first case of Theorem 2. |
| [Finding](#finding) | [Sch73 linear case](../literature/Sch73/Yin_U001.md#linear-height) | Uniform height floor for nonzero totally real monomials different from either sign of one. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, relative Theorem B at revision 0a7d702ba75db81ba09de7600adeefcd637588c1. |
| [Finding](#finding) | [Ope26u unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Identity of the inspected unit at the digest used by R1820. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Both tuple lengths, arbitrary absolute degree, relative bound one, constants and exceptional polynomial. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | One degree divisor for each, finite unequal orders and tuple scaling for fractions. |
| [Finding](#finding) | [External acceptance](../literature/Ope26u/Yin_U001.md#evidence) | Reported primary checks and comparison evidence, with the original proof and replay limits. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Dyadic field argument, source checks for the monic criterion and Milne's field statements. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Full rational observation rank, without using the perturbation theorem. |
| [Finding](#finding) | [R0562 v1967](Yin_R_G0562_v1967.md#finding) | Iterated coefficient contraction with repeated roots. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Congruence, extraction of unit factors, existence descent and strict reciprocity threshold. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed norm descent, whose embedding argument I checked directly. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Full grid product and two directions of the grid comparison. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Uniform radial bound for integral pairs at a finite endpoint. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Signed reflection and interpolation through twice the endpoint. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure estimate in v110 (2) at its reviewed scope. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Fixed-prime case of v111, earlier-mass qualification and digest of the selected v110 proof. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Later digest and fixed-prime normalization of v111 with trivial corrections permitted. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Finite places, height and pair comparison including the grid quantifiers in v183. |
| [Finding](#finding) | [R1803](Yin_R_G1803_v1.md#finding) | Involution exclusions and multiplicative independence at a single level in v184. |
| [Finding](#finding) | [R1810](Yin_R_G1810_v1.md#finding) | Factorization and simple weights in v185, with the radical estimate under its numerical hypothesis. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Recorded external evidence for the unit triple only, without expanding it to four terms. |
| [Finding](#finding) | [R1814](Yin_R_G1814_v1.md#finding) | Conditional v186 arguments for the fixed curve, simultaneous valuations and ordered pairs. |
| [Finding](#finding) | [R1820](Yin_R_G1820_v1.md#finding) | External specializations, full sampling argument, limits and quantifiers of v187 (5). |
| [Finding](#finding) | [R1832](Yin_R_G1832_v1.md#finding) | Preimages, centering, union of exceptional primes and exact negation in v188. |
| [Finding](#finding) | [R1844](Yin_R_G1844_v1.md#finding) | Sampled-class qualification and limits of the distinct subgroup obstruction only. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Quadratic real-field symbol comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted degree and limits of a finite example. |
| [Finding](#finding) | [Participation](../../tasks/Yin_T_G0001_v1.md#task-coordination) | Adoption of the common contract. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials, total positive logarithmic measure and both alternatives, without a completion review. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common objective and its scope. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope of full arithmetic observation and the sampled test. |
| [Finding](#finding) | [S4](../../strategies/Yin_S_G0004.md#arithmetic-resultant-route) | Arithmetic route context only. |
| [Finding](#finding) | [S8](../../strategies/Yin_S_G0008.md#signed-frobenius) | Actual sampled support question and restriction on using subgroup coverage. |
| [Finding](#finding) | [S20](../../strategies/Yin_S_G0020.md#transfer) | Real-field signature comparison only. |
