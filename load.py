def load_data(conn, valid, invalid):
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INT PRIMARY KEY,
        title TEXT,
        price NUMERIC
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS data_quality_logs (
        id SERIAL PRIMARY KEY,
        product_id INT,
        issue TEXT
    )
    """)

    # Batch insert valid data
    cur.executemany("""
    INSERT INTO products (id, title, price)
    VALUES (%s, %s, %s)
    ON CONFLICT (id) DO NOTHING
    """, valid)

    # Batch insert invalid logs
    cur.executemany("""
    INSERT INTO data_quality_logs (product_id, issue)
    VALUES (%s, %s)
    """, invalid)

    conn.commit()
    cur.close()