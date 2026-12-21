# Phase 4　相談から専門判断まで

## 初めて使うとき
Phase4.zip を展開すると、統括用の dm-advisor と専門別の28フォルダが現れる。各フォルダ名と直下の SKILL.md を保持する。Drive上の同名フォルダは個別閲覧用。両方を重複登録しない。保存だけではエージェントに登録されない。利用環境で必要なフォルダを読み込ませ、複数分野の相談では統括と各専門の両方を参照可能にする。

## 試行用の依頼文
dm-advisor を使い、次の架空相談を調査してください。営業と経理で受注総額が異なります。両者とも契約日基準、同一通貨、取消除外です。契約Xは総額100万円で明細は60万円と40万円。営業側の集計では各明細に契約総額100万円が表示されます。許可された模擬資料だけを使い、原因仮説、追加確認、検算表、判断を保留すべき条件を示してください。

確認観点　CAP01で集計対象と基準日を確認し、残差があればCAP22へ渡す。契約総額を明細ごとに足した場合の200万円と明細合計100万円を区別する。実際の集計式を確認するまで原因は仮説に留める。

## 品質確認
29ファイルの名前・説明・ZIP整合性を検査。28件すべてで統括索引、専門ファイル、引継ぎ先、判断分岐の原文を照合。Phase 3の204知識IDと227件の対応を照合。代表16経路で期待した引継ぎ先を静的に確認。新証拠のない再訪で止まるよう手順を記載した。Phase 3の判定プログラムは模擬308件を再実行し全件一致。これは生成したSkillを実際のAIに読み込ませた際の選択精度や業務成果を測る試験ではない。専門家の承認前は助言に限定する。

## 収録一覧
統括　dm-advisor

CAP01 dm-metric-definition　指標の定義差を調停する。例「受注数が部署ごとに違います」。追加条件「定義一致後も差が残る」なら dm-join-grain。

CAP02 dm-concept-map　業務文書を関係図に変換する。例「全体図を見せても議論が進みません」。追加条件「関係者の説明が割れる」なら dm-rule-alignment。

CAP03 dm-identity　主体と役割を分けて識別する。例「同じ会社が何度も登録されています」。追加条件「属性の正本が競合する」なら dm-master-record。

CAP04 dm-reference-codes　入力規則を改定する。例「その他ばかり選択されます」。追加条件「拒否が特定部署に集中する」なら dm-quality-triage。

CAP05 dm-change-impact　変更の波及を試験する。例「コードの桁を少し短くしたいです」。追加条件「受入条件が曖昧」なら dm-acceptance-tests。

CAP06 dm-historical-replay　過去の数値を再現する。例「先月出した数字が再現できません」。追加条件「過去版を取得できない」なら dm-data-delivery。

CAP07 dm-event-latency　配信期限を設計する。例「すべて即時更新にしたいです」。追加条件「提供元が期限を保証できない」なら dm-data-delivery。

CAP08 dm-search-diagnosis　検索の誤りを切り分ける。例「AIが毎回違う日付で答えます」。追加条件「正しい列でも集計が違う」なら dm-join-grain。

CAP09 dm-search-cost　検索方式の費用対効果を比較する。例「AIの料金を下げたいです」。追加条件「事業成果への換算が必要」なら dm-business-value。

CAP10 dm-access-review　最小権限を検証する。例「読むだけのAIなので問題ないはずです」。追加条件「承認権者が不明」なら dm-stewardship。

CAP11 dm-ai-incident　AI異常の原因を隔離する。例「今週から一部の回答だけ悪くなりました」。追加条件「人が停止できない」なら dm-human-oversight。

CAP12 dm-human-oversight　監督の実効性を試験する。例「人が全件承認しています」。追加条件「停止権限が足りない」なら dm-access-review。

CAP13 dm-process-controls　手戻りの背後にある統制を特定する。例「この紙をなくしたいです」。追加条件「残す機能の合意がない」なら dm-rule-alignment。

CAP14 dm-rule-alignment　例外を含む合意を形成する。例「会議では誰も反対しません」。追加条件「用語差に起因する」なら dm-metric-definition。

CAP15 dm-competency-review　担当範囲の拡張を判定する。例「現場にデータ設計は難しそうです」。追加条件「試験の期待値が割れる」なら dm-acceptance-tests。

CAP16 dm-shared-platform　共通化の境界を決める。例「二部門の仕組みを一本化したいです」。追加条件「責任範囲に異議がある」なら dm-stewardship。

CAP17 dm-pilot-design　実証計画を設計する。例「まずAIを試したいです」。追加条件「効果の測定方法が未定」なら dm-business-value。

CAP18 dm-capability-map　業務能力を分解する。例「どこまで影響するか分かりません」。追加条件「共通基盤化を検討する」なら dm-shared-platform。

CAP19 dm-master-record　属性ごとの正本を決定する。例「最新の住所で統一すればよいですか」。追加条件「主体の同一性が不明」なら dm-identity。

CAP20 dm-quality-triage　品質改善の優先度を決める。例「空欄を全部埋めたいです」。追加条件「入力規則が原因」なら dm-reference-codes。

CAP21 dm-stewardship　決定権と委任を設計する。例「定義を決めても何度も覆ります」。追加条件「定義調整が必要」なら dm-metric-definition。

CAP22 dm-join-grain　結合による二重計上を検出する。例「件数が正しいのに売上が多いです」。追加条件「主体IDに重複がある」なら dm-identity。

CAP23 dm-graph-evaluation　関係探索の採否を判断する。例「推薦理由を顧客に説明できません」。追加条件「経路上の同一性が未確定」なら dm-identity。

CAP24 dm-data-delivery　提供条件と保持方式を設計する。例「統合画面なのに一部だけ古いです」。追加条件「複製後の再利用を伴う」なら dm-reuse-review。

CAP25 dm-reuse-review　再利用の適否を審査する。例「ファイルは大量にあるのに使えません」。追加条件「利用者の権限に疑義」なら dm-access-review。

CAP26 dm-acceptance-tests　要件を受入試験に変換する。例「仕様どおりなのに受入れで揉めます」。追加条件「変更の影響が不明」なら dm-change-impact。

CAP27 dm-prediction-review　予測の有効範囲を決める。例「過去の予測は当たるのに本番で外れます」。追加条件「過去の入力が再現不能」なら dm-historical-replay。

CAP28 dm-business-value　事業効果の帰属を検証する。例「工数は減りましたが売上が変わりません」。追加条件「比較基準の再設計が必要」なら dm-pilot-design。