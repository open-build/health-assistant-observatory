"""Local synthetic-data Observatory. Start through ops/startup.sh."""
import argparse
import csv
from datetime import date
from io import StringIO
from urllib.parse import urlencode
from flask import Flask, Response, g, jsonify, render_template, request
try:
    from .phone import pull
    from .store import demo_connection, dimensions, report
except ImportError:
    from phone import pull
    from store import demo_connection, dimensions, report


def create_app():
    app = Flask(__name__)

    def database():
        if 'db' not in g:
            g.db = demo_connection()
        return g.db

    @app.teardown_appcontext
    def close_database(_error):
        if 'db' in g:
            g.db.close()

    def selection():
        filters = {key: request.args.get(key, '') for key in
                   ('participant','source','metric','domain','system','start','end')}
        filters['participant'] = filters['participant'] or 'demo-a'
        dims = dimensions(database())
        for key,dimension in [('participant','participants'),('source','sources'),('metric','metrics'),('system','systems')]:
            if filters[key] and filters[key] not in {row['id'] for row in dims[dimension]}:
                raise ValueError(f'Unknown {key}.')
        if filters['domain'] not in ('','health','performance','recovery'):
            raise ValueError('Unknown domain.')
        for key in ('start','end'):
            if filters[key]:
                date.fromisoformat(filters[key])
        if filters['start'] and filters['end'] and filters['start'] > filters['end']:
            raise ValueError('Start date must be on or before end date.')
        return filters, dims

    @app.errorhandler(ValueError)
    def invalid_filter(error):
        return render_template('error.html', message=str(error)), 400

    @app.after_request
    def response_headers(response):
        response.headers['Cache-Control'] = 'no-store'
        response.headers['Vary'] = 'HX-Request'
        return response

    @app.post('/api/iphone')
    def iphone():
        from cryptography.exceptions import InvalidTag
        if (request.remote_addr != '127.0.0.1' or request.host.split(':')[0] != '127.0.0.1'
                or request.origin != 'http://' + request.host or request.mimetype != 'text/plain'
                or not 1 <= (request.content_length or 0) <= 128):
            return '', 403
        try:
            return jsonify(pull(request.get_data(as_text=True)))
        except (OSError, ValueError, KeyError, TypeError, InvalidTag):
            return jsonify(error='Check the code, Wi-Fi and sharing session.'), 400

    @app.get('/healthz')
    def health():
        return jsonify(status='ok', mode='synthetic-demo')

    @app.get('/')
    def home():
        filters, dims = selection()
        result = report(database(), filters)
        template = 'report.html' if request.headers.get('HX-Request') == 'true' else 'index.html'
        return render_template(template, filters=filters, dims=dims, result=result,
                               query=urlencode(filters))

    @app.get('/api/observations')
    def observations():
        filters, _ = selection()
        return jsonify(mode='synthetic-demo', filters=filters, **report(database(), filters))

    @app.get('/export.csv')
    def export():
        filters, _ = selection()
        rows = report(database(), filters)['rows']
        output = StringIO()
        fields = ['participant_id','started_at','ended_at','metric_id','value','unit',
                  'source_id','source_version','source_record_id','context','quality']
        writer = csv.DictWriter(output, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)
        return Response(output.getvalue(), mimetype='text/csv',
                        headers={'Content-Disposition':'attachment; filename=observatory-synthetic.csv'})

    @app.get('/context')
    def context():
        filters, _ = selection()
        notes = [dict(row) for row in database().execute(
            'SELECT * FROM fact_document WHERE participant_id=? ORDER BY date_id DESC',
            (filters['participant'],))]
        return render_template('context.html', notes=notes)

    return app


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, default=8000)
    parser.add_argument('--host', default='127.0.0.1')
    args = parser.parse_args()
    from waitress import serve
    serve(create_app(), host=args.host, port=args.port)
