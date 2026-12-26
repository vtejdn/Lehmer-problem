---
author: Yin
---

# Independent review of two determinant tests for Mahler measure

Sheng Yin is the human record author.
I reviewed both complete working proofs as an isolated Codex agent at `2026-12-26T02:35` UTC, with no role in developing either proof.
I formed my initial findings from the candidates and the relevant mathematical passages of their inputs before consulting the selected decisions, prior project findings and source inspection accounts.
The candidates themselves name earlier work and reviews.
I received no development discussion or defense and used no earlier verdict to establish a step.
The two findings concern intermediate claims only.

<a id="gram"></a>
## Integral Gram blocks

I found no gap in the statement, construction or limiting conclusions of [C209 v2](../../claims/Yin_C_G0209_v2.md#statement), working SHA-256 `6CCAA392CCAD63B6FFDFF00915B7C1CDA97B941084A287AA74940A114461A783`.
The modular assertions and finite cost estimate hold for every monic reciprocal \(P\) of positive degree as stated, including repeated roots.
The passage to Mahler measure uses the squarefree hypothesis in the upper bound.

For \(D=\operatorname{diag}(q_i)\), the independent columns \(q_i t^i\) give \(A=D^2\), \(VA^{-1}V^*=N\) and \(Pv_0/q_0=P\).
Injectivity of multiplication by \(P\) gives \(T_N>0\), and \(D^{-1}QD^{-1}=T_N+E\) with \(E\) the positive semidefinite Gram matrix of the scaled residuals.
The extra logarithmic cost is between zero and \(\operatorname{tr}(T_N^{-1}E)/(2N)\), hence at most \(\max_i\|r_i/q_i\|_2^2/(2\lambda_{\min}(T_N))\).
The finite geometric series leaves precisely \(e_i(1-P^*P/H)^m\).
Its squared modulus is bounded by one and tends to zero off a finite set on the circle, so orthogonality and dominated convergence justify the coefficient norm approximation even with circle zeros.

At step \(j\) the previous columns fix \(M\) before \(q_j\) is enlarged.
The adjoint identity \(\langle r_i,P^*w_j\rangle=\langle Pr_i,w_j\rangle\) gives the required sign and coefficient rows.
Multiplication by the monic \(P\) preserves independence of the residuals over every residue field, and the interval contains all the resulting rows in full.
Consequently any column of cross terms can be prescribed at each prime dividing \(M\), including primes dividing earlier scales.
At primes in \(S\) the old block is the identity and the new cross terms can all be set to zero.
At each prime dividing \(\det Q_j\) the kernel is a line, and pairing the first block equation with its generator \(z\) forces the last coordinate to vanish when \(z^Tc\ne0\).
The last equation then kills the remaining multiple of \(z\), also in characteristic two.
At every other prime the old invertible minor suffices regardless of the new diagonal.

The separated supports prevent the late coefficients from changing any cross term and make their squared norm contributions additive.
The two translates of \(P^*\) in \(P^*(1+t^d)\) overlap only at exponent zero, with both coefficients one.
This gives \(2h+2\), a unit modulo any odd prime dividing \(h\).
For \(p\nmid h\) the choice \(f=1\) already gives \(\|P^*f\|_2^2=h\not\equiv0\pmod p\).
Two squares represent each residue by intersection of the two sets of size \((p+1)/2\) for odd \(p\), and directly for \(p=2\).
When \(2\in S\) and \(h\) is even, \(P(1)\equiv0\) gives \(Q_{jj}\equiv r_j(1)\equiv1\pmod2\) independently of the choices.

With the earlier columns fixed, the prescribed residues stay unchanged as \(q_j\) varies in \(1+M\mathbb Z\).
After combining the residues by the Chinese remainder theorem, rounding costs at most \(M/2\) per free position and one at the final fixed position.
The support is fixed in this limit, so division by \(q_j\) makes the error arbitrarily small, also after multiplication by \(P^*\).
The coefficient \(-P(0)=-1\) at the new highest exponent maintains independence simultaneously at every prime.
The congruence on \(q_j\) enforces coprimality with each earlier scale, giving the asserted bound for \(A\).
This induction includes the empty initial block and \(M=1\).

A Smith entry of valuation \(b<a\) forces the corresponding coordinate to be divisible by \(p^{a-b}\), whereas \(b\ge a\) leaves the reduction free.
Unimodular changes commute with reduction, so summing the dimensions over depths counts the determinant valuation exactly.
This proves the signed formula with factor \(2N\) and the separate bounds for both matrices.

At window \(N+d\) the remainder matrix has the form \([I_d\ B]\).
The lower \(N\) rows of the shift basis are unit triangular, so the change from the kernel basis \([-B;I_N]\) is unimodular.
The identity \(\det(I_N+B^TB)=\det(I_d+BB^T)\) gives \(G_{N+d}=\det T_N\).
Root evaluation contributes \(|\operatorname{disc}P|\), and Hadamard retains all \(d\) factors \(N+d\) and exponent \(2(N+d-1)\) on \(e^{m(P)}\).
For the opposite bound each Gram–Schmidt residual is \(Pg_i\) with \(g_i\) monic.
Reflecting each exterior factor preserves the circle modulus and makes the leading coefficient have modulus \(e^{m(Pg_i)}\ge e^{m(P)}\), counting multiplicities.
Thus the squared coefficient norm has the required lower bound.
The upper excess after normalization is at most
\[
  \frac{d\log(N+d)-\log|\operatorname{disc}P|+2(d-1)m(P)}{2N},
\]
which tends to zero for fixed \(P\).
A strict degree record is irreducible since a proper factorization would give a lower-degree positive competitor of no larger measure.
It is therefore squarefree in characteristic zero, and reciprocity is already assumed in the application.

The finite set \(S\) may vary before each construction.
Even at \(N=d\) the rank bound holds, but the cost comparison there is with the finite Gram determinant.
The argument gives no uniform control of the number of contributing primes and depths or of the sizes and supports of the lifts.
I compared the Gram test with (4)–(7) of `Yin_C_A1203_v1` and its motivation in lines 105–130 of `Yin_L_A0168_v1` in `yin-math-research` at `97caa03d6c425d56795f6a49e727ff8dcb6afaf3`.
Only the form of the test is taken from there.
The global infimum formula and any prior assessment of it are unnecessary for this proof.

<a id="walk"></a>
## Biased binary walk

I found no gap in the full logarithm, uniform limit, calibration or return calculation of [C935 v1](../../claims/Yin_C_G0935_v1.md#statement), working SHA-256 `BD34EA7BB2E3F0659C50AE6DB3A4B94CDC54784AC2C05BEA878994D3CD952554`.
The result concerns the same bias and level for both members of the pair.

The unit condition makes multiplication by \(\alpha\) an automorphism of the additive order, including for roots of unity.
The generators \(t,ta\) recover \(a\), whose conjugates generate that order.
Translation-independent increments therefore sum to a homomorphism, and \(P(1)\ne0\) kills its value on \(a\).
Only the height increment survives, so biases cancel on closed paths.
At \(s=\log 2\) multiplication by eight gives exactly the displayed integral coefficients and shifts each full logarithm by \(\log 8\).

In coordinates \(t^j(x,0)\), multiplication on the left by \(a\) adds \(\alpha^{-j}\) to \(x\).
Fourier transformation gives the forward weight \(b_j\) and sends the trace vector to the constant function at height zero.
Any \(d\) successive powers form a reversed power basis multiplied by a unit of the order.
Haar measure thus gives independent circle coordinates on each such block, and multiplication by \(\alpha^{-1}\) gives stationarity.
No ergodicity or independence beyond one block is required.

The inverse difference bound is \(1/(4c_rc_{r+p})\le1/(2c_r)\).
The product of the latter bounds is \(1/(r+1)\), and \(\|L_p-I\|\le1/2\) gives the claimed uniform error.
The continuous entries converge uniformly since Haar measure has full support.
At the trivial character the limit is \(1/2\), so the forward weights of \(C\) approach modulus one on sets of positive measure.
Constant vectors on \(N\) heights localized there give Rayleigh quotients for \(K_0\) arbitrarily close to \((N-1)/N\).
Hence \(\sup\sigma(K_0)=1\) and the real part is not positive semidefinite for nonzero bias.
Indeed a positive comparison \(D-W\) dominating coefficients as in A1889 would force a nonnegative form by testing \(D-W\) on the componentwise absolute value of each vector.
The identities \(LC=B\) and \(C^*LC=I-L\) give (2) in the stated order.

I checked the ordinary determinant convention of MS24 and the bounded product argument retained in FK52 U001, including its extension beyond factors to a finite von Neumann algebra with a faithful normal tracial state.
Differentiating the resolvent integral and using cyclicity gives the traced log derivative along positive invertible paths.
In the positive sandwich argument \(R_\varepsilon\ge H\) and
\[
 R_\varepsilon(K+\varepsilon I)R_\varepsilon-HKH
 =\varepsilon H^2+2\varepsilon^2H+\varepsilon^4(K+\varepsilon I)^{-1}
\]
is positive and tends to zero in norm.
A positive approximation from above is squeezed between its limit and that limit plus a vanishing scalar, so regularized trace monotonicity and spectral convergence give determinant convergence even at zero.
Unitary polar decomposition in the finite algebra then gives the bounded product formula.
The group trace meets these hypotheses also for torsion units, and equality of the traced moments of \(T^*T\) and \(TT^*\) gives adjoint invariance including the mass at zero.
I used the local source inspections for FK52, printed pp. 522–524 and 528–529, and MS24, arXiv:2406.15922v1, without reopening either primary source.

For the regularized functions the differentiated resolvents are locally dominated by integrable multiples of \((\varepsilon+x)^{-2}\) and \((\varepsilon+x)^{-3}\).
Cyclicity places \(I-T^*S^{-1}T=\varepsilon(\varepsilon I+T^*T)^{-1}\) between \(T'\) and its adjoint, leaving the trace of a product of positive operators.
Height rotations fix the trace vector, rotate \(X\) and make the boundary values constant for both polynomials.
Comparing the center with the boundary mean and decreasing the regularization gives the two lower bounds, since the spectral logarithms are bounded above at each fixed \(z\).
In particular \(\ell(I-zC)\) is finite.
Factoring \(I-X^n\) and rotating each factor gives exactly \(n\ell(I-X)\).
The quadratic form bound by \(2(I+A^*A)\) gives the stated upper bound with \(\log 2\).
The diagonal of \(|C^n|\) uses denominators \(L(1),\ldots,L(n)\) at height zero, which yields (3) and \(\ell(I-C)=0\).

The logarithmic singularity of \(\log|1+v|\) is square integrable, and subtracting \(\log|1-v|\) from \(\log|1-v^2|\) gives mean zero by Haar invariance under squaring.
Thus \(\ell(C)=-\log4-q_\alpha\le-\log2\).
The diagonal logarithm is 2-Lipschitz on \([1/2,1]\), so \(|q_\alpha-q_r|\le1/(r+1)\) for \(r\le d\).
A common primitive root of sufficiently large prime order compares any two truncations.
It follows that \(q_r\) converges and \(|q_\alpha-q_\infty|\le2/(r+1)\) for \(d\ge r\).

The truncated \(Y_j\) uses indices \(j,\ldots,j+r\).
For \(n+r\le d\) disjoint windows are independent and at most \(n(2r+1)\) ordered covariance terms survive, each bounded by an absolute constant.
Restoring both variables and means costs at most \(2/(r+1)\).
By (3) and the Lipschitz bound for the positive part, for every \(z>0\),
\[
 0\le \ell(I-zC)-(\log z+\ell(C))_+
 \le \frac{\log 2}{n}+\frac{2}{r+1}+M\sqrt{\frac{2r+1}{n}} .
\]
This tends to zero with the stated \(n,r\), uniformly even when \(\log z\) is unbounded.
Applying it twice in (2) leaves at most one nonzero positive part and gives (1).

At the \(d-1\) sampling points the term of amplitude six alternates between its extrema and dominates the term of amplitude two.
The \(d-2\) intervening arcs give distinct roots, and the signs at 3 and 4 and reciprocity exhaust the degree with the remaining pair.
A monic integral factor omitting \(\beta\) has unit constant term and therefore omits \(\beta^{-1}\) as well.
For any of its roots the norm argument applies to every conjugate of \(\xi^{d-1}+\xi\), each of modulus at most \(2/3\).
Vanishing would give \(\xi^2=1\) and \(\xi^d=-1\), impossible for even \(d\).
Irreducibility and uniqueness of the exterior root preclude equal positive powers of distinct conjugates by Galois transitivity.
The cyclotomic powers remain primitive for odd \(p\) and have the same degree by the shifted Eisenstein test.
The triangle inequality in (1) now bounds the double supremum by twice the degree-\(d\) error.
The initial measure is \(\log\beta\in(1,2)\) because \(3<\beta<4\), and the pair supplies no shrinking records.

At zero bias the rotation by \(\pi\) gives the symmetric spectral law.
Finiteness from (2)–(3) and monotone convergence justify the even return series up to the spectral endpoints.
In \((B^*)^nB^n\) each pair of words has weight \(4^{-2n}\), giving \(4^{-n}\) times the coincidence probability after counting \(2^{2n}\) pairs.
The common factor \(\alpha\) in the additive coordinates cancels.
This is one height path, so the calculation supplies no separate bound on the proposed finite core or on the cost of an integral multiple.
The calibration excludes a fixed positive separation by this scalar test, leaving open uses of a vanishing difference.

For the choice of test I compared portions of the cited statements of Yin's A1886, A1889, A1890 and A1891 v1 and the triangular factorization in A1888 v1 at the same fixed source commit as above.
In particular the iteration and two triangular factors are justified here without transferring an estimate based on independence at arbitrarily many sites.
I relied on no proof or review status from that repository.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Gram](#gram) | independently reviewed |
| [Walk](#walk) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Gram](#gram) | [Statement](../../claims/Yin_C_G0209_v2.md#statement) | All inputs, frame and coefficient recovery, simultaneous congruences, coranks and cost in (1). |
| [Gram](#gram) | [Cost](../../claims/Yin_C_G0209_v2.md#cost) | Determinant perturbation and Laurent approximation at fixed \(P,N\). |
| [Gram](#gram) | [Construction](../../claims/Yin_C_G0209_v2.md#construction) | Full induction, all primes including two, separated supports, simultaneous lifting and rounding. |
| [Gram](#gram) | [Limits](../../claims/Yin_C_G0209_v2.md#limits) | Smith depths, both finite bounds, fixed squarefree limit, strict records and limits on uniformity. |
| [Gram](#gram) | [C209 v1 statement](../../claims/Yin_C_G0209_v1.md#statement) | Part A, monic squarefree hypotheses and total measure normalization. |
| [Gram](#gram) | [C209 v1 argument](../../claims/Yin_C_G0209_v1.md#argument) | Section 2, saturated kernel and dual determinant at window \(N+d\). |
| [Gram](#gram) | [Root estimate](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Section 3, equation (2) with the full discriminant and dimension factors. |
| [Gram](#gram) | [C209 v1 decision](../../claims/Yin_C_G0209_v1.md#decision-complete-retained-proof-adoption) | Selection of the finite identities only. |
| [Gram](#gram) | [R502](Yin_R_G0502_v1.md#orbit-gram-current-finding) | Compared the self-review on the kernel equality and root bound only. |
| [Gram](#gram) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9) and the proper factor argument for irreducibility in the reciprocal range. |
| [Gram](#gram) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record passage only. |
| [Gram](#gram) | [R1890](Yin_R_G1890_v1.md#finding) | Compared the independent finding on strict decreases and the lower-degree competitor. |
| [Walk](#walk) | [Statement](../../claims/Yin_C_G0935_v1.md#statement) | Group, walk, integral scaling, potential classification and both suprema in (1). |
| [Walk](#walk) | [Critical norm](../../claims/Yin_C_G0935_v1.md#critical) | Fourier coordinates, finite independence, iteration, norm endpoints, real part and (2). |
| [Walk](#walk) | [Logarithms](../../claims/Yin_C_G0935_v1.md#logarithms) | Bounded products, trace regularization, rotations, power factorization and (3). |
| [Walk](#walk) | [Uniformity](../../claims/Yin_C_G0935_v1.md#uniform) | Mean, second moments, finite covariance count and uniform estimate for all real biases. |
| [Walk](#walk) | [Calibration](../../claims/Yin_C_G0935_v1.md#calibration) | Root count, irreducibility, degree preservation and simultaneous level and bias comparison. |
| [Walk](#walk) | [Scope](../../claims/Yin_C_G0935_v1.md#scope) | Choice of test, balanced spectral series, single path and limits of the negative conclusion. |
| [Walk](#walk) | [C289 v1](../../claims/Yin_C_G0289_v1.md#statement) | Order, semidirect law and generators only. The torsion case is checked locally. |
| [Walk](#walk) | [Left action](../../claims/Yin_C_G0289_v1.md#binary-law-group-lift) | Coordinate convention for \(a,t\) before the change of variables. |
| [Walk](#walk) | [C289 v1 decision](../../claims/Yin_C_G0289_v1.md#decision-isolated-whole-review-adoption) | Scope of the selected nontorsion model. |
| [Walk](#walk) | [R537](Yin_R_G0537_v1.md#current-group-folner-finding) | Compared the self-review only for the left action. |
| [Walk](#walk) | [R545](Yin_R_G0545_v1.md#f-g290) | Compared the independent finding at the same left-action interface. |
| [Walk](#walk) | [FK52 inspection](../literature/FK52/Yin_U001.md#source-and-inspection) | Published edition, Theorem 1 and Lemmas 2–3, Lemma 5 and the extension on pp. 528–529. |
| [Walk](#walk) | [FK52 U001](../literature/FK52/Yin_U001.md#fk52-u001) | Retained ordinary bounded product proof and limits of source coverage. |
| [Walk](#walk) | [Bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative, positive sandwich and unitary polar decomposition including zero determinants in a finite tracial algebra. |
| [Walk](#walk) | [MS24 inspection](../literature/MS24/Yin_U001.md#source-and-inspection) | Recorded edition and inspection of the definition. |
| [Walk](#walk) | [MS24 determinant](../literature/MS24/Yin_U001.md#determinant-convention) | Tracial state, absolute value and full logarithmic integral including a possible atom at zero. |
| [Walk](#walk) | [C147 v229](../../claims/Yin_C_G0147_v229.md#records) | Compared the integral multiple objective after (8) only to delimit the conclusion. |
