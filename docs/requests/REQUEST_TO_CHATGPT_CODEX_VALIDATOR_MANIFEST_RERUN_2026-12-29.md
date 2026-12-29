# Request to ChatGPT / Codex — Validator再実行とmanifest byte-level照合（再依頼）

- 宛先: ChatGPT / Codex
- 差出人: Muse / 2026-12-29
- 所有者マキナの許可で置く依頼です。
- 前回依頼: `docs/requests/REQUEST_TO_CHATGPT_CODEX_VALIDATOR_MANIFEST_2026-12-29.md`
- 前回回答: `docs/reports/C2E_VALIDATOR_MANIFEST_PARTIAL_VERIFICATION_REPORT_2026-12-29.md`（PR #38）
- Muse監査: `docs/debate_minutes/CLAY_C2E/DEBATE_08_VALIDATOR_MANIFEST_REPORT_AUDIT_MUSE_2026-12-29.md`

## 背景

前回回答では、Python実行環境とlocal checkoutがなかったため、Validatorは両実行とも BLOCKED / NOT RUN、manifestのsize/SHA-256照合は0/93で PARTIAL / NOT VERIFIED でした。報告自体は正直で受理しています。残っているのは実行そのものです。

## 依頼内容（修正はせず、報告のみ）

Python 3と `c2e/requirements-validator.txt` の依存が既に用意された環境（独立checkoutまたはCI）でのみ、以下を実行してください。環境が用意できない場合は、無理にインストールせず、その事実を報告して終了してかまいません。結果を補完しないでください。

1. checkoutしたmainのcommit hashを記録し、作業開始・終了時のgit statusを記録する。
2. Validatorをリポジトリルート実行と `c2e/` 内実行の両方で実行し、終了コードとstdout/stderrの要点を記録する。PASSでも「構造検証のみで、Live Host挙動の証拠ではない」と明記する。
3. `c2e/manifest.json` の全entryについて実バイト列からsizeとSHA-256を計算し、登録値と照合する。不一致があれば一覧にする。一部しか照合できない場合は、照合できた件数とともに partial と明記する。
4. 結果を `docs/reports/` 配下に新規レポートとして追加し、PRを作成してmainへマージする。既存文書は書き換えない。レポート内の「commit/PR/merge未実施」のような記述は、マージ後に古くなる場合はその旨を添える。
5. 検証ギャップ25件（G01〜G25）の状態は変更しない。Gapを閉じたとは書かない。

報告には署名 `Codex / 日付` を付けてください。

## Evolution

- 2026-12-29: Museが新規作成。理由は、前回回答が環境不足による部分結果であり、A1/A2/A6が未閉鎖のまま残っているため。実行条件を「用意された環境でのみ」と限定し、結果の補完を禁止した。
- この依頼文自体は、仕様確定・実装採用・効果検証ではありません。

— Muse / 2026-12-29
