package com.eduplataforma.corretor;

import android.Manifest;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.os.Bundle;
import android.util.Log;
import android.widget.Toast;

import androidx.annotation.NonNull;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.app.ActivityCompat;
import androidx.core.content.ContextCompat;

import com.eduplataforma.corretor.models.QRData;
import com.google.gson.Gson;
import com.google.zxing.BarcodeFormat;
import com.google.zxing.ResultPoint;
import com.journeyapps.barcodescanner.BarcodeCallback;
import com.journeyapps.barcodescanner.BarcodeResult;
import com.journeyapps.barcodescanner.DecoratedBarcodeView;
import com.journeyapps.barcodescanner.DefaultDecoderFactory;

import java.util.Collections;
import java.util.List;

public class QRScanActivity extends AppCompatActivity {
    private static final String TAG = "QRScanActivity";
    private static final int CAMERA_PERMISSION_CODE = 100;
    
    private DecoratedBarcodeView barcodeScanner;
    private boolean isScanning = false;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_qr_scan);

        Log.d(TAG, "🔍 INICIANDO TELA DE SCAN QR CODE...");

        // Inicializar scanner
        initializeScanner();

        // Verificar permissão da câmera
        if (checkCameraPermission()) {
            startScanning();
        } else {
            requestCameraPermission();
        }
    }

    private void initializeScanner() {
        barcodeScanner = findViewById(R.id.barcode_scanner);
        
        // Configurar formatos suportados (QR Code)
        barcodeScanner.getBarcodeView().setDecoderFactory(
            new DefaultDecoderFactory(Collections.singletonList(BarcodeFormat.QR_CODE))
        );
        
        // Configurar callback de resultado
        barcodeScanner.decodeContinuous(new BarcodeCallback() {
            @Override
            public void barcodeResult(BarcodeResult result) {
                if (!isScanning) return;
                
                Log.d(TAG, "📱 QR CODE DETECTADO: " + result.getText());
                handleQRCodeResult(result.getText());
            }

            @Override
            public void possibleResultPoints(List<ResultPoint> resultPoints) {
                // Pontos de detecção (opcional)
            }
        });
    }

    private void handleQRCodeResult(String qrContent) {
        isScanning = false;
        barcodeScanner.pause();

        try {
            Log.d(TAG, "🔍 DECODIFICANDO QR CODE...");
            
            // Tentar decodificar como JSON
            Gson gson = new Gson();
            QRData qrData = gson.fromJson(qrContent, QRData.class);
            
            // Validar dados do QR Code
            if (qrData == null || !qrData.isValid()) {
                Log.e(TAG, "❌ QR CODE INVÁLIDO: " + qrContent);
                showErrorAndRestart("QR Code inválido ou não é do EDU PLATAFORMA");
                return;
            }
            
            Log.d(TAG, "✅ QR CODE VÁLIDO: " + qrData.toString());
            
            // Mostrar informações do QR Code
            String message = String.format(
                "✅ QR Code Válido!\n\n" +
                "👤 Aluno: %s\n" +
                "📚 Caderno: %s\n" +
                "🏫 Escola: %s\n" +
                "📋 Questões: %d\n\n" +
                "Prosseguir para escanear gabarito?",
                qrData.getAluno_nome(),
                qrData.getCaderno_titulo(),
                qrData.getEscola_nome(),
                qrData.getTotal_questoes()
            );
            
            // Confirmar e ir para escaneamento de gabarito
            new androidx.appcompat.app.AlertDialog.Builder(this)
                .setTitle("🎯 QR Code Detectado")
                .setMessage(message)
                .setPositiveButton("📷 Escanear Gabarito", (dialog, which) -> {
                    Log.d(TAG, "🚀 INDO PARA ESCANEAMENTO DE GABARITO...");
                    goToGabaritoScan(qrData);
                })
                .setNegativeButton("🔄 Escanear Outro QR", (dialog, which) -> {
                    Log.d(TAG, "🔄 REINICIANDO SCAN QR CODE...");
                    restartScanning();
                })
                .setCancelable(false)
                .show();
                
        } catch (Exception e) {
            Log.e(TAG, "❌ ERRO AO PROCESSAR QR CODE: " + e.getMessage(), e);
            showErrorAndRestart("Erro ao processar QR Code: " + e.getMessage());
        }
    }

    private void goToGabaritoScan(QRData qrData) {
        Intent intent = new Intent(this, ScannerActivity.class);
        
        // Passar dados do QR Code
        intent.putExtra("qr_aluno_id", qrData.getAluno_id());
        intent.putExtra("qr_aluno_nome", qrData.getAluno_nome());
        intent.putExtra("qr_caderno_id", qrData.getCaderno_id());
        intent.putExtra("qr_caderno_titulo", qrData.getCaderno_titulo());
        intent.putExtra("qr_turma_id", qrData.getTurma_id());
        intent.putExtra("qr_turma_nome", qrData.getTurma_nome());
        intent.putExtra("qr_escola_id", qrData.getEscola_id());
        intent.putExtra("qr_escola_nome", qrData.getEscola_nome());
        intent.putExtra("qr_gabarito_id", qrData.getGabarito_id());
        intent.putExtra("qr_serie", qrData.getSerie());
        intent.putExtra("qr_total_questoes", qrData.getTotal_questoes());
        intent.putExtra("qr_tipo", qrData.getTipo());
        intent.putExtra("qr_versao", qrData.getVersao());
        
        Log.d(TAG, "📤 DADOS DO QR CODE ENVIADOS PARA SCANNER");
        startActivity(intent);
        finish();
    }

    private void showErrorAndRestart(String message) {
        Toast.makeText(this, message, Toast.LENGTH_LONG).show();
        
        new androidx.appcompat.app.AlertDialog.Builder(this)
            .setTitle("❌ Erro")
            .setMessage(message + "\n\nTentar novamente?")
            .setPositiveButton("🔄 Tentar Novamente", (dialog, which) -> restartScanning())
            .setNegativeButton("⬅️ Voltar", (dialog, which) -> finish())
            .show();
    }

    private void restartScanning() {
        isScanning = true;
        barcodeScanner.resume();
    }

    private boolean checkCameraPermission() {
        return ContextCompat.checkSelfPermission(this, Manifest.permission.CAMERA) 
               == PackageManager.PERMISSION_GRANTED;
    }

    private void requestCameraPermission() {
        ActivityCompat.requestPermissions(this, 
            new String[]{Manifest.permission.CAMERA}, 
            CAMERA_PERMISSION_CODE);
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, @NonNull String[] permissions, 
                                         @NonNull int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        
        if (requestCode == CAMERA_PERMISSION_CODE) {
            if (grantResults.length > 0 && grantResults[0] == PackageManager.PERMISSION_GRANTED) {
                Log.d(TAG, "✅ PERMISSÃO DE CÂMERA CONCEDIDA");
                startScanning();
            } else {
                Log.e(TAG, "❌ PERMISSÃO DE CÂMERA NEGADA");
                Toast.makeText(this, "Permissão de câmera é necessária para escanear QR Code", Toast.LENGTH_LONG).show();
                finish();
            }
        }
    }

    private void startScanning() {
        isScanning = true;
        barcodeScanner.resume();
        Log.d(TAG, "📷 SCANNER QR CODE INICIADO");
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (checkCameraPermission() && barcodeScanner != null) {
            barcodeScanner.resume();
        }
    }

    @Override
    protected void onPause() {
        super.onPause();
        if (barcodeScanner != null) {
            barcodeScanner.pause();
        }
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        Log.d(TAG, "🔚 FINALIZANDO TELA DE SCAN QR CODE");
    }
} 