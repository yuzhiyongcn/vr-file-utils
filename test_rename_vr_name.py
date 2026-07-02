import os
import tempfile
import unittest

from rename_vr_name import clean_empty_dirs, rename, rename_all, rename_file_name, rename_vr


class RenameFileNameTest(unittest.TestCase):
    def test_renames_video_file_and_keeps_part_number(self):
        self.assertEqual(
            rename_file_name("4k2.me@aqubl00023_1_uhq.mp4"),
            "aqubl-023_1.mp4",
        )
        self.assertEqual(
            rename_file_name("4k2.com@vrprd00134_1_12000.mp4"),
            "vrprd-134_1.mp4",
        )

    def test_keeps_zero_padded_number_after_separator(self):
        self.assertEqual(rename_vr("svace-004"), "SVACE-004")
        self.assertEqual(rename_file_name("svace-004.mp4"), "svace-004.mp4")

    def test_ignores_ad_domain_prefix_when_selecting_code(self):
        self.assertEqual(
            rename_file_name("hhd800.com@IPZZ-734.mp4"),
            "ipzz-734.mp4",
        )

    def test_keeps_letter_or_number_suffixes(self):
        cases = {
            "4k2.me@aqubl00023-A_uhq.mp4": "aqubl-023-A.mp4",
            "4k2.me@aqubl00023_B_uhq.mp4": "aqubl-023_B.mp4",
            "4k2.me@aqubl00023-1_uhq.mp4": "aqubl-023-1.mp4",
            "4k2.me@aqubl00023_2_uhq.mp4": "aqubl-023_2.mp4",
            "vrkm-1673_19.mp4": "vrkm-1673_19.mp4",
            "3DSVR-1094_4K-A.mp4": "dsvr-1094-A.mp4",
        }

        for source, target in cases.items():
            with self.subTest(source=source):
                self.assertEqual(rename_file_name(source), target)

    def test_clean_empty_dirs_removes_empty_nested_dirs(self):
        with tempfile.TemporaryDirectory() as root:
            deep = os.path.join(root, "a", "b", "c")
            os.makedirs(deep)
            keep = os.path.join(root, "nonempty")
            os.makedirs(keep)
            open(os.path.join(keep, "f.txt"), "w").close()

            clean_empty_dirs(root)

            self.assertFalse(os.path.exists(os.path.join(root, "a")))
            self.assertTrue(os.path.exists(keep))

    def test_rename_applies_lowercase_when_only_case_changes(self):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "AQUBL-023_1.mp4")
            open(path, "w").close()

            rename(root)

            self.assertIn("aqubl-023_1.mp4", os.listdir(root))

    def test_skips_fc2_files_and_dirs(self):
        with tempfile.TemporaryDirectory() as root:
            fc2_file = "FC2PPV00123_1_uhq.mp4"
            open(os.path.join(root, fc2_file), "w").close()
            fc2_dir = os.path.join(root, "FC2PPV-123456")
            os.makedirs(fc2_dir)
            nested_file = "4k2.me@aqubl00023_1_uhq.mp4"
            open(os.path.join(fc2_dir, nested_file), "w").close()

            rename(root)
            rename_all(root)
            clean_empty_dirs(root)

            self.assertIn(fc2_file, os.listdir(root))
            self.assertTrue(os.path.isdir(fc2_dir))
            self.assertIn(nested_file, os.listdir(fc2_dir))


if __name__ == "__main__":
    unittest.main()
