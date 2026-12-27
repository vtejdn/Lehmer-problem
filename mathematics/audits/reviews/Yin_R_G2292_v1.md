---
author: Yin
---

# Independent review of the inverse Gram test in C933 v167

## Finding

At 2026-12-27T10:02 UTC I found no mathematical gap in the full [statement and proof of C933 v167](../../claims/Yin_C_G0933_v167.md#statement).
The line estimate is uniform over all finite Laurent supports and coefficient sizes along the stated shrinking sequences.
The cyclic conclusions hold for every allowed auxiliary length and actual period, with the additional hypotheses in the cyclotomic and prime cases.
The implication for Lehmer's problem still requires the proposed bounded cost construction.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v167.md`, lines 1 through 506, 31,952 bytes, SHA-256 `660C21047D87FB769558875C623B5490FD311EE48D1FB9E4D5B2DFA9FD18AD38`.
I received the fixed input, original objective, review questions and startup facts.
I cut the initial readings before the assessment histories and formed my first findings from the candidate and the mathematical inputs.
In C281 the selector link precedes that cut and the detailed argument follows the history.
I checked the count from the statement before inspecting the retained proof, the relevant input decisions, source evidence and earlier findings.
I used no development dialogue or author defense.
This intermediate review makes no Claim or Task decision.

### Lengths, projections and total residual

With the total natural logarithm, the root product bounds each coefficient of index \(j\) in absolute value by \(e^\mu\binom dj\).
Finiteness in bounded degree forces \(d\to\infty\).
A root of \(P\) is nonzero and nontorsion by the unit ends, irreducibility and positive measure.
Corollary 2 of Vou96 gives \(B<\lambda^3/2\) eventually, since degree times absolute logarithmic height is \(\mu\).
For fixed \(\eta>0\) the lower threshold for \(U\) is \(o(d^2)\).
The ceiling in \(k\) and floor in \(H\) give
\[
  H\sim U/k,\qquad
  H/(d\lambda^3 B)\ge (1-o(1))B^{\eta/2},\qquad
  k/B\longrightarrow\infty .
\]
Thus \(N=O(d\lambda)=o(H)\), \(H=o(U)\) and \(H\mu/(d\lambda^3)\to\infty\).
On the line the least permitted integral \(U\) fits every allowed \(L\).

The two end coefficients give a bilateral solution for arbitrary line forcing, including real initial data of any size.
Full row rank gives the orthogonal projection \(D_L^{\mathsf T}G_L^{-1}D_L\), whose squared output norm is (5).
For \(w^{(0)}_i=c_{-i}\), substituting \(v=-t-i-j\) in the product at \(t+i,t+j\) interchanges its two factors and gives exactly (1).
Only finitely many starts contribute.
For \(F=P\) the autocorrelation at \(j-i\) is the inner product of the two shifted coefficient rows, so the trace gives \((L-d)/L\).

Assume \(\mu R_L\le C\) on a subsequence and use a single lift for all fits.
A list of length at most \(L/2\) and at least \(d\) lies in at least \(L/2\) windows with distinct starts, also modulo \(n\) when \(L=n\).
Restriction of each fit bounds the shorter residual.
Since \(8N<H\) eventually, each position of a fixed window lies in at most two of the contained extended cells, counting their periodic copies where applicable.
Summing gives \((L/2)\sum_i e_{J_i}\le 2LR_L\), with finite subsums sufficient on the line.
This proves (6) and bounds the number of bad cells by \(4CB/q\).
The cycle has at least \(k/2\) cells, and the distant line cells have zero residual by the open equations.

### Two uses of binary words

In the norm grid of C281, unit real intervals and complex squares of side \(1/\sqrt2\) with half-open edges force every conjugate difference within one box to have modulus below one.
A nonzero algebraic integer has absolute norm at least one.
Centering at the half sum of the orbit gives the bound \((4N)^d e^{(N-1)\mu}\), with two real dimensions per complex place.
Its logarithm divided by \(N\) tends to \(1/10\).
Evaluation at one root identifies exactly the residues by minimality and monic division.

For a fixed \(6N\) block the observations through offset \(5N-1\) use residual entries only through offset \(6N-2\).
Summing the variances over outputs counts each squared entry at most \(N\) times with factor \(1/4\).
At least half the words have squared deviation at most \(Nq/2\).
In each represented class the difference from a selected member acts integrally on \(y\) and kills the fitted recurrence, so the residual differences are integral.
Their squared norms are at most \(2Nq\), which also bounds their absolute sums.
For \(s_0=\lfloor2Nq\rfloor>0\) the logarithm of the sign and magnitude count is at most \(s_0\log(2e(5N+s_0)/s_0)<N/100\) eventually.
The zero budget gives one list.
Together with \(e^{N/5}\) classes this is below \(2^{N-1}\).

If the resulting nonzero difference starts with \(X^j\), stripping it preserves divisibility by \(P\) and shifts the valid starts to offsets \(j,\ldots,j+5N-1\).
They include \(N,\ldots,5N-1\).
The trimmed polynomial has unit ends and order between \(d\) and \(N-1\).
The product of two successive such polynomials kills the difference of their bilateral extensions, which vanishes on \(4N-1\) positions.
This exceeds the product degree and both ends are nonzero, proving equality in both directions.
For a cell \([a_0,b_0]\) the enlarged block range lies in \([a_0-N,b_0+2N]\subseteq J_i\).
The first and last middle intervals reach \(a_0\) and \(b_0+N\), respectively.
The same bilateral extension thus gives the entire input needed by every word of degree below \(N\) on the cell.
Each such output obeys its recurrence and is fixed by any \(N\) consecutive values there.

For \(e_{J_i}<1/(2N)\) every admissible word difference gives integral outputs of modulus at most \(\sqrt{N e_{J_i}}<1\).
At most \(8CBN\) other good cells require observations.
Minimizing over disjoint \(2N\) intervals bounds the energy used per cell by \(4N e_{J_i}/H\).
For one common random word the sum of variances is therefore at most \(4CBN^2/H=o(N/\lambda)\), since \(BN\lambda/H=o(1)\).
This sum uses linearity across cells and requires no independence between them.
Among at least half the words the integral differences within each class have absolute sum \(o(N/\lambda)\) by the same norm argument.
There are at most \(8CBN^2\) positions, so a signed position or a padding symbol costs \(O_C(\lambda)\) in logarithm.
The resulting \(\exp(o(N))\) records per class force one distinct pair with identical observations, also when the list is empty.
Determination on each cell now proves the simultaneous vanishing for the untrimmed \(f\).

### Removing intervals and changing the size parameter

The multiplicity in \(f=P^sA\) satisfies \(s<N/d=O(\lambda)\).
With \(X^j\) supported at \(-j\), the forward shift multiplies the Laurent encoding by \(X\).
On the line \(f(S)y=P^{s-1}(S)A(S)w^{(0)}\), so its polynomial has exact \(P\)-multiplicity \(s-1\) when \(P\nmid F\).
Inverting \(X\) preserves the prime \(P\).
The initial support occupies \(O_C(BH)\) positions and a length \(N\) fit gives the uniform bound \(\sqrt{2CBN}\) on each error, since \(f\) kills the fit.
Both quantities are below \(n_*=d^5\) eventually.

For a nonempty divisible portion on \([l,r]\), the extreme exponents of its quotient lie between \(-r\) and \(-l-D\) because \(P^s\) has degree \(D\) and nonzero constant term.
Monic division after a translation gives an integral quotient.
On the cycle the original portion has length at most \(U/2\le n/2\), so folding that product gives exactly the desired entries even across the chosen origin.
Each erasure strictly decreases the support and keeps all surviving entries unchanged.
After translation to least exponent zero the product width is below \(n_*\) and its coefficient sum in absolute value is at most \(n_*^2\).
This gives (9) for fewer than \(n_*\) corrections, independently of their locations and of the size of the quotients.
The final local nondivisibility follows by termination.
On the line every subtraction preserves the nonzero class modulo \(P^s\).

### The local pressure inequality

Keep the same bilateral continuation of the fit on \(J_0\) throughout subdivision.
It is killed by \(P(S)\), so (10) holds on the integers even when this continuation is nonperiodic.
The fit bound gives \(\mu E_I\le2C\) and \(|u_i|\le\sqrt{2CB}\le n_*\) where needed.
The containment of \(I^+\) gives \(m\le M\le T<n_*\) and \(g<U/2\).

The metric and integer count in v150 use only \(P,s\) and the numerical size parameter.
The radius exclusion costs at most \(1/(2n_*)\) and \(D<n_*\), \(0<\mu\le1\) eventually.
For the product \(L_r=\prod_\beta\max(r,|\beta|)\) one has \(r^d\le L_r\le e^3\).
The geometric mean gives \(\|p\|_V\ge e^{-3s}\) for nonzero integral tests.
In the determinant formula the diagonal denominators are at least \(1/(12dn_*)\).
The distinct original roots supply the absolute discriminant from the ordered pairs, allowing coincidences after reflection.
The remaining factor \(r^{ds(s-1)}L_r^{-2s^2}\le1\) gives \(\det V\le(12dn_*)^{ds^2}\).
At radius \(R_0\) the dual spacing in the Gaussian sum is at least \(n_*^9\).
The shell bounds \((2j+3)^D e^{-\pi j^2 n_*^{18}}\) for \(j\ge1\) sum to less than one.
The factor \(R_0^D\sqrt{\det V}\) thus gives the logarithmic count \(O(ds^2\lambda)\) in (12).

For either product \(pA,pG_\nu\) its degree is below \(n_*\).
Orthogonality and Cauchy–Schwarz bound its coefficient length by \(\sqrt{n_*}\) times its quadratic mean at \(r\).
Factoring out \(p/P^s\) leaves numerators bounded by \(e^2 n_*\) and \(e^2 n_*^2\), respectively.
Shifting and summing coefficients in any one residue class modulo the actual \(n\) preserves the absolute sum bound.
This covers both \(n<n_*\) and \(n>n_*\).

The first \(d\) observations give the identity matrix and ensure injectivity at radius \(1/16\).
At a common point the offset of \(b_0\) minus that of \(b\) has the sign required for reduction to \((F_b-F_{b_0})(S)\xi\).
Propagation uses the two unit ends of \(P\).
Hence \(t_b\) is integral and \(|q_b|\le1/8\) on the first \(T\) positions.
For the two records the starts are \(1-m\) and \(g\).
The latest indices needed for \(u\) and \(q_b\) are respectively \(g+m+D+a-2\) and \(g+D+a-1\), exactly within the allowed intervals.
In units of \(\|p\|_V\) the contribution of the lift and corrections is at most \(2e^2 n_*^2(n_*^{5/2}+n_*^{7/2})\), and the offset costs at most \(e^2 n_*^{3/2}/8\).
Their sum fits \(R_0\).

Equality of two pairs leaves the truncated difference supported in \([1-m+D,g-1]\).
The product by \(P^s\) is supported in \([1-m,g-1]\) and uses only \(J\) there.
The offsets disappear, and the word difference sees only \([1-m,g+m-2]\), whose two flanks are empty of errors.
This proves the finite Laurent identity even for a periodic original list.
The middle polynomial is nonzero and has \(P\)-multiplicity below \(s\) by termination, forcing equal residues.
The overlap is bounded by the square of the count in (12).

Evaluation at the distinct roots of \(P\) has determinant modulus at least one.
The evaluated rows have norms bounded by \(\sqrt T\max(1,|\beta|)^T\), so the ellipsoid volume is at least \((8\sqrt d)^{-d}T^{-d/2}e^{-T\mu}\).
Pairing opposite offsets costs at most \(2\pi^2\mu/256\) in the exponent by the cosine addition formula and convexity.
This proves the displayed sum bound with logarithmic losses \(O(ds^2\lambda)\) beyond \(T\mu\).

A difference of Poisson variables of mean \(\mu/4\) each has characteristic function \(\exp((\mu/2)(\cos(2\pi t)-1))\) at frequency \(2\pi t\).
Each observation uses a length \(m\) segment inside \(I\), giving mean cosine at least \(e^{-\pi^2\mu E_I}\).
Squaring the characteristic function and integrating on the coefficient torus selects equality of residues with probability \(e^{-m\mu}Z_m(\mu)\).
For the cutoff event of probability \(\tau\), \(1-\tau\le m\mu/(2n_*^2)\le1/(2n_*)\).
The conditional mean loses at most \(2M(1-\tau)\) and the squared probability sum is bounded by the unconditional one times \(\tau^{-2}\).
Convexity at \(\mu/2\), squaring and Cauchy–Schwarz therefore give
\[
 e^{\mu M(e^{-\pi^2\mu E_I}-1/n_*)}
 \le \tau^{-2} e^{-m\mu}Z_m(\mu)\sum_b e^{\mu C_M(y_b)} .
\]
For every \(j\) in \(\{m,M,m_0\}\), including the record length used below, v136 gives \(\log Z_j(\mu)\le j p_P(\mu)\) with \(p_P(\mu)=o(\mu)\).
This supremum estimate needs no convergence rate in the length.
After division of the logarithmic inequality by \(M\mu\), the pressure loss is at most \(2p_P(\mu)/\mu\) and the counting loss is \(O(d\lambda^3/(H\mu))=o(1)\).
Also \(T/M=1+o(1)\) and \(m/M=m/(m+g)+o(1)\) since \(D+a<N=o(H)\).
This proves (11) uniformly over all tested blocks.

### Counting the surviving cells

For fixed \(C\), choosing \(\gamma\) sufficiently small forces \(g>\gamma m\) by (11).
For fixed \(b\), choosing \(c_b>0\) sufficiently small forces \(g>3bm\) if \(\mu E_I\le c_b\).
Both choices leave a strict margin.
Since \(\alpha_b\to1\), for each fixed \(\eta>0\) we can fix \(b\) with \((1+\eta/2)\alpha_b>1\) before varying the input.

In a ball of radius \(r\) comparable to \(U\), absence of a second center at distance in \((\gamma r/40,r/2]\) leaves a central block of length at most \(\gamma r/20+1\).
It has the required empty flanks for \(m=\lfloor r/4\rfloor\) and length at most \(\gamma m\) eventually.
The extra \(D+a\) positions fit because \(D+a=o(H)\) and \(H=o(r)\).
The two balls of radius \(\lfloor\gamma r/120\rfloor\) are disjoint and contained in the parent.
A fixed number of generations preserves comparability to \(U\) and yields more than \(2C/c_b\) disjoint balls.
By (10) one has scaled energy at most \(c_b\), inherited by every descendant.

For \(r\ge100bH\) the choice \(m=\lfloor r/(4b)\rfloor\) gives \(m\ge H\).
Empty intervals on both sides would enclose an occupied block of length at most \(2bm+1\le3bm\), with \(I^+\) inside the same ball since \(bm\le r/4\) and each extension costs at most \(2m\).
Thus one side gives at least \(\lfloor b/2\rfloor\) centers separated by \(m+1\) or more.
The child radii \(\lfloor m/3\rfloor\ge r/(100b)\) permit the stated floor of the logarithmic generation count, with every parent radius at least \(100bH\).
The final radii are at least \(H\), so centers are more than \(2H\) apart, also in cyclic distance since \(|J_0|<n/2\).
They occupy distinct bad cells.
Their count is bounded below by a fixed positive multiple of \(k^{\alpha_b}\), which dominates \(B\) since \((1+\eta/2)\alpha_b>1\).
This contradiction gives \(w^*=0\), impossible on the line under \(P\nmid F\).

### The cyclic order and the integral sequence

On a cycle all eigenvalues \(P(\zeta)\) at \(n\)-th roots are nonzero.
The inverse matrix is rational, so \(y\) is rational and \(P^s(S)z=0\) gives \(z=0\).
Thus \(h=A(S)y\) is the sum of the integral corrections and \(A(S)x=0\).
The map sending \(F\) to \(F(S)x\) factors onto \(H_x\) through \(\mathbb Z[X]/(P,A)\).
Multiplication by \(A\) on the power basis modulo \(P\) has nonzero determinant \(\prod_\beta A(\beta)\), giving the order of its cokernel in absolute value.
The order \(s\) Taylor coefficient of \(f\) at \(\beta\) is \(P'(\beta)^s A(\beta)\), bounded by \(N^{s+1}\max(1,|\beta|)^N\) for either leading sign.
The derivative product has modulus at least one.
Taking logarithms yields \((1+s)d\log N+N\mu=O(d\lambda^2)\) with an absolute constant.

On a good cell the original error \(w\) vanishes even if a correction crossed that cell.
Consequently the bilateral \(P^s\) extension of the first \(D\) values of \(h\) agrees through the next \(D\) positions beyond the cell.
If this extension is nonzero, every integral annihilator is divisible by \(P\) by the rational Bezout identity.
For \(m_0=\lfloor H/2\rfloor\), the first \(D\) outputs of any word of degree below \(m_0\) use at most \(m_0+D-1\) entries within the cell.
Equal records force the difference acting on the extension to vanish on \(D\) consecutive indices, hence everywhere.
Thus distinct residues have distinct records.

For these integral records the bound from all folded corrections is \(e^2 n_*^{2+1+5/2}\|p\|_V\le R_0\|p\|_V\).
The logarithmic count is \(O(d\lambda^3)=o(m_0\mu)\).
Cauchy–Schwarz applied to the residue masses restricted to the cutoff event gives at least \((1-1/(2n_*))^2 e^{m_0(\mu-p_P(\mu))}\) represented residues.
Since \(m_0\mu\to\infty\), its logarithm is asymptotic to \(m_0\mu\).
The contradiction proves \(h=0\) on every good cell without reserving any cell during deletion.

### Minimal recurrence, Gram bounds and prime periods

Take a trimmed local polynomial with leading sign chosen positive.
Its unit ends propagate the agreement of \(Y\bmod1\) with \(x\) in both directions since \(P\) divides it.
The sequence \(A(S)Y\) has \(l-a\ge N\) successive zeros and the same local annihilator, hence vanishes everywhere.
The minimal monic rational recurrence \(R\) has positive degree \(b<N\) since \(x\ne0\).
It divides \(A\) and the monic integral local polynomial with unit constant term, giving coprimality with \(P\), integrality and unit ends.
It kills \(x\) after reduction.
The sequence \(Z=P(S)Y\) is integral by reduction and has the same minimal recurrence since \(R\mid FP\) implies \(R\mid F\).
A singular first \(b\)-row Hankel minor would give a rational annihilator of degree below \(b\) by propagation of \(b\) zeros.
Thus the minor has absolute determinant at least one.

I checked both Gram statements directly in the current v66.
For any monic integral polynomial of degree \(j\), write its length \(v\ge j\) remainder matrix as \([I\ C]\).
The shifted coefficient columns and the columns of \(\begin{pmatrix}-C\\ I\end{pmatrix}\) are integral bases of its kernel by monic division.
The unimodular basis change and \(\det(I+C^{\mathsf T}C)=\det(I+CC^{\mathsf T})\) give the Gram identity.
On adding a shift the determinant ratio is the minimum squared coefficient norm of the polynomial times a monic real polynomial of degree \(v-j\).
Reflecting every exterior occurrence \(\beta\) by replacing \(X-\beta\) with \(1-\bar\beta X\) preserves the circle norm and makes the leading modulus the exponential of the total measure.
Orthogonality gives the lower bound from this coefficient alone.
Multiplication of the ratios starts from determinant one.
These finite arguments work for repeated roots and arbitrary measure, so the small measure condition elsewhere in v66 imposes no prior bound on \(m(R)\).

Writing \(W\) as the transposed length \(t\) remainder matrix for \(R\) times the first \(b\) rows of \(W\) gives the lower bound \(e^{(t-b)m(R)}\) for its Gram volume.
In \(M'D_{b+d}^{\mathsf T}\) the last index is \(t+b+d-2=l-1\), and each residual value occurs at most \(b+d\) times.
The squared Frobenius norm is at most \((b+d)q\).
Conjugating the quadratic form comparison by \(G_{b+d}^{-1/2}\) and applying the Gram identity to \(P\) gives
\[
 e^{(t-b)m(R)}
 \le (b+d)^{b/2}\sqrt{\det G_{b+d}}
 \le (b+d)^{(b+d)/2} e^{(b+d)\mu}.
\]
Only the last evaluation bound uses separability, for \(P\).
Since \(t-b=l-2b-d+1\ge H/2\), this proves \(m(R)\ll d\lambda^2/H=o(\mu)\) with an absolute constant.
If \(H/(d\lambda^5)\to\infty\), the bound is \(o(\lambda^{-3})\).
A positive measure irreducible factor would have degree between two and \(N\) by the unit ends and would contribute more than \(2/\log^3(3N)\) by Vou96.
The measure zero criterion now gives exactly a product of cyclotomic factors with repetitions allowed.

For fixed \(\delta>0\), \(0<\eta<\delta/3\) gives \(d\lambda^3 B^{2+\eta}=O(d\lambda^{9+3\eta})\).
The choice \(U=\lceil d\lambda^{9+\delta}\rceil\) fits below \(d^2\) eventually and yields \(H\gg d\lambda^{6+\delta-3\eta/2}\).
This proves the stated specialization on the line and permits the cyclotomic conclusion when \(U\le L\le n\).
At prime \(n\), any root order divisible by \(n\) would give a primitive \(n\)-th root in a field of degree at most \(b<n-1\), contradicting Mil22.
For the common multiple \(J_R\) given by the least common multiple of the orders, \(R\mid(X^{J_R}-1)^b\) and \(S\) is a positive power of \(S^{J_R}\) on \(H_x\).
Thus \(B'=S-1\) satisfies \((B')^b=0\) there.
For \(b=1\) the action is already trivial.
For \(2\le b<n\) the intermediate binomial coefficients are divisible by the prime \(n\), so the expansion of \(S^n-1\) is \(nB'\) times a polynomial with constant term one, invertible by a finite geometric sum.
On \(B'H_x\) the scalar \(P(1)\) is invertible when \(n\nmid P(1)\), since \(nB'=0\).
Adding the commuting nilpotent \(P(S)-P(1)\) gives an invertible endomorphism \(P(S)\) on this group.
Since \(P(S)\) annihilates the group, the group is zero.
It follows that \(B'x=0\).
Every bounded subsequence would therefore contradict nonconstancy, proving the prime divergence for arbitrary lifts.

### Input evidence and limits

I checked the selected decisions for the cited Claim inputs and compared the mathematical texts through their last lines with the working digests in the relevant findings.
The matching prefixes were 27,200 bytes for v136, 11,582 for v148, 14,591 for v150, 22,856 for v151 and 40,713 for v166.
I used the proved pressure estimate of v136 at its statement, checking its normalization, length supremum and order of limits against R2152 and R2153.
For the determinant and Gaussian inputs to the v150 count I used the scope verified in R2249.
I checked the applicable findings and bindings for v148, v151 and v166 and verified the adapted arguments above directly.
I used the current v66 calculation independently of any earlier working digest.
I did not repeat the transitive proof audits of the established inputs.

I found the local source evidence sufficient for these uses.
Smy08 U001 records the total logarithm, root product and Kronecker convention in arXiv math/0701397v2, printed pages 322–327.
Vou96 U001 records the author's arXiv v1, Section 1, Corollary 2, with the factor of the individual degree included.
Mil22 U001 records Lemma 5.9 and Theorem 5.10 in the Kea Books edition, pages 83–84, over the rationals for this application.
I used the recorded inspections without reopening the original sources or independently auditing their proofs.

For the use of v35, bounded degree and the ceiling \(\log 2\) give finite sets of candidates for the positive minima.
Failure of the gap gives infinitely many strict decreases below that ceiling.
At each such decrease a minimizing polynomial has unit leading and constant coefficients up to sign, since a zero root could be removed and a larger absolute coefficient at either end would cost at least \(\log 2\).
A proper factorization would give a lower degree positive measure factor by additivity.
These facts supply the required monic irreducible units after fixing the sign.
The line estimate excludes bounded scaled cost on any such shrinking subsequence.
The review establishes no construction of that cost and gives no verdict on the unrestricted alternatives.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v167 Method](../../claims/Yin_C_G0933_v167.md#origin) | I checked how the line argument removes the finite comparison's restrictions. |
| [Finding](#finding) | [v167 Statement](../../claims/Yin_C_G0933_v167.md#statement) | I checked both theorems, the allowed lengths, the trace example and both specializations. |
| [Finding](#finding) | [v167 Scales](../../claims/Yin_C_G0933_v167.md#scales) | I checked (4) through (6), the autocorrelation, the window multiplicities and the number of bad cells. |
| [Finding](#finding) | [v167 Local recurrences](../../claims/Yin_C_G0933_v167.md#local) | I checked the word count, the shifted equations, the overlapping extensions and both cell boundaries. |
| [Finding](#finding) | [v167 Common difference](../../claims/Yin_C_G0933_v167.md#common) | I checked compression into a single pair for all good cells with no dependence on the total span. |
| [Finding](#finding) | [v167 Deletion](../../claims/Yin_C_G0933_v167.md#erase) | I checked (7) through (9), Laurent divisibility, folded corrections and termination. |
| [Finding](#finding) | [v167 Pressure](../../claims/Yin_C_G0933_v167.md#local-pressure) | I checked (10) through (12), the auxiliary size, both records, the volume and every normalized loss. |
| [Finding](#finding) | [v167 Subdivision](../../claims/Yin_C_G0933_v167.md#branches) | I checked the two energy thresholds, interval margins, radii, generation counts and cyclic separation. |
| [Finding](#finding) | [v167 Integral outputs](../../claims/Yin_C_G0933_v167.md#vanish) | I checked the order estimate and the two incompatible counts for a nonzero extension of \(h\). |
| [Finding](#finding) | [v167 Rational recurrence](../../claims/Yin_C_G0933_v167.md#cycle) | I checked minimality, both determinants, the measure bounds, the prime action and divergence. |
| [Finding](#finding) | [v167 Scope](../../claims/Yin_C_G0933_v167.md#scope) | I checked the conditional use of the line theorem and the remaining construction. |
| [Finding](#finding) | [v166 Comparison](../../claims/Yin_C_G0933_v166.md#finite) | I used the earlier degree and length restrictions only to identify the change in scope. |
| [Finding](#finding) | [v166 Projection](../../claims/Yin_C_G0933_v166.md#forcing) | I checked the row projection and the sign of the unrestricted autocorrelation in (20) and (22). |
| [Finding](#finding) | [C281 v1 Binary sums](../../claims/Yin_C_G0281_v1.md#statement) | I checked the algebraic integer hypotheses and the bound for all binary word lengths. |
| [Finding](#finding) | [C281 v1 Norm grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the real and complex boxes and the absolute constant in (1). |
| [Finding](#finding) | [v166 Subtraction](../../claims/Yin_C_G0933_v166.md#local) | I checked the real continuation on the line and preservation of the integral error. |
| [Finding](#finding) | [v166 End records](../../claims/Yin_C_G0933_v166.md#count) | I checked the offset differences and which indices enter the two tests. |
| [Finding](#finding) | [v150 Test norm](../../claims/Yin_C_G0933_v150.md#metric) | I checked the radius and integer separation for the auxiliary size. |
| [Finding](#finding) | [v150 Determinant](../../claims/Yin_C_G0933_v150.md#determinant) | I checked the discriminant estimate with repeated reflected parameters. |
| [Finding](#finding) | [v150 Integer count](../../claims/Yin_C_G0933_v150.md#integer) | I checked (8) and (9) at the original radius in both applications. |
| [Finding](#finding) | [v150 Coefficients](../../claims/Yin_C_G0933_v150.md#overlap) | I checked the bounds in (10) for every translated quotient and after folding. |
| [Finding](#finding) | [v136 Pressure theorem](../../claims/Yin_C_G0933_v136.md#statement) | I used (1) at the total measure and the supremum over all positive lengths. |
| [Finding](#finding) | [v136 Length limits](../../claims/Yin_C_G0933_v136.md#limits) | I checked the fixed input order of limits for the uniform pressure consequence. |
| [Finding](#finding) | [v148 Laurent identity](../../claims/Yin_C_G0933_v148.md#separation) | I checked the support and multiplicity argument of (5) with the new integral differences. |
| [Finding](#finding) | [v148 Volume](../../claims/Yin_C_G0933_v148.md#volume) | I checked evaluation at simple roots, the cube bound and symmetric integration at radius one sixteenth. |
| [Finding](#finding) | [v166 Conditioning](../../claims/Yin_C_G0933_v166.md#pressure) | I checked (15), the cutoff losses and the two pressure lengths. |
| [Finding](#finding) | [v148 Word law](../../claims/Yin_C_G0933_v148.md#averaging) | I checked (7) and (9) for the cosine mean and the two residue counts. |
| [Finding](#finding) | [v151 Two subdivisions](../../claims/Yin_C_G0933_v151.md#branching) | I checked the changes of scale from the period to the parent interval. |
| [Finding](#finding) | [v151 Order](../../claims/Yin_C_G0933_v151.md#order) | I checked the quotient order and Taylor estimate (8) for either sign of the leading coefficient. |
| [Finding](#finding) | [v166 Hankel comparison](../../claims/Yin_C_G0933_v166.md#hankel) | I checked the residual determinant and its use after vanishing on a crossed cell. |
| [Finding](#finding) | [v66 Gram determinants](../../claims/Yin_C_G0933_v66.md#gram) | I verified the integral kernel identity and the lower bound in (12) directly for arbitrary monic integral inputs. |
| [Finding](#finding) | [v166 Prime action](../../claims/Yin_C_G0933_v166.md#action) | I checked the common power, nilpotence and invertibility on the image of the shift difference. |
| [Finding](#finding) | [v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the reduction to irreducible units in lines 317 through 334. |
| [Finding](#finding) | [Smy08 Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the root formula, height conversion, additivity and the measure zero criterion with multiplicities. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | I checked the strict lower bound for \(P\) and for each positive measure irreducible factor of \(R\). |
| [Finding](#finding) | [Mil22 Primitive roots](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the degree at a prime order over the rationals. |
| [Finding](#finding) | [R2152 Pressure review](Yin_R_G2152_v1.md#finding) | I matched the v136 input and checked the supremum and limit coverage. |
| [Finding](#finding) | [R2153 Pressure review](Yin_R_G2153_v1.md#finding) | I matched the v136 input and checked the unrestricted quantifiers and fixed input limits. |
| [Finding](#finding) | [R2246 Local identities](Yin_R_G2246_v1.md#finding) | I matched the v148 input and checked coverage of separation, volume and averaging. |
| [Finding](#finding) | [R2247 Local identities](Yin_R_G2247_v1.md#finding) | I matched the v148 input and checked coverage of the two unconditional formulas. |
| [Finding](#finding) | [R2249 Integral count](Yin_R_G2249_v1.md#finding) | I matched the v150 input and checked the determinant and dual lattice evidence. |
| [Finding](#finding) | [R2250 Subdivision](Yin_R_G2250_v1.md#finding) | I matched the v151 input and checked coverage of the two subdivisions. |
| [Finding](#finding) | [R2251 Order calculation](Yin_R_G2251_v1.md#finding) | I matched the v151 input and checked coverage of the order estimate. |
| [Finding](#finding) | [R2291 Earlier cyclic test](Yin_R_G2291_v1.md#finding) | I matched the v166 input and checked coverage of its local pressure, determinant, action and forcing formulas. |
