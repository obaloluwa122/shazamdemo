
self.db_path = db_path
self._ensure_db()


def _ensure_db(self):
create = not Path(self.db_path).exists()
self.conn = sqlite3.connect(self.db_path)
self.cur = self.conn.cursor()
if create:
self._create_tables()


def _create_tables(self):
self.cur.execute('''
CREATE TABLE tracks (
track_id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL
)
''')
self.cur.execute('''
CREATE TABLE hashes (
hash TEXT NOT NULL,
track_id INTEGER NOT NULL,
time_offset INTEGER NOT NULL,
FOREIGN KEY(track_id) REFERENCES tracks(track_id)
)
''')
self.cur.execute('CREATE INDEX idx_hash ON hashes(hash)')
self.conn.commit()


def add_track(self, track_name: str, hashes: List[Tuple[int,int,int,int]]):
# Insert track
self.cur.execute('INSERT INTO tracks(name) VALUES(?)', (track_name,))
track_id = self.cur.lastrowid
# Insert hashes; hash key as string for sqlite simplicity
rows = [ (f"{h[0]}|{h[1]}|{h[2]}", track_id, h[3]) for h in hashes ]
self.cur.executemany('INSERT INTO hashes(hash, track_id, time_offset) VALUES(?,?,?)', rows)
self.conn.commit()
return track_id


def query_hash(self, hash_tuple: Tuple[int,int,int]) -> List[Tuple[int,int]]:
key = f"{hash_tuple[0]}|{hash_tuple[1]}|{hash_tuple[2]}"
self.cur.execute('SELECT track_id, time_offset FROM hashes WHERE hash=?', (key,))
return self.cur.fetchall()


def close(self):
self.conn.close()
