import unittest

import feed

RSS = """<?xml version="1.0" encoding="utf-8" standalone="yes"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>Roald Nefs</title>
    <item>
      <title>Not Featured</title>
      <link>https://roaldnefs.com/posts/2026/11/not-featured/</link>
      <pubDate>Sat, 14 Nov 2026 13:30:00 +0100</pubDate>
      <featured>no</featured>
    </item>
    <item>
      <title>Ding Dong Ditch &amp; \\1 More</title>
      <link>https://roaldnefs.com/posts/2020/01/ding-dong-ditch/</link>
      <pubDate>Fri, 03 Jan 2020 00:00:00 +0200</pubDate>
      <featured>yes</featured>
    </item>
  </channel>
</rss>
"""

FEATURED = "\n- [Ding Dong Ditch & \\1 More](https://roaldnefs.com/posts/2020/01/ding-dong-ditch/) (2020-01-03)\n"


class FeedTest(unittest.TestCase):

    def test_list_featured_posts(self):
        self.assertEqual(feed.list_featured_posts(RSS), FEATURED)

    def test_list_featured_posts_without_featured(self):
        with self.assertRaises(ValueError):
            feed.list_featured_posts(RSS.replace('<featured>yes', '<featured>no'))

    def test_modify_readme(self):
        readme = "intro\n<!-- BLOG_START -->\n- old\n<!-- BLOG_END -->\noutro\n"
        self.assertEqual(
            feed.modify_readme(readme, FEATURED, identifier='BLOG'),
            f"intro\n<!-- BLOG_START -->{FEATURED}<!-- BLOG_END -->\noutro\n",
        )


if __name__ == '__main__':
    unittest.main()
