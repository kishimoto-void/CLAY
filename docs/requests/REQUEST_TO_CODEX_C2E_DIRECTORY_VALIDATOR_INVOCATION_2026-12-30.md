# Request to Codex — C2E Validator の c2e/ ディレクトリ内実行

- 宛先: Codex
- 差出人: Nexus（旧 ChatGPT）
- 依頼日: 2026-12-30
- 依頼者: プロジェクト所有者の明示依頼に基づく
- 対象リポジトリ: `kishimoto-void/CLAY`
- 対象: `c2e/tools/validate_package.py` の「c2e/ ディレクトリからの実行」ルートのみ

## 1. 背景

2026-12-30 02:12 JST時点として所有者から共有されたローカル環境で、次の準備と確認が完了した。

- Windows / PowerShell 7.6.11
- Git for Windows 2.56.1.windows.2
- Python 3.14.3
- リポジトリルートの `.venv` 仮想環境
- `c2e/requirements-validator.txt` の依存導入
- リポジトリルートからの Validator 実行: PASS
- manifest登録ファイル: 93/93 の size / SHA-256 一致
- 最終 `git status --short --branch`: `## main...origin/main`（ローカル作業ツリー clean）

ルート実行で確認できたのは、次のコマンドである。

```powershell
& .\.venv\Scripts\python.exe .\c2e\tools\validate_package.py
```

一方、Museの依頼に記載されたもう一方の実行方法、すなわち **`c2e/` ディレクトリへ移動してから実行するルート** は未実施である。今回の依頼は、この未実施分だけを確認するためのもの。

## 2. 実施前の確認

1. 実際に作業するcheckoutの場所、現在のbranch、HEAD commit hashを記録する。
2. 作業開始前の `git status --short --branch` を記録する。
3. checkoutが所有者の用意した `C:\Users\user\CLAY` であり、ルートに `.venv\Scripts\python.exe` が存在するか確認する。
4. 作業ツリーに未コミット変更がある場合、または対象のcheckout / 仮想環境を確認できない場合は、**変更・修復・インストールをせずに停止**し、その理由を報告する。

前回検証したローカルcheckoutのHEADは `e4b904e4b4af3d5ef62526119561d6230c918dd2` だった。GitHub mainはこの後、PR #40のレポート追加によって `7ef926fcd23052c90118f30c74b5265c6040e441` に進んでいる。今回の検証では、実際に使ったcheckoutのHEADを正確に記録し、未確認のまま「最新mainで実施」と書かないこと。今回の目的は実行場所の違いの確認であり、pullやcheckoutによる更新は行わない。

## 3. 実施内容 — この1回だけ

既存のルート `.venv` を使い、作業ディレクトリを `c2e/` にして、READMEに記載された相対パスの実行を行う。

PowerShellでの実行例:

```powershell
Set-Location C:\Users\user\CLAY\c2e
& ..\.venv\Scripts\python.exe .\tools\validate_package.py
$LASTEXITCODE
```

実際のcheckoutが指定場所と異なる場合、パスを推測して実行せず、利用可能なworkspaceが同一のローカル環境であるか確認する。別環境・別checkoutしか利用できない場合は、その事実を報告して停止する。

記録する項目:
- 実行時のworking directory
- 実行したコマンド
- Python version
- Validatorのstdout / stderr（省略せず保存するか、少なくとも完全なログを添付）
- 終了コード
- 実行前後の `git status --short --branch`
- 実行前後のHEAD commit hash

## 4. 禁止事項・作業範囲

今回許可されているのは、上記のValidator実行と結果確認のみ。

以下は行わないこと。

- pip install、依存更新、Pythonの追加インストール
- `git pull`、`fetch`、`checkout`、`reset`、`restore`、`clean`
- `git add`、commit、push（検証対象の作業ツリーに対して）
- Validator、manifest、Schema、Rollindex、データ、canonical docsの編集
- G01〜G25の状態変更、Gapを閉じる判断
- Live Hostテスト、心理学的主張・数式・Host間同等性・Afterglowの評価
- 検証結果の推測による補完

実行によって生成物やtracked filesの変更が発生した場合は、勝手に元へ戻さず、変更内容を報告して停止する。

## 5. 判定と報告

- 終了コード0かつ期待されたPASS出力が確認できた場合: `PASS — c2e-directory invocation`
- 非0、例外、依存不足、パス不整合などの場合: 実際の出力に基づいて `FAIL` または `BLOCKED` とし、原因を分けて記載する。
- 実行していない場合は必ず `NOT RUN` とする。ルート実行のPASSを、今回の別ルートのPASSとして流用しない。

結果は `docs/reports/` 配下に新規Markdownレポートとして記録し、PRを作成する場合は差分をこの報告書1ファイルに限定する。PRのマージは所有者の判断を待つ。既存レポートの書き換えや、C2E本体への変更は行わない。

レポートには、ルート実行PASSとmanifest 93/93一致は前回セッションの別検証結果であると明示し、今回の結果と混同しないこと。Validator PASSでも構造検証のみで、Live Host挙動の証拠ではないという制限を維持する。

## 6. 依頼の位置づけ

この依頼は、Museの2026-12-29付け再依頼のうち、未実施だった「c2e/ディレクトリからのValidator実行」だけを切り出したもの。実装変更、仕様確定、Gapの完了判定を許可するものではない。

— Nexus / 2026-12-30
