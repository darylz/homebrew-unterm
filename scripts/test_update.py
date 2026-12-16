import shutil
import tempfile
import unittest
from pathlib import Path

from update import ROOT, SHA, URL, VERSION, refresh


class UpdateTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for directory in ("Casks", "Formula"):
            shutil.copytree(ROOT / directory, self.root / directory)
        self.original = self.snapshot()
        self.version = VERSION.search(self.original[0])[1]

    def snapshot(self):
        return [p.read_text() for p in sorted(self.root.glob("*/*.rb"))]

    def release(self, version):
        assets = []
        for package in self.original:
            for url, sha in zip(URL.findall(package), SHA.findall(package)):
                assets.append(dict(browser_download_url=url.replace("#{version}", version),
                                   digest="sha256:" + sha))
        return dict(tag_name="v" + version, draft=False, prerelease=False, assets=assets)

    def test_update(self):
        self.assertEqual(refresh(self.release(self.version), self.root)[1], 0)
        release = self.release("999.1")
        for index, asset in enumerate(release["assets"]):
            asset["digest"] = "sha256:" + str(index) * 64
        self.assertEqual(refresh(release, self.root)[1], 2)
        self.assertEqual(refresh(release, self.root)[1], 0)

    def test_rejections(self):
        for case in ("missing", "invalid", "changed", "old", "prerelease"):
            with self.subTest(case=case):
                version = {"changed": self.version, "old": "0.0"}.get(case, "999.1")
                release = self.release(version)
                if case == "missing":
                    release["assets"].pop()
                if case == "invalid":
                    release["assets"][-1]["digest"] = None
                if case == "changed":
                    release["assets"][-1]["digest"] = "sha256:" + "0" * 64
                if case == "prerelease":
                    release["prerelease"] = True
                with self.assertRaises(ValueError):
                    refresh(release, self.root)
                self.assertEqual(self.snapshot(), self.original)


if __name__ == "__main__":
    unittest.main()
