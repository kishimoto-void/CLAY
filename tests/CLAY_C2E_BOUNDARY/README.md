# CLAY × C2E Boundary Test Scaffold

> **削除可能な試作フォルダです。** このフォルダと内部の設計ひな形は、所有者の判断でフォルダごと削除・差し替え・再構成できます。CLAY/C2Eの正本、既存仕様、既存テストを変更するものではありません。

- **Status:** Design scaffold / draft
- **Purpose:** CLAYとC2Eの独立性・依存性・責務境界を検討するための共通テスト設計領域
- **Implementation:** None
- **Tests executed:** None
- **Authority:** Non-normative; no architecture or responsibility assignment is approved here

## Files

- `BOUNDARY_INDEPENDENCE_DESIGN_SCAFFOLD_v0.1-draft.md` — テストの目的、比較条件、境界観点、候補テスト、未決定事項をまとめた設計ひな形。

## Scope

このフォルダは、CLAYパッケージ内にもC2Eパッケージ内にも属さない、リポジトリ直下の横断的な検討資料です。C2Eの `manifest.json` に含まれる配布パッケージの一部ではありません。既存の `c2e/tests/` や `CLAY Personalization/tests/` を置き換えません。

現段階では設計だけを記録します。コード、実行可能なテストケース、スキーマ、データ、CI設定、実行ログは追加しません。未決定事項は空欄または質問として残し、所有者とChatGPTで相談してから作成します。
