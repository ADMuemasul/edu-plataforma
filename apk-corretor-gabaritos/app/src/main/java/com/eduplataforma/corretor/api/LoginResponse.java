package com.eduplataforma.corretor.api;

import com.eduplataforma.corretor.models.Usuario;

public class LoginResponse {
    private String message;
    private Usuario user;
    private boolean success;
    private String error;

    public LoginResponse() {}

    // Getters
    public String getMessage() { return message; }
    public Usuario getUser() { return user; }
    public boolean isSuccess() { return success; }
    public String getError() { return error; }

    // Setters
    public void setMessage(String message) { this.message = message; }
    public void setUser(Usuario user) { this.user = user; }
    public void setSuccess(boolean success) { this.success = success; }
    public void setError(String error) { this.error = error; }

    // Verificar se login foi bem-sucedido
    public boolean isLoginSuccessful() {
        return user != null && (success || message != null);
    }
} 