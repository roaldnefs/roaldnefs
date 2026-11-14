import re
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from os import path
from urllib.request import urlopen


def open_readme():
    directory = path.abspath(path.dirname(__file__))
    with open(path.join(directory, 'README.md'), encoding='utf-8') as f:
        readme = f.read()
    return readme

def write_readme(updated):
    directory = path.abspath(path.dirname(__file__))
    with open(path.join(directory, 'README.md'), 'w', encoding='utf-8') as f:
        f.write(updated)

def modify_readme(readme, text, identifier=''):
    start_tag = f'{identifier}_START'
    end_tag = f'{identifier}_END'
    return re.sub(f'(?<=<!-- {start_tag} -->).*?(?=<!-- {end_tag} -->)', lambda _: text, readme, flags=re.DOTALL)


def list_featured_posts(feed):
    """
    List the featured posts from the RSS feed.
    """
    posts = []
    for item in ET.fromstring(feed).iter('item'):
        # Check if the post is featured
        if item.findtext('featured') != 'yes':
            continue
        title = item.findtext('title')
        link = item.findtext('link')
        published = parsedate_to_datetime(item.findtext('pubDate')).strftime('%Y-%m-%d')
        posts.append(f"- [{title}]({link}) ({published})")
    if not posts:
        raise ValueError('no featured posts found in feed')
    return '\n' + '\n'.join(posts) + '\n'


def main():
    with urlopen("https://roaldnefs.com/rss.xml") as response:
        feed = response.read()
    posts = list_featured_posts(feed)
    original = open_readme()
    updated = modify_readme(original, posts, identifier='BLOG')
    write_readme(updated)


if __name__ == '__main__':
    main()
