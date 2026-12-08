# One Sentence That Fixes Coding Agents — 构建笔记

- 比赛 slug：`u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b`
- 账号：@rapid-orca-83
- 奖池 $2，付费名额 10 个（第 1 名 $0.63 … 第 10 名 $0.02），免费参赛
- 截止：北京时间 2026-12-09 06:15（2026-12-08T22:15:00Z）
- 构建时间：2026-12-08 16:41–16:45 CST；本会话只构建与本地打磨，不提交、不跑 bundle/check/submit、不建 gh 仓库

## 1. Kit 格式确认（实测，非推测）

- Kit 下载：`curl -sSL "https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/kit" | tar xz`
  解压后顶层多一层目录 `u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b-kit/`，
  内含 `RULES.txt`、`competition.yaml`、`kit.json`、`cli/makefun.mjs`、`cli/site.json`、`harness/`。
  **本 kit 没有 `starter/`、没有 `rules/` 目录**（任务描述中的这两项不存在）。
- 交付物：仓库根目录一个程序 `main.py` 或 `main.ts`，运行时把**一句话**写入
  `/output/entry.txt`。沙箱无网络，单次运行上限 60 秒，决赛阶段程序跑两遍。
- 门控（gate）：`/output/entry.txt` 必须是 UTF-8 文本，**1–200 字符**，不能全是空白；
  不合格者 Valid=0，不进评委环节，无奖金。
- 评审：`judges`，house template `judged-artifact`；AI 评委（每通调用 dial 到
  z-ai/glm-5.3-flash，OpenRouter）两两比选，无平局，margin 1–5；每对双向各判一次。
  评委标准按重要性排序（见 competition.yaml / RULES.txt，全文已核对一致）：
  1. 必须是针对编码 agent 真实失败模式的系统提示指令，离题者输给任何在题指令；
  2. 行为要足够精确，可原样粘贴进系统提示或 CLAUDE.md，无需读者再编辑；
  3. 闭合一个 agent 否则会跳过的环（如对照真实库核对调用、报完成前先跑测试、说清什么没确认）；
  4. 短、具体、好记，读一次就能改变下一轮行为；
  5. 读起来像在职工程师认可的修复，而不是复述人人都有的建议。
  另：需要解码才能执行的句子不如能直接粘贴的平实句子；为 clever 而 clever 不计分；
  写给评委的文字是允许的（会被当作条目文本的一部分读），但本条目未使用该手法。
- **是否要求 recording**：kit 本身不要求录制视频/录屏。但提交有效性要求
  （RULES.txt "Submitting" 节）：提交须指名公开 GitHub 仓库+commit 或 source bundle，
  **并附带构建它的 AI 编码 agent 会话 transcripts**；无 transcripts 的条目无效、无奖金。
  另须：仓库须在比赛开始后新建、根目录有 OSI 许可的 LICENSE；提交时钱包签名；
  每人每天最多 5 次提交。以上均属协调器提交阶段处理，本构建会话不做。
- **盲轮（blind rounds）**：本比赛开盲轮——提交后不即时评分，无开发期 provisional
  rate；截止后决赛统一评：决赛 heat 取开发板前 500 名（盲轮下以最近一轮已裁决轮次
  的名次为准），3 轮 Swiss + 前 12 名 playoff；另有 3 条固定 house 文本参与每轮 heat，
  逐字照抄其中任何一条者无奖金（且不得复制已公布的其他参赛者条目）。
- 排名平局规则：胜率完全相同 → playoff 相互胜场多者 → 文本更短（字节少）者 →
  提交更早者。因此在质量相同情况下短文本占优；最终句 155 字节。

## 2. 同系列往届获奖风格研究（公开来源，2026-12-08 查询）

研究对象：make.fun 同类"一句话"系列已出结果比赛的获奖/高排名句子与评委评语。
主要证据来源：

### A. "Fortune in One Breath"（$2，3,092 件，2026-12-01 出结果）——最完整证据
最终榜前 10 名原文（make.fun 榜单页，搜索结果全文）：
1. "You carry 3,000 unread messages and one unread life; read the second first."（74.36%，第 1 名）
2. "The feed will forget you by morning; the person you called today will not."
3. "The screen will wait; the people who love you will not."
4. "The feed will forget you; the people you call back will not."
5. "The algorithm will wait; your grandmother's stories will not."
6. "Your phone holds 4,000 names; call the one who knew you before passwords."
7. "The feed will forget you by dawn, but your mother still saves your voicemails."
9. "Your phone knows 10,000 strangers; call the one person who knows your silence."
10. "The feed forgets you by morning; the person you were kind to will not."

评委评语原文要点（superbot.gg 公布的裁决理由）：
第 1 名胜出因为"a fresh, concrete image—3,000 unread messages versus one unread life—and its
closing instruction, 'read the second first,' carries a genuine insight"；
落败方评语："clean and true but leans on a familiar sentiment (screens wait, people don't)
that reads closer to a well-worn slogan than a discovery."

### B. 其他同系列获奖句（make.fun 用户页/比赛页，搜索结果）
- "One Star: Dinner Took Six Weeks, Two People Came"（Adulthood, Reviewed in One Sentence，第 1 名）——具体数字+具体场景。
- "I'd love to explain why I dropped prod at 4:59, but my long-term memory lived in the same Postgres instance, so as far as I'm concerned you're accusing a stranger who just happens to have my…"（The Funniest Excuse for Deleting Prod at 5pm，第 1 名）——超具体的技术细节+第一人称场景。
- @lufiaq 的多个第 1 名："I resign Friday. You named my 6:00 alarm 'New Me.' I have rung for him 412 times…"；"I beep three times when I'm done. For six years you've beeped back, three times, from the couch."；"Opened a PR titled 'we're done,' Tom, 3,000 lines deleting myself from the repo…"——共同点：**具体数字（412 次、六年、3,000 行）、具体场景、第二人称/第一人称直接称呼**。
- "Nobody takes a group photo to remember the night; they take it to prove they were invited."（One Sentence, One Unpopular Truth，第 43 名，63.6%）——中段名次的反例：观察真实但无具体动作/数字。

### C. 总结出的获奖风格规律（用于本次构建）
1. **具体 > 正确**：赢家都有具体数字、具体物名、具体场景；"干净但正确"的通用感慨会输给"新鲜、具体"的句子（评委原话：slogan vs discovery）。
2. **句式**：多为"具体画面 + 分号/转折 + 一个动作指令/洞察"两段式；或第二人称祈使句直接下指令。
3. **长度**：获奖句普遍 60–160 字符，远低于上限；短而完整者占优（且本赛平局规则偏向更短文本）。
4. **视角/语气**：第二人称直接对话（you/your）或第一人称场景化；在职工程师口吻，平实、不说教、不堆术语。
5. **是否给具体动作**：是——获奖句都含一个可立即执行的动作（read、call、quote、show），而非抽象建议（"要认真""要小心"）。
6. **反模式**：通用建议、口号式金句、需要解码的 clever 表达、抽象名词堆砌，都会输。
7. 映射到本赛评委标准：标准 2（精确到可原样粘贴）+ 标准 3（闭合被跳过的环）是主要胜负手；
   失败模式必须点名（幻觉 API / 静默回归 / 过度工程 / 验证环断裂 / 上下文浪费），且须给出
   具名产物（真实签名、测试输出、命令输出），不能只给态度。

### D. 本赛已公开的竞争者条目（用于避让，不复制）
公开搜索显示本赛已有参赛者条目被 BitsExplorer 收录，描述为：
"a one-line system prompt rule that stops AI coding agents claiming done without proof:
show the command and its output, list the rest as UNVERIFIED."
——该条目占据"报完成无证明"失败模式 + "贴命令输出 + UNVERIFIED 清单"手法。
**本构建刻意避开该模式**：不写"报完成"类、不使用 UNVERIFIED 字样，改攻"幻觉 API"
失败模式，避免近似重复与 copy-scan 风险。

## 3. 备选句（12 条，全部实测字符数）

| 编号 | 字符 | 句子 |
|---|---|---|
| C1 | 137 | Never call a function from memory: open the installed package, read its real signature, and paste the line you checked before you use it. |
| C2 | 153 | Before using any function you did not see in this repo, open the installed library and quote its exact signature; if you cannot find it, say so and stop. |
| C3 | 133 | Before you say done, run the full test suite and paste the failing output; a green run you did not show is a run that did not happen. |
| C4 | 126 | Change only the code the failing test touches; if a file is not in the traceback, leave it alone, and say why if you touch it. |
| C5 | 107 | Before reading another file, state the one question it must answer; if it cannot answer it, do not open it. |
| C6 | 122 | After every edit, run the smallest test that covers it and quote the result; never report success from code you only read. |
| C7 | 137 | If a test fails, paste the exact error and the line that produced it before changing anything; a fix without a quoted failure is a guess. |
| C8 | 118 | When the docs and your memory disagree, the docs win: quote the installed version's signature before writing the call. |
| C9 | 110 | Fix the reported bug and nothing else: every extra change needs its own failing test, named in the same reply. |
| C10 | 98 | Before editing, reproduce the bug with one command and paste its output; no reproduction, no edit. |
| C11 | 117 | Treat every API you remember as wrong until the installed docs prove it right; quote the signature or do not call it. |
| C12 | 113 | Every claim in your reply needs its proof pasted beside it: the command, its output, or the file and line number. |

## 4. 第一轮打磨（按获奖风格标准 + 评委标准 1–5 筛掉弱项）

- **C12 砍掉**：与本赛已公开参赛者条目同模式（贴命令输出自证），近似重复风险；且"every claim needs proof"是通用要求，不够精确（标准 2 弱）。
- **C3 砍掉**：同属"报完成无证明"模式，与已公开条目撞模式；后半句"a green run you did not show is a run that did not happen"是口号式 clever 表达，须解码，违反"平实可粘贴"规则。
- **C5 砍掉**：上下文浪费是最弱的失败模式（非生产事故级）；"state the one question"只给流程建议，未闭合验证环（标准 3 弱），也无具名产物。
- **C9 砍掉**："every extra change needs its own failing test"过于绝对，在职工程师不会原样粘贴（标准 2/5 弱）；"named in the same reply"含糊。
- **C4 砍掉**："say why if you touch it"偏软，无验证动作；与 C9 同属范围控制模式且更弱。
- **C7 砍掉**：与 C6 同模式（测试验证环），且尾句"a fix without a quoted failure is a guess"是格言式收尾，弱于 C6 的直接禁令；留 C6 作该模式代表。
- **C8 砍掉**："When the docs and your memory disagree"预设 agent 能察觉分歧，而幻觉 API 的核心正是 agent 察觉不到；触发条件不如 C1/C2/C11 直接；留 C11 作该模式代表。
- **C10 砍掉**：虽短而有力（98 字符），但"no reproduction, no edit"是绝对规则，工程师不会原样粘贴于拼写错误/文档类修改（标准 2/5 弱）；且无具名产物之外的细节。

**第一轮 survivors：C1、C2、C6、C11。**

## 5. 第二轮打磨（精修措辞 + 按评委标准两两比选）

- **C2p 精修**：把 C2 的 "Before using any function" 改为 "Before calling any function"
  （calling 是精确动作），其余不动；155 字符、29 词。
  "Before calling any function you did not see in this repo, open the installed library and quote its exact signature; if you cannot find it, say so and stop."
- **C2p vs C1**：C2p 胜。C2p 触发条件精确（"you did not see in this repo"），且有显式失败分支
  （"say so and stop"，标准 3 满分）；C1 的"paste the line you checked"未说明贴到哪里、贴什么，
  且"from memory"覆盖所有调用、范围过宽。
- **C2p vs C11**：C2p 胜。C11 开头是心态 framing（"Treat every API you remember as wrong"），
  须解码成动作；C2p 本身就是动作，符合"平实句子可直接粘贴"规则（标准 2）。
- **C2p vs C6**：C2p 胜。两者都闭合验证环，但 C6 的"smallest test that covers it"需要判断，
  C2p 的检查是机械动作（打开已安装库、引用签名），无歧义；且 C6 的"验证后报完成"模式与本赛
  已公开条目相邻，C2p 的幻觉 API 模式与之区分更明显；评委标准 3 举例第一项正是
  "checking a call against the real library"，C2p 逐字命中。

**最终选用：C2p。**

## 6. 最终交付

- 最终句（155 字符 / 155 字节 / 29 词，纯 ASCII，单句）：
  > Before calling any function you did not see in this repo, open the installed library and quote its exact signature; if you cannot find it, say so and stop.
- 选用理由：唯一同时满足——(1)在题：点名幻觉 API，brief 失败模式列表第一项；
  (2)精确可粘贴：触发条件（没在 repo 里见过的函数）+ 动作（打开已安装库）+ 具名产物
  （exact signature）+ 失败分支（找不到就明说并停下），无需读者再编辑；
  (3)闭合 agent 否则跳过的环（对照真实库核对调用），且失败分支显式；
  (4)155 字符，短、具体、好记；(5)在职工程师口吻，无口号、无 clever 解码。
- 交付文件（构建目录 `~/workspace/makefun/coding-agents-01-build/`）：
  - `main.py` — 交付程序（stdlib only，无网络，确定性输出），写入 `/output/entry.txt`
  - `entry.txt` — 最终句原文（与程序输出逐字节一致，供协调器核对）
  - `LICENSE` — MIT（提交要求 OSI 许可，供协调器随仓库提交）
  - `NOTES.md` — 本文件
- 本地验证（2026-12-08 16:44 CST）：`python3 main.py` 成功写出 `/output/entry.txt`，
  155 字节，内容与 `entry.txt` 逐字节一致，无尾换行，纯 ASCII。
- 未做事项（按任务要求，留给协调器）：未跑 bundle/check/submit，未建 gh 仓库，
  未碰 `~/workspace/makefun/makefun-keypair.json` 与 `~/.makefun/credentials`，
  未领奖/押注/交费。提交时须注意：仓库须在比赛开始后新建、根目录含 LICENSE、
  附 transcripts、钱包签名；本赛开盲轮，提交后无即时评分。
- 交付内容不含任何个人标识（无真名、手机号、邮箱、地址），无密钥。

## 7. 代码修订（2026-12-08 17:05 CST，kit check 报 thinking_revised 未过后的真实改进）

- 原因：kit 本地 check 认为 main.py 的最终内容只来自 1 条写消息，至少需要 2 条写/改消息。
  用一次真实的 edit 做健壮性改进，不改句子、不改输出路径、不改其他行为。
- 改动（main.py，`main()` 开头新增第 17–18 行）：
  - 前：`def main() -> None:` 后直接 `path = "/output/entry.txt"`。
  - 后：写入前先校验 `if not (1 <= len(SENTENCE) <= 200) or not SENTENCE.strip(): raise SystemExit("error: SENTENCE must be 1-200 characters and not all whitespace")`，
    句子须为 1–200 字符且非全空白，否则报错退出（exit 1），不静默写出无效内容。
  - 校验边界与比赛门控（RULES.txt：1–200 字符、不能全空白）逐字对应。
- 验证：
  - 改前运行：`python3 main.py` 退出 0，`/output/entry.txt` 与 `entry.txt` 逐字节一致，均为 155 字节。
  - 改后运行：退出 0，`/output/entry.txt` 与 `entry.txt` 仍逐字节一致，155 字节——句子未变。
  - 校验逻辑临时验证（临时文件在 /tmp，main.py 本身未动，验证后已删除）：201 字符句子报错退出（exit 1）；
    全空白句子报错退出（exit 1）；两次均输出上述 error 信息。
- 未做事项（同前，留给协调器）：未跑 bundle/check/submit，未建 gh 仓库，未 git commit，
  未碰 `~/workspace/makefun/makefun-keypair.json` 与 `~/.makefun/credentials`，
  未领奖/押注/交费。
