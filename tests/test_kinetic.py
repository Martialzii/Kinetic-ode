import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class KineticTests(unittest.TestCase):
    def test_scripts_parse_cleanly(self):
        for name in ("kinetic_monitor.py", "make_icon.py"):
            source = (ROOT / name).read_text(encoding="utf-8")
            ast.parse(source, filename=name)

    def test_vdp_equilibrium_at_origin(self):
        import numpy as np

        source = (ROOT / "make_icon.py").read_text(encoding="utf-8")
        tree = ast.parse(source)
        vdp_node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "vdp")
        mod = ast.Module(body=[vdp_node], type_ignores=[])
        ns = {"np": np}
        exec(compile(mod, "make_icon.py", "exec"), ns)
        res = ns["vdp"]([0.0, 0.0])
        self.assertEqual(res.shape, (2,))
        np.testing.assert_allclose(res, [0.0, 0.0])

    def test_vdp_nonzero_state(self):
        import numpy as np

        source = (ROOT / "make_icon.py").read_text(encoding="utf-8")
        tree = ast.parse(source)
        vdp_node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "vdp")
        mod = ast.Module(body=[vdp_node], type_ignores=[])
        ns = {"np": np}
        exec(compile(mod, "make_icon.py", "exec"), ns)
        res = ns["vdp"]([2.0, 1.0])
        # mu = 1.5 -> [x1, mu*(1 - x0^2)*x1 - x0] = [1.0, 1.5*(-3)*1 - 2] = [1.0, -6.5]
        np.testing.assert_allclose(res, [1.0, -6.5])


if __name__ == "__main__":
    unittest.main()
