"""Flask application entry point for Placement Profile Enricher API."""


from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import io
import zipfile
import time
from app.validation import validate_excel
from app.excel.reader import read_excel_headers, read_excel_rows, read_original_dataframe
from app.excel.writer import write_enriched_excel
from app.enricher import enrich_rows
from app.log_utils import LogCollector
from app.summary import generate_summary, summary_to_json
from app.scoring import classify_tier

app = Flask(__name__)
CORS(app)


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok"})



@app.route('/enrich', methods=['POST'])
def enrich():
    """Enrich endpoint with advanced validation, scoring, caching, and summary."""
    start_time = time.time()
    validation_errors = []
    try:
        if 'excel' not in request.files:
            print("VALIDATION ERROR: No excel file provided in request")
            return jsonify({"status": "error", "validation_errors": ["No excel file provided in request"]}), 400
        file = request.files['excel']
        # Smart validation
        file.seek(0)
        validation_errors = validate_excel(file)
        if validation_errors:
            print("VALIDATION ERRORS:", validation_errors)
            return jsonify({"status": "error", "validation_errors": validation_errors}), 400
        file.seek(0)
        original_df = read_original_dataframe(file)
        file.seek(0)
        headers = read_excel_headers(file)
        file.seek(0)
        # For simplicity, use lower-case header mapping
        header_map = {h.strip().lower().replace(' ', ''): h for h in headers}
        normalized_rows = read_excel_rows(file, header_map)
        log_collector = LogCollector()
        enriched_data, cache_stats, tier_dist = enrich_rows(normalized_rows, log_collector)
        logs = log_collector.get_logs()
        enriched_file = write_enriched_excel(original_df, enriched_data, logs)
        duration_sec = round((time.time() - start_time), 2)
        # Enhanced summary
        summary = {
            "total_students": len(normalized_rows),
            "processing_time_seconds": duration_sec,
            "platform_success_rate": {},
            "tier_distribution": tier_dist,
            "cache_stats": cache_stats,
            "validation_errors": validation_errors
        }
        # Platform success rates
        for platform in ["leetcode", "codeforces", "github"]:
            total = sum(1 for l in logs if l['platform'].lower() == platform)
            success = sum(1 for l in logs if l['platform'].lower() == platform and l['status'] == 'SUCCESS')
            summary["platform_success_rate"][platform] = round(success / total, 2) if total else 0.0
        import json
        summary_json = json.dumps(summary, indent=2)
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            zip_file.writestr('enriched.xlsx', enriched_file.getvalue())
            zip_file.writestr('summary.json', summary_json)
        zip_buffer.seek(0)
        return send_file(
            zip_buffer,
            mimetype='application/zip',
            as_attachment=True,
            download_name='enriched_result.zip'
        )
    except Exception as e:
        print("ENRICH ERROR:", e)
        return jsonify({"status": "error", "validation_errors": validation_errors + [str(e)]}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
