import unittest
import tempfile
from pathlib import Path
from duplicate_finder import get_file_hash, find_duplicates

class TestDuplicateFinder(unittest.TestCase):
    
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.base_path = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def create_file(self, structure_path: str, content: str):
        full_path = self.base_path / structure_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)
        return full_path

    def test_file_hash(self):
        f = self.create_file("test.txt", "hello world")
        hash_val = get_file_hash(f)
        # sha256 of "hello world"
        self.assertEqual(hash_val, "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9")

    def test_find_duplicates(self):
        self.create_file("file1.txt", "same content")
        self.create_file("file2.txt", "same content")
        self.create_file("sub/file3.txt", "same content")
        self.create_file("other.txt", "different content")

        dups = find_duplicates(str(self.base_path))
        
        self.assertEqual(len(dups), 1)  # Only 1 set of duplicates
        
        # We expect 3 files to share the duplicate hash
        dup_group = list(dups.values())[0]
        self.assertEqual(len(dup_group), 3)
        self.assertTrue(any("file1.txt" in p for p in dup_group))
        self.assertTrue(any("file2.txt" in p for p in dup_group))
        self.assertTrue(any("file3.txt" in p for p in dup_group))
        self.assertFalse(any("other.txt" in p for p in dup_group))

if __name__ == '__main__':
    unittest.main()
