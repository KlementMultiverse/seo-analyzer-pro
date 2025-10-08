"""
Flask API for SEO Analyzer Pro
RESTful API to analyze website SEO
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from seo_analyzer import SEOAnalyzer
import logging

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.route('/', methods=['GET'])
def index():
    """API information endpoint"""
    return jsonify({
        'name': 'SEO Analyzer Pro API',
        'version': '1.0.0',
        'endpoints': {
            '/analyze': 'POST - Analyze a website URL',
            '/health': 'GET - Health check'
        }
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'})


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze a website URL

    Request body:
    {
        "url": "https://example.com",
        "timeout": 30  # optional
    }

    Returns:
        Complete SEO analysis as JSON
    """
    data = request.get_json()

    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400

    url = data['url']
    timeout = data.get('timeout', 30)

    # Validate URL
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    try:
        logger.info(f"Analyzing URL: {url}")
        analyzer = SEOAnalyzer(url, timeout=timeout)
        results = analyzer.analyze()

        if 'error' in results:
            return jsonify(results), 500

        return jsonify(results)

    except Exception as e:
        logger.error(f"Error analyzing {url}: {str(e)}")
        return jsonify({
            'error': 'Analysis failed',
            'message': str(e)
        }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
