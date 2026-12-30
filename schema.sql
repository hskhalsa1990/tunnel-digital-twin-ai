CREATE TABLE ring (id INTEGER PRIMARY KEY, chainage_m REAL NOT NULL);
CREATE TABLE reading (
  id INTEGER PRIMARY KEY, ring_id INTEGER REFERENCES ring(id),
  taken_at TEXT NOT NULL, strain_ue REAL, vibration_mms REAL,
  temp_c REAL, humidity_pct REAL, settlement_mm REAL
);
CREATE VIEW ring_alert AS
  SELECT ring_id, MAX(strain_ue) AS peak FROM reading GROUP BY ring_id HAVING MAX(strain_ue) > 160;
