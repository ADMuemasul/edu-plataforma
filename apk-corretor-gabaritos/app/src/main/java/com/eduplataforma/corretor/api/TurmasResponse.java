package com.eduplataforma.corretor.api;

import com.eduplataforma.corretor.models.Turma;
import java.util.List;

public class TurmasResponse {
    private List<Turma> turmas;
    private int total;
    private int pages;
    private int page;

    public TurmasResponse() {}

    // Getters
    public List<Turma> getTurmas() { return turmas; }
    public int getTotal() { return total; }
    public int getPages() { return pages; }
    public int getPage() { return page; }

    // Setters
    public void setTurmas(List<Turma> turmas) { this.turmas = turmas; }
    public void setTotal(int total) { this.total = total; }
    public void setPages(int pages) { this.pages = pages; }
    public void setPage(int page) { this.page = page; }
} 