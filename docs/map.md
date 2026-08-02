# 人生防災マップ(自動生成)

> このファイルは自動生成です。編集は `data/` のCSVと `scripts/generate_map.py` へ行ってください。

データの正本は `data/elements.csv`・`data/connections.csv` です。

```mermaid
flowchart LR
  subgraph S_trigger["きっかけ"]
    shock_illness["病気・心身不調"]
    shock_jobloss["失業・雇止め"]
    shock_divorce["離婚・養育費不払い"]
    shock_expense["突発的な出費"]
  end

  subgraph S_buffer["状態"]
    buffer_savings["生活防衛資金が少ない"]
  end

  subgraph S_pressure["圧力"]
    pressure_income["収入減少"]
    pressure_due["支払い期限が迫る"]
    pressure_cash["今すぐ現金が必要"]
  end

  subgraph S_danger["行動"]
    action_borrow["高金利・不透明な借入"]
    action_ignore["家賃・公共料金を放置"]
    action_job["SNSの高額求人へ応募"]
    action_data["個人情報・身分証を渡す"]
  end

  subgraph S_lock["困難"]
    out_debt["債務増加・延滞"]
    out_housing["住居喪失"]
    out_exploit["脅迫・搾取"]
    out_restart["再挑戦の時間・信用を失う"]
  end

  subgraph S_intervention["介入"]
    int_rules["休職・給付・保険を確認"]
    int_debt["支払い猶予・債務相談"]
    int_housing["住居を最優先で保全"]
    int_verify["求人・融資の安全確認"]
    int_plan["最低生活費と期限を可視化"]
  end

  subgraph S_recovery["回復"]
    recover_housing["住居を維持・再建する"]
    recover_debt["家計を立て直す"]
    recover_work["安全な仕事・生活を再構築する"]
  end

  shock_jobloss --> pressure_income
  shock_divorce --> pressure_income
  shock_expense --> pressure_due
  buffer_savings --> pressure_cash
  pressure_income --> pressure_due
  pressure_due --> pressure_cash
  pressure_cash --> action_borrow
  pressure_cash --> action_job
  pressure_cash --> action_ignore
  action_borrow --> out_debt
  action_ignore -->|滞納・契約問題| out_housing
  action_job --> action_data
  action_data --> out_exploit
  out_debt --> pressure_due
  out_debt -->|住居費を圧迫| out_housing
  int_rules -.-> pressure_income
  int_debt -.-> pressure_due
  int_housing -.-> out_housing
  int_verify -.-> action_job
  int_verify -.-> action_borrow
  int_plan -.-> pressure_cash
  shock_illness --> pressure_income
  pressure_income -->|期限前に借りてしまう| action_borrow
  out_exploit --> out_restart
  out_debt --> action_job
  out_housing --> pressure_cash
  out_housing -.-> recover_housing
  int_housing -.-> recover_housing
  out_debt -.-> recover_debt
  int_debt -.-> recover_debt
  out_exploit -.-> recover_work
  int_verify -.-> recover_work

  classDef trigger fill:#eef2ff,stroke:#6366f1,color:#111827;
  classDef buffer fill:#f3f4f6,stroke:#6b7280,color:#111827;
  classDef pressure fill:#fff7ed,stroke:#f97316,color:#111827;
  classDef danger fill:#fef2f2,stroke:#ef4444,color:#111827;
  classDef lock fill:#7f1d1d,stroke:#450a0a,color:#ffffff;
  classDef intervention fill:#ecfdf5,stroke:#10b981,color:#111827;
  classDef recovery fill:#eff6ff,stroke:#3b82f6,color:#111827;

  class shock_illness,shock_jobloss,shock_divorce,shock_expense trigger;
  class buffer_savings buffer;
  class pressure_income,pressure_due,pressure_cash pressure;
  class action_borrow,action_ignore,action_job,action_data danger;
  class out_debt,out_housing,out_exploit,out_restart lock;
  class int_rules,int_debt,int_housing,int_verify,int_plan intervention;
  class recover_housing,recover_debt,recover_work recovery;
```

