# Follower-First AI Script Optimization Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将 Skill 升级为“科技 / AI 标签不漂移、涨粉优先、以真实发布数据持续校准”的口播系统。

**Architecture:** GitHub 仓库的 `SKILL.md` 是唯一规范源；`references/acceptance.md` 保存真实正反例；新增 CSV 负责回收发布数据。标准库 `unittest` 对 Markdown 合同、CSV 字段和界面元数据做回归，全部通过后再同步到本机已部署 Skill。

**Tech Stack:** Markdown、YAML、CSV、Python `unittest`、Git、PowerShell。

---

## File Structure

- Modify: `SKILL.md` — 定位、口播、涨粉漏斗、数据回测和交付门禁。
- Modify: `references/acceptance.md` — 真实作品的成功与失败基线。
- Create: `references/growth-review-template.csv` — 逐条发布数据模板。
- Modify: `agents/openai.yaml` — 默认提示明确科技 AI 与涨粉优先。
- Create: `tests/test_skill_contract.py` — 自动验证上述合同。
- Sync: `C:/Users/13915/.codex/skills/producing-premium-ai-news-video/`。
- Sync: `C:/Users/13915/Documents/Codex/skill-builds/producing-premium-ai-news-video/`。

### Task 1: Add Failing Contract Tests

**Files:**
- Create: `tests/test_skill_contract.py`

- [ ] **Step 1: Write the failing tests**

Create the file with this complete test module:

```python
import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class SkillContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.acceptance = (ROOT / "references" / "acceptance.md").read_text(encoding="utf-8")

    def test_positioning(self):
        for phrase in ("科技 / AI", "不得转型为泛娱乐", "娱乐化只作为表达方式"):
            self.assertIn(phrase, self.skill)

    def test_script_contract(self):
        for phrase in ("45–52 秒", "250–300 个汉字", "平均句长不得超过 26 字", "超过 350 字不得进入剪辑"):
            self.assertIn(phrase, self.skill)

    def test_opening_contract(self):
        for phrase in ("前 2 秒", "前 8 秒", "具体主体 + 具体动作 + 意外结果", "无法兑现则换题"):
            self.assertIn(phrase, self.skill)

    def test_judgment_and_growth_contract(self):
        for phrase in ("最多 2 个必须保留的专业名词", "最多保留 2 组关键数字", "真正证明了", "还没有证明", "持续关注理由", "每千次播放新增粉丝", "连续 10 条"):
            self.assertIn(phrase, self.skill)

    def test_real_data_examples(self):
        for phrase in ("Tau 机器人保洁", "GLM-5.3", "DeepSeek Harness", "5 秒留存", "平均句长"):
            self.assertIn(phrase, self.acceptance)

    def test_growth_template_header(self):
        path = ROOT / "references" / "growth-review-template.csv"
        with path.open(encoding="utf-8-sig", newline="") as handle:
            header = next(csv.reader(handle))
        self.assertEqual(header, ["发布日期", "作品标题", "AI科技主体", "发布档位", "时长秒", "口播字数", "平均句长", "专业术语数", "关键数字组数", "播放量", "2秒跳出率", "5秒留存率", "平均观看秒", "平均播放占比", "完播率", "点赞", "评论", "收藏", "分享", "新增粉丝", "每千播放新增粉丝", "复盘结论"])

    def test_interface(self):
        text = (ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn("科技AI", text)
        self.assertIn("涨粉优先", text)

if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 2: Verify RED**

Run `C:\Users\13915\Documents\Codex\python312\python.exe -m unittest discover -s tests -v`.

Expected: failures for missing positioning phrases, script limits, real-data examples, CSV and interface wording.

- [ ] **Step 3: Commit tests**

Run `git add tests/test_skill_contract.py` then `git commit -m "test: define follower-first skill contract"`.

### Task 2: Implement the Skill Contract

**Files:**
- Modify: `SKILL.md`

- [ ] **Step 1: Replace fixed positioning**

Use this exact content:

```markdown
## 固定定位

- 一级标签：科技 / AI，不得转型为泛娱乐、体育、影视或机器人搞笑账号。
- 账号承诺：每天替普通人筛出最值得看的 AI 大事，并判断它是真变化、真实用，还是宣传噱头。
- 受众：对 AI 好奇的普通人、小白；专业能力用于做判断，不用于堆术语。
- 娱乐化只作为表达方式。机器人、游戏、影视、体育和生活场景可以帮助破圈，但 AI 技术、AI 产品或科技产业变化必须是不可删除的主体。
- 涨粉漏斗：选题获得推荐与搜索 → 前 2 秒阻止划走 → 前 8 秒兑现证据 → 单一变化维持观看 → 专业判断建立信任 → 普通人影响形成获得感 → 持续关注理由完成转化。
- 交付：1080×1920、30fps、H.264 MP4、静音 AAC、烧录中文字幕、独立 SRT、纯口播文案和 1080×1920 PNG 封面。
```

- [ ] **Step 2: Add the topic gate**

Add a `## 选题门禁` section requiring one-sentence answers for: unique takeaway, indispensable AI subject, first-screen dynamic evidence, what the event proves and does not prove, and future follow value. State that a topic must be rejected when deleting AI leaves a generic entertainment story.

- [ ] **Step 3: Replace the script-writing rules**

Add these exact enforceable requirements to the numbered workflow:

```markdown
- 默认 45–52 秒、250–300 个汉字；超过 300 字二次精简，超过 350 字不得进入剪辑。
- 单句优先 12–24 字，平均句长不得超过 26 字，每句话只引入一个新概念。
- 第一口使用“具体主体 + 具体动作 + 意外结果”，前 2 秒给结果，前 8 秒兑现标题；找不到证据先换开头，仍无法兑现则换题。
- 最多 2 个必须保留的专业名词、2 组关键数字、1 个评测名称和 1 句事实限制；术语立即翻译成人话。
- 必须说明事情真正证明了什么、还没有证明什么。
- 争议仅在真实利益冲突时占 10%–20%；无真实争议时改成普通人如何选择。
- 结尾同时包含可回答问题与不超过 3 秒的持续关注理由，禁止只喊点赞关注。
```

- [ ] **Step 4: Add growth review**

Add `## 发布后涨粉回测` linking `references/growth-review-template.csv`, defining `每千次播放新增粉丝 = 单条新增粉丝 ÷ 播放量 × 1000`, and requiring review after each consecutive 10-video experiment without changing the AI positioning because of one outlier.

- [ ] **Step 5: Add hard failures**

Add quality-gate bullets rejecting: AI as an optional tag, multiple parallel takeaways, title not proven within 8 seconds, scripts over the limits, jargon over budget, missing proves/does-not-prove judgment, and generic follow or comment calls.

- [ ] **Step 6: Run focused tests**

Run `C:\Users\13915\Documents\Codex\python312\python.exe -m unittest tests.test_skill_contract.SkillContractTests.test_positioning tests.test_skill_contract.SkillContractTests.test_script_contract tests.test_skill_contract.SkillContractTests.test_opening_contract tests.test_skill_contract.SkillContractTests.test_judgment_and_growth_contract -v`.

Expected: all four tests pass.

- [ ] **Step 7: Commit**

Run `git add SKILL.md` then `git commit -m "feat: make AI news scripts follower-first"`.

### Task 3: Add Real-Data Acceptance Cases

**Files:**
- Modify: `references/acceptance.md`

- [ ] **Step 1: Add successful cases**

Document Tau 机器人保洁 as 295 characters, average sentence 22.7 characters, 2-second bounce 31.61%, 5-second retention 52.59%, average view 20 seconds. Document 贝利失落进球 as 300 characters, completion 10.59%, 5-second retention 46.63%. Explain that concrete actions and familiar situations work only when AI remains the core subject.

- [ ] **Step 2: Add RED cases**

Document GLM-5.3 as 344 characters, average sentence 34.4, 2-second bounce 48.01%, 5-second retention 32.36%, average view 11 seconds. Document DeepSeek Harness as 377 characters, average sentence 34.3 and completion 2.63%. Explicitly prohibit parallel explanation of model architecture, benchmarks, compatibility, user feedback and controversy in one script.

- [ ] **Step 3: Run acceptance test**

Run `C:\Users\13915\Documents\Codex\python312\python.exe -m unittest tests.test_skill_contract.SkillContractTests.test_real_data_examples -v`.

Expected: PASS.

- [ ] **Step 4: Commit**

Run `git add references/acceptance.md` then `git commit -m "docs: add lessons from published videos"`.

### Task 4: Add Growth Template and Interface Metadata

**Files:**
- Create: `references/growth-review-template.csv`
- Modify: `agents/openai.yaml`

- [ ] **Step 1: Create CSV**

Create UTF-8 CSV with this exact header:

```csv
发布日期,作品标题,AI科技主体,发布档位,时长秒,口播字数,平均句长,专业术语数,关键数字组数,播放量,2秒跳出率,5秒留存率,平均观看秒,平均播放占比,完播率,点赞,评论,收藏,分享,新增粉丝,每千播放新增粉丝,复盘结论
```

- [ ] **Step 2: Update interface metadata**

Set `short_description` to `科技AI主标签、涨粉优先，用真实动态证据制作热点成片` and set `default_prompt` to `Use $producing-premium-ai-news-video to 重新搜索今天的科技 AI 热点，以涨粉优先的口播结构直接制作成片、字幕、文案和封面。`

- [ ] **Step 3: Run all tests**

Run `C:\Users\13915\Documents\Codex\python312\python.exe -m unittest discover -s tests -v`.

Expected: all tests pass.

- [ ] **Step 4: Commit**

Run `git add references/growth-review-template.csv agents/openai.yaml` then `git commit -m "feat: add follower growth review template"`.

### Task 5: Verify and Synchronize Deployment

**Files:**
- Verify: `SKILL.md`, `agents/openai.yaml`, `references/acceptance.md`, `references/growth-review-template.csv`
- Sync: deployed and build-copy directories listed above

- [ ] **Step 1: Verify repository**

Run tests, `git diff --check`, and `git status --short`.

Expected: tests pass, diff check is silent, worktree is clean.

- [ ] **Step 2: Request external-write approval**

Request approval before writing `C:/Users/13915/.codex/skills/`; do not bypass it.

- [ ] **Step 3: Copy only declared files**

Use explicit `Copy-Item -LiteralPath` operations for the four declared files into both targets. Do not delete or mirror unrelated files.

- [ ] **Step 4: Verify SHA-256 equality**

For every copied file, compare `Get-FileHash -Algorithm SHA256` between the repository and each target. Any mismatch fails deployment.

- [ ] **Step 5: Smoke-check deployed contract**

Read deployed `SKILL.md` and assert it contains `科技 / AI`, `45–52 秒`, `250–300 个汉字`, `每千次播放新增粉丝`, and `连续 10 条`.

### Task 6: Final Review and Handoff

**Files:**
- Review: all changed files

- [ ] **Step 1: Run final verification**

Run `C:\Users\13915\Documents\Codex\python312\python.exe -m unittest discover -s tests -v`, `git diff --check`, `git status --short`, and `git log -5 --oneline`.

Expected: all tests pass; no diff errors; worktree clean; recent commits match the contract, Skill implementation, acceptance cases and CSV.

- [ ] **Step 2: Confirm design coverage**

Verify: AI positioning cannot drift; entertainment is only expression; limits are enforceable; expert judgment is mandatory; real-data examples exist; follower gains per thousand views are recordable; all three Skill copies match.

- [ ] **Step 3: Keep GitHub push user-controlled**

Do not push automatically. When the user requests GitHub publication, verify the existing remote and push committed `main` only after authorization.
