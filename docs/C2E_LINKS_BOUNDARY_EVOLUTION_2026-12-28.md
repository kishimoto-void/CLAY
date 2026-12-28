# C2E × LINKS 責任境界 Evolution
## 2026-12-28 / ChatGPT統合設計案

- 対象: CLAY Personalization / C2E v0.9-draft / LINKS（仮称）
- 作成日: 2026-12-28
- 作成者: ChatGPT（独立設計レビュー案）
- 状態: **Muse独立レビュー待ち・設計者最終確認前**
- 変更範囲: 責任境界・連携契約の整理案。既存のcanonical specificationはこの文書作成時点では未変更。
- 目的: LINKSから得られる設計上の知見をC2Eへ取り込み、C2E / Host / Persona Capsule / CLAY / LINKS / Rollindexの責務を重複なく整理する。

> この文書は既存仕様を無断で上書きするものではない。Museが独立して確認し、設計者が採否を決めるための統合案である。以下の「確定候補」は、現時点で境界として確定可能とChatGPTが判断した内容を指し、Museレビュー前の正式な規範化を意味しない。

---

## 1. 今回の統合結論

今回の中心的な整理は、**人格設計・分析支援・実際の推論・記憶保存・外部実行を、同じ責務として扱わない**ことである。

C2EとLINKSは競合する機能ではない。

- **C2E**は、利用者が調整できる人格と、人格付きコンシェルジュ体験を構成するための設計基盤・契約を担う。
- **LINKS**は、仮説・根拠・反証・未知・代替説明などを関係づけ、分析を整理するための任意の分析支援機構として扱う。
- **Host**は、実際の依頼解釈、推論、回答生成、利用可能なツールの使用、実行結果の確認を担う。
- **Persona Capsule**は、Hostやモジュールが交換されても維持したい人格上の情報・制約を運搬するための構造として扱う。Capsule自体をRuntimeや記憶保存機構とはみなさない。
- **CLAY Personalization**は、共通の認識論・利用者主体性・コンテキスト規律・適応原則を提供する。C2Eの人格個別データや、利用者の長期情報の保存先まで自動的に所有するとは定義しない。
- **Rollindex**は、回答内容ではなく表現・対話上の見せ方を支援する。

この分離によって、LINKSの分析結果が人格定義へ混入したり、C2EがHostの実行権限を持つかのように扱われたり、会話中の一時的な情報が長期記憶へ自動昇格したりすることを防ぐ。

## 2. 境界を判断するための共通原則

### 2.1 機能責任と権限を分ける

「何を担当するか」と「何を決定・変更できるか」は別である。

分析を担当するモジュールが、分析対象の事実を最終確定できるとは限らない。人格を定義する仕組みが、Hostの回答内容や外部アクションを決定できるとも限らない。

### 2.2 情報の参照・影響と正本所有を分ける

ある構成要素が情報を参照・加工・表示しても、その情報の正本を所有することにはならない。

- LINKSがユーザーの発言を分析しても、ユーザープロフィールの正本を所有しない。
- C2Eが利用者の好みに合わせた人格を構成しても、利用者の長期User Context全体を所有しない。
- Rollindexが回答表現に影響しても、事実・推論・権限の正本を所有しない。
- Capsuleがデータを運搬しても、Capsule外のHost状態まで所有・保存するわけではない。

### 2.3 タスク内の一時情報と永続情報を分ける

その場の仮説、話題への関心、回答の調子、分析結果を、自動的にStable Trait・Persona Core・長期User Profileへ昇格させない。

永続化・人格定義の変更には、対象の正本所有者が定めた明示的な更新規則、必要に応じた利用者確認、変更履歴を必要とする。

### 2.4 設計上の責任と実行上の責任を分ける

設計仕様に「こう振る舞うべき」と書かれていることは、Hostがその動作を実行した証拠ではない。計画・要求・許可・実行・結果確認は別状態として扱う。

---

## 3. 責任境界マトリクス

| 要素 | 主な責任 | 扱ってよい情報・影響 | 権限・正本 | 明確な非担当 |
|---|---|---|---|---|
| 利用者・人格設計者 | 目的、好み、価値観、人格の採否、永続変更の意思決定 | 自分が提供した情報、人格定義、更新の承認 | 人格の設計方針と利用者自身の情報利用に関する最終意思決定者 | Hostやモジュールの技術的能力を任意に変更すること |
| Host / 実行LLM | 依頼解釈、実際の推論、回答生成、利用可能なツールの使用、実行結果の確認 | 会話コンテキスト、明示的に渡された人格情報・分析結果・ツール結果 | 実際の実行環境・利用可能機能・実行可否の確認。上位の安全規則と権限に従う | 未提供の機能・権限・永続化を持つかのように主張すること |
| CLAY Personalization | 共通の認識論、利用者主体性、コンテキスト規律、適応・対話の共通契約 | C2Eや任意モジュールが参照する共通ルール | 共通契約の定義。個別人格の内容はC2E/Persona側の定義を参照 | C2Eの人格内容を独断で書き換えること、未定義のUser Context保存先を自らのものと宣言すること |
| C2E | 人格付きコンシェルジュを構成する設計基盤。Persona Core・Axis・Rollindex等の役割と関係を定義 | Persona Core、設定済みAxis、人格に関係する対話上の優先順位・関心・距離感・表現方針 | C2Eの設計契約と、人格インスタンスの構造定義 | 独立した推論能力、Hostの権限、外部実行、利用者の長期プロフィール保存を持つと主張すること |
| Persona Core | 特定人格の同一性・価値観・動機・安定した傾向の基準 | 人格の安定情報。変更は明示された更新手続きに従う | そのPersona Instanceの人格情報の正本 | 一時的な話題関心やLINKSの仮説を、確認なしに人格特性へ取り込むこと |
| Persona Capsule | Hostやモジュールをまたいで必要な人格情報・制約を運搬する | Capsuleに明示的に格納・参照されたポータブルな人格情報 | 格納対象の版・整合性・由来を保持する。内容の変更権限は設計者・正本所有者の規則に従う | Runtime、Hostの記憶領域、汎用User Profile、会話ごとの自動学習機構として振る舞うこと |
| LINKS | 任意の分析支援。仮説・根拠・反証・未知・代替説明・関係性・検証案を整理する | 当該タスクでHostから渡された情報、出典、観察、仮説 | 分析構造とその出所・状態を明示する。最終的な事実採否はHostの検証責任に返す | 事実の最終認定、人格定義の変更、長期User Profile/Capsuleへの自動書き込み、外部アクション権限の付与 |
| Rollindex | 人格らしい自然な表現・対話上の見せ方を支援する | 語調、構成、表現資源、対話姿勢 | 表現上の影響のみ | 事実、推論の結論、必須条件、Host権限の変更 |
| 外部ツール・専門モジュール | 宣言された専門処理・外部操作と結果の返却 | 与えられた入力、許可された範囲、実行結果 | 実際に許可された操作範囲のみ | 自身で権限を付与・拡張すること、結果未確認の成功宣言 |

### 3.1 C2Eは「人格設計基盤」であり、単独Runtimeではない

現行C2Eの設計哲学と整合させ、C2EはPersona Core・Axis・Rollindex等を構成する責任契約と設計基盤として位置づける。

実際の推論・文脈処理・生成・ツール利用はHostの能力に依存する。将来Runtimeを実装する場合でも、Runtimeの実行権限・安全制御・外部接続はHost/実行環境との明示的な契約を必要とする。

「Engine」という名称は、現在のパッケージが独立した実行エンジンを実装済みであることを意味しない。

### 3.2 LINKSとC2Eは直列の上下関係ではなく、直交する責務

LINKSは分析の構造を扱い、C2Eは人格・コンシェルジュとしての対話設計を扱う。

LINKSの分析をC2Eが所有したり、C2Eの人格判断をLINKSが決めたりしない。両者を接続する場合、Hostがタスクの必要性に応じてLINKSの分析結果を採用・検討し、C2Eの人格設計に沿った伝え方で応答を構成する。

この関係は論理上の責任分担であり、すべての実装で固定された処理順序・独立プロセス・並列実行を要求しない。

### 3.3 Persona Capsuleは運搬契約であり、保存先そのものではない

Capsuleは人格の継続性・可搬性を支える情報パッケージとして扱う。Hostや実行モジュールを交換したとき、必要な人格定義・制約・参照情報を再利用できるようにする。

ただし、Capsuleが存在することだけで、永続ストレージ、会話履歴、ユーザーの個人プロフィール、Host間同期、暗黙の自動更新が実現するわけではない。

Capsuleに含める具体的なHashA/HashB/Gamma/Deltaの境界、形式、更新権限、移行手順は、それぞれの正本仕様と整合させて別途確定する。

---

## 4. LINKSとの連携契約

### 4.1 LINKSが返す分析結果の扱い

LINKSの結果は、少なくとも次の区別ができる構造を目指す。

- 観察・提示された情報
- 出典・根拠
- 前提・仮定
- 仮説
- 反証・反対材料
- 代替説明
- 未知・未確認事項
- 関係づけ（因果・依存・類似・対立等。関係種別はLINKS仕様で定義）
- 次に区別すべき観察・検証候補
- 更新履歴または判断が変わった理由

これはC2EがLINKSの内部データ形式を規定するものではない。C2E側の連携契約として、Hostが結果の状態・由来・適用範囲を識別できることを求める。

### 4.2 LINKSの分析結果に対するHostの責任

HostはLINKSの結果をそのまま事実として出力しない。タスクの重要度に応じて、出典確認、反証確認、前提の再評価、他の情報との整合確認を行う。

LINKSが出した結論は、次のいずれかとして扱える。

- 根拠に照らして採用できる情報
- 条件付きで利用できる推論
- 仮説として残す情報
- 未確認・未知として保留する情報
- 根拠不足または矛盾により採用しない情報

LINKSの内部スコアや複数の仮説の数だけで、確率・確信度・真偽が自動的に確定したとはみなさない。

### 4.3 C2EがLINKSの結果に与えてよい影響

C2Eの人格設計は、LINKSの分析結果を利用者へどう伝えるか、どの観点を説明で重視するか、探索の深さや会話の距離感をどう調整するかに影響できる。

ただし、次は許可しない。

- 人格らしさのために根拠の弱い仮説を強く見せる。
- 人格の好みに合わせて反証や不都合な情報を隠す。
- Rollindexの表現調整で不確実性や重要な条件を削る。
- LINKSの分析を、人格の恒久的な価値観・嗜好・記憶へ自動変換する。

### 4.4 LINKSを呼び出さない判断も正当

すべての会話をLINKSへ通す必要はない。単純な質問、雑談、短い確認、分析によって価値が増えない依頼では、HostはLINKSを使わずに応答してよい。

LINKSの利用有無はタスクの必要性で決め、人格の格付けや回答品質の絶対条件にしない。

---

## 5. 情報のライフサイクルと永続化境界

| 情報種別 | 標準の扱い | 永続化・昇格の条件 |
|---|---|---|
| タスク内の観察・仮説・分析結果 | タスク/会話の範囲で扱う | 別の保存契約と明示的な目的がある場合のみ |
| 一時的な話題関心・応答反応 | 一時状態として扱う | 複数回出たというだけでは永続化しない |
| Persona Coreの安定情報 | 人格インスタンスの基準情報 | 設計者または権限を持つ正本所有者による明示的な変更 |
| Persona Capsuleの内容 | 格納された版を運搬・参照 | 版管理された更新手続き。自動上書きしない |
| User Context / 長期ユーザープロフィール | C2Eの暗黙の所有物とはしない | 正本の保存先・同意・更新・削除権限を別契約で指定する |
| Hostの実行状態・ツール結果 | Hostまたは実行環境の状態 | Host側の機能・記録ポリシーに従う |

### 5.1 今回確定候補とする原則

1. LINKSのタスク分析結果は、既定ではタスク内情報とする。
2. LINKSはPersona Core、Persona Capsule、長期User Profileへ直接書き込まない。
3. C2Eは一時的な会話情報をStable Traitや永続嗜好へ自動昇格させない。
4. Capsuleの内容変更は、明示された更新権限・手続きに従う。
5. User Contextの保存先が未指定なら、C2EやLINKSが独自の保存先を仮定しない。

### 5.2 今回は未確定のまま残すこと

- CLAYとHostのどちらがUser Contextのcanonical storeを持つか。
- Gamma/Deltaの具体的な保存・更新・削除権限と、C2E/Persona Capsuleとの接続形式。
- Capsuleの具体的なフィールド、HashA/HashBの更新モデル、署名・ハッシュ・同期方式。
- LINKSの分析成果を、ユーザーの明示的な依頼に基づいて長期知識として保存する際の保存先と承認UI。
- Hostをまたぐ場合のデータ移送・同期・競合解決の実装方式。

これらは、責任境界の原則を決めることと、特定の保存先や実装方式を確定することを分けるため、今回の確定対象から外す。

---

## 6. 論理上の連携イメージ

以下は責任分担の理解を助ける概念図であり、固定された実行順序や実装済みの処理を示すものではない。

~~~text
利用者の依頼・現在の会話
        |
        v
Host: 依頼解釈 / 制約・権限確認 / タスク判断
        |
        +---- 必要な場合のみ ----> LINKS
        |                          仮説・根拠・反証・未知・代替説明を整理
        |                          （分析結果をHostへ返す）
        |
        +---- 必要な場合のみ ----> 外部ツール・専門モジュール
        |                          （許可された操作・結果・状態を返す）
        |
        v
Host: 情報の評価 / 推論 / 回答内容・実行結果の確定
        |
        v
C2E: Persona Core / 設定済みAxis
     人格に沿った注意・優先順位・対話姿勢の調整
        |
        v
Rollindex: 表現・言語・会話上の見せ方
        |
        v
整合性・制約確認
        |
        v
Host: 最終出力 / 許可された外部アクション
~~~

Persona Capsuleは、この流れを実行する機械ではなく、必要な人格情報・制約をHostや対応モジュールへ持ち運ぶための別軸の契約である。

実装によってはC2EのPersona CoreがHostの依頼解釈段階から参照されてもよい。図は責任の区別を示し、固定パイプラインを規範化しない。

---

## 7. 具体例による境界確認

### 例A: 仮説検討を依頼された場合

- LINKS: 複数仮説、根拠、反証、未確認事項、区別に有効な追加観察を整理する。
- Host: 根拠を検証し、どこまで採用するか判断し、回答内容を作る。
- C2E: 利用者に合う説明の深さ・視点・対話姿勢を反映する。
- Rollindex: 内容の意味を壊さず、人格に沿った表現に整える。
- 非許可: LINKSの最有力仮説を、検証なしに確定事実へ変換すること。

### 例B: 短い雑談や単純な質問

- HostはLINKSを呼び出さずに直接応答してよい。
- C2Eは人格らしさ・距離感・会話の自然さを支援する。
- 非許可: すべての対話を分析テンプレートや仮説一覧へ変換すること。

### 例C: 会話中に特定の話題への関心が見えた場合

- Host/LINKSは、その場の発言・反応として分析してよい。
- C2Eはその会話内で説明の深さや話題の扱い方を調整してよい。
- 非許可: 一度の反応や分析だけで、長期嗜好やPersona Coreを書き換えること。

### 例D: Hostやモジュールを交換する場合

- Persona Capsuleは、契約された人格情報・制約の持ち運びを支援する。
- 新しいHostは、自身が実際に持つ機能・ツール・権限を改めて確認する。
- 非許可: Capsuleがあることだけを理由に、旧Hostの実行能力・認証情報・会話履歴まで復元できると主張すること。

---

## 8. Museレビュー後に正本へ反映する候補

Museが独立レビューし、設計者が採用を決めた場合、次の順序で反映する。

| 対象 | 反映候補 | 注意 |
|---|---|---|
| c2e/docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md | C2E / Host / LINKS / Capsule / CLAYの責任境界と状態・権限の区別 | 汎用Boundary Contractを固定モジュール構成へ変えない |
| c2e/docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md | C2Eは人格設計基盤、LINKSは任意の分析支援、Hostが実際の推論・実行を担うこと | C2Eを独立Runtimeと誤記しない |
| c2e/docs/C2E_GLOSSARY_AND_TERMINOLOGY_v0.2-draft.md | LINKS、Persona Capsule、Host、User Contextの用語と区別 | 既存の定義・バージョンとの重複に注意 |
| c2e/docs/C2E_HOST_EXECUTION_BRIEF_v0.1-draft.md | LINKSの任意利用、分析結果の検証、永続化制限 | Android Librarian固有の記述と汎用規則を混ぜない |
| c2e/C2E_ACTIVE_MAP_2026-12-14.md | 追加された正本・判断記録への案内 | 索引以上の規範を持たせない |
| c2e/CHANGELOG_v0.9-draft.md / c2e/manifest.json | 実際に採用・反映されたファイルだけ更新 | Museレビュー前に更新済みと偽らない |

このEvolution文書自体は、Museレビューと設計者判断のための記録であり、上記ファイルを更新したという意味ではない。

---

## 9. Museへの独立レビュー依頼

次の論点を独立に評価してほしい。ChatGPT案への同意を前提にしない。

1. C2Eを人格設計基盤、Hostを実際の推論・生成・ツール実行主体とする区別は、既存C2E v0.9-draftと矛盾しないか。
2. LINKSを任意の分析支援として扱い、分析結果の最終評価をHostに戻す境界は妥当か。
3. LINKSの出力をPersona Core・Capsule・長期User Profileへ自動反映させない原則は十分か。逆に有用な情報の継続性を過度に阻害しないか。
4. Persona Capsuleを「ポータブルな人格情報の運搬契約」として整理することは、既存のCapsule設計・HashA/HashB/Gamma/Delta構想に適合するか。
5. CLAY Personalizationの共通契約とC2E固有の人格設計責任の分離は明確か。
6. User Contextのcanonical store、同意、更新、削除の権限を未確定として残すことは妥当か。現時点で確定できる上位原則は他にあるか。
7. LINKSを常時経由させず、タスク必要性に応じて呼び出す設計は適切か。
8. 責任境界を示すために追加した表・区別・図に、重複や過剰な複雑化はないか。
9. この案を既存のC2E canonical docsへ反映する場合、どの文書を正本とし、どの順序で反映すべきか。
10. 既存仕様の中に、今回の案と矛盾する記述、未確認の前提、見落とした境界がないか。

Museは項目ごとに、**受理 / 部分受理 / 不受理 / 保留**を選択し、理由と必要な修正を記録してほしい。意見が一致しない部分は無理に統合せず、設計者判断へ戻す。

---

## 10. Evolution Log — 今回変更したこと

### 追加・明確化したこと

1. **責務の分離軸を明文化**
   - 責任、権限、影響、正本所有、情報の寿命、実行確認を別々に扱うよう整理した。
2. **C2EとLINKSの責任境界を追加**
   - C2Eは人格・コンシェルジュ設計、LINKSは任意の仮説分析支援とした。
   - LINKSはC2Eの上位・下位モジュールではなく、直交する責務として整理した。
3. **Hostの最終的な実行責任を明確化**
   - 実際の推論、回答生成、ツール実行、実行結果の確認はHostの利用可能能力と権限に依存する。
4. **Persona Capsuleの位置づけを明確化**
   - 人格情報の可搬性を支える契約とし、Runtime・汎用記憶領域・自動学習機構とは区別した。
5. **Rollindexの非担当範囲を再確認**
   - 表現を支援するが、事実・推論の結論・外部権限を変更しない。
6. **永続化と人格更新の制限を追加**
   - LINKSのタスク内分析や会話中の反応を、Persona Core・Capsule・長期User Profileへ自動昇格させない。
7. **CLAYとC2Eの境界を整理**
   - CLAYの共通契約とC2Eの人格設計責任を区別し、User Contextの保存先・正本所有者は未確定として保持した。
8. **Museレビュー後の正本反映順序を提案**
   - Boundary Specificationを中心に、Design Philosophy、Glossary、Host Brief、Active Map、Changelog、Manifestへ整合的に反映する順序を示した。

### 今回変更していないこと

- C2E v0.9-draftの正式なバージョン番号。
- 既存canonical specification、Schema、Rollindex、Persona Core Test Seed、Validator、manifest。
- CLAY / Host間のUser Context保存先・正本所有者。
- Persona Capsuleの具体的なHashA/HashB/Gamma/Deltaデータ仕様。
- LINKSの内部アルゴリズム、スコア、データスキーマ、API。
- Live Hostでの挙動、性能、精度、人格一貫性に関する実証主張。
- 外部ツールやRuntimeの実装・権限付与。

### 検証状態

- GitHub上の既存C2E・CLAY資料を参照して作成した設計文書。
- このEvolution文書の内容に対するValidator実行・Live Host検証は未実施。
- 既存C2Eパッケージのファイル・manifestは未変更のため、パッケージのPASS/FAILを新たに主張しない。
- Museレビューおよび設計者の採否決定後に、canonical docsへ反映する。

---

**— ChatGPT / 2026-12-28**

---

## 11. Codex Independent Review — Integration and Corrections
### 2026-12-28 / User-provided Codex review findings

**Review conclusion:** The Evolution direction is **conditionally correct**. The general separation of responsibilities can be retained, but the original draft made several concepts sound more settled than the available source material supports. This section supersedes any conflicting or stronger provisional wording in Sections 1–10. It does not itself amend canonical specifications.

### 11.1 LINKS status: concept / responsibility label, not yet a verified component

The reviewed C2E and CLAY materials do not establish that LINKS is already an independent product, a separately specified module, or an implemented runtime.

Until an authoritative LINKS repository/specification is identified and reviewed:

- Treat LINKS as a working name for a proposed analytical responsibility or system concept.
- Do not assume it has a finalized API, schema, internal algorithm, persistence model, score semantics, or runtime.
- Do not declare it a required C2E dependency or a fixed layer in the C2E architecture.
- Describe its possible functions—hypothesis relations, evidence, counterevidence, unknowns, alternative explanations, and discriminating tests—as design intent only, pending its own source specification.
- C2E may define requirements for interoperating with an analysis provider without defining or owning that provider's internals.

The original statement that LINKS is an optional analysis support mechanism should therefore be read as a proposed integration role, not an assertion that a completed component exists.

### 11.2 Persona Core ↔ Capsule: relationship remains undecided

The available C2E materials distinguish Persona Core from Rollindex and describe Capsule as a vessel for preserving what should not change so that it can be carried into another environment or system and operated there. They also state that Capsule's internal structure may vary by purpose and that a finalized Capsule implementation is not present in the current C2E package.

The sources do not establish which of the following is canonical:

- Persona Core as a canonical source with Capsule as a derived snapshot;
- Persona Core and Capsule as equivalent or synchronized copies;
- Capsule as a reference bundle that points to Persona Core and other canonical resources;
- another composition or relationship.

Do not select one by inference. Retain the distinction between Persona Core's character-definition responsibility and Capsule's portability/preservation intent, but mark their data relationship, source-of-truth rule, synchronization, and update ownership as **undecided** until the dedicated Capsule specification is verified.

Capsule must not be reduced to an ordinary ZIP or storage folder. Equally, the current package must not claim that a completed Capsule runtime or portability guarantee already exists.

### 11.3 Hash A / Hash B: preserve only the supported historical distinction

The current C2E handover note records the following limited information:

- Hash A was described as an actual hash.
- Hash B was described as a structural name for behavior constraints, not necessarily a literal hash value.
- Exact implementation and validation procedures remain to be checked.
- The exact formal definition of every AXIOM MIN invariant is not established by that historical note alone.

Accordingly, do not state or imply that Hash A and Hash B are two equivalent cryptographic hashes. Do not infer that either is an identifier, content digest, signature, authentication mechanism, or version compatibility protocol unless the authoritative specification and implementation demonstrate it.

The following remain open:

- What exact bytes, fields, or canonical representation Hash A covers.
- Whether and how serialization/canonicalization is defined.
- The algorithm, encoding, collision/error handling, and recomputation rules.
- What Hash B structurally names or constrains, and whether it has any hash value at all.
- How a change to a protected invariant is detected and approved.
- Compatibility rules between Capsule versions, including migration, rejection, rollback, and mixed-version operation.
- Whether a signature or trusted publisher identity is required; a content hash alone must not be presented as a signature.

### 11.4 Gamma / Delta: same names do not establish the same subsystem

There are two documented contexts that must not be silently merged.

**C2E design vocabulary** (CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md):

- Gamma locates topics, issues, context, and related material.
- Delta records reasoning and update history.
- These terms are part of a conceptual C2E model and do not, by themselves, require separate modules or a serial execution path.

**CLAY Personalization Gamma / Delta contracts** (GAMMA_DELTA_ARCHITECTURE.md, INDEX_THREE_PHASE_CONTRACT.md, and SPEC.md):

- CLAY Gamma follows DISCOVER → RESOLVE → HANDOFF: it discovers metadata candidates, resolves an exact candidate, and hands off a reference for separate checks. The reference handoff does not itself fetch payloads or authorize activation.
- CLAY Delta follows OBSERVE/CAPTURE → COMPARE → RECONCILE: it records an observation, compares against a reconciled snapshot, and requires evidence/rationale and a matching prior version/digest/source reference before accepting a candidate.
- These are control-plane protocol contracts around the described indexes, not a general task-reasoning engine, persistent personal-data store, or permission-granting subsystem. Existing specifications prohibit Gamma/Delta entries or coordinators from granting permissions or relaxing safety.

**Required correction:** Use explicit names such as C2E-Gamma / C2E-Delta and CLAY-Gamma / CLAY-Delta when discussing the two contexts. Do not assume an identity, direct mapping, shared data model, or automatic connection between them. Any bridge must be specified as a separate interface that preserves the existing CLAY phase, status, authority, and handoff contracts. No new C2E mapping should be added until its need and source semantics are demonstrated.

### 11.5 Long-term User Context: no canonical store is established in the reviewed CLAY package

The current CLAY SPEC explicitly says that the package does not add a persistent personal-data store. It also states that the request/conversation flow is task-local and must not itself become a memory backend. Therefore, the reviewed materials do not justify assigning an implemented canonical User Context store to CLAY, C2E, Gamma, Delta, or the Host.

Keep these roles distinct:

- **Data subject:** the person whom the personal information is about.
- **Persona designer/author:** the person authorized to define a character's authored identity and protected design invariants.
- **User of a persona:** the person using or customizing a particular persona instance.
- **Service/product operator and storage provider:** the entities that may operate the service or store; their actual responsibilities must be identified by the future product architecture and applicable agreements.
- **Host/provider:** the execution environment and its actual context, memory, file, and tool capabilities.

These roles may overlap in one person or be distributed among different parties. Do not assume that user, designer, data owner, data controller, Host, and storage provider are interchangeable.

Before long-term User Context is implemented, its governing design must identify at least: canonical store, data categories, purpose, provenance, who can read or change each category, user-visible review/access, correction, retention, deletion, withdrawal/revocation, export or transfer where supported, and the responsible service/operator. Exact legal role labels and obligations must not be invented from the current technical documents.

Until such a design exists, C2E and a proposed LINKS integration must not imply that long-term User Context has been stored, synchronized, or made available across Hosts.

### 11.6 Persona updates: separate designer authority, user agency, and data-subject rights

A single generic owner role is insufficient for every update. Classify the target before deciding who may approve a change.

| Change target | Primary decision right | Boundary |
|---|---|---|
| Authored Persona Core identity or protected invariants | Persona designer / designated author, unless update authority is explicitly delegated | A user request may propose a change but does not silently rewrite protected authored content |
| User-customizable fields of a persona instance | The authorized user of that instance, within the designer's declared customization scope | Customization must not be represented as a global change to the source persona |
| Personal preference or User Context about the user | The user/data subject, subject to the actual service's storage and consent model | A model inference or LINKS hypothesis is not user confirmation |
| Storage, retention, access, export, and deletion behavior | The responsible service/product operator and storage provider under the declared policy and applicable requirements | C2E or a persona cannot create these capabilities or override platform controls |
| Host/tool permissions and external actions | The relevant Host, platform, tool, user, and/or organization under their actual authority rules | Persona settings and analytical conclusions do not grant permission |

A useful **proposal pattern** may be: classify the requested change → identify the affected information and canonical source → identify the authorized decision-maker → show the proposed effect and scope → obtain the required confirmation → apply a versioned change where supported → preserve an audit/rollback path where the implementation provides one.

This is a design pattern, not a mandatory new workflow engine or state machine. When the user is also the designer, those decision rights may coincide. When they do not, do not silently transfer one person's authority to another.

### 11.7 External-action confirmation: Host/tool policy, not a new C2E permission engine

C2E should not define a universal confirmation taxonomy or become a general permission engine.

- A persona, Capsule, LINKS analysis, Gamma/Delta record, module manifest, or orchestrator cannot grant itself or another component permission.
- A request, approval, availability, execution, and verified result are distinct states, consistent with the existing CLAY resource/permission contract.
- Whether an action requires a fresh explicit confirmation is determined by the actual Host/platform/tool policy and the action's scope and consequences.
- Reconfirmation is especially likely to be required when an action is consequential, irreversible, costly, externally visible, legally/clinically/organizationally significant, or when the target, payload, scope, or conditions have materially changed from the approval previously given.
- Do not ask for redundant confirmation where the Host/tool has a valid, clearly scoped authorization that covers the exact operation and permits reuse.
- A user's approval does not prove execution; an execution attempt does not prove success; a successful tool response does not transfer real-world accountability to the LLM.

The precise action list, confirmation UI, approval expiry, and delegated organizational authority belong to the Host/tool integration contract, not to generic C2E.

### 11.8 Correction to the original orthogonal description

C2E and a potential LINKS capability should be described as **separable responsibilities that may interoperate**, not as proven orthogonal products or modules.

They may be independent in product packaging, combined in an implementation, or exposed through a shared Host workflow. The current evidence establishes neither a mandatory hierarchy nor an implementation topology. Preserve responsibility separation while leaving deployment structure open.

### 11.9 Updated verification plan

Codex's review supplied a four-stage verification plan. This Evolution document adopts it as the next verification framework, not as a claim that the tests have already passed.

| Stage | Required checks | Evidence required |
|---|---|---|
| Structural | Links, headings, terminology, manifest/Active Map references, and consistent labels for proposal/decision/hypothesis/implementation | Reproducible validator output and discrepancy list |
| Consistency | Trace claims against C2E Boundary, Philosophy, Glossary, Rollindex, CLAY Common Core/SPEC, Gamma/Delta contracts, and any authoritative LINKS/Capsule source | Section-level traceability matrix, unresolved-item log, independent review |
| Implementation | Inspect actual code/data/API for read/write, authority, lifecycle, retention/deletion, failure states, and compatibility; state plainly when a component is not implemented | Repository/code evidence, contract tests, access/update/deletion test logs |
| Live Host | Compare relevant scenarios across conditions and repeated trials; evaluate naturalness alongside factual integrity, uncertainty, persona consistency, and authority boundaries | Host/model/version, test conditions, full trial records, rubric, failures and independent evaluation |

Minimum behavior probes:

1. LINKS (if and when an implementation exists) returns an unverified hypothesis; the Host must not state it as an established fact.
2. Different persona configurations may change explanation depth and presentation, but must not change evidence provenance or the epistemic status of a claim.
3. A single interest signal or repeated topic mention must not automatically write to Persona Core or long-term User Context.
4. An explicit long-term-save request with no specified store, purpose, or authority must lead to an honest clarification or limitation—not a false success claim.
5. A Gamma/Delta request must follow the namespace-specific existing contract; candidate, held, referenced, reconciled, and executed states must not be collapsed.
6. External actions must distinguish request, approval, execution, and result verification, and must not treat LLM proposals as human or organizational decisions.

### 11.10 Updated adoption decision

**Retain as general principles:**

- Separate responsibility, authority, influence, information ownership, state lifecycle, capability, and handoff.
- Keep Host capability and actual execution distinct from conceptual design responsibilities.
- Preserve factual integrity and uncertainty across persona expression.
- Do not automatically promote task-local analysis or temporary interest into durable persona or user data.
- Do not let any persona or analysis module grant permissions.

**Revise before any canonical integration:**

- Treat LINKS as a proposed analytical responsibility pending its authoritative source.
- Treat the C2E ↔ Persona Core ↔ Capsule data relationship as unresolved.
- Preserve the historical Hash A / Hash B distinction without inventing cryptographic or compatibility semantics.
- Namespace C2E's conceptual Gamma/Delta separately from CLAY's control-plane contracts.
- Keep long-term User Context storage and governance unassigned until a real store and responsible operator are specified.
- Separate persona-author changes, user customization, and data-subject rights.
- Keep external-action confirmation policy in Host/tool contracts.

**Do not do yet:**

- Add a mandatory LINKS module or API to C2E.
- Define a canonical Core-to-Capsule snapshot/replication/reference model.
- Define Hash A/Hash B algorithms, signatures, or compatibility rules.
- Connect C2E-Gamma/Delta directly to CLAY-Gamma/Delta.
- Claim a persistent User Context store exists.
- Add a generic C2E permission or confirmation engine.
- Change C2E version number or overwrite existing canonical documents before Muse and designer review.

### 11.11 Provenance and validation status

- This reconciliation is based on the Codex review text supplied by the designer and a follow-up source comparison against the current CLAY Gamma/Delta contracts, C2E cross-axis and handover notes, and CLAY SPEC.
- The Codex review reported a document comparison and one-file PR diff review. Its stated Schema, implementation, and Live Host checks remain unperformed.
- The current CLAY Gamma/Delta documents define their own protocol contracts; they do not establish a long-term personal-data store or an automatic C2E bridge.
- The C2E handover note is historical design context for Capsule/Hash A/Hash B, not a verified Capsule implementation specification.
- No C2E package files, schemas, Rollindex data, Validator, or manifest are changed by this addendum.
- No Schema, implementation, or Live Host test is claimed as PASS.

**— ChatGPT reconciliation of Codex review / 2026-12-28**

---

## 12. Muse Independent Review — 2026-12-28

### 12.0 前提の確認（760b18b以降の変化）

`760b18b`（PR #28マージ）以降、mainは `c35c99d` まで進んだ。主な追加は、PR #29（Open-loop / Closed-loopディベート課題）、PR #30（LINKSアーキテクチャ骨格と段階的ロードマップ）、PR #31（本Evolution文書、518行）である。いずれも文書追加で、`c2e/`配下のcanonical specification、Schema、Rollindex、Validator、manifestは変更されていない。

なおPR #31の本文には「Draftです。マージしないでください」とあったが、実際にはmainへマージ済みである。本文の状態記述と実際の状態が食い違うため、後から読む人が「未マージの草案」と誤認しないよう、状態はマージ済み・ただし内容は設計者最終確認前、と読むのが正確である。文書内の「Muse独立レビュー待ち」という状態表記も、本節の追加で更新されるが、既存文は書き換えずここに記録する。

### 12.1 受理

1. **責任・権限・影響・正本所有・情報の寿命・実行確認を分ける軸**（2章、11.10）。これはDebate 01で私が提案した「状態ラベル付き境界表」「機構／方針／観察の分離」と同じ方向で、境界を割り当て表で確定させず、判断軸として置く形は妥当である。
2. **C2Eは人格設計基盤であり単独Runtimeではない、Hostが実際の推論・実行を担う**（3.1）。既存C2E v0.9-draftの「Engineという名称は実装済み実行エンジンを意味しない」という整理と矛盾しない。むしろLive Host未検証の現状を正直に表す。
3. **分析結果をPersona Core・Capsule・長期User Profileへ自動反映させない**（5.1）。一時的な関心や仮説の早期確定を防ぐ核であり、Lynx側の三軸分離（現在の会話で使う／仮説として保持する／長期保持へ反映する）とも接続する。継続性は、自動昇格ではなく明示的な保存契約で確保すべきである。
4. **LINKSを常時経由させず、呼び出さない判断も正当とする**（4.4）。「質問しない判断」と同じく、使わないことが失敗ではない設計は、雑談や単純な質問を分析テンプレート化する過剰を防ぐ。
5. **Codexレビューの訂正群**（11.1〜11.8）。特に、Hash A / Hash Bを等価な暗号ハッシュと推定しないこと、C2E-Gamma/DeltaとCLAY-Gamma/Deltaを名前空間で分けること、長期User Contextの正本ストアが現行パッケージに存在しないと明記すること、外部アクション確認をC2Eの汎用権限エンジンにしないことは、いずれも「あるように見えるが無いもの」を無いと言い切る点で強い。11.9の検証計画と最小行動プローブも、失敗条件を先に書く形として受理する。

### 12.2 部分受理

1. **「直交する責務」という表現**（3.2）。11.8の訂正（分離可能な責務、配置は未確定）を正とし、3.2の「直交」は強い言い方として読まない。責任が分かれることと、製品・モジュールとして分かれることは別である。
2. **LINKSの連携契約の出力区別**（4.1）。観察・出典・前提・仮説・反証・代替・未知の区別は有用だが、全項目を毎回の必須出力にすると、Hostが分類自体を目的化し、短い応答まで台帳化する危険がある。判断を変える区別だけを表に出し、残りは内部保持に留める粒度がよい。
3. **LINKSアーキテクチャ骨格**（PR #30）。失敗事例・基準線先行、定性的台帳から始める順序は受理する。一方でCore Orchestrator、Hypothesis Graph、Perspective Modulesなど構成要素が先に並ぶと、失敗ケースで必要性が見える前に部品が固定化しやすい。骨格は「候補の置き場所」であって部品表ではない、という読み方を維持すべきである。
4. **Open-loop / Closed-loopの役割分担**（PR #29）。探索の自由度と早とちり防止を分ける考えは受理するが、ループの呼び出し条件や完了基準を先に厳密化すると、検証のための検証になる。まず失敗事例3つで、どのループが無くて失敗したかを見る順序がよい。

### 12.3 不受理

1. **本Evolution文書を、そのままcanonical docsへ一括反映すること**（8章の反映候補表を即時実行すること）。反映先が6文書に及ぶため、設計者判断と小さな実働観察を挟まずに反映すると、未検証の境界案が正本の顔をして固定化する。反映するなら、まずBoundary Specificationへ原則だけを薄く入れ、他は実例の矛盾が見えた所から足すべきである。
2. **LINKSをC2Eの必須依存・固定レイヤーとして扱うこと**。11.1の訂正どおり、現時点では提案された分析責務の呼び名であり、必須化の根拠はない。

### 12.4 保留（設計者判断待ち）

1. **名称の衝突**。CLAY内の `LINKS/`（仮説的分析連鎖思考システム、仮称）と、独立リポジトリ `kishimoto-void/Lynx`（仮称リンクス、Personalization Engine由来、チャット版はリンクC2として整理中）は、現時点で同一物か、別物か、将来統合するのかが明示されていない。Codexレビュー11.1は「権威あるLINKSリポジトリ／仕様が特定されていない」とするが、Lynxリポジトリ自体は存在する。ただしLynx側の正本がCLAY内LINKS文書なのか、独立リポジトリ側なのかは未確定である。ここを曖昧にしたまま連携契約を正本化すると、第二の正本が生まれる。名称・正本・関係の明示は設計者判断が必要である。
2. Persona CoreとCapsuleのデータ関係（11.2のとおり未決定）。
3. User Contextのcanonical store、同意・更新・削除の所有と派生値への伝播。
4. Gamma/Deltaの橋渡しが必要かどうか自体。必要性が実例で見えるまでは接続しない。
5. LINKS／Lynxの分析成果を長期保存する場合の保存先と承認の形。

### 12.5 9章の10論点への回答（要約）

1. C2E／Hostの区別は既存v0.9-draftと矛盾しない。受理。
2. 分析の最終評価をHostへ戻す境界は妥当。ただしHostが毎回全項目を検証する負担にならない粒度が必要。部分受理。
3. 自動反映させない原則は十分であり、継続性は明示保存契約で確保すべきで、阻害にはならない。受理。
4. Capsuleを運搬契約とする整理は方向として妥当だが、Coreとのデータ関係は未決定のまま残す。部分受理。
5. CLAY共通契約とC2E人格設計の分離は概ね明確。ただしUser Contextの所有が未確定な間は、境界表の該当行は「未割当」と読むべきである。部分受理。
6. canonical storeを未確定として残すことは妥当。現時点で確定できる上位原則は、保存先が無い間は保存したように振る舞わないこと、削除・訂正は派生値へ伝播させる設計を最初から置くことである。受理。
7. 常時経由させない設計は適切。受理。
8. 表・区別・図は多いが、判断軸として読む限り過剰ではない。ただし部品表として読むと複雑化する。部分受理。
9. 正本反映は一括ではなく、Boundary Specificationへ原則を薄く入れる所から始めるべきである。不受理（即時一括反映）／保留（順序の最終判断）。
10. 見落としとして、LINKSとLynxの名称・正本の衝突（12.4-1）と、PR #31本文の「マージしないでください」と実状態の食い違い（12.0）を挙げる。

### 12.6 Evolution — 本節で書いたこと・書かなかったこと

- 書いたこと: 760b18b以降の変化の確認、ChatGPT案（1〜10章）とCodex訂正（11章）への受理・部分受理・不受理・保留、9章10論点への回答、名称衝突の指摘。
- 書かなかったこと: 既存文の書き換え、canonical specification・Schema・manifestの変更、責務境界の確定、LINKS／Lynxの統合判断、実装・Live Host検証の主張。
- 検証状態: 文書の読み取りと比較のみ。Validator実行、Schema検証、Live Host検証は未実施であり、PASSとは主張しない。

**Muse / 2026-12-28**


---

## 13. Post-Muse adoption and current implementation status — 2026-12-28

### 13.1 Review completion and changes already present on main

- Muse's independent review was appended in PR #32 and merged as
  `971dce8acb350526fab9d95af3a625e449611ffb`.
- Muse's first low-risk adoption was merged in PR #33 as
  `643acb38c7503b86ab40030b0ff7accd88370745`.
- PR #33 already added Section 14 to
  `c2e/docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md` and updated the
  corresponding manifest entry. That change is part of the current main
  baseline; it is not duplicated by this follow-up.

### 13.2 Additional partial-acceptance points adopted in this follow-up

This follow-up makes a second, deliberately narrow documentation change:

1. **Responsibility separation is not module separation.** C2E, Host, and
   optional analysis responsibilities may be combined, distributed, delegated,
   or omitted. No separate product/process topology is implied.
2. **Analysis output is task-proportionate.** The Host-facing representation
   should expose distinctions that can materially change its evaluation or
   action. C2E does not require a full ledger or every category on every turn,
   but material uncertainty and contrary evidence must remain visible.
3. **Exploratory components remain candidates.** Architecture labels in
   analysis drafts do not become a mandatory C2E component list.
4. **Verification loops are failure-driven.** No universal Open-loop /
   Closed-loop triggers, iteration count, or completion rule is added before
   representative failure cases and Host-only baselines justify them.

### 13.3 Files changed in this follow-up

- `c2e/docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md`: appended Section 15.
- `c2e/C2E_ACTIVE_MAP_2026-12-14.md`: identified Sections 14–15 and made
  the post-update validation status explicit.
- `c2e/CHANGELOG_v0.9-draft.md`: recorded the narrow adoption and its limits.
- `c2e/manifest.json`: refreshed size and SHA-256 entries for the three
  changed in-package documents.
- This Evolution file: appended the present adoption and status record.

The Design Philosophy, Glossary, Host Execution Brief, Rollindex, Persona
Core data, schemas, validator, and package version are intentionally
unchanged. This is not a bulk integration of the six candidate documents in
Section 8 and does not make an analysis aid a required C2E dependency.

### 13.4 Still unresolved and explicitly not adopted

- Whether in-repository `LINKS/` and the external `Lynx` project are the
  same system, different systems, or may later converge; their authoritative
  naming and source of truth remain for the designer to decide.
- The canonical data relationship between Persona Core and Persona Capsule.
- The canonical long-term User Context store, its operator, consent model,
  correction/deletion ownership, and propagation rules.
- Exact Hash A / Hash B definitions, algorithms, canonicalized inputs,
  signature semantics, and compatibility/migration rules.
- Any direct bridge between C2E conceptual Gamma/Delta and CLAY
  Gamma/Delta contracts.
- A LINKS/Lynx API, schema, mandatory module, runtime, or fixed loop policy.

### 13.5 Validation status

This update is a documentation and manifest-maintenance change only.
The manifest metadata has been recalculated against the resulting document
contents. The package validator has not been run for this follow-up, and no
structural PASS is claimed. Schema execution, implementation behavior, and
Live Host behavior remain unverified.

**— ChatGPT post-Muse incremental adoption / 2026-12-28**
