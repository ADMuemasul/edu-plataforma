package com.eduplataforma.corretor.utils;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.util.Log;

import com.google.android.gms.tasks.OnFailureListener;
import com.google.android.gms.tasks.OnSuccessListener;
import com.google.mlkit.vision.common.InputImage;
import com.google.mlkit.vision.text.Text;
import com.google.mlkit.vision.text.TextRecognition;
import com.google.mlkit.vision.text.TextRecognizer;
import com.google.mlkit.vision.text.latin.TextRecognizerOptions;

import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Processador de texto usando Google ML Kit Text Recognition (versão bundled simplificada)
 * Complementa o OpenCV OMR para reconhecimento híbrido de gabaritos
 */
public class TextRecognitionProcessor {
    private static final String TAG = "TextRecognitionProcessor";
    
    private Context context;
    private TextRecognizer textRecognizer;
    private boolean isInitialized = false;
    
    public TextRecognitionProcessor(Context context) {
        this.context = context;
        initializeTextRecognition();
    }
    
    /**
     * Inicializa Google ML Kit Text Recognition
     */
    private void initializeTextRecognition() {
        try {
            // Para play-services-mlkit-text-recognition:19.0.1
            textRecognizer = TextRecognition.getClient(TextRecognizerOptions.DEFAULT_OPTIONS);
            isInitialized = true;
            Log.d(TAG, "✅ Google ML Kit Text Recognition inicializado (play-services 19.0.1)");
        } catch (Exception e) {
            Log.e(TAG, "❌ Erro ao inicializar Text Recognition: " + e.getMessage());
            isInitialized = false;
        }
    }
    
    /**
     * Processa gabarito usando OCR (fallback quando OMR falha)
     */
    public GabaritoTextInfo processarGabaritoViaOCR(byte[] imageData) {
        if (!isInitialized) {
            Log.w(TAG, "⚠️ Text Recognition não inicializado");
            return new GabaritoTextInfo();
        }
        
        try {
            Log.d(TAG, "🔤 INICIANDO PROCESSAMENTO VIA OCR");
            
            // 1. Converter bytes para Bitmap
            Bitmap bitmap = BitmapFactory.decodeByteArray(imageData, 0, imageData.length);
            if (bitmap == null) {
                Log.e(TAG, "❌ Erro ao decodificar imagem para OCR");
                return new GabaritoTextInfo();
            }
            
            // 2. Converter para InputImage
            InputImage inputImage = InputImage.fromBitmap(bitmap, 0);
            
            // 3. Processar texto de forma síncrona
            return processarTextoSincrono(inputImage);
            
        } catch (Exception e) {
            Log.e(TAG, "❌ Erro no processamento OCR: " + e.getMessage());
            return new GabaritoTextInfo();
        }
    }
    
    /**
     * Processa texto de forma síncrona usando CountDownLatch
     */
    private GabaritoTextInfo processarTextoSincrono(InputImage inputImage) {
        GabaritoTextInfo result = new GabaritoTextInfo();
        CountDownLatch latch = new CountDownLatch(1);
        
        textRecognizer.process(inputImage)
                .addOnSuccessListener(text -> {
                    try {
                        Log.d(TAG, "✅ OCR processado com sucesso");
                        
                        // Extrair texto completo
                        result.textoCompleto = text.getText();
                        Log.d(TAG, "📄 Texto detectado: " + result.textoCompleto);
                        
                        // Analisar estrutura de texto
                        analisarEstruturaTexto(text, result);
                        
                    } catch (Exception e) {
                        Log.e(TAG, "❌ Erro ao processar resultado OCR: " + e.getMessage());
                    } finally {
                        latch.countDown();
                    }
                })
                .addOnFailureListener(e -> {
                    Log.e(TAG, "❌ Falha no processamento OCR: " + e.getMessage());
                    latch.countDown();
                });
        
        try {
            // Aguardar processamento (timeout 10s)
            if (!latch.await(10, TimeUnit.SECONDS)) {
                Log.w(TAG, "⏰ Timeout no processamento OCR");
            }
        } catch (InterruptedException e) {
            Log.e(TAG, "❌ Processamento OCR interrompido: " + e.getMessage());
        }
        
        return result;
    }
    
    /**
     * Analisa estrutura do texto para encontrar padrões de gabarito
     */
    private void analisarEstruturaTexto(Text text, GabaritoTextInfo result) {
        try {
            // Analisar blocos de texto
            for (Text.TextBlock block : text.getTextBlocks()) {
                String blockText = block.getText();
                
                // Procurar padrões de questão (números seguidos de letras)
                extrairQuestoesDoTexto(blockText, result);
                
                // Procurar padrões de resposta (A, B, C, D, E)
                extrairRespostasDoTexto(blockText, result);
                
                // Procurar metadados (nome, escola, etc.)
                extrairMetadadosDoTexto(blockText, result);
            }
            
            Log.d(TAG, "📊 Análise OCR - Questões: " + result.questoesTexto.size() + 
                    ", Respostas: " + result.respostasDetectadas.size());
            
        } catch (Exception e) {
            Log.e(TAG, "❌ Erro na análise de estrutura: " + e.getMessage());
        }
    }
    
    /**
     * Extrai questões identificadas no texto
     */
    private void extrairQuestoesDoTexto(String texto, GabaritoTextInfo result) {
        // Padrões para questões: "1)", "01.", "Questão 1", etc.
        Pattern patternQuestao = Pattern.compile("(?i)(questão\\s*)?\\d+[\\.)\\:]");
        Matcher matcher = patternQuestao.matcher(texto);
        
        while (matcher.find()) {
            result.questoesTexto.add(texto.substring(matcher.start(), 
                    Math.min(matcher.end() + 50, texto.length())));
        }
    }
    
    /**
     * Extrai respostas detectadas no texto
     */
    private void extrairRespostasDoTexto(String texto, GabaritoTextInfo result) {
        // Padrões para respostas: "A)", "(B)", "C.", etc.
        Pattern patternResposta = Pattern.compile("[\\(\\[]*[A-E][\\)\\]\\.]");
        Matcher matcher = patternResposta.matcher(texto);
        
        while (matcher.find()) {
            String resposta = matcher.group().replaceAll("[^A-E]", "");
            if (!resposta.isEmpty()) {
                result.respostasDetectadas.add(resposta);
            }
        }
    }
    
    /**
     * Extrai metadados do gabarito
     */
    private void extrairMetadadosDoTexto(String texto, GabaritoTextInfo result) {
        // Procurar padrões comuns em gabaritos
        if (texto.toLowerCase().contains("nome")) {
            result.metadados.add("Nome identificado");
        }
        if (texto.toLowerCase().contains("escola")) {
            result.metadados.add("Escola identificada");
        }
        if (texto.toLowerCase().contains("turma")) {
            result.metadados.add("Turma identificada");
        }
    }
    
    /**
     * Limpa recursos
     */
    public void cleanup() {
        try {
            if (textRecognizer != null) {
                textRecognizer.close();
                Log.d(TAG, "🧹 TextRecognitionProcessor resources cleaned up");
            }
        } catch (Exception e) {
            Log.e(TAG, "❌ Erro ao limpar recursos: " + e.getMessage());
        }
    }
    
    /**
     * Classe para armazenar informações extraídas via OCR
     */
    public static class GabaritoTextInfo {
        public String textoCompleto = "";
        public List<String> questoesTexto = new ArrayList<>();
        public List<String> respostasDetectadas = new ArrayList<>();
        public List<String> metadados = new ArrayList<>();
        
        public boolean temTextoUtil() {
            return !textoCompleto.trim().isEmpty() || 
                   !questoesTexto.isEmpty() || 
                   !respostasDetectadas.isEmpty();
        }
    }
} 