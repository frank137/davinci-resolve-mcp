"""Explicit source-local analysis opt-in keeps default source safety intact."""
import os
import tempfile
import unittest
from src.utils.media_analysis import validate_output_root, resolve_output_root, build_plan


class LocalAnalysisFolderTests(unittest.TestCase):
    def test_opt_in_only_allows_dedicated_analysis_subtree(self):
        with tempfile.TemporaryDirectory() as tmp:
            source=os.path.join(tmp,"ride.mp4")
            self.assertFalse(validate_output_root(os.path.join(tmp,".analysis","project"),[source])[0])
            self.assertTrue(validate_output_root(os.path.join(tmp,".analysis","project"),[source],allow_source_subdirectory=True)[0])
            self.assertTrue(validate_output_root(os.path.join(tmp,"Analysis","project"),[source],allow_source_subdirectory=True)[0])
            for target in (source,tmp,os.path.join(tmp,"exports")):
                self.assertFalse(validate_output_root(target,[source],allow_source_subdirectory=True)[0])

    def test_symlink_cannot_escape_analysis_subtree(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.mkdir(os.path.join(tmp,"exports"))
            os.symlink(os.path.join(tmp,"exports"),os.path.join(tmp,".analysis"))
            self.assertFalse(validate_output_root(os.path.join(tmp,".analysis","project"),[os.path.join(tmp,"ride.mp4")],allow_source_subdirectory=True)[0])

    def test_root_resolver_propagates_opt_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=resolve_output_root(project_name="Ride",analysis_root=os.path.join(tmp,".analysis"),source_paths=[os.path.join(tmp,"ride.mp4")],allow_source_subdirectory=True)
            self.assertTrue(result["success"])
            self.assertIn(".analysis",result["project_root"])


if __name__=="__main__":unittest.main()
