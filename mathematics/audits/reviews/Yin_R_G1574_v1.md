---
author: Yin
---

# Independent whole-proof review of the conditional Salem construction in C917 v50

<a id="finding"></a>
## Whole-proof finding

**I recommend adoption of the conditional assertion (I) implies (1), including the four ideal conditions and all the polynomial properties.**
At 2026-12-13T00:08 UTC I found no gap in the [fixed candidate](../../claims/Yin_C_G0917_v50.md#statement), lines 1–284, 17,629 bytes, SHA-256 `E07DC59CA6297856D73FB41722B3FA6E84B8CACE7572D5FC3C9FC782F4596522`.
The limiting assertion on line 281 has the qualification below concerning \(N\to\infty\).
Neither the existence of arbitrarily large parameters satisfying (I) nor a conclusion on the Lehmer gap follows.

Sheng Yin is the human record author.
I am a separate Codex reviewer with no participation in proof development or repair.
I received the fixed candidate and the review assignment without proposer discussion, defense or an earlier verdict.
I formed my findings from the argument, its mathematical inputs and the source statements before consulting the earlier project findings listed below.
I checked the required arguments of v48 and v49 directly, without assuming an assessment of either draft.
This mathematical review makes no adoption decision and covers no successor, proof-assistant verification or Task completion.

### Quantifiers and fields

For every sufficiently large dyadic \(N\) and each allowed dyadic \(A,R\) satisfying (I), one may first fix the samples and \(\eta\), then for any prescribed finite threshold choose one \(P\) meeting it for the whole block.
There are \(l=\log_2(AR)\ge2\) levels \(M=4N\,2^i\), \(0\le i<l\).
Both \(an\) and \(2an\) occur, including \(2an=M_*\) at the upper corner.
The four ideals are compared within each \((a,n)\).
Different pairs can use the very same \(U_{j,n}\).
The comparison with [v49](../../claims/Yin_C_G0917_v49.md#statement) is accurate since its [unit case](../../claims/Yin_C_G0917_v49.md#elements) allows zero finite cost and its [block formula (5)](../../claims/Yin_C_G0917_v49.md#block) takes a power after cancellation.
Neither choice of elements there enters v50.

For dyadic \(m\) in the argument, \((1+Z)^m+1\) is Eisenstein at two.
Thus \(\mathbb Q(\zeta_m)\) has degree \(m\), total ramification at two and residue field \(\mathbb F_2\).
The power basis has absolute discriminant \(m^m\) by the derivative, and at two the terms in the translated basis have distinct valuation fractions \(j/m\), excluding an index factor there as well.
Complex conjugation fixes exactly \(K_m\) of degree \(m/2\).
Writing an integer as \(c+d\zeta_m\) over \(\mathbb Z[\theta_m]\), where \(\theta_m=\zeta_m+\zeta_m^{-1}\), shows that a fixed integer has \(d=0\).
Thus \(\tau_m\) acts trivially modulo \(2\) even in the completed integer ring, by \(\theta_m\mapsto-\theta_m\).
This uses the full quotient by \(2\), which can have nilpotents.
Successive squaring gives \(v_2(5^{2^h}-1)=h+2\), so five generates the odd classes modulo \(2m\) up to sign and \(5^{m/4}\equiv1+m\bmod 2m\).
This involution fixes \(K_{m/2}\) since \(\theta_{m/2}=\theta_m^2-2\) and the relative degree is two.

### Local norm and circular units, lines 73–142

At \(m=M\) the unique place over two gives local degree \(D=M/2\), hence the local norm on global elements is the global norm by scalar extension.
All real circular units lie in \(\mathcal H\).
At conductor \(2M=2^b\) the [DDK19 generators, (1), p. 287](../../literature/pdf/DDK19.pdf#page=4) give \(D-1\) generators besides \(-1\), and [Proposition 3, p. 291](../../literature/pdf/DDK19.pdf#page=8) gives signature rank \(2^{b-2}=D\).
Consequently signatures identify \(C_M/C_M^2\) with the regular binary module on the embeddings.
The odd exponents permute embeddings and preserve \(C_M\), as is also seen by taking quotients of the generators.
The unique place makes the local square kernel invariant.
Every nonzero ideal in \(\mathbb F_2[s]/((s-1)^D)\) contains \((s-1)^{D-1}=\sum_{i=0}^{D-1}s^i\), corresponding to \(-1\).
Conjugation fixes the real subfield's completion pointwise and interchanges the only two roots \(\pm i\) in the larger completion.
Thus the kernel vanishes.

Expanding the square of \(1+2^{j-1}x\) gives the claimed equation after dividing the increment by \(2^j\).
For \(j\ge3\) the quadratic term changes by zero modulo \(2^{k+1}\) on adding \(2^k z\) to \(x\), for \(k\ge1\).
The linear term therefore permits every successive lift, even over \(O/2O\), and completeness gives an exact square root.
In particular \(1+8O\subset U^2\).
Reduction on units is onto, and kernel and cokernel of squaring on the finite abelian unit group modulo eight have equal order.
If \(v_2(u-1)+v_2(u+1)\ge3\), the smaller valuation is at most one by subtraction, hence the larger is at least two.
Conversely both disjoint classes \(\pm1\bmod4O\) square to one modulo eight, each with \(2^D\) lifts since \(O\) has \(\mathbb Z_2\)-rank \(D\).
This gives \(\dim_{\mathbb F_2} U/U^2=D+1\).

If \(u^2\in\mathcal H\), the local norm of \(u\) belongs to \(\mathbb Z_2^\times\) and squares to a sign, necessarily \(+1\) by reduction modulo four.
Hence \(u\in\mathcal H\), giving the asserted intersection.
A signature with exactly one negative entry supplies \(-1\in A_0\).
The rational unit five supplies \(5^D\ne1\) in \(1+4\mathbb Z_2\), so the minimum \(e\) exists.
After a sign change any root in \(A_0\) is one modulo four and therefore one modulo \(2^e\).
Its square is one modulo \(2^{e+1}\), and a negative square is three modulo four.
The minimizing \(v\) survives in \(A_0/(\{\pm1\}A_0^2)\).
Thus the image of \(\mathcal H\) has codimension at least one in \(U/U^2\), and the injected circular classes force equality and \(\mathcal H=C_M\mathcal H^2\).
Iteration and the finite two-group of units modulo \(2^tO\) give the asserted approximation at each depth.
No bound on an index of global units is needed.

For the arbitrary generator \(v_0\), its norm is \(\pm P_0\) and it is a local unit.
The reciprocal \(P_0^{-1}\) retains depth \(l+3+\log_2 M_*\) or better.
Taking \(\log_2 D\) successive roots in \(\mathbb Z_2\) leaves depth at least \(l+4\), so each step is in the proved range.
The local scalar \(t\) has norm \(t^D=P_0^{-1}\), putting \(tv_0\) in \(\mathcal H\) for either sign.
The multiplier of the global generator is the circular unit \(c\) approximating \((tv_0)^{-1}\).
Thus \(cv_0\equiv t^{-1}\equiv1\bmod2^l\) generates the same ideal, and integrality and congruence survive every conjugation.

### Arithmetic supply and reservations, lines 144–200

Here \(Q_0=16(AR)^2N\) and \(2^e=2N^5\) in the prime selection.
The modulus is at most \(32N^{13/2}\).
The \(N^5\) specified odd representatives are distinct, strictly between \(Q_0\) and the modulus and coprime to it.
[Xyl11, Theorem 1.1, pp. 65–66](../../literature/pdf/Xyl11.pdf#page=2) therefore gives distinct primes with \(\log Q_0<\log p\le 33.67\log N+O(1)\), since \(5.18\cdot13/2=33.67\).
Since \(p\equiv1\bmod 2M_*\), the \(2M_*\)-th roots are distinct in \(\mathbb F_p\) and Frobenius fixes each, hence each inverse pair.
This is the actual [folded residue calculation](../../claims/Yin_C_G0147_v65.md#splitting), independent of the resultant hypotheses there.
The primes split completely down the tower.
In particular a prime ideal descends by ideal norm with exponent one, and principal ideals descend to the ideals of the element norms.

There are \(O(N^2\log N)\) half-open intervals and \(H\) ordinary classes.
One group contains \(\gg N^3/(H\log N)\) primes with common left endpoint \(L\asymp\log N\).
Each set of \(H\) chosen ideals in that group has product of class \([\mathfrak p]^H=1\), including \(H=1\).
Contraction preserves distinct rational supports.
The integers \(q_M=2^i q\) sum to \((AR-1)q\).
The demand \(2H(AR-1)q\ll N^{13/16}\) is at most \(O(N^{-17/8}\log N)\) times the guaranteed supply.
Thus all products can be disjoint before any choices.

At a fixed \(M\), \(n\) determines \(a\), so \(s_M\le1+\log_2 R\).
The largest allowed odd \(k\) differs from \(q/(2+\log_2N)\) by less than two.
Uniformly for large \(N\), \(k\asymp\sqrt N/\log N\), \(1\le k\le n/4\) and \(ks_M\le q\le q_M\).
After reserving \(2ks_M\) and choosing \(ks_M\), the unreserved \(2(q_M-ks_M)\) suffice to fill \(q_M-ks_M\), including levels with no lists.
This covers \(A=4,R=1\) as well.
The top level always has zero lists and supplies only denominator samples.

### Estimate for products of translates, lines 188–217

With \(u=N_{M/n}v\), complete splitting makes the involution move each of its \(H\) prime factors to a distinct unused prime.
Hence \(\tau_n z=z^{-1}\), \(z^2\) is a nonunit and
\[
 B_n(z^2)=\frac4n\sum_{p\mid |\mathrm N_{K_n/\mathbb Q} u|}\log p
          \le C N^{-15/16}\log N<1/8
\]
for an absolute \(C\) and all sufficiently large \(N\).
The \(w_j\) in \(W_n\) are real units since \(1\pm\zeta_n^j\) generate the same prime over two and conjugation negates both the ratio and \(i\).
Thus the square is outside \(W_n\).
The units used for local adjustment belong to \(C_M\), whereas the logarithmic optimization uses exactly \(W_n\).

I checked the list proof of [v49 (G)–(H)](../../claims/Yin_C_G0917_v49.md#amplification) as follows.
For any list input \(v'\) and \(w\in W_n\), \(y=v'w\ne\pm1\).
The denominator of \(y-y^{-1}\) divides the product of the two opposite ideal parts, so the normalized log absolute norm is at least \(-2B_n(v')\).
For \(s=\log|\sigma y|\), the real embedding gives \(|\sigma(y-y^{-1})|=2|\sinh s|\le2|s|e^{|s|}\), with \(s\ne0\) by injectivity.
Averaging logarithms and using concavity and Cauchy–Schwarz gives the upper bound \(\log(2\lambda_n(y))+\lambda_n(y)\).
For \(\lambda_n(y)\le1/4\) this is at most \(-\log2+1/4<-1/4\), contradicting \(B_n(v')\le1/8\).
This argument permits \(w\) of relative norm \(-1\).

Write \(r=n/4\).
The logarithms of \(v'\) on the grid are invariant under inversion and negated under \(z\mapsto-z\), with each real embedding occurring twice.
The four-point orbits give dimension \(r\), and summing powers gives \(\langle E_j,E_h\rangle=2\mathbf1_{j=h}\).
On this grid the odd terms of the two logarithm series give the columns \(L_j=\sum_{\ell\ {\rm odd}} E_{\ell j}/\ell\).
There are no singular points, and the alternating periods give ordinary convergence to the radial limit.
The matrices \(T_\ell\) are commuting signed permutations with \(T_{\ell+n}=-T_\ell\).
Grouping by odd residues \(1\le h<n\) leaves coefficients bounded by \(1/h\), giving \(\|\mathcal A\|_{2\to2}\ll\log(2n)\).
A simultaneous orthonormal eigenbasis gives characters with \(\chi(-1)=1\), \(\chi(1+n)=-1\), hence conductor \(2n\) and order greater than two since \(1+n=5^r\bmod 2n\) with \(r\) even.
The eigenvalues are \(L(1,\chi)\) with even terms zero.
The unconditional lower bound in [CDPR16, Theorem 2.6 (1), author version of 25 February 2016, p. 6](https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf#page=6) gives \(\|\mathcal A^{-1}\|_{2\to2}\ll\log(2n)\).
This needs neither the cutoff depending on \(d\) in v43 nor the other mapping estimates in v48.

The log vectors of \(W_n\) are exactly the integral combinations of the \(L_j\).
For coefficient vector \(t\), the cost is \(\sqrt2\inf_{b\in\mathbb Z^r}\|\mathcal A(t+b)\|_2\), so v49 (1) follows with both logarithmic factors as printed.
In particular \(\delta(t)=\operatorname{dist}(t,\mathbb Z^r)\gg1/\log(2n)\) by (G).
Odd multiplication is transitive on the folded indices and the involution reverses every sign.
Each coordinate of a uniform translate samples the \(2r\) signed positions uniformly.
The mean of its exponential at frequency one is \(c=r^{-1}\sum_j\cos(2\pi t_j)\).
The inequalities \(2\operatorname{dist}(x,\mathbb Z)\le|\sin(\pi x)|\le\pi\operatorname{dist}(x,\mathbb Z)\) give \(1-c\ge8\delta(t)^2/r\) and control the squared distance of a sum.
Among \(2k\) indices choose \(k\) with nonnegative means or \(k\) with negative means.
For independent translates at those indices and coefficient sum \(s\),
\[
 \pi^2\mathbb E\delta(s)^2\ \ge\ \mathbb E\sum_j\sin^2(\pi s_j)
                    =\frac r2(1-\prod_i c_i)
                    \ \gg\ k/\log^2(2n).
\]
In the negative case odd \(k\) makes the product negative.
Otherwise it is at most \(\exp(-c' k/(r\log^2(2n)))\) for an absolute \(0<c'\le1\), and \(k\le r\) permits the linear lower bound on the deficit.
No independence between coordinates is required.
One realization and the inverse estimate give (H) with the second logarithmic loss.
Restriction of odd exponents is onto, and norm commutes with restriction of the action, so separate lifts give exactly \(z_0^2\) in (2).

### Simultaneous choices and realization, lines 210–259

A lift of \(\tau_n\) acting on the selected subproduct interchanges its two relative factors, giving \(z_0^{-1}\) in place of \(z_0\).
The ratio of the two possible \(x_{a,n}\) is \(z_0^2\).
Subadditivity and inversion invariance follow from the Euclidean triangle inequality on logs and the subgroup property, so at least one cost is at least half of (2).
All indices and fillers can be fixed first.
Larger processed levels use only their own and twice their own levels.
At the same level an earlier \(n'<n\) divides \(n/2\), so the switching automorphism fixes \(K_{n'}\) and permutes the factors of the norm to that field.
Its order upstairs need not be two.
The decreasing \(M\), increasing \(n\) procedure thus preserves every earlier bound.
Since \(n\le N^{9/8}\) and \(a\le N^{1/8}\), division by \(a\) leaves \(\gg N^{1/8}/(\log N)^{5/2}\).

Both norms in (3) retain the congruence modulo \(2^l\) by multiplying conjugates and restricting the normalized valuation.
For their ratio \(u=1+2^l v\) at two,
\(x-1=2^l(\tau_n v-v)/u\in2^{l+1}O_{K_n,2}\).
Here \(O_{K_n,2}\) denotes the completed integer ring.
This suffices even at \(a=2^l\).
It uses no restriction comparing \(n\) with the polynomial degree.

For [v49 interpolation](../../claims/Yin_C_G0917_v49.md#interpolation), each nonzero \(V_M\) is integral and the unique dyadic place gives the required global divisibility of \(V_M-1\).
The trace recurrence gives monic \(\psi_M\) of degree \(M/2\) with distinct roots in \((-2,2)\), disjoint between levels by the orders of the inverse pairs.
At \(\theta_M\) a higher factor is \(\pm2\), while a lower one is \(\theta_{2M/M'}\), whose minimal polynomial has constant term \(\pm2\) by setting \(z=i\).
All are nonzero and the product of the other factors divides \(2^{l-1}\).
Monogenicity therefore permits the displayed \(J_M\), and monic reduction gives the integral remainder \(S\) coprime to \(B=\prod_M\psi_M\) since all samples are nonzero.

Write \(d_0\) for the adjustable integer called \(D\) there.
For fixed samples, \(R=S+(T-d_0)B\) divided by \(-d_0\) converges uniformly to \(B\) on bounded intervals.
Opposite endpoint signs give \(\deg B=g-1\) distinct bounded real roots.
The sum of roots is \(d_0+O_B(1)\), forcing the last root to be real and eventually greater than two and all roots simple.
Reducibility would supply a bounded-root monic integral factor, from a finite set by the symmetric sum bounds.
Each such factor can divide at most one \(R\) by subtraction and coprimality with \(B\).
Thus all sufficiently large \(d_0\) give irreducibility.
The large trace \(t\) has a conjugate in \((-2,2)\), precluding a square \(t^2-4\) in its field.
The reciprocal lift has degree \(2g=2+\sum_M M=2+4N(AR-1)\) and is monic integral, irreducible and Salem.
Its sole exterior root tends to infinity, giving arbitrarily large total logarithmic measure.
For each positive integer power the equal Galois fiber sizes are one by the unique exterior modulus.
Only the interpolation parameter needs a threshold depending on the samples and requested measure.

Reciprocity gives \(F_1=P\).
For \(M=jn\), all \(j\) preimages of \(\zeta_n\) are primitive of order \(2jn\), no two inverse, and their traces give all \(j\) relative embeddings.
The product of the preimages is \((-1)^{j-1}\zeta_n\), and the \(j\) linear factors for each \(\beta\) multiply to \(1-\beta^j\zeta_n\).
Thus \(N_{jn/n}V_{jn}=U_{j,n}\ne0\) with exactly the stated phase.
Both \(j\)'s are even so the phases cancel, and lifting \(\tau_n\) by negation gives the printed quotient in its stated direction.
The identity is proved directly in [v49 (2)–(3)](../../claims/Yin_C_G0917_v49.md#norms) without importing the large-grid hypothesis of v44.

Each \(U_{j,n}\) uses \(q_{jn}H>0\) distinct rational primes, one simple prime ideal per rational prime.
Conjugation by \(\tau_n\) moves each to a different prime above the same rational prime, and the two levels use disjoint rational primes.
The four ideals are therefore proper, squarefree and pairwise coprime.
The reduced numerator is exactly \((\tau_n U_{a,n})(U_{2a,n})\), the denominator its mate, and all occupied valuations are \(+1,-1\).
In the [binary rank convention of v44](../../claims/Yin_C_G0917_v44.md#statement), at any participating \(p\) the vector on unordered pairs has precisely one nonzero entry.
Complete splitting makes \(\operatorname{Gal}(K_n/\mathbb Q)/\langle\tau_n\rangle\) regular on these \(r\) pairs, so its translates are a basis of rank \(n/4\).
Projection to this prime already gives the full rank of the simultaneous translates for this \(x_{a,n}\).
This consequence uses no fixed-polynomial asymptotic rank theorem and asserts no independence across different \((a,n)\).

### Constants and limits, lines 259–284

There is no cancellation and conjugation preserves ideal norm, giving \(B_n(x_{a,n})=b_{a,n}+b_{2a,n}\).
Each prime contributes its own \(\log p\in[L,L+N^{-2})\).
Using \(D_n=n/2\) and \(q_{jn}=jnq/(4N)\) gives
\[
 0\le b_{j,n}-j\eta<\frac{j qH}{2N^3}\ll N^{-37/16},
 \qquad \eta=\frac{qHL}{2N}\asymp\frac{H\log N}{\sqrt N}.
\]
Indeed \(jqH\ll N^{11/16}\) even at \(j=2A\).
This gives both \(O(N^{-2})\) errors and their sum in (1), with absolute constants.
Also \(A\eta\ll N^{-5/16}\log N\), and \(N^{-2}/\eta\ll N^{-3/2}/\log N\) proves the uniform \(1:2\) ratio for the normalized logarithmic norms.
All restrictions on \(N\) in these estimates, the supply and the translate argument are absolute.

I read “along any unbounded sequence” on line 281 in the asymptotic sense \(N\to\infty\) through admissible blocks.
Mere unboundedness of a sequence with repetitions would only guarantee such a subsequence.
If arbitrarily large admissible blocks exist, interleaving them with one fixed admissible block and its fixed positive \(\eta\) would defeat that stronger literal reading.
The estimates establish the uniform limit as \(N\to\infty\) and the true measures can independently exceed thresholds tending to infinity.
This qualification affects no part of (1).

Since \(4(AR-1)>R\), every grid has \(n<\deg P=d\), failing the requirement \(n\ge(2d)^{256}\) in [v43 (1)](../../claims/Yin_C_G0917_v43.md#statement) regardless of its separate avoidance condition.
In [v25 (14)](../../claims/Yin_C_G0917_v25.md#dyadic), the large parameter is \(\min(\log a,\log(1/(6a\mu)))\) with \(\mu=m(P)\).
Small \(a\eta\) supplies no such control of \(a\mu\).
The conclusion concerns the specified \(W_n\) on this block with unrestricted original measure.
It leaves open the choice of sufficiently large grids for shrinking inputs, [Yin's G0001 question](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) and the [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Source completeness and prior findings

I found the source support adequate for the uses above.
I checked the cited published DDK19 pages at conductor \(2M\), including the exact real generators, and Xyl11 pp. 65–66 against the [least-prime source unit](../literature/Xyl11/Yin_U001.md#xyl11-u001).
The [DDK19 unit on odd conductor](../literature/DDK19/Yin_U001.md#sine-signatures) alone would not supply the dyadic signature theorem.
I checked the CDPR16 character convention and bound on p. 6 and the distinction between [Lemma 2.7 and Theorem 2.8, p. 8](https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf#page=8) and the [real generators in Appendix A, p. 22](https://web.eecs.umich.edu/~cpeikert/pubs/logunit.pdf#page=22).
The class-number index formula and the class-number dichotomy of v49 are unnecessary in v50.
For the standard number-field facts I checked Milne, *Algebraic Number Theory*, v3.08, [Proposition 3.53](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=68), [Proposition 6.2](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=98) and [ideal norms, pp. 68–69, Propositions 4.1–4.2](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=70), applied to the prime-power cyclotomic field and the finite separable tower of real subfields.
I accept these external statements at the indicated scopes without auditing the original proofs.
The local approximation, disjoint choices and simultaneous switching require the project arguments checked above.

After the direct mathematical checks I compared [R1565](Yin_R_G1565_v1.md#finding) for the field and units, [R1566](Yin_R_G1566_v1.md#finding) for the grid and characters, [R1318](Yin_R_G1318_v1.md#finding) for residue degrees, [R1567](Yin_R_G1567_v1.md#finding) for the norm and rank conventions and [R1544](Yin_R_G1544_v1.md#finding) for the scale in (14).
I then compared [R1571](Yin_R_G1571_v1.md#finding) for the operator and [R1573](Yin_R_G1573_v1.md#finding) for v49, whose 23,320-byte input matches the v49 text I checked.
The mathematical texts of v42 and v43 match the 12,017-byte and 20,227-byte inputs identified in R1571.
I also reread the v48 operator after its introductory smoothness clarification.
Undoing that clarification in memory reproduces the 18,992-byte digest in R1571 exactly, with no change to the operator.
These comparisons transfer no verdict on v50.
This proof uses no converse transfer, determinant estimate, class-number computation or assumption that (I) recurs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v50 statement](../../claims/Yin_C_G0917_v50.md#statement) | All quantifiers, (I), the polynomial, centered values, ideal support, (1), constants and meaning of the sampled scale. |
| [Finding](#finding) | [C917 v50 local units](../../claims/Yin_C_G0917_v50.md#local) | Entire approximation argument, signatures, square classes, signed norm image and arbitrary depth. |
| [Finding](#finding) | [C917 v50 adjustment](../../claims/Yin_C_G0917_v50.md#adjustment) | Rational local roots, signs, global generator and Galois stability. |
| [Finding](#finding) | [C917 v50 primes](../../claims/Yin_C_G0917_v50.md#primes) | Distinct residues, uniform bounds, splitting, grouping, principality, descent and disjoint supply. |
| [Finding](#finding) | [C917 v50 selection](../../claims/Yin_C_G0917_v50.md#selection) | Reservations, all hypotheses of the list estimate, lifts, (2), switching options and fillers. |
| [Finding](#finding) | [C917 v50 simultaneous choices](../../claims/Yin_C_G0917_v50.md#simultaneous) | Formula (3), processing order, preservation of earlier costs, uniform exponent and dyadic congruence. |
| [Finding](#finding) | [C917 v50 realization](../../claims/Yin_C_G0917_v50.md#realization) | One polynomial for the entire block, norm identity, coprimality, valuations, binary rank consequence and finite estimates. |
| [Finding](#finding) | [C917 v50 limits](../../claims/Yin_C_G0917_v50.md#limits) | Normalized ratio, \(N\to\infty\) qualification on line 281, measure and degree restrictions and scope of the obstruction. |
| [Finding](#finding) | [C917 v49 conventions](../../claims/Yin_C_G0917_v49.md#statement) | Fields, full power lists, ideal and logarithmic costs, invariances and comparison with (F). |
| [Finding](#finding) | [C917 v49 field](../../claims/Yin_C_G0917_v49.md#field) | Integer rings, action modulo two, real circular generators and signature module only. |
| [Finding](#finding) | [C917 v49 translates](../../claims/Yin_C_G0917_v49.md#amplification) | (G), coefficient comparison (1) and full list proof of (H), including signs, constants and odd length. |
| [Finding](#finding) | [C917 v49 interpolation](../../claims/Yin_C_G0917_v49.md#interpolation) | Entire interpolation and Salem proof, degree, irreducibility, threshold and every positive power. |
| [Finding](#finding) | [C917 v49 centered norms](../../claims/Yin_C_G0917_v49.md#norms) | (2)–(3) with both even powers, complete embeddings, phases and no degree cutoff. |
| [Finding](#finding) | [C917 v48 operator](../../claims/Yin_C_G0917_v48.md#operator) | Invertibility and both Euclidean operator bounds on every dyadic grid of size at least eight. |
| [Finding](#finding) | [C917 v43 grid](../../claims/Yin_C_G0917_v43.md#operator) | Symmetries, orthogonality, signed permutations and logarithm columns only. |
| [Finding](#finding) | [C917 v43 inverse](../../claims/Yin_C_G0917_v43.md#inverse) | Character calculation through the unconditional logarithmic inverse bound only. |
| [Finding](#finding) | [C917 v42 definitions](../../claims/Yin_C_G0917_v42.md#statement) | Specified \(W_n\), embedding and grid normalizations only. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Dyadic degrees, integral basis, ramification, group action and units at all required levels. |
| [Finding](#finding) | [C147 v65 splitting](../../claims/Yin_C_G0147_v65.md#splitting) | Odd primes congruent to one at the top conductor and their residue degrees throughout the tower. |
| [Finding](#finding) | [C901 v310 trace](../../claims/Yin_C_G0901_v310.md#sum) | Frobenius fixes a trace exactly when it preserves the inverse pair for the orders used here. |
| [Finding](#finding) | [C917 v44 norm](../../claims/Yin_C_G0917_v44.md#support) | Relative embedding calculation (3) at denominator one, checked independently of its grid restrictions. |
| [Finding](#finding) | [C917 v44 rank convention](../../claims/Yin_C_G0917_v44.md#statement) | Definition of unordered-pair valuation vectors and the quotient action only. |
| [Finding](#finding) | [C917 v43 hypotheses](../../claims/Yin_C_G0917_v43.md#statement) | Comparison with the size and avoidance conditions in (1) only. |
| [Finding](#finding) | [C917 v25 scale](../../claims/Yin_C_G0917_v25.md#dyadic) | Comparison with the true total measure and scale in (14) only. |
| [Finding](#finding) | [Xyl11](../literature/Xyl11/Yin_U001.md#xyl11-u001) | Least-prime bound for all the coprime residue classes, statement and substitution. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Eisenstein at two and integral monic factors in interpolation. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with full root list and no degree divisor. |
