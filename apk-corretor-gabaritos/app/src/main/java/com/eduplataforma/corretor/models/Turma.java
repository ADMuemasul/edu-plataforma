package com.eduplataforma.corretor.models;

public class Turma {
    private int id;
    private String nome;
    private int ano;
    private String turno;
    private int escola_id;

    public Turma() {}

    public Turma(int id, String nome, int ano, String turno, int escola_id) {
        this.id = id;
        this.nome = nome;
        this.ano = ano;
        this.turno = turno;
        this.escola_id = escola_id;
    }

    // Getters
    public int getId() { return id; }
    public String getNome() { return nome; }
    public int getAno() { return ano; }
    public String getTurno() { return turno; }
    public int getEscolaId() { return escola_id; }

    // Setters
    public void setId(int id) { this.id = id; }
    public void setNome(String nome) { this.nome = nome; }
    public void setAno(int ano) { this.ano = ano; }
    public void setTurno(String turno) { this.turno = turno; }
    public void setEscolaId(int escola_id) { this.escola_id = escola_id; }

    @Override
    public String toString() {
        return "📚 " + nome + " (" + ano + "º ano - " + turno + ")";
    }
} 