# 人生危機ルートマップ v0.1

> **最新のマップ図は [`docs/map.md`](map.md) を参照してください。** このファイルのmermaid図は手書きのため、`data/` のCSV更新には追従していません。

> **これは因果関係を確定した診断モデルではなく、調査・インタビューで検証するための仮説マップです。**
> 「この状態の人は必ずこの結果になる」という意味ではありません。

> データの正本は `data/` 配下(`data/elements.csv`・`data/connections.csv`・`data/sources.csv`)です。同じ `docs/` ディレクトリにある `kumu_elements_v0.1.csv`・`kumu_connections_v0.1.csv` は、Kumu公開用に移行前のスキーマで残している参考データです。

## 目的

病気、失業、離婚、突発的な出費などが、複数のノードを経て生活困難、搾取、犯罪関与、再挑戦困難へ連鎖する可能性を可視化する。

このマップでは、次の二方向から読むことを想定する。

1. **現在地から未来を見る**：選択した要素から、数ホップ先に起こりうる困難をたどる。
2. **避けたい困難から原因を遡る**：選択した困難に、どの要素が流入しうるかを見る。

## 読み方

- 青：起点となるショック
- 灰：危機を吸収する防護要因の不足
- 橙：意思決定を急がせる生活上の圧力
- 赤：危険を強める選択
- 濃赤：問題が次の問題を生む固着・不可逆化
- 緑：途中で連鎖を弱める介入候補
- 実線：悪化・流入の仮説
- 点線：介入によって弱める／防ぐ仮説

## 全体マップ

```mermaid
flowchart LR
  subgraph S1["1. 起点となるショック"]
    shock_illness["病気・心身不調"]
    shock_jobloss["失業・雇止め"]
    shock_divorce["離婚・養育費不払い"]
    shock_expense["突発的な出費"]
    shock_family["家族・支援者との断絶"]
    shock_skill["加齢・スキルの陳腐化"]
    shock_pressure["周囲との比較・消費圧力"]
  end

  subgraph S2["2. 防護要因の不足"]
    buffer_savings["生活防衛資金が少ない"]
    buffer_rules["休職・給付・保険を知らない"]
    buffer_support["相談先を知らない"]
    buffer_network["頼れる人が少ない"]
    buffer_fixed["固定費が高い"]
    buffer_docs["住所・携帯・身分証が不安定"]
  end

  subgraph S3["3. 生活上の圧力"]
    pressure_hours["就労可能時間の減少"]
    pressure_unstable["不安定就労・収入変動"]
    pressure_income["収入減少"]
    pressure_due["支払い期限が迫る"]
    pressure_capacity["判断力・気力の低下"]
    pressure_isolation["孤立・羞恥"]
    pressure_cash["今すぐ現金が必要"]
    pressure_options["安全な選択肢が見えない"]
  end

  subgraph S4["4. 危険な選択"]
    action_quit["退職を即断"]
    action_borrow["高金利・不透明な借入"]
    action_ignore["家賃・公共料金を放置"]
    action_job["SNSの高額求人へ応募"]
    action_data["個人情報・身分証を渡す"]
    action_care["治療・休養を中断"]
  end

  subgraph S5["5. 固着・不可逆化"]
    out_debt["債務増加・延滞"]
    out_housing["住居喪失"]
    out_identity["住所・携帯・身分証の喪失"]
    out_exploit["脅迫・搾取"]
    out_crime["犯罪への加担"]
    out_health["健康悪化"]
    out_jobs["安全な就職の選択肢減少"]
    out_restart["再挑戦の時間・信用を失う"]
  end

  subgraph SI["途中で打てる手"]
    int_rules["休職・給付・保険を確認"]
    int_debt["支払い猶予・債務相談"]
    int_housing["住居を最優先で保全"]
    int_share["信頼できる人・支援者に共有"]
    int_verify["求人・融資の安全確認"]
    int_docs["住所・携帯・身分証を保全"]
    int_plan["最低生活費と期限を可視化"]
  end

  shock_illness --> pressure_hours
  shock_illness --> pressure_capacity
  shock_jobloss --> pressure_income
  shock_divorce --> pressure_income
  shock_divorce --> pressure_hours
  shock_expense --> pressure_due
  shock_family --> buffer_network
  shock_skill --> pressure_unstable
  shock_pressure --> pressure_cash

  buffer_savings --> pressure_cash
  buffer_rules --> pressure_options
  buffer_support --> pressure_options
  buffer_network --> pressure_isolation
  buffer_fixed --> pressure_due
  buffer_docs --> out_jobs

  pressure_hours --> pressure_income
  pressure_unstable --> pressure_income
  pressure_income --> pressure_due
  pressure_income --> action_care
  pressure_due --> pressure_cash
  pressure_capacity --> pressure_options
  pressure_isolation --> pressure_options
  pressure_cash --> action_borrow
  pressure_cash --> action_job
  pressure_cash --> action_ignore
  pressure_options --> action_quit
  pressure_options --> action_borrow
  pressure_options --> action_job

  action_quit --> pressure_income
  action_borrow --> out_debt
  action_ignore --> out_housing
  action_job --> action_data
  action_data --> out_exploit
  out_exploit --> out_crime
  action_care --> out_health

  out_debt --> pressure_due
  out_debt --> out_housing
  out_housing --> out_identity
  out_housing --> pressure_isolation
  out_identity --> out_jobs
  out_health --> pressure_hours
  out_jobs --> pressure_unstable
  out_jobs --> out_restart
  out_crime --> out_restart
  out_exploit --> pressure_isolation

  int_rules -. "弱める" .-> pressure_income
  int_debt -. "弱める" .-> pressure_due
  int_housing -. "防ぐ" .-> out_housing
  int_share -. "弱める" .-> pressure_isolation
  int_verify -. "防ぐ" .-> action_job
  int_verify -. "防ぐ" .-> action_borrow
  int_docs -. "防ぐ" .-> out_identity
  int_plan -. "弱める" .-> pressure_cash

  classDef trigger fill:#eef2ff,stroke:#6366f1,color:#111827;
  classDef buffer fill:#f3f4f6,stroke:#6b7280,color:#111827;
  classDef pressure fill:#fff7ed,stroke:#f97316,color:#111827;
  classDef danger fill:#fef2f2,stroke:#ef4444,color:#111827;
  classDef lock fill:#7f1d1d,stroke:#450a0a,color:#ffffff;
  classDef intervention fill:#ecfdf5,stroke:#10b981,color:#111827;

  class shock_illness,shock_jobloss,shock_divorce,shock_expense,shock_family,shock_skill,shock_pressure trigger;
  class buffer_savings,buffer_rules,buffer_support,buffer_network,buffer_fixed,buffer_docs buffer;
  class pressure_hours,pressure_unstable,pressure_income,pressure_due,pressure_capacity,pressure_isolation,pressure_cash,pressure_options pressure;
  class action_quit,action_borrow,action_ignore,action_job,action_data,action_care danger;
  class out_debt,out_housing,out_identity,out_exploit,out_crime,out_health,out_jobs,out_restart lock;
  class int_rules,int_debt,int_housing,int_share,int_verify,int_docs,int_plan intervention;
```

## 代表的な仮説ルート

### ルートA：病気から住居・就労基盤を失う

```text
病気・心身不調
→ 就労可能時間の減少
→ 収入減少
→ 支払い期限が迫る
→ 家賃を放置
→ 住居喪失
→ 住所・携帯・身分証が不安定
→ 安全な就職の選択肢減少
→ 不安定就労・収入変動
```

**途中の介入候補**

- 退職前に休職・給付・保険を確認する
- 住居費を最優先で扱い、早い段階で猶予相談する
- 住所、携帯、身分証を失わないようにする

### ルートB：収入急減から高金利借入へ

```text
失業・雇止め
→ 収入減少
→ 支払い期限が迫る
→ 今すぐ現金が必要
→ 高金利・不透明な借入
→ 債務増加・延滞
→ さらに支払い期限が増える
→ 追加の借入や危険な仕事が必要になる
```

**途中の介入候補**

- 必要金額と期限を分けて可視化する
- 支払い猶予と債務相談を先に行う
- 借入条件を第三者・公式情報で確認する

### ルートC：困窮と孤立から闇バイト・搾取へ

```text
生活防衛資金が少ない
＋ 相談先を知らない
＋ 頼れる人が少ない
→ 今すぐ現金が必要
→ 安全な選択肢が見えない
→ SNSの高額求人へ応募
→ 個人情報・身分証を渡す
→ 脅迫・搾取
→ 犯罪への加担
→ 再挑戦の時間・信用を失う
```

**途中の介入候補**

- 応募前に求人の安全性を確認する
- 個人情報を渡す前に信頼できる人へ共有する
- 「今週必要な現金」と「長期的な収入問題」を分ける

### ルートD：離婚・養育負担から選択肢が狭まる

```text
離婚・養育費不払い
→ 世帯収入の減少
＋ 就労可能時間の減少
→ 支払い期限が迫る
→ 今すぐ現金が必要
→ 借入・不透明求人・治療中断
→ 債務増加／健康悪化
→ 就労可能時間がさらに減る
```

このルートは、保育、住居、養育費、就労条件などを追加調査する必要がある。

### ルートE：住居喪失が再挑戦を難しくする

```text
住居喪失
→ 住所・携帯・身分証の喪失
→ 応募・契約・支援申請が難しくなる
→ 安全な就職の選択肢減少
→ 不安定就労
→ 貯蓄を作れない
→ 次の突発的な出費で再び危機
```

## 困難から逆算する例

| 避けたい困難 | 直前のノード | さらに上流の候補 |
|---|---|---|
| 住居喪失 | 家賃放置、債務増加 | 収入減少、固定費、支払い期限、相談先不明 |
| 犯罪への加担 | 脅迫・搾取 | 個人情報提供、SNS高額求人、即時現金需要、孤立 |
| 安全な就職の選択肢減少 | 住所・携帯・身分証の喪失、健康悪化 | 住居喪失、治療中断、債務 |
| 再挑戦の余地喪失 | 犯罪関与、就職選択肢減少 | 孤立、危険求人、住居喪失、不安定就労 |

## 検証ルール(移行前の記法)

> このA/B/C表記は `data/` へ移行する前の初期表記です。移行後の根拠区分(実測・構成比・関連・現場仮説・未検証仮説)の定義・変換規則は [`evidence-levels.md`](evidence-levels.md) を参照してください。各接続の根拠区分の正本は `data/connections.csv` の `evidence_type` 列です。

各接続には、当時以下を付与していました。

- **A**：複数の公的資料・研究・支援事例で広く支持される
- **B**：支援事例や一部資料に支持されるが、条件整理が必要
- **C**：企画上の初期仮説。インタビュー・データで要検証

特に次の接続は慎重に検証する。

- 周囲との比較・承認欲求 → 即時現金需要
- 加齢・スキル陳腐化 → 不安定就労
- 孤立・羞恥 → 相談の遅れ
- 制度を知らない → 退職・借入の即断

## 最初に集める意見

1. 自分や身近な人に近いルートはあるか
2. 不自然・飛躍している矢印はどれか
3. 実際には何が分岐点だったか
4. どの段階なら助けを求められたか
5. 何を失う前に介入すべきか
6. 当事者の責任を過度に強調する表現になっていないか

## 公開時の注意

- 個人を診断・予測するサービスとして提示しない
- ノードや矢印を「事実」ではなく「検証中の仮説」と表示する
- 実在する当事者の病名、借入先、住所、勤務先などを載せない
- 支援窓口を掲載するときは公式情報と確認日を明記する
- 闇バイト等の具体的な募集方法・犯罪手口を詳述しない

## 参考にした近接事例

- Scottish Government, Child Poverty System Map  
  https://data.gov.scot/child-poverty-system-map/
- UK Government / Centre for Homelessness Impact, Homelessness system-wide evaluation  
  https://www.gov.uk/government/publications/systems-wide-evaluation-of-homelessness-and-rough-sleeping-preliminary-findings/
- SIPHER, Layered Systems Map: Housing and Health  
  https://www.gla.ac.uk/research/az/sipher/products/layeredsystemsmaphousingandhealth/
- U.S. Government, Facing Financial Shock Journey Map  
  https://assets.performance.gov/cx/files/life-experiences/2022/CX-2022-Life-Experience-Financial-Shock-Journey-Map.pdf
- サンカクシャ「スキマバイト・闇バイトと若者支援」  
  https://www.sankakusha.or.jp/magazine/20250123/
- ビッグイシュー日本「ホームレス問題の現状」  
  https://bigissue.or.jp/homeless/
