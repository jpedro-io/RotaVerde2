package br.edu.ifba.rotaverse.dev;

import br.edu.ifba.rotaverse.config.Config;
import br.edu.ifba.rotaverse.dao.Database;

import java.sql.Connection;
import java.sql.ResultSet;
import java.sql.Statement;

/** Teste de conexão com o banco (diagnóstico) */
public final class Diagnostico {

    private Diagnostico() { }

    public static void main(String[] args) {
        String url = Config.dbUrl();
        String usuario = Config.dbUser();
        String senha = Config.dbPassword();

        System.out.println("=== Diagnóstico do banco ===");
        System.out.println();
        System.out.println("  db.url  = " + (url.isBlank() ? "(vazio)" : url));
        System.out.println("  db.user = " + (usuario.isBlank() ? "(vazio)" : "'" + usuario + "'"));
        System.out.println("  senha   = " + mascarar(senha));

        // Origem de cada valor
        System.out.println();
        System.out.println("Origem dos valores (env > -D > application.properties):");
        System.out.println("  ROTAVERDE_DB_URL      = " + origem("ROTAVERDE_DB_URL"));
        System.out.println("  ROTAVERDE_DB_USER     = " + origem("ROTAVERDE_DB_USER"));
        System.out.println("  ROTAVERDE_DB_PASSWORD = " + origem("ROTAVERDE_DB_PASSWORD"));

        // Problemas comuns que dispensam tentar conectar
        boolean suspeita = false;
        System.out.println();
        System.out.println("Conferência:");
        suspeita |= aviso(url.isBlank() && usuario.isBlank(),
                "Nada configurado: o app abre em MODO DEMONSTRAÇÃO (H2).");
        suspeita |= aviso(url.startsWith("postgresql://"),
                "A URL começa com postgresql:// — falta o prefixo jdbc:");
        suspeita |= aviso(url.contains("://") && url.substring(url.indexOf("://") + 3).contains("@"),
                "A URL tem usuario:senha@ dentro dela — remova as credenciais da URL.");
        boolean usarNeon = !url.isBlank();
        suspeita |= aviso(usarNeon && senha.isBlank(),
                "A senha está VAZIA. Preencha ROTAVERDE_DB_PASSWORD.");
        suspeita |= aviso(usarNeon && ehPlaceholder(senha),
                "A senha ainda é o texto de exemplo ('" + senha + "'). Troque pela senha real do Neon.");
        suspeita |= aviso(usarNeon && !senha.isBlank() && senha.equals(usuario),
                "Senha igual ao usuário — provavelmente copiou a linha errada.");
        suspeita |= aviso(!senha.equals(senha.trim()) || !url.equals(url.trim()),
                "Há espaços no começo/fim de algum valor.");
        suspeita |= aviso(url.contains("channel_binding"),
                "A URL tem channel_binding=require — apague esse parâmetro.");
        if (!suspeita) {
            System.out.println("  nenhum problema óbvio no formato dos valores.");
        }

        // Teste real
        System.out.println();
        System.out.println("Testando a conexão...");
        long inicio = System.currentTimeMillis();
        try (Connection c = Database.getConnection()) {
            long ms = System.currentTimeMillis() - inicio;
            String versao = c.getMetaData().getDatabaseProductVersion();
            System.out.println("  [OK] conectado em " + ms + " ms");
            System.out.println("  servidor: " + c.getMetaData().getDatabaseProductName() + " " + versao);
            contar(c);
            System.out.println();
            System.out.println("=== Banco pronto para uso ===");
        } catch (Exception e) {
            System.out.println("  [FALHOU] " + e.getMessage());
            System.out.println();
            System.out.println("=== O que fazer ===");
            dicas(e == null ? "" : String.valueOf(e.getMessage()));
            System.exit(1);
        }
    }

    private static void contar(Connection c) {
        String[] tabelas = {"locadora", "usuario", "categoria_veiculo", "veiculo",
                            "reserva", "fila_espera", "contrato"};
        System.out.println("  tabelas:");
        for (String t : tabelas) {
            try (Statement st = c.createStatement();
                 ResultSet rs = st.executeQuery("select count(*) from " + t)) {
                rs.next();
                System.out.println("    " + t + " = " + rs.getInt(1));
            } catch (Exception e) {
                System.out.println("    " + t + " = AUSENTE (rode db/schema.sql e db/seed.sql)");
            }
        }
    }

    private static void dicas(String erro) {
        String e = erro == null ? "" : erro.toLowerCase();
        if (e.contains("password authentication failed")) {
            System.out.println("  A senha foi recusada pelo Neon. Em ordem de frequência:");
            System.out.println("   1) O valor em ROTAVERDE_DB_PASSWORD ainda é o exemplo do guia");
            System.out.println("      ('suaSenhaAqui'). Cole a senha real do projeto.");
            System.out.println("   2) A senha foi trocada depois (Reset password no Neon) — a antiga morre na hora.");
            System.out.println("      Neon > seu projeto > Connect > Reset password, e atualize o valor.");
            System.out.println("   3) Copiou a senha de OUTRO projeto/branch do Neon.");
            System.out.println("   4) Sobrou um espaço no fim do valor (Ctrl+V com quebra de linha).");
        } else if (e.contains("does not exist") || e.contains("não existe")) {
            System.out.println("  O usuário ou o banco não existe nesse host. Confira db.user e o nome");
            System.out.println("  do banco no fim da URL (/neondb).");
        } else if (e.contains("could not translate host") || e.contains("unknownhost")) {
            System.out.println("  O host do Neon não foi encontrado. Copie o host exato em Connect");
            System.out.println("  (formato ep-xxxx-pooler.sa-east-1.aws.neon.tech).");
        } else if (e.contains("connection refused") || e.contains("timeout")) {
            System.out.println("  Sem conexão com o host. Verifique internet/firewall e o sslmode=require.");
        } else if (e.contains("database") && e.contains("ssl")) {
            System.out.println("  Problema de SSL: mantenha ?sslmode=require no fim da URL.");
        } else {
            System.out.println("  Confira os três valores no painel Connect do Neon e tente de novo.");
        }
    }

    private static String mascarar(String senha) {
        if (senha.isBlank()) return "(vazia)";
        String miolo = "*".repeat(Math.min(senha.length(), 8));
        return "'" + miolo + "' (" + senha.length() + " caracteres)";
    }

    private static boolean ehPlaceholder(String senha) {
        String s = senha.toLowerCase();
        return s.equals("suasenhaaqui") || s.equals("suasenha")
                || s.equals("senha") || s.equals("sua_senha") || s.equals("password")
                || s.contains("your-password") || s.contains("[") || s.contains("coloque");
    }

    private static String origem(String variavel) {
        String env = System.getenv(variavel);
        if (env != null && !env.isBlank()) return "variável de ambiente (preenchida)";
        String sys = System.getProperty(variavel.toLowerCase().replace('_', '.'));
        if (sys != null && !sys.isBlank()) return "-D na linha de comando (preenchida)";
        return "application.properties (vazia)";
    }

    private static boolean aviso(boolean condicao, String mensagem) {
        if (condicao) {
            System.out.println("  [!] " + mensagem);
            return true;
        }
        return false;
    }
}
