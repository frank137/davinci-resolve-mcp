"""Version history follows the active ride's identity across project switches."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from src import server
from src.utils.media_analysis import project_directory_name


class VersioningAnalysisRootTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.enter_patch(patch.object(Path, "home", return_value=self.home))
        self.resolve = self.enter_patch(patch.object(server, "get_resolve")).return_value
        self.project = self.resolve.GetProjectManager.return_value.GetCurrentProject.return_value
        self.project.GetName.return_value = "Ride"
        self.project.GetUniqueId.return_value = "active-id"
        self.project.GetSetting.return_value = ""
        self.pool = self.project.GetMediaPool.return_value
        self.bin = self.pool.GetRootFolder.return_value
        self.bin.GetClipList.return_value = []
        self.bin.GetSubFolderList.return_value = []
        self.prefs = {}
        self.enter_patch(patch.object(server, "_read_media_analysis_preferences", return_value=self.prefs))

    def enter_patch(self, patcher):
        self.addCleanup(patcher.stop)
        return patcher.start()

    def ride(self, name, project_id, filename="current_edit_manifest.json"):
        base = self.home / name / "Analysis"
        base.mkdir(parents=True)
        (base / filename).write_text(json.dumps({"project_id": project_id}), encoding="utf-8")
        return base

    def history_root(self):
        resolve, project, path, name = server._destructive_versioning_provider()
        self.assertIs(resolve, self.resolve)
        self.assertIs(project, self.project)
        self.assertEqual(name, "Ride")
        self.assertTrue(Path(path).is_dir())
        return Path(path)

    def test_switch_with_stale_preference_and_same_display_name(self):
        previous = self.ride("first", "previous-id")
        active = self.ride("second", "active-id", "edit-manifest.json")
        self.prefs["preferred_analysis_root"] = str(previous)
        self.project.GetUniqueId.return_value = "previous-id"
        self.assertEqual(self.history_root(), previous / project_directory_name("Ride", "previous-id"))
        self.project.GetUniqueId.return_value = "active-id"
        # Even a pre-existing directory with this project's hashed name is not ownership.
        mistaken = previous / project_directory_name("Ride", "active-id")
        mistaken.mkdir()
        self.project.GetSetting.return_value = str(active.parent / "Generated")
        self.assertEqual(self.history_root(), active / mistaken.name)
        self.assertEqual(list(mistaken.iterdir()), [])
        self.project.GetMediaPool.assert_not_called()

    def test_media_pool_alias_finds_lead_ride_without_preference(self):
        active = self.ride("lead", "active-id")
        source = active.parent / "Camera" / "clip.LRF"
        source.parent.mkdir()
        source.touch()
        alias = self.home / "alias.mp4"
        alias.symlink_to(source)
        clip = Mock()
        clip.GetClipProperty.return_value = str(alias)
        child = Mock()
        child.GetClipList.return_value = [clip]
        self.bin.GetSubFolderList.return_value = [child]
        self.assertEqual(self.history_root(), active / project_directory_name("Ride", "active-id"))

    def test_unverified_preference_keeps_default_and_creates_nothing_in_other_ride(self):
        other = self.ride("other", "previous-id")
        self.prefs["preferred_analysis_root"] = str(other)
        self.assertEqual(self.history_root().parent, self.home / "Documents" / "davinci-resolve-mcp-analysis")
        self.assertFalse((other / project_directory_name("Ride", "active-id")).exists())

    def test_missing_id_does_not_claim_a_ride_by_name(self):
        self.prefs["preferred_analysis_root"] = str(self.ride("other", None))
        self.project.GetUniqueId.return_value = None
        self.assertEqual(self.history_root().parent, self.home / "Documents" / "davinci-resolve-mcp-analysis")
        self.project.GetMediaPool.assert_not_called()

    def test_no_preference_or_media_preserves_default(self):
        self.assertEqual(self.history_root().parent, self.home / "Documents" / "davinci-resolve-mcp-analysis")


if __name__ == "__main__":
    unittest.main()
