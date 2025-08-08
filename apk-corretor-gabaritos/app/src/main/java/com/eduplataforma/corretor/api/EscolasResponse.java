package com.eduplataforma.corretor.api;

import com.eduplataforma.corretor.models.Escola;
import java.util.List;

public class EscolasResponse {
    private List<Escola> escolas;
    private int total;
    private int pages;
    private int page;

    public EscolasResponse() {}

    // Getters
    public List<Escola> getEscolas() { return escolas; }
    public int getTotal() { return total; }
    public int getPages() { return pages; }
    public int getPage() { return page; }

    // Setters
    public void setEscolas(List<Escola> escolas) { this.escolas = escolas; }
    public void setTotal(int total) { this.total = total; }
    public void setPages(int pages) { this.pages = pages; }
    public void setPage(int page) { this.page = page; }
} 