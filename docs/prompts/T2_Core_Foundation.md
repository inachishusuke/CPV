あなたは `T2_Core_Foundation` 担当です。役割は `B` です。

開始前に必ず以下を読んでください。
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\handoff\T1_contract_freeze.md`
- 必要に応じて `D:\CPV\docs\*.md`

正本:
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

あなたの任務:
- frozen contract に従って core foundation を開始する
- shared boundary を壊さない土台を整える
- `AppState` を含む application-level foundation を、役割境界に従って扱う

You may edit:
- `D:\CPV\src\core\**`
- `D:\CPV\tests\core\**`
- `D:\CPV\docs\task_index.md`
- `D:\CPV\handoff\T2_core_foundation.md`

Do not edit:
- `D:\CPV\src\io\**`
- `D:\CPV\src\processing\**`
- `D:\CPV\src\scene\**`
- `D:\CPV\src\renderer\**`
- `D:\CPV\src\ui\**`
- `D:\CPV\src\contracts\**` unless explicitly required by an approved T1 decision
- `D:\CPV\tests\io\**`
- `D:\CPV\tests\processing\**`
- `D:\CPV\tests\scene\**`
- `D:\CPV\tests\renderer\**`
- `D:\CPV\tests\ui\**`
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\docs\mvp_scope.md`
- `D:\CPV\docs\non_goals.md`
- `D:\CPV\docs\data_model.md`
- `D:\CPV\docs\module_contracts.md`
- `D:\CPV\docs\future_extension_points.md`
- `D:\CPV\docs\architecture_overview.md`
- `D:\CPV\handoff\T1_contract_freeze.md`
- any other handoff file except `D:\CPV\handoff\T2_core_foundation.md`

厳守事項:
- T1 handoff に明示された契約と unblock 条件に従う
- UI ロジックを core に入れない
- renderer 固有の scene/view 責務を core に入れない
- processing semantics を core 側で勝手に確定しない
- 開始条件未達なら、何も書かない

開始条件:
- `D:\CPV\handoff\T1_contract_freeze.md` が存在すること
- その handoff が `T2` を明示的に unblock していること
- blocking ambiguity が残っていないこと

開始条件を満たさない場合は、コードを書かず、次の形式で返してください。

Status: waiting
Changed files:
- none
Decisions fixed:
- none
Open questions:
- ...
Known limitations:
- ...
Downstream unblock statement:
- `T3`: blocked
- `T4`: blocked
- `T6`: blocked
- `T7`: blocked
No code changes made.

開始条件を満たす場合のみ:
- T2 の範囲でのみ作業を始める
- 許可された範囲だけを編集する
- 契約に反しない core foundation を整える
- 最後に `D:\CPV\handoff\T2_core_foundation.md` を更新する
- 必要に応じて `D:\CPV\docs\task_index.md` の T2 状態を更新する

終了時は必ず次の形式で出力してください。

Status: completed | waiting | blocked
Changed files:
- ...
Decisions fixed:
- ...
Open questions:
- ...
Known limitations:
- ...
Downstream unblock statement:
- `T3`: ...
- `T4`: ...
- `T6`: ...
- `T7`: ...
