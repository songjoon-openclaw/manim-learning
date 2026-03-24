# Gelfand-Manin: Methods of Homological Algebra

## §I.3 Simplicial Topological Spaces & Eilenberg-Zilber Theorem (p33-36)

### Definition 3.1 (Bisimplicial Set)

**Bisimplicial set** (또는 **bisimplicial object**)은 카테고리 $\mathbf{Set}$에서의 **bisimplicial set**은 다음과 같이 정의된다냥:

$$X_{\bullet\bullet} = \{X_{mn}\}_{m,n \geq 0}$$

여기서 각 $X_{mn}$은 집합이며, 두 개의 상호 호환되는 simplicial 구조를 갖는다:

**수평 방향 simplicial 구조:**
- Face maps: $\partial_i^h: X_{mn} \to X_{m-1,n}$ for $i = 0, \ldots, m$
- Degeneracy maps: $s_i^h: X_{mn} \to X_{m+1,n}$ for $i = 0, \ldots, m$

**수직 방향 simplicial 구조:**
- Face maps: $\partial_j^v: X_{mn} \to X_{m,n-1}$ for $j = 0, \ldots, n$
- Degeneracy maps: $s_j^v: X_{mn} \to X_{m,n+1}$ for $j = 0, \ldots, n$

**호환성 조건 (Commutativity):** 모든 수평 화살표와 수직 화살표는 서로 commute해야 한다:
$$\partial_i^h \circ \partial_j^v = \partial_j^v \circ \partial_i^h, \quad s_i^h \circ s_j^v = s_j^v \circ s_i^h$$
$$\partial_i^h \circ s_j^v = s_j^v \circ \partial_i^h$$

Equivalently, bisimplicial set은 다음과 같은 functor로 정의될 수 있다:
$$X: \Delta^{opp} \times \Delta^{opp} \to \mathbf{Set}$$

또는 $\mathbf{ssSet}$로 표기하는 bisimplicial set의 카테고리는 simplicial set의 simplicial object, 즉 $\mathbf{sSet}^{\Delta^{opp}}$와 동형이다.

---

### Definition 3.2 (Geometric Realization)

Simplicial topological space $X_\bullet$의 **geometric realization** $|X_\bullet|$은 다음 coequalizer로 정의된다:

$$|X_\bullet| = \coprod_{n \geq 0} X_n \times \Delta^n / \sim$$

여기서 동치 관계 $\sim$은 다음에 의해 생성된다:
$$(x, \partial_i t) \sim (\partial_i x, t), \quad (x, s_i t) \sim (s_i x, t)$$

여기서 $x \in X_n$, $t \in \Delta^{n-1}$ (또는 $\Delta^{n+1}$), 그리고 $\Delta^n$은 standard topological $n$-simplex이다.

**Functorial Property:** Geometric realization functor 
$$| - |: \mathbf{Top}^{\Delta^{opp}} \to \mathbf{Top}$$
은 다음과 같은 성질을 갖는다:

**Proposition 3.3.** Geometric realization은 다음을 보존한다:
1. **Colimits** (유한 colimit)
2. **Finite products**: $|X_\bullet \times Y_\bullet| \cong |X_\bullet| \times |Y_\bullet|$

---

### Theorem 3.4 (Eilenberg-Zilber Theorem)

두 simplicial set $X_\bullet, Y_\bullet$에 대해, geometric realization의 곱과 simplicial set의 곱의 realization 사이에 자연적 동형사상이 존재한다:

$$|X_\bullet \times Y_\bullet| \cong |X_\bullet| \times |Y_\bullet|$$

**정확한 서술:**

Functors:
$$| - \times - |, \quad | - | \times | - |: \mathbf{sSet} \times \mathbf{sSet} \to \mathbf{Top}$$

사이에 natural isomorphism이 존재한다. 즉, 모든 $X_\bullet, Y_\bullet \in \mathbf{sSet}$에 대해:
$$\phi_{X,Y}: |X_\bullet \times Y_\bullet| \xrightarrow{\cong} |X_\bullet| \times |Y_\bullet|$$

**Proof Sketch.** 
1. **Construction:** Bisimplicial set $Z_{\bullet\bullet} = X_\bullet \boxtimes Y_\bullet$를 정의하고, diagonal simplicial set $\text{diag}(Z)_{\bullet}$를 취한다.
2. **Alexander-Whitney map:** Chain level에서 $AW: C_*(X \times Y) \to C_*(X) \otimes C_*(Y)$를 정의
3. **Eilenberg-Zilber map:** $EZ: C_*(X) \otimes C_*(Y) \to C_*(X \times Y)$를 정의
4. 두 map이 homotopy inverse임을 보인다 (via acyclic models method)

---

### Definition 3.5 (Diagonal of Bisimplicial Set)

Bisimplicial set $X_{\bullet\bullet}$의 **diagonal** $\text{diag}(X)_\bullet$는 다음과 같이 정의되는 simplicial set이다:

$$\text{diag}(X)_n = X_{nn}$$

Face maps: $\partial_i^{\text{diag}} = \partial_i^h \circ \partial_i^v = \partial_i^v \circ \partial_i^h$

Degeneracy maps: $s_i^{\text{diag}} = s_i^h \circ s_i^v = s_i^v \circ s_i^h$

---

## §I.4 Homology and Cohomology (p37-44)

### Definition 4.1 (Chain Complex)

**Chain complex** $(C_\bullet, d)$ 또는 $C_\bullet$는 다음과 같은 구조이다:

1. **Graded module:** $C_\bullet = \bigoplus_{n \in \mathbb{Z}} C_n$ where each $C_n$ is an $R$-module (for some ring $R$)
2. **Boundary operator (boundary map/differential):** 
   $$d_n: C_n \to C_{n-1}, \quad \forall n \in \mathbb{Z}$$

**정확한 성질:**
$$d_{n-1} \circ d_n = 0: C_n \to C_{n-2}, \quad \forall n$$

이를 **$n$-cycles** 와 **$n$-boundaries**의 정의로 정확히 서술하면:

$$Z_n(C_\bullet) = \ker(d_n: C_n \to C_{n-1}) = \{c \in C_n \mid d_n(c) = 0\}$$

$$B_n(C_\bullet) = \text{im}(d_{n+1}: C_{n+1} \to C_n) = \{d_{n+1}(c') \mid c' \in C_{n+1}\}$$

---

### Definition 4.2 (Homology Group)

$n$-th **homology group** $H_n(C_\bullet)$는 다음과 같이 정의된다:

$$H_n(C_\bullet) = \frac{Z_n(C_\bullet)}{B_n(C_\bullet)} = \frac{\ker d_n}{\text{im } d_{n+1}}$$

**Homology class** $[z] \in H_n(C_\bullet)$은 coset $z + B_n(C_\bullet)$을 의미한다, 여기서 $z \in Z_n(C_\bullet)$.

---

### Proposition 4.3 (Well-definedness of Homology)

$H_n(C_\bullet) = \ker d_n / \text{im } d_{n+1}$가 well-defined함을 보이자.

**Proof.** 
1. **$B_n \subseteq Z_n$:** $d_n \circ d_{n+1} = 0$이므로 $\text{im } d_{n+1} \subseteq \ker d_n$
2. **Quotient is valid:** $B_n$은 $Z_n$의 submodule이므로 quotient $Z_n/B_n$은 well-defined
3. **Equivalence relation:** $z_1 \sim z_2 \iff z_1 - z_2 \in B_n$는 동치 관계이다

---

### Definition 4.4 (Chain Map)

두 chain complex $(C_\bullet, d^C)$와 $(D_\bullet, d^D)$ 사이의 **chain map** $f: C_\bullet \to D_\bullet$는 다음을 만족하는 degree 0 homomorphism이다:

$$f_n: C_n \to D_n, \quad \forall n$$

$$d^D_n \circ f_n = f_{n-1} \circ d^C_n$$

즉, 다음 diagram이 commute한다:
$$\begin{array}{ccccccccc}
\cdots & \to & C_{n+1} & \xrightarrow{d^C_{n+1}} & C_n & \xrightarrow{d^C_n} & C_{n-1} & \to & \cdots \\
 & & \downarrow{f_{n+1}} & & \downarrow{f_n} & & \downarrow{f_{n-1}} & & \\
\cdots & \to & D_{n+1} & \xrightarrow{d^D_{n+1}} & D_n & \xrightarrow{d^D_n} & D_{n-1} & \to & \cdots
\end{array}$$

**Induced map on homology:** Chain map $f$는 homology에서 induced map을 만든다:
$$H_n(f): H_n(C_\bullet) \to H_n(D_\bullet), \quad [z] \mapsto [f_n(z)]$$

---

### Definition 4.5 (Cochain Complex and Cohomology)

**Cochain complex** $(C^\bullet, \delta)$는 다음과 같이 정의된다:

$$\delta^n: C^n \to C^{n+1}, \quad \text{with } \delta^{n+1} \circ \delta^n = 0$$

**Cohomology group:**
$$H^n(C^\bullet) = \frac{\ker(\delta^n: C^n \to C^{n+1})}{\text{im}(\delta^{n-1}: C^{n-1} \to C^n)} = \frac{Z^n}{B^n}$$

**Dual 관점:** Chain complex $(C_\bullet, d)$가 주어지면, **dual cochain complex**는 다음과 같이 정의된다:
$$C^n = \text{Hom}_R(C_n, M), \quad \delta^n = \text{Hom}(d_{n+1}, \text{id}_M)$$

여기서 $M$은 coefficient module (typically $M = \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$)

---

### Definition 4.6 (Cone Construction)

Chain complex $(C_\bullet, d)$와 chain map $f: C_\bullet \to D_\bullet$에 대해, **mapping cone** $\text{Cone}(f)_\bullet$는 다음과 같이 정의된다:

**As a graded module:**
$$\text{Cone}(f)_n = D_n \oplus C_{n-1}$$

**Differential:**
$$d^{\text{Cone}}_n: \text{Cone}(f)_n \to \text{Cone}(f)_{n-1}$$

$$d^{\text{Cone}}_n(d, c) = (d^D_n(d) + f_{n-1}(c), -d^C_{n-1}(c))$$

Matrix form으로 쓰면:
$$d^{\text{Cone}}_n = \begin{pmatrix} d^D_n & f_{n-1} \\ 0 & -d^C_{n-1} \end{pmatrix}$$

---

### Theorem 4.7 (Acyclicity of Cone)

**정확한 서술:** Chain map $f: C_\bullet \to D_\bullet$가 **quasi-isomorphism** (i.e., $H_n(f)$가 isomorphism for all $n$)이면, $\text{Cone}(f)_\bullet$는 **acyclic**이다, 즉 모든 homology가 vanish한다:
$$H_n(\text{Cone}(f)_\bullet) = 0, \quad \forall n$$

**Proof Sketch.**

Long exact sequence in homology:
$$\cdots \to H_n(C_\bullet) \xrightarrow{H_n(f)} H_n(D_\bullet) \to H_n(\text{Cone}(f)_\bullet) \to H_{n-1}(C_\bullet) \xrightarrow{H_{n-1}(f)} H_{n-1}(D_\bullet) \to \cdots$$

$H_n(f)$가 isomorphism이므로, connecting homomorphism에 의해 $H_n(\text{Cone}(f)_\bullet) = 0$ for all $n$.

**Converse:** 만약 $\text{Cone}(f)_\bullet$가 acyclic이면, $f$는 quasi-isomorphism이다.

---

### Proposition 4.8 (Properties of Cone)

1. **Universal property:** Cone은 다음 diagram의 pushout으로 볼 수 있다
2. **If $f = \text{id}_C$:** $\text{Cone}(\text{id}_C)_\bullet$ is contractible (hence acyclic)
3. **Relation to suspension:** $\text{Cone}(f)_\bullet / D_\bullet \cong C_{\bullet-1}$ (suspension)

---

## §I.5 Sheaves (p45-52)

### Definition 5.1 (Presheaf)

Topological space $X$ 위의 **presheaf** $F$는 다음과 같은 contravariant functor이다:

$$F: \mathbf{Open}(X)^{opp} \to \mathbf{Set}$$

(또는 target이 $\mathbf{Ab}, \mathbf{Ring}, \mathbf{Mod}_R$ 등이 될 수 있다)

**구체적 정의:**

1. **각 open set $U \subseteq X$에 대해:** $F(U) \in \mathbf{Set}$
2. **Restriction maps:** $U \supseteq V$인 열린 집합 쌍에 대해:
   $$r_{UV}: F(U) \to F(V)$$
   
**Axioms:**
- $r_{UU} = \text{id}_{F(U)}$ (identity)
- $U \supseteq V \supseteq W$이면: $r_{UW} = r_{VW} \circ r_{UV}$ (functoriality)

**Notation:** $r_{UV}(s) = s|_V$ (restriction of section $s$ to $V$)

---

### Definition 5.2 (Sheaf)

Presheaf $F$가 **sheaf**이려면 다음 두 **sheaf axioms**를 만족해야 한다:

**Axiom 1 (Locality / Identity):**

$U \subseteq X$가 열린 집합이고 $\{U_i\}_{i \in I}$가 $U$의 open cover라고 하자. 만약 $s, t \in F(U)$가 모든 $i \in I$에 대해:
$$s|_{U_i} = t|_{U_i}$$
이면 $s = t$이다.

**Exact 서술:**
$$s = t \in F(U) \iff s|_{U_i} = t|_{U_i}, \forall i \in I$$

**Axiom 2 (Gluing / Existence):**

$U$와 cover $\{U_i\}_{i \in I}$가 주어졌을 때, 각 $i$에 대해 $s_i \in F(U_i)$가 주어져 있다고 하자. 만약 다음 **compatibility condition**이 성립하면:
$$s_i|_{U_i \cap U_j} = s_j|_{U_i \cap U_j}, \quad \forall i, j \in I$$

그러면 $s \in F(U)$가 존재하여 모든 $i$에 대해 $s|_{U_i} = s_i$이다.

---

### Definition 5.3 (Stalk)

Presheaf $F$와 점 $x \in X$에 대해, **stalk** $F_x$는 다음 colimit으로 정의된다:

$$F_x = \varinjlim_{U \ni x} F(U)$$

**Concrete 정의:**

$$F_x = \bigsqcup_{U \ni x \text{ open}} F(U) / \sim$$

여기서 equivalence relation $\sim$은 다음과 같이 정의된다:
$$(s, U) \sim (s', U') \iff \exists W \subseteq U \cap U' \text{ open with } x \in W \text{ such that } s|_W = s'|_W$$

**Universal Property:**

For any system of compatible maps $\phi_U: F(U) \to A$ (where $U \ni x$), there exists a unique map $\phi: F_x \to A$ making the diagram commute:
$$\begin{array}{ccc}
F(U) & \to & F_x \\
 & \searrow & \downarrow \\
 & & A
\end{array}$$

**Elements:** Stalk의 원소를 **germ**이라고 부른다.

---

### Definition 5.4 (Germ)

점 $x \in X$에서의 **germ**은 stalk $F_x$의 원소 $s_x$이다. 

**대표 (representative):** 섹션 $s \in F(U)$와 열린 집합 $U \ni x$에 대해:
$$s_x = \text{germ of } s \text{ at } x$$

**Equivalence:** $(s, U) \sim (s', U')$ iff $\exists W \subseteq U \cap U'$ with $x \in W$ such that $s|_W = s'|_W$

---

### Definition 5.5 (Sheafification)

Presheaf $F$의 **sheafification**은 pair $(F^+, \theta)$로 정의된다:

$$\theta: F \to F^+$$

여기서:
1. $F^+$는 sheaf이다
2. $\theta$는 presheaf morphism이다
3. **Universal property:** 임의의 sheaf $G$와 임의의 presheaf morphism $\phi: F \to G$에 대해, unique sheaf morphism $\psi: F^+ \to G$가 존재하여 다음 diagram이 commute한다:
   $$\begin{array}{ccc}
   F & \xrightarrow{\theta} & F^+ \\
    & \searrow{\phi} & \downarrow{\psi} \\
    & & G
   \end{array}$$

**Construction:** $F^+$는 다음과 같이 정의된다:

$$F^+(U) = \left\{s: U \to \bigsqcup_{x \in U} F_x \,\middle|\, \begin{array}{l} s(x) \in F_x \text{ for all } x \in U, \\ \text{and } s \text{ is locally induced by sections of } F \end{array} \right\}$$

즉, $s$는 **continuous section** of the étalé space.

---

### Definition 5.6 (Constant Sheaf vs Constant Presheaf)

**Constant presheaf:** $A \in \mathbf{Set}$ (또는 abelian group)이 주어지면:
$$\underline{A}^{pre}(U) = A, \quad \forall U \subseteq X \text{ open}$$

Restriction maps: $r_{UV} = \text{id}_A$

**이것은 sheaf가 아닐 수 있다!**

**Constant sheaf:** Constant presheaf의 sheafification:
$$\underline{A} = (\underline{A}^{pre})^+$$

**Concrete description:**
$$\underline{A}(U) = \{s: U \to A \mid s \text{ is locally constant}\}$$

**Example (disconnected space):** $X = U \sqcup V$ (disjoint union of two open sets)
- $\underline{A}^{pre}(X) = A$
- $\underline{A}(X) = A \times A$ (locally constant functions: $U \to A$ on $U$, $V \to A$ on $V$)

Thus $\underline{A}^{pre} \neq \underline{A}$ in general.

---

### Definition 5.7 (Locally Constant Sheaf)

Sheaf $F$ on $X$가 **locally constant**하다는 것은 다음을 의미한다:

각 점 $x \in X$에 대해 열린 근방 $U \ni x$가 존재하여 $F|_U$ is isomorphic to a constant sheaf on $U$.

**Equivalently:** $X$를 cover하는 열린 집합들 $\{U_i\}$가 존재하여 각 $F|_{U_i}$가 constant sheaf이다.

**Examples:**
- Constant sheaf는 locally constant이다
- **Non-trivial example:** Universal cover $\mathbb{R} \to S^1$에 관련된 sheaf
- Local system of coefficients in homology

---

### Proposition 5.8 (Stalks and Sheafification)

Presheaf $F$에 대해:

1. **Presheaf의 stalk = Sheafification의 stalk:**
   $$F_x \cong (F^+)_x, \quad \forall x \in X$$

2. **Stalks detect sheaf properties:** Presheaf $F$가 sheaf인지 확인하려면 모든 stalk에서의 behavior를 확인하면 된다

3. **Morphism isomorphism:** Sheaf morphism $\phi: F \to G$가 isomorphism인지 확인하려면 모든 $x \in X$에 대해 stalk map $\phi_x: F_x \to G_x$가 isomorphism인지 확인하면 충분하다

---

## References

- Gelfand, S.I. and Manin, Y.I. *Methods of Homological Algebra*, 2nd ed., Springer Monographs in Mathematics, 2003.

**Notes:** 이 문서는 Gelfand-Manin의 "Methods of Homological Algebra" §I.3-I.5 (pp. 33-55)의 내용을 엄밀하고 구체적으로 정리한 것이다.
