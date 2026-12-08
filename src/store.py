"""Synthetic reference warehouse. No external sources or patient data are loaded."""
from datetime import date, timedelta
from pathlib import Path
import sqlite3

METRICS = [
    ('resting_hr', 'Resting heart rate', 'beats/min', 'health', 'mean', 'One synthetic resting measurement per day.'),
    ('hrv_rmssd', 'HRV · RMSSD', 'ms', 'recovery', 'mean', 'Synthetic daily RMSSD; not interchangeable with other HRV methods.'),
    ('sleep_duration', 'Sleep duration', 'h', 'recovery', 'mean', 'One synthetic nightly duration, attributed to the wake date.'),
    ('run_distance', 'Running distance', 'km', 'performance', 'sum', 'One synthetic running session distance; non-overlapping sessions.'),
    ('soreness', 'Reported soreness', '0–10 score', 'recovery', 'mean', 'Illustrative self-report scale; not a validated clinical instrument.'),
    ('respiratory_rate', 'Resting respiratory rate', 'breaths/min', 'health', 'mean', 'One synthetic resting measurement per day.'),
]


def demo_connection():
    connection = sqlite3.connect(':memory:')
    connection.row_factory = sqlite3.Row
    connection.executescript(Path(__file__).with_name('schema.sql').read_text())
    connection.executemany('INSERT INTO dim_participant VALUES (?,?)', [('demo-a','Demo participant A'), ('demo-b','Demo participant B')])
    connection.executemany('INSERT INTO dim_source VALUES (?,?,?,?)', [
        ('wearable','Synthetic wearable','wearable','fixture-v1'),
        ('training','Synthetic training log','sport','fixture-v1'),
        ('journal','Synthetic journal','self_report','fixture-v1')])
    connection.executemany('INSERT INTO dim_body_system VALUES (?,?)', [
        ('cardiovascular','Cardiovascular'),('autonomic','Autonomic nervous system'),
        ('musculoskeletal','Musculoskeletal'),('respiratory','Respiratory'),('whole_body','Whole body')])
    connection.executemany('INSERT INTO dim_metric VALUES (?,?,?,?,?,?)', METRICS)
    connection.executemany('INSERT INTO bridge_metric_system VALUES (?,?)', [
        ('resting_hr','cardiovascular'),('hrv_rmssd','cardiovascular'),('hrv_rmssd','autonomic'),
        ('sleep_duration','whole_body'),('run_distance','musculoskeletal'),
        ('soreness','musculoskeletal'),('respiratory_rate','respiratory')])
    connection.executemany('INSERT INTO dim_context VALUES (?,?)', [('rest','At rest'),('sleep','Nightly sleep'),('run','Running session'),('checkin','Daily check-in')])
    for day in range(14):
        current = date(2026, 11, 1) + timedelta(days=day)
        day_id = current.isoformat()
        connection.execute('INSERT INTO dim_date VALUES (?,?,?,?)', (day_id,current.year,current.month,current.day))
        for participant, offset in [('demo-a',0),('demo-b',4)]:
            values = [('resting_hr',58+offset+day%4,'wearable','rest'),
                      ('hrv_rmssd',42+offset+day%7,'wearable','rest'),
                      ('sleep_duration',round(7+day%4/4,2),'wearable','sleep'),
                      ('soreness',2+day%3,'journal','checkin'),
                      ('respiratory_rate',14+day%2,'wearable','rest')]
            if day%2 == 0:
                values.append(('run_distance',5+day%3,'training','run'))
            for metric,value,source,context in values:
                record = f'{participant}-{day_id}-{metric}'
                connection.execute('INSERT INTO fact_observation VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                    (record,participant,day_id,source,metric,context,day_id+'T08:00:00Z',day_id+'T08:00:00Z',value,record,'synthetic'))
    connection.execute('INSERT INTO fact_document VALUES (?,?,?,?,?,?,?,?,?)',
        ('note-1','demo-a','2026-11-08','journal','training_note','Fictional training check-in',
         'Example context: participant reported a lighter training day. This is synthetic text, not medical advice.', 'demo participant','note-1'))
    connection.commit()
    return connection


def dimensions(db):
    return {key: [dict(row) for row in db.execute(f'SELECT * FROM {table} ORDER BY id')]
            for key,table in [('participants','dim_participant'),('sources','dim_source'),
                              ('systems','dim_body_system'),('metrics','dim_metric')]}


def report(db, filters):
    where = ['o.participant_id = ?']
    params = [filters['participant']]
    for key,column in [('source','o.source_id'),('metric','o.metric_id'),('domain','m.domain')]:
        if filters.get(key):
            where.append(column+' = ?')
            params.append(filters[key])
    if filters.get('system'):
        # EXISTS avoids multiplying facts when a metric maps to several systems.
        where.append('EXISTS (SELECT 1 FROM bridge_metric_system b WHERE b.metric_id=o.metric_id AND b.system_id=?)')
        params.append(filters['system'])
    for key,operator in [('start','>='),('end','<=')]:
        if filters.get(key):
            where.append(f'o.date_id {operator} ?')
            params.append(filters[key])
    rows = [dict(row) for row in db.execute('''SELECT o.*, m.label AS metric, m.unit, m.domain,
        m.aggregation, m.definition, s.label AS source, s.version AS source_version,
        c.label AS context FROM fact_observation o JOIN dim_metric m ON m.id=o.metric_id
        JOIN dim_source s ON s.id=o.source_id JOIN dim_context c ON c.id=o.context_id
        WHERE ''' + ' AND '.join(where) + ' ORDER BY o.date_id, o.metric_id', params)]
    groups = {}
    for row in rows:
        key = (row['metric_id'],row['source_id'])
        group = groups.setdefault(key, {'metric':row['metric'],'unit':row['unit'],
            'source':row['source'],'aggregation':row['aggregation'],'values':[], 'definition':row['definition']})
        group['values'].append(row['value'])
    summaries = []
    for group in groups.values():
        values = group.pop('values')
        group.update(count=len(values), value=round(sum(values)/(len(values) if group['aggregation']=='mean' else 1),2))
        summaries.append(group)
    return {'rows':rows, 'summaries':summaries, 'count':len(rows)}
