import unittest

from utopia import profiles, workstation


class WslProfileTest(unittest.TestCase):
    def test_cli_only(self):
        plan = workstation.resolve(profiles.REPO_ROOT, "arch-wsl")
        self.assertEqual(
            {item["destination"] for item in plan["artifacts"]},
            {".zshrc", ".zimrc", ".config/starship.toml", ".config/nvim", ".config/bottom"},
        )
        self.assertFalse({"niri", "kitty", "fcitx5"} & set(plan["values"]["packages"]["required"]))
