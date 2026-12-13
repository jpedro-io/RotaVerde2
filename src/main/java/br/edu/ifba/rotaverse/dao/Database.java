package br.edu.ifba.rotaverse.dao;

import br.edu.ifba.rotaverse.config.Config;

import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.List;

/** Conexão única com o banco (Neon ou demonstração) */
public final class Database {

    private static final String DEMO_URL =
            "jdbc:h2:mem:rotaverde;MODE=PostgreSQL;DATABASE_TO_LOWER=TRUE;DB_CLOSE_DELAY=-1";

    private static Connection conexaoDemonstracao;
    private static Boolean modoDemo;

    private Database() { }

    public static synchronized boolean isDemo() {
        if (modoDemo == null) {
            modoDemo = !Config.temBancoConfigurado();
            if (modoDemo) {
                iniciarDemostracao();
            }
        }
        return modoDemo;
    }

    public static String descricaoBanco() {
        if (isDemo()) {
            return "Modo demonstração · banco H2 em memória";
        }
        String url = Config.dbUrl();
        int barra = url.indexOf("//");
        String host = url;
        if (barra >= 0) {
            host = url.substring(barra + 2);
            int barraFinal = host.indexOf('/');
            if (barraFinal > 0) host = host.substring(0, barraFinal);
        }
        return "Neon PostgreSQL · " + host;
    }

    public static synchronized Connection getConnection() throws SQLException {
        if (isDemo()) {
            if (conexaoDemonstracao == null || conexaoDemonstracao.isClosed()) {
                conexaoDemonstracao = DriverManager.getConnection(DEMO_URL, "sa", "");
            }
            return conexaoDemonstracao;
        }
        return DriverManager.getConnection(Config.dbUrl(), Config.dbUser(), Config.dbPassword());
    }

    private static void iniciarDemostracao() {
        try {
            Class.forName("org.h2.Driver");
            conexaoDemonstracao = DriverManager.getConnection(DEMO_URL, "sa", "");
            executarScript("/db/schema.sql");
            executarScript("/db/seed.sql");
            reiniciarIdentidadesH2();
            System.out.println("[banco] Modo demonstração pronto (H2 em memória).");
        } catch (Exception e) {
            throw new IllegalStateException("Falha ao iniciar o banco de demonstração", e);
        }
    }

    private static void reiniciarIdentidadesH2() throws SQLException {
        String[] tabelas = {"locadora", "usuario", "categoria_veiculo", "veiculo",
                            "reserva", "fila_espera", "contrato"};
        try (Statement st = conexaoDemonstracao.createStatement()) {
            for (String t : tabelas) {
                long proximo = 1;
                try (ResultSet rs = st.executeQuery("SELECT COALESCE(MAX(id),0)+1 FROM " + t)) {
                    if (rs.next()) proximo = rs.getLong(1);
                }
                st.execute("ALTER TABLE " + t + " ALTER COLUMN id RESTART WITH " + proximo);
            }
        }
    }

    public static void executarScript(String caminho) throws SQLException {
        for (String sql : lerInstrucoes(caminho)) {
            try (Statement st = conexaoDemonstracao.createStatement()) {
                st.execute(sql);
            } catch (SQLException e) {
                throw new SQLException("Erro em " + caminho + ":\n" + sql + "\n" + e.getMessage(), e);
            }
        }
    }

    private static List<String> lerInstrucoes(String caminho) {
        List<String> instrucoes = new ArrayList<>();
        try (InputStream in = Database.class.getResourceAsStream(caminho)) {
            if (in == null) throw new IllegalStateException("Script não encontrado: " + caminho);
            BufferedReader leitor = new BufferedReader(new InputStreamReader(in, StandardCharsets.UTF_8));
            StringBuilder atual = new StringBuilder();
            String linha;
            while ((linha = leitor.readLine()) != null) {
                String semEspacos = linha.trim();
                if (semEspacos.startsWith("--") || semEspacos.isEmpty()) continue;
                // Comandos exclusivos do PostgreSQL, ignorados no H2
                if (semEspacos.toUpperCase().startsWith("SELECT SETVAL")) continue;
                atual.append(linha).append('\n');
                if (semEspacos.endsWith(";")) {
                    String sql = atual.toString().trim();
                    instrucoes.add(sql.substring(0, sql.length() - 1));
                    atual.setLength(0);
                }
            }
            if (!atual.toString().isBlank()) instrucoes.add(atual.toString().trim());
        } catch (Exception e) {
            throw new IllegalStateException("Falha ao ler " + caminho, e);
        }
        return instrucoes;
    }

    public static String testarConexao() {
        try (Connection c = getConnection(); Statement st = c.createStatement()) {
            st.execute("SELECT 1");
            return null;
        } catch (Exception e) {
            return e.getMessage();
        }
    }
}
