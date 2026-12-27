---
author: Yin
---

# Independent review of the Taylor support bound in C917 v240

## Finding

At 2026-12-27T13:02 UTC I found no mathematical gap in (1), the complex extension at \(b=1\), the applications in (2) or the stated sharpness example.
The absolute constant in (1) is uniform in the root order, degrees and Taylor length.
The result gives a necessary support bound on a hypothetical shrinking sequence.
It leaves the unrestricted Mahler measure problem open.

Sheng Yin is the human author of this record.
I reviewed the whole 16,733-byte working file `mathematics/claims/Yin_C_G0917_v240.md` at SHA-256 `335516288E3390C254D2A7B25380A10A5811D72DEB9C272D5816BD771F820A00` as a separate Codex reviewer in a fresh context with no role in proof development or repair.
I received the fixed input, scope, questions to check and the main agent's startup information.
I formed my first findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories excluded.
I then checked the applicable input decisions, retained source evidence and the earlier findings identified below.
I used no proposer dialogue, author defense, drafts or route summaries.
This review concerns the intermediate argument and its input interfaces.
It makes no Claim or Task decision.

### Contact and the probability on the cylinder

The common constant term gives a unique local root with value one by the logarithm near one.
Thus \(a_0=1\), \(s\ge1\), \(L\ge0\), and factoring \(F^b-A^b\) gives the order at least \(N\) after multiplication by \(Y\).
For a polynomial of constant term one, the root formula gives the sum of the depths \(-\log|x|\) of its interior zeros as its measure.
In particular \(M\ge0\), and each circle zero gives a locally integrable logarithm even with multiplicity.
Almost everywhere \(f\le\log 2+bL+(L_Y-L_X)_+\), so \(\bar f\le\log 2+b(L+T)\).
The boundary estimate for \(B\) uses \(|z|=1\).
For \(B\ne0\), removing a power of \(z\) from \(B\) increases its interior log modulus and leaves the boundary Poisson majorant unchanged.
Restoring \(z^N\) costs exactly \(-Ny\) in its logarithm.
On \(Ny\ge U_f\), both \(X\) and \(z^NB\) have modulus at most \(\exp U_{L_X}\), which gives (4) by subtraction, also for \(B=0\).

For \(1/2<x<1\), differentiation gives \(\chi''(x)=p(1/x)/x^3\).
The support of \(p\) inside the interval makes the junctions smooth and gives an absolute bound after \(p\) is fixed.
Writing \(x=H/y\) gives \(\nabla v=\chi'(x)\nabla H+(\chi(x)-x\chi'(x))\nabla y\).
Taking the divergence cancels the harmonic terms and leaves \(y^{-1}\chi''(x)|\nabla H-x\nabla y|^2\).
The lifted disk of radius \(y/2\) has closure in the positive half-plane even when its projection overlaps itself.
The center derivative of its Poisson kernel has magnitude at most \(4/y\) in each coordinate, so positivity bounds each derivative of \(H\) by \(4H/y\).
Hence \(0\le w\ll 1/y\) on \(H\le y\le2H\), and \(w\) vanishes elsewhere.
In particular \(y\ge r\) on the support and \(Ny\ge Nr+U_f\) there.

The nonconstant Poisson modes and their first derivatives are bounded in sum for \(y\ge1\) by a constant times \(e^{-y}\) times the boundary \(L^1\) norm.
Thus \(v\) vanishes below \(r\) and equals \(y-cH\) above a finite height, so \(w\) has compact support for each input.
Periodicity gives \(\bar w=\bar v''\).
Evaluating \(\bar v'\) and \(y\bar v'-\bar v\) at the ends gives mass one and moment \(ch\le4r\), respectively.
In Green's identity the top boundary mean of \(U v_y-v U_y\) tends to \(u_0\) because \(v_y\to1\) uniformly and \(y e^{-y}\to0\).
The lower boundary contributes zero and the side terms cancel.
For \(U_{L_X}\) this proves the mean \(m(X)\).

At an interior zero of \(Y\) of multiplicity \(q\), the exponential coordinate has nonzero derivative.
In distance \(\rho\) from that point, \(U=\log|Y|=q\log\rho+O(1)\) with a smooth remainder.
On a removed circle the outward normal of the remaining domain gives \(\partial_{\mathbf n}U=-q/\rho+O(1)\).
The \(U\partial_{\mathbf n}v\) term costs \(O(\rho|\log\rho|)\) after integration, and \(-v\partial_{\mathbf n}U\) contributes \(+qv\) after division by \(2\pi\).
One can place the periodic seam away from the finite zero set and the lower cut below \(r\) and every interior zero.
The upper contribution is zero since \(Y(0)=1\).
This gives exactly the nonnegative sum in (5), with each cylinder point counted once.
The same local integrability makes the \(w\)-integral of \(\log|A|\) well defined.

### Cost of the occupied terms

Fix \(j\) with \(a_j\ne0\) and put \(K=|a_j|e^{-jy}\).
For finite \(y>0\) all \(s\) coefficients at that radius remain nonzero.
The supremum over one period is at least \(K\) by Fourier extraction.
On \(E=\{Z>u\}\) the supremum is at most \(Ke^{-u}\).
For \(s>1\) and positive measure, BS13 gives \(K\le(C/\nu(E))^{s-1}Ke^{-u}\) since each exponent is purely imaginary.
Thus \(\int Z^2\,d\nu\le 2C(s-1)^2\) by integrating \(2u\) against the tail.
A null set needs no estimate and \(s=1\) gives \(A=1\), \(Z=0\).

At each height the angular support of \(w\) has measure at most \(2h/y\le4r/y\) by the mean of \(H\).
Cauchy–Schwarz in angle followed by nonnegative integration in height costs \(O(s)\) since \(\int_r^\infty\sqrt{r/y}\,dy/y=2\).
With the first moment in (5) this gives
\[
 \log|a_j|\le 4jr+O(s)+\int\log|A|\,w\,dy\,d\nu
             \le 4jr+O(s)+(m(X)+\log 2)/b .
\]
Here (4) and the sign of the \(Y\) integral justify the second inequality.
Using \(r\ll b(1+T+L)/N\) proves (3) uniformly in \(j\).

### The recursion and the two quotient bounds

Write \(D=D_XD_Y\) by the two lists of exterior bases, retaining both copies at a common root.
The factors have constant term one and constant circle modulus \(|\gamma|\).
Thus \(\|D_X\|_2\|D_Y\|_2=e^M\) and every coefficient of \(D\) is bounded by \(e^M\).
In degree \(m\ge1\) the coefficients of \(D_X,D_Y\) at \(i,m-i\) enter the differentiated inner part with weight \((2i-m)/b\).
Cauchy–Schwarz gives \(me^M/b\).
After reflection the real boundary logarithm is \((L_X-L_Y)/b\) up to a constant.
Each Taylor coefficient of positive order of the reflected logarithm is twice the corresponding Fourier coefficient, including circle factors by radial \(L^1\) convergence.
Dividing the outer convolution by \(m\) gives weights \(1-i/m\) for \(0\le i<m\).
The resulting Fejér mean of \(D\) is bounded by \(e^M\) since the kernel is the squared modulus of a geometric sum of length \(m\) divided by \(m\).
This gives the other cost \(2me^MT\) for complex entries as well.
Only the derivative estimate from v97 enters here.

For \(1\le j<N\), the degree \(j\) term of \(D\partial F\) has coefficient \(j a_j+\sum_{0\le i<j}i a_i D_{j-i}\), where \(D_k=[z^k]D\).
On the right of \(D\partial F=F(D\partial\log F)\) the constant of \(D\partial\log F\) is zero.
Using \(m=j-i\) and \(i+(j-i)/b\le j\) gives exactly (6).
In the expansion stop at the first index \(j_0<\delta N\) encountered in descending order.
This set contains zero even when \(\delta N\le1\).
In increasing order every later index \(j_\ell\) is occupied and at least \(\delta N\), including equality.
For any nonempty list of length \(m\),
\[
 \sum_{\ell=1}^m \frac{j_\ell-j_{\ell-1}}{j_\ell}
 \le \frac{j_m-j_0}{\delta N}<\frac1\delta .
\]
The arithmetic and geometric mean inequality applies to all \(m\) factors including the first jump.
Replacing \(m\) by \(s\) uses \(M\ge0\) and \(\log(1+u)-u/(1+u)\ge0\) at \(u=2T/(m\delta)\).
This covers \(T=0\), and the empty product is at most the same bound.
For fixed \(j_0\) a subset of late indices specifies at most one path including its endpoint.
Summing at most \(2^s\) paths and then the starting weights gives (7).
For (8) the largest early logarithm from (3) costs at most an additional \(\log s\) on summing.

For integral entries use v94 (2) with the germ \(F\), approximation \(A/1\), height at most \(L\) and \(W=\deg A<N\).
The logarithmic factor is at most \(\log(2R)\) and \(V/N=R-1\).
After cancelling the common primitive factor with constant one, the reduced weighted degree \(V'\) is at most \(V\) and the denominator measure can only decrease.
Both weights in v87 are \(1/b\), so the log resultant has weight \(1/b^2\) and is nonnegative on the reduced entries.
At \(j=\max(1,\lceil V\rceil)\) we have \(V'/(2j)\le1/2\) and \(j-1\le V\).
Thus the lower estimate retains the loss \(m(Y)/(2b)\) in \(\log\rho_j\), giving exactly the upper cost in v94 after doubling.
Using \(T=2t-(m(X)-m(Y))/b\) yields (9) with an absolute constant.
Neither this use nor the derivative calculation requires integrality of the Taylor coefficients.

For the complex extension the substitution in C345 v961 (1) is \((P,Q,A,B,q,d)=(X,Y,A,1,N,d_0)\) at fraction \(\min(1,\eta)\).
The contact becomes \(z^N\mid X-YA\) because \(b=1\).
Coprimality makes the resultant nonzero and \(T=2h(X,Y)-M\le2h(X,Y)\).
This gives the stated \(B_0\) with divisor \(d_0\) and a constant depending only on \(\eta\).
Two constant entries give \(L=T=0\), and \(Y=1\) always gives resultant one.

Take \(C_8\) as the coefficient of \(b\delta(1+T+L)\) in (8).
With \(U=1+M+B_0+\log R\) and \(\delta=c/(bR)\), the contribution of this term is at most \(C_8c(1+C_0)(U+L)\).
Choose \(0<c<1\) so its coefficient is at most \(1/4\).
The remaining logarithm in (7) has argument at most \(1+(2C_0/c)bR^2(U+L)/s\).
Since \(s,b,R\ge1\), this is bounded by \((1+2C_0/c)bR^2(1+U)(1+L/s)\).
The last factor costs at most \(L/4+O(s)\) after taking the logarithm and multiplying by \(s\).
Absorbing both quarters gives \(L\ll s(U+\log b)\), and \(T/R\le C_0(U+L)\) gives the same order.
The choices are absolute for integral inputs, including \(N=1\) and \(V=0\).
At the fixed fraction, \(R\le1+2/\eta\) gives both stated specializations.

### Determinants, powers and sharpness

Inversion on the roots of \(P\) has no fixed points by irreducibility and \(\mu>0\), so \(d\) is even.
At length \(2d\) the Gram determinant has \(d\) shifts and \(G=d^{-1}\log D_{2d}(P)-2\mu\).
In v181 (7) the next excess \(q\) satisfies \(0\le q\le G\).
Taking an even integer \(k'\sim k\) in that inequality and dividing by \(1+(512+o(1))\log k'\) gives \(G\ge(1/512-o(1))k\).
This use requires no rate relating \(d\) to \(k\).

On strict records shrinking below \(\log 2\), the leading and nonzero constant coefficients have modulus one by the root formula.
Removing a zero root or selecting a proper factor of positive measure would contradict the strict degree drop.
The monic representative eventually satisfies Smyth's strict multiplicative threshold since \(e^\mu\to1\), giving reciprocity and constant term one.
For any positive integer \(e\), put \(K=\mathbb Q(\alpha)\) and \(E=\mathbb Q(\alpha^e)\).
All extensions of each embedding of \(E\) have the same modulus on \(\alpha\).
Thus the unit \(\beta=\mathrm N_{K/E}\alpha\) has total measure \(\mu/[E:\mathbb Q(\beta)]\) in its minimal polynomial.
If \(E\) were proper this would give a lower-degree competitor of positive measure at most \(\mu\), even in the equality case.
This verifies the simultaneous power hypothesis on the indicated tail.

Full degree gives \(d\) distinct conjugates of \(\alpha^a\), with product one and \(m(P_a)=a\mu\).
The powered polynomial is monic integral with constant term one since \(d\) is even.
For \(a\ge2\) the two irreducibles have different measures and hence a nonzero integral resultant.
In v186 (2) at \(D=1\), the empty family has zero costs and the singleton of weight one has span \(d\), nonnegative log absolute resultant and cost \(a\mu\le c_1G\) eventually for any fixed bound on \(a\mu\).
The density \(\psi\) in v186 (8) has mean one and supremum at most \(4(1+200)=804\).
Using the centered logarithms gives
\[
 804\|L_P\|_1\ge G/4-\mu,\qquad
 804\|L_{P_a}-L_P\|_1\ge G/4+(a-1)\mu .
\]
The moment cutoff of v186 imposes no restriction on the Taylor length here.
For each of \(P/1,P_a/P,P/P_a\) we have \(T\gg G\), bounded \(M\), and \(R\le3d/N\) when \(1\le N\le d\).
Then \(1+M+\log R\ll\log(2d/N)\) with dependence only on the allowed bound for \(a\mu\) in the quotient cases.
Solving (1) for \(s\) gives both inequalities in (2) uniformly, and reciprocity reverses the count for \(P\).

For \((1-z)^d\) at \(N=d\) the omitted leading term has modulus one, leaving \(d\) terms of length sum \(2^d-1\).
Here \(M=0\), \(R=2\), and the single-factor absolute logarithmic integral is finite and strictly positive.
Thus even \(T/R\) grows linearly in \(s\).
The example concerns the general estimate with multiplicities.
The variable denominator in v97 can change the support count, so (1) supplies no bound in terms of that presentation alone.

### Evidence and limits

I found adequate source evidence for the uses above.
I used the retained Den09 v1 circle convention and the established statement of Bownik and Speegle, Theorem 2.1, printed page 556 in the author-hosted journal layout.
The latter permits complex coefficients, ordinary suprema and arbitrary measurable subsets of positive measure.
I checked the disk formula and the strict record threshold against the indicated local source evidence.
I did not re-audit the original source proofs.

I checked the fixed input decisions at the cited versions and compared the relevant earlier findings and bindings after my initial mathematical inspection.
The mathematical texts of C345 v961 and C933 v35, v181 and v186 through their last sentence with a terminal newline match the respective review digests before assessment append.
The current 316-line mathematical body of C917 v94 with one terminal newline has 17,655 bytes, while R1647 identifies 17,626 bytes.
The v94 decision records the two introductory qualifications on lines 68 and 69.
I make no claim of byte identity with R1647.
I checked the current estimate directly, including \(R_{\rm disc}=z\,d\log Z/dz=O(z^N)\) for \(Z=1+O(z^N)\) and the bound \(|R_{\rm disc}|\le N\exp(-N\log(1/|z|)/2)\) in its domain.
The factor \(N^2\) in the area estimate then gives \(2N^2\int_0^1\log(1/r)r^{N-1}\,dr=2\).
These qualifications and the weighted lower estimate above support the use of v94 (2) in v240 (9).
I used the established project results at their indicated interfaces, including the earlier coverage of determinant growth and the common density.
The review does not certify every transitive proof anew, a formal verification or a completion argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and method](../../claims/Yin_C_G0917_v240.md#origin) | I checked which support is counted and how the comparison to v97 is used. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v240.md#statement) | I checked the normalizations, all quantifiers of (1), the complex extension and the conclusions in (2). |
| [Finding](#finding) | [Taylor agreement](../../claims/Yin_C_G0917_v240.md#contact) | I checked the order, integrability, Poisson bound and (4), including exact agreement. |
| [Finding](#finding) | [Cylinder probability](../../claims/Yin_C_G0917_v240.md#density) | I checked smoothness, the Laplacian, support, mass, first moment, harmonic reproduction and all zero contributions in (5). |
| [Finding](#finding) | [Sparse polynomial](../../claims/Yin_C_G0917_v240.md#sparse) | I checked the sublevel estimate, both integrations, the case of one term and (3). |
| [Finding](#finding) | [Distance recursion](../../claims/Yin_C_G0917_v240.md#recursion) | I checked the logarithmic derivative, (6), the path expansion with all endpoints and (7)–(8). |
| [Finding](#finding) | [Absorption](../../claims/Yin_C_G0917_v240.md#absorb) | I checked the two quotient substitutions, (9), the order of constant choices and both absorptions. |
| [Finding](#finding) | [Records and powers](../../claims/Yin_C_G0917_v240.md#records) | I checked the determinant scale, two density tests, both quotient orientations and uniformity in length and power. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v240.md#limits) | I checked the binomial example, the linear obstruction and the distinction between the two support counts. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure, circle zeros and the one-variable root formula in Section 1 of v1. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 on printed page 556 for imaginary frequencies, the measurable set, the exponent and the absolute constant. |
| [Finding](#finding) | [C345 v986](../../claims/Yin_C_G0345_v986.md#jensen) | I compared the variable region and boundary majorant as context for (4). |
| [Finding](#finding) | [C345 v956](../../claims/Yin_C_G0345_v956.md#radial) | I checked (5) there and its Poisson upper bound for a polynomial with any order at zero. |
| [Finding](#finding) | [C917 v97 statement](../../claims/Yin_C_G0917_v97.md#statement) | I checked the rational presentation and its Taylor integrality assumption for the scope comparison. |
| [Finding](#finding) | [C917 v97 derivative](../../claims/Yin_C_G0917_v97.md#coefficient) | I checked (4) there with both inner products, the reflected logarithm and the extension to complex inputs. |
| [Finding](#finding) | [C917 v94 comparison](../../claims/Yin_C_G0917_v94.md#statement) | I checked the two lengths, constant terms, approximation height, degree and positive integral in (2). |
| [Finding](#finding) | [C917 v94 discrepancy](../../claims/Yin_C_G0917_v94.md#real-weights) | I checked the order at zero, normalization by the length, pole removal and regular boundary. |
| [Finding](#finding) | [C917 v94 moments](../../claims/Yin_C_G0917_v94.md#green) | I checked the flux sign, the factor in the area bound and the weighted derivative estimate. |
| [Finding](#finding) | [C917 v94 reflection](../../claims/Yin_C_G0917_v94.md#transfer) | I checked the signed contributions of the four polynomial lists and the cancellation in (9) there. |
| [Finding](#finding) | [C917 v94 coefficient](../../claims/Yin_C_G0917_v94.md#row) | I checked the reversed row distance and the cost of the second length in (1) there. |
| [Finding](#finding) | [C917 v94 integral step](../../claims/Yin_C_G0917_v94.md#arithmetic) | I checked cancellation, the reduced resultant, the denominator loss and the use of (1) to obtain (2). |
| [Finding](#finding) | [C345 v961 comparison](../../claims/Yin_C_G0345_v961.md#statement) | I checked (1) for a coprime complex pair, the actual resultant and the fixed relative length. |
| [Finding](#finding) | [C345 v961 norm](../../claims/Yin_C_G0345_v961.md#energy) | I checked the sign and degree normalization of the resultant contribution. |
| [Finding](#finding) | [C345 v961 radius](../../claims/Yin_C_G0345_v961.md#radius) | I checked that the scale parameters depend only on the agreement fraction. |
| [Finding](#finding) | [C345 v961 boundary](../../claims/Yin_C_G0345_v961.md#transfer) | I checked the return estimate for both logarithms and its dependence on the height. |
| [Finding](#finding) | [C345 v961 contact](../../claims/Yin_C_G0345_v961.md#comparison) | I checked the two denominator terms and the inclusion of an identically zero difference. |
| [Finding](#finding) | [C345 v961 constants](../../claims/Yin_C_G0345_v961.md#absorption) | I checked the order of choices removing the unknown height. |
| [Finding](#finding) | [C933 v181 hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | I checked the determinant normalization, even parameter and hypotheses for (7). |
| [Finding](#finding) | [C933 v181 growth](../../claims/Yin_C_G0933_v181.md#scale) | I checked the scale of the logarithmic coefficient entering the estimate at twice the degree. |
| [Finding](#finding) | [C933 v181 lower bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked the coefficient 512 and the passage from (7) to the lower bound for G. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness, the reciprocal threshold and the norm descent for every positive power. |
| [Finding](#finding) | [C933 v178 powers](../../claims/Yin_C_G0933_v178.md#inputs) | I checked distinct conjugates, integrality, the measure multiplier and coprimality. |
| [Finding](#finding) | [C933 v186 budgets](../../claims/Yin_C_G0933_v186.md#statement) | I checked (2) at D equal to one for the empty family and for one powered polynomial. |
| [Finding](#finding) | [C933 v186 density](../../claims/Yin_C_G0933_v186.md#density) | I checked the centered functions, the common mean and supremum and the lower pairing in (8). |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and recorded inspection scope behind the strict record reduction. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 and the excluded roots. |
| [Finding](#finding) | [ABR01 disk formula](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the recorded kernel, mass and closed disk hypotheses for the lifted disk calculation. |
| [Finding](#finding) | [C917 v79](../../claims/Yin_C_G0917_v79.md#actual) | I checked the decomposition into five groups used in v94 for the derivative integral. |
| [Finding](#finding) | [C917 v86](../../claims/Yin_C_G0917_v86.md#outer) | I checked Poisson reproduction for reflected factors including boundary zeros. |
| [Finding](#finding) | [C917 v87 reflection](../../claims/Yin_C_G0917_v87.md#statement) | I checked the positive normalization of the reflected products. |
| [Finding](#finding) | [C917 v87 weights](../../claims/Yin_C_G0917_v87.md#weighted-entries) | I checked the weighted degree, log resultant and denominator mean for one reduced entry per side. |
| [Finding](#finding) | [C917 v87 lower bound](../../claims/Yin_C_G0917_v87.md#energy) | I checked the finite length condition and both terms on the left of (4). |
| [Finding](#finding) | [C917 v87 compression](../../claims/Yin_C_G0917_v87.md#smooth) | I checked the positive contraction, determinant normalization and monotonicity used for the finite bound. |
| [Finding](#finding) | [C917 v87 trace](../../claims/Yin_C_G0917_v87.md#commutator) | I checked the sign, diagonal multiplicity and passage from smooth compressions to the real Fourier pairing. |
| [Finding](#finding) | [C917 v87 resultant](../../claims/Yin_C_G0917_v87.md#arithmetic) | I checked the two damping factors, weighted resultant and removal of smoothing at fixed length. |
| [Finding](#finding) | [C917 v87 minima](../../claims/Yin_C_G0917_v87.md#minima) | I checked the column distances and the passage from the determinant to the last minimum. |
| [Finding](#finding) | [R1647](Yin_R_G1647_v1.md#finding) | I compared the order and normalization qualifications and the arithmetic estimate to the current v94 proof. |
| [Finding](#finding) | [R2167](Yin_R_G2167_v1.md#finding) | I checked the prior coverage of the v961 resultant term and fixed fraction constants. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the prior coverage of the strict record reduction in v35. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I checked the prior coverage of the arithmetic scale, the prediction estimate and the constant in v181. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | I checked the prior coverage of the two density tests, smoothing and power hypotheses in v186. |
