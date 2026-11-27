"""Adversarial inputs for structural validation; no wording snapshot tests."""
from contextlib import redirect_stderr, redirect_stdout
import io
import shutil
from pathlib import Path
import tempfile
import unittest

from scripts import validate


def temporary_directory():
    return tempfile.TemporaryDirectory(prefix=".test-validate-", dir=Path(__file__).resolve().parents[1])


class FrontmatterTests(unittest.TestCase):
    def setUp(self):
        self.temp = temporary_directory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "patchtato" / "SKILL.md"
        self.path.parent.mkdir()

    def write(self, metadata):
        self.path.write_text("---\n" + metadata + "\n---\nUseful instructions.\n", encoding="utf-8")

    def test_valid_string_map_and_optional_fields(self):
        self.write('name: patchtato\ndescription: "Build safely: inspect, change, verify."\nlicense: MIT\nmetadata:\n  version: "0.1.0"')
        self.assertEqual(validate.validate_skill(self.path), [])

    def test_missing_description(self):
        self.write("name: patchtato")
        self.assertTrue(any("description" in e for e in validate.validate_skill(self.path)))

    def test_name_rules_and_directory_match(self):
        for name in ("Bad", "bad--name", "-bad", "bad-", "a" * 65, "other-name"):
            with self.subTest(name=name):
                self.write(f'name: "{name}"\ndescription: "Useful skill"')
                self.assertTrue(validate.validate_skill(self.path))

    def test_missing_delimiters_fail_cleanly(self):
        for text in ("name: valid", "---\nname: valid"):
            self.path.write_text(text, encoding="utf-8")
            self.assertTrue(validate.validate_skill(self.path))

    def test_rejects_ambiguous_yaml_and_duplicate_keys(self):
        invalid = (
            'name: patchtato\ndescription: true',
            'name: patchtato\ndescription: 1e3',
            'name: patchtato\ndescription: yes',
            'name: patchtato\ndescription: value: unquoted',
            'name: patchtato\ndescription: value:',
            'name: patchtato\ndescription: - value',
            'name: patchtato\ndescription: &alias value',
            'name: patchtato\ndescription: |\n  block',
            'name: patchtato\ndescription: [array]',
            'name: patchtato\ndescription: "A"\ndescription: "B"',
            'name: patchtato\ndescription: "A"\nmetadata:\n  v: "1"\n  v: "2"',
            'name: patchtato\ndescription: "A"\nmetadata:',
            'name: patchtato\ndescription: "A"\nunknown: "field"',
        )
        for text in invalid:
            with self.subTest(text=text):
                self.write(text)
                self.assertTrue(validate.validate_skill(self.path))

    def test_description_and_compatibility_limits(self):
        self.write('name: patchtato\ndescription: "' + "x" * 1025 + '"')
        self.assertTrue(validate.validate_skill(self.path))
        self.write('name: patchtato\ndescription: "valid"\ncompatibility: "' + "x" * 501 + '"')
        self.assertTrue(validate.validate_skill(self.path))


class LinkTests(unittest.TestCase):
    def setUp(self):
        self.temp = temporary_directory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.page = self.root / "README.md"
        (self.root / "space name.md").write_text("# Saved state\n\n# Saved state\n", encoding="utf-8")

    def check(self, text):
        self.page.write_text(text, encoding="utf-8")
        return validate.check_links(self.page, self.root, text)

    def test_existing_encoded_path_and_duplicate_heading_anchors(self):
        self.assertEqual(self.check("[state](space%20name.md#saved-state-1)"), [])
        self.assertEqual(self.check("[state](<space name.md#saved-state>)"), [])

    def test_missing_file_and_missing_anchor(self):
        self.assertTrue(self.check("[missing](missing.md)"))
        self.assertTrue(self.check("[missing](space%20name.md#no-such-heading)"))

    def test_containment_and_nonportable_absolute_paths(self):
        for target in ("../outside.md", "%2e%2e/outside.md", "C:/Users/file.md", "/absolute.md", "file:///etc/passwd", "httpsx://bad"):
            with self.subTest(target=target):
                self.assertTrue(self.check(f"[bad]({target})"))

    def test_external_urls_and_examples_are_not_treated_as_files(self):
        self.assertEqual(self.check('[docs](https://example.org/a)\n```md\n[example](missing.md)\n```\n`[sample](missing.md)`'), [])

    def test_reference_links_resolve_and_unknown_reference_fails(self):
        self.assertEqual(self.check("[state][target]\n\n[target]: space%20name.md#saved-state"), [])
        self.assertTrue(self.check("[state][unknown]"))

    def test_self_fragment(self):
        self.assertEqual(self.check("# Overview\n\n[up](#overview)"), [])

    def test_symlink_target_escape(self):
        outside = Path(self.temp.name).parent / (Path(self.temp.name).name + "-outside.md")
        outside.write_text("# Secret", encoding="utf-8")
        self.addCleanup(lambda: outside.unlink(missing_ok=True))
        try:
            (self.root / "outside.md").symlink_to(outside)
        except OSError:
            self.skipTest("symlink creation not available to this user")
        self.assertTrue(self.check("[escape](outside.md)"))


class RepositoryTests(unittest.TestCase):
    def test_installed_license_must_match_repository(self):
        with temporary_directory() as temporary:
            root = Path(temporary)
            (root / validate.SKILL.parent).mkdir(parents=True)
            (root / "LICENSE").write_text("licence one", encoding="utf-8")
            (root / validate.SKILL.parent / "LICENSE").write_text("licence two", encoding="utf-8")
            self.assertTrue(any("LICENSE must match" in error
                                for error in validate.validate_repository(root)))

    def test_malformed_published_result_is_rejected(self):
        with temporary_directory() as temporary:
            root = Path(temporary)
            source = Path(__file__).resolve().parents[1]
            shutil.copytree(source / "evals", root / "evals")
            record = root / "evals/results/corrupt/run.json"
            record.parent.mkdir(parents=True)
            record.write_text('{"schema_version": 1}', encoding="utf-8")
            self.assertTrue(any("evaluation result" in error
                                for error in validate.validate_repository(root)))

    def test_missing_repository_files_fail_without_traceback(self):
        with temporary_directory() as temporary:
            errors = validate.validate_repository(Path(temporary))
            self.assertTrue(any("README.md" in error for error in errors))
            stdout, stderr = io.StringIO(), io.StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                self.assertEqual(validate.main(["--root", temporary]), 1)
            self.assertIn("Validation failed", stderr.getvalue())

    def test_footprint_counts_real_utf8_bytes(self):
        with temporary_directory() as temporary:
            root = Path(temporary)
            path = root / validate.SKILL
            path.parent.mkdir(parents=True)
            path.write_text("# Café\nSecond line\n", encoding="utf-8")
            measured = validate.footprint(root)
            self.assertEqual(measured["files"][0]["lines"], 2)
            self.assertEqual(measured["total_bytes"], len("# Café\nSecond line\n".encode("utf-8")))

    def test_core_budget_is_enforced(self):
        with temporary_directory() as temporary:
            root = Path(temporary)
            path = root / validate.SKILL
            path.parent.mkdir(parents=True)
            path.write_text('---\nname: patchtato\ndescription: "test"\n---\n' + "instruction\n" * 251, encoding="utf-8")
            self.assertTrue(any("budget exceeded" in error for error in validate.validate_repository(root)))

    def test_secret_detectors_redact_values(self):
        examples = (
            "gh" + "p_" + "A" * 36,
            "AK" + "IA" + "A" * 16,
            "-----BEGIN " + "PRIVATE KEY-----",
            'api_key = "' + "aB19" * 8 + '"',
        )
        for example in examples:
            findings = validate.secret_findings(example)
            self.assertTrue(findings)
            self.assertTrue(all(example not in finding for finding in findings))
            self.assertTrue(all("redacted" in finding for finding in findings))

    def test_placeholder_and_normal_text_not_flagged(self):
        self.assertEqual(validate.secret_findings('api_key = "YOUR_API_KEY"\nNo network or credentials needed.'), [])

    def test_sensitive_file_type_rejected(self):
        with temporary_directory() as temporary:
            root = Path(temporary)
            (root / ".env").write_text("example", encoding="utf-8")
            (root / ".env.production").write_text("example", encoding="utf-8")
            self.assertTrue(any("sensitive file type" in error for error in validate.validate_repository(root)))

    def test_secret_scan_covers_modules_transcripts_vectors_and_patch_artifacts(self):
        with temporary_directory() as temporary:
            root=Path(temporary)
            sample="gh"+"p_"+"A"*36
            suffixes=(".cjs", ".mjs", ".jsx", ".jsonl", ".svg", ".patch", ".diff")
            for suffix in suffixes:
                (root/("example"+suffix)).write_text(sample,encoding="utf-8")
            errors=validate.validate_repository(root)
            for suffix in suffixes:
                self.assertTrue(any("example"+suffix in error and "possible GitHub token" in error for error in errors))
            self.assertTrue(all(sample not in error for error in errors))

    def test_installed_skill_cannot_rely_on_repository_docs(self):
        with temporary_directory() as temporary:
            root = Path(temporary)
            (root / "README.md").write_text("# Repository", encoding="utf-8")
            path = root / validate.SKILL
            path.parent.mkdir(parents=True)
            path.write_text('---\nname: patchtato\ndescription: "test"\n---\n[repo](../../README.md)', encoding="utf-8")
            self.assertTrue(any("link escapes" in error for error in validate.validate_repository(root)))


if __name__ == "__main__":
    unittest.main()
