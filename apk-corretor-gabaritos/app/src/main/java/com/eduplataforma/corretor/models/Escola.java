package com.eduplataforma.corretor.models;

public class Escola {
    private int id;
    private String nome;
    private String rede;
    private String zona;

    public Escola() {}

    public Escola(int id, String nome, String rede, String zona) {
        this.id = id;
        this.nome = nome;
        this.rede = rede;
        this.zona = zona;
    }

    // Getters
    public int getId() { return id; }
    public String getNome() { return nome; }
    public String getRede() { return rede; }
    public String getZona() { return zona; }

    // Setters
    public void setId(int id) { this.id = id; }
    public void setNome(String nome) { this.nome = nome; }
    public void setRede(String rede) { this.rede = rede; }
    public void setZona(String zona) { this.zona = zona; }

    @Override
    public String toString() {
        return "🏫 " + nome;
    }
} 