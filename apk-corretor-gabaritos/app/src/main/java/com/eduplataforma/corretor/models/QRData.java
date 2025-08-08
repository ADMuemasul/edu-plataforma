package com.eduplataforma.corretor.models;

import java.io.Serializable;

public class QRData implements Serializable {
    private int aluno_id;
    private String aluno_nome;
    private int caderno_id;
    private String caderno_titulo;
    private int turma_id;
    private String turma_nome;
    private int escola_id;
    private String escola_nome;
    private String gabarito_id;
    private int serie;
    private int total_questoes;
    private String tipo;
    private String versao;

    // Constructors
    public QRData() {}

    public QRData(int aluno_id, String aluno_nome, int caderno_id, String caderno_titulo, 
                  int turma_id, String turma_nome, int escola_id, String escola_nome, 
                  String gabarito_id, int serie, int total_questoes, String tipo, String versao) {
        this.aluno_id = aluno_id;
        this.aluno_nome = aluno_nome;
        this.caderno_id = caderno_id;
        this.caderno_titulo = caderno_titulo;
        this.turma_id = turma_id;
        this.turma_nome = turma_nome;
        this.escola_id = escola_id;
        this.escola_nome = escola_nome;
        this.gabarito_id = gabarito_id;
        this.serie = serie;
        this.total_questoes = total_questoes;
        this.tipo = tipo;
        this.versao = versao;
    }

    // Getters
    public int getAluno_id() { return aluno_id; }
    public String getAluno_nome() { return aluno_nome; }
    public int getCaderno_id() { return caderno_id; }
    public String getCaderno_titulo() { return caderno_titulo; }
    public int getTurma_id() { return turma_id; }
    public String getTurma_nome() { return turma_nome; }
    public int getEscola_id() { return escola_id; }
    public String getEscola_nome() { return escola_nome; }
    public String getGabarito_id() { return gabarito_id; }
    public int getSerie() { return serie; }
    public int getTotal_questoes() { return total_questoes; }
    public String getTipo() { return tipo; }
    public String getVersao() { return versao; }

    // Setters
    public void setAluno_id(int aluno_id) { this.aluno_id = aluno_id; }
    public void setAluno_nome(String aluno_nome) { this.aluno_nome = aluno_nome; }
    public void setCaderno_id(int caderno_id) { this.caderno_id = caderno_id; }
    public void setCaderno_titulo(String caderno_titulo) { this.caderno_titulo = caderno_titulo; }
    public void setTurma_id(int turma_id) { this.turma_id = turma_id; }
    public void setTurma_nome(String turma_nome) { this.turma_nome = turma_nome; }
    public void setEscola_id(int escola_id) { this.escola_id = escola_id; }
    public void setEscola_nome(String escola_nome) { this.escola_nome = escola_nome; }
    public void setGabarito_id(String gabarito_id) { this.gabarito_id = gabarito_id; }
    public void setSerie(int serie) { this.serie = serie; }
    public void setTotal_questoes(int total_questoes) { this.total_questoes = total_questoes; }
    public void setTipo(String tipo) { this.tipo = tipo; }
    public void setVersao(String versao) { this.versao = versao; }

    // Método para verificar se é um QR Code válido do EDU PLATAFORMA
    public boolean isValid() {
        return "edu_gabarito_qr".equals(tipo) && 
               aluno_id > 0 && 
               caderno_id > 0 && 
               gabarito_id != null && !gabarito_id.isEmpty();
    }

    @Override
    public String toString() {
        return String.format("QRData{aluno=%s, caderno=%s, gabarito=%s}", 
                           aluno_nome, caderno_titulo, gabarito_id);
    }
} 