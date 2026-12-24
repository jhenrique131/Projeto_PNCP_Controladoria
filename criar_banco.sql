-- =============================================================================
-- criar_banco.sql  |  Modelo dimensional PNCP - Controladoria
-- Banco: pncp_controladoria (PostgreSQL 13+)
--
-- ETAPA 1 (fora deste script, conectado ao banco "postgres"):
--     CREATE DATABASE pncp_controladoria ENCODING 'UTF8';
--   ou no terminal:  psql -U postgres -c "CREATE DATABASE pncp_controladoria ENCODING 'UTF8'"
--
-- ETAPA 2 (este arquivo, conectado ao pncp_controladoria):
--     psql -U postgres -d pncp_controladoria -f criar_banco.sql
--
-- ATENCAO: o bloco DROP abaixo recria o modelo do zero (apaga dados existentes).
-- =============================================================================

DROP TABLE IF EXISTS fato_item_contratado CASCADE;
DROP TABLE IF EXISTS dim_orgao CASCADE;
DROP TABLE IF EXISTS dim_fornecedor CASCADE;
DROP TABLE IF EXISTS dim_modalidade CASCADE;
DROP TABLE IF EXISTS dim_localidade CASCADE;
