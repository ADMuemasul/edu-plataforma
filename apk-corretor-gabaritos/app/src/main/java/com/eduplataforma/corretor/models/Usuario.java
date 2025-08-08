package com.eduplataforma.corretor.models;

public class Usuario {
    private int id;
    private String email;
    private String nome;
    private String tipo;

    public Usuario() {}

    public Usuario(int id, String email, String nome, String tipo) {
        this.id = id;
        this.email = email;
        this.nome = nome;
        this.tipo = tipo;
    }

    // Getters
    public int getId() { return id; }
    public String getEmail() { return email; }
    public String getNome() { return nome; }
    public String getTipo() { return tipo; }

    // Setters
    public void setId(int id) { this.id = id; }
    public void setEmail(String email) { this.email = email; }
    public void setNome(String nome) { this.nome = nome; }
    public void setTipo(String tipo) { this.tipo = tipo; }
} 