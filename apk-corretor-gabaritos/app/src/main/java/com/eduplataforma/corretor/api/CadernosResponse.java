package com.eduplataforma.corretor.api;

import com.eduplataforma.corretor.models.Caderno;
import java.util.List;

public class CadernosResponse {
    private boolean success;
    private List<Caderno> cadernos;

    public CadernosResponse() {}

    // Getters
    public boolean isSuccess() { return success; }
    public List<Caderno> getCadernos() { return cadernos; }

    // Setters
    public void setSuccess(boolean success) { this.success = success; }
    public void setCadernos(List<Caderno> cadernos) { this.cadernos = cadernos; }
} 