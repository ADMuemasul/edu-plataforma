package com.eduplataforma.corretor.models;

public class Caderno {
    private int id;
    private String titulo;
    private int serie;
    private int qtd_blocos;
    private int qtd_questoes_por_bloco;

    public Caderno() {}

    public Caderno(int id, String titulo, int serie, int qtd_blocos, int qtd_questoes_por_bloco) {
        this.id = id;
        this.titulo = titulo;
        this.serie = serie;
        this.qtd_blocos = qtd_blocos;
        this.qtd_questoes_por_bloco = qtd_questoes_por_bloco;
    }

    // Getters
    public int getId() { return id; }
    public String getTitulo() { return titulo; }
    public int getSerie() { return serie; }
    public int getQtdBlocos() { return qtd_blocos; }
    public int getQtdQuestoesPorBloco() { return qtd_questoes_por_bloco; }

    // Setters
    public void setId(int id) { this.id = id; }
    public void setTitulo(String titulo) { this.titulo = titulo; }
    public void setSerie(int serie) { this.serie = serie; }
    public void setQtdBlocos(int qtd_blocos) { this.qtd_blocos = qtd_blocos; }
    public void setQtdQuestoesPorBloco(int qtd_questoes_por_bloco) { this.qtd_questoes_por_bloco = qtd_questoes_por_bloco; }

    @Override
    public String toString() {
        return "📝 " + titulo + " (" + serie + "º ano)";
    }
} 