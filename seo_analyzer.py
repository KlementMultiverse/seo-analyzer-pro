"""
SEO Analyzer Pro - Comprehensive SEO Analysis Tool
Analyzes websites for SEO performance, meta tags, performance, and more.
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
import re
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import json
from collections import Counter
import time


@dataclass
class SEOScore:
    """SEO score breakdown"""
    total: int
    meta_tags: int
    content: int
    performance: int
    mobile: int
    technical: int
    recommendations: List[str]


class SEOAnalyzer:
    """Main SEO Analyzer class"""

    def __init__(self, url: str, timeout: int = 30):
        """
        Initialize SEO Analyzer

        Args:
            url: URL to analyze
            timeout: Request timeout in seconds
        """
        self.url = url
        self.timeout = timeout
        self.soup: Optional[BeautifulSoup] = None
        self.response: Optional[requests.Response] = None
        self.parsed_url = urlparse(url)

    def fetch_page(self) -> bool:
        """
        Fetch the webpage

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            start_time = time.time()
            self.response = requests.get(self.url, headers=headers, timeout=self.timeout)
            self.load_time = time.time() - start_time
            self.response.raise_for_status()
            self.soup = BeautifulSoup(self.response.text, 'html.parser')
            return True
        except Exception as e:
            print(f"Error fetching page: {e}")
            return False

    def analyze_meta_tags(self) -> Dict[str, Any]:
        """
        Analyze meta tags

        Returns:
            Dict containing meta tag analysis
        """
        if not self.soup:
            return {}

        meta_tags = {
            'title': None,
            'description': None,
            'keywords': None,
            'og_tags': {},
            'twitter_tags': {},
            'canonical': None,
            'robots': None,
            'viewport': None
        }

        # Title
        title_tag = self.soup.find('title')
        if title_tag:
            meta_tags['title'] = title_tag.text.strip()
            meta_tags['title_length'] = len(meta_tags['title'])

        # Meta description
        desc_tag = self.soup.find('meta', attrs={'name': 'description'})
        if desc_tag and desc_tag.get('content'):
            meta_tags['description'] = desc_tag['content'].strip()
            meta_tags['description_length'] = len(meta_tags['description'])

        # Keywords
        keywords_tag = self.soup.find('meta', attrs={'name': 'keywords'})
        if keywords_tag and keywords_tag.get('content'):
            meta_tags['keywords'] = keywords_tag['content'].strip()

        # Open Graph tags
        og_tags = self.soup.find_all('meta', property=re.compile(r'^og:'))
        for tag in og_tags:
            property_name = tag.get('property', '').replace('og:', '')
            meta_tags['og_tags'][property_name] = tag.get('content', '')

        # Twitter Card tags
        twitter_tags = self.soup.find_all('meta', attrs={'name': re.compile(r'^twitter:')})
        for tag in twitter_tags:
            name = tag.get('name', '').replace('twitter:', '')
            meta_tags['twitter_tags'][name] = tag.get('content', '')

        # Canonical URL
        canonical = self.soup.find('link', rel='canonical')
        if canonical:
            meta_tags['canonical'] = canonical.get('href')

        # Robots
        robots = self.soup.find('meta', attrs={'name': 'robots'})
        if robots:
            meta_tags['robots'] = robots.get('content')

        # Viewport
        viewport = self.soup.find('meta', attrs={'name': 'viewport'})
        if viewport:
            meta_tags['viewport'] = viewport.get('content')

        return meta_tags

    def analyze_content(self) -> Dict[str, Any]:
        """
        Analyze page content

        Returns:
            Dict containing content analysis
        """
        if not self.soup:
            return {}

        content_analysis = {
            'word_count': 0,
            'headings': {'h1': [], 'h2': [], 'h3': [], 'h4': [], 'h5': [], 'h6': []},
            'images': {'total': 0, 'with_alt': 0, 'without_alt': 0, 'list': []},
            'links': {'internal': 0, 'external': 0, 'total': 0},
            'keyword_density': {}
        }

        # Word count
        text = self.soup.get_text()
        words = re.findall(r'\w+', text.lower())
        content_analysis['word_count'] = len(words)

        # Keyword density (top 10 words)
        word_freq = Counter(words)
        # Filter out common words
        common_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
                       'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be', 'been'}
        filtered_words = {word: count for word, count in word_freq.items()
                         if word not in common_words and len(word) > 3}
        top_keywords = dict(sorted(filtered_words.items(), key=lambda x: x[1], reverse=True)[:10])
        content_analysis['keyword_density'] = top_keywords

        # Headings
        for i in range(1, 7):
            headings = self.soup.find_all(f'h{i}')
            content_analysis['headings'][f'h{i}'] = [h.text.strip() for h in headings]

        # Images
        images = self.soup.find_all('img')
        content_analysis['images']['total'] = len(images)
        for img in images:
            alt = img.get('alt', '')
            src = img.get('src', '')
            if alt:
                content_analysis['images']['with_alt'] += 1
            else:
                content_analysis['images']['without_alt'] += 1
            content_analysis['images']['list'].append({'src': src, 'alt': alt})

        # Links
        links = self.soup.find_all('a', href=True)
        for link in links:
            href = link['href']
            absolute_url = urljoin(self.url, href)
            parsed_link = urlparse(absolute_url)

            if parsed_link.netloc == self.parsed_url.netloc or not parsed_link.netloc:
                content_analysis['links']['internal'] += 1
            else:
                content_analysis['links']['external'] += 1

        content_analysis['links']['total'] = len(links)

        return content_analysis

    def analyze_performance(self) -> Dict[str, Any]:
        """
        Analyze performance metrics

        Returns:
            Dict containing performance analysis
        """
        if not self.response:
            return {}

        performance = {
            'load_time': round(self.load_time, 2),
            'page_size': len(self.response.content),
            'page_size_kb': round(len(self.response.content) / 1024, 2),
            'status_code': self.response.status_code,
            'compression': self.response.headers.get('Content-Encoding'),
            'server': self.response.headers.get('Server'),
            'cache_control': self.response.headers.get('Cache-Control')
        }

        # Check for HTTPS
        performance['https'] = self.parsed_url.scheme == 'https'

        # Count resources
        if self.soup:
            performance['scripts'] = len(self.soup.find_all('script'))
            performance['stylesheets'] = len(self.soup.find_all('link', rel='stylesheet'))
            performance['images'] = len(self.soup.find_all('img'))

        return performance

    def check_mobile_friendly(self) -> Dict[str, Any]:
        """
        Check mobile-friendliness

        Returns:
            Dict containing mobile-friendliness check
        """
        if not self.soup:
            return {}

        mobile = {
            'viewport_configured': False,
            'responsive': False,
            'mobile_specific_meta': []
        }

        # Check viewport
        viewport = self.soup.find('meta', attrs={'name': 'viewport'})
        if viewport and viewport.get('content'):
            mobile['viewport_configured'] = True
            mobile['viewport_content'] = viewport['content']

        # Check for responsive design indicators
        stylesheets = self.soup.find_all('link', rel='stylesheet')
        for stylesheet in stylesheets:
            media = stylesheet.get('media', '')
            if 'screen' in media or 'responsive' in media:
                mobile['responsive'] = True
                break

        # Mobile-specific meta tags
        mobile_tags = ['apple-mobile-web-app-capable', 'mobile-web-app-capable',
                      'apple-mobile-web-app-status-bar-style']
        for tag_name in mobile_tags:
            tag = self.soup.find('meta', attrs={'name': tag_name})
            if tag:
                mobile['mobile_specific_meta'].append({
                    'name': tag_name,
                    'content': tag.get('content', '')
                })

        return mobile

    def check_technical_seo(self) -> Dict[str, Any]:
        """
        Check technical SEO elements

        Returns:
            Dict containing technical SEO analysis
        """
        if not self.soup:
            return {}

        technical = {
            'structured_data': [],
            'sitemap': None,
            'robots_txt': None,
            'favicon': False,
            'charset': None,
            'language': None
        }

        # Structured data (JSON-LD, Microdata)
        json_ld = self.soup.find_all('script', type='application/ld+json')
        for script in json_ld:
            try:
                data = json.loads(script.string)
                technical['structured_data'].append({
                    'type': 'JSON-LD',
                    'data': data
                })
            except:
                pass

        # Charset
        charset = self.soup.find('meta', charset=True)
        if charset:
            technical['charset'] = charset.get('charset')
        else:
            charset = self.soup.find('meta', attrs={'http-equiv': 'Content-Type'})
            if charset:
                content = charset.get('content', '')
                match = re.search(r'charset=([^;]+)', content)
                if match:
                    technical['charset'] = match.group(1)

        # Language
        html_tag = self.soup.find('html')
        if html_tag:
            technical['language'] = html_tag.get('lang')

        # Favicon
        favicon = self.soup.find('link', rel=lambda x: x and 'icon' in x.lower())
        if favicon:
            technical['favicon'] = True
            technical['favicon_url'] = favicon.get('href')

        # Check robots.txt and sitemap
        try:
            robots_url = f"{self.parsed_url.scheme}://{self.parsed_url.netloc}/robots.txt"
            robots_response = requests.get(robots_url, timeout=5)
            if robots_response.status_code == 200:
                technical['robots_txt'] = True
                # Look for sitemap in robots.txt
                if 'sitemap' in robots_response.text.lower():
                    sitemap_match = re.search(r'Sitemap:\s*(\S+)', robots_response.text, re.I)
                    if sitemap_match:
                        technical['sitemap'] = sitemap_match.group(1)
        except:
            pass

        return technical

    def calculate_seo_score(self, meta_tags: Dict, content: Dict, performance: Dict,
                           mobile: Dict, technical: Dict) -> SEOScore:
        """
        Calculate overall SEO score

        Args:
            meta_tags: Meta tag analysis
            content: Content analysis
            performance: Performance analysis
            mobile: Mobile-friendliness analysis
            technical: Technical SEO analysis

        Returns:
            SEOScore object with score breakdown and recommendations
        """
        recommendations = []

        # Meta tags score (25 points)
        meta_score = 0
        if meta_tags.get('title'):
            meta_score += 5
            if 30 <= meta_tags.get('title_length', 0) <= 60:
                meta_score += 5
            else:
                recommendations.append("Title should be between 30-60 characters")
        else:
            recommendations.append("Missing title tag")

        if meta_tags.get('description'):
            meta_score += 5
            if 120 <= meta_tags.get('description_length', 0) <= 160:
                meta_score += 5
            else:
                recommendations.append("Meta description should be between 120-160 characters")
        else:
            recommendations.append("Missing meta description")

        if meta_tags.get('viewport'):
            meta_score += 3
        else:
            recommendations.append("Missing viewport meta tag")

        if meta_tags.get('og_tags'):
            meta_score += 2

        # Content score (25 points)
        content_score = 0
        if content.get('word_count', 0) >= 300:
            content_score += 10
        else:
            recommendations.append(f"Content is too short ({content.get('word_count', 0)} words). Aim for 300+ words")

        h1_count = len(content.get('headings', {}).get('h1', []))
        if h1_count == 1:
            content_score += 5
        elif h1_count == 0:
            recommendations.append("Missing H1 heading")
        else:
            recommendations.append(f"Multiple H1 headings found ({h1_count}). Use only one H1 per page")

        if content.get('headings', {}).get('h2'):
            content_score += 3

        img_with_alt = content.get('images', {}).get('with_alt', 0)
        img_total = content.get('images', {}).get('total', 1)
        if img_total > 0:
            alt_ratio = img_with_alt / img_total
            if alt_ratio >= 0.9:
                content_score += 5
            elif alt_ratio >= 0.7:
                content_score += 3
            else:
                recommendations.append(f"Only {img_with_alt}/{img_total} images have alt text. Add alt text to all images")

        if content.get('links', {}).get('internal', 0) >= 3:
            content_score += 2

        # Performance score (20 points)
        perf_score = 0
        load_time = performance.get('load_time', float('inf'))
        if load_time < 1:
            perf_score += 8
        elif load_time < 2:
            perf_score += 6
        elif load_time < 3:
            perf_score += 4
        else:
            recommendations.append(f"Page load time is {load_time}s. Optimize for faster loading")

        if performance.get('https'):
            perf_score += 5
        else:
            recommendations.append("Site is not using HTTPS. Enable HTTPS for security")

        page_size_kb = performance.get('page_size_kb', 0)
        if page_size_kb < 500:
            perf_score += 4
        elif page_size_kb < 1000:
            perf_score += 2
        else:
            recommendations.append(f"Page size is {page_size_kb}KB. Optimize images and resources")

        if performance.get('compression'):
            perf_score += 3

        # Mobile score (15 points)
        mobile_score = 0
        if mobile.get('viewport_configured'):
            mobile_score += 10
        else:
            recommendations.append("Configure viewport for mobile devices")

        if mobile.get('responsive'):
            mobile_score += 5

        # Technical score (15 points)
        tech_score = 0
        if technical.get('structured_data'):
            tech_score += 5
        else:
            recommendations.append("Add structured data (JSON-LD) for rich snippets")

        if technical.get('robots_txt'):
            tech_score += 3

        if technical.get('sitemap'):
            tech_score += 3
        else:
            recommendations.append("Add XML sitemap for better crawlability")

        if technical.get('charset'):
            tech_score += 2

        if technical.get('favicon'):
            tech_score += 2

        total_score = meta_score + content_score + perf_score + mobile_score + tech_score

        return SEOScore(
            total=total_score,
            meta_tags=meta_score,
            content=content_score,
            performance=perf_score,
            mobile=mobile_score,
            technical=tech_score,
            recommendations=recommendations
        )

    def analyze(self) -> Dict[str, Any]:
        """
        Perform complete SEO analysis

        Returns:
            Dict containing complete SEO analysis
        """
        if not self.fetch_page():
            return {
                'error': 'Failed to fetch page',
                'url': self.url
            }

        meta_tags = self.analyze_meta_tags()
        content = self.analyze_content()
        performance = self.analyze_performance()
        mobile = self.check_mobile_friendly()
        technical = self.check_technical_seo()
        score = self.calculate_seo_score(meta_tags, content, performance, mobile, technical)

        return {
            'url': self.url,
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'score': asdict(score),
            'meta_tags': meta_tags,
            'content': content,
            'performance': performance,
            'mobile': mobile,
            'technical': technical
        }


def main():
    """CLI interface"""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python seo_analyzer.py <url>")
        sys.exit(1)

    url = sys.argv[1]
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    print(f"\n🔍 Analyzing SEO for: {url}\n")

    analyzer = SEOAnalyzer(url)
    results = analyzer.analyze()

    if 'error' in results:
        print(f"❌ Error: {results['error']}")
        sys.exit(1)

    # Print results
    score = results['score']
    print(f"{'='*70}")
    print(f"  SEO SCORE: {score['total']}/100")
    print(f"{'='*70}")
    print(f"  Meta Tags: {score['meta_tags']}/25")
    print(f"  Content: {score['content']}/25")
    print(f"  Performance: {score['performance']}/20")
    print(f"  Mobile: {score['mobile']}/15")
    print(f"  Technical: {score['technical']}/15")
    print(f"{'='*70}\n")

    if score['recommendations']:
        print("💡 Recommendations:")
        for i, rec in enumerate(score['recommendations'], 1):
            print(f"  {i}. {rec}")
        print()

    # Save to file
    output_file = 'seo_analysis.json'
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"✅ Full analysis saved to: {output_file}\n")


if __name__ == '__main__':
    main()
