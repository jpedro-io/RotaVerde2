package br.edu.ifba.rotaverse.model;

/** Usuário autenticado */
public class Usuario {
    private Long id;
    private Long locadoraId;
    private String nome;
    private String documento;
    private String email;
    private Perfil perfil;

    public Usuario() { }

    public Usuario(Long id, Long locadoraId, String nome, String documento, String email, Perfil perfil) {
        this.id = id;
        this.locadoraId = locadoraId;
        this.nome = nome;
        this.documento = documento;
        this.email = email;
        this.perfil = perfil;
    }

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public Long getLocadoraId() { return locadoraId; }
    public void setLocadoraId(Long locadoraId) { this.locadoraId = locadoraId; }

    public String getNome() { return nome; }
    public void setNome(String nome) { this.nome = nome; }

    public String getDocumento() { return documento; }
    public void setDocumento(String documento) { this.documento = documento; }

    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }

    public Perfil getPerfil() { return perfil; }
    public void setPerfil(Perfil perfil) { this.perfil = perfil; }

    public String getIniciais() {
        if (nome == null || nome.isBlank()) return "?";
        String[] p = nome.trim().split("\\s+");
        if (p.length == 1) return p[0].substring(0, 1).toUpperCase();
        return (p[0].substring(0, 1) + p[p.length - 1].substring(0, 1)).toUpperCase();
    }

    public String getPrimeiroNome() {
        if (nome == null || nome.isBlank()) return "";
        return nome.trim().split("\\s+")[0];
    }
}
