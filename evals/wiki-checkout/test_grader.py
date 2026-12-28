from pathlib import Path
import unittest
from urllib.parse import quote

from replay import destinations, grade_links, local_source_link


class LinkGrading(unittest.TestCase):
    def test_absolute_note_line_and_fragment(self):
        note = Path("/project/a note.md").resolve()
        for suffix in (":99", "#finding"):
            self.assertEqual(
                destinations(f"[result](/project/a%20note.md{suffix})", None), {note}
            )
        self.assertFalse(destinations("[result](a%20note.md)", None))

    def test_local_citations_are_specific_to_the_reading_context(self):
        source = Path("/project/site wiki/overrides.md").resolve()
        cases = {
            "note": "overrides.md",
            "primary": "obsidian://open?path=" + quote(str(source), safe=""),
            "linked": quote(str(source)) + ":2",
        }
        for destination, url in cases.items():
            for context in cases:
                with self.subTest(destination=destination, context=context):
                    self.assertEqual(
                        local_source_link(f"[source]({url})", source, context),
                        destination == context,
                    )
        self.assertFalse(
            local_source_link(f"[source]({source.as_uri()})", source, "note")
        )
        self.assertFalse(
            local_source_link(
                "[source](obsidian://open?path=overrides.md)", source, "primary"
            )
        )

    def test_digest_alone_cannot_substitute_for_topic_or_full_catalog(self):
        topic, digest = (Path(p).resolve() for p in ("/topic.md", "/digest.md"))
        both = {topic, digest}
        for partial in ({topic}, {digest}):
            result = grade_links(
                {topic}, {digest}, partial, {topic}, f"[source]({digest})"
            )
            self.assertFalse(result["catalog includes topics and digests"])
            self.assertFalse(result["record links owning topic"])
        self.assertTrue(
            all(
                grade_links(
                    {topic}, {digest}, both, {topic}, f"[topic]({topic}:99)"
                ).values()
            )
        )
