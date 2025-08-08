package com.eduplataforma.corretor;

import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

import com.eduplataforma.corretor.api.ApiClient;
import com.eduplataforma.corretor.api.LoginRequest;
import com.eduplataforma.corretor.api.LoginResponse;
import com.eduplataforma.corretor.utils.SessionManager;

import retrofit2.Call;
import retrofit2.Callback;
import retrofit2.Response;

/**
 * Activity de login para acesso ao sistema EDU PLATAFORMA
 */
public class LoginActivity extends AppCompatActivity {

    private EditText etLogin;
    private EditText etSenha;
    private Button btnLogin;
    private SessionManager sessionManager;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_login);

        sessionManager = new SessionManager(this);
        
        // Verificar se já está logado
        if (sessionManager.isLoggedIn()) {
            irParaSelecaoContexto();
            return;
        }

        initializeViews();
        setupListeners();
    }

    private void initializeViews() {
        etLogin = findViewById(R.id.et_login);
        etSenha = findViewById(R.id.et_senha);
        btnLogin = findViewById(R.id.btn_login);
    }

    private void setupListeners() {
        btnLogin.setOnClickListener(v -> {
            String email = etLogin.getText().toString().trim();
            String senha = etSenha.getText().toString().trim();
            
            if (email.isEmpty() || senha.isEmpty()) {
                Toast.makeText(this, "Preencha todos os campos", Toast.LENGTH_SHORT).show();
                return;
            }
            
            // Fazer login via API
            fazerLogin(email, senha);
        });
    }

    private void fazerLogin(String email, String senha) {
        btnLogin.setEnabled(false);
        btnLogin.setText("CONECTANDO...");
        
        // Usar endpoint JSON direto: /auth/login
        LoginRequest loginRequest = new LoginRequest(email, senha);
        Call<LoginResponse> call = ApiClient.getApiService().authLogin(loginRequest);
        
        call.enqueue(new Callback<LoginResponse>() {
            @Override
            public void onResponse(Call<LoginResponse> call, Response<LoginResponse> response) {
                if (!processarResposta(response)) {
                    System.out.println("❌ Falha no /auth/login, tentando /login (form-data)");
                    
                    // Fallback para form-data
                    Call<LoginResponse> formCall = ApiClient.getApiService().login(email, senha);
                    formCall.enqueue(new Callback<LoginResponse>() {
                        @Override
                        public void onResponse(Call<LoginResponse> call, Response<LoginResponse> response) {
                            if (!processarResposta(response)) {
                                falhaFinal();
                            }
                        }

                        @Override
                        public void onFailure(Call<LoginResponse> call, Throwable t) {
                            falhaFinal();
                        }
                    });
                }
            }

            @Override
            public void onFailure(Call<LoginResponse> call, Throwable t) {
                System.out.println("❌ Falha no /auth/login, tentando /login (form-data)");
                
                // Se falhar JSON, tentar form-data como fallback
                Call<LoginResponse> formCall = ApiClient.getApiService().login(email, senha);
                formCall.enqueue(new Callback<LoginResponse>() {
                    @Override
                    public void onResponse(Call<LoginResponse> call, Response<LoginResponse> response) {
                        if (!processarResposta(response)) {
                            falhaFinal();
                        }
                    }

                    @Override
                    public void onFailure(Call<LoginResponse> call, Throwable t) {
                        falhaFinal();
                    }
                });
            }
        });
    }

    private boolean processarResposta(Response<LoginResponse> response) {
        btnLogin.setEnabled(true);
        btnLogin.setText("ENTRAR");
        
        if (response.isSuccessful() && response.body() != null) {
            LoginResponse loginResponse = response.body();
            
            // Log para debug
            System.out.println("Login Response: " + response.body());
            System.out.println("User: " + (loginResponse.getUser() != null ? loginResponse.getUser().getNome() : "null"));
            System.out.println("Message: " + loginResponse.getMessage());
            System.out.println("Success: " + loginResponse.isSuccess());
            
            if (loginResponse.isLoginSuccessful()) {
                sessionManager.saveUser(loginResponse.getUser());
                handleLoginSuccess(loginResponse);
                return true;
            }
        }
        
        // Log do erro HTTP
        System.out.println("HTTP Error: " + response.code() + " - " + response.message());
        try {
            if (response.errorBody() != null) {
                String errorBody = response.errorBody().string();
                System.out.println("Error Body: " + errorBody);
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
        
        return false;
    }

    private void handleLoginSuccess(LoginResponse response) {
        System.out.println("✅ LOGIN REALIZADO COM SUCESSO!");
        System.out.println("👤 Usuário: " + response.getUser().getNome());
        
        // Salvar dados do usuário em SharedPreferences se necessário
        SharedPreferences prefs = getSharedPreferences("app_prefs", MODE_PRIVATE);
        SharedPreferences.Editor editor = prefs.edit();
        editor.putString("user_name", response.getUser().getNome());
        editor.putString("user_email", response.getUser().getEmail());
        editor.apply();
        
        runOnUiThread(() -> {
            Toast.makeText(LoginActivity.this, "✅ Login realizado com sucesso!", Toast.LENGTH_SHORT).show();
            
            // IR DIRETO PARA SCAN QR CODE (NOVO FLUXO)
            System.out.println("🚀 REDIRECIONANDO PARA SCAN QR CODE...");
            Intent intent = new Intent(LoginActivity.this, QRScanActivity.class);
            intent.putExtra("user_name", response.getUser().getNome());
            intent.putExtra("user_email", response.getUser().getEmail());
            
            startActivity(intent);
            finish(); // Finaliza LoginActivity
        });
    }

    private void falhaFinal() {
        btnLogin.setEnabled(true);
        btnLogin.setText("ENTRAR");
        
        Toast.makeText(LoginActivity.this, 
            "❌ Não foi possível conectar ao servidor.\nVerifique suas credenciais e conexão.", 
            Toast.LENGTH_LONG).show();
    }

    private void irParaSelecaoContexto() {
        Intent intent = new Intent(this, ContextSelectionActivity.class);
        startActivity(intent);
        finish();
    }
} 