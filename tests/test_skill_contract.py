import csv
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SkillContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.acceptance = (ROOT / "references" / "acceptance.md").read_text(
            encoding="utf-8"
        )

    def test_positioning(self):
        for phrase in ("科技 / AI", "不得转型为泛娱乐", "娱乐化只作为表达方式"):
            self.assertIn(phrase, self.skill)

    def test_script_contract(self):
        for phrase in (
            "45–52 秒",
            "250–300 个汉字",
            "平均句长不得超过 26 字",
            "超过 350 字不得进入剪辑",
        ):
            self.assertIn(phrase, self.skill)

    def test_opening_contract(self):
        for phrase in (
            "前 2 秒",
            "前 8 秒",
            "具体主体 + 具体动作 + 意外结果",
            "无法兑现则换题",
        ):
            self.assertIn(phrase, self.skill)

    def test_judgment_and_growth_contract(self):
        for phrase in (
            "最多 2 个必须保留的专业名词",
            "最多保留 2 组关键数字",
            "真正证明了",
            "还没有证明",
            "持续关注理由",
            "每千次播放新增粉丝",
            "连续 10 条",
        ):
            self.assertIn(phrase, self.skill)

    def test_real_data_examples(self):
        for phrase in (
            "Tau 机器人保洁",
            "GLM-5.3",
            "DeepSeek Harness",
            "5 秒留存",
            "平均句长",
        ):
            self.assertIn(phrase, self.acceptance)

    def test_growth_template_header(self):
        path = ROOT / "references" / "growth-review-template.csv"
        with path.open(encoding="utf-8-sig", newline="") as handle:
            header = next(csv.reader(handle))
        self.assertEqual(
            header,
            [
                "发布日期",
                "作品标题",
                "AI科技主体",
                "发布档位",
                "时长秒",
                "口播字数",
                "平均句长",
                "专业术语数",
                "关键数字组数",
                "播放量",
                "2秒跳出率",
                "5秒留存率",
                "平均观看秒",
                "平均播放占比",
                "完播率",
                "点赞",
                "评论",
                "收藏",
                "分享",
                "新增粉丝",
                "每千播放新增粉丝",
                "复盘结论",
            ],
        )

    def test_interface(self):
        text = (ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn("科技AI", text)
        self.assertIn("涨粉优先", text)


if __name__ == "__main__":
    unittest.main()
