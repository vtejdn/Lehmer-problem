---
author: Yin
---

# Independent review of the signed section bounds in C1028 v2

## Finding

At 2027-01-01T11:33 UTC I found no mathematical gap in (1)–(8), the counts, the two applications or the stated limits of [C1028 v2](../../claims/Yin_C_G1028_v2.md#statement).
I reviewed the entire working file with SHA-256 `0DD0DA1AF869D99BEE97AEBA0A4A9200DD7206FA4B680CFAED5768362C05E206`.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer with no role in developing the proof.
I formed my initial findings from the candidate and the requisite mathematical passages with assessment histories withheld.
I then compared the relevant decisions, earlier findings and source evidence.
No development dialogue or author defense entered the review.

### Logarithms of the signed sums

The finite character average in (2) selects exponents congruent to \(j\), also for negative powers.
After multiplication by \(z^{-j}\) the result is rotation invariant and rational in \(z^q\), as one also sees by clearing the rotated denominators.
For a nonzero rational function, the logarithm of its modulus is integrable since each zero or pole contributes a finite multiple of a logarithmic singularity.
The positive logarithm is zero for an identically zero function.

The identity \(1-z/(z-\alpha)=(1-z/\alpha)^{-1}\) gives the sign of each summand of \(W\).
For \(|\alpha|\ge1\) expansion inside the disk gives \(\alpha^{-i}/(1-\alpha^{-q}y)\) by rational continuation, also when \(|\alpha|=1\).
For \(|\alpha|<1\) the first negative exponent in class \(i\) is \(i-q\), giving the stated minus sign and the factor \(y^{-1}\) even at \(i=0\).
Each of the two groups has total absolute coefficient mass at most one after division by \(d\).
Splitting into four nonnegative parts per group leaves at most eight kernels, each of mass at most one.
The common factor \(y^{-1}\) has modulus one and inversion preserves probability arclength.

For each kernel \(H\), the real part of \(1/(1-bv)\) is \((1-\Re(bv))/|1-bv|^2\) wherever defined.
Thus \(|1+\lambda H|^2\ge 1+\lambda^2|H|^2\) on the regular boundary.
The reduced numerator and denominator of \(1+\lambda H\) have no open-disk zeros, so their difference of logarithmic means equals \(\log(1+\lambda H(0))\le\lambda\).
This uses only the positive real part argument of C992 v1 and works without reciprocity.
Bounding the entire signed sum by eight times the largest kernel modulus and then bounding the maximum of the positive logarithms by their sum proves (7) with \(C_1=64\).

For each occupied class \(r\), the shift \((b+i_r-j)/q\) is integral and its monomial has modulus one.
Here \(P\nmid B\) ensures \(M>0\), \(s\ge1\) and \(\sum_r\theta_r=1\).
Taking absolute values after collecting the products gives \(|V_j|/h\le\sum_r\theta_r X_r/(1+\log s)\).
On \(X_r\ge u\) the positive logarithm at scale \(u/e\) is at least one.
Consequently \(\int\min(X_r,s)\,d\nu\le 1+eC_1\log s\) by integrating the tail from one to \(s\).
Set \(Q=\prod_r\max(1,X_r/s)\).
Pointwise \(X_r\le Q\min(X_r,s)\) for every \(r\), so the same \(Q\) bounds the loss in their weighted sum.
Linearity gives \(\int\log Q\,d\nu\le sC_1/s\) even if every large value occurs on the same set.
The remaining logarithm costs at most \((1+eC_1\log s)/(1+\log s)\).
This proves (8) by scaling with \(\log^+(h/t)\le\log(1+h/t)\), including \(s=1\) and arbitrary positive integer \(p\).

### Two shifted sections at one pole

The congruence makes \(F=(PE-BDR)/p\) integral, with \(F/(PD)=A-V\).
At a root of \(P\) we have \(R(\alpha)=-\alpha P'(\alpha)\).
A torsion root would force the irreducible \(P\) to have measure zero.
If \(B(\alpha)=0\), clearing a Laurent shift gives divisibility by the minimal polynomial over the rationals, and primitivity or monic division gives integral divisibility.
Since \(D\) has only torsion zeros away from zero, separability and \(P(0)\ne0\) give \(F(\alpha)=B(\alpha)D(\alpha)\alpha P'(\alpha)/p\ne0\).
All nonzero nontorsion poles are simple and \(m(PD)=\mu\).

After a common monomial shift, Galois automorphisms permute the factors in each rotation product, even with the identity rotation omitted.
Both products therefore have rational algebraic integer coefficients.
Only the full product needs rotation invariance.
Collecting powers of the integral numerator gives \(G_i\) over \(T_1\), and invariance under rotations and powering gives \(m(T_1)=q\mu\).
At \(\beta=\alpha^q\) the identity rotation alone supplies a pole in (2) by distinctness of the powered roots.
If the residue of \(Y\) at \(\alpha\) is \(\rho\), the residue of \(y^{-a_i}Y_i\) at \(\beta\) is \(\rho\alpha^{q-1-i}\beta^{-a_i}\), since \(dy/dz=q\alpha^{q-1}\).
Thus both numerators are nonzero and the ratio has exponent \(a=k-j+q(a_k-a_j)\) for every pair of integer shifts.
This exponent lies outside \(q\mathbb Z\) and \(\gcd(q,a)=g\) for either sign of \(a\).
The shifts preserve every nonzero pole order and the integral Laurent presentations required by C986 v31.

I checked the height estimate (4) of C986 v31 at pole order one, writing \(H\) for the larger transformed height.
Its denominator parameter is \(q\mu\le1\), and the common nontorsion poles contribute at most \(q\mu\) in summed absolute logarithmic height by their multiplicity in \(T_1\).
Thus \(0<\lambda\le g\mu\).
In that proof the adapted integral row with nonzero first entry has measure at most \(2H+O(1)\).
The common coefficient bound and improved box give logarithmic lengths \(O(e^{8H}+q\mu)\) for the products of this row and the denominator with the same multiplier, since the box has at most \(\exp(O(e^{8H}))\) positions.
Nonconstancy gives a nonzero two-column minor divisible by the first entry, so the same bound controls the logarithm of the absolute first entry.
The two products in the fifth row have different residues modulo \(q\).
The strict order test detects cancellation of the leading terms after division by the two denominators, even with common factors.
It selects whole order classes including \(\alpha\), with at most \(g\) preimages per fiber since ratios of selected preimages have both \(q\)-th and \(a\)-th powers equal to one.
The concatenated box therefore permits C147 v303 (2), and the power law for absolute height gives \(\lambda\gg(1+H)^3 e^{-24H}\).
Taking the inverse twelfth power and using \(\log(2+1/\lambda)\ll1+H\) gives \(e^{2H}\gg L(\lambda)\ge L(g\mu)\).

Each displayed matrix has determinant one and may be chosen separately after the integral shifts.
Factoring \(t^{1/2}|T_1|\) from the maximum norm gives \(q\mu+\tfrac12\log t+I((Y_i-c_iX^{a_i})/t)\) for every \(t>0\).
For \(x,y\ge0\), \(\max(1,x+y)\le2\max(1,x)\max(1,y)\).
Using this with \(Y_i=A_i-V_i\) costs \(\log 2+I(V_i/t)\) above the corresponding integral for \(A_i\).
Equation (8) and \(q\mu\le1\) give the asserted absolute loss in (3).
For any \(\epsilon>0\) one can choose the two pairs of parameters independently so that both integrals lie within \(\epsilon\) of their respective infima in the same inequality.
Letting \(\epsilon\) decrease to zero needs no minimizer.

### Coverage, centering and the original circle

For \(g=1\) the classes strictly below the threshold are disjoint from their translate by one, including across the edge from \(q-1\) to zero.
Their number is at most \(\lfloor q/2\rfloor\) for all \(q\ge2\), leaving at least \(\lceil q/2\rceil\) good classes.
For prime \(q\) two distinct classes below that threshold would contradict (3), leaving at least \(q-1\) good classes, also for \(q=2\).
At \(t=1\) this gives \(\tfrac12\log L(\mu)-O(1)\) with loss depending only on the bound for \(h\).
At \(t=c_*L(\mu)\), choosing \(\tfrac12\log(1/c_*)\ge C_0+2\) makes the lower bound at least one eventually since \(h/t\to0\).
The starting point can depend on the bound for \(h\), and the class set can vary with \(t\).

For \(D=1\), replacing \(E\) by a single centered lift \(E'\) preserves (1) and \(h\), including either choice at ties.
Apply (4) to that lift once.
In each resulting class the infimum controls every deletion simultaneously by taking \(a=(m-j)/q\) and \(c=e'_m/p\), even outside the support.
Distinct surviving indices give distinct integer powers, so integrating the squared modulus of their sum against probability arclength eliminates every cross term.
The inequality \(\log^+x\le x^2\) therefore leaves at least \(c_*^2L(\mu)^2\) in the sum of squared distances for every deletion.
For admissible \(q=\lfloor1/\mu\rfloor\) one has \(q\ge1/(2\mu)\) on the tail.
Summing gives (6) since \(L(\mu)^2=\mu^{-1/6}\sqrt{\log(2+1/\mu)}\), and each surviving nonzero summand is at most \(1/4\).
The count of remaining nonzero residues is thus at least four times the remaining squared sum.

A product of \(r\) factors \(1-X^{n_i}\) with \(n_i>0\) has coefficient length and occupied class count at most \(2^r\) and only torsion zeros.
For \(p>d\) this gives \(h\le(1+r\log 2)2^r\) even with repeated periods.
For \(B=1,D=C\) one has \(s=1\) and \(h=d/p\), so the quotient estimate tolerates arbitrary cyclotomic multiplicities.
In the strict record application, below \(\log 2\) a minimizer is monic up to sign, and removing a zero root or taking a positive-measure proper factor contradicts strict decrease.
For a root \(\alpha\), put \(K=\mathbb Q(\alpha)\), \(L_0=\mathbb Q(\alpha^n)\) and \(\gamma=N_{K/L_0}\alpha\).
All extensions of each embedding of \(L_0\) give the same modulus on \(\alpha\).
Thus \(m(P)=[L_0:\mathbb Q(\gamma)]m(\gamma)\) for the integral norm, with \(m(\gamma)\) taken on its minimal polynomial.
A degree drop would yield a lower-degree positive competitor even at equality of measures.
This permits every power in range and excludes bounded centered Euclidean norm divided by \(p\) in the fixed binomial application.

Equation (2) bounds the section modulus by a maximum of \(q\) rotated moduli, whose positive logarithm is bounded by the sum of their positive logarithms.
This gives \(I(A_j)\le qI(A)\).
The same boundary values enter every section, so the estimate does not justify adding their lower bounds as separate contributions to \(I(A)\).
This finding concerns the intermediate claim only.

### Source scope

I found the cited evidence sufficient for each use.
Den09 supplies the normalized integral, and the root formula follows from Hay59 (1.2) after removing powers of the variable, retaining the leading coefficient and allowing boundary zeros.
Hun74 supplies the primitive product rule used in clearing denominators.
The full-circle convention at the top of Sha23 p. 97 suffices for the finite orthogonality calculation.
I used the local source inspections and checked the applicable independent findings for the fixed inputs.
For C986, C992, C933 and the three C147 versions below, removing all text from the assessment history onward and the single preceding blank line reproduces the corresponding reviewed SHA-256 digest.
I did not inspect the external originals anew or reassess the entire transitive chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1028_v2.md#origin) | I checked how the two cited methods enter the signed section problem. |
| [Finding](#finding) | [Section bounds](../../claims/Yin_C_G1028_v2.md#statement) | I checked the hypotheses, normalization, free monomials, (1)–(4) and both counts. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G1028_v2.md#residues) | I checked (5)–(6), the binomial and cyclotomic choices and the strict record application. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G1028_v2.md#derivative) | I checked both expansions, the boundary kernels and the absolute constant in (7). |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G1028_v2.md#multiplier) | I checked the shifts, truncation and (8) for arbitrarily dependent section sizes. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1028_v2.md#comparison) | I checked integrality, simple poles, the height inequality, both infima, the counts and the scales. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G1028_v2.md#deletion) | I checked centering, all individual deletions, orthogonality and the remaining support. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1028_v2.md#limits) | I checked the comparison with the original circle and its loss. |
| [Finding](#finding) | [C986 v31 hypotheses](../../claims/Yin_C_G0986_v31.md#statement) | I checked the denominator, the unique maximal pole on the fiber and the definition of the scale. |
| [Finding](#finding) | [C986 v31 (4)](../../claims/Yin_C_G0986_v31.md#heights) | I checked the common pole sum and both independent complex changes for arbitrary shifts. |
| [Finding](#finding) | [C986 v31 integral rows](../../claims/Yin_C_G0986_v31.md#rows) | I checked the adapted combination, the coefficient bound and divisibility of the minor. |
| [Finding](#finding) | [C986 v31 selection](../../claims/Yin_C_G0986_v31.md#selection) | I checked the five rows, whole order classes, fiber multiplicity and inversion of the height bound. |
| [Finding](#finding) | [C986 v31 (8)–(9)](../../claims/Yin_C_G0986_v31.md#sections) | I checked the integral presentation and ratio of the two shifted principal parts. |
| [Finding](#finding) | [C986 v31 (11)](../../claims/Yin_C_G0986_v31.md#moments) | I checked the exact height identity in the proof for arbitrary positive scale. |
| [Finding](#finding) | [C986 v31 records](../../claims/Yin_C_G0986_v31.md#records) | I checked the use of degree preservation to separate powered roots. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the positive real part and logarithmic mean argument used for the new kernels. |
| [Finding](#finding) | [C933 v35 (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima over all degrees up to the bound and the norm descent for every power. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities in (17)–(18) used by C933. |
| [Finding](#finding) | [C345 v664](../../claims/Yin_C_G0345_v664.md#sections) | I checked only the finite collection and character calculation cited by C986. |
| [Finding](#finding) | [C147 v293 (4)–(5)](../../claims/Yin_C_G0147_v293.md#upper) | I checked the nonconstant integral pairs, real reduction and coefficient estimate used by C986. |
| [Finding](#finding) | [C147 v293 (6)](../../claims/Yin_C_G0147_v293.md#digits) | I checked the unimodular basis and the measure cost of a row with nonzero first entry. |
| [Finding](#finding) | [C147 v293 recovery](../../claims/Yin_C_G0147_v293.md#recover) | I checked that the same multiplier serves both integral combinations. |
| [Finding](#finding) | [C147 v310 (8)](../../claims/Yin_C_G0147_v310.md#rounding) | I checked the improved box size with the coefficient conclusion retained. |
| [Finding](#finding) | [C147 v303 (2)](../../claims/Yin_C_G0147_v303.md#statement) | I checked the specialized lengths and nonempty selection by entire order vectors. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from centered Jensen with the leading coefficient included. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition evidence for Part I, Section 1.2, (1.2), including boundary singularities. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 over the integers after a Laurent shift. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#fourier-scope) | I checked the full-circle definition at the top of page 97. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total measure and absolute logarithmic height in the common pole sum of C986. |
| [Finding](#finding) | [R1835](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded distinction between the definition and the limits below (8.1) in Sha23. |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | I checked independent coverage of C986 v31 (4), (8)–(9), the height identity and the record hypotheses. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I checked independent coverage of the boundary logarithmic mean in C992 v1. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked independent coverage of the strict minimum and degree argument in C933 v35. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | I checked coverage of the basis and simultaneous coefficient estimate in C147 v293. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked coverage of the improved presentation in C147 v310. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked coverage of the order selection bound in C147 v303. |
