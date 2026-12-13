---
author: Yin
---

# Independent review of the good-prime limit and the theta height

<a id="finding"></a>
## Finding on C0858 v9

At 2026-12-12T20:48 UTC I completed the independent mathematical examination for Yin of the [fixed candidate](../../claims/Yin_C_G0858_v9.md), SHA-256 `6DB9405A7DE8F94417FD4167DF3A4C2ED568B8499D4F8D065075C2ABD85868E3`.
**I recommend a proved assessment of (1) with the full stated index set, the geometric construction and identities (2)–(5).**
I found no blocking mathematical defect or unresolved source premise at these scopes.
This finding makes no adoption.

I was the reviewing agent in a separate context and took no part in development or repair.
I received the fixed target and review instructions without proposer discussion or defense.
I read the claims including their attached assessment metadata, checked the necessary arguments, source notes and originals, and formed my findings before opening earlier R findings.
I then compared [R1521](Yin_R_G1521_v1.md#finding) with the [v8 decision](../../claims/Yin_C_G0858_v8.md#decision-section-lifting).
The v8 text through the last sentence before the assessment history, with one terminating LF, has exactly R1521's reported SHA-256.
Its independent coverage applies to the square window, lifting and upper bound.
The height paragraph there is a question.
I also compared the relevant portions of [R1497](Yin_R_G1497_v1.md#finding) and [R1086](Yin_R_G1086_v1.md#raw-p2-whole) after checking the dyadic and capacity arguments.
No height assertion from v9 enters those premises.

### Input and the common indices

Irreducibility and positive measure exclude the odd-degree reciprocal case because it forces the root \(-1\).
Thus \(d\ge2\) is even.
Full degree makes each of the two powered orbits simple, and reciprocity makes inversion preserve it.
The reversed products are integral with both endpoints one.
A common root would identify the orbits despite total logarithmic measures \(2\mu\) and \(4\mu\).

In [v4](../../claims/Yin_C_G0858_v4.md#construction) take \(b=2,\ j=J=1,\ T=2\).
In \(U_t(x)U_t(-x)=U_{t+1}(x^2)\) the even coefficients are signed squares plus twice integral cross terms.
This operation preserves each coefficient modulo two and takes inputs agreeing modulo two to outputs agreeing modulo four.
Hence \(A\equiv B\bmod4\), in agreement with [Dim19, Lemma 2.1, pp. 3–4](../../literature/pdf/Dim19.pdf#page=3) after reversing coefficients.
Proposition 2.2 there applies to \(AB\equiv B^2\bmod4\).
Dividing its constant-one square root by the series unit \(B\) gives the integral \(f=\sqrt{A/B}\), the inverse of the v4 quotient.
Equivalently \(4^k\binom{1/2}{k}\) has valuation \(k-v_2(k!)\ge1\) for \(k>0\), and the root recursion at odd primes divides by a unit.
This uses characteristic zero before reduction at two.

A simple zero of \(A\) excludes a rational square root, so \((f-1)/x\) is nonzero and nonrational.
In [BNZ22, §2.2, pp. 4–6, Corollary 2.3](../../literature/pdf/BNZ22.pdf#page=4), its matrix at index \(m-1\) over \(\mathbb Q\) has entries \(a_{i+j+1}\).
The direct argument in [v4](../../claims/Yin_C_G0858_v4.md#rank-proof) also works from the empty block.
After annihilating the first \(k\) moments with a monic polynomial of degree \(k\), the first surviving moment \(j\ge k\) gives zero cross terms and a nonzero antidiagonal of size \(j-k+1\), extending the nonsingular size to \(j+1\).
Thus the set in (1) is infinite independently of any distribution of primes.

### The curve and the polarizing line bundle

The two monic quadratic charts give a finite locally free double cover, hence a projective flat family over the indicated bases.
In characteristic zero and at every good prime the simple finite roots give a unit derivative of \(AB\) at ramification.
Off ramification the derivative \(2y\), or \(2y'\) at infinity, is a unit locally.
These tests give smoothness, and a simple root rules out a square in the geometric function field of the line.
The transition \(y'=x^{-d}y\) gives direct image \(\mathcal O\oplus\mathcal O(-d)\).
In the second summand the missing Laurent powers have exponents \(-1,\ldots,1-d\), giving genus \(d-1\).

Where \(B\) is a unit, \(1,y/B\) is a frame over the line.
Where \(A\) is a unit, multiplication by \(y\) takes \(1,A/y\) to \(y,A\), a frame of the algebra.
Here \(y\) is a nonzerodivisor since its square is monic in \(x\) on the finite chart before localization.
The two opens cover by good reduction, \(y=0\) on the latter gives the étale degree-\(d\) divisor over \(B=0\), and \(y'/B'=y/B\) near infinity.
This proves the trivial rank-two direct image also over \(\mathbb Z_p\) and every good thickening without choosing split branch points.
The identities \(B=y^2/A=t^{-d}B'\) where applicable and the split zero and pole fibres of \(x\) give the two principal divisors with the asserted orders.
Subtracting the divisor on the right of (2) from \(D_B-H+m(Q_--Q_+)\) gives \(m\operatorname{div}(x)\).

Thus \(\deg L_0=d-2=g-1\) and its direct image is \(\mathcal O(-1)^{\oplus2}\), excluding the origin on every geometric fibre.
At finite branch points \(dx/y=2\,dy/(AB)'(x)\), where the prime here denotes differentiation.
Elsewhere on the finite chart \(x\) is étale and \(y\) a unit.
At infinity the expression is \(-t^{d-2}dt/y'\).
Consequently \(K_X\sim(d-2)H\sim2D_B-2H\).
Duality and Euler characteristic zero give equal section dimensions for \(L_0+W\) and \(L_0-W\).
This gives symmetry of the reduced divisor.
Explicitly \(\Theta_0=W_{g-1}+[(g-1)Q_+-(D_B-H)]\) in the \(Q_+\) convention, a rational translate.

I checked [Milne's 12 June 2021 revision, pp. 16–17](../../literature/pdf/Mil86--jacobians.pdf#page=16), [p. 21](../../literature/pdf/Mil86--jacobians.pdf#page=21) and [p. 24](../../literature/pdf/Mil86--jacobians.pdf#page=24).
Section 5 assumes positive genus and a rational point, both available here.
Theorem 5.1(a) gives the dimension of the irreducible image of the symmetric power.
For \(g=1\) the degree-zero effective image is just the origin before translation.
The setup of Theorem 6.6, the isomorphism there, invariance under translation and Summary 6.11 give ampleness and the principal polarization for \(\mathcal O_J(\Theta_0)\).
This is one copy on \(J\).
The theta characteristic \(L_0\) lives on \(X\).

### The relative Picard construction and base change

I checked [Milne, pp. 27–28](../../literature/pdf/Mil86--jacobians.pdf#page=27) and [p. 2](../../literature/pdf/Mil86--jacobians.pdf#page=2) against both uses of Mil86 U001.
Theorem 8.1 treats projective flat curves with integral fibres and finite-type test schemes.
The section \(Q_+\) persists on every base change, so the injection from fibrewise degree-zero line bundles modulo pullbacks is surjective here.
The smooth case on p. 28 gives an abelian scheme and compatibility with base change.
In particular \(\mathcal J\) itself is a permitted test scheme.
Lifting its identity and tensoring by the pullback of \(L_0\) gives the claimed family.
A different lift changes it by \(q^*N\) for a line bundle \(N\) on the parameter space.
The field assertion also follows from Theorem 1.1 over the field in question.
One may take the chosen geometric points and tangent below over a finite extension and then extend scalars.
Arbitrary base change of (3) is a separate module assertion.

Along \(Q_+\), \(y+1\) is invertible and \(y-1=(AB-1)/(y+1)\) lies in \((x)\).
Modulo \(x^r\) the two branches \(y=\pm Bf\) are disjoint since \(2Bf\) is invertible.
The selected branch has algebra freely spanned by \(1,x,\ldots,x^{r-1}\).
An invertible module on this finite flat scheme therefore gives the rank-\(r\) target compatibly with any base change.
There is no division by a factorial even if \(p\mid r\) or \(p\mid 2m\).

On a geometric fibre the source twist has degree \(g-1+r=2g\).
The dual residual degree is \(-2\), so \(H^1=0\) and \(h^0=2g+1-g=r\).
I checked [Stacks, §53.5, Lemma 53.5.2](https://stacks.math.columbia.edu/tag/0B5B) against The26b U006 for both applications.
The fibres are smooth projective geometrically integral curves, hence Gorenstein, in either characteristic under consideration.

On \(\operatorname{Spec} C\) as in v9 let \(M_+,M_-\) be the chart modules and \(M_*\) their common localization.
Finite locally free pushforward of the invertible input gives projectives on the two charts by restriction of scalars.
All three modules are \(C\)-flat and agree with the corresponding modules after scalar extension.
The charts and their intersection are affine, as are their inverse images on the curve.
The first proof of [Stacks, Lemma 30.4.2](https://stacks.math.columbia.edu/tag/01XI) displays the needed Mayer–Vietoris sequence.
The lemma's statement alone concerns vanishing in higher degrees.
[The affine Čech comparison](https://stacks.math.columbia.edu/tag/01XD) directly gives the same kernel and cokernel for the difference map.

For each of finitely many \(C[x]\)-generators of \(M_+\), some \(x^{-a}\) times it lies in \(M_-\), hence so do all more negative translates.
Only finitely many negative powers remain modulo the image.
The cokernel is thus finite and commutes with tensor products by right exactness.
Vanishing after geometric residue field extension implies vanishing over each residue field, so Nakayama gives zero cokernel.
The resulting sequence
\[
  0\longrightarrow K\longrightarrow M_+\oplus M_-
       \longrightarrow M_*\longrightarrow0
\]
remains exact under arbitrary base tensoring because \(M_*\) is flat, and \(K\) is flat as well.
Each chart module embeds into \(M_*\) because multiplication by the variable is injective on a projective module over the corresponding polynomial ring.
After embedding \(M_+\) as a direct summand of a finite free module, the second chart's generators have a common upper bound on Laurent degrees in this frame.
Multiplication by \(C[x^{-1}]\) preserves it.
The intersection therefore embeds into a finite free \(C\)-module of bounded-degree polynomials.
Noetherianity makes \(K\) finite, hence finitely presented and locally free by flatness.
This proves the claimed rank and arbitrary base change for the source, without assuming base change for the untwisted sections.

### Why the determinant has coefficient one

Writing \(F,G\) for the source and target of (3), the determinant belongs to \(\det G\otimes(\det F)^{-1}\).
A parameter twist contributes \(N^{\otimes r}\) to both determinants and cancels.
Left exactness identifies the kernel over any field with \(H^0(\mathscr L_W)\), giving precisely the stated support.
The determinant is nonzero at the origin on both fibres.
Thus it is a genuine Cartier equation in local frames, with no component on the integral special fibre.

Over \(k=\overline{\mathbb Q}\), evaluation at \(P_0\in D_B\) kills \(1\) and is nonzero on \(y/B\) in \(\mathcal O(D_B)\).
In the frame \(1/y\) their coefficients are \(y,A\).
Consequently the section space for \(E=D_B-P_0\) is \(k\cdot1\), and its generator has reduced zero divisor \(E\).
At \(P_1\in E\) the closed kernel for \(E-P_1\) is still one dimensional.
There is such a point even when \(g=1\).

The diagonal is Cartier on the product of the smooth curve with itself.
The moving family minus \(L_0\) thus defines a map to \(J\), and over \(D=k[\epsilon]/(\epsilon^2)\) its pullback of (3) uses \(\mathcal O(E-U)\) up to a trivializable base factor.
Take a uniformizer \(u\) at \(P_1\), for example \(y\), and set \(u(U)=\epsilon\).
The function \(x-x(P_1)\) has order two and cannot serve as this parameter.
The kernel over \(D\) consists of constant-bundle sections vanishing on the graph of \(U\).
Flat extension from \(k\) gives \(H^0(\mathcal O(E))\otimes_k D=D\cdot1\).
In a local frame evaluation of \((a+b\epsilon)1\) on that graph gives \(a c\epsilon\) with \(c\in k^\times\).
Thus the reduction image is zero even though the kernel over \(D\) contains \(\epsilon\)-multiples.

An invertible minor of size \(r-1\) reduces the matrix over \(D\) by block elimination to \(\operatorname{diag}(I_{r-1},t)\) with \(t\in(\epsilon)\).
For \(t=0\) the last basis vector would lift, whereas for \(t\ne0\) its annihilator is \((\epsilon)\).
The determinant is therefore a unit times a nonzero multiple of \(\epsilon\).
In the regular local ring of \(J_k\) at the image of \(P_1\), a local equation supported on the unique irreducible divisor is a unit times a power of its prime equation by [local factoriality](https://stacks.math.columbia.edu/tag/0AG0).
Every power of exponent at least two dies on this tangent.
This establishes generic multiplicity one, without asserting smoothness everywhere on theta.
The equality descends to \(\mathbb Q\) and extends to \(\mathbb Q_p\).
Smoothness over the discrete valuation ring (DVR) makes the total space regular.
The only possible vertical prime divisor is the whole special fibre, already excluded.
Equivalently the local equation has no factor \(p\), so its ideal is \(p\)-saturated and defines the schematic closure.
It follows in particular that the generic determinant line is \(\mathcal O_J(\Theta_0)\) with the positive sign.

### Pullback and all lifting depths

For the growing map the direct image after twisting by \((m-1)H\) gives exactly two polynomials \(U,V\) of degrees below \(m\).
On \(2mQ_+\) the frame \(1,y/B\) restricts to \(1,f\), by the same truncated branch computation as for \(rQ_+\).
The first \(m\) columns of \(U+fV\) eliminate the low coefficients.
The remaining block \(a_{m+i-j}\) reverses to \(a_{i+j+1}\) with sign \((-1)^{m(m-1)/2}\).
The kernel sheaf is \(\mathcal L_m\), so over \(\mathbb Q\) one has \(\Delta_m\ne0\) exactly when \(mZ\notin\Theta_0\).
This also tests geometric sections by field extension.

For each good \(p\), (2) represents the integral section \(mZ\) by the relative Picard property.
Trivialize its base factor once over \(\mathbb Z_p\).
For \(R_s=\mathbb Z/p^s\mathbb Z\), both maps now have kernel identified with \(H^0(X_s,\mathcal L_{m,s})\), compatibly with reduction.
For (3) this follows by first forming its base-changed source and target and then taking the kernel of restriction.
Reduction of the integral kernel itself would in general give the wrong answer.

Over the DVR a least-valuation nonzero pivot divides all entries and allows invertible elimination, iterated to Smith form.
The same basis changes work modulo every \(p^s\).
A diagonal valuation \(e<s\) forces the coordinate into \(p^{s-e}R_s\), while \(e\ge s\) leaves its full residue available.
Thus either matrix gives the same dimension \(b_{p,s}(m)\) of the reduction image.
Padding by unit entries contributes nothing, including for \(2m<r\).
A zero diagonal entry would contribute forever, but both matrices have full generic rank on the chosen indices.
Summing gives the valuation of each determinant, since each \(e\) contributes exactly \(e\) times.
For fixed \(m\) only the finitely many prime divisors of the nonzero integer \(\Delta_m\) can contribute.
This uses no good-reduction interpretation at two or at any other excluded prime.

### Local normalization and the global limit

I checked [Bosch–Lütkebohmert–Raynaud, 1990, §1.4, Proposition 2, printed p. 19](../../literature/pdf/BLR90--scan.pdf#page=26) against BLR90 U001.
The base \(\operatorname{Spec}\mathbb Z_p\) is connected Dedekind with fraction field \(\mathbb Q_p\).
At good primes the smooth proper extension of the generic abelian variety is its Néron model.
Its special fibre is an abelian variety, in particular connected.

I checked dJM14 U001 against [de Jong–Müller, arXiv:1306.4030v1, §§3–4, pp. 4–6](../../literature/pdf/dJM14--arxiv-v1.pdf#page=4).
For \(M=\mathcal O_J(\Theta_0)\), symmetry gives \([2]^*M\simeq M^{\otimes4}\) over \(\mathbb Q\), also by [Milne, Abelian Varieties, 2022 revision, Corollary 6.6, p. 9](https://www.jmilne.org/math/xnotes/AVs.pdf#page=9).
Thus there is one rational function over \(\mathbb Q\) with divisor \([2]^*\Theta_0-4\Theta_0\) after imposing \(\phi(0)=1\).
Both divisors avoid zero, so this normalization is possible and fixes the scalar.
With this common function the duplication identity following Definition 3.1 gives
\[
 -3\lambda_v(0)=-\log|\phi(0)|_v=0.
\]
It requires both arguments off theta and is used here at zero.
It entails no restriction on \(Z\) or \(2Z\).

Proposition 3.2(i)–(iii) compares the local function with the intersection against the closure, up to a constant on the component.
At zero both terms vanish by the preceding normalization and the special-fibre determinant test.
Hence the constant is zero throughout the connected special fibre.
In integral frames at \(mZ\) the intersection is the length of the DVR quotient by the pulled-back equation.
Since \(|p|_p=\exp(-1)\), this is exactly \(v_p(\det\Phi(mZ))\), proving (4) with no factor of \(\log p\) yet.

Proposition 3.3 uses \(D\) in its hypothesis and prints \(\Theta\) in its support conditions, as the note records.
Use the same symmetric \(\Theta_0\) throughout.
At \(mZ\) off its support the global sum has field degree one, real weight one and finite weights \(\log p\).
Quadraticity gives \(\widehat h_{\Theta_0}(mZ)=m^2\widehat h_{\Theta_0}(Z)\) globally, even for \(Z\) on theta.
Removing the finitely many places of \(S_0\) gives (5) with the minus sign.
Neither a genus factor nor the height for \(2\Theta_0\) occurs.

For the standard height facts I also checked [Silverman, 2024 Arizona Winter School, Theorems 5.2 and 5.4, pp. 23–26](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=23) and [Theorem 7.1(a)–(d), p. 38](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=38).
The symmetric canonical height differs from the corresponding Weil height by a bounded amount and is quadratic, positive on nontorsion rational points for this ample bundle.
Continuity away from support and the local logarithmic singularity are unchanged by adjusting constants and using de Jong–Müller's absolute values.
Locally subtracting the principal divisor of an equation \(a\) leaves support away from the point, so \(\lambda_v+\log|a|_v\) extends continuously there.
Effectivity and compactness thus give a lower bound at each fixed place.
I use the global normalization of Proposition 3.3 throughout.

For torsion the off-divisor orbit is finite.
Otherwise the multiples are distinct, and for fixed \(v\in S_0\) and every \(\epsilon>0\), Theorem 4.1 leaves only finitely many admissible \(m\) with
\(\lambda_v(mZ)>\epsilon m^2\widehat h_{\Theta_0}(Z)\).
This is the ample-divisor approximation theorem with an ample Weil height.
The lower bound gives the other side after division by \(m^2\).
Theorem 4.2 as stated assumes the starting point off the divisor, so its conclusion alone would not justify this use.
The general statements here impose neither the odd-degree pointed model nor the genus restriction of §§2 and 5.
The sum of omitted terms is \(o_P(m^2)\) because \(S_0\) is finite for fixed \(P\).
The good sum is evaluated at one common index before passing to the limit.
There is no interchange of an infinite prime sum with a limit.

For the separate limsup proof take increasing \(n_j\) with \(n_jZ\) converging in the finite product of compact local groups.
Then \(m_j=n_{2j}-n_j\ge j\) and \(m_jZ\to0\).
The open complement near zero ensures eventual admissibility and bounded omitted terms.
Equation (5) gives the height on this subsequence, and the fixed lower bounds give the upper limsup on the full set.

### The quantitative comparison and limits of the finding

By unique factorization \(\log|\Delta_m|_{\rm good}\le\log|\Delta_m|\) on every admissible index.
I checked [C0855 v2, (SC1)–(SC7)](../../claims/Yin_C_G0855_v2.md#argument) for the inverse of the singleton unrotated quotient.
The radicand in \(z\) is \(\prod_i(z-\alpha_i^2)/(z-\alpha_i^4)\).
The closed unit disk with all external radial slits contains every zero and pole.
After inversion the exterior contracts radially to zero, so the normalized square root and its reciprocal are holomorphic and nonvanishing throughout the exterior.

For one slit of logarithmic length \(v\), the Joukowski interval has length \(2+e^v+e^{-v}\), giving capacity \(\cosh^2(v/2)\).
For the disk, single slits with disk, and union write \(g_0,g_i,g\) for the exterior Green functions.
They tend to zero on their respective boundaries, including slit tips, since an inverse exterior map cannot stay at modulus bounded away from one on approach to the boundary.
Disk comparison gives \(g_0-g_i\ge0\), and at each boundary point of the union one \(g_i\) vanishes.
Thus \(\sum_i(g_0-g_i)-(g_0-g)\) is nonnegative on the boundary and harmonic across infinity.
The minimum principle at infinity gives \(\sum_i\log\operatorname{cap}K_i-\log\operatorname{cap}K_0\ge0\), where \(K_i\) are the individual disk-and-slit sets and \(K_0\) is their union, even with repeated directions.

The contour moment against \(z^n\,dz/(2\pi i)\) extracts \(a_{n+1}\).
Expanding the two Vandermondes gives \(m!\) equal contributions after relabeling, hence the bound \(A_\Gamma^m\delta_m(\Gamma)^{m(m-1)}/m!\) in the notation of (SC6).
For fixed contour the linear and factorial logarithms disappear after division by \(m^2\).
The diameter term has limiting coefficient one.
Filling the contour preserves the maximal product by the maximum principle in each variable.
By [Dim19, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12), the filled contour at exterior radius \(R>1\) has capacity \(R\operatorname{cap}K_0\).
Let \(R\downarrow1\) after the limsup.
For \(u_i=\log^+|\alpha_i|\), the lengths \(2u_i,4u_i\) give
\[
  2\sum_i\big(\log\cosh u_i+\log\cosh(2u_i)\big)
   \le (1+4)\sum_i u_i^2\le5\Big(\sum_i u_i\Big)^2=5\mu^2,
\]
by integrating \(\tanh t\le t\).
This gives both inequalities in (1), with all embeddings counted and no degree normalization.

The proposed common \(c>0\) on a subsequence of each shrinking sequence would require the same lower bound \(c\mu\) for this height there and force \(\mu\ge c/5\) there.
Even a varying subset of good primes cannot increase the upper bound because all included summands are nonnegative.
The argument establishes no uniform convergence rate, nontorsion assertion, linear lower estimate or completion of the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).
The reference to an earlier draft gives provenance only.

**Source scope.**
I accept the established external results at the statements, conventions and applications checked above.
The three new notes agree with the specified originals at these scopes.
For Faltings I used Theorem 4.1 as given by de Jong and Müller and checked the limiting reasoning on pp. 5–6.
I did not independently audit Faltings's original proof, the general source proofs, the division-polynomial results or unrelated parts of the predecessor claims.
This is an agent proof review without proof-assistant verification or a novelty assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0858_v9.md#statement) | All hypotheses, definitions, translates, both limits in (1), every admissible index, height and both upper constants. |
| [Finding](#finding) | [Translate](../../claims/Yin_C_G0858_v9.md#translate) | Good integral and field identities, (2), canonical class, symmetry, principal polarization and exclusion of zero. |
| [Finding](#finding) | [Family](../../claims/Yin_C_G0858_v9.md#family) | Relative Picard family, fixed restriction (3), arbitrary base change of both rank-r bundles, determinant line, support and vertical components. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0858_v9.md#simple) | Moving point, dual-number kernel and determinant, generic coefficient one and good integral closure, including genus one. |
| [Finding](#finding) | [Local identity](../../claims/Yin_C_G0858_v9.md#local) | Common function, origin, Néron intersection, every Smith depth for both ranks and (4) at all good primes. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0858_v9.md#limit) | Weights and sign in (5), fixed places, torsion and nontorsion, approximation, alternative limsup, inequalities and scope of the open lower test. |
| [Finding](#finding) | [Square window](../../claims/Yin_C_G0858_v8.md#statement) | Exact input, integral inverse, infinite common index set, good primes, divisors and section counts. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G0858_v8.md#model) | Charts, genus, direct images and Cartier identities on the bases used in v9. |
| [Finding](#finding) | [Growing restriction](../../claims/Yin_C_G0858_v8.md#jets) | Truncation, twist and kernel in characteristic zero and at every good depth. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0858_v8.md#lifting) | Sign, geometric membership, compatible reduction images, Smith valuation and finiteness for nonzero indices. |
| [Finding](#finding) | [Measure test](../../claims/Yin_C_G0858_v8.md#test) | Definition of T and radial sum, upper bound (4), inverse contour and quantifiers of the proposed lower bound. |
| [Finding](#finding) | [Height question](../../claims/Yin_C_G0858_v8.md#height) | Comparison sought and its limitations only. |
| [Finding](#finding) | [Dyadic witness](../../claims/Yin_C_G0858_v4.md#root-test) | Constant-one square root with a witness modulo four. |
| [Finding](#finding) | [Powered roots](../../claims/Yin_C_G0858_v4.md#construction) | First two nontrivial dyadic levels, contraction, distinct orbits and inverse germ. |
| [Finding](#finding) | [Field criterion](../../claims/Yin_C_G0858_v4.md#rank-proof) | Leading Hankel blocks and DVR diagonalization only. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G0855_v2.md#argument) | (SC1)–(SC7) at the unit disk with one rotation, applied to the inverse by v8. |
| [Finding](#finding) | [Duality](../literature/The26b/Yin_U006.md#the26b-u006) | Riemann–Roch and duality on smooth projective geometric fibres. |
| [Finding](#finding) | [Relative Jacobian](../literature/Mil86/Yin_U001.md#jacobian) | Theorems 1.1 and 8.1 and the smooth family discussion through p. 28, including the section and base twists. |
| [Finding](#finding) | [Polarization](../literature/Mil86/Yin_U001.md#polarization) | Effective image for positive genus, translated ample divisor and principal polarization. |
| [Finding](#finding) | [Good reduction](../literature/BLR90/Yin_U001.md#good) | Section 1.4, Proposition 2 for the abelian scheme over each good DVR. |
| [Finding](#finding) | [Height conventions](../literature/dJM14/Yin_U001.md#normalization) | Definition 3.1 and subsequent identity, Propositions 3.2–3.3, local constants, support and global weights over the rationals. |
| [Finding](#finding) | [Approximation](../literature/dJM14/Yin_U001.md#approximation) | Theorem 4.1 and the limiting argument in Theorem 4.2 with the initial-point restriction distinguished. |
