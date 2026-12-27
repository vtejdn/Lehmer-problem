---
author: Yin
---

# Independent review of sliding residuals for periodic lifts in C933 v166

## Finding

At 2026-12-27T09:48 UTC I found no mathematical gap in the full [statement and argument of C933 v166](../../claims/Yin_C_G0933_v166.md#statement).
The obstruction holds for a single lift used on every window, with a separate real fit on each window.
I also verified the prime action, the forcing formulas, the divergence in (26) without a coefficient hypothesis and the estimate for sums of intervals before changing representatives.
This is an intermediate proof review.
It supplies no forcing of bounded scaled cost and gives no Task verdict.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, the original question, the requested checks and the main agent's startup facts.
I checked all 720 lines and 40,713 bytes of `mathematics/claims/Yin_C_G0933_v166.md` with SHA-256 `C6C6979BAA4FF9E1BD2DAF4AF0215CDA5ED1A5B964E0BE2D8FAFA021E86ABEE5`.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld, including a direct check of the binary cell count from the statement of C281.
I then compared the selected input decisions, the retained C281 argument following its history, the relevant source evidence and the earlier findings and bindings for those inputs.
I used no development dialogue, author defense or concurrent review of v166.

### Fixed lift, cells and deletion

The end coefficients determine a bilateral solution from any \(d\) successive entries over the reals and modulo one.
Every root of \(P\) is nontorsion by irreducibility and positive measure, so the cyclic real matrix \(P(S)\) is invertible.
Its integral output makes every lift rational.
Bounded measure bounds the coefficient length by \(2^d e^\mu\), so positive measures tending to zero force \(d\to\infty\).
Voutier gives \(1/\mu=O(\log^3(3d))\) for the total measure.
The normalization \(1/L\) in (1) counts each squared coordinate with total weight one and gives \(R_L(y)\le\|y\|_2^2\).

The two lower bounds in (2) give \(U_0\ge d\Lambda^{18+\epsilon}\), \(H\gg d\Lambda^{14+\epsilon/2}\) and \(k^2N/U_0=O(\Lambda^{-9})\).
The two margins of adjacent extended cells have combined length below \(H\) eventually, so no position belongs to three extensions.
For a fixed \(J\) of length at most \(L/2\), the \(L-|J|+1\) containing starts are distinct modulo \(n\), even at \(L=n\).
In each containing window use its own fit restricted to \(J\).
Summing over the extensions first costs at most twice that window's error, which gives \(\sum_i e_{J_i}\le4R_L\).
Thus the number of bad cells and the number of batches of good cells are both \(O_C(\Lambda^4)\), using disjoint pairs of consecutive batches for the second count.
There are good cells since \(n/H\ge k\Lambda^4\), and the number of batches is at most \(k\) eventually.

Within a batch the same bits act on every residual.
Summing individual variances needs no independence between output positions.
The input to each output lies inside its extension and each residual square occurs at most \(N\) times there, giving total variance at most \(Nq/4\).
The half-open cells in C281 have real width one and complex coordinate widths \(1/\sqrt2\).
A same-cell nonzero difference would have every conjugate of modulus below one, contradicting its nonzero integral norm.
Centering at half the orbit sum gives radius \(N\max(1,|\beta|)^{N-1}/2\) at each embedding and yields at most \((4N)^d e^{(N-1)\mu}\) cells with each complex place counted twice.
The logarithm of this bound divided by \(N\) tends to \(1/10\).

At least half the words have squared deviation at most \(Nq/2\).
Within a residue class word differences kill the fitted recurrences and act integrally on the fixed lift.
Each selected difference from a common reference has squared norm at most \(2Nq\), hence absolute sum at most \(\lfloor2Nq\rfloor\).
With at most \(2n\) positions its encoding costs at most \(2Nq\log(4n+1)\le N/250\) in the logarithm.
Together with \(N/5\) for the residues this leaves a collision.
Removing \(X^j\) advances the zero interval by \(j<N\), leaving the full cell and the next \(kN\) entries.
This covers every further shift by the other batch factors.

In particular \(s\le b_0N/d=O_C(\Lambda^5)\), \(D+a<b_0N\) and \(\ell(f)\le N^{b_0}\le n^s\).
The largest loss \(ds^2\Lambda/\mu\) is \(O_C(d\Lambda^{14})=o(H)\).
On a window starting at any prescribed index, \(f(S)\) kills its fit at that index and the residual has norm at most \(\sqrt{LR_L}\le n\) eventually.
This gives the required bound on \(w\) for arbitrarily large integral parts of the lift.

If there are bad cells, they occupy at most \(2HB=o(n)\) positions.
A run of good cells of length at least \(n/(2B)\gg_C U_0\) leaves a midpoint cell at the required distance.
With no bad cells any choice works.
In the convention \(X^{-i}\) for position \(i\), multiplication by \(P^s\) moves the first occupied position back by \(D\) and preserves the last.
The quotient for a deletion in \([l,r]\) is integral and supported in \([l+D,r]\).
Folding therefore preserves the chosen cell and erases just the selected portion of the current error.
There are at most \(n\) deletions, each using original entries or zeros.
An ordinary translate of the product has degree below \(n\) and coefficient length at most \(n^{s+2}\), and the same translation works for its quotient.
At termination every interval disjoint from \(I_*\) that meets the remaining support gives an indivisible portion as required in (10).

### One nonperiodic trajectory and the two ends

Translate the data on the integer line, including the monomial shifts of the periodic corrections.
Since \(P(S)v'=0\), the sequence \(z'=z^*-A(S)v'\) still satisfies \(P^s(S)z'=w^*\) and reduces to \(A(S)\xi\).
Also \(P(S)\xi=0\) on the line.
These facts suffice for every observation of the modified trajectory.

Here \(m>D\) eventually and \(J\) has length \(M=m+g+D-1\).
I checked the windows by addition of integer intervals.
\[
\begin{aligned}
J+[0,a]&=[1-m,g+D+a-1], & |J+[0,a]|&=T,\\
J+[0,m-1]&=I, & I+[0,a]&=I^+,\\
{}[1-m,g-1]+[0,D]&=J, &
[1-m,g-1]+[0,m-1]&=[1-m,g+m-2].
\end{aligned}
\]
The two \(D\)-vectors start at \(1-m\) and \(g\).
For a polynomial test of degree below \(D\), the term involving \(q_b\) ends by \(g+D+a-1\) and that involving \(u\) by \(g+m+D+a-2\).
Thus the bound on \(u\) is used only on \(I^+\).
All \(M\) cosine observations use \(I\) with the actual integer indices.
Only the corrections are folded in estimating their coefficients.

The quadratic form of v150 acts in dimension \(D=sd\).
Its determinant and integer count use \(D<n\), \(n\ge10\), \(\mu\le1\) and the stated radial separation.
For the reflected disk parameters the diagonal denominators are at least \(1/(12dn)\).
The off-diagonal distances contribute the nonzero integer discriminant and leave the factor \(r^{ds(s-1)}(\prod_i\max(r,|\beta_i|))^{-2s^2}\le1\).
Repetitions of reflected parameters are allowed.
The mean logarithm estimate gives \(\|p\|_V\ge e^{-3s}\) on nonzero integral tests.
At \(R_0=n^9e^{3s}\) the dual lattice thus has spacing at least \(n^9\), and the Gaussian count costs \(O(ds^2\Lambda)\) in the logarithm.
Covering the larger ball by translates centered at integral points costs at most \(D\log(1+2n^s)=O(ds^2\Lambda)\) more.
Subtracting the center preserves integrality.

Both \(pA\) and \(pG_\nu\) have degree below \(n\).
The coefficient sum costs at most \(\sqrt n\) times the quadratic mean at radius \(r\).
Removing \(p/P^s\) leaves respective supremum bounds \(e^2n^s\) and \(e^2n^{s+2}\).
Folding a monomial translate cannot increase this absolute sum.
The word difference costs \(2n^2\), the lift costs \(n\), and the corrections cost at most \(n\) copies of the second bound in (13).
The resulting test norm is bounded by \(e^2(2n^{s+7/2}+2n^{s+11/2}+2\rho n^{s+1/2})\le n^sR_0\).

The center ellipsoid has dimension \(d\), since its initial data solve \(P\).
The first \(d\) columns give the identity, so its diameter is below one and each offset is unique.
At a common point the offset difference \(h_{b_*}-h_b\) reduces to \(y_b-y_{b_*}\).
Bilateral uniqueness gives this identity for the respective sequences, making \(t_b\) integral.
If two end pairs coincide, their truncated difference is supported on \([1-m+D,g-1]\).
The last two interval identities above give (14) coefficient by coefficient on \([1-m,g-1]\), using the empty flanks, and both Laurent products vanish outside this interval.
The multiplicity of \(P\) in \(U\) is below \(s\) and is unchanged by clearing monomials.
Thus \(P\mid F_b-F_{b'}\), proving the multiplicity bound \(\mathcal N^2\).

### Averaging and subdivision

Evaluation at the \(d\) distinct roots multiplies the square root of the remainder Gram determinant by the modulus of the Vandermonde determinant, which is at least one.
The row lengths then give the upper bound \(T^{d/2}e^{T\mu}\).
The cube in the radius \(1/16\) ball gives the volume lower bound used in (15) after the change of variables by the inverse square root of the Gram matrix.
Opposite offsets lose at most \(2\pi^2\rho^2\) in the average cosine sum because \(M\le T\).
This use of v148 sets the radius directly and uses the new overlap count, independently of \(\ell(A)\).

The two Poisson means \(\mu/4\) give the characteristic function \(\exp((\mu/2)(\cos(2\pi u)-1))\).
For each starting index in \(J\), the \(m\) inputs contribute squared distances summing to at most \(E_I\).
This yields the lower bound \(M e^{-\pi^2\mu E_I}\) by linearity, even for overlapping windows.
The difference of two independent words doubles the exponent in the characteristic function.
Integration on \(\mathbb T^d\) detects equality of the integral remainder vectors and gives \(e^{-m\mu}Z_m(\mu)\).

The expected coefficient length is at most \(m\mu/2\), so conditioning discards mass at most \(1/(2n)\).
The conditional cosine mean loses at most \(M/n\) and each conditional residue probability is at most its unconditional value divided by \(\tau\).
Jensen's inequality at exponent \(\mu/2\), followed by squaring and Cauchy–Schwarz, bounds the squared conditional exponential mean by the product of the collision and overlap estimates.
The losses \(M\mu/n\) and \(-2\log\tau\) are bounded.
The volume and overlap losses apart from \(T\mu\) are \(O(ds^2\Lambda)\) since \(T<2n\).
The supremum in v136 controls both lengths \(m,M\) at the same intensity \(\mu\) for the original polynomial.
Dividing by \(M\mu\) loses at most
\[
 O\left(\frac{D+a}{m}+\frac{ds^2\Lambda}{m\mu}\right)
 +2\frac{p_P(\mu)}{\mu}=o(1)
\]
uniformly for \(m\ge H\), including the replacement of \(m/M\) by \(m/(m+g)\).

If an error survives, a fixed small multiple of \(U_0\) gives the radius of \(J_0\) with all three required margins.
Extending its single best fit once gives \(\mu\sum_{J_0}|u_i|^2\le2C\), so \(|u_i|\le n\) eventually and disjoint descendant energies add to at most \(2C\) after scaling.
The length of \(I^+\) is \(g+2m+D+a-2\), so containment in \(J_0\) implies \(g+2m+D\le n\).
Applying (11) with the strict margins defining \(\gamma,c_b\) excludes \(g\le\gamma m\) and, at scaled energy at most \(c_b\), \(g\le3bm\).

In the first subdivision an empty annulus out to \(r/2\) would give \(g\le\gamma r/20+1\le\gamma\lfloor r/4\rfloor\) with the required flanks.
The two centers are separated by more than twice \(\lfloor\gamma r/120\rfloor\).
A fixed number of generations thus gives a ball of scaled energy at most \(c_b\) and radius \(\gg_{C,b}U_0\).
In the second subdivision \(r\ge100bH\) gives \(m\ge25H\).
Two empty blocks on opposite sides would enclose the center with \(g\le2bm+1\), and the right extension \(m+D+a-1\le2m\) fits inside the ball.
The same extensions fit in the first subdivision since \(D+a=o(H)\).
Every other occupied block on the full side gives centers at distance at least \(m+1\) and disjoint children of radius at least \(r/(100b)\).
Before the last permitted subdivision the guaranteed radius is still at least \(100bH\).
The final radii are at least \(H\), so distinct centers require distinct bad cells even at a cut of the cycle.
The lower bound for their number is a constant times \((U_0/H)^{\alpha_b}\).
Since \(\alpha_b\to1\), the chosen fixed \(b\) contradicts \(B=O_C(\Lambda^4)\).

### Vanishing error, restriction to the unchanged cell and the prime action

The conclusion \(w^*=0\) also covers an initially empty support or a final deletion of all errors.
Invertibility here applies to the periodic real \(z^*\), giving \(z^*=0\).
All corrections vanish on \(I_*\), so (17) holds over the reals.
The individual recurrence \(f_i\) reproduces the lift throughout the cell and its reduction on the entire line by uniqueness at both ends.
The first \(l-a\) positions of \(A(S)Y\) are zero and this length exceeds \(\deg f_i\).
Since \(A(S)Y\) satisfies the recurrence of \(f_i\), these zeros propagate in both directions.
The minimal monic rational recurrence \(R\) divides \(A\) and \(f_i\), is integral by monicity of \(f_i\), and divides \(B_i\) since \(P\nmid A\).
Its constant coefficient is a unit and \(1\le h<N\) since \(x\ne0\).

The map \([F]\mapsto F(S)x\) on \(\mathbb Z[X]/(P,B_i)\) is well defined and onto.
The source is the cokernel of multiplication by \(B_i\) modulo \(P\), of order \(\prod_\beta |B_i(\beta)|\).
At each \(\beta\) the coefficient of order \(j\) in \(f_i(\beta+t)\) is \(P'(\beta)^j B_i(\beta)\).
The derivative product has modulus at least one, so \(\ell(f_i)\le N\) and \(j<N/d\) yield (18) with an absolute constant.

The sequence \(Z=P(S)Y\) is integral by reduction modulo one.
Any annihilator \(F\) of \(Z\) satisfies \(R\mid FP\) and hence \(R\mid F\).
In particular \(Z\ne0\) and still has minimal recurrence \(R\).
A rational null vector for \(W_0\) would give a combination of degree below \(h\) vanishing on \(h\) consecutive indices, hence everywhere.
Thus \(|\det W_0|\ge1\).
With \(t=l-h-d+1\ge h\), reduction of the row index gives \(W=V_tW_0\) of size \(t\) by \(h\).

For any monic integral polynomial the shifted coefficient vectors and the columns obtained by freely specifying the high coefficients are integral bases of the same remainder kernel.
Writing the remainder matrix as \([I\ C]\) gives equal Gram determinants from \(\det(I+C^{\mathsf T}C)=\det(I+CC^{\mathsf T})\).
Each successive square root ratio is the minimum coefficient norm of the polynomial times a real monic multiplier of the requisite degree.
Reflecting each exterior factor preserves this norm and makes the leading modulus \(e^{m(R)}\) for \(R\).
Thus the product of the \(t-h\) ratios gives the required lower bound, including repetitions and without a smallness condition on \(m(R)\).

The residual matrix has size \(t\) by \(h+d\) and final input index \((t-1)+(h+d-1)=l-1\).
The open equation matrix has size \(h\) by \(h+d\).
Their product \(M'D_{h+d}^{\mathsf T}=W\) uses only positions of agreement of \(Y\) with \(y\) and internal equations of the fit.
Each residual square occurs at most \(h+d\) times, giving \(\|M'\|_{\mathrm F}^2\le(h+d)q\).
Conjugation by \((D_{h+d}D_{h+d}^{\mathsf T})^{-1/2}\) on the \(h\)-dimensional space bounds the determinant by the stated power of this norm times the open Gram determinant.
The kernel identity for \(P\) and the root evaluation estimate at length \(h+d\) give (19).
Since \(t-h\ge H/2\), even one positive-measure factor would contribute more than \(H/\log^3(3N)\) on the left by Voutier.
A linear factor has unit root, so this application uses degree at least two.
The right side is \(O(d\log^2(2d))\), forcing measure zero.
Kronecker gives precisely the allowed cyclotomic factors because \(R(0)\ne0\).

For prime \(n\), a root of order divisible by \(n\) would generate a field containing a primitive \(n\)-th root of degree \(n-1>h\).
Thus \(J_R\) is prime to \(n\) and \(S\) is a power of \(S^{J_R}\).
The relation \(R\mid(X^{J_R}-1)^h\) gives \((S-1)^h=0\) on all of \(H_x\).
For \(h=1\) the difference already vanishes.
Otherwise the surviving binomial coefficients in \(S^n-1\) are divisible by \(n\), and the factor after \(n(S-1)\) has a finite geometric inverse.
On the resulting \(n\)-torsion image of \(S-1\), the scalar \(P(1)\) is invertible when \(n\nmid P(1)\).
Adding the commuting nilpotent \(P(S)-P(1)\) preserves invertibility, so this image is zero.
Either divergence assertion now follows by excluding a bounded subsequence.

### Forcing and the prime determinant

There are \(p=L-d\) independent open equations.
The symmetric idempotent \(D_L^{\mathsf T}G_L^{-1}D_L\) projects onto their row space, giving (20) for every integral forcing, with all lifts covered by real cyclic inversion.
For the two impulses the zero lag contributes twice and the cross terms have negative sign.
The condition \(n-k\ge p\) removes all wrapped contributions from \(|j-i|<p\), also when \(2k=n\), in which case \(k\ge p\).
For a polynomial the coefficients occur at positions \(-i\).
The autocorrelation is even and \(n-r\ge p\) removes every extra lag, including equality at the boundary.
This proves (21) and (22).

Write \(Y_0=Kd^3\) for the lower endpoint of the prime range.
The central binomial valuation bound and the dyadic upper bound on the logarithmic prime product in C219 give \(\gg_Q Y_0/\log Y_0\) primes for sufficiently large fixed \(Q\).
In the determinant \(\prod_\beta |1-\beta^n|\) extract \(e^{n\mu}\) and put \(\rho_\beta=\min(|\beta|,|\beta|^{-1})\), \(\theta_\beta=\arg(\beta)/(2\pi)\).
Nonzero grid fractions at distinct primes are separated by at least \(1/(QY_0)^2\).
A neighborhood of radius \(1/(10Q^2Y_0^2)\) around each angle therefore excludes at most one prime.
Away from all grid points the remaining factor is \(\gg_Q1/Y_0\) by the sine bound when \(\rho_\beta^n>1/2\), and at least \(1/2\) otherwise.
Near zero the angle distance multiplies by \(n\) without wrapping and \(1-\rho_\beta^n\ge1-\rho_\beta\).
Thus in all cases the factor dominates a constant times \(|1-\rho_\beta e^{2\pi\mathrm i\theta_\beta}|/Y_0\).
These comparison numerators multiply to \(e^{-\mu}|P(1)|\ge e^{-\mu}\), including roots on the circle.
The upper bound uses two per factor.
This proves (23) before the choice of \(F\).

The shifts of \(P(S)^{-1}e_0\) generate the real inverse lattice modulo \(\mathbb Z^n\).
Applying \((S^k-1)F(S)\) therefore gives exactly \(H_{x_k}\).
The kernel of \(S^k-1\) consists of the \(|P(1)|\) constants in \(K_n\), since \(k\) is coprime to \(n\).
Each of \(S^k-1\) and \(S-1\) is a multiple of the other on this cycle since \(S\) is a positive power of \(S^k\).
When \(n\nmid P(1)\), summation onto the \(|P(1)|\)-torsion of the circle is surjective already on constants, giving the zero sum assertion by cardinalities.
The displayed real difference always has sum zero.

The first \(d\) entries inject the group into the companion torus.
The root columns diagonalize the forward companion matrix, so the kernel of \(F\) on this torus has order \(\prod_\beta|F(\beta)|\), nonzero as \(P\nmid F\).
Restricting to the injected group costs at most this factor, bounded above by \(\ell(F)^d e^{r\mu}\).
This gives (24).
Cyclic translation permutes the projected windows isometrically, so the direct sum triangle inequality for \(\sqrt{R_L}\) gives (25).
I read the contradiction immediately after (25) under the preceding size hypotheses \(r=o(n)\) and \(d\log\ell(F)=o(n\mu)\) on retained primes.
It uses growth of the subgroup.
The condition \(P\nmid F\) alone would allow \(F=X^n-1\) and zero cyclic forcing.

### Finite test and joined intervals

For (26) choose \(K>\max(1,2K_0)\) once.
The prime count exceeds \(d\) eventually, \(r<n/2\), \(r+p\le n\), and \(\Lambda=3\log d+O_{Q,K}(1)\) permits \(0<\epsilon<\delta\) in (2).
Every coefficient occurs separately as a first open equation.
The residual on that window has norm at most \(\sqrt{L\mathcal Q_L(F)}\).
Cauchy–Schwarz against the coefficient vector of \(P\) thus gives
\[
 \ell(F)\le(r+1)2^d e^\mu\sqrt{L\mathcal Q_L(F)}.
\]
Along a bounded scaled subsequence this gives \(d\log\ell(F)=O(d^2)=o(n\mu)\) by Voutier.
The loss \(r\mu\) is at most \(n\mu/2\), so (24) still gives \(\log|H_{x_1}|\ge(1/2-o(1))n\mu\).
In particular the point is nonzero and the quotient by \(d\log^2(2d)\) diverges.
Equations (22) and (25) would keep its scaled residual bounded, contradicting (3).

For a window \(W_t\), a covering copy restricts to a recurrence and a disjoint copy contributes zero.
Linearity leaves the sum of all partial copies inside one projection in (27), retaining their cancellations.
If the window extends past the left endpoint of a contributing copy, the local index is at most \(L-2\).
At the right endpoint the same bound holds for the distance from that end.
After contraction, Cauchy–Schwarz at each position costs at most \(M_*\).
For fixed \((e,i)\) and offset \(j\in[0,L-1]\), the equation \(t+j=a_e+qn+i\) fixes \(t\bmod n\) and then \(q\) for the chosen representative.
This gives at most \(L\) occurrences even for a list making several turns, proving (28).
Subtracting an integral \(z\) changes the partial sum to \(b_t-z_{W_t}\) in (27) and leaves no such general bound by the old endpoint energies.

Finiteness at each bounded degree below the ceiling \(\log2\) and additivity give the strict record implication in v35.
At a strict decrease the minimizer has no removable zero, has leading and constant coefficients of modulus one and has no proper factor of positive measure.
After choosing the sign these are exactly the input properties needed here.
Forcing by a multiple of \(P\) gives an integral real inverse, and \(S^k(e_0-e_k)=e_{-k}-e_0\) explains the shift in the two-impulse example.
A centered lift gives \(R_L\le E(x)\).
Allowing independent representatives on each window would permit a real recurrence obtained from its first \(d\) entries, giving zero residual.
The proposed upper bound along shrinking records remains an additional requirement.

### Input evidence and source scope

I checked the selected decisions of the cited fixed Claims at the interfaces below.
The mathematical prefixes of v136, v148, v150 and v151 through their last mathematical lines match the digests recorded in the corresponding reviews.
I used the established v136 pressure theorem at (1), checking its normalization, supremum and order of limits against R2152 and R2153.
I checked the determinant and lattice count of v150 against R2249.
The periodic centered hypothesis and the coefficient bounds of the full v150 theorem are absent from this use of its counting estimates.
I checked the replacement bounds above.
I did not repeat the transitive proof audits of the pressure theorem or of the determinant and Gaussian summation formulas.
The current v66 mathematical prefix does not reproduce the whole-file digest in R2008.
I checked the two needed identities directly from the current Gram argument and compared their scope with R2008.
The self-review of C281 and the earlier reviews of other inputs supply no review of the new deductions in v166.

I found the recorded source evidence sufficient for the uses in this proof.
I used Smy08, arXiv math/0701397v2, printed pp. 322–327, for the total measure and the measure-one characterization with multiplicities on p. 322.
I accepted Vou96, author manuscript v1, Section 1, pp. 1 and 3–4, Corollary 2, at the statement scope \(d h(\alpha)>2/\log^3(3d)\) for a nonzero nontorsion number of degree at least two.
I used Mil22, Kea Books edition, Chapter 5, pp. 83–84, Lemma 5.9 and Theorem 5.10, for the primitive degree over \(\mathbb Q\).
I relied on the indicated local source inspections and did not reread the originals or independently audit their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v166 Question and method](../../claims/Yin_C_G0933_v166.md#origin) | I checked the proposed change from centered energy to one residual per window and the role of the motivating examples. |
| [Finding](#finding) | [v166 Statement](../../claims/Yin_C_G0933_v166.md#statement) | I checked the hypotheses, the fixed lift, both restrictions in (3), both divergence conclusions and the cubic range. |
| [Finding](#finding) | [v166 Fitted cells](../../claims/Yin_C_G0933_v166.md#cells) | I checked the extension multiplicities, simultaneous word count, trimming direction and all losses through (7). |
| [Finding](#finding) | [v166 Deletion](../../claims/Yin_C_G0933_v166.md#deletion) | I checked the choice of cell, quotient support, termination, the coefficient bound and restricted indivisibility. |
| [Finding](#finding) | [v166 Real subtraction](../../claims/Yin_C_G0933_v166.md#local) | I checked (10), all observation intervals and invariance of the error under one bilateral subtraction. |
| [Finding](#finding) | [v166 Integral ends](../../claims/Yin_C_G0933_v166.md#count) | I checked both dimensions, the enlarged radius, the translated corrections, (14) and the overlap count. |
| [Finding](#finding) | [v166 Pressure](../../claims/Yin_C_G0933_v166.md#pressure) | I checked the Gram volume, both Poisson identities, conditioning and uniform passage to (11). |
| [Finding](#finding) | [v166 Subdivision](../../claims/Yin_C_G0933_v166.md#branches) | I checked the common energy budget, both recursions, rounding, cell separation and (17) including empty support. |
| [Finding](#finding) | [v166 Short annihilator](../../claims/Yin_C_G0933_v166.md#order) | I checked bilateral continuation, minimality, divisibility, the quotient map and the absolute constant in (18). |
| [Finding](#finding) | [v166 Residual determinant](../../claims/Yin_C_G0933_v166.md#hankel) | I checked the integral Hankel minor, matrix sizes, Gram comparisons, (19) and the cyclotomic conclusion. |
| [Finding](#finding) | [v166 Prime action](../../claims/Yin_C_G0933_v166.md#action) | I checked nilpotence, the prime binomial expansion and the coprimality condition for constancy. |
| [Finding](#finding) | [v166 Forcing formulas](../../claims/Yin_C_G0933_v166.md#forcing) | I checked the projection and autocorrelation identities (20)–(22), including equality at the lag cutoff. |
| [Finding](#finding) | [v166 Cubic prime periods](../../claims/Yin_C_G0933_v166.md#primes) | I checked the exceptional primes, subgroup images, both kernel costs and the growth hypotheses used after (25). |
| [Finding](#finding) | [v166 Finite test](../../claims/Yin_C_G0933_v166.md#finite) | I checked all choices of coefficients in (26), recovery of their bound and the order estimate with half the main term retained. |
| [Finding](#finding) | [v166 Sums of intervals](../../claims/Yin_C_G0933_v166.md#joins) | I checked exact cancellation, endpoint indices, multiplicity across turns and the change of lift in (27)–(28). |
| [Finding](#finding) | [v166 Limits](../../claims/Yin_C_G0933_v166.md#scope) | I checked the sufficient condition on records, the two impulses and the restriction on representatives. |
| [Finding](#finding) | [v113 Periodic group](../../claims/Yin_C_G0933_v113.md#statement) | I checked the forward shift and the additive subgroup generated by all shifts. |
| [Finding](#finding) | [v113 Cyclic determinant](../../claims/Yin_C_G0933_v113.md#order) | I checked (6)–(7) including the factors near angle zero and the bound of one exceptional prime per root. |
| [Finding](#finding) | [v113 Generator](../../claims/Yin_C_G0933_v113.md#index) | I checked the cyclic inverse generator and the constant kernel on restriction to an image. |
| [Finding](#finding) | [v161 Open projection](../../claims/Yin_C_G0933_v161.md#statement) | I used only the Euclidean projection definition, which works for both allowed constant coefficients. |
| [Finding](#finding) | [v151 Centered energy](../../claims/Yin_C_G0933_v151.md#statement) | I checked the prime comparison at the stated centered energy scope. |
| [Finding](#finding) | [C281 v1 Binary residues](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the norm injection and the absolute bound (1) at length \(N\). |
| [Finding](#finding) | [v151 Local multiples](../../claims/Yin_C_G0933_v151.md#multiple) | I checked the shift after trimming and the extra positions needed for the product of factors. |
| [Finding](#finding) | [v151 Laurent deletion](../../claims/Yin_C_G0933_v151.md#deletion) | I checked the quotient convention and the restriction to intervals avoiding the chosen cell. |
| [Finding](#finding) | [v150 Periodic estimate](../../claims/Yin_C_G0933_v150.md#statement) | I identified the hypotheses that require a separate proof for the modified lift. |
| [Finding](#finding) | [v150 Weighted form](../../claims/Yin_C_G0933_v150.md#metric) | I checked the radius and the lower bound for integral tests. |
| [Finding](#finding) | [v150 Determinant](../../claims/Yin_C_G0933_v150.md#determinant) | I checked the reflected factors, discriminant and the exponent in (7). |
| [Finding](#finding) | [v150 Lattice count](../../claims/Yin_C_G0933_v150.md#integer) | I checked the dual norm, spacing, shell bound and dependence in (8)–(9). |
| [Finding](#finding) | [v150 Overlap method](../../claims/Yin_C_G0933_v150.md#overlap) | I checked the coefficient comparison and common offset construction with the new size bounds. |
| [Finding](#finding) | [v136 Pressure theorem](../../claims/Yin_C_G0933_v136.md#statement) | I applied (1) at the original frequency to both moving lengths using the supremum at fixed polynomial. |
| [Finding](#finding) | [v148 Finite identity](../../claims/Yin_C_G0933_v148.md#separation) | I checked the Laurent support and divisibility when both integral differences agree. |
| [Finding](#finding) | [v148 Evaluation and integration](../../claims/Yin_C_G0933_v148.md#volume) | I checked the root determinant for both lengths and the symmetric cosine bound at radius one sixteenth. |
| [Finding](#finding) | [v148 Poisson words](../../claims/Yin_C_G0933_v148.md#averaging) | I checked (7) and (9) before conditioning, including the integer observation multiplicities. |
| [Finding](#finding) | [v151 Subdivision argument](../../claims/Yin_C_G0933_v151.md#branching) | I checked both scales with the smaller initial interval and the extra right margin. |
| [Finding](#finding) | [v151 Order bound](../../claims/Yin_C_G0933_v151.md#order) | I checked (8) with one factor assigned to the unchanged cell. |
| [Finding](#finding) | [v116 Hankel minor](../../claims/Yin_C_G0933_v116.md#minimal) | I checked the null vector argument for the integral sequence after applying \(P(S)\). |
| [Finding](#finding) | [v66 Monic Gram estimates](../../claims/Yin_C_G0933_v66.md#gram) | I verified the kernel determinant identity and the lower inequality in (12) for arbitrary monic recurrences. |
| [Finding](#finding) | [v151 Difference operator](../../claims/Yin_C_G0933_v151.md#prime) | I checked the nilpotent factor and the binomial calculation through annihilation of the difference by the prime. |
| [Finding](#finding) | [C219 v9 Prime count](../../claims/Yin_C_G0219_v9.md#selection) | I checked the elementary prime count for a sufficiently large fixed ratio of endpoints. |
| [Finding](#finding) | [v163 Projected lists](../../claims/Yin_C_G0933_v163.md#lists) | I checked that the projections used as examples satisfy the open equations. |
| [Finding](#finding) | [v163 Preimages](../../claims/Yin_C_G0933_v163.md#reach) | I checked the dependence of the motivating translate coefficients on the preimage in the stated reciprocal setting. |
| [Finding](#finding) | [v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and reduction to monic irreducible units at strict decreases below the ceiling. |
| [Finding](#finding) | [Smy08 U001 Measure and Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the natural logarithm, total measure, multiplicities and exclusion of a zero root. |
| [Finding](#finding) | [Vou96 U001 Corollary 2](../literature/Vou96/Yin_U001.md#height) | I checked the degree and nontorsion assumptions for \(P\) and the positive-measure factor of \(R\). |
| [Finding](#finding) | [Mil22 U001 Primitive degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked the degree of a primitive root of prime order in characteristic zero. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | I checked the pressure normalization and the two successive length limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | I checked the unrestricted monic scope and uniform control of finite lengths. |
| [Finding](#finding) | [R2249](Yin_R_G2249_v1.md#finding) | I checked the independent evidence for the determinant and dual lattice inputs to v150. |
| [Finding](#finding) | [R2246](Yin_R_G2246_v1.md#finding) | I compared the support calculation for the two zero ends in v148. |
| [Finding](#finding) | [R2247](Yin_R_G2247_v1.md#finding) | I compared the dimension, volume and unconditional word averages in v148. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | I compared the self-reviewed half-open cell argument with the actual proof of C281. |
| [Finding](#finding) | [R2250](Yin_R_G2250_v1.md#finding) | I compared the derivative bound and prime action in v151. |
| [Finding](#finding) | [R2251](Yin_R_G2251_v1.md#finding) | I compared the separation and depth of the subdivisions in v151. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | I compared the lattice index, angular estimate and generator of v113. |
| [Finding](#finding) | [R2131](Yin_R_G2131_v1.md#finding) | I compared the minimality argument for the nonsingular minor in v116. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | I compared the kernel and reflection argument with the currently cited section of v66. |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | I checked the scope of the binomial prime count in C219. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict decrease argument for integer polynomials in v35. |
| [Finding](#finding) | [R2284](Yin_R_G2284_v1.md#finding) | I checked the projection convention and the scope of the reciprocal hypothesis in v161. |
| [Finding](#finding) | [R2287](Yin_R_G2287_v1.md#finding) | I checked the preimage qualification in the motivating example from v163. |
