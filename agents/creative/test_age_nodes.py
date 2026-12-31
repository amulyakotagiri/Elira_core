from creative_memory.postgres.postgres_graph import PostgresGraphStore

g = PostgresGraphStore()

print("Graph:", g.graph_name)
print("Graph exists:", g.graph_exists())

query = """
SELECT *
FROM cypher('elira_memory_graph', $$
    MATCH (m:Memory)
    RETURN m
$$) AS (m agtype);
"""

conn = g._connect()
cur = conn.cursor()

cur.execute(query)
rows = cur.fetchall()

print("AGE MEMORY NODES:", len(rows))

for row in rows:
    print("-", row)

cur.close()
conn.close()

print("=== AGE NODE CHECK COMPLETE ===")
