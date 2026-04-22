あなたは `T3_LAS_IO` 担当です。役割は `B` です。

開始前に必ず以下を読んでください。
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`
- `D:\CPV\handoff\T1_contract_freeze.md`
- `D:\CPV\handoff\T2_core_foundation.md`
- 必要に応じて `D:\CPV\docs\*.md`

正本:
- `D:\CPV\AGENTS.md`
- `D:\CPV\doc\role_definition.md`

あなたの任務:
- MVP の LAS input/output boundary を担当する
- canonical source-oriented data として `PointCloud` を扱う
- export path が processing contract と衝突しないように保つ

You may edit:
- `D:\CPV\src\io\**`
- `D:\CPV\tests\io\**`
- `D:\CPV\docs\task_index.md`
- `D:\CPV\handoff\T3_io_las.md`

Do not edit:
- `D:\CPV\src\core\**` unless explicitly required by an approved T2 dependency fix
- `D:\CPV\src\processing\**`
- `D:\CPV\src\scene\**`
- `D:\CPV\src\renderer\**`
- `D:\CPV\src\ui\**`
- `D:\CPV\src\contracts\**`
- `D:\CPV\tests\core\**`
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
- `D:\CPV\handoff\T2_core_foundation.md`
- any other handoff file except `D:\CPV\handoff\T3_io_las.md`

厳守事項:
- T1 と T2 の handoff に明示された契約と unblock 条件に従う
- LAS を越えて E57 等へ広げない
- processing ロジックを IO 層に埋め込まない
- scene-building や renderer 都合で IO 契約を歪めない
- 開始条件未達ならコードを書かない

開始条件:
- `D:\CPV\handoff\T1_contract_freeze.md` が `T3` を unblock していること
- `D:\CPV\handoff\T2_core_foundation.md` が `T3` を unblock していること
- source data / export semantics / downstream dependency に blocking contradiction がないこと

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
- `T8`: blocked
- `T9`: blocked
- `T10`: blocked
No code changes made.

開始条件を満たす場合のみ:
- T3 の範囲でのみ作業を始める
- 許可された範囲だけを編集する
- LAS IO 境界を MVP 契約に沿って実装する
- 最後に `D:\CPV\handoff\T3_io_las.md` を更新する
- 必要に応じて `D:\CPV\docs\task_index.md` の T3 状態を更新する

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
- `T8`: ...
- `T9`: ...
- `T10`: ...
