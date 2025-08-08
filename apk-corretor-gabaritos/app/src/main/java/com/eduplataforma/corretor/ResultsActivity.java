package com.eduplataforma.corretor;

import android.content.Intent;
import android.os.Bundle;
import android.widget.Button;
import android.widget.TextView;
import android.widget.Toast;
import androidx.appcompat.app.AppCompatActivity;

public class ResultsActivity extends AppCompatActivity {

    private TextView tvResultados;
    private TextView tvContexto;
    private Button btnNovoEscaneamento;
    private Button btnEnviarResultados;
    private Button btnVoltar;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_results);

        initializeViews();
        setupListeners();
        updateUI();
    }

    private void initializeViews() {
        tvContexto = findViewById(R.id.tv_contexto);
        tvResultados = findViewById(R.id.tv_resultados);
        btnNovoEscaneamento = findViewById(R.id.btn_novo_escaneamento);
        btnEnviarResultados = findViewById(R.id.btn_enviar_resultados);
        btnVoltar = findViewById(R.id.btn_voltar);
    }

    private void setupListeners() {
        btnNovoEscaneamento.setOnClickListener(v -> finish());

        btnEnviarResultados.setOnClickListener(v -> {
            Toast.makeText(this, "📤 Enviando resultados...", Toast.LENGTH_SHORT).show();
            btnEnviarResultados.setEnabled(false);
            btnEnviarResultados.setText("ENVIANDO...");
            
            new android.os.Handler().postDelayed(() -> {
                Toast.makeText(this, "✅ Resultados enviados!", Toast.LENGTH_LONG).show();
                btnEnviarResultados.setText("✅ ENVIADO");
            }, 2000);
        });

        btnVoltar.setOnClickListener(v -> {
            Intent intent = new Intent(this, ContextSelectionActivity.class);
            intent.addFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP);
            startActivity(intent);
            finish();
        });
    }

    private void updateUI() {
        String escola = getIntent().getStringExtra("escola");
        String turma = getIntent().getStringExtra("turma");  
        String caderno = getIntent().getStringExtra("caderno");
        String resultados = getIntent().getStringExtra("resultados");

        String contexto = "📍 " + escola + "\n📚 " + turma + "\n📝 " + caderno;
        tvContexto.setText(contexto);
        tvResultados.setText(resultados);
    }
} 