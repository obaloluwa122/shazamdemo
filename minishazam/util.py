
for track_id, offsets in matches.items():
best_offset_count = max(offsets.values())
scoreboard.append((track_id, best_offset_count))


if not scoreboard:
print("No match found.")
else:
scoreboard.sort(key=lambda x: x[1], reverse=True)
top = scoreboard[:args.top]
# Resolve track names
conn = db.conn
for track_id, score in top:
cur = conn.cursor()
cur.execute('SELECT name FROM tracks WHERE track_id=?', (track_id,))
name = cur.fetchone()[0]
print(f"Match: {name} (score={score})")
db.close()




def main(argv=None):
parser = argparse.ArgumentParser(prog='minishazam', description='Mini Shazam CLI')
sub = parser.add_subparsers(dest='cmd')


p_add = sub.add_parser('add', help='Add a track to the database')
p_add.add_argument('name')
p_add.add_argument('file')
p_add.add_argument('--db', default='minishazam_fingerprints.db')
p_add.add_argument('--no-preemphasis', action='store_true')
p_add.add_argument('--amp-min', type=int, default=-40)


p_match = sub.add_parser('match', help='Match a clip against the DB')
p_match.add_argument('file')
p_match.add_argument('--db', default='minishazam_fingerprints.db')
p_match.add_argument('--no-preemphasis', action='store_true')
p_match.add_argument('--amp-min', type=int, default=-40)
p_match.add_argument('--top', type=int, default=3)


args = parser.parse_args(argv)
if args.cmd == 'add':
add_command(args)
elif args.cmd == 'match':
match_command(args)
else:
parser.print_help()


if __name__ == '__main__':
main()
