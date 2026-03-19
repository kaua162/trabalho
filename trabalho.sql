-- Total gasto
SELECT SUM(valor_brl) FROM fato_transacao;
-- Gasto por categoria
SELECT c.nome_categoria, SUM(f.valor_brl)
FROM fato_transacao f
JOIN dim_categoria c ON f.id_categoria = c.id_categoria
GROUP BY c.nome_categoria
ORDER BY SUM(f.valor_brl) DESC;
-- Gasto por mês
SELECT d.ano, d.mes, SUM(f.valor_brl)
FROM fato_transacao f
JOIN dim_data d ON f.id_data = d.id_data
GROUP BY d.ano, d.mes
ORDER BY d.ano, d.mes;