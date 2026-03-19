# Chapter 1: Matrix Lie Groups

**Source:** Lie Groups, Lie Algebras, and Representations  
**Author:** Brian C. Hall  
**Pages:** 15-42  
**Extracted:** 2026-03-18

---

## 📋 목차

- 1.1 Definitions
- 1.2 Examples
  - 1.2.1 General and Special Linear Groups
  - 1.2.2 Unitary and Orthogonal Groups
  - 1.2.3 Generalized Orthogonal and Lorentz Groups
  - 1.2.4 Symplectic Groups
  - 1.2.5 The Euclidean and Poincaré Groups
  - 1.2.6 The Heisenberg Group
  - 1.2.7 The Groups R, C, S¹, R, and Rⁿ
  - 1.2.8 The Compact Symplectic Group
- 1.3 Topological Properties
  - 1.3.1 Compactness
  - 1.3.2 Connectedness
  - 1.3.3 Simple Connectedness
  - 1.3.4 The Topology of SO(3)
- 1.4 Homomorphisms
- 1.5 Lie Groups
- 1.6 Exercises

---

## 페이지 15

Chapter 1
Matrix Lie Groups
1.1
Deﬁnitions
A Lie group is, roughly speaking, a continuous group, that is, a group described
by several real parameters. In this book, we consider matrix Lie groups, which are
Lie groups realized as groups of matrices. As an example, consider the set of all
2  2 real matrices with determinant 1, customarily denoted SL.2I R/. Since the
determinant of a product is the product of the determinants, this set forms a group
under the operation of matrix multiplication. If we think of the set of all 2  2
matrices, with entries a; b; c; d, as R4, then SL.2I R/ is the set of points in R4 for
which the smooth function ad  bc has the value 1.
Suppose f is a smooth function on Rk and we consider the set E where f .x/
equals some constant value c. If, at each point x0 in E, at least one of the partial
derivatives of f is nonzero, then the implicit function theorem tells us that we can
solve the equation f .x/ D c near x0 for one of the variables as a function of the
other k  1 variables. Thus, E is a smooth “surface” (or embedded submanifold) in
Rk of dimension k  1. In the case of SL.2I R/ inside R4, we note that the partial
derivatives of adbc with respect to a, b, c, and d are d, c, b, and a, respectively.
Thus, at each point where ad  bc D 1, at least one of these partial derivatives is
nonzero, and we conclude that SL.2I R/ is a smooth surface of dimension 3. Thus,
SL.2I R/ is a Lie group of dimension 3.
For other groups of matrices (such as the ones we will encounter later in
this section), one could use a similar approach. The analysis is, however, more
complicated because most of the groups are deﬁned by setting several different
A previous version of this book was inadvertently published without the middle initial of the
author’s name as “Brian Hall”. For this reason an erratum has been published, correcting the
mistake in the previous version and showing the correct name as Brian C. Hall (see DOI http://
dx.doi.org/10.1007/978-3-319-13467-3_14). The version readers currently see is the corrected
version. The Publisher would like to apologize for the earlier mistake.
© Springer International Publishing Switzerland 2015
B.C. Hall, Lie Groups, Lie Algebras, and Representations, Graduate
Texts in Mathematics 222, DOI 10.1007/978-3-319-13467-3_1
3


---

## 페이지 16

4
1
Matrix Lie Groups
smooth functions equal to constants. One therefore has to check that these functions
are “independent” in the sense of the implicit function theorem, which means that
their gradient vectors have to be linearly independent at each point in the group.
We will use an alternative approach that makes all such analysis unnecessary.
We consider groups G of matrices that are closed in the sense of Deﬁnition 1.4. To
each such G, we will associate in Chapter 3 a “Lie algebra” g, which is a real vector
space. A general result (Corollary 3.45) will then show that G is a smooth manifold
whose dimension is equal the dimension of g as a vector space.
This chapter makes use of various standard results from linear algebra, which are
summarized in Appendix A.
Deﬁnition 1.1. The general linear group over the real numbers, denoted
GL.nI R/, is the group of all n  n invertible matrices with real entries. The
general linear group over the complex numbers, denoted GL.nI C/, is the group of
all n  n invertible matrices with complex entries.
Deﬁnition 1.2. Let Mn.C/ denote the space of all n  n matrices with complex
entries.
We may identify Mn.C/ with Cn2 and use the standard notion of convergence in
Cn2: Explicitly, this means the following.
Deﬁnition 1.3. Let Am be a sequence of complex matrices in Mn.C/. We say that
Am converges to a matrix A if each entry of Am converges (as m ! 1) to the
corresponding entry of A (i.e., if .Am/jk converges to Ajk for all 1  j; k  n).
We now consider subgroups of GL.nI C/, that is, subsets G of GL.nI C/ such
that the identity matrix is in G and such that for all A and B in G, the matrices AB
and A1 are also in G.
Deﬁnition 1.4. A matrix Lie group is a subgroup G of GL.nI C/ with the
following property: If Am is any sequence of matrices in G, and Am converges to
some matrix A, then either A is in G or A is not invertible.
The condition on G amounts to saying that G is a closed subset of GL.nI C/.
(This does not necessarily mean that G is closed in Mn.C/.) Thus, Deﬁnition 1.4
is equivalent to saying that a matrix Lie group is a closed subgroup of GL.nI C/.
Throughout the book, all topological properties of a matrix Lie group G will be
considered with respect to the topology G inherits as a subset of Mn.C/ Š Cn2.
The condition that G be a closed subgroup, as opposed to merely a subgroup,
should be regarded as a technicality, in that most of the interesting subgroups of
GL.nI C/ have this property. Most of the matrix Lie groups G we will consider
have the stronger property that if Am is any sequence of matrices in G, and Am
converges to some matrix A, then A 2 G (i.e., that G is closed in Mn.C/).
An example of a subgroup of GL.nI C/ which is not closed (and hence is not a
matrix Lie group) is the set of all nn invertible matrices with rational entries. This
set is, in fact, a subgroup of GL.nI C/, but not a closed subgroup. That is, one can


---

## 페이지 17

1.2
Examples
5
Fig. 1.1 A small portion of the group G inside NG (left) and a larger portion (right)
(easily) have a sequence of invertible matrices with rational entries converging to an
invertible matrix with some irrational entries. (In fact, every real invertible matrix is
the limit of some sequence of invertible matrices with rational entries.)
Another example of a group of matrices which is not a matrix Lie group is the
following subgroup of GL.2I C/. Let a be an irrational real number and let
G D
  eit 0
0 eita
ˇˇˇˇ t 2 R

:
(1.1)
Clearly, G is a subgroup of GL.2I C/. According to Exercise 10, the closure of G is
the group
NG D
 ei
0
0 ei
ˇˇˇˇ ;  2 R

:
The group G inside NG is known as an “irrational line in a torus”; see Figure 1.1.
1.2
Examples
Mastering the subject of Lie groups involves not only learning the general theory
but also familiarizing oneself with examples. In this section, we introduce some
of the most important examples of (matrix) Lie groups. Among these are the
classical groups, consisting of the general and special linear groups, the unitary
and orthogonal groups, and the symplectic groups. The classical groups, and their
associated Lie algebras, will be key examples in Parts II and III of the book.


---

## 페이지 18

6
1
Matrix Lie Groups
1.2.1
General and Special Linear Groups
The general linear groups (over R or C) are themselves matrix Lie groups. Of
course, GL.nI C/ is a subgroup of itself. Furthermore, if Am is a sequence of
matrices in GL.nI C/ and Am converges to A, then by the deﬁnition of GL.nI C/,
either A is in GL.nI C/, or A is not invertible.
Moreover, GL.nI R/ is a subgroup of GL.nI C/, and if Am 2 GL.nI R/ and Am
converges to A, then the entries of A are real. Thus, either A is not invertible or
A 2 GL.nI R/.
The special linear group (over R or C) is the group of n  n invertible matrices
(with real or complex entries) having determinant one. Both of these are subgroups
of GL.nI C/. Furthermore, if An is a sequence of matrices with determinant one and
An converges to A, then A also has determinant one, because the determinant is a
continuous function. Thus, SL.nI R/ and SL .nI C/ are matrix Lie groups.
1.2.2
Unitary and Orthogonal Groups
An n  n complex matrix A is said to be unitary if the column vectors of A are
orthonormal, that is, if
n
X
lD1
AljAlk D ıjk:
(1.2)
We may rewrite (1.2) as
n
X
lD1
.A/jlAlk D ıjk;
(1.3)
where ıjk is the Kronecker delta, equal to 1 if j D k and equal to zero if j ¤ k.
Here A is the adjoint of A, deﬁned by
.A/jk D Akj:
Equation (1.3) says that AA D I; thus, we see that A is unitary if and only if
A D A1. In particular, every unitary matrix is invertible.
The adjoint operation on matrices satisﬁes .AB/ D BA. From this, we can
see that if A and B are unitary, then
.AB/.AB/ D BAAB D B1A1AB D I;
showing that AB is also unitary. Furthermore, since .AA1/ D I  D I, we see that
.A1/A D I, which shows that .A1/ D .A/1. Thus, if A is unitary, we have


---

## 페이지 19

1.2
Examples
7
.A1/A1 D .A/1A1 D .AA/1 D I;
showing that A1 is again unitary.
Thus, the collection of unitary matrices is a subgroup of GL.nI C/. We call this
group the unitary group and we denote it by U.n/. We may also deﬁne the special
unitary group SU.n/, the subgroup of U.n/ consisting of unitary matrices with
determinant 1. It is easy to check that both U.n/ and SU.n/ are closed subgroups of
GL.nI C/ and thus matrix Lie groups.
Meanwhile, let h; i denote the standard inner product on Cn, given by
hx; yi D
X
j
xj yj :
(Note that we put the conjugate on the ﬁrst factor in the inner product.) By
Proposition A.8, we have
hx; Ayi D hAx; yi
for all x; y 2 Cn. Thus,
hAx; Ayi D hAAx; yi ;
from which we can see that if A is unitary, then A preserves the inner product on
Cn, that is,
hAx; Ayi D hx; yi
for all x and y. Conversely, if A preserves the inner product, we must have
hAAx; yi D hx; yi for all x; y. It is not hard to see that this condition holds only
if AA D I. Thus, an equivalent characterization of unitarity is that A is unitary if
and only if A preserves the standard inner product on Cn.
Finally, for any matrix A, we have that det A D det A. Thus, if A is unitary, we
have
det.AA/ D jdet Aj2 D det I D 1:
Hence, for all unitary matrices A, we have jdet Aj D 1.
In a similar fashion, an n  n real matrix A is said to be orthogonal if the
column vectors of A are orthonormal. As in the unitary case, we may give equivalent
versions of this condition. The only difference is that if A is real, A is the same as
the transpose Atr of A, given by
.Atr/jk D Akj:


---

## 페이지 20

8
1
Matrix Lie Groups
Thus, A is orthogonal if and only if Atr D A1, and this holds if and only if A
preserves the inner product on Rn. Since det.Atr/ D det A, if A is orthogonal, we
have
det.AtrA/ D det.A/2 D det.I/ D 1;
so that det.A/ D ˙1. The collection of all orthogonal matrices forms a closed
subgroup of GL.nI C/, which we call the orthogonal group and denote by O.n/.
The set of nn orthogonal matrices with determinant one is the special orthogonal
group, denoted SO.n/. Geometrically, elements of SO.n/ are rotations, while the
elements of O.n/ are either rotations or combinations of rotations and reﬂections.
Consider now the bilinear form .; / on Cn deﬁned by
.x; y/ D
X
j
xj yj :
(1.4)
This form is not an inner product (Sect. A.6) because, for example, it is symmetric
rather than conjugate-symmetric. The set of all n  n complex matrices A which
preserve this form (i.e., such that .Ax; Ay/ D .x; y/ for all x; y 2 Cn) is the complex
orthogonal group O.nI C/, and it is a subgroup of GL.nI C/. Since there are no
conjugates in the deﬁnition of the form .; /, we have
.x; Ay/ D .Atrx; y/;
for all x; y 2 Cn, where on the right-hand side of the above relation, we have
Atr rather than A. Repeating the arguments for the case of O.n/, but now allowing
complex entries in our matrices, we ﬁnd that an nn complex matrix A is in O.nI C/
if and only if AtrA D I, that O.nI C/ is a matrix Lie group, and that det A D ˙1
for all A in O.nI C/. Note that O.nI C/ is not the same as the unitary group U.n/.
The group SO.nI C/ is deﬁned to be the set of all A in O.nI C/ with det A D 1 and
it is also a matrix Lie group.
1.2.3
Generalized Orthogonal and Lorentz Groups
Let n and k be positive integers, and consider RnCk. Deﬁne a symmetric bilinear
form Œ; n;k on RnCk by the formula
Œx; yn;k D x1y1 C    C xnyn  xnC1ynC1      xnCkynCk
(1.5)
The set of .nCk/.nCk/ real matrices A which preserve this form (i.e., such that
ŒAx; Ayn;k D Œx; yn;k for all x; y 2 RnCk) is the generalized orthogonal group
O.nI k/. It is a subgroup of GL.n C kI R/ and a matrix Lie group (Exercise 1). Of
particular interest in physics is the Lorentz group O.3I 1/. We also deﬁne SO.nI k/
to be the subgroup of O.nI k/ consisting of elements with determinant 1.


---

## 페이지 21

1.2
Examples
9
If A is an .n C k/  .n C k/ real matrix, let A.j/ denote the j th column vector
of A, that is,
A.j/ D
0
B@
A1;j
:::
AnCk;j
1
CA :
Note that A.j/ is equal to Aej , that is, the result of applying A to the j th standard
basis element ej . Then A will belong to O.nI k/ if and only if ŒAej ; Ael D Œej ; el
for all 1  j ,l  n C k. Explicitly, this means that A 2 O.nI k/ if and only if the
following conditions are satisﬁed:

A.j/; A.l/
n;k D
0
j ¤ l;

A.j/; A.j/
n;k D
1
1  j  n;

A.j/; A.j/
n;k D 1
n C 1  j  n C k:
(1.6)
Let g denote the .nCk/.nCk/ diagonal matrix with ones in the ﬁrst n diagonal
entries and minus ones in the last k diagonal entries:
g D
0
BBBBBBBBB@
1
:::
1
1
:::
1
1
CCCCCCCCCA
:
Then A is in O.nI k/ if and only if AtrgA D g (Exercise 1). Taking the determinant
of this equation gives .det A/2 det g D det g, or (det A/2 D 1. Thus, for any A in
O.nI k/, det A D ˙1.
1.2.4
Symplectic Groups
Consider the skew-symmetric bilinear form B on R2n deﬁned as follows:
!.x; y/ D
n
X
jD1
.xj ynCj  xnCj yj /:
(1.7)
The set of all 2n  2n real matrices A which preserve ! (i.e., such that !.Ax; Ay/ D
!.x; y/ for all x; y 2 R2n) is the real symplectic group Sp.nI R/, and it is a closed
subgroup of GL.2nI R/. (Some authors refer to the group we have just deﬁned as
Sp.2nI R/ rather than Sp.nI R/.) If  is the 2n  2n matrix


---

## 페이지 22

10
1
Matrix Lie Groups
 D
 0 I
I 0

;
(1.8)
then
!.x; y/ D hx; yi :
From this, it is not hard to show that a 2n  2n real matrix A belongs to Sp.nI R/ if
and only if
 Atr D A1:
(1.9)
(See Exercise 2.) Taking the determinant of this identity gives det A D .det A/1,
i.e., .det A/2 D 1. This shows that det A D ˙1, for all A 2 Sp.nI R/. In fact,
det A D 1 for all A 2 Sp.nI R/, although this is not obvious.
One can deﬁne a bilinear form ! on C2n by the same formula as in (1.7) (with
no conjugates). Over C, we have the relation
!.z; w/ D .z; w/;
where .; / is the complex bilinear form in (1.4). The set of 2n2n complex matrices
which preserve this form is the complex symplectic group Sp.nI C/. A 2n  2n
complex matrix A is in Sp.nI C/ if and only if (1.9) holds. (Note: This condition
involves Atr, not A.) Again, we can easily show that each A 2 Sp.nI C/ satisﬁes
det A D ˙1 and, again, it is actually the case that det A D 1. Finally, we have the
compact symplectic group Sp.n/ deﬁned as
Sp.n/ D Sp .nI C/ \ U.2n/:
That is to say, Sp.n/ is the group of 2n  2n matrices that preserve both the inner
product and the bilinear form !. For more information about Sp.n/, see Sect. 1.2.8.
1.2.5
The Euclidean and Poincaré Groups
The Euclidean group E.n/ is the group of all transformations of Rn that can be
expressed as a composition of a translation and an orthogonal linear transformation.
We write elements of E.n/ as pairs fx; Rg with x 2 Rn and R 2 O.n/, and we let
fx; Rg act on Rn by the formula
fx; Rg y D Ry C x:
Since
fx1; R1gfx2; R2gy D R1.R2y C x2/ C x1 D R1R2y C .x1 C R1x2/;


---

## 페이지 23

1.2
Examples
11
the product operation for E.n/ is the following:
fx1; R1gfx2; R2g D fx1 C R1x2; R1R2g:
(1.10)
The inverse of an element of E.n/ is given by
fx; Rg1 D fR1x; R1g:
The group E.n/ is not a subgroup of GL.nI R/, since translations are not linear
maps. However, E.n/ is isomorphic to the (closed) subgroup of GL.n C 1I R/
consisting of matrices of the form
0
BBB@
x1
R
:::
xn
0    0 1
1
CCCA ;
(1.11)
with R 2 O.n/. (The reader may easily verify that matrices of the form (1.11)
multiply according to the formula in (1.10).)
We similarly deﬁne the Poincaré group P.nI 1/ (also known as the inhomoge-
neous Lorentz group) to be the group of all transformations of RnC1 of the form
T D TxA
with x 2 RnC1 and A 2 O.nI 1/. This group is isomorphic to the group of .nC2/
.n C 2/ matrices of the form
0
BBB@
x1
A
:::
xnC1
0    0
1
1
CCCA
(1.12)
with A 2 O.nI 1/.
1.2.6
The Heisenberg Group
The set of all 3  3 real matrices A of the form
A D
0
@
1 a b
0 1 c
0 0 1
1
A ;
(1.13)


---

## 페이지 24

12
1
Matrix Lie Groups
where a, b, and c are arbitrary real numbers, is the Heisenberg group. It is easy to
check that the product of two matrices of the form (1.13) is again of that form, and,
clearly, the identity matrix is of the form (1.13). Furthermore, direct computation
shows that if A is as in (1.13), then
A1 D
0
@
1 a ac  b
0
1
c
0
0
1
1
A :
Thus, H is a subgroup of GL.3I R/. The Heisenberg group is a model for the
Heisenberg–Weyl commutation relations in physics and also serves as a illumi-
nating example for the Baker–Campbell–Hausdorff formula (Sect. 5.2). See also
Exercise 8.
1.2.7
The Groups R, C, S 1, R, and Rn
Several important groups which are not deﬁned as groups of matrices can be
thought of as such. The group R of non-zero real numbers under multiplication is
isomorphic to GL.1I R/. Similarly, the group C of nonzero complex numbers under
multiplication is isomorphic to GL.1I C/ and the group S1 of complex numbers with
absolute value one is isomorphic to U.1/.
The group R under addition is isomorphic to GL.1I R/C (11 real matrices with
positive determinant) via the map x ! Œex. The group Rn (with vector addition) is
isomorphic to the group of diagonal real matrices with positive diagonal entries, via
the map
.x1; : : : ; xn/ !
0
B@
ex1
0
:::
0
exn
1
CA .
1.2.8
The Compact Symplectic Group
Of the groups introduced in the preceding subsections, the compact symplectic
group Sp.n/ WD Sp.nI C/ \ U.2n/ is the most mysterious. In this section, we
attempt to understand the structure of Sp.n/ and to show that it can be understood
as being the “unitary group over the quaternions.”
Since the deﬁnition of Sp.n/ involves unitarity, it is convenient to express the
bilinear form ! on C2n in terms of the inner product h; i, rather than in terms of the
bilinear form .; /, as we did in Sect. 1.2.4. To this end, deﬁne a conjugate-linear
map J W C2n ! C2n by
J.˛; ˇ/ D . Nˇ; N˛/;


---

## 페이지 25

1.2
Examples
13
where ˛ and ˇ are in Cn and .˛; ˇ/ is in C2n. We can easily check that for all
z; w 2 C2n, we have
!.z; w/ D hJ z; wi :
Recall that we take our inner product to be conjugate linear in the ﬁrst factor; since
J is also conjugate linear, hJ z; wi is actually linear in z. We may easily check that
hJ z; wi D hz; J wi D  hJ w; zi
for all z; w 2 C2n and that
J 2 D I:
Proposition 1.5. If U belongs to U.2n/ then U belongs to Sp.n/ if and only if U
commutes with J .
Proof. Fix some U in U.2n/. Then for z and w in C2n, we have, on the one hand,
!.Uz; Uw/ D hJUz; Uwi D hU JUz; wi D
˝
U 1JUz; w
˛
;
and, on the other hand,
!.z; w/ D hJz; wi :
From this it is easy to check that U preserves ! if and only if
U 1JU D J;
which is equivalent to JU D UJ.
ut
The preceding result can be used to give a different perspective on the deﬁnition
of Sp.n/, as follows. The quaternion algebra H is the four-dimensional associative
algebra over R spanned by elements 1 (the identity), i, j, and k satisfying
i2 D j2 D k2 D 1
and
ij D kI
ji D kI
jk D iI
kj D iI
ki D jI
ik D j:


---

## 페이지 26

14
1
Matrix Lie Groups
We may realize the quaternion algebra inside M2.C/ by identifying 1 with the
identity matrix and setting
i D
 i
0
0 i

I
j D

0 1
1 0

I
k D
0 i
i 0

:
The algebra H is then the space of real linear combinations of I, i, j, and k.
Now, since J is conjugate linear, we have
J.iz/ D iJ.z/
for all z 2 C2n; that is, iJ D J i. Thus, if we deﬁne K to be iJ, we have
K2 D iJiJ D J.i/2J D J 2 D I;
and one can easily check that iI, J , and K satisfy the same commutation relations
as i, j, and k. We can therefore make C2n into a “vector space” over the
noncommutative algebra H by setting
i  z D iz
j  z D Jz
k  z D iJz:
Now, if U belongs to Sp.n/, then U commutes with multiplication by i and with
J (Proposition 1.5) and thus, also, with K WD iJ. Thus, U is actually “quaternion
linear.” A 2n2n matrix U therefore belongs to Sp.n/ if and only if U is quaternion
linear and preserves the norm. Thus, we may think of Sp.n/ as the “unitary group
over the quaternions.” The compact symplectic group then ﬁts naturally with the
orthogonal groups (norm-preserving maps over R) and the unitary groups (norm-
preserving maps over C).
Every U 2 U.2n/ has an orthonormal basis of eigenvectors, with eigenvalues
having absolute value 1. We now determine the additional properties the eigenvec-
tors and eigenvalues must satisfy in order for U to be in Sp.n/ D U.2n/\Sp.nI C/.
Theorem 1.6. If U 2 Sp.n/, then there exists an orthonormal basis u1; : : : ; un,
v1; : : : vn for C2n such that the following properties hold: First, J uj D vj ; second,
for some real numbers 1; : : : ; n, we have
U uj D eij uj
Uvj D eij vj I


---

## 페이지 27

1.2
Examples
15
and third,
!.uj ; uk/ D !.vj ; vk/ D 0
!.uj ; vk/ D ıjk:
Conversely, if there exists an orthonormal basis with these properties, U belongs
to Sp.n/.
Lemma 1.7. Suppose V is a complex subspace of C2n that is invariant under the
conjugate-linear map J . Then the orthogonal complement V ? of V (with respect
to the inner product h; i) is also invariant under J . Furthermore, V and V ? are
orthogonal with respect to !; that is,
!.z; w/ D 0
for all z 2 V and w 2 V ?.
Proof. If w 2 V ? then for all z 2 V , we have
hJw; zi D  hJz; wi D 0;
because J z is again in V . Thus, V ? is invariant under J . Then if z 2 V and w 2 V ?,
we have
!.z; w/ D hJ z; wi D 0;
because J z is again in V .
ut
Proof of Theorem 1.6. Consider U in Sp.nI C/ \ U.2n/, choose an eigenvector for
U , normalized to be a unit vector, and call it u1. Since U preserves the norms of
vectors, the eigenvalue 1 for u1 must be of the form ei1, for some 1 2 R. If we set
v1 D J u1, then since J is conjugate linear and commutes with U (Proposition 1.5),
we have
Uv1 D J.Uu1/ D J.ei1u1/ D ei1v1:
That is to say, v1 is an eigenvector for U with eigenvalue ei1. Furthermore,
hv1; u1i D hJ u1; u1i D !.u1; u1/ D 0;
since ! is a skew-symmetric form. On the other hand,
!.u1; v1/ D hJ u1; v1i D hJu1; Ju1i D 1;
since J preserves the magnitude of vectors.
Now, since J 2 D I, we can easily check that the span V of u1 and v1 D J u1
is invariant under J . Thus, by Lemma 1.7, V ? is also invariant under J and is


---

## 페이지 28

16
1
Matrix Lie Groups
!-orthogonal to V . Meanwhile, V is invariant under both U and U  D U 1.
Thus, by Proposition A.10, V ? is invariant under both U  D U and U . Since
U preserves V ?, the restriction of U to V ? will have an eigenvector, which we
can normalize to be a unit vector and call u2. If we let v2 D J u2, then we
have all the same properties for u2 and v2 as for u1 and v1. Furthermore, u2 and
v2 are orthogonal—with respect to both h; i and !.; /—to u1 and v1. We can
then proceed on in a similar fashion to obtain the full set of vectors u1; : : : ; un
and v1; : : : ; vn. (If u1; : : : ; uk and v1; : : : ; vk have been chosen, we take ukC1 and
vkC1 WD J ukC1 in the orthogonal complement of the span of u1; : : : ; uk and
v1; : : : ; vk.)
The other direction of the theorem is left to the reader (Exercise 6).
ut
1.3
Topological Properties
In this section, we investigate three important topological properties of matrix Lie
groups, each of which is satisﬁed by some groups but not others.
1.3.1
Compactness
The ﬁrst property we consider is compactness.
Deﬁnition 1.8. A matrix Lie group G  GL.nI C/ is said to be compact if it is
compact in the usual topological sense as a subset of Mn.C/ Š R2n2.
In light of the Heine–Borel theorem (Theorem 2.41 in [Rud1]), a matrix Lie
group G is compact if and only if it is closed (as a subset of Mn.C/, not just as a
subset of GL.nI C/) and bounded. Explicitly, this means that G is compact if and
only if (1) whenever Am 2 G and Am ! A, then A is in G, and (2) there exists a
constant C such that for all A 2 G, we have
ˇˇAjk
ˇˇ  C for all 1  j; k  n.
The following groups are compact: O.n/ and SO.n/, U.n/ and SU.n/, and
Sp.n/. Each of these groups is easily seen to be closed in Mn.C/ and each satisﬁes
the bound
ˇˇAjk
ˇˇ  1, since in each case, the columns of A 2 G are required to
be unit vectors. Most of the other groups we have considered are noncompact. The
special linear group SL.nI R/, for example, is unbounded (except in the trivial case
n D 1), because for all m ¤ 0, the matrix
Am D
0
BBBBB@
m
1
m
1
:::
1
1
CCCCCA
has determinant one.


---

## 페이지 29

1.3
Topological Properties
17
1.3.2
Connectedness
The second property we consider is connectedness.
Deﬁnition 1.9. A matrix Lie group G is said to be connected if for all A and B in
G, there exists a continuous path A.t/, a  t  b, lying in G with A.a/ D A and
A.b/ D B. For any matrix Lie group G, the identity component of G, denoted G0,
is the set of A 2 G for which there exists a continuous path A.t/, a  t  b, lying
in G with A.a/ D I and A.b/ D A.
The property we have called “connected” in Deﬁnition 1.9 is what is called
path connected in topology, which is not (in general) the same as connected.
However, we will eventually prove that a matrix Lie group is connected (in the
usual topological sense) if and only if it is path-connected. Thus, in a slight abuse
of terminology, we shall continue to refer to the above property as connectedness.
(See the remarks following Corollary 3.45.)
To show that a matrix Lie group G is connected, it sufﬁces to show that each
A 2 G can be connected to the identity by a continuous path lying in G.
Proposition 1.10. If G is a matrix Lie group, the identity component G0 of G is a
normal subgroup of G.
We will see in Sect. 3.7 that G0 is closed and hence a matrix Lie group.
Proof. If A and B are any two elements of G0, then there are continuous paths A.t/
and B.t/ connecting I to A and to B in G. Then the path A.t/B.t/ is a continuous
path connecting I to AB in G, and .A.t//1 is a continuous path connecting I to
A1 in G. Thus, both AB and A1 belong to G0, showing that G0 is a subgroup of G.
Now suppose A is in G0 and B is any element of G. Then there is a continuous path
A.t/ connecting I to A in G, and the path BA.t/B1 connects I to BAB1 in G.
Thus, BAB1 2 G0, showing that G0 is normal.
ut
Note that because matrix multiplication and matrix inversion are continuous on
GL.nI C/, it follows that if A.t/ and B.t/ are continuous, then so are A.t/B.t/
and A.t/1. The continuity of the matrix product is obvious. The continuity of
the inverse follows from the formula for the inverse in terms of cofactors; this
formula is continuous as long as we remain in the set of invertible matrices where
the determinant in the denominator is nonzero.
Proposition 1.11. The group GL.nI C/ is connected for all n  1.
Proof. We make use of the result that every matrix is similar to an upper triangular
matrix (Theorem A.4). That is to say, we can express any A 2 Mn.C/ in the form
A D CBC1, where
B D
0
B@
1

:::
0
n
1
CA :


---

## 페이지 30

18
1
Matrix Lie Groups
If A is invertible, each j must be nonzero. Let B.t/ be obtained by multiplying the
part of B above the diagonal by .1  t/, for 0  t  1, and let A.t/ D CB.t/C 1.
Then A.t/ is a continuous path lying in GL.nI C/ which starts at A and ends at
CDC1, where D is the diagonal matrix with diagonal entries 1; : : : ; n. We can
now deﬁne paths j .t/ connecting j to 1 in C as t goes from 1 to 2, and we can
deﬁne A.t/ on the interval 1  t  2 by
A.t/ D C
0
B@
1.t/
0
:::
0
n.t/
1
CA C 1:
Then A.t/, 0  t  2, is a continuous path in GL.nI C/ connecting A to I.
ut
An alternative proof of this result is given in Exercise 12.
Proposition 1.12. The group SL.nI C/ is connected for all n  1.
Proof. The proof is almost the same as for GL.nI C/, except that we must make
sure our path connecting A 2 SL.nI C/ to I lies entirely in SL.nI C/. We can
ensure this by choosing n.t/, in the second part of the preceding proof, to be equal
to .1.t/    n1.t//1.
ut
Proposition 1.13. The groups U.n/ and SU.n/ are connected, for all n  1.
Proof. By Theorem A.3, every unitary matrix has an orthonormal basis of eigen-
vectors, with eigenvalues having absolute value 1. Thus, each U 2 U.n/ can be
written as U1DU 1
1 , where U1 2 U.n/ and D is diagonal with diagonal entries
ei1; : : : ; ein. We may then deﬁne
U.t/ D U1
0
B@
ei.1t/1
0
:::
0
ei.1t/n
1
CA U 1
1 ;
0  t  1:
It is easy to see that U.t/ is in U.n/ for all t, and U.t/ connects U to I. A slight
modiﬁcation of this argument, as in the proof of Proposition 1.12, shows that SU.n/
is connected.
ut
The group SO.n/ is also connected; see Exercise 13.
1.3.3
Simple Connectedness
The last topological property we consider is simple connectedness.


---

## 페이지 31

1.3
Topological Properties
19
Deﬁnition 1.14. A matrix Lie group G is said to be simply connected if it is
connected and, in addition, every loop in G can be shrunk continuously to a point
in G.
More precisely, assume that G is connected. Then G is simply connected if for
every continuous path A.t/, 0  t  1, lying in G and with A.0/ D A.1/, there
exists a continuous function A.s; t/, 0  s; t  1, taking values in G and having
the following properties: (1) A.s; 0/ D A.s; 1/ for all s, (2) A.0; t/ D A.t/, and (3)
A.1; t/ D A.1; 0/ for all t.
One should think of A.t/ as a loop and A.s; t/ as a family of loops, parameterized
by the variable s which shrinks A.t/ to a point. Condition 1 says that for each
value of the parameter s, we have a loop; Condition 2 says that when s D 0 the
loop is the speciﬁed loop A.t/; and Condition 3 says that when s D 1 our loop
is a point. The condition of simple connectedness is important because for simply
connected groups, there is a particularly close relationship between the group and
the Lie algebra. (See Sect. 5.7.)
Proposition 1.15. The group SU.2/ is simply connected.
Proof. Exercise 5 shows that SU.2/ may be thought of (topologically) as the
three-dimensional sphere S3 sitting inside R4. It is well known that S3 is simply
connected; see, for example, Proposition 1.14 in [Hat].
ut
If a matrix Lie group G is not simply connected, the degree to which it fails to
be simply connected is encoded in the fundamental group of G. (See Sect. 13.1.)
Sections 13.2 and 13.3 analyze several additional examples. It is shown there, for
example, that SU.n/ is simply connected for all n.
1.3.4
The Topology of SO.3/
We conclude this section with an analysis of the topological structure of the group
SO.3/. We begin by describing real projective spaces.
Deﬁnition 1.16. The real projective space of dimension n, denoted RP n, is the
set of lines through the origin in RnC1. Since each line through the origin intersects
the unit sphere exactly twice, we may think of RP n as the unit sphere Sn with
“antipodal” points u and u identiﬁed.
Using the second description, we think of points in RP n as pairs fu; ug, with
u 2 Sn. There is a natural map  W Sn ! RP n, given by
.u/ D fu; ug:


---

## 페이지 32

20
1
Matrix Lie Groups
We may deﬁne a distance function on RP n by deﬁning
d.fu; ug; fv; vg/ D min.d.u; v/; d.u; v/; d.u; v/; d.u; v//
D min.d.u; v/; d.u; v//:
(The second equality holds because d.x; y/ D d.x; y/.) With this metric, RP n
is locally isometric to Sn, since if u and v are nearby points in Sn, we have
d.fu; ug; fv; vg/ D d.u; v/.
It is known that RP n is not simply connected. (See, for example, Example 1.43
in [Hat].) Indeed, suppose u is any unit vector in RnC1 and B.t/ is any path in Sn
connecting u to u. Then
A.t/ WD .B.t//
is a loop in RP n, and this loop cannot be shrunk continuously to a point in RP n.
To prove this claim, suppose that a map A.s; t/ as in Deﬁnition 1.14 exists. Then
A.s; t/ can be “lifted” to a continuous map B.s; t/ into Sn such that B.0; t/ D
B.t/ and such that A.s; t/ D .B.s; t//. (See Proposition 1.30 in [Hat].) Since
A.s; 0/ D A.s; 1/ for all s, we must have B.s; 0/ D ˙B.s; 1/. But by construction,
B.0; 0/ D B.0; 1/. If order for B.s; t/ to be continuous in s, we must then have
B.s; 0/ D B.s; 1/ for all s. It follows that B.1; t/ is a nonconstant path in Sn. It is
then easily veriﬁed that A.1; t/ D .B.1; t// cannot be constant, contradicting our
assumption about A.s; t/.
Let Dn denote the closed upper hemisphere in Sn, that is, the set of points u 2 Sn
with unC1  0. Then  maps Dn onto RP n, since at least one of u and u is in
Dn. The restriction of  to Dn is injective except on the equator, that is, the set of
u 2 Sn with unC1 D 0. If u is in the equator, then u is also in the equator, and
.u/ D .u/. Thus, we may also think of RP n as the upper hemisphere Dn, with
antipodal points on the equator identiﬁed (Figure 1.2).
We may now make one last identiﬁcation using the projection P of RnC1 onto
Rn. (That is to say, P is the map sending .x1; : : : ; xn; xnC1/ to .x1; : : : ; xn/.) The
restriction of P to Dn is a continuous bijection between Dn and the closed unit ball
Bn in Rn, with the equator in Dn mapping to the boundary of the ball. Thus, our
u
−u
Fig. 1.2 The space RP n is the upper hemisphere with antipodal points on the equator identiﬁed.
The indicated path from u to u corresponds to a loop in RP n that cannot be shrunk to a point


---

## 페이지 33

1.4
Homomorphisms
21
last model of RP n is the closed unit ball Bn  Rn, with antipodal points on the
boundary of Bn identiﬁed.
We now turn to a topological analysis of SO.3/.
Proposition 1.17. There is a continuous bijection between SO.3/ and RP 3.
Since RP 3 is not simply connected, it follows that SO.3/ is not simply
connected, either.
Proof. If v is a unit vector in R3, let Rv; be the element of SO.3/ consisting of
a “right-handed” rotation by angle  in the plane orthogonal to v. That is to say,
let v? denote the plane orthogonal to v and choose an orthonormal basis .u1; u2/
for v? in such a way that the linear map taking the orthonormal basis .u1; u2; v/
to the standard basis .e1; e2; e3/ has positive determinant. We use the basis .u1; u2/
to identify v? with R2, and the rotation is then in the counterclockwise direction
in R2. It is easily seen that Rv; is the same as Rv;. It is also not hard to show
(Exercise 14) that every element of SO.3/ can be expressed as Rv;, for some v and
 with     . Furthermore, we can arrange that 0     by replacing v
with v if necessary.
If R D I, then R D Rv;0 for any unit vector v. If R is a rotation by angle  about
some axis v, then R can be expressed both as Rv; and as Rv;. It is not hard to see
that if R ¤ I and R is not a rotation by angle , then R has a unique representation
as Rv; with 0 <  < .
Now let B3 denote the closed ball of radius  in R3 and consider the map ˆ W
B3 ! SO.3/ given by
ˆ.u/ D ROu;kuk;
u ¤ 0;
ˆ.0/ D I:
Here, Ou D u= kuk is the unit vector in the u-direction. The map ˆ is continuous, even
at I, since Rv; approaches the identity as  approaches zero, regardless of how v
is behaving. The discussion in the preceding paragraph shows that ˆ maps B3 onto
SO.3/. The map ˆ is injective except that “antipodal” points on the boundary of B3
have the same image: Rv; D Rv;. Thus, ˆ descends to a continuous, injective
map of RP 3 onto SO.3/. Since both RP 3 and SO.3/ are compact, Theorem 4.17
in [Rud1] tells us that the inverse map is also continuous, meaning that SO.3/ is
homeomorphic to RP 3.
ut
For a different approach to proving Proposition 1.17, see the discussion following
Proposition 1.19.
1.4
Homomorphisms
We now look at the notion of homomorphisms for matrix Lie groups.


---

## 페이지 34

22
1
Matrix Lie Groups
Deﬁnition 1.18. Let G and H be matrix Lie groups. A map ˆ from G to H is
called a Lie group homomorphism if (1) ˆ is a group homomorphism and (2) ˆ
is continuous. If, in addition, ˆ is one-to-one and onto and the inverse map ˆ1 is
continuous, then ˆ is called a Lie group isomorphism.
The condition that ˆ be continuous should be regarded as a technicality, in that it
is very difﬁcult to give an example of a group homomorphism between two matrix
Lie groups which is not continuous. In fact, if G D R and H D C, then any group
homomorphism from G to H which is even measurable (a very weak condition)
must be continuous. (See Exercise 17 in Chapter 9 of [Rud2].)
Note that the inverse of a Lie group isomorphism is continuous (by deﬁnition)
and a group homomorphism (by elementary group theory), and thus a Lie group
isomorphism. If G and H are matrix Lie groups and there exists a Lie group
isomorphism from G to H, then G and H are said to be isomorphic, and we write
G Š H.
The simplest interesting example of a Lie group homomorphism is the determi-
nant, which is a homomorphism of GL.nI C/ into C. Another simple example is
the map ˆ W R ! SO.2/ given by
ˆ./ D
cos   sin 
sin 
cos 

:
This map is clearly continuous, and calculation (using standard trigonometric
identities) shows that it is a homomorphism.
An important topic for us will be the relationship between the groups SU.2/ and
SO.3/, which are almost, but not quite, isomorphic. Speciﬁcally, we now show that
there exists a Lie group homomorphism ˆ W SU.2/ ! SO.3/ that is two-to-one and
onto. Consider the space V of all 2  2 complex matrices X which are self-adjoint
(i.e., X D X) and have trace zero. Elements of V are precisely the matrices of the
form
X D

x1
x2 C ix3
x2  ix3
x1

;
(1.14)
with x1; x2; x3 2 R. If we identify V with R3 by means of the coordinates x1, x2,
and x3 in (1.14), then the standard inner product on R3 can be computed as
hX1; X2i D 1
2trace.X1X2/:
That is to say,
1
2trace

x1
x2 C ix3
x2  ix3
x1
 
x0
1
x0
2 C ix0
3
x0
2  ix0
3
x0
1

D x1x0
1 C x2x0
2 C x3x0
3;
as one may easily check by direct calculation.


---

## 페이지 35

1.4
Homomorphisms
23
For each U 2 SU.2/, deﬁne a linear map ˆU W V ! V by
ˆU .X/ D UXU1:
Since U is unitary,
.UXU1/ D .U 1/XU D UXU1;
showing that UXU1 is again in V .
It is easy to see that ˆU1U2 D ˆU1ˆU2. Furthermore,
1
2trace..UX1U 1/.UX2U 1// D 1
2trace.UX1X2U 1/
D 1
2trace.X1X2/;
since the trace is invariant under conjugation. Thus, each ˆU preserves the inner
product trace.X1X2/=2 on V . It follows that the map U 7! ˆU is a homomorphism
of SU.2/ into the group of orthogonal linear transformations of V Š R3, that is, into
O.3/. Since SU.2/ is connected (Proposition 1.13), ˆU must actually lie in SO.3/
for all U 2 SU.2/. Thus, ˆ (i.e., the map U 7! ˆU ) is a homomorphism of SU.2/
into SO.3/, which is easily seen to be continuous. Since .I/X.I/1 D X, we
see that ˆI is the identity element of SO.3/.
Suppose, for example, that U is the matrix
U D
 ei=2
0
0
ei=2

:
Then by direct calculation, we obtain
U

x1
x2 C ix3
x2  ix3
x1

U 1 D

x0
1
x0
2 C ix0
3
x0
2  ix0
3
x0
1

;
(1.15)
where x0
1 D x1 and
x0
2 C ix0
3 D ei.x2 C ix3/
D .x2 cos   x3 sin / C i.x2 sin  C x3 cos /:
(1.16)
In this case, then, ˆU is a rotation by angle  in the .x2; x3/-plane. Note that even
though the diagonal entries of U are e˙i=2, the map ˆU is a rotation by angle ,
not =2.


---

## 페이지 36

24
1
Matrix Lie Groups
Proposition 1.19. The map U 7! ˆU is a 2-1 and onto map of SU.2/ to SO.3/,
with kernel equal to fI; Ig.
Since SU.2/ is homeomorphic to S3, the proposition gives another way of seeing
that SO.3/ is homeomorphic to RP 3, that is, S3 with antipodal points identiﬁed.
This result was obtained in a different way in Proposition 1.17.
It is not hard to show that ˆ is a “covering map” in the topological sense
(Section 1.3 of [Hat]). Since SU.2/ is simply connected (Proposition 1.15) and
the map is 2-1, it follows by the theory of covering maps (e.g., Theorem 1.38 in
[Hat]) that SO.3/ cannot be simply connected and, indeed, it must have fundamental
group Z=2. See Chapter 13 for general information about fundamental groups and
for a computation of the fundamental group of SO.n/, n > 2.
Proof. Exercise 16 shows that the kernel of ˆ is precisely the set fI; Ig. To see
that ˆ maps onto SO.3/, let R be a rotation of V Š R3. By Exercise 14, there exists
an “axis” X 2 V such that R is a rotation by some angle  in the plane orthogonal
to X. If we express X in the form
X D U0
x1
0
0 x1

U 1
0
with U0 2 U.2/, then the plane orthogonal to X in V is the space of matrices of the
form
X0 D U0

0
x2 C ix3
x2  ix3
0

U 1
0 :
(1.17)
If we now take
U D U0
ei=2
0
0
ei=2

U 1
0 ;
we can easily see that UXU1 D X. On the other hand, the calculations in (1.15)
and (1.16) show that UX0U 1 is of the same form as in (1.17), but with .x2; x3/
rotated by angle . Thus, ˆU is a rotation by angle  in the plane perpendicular to
X, showing that ˆU coincides with R.
ut
It is possible, if not terribly useful, to calculate ˆ explicitly. If you write an
element of SU.2/ as in Exercise 5, you (or your computer) may calculate
 ˛  Nˇ
ˇ
N˛
 
x1
x2 C ix3
x2  ix3
x1
 
N˛ Nˇ
ˇ ˛

D

x0
1
x0
2 C ix0
3
x0
2  ix0
3
x0
3



---

## 페이지 37

1.5
Lie Groups
25
explicitly. Then .x0
1; x0
2; x0
3/ will depend linearly on .x1; x2; x3/ and you can express
.x0
1; x0
2; x0
3/ as a matrix applied to .x1; x2; x3/, with the result that
ˆU D
0
@
j˛j2  jˇj2 2 Re.˛ˇ/
2 Im.˛ˇ/
2 Re.˛ Nˇ/ Re.˛2  ˇ2/ Im.ˇ2  ˛2/
2 Im.˛ Nˇ/ Im.˛2 C ˇ2/ Re.˛2 C ˇ2/
1
A :
If we take ˛ D ei=2 and ˇ D 0, we may see directly that ˆU is a rotation by angle
 in the .x2; x3/-plane, as we saw already in (1.15) and (1.16).
1.5
Lie Groups
A Lie group is a smooth manifold equipped with a group structure such that the
operations of group multiplication and inversion are smooth. As the terminology
suggests, every matrix Lie group is a Lie group. (See Corollary 3.45 in Chapter 3.)
The reverse is not true: Not every Lie group is isomorphic to a matrix Lie group.
Nevertheless, we have restricted our attention in this book to matrix Lie groups,
in order to minimize prerequisites and keep the discussion as concrete as possible.
Most of the interesting examples of Lie groups are, in any case, matrix Lie groups.
A manifold is an object M that looks locally like a piece of Rn. More precisely,
an n-dimensional manifold is a second-countable, Hausdorff topological space with
the property that each m 2 M has a neighborhood that is homeomorphic to an open
subset of Rn. A two-dimensional torus, for example, looks locally but not globally
like R2 and is, thus, a two-dimensional manifold. A smooth manifold is a manifold
M together with a collection of local coordinates covering M such that the change-
of-coordinates map between two overlapping coordinate systems is smooth.
Deﬁnition 1.20. A Lie group is a smooth manifold G which is also a group and
such that the group product
G  G ! G
and the inverse map G ! G are smooth.
Example 1.21. Let
G D R  R  S1 D
˚
.x; y; u/jx 2 R; y 2 R; u 2 S1  C

;
equipped with the group product given by
.x1; y1; u1/  .x2; y2; u2/ D .x1 C x2; y1 C y2; eix1y2u1u2/:
Then G is a Lie group.


---

## 페이지 38

26
1
Matrix Lie Groups
Proof. It is easily checked that this operation is associative; the product of three
elements with either grouping is
.x1 C x2 C x3; y1 C y2 C y3; ei.x1y2Cx1y3Cx2y3/u1u2u3/:
There is an identity element in G, namely e D .0; 0; 1/ and each element .x; y; u/
has an inverse given by .x; y; eixyu1/. Thus, G is, in fact, a group. Furthermore,
both the group product and the map that sends each element to its inverse are clearly
smooth, showing that G is a Lie group.
ut
Although there is nothing about matrices in the deﬁnition of the group G in
Example 1.21, we may still ask whether G is isomorphic to some matrix Lie group.
This turns out to be false. As shown in Sect. 4.8, there is no continuous, injective
homomorphism of G into any GL.nI C/. We conclude, then, that not every Lie group
is isomorphic to a matrix Lie group. Nevertheless, most of the interesting examples
of Lie groups are matrix Lie groups.
Let us now think brieﬂy about how we might show that every matrix Lie group is
a Lie group. We will prove in Sect. 3.7 that every matrix Lie group is an “embedded
submanifold” of Mn.C/ Š R2n2. The operations of matrix multiplication and
inversion are smooth on Mn.C/ (after restricting to the open subset of invertible
matrices in the case of inversion). Thus, the restriction of these operations to a matrix
Lie group G  Mn.C/ is also smooth, making G into a Lie group.
It is customary to call a map ˆ between two Lie groups a Lie group homo-
morphism if ˆ is a group homomorphism and ˆ is smooth, whereas we have
(in Deﬁnition 1.18) required only that ˆ be continuous. We will show, however,
that every continuous homomorphism between matrix Lie groups is automatically
smooth, so that there is no conﬂict of terminology. See Corollary 3.50 to Theo-
rem 3.42. Finally, we note that since every matrix Lie group G is a manifold, G
must be locally path connected. It then follows by a standard topological argument
that G is connected if and only if it is path connected.
1.6
Exercises
1. Let Œ; n;k be the symmetric bilinear form on RnCk deﬁned in (1.5). Let g be
the .n C k/  .n C k/ diagonal matrix with ﬁrst n diagonal entries equal to one
and last k diagonal entries equal to minus one:
g D
In
0
0 Ik

:
Show that for all x; y 2 RnCk,
Œx; yn;k D hx; gyi :
Show that a .n C k/  .n C k/ real matrix A belongs to O.nI k/ if and only if
gAtrg D A1.


---

## 페이지 39

1.6
Exercises
27
2. Let ! be the skew-symmetric bilinear form on R2n given by (1.7). Let  be the
2n  2n matrix
 D

0 I
I 0

:
Show that for all x; y 2 R2n, we have
!.x; y/ D hx; yi :
Show that a 2n  2n matrix A belongs to Sp.nI R/ if and only if Atr D
A1.
Note: A similar analysis applies to Sp.nI C/.
3. Show that the symplectic group Sp.1I R/  GL.2I R/ is equal to SL.2I R/.
Show that Sp.1I C/ D SL.2I C/ and that Sp.1/ D SU.2/.
4. Show that a matrix R belongs to SO.2/ if and only if it can be expressed in the
form
cos   sin 
sin 
cos 

for some  2 R. Show that a matrix R belongs to O.2/ if and only if it is of
one of the two forms:
A D
 cos   sin 
sin 
cos 

or
A D
cos 
sin 
sin   cos 

:
Hint: Recall that for A to be in O.2/, the columns of A must be orthonormal.
5. Show that if ˛ and ˇ are arbitrary complex numbers satisfying j˛j2 Cjˇj2 D 1,
then the matrix
A D
 ˛ ˇ
ˇ
˛

is in SU.2/. Show that every A 2 SU.2/ can be expressed in this form for a
unique pair .˛; ˇ/ satisfying j˛j2 C jˇj2 D 1.
6. Suppose U belongs to M2n.C/ and U has an orthonormal basis of eigenvectors
satisfying the conditions in Theorem 1.6. Show that U belongs to Sp.n/.
Hint: Start by showing that U is unitary. Then show that !.Uz; Uw/ D !.z; w/
if z and w belong to the basis u1; : : : ; un, v1; : : : ; vn.
7. Using Theorem 1.6, show that Sp.n/ is connected and that every element of
Sp.n/ has determinant 1.


---

## 페이지 40

28
1
Matrix Lie Groups
8. Determine the center Z.H/ of the Heisenberg group H. Show that the quotient
group H=Z.H/ is commutative.
9. Suppose a is an irrational real number. Show that the set Ea of numbers of the
form e2ina, n 2 Z, is dense in the unit circle S1.
Hint: Show that if we divide S1 into N equally sized “bins” of length 2=N,
there is at least one bin that contains inﬁnitely many elements of Ea. Then use
the fact that Ea is a subgroup of S1.
10. Let a be an irrational real number and let G be the following subgroup of
GL.2I C/:
G D
 eit 0
0 eita
ˇˇˇˇ t 2 R

:
Show that
G D
 ei
0
0 ei
ˇˇˇˇ ;  2 R

;
where G denotes the closure of the set G inside the space of 2  2 matrices.
Hint: Use Exercise 9.
11. A subset E of a matrix Lie group G is called discrete if for each A in E there
is a neighborhood U of A in G such that U contains no point in E except for
A. Suppose that G is a connected matrix Lie group and N is a discrete normal
subgroup of G. Show that N is contained in the center of G.
12. This problem gives an alternative proof of Proposition 1.11, namely that
GL.nI C/ is connected. Suppose A and B are invertible n  n matrices.
Show that there are only ﬁnitely many complex numbers  for which
det .A C .1  /B/ D 0. Show that there exists a continuous path A.t/
of the form A.t/ D .t/A C .1  .t//B connecting A to B and such that A.t/
lies in GL.nI C/. Here, .t/ is a continuous path in the plane with .0/ D 0
and .1/ D 1.
13. Show that SO.n/ is connected, using the following outline.
For the case n D 1, there is nothing to show, since a 1  1 matrix with
determinant one must be Œ1. Assume, then, that n  2. Let e1 denote the unit
vector with entries 1; 0; : : : ; 0 in Rn. For every unit vector v 2 Rn, show that
there exists a continuous path R.t/ in SO.n/ with R.0/ D I and R.1/v D e1.
(Thus, any unit vector can be “continuously rotated” to e1.)
Now, show that any element R of SO.n/ can be connected to a block-diagonal
matrix of the form
1
R1

with R1 2 SO.n  1/ and proceed by induction.


---

## 페이지 41

1.6
Exercises
29
14. If R is an element of SO.3/, show that R must have an eigenvector v with
eigenvalue 1. Show that R maps the plane orthogonal to v into itself. Conclude
that R is a rotation by some angle  around the “axis” v.
Hint: Since SO.3/  SU.3/, every (real or complex) eigenvalue of R must
have absolute value 1. Since, also, R is real, any nonreal eigenvalues of R come
in conjugate pairs.
15. Let R be an element of SO.n/.
(a) Suppose v 2 Cn is an eigenvector for R with eigenvalue  2 C, and suppose
 is not real. Let V  Rn be the two-dimensional span of .v C Nv/=2 and
.v  Nv/=.2i/. Show that V is invariant under R and that the restriction of R
to V has determinant 1.
(b) Suppose that a subspace V  Rn is invariant under both R and R1. Show
that the orthogonal complement V ? of V is also invariant under both R
and R1.
(c) Show that if n D 2k, there exists S 2 SO.n/ such that
R D S
0
BBBBB@
cos 1  sin 1
sin 1
cos 1
:::
cos k  sin k
sin k
cos k
1
CCCCCA
S1
and that if n D 2k C 1, there exists S 2 SO.n/ such that
R D S
0
BBBBBBBB@
cos 1  sin 1
sin 1
cos 1
:::
cos k  sin k
sin k
cos k
1
1
CCCCCCCCA
S1:
That is, in a suitable orthonormal basis, R is block diagonal with 22 blocks
of the indicated form, with a single 1  1 block if n is odd.
Hint: Show that the number of eigenvalues of R equal to 1 is even.
16. (a) Show that if a matrix A commutes with every matrix X of the form (1.14),
then A commutes with every element of M2.C/. Conclude that A must be
a multiple of the identity.
(b) Show that the kernel of the map U 7! ˆU in Proposition 1.19 is precisely
the set fI; Ig.


---

## 페이지 42

30
1
Matrix Lie Groups
17. Suppose G  GL.n1I C/ and H  GL.n2I C/ are matrix Lie groups and that
ˆ W G ! H is a Lie group homomorphism. Then the image of G under ˆ is a
subgroup of H and thus of GL.n2I C/. Is the image of G under ˆ necessarily a
matrix Lie group? Prove or give a counter-example.
18. Show that every continuous homomorphism ˆ from R to S1 is of the form
ˆ.x/ D eiax for some a 2 R.
Hint: Since ˆ is continuous, there is some " > 0 such that if jxj < ", then ˆ.x/
belongs to the right half of the unit circle.


---

