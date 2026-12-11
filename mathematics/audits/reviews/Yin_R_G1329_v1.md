---
author: Yin
---

# Review of the Schur endpoint and the Boyd gap for higher Pisot powers

On 11 December 2026 at 00:08–00:10 UTC a reviewing agent for Yin independently examined the five sections prepared for G0147 v76 and the source unit prepared for DP55 U002.
The reviewer took no part in developing this argument and received its fixed text and direct inputs without a proof-development discussion, author explanations or earlier review conclusions.

<a id="finding"></a>
## The norm-dependent endpoint and the uniform gap for complete Boyd polynomials of higher Pisot powers

The endpoint estimate holds with the displayed \(\eta_q\).
The exclusion of Pisot powers of exponent at least three is uniform in exponent, norm and degree.
This yields a gap for the multiplicative Mahler measure of the complete Boyd polynomial of such a power, for both signs and every positive delay.

### The Schur calculation and the first integral discrepancy

The strict inequalities \(0<q/x<1\) follow from the nonzero integral norm and the other conjugates lying strictly inside the disk.
The sole pole of \(S\) in the closed disk cancels in \(f\), which has boundary modulus one and \(f(0)=q/x=c\).
The bracket and its reverse have the same roots, and \(H,H^*\) have no common root by irreducibility and nonreciprocity.
Thus \(S(1/\tau)=-\tau\) and \(f(s)=\tau(x-\tau)/(x\tau-1)\), even without assuming \(x>\tau\).
Subtraction gives \(s+c-(1+sc)f(s)=(\tau-1)L/(x\tau-1)\), yielding the stated exact identity for \(1-G(s)\) and \(L\ge0\) by Schwarz–Pick.

For \(D>3\), one has \(x-q>3/2\), hence \(x>5/2\).
The hypothesis on \(t\) gives \(\tau<3/2\) since \(t\) increases above one and equals \(1/6\) at \(\tau=3/2\).
Harnack applied to \(1-\operatorname{Re}G\) and \(1-cf(s)\ge1-c\) bounds \(1-G(0)\) by \(L(\tau+1)/[(1-1/(x\tau))(x-q)]\le5L\).
The disk mean-value formula and \(|G|\le1\) give \(\|1-G\|_2^2\le2(1-G(0))\).

The denominator \(H^*(0)=1\) makes all coefficients of \(C_0S-A_0\) integral.
If the difference vanished identically, coprimality would give \(H^*\mid C_0\), and their degrees and constant terms would force \(H^*=C_0\).
Reversal then gives \(H=z^2-(q+3)z-q\) and \(zH-H^*=(z-1)^3\), contradicting the assumed root.
Multiplying the first nonzero coefficient by the constant term of \((1-xz)/(1-cf)\) gives modulus at least \(1/(1-c^2)\), and the product is holomorphic on the closed disk.
The two polynomial identities for \(C_xS-A_x\) and the discrepancy follow from \(f-c=z(1-cf)G\) and \(D-4=x-q/x-q-3\).
After multiplication, their boundary norms cost at most \((x+1)^2\sqrt{10L}\) and \(2(x+1)|D-4|/(1-c)\), respectively.
Parseval bounds the single coefficient by the norm of the sum.
Since \(x-q<5\) and \(x>5/2\), one has \((x+1)^2(1-c^2)<10(x+1)^2/x<20(q+6)\).
Also \(|D-4|=|t-L|\le t+L\).
For \(A=q+6\), \(L<1/(10000A^2)\) and \(t\le1/(20000A^2)\) give the contradiction \(1\le\sqrt{10}/5+6/(10000A)<1\).
It follows that \(L\ge2\eta_q\), hence \(D\le4-\eta_q\), including the immediate case \(D\le3\).
Along growing norms \(q\log\tau\to0\) ensures \(t=o(q^{-2})\) since \(t=2(\cosh(\log\tau)-1)\), and the guaranteed margin in \(D\) is then the stated \(\eta_q\).

### Powers and the source on Pisot accumulation

If \(\delta^k=x\) and \(\delta>1\) belongs to \(\mathbb Q(x)\), integrality follows from transitivity and the monic equation \(T^k-x=0\).
The two fields coincide, and at every other embedding \(|\delta'|^k=|x'|<1\).
Conversely for a Pisot \(\delta\), the only conjugate whose \(k\)-th power equals \(\delta^k\) is \(\delta\) itself, proving equality of fields and hence \(q=n^k\).
This covers roots in the seed field and powers of Pisot numbers with no field hypothesis imposed in advance.

For any sequence of Salem outputs tending to one the bounded roots and monicity force degrees to tend to infinity.
Since the minimal polynomial of the output divides the bracket, \(\deg\delta=\deg x\ge\deg\tau-1\).
When \(n=1\), the fixed margin \(\eta_1\) applies eventually, and \(x-1/x\le4-\eta_1\) places \(\delta\le x^{1/3}\) in a compact interval with upper endpoint strictly below \((2+\sqrt5)^{1/3}=\varphi\).
Unbounded degrees give a subsequence of distinct \(\delta\)'s and compactness gives a further convergent subsequence there.
The retained journal scan defines \(S\) on printed p. 69, recalls the least element of \(S'\) on p. 70, and explicitly identifies \(\varphi\) as its least and an isolated element on p. 92 following the theorem beginning on p. 91.
This excludes a limit below \(\varphi\) of distinct members of any subset of \(S\), including the units.
The inspection covers these statements and their use in this proof.

For \(n\ge2\), Schwarz–Pick at zero gives \(|b/\delta-n(1-\delta^{-2})|\le1-n^2/\delta^2\).
Solving at the two signs gives exactly the displayed interval for the integer \(j=1+b-n^2\).
Its lower endpoint is positive, so \(j\ge1\) and the upper bound gives \(\delta-n>n/(n+1)^2\).
The binomial difference gives \(D>x-q>kn^k/(n+1)^2\).
This bound increases in \(n\ge2\) and \(k\ge3\), giving \(64/9\) at \((n,k)=(2,4)\) and \(81/16\) at \((3,3)\).
For the remaining pair \((2,3)\), the fixed nonlinear norm-two minimum is applicable for either sign of the constant coefficient.
The cubic at \(34/15\) equals \(-86/3375\) and has exactly one positive root \(\beta\).
Modulo it, \(X^6-11X^3-8\) has remainder \(4X^2-2X-16\), increasing from \(4/225>0\) at \(34/15\).
Thus \(D(\beta^3)>4\) for \(q=8\), and \(D(x)\) increases since its derivative is \(1+q/x^2\).
These nonunit alternatives already contradict \(D\le4+t\) uniformly as \(t\to0\), including sequences of unbounded norm.

### Completion for all signs and delays

For delay at least two the cited complete-polynomial estimate covers both signs and every Pisot minimum, including higher powers.
At delay one, a conjugate in \((0,1/x]\) would give norm at most one, with equality requiring just one other root, \(1/x\), and a reciprocal quadratic.
For the nonlinear nonreciprocal case the sign of \(H(1/x)\) is consequently the sign of \(H(0)\).
The opposite-sign bracket changes sign to the right of \(x=\delta^k\), giving measure greater than \(x\ge\rho_0^3>1\), where \(\rho_0\) is the smallest Pisot number.

For the matching sign, \(vzH\) strictly dominates \(H^*\) on the circle for \(v>1\).
Rouché counts every zero but one inside for the perturbed bracket, and passage to \(v=1\) gives at most one outside, counted with multiplicity.
When the measure exceeds one this zero exists and is real by conjugation.
At a putative negative exterior zero \(-\tau\), reciprocal symmetry and the bracket give \(S(-1/\tau)=\tau\), whence \(f(-1/\tau)=\tau(\tau+x)/(x\tau+1)>1\).
The surviving positive exterior zero is the whole measure, and its inverse is the unique strictly interior zero.
Every monic irreducible factor has unit constant coefficient, so the product of moduli for the factor containing the exterior root forces inclusion of that interior root.
If other conjugates occur they are on the circle and the exterior root is Salem, covered by the higher-power exclusion.
Otherwise the reciprocal quadratic has integral trace at least three.
For a reciprocal minimum the cyclotomic linear factor at delay one leaves measure \(x\), and for an integer seed the two brackets are \(z^2-1\) and \(z^2-2xz+1\).
Taking the minimum over these absolute gaps gives the claimed \(c_0\).

### The type IV comparison

The small-output reduction concerns monic interlacing representations, and its Pisot seed is distinct from their Salem input radii.
The factorization and the sign and delay reduction give the matching bracket used here.
For \(S_0=A_0/C_0\), direct substitution gives \(C_0+zA_0=(1-z)^3\) and the displayed numerators and denominators of \(U_0,V_0\).
The numerator of \(V_0\) has one open-disk zero, the reciprocal of the larger root of \(z^2-(2q+4)z+1\).
For a genuine bounded type IV limit this would identify the larger limiting radius, with \(q\) fixed by the linear coefficient \(2-q\) of \(U_0\).
The quadratic-radius classification requires trace \(2q+2\), excluding that proposed limit at fixed \(q\).
The all-norm gap concerns complete Boyd polynomials with Pisot-power seed exponent at least three.
An unrestricted Salem gap would additionally require a result covering Salem numbers outside these constructions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Endpoint and Pisot powers](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Schur endpoint](../../claims/Yin_C_G0147_v76.md#endpoint) | Two-point identity, Harnack control, constants, fixed norms and the growing-norm hypothesis. |
| [Finding](#finding) | [Integral discrepancy](../../claims/Yin_C_G0147_v76.md#integrality) | First coefficient, exceptional rational function, boundary norm and derivation of \(\eta_q\). |
| [Finding](#finding) | [Pisot powers](../../claims/Yin_C_G0147_v76.md#powers) | Fields, norms, degree growth, golden-ratio limit, nonunit estimates and exceptional cubic. |
| [Finding](#finding) | [Complete Boyd polynomials](../../claims/Yin_C_G0147_v76.md#completion) | Both signs and every positive delay, all seed types and classification of the unique exterior root. |
| [Finding](#finding) | [Type IV extremizer](../../claims/Yin_C_G0147_v76.md#interlacing) | Formal rational functions, identification of \(q\) and trace contradiction for genuine bounded limits. |
| [Finding](#finding) | [First Pisot limit point](../literature/DP55/Yin_U002.md#least-limit) | Original journal statement at printed pp. 69–70 and 91–92, including its consequence for distinct Pisot units. |
| [Finding](#finding) | [Normalized seed and sign](../../claims/Yin_C_G0914_v13.md#trigger) | Type IV factorization, delay, matching sign, normalized quotient \(U\), norm parameter and two-point inequality. |
| [Finding](#finding) | [Least nonlinear Pisot of prescribed norm](../../ledger/Yin_L_G0462_v159.md#minimum) | Norm-two cubic minimum for either sign of the norm. |
| [Finding](#finding) | [Uniform delay gap](../../claims/Yin_C_G0345_v30.md#statement) | Complete multiplicative measure, both signs and delay at least two. |
| [Finding](#finding) | [Seed and input radii](../../claims/Yin_C_G0914_v8.md#radii) | Lower bound by the plastic number and distinction between the intermediate seed and the two input radii. |
| [Finding](#finding) | [Monic interlacing reduction](../../claims/Yin_C_G0147_v69.md#separation) | Type IV for any monic representation of sufficiently small positive Salem outputs. |
| [Finding](#finding) | [Disk zero of the limiting quotient](../../claims/Yin_C_G0914_v8.md#limits) | One open-disk zero of \(V_*\) at the reciprocal of the larger bounded limiting radius. |
| [Finding](#finding) | [Quadratic limiting radius](../../claims/Yin_C_G0914_v17.md#quadratic) | Trace \(2q+2\) required of the larger quadratic radius. |
