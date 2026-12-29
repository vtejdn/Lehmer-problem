---
author: Yin
---

# Which cyclotomic unit tests detect a false high multiplicity?

<a id="origin"></a>
## Testing the proposed conditions

On 29 December 2026 UTC in draft D112 I investigated the [odd frequencies in S49](../strategies/Yin_S_G0049.md#poles) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [unit test in C963 v1](Yin_C_G0963_v1.md#units) concerns the primitive points of order twice an occupied index.
Here I calculate the value up to a unit at every possible pole, including those shared by several summands.
I then construct irreducible Salem polynomials that pass all the tests at the indicated primitive points and any preassigned finite collection of congruences for high multiplicity.
A pole of smaller order excludes these same polynomials in characteristic zero.
The calculations below give the needed arguments directly.

<a id="poles"></a>
## The exact integer at each orbit of poles

Let \(S\) be a finite nonempty set of odd positive integers with \(|S|\) even, and let \(c_n\in\{1,-1\}\) for \(n\in S\).
Put
\[
  H=\sum_{n\in S} c_n\frac{z^n-1}{z^n+1},\qquad
  D=\operatorname{lcm}_{n\in S}(z^n+1),\qquad E=DH .
\]
All polynomial least common multiples are monic.
The identity
\[
 \frac E2=\frac{\sum_n c_n}{2}D-\sum_{n\in S}c_n\frac{D}{z^n+1}
\]
gives an integer polynomial.
For any positive divisor \(d\) of some member of \(S\), write
\[
 I_d=\{n\in S:d\mid n\},\qquad L_d=\operatorname{lcm}_{n\in I_d}n,
 \qquad s_d=\sum_{n\in I_d}c_n\frac{L_d}{n}.
\]
In the ring \(A_d=\mathbb Z[z]/(\Phi_{2d})\) we have
\[
                     E/2=-s_d u_d,\qquad u_d\in A_d^\times .        \tag{1}
\]
In particular, at every primitive \(2d\)-th root \(\xi\), the value \((E/2)(\xi)\) generates the ideal \(s_d\mathbb Z[\xi]\).
A zero \(s_d\) means that the simple denominator at this orbit cancels in \(H\).
If just one index is divisible by \(d\), then \(s_d=\pm1\), even when \(d\) itself is absent from \(S\).

To prove (1), let \(D_d=\operatorname{lcm}_{n\in I_d}(z^n+1)\).
This divides \(z^{L_d}+1\) since all \(L_d/n\) are odd.
In \(A_d\otimes\mathbb Q\) set \(U=-zD_d'/L_d\).
Differentiating \(D_d=(z^n+1)(D_d/(z^n+1))\) and using \(z^n=-1\) in \(A_d\) gives
\[
            \frac{L_d}{n}U=\frac{D_d}{z^n+1}\qquad(n\in I_d).
\]
Here and below each polynomial quotient is formed before reduction.
The integers \(L_d/n\) have greatest common divisor one, so Bézout's identity gives \(U\in A_d\).
The same derivative calculation for \(z^{L_d}+1\) gives
\[
                    U\,\frac{z^{L_d}+1}{D_d}=1
\]
in \(A_d\), which embeds in \(A_d\otimes\mathbb Q\) by monic division.

It remains to show that \(D/D_d\) is a unit in \(A_d\).
Fix \(n\in I_d\) and for each \(m\in S\setminus I_d\) put \(g=\gcd(n,m)\).
Since all the denominator roots are simple and \(z^g+1\mid D_d\), the quotient \(D/D_d\) divides the product of \((z^m+1)/(z^g+1)\) over these \(m\).
At a primitive \(2d\)-th root \(\xi\) put \(x=\xi^g\), of order \(2d/\gcd(d,g)>2\) since \(d\nmid m\).
This order divides \(2n/g\), so \(a=m/g\) is coprime to it.
Choose a positive inverse \(b\) of \(a\) modulo that order.
The two quotients
\[
          \frac{1+x^a}{1+x},\qquad
          \frac{1+(x^a)^b}{1+x^a}
\]
are integral polynomials in \(x\) since \(a,b\) are odd, and their product is one.
The choice of \(b\) works at every primitive \(2d\)-th root, so monic division gives the inverse in \(A_d\).
Thus \(u_d=U(D/D_d)\) is a unit.
The terms with \(m\notin I_d\) vanish in the formula for \(E/2\) modulo \(\Phi_{2d}\), and the terms with \(n\in I_d\) give (1).

<a id="valuation"></a>
## A restriction on multiplicity from the same integer

Suppose \(P\in\mathbb Z[z]\) and \(P^k\mid E/2\) over the integers for \(k\ge1\).
For \(s_d\ne0\), (1) gives \(P^k\mid s_d\) in \(A_d\).
If a prime \(\ell\) divides the resultant of \(P\) and \(\Phi_{2d}\), then
\[
        k\le \varphi(\ell^{v_\ell(2d)})\,v_\ell(s_d).                \tag{2}
\]
Here \(v_\ell\) is the prime exponent and \(\varphi(1)=1\).
This extends the [maximal-index restriction of C963 v1](Yin_C_G0963_v1.md#resultants) to shared poles with their actual signed sums.

Indeed, write \(2d=\ell^j h\) with \(\ell\nmid h\), and \(e=\varphi(\ell^j)\).
Modulo \(\ell\) one has \(\overline{\Phi}_{2d}=\overline{\Phi}_h^e\), where \(\overline{\Phi}_h\) is squarefree as a divisor of \(z^h-1\).
For \(j>0\) the identity follows by reducing
\(\Phi_h(z^{\ell^j})=\Phi_{2d}(z)\Phi_h(z^{\ell^{j-1}})\), obtained by comparing root orders.
For \(j=0\) it is immediate.
Up to sign the resultant is the determinant of multiplication by \(P\) in \(A_d\), by evaluation at the distinct complex roots of \(\Phi_{2d}\).
It vanishes modulo \(\ell\), so \(\overline P\) is not invertible modulo \(\overline\Phi_{2d}\) and some monic irreducible \(f\mid\overline{\Phi}_h\) divides \(\overline P\).
Choose an integral lift \(B\) of \(\overline{\Phi}_h/f\).
Then \((PB)^e\in\ell A_d\).
If \(v=v_\ell(s_d)\) and \(k>ev\), multiply \(s_d=P^k V\) in \(A_d\) by \(B^{ev}\) and cancel \(\ell^v\), using that \(A_d\) is free over \(\mathbb Z\).
The right side remains divisible by \(P\).
The left side \((s_d/\ell^v)B^{ev}\) is nonzero modulo \((\ell,f)\), a contradiction.
In particular, if \(0<|s_d|<2^k\) and \(\gcd(s_d,d)=1\), then \(P\) is a unit in \(A_d\).
Indeed (2) excludes every prime divisor of the resultant, including two since \(d\) is odd, and multiplication by \(P\) therefore has determinant \(\pm1\).

<a id="construction"></a>
## Passing every primitive test at the occupied indices

For each integer \(k\ge1\) we can choose \(N,S,(c_n)\) as above, independently of the modulus, with the following properties.
The indices are pairwise coprime odd integers in \((N,2N]\), the greatest common divisor of their differences is two, and
\[
           \sum_{n\in S} c_n=0,\qquad
           \log\sum_{n\in S}|c_n|=O(\log(k+1)).
\]
For every integer \(M\ge2\) there are infinitely many distinct monic irreducible reciprocal \(P\in\mathbb Z[z]\) with
\[
   P\in A_n^\times\quad(n\in S),\qquad k\deg P<\deg E,\qquad
   P^k\mid E/2\quad\text{in }(\mathbb Z/M\mathbb Z)[z].             \tag{3}
\]
We can require that the only roots off the unit circle are a simple real root \(\alpha>2\) and its inverse.
The root \(\alpha\) can be arbitrarily large.
None of these \(P\) divides \(E\) in characteristic zero.
The choice of \(P\) can depend on \(M\), which may itself be the least common multiple of any prescribed finite list of moduli.

### Signed moments

Take \(Q=4(2k+2)^4\).
The \(Q/4\) multiples of four in \((Q,2Q]\) give \(2^{Q/4}\) subsets.
For each subset record its sums of \(q^j\) for \(0\le j<2k\).
The number of possible vectors is at most \((2Q)^{k(2k+1)}\), since each sum has at most \((2Q)^{j+1}\) values.
This is less than \(2^{Q/4}\) since \(\log_2(2Q)\le4k+7\) and \(k(2k+1)(4k+7)<16(k+1)^4\).
Subtracting two distinct subsets with the same vector gives signs \(\varepsilon_q\) on their nonempty symmetric difference \(J\) satisfying
\[
                     \sum_{q\in J}\varepsilon_q q^j=0
                         \qquad(0\le j<2k).                         \tag{4}
\]
This adapts the [moment argument in C963 v1](Yin_C_G0963_v1.md#torsion) to all degrees below \(2k\).
The constant moment forces \(|J|\ge2\).

### Pairwise coprime indices of small totient

For \(i=(q,\delta)\in J\times\{0,2\}\) we will take
\[
             n_i=a+\delta+Rq,\qquad c_{n_i}=\varepsilon_q .
\]
The integers \(q+\delta\) are distinct and at most \(2Q+2\) because the \(q\) are multiples of four.
For each \(i\) choose a product \(U_i\) of distinct primes greater than \(2Q+2\), using disjoint sets of primes, with
\[
                         \frac{\varphi(U_i)}{U_i}<\frac1{16Q^2}.
\]
Indeed, the products \(\prod_{p\le x}(1-1/p)^{-1}\) dominate \(\sum_{j\le x}1/j\) by geometric expansion, so one can discard any finite set of primes at each choice.

By the Chinese remainder theorem choose an odd integer \(a>4Q+2\) with
\[
   a\equiv -1\pmod p\quad(3\le p\le2Q+2,\ p\text{ prime}),\qquad
   a\equiv-q-\delta\pmod{U_i}\quad(i=(q,\delta)).
\]
For distinct pairs \(i=(q,\delta),j=(q',\delta')\) the integer
\[
                     \Delta_{ij}=(a+\delta)q'-(a+\delta')q
\]
is nonzero.
For equal \(q\) this follows from \(\delta\ne\delta'\), and otherwise \(a>|\delta q'-\delta'q|\).
Choose an odd integer \(R>a+2\) divisible by all odd primes up to \(2Q+2\) and congruent to one modulo every larger prime dividing any \(\Delta_{ij}\) or \(U_i\).
There are only finitely many conditions, and all prescriptions at a repeated prime agree.
Thus \(U_i\mid n_i\).
No small odd prime divides any \(n_i\), since the residues are \(-1\) and \(1\).
A larger common prime divisor of \(n_i,n_j\) would divide \(n_i q'-n_j q=\Delta_{ij}\), forcing \(R\equiv1\) modulo that prime and hence \(q+\delta\equiv q'+\delta'\), which is impossible.
All \(n_i\) are odd, so they are pairwise coprime.

Set \(N=RQ+a\) and \(S=\{n_i\}\).
Then \(N<n_i\le 2N\) since \(a\ge2\).
Every pair with the same \(q\) has difference two.
We have \(|S|=2|J|\le Q/2\), and (4) gives the claimed sign balance.
Since \(n_i<3RQ\), the choice of \(U_i\) gives
\[
                \sum_{n\in S}\varphi(n)
                  \le\sum_i n_i\,\frac{\varphi(U_i)}{U_i}
                  <\frac{3R}{32}.                                   \tag{5}
\]

### Multiplicity and the available degree

For each \(\omega^R=1\), put \(z=\omega e^x\).
The term of index \(n_i\) in \(H\), without its sign, becomes
\[
     f_\delta(n_i x),\qquad
     f_\delta(y)=\frac{\omega^{a+\delta}e^y-1}{\omega^{a+\delta}e^y+1}.
\]
These functions are analytic at zero since \(R\) is odd.
For each \(\delta\) separately, the coefficient of \(x^j\) in the signed sum vanishes for \(0\le j<2k\) by (4) applied to \((a+\delta+Rq)^j\).
The change of variable has nonzero derivative there, so monic division gives
\[
                       (z^R-1)^{2k}\mid E/2
                              \quad\text{in }\mathbb Z[z].           \tag{6}
\]
This holds simultaneously at all \(R\)-th roots although the indices have no common divisor greater than one.

Pairwise coprimality gives \(D=(z+1)^{1-|S|}\prod_{n\in S}(z^n+1)\), since any two denominators have only \(-1\) in common.
Put \(n_0=\min S\).
In the formula for \(E/2\) the first term vanishes by sign balance, and the term indexed by \(n_0\) has uniquely largest degree.
Consequently
\[
           \deg E=\deg D-n_0=\sum_{n\in S\setminus\{n_0\}}(n-1)
                         >4kR .                                     \tag{7}
\]
Thus even after removing the factor in (6) there is room in the degree for \(k\) copies of a polynomial of degree \(2R\).

### An irreducible lift

Put \(t=z+z^{-1}\), and define \(C_j(t)=z^j+z^{-j}\) by \(C_0=2,\ C_1=t,\ C_{j+1}=tC_j-C_{j-1}\).
Write
\[
       A(z)=\prod_{n\in S}\Phi_{2n}(z)=z^u A_0(t),
       \qquad 2u=\sum_{n\in S}\varphi(n),\qquad b=R-1-u .
\]
The trace polynomial \(A_0\) is monic integral of degree \(u\) by pairing opposite powers in \(z^{-u}A(z)\) and using the recurrence.
All its roots are simple and lie in \((-2,2)\), since the primitive roots pair under inversion and two nonzero complex numbers with the same trace are equal or inverse.
By (5), \(b\ge1\).
The monic polynomial \(C_b\) has \(b\) distinct roots in \((-2,2)\), given by the inverse pairs of solutions of \(z^{2b}=-1\).
Their orders are divisible by four, whereas the roots of \(A\) have orders twice odd integers.
Thus \(G=A_0 C_b\) is monic of degree \(R-1\) with simple roots in \((-2,2)\).
It has no root in common with \(C_R-2\), whose lifts satisfy \(z^R=1\).

For positive multiples \(L\) of \(M\), put
\[
 \begin{split}
        F_L(t)&=C_R(t)-2-LG(t),\\
        P_L(z)&=z^R F_L(z+z^{-1})
             =(z^R-1)^2-Lz^{R-u}A(z) C_b(z+z^{-1}).
 \end{split}                                                        \tag{8}
\]
These polynomials \(P_L\) are monic integral and reciprocal of degree \(2R\).
The degree and congruence in (3) follow from (6) and (7).
At every primitive \(2n\)-th root \(\xi\), \(n\in S\), one has \(P_L(\xi)=(\xi^R-1)^2\).
Here \(y=-\xi^R\) has odd order \(h=n/\gcd(n,R)>1\), since \(R\) is odd and \(n>R\).
The identity
\[
                  (1+y)\sum_{j=0}^{(h-1)/2}y^{2j}=1
\]
follows by summing \(1+y+\cdots+y^h\).
This gives a single integral polynomial inverse of \(P_L\) modulo \(\Phi_{2n}\) by squaring the sum, as required in (3).

For all large \(L\), each of \(R-1\) disjoint small intervals around the roots of \(G\) inside \((-2,2)\) contains a root of \(F_L\), by the opposite signs at the two endpoints.
For any fixed \(T>2\), \(G(T)>0\) and \(F_L(T)<0\) eventually, whereas \(F_L\) is monic.
There is one further root above \(T\), and the degree accounts for all roots with multiplicity.
Lifting by \(t=z+z^{-1}\) gives the stated root distribution with \(\alpha\to\infty\).

Distinct \(P_L\) have no common root since their constant terms are one and \(G,C_R-2\) have no common root.
If one of these polynomials with the stated root distribution is reducible over \(\mathbb Q\), it has a nonconstant monic integer factor missing \(\alpha\), by the [monic factor property](../audits/literature/Con26d/Yin_U001.md#con26d-u001).
All roots of that factor have modulus at most one.
Its coefficients have absolute values at most \(2^{2R}\) by the elementary symmetric functions, so for fixed \(R\) there are only finitely many such factors.
Each can divide at most one \(P_L\).
Thus all sufficiently large multiples of \(M\) yield irreducible polynomials in (3).

<a id="separation"></a>
## What separates the lifts in characteristic zero?

Choose any \(n=n_i\) and a proper divisor \(d>1\), which exists by the bound on \(\varphi(U_i)/U_i\).
Only \(n\) is divisible by \(d\), so (1) makes \(E/2\) a unit in \(A_d\).
At every primitive \(2d\)-th root the coefficient of \(L\) in (8) is nonzero.
Indeed \(d\) is absent from \(S\), and \(2d\) is not divisible by four.
Consequently
\[
             \left|\prod_{\operatorname{ord}(\xi)=2d}P_L(\xi)\right|
                           \longrightarrow\infty .
\]
This is the absolute determinant of multiplication by \(P_L\) in \(A_d\).
Thus for large \(L\) it violates the unit condition forced by even one integral copy of \(P_L\) in \(E/2\).

The shared pole at \(-1\) also detects the failure.
Here \(s_1=\sum_n c_n\prod_{m\ne n}m\ne0\), since reduction modulo any prime dividing \(n_0\) leaves exactly one nonzero term by pairwise coprimality.
Equation (1) would require \(P_L(-1)^k\mid s_1\) for integral divisibility by \(P_L^k\).
In (8), \(G(-2)\ne0\), so \(|P_L(-1)|\) eventually exceeds \(|s_1|\).
For \(M\mid L\) we have \(P_L(-1)^k\equiv 4^k\pmod M\), and (6) already gives \(4^k\mid s_1\).

There is also a direct real obstruction.
For \(x\ge2\), sign balance gives \(H(x)=-2\sum_n c_n/(x^n+1)\).
The term at \(n_0\) in the sum has modulus at least \(x^{-n_0}/2\), while the others have total modulus at most \(x^{-n_0}/(x^2-1)\) since the indices are odd.
Hence \(H(\alpha)\ne0\) whenever \(\alpha>2\).
In particular these lifts cannot yield a small positive measure by high multiplicity.
The construction separates the primitive tests in (3) from the full set of pole conditions (1).
Whether actual high multiplicity at a nontorsion zero is possible with logarithmic coefficient cost \(o(k)\) remains open.

## Assessment history

### Decision all-divisors

| Field | Value |
| --- | --- |
| date | 2026-12-29T00:40 |
| status | proved |
| reason | I accept the pole formula and the separating construction after R2535. The indices and signs are fixed before the modulus. The lift varies with the modulus and fails several necessary tests in characteristic zero. In particular the example concerns only the primitive tests in (3) and congruences. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Purpose](#origin) | Extending the checks to shared poles and distinguishing the maximal ones. |
| statement | [Conditions and candidates](#construction) | Equations (1) through (8), including the exact pole values, multiplicity test, construction for arbitrary preassigned moduli and its failure in characteristic zero. |
| argument | [Pole values](#poles) | The signed integer and unit multiplier for each divisor of an occupied index. |
| argument | [Multiplicity](#valuation) | The local divisibility estimate including conductor primes. |
| argument | [Signed construction](#construction) | Moments, pairwise coprimality, constrained degrees and irreducibility of the reciprocal lifts. |
| argument | [Separation](#separation) | Proper divisors, the value at minus one and exclusion by the real zero. |
| support | [Primitive test](Yin_C_G0963_v1.md#units) | Comparison with the earlier unit condition. |
| support | [Maximal indices](Yin_C_G0963_v1.md#resultants) | The earlier prime exponent restriction in its own normalization. |
| support | [Moment choice](Yin_C_G0963_v1.md#torsion) | Precedent for the signed moments used in this construction. |
| dependency | [Monic factors](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Integral monic factors over the rationals. |
| review | [R2535](../audits/reviews/Yin_R_G2535_v1.md#finding) | Independent isolated review of all divisors, the local bound and the quantified construction. |

## Current assessment

[Selected decision](#decision-all-divisors)
