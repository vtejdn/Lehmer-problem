# Meeting-point contents for the finite record pair

<a id="certificate"></a>
## Two integer contents and a Salem example of a collision on squaring

Let \(f=X^8-X^5-X^4-X^3+1\) and \(g=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1\) be the minima of the two consecutive finite records \(A,B\) in the [original certificate](readme.md#records).
The earlier root satisfies \(1.280<A<1.281\), giving \(A^2<2<A^3\) and the full window \(1\le j\le2\).
In terms of the two original integral polynomials put
\[
 f_j(T)=\operatorname{Res}_X(f(X),T-X^j),\qquad h(T)=T^{\deg g}g(2/T),
 \qquad
 S_j(U)=\operatorname{Res}_T(f_j(T),h(T)+U f'_j(T)h'(T)).
\]
Let \(c_j\) be the positive gcd of the integer coefficients of \(S_j\).
For any prime \(p\), \(p\mid c_j\) exactly when over \(\overline{\mathbb F}_p\) some common root of \(f_j,h\) is repeated in at least one of the two polynomials.
Indeed monicity of \(f_j\) expresses \(S_j\) modulo \(p\) as the product over its roots \(t\), with multiplicity, of \(h(t)+U f'_j(t)h'(t)\).
That polynomial in \(U\) vanishes identically precisely when one factor does.
The developing agent who derived this content test implemented and ran the [integer certificate](collision_content.py).

| \(j\) | \(S_j(0)=\operatorname{Res}(f_j,h)\) | \(\operatorname{disc} f_j\) | \(c_j\) |
| --- | ---: | ---: | ---: |
| \(1\) | \(700815879009288269134177\) | \(-11489547\) | \(1\) |
| \(2\) | \(96238098614201034109561\) | \(-11489547\) | \(1\) |

Both \(S_j\) have degree eight, and the computation takes the content of each full polynomial over \(\mathbb Z\).
The later discriminant is \(1332031009\), and the program also checks that each displayed resultant is coprime to both coordinate discriminants.
Thus no rational prime yields a repeated coordinate at a common residue in either of these two rows.

The separate degree-fourteen polynomial
\[
 q=X^{14}-X^{12}-X^{11}+X^9-X^7+X^5-X^3-X^2+1
\]
serves only to test whether an individual root must have small order when two distinct roots have equal powers.
It is irreducible over \(\mathbb Q\), and its trace polynomial \(T^7-8T^5-T^4+19T^3+5T^2-12T-5\) has six roots in \((-2,2)\) by exact real-root counting.
The trace lift gives back \(q\), and \(q(6/5)=-9827148179/6103515625<0,\ q(13/10)=330965246714189/10^{14}>0\).
The remaining inverse pair thus gives a Salem number between \(6/5\) and \(13/10\), whose own window includes \(j=2\).
Its measure exceeds the degree-ten record \(B<1.177\), so the degree-fourteen number is not a strict degree record.
Its discriminant is \(1718589406192129\equiv4\bmod5\), and \(q(1)=-1,\ q(-1)=1\) exclude roots of order one or two modulo five.
Nevertheless \(\gcd(q(X),q(-X))=X^2+1\) over \(\mathbb F_5\), so the two distinct fourth-order roots \(2,3\) have quotient \(-1\) and both square to \(-1\).
Writing \(q_2(T)=\operatorname{Res}_X(q(X),T-X^2)\), the computation gives \(\operatorname{disc}q_2=25\operatorname{disc}q\) and \(\gcd(q_2,q'_2)=T+1\) modulo five.

Run from the repository root with Python, SymPy and the [registered catalogue](../../../audits/literature/Mos26/readme.md#complete-small-cores) used by the original record-pair check.

~~~text
py -3.14 -X utf8 -B mathematics/computations/programs/Yin_J_G0194/collision_content.py
~~~
