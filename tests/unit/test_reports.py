import csv
import io
import sqlite3
import unittest
from src.server import create_app
from src.store import demo_connection, report

class ReportTests(unittest.TestCase):
    def setUp(self):
        self.db = demo_connection()
        self.client = create_app().test_client()
    def tearDown(self):
        self.db.close()
    def test_participant_isolation(self):
        rows=report(self.db, {'participant':'demo-a'})['rows']
        self.assertEqual(len(rows),77)
        self.assertEqual({r['participant_id'] for r in rows},{'demo-a'})
    def test_body_system_mapping_does_not_duplicate_facts(self):
        result=report(self.db, {'participant':'demo-a','system':'cardiovascular'})
        self.assertEqual(result['count'],28)
        self.assertEqual({r['metric_id'] for r in result['rows']},{'resting_hr','hrv_rmssd'})
    def test_aggregation_and_units(self):
        result=report(self.db, {'participant':'demo-a','metric':'run_distance'})
        self.assertEqual(result['summaries'][0]['value'],41)
        self.assertEqual(result['summaries'][0]['unit'],'km')
        result=report(self.db, {'participant':'demo-a','metric':'sleep_duration'})
        self.assertEqual(result['summaries'][0]['aggregation'],'mean')
    def test_dates_and_empty_slice(self):
        self.assertEqual(report(self.db,{'participant':'demo-a','start':'2026-11-01','end':'2026-11-01'})['count'],6)
        self.assertEqual(report(self.db,{'participant':'demo-a','start':'2030-01-01'})['count'],0)
    def test_rejects_invalid_filters(self):
        for query in ('participant=unknown','domain=unknown','start=bad','start=2026-12-01&end=2026-11-01',"metric=' OR 1=1 --"):
            self.assertEqual(self.client.get('/?'+query).status_code,400)
    def test_fragment_and_full_page(self):
        self.assertIn(b'<!doctype html>',self.client.get('/').data)
        fragment=self.client.get('/?domain=recovery',headers={'HX-Request':'true'})
        self.assertNotIn(b'<!doctype html>',fragment.data)
        self.assertIn(b'42 observations',fragment.data)
    def test_export_matches_filtered_report(self):
        response=self.client.get('/export.csv?participant=demo-b&metric=hrv_rmssd')
        rows=list(csv.DictReader(io.StringIO(response.data.decode())))
        self.assertEqual(len(rows),14)
        self.assertEqual({r['participant_id'] for r in rows},{'demo-b'})
        self.assertTrue(all(r['source_record_id'] for r in rows))
    def test_duplicate_source_record_is_rejected(self):
        row=self.db.execute('SELECT * FROM fact_observation LIMIT 1').fetchone()
        values=list(row); values[0]='different-id'
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute('INSERT INTO fact_observation VALUES (?,?,?,?,?,?,?,?,?,?,?)',values)
    def test_notes_are_participant_specific(self):
        self.assertIn(b'Fictional training',self.client.get('/context?participant=demo-a').data)
        self.assertNotIn(b'Fictional training',self.client.get('/context?participant=demo-b').data)

if __name__=='__main__': unittest.main()
