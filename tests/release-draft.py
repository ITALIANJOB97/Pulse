"""Regression for GitHub uploads whose draft does not yet have a Git tag."""
import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch

source=Path(__file__).resolve().parents[1]/'bin/release-github.py'
spec=importlib.util.spec_from_file_location('publisher',source)
publisher=importlib.util.module_from_spec(spec);spec.loader.exec_module(publisher)

class ReleaseDraft(unittest.TestCase):
    def query(self, releases):
        def api(args, **kwargs):
            if '/releases/tags/' in args[-1]:
                raise RuntimeError('GitHub 404: no Git tag created for this draft')
            self.assertEqual(args[-1],'repos/ITALIANJOB97/Pulse/releases?per_page=100')
            return json.dumps(releases)
        return patch.object(publisher,'run',side_effect=api)

    def test_uploaded_draft_without_tag_reference(self):
        draft={'id':466048910,'tag_name':'v0.4.1','draft':True,'target_commitish':'commit',
               'html_url':'https://github.com/ITALIANJOB97/Pulse/releases/tag/untagged-draft','assets':[{'name':'stable.json'}]}
        with self.query([{'tag_name':'v0.3.3','draft':False},draft]):
            self.assertEqual(publisher.uploaded_release(['gh'],{},'v0.4.1'),draft)

    def test_missing_or_ambiguous_draft_stops_publication(self):
        for releases in ([],[{'tag_name':'v0.3.3'}],[{'tag_name':'v0.4.1'}]*2):
            with self.subTest(releases=releases),self.query(releases):
                with self.assertRaises(RuntimeError):publisher.uploaded_release(['gh'],{},'v0.4.1')

if __name__=='__main__':unittest.main()
