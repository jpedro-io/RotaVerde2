#!/usr/bin/env python3
"""Gera db/seed.sql — dados de demonstração do RotaVerde.

Datas são relativas a CURRENT_DATE e escritas na forma portável
`(CURRENT_DATE + N) + TIME 'HH:MM'`, que funciona igual no PostgreSQL (Neon)
e no H2 usado no modo demonstração.
"""
import random, datetime as dt

random.seed(11)
L = []
add = L.append


def ts(dias, hora="10:00"):
    """Expressão SQL de timestamp relativo a hoje: ts(-1, '16:00')."""
    if dias == 0:
        base = "CURRENT_DATE"
    elif dias > 0:
        base = f"(CURRENT_DATE + {dias})"
    else:
        base = f"(CURRENT_DATE - {abs(dias)})"
    return f"{base} + TIME '{hora}'"


add("""-- =====================================================================
-- RotaVerde · Dados de demonstração
-- Execute DEPOIS de schema.sql (SQL Editor do Neon ou modo demonstração).
-- Todas as datas são relativas a CURRENT_DATE.
-- =====================================================================
""")

add("-- Locadora ------------------------------------------------------------")
add("""INSERT INTO locadora (cnpj, nome, endereco, telefone) VALUES
 ('12.345.678/0001-90', 'RotaVerde Locadora', 'Av. Lauro de Freitas, 210 — Vitória da Conquista/BA', '(77) 3424-1100');
""")

add("-- Categorias com tarifa base ------------------------------------------")
add("""INSERT INTO categoria_veiculo (id, locadora_id, nome, tarifa_base) VALUES
 (1, 1, 'Econômico',  89.00),
 (2, 1, 'Sedan',     139.00),
 (3, 1, 'SUV',       189.00),
 (4, 1, 'Picape',    159.00),
 (5, 1, 'Executivo', 329.00);
""")

add("-- Usuários (senha de demonstração: 123456) ----------------------------")
add("""INSERT INTO usuario (id, locadora_id, nome, documento, telefone, email, senha, perfil, criado_em) VALUES
 (1, 1, 'Marina Duarte',     '482.101.733-10', '(77) 99110-2211', 'marina.duarte@email.com',  '123456', 'CLIENTE',   DATE '2023-03-14'),
 (2, 1, 'Carlos Menezes',    '931.552.118-04', '(77) 99220-3311', 'carlos.menezes@email.com', '123456', 'CLIENTE',   DATE '2024-02-02'),
 (3, 1, 'Rita Souza',        '774.203.559-22', '(77) 99330-4411', 'rita.souza@email.com',     '123456', 'CLIENTE',   DATE '2024-05-19'),
 (4, 1, 'Ana Peixoto',       '118.774.902-31', '(77) 99440-5511', 'ana.peixoto@email.com',    '123456', 'CLIENTE',   DATE '2025-01-08'),
 (5, 1, 'João Pedrosa',      '605.910.337-58', '(77) 99550-6611', 'joao.pedrosa@email.com',   '123456', 'CLIENTE',   DATE '2025-02-17'),
 (6, 1, 'Bruno Tavares',     '220.887.401-77', '(77) 99660-7711', 'bruno.tavares@email.com',  '123456', 'CLIENTE',   DATE '2025-06-30'),
 (7, 1, 'João Pedrosa',      '712.334.908-45', '(77) 98660-4422', 'atendente@rotaverse.com',  '123456', 'ATENDENTE', DATE '2024-01-10'),
 (8, 1, 'Gabriela Ferreira', '330.441.220-19', '(77) 99770-8811', 'gestao@rotaverse.com',     '123456', 'GESTAO',    DATE '2023-01-05');
""")

add("-- Frota ---------------------------------------------------------------")
add("""INSERT INTO veiculo (id, locadora_id, categoria_id, placa, modelo, ano, valor_diaria, status, precisa_manutencao, cambio, lugares, quilometragem, imagem) VALUES
 (1,  1, 1, 'RQV-4A87', 'HB20 Sense',           2026,  89.00, 'DISPONIVEL', FALSE, 'MANUAL',     5,  18420, 'hb20'),
 (2,  1, 2, 'FTZ-2B91', 'Corolla Altis',        2025, 139.00, 'ALUGADO',    FALSE, 'AUTOMATICO', 5,  48190, 'corolla'),
 (3,  1, 3, 'PLC-5D22', 'Compass Longitude',    2024, 189.00, 'ALUGADO',    FALSE, 'AUTOMATICO', 5,  31640, 'compass'),
 (4,  1, 5, 'BRU-3F70', 'Sedan Executivo 530i', 2025, 329.00, 'DISPONIVEL', FALSE, 'AUTOMATICO', 5,  12980, 'sedan'),
 (5,  1, 4, 'JMP-8E46', 'Toro Freedom',         2024, 159.00, 'MANUTENCAO', TRUE,  'MANUAL',     5,  52730, 'picape'),
 (6,  1, 1, 'QDA-1C33', 'HB20 Sense',           2025,  89.00, 'DISPONIVEL', FALSE, 'MANUAL',     5,  26510, 'hb20_b'),
 (7,  1, 2, 'VTR-7K21', 'Corolla Altis',        2026, 139.00, 'DISPONIVEL', FALSE, 'AUTOMATICO', 5,   7320, 'corolla'),
 (8,  1, 3, 'QSD-9T44', 'Compass Longitude',    2025, 189.00, 'DISPONIVEL', FALSE, 'AUTOMATICO', 5,  15870, 'compass'),
 (9,  1, 4, 'MBT-2H18', 'Toro Freedom',         2025, 159.00, 'DISPONIVEL', FALSE, 'MANUAL',     5,  22140, 'picape'),
 (10, 1, 1, 'ZKP-6L02', 'HB20 Sense',           2024,  89.00, 'DISPONIVEL', FALSE, 'MANUAL',     5,  39880, 'hb20'),
 (11, 1, 2, 'NXC-4R76', 'Corolla Altis',        2024, 139.00, 'ALUGADO',    FALSE, 'AUTOMATICO', 5,  44320, 'corolla'),
 (12, 1, 3, 'LDS-7V59', 'Compass Longitude',    2023, 189.00, 'ALUGADO',    FALSE, 'AUTOMATICO', 5,  58210, 'compass'),
 (13, 1, 5, 'KGT-5M31', 'Sedan Executivo 530i', 2024, 329.00, 'DISPONIVEL', FALSE, 'AUTOMATICO', 5,  27410, 'sedan'),
 (14, 1, 1, 'PHB-3A18', 'HB20 Sense',           2026,  89.00, 'DISPONIVEL', FALSE, 'AUTOMATICO', 5,   3120, 'hb20_b'),
 (15, 1, 4, 'TRL-9C40', 'Toro Freedom',         2026, 159.00, 'DISPONIVEL', FALSE, 'AUTOMATICO', 5,   2410, 'picape');
""")

# ---------------------------------------------------------------- reservas ativas
add("-- Reservas ativas (confirmadas) ----------------------------------------")
add("-- R-1042 · Marina · SUV específico (Compass PLC-5D22) · retirada amanhã 10h")
add("INSERT INTO reserva (id, locadora_id, cliente_id, veiculo_id, categoria_id, inicio, fim, status, ordem_solicitacao) VALUES")
add(f""" (1, 1, 1, 3, 3, {ts(1, '10:00')}, {ts(5, '10:00')}, 'CONFIRMADA', {ts(-2, '09:12')}),
 (2, 1, 5, 6, 1, {ts(0, '11:00')}, {ts(3, '11:00')}, 'CONFIRMADA', {ts(-1, '14:40')}),
 (3, 1, 3, 11, 2, {ts(0, '14:00')}, {ts(2, '14:00')}, 'CONFIRMADA', {ts(-1, '15:02')}),
 (4, 1, 2, 2, 2, {ts(-1, '16:00')}, {ts(0, '16:00')}, 'CONFIRMADA', {ts(-3, '10:20')}),
 (5, 1, 6, 12, 3, {ts(-3, '08:00')}, {ts(0, '18:00')}, 'CONFIRMADA', {ts(-5, '09:00')});""")

add("""
-- Fila FIFO de SUV (4 solicitações sem veículo no período pedido) ------
-- período pedido: daqui a 6 dias — os SUV estão ocupados por reservas confirmadas
""")
add("INSERT INTO reserva (id, locadora_id, cliente_id, veiculo_id, categoria_id, inicio, fim, status, ordem_solicitacao) VALUES")
add(f""" (6, 1, 4, NULL, 3, {ts(6, '10:00')}, {ts(9, '10:00')}, 'ESPERA', {ts(-2, '09:12')}),
 (7, 1, 1, NULL, 3, {ts(6, '10:00')}, {ts(9, '10:00')}, 'ESPERA', {ts(-1, '14:40')}),
 (8, 1, 5, NULL, 3, {ts(6, '10:00')}, {ts(9, '10:00')}, 'ESPERA', {ts(-1, '15:02')}),
 (9, 1, 3, NULL, 3, {ts(6, '10:00')}, {ts(9, '10:00')}, 'ESPERA', {ts(-1, '16:25')});""")

add("""
INSERT INTO fila_espera (id, categoria_id, reserva_id, ordem, entrou_em) VALUES
 (1, 3, 6, 1, CURRENT_TIMESTAMP - INTERVAL '2' DAY),
 (2, 3, 7, 2, CURRENT_TIMESTAMP - INTERVAL '1' DAY),
 (3, 3, 8, 3, CURRENT_TIMESTAMP - INTERVAL '5' HOUR),
 (4, 3, 9, 4, CURRENT_TIMESTAMP - INTERVAL '2' HOUR);
""")

add("-- Reservas que mantêm os SUV ocupados no período da fila --------------")
add("INSERT INTO reserva (id, locadora_id, cliente_id, veiculo_id, categoria_id, inicio, fim, status, ordem_solicitacao) VALUES")
add(f""" (10, 1, 2, 8, 3, {ts(6, '08:00')}, {ts(9, '18:00')}, 'CONFIRMADA', {ts(-4, '11:00')}),
 (11, 1, 6, 12, 3, {ts(6, '08:00')}, {ts(9, '18:00')}, 'CONFIRMADA', {ts(-4, '11:30')}),""")
add(f""" (12, 1, 6, 10, 1, {ts(10, '10:00')}, {ts(12, '10:00')}, 'CONFIRMADA', {ts(-1, '08:00')});""")

# ---------------------------------------------------------------- contratos ativos
add("""
-- Contratos em andamento (retirada feita, devolução pendente) ----------
""")
add("INSERT INTO reserva (id, locadora_id, cliente_id, veiculo_id, categoria_id, inicio, fim, status, ordem_solicitacao) VALUES")
add(f" (91, 1, 4, 3, 3, {ts(-2, '09:00')}, {ts(2, '09:00')}, 'CONFIRMADA', {ts(-3, '15:00')});\n")
add("INSERT INTO contrato (id, reserva_id, cliente_id, veiculo_id, momento_retirada, momento_devolucao, tarifa_diaria, valor_total, avaria, checklist_saida) VALUES")
add(f""" (1, 4, 2, 2,  {ts(-1, '16:00')}, NULL, 139.00, NULL, FALSE,
  'CNH conferida; contrato assinado; combustível 100%; vistoria de saída sem avarias; fotos anexadas'),
 (2, 5, 6, 12, {ts(-3, '08:00')}, NULL, 189.00, NULL, FALSE,
  'CNH conferida; contrato assinado; combustível 100%; vistoria de saída sem avarias; fotos anexadas'),
 (3, 91, 4, 3, {ts(-2, '09:00')}, NULL, 189.00, NULL, FALSE,
  'CNH conferida; contrato assinado; combustível 100%; vistoria de saída sem avarias; fotos anexadas');""")

# ---------------------------------------------------------------- histórico
veh = [
    (1, 1, 'HB20 Sense', 89.0, 14), (2, 2, 'Corolla Altis', 139.0, 12),
    (3, 3, 'Compass Longitude', 189.0, 10), (4, 5, 'Sedan Executivo 530i', 329.0, 5),
    (5, 4, 'Toro Freedom', 159.0, 7), (6, 1, 'HB20 Sense', 89.0, 11),
    (7, 2, 'Corolla Altis', 139.0, 9), (8, 3, 'Compass Longitude', 189.0, 8),
    (9, 4, 'Toro Freedom', 159.0, 6), (10, 1, 'HB20 Sense', 89.0, 9),
    (11, 2, 'Corolla Altis', 139.0, 8), (12, 3, 'Compass Longitude', 189.0, 7),
    (13, 5, 'Sedan Executivo 530i', 329.0, 4), (14, 1, 'HB20 Sense', 89.0, 6),
    (15, 4, 'Toro Freedom', 159.0, 5),
]
clientes = [1, 2, 3, 4, 5, 6]
rows = []
hoje = dt.date.today()
for vid, cat, modelo, tarifa, n in veh:
    for _ in range(n):
        dias = random.choice([2, 2, 3, 3, 4, 5])
        # 55% dos contratos no mês corrente (alimenta receita do mês no painel G1)
        if random.random() < 0.55:
            dias_atras = random.randint(3, min(26, max(4, hoje.day)))
        else:
            dias_atras = random.randint(30, 330)
        ini = hoje - dt.timedelta(days=dias_atras)
        fim = ini + dt.timedelta(days=dias)
        total = round(dias * tarifa + (44.0 if tarifa > 100 else 0), 2)
        cli = random.choice([1, 1, 2, 3, 4, 5, 6])
        rows.append((vid, cli, cat, ini, fim, tarifa, total))
rows.sort(key=lambda r: r[3])

add(f"""
-- Histórico de contratos finalizados ({len(rows)} registros) --------------
-- Cada contrato histórico referencia a reserva finalizada que o originou.
""")
res_vals, ct_vals = [], []
rid, cid = 1000, 1000
for vid, cli, cat, ini, fim, tarifa, total in rows:
    res_vals.append(f" ({rid}, 1, {cli}, {vid}, {cat}, TIMESTAMP '{ini} 10:00:00', "
                    f"TIMESTAMP '{fim} 10:00:00', 'FINALIZADA', TIMESTAMP '{ini} 09:00:00')")
    ct_vals.append(f" ({cid}, {rid}, {cli}, {vid}, TIMESTAMP '{ini} 10:00:00', "
                   f"TIMESTAMP '{fim} 10:00:00', {tarifa:.2f}, {total:.2f}, FALSE, 0.00, "
                   f"'Checklist padrão de saída')")
    rid += 1
    cid += 1

add("INSERT INTO reserva (id, locadora_id, cliente_id, veiculo_id, categoria_id, inicio, fim, status, ordem_solicitacao) VALUES")
add(",\n".join(res_vals) + ";\n")
add("INSERT INTO contrato (id, reserva_id, cliente_id, veiculo_id, momento_retirada, momento_devolucao, tarifa_diaria, valor_total, avaria, franquia_avaria, checklist_saida) VALUES")
add(",\n".join(ct_vals) + ";\n")

# ---------------------------------------------------------------- avaria + Marina
add("-- Contrato com avaria (aparece em G2 e na tela de devolução) ---------")
add("INSERT INTO reserva (id, locadora_id, cliente_id, veiculo_id, categoria_id, inicio, fim, status, ordem_solicitacao) VALUES")
add(f" (92, 1, 6, 5, 4, {ts(-9, '09:00')}, {ts(-5, '17:00')}, 'FINALIZADA', {ts(-12, '10:00')});\n")
add("INSERT INTO contrato (id, reserva_id, cliente_id, veiculo_id, momento_retirada, momento_devolucao, tarifa_diaria, valor_total, avaria, franquia_avaria, checklist_saida) VALUES")
add(f" (92, 92, 6, 5, {ts(-9, '09:00')}, {ts(-5, '17:00')}, 159.00, 986.00, TRUE, 350.00,\n"
    "  'Risco profundo na porta direita D — veículo enviado para manutenção');\n")

marina = [(2, 2, 4, 75), (1, 1, 3, 140), (5, 4, 4, 190)]
marina_res, marina_ct = [], []
tarifas = {1: 89.0, 2: 139.0, 3: 189.0, 4: 159.0, 5: 329.0}
for vid, cat, dias, atras in marina:
    ini = hoje - dt.timedelta(days=atras)
    fim = ini + dt.timedelta(days=dias)
    total = round(dias * tarifas[cat] + (44.0 if tarifas[cat] > 100 else 0), 2)
    rid = 2000 + len(marina_res)
    marina_res.append(f" ({rid}, 1, 1, {vid}, {cat}, TIMESTAMP '{ini} 10:00:00', "
                      f"TIMESTAMP '{fim} 10:00:00', 'FINALIZADA', TIMESTAMP '{ini} 09:00:00')")
    marina_ct.append(f" ({rid}, {rid}, 1, {vid}, TIMESTAMP '{ini} 10:00:00', "
                     f"TIMESTAMP '{fim} 10:00:00', {tarifas[cat]:.2f}, {total:.2f}, FALSE, 0.00, "
                     f"'Checklist padrão de saída')")

add("-- Histórico próprio da Marina (base da tela C9) -----------------------")
add("INSERT INTO reserva (id, locadora_id, cliente_id, veiculo_id, categoria_id, inicio, fim, status, ordem_solicitacao) VALUES")
add(",\n".join(marina_res) + ";\n")
add("INSERT INTO contrato (id, reserva_id, cliente_id, veiculo_id, momento_retirada, momento_devolucao, tarifa_diaria, valor_total, avaria, franquia_avaria, checklist_saida) VALUES")
add(",\n".join(marina_ct) + ";\n")

add("""
-- Ajuste das sequências (exclusivo do PostgreSQL/Neon) -----------------
SELECT setval(pg_get_serial_sequence('locadora','id'),          (SELECT MAX(id) FROM locadora));
SELECT setval(pg_get_serial_sequence('categoria_veiculo','id'), (SELECT MAX(id) FROM categoria_veiculo));
SELECT setval(pg_get_serial_sequence('usuario','id'),           (SELECT MAX(id) FROM usuario));
SELECT setval(pg_get_serial_sequence('veiculo','id'),           (SELECT MAX(id) FROM veiculo));
SELECT setval(pg_get_serial_sequence('reserva','id'),           (SELECT MAX(id) FROM reserva));
SELECT setval(pg_get_serial_sequence('fila_espera','id'),       (SELECT MAX(id) FROM fila_espera));
SELECT setval(pg_get_serial_sequence('contrato','id'),          (SELECT MAX(id) FROM contrato));
""")

open('db/seed.sql', 'w').write("\n".join(L))
print("db/seed.sql gerado —", len(rows) + 4, "contratos de histórico")
