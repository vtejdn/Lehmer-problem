---
author: Yin
---

# Independent review of the recovery of weights at roots of unity in C1006 v6

## Finding

I found the full conditional argument valid at the stated fixed exponents.
For all sufficiently large \(d\) the weights are rational and constant on each primitive order.
The additional hypothesis on the coefficients of \(U\) gives integral weights and the finite product in (3).
The example in the last section shows that (1) and (2) alone permit nonintegral weights.

I performed this review for Sheng Yin at `2026-12-31T01:14` UTC as a delegated agent in a fresh isolated context with no role in developing the proof.
The SHA-256 of the entire working file `mathematics/claims/Yin_C_G1006_v6.md` was `E490492DC0269E9B28A2CE3671D2B0D80DB6EFE33B9EB7499B14DB4921BD2BB3`.
The delegation supplied the scope, project context and earlier milestones.
I formed my findings from the statement and complete mathematical argument before consulting the two cited source units.
I used no prior review conclusion or author defense.
The references to other Claims in the opening give context, and the proof uses no result from them as a premise.

### Orders and the exterior estimate

The empty set gives \(C=0\) and \(U=1\), and orders one and two each have a single primitive root.
Ordering the prime factors bounds \(n/\varphi(n)\) by the telescoping product \(1+\omega(n)\).
First \(n\ll B^2\) by \(1+\log_2 n\ll\sqrt n\), and then summing \(n\ll L\varphi(n)\) gives (4).
The finite geometric expansions give the indicated negative sign in the exponent of \(\zeta^{-j}\) and the period \(T\).
In the cyclotomic argument monicity preserves divisibility on reduction modulo \(p\), and a common factor of \(\bar F\) and \(\bar G\) contradicts squarefreeness for \(p\nmid q\).
Iterating over prime factors of a unit representative therefore gives all primitive conjugates.
Equivariance makes a constant weight fixed by every embedding and hence rational.

The corrected function \(G\) has removable singularities at the roots and a finite limit at infinity, so \(G(R/w)\) is analytic through \(w=0\).
Each correcting factor has boundary modulus \(R^{-1}\).
Continuity of \(g\) and concentration of the normalized kernel give uniform boundary convergence of the real part of \(A\), sufficient for the maximum modulus argument on smaller disks.
At \(w=R/\zeta\) the kernel is centered at \(v\), and the canceled factor contributes \(-c_\zeta/(1-R^2)\) to the evaluation of \(G\).
The triangle inequality gives (5) also for zero weights.

Reduced fractions of denominator at most \(Z\) are separated by at least \(Z^{-2}\) in turns, and (4) leaves at most \(O(BL/Z)\) larger orders.
The two contributions \(Z^2w\) and \(BL/Z\) balance at the stated \(Z\).
Separation modulo one gives the minimum chord distance \(\gg (BL)^{-2}\), so near terms cost \(O(L)\) each.
On the outer shells the factor \(2^{-i}\) absorbs the growth of both arc terms.
At \(y_0\) the two resulting powers of \(d\) are \(\delta\) and \(h_0\), with \(h_0-\delta=(1-a)/3\).
The first circle thus gives (7) uniformly.

### Projection and the stabilizer

For \(p\nmid n\), writing \(T=p^eM\) leaves \(n\mid M\).
In the fiber over \(\zeta_n^u\) the prime-to-\(p\) component is uniquely \(\zeta_n^{p^{-e}u}\).
Each included order \(np^i\) with \(i>0\) supplies exactly \(\varphi(p^i)\) lifts of common weight by maximality of \(n\).
Their contributions cancel before any assertion about integral differences, even if those common weights have denominators.
This also covers \(e=0\) with an empty sum.
Reindexing the second projection by \(pk\bmod M\) gives the difference of the two integer terms in (1), and \(u=p^{e+1}j\) gives precisely \(M(w_{pj}-w_j)\).

The full projection gives \(Tw_j\in\mathbb Z[\zeta_n]\), and (8) gives \(M(w_j-w_l)\in\mathbb Z[\zeta_n]\) even for primes above \(X\).
Taking the greatest common divisor of \(T\) and these \(M\) retains exactly the powers in \(D\), so Bézout gives (9).
Each retained prime power occurs in some order bounded by (4), proving \(\log D\ll L^2\).
For \(p\le X\) with \(p\nmid n\), both \(M\) and \(D\) are prime to \(p\).
Reducing \(M D(w_{pj}-w_j)\) in \(\mathbb Z[\zeta_n]/p\mathbb Z[\zeta_n]\) allows cancellation of \(M\) by (9).
Division by the local unit \(D\) then gives divisibility by \(p\) at every place over \(p\).

Character orthogonality detects every translation changing the weights.
Each strict kernel intersection reduces the remaining size by a factor of at least two, so \(O(L)\) nonprincipal characters suffice.
Subtracting \(w_1\) makes \(D S_\chi\) integral by (9).
For \(p\le Y\) with \(\chi(p)\ne1\) and \(p\nmid n\varphi(n)\), the geometric sum shows that \(\chi(p)^{-1}-1\) divides the order of \(\chi(p)\), a divisor of \(\varphi(n)\), and is therefore invertible modulo \(p\).
Consequently \(\beta_\chi/p\) is integral in \(K=\mathbb Q(\zeta_{n\varphi(n)})\), so \(p^{[K:\mathbb Q]}\) divides the nonzero integer norm of \(\beta_\chi\).
Every conjugate is bounded in modulus by \(D\varphi(n)\max_j |w_j|\), so (7) and (11) give (12) after summing and including \(O(L)\) excluded prime factors.

The binomial coefficient proof gives \(\pi(x)\gg x/\log x\) since each prime contributes at most \(\log x\) to its logarithm.
For \(n\le X\), (4) gives \(n\le Y\) eventually, and the surviving primes occupy \(\gg n/L\) classes.
For \(n>X\), the strict margin \((1-a)/2-h_0=(4-7a)/6>0\) makes (12) negligible compared with \(\sqrt n/L\), while \(\sqrt n=o(Y)\).
Distinct unordered pairs of surviving primes up to \(\sqrt n\) give distinct products in \([1,n]\), proving (13).

### Cosets and the sieve

Equivariance propagates \(w_u=w_1\) to all translates, so each coset outside \(H\) gives a nonzero norm argument.
For each prime \(p\le Y\) in that coset, (10) applies to \(D(w_p-w_1)=D(w_u-w_1)\) even when \(p\mid\varphi(n)\).
Averaging the two translated logarithms over all embeddings gives the bound \(\log(2D)+2W_n\) per coset.
Hence \(W_n\ll L^4\) would leave \(O(L^6)\) exceptional primes including all prime divisors of \(n\).

The zero Fourier mode of \(F_V\) vanishes, and Parseval gives \(n|H|(1-I^{-1})\) for the total squared transform.
For additive order \(m>1\), lifting units onto \(\Gamma_m\) gives at least \(\varphi(m)/I\) frequencies in the orbit, canceling the index loss in Parseval.
Summing the geometric interval bounds over reduced numerators costs \(O(m\log(2m))\) for each denominator.
The divisor bound in the proof gives (14) uniformly in the coset and interval length, including composite \(n\).

The pointwise truncation error for \(j>k\) is \(\binom{j-1}{k}\le\binom{j}{k+1}\).
With \(\lambda=O(\log L)\) and \(k=\lceil(\log L)^2\rceil\), both factorial tails are \(o(YL^{-8})\) and the number of retained terms is \(\exp(O((\log L)^3))=d^{o(1)}\).
Ordering the exceptional primes gives the product lower bound \(1/(1+|\mathcal P|)\).
In the weighted count, nonunit multiples vanish and unit multiples permute the cosets.
Since \(a/2<1-a\), the resulting \(\sqrt n\,d^{o(1)}\) is \(o(YL^{-6})\).
Every surviving integer represents a member of \(H\), so (15) is at least half the unweighted count for a proper subgroup.
This excludes \(W_n\ll L^4\) on any such subsequence.

### Averaging and descent

Since \(By_0\to\infty\), the factor \(z/(\zeta-z)\) has modulus at most \(B\) at both radii.
Removal therefore preserves the \(O(L^4)\) logarithmic bounds on the respective good sets.
For orders \(m,l\) the full difference grid has multiplicity \(\gcd(m,l)\) and size \(\operatorname{lcm}(m,l)\).
Discarding zero differences before summing reciprocals also handles \(m=l\) and the singleton grid.
Division by \(\varphi(m)\) and (4) give \(O(L^3)\) at \(y=1/B\).
The primitive kernel average has mass one and is bounded above by the full grid average times \(m/\varphi(m)\).
Its bound \(O(L(1+B/m))\) on \(E\) gives exactly the two powers in (17) after multiplication by \(|E|d^hL^4\).

For fixed \(\epsilon>0\) as in the proof, \(h+a-1<0\) and \(m>d^{h+2\delta+\epsilon}\) make the error in (17) uniformly \(O(L^4)\).
The largest nonconstant \(n\) must eventually stay at or below that threshold, since any infinite exception contradicts the sieve.
Above it, constancy turns the average into an individual bound before removal.
The original integer sequence is used unchanged throughout.
The retained denominators at most \(d^s\) give spacing at least \(d^{-2s}\) and \(O(d^{2s})\) roots, recovering (18) from (5) and (7).
At \(s=1/4\) the logarithmic losses still fit \(L^4\).
Above that boundary each step decreases \(s\) by at least \((8-14a)/3-2\epsilon>0\), so the finite induction preserves uniformity.
This argument uses fixed \(1/2<a<4/7\) and gives no endpoint assertion.

### Integral prefix and scope

Inversion over multiples gives \(\sum_{n\mid m}e_m=b_n\) with support among divisors of the original orders.
Factoring \(1-z^m\) counts each root of order dividing \(m\) once.
The negative logarithmic derivative multiplied by \(z\) and the constant term determine the product uniquely in \(\mathbb Q[[z]]\).
Since \(BL=o(d/L)\), every possible exponent index lies within the stipulated prefix eventually.
Removing earlier integral factors preserves integrality through \(J\), and the next coefficient is \(-e_m\), proving the induction including negative exponents.

For \(X=c\,d/(BL)\), the inequality \(XL/B\to0\) ensures a prime \(X<q\le B\).
Orders \(1,q\) use exactly \(q\) roots, give \(t_j=\mathbf 1_{q\mid j}\) and satisfy both bounds with \(E\) empty and \(C_0=1\).
Here \(U=(1-z^q)^{1/q}\) has coefficient \(-1/q\) at degree \(q\).
This example establishes the need for extra information, leaving the shortest sufficient prefix undetermined.
Both circle estimates and all index congruences concern the same sum.
This finding establishes no transfer to a selected part of a general rational function and makes no Task determination.

### Source checks

Bel17 records irreducibility and the minimal polynomial degree on pages 6–7 of the author notes dated 12 April 2017, which identify the primitive conjugates used here.
Only integrality of elements of \(\mathbb Z[\zeta_n]\) is needed.
Ked07, Spring 2007, Theorem 4 on printed page 3 gives the required lower bound at modulus one with error exponent two since \(\operatorname{li}(x)\sim x/\log x\).
The two records support these attributions at statement scope.
I checked the local proofs of both facts and did not inspect the original source proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1006_v6.md#origin) | I checked the stated recovery problem and the distinction between contextual comparisons and premises. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1006_v6.md#statement) | I checked the two conclusions, fixed parameters, uniform bounds, congruences and extra prefix hypothesis. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1006_v6.md#orders) | I checked periodicity, the total order bound and the local proof of cyclotomic conjugacy. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_G1006_v6.md#poisson) | I checked the inverted disk, kernel normalization, boundary limit and residue factors in (5). |
| [Finding](#finding) | [Spacing](../../claims/Yin_C_G1006_v6.md#spacing) | I checked the arc counts, dyadic sum and uniform exponent in (7). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1006_v6.md#projection) | I checked merging, the denominator and every local divisibility assertion in (8)–(10). |
| [Finding](#finding) | [Stabilizer index](../../claims/Yin_C_G1006_v6.md#index) | I checked the character selection, norm, exceptional primes, prime lower bound and both size regimes in (11)–(13). |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G1006_v6.md#cosets) | I checked the conjugate average, prime count and uniform additive Fourier estimate (14). |
| [Finding](#finding) | [Sieve](../../claims/Yin_C_G1006_v6.md#sieve) | I checked both truncations and the contradiction with (15) for a proper subgroup. |
| [Finding](#finding) | [Second circle](../../claims/Yin_C_G1006_v6.md#average) | I checked removal costs, grid multiplicities, kernel averages and exceptional set losses in (16)–(17). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G1006_v6.md#descent) | I checked retention of the maximal order, the recurrence (18) and finite termination including equality at the threshold. |
| [Finding](#finding) | [Integral prefix](../../claims/Yin_C_G1006_v6.md#integrality) | I checked inversion, the formal identity, support and induction on coefficients. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1006_v6.md#limits) | I checked the fractional example and the limits on applying the implication. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I matched the recorded primitive minimal polynomial statement on pages 6–7 to the locally proved embedding description. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I matched the prime count in Theorem 4 on page 3 at modulus one to the locally proved lower bound. |
