package com.eduplataforma.corretor;

import android.content.Intent;
import android.os.Bundle;
import android.view.View;
import android.widget.AdapterView;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.Spinner;
import android.widget.TextView;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

import com.eduplataforma.corretor.api.ApiClient;
import com.eduplataforma.corretor.api.CadernosResponse;
import com.eduplataforma.corretor.api.EscolasResponse;
import com.eduplataforma.corretor.api.TurmasResponse;
import com.eduplataforma.corretor.models.Caderno;
import com.eduplataforma.corretor.models.Escola;
import com.eduplataforma.corretor.models.Turma;
import com.eduplataforma.corretor.utils.SessionManager;

import java.util.ArrayList;
import java.util.List;

import retrofit2.Call;
import retrofit2.Callback;
import retrofit2.Response;

/**
 * Activity para seleção de contexto (escola, turma, caderno)
 */
public class ContextSelectionActivity extends AppCompatActivity {

    private TextView tvUsuario;
    private Spinner spinnerEscola;
    private Spinner spinnerTurma;
    private Spinner spinnerCaderno;
    private Button btnContinuar;
    private Button btnLogout;
    
    private SessionManager sessionManager;
    private List<Escola> escolas = new ArrayList<>();
    private List<Turma> turmas = new ArrayList<>();
    private List<Caderno> cadernos = new ArrayList<>();

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_context_selection);

        sessionManager = new SessionManager(this);
        
        // Verificar se está logado
        if (!sessionManager.isLoggedIn()) {
            finish();
            return;
        }

        initializeViews();
        loadUserInfo();
        loadEscolas();
        setupListeners();
    }

    private void initializeViews() {
        tvUsuario = findViewById(R.id.tv_usuario);
        spinnerEscola = findViewById(R.id.spinner_escola);
        spinnerTurma = findViewById(R.id.spinner_turma);
        spinnerCaderno = findViewById(R.id.spinner_caderno);
        btnContinuar = findViewById(R.id.btn_continuar);
        btnLogout = findViewById(R.id.btn_logout);
    }

    private void loadUserInfo() {
        if (sessionManager.getUser() != null) {
            tvUsuario.setText("👤 Usuário: " + sessionManager.getUser().getNome());
        }
        
        // Testar sessão antes de carregar dados
        testSession();
    }

    private void testSession() {
        System.out.println("🔐 TESTANDO SESSÃO...");
        Call<Object> call = ApiClient.getApiService().testSession();
        
        call.enqueue(new Callback<Object>() {
            @Override
            public void onResponse(Call<Object> call, Response<Object> response) {
                System.out.println("🔐 TEST SESSION RESPONSE: " + response.code() + " - " + response.message());
                
                if (response.isSuccessful() && response.body() != null) {
                    System.out.println("🔐 SESSION RESPONSE: " + response.body().toString());
                } else {
                    System.out.println("🔐 SESSION NÃO ATIVA: " + response.code());
                    try {
                        if (response.errorBody() != null) {
                            String errorBody = response.errorBody().string();
                            System.out.println("🔐 SESSION ERROR: " + errorBody);
                        }
                    } catch (Exception e) {
                        e.printStackTrace();
                    }
                }
            }

            @Override
            public void onFailure(Call<Object> call, Throwable t) {
                System.out.println("🔐 ERRO SESSION TEST: " + t.getMessage());
                t.printStackTrace();
            }
        });
    }

    private void loadEscolas() {
        System.out.println("🏫 CARREGANDO ESCOLAS...");
        Call<EscolasResponse> call = ApiClient.getApiService().getEscolas(1, 100);
        
        call.enqueue(new Callback<EscolasResponse>() {
            @Override
            public void onResponse(Call<EscolasResponse> call, Response<EscolasResponse> response) {
                System.out.println("🏫 RESPONSE ESCOLAS: " + response.code() + " - " + response.message());
                
                if (response.isSuccessful() && response.body() != null) {
                    EscolasResponse escolasResponse = response.body();
                    escolas = escolasResponse.getEscolas();
                    
                    System.out.println("🏫 ESCOLAS CARREGADAS: " + (escolas != null ? escolas.size() : 0));
                    
                    if (escolas != null && !escolas.isEmpty()) {
                        populateEscolasSpinner();
                        loadCadernos(); // Carregar cadernos independente da escola
                    } else {
                        Toast.makeText(ContextSelectionActivity.this, 
                            "⚠️ Nenhuma escola encontrada", Toast.LENGTH_SHORT).show();
                    }
                } else {
                    System.out.println("🏫 RESPONSE NÃO SUCESSO: " + response.code());
                    try {
                        if (response.errorBody() != null) {
                            String errorBody = response.errorBody().string();
                            System.out.println("🏫 ERROR BODY: " + errorBody);
                        }
                    } catch (Exception e) {
                        e.printStackTrace();
                    }
                    
                    Toast.makeText(ContextSelectionActivity.this, 
                        "❌ Erro ao carregar escolas (HTTP " + response.code() + ")", Toast.LENGTH_SHORT).show();
                }
            }

            @Override
            public void onFailure(Call<EscolasResponse> call, Throwable t) {
                System.out.println("🏫 ERRO ESCOLAS: " + t.getMessage());
                t.printStackTrace();
                
                Toast.makeText(ContextSelectionActivity.this, 
                    "❌ Erro de conexão: " + t.getMessage(), Toast.LENGTH_LONG).show();
            }
        });
    }

    private void populateEscolasSpinner() {
        ArrayAdapter<Escola> adapter = new ArrayAdapter<>(this, 
            android.R.layout.simple_spinner_item, escolas);
        adapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);
        spinnerEscola.setAdapter(adapter);
    }

    private void loadTurmas(int escolaId) {
        System.out.println("🎓 CARREGANDO TURMAS PARA ESCOLA: " + escolaId);
        Call<TurmasResponse> call = ApiClient.getApiService().getTurmas(escolaId, 1, 100);
        
        call.enqueue(new Callback<TurmasResponse>() {
            @Override
            public void onResponse(Call<TurmasResponse> call, Response<TurmasResponse> response) {
                System.out.println("🎓 RESPONSE TURMAS: " + response.code() + " - " + response.message());
                
                if (response.isSuccessful() && response.body() != null) {
                    TurmasResponse turmasResponse = response.body();
                    turmas = turmasResponse.getTurmas();
                    
                    System.out.println("🎓 TURMAS CARREGADAS: " + (turmas != null ? turmas.size() : 0));
                    
                    if (turmas != null && !turmas.isEmpty()) {
                        populateTurmasSpinner();
                    } else {
                        // Criar spinner vazio
                        turmas = new ArrayList<>();
                        populateTurmasSpinner();
                        Toast.makeText(ContextSelectionActivity.this, 
                            "⚠️ Nenhuma turma encontrada para esta escola", Toast.LENGTH_SHORT).show();
                    }
                } else {
                    System.out.println("🎓 RESPONSE NÃO SUCESSO: " + response.code());
                    try {
                        if (response.errorBody() != null) {
                            String errorBody = response.errorBody().string();
                            System.out.println("🎓 ERROR BODY: " + errorBody);
                        }
                    } catch (Exception e) {
                        e.printStackTrace();
                    }
                    
                    Toast.makeText(ContextSelectionActivity.this, 
                        "❌ Erro ao carregar turmas (HTTP " + response.code() + ")", Toast.LENGTH_SHORT).show();
                }
            }

            @Override
            public void onFailure(Call<TurmasResponse> call, Throwable t) {
                System.out.println("🎓 ERRO TURMAS: " + t.getMessage());
                t.printStackTrace();
                
                Toast.makeText(ContextSelectionActivity.this, 
                    "❌ Erro de conexão: " + t.getMessage(), Toast.LENGTH_LONG).show();
            }
        });
    }

    private void populateTurmasSpinner() {
        ArrayAdapter<Turma> adapter = new ArrayAdapter<>(this, 
            android.R.layout.simple_spinner_item, turmas);
        adapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);
        spinnerTurma.setAdapter(adapter);
    }

    private void loadCadernos() {
        System.out.println("📚 CARREGANDO CADERNOS...");
        Call<CadernosResponse> call = ApiClient.getApiService().getCadernos();
        
        call.enqueue(new Callback<CadernosResponse>() {
            @Override
            public void onResponse(Call<CadernosResponse> call, Response<CadernosResponse> response) {
                System.out.println("📚 RESPONSE CADERNOS: " + response.code() + " - " + response.message());
                
                if (response.isSuccessful() && response.body() != null) {
                    CadernosResponse cadernosResponse = response.body();
                    
                    System.out.println("📚 RESPONSE SUCCESS: " + cadernosResponse.isSuccess());
                    System.out.println("📚 CADERNOS COUNT: " + (cadernosResponse.getCadernos() != null ? cadernosResponse.getCadernos().size() : 0));
                    
                    if (cadernosResponse.isSuccess() && cadernosResponse.getCadernos() != null) {
                        cadernos = cadernosResponse.getCadernos();
                        populateCadernosSpinner();
                    } else {
                        cadernos = new ArrayList<>();
                        populateCadernosSpinner();
                        Toast.makeText(ContextSelectionActivity.this, 
                            "⚠️ Nenhum caderno encontrado", Toast.LENGTH_SHORT).show();
                    }
                } else {
                    System.out.println("📚 RESPONSE NÃO SUCESSO: " + response.code());
                    try {
                        if (response.errorBody() != null) {
                            String errorBody = response.errorBody().string();
                            System.out.println("📚 ERROR BODY: " + errorBody);
                        }
                    } catch (Exception e) {
                        e.printStackTrace();
                    }
                    
                    Toast.makeText(ContextSelectionActivity.this, 
                        "❌ Erro ao carregar cadernos (HTTP " + response.code() + ")", Toast.LENGTH_SHORT).show();
                }
            }

            @Override
            public void onFailure(Call<CadernosResponse> call, Throwable t) {
                System.out.println("📚 ERRO CADERNOS: " + t.getMessage());
                t.printStackTrace();
                
                Toast.makeText(ContextSelectionActivity.this, 
                    "❌ Erro de conexão: " + t.getMessage(), Toast.LENGTH_LONG).show();
            }
        });
    }

    private void populateCadernosSpinner() {
        ArrayAdapter<Caderno> adapter = new ArrayAdapter<>(this, 
            android.R.layout.simple_spinner_item, cadernos);
        adapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);
        spinnerCaderno.setAdapter(adapter);
    }

    private void setupListeners() {
        // Quando uma escola é selecionada, carregar turmas dessa escola
        spinnerEscola.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener() {
            @Override
            public void onItemSelected(AdapterView<?> parent, View view, int position, long id) {
                if (position >= 0 && escolas.size() > position) {
                    Escola escolaSelecionada = escolas.get(position);
                    loadTurmas(escolaSelecionada.getId());
                }
            }

            @Override
            public void onNothingSelected(AdapterView<?> parent) {}
        });

        btnContinuar.setOnClickListener(v -> {
            if (validarSelecoes()) {
                irParaScanner();
            } else {
                Toast.makeText(this, "⚠️ Selecione todos os campos", Toast.LENGTH_SHORT).show();
            }
        });

        btnLogout.setOnClickListener(v -> {
            sessionManager.logout();
            finish();
        });
    }

    private boolean validarSelecoes() {
        return spinnerEscola.getSelectedItemPosition() >= 0 &&
               spinnerTurma.getSelectedItemPosition() >= 0 &&
               spinnerCaderno.getSelectedItemPosition() >= 0 &&
               !escolas.isEmpty() && !turmas.isEmpty() && !cadernos.isEmpty();
    }

    private void irParaScanner() {
        Intent intent = new Intent(this, ScannerActivity.class);
        
        // Passar contexto selecionado
        Escola escolaSelecionada = escolas.get(spinnerEscola.getSelectedItemPosition());
        Turma turmaSelecionada = turmas.get(spinnerTurma.getSelectedItemPosition());
        Caderno cadernoSelecionado = cadernos.get(spinnerCaderno.getSelectedItemPosition());
        
        intent.putExtra("escola_id", escolaSelecionada.getId());
        intent.putExtra("escola_nome", escolaSelecionada.getNome());
        intent.putExtra("turma_id", turmaSelecionada.getId());
        intent.putExtra("turma_nome", turmaSelecionada.getNome());
        intent.putExtra("caderno_id", cadernoSelecionado.getId());
        intent.putExtra("caderno_nome", cadernoSelecionado.getTitulo());
        
        startActivity(intent);
    }
} 