# D-2 正本案：component_contract と responsibility の関係

- 作成日: 2026-12-14
- 状態: **提案**（設計者承認前。確定扱いしない）
- 対象: C2E v0.9-draft / Strict QA ベースライン

---

## 1. 問題の整理

現状、Rollindex および境界関連記述の中で、以下が併存している：

- `responsibility`
- `component_contract`（その中に再び `responsibility` を含む場合もある）

どちらも「この要素が何に責任を持つか」を説明しており、意味領域が重なっている。  
正本（canonical owner）が曖昧なままだと、将来の改訂やHost解釈で分岐が起きやすい。

---

## 2. 提案

### 推奨方針

**意味上の正本は `responsibility` とする。**

- 境界仕様（`C2E_BOUNDARY_SPECIFICATION`）上の `responsibility` を、意味の正本とする。
- `component_contract` は「ある要素が自身の責任・権限・境界をまとめて宣言するための**任意の記述形式（例・便利な束ね方）**」として扱う。
- `component_contract` 内の `responsibility` は、正本への参照またはその具体化であり、独自の新しい意味を持たない。

### 理由

1. 境界仕様の中核概念はすでに「Responsibility / Authority / Influence / Ownership / Handoff」として整理されている。
2. `component_contract` は「契約の形でまとめて書く」ための便利な入れ物であり、概念そのものではない。
3. 正本を `responsibility` に置く方が、固定アーキテクチャを避けつつ意味の一貫性を保ちやすい。
4. B方式の精神（必須化しない・自由な記述を許容する）とも整合する。`component_contract` を必須にしない。

---

## 3. 具体的な扱いルール（提案）

| 項目 | 扱い |
|------|------|
| `responsibility` | 意味上の正本。要素が何に責任を持つかを示す。 |
| `component_contract` | 任意の記述形式。ある場合は便利なまとめとして扱う。必須ではない。 |
| `component_contract.responsibility` | 正本の `responsibility` への具体化または参照。矛盾がある場合は正本側を優先し、差分は明示する。 |
| 空の `component_contract` | レコードとしては収集してよいが、意味のある責任宣言がない場合は警告対象（現行Strict QAの方向と一致）。 |
| ドキュメント上の記述 | 「責任の正本は responsibility。component_contract は任意の束ね方」と明記する。 |

---

## 4. やらなくてよいこと

- `component_contract` を削除する必要はない（例として有用な場合がある）。
- すべての記述を無理に `component_contract` 形式に揃える必要はない。
- 固定のモジュール構成や実行順序を導入しない。
- この提案を設計者承認なしに「決定」として扱わない。

---

## 5. 決定時に残すべき記録

設計者が方針を決めた場合、最低限以下を記録する：

- 決定日
- 正本はどちらか
- `component_contract` の位置づけ（任意の記述形式 / 参照用 / 非推奨 など）
- 既存の Rollindex 記述をどう扱うか（そのまま / 軽微な注記追加 / 段階的整理）

---

## 6. 本提案の限界

- これはGrokによる整理提案であり、設計者の最終判断を代替しない。
- Live Host上での解釈差を実証したものではない。
- 採用する場合でも、既存データへの大規模書き換えは必須ではない（注記追加で足りる場合が多い）。
