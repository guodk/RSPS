# Design of Robust Strictly Positive Real Transfer Functions

Source PDF: `/home/gdk/data/RSPR/problems/Design of Robust Strictly Positive Real Transfer Functions.pdf`

Extraction method: `mutool draw -F txt`; page breaks are represented by horizontal rules.

---

11

Design of Robust Strictly Positive Real
Transfer Functions

Wensheng Yu1 and Long Wang2

1 Institute of Automation, Chinese Academy of Sciences
Beijing 100080, P. R. China wensheng.yu@ia.ac.cn
2 Peking University, Beijing 100871, P. R. China longwang@pku.edu.cn

Abstract. This chapter studies the robust synthesis problem for strictly pos-
itive real (SPR) transfer functions. The concepts of SPR regions and weak
SPR regions are introduced. By using the complete discrimination system
(CDS) for polynomials, complete characterization of the (weak) SPR regions
for transfer functions in coefficient space is given. It is shown that the weak
monic SPR region associated with a fixed polynomial is bounded and the
intersection of several weak monic SPR regions associated with different poly-
nomials cannot be a single point. Furthermore, we show how to construct
a point in the SPR region from a point in the weak SPR region. Based on
these theoretical development, we propose an algorithm for robust design of
SPR transfer functions. This algorithm works well for both low-order and
high-order polynomial families. Especially, the derived conditions are neces-
sary and sufficient for robust SPR design of polynomial segment or low-order
(n ≤ 4) interval polynomials. Illustrative examples are provided to show the
effectiveness of this algorithm.

Keywords. Robustness, strictly positive realness (SPR), synthesis method,
transfer functions, weak strictly positive realness (WSPR), WSPR regions.

11.1 Introduction

The strict positive realness (SPR) of transfer functions is an important perfor-
mance specification which plays a critical role in various fields such as absolute
stability/hyperstability theory [29, 36], network realizability theory/passivity
analysis [8, 21], quadratic optimal control [7] and adaptive system theory [31].
Since there always exist uncertainties in real systems, it is imperative to study
the robust SPR. In recent years, stimulated by the parametrization method
in robust stability analysis [1, 9, 13], the study of robust SPR systems has
received much attention, and great progress has been made. However, most



---


294
W. Yu and L. Wang

results belong to the category of robust strictly positive real analysis. Much
work remains to be done in robust strictly positive real synthesis.
Generally speaking, the synthesis problem is mathematically more diffi-
cult than the analysis problem, since the proof is usually constructive, i.e.,
the proof not only proves the existence of the solution, but also provides a
constructive procedure to find it. The synthesis problem is of more practical
significance from the engineering application viewpoint.
The basic statement of the robust SPR synthesis problem is as follows:
Given an nth-order robustly stable polynomial set F, does there exist, and
how to construct a (fixed) polynomial b(s) such that, ∀a(s) ∈ F, b(s)/a(s) is
strictly positive real? If such a polynomial b(s) exists, then we say that F is
synthesizable.
In this chapter, we summarize some of our recently-obtained results on
the design of robust SPR transfer functions. We first introduce the concepts
of SPR regions and weak SPR regions and give a complete characterization
of them. We show that the monic SPR region associated with a fixed polyno-
mial is unbounded, whereas the weak monic SPR region is bounded. We then
prove that the intersection of several weak monic SPR regions associated with
different polynomials cannot be a single point. Furthermore, we show how to
construct a point in the SPR region from a point in the weak SPR region.
Based on these theoretical development, we propose an algorithm for robust
design of SPR transfer functions. This algorithm works well for both low-order
and high-order polynomial families. The derived conditions are necessary and
sufficient for robust SPR design of polynomial segment or low-order (n ≤ 4)
interval polynomials. Illustrative examples are provided to show the effective-
ness of this algorithm.

11.2 Definitions and Notation

The concept of strict positive realness stems from different area such as control
systems, network analysis, etc. There are some slightly different definitions in
the literature [55]. In this chapter, we will employ the following definitions.
Denote Rn as an n dimensional real field, P n as the set of all nth-order
polynomials of s with real coefficients. Denote Hn ⊂ P n as the set of all
nth-order Hurwitz stable polynomials (all roots lie within the left half of the
complex plane).
In the following definitions, b(·) ∈ P m, a(·) ∈ P n, and p(s) = b(s)/a(s) is
a rational function.

Definition 11.1. p(s) is said to be strictly positive real (SPR), denoted by
p(s) ∈ SPR, if b(s) ∈ P n, a(s) ∈ Hn, and ∀ω ∈ R, Re[p(jω)] > 0.
2

Definition 11.2. p(s) is said to be weak strictly positive real (WSPR),
denoted by p(s) ∈ WSPR, if b(s) ∈ P n−1, a(s) ∈ Hn, and ∀ω ∈ R,
Re[p(jω)] > 0.
2



---


11 Design of Robust Strictly Positive Real Transfer Functions
295

Definition 11.3. Given a(s) ∈ Hn, the set of the coefficients (in Rn+1) of all

the b(s)’s in P n such that p(s) := b(s)

a(s) ∈ SPR is said to be the SPR region

associated with a(s), denoted by Ωa.
2

Definition 11.4. Given a(s) ∈ Hn, the set of the coefficients (in Rn) of all

the b(s) ∈ P n−1 such that p(s) := b(s)

a(s) ∈ WSPR is said to be the WSPR

region associated with a(s), denoted by ΩW
a .
2

For notational convenience, Ωa (ΩW
a ) sometimes also stands for the set of

all the polynomials b(s) in P n (P n−1) such that p(s) := b(s)

a(s) ∈ SPR (WSPR).

From the definitions above, it is easy to get the following properties:

Proposition 11.1 ([5, 27]). If p(s) ∈ SPR (WSPR), then

|arg(b(jω)) − arg(a(jω))| < π

2 ,

∀ω ∈ R, where arg(·) stands for the argument of the complex number, and
the difference of two arguments can differ by an integer number of 2π.
2

Proposition 11.2 ([27]). Given a(s) ∈ Hn and Ωa is a non-empty, open,
convex cone in Rn+1.
2

Proposition 11.3 ([17]). Given a(s) ∈ Hn, we have Ωa ⊂ Hn and ΩW
a
⊂
Hn−1.
2

Proposition 11.4 ([5, 36, 55]). Given a(s) ∈ Hn and b(s) ∈ P m, if ∀ω ∈ R,
Re[p(jω)] > 0, then |m − n| ≤ 1.
2

The problem we are interested in is: Given a family of Hurwitz stable
polynomials, how can we find a fixed polynomial such that their ratios will be
SPR-invariant? In what follows, will first give some characterization of SPR
(WSPR) regions, and then propose an efficient synthesis procedure for this
problem.

11.3 Some Properties of SPR (WSPR) Regions

By definition, an SPR (WSPR) transfer function multiplied by a positive
integer is still SPR (WSPR). Thus, without loss of generality, let

a(s) = sn + a1sn−1 + · · · + an ∈ Hn.

Denote as Ω1a the set of the coefficients of all the b(s) = sn + x1sn−1 +

· · · + xn ∈ P n, i.e., (x1, x2, . . . , xn) ∈ Rn, such that p(s) = b(s)

a(s) ∈ SPR; and



---


296
W. Yu and L. Wang

denote as ΩW
1a the set of the coefficients of all the b(s) = sn−1 + x1sn−2 +

· · · + xn−1 ∈ P n−1, i.e., (x1, x2, . . . , xn−1) ∈ Rn−1, such that p(s) = b(s)

a(s) ∈

WSPR. Obviously, we have

{1} × Ω1a =
��
1, b1

b0
, b2

b0
, . . . , bn

b0

� ���� ∀(b0, b1, b2, . . . , bn) ∈ Ωa

�
,

{1} × ΩW
1a =
��
1, b1

b0
, b2

b0
, . . . , bn−1

b0

� ���� ∀(b0, b1, b2, . . . , bn−1) ∈ ΩW
a

�
.

For notational convenience, Ω1a (ΩW
1a) sometimes also stands for the cor-
responding polynomial set.
As we know [26, 27], Ωa is a non-empty, open, convex cone in Rn+1. Thus,
Ωa is an unbounded set in Rn+1. In what follows, we will show that Ω1a is
also an unbounded set in Rn.

Theorem 11.1. Given a(s) ∈ Hn, Ω1a is a non-empty, open, unbounded
convex set in Rn.

Proof. Obviously, we have a(s) ∈ Ωa. If the leading coefficient of a(s) is a0,
then
�a1

a0
, a2

a0
, . . . , an

a0

�
∈ Ω1a.

Thus, Ω1a is not empty.
Moreover, ∀(x1, x2, . . . , xn) ∈ Ω1a, then (1, x1, x2, . . . , xn) ∈ Ωa. By
Proposition 11.2, Ωa is open. Thus, there exists δ > 0, such that, when
�

(1 − y0)2 + (x1 − y1)2 + · · · + (xn − yn)2 < δ,

we have (y0, y1, y2, . . . , yn) ∈ Ωa.
For this δ, if (z1, z2, . . . , zn) ∈ Rn satisfying
�

(x1 − z1)2 + · · · + (xn − zn)2 < δ,

then, obviously
�

(1 − 1)2 + (x1 − z1)2 + · · · + (xn − zn)2 < δ,

thus (1, z1, z2, . . . , zn) ∈ Ωa. Furthermore (z1, z2, . . . , zn) ∈ Ω1a. Hence, Ω1a
is open.
The convexity of Ω1a is a direct consequence of the definition.
In what follows, we will prove that Ω1a is unbounded. For this purpose,
we first introduce some notation, which will be used also in other proofs later.
Let
a(s) = sn + a1sn−1 + · · · + an ∈ Hn,

b(s) = x0sn + x1sn−1 + · · · + xn ∈ P n ∪ P n−1.



---


11 Design of Robust Strictly Positive Real Transfer Functions
297

Then, ∀ω ∈ R, we have

Re
� b(jω)

a(jω)

�
=
1

|a(jω)|2 Re[b(jω)a(−jω)]

=
1

|a(jω)|2

n
�

l=0
(

n
�

k=0
akx2l−k(−1)l+k)ω2(n−l)

=
1

|a(jω)|2

n
�

l=0
clω2(n−l),

where cl :=
n�

k=0
akx2l−k(−1)l+k, and a0 = 1; and let ai = 0, xi = 0, when

i < 0 or i > n, l = 0, 1, . . . , n.
Define the matrices

Ha :=

⎡

⎢⎢⎢⎢⎢⎣

a1
1
0
0
0
· · · 0
a3
a2
a1
1
0
· · · 0
a5
a4
a3
a2
a1
· · · 0
...
...
...
...
...
...
...
a2n−1 a2n−2 a2n−3 a2n−4 a2n−5 · · · an

⎤

⎥⎥⎥⎥⎥⎦
,

En :=

⎡

⎢⎢⎢⎢⎢⎣

1
−1
1
−1
...

⎤

⎥⎥⎥⎥⎥⎦
,

A :=

⎡

⎢⎢⎢⎣

1
0
· · ·
0
−a2
a4
EnHaEn
...

⎤

⎥⎥⎥⎦ ,
b :=

⎡

⎢⎢⎢⎣

x0
x1
...
xn

⎤

⎥⎥⎥⎦ ,
c :=

⎡

⎢⎢⎢⎣

c0
c1
...
cn

⎤

⎥⎥⎥⎦ ,

where ai = 0 when i > n. Then it is easy to verify that

c = Ab.
(11.1)

Divide the matrices in (11.1) as follows
⎡

⎢⎢⎢⎢⎢⎣

1
|
0
· · ·
0
−− | −−
−−
−−
−a2 |
a4 |
EnHaEn
...
|

⎤

⎥⎥⎥⎥⎥⎦

⎡

⎢⎢⎢⎢⎢⎣

x0
−−
x1
...
xn

⎤

⎥⎥⎥⎥⎥⎦
=

⎡

⎢⎢⎢⎢⎢⎣

c0
−−
c1
...
cn

⎤

⎥⎥⎥⎥⎥⎦
.

Since a(s) ∈ Hn, we know that EnHaEn is invertible. Now take any d =
[d1, d2, . . . , dn]T ∈ Rn, such that all elements of d are positive. Denote ¯a =
[−a2, a4, −a6, a8, . . . , (−1)na2n]T , where ai = 0 if i > n.



---


298
W. Yu and L. Wang

Let ¯b = (EnHaEn)−1(d − ¯a) := [b1, b2, . . . , bn]T . Then obviously, we have

[1, d1, d2, . . . , dn]T = A[1, b1, b2, . . . , bn]T , and bn = dn

an
. By (11.1), we have

(b1, b2, . . . bn) ∈ Ω1a.
On the other hand, due to the arbitrariness of d, dn can be taken arbitrarily
large. Thus bn can also be arbitrarily large. Therefore, Ω1a is unbounded. This
completes the proof.
2

Since Ωa and Ω1a are both unbounded sets, when considering the robust
SPR synthesis problem, we must check if two (or more) SPR regions intersect
or not, which is hardly tractable when operating on unbounded sets. This is
the reason that we introduce the concept of WSPR regions, which are bounded
as shown below.

Theorem 11.2. Given a(s) ∈ Hn, ΩW
1a is a non-empty, bounded convex set
in Rn−1.

Proof. Let Ha, En and A be the same as in the proof of Theorem 11.1. Divide
the matrices in (11.1) as follows:
⎡

⎢⎢⎢⎢⎢⎢⎢⎢⎢⎣

1
0
|
0
· · ·
0
−− −− | −− −− −−
−a2 a1 |
a4 −a3 |
B
...
...
|
−− −− | −− −− −−
0
0
|
0
· · ·
an

⎤

⎥⎥⎥⎥⎥⎥⎥⎥⎥⎦

⎡

⎢⎢⎢⎢⎢⎢⎢⎢⎢⎣

x0
x1
−−
x2
...
xn−1
xn

⎤

⎥⎥⎥⎥⎥⎥⎥⎥⎥⎦

=

⎡

⎢⎢⎢⎢⎢⎢⎢⎢⎢⎣

c0
−−
c1
...
cn−1
−−
cn

⎤

⎥⎥⎥⎥⎥⎥⎥⎥⎥⎦

,

where B is an (n − 1) × (n − 1) matrix formed by the first n − 1 row and last
n − 1 column of the matrix EnHaEn. Obviously, B is also invertible. Denote
¯a := [a1, −a3, a5, −a7, . . . , (−1)n−1a2(n−1)+1]T , and let ai = 0 when i > n.
Let ¯b := −B−1¯a = [b1, b2, . . . , bn−1]T . Since a(s) ∈ Hn, it is easy to verify
that bn−1 > 0. Denote b = [0, 1, b1, b2, . . . , bn−1]T . Take c0 = c1 = · · · =
cn−1 = 0, cn = anbn−1 in c := [c0, c1, . . . , cn], it is easy to see that (11.1) is
true. Thus we have (b1, b2, . . . , bn−1) ∈ ΩW
1a, namely, ΩW
1a is not empty.
The convexity of ΩW
1a is a direct consequence of the definition.
In what follows, we will prove that ΩW
1a is bounded.
Take any (x1, x2, . . . , xn−1) ∈ ΩW
1a. Then we have

sn−1 + x1sn−2 + · · · + xn−1

sn + a1sn−1 + · · · + an
∈ WSPR.

By Proposition 11.3, we have sn−1 + x1sn−2 + · · · + xn−1 ∈ Hn−1. Moreover,
∀ω ∈ R, we have

Re
�sn−1 + x1sn−2 + · · · + xn−1

sn + a1sn−1 + · · · + an

���
s=jω

�
> 0.



---


11 Design of Robust Strictly Positive Real Transfer Functions
299

Hence,

Re
�
sn + a1sn−1 + · · · + an

sn−1 + x1sn−2 + · · · + xn−1

���
s=jω

�
> 0,
∀ω ∈ R.

Obviously

sn + a1sn−1 + · · · + an

sn−1 + x1sn−2 + · · · + xn−1

= s + (a1 − x1)sn−1 + (a2 − x2)sn−2 + · · · + (an−1 − xn−1)s + an

sn−1 + x1sn−2 + · · · + xn−1
.

Thus

Re
�(a1 − x1)sn−1 + (a2 − x2)sn−2 + · · · + (an−1 − xn−1)s + an

sn−1 + x1sn−2 + · · · + xn−1

���
s=jω

�

= Re
�
sn + a1sn−1 + · · · + an

sn−1 + x1sn−2 + · · · + xn−1

���
s=jω

�
− Re(jω)

= Re
�
sn + a1sn−1 + · · · + an

sn−1 + x1sn−2 + · · · + xn−1

���
s=jω

�
> 0,
∀ω ∈ R.

By Proposition 11.4, we have

(a1 − x1)sn−1 + (a2 − x2)sn−2 + · · · + (an−1 − xn−1)s + an

sn−1 + x1sn−2 + · · · + xn−1
∈ {SPR} ∪ {WSPR}.

Again, by Proposition 11.3, we have

(a1 − x1)sn−1 + (a2 − x2)sn−2 + · · · + (an−1 − xn−1)s + an
∈ Hn−1 ∪ Hn−2.

Hence,
0 < x1 ≤ a1, 0 < x2 < a2, . . . , 0 < xn−1 < an−1.

Namely,

ΩW
1a ⊂ {(x1, x2, . . . , xn−1)|α(s) :=

n
�

i=1
(ai − xi)sn−i ∈ Hn−1 ∪ Hn−2, xn = 0}

⊂ {(x1, x2, . . . , xn−1)|0 < x1 ≤ a1, 0 < x2 < a2, . . . , 0 < xn−1 < an−1}.

Thus, ΩW
1a is bounded. This completes the proof.
2



---


300
W. Yu and L. Wang

It should be pointed out that ΩW
1a is not an open set in Rn−1. In fact, from
the proof of Theorem 11.2, we know that ΩW
1a is tangent to the hyperplane
x1 = a1 in Rn−1. And there exist some points of ΩW
1a in this hyperplane. Thus,
ΩW
1a cannot be an open set. Obviously, ΩW
a
is a non-empty, convex cone in
Rn−1. Thus, ΩW
a
is also unbounded. It is easy to know that ΩW
a
is not an
open set either.
Though ΩW
1a is not an open set, the following theorem guarantees such a
fact: when the intersection of two or more WSPR regions is not empty, then
the intersection must be a region, not a single point.

Theorem 11.3. Given a(s) ∈ Hn, if (x1, x2, . . . , xn−1) ∈ ΩW
1a, then for suffi-
ciently small ε > 0, we have (x1 − ε, x2 − ε, . . . , xn−1 − ε) ∈ ΩW
1a.

Proof. ∀(x1, x2, . . . , xn−1) ∈ ΩW
1a, and ∀ω ∈ R, we have

Re
�sn−1 + x1sn−2 + · · · + xn−1

sn + a1sn−1 + · · · + an

���
s=jω

�
> 0,

∀ε > 0, since

Re
�sn−1 + (x1 − ε)sn−2 + · · · + (xn−1 − ε)

sn + a1sn−1 + · · · + an

���
s=jω

�

= Re
��sn−1 + x1sn−2 +· · ·+ xn−1

sn + a1sn−1 + · · · + an
+ (−ε)(sn−2 + sn−3 +· · ·+ 1)

sn + a1sn−1 + · · · + an

����
s=jω

�

= Re
�sn−1 + x1sn−2 + · · · + xn−1

sn + a1sn−1 + · · · + an

���
s=jω

�
+
(−ε)

|a(jω)|2 (−ω2(n−1) + ˜c(ω)),

where ˜c(ω) is a real polynomial with order not greater than 2(n − 2). Thus,
when |ω| is sufficiently large, the sign of (−ε)(−ω2(n−1) + ˜c(ω)) is positive.
Namely, there exists ω1 > 0 such that, for all|ω| ≥ ω1,

Re
�sn−1 + (x1 − ε)sn−2 + · · · + (xn−1 − ε)

sn + a1sn−1 + · · · + an
|s=jω

�
> 0.

Denote

M1 =
inf
|ω|≤ω1 Re
�sn−1 + x1sn−2 + · · · + xn−1

sn + a1sn−1 + · · · + an

���
s=jω

�
,

N1 = sup
|ω|≤ω1

����Re
�
1

|a(jω)|2 (ω2(n−1) − ˜c(ω))
�����.

Then M1 > 0 and N1 > 0. Choosing 0 < ε < M1

N1
, then it is easy to see that

Re
�sn−1 + (x1 − ε)sn−2 + · · · + (xn−1 − ε)

sn + a1sn−1 + · · · + an

���
s=jω

�
> 0,
∀ω ∈ R.



---


11 Design of Robust Strictly Positive Real Transfer Functions
301

Therefore, sn−1 + (x1 − ε)sn−2 + · · · + (xn−1 − ε)

sn + a1sn−1 + · · · + an
∈ WSPR, namely,

(x1 − ε, x2 − ε, . . . , xn−1 − ε) ∈ ΩW
1a.

This completes the proof.
2

The following theorem shows the relationship between ΩW
1a and Ωa, and
plays an important role in robust SPR synthesis.

Theorem 11.4. Given a(s) ∈ Hn, if (x1, x2, . . . , xn−1) ∈ ΩW
1a, then ∀(1, α1,
α2, . . . , αn) ∈ Rn+1, we can take sufficiently small ε > 0 such that

(0, 1, x1, x2, . . . , xn−1) + ε(1, α1, α2, . . . , αn) ∈ Ωa.

Proof. Denote b(s) = sn−1+x1sn−2+· · ·+xn−1, α(s) = sn+α1sn−1+· · ·+αn,
and ˜b(s) = b(s) + εα(s). Since (x1, x2, . . . , xn−1) ∈ ΩW
1a, we have

Re
� b(jω)

a(jω)

�
> 0,
∀ω ∈ R.

We only need to show that, for sufficiently small ε > 0,

Re

�˜b(jω)

a(jω)

�

> 0,
∀ω ∈ R.

Obviously, ˜b(s) and a(s) have the same order n. Thus, there exists ω2 > 0

such that, for all |ω| ≥ ω2, we have Re

�˜b(jω)

a(jω)

�

> 0.

Denote

M2 =
inf
|ω|≤ω2 Re
� b(jω)

a(jω)

�
,

N2 = sup
|ω|≤ω2

����Reα(jω)

a(jω)

����.

Then M2 > 0 and N2 > 0. Choosing 0 < ε < M2

N2
, by simple computation, we

have

Re

�˜b(jω)

a(jω)

�

> 0,
∀ω ∈ R.

This completes the proof.
2



---


302
W. Yu and L. Wang

11.4 Characterization of SPR (WSPR) Regions

In this section, we will consider the following problem.

Problem 11.1. Given a(s) ∈ Hn, how can we find all b(s), such that p(s) =
b(s)
a(s) ∈ SPR (WSPR)?
2

This problem is important in robust SPR analysis and synthesis. Express-
ing b(s) explicitly based on the coefficients of a(s) is an unsolved problem
proposed by Huang, Hollot and Xu [27] in 1990.
Verification of SPR (WSPR) of transfer functions can, in principle, be
transformed into checking the real roots of polynomials. The classical Sturm
method can be used to check the distribution of real roots of polynomials [22,
52], but it is not efficient for polynomials with symbolic coefficients [50, 52].
Recently, Yang et al. established the complete discrimination system
(CDS) for polynomials [22, 52], which can express the roots distribution ex-
plicitly based on the coefficients of polynomials. Using the CDS, we can give
a complete characterization of SPR (WSPR) regions.
Given
f(x) = a0xn + a1xn−1 + · · · + an ∈ P n.

The Sylvester matrix of f(x) and its derivative f ′(x) [50, 52]
⎡

⎢⎢⎢⎢⎢⎢⎢⎢⎢⎢⎣

a0 a1
a2
· · ·
an
0 na0 (n − 1)a1 · · · an−1
a0
a1
· · · an−1
an
0
na0
· · · 2an−1 an−1
· · ·
· · ·
· · ·
· · ·
a0
a1
· · ·
an
0
na0 · · · an−1

⎤

⎥⎥⎥⎥⎥⎥⎥⎥⎥⎥⎦

is called the discrimination matrix of f(x), denoted by Discr(f).
The n-tuple
[D1(f), D2(f), . . . , Dn(f)],

which are the determinants of the first n even-order main submatrices of
Discr(f), formed by the first 2k row and first 2k column, k = 1, 2, . . . , n, are
called the discriminant sequence of f(x).
Furthermore
[sign(D1), sign(D2), . . . , sign(Dn)]

is called the sign list of the discriminant sequence [D1, D2, . . . , Dn], where
sign(·) is the sign function, namely

sign(x) =

⎧
⎨

⎩

1,
if x > 0,
0,
if x = 0,
−1,
if x < 0.



---


11 Design of Robust Strictly Positive Real Transfer Functions
303

Given a sign list [s1, s2, . . . , sn], we can construct a revised sign list

[ε1, ε2, . . . , εn]

as follows:

(i) If [si, si+1, . . . , si+j] is a section of the given list, where si ̸= 0; si+1 =
si+2 = · · · = si+j−1 = 0; si+j ̸= 0, then, we replace the subsection

[si+1, si+2, . . . , si+j−1]

by
[−si, −si, si, si, −si, −si, si, si, −si, . . . ],

namely, εi+r = (−1)[ r+1

2 ]si, r = 1, 2, . . . , j−1, where the notation
�r + 1

2

�

stands for the largest integer that is smaller than or equal to the real

number r + 1

2
.

(ii) Otherwise, let εk = sk, i.e., no changes for other terms.

Lemma 11.1 ([50, 52]). Given a real polynomial f(x) = a0xn + a1xn−1 +
· · · + an ∈ P n, if the number of sign changes in the revised sign list of its
discriminant sequence is ν, and the number of non-zero elements in the revised
sign list of its discriminant sequence is μ, then the number of distinct real roots
of f(x) is μ − 2ν.
2

The discriminant sequence of the polynomial f(x) can also be constructed
by the main submatrices of the Bezout matrix of f(x) and f ′(x) [50, 52]; the
number of distinct real roots of the polynomial f(x) can also be determined
by the sign differences of the Bezout matrix of f(x) and f ′(x) [50, 52].
The original complete discrimination system of polynomials [50, 52] is more
general than Lemma 11.1, which can also be used to determine the number
of complex roots and the multiplicities of repeated roots [50, 52].
We are now in a position to give a complete characterization of SPR
(WSPR) regions. As in the last section, let

a(s) = sn + a1sn−1 + · · · + an ∈ Hn,

b(s) = x0sn + x1sn−1 + · · · + xn ∈ ∪P n ∪ P n−1.

Consider the polynomial

f(ω) =

n
�

l=0
clω2(n−l)

where cl :=
n�

k=0
akx2l−k(−1)l+k, a0 = 1, and let ai = 0, xi = 0, when i < 0 or

i > n, l = 0, 1, . . . , n. Then, we have the following theorem.



---


304
W. Yu and L. Wang

Theorem 11.5. Given a(s) = sn + a1sn−1 + · · · + an ∈ Hn, suppose that

b(s) = x0sn + x1sn−1 + · · · + xn ∈ P n ∪ P n−1, then p(s) := b(s)

a(s) ∈ {SPR} ∪

{WSPR} if and only if the number of sign changes ν in the revised sign list

of the discriminant sequence of f(ω) =
n�

l=0
clω2(n−l) and its number of non-

zero elements μ satisfy μ = 2ν when c0 = c1 = · · · = ci = 0, ci+1 > 0
(i = 0, 1, . . . , n − 1).

Proof. From the proof of Theorem 11.1, we know that

Re
� b(jω)

a(jω)

�
=
1

|a(jω)|2

n
�

l=0
clω2(n−l),
∀ω ∈ R,

where cl :=
n�

k=0
akx2l−k(−1)l+k, where a0 = 1, when i < 0 or i > n. Let

ai = 0, xi = 0, l = 0, 1, . . . , n.
By introducing En, Ha, A, b and c as before, it is easy to verify that

c = Ab.

By the definition of SPR (WSPR), in order to have p(s) := b(s)

a(s) ∈ {SPR}∪

{WSPR}, we must have

f(ω) =

n
�

l=0
clω2(n−l) > 0,
∀ω ∈ R,

which is equivalent to the following condition: when c0 = c1 = · · · = ci = 0,
ci+1 > 0 (i = 0, 1, . . . , n − 1), f(ω) has no real roots. (Notice that we are
considering a sequence of polynomials with positive leading coefficients.) Thus,
by Lemma 11.1, we complete the proof.
2

Necessary and sufficient conditions are obtained in Theorem 11.5. By using
a computer, it is easy to get the sign list of the discriminant sequence for a
polynomial with symbolic coefficients [50, 52]. Thus, Theorem 11.5 provides
an efficient on-line algorithm for robust SPR synthesis.
Recently, Yang and Xia obtain a new criterion for the distribution of pos-
itive roots or negative roots of a polynomial [51]. It is similar to Lemma 11.1,
but is more efficient in computation.
The conditions in Theorem 11.5 are very complicated when expressed ex-
plicitly. Since a(s) and b(s) are both Hurwitz stable, by some simplification, we
can get simpler expressions. In what follows, we will present some simplified
expressions for SPR (WSPR) regions corresponding to third- and fourth-order
Hurwitz polynomials.



---


11 Design of Robust Strictly Positive Real Transfer Functions
305

Corollary 11.1. Given a(s) = s3 + a1s2 + a2s + a3 ∈ H3, suppose that

b(s) = s2 + xs + y, (x, y) ∈ R2. Then p(s) := b(s)

a(s) ∈ WSPR if and only if

(x, y) ∈ ΩW
1a := {(x, y)| a2
2x2 + 2(2a3 − a1a2)xy + a2
1y2

− 2a2a3x − 2a1a3y + a2
3 < 0}

∪ {(x, y)|x ≤ a1, a2x − a1y − a3 ≥ 0, y > 0}.

2

Corollary 11.2. Given a(s) = s3 + a1s2 + a2s + a3 ∈ H3, suppose that

b(s) = s3 + xs2 + ys + z, (x, y, z) ∈ R3. Then p(s) := b(s)

a(s) ∈ SPR if and only

if

(x, y, z) ∈ Ω1a := {(x, y, z)|z > 0, Δ3 < 0}
∪ {(x, y, z)|z > 0, p > 0, Δ1 > 0, Δ2 > 0, Δ3 ≥ 0}

∪ {(x, y, z)|p > 0, Δ1 = 0, Δ2 = 0, Δ3 = 0},

where
p = a1x − y − a2, r = a2y − a3x − a1z, t = a3z,

Δ1 = p2 − 3r, Δ2 = rp2 + 3tp − 4r2,

Δ3 = −4r3 + 18rtp + p2r2 − 4p3t − 27t2,

[D1, D2, D3, D4, D5, D6] = [1, −p, −pΔ1, Δ1Δ2, Δ2Δ3, −tΔ2
3].
2

Corollary 11.3. Given a(s) = s4 +a1s3 +a2s2 +a3s+a4 ∈ H4, suppose that

b(s) = s3 + xs2 + ys + z, (x, y, z) ∈ R3. Then p(s) := b(s)

a(s) ∈ WSPR if and

only if

(x, y, z) ∈ ΩW
1a := {(x, y, z)| x < a1, z > 0, Δ3 < 0}
∪ {(x, y, z)| x < a1, z > 0, p > 0, Δ1 > 0, Δ2 > 0, Δ3 ≥ 0}

∪ {(x, y, z)| x < a1, p > 0, Δ1 = 0, Δ2 = 0, Δ3 = 0}
∪ {(x, y, z)| x = a1, a1a2−a3−a1y+z > 0, z > 0, Δ′ < 0}
∪ {(x, y, z)| x = a1, a1a2 − a3 − a1y + z > 0,

z > 0, p′ > 0, Δ′ ≥ 0}
∪ {(x, y, z)| x = a1, a1a2 − a3 − a1y + z = 0,

z > 0, a3y − a2z − a1a4 ≥ 0}.

where



---


306
W. Yu and L. Wang

p = a2x − a1y − a3 + z

a1 − x
, r = a3y − a4x − a2z

a1 − x
, t =
a4z

a1 − x,

Δ1 = p2 − 3r, Δ2 = rp2 + 3tp − 4r2,

Δ3 = −4r3 + 18rtp + p2r2 − 4p3t − 27t2,

[D1, D2, D3, D4, D5, D6] = [1, −p, −pΔ1, Δ1Δ2, Δ2Δ3, −tΔ2
3],

p′ =
a3y − a2z − a1a4

a1a2 − a3 − a1y + z , r′ =
a4z

a1a2 − a3 − a1y + z , Δ′ = p′2 − 4r′.

[D′
1, D′
2, D′
3, D′
4] = [1, −p′, −p′Δ′, r′Δ′2].
2

The expressions in the corollaries above are complete for high-order sys-
tems. In principle, we can derive explicit expressions for higher-order systems.
But the resulting expressions become more and more complicated, and the
number of expressions also increase quickly. In the following corollary, the
so-called “lazy strategy” is employed to express the conditions [50, 52].

Corollary 11.4. Given a(s) = s4 + a1s3 + a2s2 + a3s + a4 ∈ H4, suppose

that b(s) = s4 + xs3 + ys2 + zs + u, (x, y, z, u) ∈ R4. Then p(s) := b(s)

a(s) ∈

SPR if and only if the number of sign changes ν in the revised sign list of
[D1, D2, D3, D4, D5, D6, D7, D8] and the number of non-zero elements μ sat-
isfy μ = 2ν, where

p = a1x − a2 − y, q = a4 + u + a2y − a3x − a1z,

r = a3z − a2u − a4y, t = a4u,

Δ1 = −8q + 3p2, Δ2 = 3rp + qp2 − 4q2,

Δ3 = 28qrp − 8q3 + 32tq − 6p3r + 2p2q2 − 12p2t − 36r2,

Δ4 = 18qpr2 − 7rp2t + q2p2r + 3qp3t − 16t2p − 4p3r2

− 4rq3 − 12q2pt + 48rtq − 27r3,

Δ5 = 144qt2p2 + 144qtr2 − 192rt2p + 18qr3p − 6p2tr2 − 4p2q3t

+ p2q2r2 + 18p3rtq − 80rptq2 − 128t2q2 − 4p3r3 − 27p4t2

− 27r4 − 4q3r2 + 16q4t + 256t3,

[D1, D2, D3, D4, D5, D6, D7, D8]

= [1, −p, −pΔ1, Δ1Δ2, Δ2Δ3, −Δ3Δ4, −Δ4Δ5, tΔ2
5].

2



---


11 Design of Robust Strictly Positive Real Transfer Functions
307

11.5 Robust SPR Synthesis: Intersection of WSPR
Regions

Generally speaking, the design problem is more difficult than the analysis
problem, since it is usually constructive, i.e., it not only shows the existence
of the solution, but also provides a constructive procedure to find it. In this
section, we will propose an algorithm for robust design of SPR transfer func-
tions. This algorithm works well for both low-order and high-order polynomial
families. Illustrative examples are provided to show the effectiveness of this
algorithm.
Suppose that

F = {ai(s) = sn +

n
�

l=1
a(i)
l sn−l,
i = 1, 2, . . . , m}.

How do we find a polynomial b(s), such that

pi(s) := b(s)

ai(s) ∈ SPR,
i = 1, 2, . . . , m?

As observed earlier, the existence of such a polynomial b(s) boils down to
the condition that the intersection of the SPR regions associated with ai(s)
is not empty. From the results in the previous section, we know that SPR
regions are unbounded, whereas monic WSPR regions are bounded. Thus,
from computational considerations, we first consider the intersection of monic
WSPR regions, and then construct a polynomial b(s) by using the technique
presented in the previous section.
Since SPR (WSPR) transfer functions with fixed numerator (or denomina-
tor) enjoy convexity property, namely, if there exists a polynomial c(s), such

that c(s)

a(s) and c(s)

b(s) are both SPR (WSPR), then, it is easy to verify that, for

any α ≥ 0, β ≥ 0 and (α, β) ̸= (0, 0), we have
c(s)

αa(s) + βb(s) ∈ SPR (WSPR).

Therefore, the assumptions made on F do not lose any generality. Actually,
the method proposed in this chapter also applies to convex combinations of
polynomials, interval polynomials, and more generally, polytopic polynomials
and multilinearly perturbed polynomials.
By the results presented in the last two sections, the problem above can
be transformed into checking first whether �m
i=1 ΩW
1ai is empty or not. If
�m
i=1 ΩW
1ai ̸= φ, then by Theorem 11.4, we can find a b(s). If �m
i=1 ΩW
1ai ̸= φ, it
is easy to see that �m
i=1 ΩW
1ai must be a bounded convex set, and it cannot be an
isolated point (see Theorems 11.2 and 11.3). Moreover, ΩW
1ai, i = 1, 2, . . . , m,
can be characterized by Theorem 11.5.
In fact, by the discussions in the last two sections, we can get some more
information about �m
i=1 ΩW
1ai. For example,



---


308
W. Yu and L. Wang

(i) �m
i=1 ΩW
1ai ⊂ {(x1, x2, . . . , xn−1)| 0 < x1 ≤ α1, 0 < x2 < α2, . . . , 0 <
xn−1 < αn−1}, where αl = min{a(i)
l , i = 1, 2, . . . , m}, l = 1, 2, . . . , n − 1
(by Theorem 11.2 and its proof).
(ii) If b := (b1, b2, . . . , bn−1) ∈ �m
i=1 ΩW
1ai, then the (n − 1)st-order polynomial
with coefficients (1, b1, b2, . . . , bn−1) is in Hn−1 (by Proposition 11.3).
(iii) If b := (b1, b2, . . . , bn−1) ∈ �m
i=1 ΩW
1ai, then for i = 1, 2, . . . , m, the polyno-
mials with coefficients (a(i)
1
− b1, a(i)
2
− b2, . . . , a(i)
n−1 − bn−1, a(i)
n ), respec-
tively, are in Hn−1 ∪ Hn−2 (by Theorem 11.2 and its proof).

The three points above are very useful in checking if �m
i=1 ΩW
1ai is empty
or not, and in effectively finding the elements of �m
i=1 ΩW
1ai.
By the results presented in the previous section, we propose the following
design procedure.
Step 1. Test the robust stability of the convex hull of F, i.e., F. If F is
robustly stable, then go to Step 2; otherwise, print “there does not exist such
a b(s)” (by Definition 11.1 and Definition 11.2).
Step 2. Let αl = min{a(i)
l , i = 1, 2, . . . , m}, l = 1, 2, . . . , n − 1. Grid the
hyperrectangle

D := {(x1, x2, . . . , xn−1) | 0 < xl < αl, l = 1, 2, . . . , n − 1}

according to the precision required (by Theorem 11.2 and its proof).
Step 3. Take b := (b1, b2, . . . , bn−1) at each gridding point. Test whether
b belongs to �m
i=1 ΩW
1ai by the following steps:

(i) Test if the (n−1)st-order polynomial with coefficients (1, b1, b2, . . . , bn−1)
belongs to Hn−1 (by Proposition 11.3).

(ii) For i = 1, 2, . . . , m, test if the polynomial with coefficients (a(i)
1 −b1, a(i)
2 −
b2, . . . , a(i)
n−1 − bn−1, a(i)
n ) belongs to Hn−1 ∪ Hn−2, respectively (by The-
orem 11.2 and its proof).
(iii) Test if b belongs to ΩW
1ai, i = 1, 2, . . . , m.

If all three points above are satisfied, go to the next step; otherwise, move
to the next gridding point and test the three points again (If all gridding points
have been tested, then print “there does not exist such a b in �m
i=1 ΩW
1ai with
the given precision”).
Step 4. Take a sufficiently small ε > 0 such that

(ε, 1, b1, b2, . . . , bn−1) ∈

m
�

i=1
Ωai.

Hence, the nth-order polynomial with coefficients (ε, 1, b1, b2, . . . , bn−1) satis-
fies the design requirement (by Theorem 11.4).
In the next two sections, we will show that for the low-order stable inter-
val polynomial family (n ≤ 4) or arbitrary order stable convex combination,
existence of the solution to the design problem is always guaranteed. Given



---


11 Design of Robust Strictly Positive Real Transfer Functions
309

adequate precision, our method will surely find a polynomial that satisfies the
design requirement. As shown by numerous examples below, our method is
also effective for higher-order polynomial families.

Example 11.1. Suppose that F = {a1(s) = s4 + 11s3 + 56s2 + 88s + 1, a2(s) =
s4 + 11s3 + 56s2 + 88s + 50, a3(s) = s4 + 89s3 + 56s2 + 88s + 1, a4(s) =
s4 + 89s3 + 56s2 + 88s + 50}. It is easy to see that the convex hull F of F is
robustly stable [30]. Using our method, it is easy to get b(s) = s3 + 3.3s2 +
2.24s + 1.76 ∈ �4
i=1 ΩW
1ai (Note also that, in this example, b(s) is not unique.
Using our method, we can get all such b(s)’s with given precision. This is also
true for the examples below.) Thus, let c(s) := εs4 + b(s), ε > 0, ε sufficiently
small, e.g., take ε ≤ 0.3 (ε is determined by Theorem 11.4), then the design
requirement has been met.
2

In this example, if we take F = {a1(s) = s4 + 11s3 + 56s2 + 88s + 50,
a2(s) = s4 + 89s3 + 56s2 + 88s + 50}, then it is just the counterexample given
in [12]. It can be verified that the sufficient conditions presented in [5, 18] are
not satisfied. But we can use the methods in [26, 27, 35] to do SPR synthesis.
When F is enlarged to be the set of four polynomials as in this example, the
methods in [26, 27, 35] do not work either. Using our method, it is easy to get
the design done.
In what follows, we will provide some more examples for higher-order poly-
nomial families.

Example 11.2. Suppose that F = {a1(s) = s6 + 3.5s5 + 26.5s4 + 60.5s3 +
61s2 + 27.5s + 4.5, a2(s) = s6 + 8.5s5 + 33.5s4 + 59.5s3 + 59s2 + 32.5s + 7.5,
a3(s) = s6 + 8.5s5 + 26.5s4 + 59.5s3 + 61s2 + 32.5s + 4.5, a4(s) = s6 + 3.5s5 +
33.5s4 + 60.5s3 + 59s2 + 27.5s + 7.5}. It is easy to see that the convex hull F
of F is robustly stable [30]. Using our method, it is easy to get b(s) = s5 +
3.15s4 +13s3 +19.83s2 +14.75s+5.5 ∈ �4
i=1 ΩW
1ai. Thus, let c(s) := εs6 +b(s),
ε > 0, ε sufficiently small, e.g., take ε ≤ 0.003, then the design requirement
has been met.
2

Example 11.3. Suppose that F = {a1(s) = s6 + 12s5 + 70s4 + 300s3 + 500s2 +
600s + 300, a2(s) = s6 + 14s5 + 70s4 + 240s3 + 500s2 + 700s + 300, a3(s) =
s6 + 12s5 + 80s4 + 300s3 + 450s2 + 600s + 400, a4(s) = s6 + 14s5 + 80s4 +
240s3 + 500s2 + 700s + 400}. It is easy to see that the convex hull F of F
is robustly stable [30]. Using our method, it is easy to get b(s) = s5 + 6s4 +
35s3 + 80s2 + 120s + 120 ∈ �4
i=1 ΩW
1ai. Thus, let c(s) := εs6 + b(s), ε > 0, ε
sufficiently small, e.g., take ε ≤ 0.03, then the design requirement has been
met.
2

Example 11.4. Suppose that F = {a1(s) = s7 +9s6 +31s5 +71.5s4 +111.5s3 +
109s2+76s+12.5, a2(s) = s7+9.5s6+31s5+71s4+111.5s3+109.5s2+76s+12,
a3(s) = s7 + 9s6 + 31.5s5 + 71.5s4 + 111s3 + 109s2 + 76.5s + 12.5, a4(s) =
s7 +9.5s6 +31.5s5 +71s4 +111s3 +109.5s2 +76.5s+12}. It is easy to see that



---


310
W. Yu and L. Wang

the convex hull F of F is robustly stable [30]. Using our method, it is easy to
get b(s) = s6 + 7.2s5 + 18.6s4 + 42.6s3 + 44.4s2 + 43.6s + 15.2 ∈ �4
i=1 ΩW
1ai.
Then let c(s) := εs7 + b(s), where ε > 0 is sufficiently small, e.g., let ε ≤ 0.1,
it is easy to check that the design requirement has been met.
2

The three examples above are taken from [9], where only Hurwitz stability
was discussed. Robust SPR synthesis was not discussed there.

Example 11.5. Let F = {a1(s) = s9 + 11s8 + 52s7 + 145s6 + 266s5 + 331s4 +
280s3 + 155s2 + 49s + 6, a2(s) = s9 + 11s8 + 52s7 + 146s6 + 265.5s5 + 332s4 +
278.5s3 + 151s2 + 48s + 2}. It can be verified that a2(s) − a1(s) = s6 −
0.5s5 + s4 − 1.5s3 − 4s2 − s − 4 satisfies the extended alternating Hurwitz
minor condition [10, 37], namely, it is a convex direction for Hurwitz stability
[10, 37]. Moreover, it is easy to see that a1(s) and a2(s) are both Hurwitz
stable polynomials. Thus, the convex hull F of F is robustly stable [10, 37].
Using our method, it is easy to get b(s) = s8+8.8s7+41.6s6+87s5+159.3s4+
132.4s3 + 111.4s2 + 30.2s + 9.6 ∈ ΩW
1a1 ∩ ΩW
1a2. Thus, let c(s) := εs9 + b(s),
ε > 0, ε sufficiently small, e.g., take ε ≤ 0.07, then the design requirement has
been met.
2

Note that our design method is also effective when dealing with discrete
time systems. Note also that, in Examples 11.1–11.5, b(s) is not unique. Using
our method, we can get all such b(s)s with given precision.
It should be pointed out that there is hardly any example with order higher
than 4 in the literature. In 1998, a sixth-order example of interval family was
given in [32] as follows. Unfortunately, that example is incorrect.

Example 11.6. Suppose that F = {a1(s) = s6 + 0.8s5 + 58.06s4 + 50.9s3 +
1028.5s2 +163.82s+1042.5, a2(s) = s6 +1.5s5 +58.06s4 +28.3s3 +1028.5s2 +
376.36s + 1042.5, a3(s) = s6 + 0.8s5 + 68.62s4 + 50.9s3 + 755.47s2 + 163.82s +
3286.7, a4(s) = s6 + 1.5s5 + 68.62s4 + 28.3s3 + 755.47s2 + 376.36s + 3286.7}.

Find a polynomial b(s), such that pi(s) := b(s)

ai(s) ∈ SPR, i = 1, 2, 3, 4.

By Definitions 11.1 and 11.2 and Proposition 11.3, a prerequisite of the
robust SPR design problem is that the convex hull F of F is robustly stable.
But it is easy to check that F is not robustly stable. In fact, (1.0446±5.8969i)
are roots of a1(s) with positive real part; (1.037 ± 4.9835i) are roots of a2(s)
with positive real part; (0.03291±7.5026i) and (0.68089±2.4933i) are roots of
a3(s) with positive real part; (0.87123±2.867i) are roots of a4(s) with positive
real part. Thus, it does not make sense to consider robust SPR design in this
case.
2

11.6 Applications to Robust SPR Synthesis for
Low-order Systems

In this section, it is shown that the derived conditions presented in the pre-
vious sections are necessary and sufficient for robust SPR design of low-order



---


11 Design of Robust Strictly Positive Real Transfer Functions
311

(n ≤ 4) polynomial segment or interval polynomials. For low-order (n ≤ 4)
robustly stable polynomial segments and interval polynomial families, it is
verified that there always exists a fixed polynomial such that their ratio is
SPR-invariant. A rigorous proof is given for Anderson’s claim [5, 12] on SPR
synthesis of the fourth-order stable interval polynomials. Moreover, the close
relationship between SPR synthesis for low-order polynomial segment and
SPR synthesis for low-order interval polynomials is also discussed.
Denote that F = {ai(s) = sn+�n
l=1 a(i)
l sn−l, i = 1, 2} as the two endpoint
polynomials of a polynomial segment F (convex combination), it is easy to
prove the following lemma.

Lemma 11.2 ([5]). If F = {ai(s) = sn + �n
l=1 a(i)
l sn−l, i = 1, 2} is the
set of the two endpoint polynomials of a segment of polynomials F (convex
combination), then there exists a fixed polynomial b(s) such that ∀a(s) ∈ F,
b(s)
a(s) is strictly positive real, if and only if b(s)

ai(s), i = 1, 2, are strictly positive

real.
2

Consider an interval polynomial family

K = {a(s) = sn +

n
�

i=1
aisn−i,
ai ∈ [a−
i , a+
i ],
i = 1, 2, . . . , n}.

Denote
a1(s) = sn + · · · + a+
n−3s3 + a+
n−2s2 + a−
n−1s + a−
n ,

a2(s) = sn + · · · + a−
n−3s3 + a−
n−2s2 + a+
n−1s + a+
n ,

a3(s) = sn + · · · + a+
n−3s3 + a−
n−2s2 + a−
n−1s + a+
n ,

a4(s) = sn + · · · + a−
n−3s3 + a+
n−2s2 + a+
n−1s + a−
n ,

and F = {ai(s) = sn + �n
l=1 a(i)
l sn−l, i = 1, 2, 3, 4} as the set of the four
Kharitonov vertex polynomials of the interval polynomial family K [30].

Lemma 11.3 ([30]). If F = {ai(s) = sn + �n
l=1 a(i)
l sn−l, i = 1, 2, 3, 4} is
the set of the four Kharitonov vertex polynomials of the interval polynomial
family K, then K is robustly stable if and only if ai(s) ∈ Hn, i = 1, 2, 3, 4. 2

The following result was proved by Dasgupta and Bhagwat [18].

Lemma 11.4 ([18]). If F = {ai(s) = sn + �n
l=1 a(i)
l sn−l, i = 1, 2, 3, 4} is
the set of the four Kharitonov vertex polynomials of the interval polynomial

family K, then there exists a fixed polynomial b(s) such that ∀a(s) ∈ K, b(s)

a(s)

is strictly positive real, if and only if b(s)

ai(s), i = 1, 2, 3, 4, are strictly positive

real.
2



---


312
W. Yu and L. Wang

11.6.1 The Third-order SPR Synthesis

First, for a low-order (n ≤ 3) stable convex combination of polynomials, we
have the following lemmas.

Lemma 11.5. Let a(s) = s3 + a1s2 + a2s + a3 ∈ H3. Then the following
quadratic curve

a2
2x2 + 2(2a3 − a1a2)xy + a2
1y2 − 2a2a3x − 2a1a3y + a2
3 = 0

is an ellipse lying in the first quadrant of the x-y plane. Moreover, this elliptic

curve is tangent to lines x = 0, y = 0, x = a1, and y = a2 at
�
0, a3

a1

�
,
�a3

a2
, 0
�
,
�
a1, a2 − a3

a1

�
, and
�
a1 − a3

a2
, a2

�
, respectively.

Proof. Since a(s) = s3 + a1s2 + a2s + a3 ∈ H3, it is straightforward to verify
the above conclusions.
2

Lemma 11.6. Assume that a(s) = s3 + a1s2 + a2s + a3 ∈ H3. Let c(s) =

s2 + xs + y, (x, y) ∈ R2. Then ∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0 if and only if

(x,y) ∈ Ω

= {(x, y)
�� a2
2x2 + 2(2a3 − a1a2)xy + a2
1y2 − 2a2a3x − 2a1a3y + a2
3 < 0}
∪ {(x, y)|x ≤ a1, a2x − a1y − a3 ≥ 0, y > 0}.

Proof. Since a(s) = s3 + a1s2 + a2s + a3 ∈ H3 and c(s) = s2 + xs + y,
(x, y) ∈ R2, for all ω ∈ R,

Re
� c(jω)

a(jω)

�
> 0

⇔ Re
� c(jω)

a(jω)

�
=
1

|a(jω)|2 [(a1 − x)ω4 + (a2x − a1y − a3)ω2 + a3y] > 0

⇔ (i) a1 − x > 0, a3y > 0, [a2x − a1y − a3]2 − 4(a1 − x)a3y < 0, or (ii)
a1 − x ≥ 0, a2x − a1y − a3 ≥ 0, y > 0
⇔ (x, y) ∈ Ω (see Lemma 11.5).
2

Lemma 11.6 is consistent with Corollary 11.1.
Denote

Ωa
e := {(x, y)
�� a2
2x2 + 2(2a3 − a1a2)xy + a2
1y2 − 2a2a3x − 2a1a3y + a2
3 < 0},

Ωa
t :=
�
(x, y)
�� x ≤ a1, a2x − a1y − a3 ≥ 0, 0 < y ≤ a2 − a3

a1

�
,

Ωb
e := {(x, y)
�� b2
2x2 + 2(2b3 − b1b2)xy + b2
1y2 − 2b2b3x − 2b1b3y + b2
3 < 0},

Ωb
t :=
�
(x, y)
�� x ≤ b1, b2x − b1y − b3 ≥ 0, 0 < y ≤ b2 − b3

b1

�
.



---


11 Design of Robust Strictly Positive Real Transfer Functions
313

Lemma 11.7. Let a(s) = s3 + a1s2 + a2s + a3 ∈ H3 and b(s) = s3 + b1s2 +
b2s+b3 ∈ H3. Then Ωa
t ∩Ωb
t ̸= φ ⇒ Ωa
e ∩Ωb
e ̸= φ; Ωa
t ∩Ωb
e ̸= φ ⇒ Ωa
e ∩Ωb
e ̸= φ;
Ωa
e ∩ Ωb
t ̸= φ ⇒ Ωa
e ∩ Ωb
e ̸= φ.

Proof. Without loss of generality, let b1 ≥ a1.

If Ωa
t ∩ Ωb
t ̸= φ, then b3

b2
≤ a1. When b3

b2
≥ a3

a2
, the open straight line

segment B1B2 linking the points B1

�b3

b2
, 0
�
and B2

�
0, b3

b1

�
must intersect

with Ωa
e , since B1B2 ⊂ Ωb
e (see Lemma 11.5). We conclude that Ωa
e ∩ Ωb
e ̸=

φ. When b3

b2
≤ a3

a2
, the open straight line segment B1B′
2 linking the points

B1

�b3

b2
, 0
�
and B′
2

�
b1, b2 − b3

b1

�
must intersect with Ωa
e , since B1B′
2 ⊂ Ωb
e

(see Lemma 11.5). We conclude that Ωa
e ∩ Ωb
e ̸= φ.
If Ωa
t ∩ Ωb
e ̸= φ, by the definitions of Ωa
t and Ωb
e and the propositions of
Ωa
e and Ωb
e (see Lemma 11.5), the open straight line segment A1A2 linking

the points A1

�a3

a2
, 0
�
and A2

�
a1, a2 − a3

a1

�
must intersect with Ωb
e, since

A1A2 ⊂ Ωa
e . We conclude that Ωa
e ∩ Ωb
e ̸= φ. Similarly, we can prove that
Ωa
e ∩ Ωb
t ̸= φ ⇒ Ωa
e ∩ Ωb
e ̸= φ.
2

Lemma 11.8. Assume that a(s) = s3 + a1s2 + a2s + a3 ∈ H3 and b(s) =

s3+b1s2+b2s+b3 ∈ H3. Let c(s) = s2+xs+y. Then ∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0

and Re
�c(jω)

b(jω)

�
> 0 if and only if Ωa
e ∩ Ωb
e ̸= φ.

Proof. Denote Ωa := Ωa
e ∪ Ωa
t and Ωb := Ωb
e ∪ Ωb
t . Since a(s) = s3 + a1s2 +
a2s + a3 ∈ H3, b(s) = s3 + b1s2 + b2s + b3 ∈ H3, and c(s) = s2 + xs + y, for
all ω ∈ R,

Re
� c(jω)

a(jω)

�
> 0 and Re
�c(jω)

b(jω)

�
> 0

⇔ Ωa ∩ Ωb ̸= φ (see Lemma 11.6)
⇔ Ωa ∩ Ωb = (Ωa
e ∪ Ωa
t ) ∩ (Ωb
e ∪ Ωb
t ) ̸= φ
⇔ (Ωa
e ∪Ωa
t )∩(Ωb
e∪Ωb
t ) = (Ωa
e ∩Ωb
e)∪(Ωa
t ∩Ωb
e)∪(Ωa
e ∩Ωb
t )∪(Ωa
t ∪Ωb
t ) ̸= φ
⇔ Ωa
e ∩ Ωb
e ̸= φ (see Lemma 11.7).
2

Lemma 11.9. If a(s) = s3+a1s2+a2s+a3 ∈ H3, b(s) = s3+b1s2+b2s+b3 ∈

H3, c(s) = s2 + xs + y, ∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0 and Re
�c(jω)

b(jω)

�
> 0, let

˜c(s) := c(s) + r · a(s),
r > 0,
r small enough, or

˜c(s) := c(s) + r · b(s),
r > 0,
r small enough.



---


314
W. Yu and L. Wang

Then both ˜c(s)

a(s) and ˜c(s)

b(s) are SPR.

Proof. See the proof of Theorem 11.4.

Lemma 11.10. Let a(s) = s3 + a1s2 + a2s + a3 ∈ H3 and b(s) = s3 + b1s2 +
b2s + b3 ∈ H3. Then Ωa
e ∩ Ωb
e ̸= φ if and only if λb(s) + (1 − λ)a(s) ∈ H3, λ ∈
[0, 1].

Proof. Necessity. If Ωa
e ∩ Ωb
e ̸= φ, by Lemma 11.8, there exists a polynomial

c(s) = s2 +xs+y such that ∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0 and Re
�c(jω)

b(jω)

�
> 0. By

Lemma 11.9, we can obtain a polynomial ˜c(s) such that both ˜c(s)

a(s) and ˜c(s)

b(s)

are SPR. It is easy to verify that λ ∈ [0, 1],
˜c(s)

λb(s) + (1 − λ)a(s) is also SPR.

From the Proposition 11.3, we can conclude that λb(s) + (1 − λ)a(s) ∈ H3,
λ ∈ [0, 1].
Sufficiency. ∀λ ∈ [0, 1], λb(s)+(1−λ)a(s) ∈ H3, this implies ai > 0, bi > 0,
i = 1, 2, 3, and for all λ ∈ [0, 1]

[(b1−a1)(b2−a2)]λ2+[a1(b2−a2)+a2(b1−a1)−(b3−a3)]λ+[a1a2−a3] > 0. (11.2)

Assume that Ωa
e ∩ Ωb
e = φ. Without loss of generality, let b1 > b3

b2
> a1 >

a3
a2
, b2 > b3

b1
> a2 > a3

a1
. Therefore, ∃u ∈ [a1, b1], v ∈ [a2, b2] such that the

following straight line l
l: x

u + y

v = 1

is tangent to Ωa
e and Ωb
e simultaneously.
Since l is tangent to Ωa
e , consider the following equations

� x

u + y

v = 1,

a2
2x2 + 2(2a3 − a1a2)xy + a2
1y2 − 2a2a3x − 2a1a3y + a2
3 = 0.
(11.3)

Notice that the Hurwitzness of the polynomial a(s), via a lengthy but straight-
forward computation, can be verified so that the following equation holds:

uv − a2u + a3 − a1v = 0.
(11.4)

Since l is tangent to Ωb
e, for the same reasons, we have

uv − b2u + b3 − b1v = 0.
(11.5)

Combining (11.4) and (11.5), we take u1 = u − a1, v1 = v − a2, and obtain



---


11 Design of Robust Strictly Positive Real Transfer Functions
315
�
u1v1 = a1a2 − a3,
u1v1 + [a2 − b2]u1 + [a1 − b1]v1 + [a1a2 − a1b2 − a2b1 + b3] = 0,
(11.6)

which yields

(b2−a2)
u2
1

(b1−a1)+[a1(b2−a2)+a2(b1−a1)−(b3−a3)]
u1

(b1−a1)+[a1a2−a3] = 0.

Let ˜λ =
u1

(b1 − a1). Obviously, ˜λ ∈ [0, 1]. It follows that

[(b1 −a1)(b2 −a2)]˜λ2+[a1(b2 −a2)+a2(b1 −a1)−(b3 −a3)]˜λ+[a1a2 −a3] = 0.
(11.7)
This equation contradicts (11.2), which completes the proof.

Then we can obtain the following theorem.

Theorem 11.6. Let a(s) = s3 + a1s2 + a2s + a3 ∈ H3 and b(s) = s3 + b1s2 +
b2s + b3 ∈ H3. A necessary and sufficient condition for the existence of c(s)
such that both c(s)/a(s) and c(s)/b(s) are SPR is

λb(s) + (1 − λ)a(s) ∈ H3, λ ∈ [0, 1].

Proof. Combining Lemmas 11.5–11.10, one can easily complete the proof of
the theorem.
2

The cases of n < 3 are trivial. The conditions of Lemma 11.8 can easily
be checked by plotting of Ωa
e and Ωb
e in the x-y plane with a computer.
Given an interval stable polynomial of nth degree, n ≤ 3, using the above
method, one can easily find a fixed polynomial which SPR stabilizes the whole
interval polynomials. In fact, we have the following theorem.

Theorem 11.7. If

F = {ai(s) = sn +

n
�

l=1
a(i)
l sn−l,
i = 1, 2, 3, 4}

is the set of the four Kharitonov vertex polynomials of a low-order (n ≤ 3)
stable interval polynomial family, then we have �4
i=1 ΩW
1ai ̸= φ.

Proof. The statement is obviously true for the cases when n = 1 or n = 2.
We will prove it for the case when n = 3.
Suppose that F is the set of the four Kharitonov vertex polynomials of
the 3rd-order interval polynomial family s3 + αs2 + βs + γ, α ∈ [a1, a1],
β ∈ [a2, a2], γ ∈ [a3, a3], and F ⊂ H3. Obviously, we have a1a2 − a3 > 0. Now
take x, y in such a way that y > 0 is sufficiently small, 0 < x < a1, and x is
sufficiently close to a1, such that a2x − a3 − a1y > 0. It is easy to verify that
(x, y) ∈ �4
i=1 ΩW
1ai. This completes the proof.
2



---


316
W. Yu and L. Wang

11.6.2 The Fourth-order SPR Synthesis

For a fourth-order stable interval polynomial family, or stable convex combi-
nation of two polynomials, does there exist a polynomial such that their ratios
are SPR-invariant? This section gives this problem a positive answer.
Consider the fourth-order interval polynomials given by

K = {a(s) = s4 + a1s3 + a2s2 + a3s + a4, ai ∈ [a−
i , a+
i ], i = 1, 2, 3, 4}.

Denote
a1(s) = s4 + a+
1 s3 + a+
2 s2 + a−
3 s + a−
4 ,

a2(s) = s4 + a−
1 s3 + a−
2 s2 + a+
3 s + a+
4 ,

a3(s) = s4 + a+
1 s3 + a−
2 s2 + a−
3 s + a+
4 ,

a4(s) = s4 + a−
1 s3 + a+
2 s2 + a+
3 s + a−
4 ,

as the four Kharitonov vertex polynomials of K [30].

Lemma 11.11. Suppose that a(s) = s4 + a1s3 + a2s2 + a3s + a4 ∈ H4. Then
the following quadratic curve is an ellipse in the first quadrant of the x-y
plane:
(a2
2 − 4a4)x2 + 2(2a3 − a1a2)xy + a2
1y2

−2(a2a3 − 2a1a4)x − 2a1a3y + a2
3 = 0

and this ellipse is tangent to the y axis at (0, a3

a1
), tangent to the lines x =

a1 and a3y − a4x = 0 at
�
a1, a2 − a3

a1

�
and
�
a2
3

a2a3 − a1a4
,
a3a4

a2a3 − a1a4

�
,

respectively.

Proof. Since a(s) is Hurwitz stable, Lemma 11.11 is proved by a direct calcu-
lation.
2

Let a(s) = s4 + a1s3 + a2s2 + a3s + a4 ∈ H4. For notational simplicity,
denote

Ωa
e := {(x, y)| (a2
2 − 4a4)x2 + 2(2a3 − a1a2)xy + a2
1y2

−2(a2a3 − 2a1a4)x − 2a1a3y + a2
3 < 0}
Ωa
t := {(x, y)| a1 − x ≥ 0, a2x − a1y − a3 ≥ 0,
a3y − a4x ≥ 0}
Ωa := Ωa
e ∪ Ωa
t .

Apparently, Ωa is a bounded convex set in the x-y plane.

Lemma 11.12. Suppose that a(s) = s4 + a1s3 + a2s2 + a3s + a4 ∈ H4 and
(x, y) ∈ Ωa. Let c(s) := s3 + xs2 + ys + ε, where ε is positive and sufficiently

small, then ∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0, namely, (x, y, ε) ∈ ΩW
1a.



---


11 Design of Robust Strictly Positive Real Transfer Functions
317

Proof. Suppose that (x, y) ∈ Ωa. Let c(s) := s3 + xs2 + ys + ε, where ε > 0
and ε is sufficiently small.
∀ω ∈ R, consider

Re
� c(jω)

a(jω)

�
=
1

|a(jω)|2 [(a1 − x)ω6

+ (a2x − a1y − a3)ω4 + (a3y − a4x)ω2

+ ε(ω4 − a2ω2 + a4)].

In order to prove that ∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0, let t = ω2. We only need

to prove that, for any ε > 0, ε sufficiently small,

f(t) := t[(a1 − x)t2 + (a2x − a1y − a3)t + (a3y − a4x)]
+ε(t2 − a2t + a4) > 0, ∀t ∈ [0, +∞).

Since (x, y) ∈ Ωa, by definition of Ωa and Lemma 11.11, (x, y) satisfies
a1 − x > 0, a3y − a4x > 0, and

[a2x − a1y − a3]2 − 4(a1 − x)(a3y − a4x) < 0,

or
a1 − x ≥ 0,
a2x − a1y − a3 ≥ 0, a3y − a4x ≥ 0.

Since a(s) ∈ H4, a1 − x, a2x − a1y − a3 and a3y − a4x cannot be 0 simulta-
neously. Thus, ∀t ∈ (0, +∞)

(a1 − x)t2 + (a2x − a1y − a3)t + (a3y − a4x) > 0.

On the other hand, we have f(0) > 0, and for any ε > 0, if t is a sufficiently
large or a sufficiently small positive number, we have f(t) > 0. Namely, there
exist 0 < t1 < t2 such that, for all ε > 0, t ∈ [0, t1] ∪ [t2, +∞), f(t) > 0.
Denote

M =
inf
t∈[t1,t2] t[(a1 − x)t2 + (a2x − a1y − a3)t + (a3y − a4x)],

N =
sup
t∈[t1,t2]
|t2 − a2t + a4|.

Then M > 0 and N > 0. Choosing 0 < ε < M

N , by a direct calculation, we
have

f(t) = t[(a1 − x)t2 + (a2x − a1y − a3)t + (a3y − a4x)]

+ ε(t2 − a2t + a4) > 0,
∀t ∈ [0, +∞).

Namely

∀ω ∈ R,
Re
� b(jω)

a(jω)

�
> 0.

This completes the proof.
2



---


318
W. Yu and L. Wang

Lemma 11.13. Suppose that a(s) = s4 + a1s3 + a2s2 + a3s + a4 ∈ H4,
b(s) = s4 + b1s3 + b2s2 + b3s + a4 ∈ H4, if λb(s) + (1 − λ)a(s) ∈ H4, λ ∈ [0, 1],
then Ωa
e
� Ωb
e ̸= φ.

Proof. If ∀λ ∈ [0, 1], λb(s) + (1 − λ)a(s) ∈ H4, by Lemma 11.11, for any
λ ∈ [0, 1],

Ωaλ
e
:= {(x, y)|(a2
λ2 − 4aλ4)x2 + 2(2aλ3 − aλ1aλ2)xy + a2
λ1y2

− 2(aλ2aλ3 − 2aλ1aλ4)x − 2aλ1aλ3y + a2
λ3 < 0}

is also an elliptic region in the first quadrant of the x-y plane, where aλi :=
ai + λ(bi − ai), i = 1, 2, 3, 4. Apparently, when λ changes continuously from 0
to 1, Ωaλ
e
will change continuously from Ωa
e to Ωb
e.
Now assume Ωa
e ∩ Ωb
e = φ, by Lemma 11.11 (without loss of generality,

suppose that b3/b1 > a3/a1), ∃v ∈
�a3

a1
, b3

b1

�
and u ̸= 0, such that the following

line l
l: x

u + y

v = 1

is tangent to Ωa
e and Ωb
e simultaneously.
Since l is tangent to Ωa
e , consider
⎧
⎪
⎨

⎪
⎩

x
u + y

v = 1,

(a2
2 − 4a4)x2 + 2(2a3 − a1a2)xy + a2
1y2

−2(a2a3 − 2a1a4)x − 2a1a3y + a2
3 = 0.

(11.8)

Since a(s) is Hurwitz stable and u ̸= 0, by a direct calculation, we know that
the necessary and sufficient condition for l being tangent to Ωa
e is

uv2 − a1v2 − a2uv + a3v + a4u = 0.
(11.9)

Since l is tangent to Ωb
e, for the same reason, we have:

uv2 − b1v2 − b2uv + b3v + b4u = 0.
(11.10)

From (11.9) and (11.10), we obviously have ∀λ ∈ [0, 1],

uv2 − aλ1v2 − aλ2uv + aλ3v + aλ4u = 0.
(11.11)

Equation (11.11) shows that l is also tangent to Ωaλ
e
(∀λ ∈ [0, 1]), but l
separates Ωa
e and Ωb
e, and when λ changes continuously from 0 to 1, Ωaλ
e
will change continuously from Ωa
e to Ωb
e, which is obviously impossible. This
completes the proof.
2



---


11 Design of Robust Strictly Positive Real Transfer Functions
319

Lemma 11.14. If F = {ai(s), i = 1, 2, 3, 4} is the set of the four Kharitonov
vertex polynomials of a fourth-order stable interval polynomial family, then
Ωa2 ⊂ Ωa4 and Ωa3 ⊂ Ωa1.

Proof. By the definition of Ωa, it is easy to see that

Ωa1 ={(x, y)|(a+
1 − x)t2 + (a+
2 x − a+
1 y − a−
3 )t + (a−
3 y − a−
4 x) > 0, ∀t ∈ [0, ∞)},

Ωa2 ={(x, y)|(a−
1 − x)t2 + (a−
2 x − a−
1 y − a+
3 )t + (a+
3 y − a+
4 x) > 0, ∀t ∈ [0, ∞)},

Ωa3 ={(x, y)|(a+
1 − x)t2 + (a−
2 x − a+
1 y − a−
3 )t + (a−
3 y − a+
4 x) > 0, ∀t ∈ [0, ∞)},

Ωa4 ={(x, y)|(a−
1 − x)t2 + (a+
2 x − a−
1 y − a+
3 )t + (a+
3 y − a−
4 x) > 0, ∀t ∈ [0, ∞)}.

Obviously, we have Ωa2 ⊂ Ωa4 and Ωa3 ⊂ Ωa1. This completes the proof. 2

Lemma 11.15. If F = {ai(s), i = 1, 2, 3, 4} is the set of the four Kharitonov
vertex polynomials of a fourth-order stable interval polynomial family, then
�4
i=1 Ωai ̸= φ.
2

Lemma 11.15 plays an important role in proving Anderson’s claim on
robust SPR synthesis for the fourth-order stable interval polynomial family.
For a complete understanding of it, we give three different proofs in the sequel.

Proof. Method 1. By Lemma 11.14, we only need to prove that Ωa2 ∩Ωa3 ̸= φ,
By Lemma 11.13, we know that Ωa2
e
∩ Ωa3
e
̸= φ, but Ωa2 = Ωa2
e
∪ Ωa2
t
and
Ωa3 = Ωa3
e ∪ Ωa3
t . Thus, Ωa2 ∩ Ωa3 ̸= φ. This completes the proof.
2

Proof. Method 2. Since F is the set of the four Kharitonov vertex polyno-
mials of a fourth-order stable interval polynomial family, by Lemma 11.11,

in the x-y plane, Ωa2
e
and Ωa4
e
are both tangent to x = 0 at
�
0, a+
3

a−
1

�
(de-

note this tangent point as A24); Ωa1
e
and Ωa3
e
are both tangent to x = 0

at
�
0, a−
3

a+
1

�
(denote this tangent point as A13). Denote the tangent point of

Ωa2
e
(Ωa4
e ) and x = a−
1 as A2(a−
1 , a−
2 − a+
3 /a−
1 ) (A4(a−
1 , a+
2 − a+
3 /a−
1 )); and
denote the tangent point of Ωa1
e
( Ωa3
e
) and x = a+
1 as A1(a+
1 , a+
2 − a−
3 /a+
1 )
(A3(a+
1 , a−
2 − a−
3 /a+
1 )). Furthermore, denote the intersection points of x = a−
1

and the straight lines a+
3 y − a+
4 x = 0, a+
3 y − a−
4 x = 0 as B2

�
a−
1 , a−
1 a+
4

a+
3

�
,

B4

�
a−
1 , a−
1 a−
4

a+
3

�
, respectively; and denote the intersection points of x = a+
1

and the straight lines a−
3 y − a−
4 x = 0, a−
3 y − a+
4 x = 0 as B1

�
a+
1 , a+
1 a−
4

a−
3

�
,

B3

�
a+
1 , a+
1 a+
4

a−
3

�
, respectively.

In what follows, [A, B] stands for the set of points in the line segment
connecting the point A and the point B, including the endpoints A and B,



---


320
W. Yu and L. Wang

(A, B] stands for the set of points in the line segment connecting the point A
and the point B, including the endpoint B, but not A. Then it is easy to see
that [A2, B2] ⊂ Ωa2, [A2, B2] ⊂ [A4, B4] ⊂ Ωa4, [A3, B3] ⊂ Ωa3, [A3, B3] ⊂
[A1, B1] ⊂ Ωa1, and (A24, A2] ⊂ Ωa2, (A24, A2] ⊂ Ωa4, (A13, A3] ⊂ Ωa3,
(A13, A3] ⊂ Ωa1.

Denote A⋆
3 as

�

a−
1 ,

�
a−
2

a+
1
− 2 a−
3

a+
1
2

�

a−
1 + a−
3

a+
1

�

. Then, A⋆
3 ∈ (A13, A3].

If a+
3

a−
1
= a−
3

a+
1
, i.e., a−
1 = a+
1 and a−
3 = a+
3 . Then, take δ > 0, δ sufficiently

small. By Lemma 11.11, it is easy to verify that
�
δ, a+
3

a−
1

�
∈ �4
i=1 Ωai
e . Thus,
�4
i=1 Ωai ̸= φ.

Now, suppose that a+
3

a−
1
> a−
3

a+
1
and

a−
2 − a+
3

a−
1
≥

�
a−
2

a+
1
− 2 a−
3

a+
1
2

�

a−
1 + a−
3

a+
1
.

It is easy to verify that
�
a−
2

a+
1
− 2 a−
3

a+
1
2

�

a−
1 + a−
3

a+
1
> a−
1 a+
4

a+
3
.

Thus, we have A⋆
3 ∈ [A2, B2]. Hence A⋆
3 ∈ [A2, B2] �(A13, A3]. Therefore
A⋆
3 ∈ �4
i=1 Ωai. Thus �4
i=1 Ωai ̸= φ.

Finally, with a+
3

a−
1
> a−
3

a+
1
, if

a−
2 − a+
3

a−
1
<

�
a−
2

a+
1
− 2 a−
3

a+
1
2

�

a−
1 + a−
3

a+
1
,

then it is easy to see that (A13, A3]∩(A24, A2] ̸= φ and (A13, A3]∩(A24, A2] ⊂
�4
i=1 Ωai. Thus, we also have �4
i=1 Ωai ̸= φ. This completes the proof.
2

Proof. Method 3. A13

�
0, a−
3

a+
1

�
, A24

�
0, a+
3

a−
1

�
, B2

�
a−
1 , a−
1 a+
4

a+
3

�
, and B3

�
a+
1 ,

a+
1 a+
4

a−
3

�
are defined identically as in the Method 2 above. (A, B) stands for

the set of points in the line segment connecting the point A and the point B,
but not including the endpoints A and B.

If a+
3

a−
1
= a−
3

a+
1
, i.e., a−
1 = a+
1 and a−
3 = a+
3 . Then, take δ > 0, δ sufficiently

small. By Lemma 11.11, it is easy to verify that
�
δ, a+
3

a−
1

�
∈ �4
i=1 Ωai
e . Thus,
�4
i=1 Ωai ̸= φ.



---


11 Design of Robust Strictly Positive Real Transfer Functions
321

Now, suppose that a+
3

a−
1
> a−
3

a+
1
. Then, it is easy to see that (A13, B3) ∩

(A24, B2) ̸= φ and (A13, B3) ∩ (A24, B2) ⊂ �4
i=1 Ωai. Thus, we also have
�4
i=1 Ωai ̸= φ. This completes the proof.
2

Lemma 11.16. If a(s) = s4 + a1s3 + a2s2 + a3s + a4 ∈ H4, b(s) = s3 + xs2 +

ys + z, and ∀ω ∈ R, Re
� b(jω)

a(jω)

�
> 0, take

˜b(s) := b(s) + rc(s),
r > 0,
r small enough,

where c(s) is an arbitrarily fixed fourth-order monic polynomial. Then
˜b(s)
a(s)
is SPR.

Proof. See the proof of Theorem 11.4.
2

Now we are in a position to establish the following theorem.

Theorem 11.8. If F = {ai(s), i = 1, 2} is the set of the two endpoint polyno-
mials of a fourth-order stable segment of polynomials (convex combination),

then there always exists a fixed polynomial b(s) such that b(s)

a1(s) and b(s)

a2(s)
are strictly positive real.

Proof. The theorem is proved by simply combining Lemmas 11.11–11.13 and
11.16.
2

Theorem 11.9. If F = {ai(s), i = 1, 2, 3, 4} is the set of the four Kharitonov
vertex polynomials of a fourth-order stable interval polynomial family K, then

there always exists a fixed polynomial b(s) such that ∀a(s) ∈ K, b(s)

a(s) is strictly

positive real.

Proof. The theorem is proved by simply combining Lemmas 11.11–11.12 and
Lemmas 11.15–11.16.
2

Note that in Theorem 11.8, b(s)

a1(s) and b(s)

a2(s) being strictly positive implies

∀λ ∈ [0, 1],
b(s)

λa1(s) + (1 − λ)a2(s) being strictly positive real (by Lemma 11.2);

similarly, in Theorem 11.9, ∀a(s) ∈ F, b(s)

a(s) being strictly positive real implies

∀a(s) ∈ K, b(s)

a(s) being strictly positive real (by Lemma 11.4).

Robust stability of a polynomial segment can be checked by many efficient
methods, e.g., eigenvalue method, root locus method, value set method [1, 9,



---


322
W. Yu and L. Wang

13]. Robust stability of K in Theorem 11.9 can be ascertained by checking
only two Kharitonov vertex polynomials [6].
From the proofs of Lemma 11.15, we can establish the relationship between
SPR synthesis for the fourth-order polynomial segments and SPR synthesis for
the fourth-order interval polynomials. In fact, it is easy to see that Theorem
11.8 implies Theorem 11.9. Similarly, Theorem 11.6 implies Theorem 11.7.
However, we do not know whether similar results is true for higher-order
(n ≥ 5) systems. This subject is currently under investigation.
By Theorems 11.8 and 11.9, for the low-order stable interval polynomial
family or low-order stable convex combination, existence of the solution to the
synthesis problem is always guaranteed. As shown by numerous examples, our
method is very effective.
Let us consider Example 11.1 again.

Example 11.7. Suppose that F = {a1(s) = s4 + 11s3 + 56s2 + 88s + 1, a2(s) =
s4+11s3+56s2+88s+50, a3(s) = s4+89s3+56s2+88s+1, a4(s) = s4+89s3+
56s2+88s+50}. It is easy to see that the convex hull F of F is robustly stable.
By our method as in the constructive proof of Theorem 11.9, it is easy to get
(11, 7.6657) ∈ �4
i=1 Ωai. Thus, choosing b(s) = s3 + 11s2 + 7.76657s + ε,
where ε is a sufficiently small positive number (ε is determined by Lemma
11.12, in this example, 0 < ε ≤ 3), and taking ε = 2, by Lemma 11.12,

∀ω ∈ R, Re
� b(jω)

ai(jω)

�
> 0, i = 1, 2, 3, 4. Finally, let ˜b(s) := b(s) + rs4, where

r > 0, r sufficiently small (r is determined by Lemma 11.16, in this example,

0 < r ≤ 0.5). It is easy to check that
˜b(s)
ai(s), i = 1, 2, 3, 4, are strictly positive

real (note that b(s) and ˜b(s) are not unique).
2

In what follows, we will provide some more examples for fourth-order in-
terval polynomial families.

Example 11.8. Suppose that a1(s) = s4+5s3+6s2+4s+0.5, a2(s) = s4+2s3+
6s2+6s+1, a3(s) = s4+5s3+6s2+4s+1, a4(s) = s4+2s3+6s2+6s+0.5 are
the four Kharitonov vertex polynomials of a fourth-order interval polynomial
set K. It is easy to check using Kharitonov’s Theorem (Lemma 11.3) that K is
robustly stable. By our method as in the constructive proof of Theorem 11.9,
it is easy to get (2, 2.56) ∈ �4
i=1 Ωai. Thus, choosing b(s) = s3+2s2+2.56s+ε,
where ε is a sufficiently small positive number (in this example, 0 < ε ≤ 1),

and taking ε = 0.5, by Lemma 11.12, ∀ω ∈ R, Re
� b(jω)

ai(jω)

�
> 0, i = 1, 2, 3, 4.

Finally, let ˜b(s) := b(s)+rs4, where r > 0, r sufficiently small (in this example,

0 < r ≤ 0.5). It is easy to check that
˜b(s)
ai(s), i = 1, 2, 3, 4, are strictly positive

real.
2



---


11 Design of Robust Strictly Positive Real Transfer Functions
323

Example 11.9. Suppose that a1(s) = s4 + 2.5s3 + 6s2 + 4s + 0.5, a2(s) =
s4 + 2s3 + 5s2 + 6s + 5, a3(s) = s4 + 2.5s3 + 5s2 + 4s + 5, a4(s) = s4 + 2s3 +
6s2 + 6s + 0.5 are the four Kharitonov vertex polynomials of a fourth-order
interval polynomial set K, it is easy to check using Kharitonov’s Theorem
(Lemma 11.3) that K is robustly stable. By our method as in the constructive
proof of Theorem 11.9, it is easy to get (1.1475, 2.4262) ∈ �4
i=1 Ωai. Thus,
choosing b(s) = s3 + 1.1475s2 + 2.4262s + ε, where ε is a sufficiently small
positive number (in this example, 0 < ε ≤ 1), and taking ε = 0.5, by Lemma

11.12, ∀ω ∈ R, Re
� b(jω)

ai(jω)

�
> 0, i = 1, 2, 3, 4. Finally, let ˜b(s) := b(s) + rs4,

where r > 0, r sufficiently small (in this example, 0 < r ≤ 0.2). It is easy to

check that
˜b(s)
ai(s), i = 1, 2, 3, 4, are strictly positive real.
2

Finally, it should also be pointed out that, for the vertex set F = {ai(s) =
sn + �n
l=1 a(i)
l sn−l, i = 1, 2, . . . , m} of a general polytopic polynomial family

F, even if F is robustly stable, it is still possible that there does not exist
a polynomial c(s) ∈ Hn−1 such that c(s)/a(s) ∈ WSPR, for all a(s) ∈ F.
Therefore, �m
i=1 ΩW
1ai = φ.
To see this, let us look at an example of a third-order triangle polynomial
family.

Example 11.10. Let F = {a1(s) = s3+2.6s2+37s+64, a2(s) = s3+17s2+83s+
978, a3(s) = s3 + 15s2 + 28s + 415}. It is easy to verify that ai(s), i = 1, 2, 3,
are Hurwitz stable. Moreover, all edges of F, i.e., λai(s) + (1 − λ)aj(s), λ ∈
[0, 1], i, j = 1, 2, 3, are also Hurwitz stable. Therefore, by the Edge Theorem
[1, 9, 13, 11], F is robustly stable. On the other hand, by a direct computation
using Corollary 11.1, we can easily see that ΩW
1a1∩ΩW
1a2∩ΩW
1a3 = φ. Henceforth,
there does not exist a polynomial c(s) ∈ H2, such that c(s)/ai(s) ∈ WSPR,
i = 1, 2, 3 (although ΩW
1a1 ∩ ΩW
1a2 ̸= φ, ΩW
1a1 ∩ ΩW
1a3 ̸= φ, and ΩW
1a2 ∩ ΩW
1a3 ̸= φ).
Note that, in this example, though we have ΩW
1a1 ∩ ΩW
1a2 ∩ ΩW
1a3 = φ, but it
is easy to check (6, 73, 68) ∈ Ω1a1 ∩Ω1a2 ∩Ω1a3. Let ˜c(s) := s3+6s2+73s+68.

It is easy to check that ˜c(s)

ai(s), i = 1, 2, 3, are strictly positive real.
2

The above Example 11.10 shows some intrinsic differences between the
SPR synthesis of interval polynomial families and the SPR synthesis of poly-
topic polynomial families. This problem deserves further investigation.
In the next section, we will show that there always exists a polynomial
such that their ratios are SPR-invariant for an arbitrary order stable con-
vex combination of two polynomials. But for a higher-order stable interval
polynomial family, does there exist a polynomial such that their ratios are
SPR-invariant? This is still an open problem. From our numerous examples,
given a stable interval polynomial family, it seems that such a polynomial can
always be found. No counterexample has been found. Thus, we conjecture
that this problem has a positive answer.



---


324
W. Yu and L. Wang

11.7 Robust SPR Synthesis for Polynomial Segment of
Arbitrary Order

This section presents a constructive proof of the following statement: for any
two nth-order polynomials a(s) and b(s), the Hurwitz stability of their convex
combination is necessary and sufficient for the existence of a polynomial c(s)
such that c(s)/a(s) and c(s)/b(s) are both SPR.

11.7.1 Main Results

The following theorem is the main result of this section.

Theorem 11.10. Suppose that a(s) = sn + a1sn−1 + · · · + an ∈ Hn and
b(s) = sn + b1sn−1 + · · · + bn ∈ Hn. The necessary and sufficient condition for
the existence of a polynomial c(s) such that c(s)/a(s) and c(s)/b(s) are both
strictly positive real, is

λb(s) + (1 − λ)a(s) ∈ Hn,
λ ∈ [0, 1].
2

We first introduce some lemmas.

Lemma 11.17. Suppose that a(s) = sn + a1sn−1 + · · · + an ∈ Hn. Then,
for every k ∈ {1, 2, . . . , n − 2}, the following quadratic curve is an ellipse
in the first quadrant (i.e., xi ≥ 0, i = 1, 2, . . . , n − 1) of the Rn−1 space
(x1, x2, . . . , xn−1)3:

3 When n = 3, the ellipse equation is:

(a2x1 − a1x2 − a3)2 − 4(a1 − x1)a3x2 = 0.

When n = 4, the two ellipse equations are:
j (a2x1 + x3 − a1x2 − a3)2 − 4(a1 − x1)(a3x2 − a2x3 − a4x1) = 0,
a4x3 = 0,
j (a3x2 − a2x3 − a4x1)2 − 4(a2x1 + x3 − a1x2 − a3)a4x3 = 0,
a1 − x1 = 0.
When n = 5, the three ellipse equations are:
j (a2x1 + x3 − a1x2 − a3)2−4(a1 − x1)(a5 + a3x2 + a1x4 − a2x3 − a4x1) = 0,
a4x3 − a3x4 − a5x2 = 0, a5x4 = 0,
8
<

:

(a5 + a3x2 + a1x4 − a2x3 − a4x1)2 − 4(a2x1 + x3 − a1x2
−a3)(a4x3 − a3x4 − a5x2) = 0,
a1 − x1 = 0, a5x4 = 0,
j (a4x3 − a3x4 − a5x2)2 − 4(a5 + a3x2 + a1x4 − a2x3 − a4x1)a5x4 = 0,
a1 − x1 = 0, a2x1 + x3 − a1x2 − a3 = 0.
When n = 6, the four ellipse equations are:
8
<

:

(a2x1 + x3 − a1x2 − a3)2 − 4(a1 − x1)(a5 + a3x2 + a1x4 − x5 − a2x3
−a4x1) = 0,
a6x1 + a4x3 + a2x5 − a3x4 − a5x2 = 0, a5x4 − a4x5 − a6x3 = 0, a6x5 = 0,



---


11 Design of Robust Strictly Positive Real Transfer Functions
325
⎧
⎨

⎩

c2
k+1 − 4ckck+2 = 0,
cl = 0,
l ∈ {1, 2, . . . , n}, l ̸= k, k + 1, k + 2,

and this ellipse is tangent to the line
�
cl = 0,
l ∈ {1, 2, . . . , n}, l ̸= k + 1, k + 2,

and the line
�
cl = 0,
l ∈ {1, 2, . . . , n}, l ̸= k, k + 1,

respectively, where cl :=
n�

j=0
(−1)l+jajx2l−j−1, l = 1, 2, . . . , n, a0 = 1, x0 = 1,

ai = 0 if i < 0 or i > n, and xi = 0 if i < 0 or i > n − 1.

Proof. Since a(s) is Hurwitz stable, by using mathematical induction, the
lemma is proved by a direct calculation (see the appendix for details).

For notational simplicity, for a(s) = sn + a1sn−1 + · · · + an ∈ Hn, b(s) =
sn + b1sn−1 + · · · + bn ∈ Hn, ∀k ∈ {1, 2, . . . , n − 2}, denote

Ωa
ek := {(x1, x2, . . . , xn−1)| c2
k+1 − 4ckck+2 < 0,
cl = 0, l ∈ {1, 2, . . . , n}, l ̸= k, k + 1, k + 2},

and

Ωb
ek := {(x1, x2, . . . , xn−1)| d2
k+1 − 4dkdk+2 < 0,
dl = 0, l ∈ {1, 2, . . . , n}, l ̸= k, k + 1, k + 2},

where cl :=
n�

j=0
(−1)l+jajx2l−j−1, dl :=
n�

j=0
(−1)l+jbjx2l−j−1, l = 1, 2, . . . , n,

a0 = 1, b0 = 1, x0 = 1, ai = 0 and bi = 0 if i < 0 or i > n, and xi = 0 if i < 0
or i > n − 1.
In what follows, (A, B) stands for the set of points in the line segment
connecting the point A and the point B in the Rn−1 space (x1, x2, . . . , xn−1),
not including the endpoints A and B. Denote

8
<

:

(a5 + a3x2 + a1x4 − x5 − a2x3 − a4x1)2

−4(a2x1 + x3 − a1x2 − a3)(a6x1 + a4x3 + a2x5 − a3x4 − a5x2) = 0,
a1 − x1 = 0, a5x4 − a4x5 − a6x3 = 0, a6x5 = 0,
8
<

:

(a6x1 + a4x3 + a2x5 − a3x4 − a5x2)2

−4(a5 + a3x2 + a1x4 − x5 − a2x3 − a4x1)(a5x4 − a4x5 − a6x3) = 0,
a1 − x1 = 0, a2x1 + x3 − a1x2 − a3 = 0, a6x5 = 0,
8
<

:

(a5x4 − a4x5 − a6x3)2 − 4(a6x1 + a4x3 + a2x5 − a3x4 − a5x2)a6x5 = 0,
a1 − x1 = 0, a2x1 + x3 − a1x2 − a3 = 0, a5 + a3x2 + a1x4
−x5 − a2x3 − a4x1 = 0.



---


326
W. Yu and L. Wang

Ωa := {(x1, x2, . . . , xn−1)| (x1, x2, . . . , xn−1) ∈ �n−3
i=1,i<j≤n−2(Ai, Aj),
∀Ai ∈ Ωa
ei, i ∈ {1, 2, . . . , n − 2}}

and

Ωb := {(x1, x2, . . . , xn−1)| (x1, x2, . . . , xn−1) ∈ �n−3
i=1,i<j≤n−2(Bi, Bj),
∀Bi ∈ Ωb
ei, i ∈ {1, 2, . . . , n − 2}}.

Lemma 11.18. Suppose that a(s) = sn + a1sn−1 + · · · + an ∈ Hn, b(s) =
sn+b1sn−1+· · ·+bn ∈ Hn. If Ωa∩Ωb ̸= φ, take (x1, x2, . . . , xn−1) ∈ Ωa∩Ωb,
and let c(s) := sn−1 + (x1 − ε)sn−2 + x2sn−3 + · · · + xn−2s + (xn−1 + ε) (ε

is a sufficiently small positive number). Then, for c(s)

a(s) and c(s)

b(s), we have

∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0 and Re
�c(jω)

b(jω)

�
> 0.

Proof. Suppose that (x1, x2, . . . , xn−1) ∈ Ωa � Ωb, and let c(s) := sn−1 +
(x1 − ε)sn−2 + x2sn−3 + · · · + xn−2s + (xn−1 + ε), ε > 0, ε sufficiently small.
∀ω ∈ R, consider

Re
� c(jω)

a(jω)

�
=
1

|a(jω)|2 [c1ω2(n−1) + c2ω2(n−2) + · · · + cn−1ω2 + cn]

+Re
�−ε(jω)n−2 + ε

a(jω)

�

=
1

|a(jω)|2 [c1ω2(n−1) + c2ω2(n−2) + · · · + cn−1ω2 + cn]

+
(−ε)

|a(jω)|2

�
−ω2(n−1) + ˜c(ω2)
�
,

where cl :=
n�

j=0
(−1)l+jajx2l−j−1, l = 1, 2, . . . , n, a0 = 1, x0 = 1, ai = 0 if

i < 0 or i > n, and xi = 0 if i < 0 or i > n − 1, and ˜c(ω2) is a real polynomial
with order not greater than 2(n − 2).

In order to prove that ∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0, let t = ω2. We only need

to prove that, for any ε > 0, ε sufficiently small, the following polynomial
f1(t) satisfies

f1(t) := c1tn−1 + c2tn−2 + · · · + cn−1t + cn
+ε(tn−1 − ˜c(t)) > 0,
∀t ∈ [0, +∞).

Since (x1, x2, . . . , xn−1) ∈ Ωa, by the definition of Ωa, it is easy to know
that

g1(t) := c1tn−1 + c2tn−2 + · · · + cn−1t + cn > 0,
∀t ∈ (0, +∞).

Moreover, we obviously have f1(0) > 0, and for any ε > 0, when t is a
sufficiently large or sufficiently small positive number, we have f1(t) > 0;



---


11 Design of Robust Strictly Positive Real Transfer Functions
327

namely, there exist 0 < t1 < t2 such that, for all ε > 0, t ∈ [0, t1] ∪ [t2, +∞),
we have f1(t) > 0.
Denote
M1 =
inf
t∈[t1,t2] g1(t),

N1 =
sup
t∈[t1,t2]
|tn−1 − ˜c(t))|.

Then M1 > 0 and N1 > 0. Choosing 0 < ε < M1

N1
, by a direct calculation, we

have
f1(t) := c1tn−1 + c2tn−2 + · · · + cn−1t + cn
+ε(tn−1 − ˜c(t)) > 0,
∀t ∈ [0, +∞).

Therefore,

∀ω ∈ R,
Re
� c(jω)

a(jω)

�
> 0.

Similarly, since (x1, x2, . . . , xn−1) ∈ Ωb, there exist 0 < t3 < t4 such that,
for all ε > 0, t ∈ [0, t3] �[t4, +∞), we have f2(t) > 0,where

f2(t) := d1tn−1 + d2tn−2 + · · · + dn−1t + dn
+ε(tn−1 − ˜d(t)),

dl :=

n
�

j=0
(−1)l+jbjx2l−j−1,
l = 1, 2, . . . , n,

b0 = 1, x0 = 1, bi = 0 if i < 0 or i > n, and xi = 0 if i < 0 or i > n − 1,
and ˜d(ω2) is a real polynomial with order not greater than 2(n − 2), which is
determined by the following equation:

Re
�−ε(jω)n−2 + ε

b(jω)

�
=
(−ε)

|b(jω)|2 (−ω2(n−1) + ˜d(ω2)).

Denote
g2(t) := d1tn−1 + d2tn−2 + · · · + dn−1t + dn,

M2 =
inf
t∈[t3,t4] g2(t),

N2 =
sup
t∈[t3,t4]
|tn−1 − ˜d(t))|.

Then M2 > 0 and N2 > 0. Choosing 0 < ε < M2

N2
, we have

∀ω ∈ R,
Re
�c(jω)

b(jω)

�
> 0.

Thus, by choosing 0 < ε < min
�M1

N1
, M2

N2

�
, the lemma is proved.
2



---


328
W. Yu and L. Wang

Lemma 11.19. Suppose that a(s) = sn + a1sn−1 + · · · + an ∈ Hn, b(s) =
sn + b1sn−1 + · · · + bn ∈ Hn. If λb(s) + (1 − λ)a(s) ∈ Hn, λ ∈ [0, 1], then
Ωa ∩ Ωb ̸= φ.

Proof. If ∀λ ∈ [0, 1], aλ(s) := λb(s) + (1 − λ)a(s) ∈ Hn, by Lemma 11.17, for
any λ ∈ [0, 1], Ωaλ
ek , k = 1, 2, . . . , n − 2, are n − 2 ellipses in the first quadrant
of the Rn−1 space (x1, x2, . . . , xn−1).
∀λ ∈ [0, 1], denote

Ωaλ := {(x1, x2, . . . , xn−1)| (x1, x2, . . . , xn−1) ∈ �n−3
i=1,i<j≤n−2(Aλi, Aλj),
∀Aλi ∈ Ωaλ
ei , i ∈ {1, 2, . . . , n − 2}}.

Apparently, when λ changes continuously from 0 to 1, Ωaλ will change
continuously from Ωa to Ωb, and Ωaλ
ek will change continuously from Ωa
ek to
Ωb
ek, k = 1, 2, . . . , n − 2.
Now assume that Ωa ∩ Ωb = φ. By the definitions of Ωa and Ωb and
Lemma 11.7.1, ∃u1 > 0, u2 > 0, u1 ̸= a1, u1 ̸= b1, and ∃˜k ∈ {1, 2, . . . , n − 2},
such that the following hyperplane L in the Rn−1 space (x1, x2, . . . , xn−1)

L: x1

u1
+ x2

u2
+ · · · + xn−1

un−1
= 1

separates Ωa and Ωb. Meanwhile, L is tangent to Ωa
e1, Ωa
e2, . . . , Ωa
e(n−2) and
Ωb
e˜k simultaneously (or tangent to Ωb
e1, Ωb
e2, . . . , Ωb
e(n−2) and Ωa
e˜k simultane-
ously).
Without loss of generality, suppose that L is tangent to Ωa
e1, Ωa
e2, . . . ,
Ωa
e(n−2) and Ωb
e˜k simultaneously.
In what follows, the notation [x] stands for the largest integer that is
smaller than or equal to the real number x, and ⟨y⟩z stands for the remainder
of the nonnegative integer y divided by the positive integer z.4

Since L is tangent to Ωa
e1, Ωa
e2, . . . , Ωa
e(n−2) and Ωb
e˜k simultaneously, note
that a(s) is Hurwitz stable and u1 > 0, u1 ̸= a1, u2 > 0, using mathematical
induction, by a lengthy calculation, we know that the necessary and sufficient
condition for L being tangent to Ωa
e1, Ωa
e2, . . . , Ωa
e(n−2) simultaneously is5

4 For example, [1.5] = 1, [0.5] = 0, [−1.5] = −2, and ⟨0⟩2 = 0, ⟨1⟩2 = 1, ⟨11⟩3 = 2.
5 When n = 3, we have:

u1u2 − a1u2 − a2u1 + a3 = 0.

When n = 4, we have:
j u1u2
2 − a1u2
2 − a2u1u2 + a3u2 + a4u1 = 0,
u3 = −u1u2.

When n = 5, we have:
j u1u2
2 − a1u2
2 − a2u1u2 + a3u2 + a4u1 − a5 = 0,
u3 = −u1u2, u4 = −u2
2.



---


11 Design of Robust Strictly Positive Real Transfer Functions
329

n
�

i=0
(−1)[ i+1

2 ]aiu
⟨i+1⟩2
1
u[ n

2 ]−[ i

2]
2
= 0,
(11.12)

and
uj = (−1)[ j−1

2 ]u
⟨j⟩2
1
u[ j

2]
2 ,
j = 3, 4, . . . , n − 1,
(11.13)

where a0 = 1.

Since uj = (−1)[ j−1

2 ]u
⟨j⟩2
1
u[ j

2]
2 , j = 3, 4, . . . , n − 1, L is tangent to Ωb
e˜k, by
a direct calculation. We have

n
�

i=0
(−1)[ i+1

2 ]biu
⟨i+1⟩2
1
u[ n

2 ]−[ i

2]
2
= 0,
(11.14)

where b0 = 1.
From (11.12) and (11.14), we obviously have ∀λ ∈ [0, 1],

n
�

i=0
(−1)[ i+1

2 ]aλiu
⟨i+1⟩2
1
u[ n

2 ]−[ i

2]
2
= 0,
(11.15)

where aλi := ai + λ(bi − ai), a0 = 1, b0 = 1, i = 0, 1, 2, . . . , n. Equations
(11.15) and (11.13) show that L is also tangent to Ωaλ
e˜k (∀λ ∈ [0, 1]), but L
separates Ωa
e˜k and Ωb
e˜k, and when λ changes continuously from 0 to 1, Ωaλ
e˜k
will change continuously from Ωa
e˜k to Ωb
e˜k, which is obviously impossible. This
completes the proof.
2

Lemma 11.20. Suppose that a(s) = sn + a1sn−1 + · · · + an ∈ Hn, b(s) =
sn + b1sn−1 + · · · + bn ∈ Hn, c(s) = sn−1 + x1sn−2 + · · · + xn−1. If ∀ω ∈ R,

Re
� c(jω)

a(jω)

�
> 0 and Re
�c(jω)

b(jω)

�
> 0, take

˜c(s) := c(s) + δ · h(s),
δ > 0, δ sufficiently small,

where h(s) is an arbitrarily given monic nth order polynomial, then ˜c(s)

a(s) and

˜c(s)
b(s) are both strictly positive real.

Proof. See the proof of Theorem 11.4.

When n = 6, we have:
j u1u3
2 − a1u3
2 − a2u1u2
2 + a3u2
2 + a4u1u2 − a5u2 − a6u1 = 0,
u3 = −u1u2, u4 = −u2
2, u5 = u1u2
2.



---


330
W. Yu and L. Wang

Proof of Theorem 11.10. The statement is obviously true for the cases when
n = 1 or n = 2. We will prove it for the case when n ≥ 3.
Since SPR transfer functions enjoy convexity property, we get the neces-
sary part of the theorem.
The sufficiency of Theorem 11.10 is now proved by simply combining Lem-
mas 11.17– 11.20.
2

Remark 11.1. From the proof of Theorem 11.10, we can see that this section
not only proves the existence, but also provides a design method. In fact,
based on the main idea, we have developed a geometric algorithm with or-
der reduction for robust SPR synthesis which is very efficient for high-order
polynomial segments [47].
2

Remark 11.2. The method provided in this section is constructive, and is in-
sightful and helpful in solving more general robust SPR synthesis problems
for polynomial polytopes, multilinear families, etc.
2

Remark 11.3. Our main results in this section can also be extended to discrete-
time case. In fact, by using the bilinear transformation, we can transform the
unit circle into the left half plane. Hence, Theorem 11.10 can be generalized
to the discrete-time case. Moreover, in the discrete-time case, the order of
the polynomial obtained by our method is bounded by the order of the given
polynomial segment [53, 55].
2

Remark 11.4. If c(s)

a(s) and c(s)

b(s) are both SPR, it is easy to show that ∀λ ∈ [0, 1],

c(s)

λa(s) + (1 − λ)b(s)

is also SPR.
2

Remark 11.5. The stability of a polynomial segment can be checked by many
efficient methods, e.g., eigenvalue method, root locus method, value set
method, etc. [1, 9, 13].
2

11.7.2 Design Procedure and Some Examples

As observed earlier, the method provided in this section is constructive. By
our theoretical analysis, we propose the following design procedure.
Step 1. Test the robust Hurwitz stability of the convex combination of the
two polynomials a(s) and b(s). If the convex combination is robustly stable,
then go to the next step. Otherwise, print “there does not exist such a c(s)”
(by Definition 11.1 and Proposition 11.1).
Step 2. Construct Ωa
ek, Ωb
ek, k = 1, 2, . . . , n − 2, and find a point



---


11 Design of Robust Strictly Positive Real Transfer Functions
331

(x1, x2, . . . , xn−1 ∈

�n−2
�

k=1
Ωa
ek

� � �n−2
�

k=1
Ωb
ek

�

such as ¯c(s) := sn−1 +x1sn−2 +x2sn−3 +· · ·+xn−2s+xn−1 and ∀ω ∈ R\{0},

Re
� ¯c(jω)

a(jω)

�
> 0 and Re
�¯c(jω)

b(jω)

�
> 0 (by the Lemmas 11.18 and 11.19).

Step 3. Let c(s) := sn−1+(x1−ε)sn−2+x2sn−3+· · ·+xn−2s+(xn−1+ε),

ε is a sufficiently small positive number, then for c(s)

a(s) and c(s)

b(s), we have

∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0 and Re
�c(jω)

b(jω)

�
> 0 (by the Lemmas 11.18 and

11.19).
Step 4. Take ˜c(s) := δsn + c(s), δ > 0, δ sufficiently small, then this ˜c(s)
satisfies the design requirement (by Lemma 11.20).
2
There is hardly any example with order higher than 6 in the literature. In
what follows, let us consider Examples 11.4 and 11.5 again. As shown by the
examples below, our method is very effective.

Example 11.11. Suppose that a(s) = s7 + 9s6 + 31s5 + 71.5s4 + 111.5s3 +
109s2 + 76s + 12.5, b(s) = s7 + 9.4s6 + 31.2s5 + 71.3s4 + 111s3 + 109.2s2 +
76.4s + 12. It is easy to see that the convex combination of the two poly-
nomials a(s) and b(s) is robustly Hurwitz stable. Using our method, we can
get (9, 14.9409, 34.08, 26.5088, 4.36, 0) ∈ Ωa
e2 = {(x1, x2, x3, x4, x5, x6)| c1 =
c5 = c6 = c7 = 0, c2
3 − c2c4 = 5.4505 − 2.704x3 + 18.501x5 + 0.99999x2
3 −
15.295x3x5 + 58.723x2
5 < 0} such as ¯c(s) := s6 + 9s5 + 14.9409s4 + 34.08s3 +

26.5088s2 + 4.36s and ∀ω ∈ R\{0}, Re
� ¯c(jω)

a(jω)

�
> 0 and Re
�¯c(jω)

b(jω)

�
> 0.

Let c(s) = s6 + (9 − ε)s5 + 14.9409s4 + 34.08s3 + 26.5088s2 + 4.36s + ε, ε is
a sufficiently small positive number (in this example, 0 < ε ≤ 1), and take

ε = 0.1. Then for c(s)

a(s) and c(s)

b(s), we have ∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0 and

Re
�c(jω)

b(jω)

�
> 0. Thus, let ˜c(s) := c(s) + δs6, δ > 0, δ sufficiently small, e.g.,

δ ≤ 0.4. Then, the design requirement has been met.
2

Example 11.12. Suppose that a(s) = s9+11s8+52s7+145s6+266s5+331s4+
280s3 + 155s2 + 49s + 6, b(s) = s9 + 11s8 + 52s7 + 146s6 + 265.5s5 + 332s4 +
278.5s3 + 151s2 + 48s + 2. It is easy to see that the convex combination of the
two polynomials a(s) and b(s) is robustly Hurwitz stable. Using our method,
we can get (11, 24.2122, 70.5046, 87.3862, 56.27, 18.4975, 2.265, 0) ∈ Ωa
e2 =
{(x1, x2, x3, x4, x5, x6, x7, x8)| c1 = c5 = c6 = c7 = c8 = c9 = 0, c2
3 − c2c4 =
(−1982.9 + 2713.2x5 − 67345.x7)2 − 4(378.97 − 267.89x5 + 6590.0x7)(1607.3 −
3682.0x5 +92407.x7) < 0} such as ¯c(s) := s8 +11s7 +24.2122s6 +70.5046s5 +

87.3862s4 + 56.27s3 + 18.4975s2 + 2.265s and ∀ω ∈ R\{0}, Re
� ¯c(jω)

a(jω)

�
> 0



---


332
W. Yu and L. Wang

and Re
�¯c(jω)

b(jω)

�
> 0. Let c(s) = s8 + (11 − ε)s7 + 24.2122s6 + 70.5046s5 +

87.3862s4 + 56.27s3 + 18.4975s2 + 2.265s + ε, ε is a sufficiently small positive

number (in this example, 0 < ε ≤ 0.001), and take ε = 0.0005. Then for c(s)

a(s)

and c(s)

b(s), we have ∀ω ∈ R, Re
� c(jω)

a(jω)

�
> 0 and Re
�c(jω)

b(jω)

�
> 0. Thus, letting

˜c(s) := c(s) + δs6, δ > 0, δ sufficiently small, e.g., taking δ ≤ 0.3, the design
requirement has been met.
2

Note that, in our Examples 11.11 and 11.12, c(s) is not unique.

11.7.3 Appendix: Proof of Lemma 11.17

We only need consider the case when n ≥ 3.
In what follows, the notation ⟨y⟩z stands for the remainder of the nonneg-
ative integer y divided by the positive integer z.
To prove Lemma 11.17, for convenience, we also introduce some lemmas.

Lemma 11.21. Suppose that a(s) = sn + a1sn−1 + · · · + an ∈ Hn. Then,
α(s) = sn−1 + α1sn−2 + · · · + αn−1 ∈ Hn−1, where6

αi = a
⟨n−i⟩2
i

�aian−1 − ai−1an

an−1

�⟨n−1−i⟩2
,

i = 1, 2, . . . , n − 1, a0 = 1, al = 0 if l < 0 or l > n.

Proof. The lemma is proved by direct use of the Hurwitz criterion.
2

6 For example, when n = 3, we have:

α1 = a1a2 − a3

a2
, α2 = a2.

When n = 4, we have:

α1 = a1, α2 = a2a3 − a1a4

a3
, α3 = a3.

When n = 5, we have:

α1 = a1a4 − a5

a4
, α2 = a2, α3 = a3a4 − a2a5

a4
, α4 = a4.

When n = 6, we have:

α1 = a1, α2 = a2a5 − a1a6

a5
, α3 = a3, α4 = a4a5 − a3a6

a5
, α5 = a5.



---


11 Design of Robust Strictly Positive Real Transfer Functions
333

Lemma 11.22. Suppose that a(s) = sn + a1sn−1 + · · · + an ∈ Hn. Then,
β(s) = sn−1 + β1sn−2 + · · · + βn−1 ∈ Hn−1, where7

βi = (a1ai+1 − ai+2)⟨i⟩2
�ai+1

a1

�⟨i+1⟩2
,

i = 1, 2, . . . , n − 1, a0 = 1, al = 0 if l < 0 or l > n.

Proof. The lemma is proved by direct use of the Hurwitz criterion.
2

Lemma 11.23. Suppose that a(s) = s3 + a1s2 + a2s + a3 ∈ H3. Then, the
following quadratic curve is an ellipse in the first quadrant (i.e., xi ≥ 0,
i = 1, 2) of the R2 space (x1, x2):

(a2x1 − a1x2 − a3)2 − 4(a1 − x1)a3x2 = 0,

and this ellipse is tangent to the line

a1 − x1 = 0,

and the line
a3x2 = 0,

respectively.

Proof. Since a(s) is Hurwitz stable, the lemma is proved by direct calculation
(see Corollary 11.1 and Lemma 11.5).

We are now in a position to prove Lemma 11.17 using mathematical in-
duction.

Proof of Lemma 11.17.
First, the conclusion of Lemma 11.17 is true when
n = 3 (Lemma 11.23).

7 For example, when n = 3, we have:

β1 = a1a2 − a3,
β2 = a3

a1 .

When n = 4, we have:

β1 = a1a2 − a3,
β2 = a3

a1 ,
β3 = a1a4.

When n = 5, we have:

β1 = a1a2 − a3,
β2 = a3

a1 ,
β3 = a1a4 − a5,
β4 = a5

a1 .

When n = 6, we have:

β1 = a1a2 − a3,
β2 = a3

a1 ,
β3 = a1a4 − a5,
β4 = a5

a1 ,
β5 = a1a6.



---


334
W. Yu and L. Wang

Second, we suppose that Lemma 11.17 holds for the nth-order polynomial
case, and we show that Lemma 11.17 is true for (n + 1)st-order polynomial
case.
Suppose that a(s) = sn+1 + a1sn + · · · + ans + an+1 ∈ Hn+1, by Lemma
11.21 and Lemma 11.22, we have

α(s) = sn + α1sn−1 + · · · + αn ∈ Hn,

and
β(s) = sn + β1sn−1 + · · · + βn ∈ Hn,

where

αi = a
⟨n+1−i⟩2
i

�aian − ai−1an+1

an

�⟨n−i⟩2
,

and

βi = (a1ai+1 − ai+2)⟨i⟩2
�ai+1

a1

�⟨i+1⟩2
,

i = 1, 2, . . . , n, a0 = 1, al = 0 if l < 0 or l > n + 1.
Since we suppose that Lemma 11.17 holds for the nth-order polynomial
case, for every k ∈ {1, 2, . . . , n− 2}, the following quadratic curve is an ellipse
in the first quadrant (i.e., yi ≥ 0, i = 1, 2, . . . , n − 1) of the Rn−1 space
(y1, y2, . . . , yn−1):
⎧
⎨

⎩

c2
α,k+1 − 4cα,kcα,k+2 = 0,
cα,l = 0,
l ∈ {1, 2, . . . , n}, l ̸= k, k + 1, k + 2,
(11.16)

and this ellipse is tangent to the line
�cα,l = 0,
l ∈ {1, 2, . . . , n}, l ̸= k + 1, k + 2,

and the line
�
cα,l = 0,
l ∈ {1, 2, . . . , n}, l ̸= k, k + 1,

respectively, where cα,l :=
n�

j=0
(−1)l+jαjy2l−j−1, l = 1, 2, . . . , n, α0 = 1, y0 =

1, αi = 0 if i < 0 or i > n, and yi = 0 if i < 0 or i > n − 1.
Meanwhile, for every k ∈ {1, 2, . . . , n − 2}, the following quadratic curve
is an ellipse in the first quadrant (i.e., zi ≥ 0, i = 1, 2, . . . , n − 1) of the Rn−1

space (z1, z2, . . . , zn−1):
⎧
⎨

⎩

c2
β,k+1 − 4cβ,kcβ,k+2 = 0,
cβ,l = 0,
l ∈ {1, 2, . . . , n}, l ̸= k, k + 1, k + 2,
(11.17)

and this ellipse is tangent to the line



---


11 Design of Robust Strictly Positive Real Transfer Functions
335
�
cβ,l = 0,
l ∈ {1, 2, . . . , n}, l ̸= k + 1, k + 2,

and the line
�
cβ,l = 0,
l ∈ {1, 2, . . . , n}, l ̸= k, k + 1,

respectively, where cβ,l :=
n�

j=0
(−1)l+jβjz2l−j−1, l = 1, 2, . . . , n, β0 = 1, z0 = 1,

βi = 0 if i < 0 or i > n, and zi = 0 if i < 0 or i > n − 1.
Now, for every k ∈ {1, 2, . . . , n − 1}, we consider the following quadratic
curve in the Rn space (x1, x2, . . . , xn):
⎧
⎨

⎩

c2
k+1 − 4ckck+2 = 0,
cl = 0,
l ∈ {1, 2, . . . , n + 1}, l ̸= k, k + 1, k + 2,
(11.18)

where cl :=
n+1
�

j=0
(−1)l+jajx2l−j−1, l = 1, 2, . . . , n + 1, a0 = 1, x0 = 1, ai = 0 if

i < 0 or i > n + 1, and xi = 0 if i < 0 or i > n.
For notational simplicity, introduce the following matrices

Ha :=

⎡

⎢⎢⎢⎣

a1
−1
0
0
· · ·
−a3 a2 −a1
1
· · ·
a5 −a4 a3 −a2 · · ·
...
...
...
...
...

⎤

⎥⎥⎥⎦

(n+1)×(n+1)

,

Hα :=

⎡

⎢⎢⎢⎣

α1
−1
0
0
· · ·
−α3 α2 −α1
1
· · ·
α5 −α4 α3 −α2 · · ·
...
...
...
...
...

⎤

⎥⎥⎥⎦

n×n

,

Hβ :=

⎡

⎢⎢⎢⎣

β1
−1
0
0
· · ·
−β3 β2 −β1
1
· · ·
β5 −β4 β3 −β2 · · ·
...
...
...
...
...

⎤

⎥⎥⎥⎦

n×n

,

Xx :=

⎡

⎢⎢⎢⎣

1
x1
...
xn

⎤

⎥⎥⎥⎦ ,
Xy :=

⎡

⎢⎢⎢⎣

1
y1
...
yn−1

⎤

⎥⎥⎥⎦ ,
Xz :=

⎡

⎢⎢⎢⎣

1
z1
...
zn−1

⎤

⎥⎥⎥⎦ ,

Cc :=

⎡

⎢⎢⎢⎣

c1
c2
...
cn+1

⎤

⎥⎥⎥⎦ ,
Ccα :=

⎡

⎢⎢⎢⎣

cα,1
cα,2
...
cα,n

⎤

⎥⎥⎥⎦ ,
Ccβ :=

⎡

⎢⎢⎢⎣

cβ,1
cβ,2
...
cβ,n

⎤

⎥⎥⎥⎦ ,



---


336
W. Yu and L. Wang

where ai = 0 if i > n + 1, αi = 0 and βi = 0 if i > n. Then, it is easy to verify
that
Cc = HaXx,
Ccα = HαXy,
Ccβ = HβXz.

Denote by Haα the n×n matrix formed by the first n rows and the first n
columns of the matrix Ha, Haβ the n × n matrix formed by withdrawing the
first row and the second column of the matrix Ha, and haβ the n × 1 vector
formed by the last n rows and the second column of the matrix Ha.
Denote Xxα := [1, x1, x2, . . . , xn−1]T , Xxβ := [1, x2, x3, . . . , xn]T , Cc :=
[c1, c2, . . . , cn]T , and Cc := [c2, c3, . . . , cn+1]T .
If cn+1 = 0, i.e., xn = 0, let us take the following transformation

xi = y
⟨n+1−i⟩2
i

�an+1

an
yi−1 + yi

�⟨n−i⟩2
, i = 1, 2, . . . , n − 1,
(11.19)

where y0 = 1.8 Then it can be verified that

Cc = HaαXxα = HαXy = Ccα.

Thus, for every k ∈ {1, 2, . . . , n − 2}, the quadratic curve (11.18) in the
Rn−1 space (x1, x2, . . . , xn−1, 0) can be obtained by using the above trans-
form (11.19) for the ellipse curve (11.16) in the Rn−1 space (y1, y2, . . . , yn−1).
If c1 = 0, i.e., x1 = a1, let us take the following transformation

xi = (a1zi−1)⟨i⟩2
� 1

a1
zi−1 + zi

�⟨i+1⟩2
, i = 2, 3, . . . , n,
(11.20)

where zn = 0.9 Then, it can be verified that

Cc = HaβXxβ + a1haβ = HβXz = Ccβ.

8 For example, when n + 1 = 4, we have:

x1 = y1,
x2 = a4

a3 y1 + y2.

When n + 1 = 5, we have:

x1 = a5

a4 + y1,
x2 = y2,
x3 = a5

a4 y2 + y3.

When n + 1 = 6, we have:

x1 = y1,
x2 = a6

a5 y1 + y2,
x3 = y3,
x4 = a6

a5 y3 + y4.

When n + 1 = 7, we have:

x1 = a7

a6 + y1,
x2 = y2,
x3 = a7

a6 y2 + y3,
x4 = y4,
x5 = a7

a6 y4 + y5.

9 For example, when n + 1 = 4, we have:



---


11 Design of Robust Strictly Positive Real Transfer Functions
337

Thus, for every k ∈ {2, 3, . . . , n − 1}, the quadratic curve (11.18) in the
Rn−1 space (a1, x2, . . . , xn) can be obtained by using the above transformation
(11.20) for the ellipse curve (11.17) in the Rn−1 space (z1, z2, . . . , zn−1).
Since we suppose that Lemma 11.17 holds for nth-order polynomials α(s)
and β(s), combining the discussions above, we know that Lemma 11.17 also
holds for (n + 1)st-order polynomial a(s). Thus, by using mathematical in-
duction, we complete the proof of Lemma 11.17.
2

11.8 Conclusions

In this chapter, we have studied the robust synthesis problem for strictly posi-
tive real (SPR) transfer functions. The concepts of SPR regions and weak SPR
regions have been introduced and their properties have been discussed. We
show that the SPR region associated with a fixed polynomial is unbounded,
whereas the weak monic SPR region is bounded. We then prove that the in-
tersection of several weak SPR regions associated with different polynomials
cannot be a single point. Furthermore, we show how to construct a point in
the SPR region from a point in the weak SPR region. By using the com-
plete discrimination system for polynomials, complete characterization of the
(weak) strictly positive real regions for transfer functions in coefficient space
is given, which answers an unsolved problem proposed by Huang, Hollot and
Xu in 1990 [27]. Based on these theoretical development, we have proposed an
algorithm for the synthesis of robust SPR transfer functions. This algorithm
works well for both low-order and high-order polynomial families. Especially,
the derived conditions are necessary and sufficient for robust SPR design of
polynomial segment or low-order (n ≤ 4) interval polynomials. Illustrative
examples are provided to show the effectiveness of this algorithm. The SPR
synthesis problem for high-order interval polynomials is currently under in-
vestigation.

x2 = z1

a1 + z2,
x3 = a1z2.

When n + 1 = 5, we have:

x2 = z1

a1 + z2,
x3 = a1z2,
x4 = z3

a1 .

When n + 1 = 6, we have:

x2 = z1

a1 + z2,
x3 = a1z2,
x4 = z3

a1 + z4,
x5 = a1z4.

When n + 1 = 7, we have:

x2 = z1

a1 + z2,
x3 = a1z2,
x4 = z3

a1 + z4,
x5 = a1z4, x6 = z5

a1 .



---


338
W. Yu and L. Wang

References

1. Ackermann J, Bartlett A, Kaesbauer D, Sienel W, Steinhauser R (1993) Robust
control: systems with uncertain physical parameters. Springer-Verlag, Berlin
2. Anderson BDO (1967) A system theory criterion for positive real matrices.
SIAM J Control 5:171–182
3. Anderson BDO (1968) A simplified viewpoint of hyperstability. IEEE Trans
Automatic Control 13:292–294
4. Anderson BDO, Bitmead RR, Johnson CR, Kokotovic PV, Kosut RL, Mareel
IMY, Praly L, Riedle BD (1986) Stability of adaptive systems: passivity and
averaging analysis. MIT Press, Cambridge
5. Anderson BDO, Dasgupta S, Khargonekar P, Kraus FJ, Mansou M (1990)
Robust strict positive realness: characterization and construction. IEEE Trans
Circuits Syst 37:869–876
6. Anderson BDO, Jury E, Manours M (1987) On robust Hurwitz polynomials.
IEEE Trans Automatic Control 32:909–913
7. Anderson BDO, Moore JB (1970) Linear optimal control. Prentice Hall, New
York
8. Anderson BDO, Vongpanitlerd S (1973) Network analysis and synthesis. Pren-
tice Hall, New York
9. Barmish BR (1994) New tools for robustness of linear systems. MacMillan
Publishing Company, New York
10. Barmish BR, Kang IH (1992) Extreme point results for robust stability of
interval plants: beyond first order compensators. Automatica 28:1169–1180
11. Bartlett AC, Hollot CV, Huang L (1988) Root locations for an entire polytope
of polynomial: it suffices to check the edges. Math Control Signals Syst 1:61–71
12. Betser A, Zeheb E (1993) Design of robust strictly positive real transfer func-
tions. IEEE Trans Circuits Syst Part I 40:573–580
13. Bhattacharyya SP, Chapellat H, Keel LH (1995) Robust control: the parametric
approach. Prentice Hall, New York
14. Bianchini G (2002) Synthesis of robust strictly positive real discrete-time
systems with l2 parametric perturbations. IEEE Trans Circuits Syst Part I
49:1221–1225
15. Bianchini G, Tesi A, Vicino A (2001) Synthesis of robust strictly positive real
systems with l2 parametric uncertainty. IEEE Trans Circuits Syst Part I 48:438–
450
16. Body S, El Ghaoui L, Feron E, Balakrishnan V (1994) Linear matrix inequalities
in system and control theory. Society for Industrial and Applied Mathematics,
Philadelphia
17. Chapellat H, Dahleh M, Bhattacharyya SP (1991) On robust nonlinear stability
of interval control systems. IEEE Trans Automatic Control 36:59–69
18. Dasgupta S, Bhagwat AS (1987) Conditions for designing strictly positive real
transfer functions for adaptive output error identification. IEEE Trans Circuits
Syst 34:731–737
19. Dasgupta S, Chockalingam G, Anderson BDO, Fu M (1994) Lyapunov functions
for uncertain systems with applications to the stability of time varying systems.
IEEE Trans Circuits Syst Part I 41:93–106
20. Dasgupta S, Parker PJ, Anderson BDO, Kraus F J, Mansour M (1991) Fre-
quency domain conditions for the robust stability of linear and nonlinear dy-
namical systems. IEEE Trans Circuits Syst 38:389–397



---


11 Design of Robust Strictly Positive Real Transfer Functions
339

21. Desoer C A, Vidyasagar M (1975) Feedback systems: input-output properties.
Academic Press, San Diego
22. Gantmacher F (1959) Matrix theory. Chelsea, New York
23. Henrion D (2002) Linear matrix inequalities for robust strictly positive real
design. IEEE Trans Circuits Syst Part I 49:1017–1020
24. Hitz L, Anderson BDO (1969) Discrete positive-real functions and their appli-
cation to system stability. Proc IEE 116:153–155
25. Hollot CV, Bartlett AC (1986) Some discrete time counterparts to Kharitonov’s
stability criterion for uncertain systems. IEEE Trans Automatic Control
31:355–356
26. Hollot CV, Huang L, Xu ZL (1989) Designing strictly positive real transfer func-
tion families: a necessary and sufficient condition for low degree and structured
families. In: Proc Mathematical Theory of Network and Systems, Amsterdam,
The Netherland, 215–227
27. Huang L, Hollot C V, Xu ZL (1990) Robust analysis of strictly positive real
function set. In: Proc Second Japan-China Joint Symposium on Systems Con-
trol Theory and its Applications, Osaka, Japan, 210–220
28. Ioannou P, Tao G (1987) Frequency domain conditions for strictly positive real
functions. IEEE Trans Automatic Control 32:53–54
29. Kalman RE (1963) Lyapunov functions for the problem of Lur’e in automatic
control. Proc Nat Acad Sci 49:201–205
30. Kharitonov VL (1978) Asymptotic stability of an equilibrium position of a
family of systems of linear differential equations. Differentsial’nye Uravneniya
14:2086–2088
31. Landau ID (1979) Adaptive control: the model reference approach. Marcel
Dekker, New York
32. Marquez HJ, Agathoklis P (1998) On the existence of robust strictly positive
real rational functions. IEEE Trans Circuits Syst Part I 45:962–967
33. Mosquera C, Perez F (2001) Algebraic solution to the robust SPR problem for
two polynomials. Automatica 37:757–762
34. Nesterov Y, Nemirovski A (1994) Interior point polynomial methods in convex
programming. Society for Industrial and Applied Mathematics, Philadelphia
35. Patel VV, Datta KB (1997) Classification of units in H∞ and an alternative
proof of Kharitonov’s theorem. IEEE Trans Circuits Syst Part I 44:454–458
36. Popov VM (1973) Hyperstability of control systems. Springer-Verlag, New York
37. Rantzer A (1992) Stability conditions for polytopes of polynomials. IEEE Trans
Automatic Control 37:79–89
38. Taylor JH (1974) Strictly positive-real functions and the Lefschetz-Kalman-
Yakubovich (LKY) lemma. IEEE Trans Circuits Syst 21:310–311
39. Wang L, Huang L (1991) Finite verification of strict positive realness of interval
rational functions. Chinese Science Bulletin 36:262–264
40. Wang L, Huang L (1992) Robustness analysis of discrete systems – a geometric
approach. Chinese Science Bulletin 37:1747–1752
41. Wang L, Huang L (1993) Finite verification of the characteristic specification
of discrete systems. Chinese Science Bulletin 38:521–525
42. Wang L, Yu WS (1999) A new approach to robust synthesis of strictly positive
real transfer functions. Stability and Control: Theory and Applications 2:13–24
43. Wang L, Yu WS (2000) Complete characterization of strictly positive real re-
gions and robust strictly positive real synthesis method. Science in China (E)
43:97–112



---


340
W. Yu and L. Wang

44. Wang L, Yu WS (2001) On robust stability of polynomials and robust strict
positive realness of transfer functions. IEEE Trans Circuits and Syst Part I
48:127–128
45. Wang L, Yu WS (2001) Robust SPR synthesis for low-order polynomial seg-
ments and interval polynomials. In: Proc American Control Conference, Ar-
lington, VA, 3612–3617
46. Wen JT (1988) Time domain and frequency domain conditions for strict posi-
tive realness. IEEE Trans Automatic Control 33:988–992
47. Xie LJ, Wang L, Yu WS (2002) A new geometric algorithm with order reduction
for robust strictly positive real synthesis. In: Proc 44th IEEE Conference on
Decision and Control, Las Vegas, NV, 1844–1849
48. Xie LJ, Wang L, Yu WS, Qiu YH (2002) Robust strictly positive real (SPR)
synthesis based on genetic algorithm. In: Proc 15th IFAC World Congress,
Barcelona, Spain
49. Yakubovich VA (1962) The solution of certain matrix inequalities in automatic
control theory. Doklady Ajkademii Nauk USSR 143:1304–1307
50. Yang L, Hou XR, Zeng ZB (1996) Complete discrimination system for polyno-
mials. Science in China (E) 26:424–441
51. Yang L, Xia BC (1997) Explicit criterion to determine the number of positive
roots of a polynomial. MM-Preprints 15:134–145
52. Yang L, Zhang JZ, Hou XR (1996) Nonlinear algebraic equations and machine
proving. Shanghai Science and Education Press, Shanghai
53. Yu WS (1998) Robust strictly positive real synthesis and robust stability anal-
ysis. PhD Thesis, Peking University, Beijing, P. R. China
54. Yu WS, Huang L (1999) A necessary and sufficient conditions on robust SPR
stabilization for low degree systems. Chinese Science Bulletin 44:517–520
55. Yu WS, Wang L (1999) Some remarks on the definition of strict positive realness
of transfer Functions. In: Proc Chinese Conference on Decision and Control,
Shenyang, P. R. China, 135–139
56. Yu WS, Wang L (2000) Design of strictly positive real transfer functions. In:
Proc IFAC Symposium on Computer Aided Control Systems Design, Salford,
UK
57. Yu WS, Wang L (2001) Anderson’s claim on fourth-order SPR synthesis is true.
IEEE Trans Circuits Syst Part I 48:506–509
58. Yu WS, Wang L (2001) Robust SPR synthesis for fourth-order convex combi-
nations. Progress in Natural Science 11:461–467
59. Yu WS, Wang L (2001) Robust strictly positive real synthesis for convex com-
bination of the fifth-order polynomials. In: Proc IEEE Symposium on Circuits
and Systems Conference, Sydney, Australia, 739-742
60. Yu WS, Wang L (2003) Robust strictly positive real synthesis for convex com-
bination of the sixth-order polynomials. In: Proc American Control Conference,
Denver, CO, 3840–3845
61. Yu WS, Wang L, Ackermann J (2003) Solution to the general robust strictly
positive real synthesis problem for polynomial segments. In: Proc 2003 Euro-
pean Control Conference, Cambridge, UK
62. Yu WS, Wang L, Ackermann J (2004) Robust strictly positive real synthesis
problem for polynomial families of arbitrary order. Science in China (F) 47:475–
489



---


11 Design of Robust Strictly Positive Real Transfer Functions
341

63. Yu WS, Wang L, Tan M (1999) Complete characterization of strictly positive
realness regions in coefficient space. In: Proc IEEE Hong Kong Symposium on
Robotics and Control, Hong Kong, P. R. China, 259–264
64. Yu WS, Wang L, Xiang Y (2003) Robust strictly positive real synthesis of
polynomial segments for discrete time systems. In: Proc 42nd IEEE Conference
on Decision and Control, Maui, HI, 622–627



---


