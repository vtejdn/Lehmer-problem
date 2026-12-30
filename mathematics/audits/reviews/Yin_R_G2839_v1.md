---
author: Yin
---

# Independent review of common averages and real completion in C993 v3

## Finding

At 2026-12-30T08:53 UTC I found **no mathematical gap** in the full [statement and proof of C993 v3](../../claims/Yin_C_G0993_v3.md#statement) at the working revision of 33,055 bytes with SHA-256 `232A2DF8A11400FCD06BDA908DCE06F00BAAB1A550EA4D200BBC9300C49AF202`.
The necessary conditions hold for every common Borel law in (1), and the strict spectral bound in (6) suffices for a single real polynomial.
The example separates positive semidefiniteness from existence of such a law.
Its measure stays bounded away from zero, and the construction from (6) gives no integrality.
This finding concerns the intermediate Claim alone and makes no Task decision.

Sheng Yin is the human author of this record.
I reviewed the candidate as a separate Codex agent in a fresh context and took no part in developing or repairing the proof.
I received the fixed input, the mathematical scope and requested checks, and the main agent's startup information.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then compared the relevant fixed decisions, review scopes, source units and cited primary passages.
I used no development dialogue, drafts, private materials or author defenses.
The [positivity question](../../strategies/Yin_S_G0001.md#next-discriminating-step-and-resumption-conditions) supplies context only.

### The two means and equal weights

The root product is one, so after removing inverse pairs away from \(1,-1\) the multiplicity at \(-1\) is even and the degree forces the same parity at \(1\).
The resulting parametrization by the compact cube of \(g\) angles includes repeated pairs and both endpoints.
The squared polynomial is determined by the even coefficients of \(C(z)C(-z)\), and each fixed formal logarithm coefficient is polynomial in the coefficients of \(C\).
All these functions are bounded and continuous on \(\mathcal U_d\).
In particular no choice of measurable labels for roots or assumption on atoms is needed.

For \(R=C-P\) both cross terms in the expected product have order at least \(k+1\), and the second congruence in (1) gives order \(2h+2\ge k+1\) after substitution.
At order \(2j\le 2h\), all terms involving an index below \(j\) vanish by induction, leaving \((-1)^j\mathbb E\bigl[([z^j]R)^2\bigr]\).
Reality forces each coefficient through \(h\) to vanish almost surely, and the finite intersection of these closed conditions contains the support.
On it the nonlinear terms in \(\log(1+R/P)\) begin at \(2h+2\), so the mean of the logarithm agrees through \(k\) even for odd \(k\).
Inversion gives the negative indices and \(t_{i-j}=t_{j-i}\) gives the stated Gram form.
Conversely a single matching list exponentiates to agreement through \(k\), and the product at \(z,-z\) gives agreement through \(h\) after squaring.

For each spectrum in the support, the sum of the \(g\) pair values \(y_i\) is fixed at \(S_1\) since \(\lfloor k/3\rfloor\le h\).
The other two sums have the required expectations since \(3\lfloor k/3\rfloor\le k\).
The half sums over all roots give measurable functions and prove nonnegativity, including the case \(S_1=0\) where every \(y_i\) vanishes.
For \(S_1>0\), fixing the sum \(s\) of two normalized entries makes the coefficient of their product \(2(2r+1)-3r(r+1)s\).
An unequal positive pair in a minimizer of smallest support would force this coefficient to vanish and allow a minimizer with smaller support.
Thus a minimum occurs at \(m\) equal positive entries and has value \((m-r)(m-r-1)/m^2\ge0\) by integrality.
The fixed sum permits multiplication by \(S_1^3\) before averaging, yielding exactly (3).

### The largest modulus and strict records

The scaled Chebyshev polynomial has leading coefficient \(2\cdot8^{-H}4^H2^{H-1}=1\), so alternation gives the required radial product bound, also for \(H=1\).
At the maximizing radius \(R<1\) there is no pole on the circle.
For \(0\le m<H\) the coefficient of degree \(m\) in \(AV\) uses only indices \(H+j-m\) with \(m<j\le H\), giving the bound \(2^H L\).
The constant Laurent coefficient of \(z^{-H}V\) counts each exterior occurrence with sign minus and every interior occurrence with weight zero.
This includes coincident bases and zero bases.
Combining the two bounds gives \(1\le 16^H L(2^{H+1}-2)/2\), and \(2^{H+1}-2\le e^H\) holds directly for \(H=1,2\) and follows from \((e/2)^3>2\) thereafter.
This verifies the local proof of (9).

Positivity on indices \(0,j\) gives \(|t_j|\le d\).
For \(k\ge4H\) the stride yields \(k/4\le n\le k\), and the omitted roots cost at most \((d-H)e^{nb/2}\).
Hence \(e^{nb/2}\le d(16e)^H\), giving the factor eight in the bound for \(kb\).
For \(k<4H\) one has \(kb<4MH\).
Using \(H\le2\mu/b\) and then \(k/d\to(1-\delta)/2>0\) gives both estimates in (4) with the stated dependence.

The coefficient bound at measure at most \(\log 2\) gives finiteness in bounded degree, so shrinking positive records have \(d\to\infty\).
Strict decrease excludes zero roots and reducibility, and a nonzero constant coefficient of modulus at least two would already cost \(\log 2\).
Smyth's theorem applies eventually to the nontorsion algebraic integer and gives reciprocity, hence even degree since neither fixed point of inversion is a root.
For \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^n)\) and \(\gamma=N_{K/L}\alpha\), all extensions of one embedding of \(L\) give equal moduli of \(\alpha\).
Taking the positive logarithmic part therefore commutes with summation over those extensions, and the unit \(\gamma\) has measure \(\mu/[L:\mathbb Q(\gamma)]\).
A proper subfield would contradict strict decrease even if this measure equalled \(\mu\).
Voutier's bound is on \(d\,h(\alpha)=\mu\), giving \(\log(2d)/\sqrt{d\mu}=O((\log(3d))^{5/2}/\sqrt d)=o(1)\).
Taking \(M=1\) eventually and summing exterior logarithms proves (5) with no bound assumed on their count.

### The integral family and its powers

For \(n=257^j\) with \(j\ge1\), the congruence \(n\equiv1\bmod 4\) gives \(k=(7n-3)/2\) in \([3n,4n)\).
The paired terms in (10) have absolute sum at most \(4+2\cdot115=234\) on the circle.
The central coefficient gives the two bounds \(7,475\), so Jensen's formula yields the asserted measure bounds and inverse pairing gives \(8n\) exterior roots.
Oddness of \(n\) gives the signs of the first three nonconstant terms of \(P_n\).
The formal logarithm gives moments \(8n,4n,14n\) at \(n,2n,3n\) and zero at all remaining positive indices through \(k\).
The three sets of nodes have total mass \(16n\), and the recurrence for \(\zeta^\ell+\zeta^{-\ell}\) gives \(-1/2,-7/4,11/8\), reproducing precisely these moments.
The constant and paired Laurent coefficients of \(f_n^\ell\) for \(\ell=1,2,3\) give (11), hence \((S_1,S_2,S_3)=n(8,20,50)\).
Here \(S_1S_3=S_2^2\) and \(m_*=16n/5\) lies strictly between \(r=\lfloor m_*\rfloor\) and \(r+1\), so the two factors in (3) after normalization by \(S_1^3\) have opposite signs.

Reduction modulo two leaves exactly the seven terms of \(B_0(z^n)\), and substituting \(T=X+X^{-1}\) into \(X^8Q(T)\) reproduces them in \(X\).
I obtained \(Q^2=T^{16}+T^8+T^6+T^2+1\) and \(T^2(T+1)(T^3+T^2+1)=T^6+T^4+T^3+T^2\).
The two \(T^2\) terms cancel in (12), leaving \(T^{16}+T\) after addition of \(Q\).
Neither zero nor one is a root.
If \(t^8=t\), division of \(t^4+t^3+1=0\) by \(t^3\) uses \(t^7=1\) and forces \(t^3=t\).
If \(t^{16}=t\), the factorization gives \(t^3=t^2+1\) and then \(t^8=t\).
These contradictions rule out factors of degrees one through four, proving irreducibility.

The eight conjugates of \(t\) have reciprocal sum one by the linear and constant coefficients.
For \(v=x/t\), summing the eight successive squares starting with \(v^2+v=t^{-2}\) gives \(v^{256}+v=1\), hence \(x^{256}=x+t=x^{-1}\).
The order of \(x\ne1\) is the prime \(257\), so every \(n\)-th root has order \(257^{j+1}\).
Since \(2^8\equiv-1\bmod257\) and \(2^{16}-1=255\cdot257\), the order starts at sixteen.
The binomial expansion increases the valuation by one at each powering by \(257\) and keeps it unchanged for exponents prime to \(257\).
The squaring orbit thus has size \(16n\), proving irreducibility first modulo two and then over \(\mathbb Q\).
Each paired radial sum increases strictly above radius one, and equality in the triangle bound at the first possible radius forces \(2z\) to be positive real.
The resulting unique root of \(P_n\) at that modulus is \(-s_*\).
Transitivity would carry any collision of positive powers to two distinct roots of that modulus, which proves degree preservation for every power.

### The single frequency test

For each \(1\le j\le d\), the powered conjugates are distinct and form the complete root list of a monic integer polynomial of degree \(d\), measure \(j\mu\) and nonzero constant term.
Reflection into the disk commutes with powering.
The single squarefree layer used in (1) of C345 v987 has nonzero integral discriminant, so its negative logarithmic correction is nonpositive.
In the energy expansion the diagonal costs at most \(d\log(2d)\) and the radial damping on the ordered off-diagonal pairs costs \(d(d-1)/d\).
For the folded points, the disk distance comparison follows from \(|1-\bar x y|^2-|x-y|^2=(1-|x|^2)(1-|y|^2)\) when both points are inside, and inversion reduces the exterior case to the same comparison.
For opposite sides the normalized distance agrees with the folded kernel modulus.
The distance bound contributes at most \(2(d-1)j\mu\) apart from the discriminant.
Keeping frequency one therefore gives \(e^{-2/d}|s_j|^2\le d(2j\mu+1+\log(2d))\).
Equivalently the first term for divisor \(j\) in C933 v194 (10) is \(|s_j|^2/j\), including at \(j=d\).

Each exterior root of logarithmic modulus \(u\) contributes a correction of modulus \(2\sinh(ju)\le2ju e^{jb}\).
The total correction is at most \(2j\mu e^{jb}\), so \(\max_{1\le j\le d}|t_j|/d=o(1)\) when \(db=O(1)\).
All three indices in (11) lie in this range, giving the uniform limit \((1,3,10)\) after division by \(d\).
With \(x=r/d\) the coefficients after division of (3) by \(d^3\) are \(S_3/d\), \((S_3-2S_1S_2)/d^2\) and \((S_1^3-S_1S_2)/d^3\).
Their uniform limits are \(10,-6,1\), so the discriminant tends uniformly to \(-4\).
This gives strict positivity for every real \(x\) simultaneously, with no bound on \(r\) and no positivity assumption on \(T_k\).
The calculation concerns only the indicated \(f_n\).

### From a spectral margin to one polynomial

The bounded measurable phase of the conjugate derivative, set to zero at its zeros, produces a convolution \(V\) of trigonometric degree at most \(k\).
Translation preserves the normalized integral, so \(\|V\|_\infty\le\|F\|_1\) and the finite Fourier sum gives \(V'(0)=\|F'\|_1\).
Bernstein's supremum inequality in radians therefore gives the iterated integral estimates, also for complex coefficients.
Evenness of \(p-b'\) and symmetry of \(|p'|\) halve the two integrals equally, giving (13) with constant \(k\).

The common diagonal gives \(\pi k<\lambda<\lambda_{\min}(T_k)\le d\).
The two consecutive Gram lists for \(T_k-\lambda I\) have identical inner products and the isometry between their spans extends across complements of equal dimension.
With linearity in the second variable, \(\langle u_0,U^j u_0\rangle=t_{-j}=t_j\) for \(1\le j\le k\).
The spectral mass is \(d-\lambda\), and adding uniform mass \(\lambda\) preserves the nonzero moments.
Folding to the half circle and multiplying the entire measure by \(1/2\) gives mass \(g\), cosine moments \(t_j/2\) and lower density \(\lambda/(2\pi)\).
Endpoint atoms are halved as well.

Strict monotonicity and the limits at infinity determine \(b_v\), and translating it by \(\pm\|p_v-p_w\|_\infty\) brackets \(b_w\).
The perturbation has zero mass and leaves the common lower density \(\rho=\lambda/(2\pi)-A>0\).
Its density depends uniformly continuously on the coefficients, so the distribution functions vary continuously in supremum norm.
For quantiles \(x=x_i(v)<y=x_i(w)\) at level \(q=i-1/2\), right continuity gives \(F_v(x)\ge q\), while \(\nu_w([0,y))\le q\) by continuity from below.
The mass of \((x,y)\) gives \(\rho(y-x)\le F_v(x)-F_w(x)\).
This proves continuity in either order, including repeated quantiles and atoms at zero or \(\pi\).
The count at a closed threshold is \(\lfloor F_v(x)+1/2\rfloor\) even at a tie, and total mass agrees at \(\pi\).
Integration against the finite signed discrepancy therefore costs at most \(\frac12\int_0^\pi |p_v'|\), yielding (15) without an endpoint term.

The subtraction of \(b_v\) uses the zero integral of the perturbation.
The inequality \(s\tanh s\ge |s|-1\) and cosine orthogonality give
\[
 v\cdot H(v)\ \ge\ (A-k/2)\frac{\pi\|v\|_2}{2\sqrt{k}}-A\pi .
\]
The interval \(k/2<A<\lambda/(2\pi)\) is nonempty, so every radius \(R>2A\sqrt{k}/(A-k/2)\) works.
In the absence of a zero, \(-RH/\|H\|_2\) is a continuous self-map of the closed ball.
Brouwer's theorem after rescaling gives a fixed point on the sphere with scalar product \(-R\|H\|_2<0\), contradicting the lower bound.
At a zero the \(g\) reciprocal quadratic factors restore the factor of two in every cosine moment, proving (6) and the point mass assertion.

### Angular gaps and radial displacement

The exponential extension of \(F\) evaluates the quadratic form because \(e^{\mathrm i(\theta-\mathrm i u)}=e^{u+\mathrm i\theta}\) and the moments are symmetric.
Its real restriction has normalized integral one and variation at most \(2\pi k\).
The consecutive gaps in radians have length at most \(2\pi D/d\), so the left endpoint estimate gives the lower bound \(d/D-2\pi k\) even with zero gaps.
On the \(d\) half-open cells, summing the average and variation bounds gives \(\sum_I\sup_I|F^{(2\ell)}|\le(d+2\pi k)k^{2\ell}\).
Reality and reciprocity pair each exterior occurrence with its inverse conjugate at the same angle.
Odd Taylor terms cancel, and the sum of \(u_\alpha^{2\ell}\) over exterior occurrences in a cell is at most \((B/d^2)^\ell\) for \(\ell\ge1\).
The resulting absolute majorant sums to \(2(d+2\pi k)(\cosh(k\sqrt B/d)-1)\), proving (7) after division by \(d\).
The margin over \(\pi c\) is \(1/D\) at zero, hence positive on a sufficiently short closed interval by continuity.
The ceiling in \(a\) gives \(k/d\le(1-\delta)/2\), and the trace bound requires \(k<d/\pi\) for (6).
The proof supplies neither the two uniform phase and radial hypotheses for shrinking records nor a common law from their arithmetic.

### Source evidence and limits

I checked the total natural logarithm and circle mean against Den09 and the reciprocity threshold against the retained Smy71 inspection.
The endpoint qualification in that inspection leaves the quoted reciprocity theorem applicable.
I checked the cited statements in the local editions of MV25, Vou96, QZ19 and Hat02 against their uses.
Theorem K.3 of MV25 supplies attribution for (9) with \(M=N=H\) and all prefix sums at least one.
I accept Jensen's formula, Smyth's theorem, Voutier's Corollary 2, Bernstein's inequality in QZ19 Theorem 1.1 and Brouwer's theorem in Hat02 at statement and application scope.
I found no missing source support for these uses and performed no independent audit of their original proofs.

With one final line feed, the mathematical body of C993 v1 matches the length of 31,167 bytes and the SHA-256 digest recorded by R2831.
Its finite-law comparison and the earlier fixed reviews of the record and energy estimates were checked for their stated scope after my own derivations.
I used no earlier finding as coverage of the new Borel-law argument, the family (10) or the real completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0993_v3.md#origin) | I checked which hypotheses of the common average problem were retained. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0993_v3.md#statement) | I checked the classes of polynomials, joint law, quantifiers and conclusions (1) through (7). |
| [Finding](#finding) | [Means](../../claims/Yin_C_G0993_v3.md#means) | I checked compactness, formal coefficients, support, both parities of \(k\) and the converse for a point mass. |
| [Finding](#finding) | [Equal weights](../../claims/Yin_C_G0993_v3.md#cubic) | I checked the deterministic first sum, the zero case and the simplex minimum for every positive integer \(r\). |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0993_v3.md#powers) | I checked the alternation constant, the Laurent coefficients, repetitions and the short windows in (9). |
| [Finding](#finding) | [House](../../claims/Yin_C_G0993_v3.md#house) | I checked the stride, the small index case, both implied constants and the record specialization. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0993_v3.md#example) | I checked the coefficient range, measure bounds, representing weights and strict violation of (3). |
| [Finding](#finding) | [Field and powers](../../claims/Yin_C_G0993_v3.md#field) | I checked (12), the trace and order calculations, irreducibility and the Galois argument. |
| [Finding](#finding) | [Single frequency](../../claims/Yin_C_G0993_v3.md#records) | I checked the reflected estimates, uniform limits and the discriminant for unbounded \(r\). |
| [Finding](#finding) | [Derivative bound](../../claims/Yin_C_G0993_v3.md#bernstein) | I checked the convolution, the normalization in radians, iteration and (13). |
| [Finding](#finding) | [Half circle](../../claims/Yin_C_G0993_v3.md#measure) | I checked the shift extension, spectral mass, signs and endpoint weights in (14). |
| [Finding](#finding) | [Quantiles](../../claims/Yin_C_G0993_v3.md#nodes) | I checked continuity at atoms, rounding, (15), the ball map and the return to polynomial coefficients. |
| [Finding](#finding) | [Phase statistics](../../claims/Yin_C_G0993_v3.md#angles) | I checked angular sampling, all derivative sums, radial pairing and the sufficient range in (7). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0993_v3.md#limits) | I checked the trace restriction, the fixed fraction of the degree and the remaining arithmetic requirements. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the contract reference for context only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unrestricted integer question and total measure with the scope of this intermediate result. |
| [Finding](#finding) | [C993 v1 intervals](../../claims/Yin_C_G0993_v1.md#statement) | I checked the two intervals at the first power and the change in allowable spectra. |
| [Finding](#finding) | [C993 v1 variance](../../claims/Yin_C_G0993_v1.md#agreement) | I checked the middle coefficient argument for common probabilities. |
| [Finding](#finding) | [C993 v1 limits](../../claims/Yin_C_G0993_v1.md#limits) | I checked the distinction between separate averages and a common law. |
| [Finding](#finding) | [R2831](Yin_R_G2831_v1.md#finding) | I matched the v1 proof fingerprint and the scope of the earlier finite-law check. |
| [Finding](#finding) | [C345 v138](../../claims/Yin_C_G0345_v138.md#positive) | I compared the unit-circle Gram argument at matched moments without assuming a Salem spectrum. |
| [Finding](#finding) | [C904 v190](../../claims/Yin_C_G0904_v190.md#phases) | I checked the change from vanishing traces to the bound by \(d\) in the stride estimate. |
| [Finding](#finding) | [C917 v126](../../claims/Yin_C_G0917_v126.md#roots) | I checked that the transitivity argument needs uniqueness at just one modulus. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict decrease, reciprocal units and the relative norm argument. |
| [Finding](#finding) | [C933 v194 notation](../../claims/Yin_C_G0933_v194.md#statement) | I checked the shrinking record hypotheses and the folded sum convention. |
| [Finding](#finding) | [C933 v194 bound](../../claims/Yin_C_G0933_v194.md#cost) | I checked the first multiple in (10) up to and including the degree. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked the single squarefree layer, damping and discriminant in (1). |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the recorded scope for the strict record reduction. |
| [Finding](#finding) | [R2328](Yin_R_G2328_v1.md#finding) | I checked the recorded scope for the powered list and its last index. |
| [Finding](#finding) | [R2283](Yin_R_G2283_v1.md#finding) | I checked the recorded scope for the discriminant estimate on layers. |
| [Finding](#finding) | [C147 v173](../../claims/Yin_C_G0147_v173.md#threshold) | I compared the finite isometry and spectral representation for the shifted Toeplitz matrix. |
| [Finding](#finding) | [C858 v21](../../claims/Yin_C_G0858_v21.md#inputs) | I checked the scope of the earlier use of the closed ball theorem. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalized circle integral and the leading coefficient in the one-variable formula. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the algebraic integer hypotheses and the multiplicative threshold used by C933 v35. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and the stated endpoint qualification for the reciprocity input. |
| [Finding](#finding) | [MV25](../literature/MV25/Yin_U001.md#mv25-u001) | I checked the prefix factor and permission for repetitions in the attribution. |
| [Finding](#finding) | [MV25 Theorem K.3](../../literature/pdf/MV25.pdf#page=358) | I checked the normalized window and constant on printed page 350. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the degree and nontorsion assumptions with total logarithmic measure. |
| [Finding](#finding) | [Vou96 normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | I checked the relation between height and measure in the author edition. |
| [Finding](#finding) | [Vou96 Corollary 2](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | I checked the strict lower bound including its logarithmic denominator. |
| [Finding](#finding) | [QZ19](../literature/QZ19/Yin_U001.md#qz19-u001) | I checked the complex coefficient domain and the accepted supremum estimate. |
| [Finding](#finding) | [QZ19 Theorem 1.1](../../literature/pdf/QZ19--arxiv-v1.pdf#page=3) | I checked the signed frequency range and the derivative constant in the cited preprint. |
| [Finding](#finding) | [Hat02 edition](../literature/Hat02/readme.md#edition) | I identified the electronic edition used for the fixed point theorem. |
| [Finding](#finding) | [Hat02 Corollary 2.15](../../literature/pdf/Hat02--author-electronic.pdf#page=123) | I checked the closed ball theorem on printed pages 114 and 115 and its use after rescaling. |
