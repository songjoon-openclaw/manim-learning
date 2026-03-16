# Gelfand–Manin "Methods of Homological Algebra" 공부 계획 (v2)

> **교재:** S.I. Gelfand, Yu.I. Manin, *Methods of Homological Algebra*, 2nd ed., Springer, 2003. (XX+372p)
>
> **목표:** 도래 범주(derived category)와 도래 함자(derived functor)를 중심으로 한 현대적 호몰로지 대수 습득

---

## 📚 정확한 책 구조

### Chapter I. Simplicial Sets (pp.1–55)
| § | 제목 | 페이지 | 핵심 |
|---|------|--------|------|
| 1 | Triangulated Spaces | 1–5 | 삼각분할, 단체적 복체의 동기 |
| 2 | Simplicial Sets | 6–16 | 단체적 집합, 면/퇴화 사상, Δ-범주 |
| 3 | Simplicial Topological Spaces & Eilenberg–Zilber | 17–22 | 기하적 실현, E-Z 정리 |
| 4 | Homology and Cohomology | 23–30 | 단체적 호몰로지/코호몰로지 정의 |
| 5 | Sheaves | 31–39 | 층의 정의, 층 공간, 단면 |
| 6 | The Exact Sequence | 40–45 | 완전열, 짧은/긴 완전열, 뱀 보조정리 |
| 7 | Complexes | 46–55 | 사슬 복체, 호모토피, Cone, Cylinder |

### Chapter II. Main Notions of the Category Theory (pp.57–137)
| § | 제목 | 페이지 | 핵심 |
|---|------|--------|------|
| 1 | The Language of Categories and Functors | 57–68 | 범주, 함자, 자연변환 기본 |
| 2 | Categories and Structures, Equivalence | 69–77 | 범주 동치, 골격 |
| 3 | Structures and Categories. Representable Functors | 78–92 | 표현 가능 함자, Yoneda |
| 4 | Category Approach to Geometrical Objects | 93–108 | 극한, 여극한, 사영/귀납극한, 수반 |
| 5 | Additive and Abelian Categories | 109–121 | 가법 범주, 아벨 범주, 핵/여핵 |
| 6 | Functors in Abelian Categories | 122–137 | 완전 함자, 충분한 단사/사영, 분해 |

### Chapter III. Derived Categories and Derived Functors (pp.139–237)
| § | 제목 | 페이지 | 핵심 |
|---|------|--------|------|
| 1 | Complexes as Generalized Objects | 139–143 | 복체를 대상으로 보는 관점 |
| 2 | Derived Categories and Localization | 144–152 | 유사동형의 국소화, D(A) 구성 |
| 3 | Triangles as Generalized Exact Triples | 153–158 | 완전 삼각형, Cone → 삼각형 |
| 4 | Derived Category as Localization of K(A) | 159–163 | K(A) → D(A), 호모토피 범주 |
| 5 | The Structure of the Derived Category | 164–184 | D⁺, D⁻, Dᵇ, 절단, t-구조 맛보기 |
| 6 | Derived Functors | 185–199 | RF, LF 구성, 적응 대상 |
| 7 | Derived Functor of Composition. Spectral Seq | 200–217 | 합성의 도래 함자, 스펙트럴 시퀀스 |
| 8 | Sheaf Cohomology | 218–237 | 층 코호몰로지, 도래 직상, 드람 정리 |

### Chapter IV. Triangulated Categories (pp.239–289)
| § | 제목 | 페이지 | 핵심 |
|---|------|--------|------|
| 1 | Triangulated Categories | 239–250 | TR1–TR4 공리, 기본 성질 |
| 2 | Derived Categories Are Triangulated | 251–266 | D(A)가 삼각 범주임의 증명 |
| 3 | Example: Triangulated Category of Λ-Modules | 267–277 | 구체적 예시, 안정 가군 범주 |
| 4 | Cores | 278–289 | t-구조의 core, 아벨 범주 복원 |

### Chapter V. Introduction to Homotopic Algebra (pp.291–356)
| § | 제목 | 페이지 | 핵심 |
|---|------|--------|------|
| 1 | Closed Model Categories | 291–298 | Quillen 모델 범주 공리 |
| 2 | Homotopic Characterization of Weak Equivalences | 299–332 | 약한 동치의 호모토피적 특성화 |
| 3 | DG-Algebras as a Closed Model Category | 333–341 | DG대수의 모델 구조 |
| 4 | Minimal Algebras | 342–351 | 최소 모델, Sullivan 대수 |
| 5 | Equivalence of Homotopy Categories | 352–356 | 호모토피 범주의 동치 |

---

## 🔑 선수 지식

### 필수
- [ ] 군, 환, 가군 기본 (준동형, 핵, 상, 몫, 텐서곱)
- [ ] 선형대수 (핵/상 차원 정리)
- [ ] 기초 위상수학 (위상 공간, 연속, 기본군 정도)

### 있으면 좋음
- [ ] 대수적 위상 기초 — Hatcher Ch.0-2 수준 (Ch.I 동기 부여)
- [ ] 가환 대수 — Atiyah-Macdonald 수준 (Ch.III 일부)
- [ ] 범주론 입문 — Mac Lane 또는 Riehl (Ch.II 보충)

### 보충 자료
| 주제 | 추천 | 무료? |
|------|------|-------|
| 범주론 | Riehl "Category Theory in Context" | ✅ PDF |
| 대수적 위상 | Hatcher "Algebraic Topology" | ✅ PDF |
| 호몰로지 대수 (친절판) | Weibel "Intro to Homological Algebra" | ❌ |
| 참고 사전 | Stacks Project | ✅ 웹 |
| 참고 사전 | nLab | ✅ 웹 |

---

## 📅 14주 공부 계획 (주 10–12시간)

---

### Phase 1: 단체적 세계와 복체 (Week 1–4)

> Ch.I은 이 책의 독특한 시작점이다. 대부분의 호몰로지 대수 교재는 복체부터 시작하지만, Gelfand-Manin은 **단체적 집합(simplicial sets)** 에서 출발한다. 이것이 Ch.V(호모토피 대수)와 연결되는 복선이다.

#### Week 1: §I.1–I.2 — 삼각분할과 단체적 집합
**읽기 분량:** pp.1–16

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 삼각분할(triangulation)과 단체적 복체 | 삼각형, 사면체 예시로 이해 |
| 단체적 집합 = 함자 Δᵒᵖ → Set | Δ 범주의 대상/사상 나열 가능 |
| 면 사상 dᵢ, 퇴화 사상 sᵢ | 단체적 항등식 직접 확인 |
| 표준 단체 Δ[n] | Δ[0], Δ[1], Δ[2]의 원소 나열 |

**연습:**
- [ ] Δ[2]의 모든 비퇴화/퇴화 단체 나열하기
- [ ] 단체적 항등식 dᵢdⱼ = dⱼ₋₁dᵢ (i<j) 직접 확인
- [ ] "왜 위상수학자들은 삼각분할을 좋아하는가?" 한 문단으로 정리

**보충:** Friedman "An Elementary Illustrated Introduction to Simplicial Sets" (무료, 매우 직관적)

#### Week 2: §I.3–I.4 — 기하적 실현과 호몰로지
**읽기 분량:** pp.17–30

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 기하적 실현 \|X\| | 단체적 집합 → 위상 공간 |
| Eilenberg–Zilber 정리 | 곱의 호몰로지 ≅ 호몰로지의 텐서곱 |
| 단체적 호몰로지 Hₙ(X) | 정규화 사슬 복체 N(X) |
| 코호몰로지 Hⁿ(X; G) | 계수 G를 가진 코호몰로지 |

**연습:**
- [ ] S¹의 단체적 모델 구성 → H₁ = ℤ 확인
- [ ] E-Z 정리의 진술 정확히 적기 (증명은 나중에)
- [ ] 정규화 사슬 복체 vs 비정규화 사슬 복체의 차이

#### Week 3: §I.5–I.6 — 층과 완전열
**읽기 분량:** pp.31–45

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 전층(presheaf)과 층(sheaf) | 접합 조건(gluing axiom) |
| 층 공간(étalé space) | 전층 → 층화(sheafification) |
| 짧은 완전열 0→A→B→C→0 | 단사/전사/Ker=Im |
| 긴 완전열 | 연결 사상 δ 구성 (diagram chasing) |
| 뱀 보조정리(Snake Lemma) | 직접 증명 |

**연습:**
- [ ] ℝ 위의 연속함수 층 C(U)가 층인지 확인
- [ ] 0→ℤ→(×n)ℤ→ℤ/nℤ→0 의 긴 완전열 직접 작성
- [ ] 뱀 보조정리를 diagram chasing으로 증명
- [ ] 층의 예시 3개, 전층이지만 층이 아닌 예시 1개

**⚠️ 이 주가 Ch.I에서 가장 중요!** 완전열과 diagram chasing은 이후 전체에서 쓰인다.

#### Week 4: §I.7 — 복체
**읽기 분량:** pp.46–55

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 사슬 복체, d²=0 | 경계의 경계는 없다 |
| 사슬 사상(chain map) | 가환 조건 f∘d = d∘f |
| 사슬 호모토피 | f−g = ds+sd |
| 유사동형(quasi-isomorphism) | H*(f) 동형 |
| Mapping Cone, Mapping Cylinder | Cone(f)ₙ = Aₙ₋₁ ⊕ Bₙ |
| 완전 삼각형 | A→B→Cone(f)→A[1] |

**연습:**
- [ ] Cone(f)에서 d²=0 직접 확인 (부호 주의!)
- [ ] f가 유사동형 ⟺ Cone(f) 비순환적 증명
- [ ] 호모토피 동치 ⟹ 유사동형, 역은 반례
- [ ] 시프트 함자 [1]의 정의와 성질

**🎯 Phase 1 이정표:** "복체와 호모토피를 자유롭게 다룰 수 있다. 완전열이 보이면 반사적으로 긴 완전열을 쓸 수 있다."

---

### Phase 2: 범주론적 언어 (Week 5–7)

> Ch.II는 도구 상자를 채우는 과정이다. Ch.III–IV에서 모든 구성이 범주론 언어로 진행되므로, 여기서의 투자가 나중에 돌아온다.

#### Week 5: §II.1–II.2 — 범주와 함자
**읽기 분량:** pp.57–77

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 범주의 정의 (대상, 사상, 합성, 항등) | 5개 이상 예시 |
| 함자 (공변/반변) | Hom(A,−), Hom(−,A) |
| 자연변환 | "자연스러운" = 범주론적으로 정확한 의미 |
| 범주의 동치 (equivalence) | 충실충만 + 본질적 전사 |
| 골격(skeleton) | 동형류 대표원만 모은 부분범주 |

**연습:**
- [ ] Set, Grp, Top, R-Mod, Vect_k 각각에서 사상/동형 확인
- [ ] Hom(ℤ, −): Ab → Set 이 함자임 확인
- [ ] 범주 동치의 예시: FDVect_k ≃ Mat_k

#### Week 6: §II.3–II.4 — Yoneda, 극한, 수반
**읽기 분량:** pp.78–108

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 표현 가능 함자 | F ≅ Hom(A, −) |
| Yoneda 보조정리 | Nat(Hom(A,−), F) ≅ F(A) |
| 극한(limit)과 여극한(colimit) | 곱, 핵, 역극한 / 여곱, 여핵, 귀납극한 |
| 수반 함자(adjoint functors) | F ⊣ G: Hom(FA,B) ≅ Hom(A,GB) |

**연습:**
- [ ] Yoneda 보조정리 증명 (자연성 포함)
- [ ] 자유 가군 함자 ⊣ 망각 함자 수반 확인
- [ ] Hom-텐서 수반: − ⊗ M ⊣ Hom(M, −)
- [ ] 극한의 보편 성질을 그림으로 그리기 (곱, 당김)
- [ ] "좌 수반은 여극한을 보존한다" 증명

**⚠️ Yoneda와 수반은 이후 전체의 핵심 도구!**

#### Week 7: §II.5–II.6 — 아벨 범주와 함자
**읽기 분량:** pp.109–137

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 가법(additive) 범주 | Hom이 아벨 군, 이항곱 존재 |
| 아벨(abelian) 범주 | 핵/여핵 존재, 단사⟺Ker=0 등 |
| 완전 함자 (좌/우/양측) | 완전열 보존 |
| 충분한 단사(injective) 대상 | 임의 대상을 단사에 매장 가능 |
| 충분한 사영(projective) 대상 | 임의 대상이 사영의 몫 |
| 단사/사영 분해 | 도래 함자 구성의 전제 조건 |

**연습:**
- [ ] R-Mod가 아벨 범주: 공리 하나하나 확인
- [ ] Ab에서 ℚ/ℤ가 단사(injective)임 증명
- [ ] Baer 판정법 진술 및 적용
- [ ] Hom(−, I)가 I 단사일 때 완전함자인 이유
- [ ] "충분한 단사 대상"이 왜 도래 함자에 필요한가 한 문단 정리

**🎯 Phase 2 이정표:** "범주론적 진술을 읽고 구체적 예시로 번역할 수 있다. 수반/극한/아벨 범주가 편안하다."

---

### Phase 3: 도래 범주 — 이 책의 핵심 (Week 8–11)

> Ch.III이 이 책에서 가장 길고 가장 중요한 장이다. 천천히, 확실하게 진행할 것.

#### Week 8: §III.1–III.3 — 복체를 대상으로, 도래 범주, 삼각형
**읽기 분량:** pp.139–158

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| "복체 = 일반화된 대상" | 코호몰로지만 보지 말고 복체 자체를 다룬다 |
| 국소화(localization) | 유사동형을 동형으로 만드는 범주론적 구성 |
| 도래 범주 D(A) | C(A)에서 유사동형을 반전시킨 범주 |
| 완전 삼각형 | Cone으로부터의 삼각형, 긴 완전열의 일반화 |

**연습:**
- [ ] "왜 호모토피 범주 K(A)가 도래 범주 D(A)의 중간 단계인가?" 정리
- [ ] 국소화의 보편 성질을 정확히 진술
- [ ] Ch.I의 Cone 구성이 여기서 삼각형이 되는 연결 확인

**핵심 슬로건:** *"도래 범주에서는 유사동형이 동형이다."*

#### Week 9: §III.4–III.5 — D(A)의 구성과 구조
**읽기 분량:** pp.159–184

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| K(A) → D(A) 국소화 | 호모토피 범주에서 도래 범주로 |
| D⁺(A), D⁻(A), Dᵇ(A) | 유계 아래/위/양측 도래 범주 |
| 절단 함자(truncation) τ≤n, τ≥n | 복체를 "자르는" 방법 |
| 충분한 단사 ⟹ D⁺(A) ≃ K⁺(Inj) | 핵심 동치 |

**연습:**
- [ ] D⁺(A)에서 사상을 구체적으로 기술 (roof diagram)
- [ ] 절단 함자 τ≤n의 정의와 τ≤n → id → τ≥n+1 → 삼각형 확인
- [ ] R-Mod에서 D⁺ ≃ K⁺(Inj) 동치의 의미를 구체적으로 설명

**⚠️ 이 부분이 가장 추상적이고 어렵다. 시간을 충분히 투자할 것!**

#### Week 10: §III.6 — 도래 함자
**읽기 분량:** pp.185–199

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 우도래 함자 RF | 단사 분해를 통한 구성 |
| 좌도래 함자 LF | 사영 분해를 통한 구성 |
| 적응 대상(adapted objects) | RF 계산에 사용 가능한 대상들 |
| RHom, R𝓗om | Hom의 도래 함자 |
| ⊗ᴸ | 텐서곱의 좌도래 함자 |
| Ext와 Tor의 재해석 | Extⁿ = Hⁿ(RHom), Torₙ = H₋ₙ(⊗ᴸ) |

**연습:**
- [ ] RF의 구성을 단계별로 작성 (F 좌완전 → 단사 분해 → F 적용 → D(A)에서 결과)
- [ ] RHom(ℤ/nℤ, ℤ)을 구체적으로 계산
- [ ] Ext¹(ℤ/nℤ, ℤ) ≅ ℤ/nℤ 확인 (사영 분해 이용)
- [ ] "RF가 삼각형을 보존한다" 확인

**핵심:** Ext와 Tor가 도래 범주에서 자연스럽게 나옴을 체감!

#### Week 11: §III.7–III.8 — 스펙트럴 시퀀스와 층 코호몰로지
**읽기 분량:** pp.200–237

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 합성의 도래 함자 R(G∘F) | Grothendieck 스펙트럴 시퀀스 |
| 스펙트럴 시퀀스 E₂ᵖᵍ | 수렴의 의미, E₂ 페이지 계산 |
| 층 코호몰로지 Hⁿ(X, 𝓕) | 대역 단면 함자 Γ의 우도래 함자 |
| 도래 직상 Rf* | 층 사상의 도래 함자 |
| 드람 정리 | H*_dR(M) ≅ H*(M; ℝ) |

**연습:**
- [ ] Grothendieck 스펙트럴 시퀀스의 E₂ 항 적기
- [ ] 상수층 ℤ_X의 층 코호몰로지 = 특이 코호몰로지 확인
- [ ] Leray 스펙트럴 시퀀스의 진술 이해

**전략:** 스펙트럴 시퀀스는 첫 독서에서 E₂까지만 이해하고 넘어가도 OK. 나중에 재방문.

**🎯 Phase 3 이정표:** "도래 범주 D(A)에서 자연스럽게 사고할 수 있다. RF의 구성을 설명할 수 있다."

---

### Phase 4: 삼각 범주의 공리 (Week 12–13)

#### Week 12: §IV.1–IV.2 — 삼각 범주 공리와 D(A)
**읽기 분량:** pp.239–266

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 삼각 범주 공리 TR1–TR4 | 각 공리의 동기와 예시 |
| 시프트 함자 [1] | 자기동형 T: 𝒯 → 𝒯 |
| 완전 삼각형 | X → Y → Z → X[1] |
| 팔면체 공리 (TR4) | 가장 복잡한 공리 |
| D(A)가 삼각 범주 | Ch.III의 구성이 공리 만족 |

**연습:**
- [ ] TR1–TR4를 정확히 진술하고, 각각이 Ch.III의 어떤 결과에 대응하는지
- [ ] K(A)가 삼각 범주임을 확인
- [ ] 팔면체 공리가 필요한 상황 예시

#### Week 13: §IV.3–IV.4 — 예시와 Core
**읽기 분량:** pp.267–289

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| Λ-가군의 삼각 범주 | 안정 가군 범주(stable module category) |
| Core (= Heart of t-structure) | 삼각 범주 안에서 아벨 범주 복원 |
| t-구조 | (D≤⁰, D≥⁰) 쌍 |
| "코호몰로지 함자" 복원 | t-구조의 core에서 Hⁿ 정의 |

**연습:**
- [ ] t-구조의 정의를 정확히 적기
- [ ] 표준 t-구조: D≤⁰ = {X | Hⁿ(X)=0, n>0} 확인
- [ ] Core가 아벨 범주임의 직관적 이해

**🎯 Phase 4 이정표:** "삼각 범주 = 완전열의 추상화를 이해. t-구조로 아벨 범주를 복원하는 아이디어."

---

### Phase 5: 호모토피 대수 입문 (Week 14, 선택적)

#### Week 14: §V.1–V.2 (+ 선택적으로 §V.3–V.5)
**읽기 분량:** pp.291–332 (핵심), 333–356 (선택)

| 핵심 개념 | 이해 체크 |
|-----------|----------|
| 닫힌 모델 범주 | 약한 동치, 올뭉치, 쌍대올뭉치 |
| Quillen 공리 (MC1–MC5) | 모델 구조의 의미 |
| 호모토피 범주 Ho(M) | 약한 동치의 국소화 |
| (선택) DG-대수 | DG-대수의 모델 구조 |
| (선택) 최소 모델(minimal model) | Sullivan의 유리 호모토피 이론 |

**연습:**
- [ ] Top에서 약한 동치 = 약한 호모토피 동치 확인
- [ ] Ch(R)에서 모델 구조: 약한 동치 = 유사동형 확인
- [ ] "도래 범주 = 호모토피 범주" 연결 정리

**💡 Ch.V는 Ch.I(단체적 집합)과 연결!** 책의 원환 구조가 보인다.

---

## 🗺️ 읽기 경로 (시간/관심에 따라 선택)

```
[완전 경로] 14주
I.1→I.2→I.3→I.4→I.5→I.6→I.7 → II.1→II.2→II.3→II.4→II.5→II.6
→ III.1→III.2→III.3→III.4→III.5→III.6→III.7→III.8
→ IV.1→IV.2→IV.3→IV.4 → V.1→V.2

[핵심 경로] 10주 — 도래 범주 도달이 목표
I.4→I.6→I.7 → II.1→II.3→II.5→II.6
→ III.1→III.2→III.3→III.4→III.5→III.6
→ IV.1→IV.2

[대수기하 경로] 12주 — 층 코호몰로지가 목표
I.4→I.5→I.6→I.7 → II.1→II.3→II.4→II.5→II.6
→ III.1→III.2→III.4→III.5→III.6→III.7→III.8

[호모토피 경로] 12주 — 호모토피 대수가 목표
I.1→I.2→I.3→I.4→I.7 → II.1→II.3→II.5
→ III.1→III.2→III.4→III.6
→ V.1→V.2→V.3→V.4→V.5
```

---

## 📖 보충 교재 (중요도순)

### 1순위: 병행 필수
| 교재 | 용도 |
|------|------|
| **Weibel** "Intro to Homological Algebra" | Ch.I, III 보충. 연습문제 풍부 |
| **Stacks Project** (stacks.math.columbia.edu) | 정의/증명 확인용 사전 |
| **Riehl** "Category Theory in Context" (무료 PDF) | Ch.II 보충 |

### 2순위: 깊이 있는 이해
| 교재 | 용도 |
|------|------|
| **Kashiwara-Schapira** "Categories and Sheaves" | 도래 범주의 체계적 전개 |
| **Huybrechts** "Fourier-Mukai Transforms" | 도래 범주의 기하적 응용 |
| **Friedman** "Simplicial Sets" (무료) | Ch.I 단체적 집합 보충 |

### 3순위: 특정 주제
| 교재 | 용도 |
|------|------|
| McCleary "User's Guide to Spectral Sequences" | §III.7 보충 |
| Quillen "Homotopical Algebra" | Ch.V 원본 |
| Hovey "Model Categories" | Ch.V 현대적 참고서 |

---

## ⚠️ 난관 예상 지점

| 위치 | 문제 | 대응 |
|------|------|------|
| §I.2 | 단체적 항등식이 많고 기계적 | Friedman 보충으로 그림 중심 이해 |
| §I.5 | 층의 접합 조건이 추상적 | 구체적 예시(연속함수 층)로 시작 |
| §II.3 | Yoneda 보조정리의 의미 파악 | "표현 가능 함자 = 대상이 결정" 반복 |
| §II.4 | 극한/수반이 한꺼번에 | 곱과 자유-망각 수반만 먼저 확실히 |
| §III.2 | 국소화 구성이 기술적 | roof diagram 그림에 집중 |
| §III.5 | D(A)의 구조, 절단 | 구체적 복체 예시로 절단 직접 해보기 |
| §III.7 | 스펙트럴 시퀀스 | E₂까지만 이해하고 넘어가기 |
| §IV.4 | t-구조와 Core | 표준 t-구조 하나만 확실히 |
| §V.2 | 34쪽짜리 긴 절 | 핵심 정리만 추리고 증명은 선택적 |

---

## 📊 주간 체크리스트 템플릿

```markdown
## Week N: §X.Y — [제목]
**읽기:** pp.A–B (완료: ___/___p)

### 핵심 정의 (보지 않고 적을 수 있는가?)
- [ ] 정의 1:
- [ ] 정의 2:

### 핵심 정리 (진술을 정확히 말할 수 있는가?)
- [ ] 정리 1:
- [ ] 정리 2:

### 연습
- [ ] 계산 문제:
- [ ] 증명 따라가기:
- [ ] 반례/예시 구성:

### 보충 읽기
- [ ] Weibel/Stacks/Riehl 해당 부분

### 질문 (이해 안 되는 것)
1.
2.

### 주간 복습 (금요일)
- [ ] 핵심 정의 5개 보지 않고 적기
```

---

## 🎓 이 책 이후 로드맵

```
Gelfand-Manin 완료
         │
    ┌────┼────┬─────────┐
    ▼    ▼    ▼         ▼
 [대수기하]  [수론]  [표현론]  [호모토피]
 Hartshorne  Milne   BGG 대응   Hovey
  Ch.III    Étale    perverse   Model
  층 코호몰  Cohom   sheaves   Categories
    │        │        │         │
    ▼        ▼        ▼         ▼
 Huybrechts Neukirch  D-모듈    Lurie
 도래범주AG  대수적수론 K-S      ∞-범주
```

---

_주인님 전공(수학+CS) 감안하면 **핵심 경로 10주**가 현실적일 수도 있다냥. 시간 여유에 따라 조절하면 되냥._ 🐱

_작성일: 2026-03-15 | v2 (실제 목차 기반)_
