import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sync


class SyncLinksTest(unittest.TestCase):
    def rewrite(self, text):
        return sync.rewrite_links(text, 'README.md', 'README.md', {}, set(),
                                  'example/example', 'main', {'docs/battle.jpg', 'CREDITS.md'})

    def test_malformed_uri_authority_does_not_block_other_links(self):
        malformed = '[Bad](https://[bad.example/a) [Also bad](//[other.example/b)'
        self.assertEqual(
            self.rewrite(malformed + ' [Credits](CREDITS.md)\n'),
            malformed + ' [Credits](https://github.com/example/example/blob/main/CREDITS.md)\n',
        )

    def test_indented_code_stays_literal(self):
        code = '    [Example](CREDITS.md)\n\t![Example](docs/battle.jpg)\n\n'
        self.assertEqual(self.rewrite(code + '[Credits](CREDITS.md)\n'),
                         code + '[Credits](https://github.com/example/example/blob/main/CREDITS.md)\n')

    def test_indented_list_continuations_rewrite_links_but_not_code(self):
        before = '1. First line\n'
        example = '![Pic](docs/battle.jpg)\n'
        rewritten = '[Pic](https://github.com/example/example/blob/main/docs/battle.jpg)\n'
        in_list_code = '\n       ' + example
        fenced = '\n    ~~~md\n    ' + example + '    ~~~\n'
        fenced_bullet = '- ~~~md\n  > ' + example + '  ~~~\n\n'
        code_bullet = '-     ' + example + '\n'
        nested = '   - Nested item\n'
        nested_code = '\n         ' + example
        outside_code = '\n- - -\n\n    ' + example
        self.assertEqual(
            self.rewrite(fenced_bullet + code_bullet + before + '    ' + example + in_list_code + fenced
                         + '\n' + nested + '     ' + example + nested_code + outside_code),
            fenced_bullet + code_bullet + before + '    ' + rewritten + in_list_code + fenced
            + '\n' + nested + '     ' + rewritten + nested_code + outside_code,
        )

    def test_blockquoted_fences_stay_literal(self):
        code = ('> > ````md\n>> [Example](CREDITS.md)\n> > ```\n'
                '> > ![Example](docs/battle.jpg)\n> > ````\n\n'
                '> ~~~\n> [Example](CREDITS.md)\n> ~~~\n\n'
                '> ```\n> ![Example](docs/battle.jpg)\n\n')
        credits = '[Credits](https://github.com/example/example/blob/main/CREDITS.md)\n'
        self.assertEqual(self.rewrite(code + '> [Credits](CREDITS.md)\n\n[Credits](CREDITS.md)\n'),
                         code + '> ' + credits + '\n' + credits)

    def test_markup_comments_do_not_start_fences(self):
        comment = '<!--\n```md\n[Example](CREDITS.md)\n-->\n\n'
        self.assertEqual(self.rewrite(comment + '[Credits](CREDITS.md)\n'),
                         comment + '[Credits](https://github.com/example/example/blob/main/CREDITS.md)\n')

    def test_multiline_code_spans_require_matching_backtick_runs(self):
        code = ('Examples: ``first line\n`[Example](CREDITS.md)\n'
                'longer run: ``` ![Example](docs/battle.jpg)\nlast line``. ')
        credits = '[Credits](https://github.com/example/example/blob/main/CREDITS.md)\n'
        self.assertEqual(self.rewrite(code + '[Credits](CREDITS.md)\n'), code + credits)
        self.assertEqual(self.rewrite('Unmatched `\n\n[Credits](CREDITS.md)\n\nUnmatched `\n'),
                         'Unmatched `\n\n' + credits + '\nUnmatched `\n')

    def test_multiline_code_spans_can_contain_indented_quoted_lines(self):
        code = '> Example: `start\n>     middle\n> [Example](CREDITS.md) end` '
        self.assertEqual(self.rewrite(code + '[Credits](CREDITS.md)\n'),
                         code + '[Credits](https://github.com/example/example/blob/main/CREDITS.md)\n')

    def test_angle_destinations_preserve_spaces_and_wrapping(self):
        text = '[Image file](<docs/battle image.jpg?show=1#top> "Photo")'
        result = sync.rewrite_links(text, 'README.md', 'README.md', {}, set(), 'example/example', 'main',
                                    {'docs/battle image.jpg'})
        self.assertEqual(result, '[Image file](<https://github.com/example/example/blob/main/'
                                 'docs/battle%20image.jpg?show=1#top> "Photo")')

    def test_single_quoted_link_titles_are_preserved(self):
        self.assertEqual(self.rewrite("[Credits](CREDITS.md 'Photo credits')"),
                         "[Credits](https://github.com/example/example/blob/main/CREDITS.md 'Photo credits')")

    def test_linked_images_are_not_replaced_by_nested_links_or_blob_embeds(self):
        for text, expected in (
            ('[![Photo](docs/battle.jpg)](https://example.com/gallery)',
             '[Photo](https://example.com/gallery)'),
            ("[![Photo](<docs/battle.jpg> 'preview')](CREDITS.md 'source')",
             "[Photo](https://github.com/example/example/blob/main/CREDITS.md 'source')"),
            ('[![Photo](docs/battle.jpg)](missing.md)',
             '[Photo](https://github.com/example/example/blob/main/docs/battle.jpg)'),
            ('[![Photo](missing.jpg)](missing.md)', 'Photo'),
            ('[![Remote](https://example.com/photo.jpg)](CREDITS.md)',
             '[![Remote](https://example.com/photo.jpg)](https://github.com/example/example/blob/main/CREDITS.md)'),
        ):
            with self.subTest(text=text):
                self.assertEqual(self.rewrite(text), expected)

    def test_only_remote_tracking_refs_prove_upstream_availability(self):
        for branch, tracking, symbolic in (
            ('main', False, False),
            ('main', True, False),
            ('master', True, False),
            ('release/docs', True, True),
        ):
            with self.subTest(branch=branch, tracking=tracking, symbolic=symbolic), tempfile.TemporaryDirectory() as tmp:
                home = Path(tmp)
                root, private, skill, repo = (home / name for name in (
                    'dow4-notes', 'dow4-notes-private', 'skill', 'dow4-example',
                ))
                for directory in (root, private, skill, repo):
                    directory.mkdir()
                (private / 'withhold.txt').touch()
                (skill / 'SKILL.md').write_text('# Skill\n')

                def git(*args):
                    subprocess.run(['git', '-C', str(repo), *args], capture_output=True, check=True)

                git('init', '-q')
                git('remote', 'add', 'origin', 'git@github.com:example/example.git')
                git('config', 'user.email', 'test@example.com')
                git('config', 'user.name', 'Sync test')
                (repo / 'README.md').write_text('[Upstream](upstream.txt) [Local only](local.txt)\n')
                (repo / 'upstream.txt').touch()
                git('add', '.')
                git('commit', '-qm', 'Upstream snapshot')
                if tracking:
                    git('update-ref', f'refs/remotes/origin/{branch}', 'HEAD')
                if symbolic:
                    git('symbolic-ref', 'refs/remotes/origin/HEAD', f'refs/remotes/origin/{branch}')
                (repo / 'local.txt').touch()
                git('add', 'local.txt')
                git('commit', '-qm', 'Unpublished snapshot')
                git('tag', f'origin/{branch}')
                git('branch', f'origin/{branch}')
                if branch == 'master':
                    git('tag', 'origin/main')

                with patch.multiple(sync, HOME=home, ROOT=root, PRIV=private, SKILL=skill, WORK=home), \
                        patch.object(sync, 'is_public', return_value=True):
                    sync.main()
                mirror = (root / 'projects/dow4-example/README.md').read_text()
                expected = (
                    f'[Upstream](https://github.com/example/example/blob/{branch.replace("/", "%2F")}/upstream.txt)'
                    if tracking else 'Upstream'
                )
                self.assertEqual(mirror.splitlines()[-1], f'{expected} Local only')

    def test_public_mirror_links_to_omitted_assets_without_embedding_them(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'dow4-notes'
            private = root.with_name('dow4-notes-private')
            skill = root.parent / 'skill'
            repo = root.parent / 'dow4-example'
            docs = repo / 'docs'
            research_source = repo / 'private'
            for folder in (root, private, skill, docs, research_source):
                folder.mkdir(parents=True)
            (private / 'withhold.txt').write_text('DO_NOT_PUBLISH\n')
            (skill / 'SKILL.md').write_text('# Skill\n\n## Basics\n\nNotes.\n')
            (repo / 'README.md').write_text(
                '# Pack\n\n![Battle](docs/battle.jpg) · [Credits](CREDITS.md#art) · '
                '[Guide](docs/guide.md#start) · [Files](docs) · [Local](#pack)\n\n'
                '[Held](docs/private.md) · [Topic](private/topic.md?view=all#start) · [Research](private/)\n\n'
                '`[Example](no-file)`\n\n```md\n![Example](example.jpg)\n```\n'
            )
            (docs / 'guide.md').write_text('# Start\n')
            (docs / 'private.md').write_text('DO_NOT_PUBLISH\n')
            (research_source / 'topic.md').write_text(
                '[Guide](../docs/guide.md#start) · [Peer](peer.md) · [Start](../private/topic.md#start)\n'
            )
            (research_source / 'peer.md').write_text('# Peer\n')
            remote = 'git@github.com:example/example.git'

            def fake_git(_repo, *args):
                if args[0] == 'remote':
                    return remote
                if args[0] == 'symbolic-ref':
                    return 'refs/remotes/origin/main'
                if args == ('show-ref', '--verify', 'refs/remotes/origin/main'):
                    return 'tip refs/remotes/origin/main'
                if args[0] == 'ls-tree':
                    return 'CREDITS.md\ndocs\ndocs/battle.jpg\ndocs/private.md\n'
                return ''

            with patch.multiple(sync, HOME=root.parent, ROOT=root, PRIV=private,
                                SKILL=skill, WORK=root.parent), \
                    patch.object(sync, 'git', side_effect=fake_git), \
                    patch.object(sync, 'is_public', return_value=True):
                sync.main()
            mirror = (root / 'projects/dow4-example/README.md').read_text()
            self.assertIn('[Battle](https://github.com/example/example/blob/main/docs/battle.jpg)', mirror)
            self.assertNotIn('![Battle]', mirror)
            self.assertIn('[Credits](https://github.com/example/example/blob/main/CREDITS.md#art)', mirror)
            self.assertIn('[Guide](docs/guide.md#start)', mirror)
            self.assertIn('[Files](docs)', mirror)
            self.assertIn('[Local](#pack)', mirror)
            self.assertIn('[Topic](research/topic.md?view=all#start)', mirror)
            self.assertIn('[Research](research/)', mirror)
            topic = (root / 'projects/dow4-example/research/topic.md').read_text()
            self.assertIn('[Guide](../docs/guide.md#start) · [Peer](peer.md) · [Start](topic.md#start)', topic)
            self.assertIn('`[Example](no-file)`', mirror)
            self.assertIn('![Example](example.jpg)', mirror)
            self.assertIn('\nHeld ·', mirror)
            self.assertNotIn('docs/private.md', mirror)
            self.assertTrue((private / 'projects/dow4-example/docs/private.md').is_file())
            self.assertFalse((root / 'projects/dow4-example/docs/private.md').exists())
            self.assertFalse((root / 'projects/dow4-example/docs/battle.jpg').exists())


if __name__ == '__main__':
    unittest.main()
