"""Exemplo: busca hierárquica na TPU do CNJ com DuckDB."""
import duckdb

con = duckdb.connect()
print(con.sql("""
    SELECT codigo, nome, array_to_string(hierarquia, ' > ') AS trilha
    FROM read_json_auto('dados/assuntos.jsonl.gz')
    WHERE lower(nome) LIKE '%tribut%'
    LIMIT 10
""").fetchall())
