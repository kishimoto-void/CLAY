# C2E Active Map（現行正本一覧）

- 作成日: 2026-12-14
- 対象: `C2E_v0.9_Strict_QA/`
- 目的: 「どれが現行の正本か」を素早く把握するための1枚マップ
- 注意: ファイル名のバージョン番号はパッケージ版と一致しない場合がある。正本かどうかは本マップを優先する。

---

## 1. パッケージ全体

| 項目 | 現行 |
|------|------|
| 作業ベースライン | `C2E_v0.9_Strict_QA/` |
| パッケージ性格 | 概念設計ドラフト / Live Host行動検証は未実施 |
| 入口 | `README_CHATGPT_START_HERE.md` |
| ロードマップ | `C2E_ROADMAP_STRICT_QA_2026-12-14.md` |

---

## 2. 設計の正本（読む優先順位）

| 優先 | ファイル | 役割 | 状態 |
|------|----------|------|------|
| 1 | `docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md` | 設計思想の中核 | active |
| 2 | `docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md` | 責任・境界・権限の考え方 | active |
| 3 | `docs/C2E_GLOSSARY_AND_TERMINOLOGY_v0.2-draft.md` | 用語定義 | active |
| 4 | `docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md` | Hostへの載せ方・境界契約の実務 | active |
| 5 | `docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md` | 軸の考え方 | active |
| 6 | `docs/ROLLINDEX_LAYERED_SPEC_v0.7-draft.md` | 表現リソースの層構造 | active |
| 7 | `docs/PERSONA_CORE_DEVELOPMENT_v0.5-draft.md` | Persona Coreの作り方 | active |
| 8 | `docs/PERSONALITY_ENGINEERING_OPTICAL_REFLECTION_MODEL_v0.2-draft.md` | 光学モデル（説明用・非規範） | active（付録的） |

---

## 3. データ正本

| 種類 | ファイル | 備考 |
|------|----------|------|
| Persona Core Test Seed | `data/Android_Librarian_PersonaCore_TestSeed_v0.6.yaml` | 暫定。未確定事項多数。創作禁止。 |
| Rollindex | `data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml` | 表現リソース。ファイル名は v0.8 のまま。 |
| スキーマ | `schemas/personality_axis_schema_v0.1.json` | B方式。required なし。 |
| スキーマ | `schemas/boundary_contract_record_schema_v0.1.json` | 境界レコード用 |
| スキーマ | `schemas/rollindex_structural_schema_v0.8.json` | Rollindex構造用 |

---

## 4. 検証・ツール

| 種類 | 場所 | 備考 |
|------|------|------|
| バリデータ | `tools/validate_package.py` | 構造・構文・合成テスト在庫・manifest。Live挙動は見ない。 |
| テストプロトコル | `tests/TEST_PROTOCOL.md` | テストの考え方 |
| 合成テスト群 | `tests/*.yaml` | 会話・境界・光学・判断など |
| 検証ログ | `VALIDATION_REPORT.txt` / `CHATGPT_STRICT_QA_VALIDATION_2026-12-14.txt` | 構造PASSの記録 |

---

## 5. 歴史・参考（現行正本ではない）

以下は参考・履歴として保持。現行の指示として優先しない。

- `references/` 配下全般
- `references/v0.8_baseline/`
- 過去の CHANGELOG（v0.6〜v0.8）
- 過去の HANDOVER_README
- 03_REVIEWS / 04_PATCHES / 05_VALIDATION の過去ログ

---

## 6. 重要な区別（運用時のメモ）

- Persona Core ≠ Personality Axis
- Stable Trait ≠ Temporary State
- Memory ≠ Context Carryover ≠ Afterglow
- Responsibility ≠ Authority ≠ Influence ≠ Ownership ≠ Handoff
- L3 consistency ≠ Host Safety
- 構造テスト PASS ≠ 実際の人格挙動 PASS
- 情報状態ラベルは `reviewer-provisional` のものが含まれる。設計者確定前に固定化しない。

---

## 7. 使い方の目安

1. 初めて触る場合 → 本マップ → README_CHATGPT_START_HERE → 設計哲学 → 境界仕様
2. 人格を調整する場合 → Persona Core Seed → Rollindex → 境界仕様
3. 検証する場合 → validate_package.py → 合成テスト →（可能なら）Live Hostテスト
4. 過去の経緯を調べる場合 → references / 03_REVIEWS / 04_PATCHES

---

## 8. 本マップの限界

- ファイル内容の詳細な正しさまで保証するものではない
- Live Host上の挙動を証明しない
- 設計者による正式な版管理決定を代替しない
- 今後の改訂で更新が必要
