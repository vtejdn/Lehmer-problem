---
author: Yin
---

# Independent review of sharp expansion at the least number of observations

## Finding

I find the statement of C1026 v2 supported in full under its stated hypotheses.
The real minimum with prescribed weights is unique, and the integral approximation gives the stated leading determinant constant for fixed \(P\) when \(0<k<2(g-k)\).
For \(s>0\) and \(k\ge 2(g-k)\) the integral conclusions cover the expansion infimum, existence of each determinant minimum and the scaled lower limit.
For \(s=0\) the integral feasible set is finite and may be empty, and equality with the real minimum is impossible.
This finding concerns the intermediate Claim alone.

### Object and independence

I performed this review for Sheng Yin at 2027-01-01T11:03 UTC as an isolated agent with no role in developing the proof.
I checked the entire working version of `Yin_C_G1026_v2.md` with SHA-256 `9582274B525676D02EAF8FD6B749C2DCD72A78AF88C05C6F29C10B51FC5FE993`.
The hash identifies the file as reviewed, including its statement, arguments, examples and limits.
I first read the candidate and the cited mathematical passages of C1026 v1, C926 v48, C933 v35 and C1006 v10 with assessment histories withheld.
I formed my first findings before consulting the fixed input decisions, retained source inspections and the cited norm passage of C231 v1 that follows its assessment history.
I checked the reasoning below directly and relied on no earlier project review for its validity.
The delegation supplied the objective and startup checks.
I used no development dialogue, author defense, personal files or strategy notes.

### Restriction and inverse moments

Monicity and reciprocity give \(P(0)=1\), and simplicity and exclusion of \(1,-1\) give disjoint inverse pairs.
Conjugation preserves each of the three root sets, so \(F\) is real and the exterior product has modulus \(a=e^\mu>1\).
Evaluation of the root columns gives the diagonal entries \(P'(x)\).
Taking absolute determinants and dividing by the Vandermonde determinant gives \(|\det V_\Omega|^2=\Delta\).
Telescoping \(D^{\mathsf T}D\) leaves precisely the pairings with \(xy=1\).
On each of \(V_+\) and \(V_-\) the observed block is an invertible Vandermonde matrix in conjugation-compatible coordinates.

On the full space and on \(V_+\oplus V_-\) the values \(x^k,x^{-k}\) distinguish the two rows in (1).
The change of form has inertia one of each sign and the operator has absolute determinant one.
Thus the two exceptional squared singular values are reciprocal and simple, and summing the positive logarithms of the singular values gives the logarithm of the norm.
On \(U\), prescribing \(Du\) and the neutral coordinates determines the exterior coordinates uniquely.
Setting \(Du=0\) tests each neutral pair separately and forces positive weights.
Each pair contributes \(2|F(z)|^2/b_z\) to the squared dual norm of \(\ell_k\), giving the trace change \(L-2\).
There is at most one squared singular value on each side of one and their product, including unit factors, is \(a^2\).
Inserting a unit factor when there is no contracting value also covers \(\dim U=1\) and proportional rows.
The larger root is \(R(L)\ge a^2\).
The derivative \(1-a^2/t^2>0\) on \(t\ge a^2\) verifies (7) and the precise comparison with C1026 v1 (2).

The absolutely convergent expansion of \(1/F\) gives \(Tf=e_0/q\) and \(Tf^*=e_k/q\) by opposite Fourier coefficients.
The corner correction in (8) gives \(Mf=-(q/R)e_0-Re_k\), with the sign of \(q\) retained.
The leading block is positive since \(c>0\) and a nonzero polynomial has positive squared norm for this density.
Deleting the last zero entry of \(qf-f^*\) gives a vector that \(N\) sends to \(ce_0\), verifying (10).
Each exterior pair matrix has quadratic value zero at \(f\), and the first \(k\) entries of their first columns form an invertible evaluation array at the distinct traces \(x+x^{-1}\).
This gives exactly the kernel of dimension \(k\), including \(k=1\).
The prescribed neutral sum has quadratic value \(L-L_0\), which is precisely the value of \(-M-I\).
Uniqueness gives the conjugation symmetry of the solution of (11).
If some exterior \(t_x\) vanished, the monic polynomial on the remaining exterior support would be real of degree below \(k\), possibly the constant one, and give a nonpositive value for \(N+I\).
Its nonzero coefficient vector rules this out.

### Attainment, uniqueness and limits of forms

Each real off-circle pair contributes one negative direction to \(B\) and each nonreal quadruple contributes two by the real and imaginary product coordinates.
The neutral part is positive, so \(B\) is nonsingular with negative index \(k\).
Inverting the pair blocks gives \(DB^{-1}D^{\mathsf T}=-I-N\) and \(DB^{-1}\ell_k^{\mathsf T}=-m\).
The two eliminations of the augmented matrix give \(B\oplus N\) and \(H\oplus(-I)\), proving strict positivity of \(H\).
Multiplication verifies the plus sign in the inverse in (12), with observed block \(I+N^{-1}\).
Using \(m=-Np-(q/R)e_0\) gives \(m^{\mathsf T}N^{-1}m-M_{kk}=L+(q^2/R^2)(N^{-1})_{00}\).
Consequently the subtracted term in (13) is \((1-q^2/R^2)(q^2-1)/c=(q^2-1)/R\), giving \(R_H=R\) on the branch above one.

The restriction to \(U\) fixes its maximizing line and \(\ell_k(w)\ne0\) follows from the positive change there.
At equality the same vector satisfies the full generalized eigenvector equation.
The polynomial \(J\) vanishes at all \(k\) distinct exterior roots and has leading coefficient \(\ell_k(w)\).
Evaluation at their inverses gives (14) with nonzero right side, proving full exterior support and fixing each remaining pairing.
These checks also apply after omitting all neutral columns.
The coefficient sum gives \(R_*=a^2\) precisely for the stated binomial.
Positive finite neutral weights strictly increase \(L\), and sending them all to infinity yields the free infimum.

For fixed \(P\) the two fixed diagonal restrictions bound the cross block by Cauchy–Schwarz.
With bounded expansion the limiting semidefinite kernel is invariant by the limiting norm inequality.
A nonzero kernel would contain a complex eigenline after complexification, contradicting the strictly positive pairing with its conjugate in the same summand.
The restricted norm is squeezed between \(e^{E_*}\) and \(e^{E(H)}\), so uniqueness identifies every subsequential limit as \(H_*\) when \(\varepsilon(H)\to0\).
For \(s>0\), (7) forces each \(b_z\to\infty\).
Scaling the neutral columns and rows by \(b_z^{-1/2}\) kills the observed cross terms and leaves an inversion permutation of absolute determinant one.
Taking absolute determinants of the bilinear change of basis therefore gives (15) with \(D_*/\Delta\).
Applying the arithmetic and geometric mean inequality to all \(s\) terms of (7) gives (16) with both members of every pair.
The sequential estimate holds on arbitrary shrinking sublevels and hence on sequences approaching either infimum.
The prescribed weights \(s|F(z)|^2/\varepsilon\) respect conjugation and realize equality for the real upper limit.

### Integral approximation on the fixed order

For irreducible integral \(P\), the map \(\alpha\mapsto\alpha^{-1}\) preserves the power order and gives a nontrivial involution of \(K=\mathbb Q(\alpha)\).
The quadratic equation over \(K_0=\mathbb Q(\alpha+\alpha^{-1})\) shows that the relative degree is two.
Thus the trace order has full degree \(g\), with one embedding per inverse pair and \(g-k\) real neutral embeddings.
In C1026 v1 (8)–(9) the invariant trace pairing is symmetric by the involution and integral on the original order by the integral multiplication matrices.
Its entry for \(x\) is \(P'(x)P'(1/x)\sigma_x(u)\), since evaluation selects one embedding in the bilinear pairing.
Both derivative factors are nonzero.

The off-circle places have total weight \(k\) with weight two per complex place.
The logarithmic targets have weighted sum \(k\log\rho-(g-k)k\log\rho/(g-k)=0\).
The unit lattice of this order supplies one unit within bounded logarithmic error.
Dividing by its actual embedding and the derivative product preserves the required conjugations, including complex phases.
The additive lattice from the distinct traces then rounds all entries with one element, giving errors \(O_P(\rho)\) and \(O_P(\rho^{-k/(g-k)})\) uniformly in the target.
Adding the integral observed form preserves the lattice condition.
The first neutral target \(\rho^{-1-k/(g-k)}\) has relative error \(O_P(\rho)\).
In the scaled basis the forms converge to a positive direct sum and the scaling commutes with \(A\).
The limiting neutral action is isometric, proving convergence of the expansions for every \(k<g\).
Positive integer determinants on each nonempty sublevel have a minimum.

For the sharper estimate, (14) permits inversion of the off-circle entries near \(b_*\).
At \(u=0\) the leading block is the positive one for the restricted minimizer.
Positivity persists for nearby parameters with positive \(u\) by the same inertia calculation.
For general nearby entries the trace formula gives \(R_H+R_H^{-1}=-M_{kk}+m^{\mathsf T}N^{-1}m-(N^{-1})_{00}\).
The value at the base point exceeds two, so solving on the larger branch gives bounded first and second derivatives locally even across \(u=0\).
For fixed \(\kappa\), the exact minimizers approach this point by convergence of the restrictions.
The minimum at fixed \(u^0\) is interior in the independent real coordinates of \(b\), so the linear term vanishes and rounding with \(\rho=\varepsilon^t\) changes the cutoff by \(O_P(\varepsilon^{2t})\).
The neutral relative error is \(O_{P,\kappa}(\varepsilon^{1-tk/(g-k)})\), giving a change \(o(\varepsilon)\) in the reciprocal weights when \(t<(g-k)/k\).
The additional requirement \(2t>1\) is compatible with this upper bound exactly for \(k<2(g-k)\).
The two errors then fit the slack \(\kappa\varepsilon\), and (15) costs the factor \((1-\kappa)^{-s}\) before taking \(\kappa\downarrow0\).
This order of limits supplies no uniform control in \(P\).

### No neutral roots

When \(s=0\) the bounded entries of the restriction bound the full matrix in a fixed power basis, proving integral finiteness.
Suppose an integral form attains the real minimum \(E_*\).
Then \(H^{-1}A^{\mathsf T}HA\) is rational, so removing the \(d-2\) unit eigenvalues gives a quadratic over \(\mathbb Q\).
In the joint splitting field of that quadratic and \(P\), the simple maximizing eigenline has a generator by linear elimination.
Its support is exactly \(\Omega_+\) by (14).
Automorphisms permute the root columns and carry the line to one of the two exceptional lines.
Irreducibility makes the union of the support images all \(2k\) roots, forcing two disjoint images of size \(k\).
The embedding extension argument works in characteristic zero even if the defining polynomials share a factor.

The two monic factors are therefore preserved or exchanged, with an exchange present.
The difference \(q-1/q\) of their constant coefficients is real, nonzero and moved to its negative.
Its square is a positive rational algebraic integer and a rational square would force the difference to be fixed.
Dividing each coefficient difference by the same \(\sqrt{D_0}\) gives a rational number \(r\).
The square of the reduced denominator of \(r\) divides the squarefree integer \(D_0\) because \(r^2D_0\) is a rational algebraic integer, so \(r\in\mathbb Z\).
The exchange multiplies the cross product \(W\) by \((-1)^{k^2}\).
Thus \(W^2/D_0^k\) is rational and the product of the squared \(J_0(x)\) makes it a nonzero algebraic integer.
The Hermitian Gram determinant is \(\Delta\det H\) and its diagonal block determinants multiply to \(\Delta/|W|^2\).
The positive Schur complement is bounded above by the second block, so \(\det H\le D_0^{-k}<1\), contradicting integrality and positivity.

The identity \(z^{-k}P(z)=|F(z)|^2/q\) has strict constant sign for either sign of \(q\).
Averaging over the \(k\)-th roots of unity retains precisely the two endpoint frequencies and the constant, also for \(k=1\).
Thus the integral middle coefficient has absolute value at least three, and integration gives \(L_0=a|P_k|\).
Since \(R_*/a>1\), the inequality \(R_*/a+a/R_*\ge3\) gives \(R_*/a\ge(3+\sqrt5)/2\), as required.

### The cluster estimate and arithmetic cost

The squared coefficient error equals \((\sqrt{R_*}-a/\sqrt{R_*})^2\), verifying (18).
In particular \(\delta\ge a-1\ge\mu\) and \(\delta\ll E_*\) for \(E_*\le1\).
The complementary large ranges follow from \(k/d\le1/2\).
For \(r=8\delta<1/64\), center separation gives disjoint disks for \(k\ge2\) and the single disk needs no separation.
The binomial tail is at most \(e^r-1-r\), leaving at least \(r/2\) on each boundary.
Orthogonality on the rotated grid applies to each Taylor coefficient because all index differences have modulus below \(k\).
Taking the Euclidean triangle inequality after bounding the disk supremum termwise yields (19) with the factor \(e^r\).
The bad fraction is at most \(e^{2r}/16<1/2\).
The strict boundary inequality on every good disk gives exactly one zero counted with multiplicity, hence distinct exterior roots with \(|x^k+\sigma|\le e^r-1\).

Reflection of an exterior root gives \(|1-y_x|=|x^k+\sigma|/|x|^k\).
The boundary square and its Poisson average give nonnegativity on the closed disk, since the geometric series have moment \(y^j\) in the interior.
On the selected roots \(2jr\le1/4\) for \(j<M\), giving \(K_M\ge M/2\) and total contribution at least \(kM/4\).
The original root has degree \(d\ge2\), is nonzero and cannot be torsion by irreducibility and positive measure.
Voutier gives \(\mu=d h(\alpha)>2/\log^3(3d)\).
This bounds \(M\le1/(64\delta)\) by \(d\) eventually and handles all smaller degrees after enlarging the absolute constant.

For C1006 v10 (6) the \(d\) powers \(x^k\) are distinct by hypothesis and their polynomial is monic integral by symmetry.
The ordered off-diagonal distance product is its absolute nonzero discriminant.
For two points inside the disk the squared distance comparison has remainder \((1-|x_i|^2)(1-|x_l|^2)\) in the powered variables.
For two exterior points reflection reduces to the disk comparison, and a mixed pair gives equality in the first comparison.
Smoothing costs \(\tfrac12\log(1/\rho)\) per ordered pair by \((1-\rho)(1-\rho|u|^2)\ge0\).
The normalized radial terms cost \(2(d-1)k\mu\) since each powered modulus occurs \(2(d-1)\) times.
The series is absolutely convergent at \(\rho=1-1/d\) and the diagonal costs at most \(d\log d\), even if some reflected points coincide.
This verifies (20) without any assumption of distinct reflected points.
For \(M\le d\), \(\rho^{-j}\) is bounded absolutely for \(j<M\), giving the Cauchy–Schwarz factor \(O(M)\).
Using \(1/M\le16r\), absorbing the mixed term by \(k/2+O(d\mu)\), and applying \(\sqrt{\log d/d}=O(\log^{-3}(3d))\) gives \(k/d\ll\delta\ll E_*\) in the small range.

### Single exterior root and scope of the record consequence

For \(k=1\) conjugation forces a real \(\lambda\).
With the neutral terms omitted, (10) gives \(N=1\) and (11) gives \(t_\lambda=-1\).
The observed cross term cancels, leaving the identity on the two columns and \(D_*=1\).
Both cutoff functions increase for \(t\ge a^2\), and their derivative ratio at \(a^2\) is \(4a^2/(a^2+1)=2a/c_0\).
Dividing the constant of (3) by this ratio to the power \(s\) gives the displayed product for either sign of \(\lambda\).
When \(s>0\), \(g\ge2\) ensures the integral exponent condition and (7) gives strict expansion above \(\mu\).
Under the arithmetic hypotheses with \(s>0\), a positive exterior root is Salem and the negative case agrees with the diagonal sign change for \(P(-X)\).
For \(X^2-3X+1\), the invariance equations give diagonal \(2h\) and off-diagonal \(3h\) for \(B\).
Then \(b_\lambda=-5h\), the real optimum has \(h=1/5\) and determinant \(1/5\), and integrality forces \(h\) integral since \(3h-2h=h\).
The determinant \(2h-5h^2\) excludes every such \(h\).

C933 v35 takes minima over all degrees through the given bound, including constants, with a finite coefficient box under the ceiling \(\log 2\).
A strict decrease excludes a removable zero and forces irreducibility by additivity and nonnegativity on integer factors.
Below the ceiling the leading coefficient and nonzero constant have absolute value one, and Smyth's threshold gives reciprocity on a shrinking tail.
If \(L=\mathbb Q(\alpha^n)\) were proper in \(K\), all extensions of a given embedding of \(L\) would give the same root modulus.
For \(\gamma=\mathrm N_{K/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) by counting the embeddings of \(L\) above each embedding of \(\mathbb Q(\gamma)\).
The smaller positive-measure competitor contradicts strictness even if the measures agree.
This excludes every degree drop on the same tail, allowing \(n=k\) to vary.
A family with \(E(H)=O(\mu)\) would thus have \(k/d=O(\mu)\) and eventually \(3k<d\).
Existence of such a family and simultaneous uniform determinant control remain outside the conclusion.

### Source evidence

The cited local inspections support the statements and conventions used here.
I accept the external inputs within those scopes and found no unresolved source issue affecting this proof.
Den09 supplies the probability integral with natural logarithms.
The audited deduction uses Hay59 (1.2) after removing any power of \(X\), so the center is nonzero and the boundary logarithms are integrable.
The interior corrections cancel the negative logarithms in the constant term, preserving the leading coefficient and every multiplicity, including the empty root list.
I used the polynomial discriminant convention of Smy08 throughout.
Con26 covers the full order with the weights in its section 3, and Sha23 counts zeros by order under the strict comparison.
The Mil22 field statements and DTU17 normalization agree with the local arguments.
I used the retained statement check for Vou96 and the inspected main theorem of Smy71 at the strict multiplicative threshold.
I did not re-audit the original source proofs, the numerical work behind Vou96 or the foundational inputs to the retained inspections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1026 v2 context](../../claims/Yin_C_G1026_v2.md#origin) | I checked how the sharpness question relates to C1026 v1 (2). |
| [Finding](#finding) | [C1026 v2 statement](../../claims/Yin_C_G1026_v2.md#statement) | I checked the real and arithmetic hypotheses, quantifiers and all assertions (1)–(4). |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G1026_v2.md#restriction) | I checked the root basis, rank, dual norms and singular values on all three spaces. |
| [Finding](#finding) | [Inverse moments](../../claims/Yin_C_G1026_v2.md#moments) | I checked (8)–(11), the Toeplitz kernel and nonvanishing on every pair. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G1026_v2.md#attainment) | I checked the real inertia, both eliminations and the larger root in (12)–(13). |
| [Finding](#finding) | [Uniqueness](../../claims/Yin_C_G1026_v2.md#unique) | I checked the maximizing line, (14), the binomial case and the free real infimum. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G1026_v2.md#compact) | I checked positivity of limits, convergence of restrictions and the constant in (15)–(16). |
| [Finding](#finding) | [Integral approximation](../../claims/Yin_C_G1026_v2.md#integral) | I checked (17), existence, the smooth extension, stationarity and both error exponents. |
| [Finding](#finding) | [Integral obstruction](../../claims/Yin_C_G1026_v2.md#galois) | I checked finiteness of the integral set, Galois support, squarefree divisibility and the Gram determinant contradiction. |
| [Finding](#finding) | [Middle coefficient](../../claims/Yin_C_G1026_v2.md#middle) | I checked the sign, filtered frequencies and the first bound of (4). |
| [Finding](#finding) | [Clustering](../../claims/Yin_C_G1026_v2.md#scale) | I checked the coefficient scale, separation, Taylor estimate and strict disk counts. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G1026_v2.md#energy) | I checked reflection, positivity, the height cutoff, (20) and the uniform second bound of (4). |
| [Finding](#finding) | [Single exterior root](../../claims/Yin_C_G1026_v2.md#single) | I checked both signs, the change of cutoff and the empty integral example. |
| [Finding](#finding) | [Record consequence](../../claims/Yin_C_G1026_v2.md#limits) | I checked the moving exponent and the order of the fixed-polynomial limits. |
| [Finding](#finding) | [C1026 v1 statement](../../claims/Yin_C_G1026_v1.md#statement) | I matched the observation count, inequality (2) and the cutoff and constant in (5). |
| [Finding](#finding) | [C1026 v1 coordinates](../../claims/Yin_C_G1026_v1.md#orbit) | I checked the scaled columns, invariant pairings and singular multiplicities. |
| [Finding](#finding) | [C1026 v1 exterior restriction](../../claims/Yin_C_G1026_v1.md#exterior) | I compared the trace and product formulas at the least observation count. |
| [Finding](#finding) | [C1026 v1 rounding](../../claims/Yin_C_G1026_v1.md#rounding) | I checked the trace order, (8)–(9), complex phases, target independence and the quadratic calculation. |
| [Finding](#finding) | [C1026 v1 Salem limit](../../claims/Yin_C_G1026_v1.md#upper) | I compared the integral upper asymptotic and fixed slack with the converted constant. |
| [Finding](#finding) | [C926 v48](../../claims/Yin_C_G0926_v48.md#statement) | I used only the convention for total singular expansion with multiplicities. |
| [Finding](#finding) | [C1006 v10 (6)](../../claims/Yin_C_G1006_v10.md#statement) | I checked the radius and measure budget at exponent \(k\) for a monic integral polynomial. |
| [Finding](#finding) | [C1006 v10 discriminant](../../claims/Yin_C_G1006_v10.md#energy) | I checked the ordered product, diagonal and all radial comparisons in (14). |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimization, reciprocity threshold and simultaneous preservation of degree. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at the norm and embedding counts used by C933 v35. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and natural logarithms in arXiv v1, section 1. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local one-variable deduction with leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center and boundary hypotheses of the TIFR edition, Part I, (1.2). |
| [Finding](#finding) | [Smy08 U003 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I used the monic specialization of the polynomial discriminant in section 9 of arXiv v2. |
| [Finding](#finding) | [Smy08 U003 Salem definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | I checked the degree and conjugate pattern for the positive single exterior root. |
| [Finding](#finding) | [Con26 U002](../literature/Con26/Yin_U002.md#con26-u002) | I checked Theorem 1.1 and the weighted full lattice of section 3 for the actual trace order. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I matched Theorem 3.10 and Remark 3.14 to fixed elements and orbits in the joint splitting field. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked Corollary 7.44 of the May 2023 notes with strict comparison and multiplicity. |
| [Finding](#finding) | [DTU17 kernel](../literature/DTU17/readme.md#edition) | I checked the arXiv v3 index \(M-1\) and normalization on page 15. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked arXiv v1, Corollary 2, at the degree of the original nontorsion root. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the records of C933 v35. |
| [Finding](#finding) | [Smy71 U001 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection boundary for the main theorem on pages 169–175. |
| [Finding](#finding) | [G0002 context](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the total measure and unrestricted domain solely to delimit the intermediate claim. |
