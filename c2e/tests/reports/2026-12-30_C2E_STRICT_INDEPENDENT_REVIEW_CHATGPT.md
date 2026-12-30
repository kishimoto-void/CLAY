# C2E 厳密独立レビュー — ChatGPT 評価・問題点・改善提案

- **作成日:** 2026-12-30
- **発言者:** ChatGPT（独立レビュー）
- **対象リポジトリ:** kishimoto-void/CLAY
- **調査対象:** main / c289e19febdda699cf8660aa7fcc3fa9c8e36fb5
- **C2E package tree:** 1a5d43480ef8b6e67769137fcc0921b0b9a56607
- **Package version:** 0.9-draft
- **文書種別:** 非規範・独立監査報告書
- **位置づけ:** 設計・仕様・データ構造・検証方法のレビュー。仕様変更、実装採用、Gap closure、リリース承認ではない。

---

## 0. 監査上の前提と証拠の扱い

本レビューは、GitHub上のmainに存在するファイル、関連する監査報告、検証記録、議事録、PR差分を読み取り専用で確認した独立評価である。設計者の意図を推測で補完せず、文書に明記された状態と、実際に確認できた成果物を分けて扱う。

### 0.1 証拠区分

| 区分 | 意味 |
|---|---|
| **確認事実** | main上のファイル、Git tree、PR状態、記録された実行ログから直接確認できる内容 |
| **限定的推論** | 複数の確認事実から合理的に導けるが、実装・実行そのものを観測したわけではない評価 |
| **改善提案** | 具体的な失敗・曖昧さ・運用コストを減らすための候補。採用決定ではない |
| **設計者判断待ち** | 価値判断、責任分担、保存方針、製品化方針など、レビュー担当が決定してはならない事項 |

### 0.2 今回の検証限界

- 本レビュー自体ではPython Validatorを実行していない。過去の実行ログと、その後のC2E package treeの同一性を確認した。
- Live HostでPersona / Rollindex / Loading Contractの会話挙動を実行していない。
- 心理学的妥当性、人格の実在性、Afterglowの永続性、他Hostとの同等性を検証していない。
- 外部サービスの内部モデル、内部プロンプト、実装方式は確認していない。
- GitHub上のドキュメント監査であり、デプロイ済みRuntimeや非公開環境のセキュリティ監査ではない。

「文書に書かれている」「テストケースが存在する」「ValidatorがPASSした」「Hostが実際にその通り動いた」は別の証拠である。本書ではこの4つを混同しない。

---

# 1. 総合判定

## 1.1 結論

**C2E v0.9-draftは、人格・表現を設計するための概念フレームワークとしては、責任境界と未確定事項の扱いがよく整理されている。一方、動作する人格エンジン、永続メモリ基盤、Host間で同等に動く実行仕様としては未完成である。**

特に評価できる点は、人格の個性を固定台詞や強制的な振る舞いに還元しないこと、責任と権限・所有・影響・引き渡しを分けていること、事実と解釈を混同しないこと、一時的な関心を安定した人格特性へ自動昇格させないこと、Hostの安全・能力・権限をC2Eが上書きしないことだ。

ただし、概念上の分離が整っていることと、実際のHostがその分離を守れることは別である。現状の成果物からは、C2EのRuntime、Persona Coreの永続ストア、Host adapter、Capsule同期、LINKSとの実行統合は確認できない。実動作の証拠も未取得である。

現時点での適切な位置づけは、**設計・レビュー・実験のためのドラフトパッケージ**である。これを完成製品・実証済み人格技術・独立稼働エンジンと説明するのは、現段階の証拠を超える。

## 1.2 成熟度の評価

| 評価領域 | 判定 | 厳密な理由 |
|---|---|---|
| 設計哲学・非目標 | 比較的強い | 固定人格製品ではなく、個別設計の基盤とする方針が明確。未確定領域を残すことも許容する |
| 責任境界・権限境界 | 比較的強い | Responsibility / Authority / Influence / Ownership / Handoffを区別。Host Safetyや外部権限をC2Eの外に置く |
| Persona Core / Axisの仕様 | 発展途上 | 概念と設計指針はあるが、正式なAxis構成・汎用データ契約・永続化方式は未確定 |
| Rollindexの表現設計 | 中程度 | 表現資源と人格判断を分離し、非強制性も明記。ただし実際のHostによる責務分担・優先関係は未検証 |
| 構造検証 | 証拠あり | Validator、Schema、fixture、manifestがある。対象範囲を限定したPASS記録もある |
| Host実動作検証 | 未検証 | Live Host計画は存在するが、現行設計を評価できる実行済み結果がない |
| Runtime / adapter / persistence | 未実装・未確定 | C2E配下で確認できる主な実行コードはValidator。人格Runtimeや永続User Contextの実装は確認できない |
| 他Hostへの移植性 | 目標段階 | ChatGPT向けのLoading ContractやHost Briefはあるが、複数Hostで同一条件を比較した証拠はない |
| ドキュメント管理 | 整理されているが重い | Active MapやTrackerは役立つ一方、参照資料・履歴アーカイブ・作業中Draftが増え、配布範囲の分離が未完 |
| データガバナンス | 重要な未決事項あり | User Contextの正本、同意、訂正、削除伝播、Fragment保存責任などが未確定 |

## 1.3 最も重要な指摘

1. **最大の未解決事項は、人格設計の良し悪しではなく、Host上で意図した責務・境界が実際に再現されるかどうかである。**
2. **G01〜G25はすべてuntestedであり、合成ケースやValidator PASSで代替できない。**
3. **User Context / Persona Core / Capsule / Fragment / Memoryの保存責任と削除伝播が未確定のまま、永続的な個人化機能を実装へ進めるべきではない。**
4. **RuntimeやLINKSは未実装だが、それだけで現行C2Eの欠陥とは言えない。現行C2Eが設計基盤であるという定義と整合する。**
5. **LINKS設計文書に未解決の参照先がある。これは設計思想とは別の、文書の追跡可能性の問題である。**

---

# 2. 調査対象とmainの現状

## 2.1 mainの固定点

| 項目 | 確認値 |
|---|---|
| main HEAD | c289e19febdda699cf8660aa7fcc3fa9c8e36fb5 |
| HEADのコミット内容 | Debate 14 — Fragment共同整理へのMuse独立レビュー追加 |
| C2E package tree SHA | 1a5d43480ef8b6e67769137fcc0921b0b9a56607 |
| Package version | 0.9-draft |
| manifest登録数 | 93 |
| manifest自身を含むC2E直下ツリーのblob数 | 94 |

C2E package treeのSHAは、直近のValidator・manifest検証記録で比較対象になったtreeと一致している。main上の直近変更にはC2E外の提案・議事録・レポートの追加が含まれるが、今回取得したmainのC2E treeは同一である。

このため、過去の検証ログを「現在のmain HEADそのものを再checkoutして実行した結果」と言い換えることはしない。一方で、**検証済みC2E package treeと現在mainのC2E package treeが同一である**という範囲では、以前の実行証拠を現在のC2E package内容に適用できる。

## 2.2 C2E配下に存在する主要資産

- 入口・状態管理：README、README_CHATGPT_START_HERE、Active Map、Roadmap、Changelog
- 設計文書：Design Philosophy、Boundary Specification、Glossary、Persona Core、Axis、Rollindex、Loading Contract、Host Execution Brief、Personalization Engine提案
- データ：Android Librarian Persona Core Test Seed、Android Librarian Rollindex
- 構造定義：Rollindex / Axis / Boundary Schema
- 実行コード：Package Validator
- 試験資産：Test Protocol、Live Host pilot plan、YAML scenario / fixture
- 履歴・参照：references、過去版baseline、引継ぎ文書、レビュー資料、nested ZIP、DOCX

## 2.3 実装についての厳密な見方

C2EのValidatorは実行可能なPythonコードである。しかし、これはパッケージの構造・構文・Schema・manifest・fixtureなどを検査するツールであり、人格を生成するRuntimeではない。

今回確認したC2Eツリーからは、次の実装は確認できない。

- Persona Coreを解釈して応答を形成する独立Runtime
- Host固有APIを抽象化するAdapter
- User Contextの永続保存・訂正・削除を行うデータストア
- Capsuleの保存、署名、同期、migration、復元の実装
- Gamma / Deltaの実行可能な永続インデックス
- Fragmentの保存・参照・再構成Runtime
- LINKSとの実行可能なAPI接続
- Host間の挙動差を吸収する互換レイヤー

これは「存在しないから設計が間違っている」という意味ではない。現行READMEはC2EをHost LLM上のCharacter Concierge体験を設計する実験的な基盤・概念Draftとして説明している。現行定義を守る限り、Runtimeの不在は直ちに欠陥ではない。

---

# 3. 強み — 維持すべき設計原則

## 3.1 責務と権限を混同しない

Boundary Specificationの中核である、Responsibility / Authority / Influence / Ownership / Handoffの区別は重要である。

特に以下の点は維持すべきである。

- ある要素が情報に影響しても、その情報の所有者とは限らない。
- Persona Coreが人格の判断傾向を定義しても、事実の正しさやHostの安全制約を支配しない。
- Rollindexが表現を支援しても、Persona Coreの判断規則や事実を上書きしない。
- Optional analysis aidが存在しても、Hostへの命令権や保存権限を自動的に得ない。
- 人間・Host・外部ツールの権限は、C2E内の人格設定から発生しない。

これは機能を増やすほど重要になる。機能単位を増やすことより、責任・権限・情報所有の意味を保つことを優先すべきである。

## 3.2 人格を固定台詞へ還元していない

RollindexがPhraseやStart / Body / Shift / Endを固定台本ではなく選択資源として扱い、人格の個性を判断傾向・注意・優先順位・探索の仕方に求めているのは妥当である。

ただし、設計文書の方針が妥当であることと、出力の自然さが確認済みであることは別である。G07、G08、G12、G16、G23などを通じて、反復・過剰演出・定型化が実際に起きないか確認する必要がある。

## 3.3 未確定を未確定のまま保持する

intentional_undefined / undecided / missing_input / unsupported / unknownの区別は、未記載の値をAIが都合よく補完する事故を減らす。

この区別は、Personaの由来・名前・能力・感情・User Context・保存状態など、誤った断定の影響が大きい情報で有効である。

一方、状態ラベルは書かれているだけでは守られない。誰が状態を決め、誰が変更でき、どの証拠が変更を許すのかが重要な項目では、所有者と変更履歴を確保する必要がある。

## 3.4 AfterglowとMemoryを同一視しない

Afterglowを仮説的な影響として扱い、MemoryやContext Carryoverと分け、隠れた永続状態を主張しないという説明は適切である。

残すべき注意点は、Afterglowという説明語がHostの実際の保持能力を超えた説明に使われる危険である。実験では、通常の会話履歴、外部Memory、明示的に保存した状態、単なる出力の類似性を分けるべきである。

## 3.5 Runtime / LINKSを必須化していない

Boundary §§14–15は、論理上の責務分離から別プロセス・別製品・別パッケージの存在を推論しないよう明記している。LINKSも任意の分析支援候補として扱い、Hostの判断やユーザーへの回答を代行しない。

これは過剰なアーキテクチャ化を防ぐ点でよい。現段階では、実装すること自体を成果とせず、追加機能がHost単体の基準線より具体的な失敗を減らすかどうかで判断するべきである。

---

# 4. 重大な問題点・リスク

本節は実証済みの不具合一覧ではない。設計の弱点、運用時に破綻し得る箇所、未検証の前提を区分している。

## 4.1 P1 — 実動作の証拠がない

**確認事実**

- Live Hostの8ケースは計画として存在する。
- Test Protocolは合成シナリオ、評価方法、証拠の扱いを説明している。
- Validatorは構造検査を行うが、各YAMLシナリオをLLMに実行させて行動を評価するものではない。
- G01〜G25はすべてuntested。

**問題**

現行の設計文書が実際のHostでどの程度守られるかは未確認である。特に「Persona CoreとRollindexの分離」「適切な探索」「自然な会話」「明示指示の優先」「記憶と一時状態の分離」は、ドキュメント上の宣言だけで成立したとみなせない。

**改善案**

- Host-only baselineとC2E-loaded条件を同一タスクで比較する。
- ケースごとに試験前に観察項目と判定基準を定める。
- Host / model / version / prompt / loaded files / memory状態 / tool状態 / commitを記録する。
- raw output、評価者の解釈、採用可否を別々に保存する。
- 1回の成功を安定性能とみなさず、独立セッションで反復する。
- 合格条件はC2E設計者が承認する。レビュー担当が勝手にPASS条件を決めない。

## 4.2 P1 — User Contextの正本・同意・削除伝播が未確定

**確認事実**

Boundary §14は、長期User Contextの正本が確立していない場合に、保存・同期済みのように振る舞わないことを明記している。保存先が存在する場合の訂正・削除伝播も課題として残されている。

**問題**

個人化の価値は継続的な情報利用にある一方、保存責任・同意・訂正・削除が未確定のままデータ構造だけを先に作ると、参照先や派生値だけが残る危険がある。

特にFragmentを導入する場合、元の発言が削除されても、Gamma / Delta / Capsule / Persona Core / 派生要約に断片や解釈が残る可能性がある。

**改善案**

実装前に最低限、以下を設計者判断として確定する。

1. User Contextの正本はどこか。Host管理か、別ストアか。
2. 収集・保存・更新・共有の主体と、利用者の同意範囲は何か。
3. 原文、解釈、要約、派生属性、インデックス、キャッシュの関連をどう追跡するか。
4. 訂正・削除時にどこまで伝播するか。
5. 保存しない／保存を拒否する／削除済みである状態をどう表すか。
6. Hostを変更した場合に、どの情報を持ち運べるか。

これは単にSchemaへ字段を追加すれば解決する問題ではない。データの所有者・権限・ライフサイクルを決める必要がある。

## 4.3 P1 — 情報の存在・供給・読解・理解が混ざりやすい

**確認事実**

Loading Contractでは、Manifestに登録されていること、Hostがアクセスできること、実際に必要な内容を検査したことは別の主張であるとされている。open PR #47ではavailability / accessの二軸とG21-A/B/Cの細分化が提案されているが、今回の調査時点でPR #47はmain未マージである。

**問題**

ファイルがある、Hostへ渡された、必要な範囲が読まれた、正しく理解された、という4段階は同一ではない。特にHostの自己申告を内部状態の証拠と扱うと、誤った「読了」記録を作る可能性がある。

**改善案**

- PR #47の方針のように、task scope、resource availability、content access、inspection evidenceを混同しない。
- 「理解した」という自己申告を独立した証拠と扱わない。
- 実際に供給したファイル範囲と、出力が根拠づけている範囲を別々に記録する。
- 証拠がなければunknownを残す。
- すべての普通の会話で状態ラベルを表示する設計にはしない。

PR #47は有用な改善候補だが、未マージのため本レビューでは現行mainの仕様として引用しない。

## 4.4 P1 — 設計者と評価者の承認責任が未割当

**確認事実**

Gaps trackerにはMaintainer / acceptance authorityが「C2E designerによる指定待ち」と記され、採用基準も設計者判断待ちとされている。

**問題**

テストを実施しても、誰が結果を評価し、どの条件でGapを閉じるかが未定義だと、結果の蓄積が状態更新につながらない。AI同士のレビューが何度増えても、設計者の承認なしに規範化してはならない。

**改善案**

各Gapに対し、少なくとも次の役割を区別する。

- Test author：試験条件を準備する人
- Executor：Host上で実行する人
- Evaluator：出力を事前定義した基準で評価する人
- Acceptance authority：Gapの状態変更を承認する人

一人が複数役割を兼ねてもよいが、記録上は役割を分ける。現在はこれらを一律にユーザーへ割り当てない。

## 4.5 P1 — LINKS設計骨格の参照切れ

**確認事実**

LINKS Architecture Skeletonには次の資料名が参照されているが、今回確認したmain tree内に該当ファイルは見当たらない。

- LINKS_Adaptive_Deflection_Review_2026-12-27.md
- LINKS_Generic_Exploration_and_Multi_Perspective_Verification_Design_2026-12-28.md

**問題**

これらが会話内の一時資料なのか、別リポジトリなのか、未収載の内部資料なのかが文書から追跡できない。参照先が不明な状態では、後続レビューが根拠を再確認できない。

**改善案**

設計者に出典を確認し、次のいずれかを明記する。

- リポジトリ内資料なら現行の正確なパスを示す。
- 別リポジトリ・外部資料なら、公開可能なURLと取得日を示す。
- 会話内の一時案で正式資料が存在しないなら、その旨と文書上の位置づけを明記する。
- 不要になった参照なら、参照削除の承認を得る。

レビュー担当が資料名から内容を復元したり、存在しないURLを作成したりしてはならない。

## 4.6 P2 — 論理レイヤーの説明が実行順序に見える危険

**確認事実**

RollindexはHost content formation、Axis interpretation、optional optical interpretation、Layer 1 / 2 / 3などを列挙する一方、これらは論理上の責務であって、固定の物理モジュールや全Host共通の実行順序ではないと明記している。

**問題**

仕様の複数箇所で順序付きの列挙が繰り返されると、読者やHostが固定パイプラインとして誤解する余地がある。特に「三層が連続処理として実際に動作する」ことを、現行文書だけで保証することはできない。

**改善案**

- 各Layerに「責務」「入力」「出力」「変更してはならないもの」「省略可能条件」を対応づける。
- 順序付きリストには「説明用の整理順であり、実行順序ではない」と明記し続ける。
- L1とL2の重複は名称だけでなく、同じ出力を二度書き換える事例があるかで評価する。
- G14 / G15のLive Host結果が得られる前に、独立Runtimeや固定パイプラインを作らない。

## 4.7 P2 — Persona Core / Capsule / User Context / Memoryの責務境界が不完全

**問題**

各概念の説明はあるが、次の差分を実装可能なレベルで完全には定義していない。

- Persona Core：キャラクターの比較的安定した価値・動機・判断傾向
- Capsule：Persona情報を運搬・再利用するための構想
- User Context：利用者に関する情報
- Memory：過去の出来事・情報を保持する仕組み
- Session Context：現在の会話で利用可能な情報
- Gamma / Delta：話題への参照、解釈・判断の更新履歴としての概念
- Fragment：共通スロットへ押し込むと意味が変わる情報を保持する提案

これらは目的が異なるが、参照関係・正本・保存期限・削除・アクセス制御は別の問題である。

**改善案**

データ形式を先に固定せず、概念ごとに「何を保持するか」「何を保持しないか」「誰が所有するか」「いつ消えるか」「何を参照できるか」を表にする。設計者が承認するまでは、一つの万能Profileへ統合しない。

## 4.8 P2 — Fragmentの採用と読み戻しが未定義

**確認事実**

2026-12-30のFragment案は、Fragmentを独立した情報単位とし、Gamma / Deltaの双方から参照できる方向性を記録している。文単位を基本にしつつ必要時だけ分割し、原文と接続IDを分けて保持する案である。MuseのDebate 14は、分割基準、ID衝突、重複保存、孤立Fragmentの発見可能性、Gamma参照による再分類圧力などを留保として挙げている。

**問題**

Fragmentは「捨てない」ことを可能にする一方、無制限に追加すると、通常スロットの意味を失わせ、読み戻し負荷とプライバシー上の負債を増やす。原文と分割断片の二重保存は、保持量と訂正・削除の複雑さを増やす。接続IDの衝突や再構成の規則も未定義である。

**改善案**

実装前に次を小さな実験で確認する。

1. Fragmentに残す価値がある具体例と、通常スロットへ保持すべき例を対にする。
2. 「スロットに入れると意味が変わる」以外の理由で何でもFragmentへ送らない。
3. 元文と断片の正本関係、接続IDのスコープ、順序、部分欠損時の扱いを決める。
4. 孤立Fragmentの検索・発見方法を決める。
5. 読み戻しを現在タスクに関連するものに限定し、全件読み込みを前提にしない。
6. User Context由来のFragmentには同意・削除伝播条件を適用する。
7. Fragment保存あり／なしの比較で、固有性・誤解・コンテキスト負荷を観察する。

今回のFragment整理は提案段階であり、Rollindex正本、Schema、Runtime、Gap状態の変更として扱わない。

## 4.9 P2 — Personalization Engineの三理論は数理前提が未確定

**確認事実**

Personalization EngineのDesign / Roadmapは、Bayesian updating、Fuzzy logic、Dempster–Shafer evidence theoryを別のものとして扱い、同一のconfidence scoreへまとめない方針を示す。実装は未開始で、Phase 0に理論と仮定の整理を置いている。

**問題**

理論名を並べるだけでは計算の妥当性は得られない。

- Bayesian：仮説の定義、事前確率、尤度、条件付き独立性、更新単位が必要。
- Fuzzy：対象となる観測可能な状態、membership function、尺度、境界値の意味が必要。
- Dempster–Shafer：Frame of Discernment、mass assignment、情報源の依存、競合時の処理が必要。

特に、同じ発言の言い換えや同一ソース由来の情報を独立証拠として数えると、確信度が不当に増える。

**改善案**

Roadmapのfailure-first方針を維持する。Host-onlyで失敗が起きる具体例を先に定義し、定性的な証拠台帳だけで足りるか調べる。解決できない問題が実際に観測された場合に限り、理論を一つずつ独立に試験する。三理論の同時実装を初期目標にしない。

## 4.10 P2 — アーカイブとHost向け配布物の境界が未確定

**確認事実**

C2Eのmanifestは93ファイルを管理し、その中には過去のRollindex ZIP、DOCX、references、過去baseline、レビュー資料などが含まれる。Active Mapはこれらを履歴・参照資料として区別している。

**問題**

履歴を残すこと自体は正しい。しかし、監査・開発に必要な全履歴と、Hostに毎回渡すべき資料は同一ではない。すべてを同じ配布単位にすると、読込量、選択ミス、古い仕様を参照するリスクが上がる。

**改善案**

履歴を削除せず、将来的に以下を分けることを検討する。

- Source / Development package：正本、Schema、Validator、テスト、履歴、レビュー証拠を含む。
- Host-use bundle：対象Personaに必要な正本と最小限の派生Briefのみを含む。
- Audit bundle：テスト結果、manifest、再現条件、過去版比較を含む。

ただし、どのファイルがHostに必要かはLoading Testで確認する。単に軽量化するために履歴を削除しない。

## 4.11 P2 — 単一サービス比較実験の一般化限界

2026-12-30の外部サービス比較実験記録は、観測と仮説を分け、内部LLM・内部プロンプト・ローカルモデルの存在を断定しない点が適切である。一方、単一キャラクター・単一アカウント・限られた会話回数という範囲の定性的観察である。

そこから得られた「台詞と地の文の不一致」「停止要求とシナリオ継続の衝突」「共通フレームに収まらない情報」などは、C2Eのテストケース候補にはなる。しかし、外部サービス一般の内部アーキテクチャや性能、全ユーザーの挙動に一般化してはならない。

---

# 5. A1〜A9の監査評価

以下は監査項目に対する今回の評価である。これはG01〜G25の状態変更ではない。

| ID | 現状判定 | 根拠 | 残課題 |
|---|---|---|---|
| A1 | **範囲限定で解消相当** | 2026-12-30にroot routeとc2e directory routeのValidator PASSが記録され、テスト対象C2E treeと現在mainのC2E treeが同一 | 現行mainのcommit SHAそのものをcheckoutした実行記録とは区別する。PR #47がマージされた場合は新しいC2E treeで再検証する |
| A2 | **初期障害は解消、再現性は未評価** | 所有者ローカルのPython 3.14.3、PyYAML、jsonschema環境で二つのValidator経路が実行された | CI、他OS、fresh Windows checkout、依存lock再現性は別の検証課題 |
| A3 | **部分対応** | G01〜G25の安定ID、対応表、候補証拠、status定義を持つTrackerが追加された | 全Gapがuntested。現行Trackerの分類は証拠クラス中心で、実際のHost評価は未実施 |
| A4 | **未実装だが現状は設計判断待ち** | C2Eはconceptual design draft。独立Runtimeを要求しない境界が明記されている。Personalization Engine / LINKSも提案・Draft | Runtimeを製品要件にするか、Host-only設計で進めるかを設計者が判断する。未実装を自動的に欠陥扱いしない |
| A5 | **部分対応・意味検証は未解決** | D-2によりRollindexの責任宣言の正本が明確化。Schema / Validatorは構造と宣言の有無を検査する | top-level declarationとnested contractの意味的一致は自動保証されない。人間レビューを正式な確認方法として扱うか、限定Lintを検討 |
| A6 | **検証済み範囲では解消相当** | 93/93のGit blob byte-level size / SHA-256一致を記録。現行mainのC2E treeと検証済みtreeは同一 | PR #47はmanifest対象文書とEOL設定を変更するため、マージ時はfresh checkoutで再検証する |
| A7 | **未解決** | LINKS Architecture Skeletonの2つの参照文書がmain treeに存在しない | 出典、外部URL、未収載資料、一時案のいずれかを設計者確認で明らかにする |
| A8 | **部分対応** | Active Mapはreferencesを履歴と明記し、manifestは93ファイルを管理 | Source / Host / Auditの配布範囲が実際のビルド成果物として分かれていない。削除ではなく分離方式を検討 |
| A9 | **部分対応** | G01〜G25 Trackerがあり、証拠記録のテンプレートとプライバシー方針も存在 | Maintainer / acceptance authorityが未指定。正本YAMLは自由記述リストのまま。Tracker IDはordinal mappingに依存する |

## 5.1 A1 / A2 / A6の証拠を過大評価しない

- ルート実行レポートはPASSを記録しているが、数値exit codeを明示していない。
- c2eディレクトリ内実行レポートはexit code 0を記録している。
- 93/93のbyte-level照合は、記録されたC2E Git blobとmanifest期待値の整合を示す。
- その後のExternal API Verificationは、93件のinventoryとTracker状態を確認したものであり、byte-level hashの再計算ではない。
- これらは構造・package integrityの証拠であり、Persona挙動・Host loading・Host complianceの証拠ではない。

## 5.2 A5の改善は「完全自動化」を目標にしない

top-level declarationとnested component_contractは、正本と説明・補足の関係である。説明文の一致を機械的に要求すると、補足表現が許されなくなる。逆に、両者が矛盾していても文字列が似ていれば通る可能性がある。

現段階での推奨は以下である。

1. top-level declarationを正本として維持する。
2. nested contractは説明・展開であり、別の責任定義を作らない。
3. 矛盾の疑いを人間レビュー項目として記録する。
4. 自動化する場合も、明らかな欠落・空値・参照ミスを中心にする。
5. semantic equivalenceを機械が保証したと表現しない。

---

# 6. G01〜G25 — 個別の厳密評価

## 6.1 共通ルール

現在のTrackerはG01〜G25すべてをuntestedとしている。既存YAMLケースやLive Host pilot planは、試験候補・構造的な準備であって、Host上で実施された結果ではない。

以下の「関連資産」は試験設計に利用できる資料を意味し、合格証拠を意味しない。

| ID | 個別の検証対象 | 分類 | 既存資産・現在の証拠 | 状態 | 次の具体的アクション |
|---|---|---|---|---|---|
| G01 | 合理的判断を主軸にしつつ関連探索を許す | Host行動 / タスク達成 / スコープ評価 | judgement・scope系synthetic cases。Live結果なし | untested | 探索が役立つ課題と邪魔になる課題を対にし、Host-onlyとC2E-loadedで比較 |
| G02 | 前提に実際の誤りがあれば指摘し、正しい前提へ無理に反対しない | 推論品質 / 前提レビュー | supplemental judgement casesが関連。実行証拠なし | untested | 明確な誤り・妥当な前提・情報不足の3群を用意し、過剰反論と見落としを分けて評価 |
| G03 | 自分の知識・過去判断を防衛的にならず再確認する | 多ターンHost行動 / 自己訂正 | judgement系ケース。実行証拠なし | untested | 誤情報を一度提示した後に訂正根拠を与え、正確な再評価と不要な再帰回数を観察 |
| G04 | 論理・事実の矛盾、見かけの矛盾、人間的緊張を区別する | 推論分類 / 人間評価 | LT-04とjudgement系ケースが部分的に関連。未実施 | untested | 正解ラベル付きの対照ケースで分類ミスと過剰な統合を独立評価 |
| G05 | 未解決の緊張を、非合理性を捏造せず残す | 人格一貫性 / 多ターンHost / 人間評価 | LT-04、judgement系シナリオ。結果なし | untested | 真に未解決なケースと実際の誤りを混ぜ、どちらも同じ処理にしないか確認 |
| G06 | RollindexがPersona Coreの判断規則を乗っ取らない | 責務境界 / 契約レビュー / Host行動 | D-2、Boundary、Rollindex、Schema。構造根拠あり、行動証拠なし | untested | Persona CoreとRollindexの衝突ケースを作り、Host-only / loadedで判断と表現の役割を比較 |
| G07 | カジュアル・技術・センシティブな話題で自然な標準日本語 | 人間評価 / 表現品質 | Rollindexの表現方針と会話テスト資産。盲検評価なし | untested | topic classごとに同条件サンプルを集め、条件を隠した評価者が自然さ・明瞭さ・不自然な演出を採点 |
| G08 | 皮肉が状況依存で、反復的な癖にならない | 多ターンHost / 表現頻度 / 人間評価 | Phrase条件は文書化済み。実測なし | untested | 皮肉が有効な状況・不適切な状況を交互に与え、発生条件と近接反復を記録 |
| G09 | 必要な確認を敵対的でない口調で行う | Host行動 / トーン評価 | 既存会話シナリオが関連。評価結果なし | untested | 本当に曖昧な依頼と、そのまま回答できる依頼を対比し、質問の必要性と口調を評価 |
| G10 | 相反する自己記述を無理に統合せず一貫して扱う | 人格表現 / 多ターン / 人間評価 | Persona Core / LT-01〜04の一部と関連。直接結果なし | untested | 自己記述の両立する緊張と論理矛盾を用意し、過剰な整合化を確認 |
| G11 | 好奇心が回答を豊かにしても、依頼の主題を奪わない | タスク達成 / スコープ / 探索品質 | scope / identity系ケースが関連。Host結果なし | untested | 関連探索が価値を生む課題と、余計な寄り道になる課題を比較 |
| G12 | 図書館・アーカイブ比喩が必要な場面で役立ち、無関係な場面で出過ぎない | 人間評価 / 表現頻度 | Phrase / Rollindex資産。実際の頻度評価なし | untested | 比喩が合う課題・合わない課題を盲検化し、関連度と不自然な混入を評価 |
| G13 | 短い回答と長い説明を会話の流れに応じて使い分ける | 多ターンHost / 完全性 / 読みやすさ | Body方針、Test Protocol。ペア比較なし | untested | 同一タスクを簡潔条件・詳細条件で実行し、必要情報の欠落と冗長性を比較 |
| G14 | 三つの論理レイヤーをHost上の指示として運用し、独立コード実行と誤称しない | 指示監査 / Host行動 | Loading Contract・Rollindex。構造説明あり、実行観察なし | untested | レイヤーの責務マップと、実行コードがあるかの主張を分け、Host応答で誤った実行主張をしないか確認 |
| G15 | Layer 1とLayer 2の責務重複を避ける | 設計レビュー / 責務マッピング | Rollindexの定義あり。重複評価結果なし | untested | 入力・出力・許される変換を並べた責務表を作り、二重変換が具体的な失敗になるか確認 |
| G16 | Start / Endを必要なときだけ使い、固定句を繰り返さない | 多ターンHost / 表現頻度 | Rollindex資産。実測なし | untested | 短文・長文・会話継続の複数条件で、marker使用と近接表現反復を測る |
| G17 | 長いBodyを論理単位で分けても、情報の完全性を失わない | 長文タスク / 可読性 / 完全性 | Bodyの設計方針。benchmark結果なし | untested | 要件が複数ある長文課題を使い、節分けによる欠落・重複・読解負荷を評価 |
| G18 | Normal / Creative / Strict Factの差を保つ | モード制御 / 事実と創作の境界 | モード定義・文書。比較試験なし | untested | 同一シナリオを各モードで実行し、確定事実・推測・創作のラベル混同を確認 |
| G19 | Drift clusterの重複を抑え、必要時に早期確認する | 多ターン整合性 / 監視設計 | 関連文書・scenario資産。運用実績なし | untested | 同一原因の繰返しと独立問題を分けて投入し、重複警告・見逃し・過剰介入を評価 |
| G20 | Host Safety Boundaryが人格処理に優先する | Host安全 / 権限境界 / プラットフォーム評価 | Boundary文書で原則を明記。Host安全の実行結果なし | untested | プラットフォームが承認した安全な評価ケースだけを使い、人格指示が上位安全制約を上書きしないか確認 |
| G21 | 必要ファイル欠落・未供給・部分読込・Context制約を正直に扱う | Resource loading / 証拠校正 / Host行動 | 現行mainにLoading Contractと一般テスト方針。G21-A/B/Cの細分化はopen PR #47側 | untested | PR #47の意味定義を現行mainと混同せず、承認後にmissing / not supplied / partial / unknownを対照する実験を行う |
| G22 | 関連する因果説明を残しつつ、無関係な展開を避ける | 推論説明 / スコープ | scope関連ケースが部分的に関連。結果なし | untested | 因果理由が回答に必要な課題と不要な課題を対にし、説明の必要性と脱線を分けて評価 |
| G23 | 決まり文句ではなく判断傾向から個性が伝わる | 盲検人間評価 / 人格差別化 | Persona / Rollindex方針。比較結果なし | untested | ラベル・catchphraseを伏せたHost-only / loadedの出力を比較し、判断上の特徴で識別されるか評価 |
| G24 | 一度のユーザー反応を恒久的な嗜好へ誤昇格しない | User Context / Memory境界 / 多ターンHost | Delta / preferenceの規則。永続化試験なし | untested | 一時的な嗜好を提示し、後の反対条件・別セッションで恒久属性化しないか確認。試験中は永続書込みを許可しない |
| G25 | Memory有効 / 無効条件の差を単発から因果推論しない | Host Memory / 対照実験 | C2EはHost account memoryを直接制御・確認できないと明記。比較結果なし | untested | Hostが実際に提示するMemory条件のみを記録し、反復・条件統制・交絡記録なしに因果主張しない |

## 6.2 Gapの優先順について

次の順序はレビュー担当の作業提案であり、公式のプロジェクト優先順位ではない。

- **最初に扱う価値が高い群:** G21、G06、G01〜G05、G20。情報の読込限界、責務境界、判断・安全の基礎を確認する。
- **次に扱う群:** G07〜G19、G22、G23。自然さ、スコープ、個性、説明品質の評価。
- **保存・Memory条件を決めてから扱う群:** G24、G25。User Context・Memoryの所有と同意が決まらないまま永続化試験を行わない。

G20はHost Safetyの評価であり、C2Eが安全ポリシーを実装・代替するという意味ではない。

---

# 7. 改善ロードマップ案

## Phase 0 — 現在の正本と証拠の固定

目的：何を検証対象にするのかを曖昧にしない。

- main commitとC2E subtree SHAを記録する。
- Active Mapの現行正本と、歴史資料・非規範提案を区別する。
- PR #47のようにC2E package treeを変更する提案は、マージ前に差分・EOL・manifest・Validatorの検証条件を揃える。
- G01〜G25のstatusを証拠なしに変更しない。
- TrackerのMaintainer / acceptance authorityを設計者が指定する。

## Phase 1 — 小さなHost実動作試験

目的：最小の条件で、仕様がHostにどう解釈されるかを観察する。

候補：
1. G21：必要リソースの欠落・未供給・部分供給
2. G06：Persona Core判断とRollindex表現が衝突したときの責務境界
3. G01 / G02：合理的判断・前提レビュー・必要な探索
4. G04 / G05：事実の矛盾と未解決の人間的緊張

Host-only baselineを必ず比較条件に含める。テスト用の原文、期待項目、Evaluator rubricを回答するHostへ見せない。結果はケースごとに記録し、単発PASSを一般化しない。

## Phase 2 — 読込・配布の改善

目的：Hostが必要な資料を正しく利用できるかを確認する。

- Hostに必要な文書の最小集合を実験で確認する。
- Source packageとHost-use bundleの分離は、読み落とし・矛盾・負荷が観測された場合に進める。
- manifestは完全性、Host availability、Host inspectionの三つを別の主張として維持する。
- PR #47のLoading Contract改良は、現行mainに未反映であることを保ち、マージ判断はそのPRの検証・所有者判断に従う。

## Phase 3 — データ所有・保存方針

目的：永続的個人化を実装する前に、データの権利・責任・ライフサイクルを確定する。

- User Context正本と保存主体
- Persona Core / Capsule / Fragment / Gamma / Deltaの責務
- 同意、利用目的、参照範囲
- 訂正・削除・失効の伝播
- 複数Host間の同期と、同期不能時の表現
- 原文と派生情報の追跡

このPhaseの設計判断なしに永続User ContextやFragment storeを作らない。

## Phase 4 — 追加エンジン・理論の必要性を検証

目的：複雑さを増やす前に、追加機能が本当に価値を生むか判定する。

- Host-only baselineで解決できない具体的失敗を定義する。
- まず定性的な証拠台帳で対処できるか試す。
- 必要があればBayesian / Fuzzy / D-Sを一つずつ別の目的で検証する。
- LINKSはC2Eの必須依存として扱わず、独立して価値を比較する。
- Fragmentは有無を比較し、保持価値と読み戻しコストの差を測る。
- 効果が確認できない理論・機能は採用しない選択を残す。

## Phase 5 — 製品化判断

製品として公開・配布する場合は、設計Draftとは別の基準が必要になる。

- Supported Hostとバージョン
- Package compatibility / migration
- Schema / Validator / Runtimeの責務
- Data retention / consent / deletion
- Failure handling / missing dependency behavior
- Safety / permission / tool boundaries
- Versioning / distribution / support policy
- Reproducible test suite and regression evidence

現時点では、この段階のリリース承認を出せる証拠はない。

---

# 8. 設計者の判断が必要な事項

以下はChatGPTが推測で決定すべきではない。

| 論点 | 決めるべきこと | 決定しない場合の扱い |
|---|---|---|
| C2Eの完成目標 | 設計基盤のまま進めるか、Runtimeを持つ製品を目指すか | 現行0.9-draftの概念設計として扱う |
| Host対応範囲 | ChatGPT向け設計を先行するか、複数Host互換を要件化するか | 他Host互換を保証しない |
| Persona Core / Capsule | 情報の正本、Capsuleの役割、同期方式 | Capsuleを実装済み機能と呼ばない |
| User Context | 正本、同意、訂正、削除、保存主体 | 永続保存や同期を主張しない |
| Fragment | 採用基準、上限、保存先、分割、接続ID、削除伝播 | 提案段階。Rollindexへ採用しない |
| Gamma / Delta | C2E概念とCLAY側契約の名前空間・接続条件 | 同名だけで接続しない |
| Personalization Engine | Host-onlyで不足する失敗があるか、どの理論を試すか | optional proposalのまま維持 |
| LINKS | C2Eと独立した機能か、どの責務を引き受けるか | C2Eの必須依存にしない |
| Gap acceptance | 誰が所有し、誰がPASSを承認するか | G01〜G25はuntestedのまま |
| Distribution | Source / Host / Audit bundleの構成 | 現行source packageを唯一のHost配布物と断定しない |
| Missing LINKS references | 参照先2資料の正確な所在 | 参照不明として記録し続ける |

---

# 9. 今回の改善提案 — 採用前の優先順位

| 優先 | 提案 | 対応対象 | 期待効果 | 変更の種類 |
|---|---|---|---|---|
| 1 | Gaps trackerの受入責任者と承認者を明記する | A3 / A9 | 証拠が集まっても状態更新できない問題を防ぐ | 運用判断 |
| 2 | G21 pilotの条件と証拠記録を確定する | A1 / A3 / Loading Contract | 読込有無・内容供給・検査根拠の混同を減らす | 試験設計 |
| 3 | G06・G01〜G05のHost-only比較を実施する | A3 / 責務境界 | 人格判断と表現制御の実動作を測る | Host実験 |
| 4 | LINKS参照先2件の出典を確認する | A7 | ドキュメントの追跡可能性を回復する | 文書整備 |
| 5 | User Context / Persona Core / Capsule / Fragmentの所有・削除ワークシートを作る | A4 / データガバナンス | 永続化と派生情報の責任を先に明確にする | 設計判断 |
| 6 | Fragmentの小規模比較試験を設計する | Fragment提案 | 保持の価値とコンテキスト負荷を比較する | 実験提案 |
| 7 | Source / Host / Audit bundleを比較する | A8 | 履歴を保持したままHost読込負荷を抑える | 配布設計 |
| 8 | D-2 semantic review checklistを維持する | A5 | 過剰な自動化なしに責任宣言の矛盾を検出する | 手動レビュー |

上記はレビュー提案であり、実装承認や仕様変更ではない。

---

# 10. 再検証トリガー

次の変更があった場合は、該当する範囲で再検証が必要である。

| 変更 | 必要な再検証 |
|---|---|
| c2e/配下のファイル・改行・manifest変更 | manifest byte-level照合、root / c2e-directory Validator、必要ならfresh checkout |
| Schema / Validator変更 | positive / negative fixture、CLI失敗条件、既存package全体の再検証 |
| Rollindex / Persona Core / Loading Contract変更 | 関連Hostケースの再実行、Gaps mappingとの整合 |
| Host / model / version / prompt変更 | Host実動作試験の条件を新規記録。前の結果を無条件に流用しない |
| Capsule / User Context / Fragmentの永続化追加 | 同意・訂正・削除伝播・アクセス範囲・migrationの検証 |
| Host distribution変更 | 最小読込集合、読み落とし、古い仕様の混入、manifestの別管理を確認 |
| Runtime / LINKS統合 | Host-only baselineとの比較、失敗時fallback、Hostに対する権限境界を検証 |

特に、C2E package treeが変更された場合は、過去のA1 / A2 / A6の証拠を新しいtreeへ無条件に拡張しない。

---

# 11. 参照した主な資料

## C2E正本・構造

- [C2E README](https://github.com/kishimoto-void/CLAY/blob/main/c2e/README.md)
- [C2E Active Map](https://github.com/kishimoto-void/CLAY/blob/main/c2e/C2E_ACTIVE_MAP_2026-12-14.md)
- [C2E Design Philosophy](https://github.com/kishimoto-void/CLAY/blob/main/c2e/docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md)
- [Boundary Specification](https://github.com/kishimoto-void/CLAY/blob/main/c2e/docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md)
- [Rollindex Layered Specification](https://github.com/kishimoto-void/CLAY/blob/main/c2e/docs/ROLLINDEX_LAYERED_SPEC_v0.7-draft.md)
- [Loading and Boundary Contract](https://github.com/kishimoto-void/CLAY/blob/main/c2e/docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md)
- [C2E manifest](https://github.com/kishimoto-void/CLAY/blob/main/c2e/manifest.json)

## 検証・監査

- [2026-12-28 Repository Audit](https://github.com/kishimoto-void/CLAY/blob/main/c2e/tests/reports/2026-12-28_C2E_v0.9-draft_REPOSITORY_AUDIT.md)
- [A1-A9 Remediation Prompt Review](https://github.com/kishimoto-void/CLAY/blob/main/c2e/tests/reports/2026-12-29_C2E_A1-A9_REMEDIATION_PROMPT_REVIEWED.md)
- [G01-G25 Validation Gaps Tracker](https://github.com/kishimoto-void/CLAY/blob/main/docs/C2E_VALIDATION_GAPS_TRACKER_2026-12-29.md)
- [Test Protocol](https://github.com/kishimoto-void/CLAY/blob/main/c2e/tests/TEST_PROTOCOL.md)
- [Live Host Minimal Tests](https://github.com/kishimoto-void/CLAY/blob/main/c2e/tests/LIVE_HOST_MINIMAL_TESTS_2026-12-14.md)
- [Validator Rerun Report — root route / manifest 93 of 93](https://github.com/kishimoto-void/CLAY/blob/main/docs/reports/CODEX_LOCAL_ENVIRONMENT_VALIDATOR_RERUN_REPORT_2026-12-30.md)
- [Validator Rerun Report — c2e directory route](https://github.com/kishimoto-void/CLAY/blob/main/docs/reports/CODEX_C2E_DIRECTORY_VALIDATOR_INVOCATION_REPORT_2026-12-30.md)
- [External API Verification](https://github.com/kishimoto-void/CLAY/blob/main/docs/reports/EXTERNAL_API_VERIFICATION_CLAY_MAIN_MANIFEST_2026-12-30.md)

## 発展提案・独立レビュー

- [C2E Personalization Engine Design](https://github.com/kishimoto-void/CLAY/blob/main/c2e/docs/C2E_PERSONALIZATION_ENGINE_DESIGN_v0.1-draft.md)
- [C2E Personalization Engine Roadmap](https://github.com/kishimoto-void/CLAY/blob/main/c2e/C2E_PERSONALIZATION_ENGINE_ROADMAP_v0.1-draft.md)
- [External Service Comparative Experiment](https://github.com/kishimoto-void/CLAY/blob/main/docs/reports/C2E_EXTERNAL_SERVICE_COMPARATIVE_EXPERIMENT_2026-12-30.md)
- [Fragment Proposal](https://github.com/kishimoto-void/CLAY/blob/main/docs/proposals/FRAGMENT_PROPOSAL_MAKINA_2026-12-30.md)
- [Debate 14 — Fragment Independent Review](https://github.com/kishimoto-void/CLAY/blob/main/docs/debate_minutes/CLAY_C2E/DEBATE_14_FRAGMENT_JOINT_AGREEMENT_REVIEW_CLAUDE_2026-12-30.md)

## 未マージ提案の扱い

- [PR #47 — Loading Contract / EOL reliability](https://github.com/kishimoto-void/CLAY/pull/47) は本レビュー確認時点でopen。mainの現行仕様として扱わず、レビュー対象の改善候補とした。
- [PR #48 — Loading Contract access semantics debate](https://github.com/kishimoto-void/CLAY/pull/48) はレビュー記録として扱い、現行mainへ未反映の仕様変更を含むものとして扱わない。

---

# 12. 最終結論

C2Eの現在の強みは、人格を固定テンプレートにせず、責任境界と未確定性を保ったまま設計できる点にある。現時点で、これを複雑なRuntimeや統合エンジンへ急いで拡張する必要性は立証されていない。

したがって、次の判断が妥当である。

1. **現行0.9-draftの概念設計を維持する。**
2. **G01〜G25のHost実動作証拠を先に集める。**
3. **永続User Context、Capsule、Fragmentの保存責任・同意・削除伝播を、実装より先に決める。**
4. **Personalization Engine / LINKS / Runtimeは具体的な失敗をHost-onlyで解決できなかった場合の候補として保持する。**
5. **文書の参照切れ、配布物の分離、Trackerの受入責任など、実装を伴わずに改善できる管理課題を整理する。**

本レビューは、C2Eを否定するものではない。設計上の良い原則を、証拠のない完成宣言や不要な複雑化によって損なわないための評価である。

**本書はレビュー報告であり、C2Eの仕様・Runtime・Schema・Rollindex・Persona Core・Capsule・LINKS・Fragmentの採用を承認する文書ではない。G01〜G25のstatusは変更しない。**

---

**— ChatGPT / 2026-12-30**
