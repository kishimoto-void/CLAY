# C2E v0.9 改良内容（日本語）

基準日：2026-12-11

## 今回反映した方針

1. **人格軸はB方式**：共通の推奨項目を定義するが、全項目の記入は必須にしない。省略・自由記述・独自形式を許容し、省略値をLLMが推測で補完しない。
2. **数式は付録化**：旧版の仮想式を履歴保持のため残す。校正・検証済みの数値モデルとは扱わず、通常応答での計算を要求しない。
3. **境界は汎用責任契約**：責任・権限・影響・正本所有・受け渡しを分離。固定モジュール構成や実行順序を要求しない。
4. **情報状態を整理**：`intentional_undefined` / `undecided` / `missing_input` / `unsupported` / `unknown` を区別する。
5. **光学モデルを任意化**：反射・方向転換、透過、干渉を主な説明語とし、屈折は方向転換の下位説明、吸収は探索的な旧概念とする。
6. **Android Librarianの未確定事項を維持**：正式な軸数・軸構成は未確定。合理的判断と認識論的整合性を強制統合しない。探索的好奇心は候補軸のままとする。

## 主な更新ファイル

- `docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md`：汎用境界仕様
- `docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md`：人格軸の推奨項目と省略規則
- `docs/PERSONALITY_ENGINEERING_OPTICAL_REFLECTION_MODEL_v0.2-draft.md`：光学モデルと数式付録
- `docs/PERSONA_CORE_DEVELOPMENT_v0.5-draft.md`：Persona Coreとの関係・責任境界
- `docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md`：Host向け境界契約
- `data/Android_Librarian_PersonaCore_TestSeed_v0.6.yaml`：キャラクター固有の暫定シード
- `data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml`：現行Rollindex設定
- `tests/boundary_contract_tests_v0.1.yaml`：初期10件（MUSEで4件、ChatGPT追加レビューで3件を追加し、現行17件）

## 検証の範囲

パッケージ検証はYAML/JSON構文、必須ファイル、設定の整合性、マニフェストのSHA-256照合を対象とする。ライブの人格挙動、心理学的妥当性、数式の有効性、Host間の同等性、Afterglowの持続性を証明するものではない。


## ChatGPT側の追加レビュー反映

MUSEパッチ適用版に対して、以下の追加整理を行った。

1. **境界契約の警告層**：構造化されたコンポーネント/インターフェース契約について、空・役割を特定できない記述・タイプミス疑いを非ブロッキングWARNで可視化。Rollindexの既存責任記述に代表契約を1件追加し、実データも警告対象として確認。`purpose`または`responsibility`が明確な疎な契約は受理し、全項目必須化はしていない。
2. **情報状態の判定基準**：5つの状態ラベルについて、使用理由・判断主体・状態変更の扱いを明文化。設計者が決める状態とHost側の認識上の不明を分離。
3. **Android Librarianの状態ラベル**：MUSEが付けたidentityの状態は設計者確認済みではなく、レビュー上の暫定分類であることを明記。`unknown`は`unsupported`を意味しない。
4. **人格軸の警告閾値**：`definition_status`の数値的な記入数閾値を廃止。明白な矛盾（`detailed`なのに説明内容がない場合）のみ警告する。
5. **検証追加**：境界契約警告の静的フィクスチャ6件と、境界に関する確認ケースBND-11〜13を追加。

これらはパッケージ構造・記述品質を補助するもので、Hostの実挙動を保証するものではない。
