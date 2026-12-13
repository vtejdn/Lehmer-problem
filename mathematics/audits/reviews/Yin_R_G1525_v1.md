---
author: Yin
---

# Independent review of the square Hankel determinant and the least capacity cut

<a id="finding"></a>
## Whole proof of C0858 v10

At 2026-12-12T21:01 UTC I completed this independent mathematical review for Yin of the [fixed candidate](../../claims/Yin_C_G0858_v10.md), SHA-256 `71D05C3DD68E5E47C64742C0967DD02C685BCFFBD31117D75FE57392146E5520`.
I was the reviewing agent and took no part in development or repair.
I received the fixed input and the requested checks without proposer discussion, defense or a prior verdict on it.
I formed my findings from the statement, proof, dependency arguments and source passages before consulting the earlier project findings listed below.

**I recommend a proved assessment for (1), the all-index upper estimate and the simultaneous subsequence estimate at the stated fixed-input scope.**
The minimum log capacity is \(-c\), attained by \(K_0\), and \(\log|\Delta_m|/m^2\) has this limit superior.
I found no unresolved mathematical premise in (2)–(10) or the passage to the minimum.
The source follow-up below concerns attribution and registration.
This finding makes no adoption and covers neither a later version nor completion of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).
There is no lower estimate here at every index, no degree-uniform error or return time, and no unrestricted lower bound for positive Mahler measure.

### Input and harmonic construction

I used the monic irreducible reciprocal integer polynomial \(P\) of v8 with constant term one, positive total logarithmic measure \(\mu\) and degree \(d\) preserved by every positive power of a root.
Odd degree would give the excluded root \(-1\), so \(d\ge2\) is even.
For \(e=2,4\) the powered conjugates are distinct and inversion permutes them.
The reversed products are integral with both endpoints one.
Intersecting orbits would coincide and have equal measure, impossible since the measures are \(2\mu\) and \(4\mu\).
The simple zeros exclude a square in \(\mathbb C(x)\) and give a nonzero base derivative at each ramification point.
Elsewhere the derivative in the sheet coordinate is nonzero in the charts of v8, so the cover is connected and smooth.
All \(2d\) branch values remain finite and simple in \(z=1/x\), and both \(x=0\) and \(x=\infty\) are unbranched.
At \(x=0\) the germ with value one is \(y/B\) on the plus sheet, and at \(x=\infty\) the two values are again \(1,-1\) since \(z^d B(1/z)\) has constant term one.

At a branch point \(z-z_0=t^2\), the zero of \(dz\) cancels that of \(w\).
At \(Q_\pm\) one has \(z^j dz/w=-x^{d-j-2}dx/y\).
This gives residues \(-1,+1\) for \(j=g=d-1\) and holomorphy for the \(g\) independent lower terms.
Lifting the triangulation loses precisely one vertex per branch value from the doubled count.
With ranks one in degrees zero and two this gives \(b_1=2-(4-2d)=2g\).
Zero real periods of a holomorphic combination give a global harmonic real primitive, constant by compactness, so its differential and then the holomorphic combination vanish.
The real period map is therefore an isomorphism by dimension.
The leading form has unambiguous real periods on the compact homology classes since loops about the deleted points contribute only imaginary periods.
This proves existence and uniqueness of the correction without choosing a cut first.

The involution negates the differential, so the sum of the two primitive values is constant.
Subtracting half that constant gives oddness, opposite regular parts in (2) and zero at each ramification point.
A punctured disk about \(Q_+\) is positive and one about \(Q_-\) is negative.
Any other positive component would have compact closure away from both poles, boundary values zero and an interior positive maximum.
The negative case follows by involution.
The zero set projects to a compact set avoiding \(z=\infty\).
Every fibre outside it has exactly one positive lift, including \(Q_+\) over infinity in the extended positive domain.
This bijective local biholomorphism has a holomorphic inverse.
The only poles of \(f\) are the simple poles at \(D_B\), so composition with this inverse proves the asserted holomorphic admissibility.

### Capacity and sign of the constant

The function \(g_0=|G|\) descends continuously to the finite plane, including at the ramification values, by invariance under the finite quotient.
It is harmonic locally off \(K_0\) and satisfies the local sub-mean inequality at its zeros by nonnegativity.
The Green normalization of the descended function is \(\log|z|+c+O(|z|^{-1})\).
For \(g_0\) the Riesz measure \(\sigma\) is positive, locally finite and supported on \(K_0\).
I checked [CE11, arXiv:math/0607743v2, §3, pp. 4–5, Theorems 3.1–3.2](https://arxiv.org/pdf/math/0607743v2#page=4) through the reference in C0345 v904.
The kernel there is the logarithm of the squared distance with \(dd^c=\Delta/(4\pi)\), and Jensen's formula has half the mean difference.
Both give \(\sigma=2dd^c g_0\) for the unsquared distance.
The hypotheses hold on every closed disk after scaling, since \(g_0\) is subharmonic on the plane.
Beyond the support the slope of the circular mean in \(\log r\) is the entire mass, hence one.
On disks enclosing the support the potential \(U_\sigma(z)=\int\log|z-u|\,d\sigma(u)\) differs from \(g_0\) by a harmonic function, with a constant from scaling absorbed in that function.
These differences agree on nested disks and \(g_0-U_\sigma\to c\) at infinity.
Harmonic Liouville gives \(U_\sigma=g_0-c\) pointwise, using the subharmonic representatives also on the support.

Write \(L(\nu,\tau)\) for the mutual integral with kernel \(\log|z-u|\).
On compact supports the positive part is bounded, so the continuous potential gives absolute integrability for the self-integral and \(L(\sigma,\sigma)=-c\).
In particular \(\sigma\) has no atoms.
Let \(\delta_l\) be the maximum absolute Vandermonde raised to \(2/(l(l-1))\).
The expected log product on \(l\) independent samples is \(-c\binom l2\), giving \(\log\delta_l(K_0)\ge-c\).
Hence a maximizing tuple has pairwise distinct entries.

For a signed measure as in v10 the exponential difference has constant sign for each fixed distance.
Integrating the exponent from \(1\) to \(r^2\) gives the stated factor \(1/2\) and the integrable truncation bound.
Total mass zero cancels the constant kernel.
For fixed \(t>0\) the Gaussian expansion on the compact support is absolutely uniform and its quadratic form is a sum of nonnegative multiples of squares of real weighted moments.
Dominated convergence thus gives \(L(\eta,\eta)\le0\).
The circle potential with center \(p\) is \(\log\max(\epsilon,|z-p|)\), including on the circle by the integrable logarithmic singularity.
This verifies the self-term, absolute integrability also for overlapping circles and the cross-term lower bound by a second mean inequality.
With \(\rho\) formed from a maximizing tuple, the two estimates give
\[
 (1-1/l)\log\delta_l(K_0)+l^{-1}\log\epsilon
 \le L(\rho,\rho)
 \le 2L(\rho,\sigma)-L(\sigma,\sigma)
 \le -c+2\sup_{\operatorname{dist}(z,K_0)\le\epsilon} g_0(z).
\]
First send \(l\) to infinity, then use continuity near the compact zero set as \(\epsilon\downarrow0\).
This proves \(\log\operatorname{cap}K_0=-c\) with finite \(c\), without a connectedness assumption on the cut.

### Spaces, complementary minor and adjacent indices

The two charts give \(\pi_*\mathcal O_X=\mathcal O\oplus\mathcal O(-d)\), leaving precisely \(x^{-1},\ldots,x^{1-d}\) in the second summand of the Laurent quotient for \(H^1\).
Thus the algebraic genus is \(g\) as required.
I checked the retained [The26b, Tag 0B5B, (53.5.0.3) and Lemma 53.5.2](../../literature/pdf/The26b/0B5B--20261105.html#0BS6) against U006.
The source allows any field and this smooth connected proper complex curve is Gorenstein with full constant field.
For any divisor \(E\) of degree \(>2g-2\), the divisor \(K_X-E\) has negative degree and no section, giving \(h^0(E)=\deg E+1-g\).
This use over \(\mathbb C\) follows from the general statement independently of the finite-field application in U006.

Where \(B\) is a unit the frame \(1,f\) over the base spans the cover algebra.
At \(B=0\), multiplying \(1,A/y\) by the local equation \(y\) gives the basis \(y,A\).
At infinity \(f=w/(z^d B(1/z))\), so the frame glues unchanged and \(\pi_*\mathcal O_X(D_B)=\mathcal O^{\oplus2}\).
The two simple zeros and poles of \(x\) give \(\operatorname{div}(x)=Q_++Q_--H\).
Writing \(E_m=D+mQ_--mQ_+\), one has
\[
 E_m-m\operatorname{div}(x)=D+mH-2mQ_+.
\]
Thus multiplying by \(x^m\) gives exactly the polynomial pair of degrees \(<m+k\) from the two copies of \(\mathcal O(m+k-1)\) on the base, with the \(2m\) conditions in (3).
The degrees of \(E_m\) and \(E_m-Q_+\) are \(g-1+r\) and \(g-2+r\), both above \(2g-2\) since \(r=2k\ge2d\).
The latter divisor is the componentwise minimum of \(E_m,E_{m+1}\).
This gives dimensions \(r,r-1\), the two descriptions of \(W_m\) and full row rank \(2(m+k)-r=2m\).
The same degree argument for \(E_m-Q_-\) also covers \(\ell_0^-\).

Contracting independent rows leaves a nonzero top vector on their kernel.
Expansion on the raw coordinate wedge gives its complementary minors with only permutation signs.
Deleting the last \(k\) coordinates of each polynomial leaves the first \(m\) monomials in each.
The \(U\) columns clear the first \(m\) rows and the remaining \(a_{m+i-j}\) become \(a_{i+j+1}\) after reversal with sign \((-1)^{m(m-1)/2}\).
This proves (4), including the empty determinant at \(m=0\).

For (5) append the minus constant row to rows \(0,\ldots,2m+1\) at the plus point in the larger space.
It restricts to \(\ell_{m+1}^-\) because the section includes \(x^{-m-1}\).
Moving the two constant rows first leaves the block \((1,1),(1,-1)\) on the constant columns, with determinant \(-2\) and zero entries elsewhere in those rows.
After these contractions only positive monomials remain.
Dividing those pairs by \(x\) takes the remaining rows to orders \(0,\ldots,2m\) at \(Q_+\), the last giving \(\ell_m^+\) on the smaller kernel.
The two rational realizations agree because \(x^{-m-1}x=x^{-m}\).
The omitted permutations cost only sign, so the factor has modulus two even at a zero of \(\Delta_m\).

### Weighted norms and varying holomorphic sections

On a disk with frame \(e_\alpha\) of \(\mathcal O(D)\) write \(s=h_\alpha e_\alpha\).
The local expression \(h_\alpha u_\alpha^m\) is holomorphic since \(u_\alpha\) contributes \(x^{-1}\) at \(Q_+\) or \(x\) at \(Q_-\) times a holomorphic unit, and is a unit elsewhere.
The real parts of the local logarithms of these units include the constants \(c,-c\) at the two points.
Consequently (6) is the supremum of \(|h_\alpha u_\alpha^m|\,|e_\alpha|_D\).
In frame \(1\) the coefficient moduli at the marked points are \(e^{mc}|\ell_m^+(s)|\) and \(e^{-mc}|\ell_m^-(s)|\).
This proves the upper bounds in (7).
On closed pole disks maximum modulus costs at most the ratio of the maximum and minimum frame norms.
On the remaining compact set \(e^G\) and its inverse are bounded, proving the two-sided norm comparison on \(W_m\) independently of \(m\).

A maximizing tuple exists in the compact product of unit balls and has nonzero determinant by rescaling any basis.
Replacing column \(i\) by a unit vector shows that the \(i\)-th coordinate functional has norm at most one, giving (8).
On an overlap the expressions transform by
\[
 (h_\alpha u_\alpha^m)=(e_\beta/e_\alpha)
                  (u_\alpha/u_\beta)^m(h_\beta u_\beta^m).
\]
The ratio of the meromorphic factors extends across any common marked point by identical orders and is constant of modulus one on each component.
There are at most countably many components because they are disjoint open sets in a second countable surface for each pair of charts.
After diagonal extraction the powers of the phases converge componentwise, and the cocycle identities persist on every triple overlap.
Frame bounds on compact subdisks and Cauchy estimates give locally uniform subsequential convergence for all \(r\) columns on all disks.
The limit uses the same fixed metric factors because the extra transitions are unitary.
On a finite covering by smaller relatively compact disks the suprema of each fixed linear combination therefore converge.
Inequality (8) passes to the limit and prevents any loss of dimension.

For a nonzero limiting column there are finitely many zeros since the transitions are invertible and \(X\) is compact and connected.
In disjoint coordinate disks enclosing these zeros with zero-free boundaries, convergence preserves the multiplicities in total by the argument principle.
On the compact remainder the limit norm is bounded below, excluding escaping zeros.
Before passage to the limit the zero divisor is \(\operatorname{div}(s)+E_m\), so the count remains \(g-1+r\).
If either rescaled dual norm in (7) approached zero, every limiting column would vanish at the corresponding \(Q\).
Division by the first column cancels all transitions, giving \(r\) independent meromorphic functions with poles bounded by its zero divisor minus \(Q\).
For any such function \(h\), both \((h+h\circ\iota)/2\) and \((h-h\circ\iota)/(2y)\) descend by invariance.
Even Laurent series give meromorphic descent at the branch values and principal part subtraction gives rationality on the sphere.
Thus \(h\in\mathbb C(x,y)\) and the bounding divisor is algebraic over \(\mathbb C\).
Its degree \(g-2+r\) permits only \(r-1\) independent functions by the checked Riemann–Roch formula.
This contradiction proves both lower bounds without assuming that arbitrary limiting transitions are trivial.

### Exterior norm, jets and returns

Extending each kernel functional of norm at most one by complex Hahn–Banach proves the upper contraction estimate.
A phase-adjusted norm maximizer for \(\ell\), rescaled to \(\ell(v)=1\), has norm \(1/\|\ell\|_*\).
Expansion along \(v\) in \(v\wedge\iota_\ell\Omega=\Omega\) has at most \(l\) terms, each bounded by \(\|v\|\|\iota_\ell\Omega\|_{\ker\ell}\).
This verifies the lower factor \(1/l\).
With \(C\ge1\) a two-sided comparison constant on \(W_m\), the exterior norms there differ by at most \(C^{r-1}\) in either direction.
Writing \(b_m=\|\Omega_m\|_m\) and \(d_m^\pm=\|\ell_m^\pm\|_{m,*}\), (5) gives
\[
 \frac{2}{r C^{r-1}}\frac{d_m^+}{d_{m+1}^-}
 \le \frac{b_{m+1}}{b_m}
 \le 2r C^{r-1}\frac{d_m^+}{d_{m+1}^-}.
\]
The dual ratio contributes \(e^{-(2m+1)c}\) up to fixed factors.
Summing the odd integers from \(1\) to \(2m-1\) gives \(m^2\), with bounded logarithmic loss per step and fixed \(b_0>0\).

At the two points \(H_\pm\) of \(H\), the expression in the divisor frame is
\[
 z^{k-1}s=z^{m+k-1}\big(U(1/z)+f_\pm(z)V(1/z)\big).
\]
Here \(f_\pm\) denote the expansions in \(z\) at \(H_\pm\).
Modulo \(z^k\) only the descending coefficients of degrees \(m+k-1,\ldots,m\) enter.
In coefficient pairs the transformation is block triangular with diagonal rows \((1,1),(1,-1)\) at each order.
Multiplication by the respective \(u_\pm^m\) adds triangular determinants with product of moduli \(\exp(km(G(H_+)+G(H_-)))=1\).
Thus the normalized jet map \(J_m\) satisfies \(|(\wedge^r J_m)\Omega_m|=2^k|\Delta_m|\).
The frame bounds on fixed circles and Cauchy's formula bound all jet dual norms by a fixed constant \(M\), so \(2^k|\Delta_m|\le M^r b_m\) for every \(m\).

For a specified element \(a\) of any compact metrizable group, combine it with the countably many phases into one element of a compact metrizable product.
If powers at increasing \(n_j\) converge, powers at \(n_{2j}-n_j\ge j\) tend to the identity by continuity of multiplication and inversion.
One may take increasing differences by extraction.
No commutativity of the ambient group is needed.
Further extraction preserves all returns.
The limiting transitions now give \(\mathcal O(D)\) itself, whose analytic sections are rational in the divisor realization by the descent above.
The \(r\) limits are a basis and the jet map on them is invertible because its kernel is
\[
 H^0(X,\mathcal O(D-kH))=H^0(X,\mathcal O(D_B-H))
 =H^0(\mathbf P^1,\mathcal O(-1)^{\oplus2})=0.
\]
Use the same local factors in the cover and the jets.
Cauchy's formula then passes every required coefficient to the limit.
For \(B_m\) the maximizing basis wedge, its coordinate forms give \(\|B_m\|\ge1\) and the determinant expansion gives \(\|B_m\|\le r!\).
Writing \(\Omega_m\) as a scalar multiple of \(B_m\) gives exactly
\[
 \frac{2^k|\Delta_m|}{b_m}
     =\frac{|(\wedge^r J_m)B_m|}{\|B_m\|}.
\]
The jet determinant in the numerator on the right tends in modulus to a positive number.
Even the lower bound may be chosen independently of \(a\) after extraction, since the possible limiting tuples lie in the compact set of unit-ball tuples in \(V_0\) satisfying (8), all bases with nonzero jet determinant.
Fixing \(k=d\) and the metric for \(P\) gives the claimed \(O_P(m+1)\) on that sequence, with no bound on when returns occur.

Metrizability in the statement matters.
For example in the compact product \(\mathbb T^{\mathbb T}\) take \(a=(\zeta)_{\zeta\in\mathbb T}\).
Sequential return would imply \(\zeta^{m_j}\to1\) for every \(\zeta\), contradicting dominated convergence for normalized circle measure since all positive powers integrate to zero.
The claim asks for one sequence for each specified element in the stated class.

### Arbitrary admissible cuts

In v6 take the splitting field of \(S=AB\), \(n=n_*=2d\), \(b=K=R=2\), and singleton coefficients one.
The constant germ has zero logarithmic derivative, while \(2\,df/f=dA/A-dB/B\) has residues \(+1\) at the zeros of \(A\) and \(-1\) at those of \(B\).
For \(U_t=P_{2^t}\) the even coefficients of \(U_t(x)U_t(-x)=U_{t+1}(x^2)\) in v4 are signed squares plus twice integral cross terms.
This operation fixes the coefficients modulo two and takes congruence modulo two to congruence modulo four.
Hence \(A\equiv B\bmod4\) and \(\sqrt{AB}/B=f\) is integral by the constant-one square-root criterion.
The actual analytic estimate only needs the specified exterior extension.

The first \(2m\) rows lie in \(L_m=2m+2d-1\).
Clearing the unit columns and reversing leaves \(a_{i+j+1}\) with \(0\le i,j<m\), so there is no displaced exponent.
For any admissible \(K\), fill its bounded complementary components.
Polynomial maximum modulus in each variable preserves every finite diameter.
The empty set cannot be admissible because the square of a holomorphic continuation cannot have a simple zero at a zero of \(z^d A(1/z)\).
For a nonempty filled set the closed dyadic squares meeting it include every incident square at grid contacts.
Their union contains it in the interior, and the oriented boundary chain \(\Gamma\) after cancellation lies in the continuation domain and winds once on the filled set.
Subtracting this chain from a large positive circle has zero index outside that domain, which justifies deformation also at touching vertices.

Write \(F(z)=f(1/z)\) for the continuation.
Integration of \(z^{i+j}F(z)\,dz/(2\pi i)\) extracts precisely the shifted coefficient.
On a fixed chain all factors are bounded with finite integration length.
Column multilinearity gives one Vandermonde and permutation averaging of the remaining monomials gives a second divided by \(m!\).
Thus for \(m\ge2\)
\[
 |\Delta_m|\le
 \frac{(\operatorname{length}(\Gamma)\sup_\Gamma |F|/(2\pi))^m}{m!}
 \,\delta_m(\Gamma)^{m(m-1)} .
\]
This gives coefficient one at scale \(m^2\), equivalently \(1/4\) at scale \((2m)^2\).
First let \(m\) increase on each fixed contour and bound its capacity by that of the square union.
The nested unions decrease to the filled set since their points lie within one square diagonal of it.
For fixed tuple size, compactness of maximizing tuples gives convergence of finite diameters.
Taking the infimum over tuple sizes then proves decreasing convergence of capacities, since deleting one point in all ways counts each pair \(l-1\) times in an \((l+1)\)-tuple.
This includes zero limiting capacity, which would contradict the finite subsequential exponent already proved.
Consequently every admissible cut has log capacity at least \(-c\), attained by \(K_0\).
No direction of the argument invokes generic divisors, consecutive nonsingular minors, arithmetic lower bounds or Padé asymptotics.

### Source completeness and prior evidence

I accept the stated Riemann–Roch and Riesz–Jensen inputs at statement and applicability depth.
I also checked [Dim19, arXiv:1912.12545v1](../../literature/pdf/Dim19.pdf#page=3), Lemma 2.1 and Proposition 2.2 on pp. 3–4 after coefficient reversal, §3 on pp. 12–13 for transfinite diameter and the shifted determinant comparison on p. 14.
Here \(AB\equiv A^2\bmod4\) and \(B(0)=1\).
The contour estimate and Green constant above are checked directly.

For the named extension step in v10 line 227 I checked and accept [Th. Schlumprecht, Functional Analysis I, 9 September 2023, Theorem 1.4.3, p. 18](https://people.tamu.edu/~t-schlumprecht/course_notes_math655_23c.pdf#page=18) with the ambient complex norm as seminorm and the kernel as subspace.
The same notes, [Theorem 1.5.1, pp. 21–22](https://people.tamu.edu/~t-schlumprecht/course_notes_math655_23c.pdf#page=21), identify the determinant maximization in (8) as the Auerbach basis construction, proved directly in v10.
I checked [Yattselev, arXiv:1406.0832v1, §2.2, p. 6 between (9) and (10)](https://arxiv.org/pdf/1406.0832#page=6) for the comparison with the imaginary periods and residues \(+1,-1\) at the two infinities.
His contour setting supplies no premise here.
I did not audit the original external proofs in full or assess priority.

The candidate names Hahn–Banach without a locator and gives the basis argument without its standard identification.
The checked locators above supply both.
I found no corresponding bibliography entries for Schlumprecht or Yattselev in the inspected registry.
The responsible agent should register those works and carry the precise attributions into the consuming record within its writing authority.
There is no outstanding mathematical input from that follow-up.

After my own checks I compared [R1521](Yin_R_G1521_v1.md#finding) on the model and jets, [R1497](Yin_R_G1497_v1.md#finding) on the dyadic levels, and [R1499](Yin_R_G1499_v1.md#finding) on contours.
I also compared [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole) and [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) on capacity conventions, trial measures and decreasing sets, and [R1503](Yin_R_G1503_v1.md#finding) on the CE11 normalization.
Their applicable findings agree at those interfaces.
No earlier verdict supplies the new lower bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0858_v10.md#statement) | All input hypotheses, germ and shift, admissibility, (1), all-index bound, simultaneous sequence and fixed-input limits. |
| [Finding](#finding) | [Harmonic construction](../../claims/Yin_C_G0858_v10.md#harmonic) | Periods, residues, (2), signs, projection, connectivity and holomorphic extension. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G0858_v10.md#capacity) | Green normalization, Riesz mass, pointwise potential, signed energy and both diameter bounds. |
| [Finding](#finding) | [Spaces](../../claims/Yin_C_G0858_v10.md#spaces) | Dimensions, (3)–(5), complementary minors, common kernel and exact contraction factor. |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0858_v10.md#norms) | (6)–(8), uniform comparisons, changing transitions, holomorphic limits, zero counts, rational descent and both dual estimates. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0858_v10.md#growth) | Exterior constants, (9), normalized jet determinant, sheet factors and the upper bound. |
| [Finding](#finding) | [Returns and contours](../../claims/Yin_C_G0858_v10.md#return) | Compact metrizable groups, limiting jet isomorphism, (10), error dependence, all cuts including the zero-capacity exclusion and minimality. |
| [Finding](#finding) | [Square window](../../claims/Yin_C_G0858_v8.md#statement) | Exact polynomial assumptions, square root, curve, divisors, genus and shifted determinant over the complex numbers. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G0858_v8.md#model) | Complex charts, two direct images, divisor of x and twisting at infinity. |
| [Finding](#finding) | [Jet restriction](../../claims/Yin_C_G0858_v8.md#jets) | Polynomial coordinates and the plus-point truncation in characteristic zero. |
| [Finding](#finding) | [Square minor](../../claims/Yin_C_G0858_v8.md#lifting) | Only the sign and shift of (3). |
| [Finding](#finding) | [Dyadic levels](../../claims/Yin_C_G0858_v4.md#construction) | First two powered levels, simple disjoint full orbits, endpoints and integral square root with inversion. |
| [Finding](#finding) | [Taylor data](../../claims/Yin_C_G0858_v6.md#joint) | Two singleton supports, unit coefficients, residue differences at every branch site and row count. |
| [Finding](#finding) | [Contour estimate](../../claims/Yin_C_G0858_v6.md#contour) | Analytic upper bound of (10) for the first 2m rows, coefficient extraction, constants, filling and boundary chains. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity as transfinite diameter and the sign of the constant at infinity. |
| [Finding](#finding) | [Vandermonde expectation](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Finite-energy probability and the lower bound on log capacity only. |
| [Finding](#finding) | [Continuity](../../claims/Yin_C_G0855_v6.md#argument) | Nested square approximation, fixed tuple limits and decreasing capacity through zero. |
| [Finding](#finding) | [Logarithmic potential](../../claims/Yin_C_G0345_v904.md#area) | CE11 local Riesz and Jensen formulas and measure convention only. |
| [Finding](#finding) | [Riemann–Roch](../literature/The26b/Yin_U006.md#the26b-u006) | General curve statement of Tag 0B5B on the complex curve for the two high degrees, including divisors from limiting sections. |
