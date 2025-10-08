# 🔍 SEO Analyzer Pro

**Professional SEO analysis tool with REST API and CLI interface**

Comprehensive SEO analyzer that checks meta tags, content quality, performance, mobile-friendliness, and technical SEO elements.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## ✨ Features

### 🎯 Comprehensive Analysis

- **Meta Tags**: Title, description, Open Graph, Twitter Cards, canonical URLs
- **Content Quality**: Word count, heading structure, keyword density, images with alt text
- **Performance**: Load time, page size, HTTPS, compression, caching
- **Mobile-Friendly**: Viewport configuration, responsive design indicators
- **Technical SEO**: Structured data, sitemap, robots.txt, favicon, charset

### 📊 SEO Score (0-100)

- **Meta Tags** (25 points): Title, description, social media tags
- **Content** (25 points): Word count, headings, images, internal links
- **Performance** (20 points): Load time, HTTPS, page size, compression
- **Mobile** (15 points): Viewport, responsive design
- **Technical** (15 points): Structured data, sitemap, robots.txt

### 🚀 Multiple Interfaces

- **CLI**: Command-line interface for quick analysis
- **REST API**: Flask-based API for integration
- **Web UI**: Simple HTML interface for browser-based analysis

---

## 🛠️ Installation

### Option 1: Python Virtual Environment

```bash
# Clone the repository
git clone https://github.com/KlementMultiverse/seo-analyzer-pro.git
cd seo-analyzer-pro

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Option 2: Docker

```bash
# Build Docker image
docker build -t seo-analyzer-pro .

# Run container
docker run -p 5000:5000 seo-analyzer-pro
```

---

## 💻 Usage

### CLI Interface

```bash
# Basic usage
python seo_analyzer.py https://example.com

# The tool will:
# - Analyze the website
# - Display SEO score breakdown
# - Show recommendations
# - Save full analysis to seo_analysis.json
```

**Example Output:**
```
🔍 Analyzing SEO for: https://example.com

======================================================================
  SEO SCORE: 78/100
======================================================================
  Meta Tags: 20/25
  Content: 22/25
  Performance: 16/20
  Mobile: 13/15
  Technical: 7/15
======================================================================

💡 Recommendations:
  1. Title should be between 30-60 characters
  2. Add structured data (JSON-LD) for rich snippets
  3. Add XML sitemap for better crawlability

✅ Full analysis saved to: seo_analysis.json
```

### REST API

```bash
# Start the API server
python api.py

# API runs on http://localhost:5000
```

**API Endpoints:**

```bash
# Health check
curl http://localhost:5000/health

# Analyze a website
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'

# With custom timeout
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "timeout": 60}'
```

**Example Response:**
```json
{
  "url": "https://example.com",
  "timestamp": "2025-10-08 01:30:00",
  "score": {
    "total": 78,
    "meta_tags": 20,
    "content": 22,
    "performance": 16,
    "mobile": 13,
    "technical": 7,
    "recommendations": [
      "Title should be between 30-60 characters",
      "Add structured data (JSON-LD) for rich snippets"
    ]
  },
  "meta_tags": {
    "title": "Example Domain",
    "title_length": 14,
    "description": "Example domain for illustrative examples in documents.",
    "description_length": 55,
    "viewport": "width=device-width, initial-scale=1"
  },
  "content": {
    "word_count": 120,
    "headings": {
      "h1": ["Example Domain"],
      "h2": [],
      "h3": []
    },
    "images": {
      "total": 3,
      "with_alt": 3,
      "without_alt": 0
    },
    "links": {
      "internal": 5,
      "external": 2,
      "total": 7
    }
  },
  "performance": {
    "load_time": 0.52,
    "page_size_kb": 12.4,
    "https": true,
    "compression": "gzip"
  },
  "mobile": {
    "viewport_configured": true,
    "responsive": true
  },
  "technical": {
    "structured_data": [],
    "sitemap": null,
    "robots_txt": true,
    "favicon": true,
    "charset": "UTF-8"
  }
}
```

### Web Interface

```bash
# Start the API server
python api.py

# Open web interface
open index.html
# Or navigate to http://localhost:5000 in your browser
```

---

## 📁 Project Structure

```
seo-analyzer-pro/
├── seo_analyzer.py      # Core SEO analysis engine
├── api.py               # Flask REST API
├── index.html           # Web interface
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker configuration
├── README.md            # This file
└── .gitignore          # Git ignore rules
```

---

## 🎯 Use Cases

### 1. Website Audits
Quickly audit any website for SEO issues before launch or as part of regular maintenance.

### 2. Competitive Analysis
Compare your site's SEO score against competitors.

### 3. CI/CD Integration
Integrate into CI/CD pipelines to monitor SEO health automatically.

```yaml
# GitHub Actions example
- name: SEO Check
  run: |
    python seo_analyzer.py https://mysite.com
```

### 4. Client Reports
Generate comprehensive SEO reports for clients with actionable recommendations.

### 5. Content Optimization
Analyze blog posts and pages to optimize for search engines before publishing.

---

## 🔧 Technical Details

### Analysis Categories

**Meta Tags (25 points)**
- Title (0-10 points)
  - Exists: +5
  - Optimal length (30-60 chars): +5
- Description (0-10 points)
  - Exists: +5
  - Optimal length (120-160 chars): +5
- Viewport: +3
- Open Graph tags: +2

**Content (25 points)**
- Word count ≥300: +10
- Single H1 tag: +5
- H2 tags present: +3
- Images with alt text (≥90%): +5
- Internal links (≥3): +2

**Performance (20 points)**
- Load time <1s: +8 | <2s: +6 | <3s: +4
- HTTPS enabled: +5
- Page size <500KB: +4 | <1MB: +2
- Compression enabled: +3

**Mobile (15 points)**
- Viewport configured: +10
- Responsive design: +5

**Technical (15 points)**
- Structured data: +5
- robots.txt: +3
- XML sitemap: +3
- Charset defined: +2
- Favicon present: +2

---

## 🚀 Advanced Usage

### Python Integration

```python
from seo_analyzer import SEOAnalyzer

# Analyze a website
analyzer = SEOAnalyzer("https://example.com")
results = analyzer.analyze()

# Access specific metrics
print(f"SEO Score: {results['score']['total']}/100")
print(f"Load Time: {results['performance']['load_time']}s")
print(f"Word Count: {results['content']['word_count']}")

# Get recommendations
for rec in results['score']['recommendations']:
    print(f"- {rec}")
```

### Batch Analysis

```python
urls = [
    "https://site1.com",
    "https://site2.com",
    "https://site3.com"
]

results = []
for url in urls:
    analyzer = SEOAnalyzer(url)
    result = analyzer.analyze()
    results.append(result)

# Compare scores
for result in sorted(results, key=lambda x: x['score']['total'], reverse=True):
    print(f"{result['url']}: {result['score']['total']}/100")
```

---

## 📊 Example Scores

| Score | Grade | Description |
|-------|-------|-------------|
| 90-100 | A+ | Excellent SEO |
| 80-89  | A  | Very Good SEO |
| 70-79  | B  | Good SEO |
| 60-69  | C  | Average SEO |
| 50-59  | D  | Below Average |
| <50    | F  | Poor SEO |

---

## 🛡️ Error Handling

The tool includes comprehensive error handling:

- **Network errors**: Timeout configuration, retry logic
- **Invalid URLs**: Automatic HTTPS prefixing
- **Parsing errors**: Graceful degradation
- **Missing elements**: Safe defaults

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

MIT License - see LICENSE file for details

---

## 🔮 Roadmap

- [ ] PDF report generation
- [ ] Lighthouse integration
- [ ] Backlink analysis
- [ ] Keyword rank tracking
- [ ] Historical data tracking
- [ ] Multi-language support
- [ ] WordPress plugin
- [ ] Browser extension

---

## 💡 Tips for Best SEO Score

1. **Title**: 50-60 characters with primary keyword
2. **Description**: 150-160 characters, compelling and keyword-rich
3. **H1**: One per page, descriptive and keyword-focused
4. **Content**: 300+ words minimum, 1000+ for blog posts
5. **Images**: Always use descriptive alt text
6. **Performance**: Aim for <2s load time
7. **Mobile**: Always use viewport meta tag
8. **HTTPS**: Essential for security and SEO
9. **Structured Data**: Adds rich snippets in search results
10. **Sitemap**: Helps search engines discover all pages

---

## 📞 Support

- **Issues**: https://github.com/KlementMultiverse/seo-analyzer-pro/issues
- **Email**: [Your Email]
- **Twitter**: [@YourHandle]

---

**Built with ❤️ for better SEO**

⭐ Star this repo if you find it useful!
