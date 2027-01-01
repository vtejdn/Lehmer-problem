---
author: Yin
---

# Independent review of the Mahler gap for symmetric sums with one omitted power

## Finding

I found no unresolved mathematical gap in C1027 v1, including the two finite tests in J226.
The absolute gap concerns the complete normalized polynomial for \(1\le k\le n\).
For a monic noncyclotomic irreducible factor of degree \(d\) the proved lower bound is \((s+1)/(20d\log 5)\), where \(s=n-k\).
This intermediate finding makes no Claim assessment or Task decision.

### Review scope and independence

I performed this review at 2027-01-01T10:38 UTC as an isolated agent for Sheng Yin with no role in developing the proof or the checker.
I formed my initial finding from the proof, the cited mathematical inputs and the program with Claim assessment histories excluded.
The J226 results section also reports the author's arithmetic cross-checks.
I used the requested bivariate approach and made my own coefficient comparisons before consulting the selected input decisions and the relevant prior project findings.
I used no development discussion or author defenses and skipped the J226 suggestions section.

The working inputs had the following SHA-256 digests.

| Input | SHA-256 |
| --- | --- |
| [C1027 v1](../../claims/Yin_C_G1027_v1.md#statement) | `5de9a7d7ae8c3193509dcf537ea5a23e3450d04879f847080d46c2ef9a9a316d` |
| [J226 description](../../computations/programs/Yin_J_G0226/readme.md#statement) | `ecfacdd7c0a0282eb39e3c67a917d1af176a6b21ecf6ebeaddb78217f7963776` |
| [J226 program](../../computations/programs/Yin_J_G0226/check.py) | `0fc485424e628d3d24673058510f414e1d0ca8718d0854d21b6df6f0ab34560a` |

### Normalization, division and individual factors

Reflection in \(n\) takes the unique minimum sum \(\binom{k}{2}\) to the unique maximum \(2nk-\binom{k}{2}\).
Their difference gives the stated degree.
Both extreme coefficients equal one by uniqueness, and reflection proves reciprocity.
The total of the allowed indices is \(2n^2\), so subtracting the minimum complementary sum reverses the normalized exponents.
For a complement of size \(2n-k>n\), using the binomial shift for that size alone would leave an extra monomial \(z^{n-k}\), which has measure zero.
At \(k=n\) the average coefficient is at least \(2^n/(n(n+1)+1)\).
For \(k=1\) the two geometric sums differ by the multiplier \(z^{n+1}\) and give a product of measure zero even at \(n=1\).
For \(n=k=2\), the two stationary values of \(y^3-2y+2\) are \(2\pm(4/3)\sqrt{2/3}>0\), so the nonreal pair gives exterior roots under \(y=z+z^{-1}\).

I checked the recurrence of L457 v3 by dividing both preceding products by \(G(N,k,z)\).
After weighting the second ratio by \(z^{N-k}\), the resulting numerators \(1-z^{N-k}\) and \(z^{N-k}(1-z^k)\) sum to \(1-z^N\), and choosing the last index gives the same shift \(N-k\).
Both endpoint coefficients after normalization equal one.
Removing the central factor as a formal series in \(Y\) gives the exponent \(nj+\binom{k-j}{2}-\binom{k}{2}=js+j(j+1)/2\).
Each decrement of \(k-\ell\) contributes denominator exponent \(N-k+1+\ell=2s+k+2+\ell\) in (5).
The product for \(G\) has neither zeros nor poles in the open disk, so the quotient preserves interior multiplicities.
The adjacent eight-term identity in L457 supplies background only.

For \(|z|^{s+1}\le1/5\), the denominator exponents are at least \(2(s+1)\), giving the geometric ratio \(2/(5(1-1/25))=5/12\).
The tail bound \(5/7<1\) excludes the closed inner disk, and reciprocity excludes the reflected exterior including its boundary.
Every conjugate of a root of \(Q\) is a root of \(P_{n,k}\) and a nontorsion algebraic unit.
The monic factor \(Q\) is integral and its constant coefficient has modulus one, so for \(u_i=\log|\beta_i|\) we have \(\sum u_i=0\) and \(\sum |u_i|=2m(Q)\).
C855 v2 A gives \(1/10\le d\sum u_i^2\), and the annulus gives \(d\sum u_i^2\le 2d\log(5)m(Q)/(s+1)\).
The weight counts both embeddings at every complex place.
I checked the cited norm descent at this interface.
With \(e\) extensions of each embedding and \(f\) repetitions of each norm conjugate, the square sum changes by \(e/f\) and the degree by \(1/(ef)\).
The norm \(\gamma\) of a unit is a unit, and \(\gamma^n=(\alpha^n)^e\) preserves nontorsion.
Thus the squared quantity changes by \(1/f^2\le1\) along strict degree descent.
I relied on the selected C855 result and R1086 coverage of both endpoint cases, including the reciprocal constant \(dE_2\ge1/20\) and \(\sum u_i^2=2E_2\).
There is no power-stability hypothesis on \(Q\).

### Bounded parameters

Failure of a uniform positive gap would give a sequence of positive measures tending to zero.
For bounded \(k\), clearing the denominators in (4) leaves \(k-j\) numerator binomials and \(j\) unused clearing factors per term.
The nonzero integer product therefore has at most \((k+1)2^k\) terms and the same total measure.
A common upper bound on this count suffices for DS17, excluding every bounded subsequence of \(k\).

With \(k\to\infty\), any bounded subsequence of \(s\) admits a constant subsequence whose value may be zero.
On \(|z|\le r<1\) the exponents within each product list are distinct and positive, so the logarithm of the bounding product is finite by summability of \(r^i\).
The factor \(r^{j(s+1)+\binom j2}\) then gives a summable majorant independent of \(k\), and each fixed product tends uniformly to one.
Consequently (6) holds locally uniformly.
If \(F_s\) were zero-free, its analytic logarithm vanishing at zero would have real part of mean zero on every such circle.
At \(r=e^{-1/(4N)}\), the geometric majorant gives \(1/(1-r^{s+1})\le1+4N/(s+1)\).
Taking the \(N\)-th Fourier coefficient of the nonnegative majorant difference bounds \(r^N|[z^N]g|/2\) by \(M_N\).
For \(N\le25(s+1)\) the strict bound follows from \(e^{1/4}<9/7\) and \(\sum_{j=0}^8(14/3)^j/j!-101=55064/295245>0\).

For \(s\ge50\), putting \(m=s+1\) gives \(11m+55<12m+5<13m\) and \(12m+5\le25m\).
The degree bound \(\sum\binom{j_i}{2}\le\binom{\sum j_i}{2}\) isolates \(u^{12}z^5\) even at \(m=51\).
After extracting \(1-u\), the only partitions of five using the remaining positive \(z\)-degrees are five ones and \(3+1+1\).
The logarithm gives \(\binom62/5-\binom72=-18\).
The independent finite calculation below covers \(0\le s<50\), including the possible collision at \(s=49\).
In both ranges (7) fails, forcing an interior zero.
Since \(F_s(0)=1\), a small closed disk around that zero has positive boundary minimum and maximum modulus of its points \(r_*<1\).
Uniform convergence and Rouché give a root of the polynomial there, costing at least \(-\log r_*>0\) by (1).

### The moving disks and the two phases

It remains to consider \(s,k\to\infty\).
After clearing denominators in (9), the difference between the right and left sides is \(396023591\) for \(q=3\) and \(2100551\) for \(q=5\).
For a shift by \(q\), the sign reverses and \(qj+q(q+1)/2\) is a multiple of \(q\).
Each full product at the limit is \(1-x^q\), so the identity with \(B_\zeta\) holds even for vanishing numerators.
The strict bound in (9) gives \(|B_\zeta|<1\), and every factor used to clear the first \(q\) terms has modulus at least \(1-r_q^2\).
This gives (11) with the indicated numerator and no lost zeros.

When \(|z|^s\le r_q\) and \(j+q\le k\), the finite multiplier uses \(z^{k-j}\) and \(z^{2s+k+2+j}\) of moduli at most one and \(r_q^2\), respectively.
Uniform convergence of the two finite products in those arguments follows from coefficient continuity near the nonzero \(\zeta\), including the negative powers of \(z\).
The slack in (9) permits one \(\rho<1\) in that neighborhood for all steps.
Starting with each residue \(0,\ldots,q-1\) proves the stated majorant even at the last incomplete block, where \(k-\ell\) can be small.

On the compact disk \(K\), \(z_j(u)^s=e^u\) and \(z_j(u)^k=\eta_j e^{(k/s)u}\).
For finite \(\lambda\) the latter converges uniformly to \(V\) along the prescribed phases, including \(\lambda=0\) with \(|V|=1\).
For infinite \(\lambda\) it tends uniformly to zero since \(\max_K\Re u<0\).
Every fixed summand then converges uniformly and the block majorant controls the tails.
The limit tends to one along the negative real axis, so an indicated zero admits an isolating disk of radius less than \(\pi\) inside the half-plane.
If no fixed neighborhood worked for all sufficiently late stages, one could select a sequence of failing indices at increasing stages with phases tending to the target, contradicting this uniform convergence.
All compositions are holomorphic on a neighborhood of \(K\), so Rouché supplies at least one zero for each qualifying index.

The disjointness needed here concerns the images \(z_j(K)\).
Equality of two image points gives \(u-u'\in2\pi i\mathbb Z\) after taking \(s\)-th powers, and the diameter bound forces \(u=u'\).
Then \(\xi_j=\xi_{j'}\) forces \(j=j'\) since \(0\le j,j'<s\).
A positive lower proportion thus supplies \(\kappa s\) distinct roots, each contributing more than \(\log(1/r_q)/s\) to (1).

For \(\lambda=\infty\) the first grid alone has the required proportions.
For finite \(\lambda=a/b\) in lowest terms, the integer \(bk-as\) has a constant subsequence or a subsequence diverging in absolute value.
At \(\lambda=0\) it equals \(k\to\infty\).
For \(B=0\) and \(A\ne0\) the divisibility \(s\mid A+Bk\) eventually fails.
For \(B\ne0\) any infinite set of divisibilities forces stabilization of the integer quotients at \(B\lambda\), hence rationality and \(B(bk-as)=-bA\).
This proves vanishing of every fixed nonconstant Fourier mean in the irrational and diverging cases.
The kernels in C904 v276 have integral one by orthogonality and are bounded by \(4/(M|1-z|^2)\) away from one.
Uniform continuity therefore gives uniform approximation in the two coordinates, and a continuous nonnegative test supported in the neighborhood with positive integral gives the required lower proportion.

For a constant \(c\), the closed condition \(\eta^b=\zeta^c\) is necessary.
At \(\zeta=e^{2\pi ix}\) the values \(e^{2\pi i(aj+cx)/b}\) exhaust the allowed phases as \(j\bmod b\) varies because \(\gcd(a,b)=1\).
The proportion among all \(s\) indices satisfying both the chosen residue and \(j/s\in I\) tends to \(|I|/b\) for any fixed interval \(I\subset[0,1]\).
Continuity permits a sufficiently small interval, one-sided at zero if needed.
This covers \(b=1\), \(c=0\) and negative \(c\).

### Third and fifth roots

Expanding (14) gives coefficients \(f_1(w),\ \omega w(1+w)^2,\ \omega^2 w^2 f_2(w)\) in increasing powers of \(v\).
For \(w\ne0\) the imaginary part of \(w+w^{-1}\) equals \((1-|w|^{-2})\Im w\).
It is nonnegative on the punctured closed lower half-disk of radius \(r_3\), so \(f_2\) cannot vanish there, and \(f_2(0)=1\).
The reciprocal roots of \(f_1\) avoid the circle, and the inner root is in the lower half-plane with \(|w_0|<r_3\) by the decreasing function \(r^{-1}-r\).
This covers \(V=0\).
For freely available phases the sign change along the segment gives \(0<|w|<r_3\) and \(|R(w)|=|w|^p\), so \(\eta=R(w)e^{-pu}\) is allowed for \(e^u=w\).

For prescribed phase and finite \(p\ge6\), the lower branch of \(w^p\) is holomorphic inside and continuous up to the diameter, with limit zero at the origin.
On the diameter \(|R|=1\).
For \(y\ge0\), removing the common nonnegative square from the numerator and denominator in (15) can only decrease the ratio.
Using \(0\le y\le1131/1850<613/1000\) and \(\sqrt3/2>860/1000\) gives \(|R|>247/1473>1/6>r_3^6\) on the arc.
The last two strict inequalities follow from \(6\cdot247-1473=9\) and \(50^6-6\cdot37^6=230641546\).
Thus the set of parameters giving an interior zero is closed by compactness and boundary exclusion.
It is open relative to the interval by strict Rouché comparison on a small interior disk, which avoids the branch point.
Connectedness and the root at parameter zero imply existence at parameter one.
At \(a=b=c=1\) the forced substitution yields \((1-\omega w^2)(1-\omega w)(1+\omega^2w^3)\), confirming the stated obstruction to this third-root test.

In the remaining exact rational case \(a\ge1\) and \(1<h/b\le6\), with overlap at six.
The \(j\)-th degree bound in (16) simplifies to \(4(h+b)-bj\), and \(D(0)=1\).
A qualifying root is nonzero and \(u=b\log t_0\) gives both required powers for any choice of logarithm because \(a,b\) are integers.
If all pairs fail, every reciprocal root has modulus at most \((6/5)^{1/b}\), including the boundary case.
Factoring with constant term one gives \(L_{Jb}=-\sum\gamma_i^{Jb}\), whence (17) also holds for drops in degree and the empty product.
Every positive-degree term in \(A_\zeta-1\) satisfies \(0\le e\le d\), a condition closed under multiplication.
At \(bd+ae=Jb\), coprimality forces \(e=b\ell\), \(d=J-a\ell\), and \(h\ell\le J\).
Only \(\psi^{b\ell}=\zeta^{c\ell}\) enters, so reducing \(c\) modulo five is valid for this coefficient.
For any primitive \(\zeta\), a \(b\)-th root \(Q\) satisfies \(Q^{5b}=1\) and \((Q^c)^b=\zeta^c\).
This realizes a permitted phase for each of the four evaluations.

### Reproduction and independent finite verification

After inspecting the script and verifying its digest I ran `python -X utf8 -B mathematics/computations/programs/Yin_J_G0226/check.py` at the repository root.
It exited successfully and reproduced all six output lines in J226.
The code verifies that the unique constant term equals one, adds \(nA_n\) and subtracts each cyclic shift of an earlier row weighted by its coefficient, implementing (8) even with coincident terms.
Each binomial multiplication uses the existing list before extension, and the two types of shift have degrees \(a\) and \(2b+a\) and exponents \(c-bi\) and \(c+b(2+i)\).
Reduction modulo \(5b\) handles negative shifts.
The fixed series exponents increase strictly, so stopping at the first exponent above \(N\) is exact.
All comparisons use integers.

I made the following separate calculations in memory and then compared the individual outputs with the hashed functions.
For fixed \(s\) I formed \(X=\sum_{j=1}^{22}(-u)^j z^{\binom j2}\) and accumulated \(\sum_{r=1}^{22}(-1)^{r+1}X^r/r\) with rational coefficients through \(u\)-degree 22.
The cap is the maximum of \(\lfloor N/(s+1)\rfloor\) for \(0\le s<50\) with \(N=12(s+1)+5\) and replacements \(19,44,78,114\) at \(0,1,5,8\).
For each choice I summed coefficients with \((s+1)d+e=N\) in \(u^dz^e\) and multiplied by \(N\).
All 50 signed values agreed and every \(N\) lay in \([1,25(s+1)]\).
The minimum of \(|L_N|-12N\) was 18 at \(s=0,N=19,L_N=246\).

For period five I worked before substitution in \(\mathbb Z[Z]/(Z^5-1)\) with independent variables \(w,v\).
For each \(0\le j\le4\) and each subset \(I\) of \(\{0,1,2,3\}\), I added the monomial
\[
 (-1)^{j+|I|}w^{j+2|\{i\in I:i\ge j\}|}v^{|I|}
 Z^{j(j+1)/2-\sum_{i\in I,\ i<j}i+\sum_{i\in I,\ i\ge j}(2+i)}.
\]
These 80 choices expand the numerator of (11) by selecting the nonconstant terms of the indicated factors.
I removed the constant one to obtain \(X=A_Z-1\).
I computed the two bivariate logarithmic derivatives through \(w\)-degree 30 by ordinary multiplication,
\[
 (W,V_*)=(w\partial_w X,v\partial_v X)\sum_{m=0}^{29}(-X)^m
             \pmod{w^{31}} .
\]
Each derivative factor has positive \(w\)-order, so the omitted products have order at least 31.
I also verified \(eW_{d,e}=d(V_*)_{d,e}\) at every coefficient.
Only after this calculation did I collect terms with \(bd+ae=Jb\).
For a term of \(Z\)-exponent \(i\), I added its coefficient in \(bW+aV_*\) to the entry \(i+ce/b\bmod5\).
This is the chain rule for \(t\,d/dt\), and \(d\le J\) proves the truncation sufficient.
I evaluated the square sum independently as \(\sum_{i<j}(x_i-x_j)^2\), which expands to (19) and equals the sum over the four primitive evaluations by orthogonality.

For \(h>10\), only \(e=0\) occurs at \(J=10\).
Dividing out \(b\) leaves \(W_{10,0}=(-159,35,-30,95,55)\) with square sum \(197264\).
Since \(4(h+b)\le28b\), the strict margin after cancelling \(b^2\) is \(5^{20}\cdot197264-4\cdot28^2\cdot6^{20}=7346848167118757264\).

For \(J=30\) I enumerated \(1\le b\le9\), \(1\le a\le\min(5b,10-b)\), \(\gcd(a,b)=1\) and all five residues.
The counts of pairs by \(h=2,\ldots,10\) were \(1,2,2,4,2,5,3,5,3\).
All 135 vectors agreed entry by entry with the cyclic rows, with zeros at every index outside \(b\mathbb Z\).
The minimum square sum was \(32374516126\) at \((h,b,c)=(2,1,1)\), with vector \((4158348,4136750,4073105,4064465,4107320)\).
Every individual strict inequality held, and even \(5^{60}\cdot32374516126>4\cdot76^2\cdot6^{60}\) with \(4(h+b)\le76\).
In each range (17) would bound the sum of four squares by the smaller side of the corresponding strict comparison after clearing denominators.
Thus at least one allowed pair gives the required interior zero.

### Source coverage and conclusion

I found the source identifications and applicability sufficient at the cited interfaces.
I used the local source inspections for the indicated editions and accepted the stated external results at that depth.
I did not re-audit the original source proofs or the entire earlier C855 proof.
Den09 supplies Haar probability and natural logarithms.
Hay59's centered (1.2) with the recorded boundary treatment gives the root formula after removing zero roots as a monomial.
The logarithmic singularities on the circle are integrable, and replacing \(\log|P(0)|\) by \(\log|A|+\sum_i\log|\beta_i|\) for the remaining polynomial recovers the full leading coefficient.
For \(P_{n,k}\) the constant term is one, so every interior contribution in (1) is available.
DS17 is used only at fixed support with its cited foundations accepted.
Sha23 gives the strict comparison on closed disks used above, counting multiplicity via the argument principle.
I checked the elementary approximation directly, independently of the broader height conclusions of C904.

Every hypothetical sequence has a subsequence in the cases examined, and a single positive bound \(\kappa\log(1/r_q)\) on that subsequence contradicts convergence to zero in the moving case.
This proves existence of an absolute gap without an explicit value.
The count gives no allocation of these roots to any particular irreducible factor.
A sequence of such factors with measures tending to zero would require \(d/(s+1)\to\infty\).
The proof gives no reduction of the general small positive measure problem to this family.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1027_v1.md#origin) | I checked the scope of the comparison with the adjacent Gaussian differences. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1027_v1.md#statement) | I checked the parameter range, complement, total measure, annulus and quantified factor bound. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G1027_v1.md#quotient) | I checked the extreme terms, examples, coefficient extraction, ratios and interior zero multiplicities. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_G1027_v1.md#factors) | I checked the geometric exclusion and the actual-degree unit estimate for each irreducible factor. |
| [Finding](#finding) | [Bounded parameters](../../claims/Yin_C_G1027_v1.md#fixed) | I checked denominator clearing, compact convergence, the Fourier estimate, both coefficient ranges and the interior zero comparison. |
| [Finding](#finding) | [Block sums](../../claims/Yin_C_G1027_v1.md#blocks) | I checked both radii, the periodic numerator, its denominator and uniform tails through the incomplete block. |
| [Finding](#finding) | [Rescaled zeros](../../claims/Yin_C_G1027_v1.md#branches) | I checked all exponential limits, the common neighborhood, strict disk comparison, injectivity and total contribution. |
| [Finding](#finding) | [Phase restrictions](../../claims/Yin_C_G1027_v1.md#phases) | I checked every limiting ratio, the character argument and the exact residue class proportions. |
| [Finding](#finding) | [Third roots](../../claims/Yin_C_G1027_v1.md#third) | I checked the factorization, free and prescribed phases, branch continuity, homotopy and the forced-phase obstruction. |
| [Finding](#finding) | [Fifth roots](../../claims/Yin_C_G1027_v1.md#fifth) | I checked the degree bound, logarithm lift, reciprocal power sums and phase independence at the selected degree. |
| [Finding](#finding) | [Integer inequalities](../../claims/Yin_C_G1027_v1.md#counts) | I checked support, orthogonality, both finite reductions and strict margins against the four evaluations. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G1027_v1.md#conclusion) | I checked the subsequence contradiction and the remaining degree dependence for factors. |
| [Finding](#finding) | [J226 scope](../../computations/programs/Yin_J_G0226/readme.md#statement) | I matched both sets of parameters and the reduced test to the proof. |
| [Finding](#finding) | [J226 files](../../computations/programs/Yin_J_G0226/readme.md#files) | I checked the triple representation and modular shifts against the program. |
| [Finding](#finding) | [J226 check.py](../../computations/programs/Yin_J_G0226/check.py) | I inspected and ran the exact hashed script and compared its signed values and full arrays with separate calculations. |
| [Finding](#finding) | [J226 reproduction](../../computations/programs/Yin_J_G0226/readme.md#run) | I used the exact root command with the embedded inputs and bytecode generation disabled. |
| [Finding](#finding) | [J226 results](../../computations/programs/Yin_J_G0226/readme.md#results) | I reproduced the output and verified the minima, counts, vector and scope by independent arithmetic. |
| [Finding](#finding) | [L457 v3 finite products](../../ledger/Yin_L_G0457_v3.md#gaussian-finite-cancellation) | I verified the two product ratios, recurrence, endpoint values and cyclotomic property used in (4) and (5). |
| [Finding](#finding) | [L457 v3 comparison](../../ledger/Yin_L_G0457_v3.md#gaussian-eight-term-full-cost) | I checked the clearing identity and term bound as context for the omission. |
| [Finding](#finding) | [C855 v2 A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the raw square norm for nontorsion units at their actual degree. |
| [Finding](#finding) | [C855 v2 descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the embedding weights and descent in (SC16) through (SC20) used for the factor estimate. |
| [Finding](#finding) | [C855 v2 selection](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I verified the selection of the argument and independent coverage of part A. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I relied on the fixed review of the reciprocal endpoint and the all-degree unit bound within its recorded limits. |
| [Finding](#finding) | [C904 v276 approximation](../../claims/Yin_C_G0904_v276.md#moving) | I checked the kernel estimate and uniform approximation for continuous functions of two phases. |
| [Finding](#finding) | [C904 v276 selection](../../claims/Yin_C_G0904_v276.md#decision-sparse-valuation-and-height-limits) | I verified the location and coverage of the elementary approximation within the selected moving argument. |
| [Finding](#finding) | [R2209 v1](Yin_R_G2209_v1.md#finding) | I checked the recorded scope for the continuous test functions in the moving argument. |
| [Finding](#finding) | [R2210 v1](Yin_R_G2210_v1.md#finding) | I checked the recorded coverage of the Fourier convergence and product kernels. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the Haar probability and natural logarithm conventions of arXiv:0905.0604v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with leading coefficient, monomial removal and circle roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2), with the inspected boundary argument. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | I used the univariate fixed-support consequence of arXiv:1606.04376v2, Theorem 2, p. 2, with the recorded §4 limits. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I used Corollary 7.44, pp. 83–84 of the 14 May 2023 Princeton notes, for all three strict disk comparisons. |
