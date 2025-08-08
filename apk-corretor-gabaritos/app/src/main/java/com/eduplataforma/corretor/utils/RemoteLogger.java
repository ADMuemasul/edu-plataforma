package com.eduplataforma.corretor.utils;

import android.content.Context;
import android.os.AsyncTask;
import android.os.Build;
import android.util.Log;
import org.json.JSONObject;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

/**
 * Classe para enviar logs do APK para o servidor Flask
 */
public class RemoteLogger {
    
    private static final String TAG = "RemoteLogger";
    private static final String SERVER_URL = "http://192.168.0.8:5000/api/apk/logs";
    private static final int TIMEOUT = 5000; // 5 segundos
    
    private Context context;
    private boolean isEnabled = true;
    
    public RemoteLogger(Context context) {
        this.context = context;
    }
    
    /**
     * Enviar log de informação
     */
    public void logInfo(String message) {
        sendLog("INFO", message, null);
    }
    
    /**
     * Enviar log de sucesso
     */
    public void logSuccess(String message) {
        sendLog("SUCCESS", message, null);
    }
    
    /**
     * Enviar log de warning
     */
    public void logWarning(String message) {
        sendLog("WARNING", message, null);
    }
    
    /**
     * Enviar log de erro
     */
    public void logError(String message, Exception e) {
        String errorDetails = "";
        if (e != null) {
            errorDetails = e.getMessage();
            if (errorDetails == null) {
                errorDetails = e.getClass().getSimpleName();
            }
        }
        sendLog("ERROR", message, errorDetails);
    }
    
    /**
     * Enviar log para o servidor Flask
     */
    private void sendLog(String level, String message, String errorDetails) {
        if (!isEnabled) return;
        
        // Executar em thread separada para não bloquear UI
        new AsyncTask<Void, Void, Void>() {
            @Override
            protected Void doInBackground(Void... voids) {
                try {
                    // Preparar dados do log
                    JSONObject logData = new JSONObject();
                    logData.put("nivel", level);
                    logData.put("mensagem", message);
                    logData.put("timestamp", getCurrentTimestamp());
                    logData.put("app_version", "1.0.0");
                    logData.put("device_info", getDeviceInfo());
                    
                    if (errorDetails != null) {
                        logData.put("erro_detalhes", errorDetails);
                    }
                    
                    // Enviar para servidor
                    sendHttpRequest(logData.toString());
                    
                } catch (Exception e) {
                    Log.e(TAG, "Erro ao enviar log remoto: " + e.getMessage());
                }
                return null;
            }
        }.execute();
    }
    
    /**
     * Enviar requisição HTTP
     */
    private void sendHttpRequest(String jsonData) {
        try {
            URL url = new URL(SERVER_URL);
            HttpURLConnection connection = (HttpURLConnection) url.openConnection();
            
            // Configurar conexão
            connection.setRequestMethod("POST");
            connection.setRequestProperty("Content-Type", "application/json");
            connection.setRequestProperty("Accept", "application/json");
            connection.setDoOutput(true);
            connection.setConnectTimeout(TIMEOUT);
            connection.setReadTimeout(TIMEOUT);
            
            // Enviar dados
            try (OutputStream os = connection.getOutputStream()) {
                byte[] input = jsonData.getBytes("utf-8");
                os.write(input, 0, input.length);
            }
            
            // Ler resposta
            int responseCode = connection.getResponseCode();
            if (responseCode == HttpURLConnection.HTTP_OK) {
                BufferedReader reader = new BufferedReader(
                    new InputStreamReader(connection.getInputStream()));
                StringBuilder response = new StringBuilder();
                String line;
                while ((line = reader.readLine()) != null) {
                    response.append(line);
                }
                reader.close();
                
                Log.d(TAG, "Log enviado com sucesso: " + response.toString());
            } else {
                Log.w(TAG, "Erro ao enviar log: HTTP " + responseCode);
            }
            
            connection.disconnect();
            
        } catch (Exception e) {
            Log.e(TAG, "Erro na requisição HTTP: " + e.getMessage());
        }
    }
    
    /**
     * Obter timestamp atual
     */
    private String getCurrentTimestamp() {
        SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.getDefault());
        return sdf.format(new Date());
    }
    
    /**
     * Obter informações do dispositivo
     */
    private String getDeviceInfo() {
        return Build.MANUFACTURER + " " + Build.MODEL + " (API " + Build.VERSION.SDK_INT + ")";
    }
    
    /**
     * Testar conectividade com servidor
     */
    public void testConnectivity() {
        new AsyncTask<Void, Void, String>() {
            @Override
            protected String doInBackground(Void... voids) {
                try {
                    URL url = new URL("http://192.168.0.8:5000/api/apk/test");
                    HttpURLConnection connection = (HttpURLConnection) url.openConnection();
                    connection.setRequestMethod("GET");
                    connection.setConnectTimeout(TIMEOUT);
                    connection.setReadTimeout(TIMEOUT);
                    
                    int responseCode = connection.getResponseCode();
                    if (responseCode == HttpURLConnection.HTTP_OK) {
                        BufferedReader reader = new BufferedReader(
                            new InputStreamReader(connection.getInputStream()));
                        StringBuilder response = new StringBuilder();
                        String line;
                        while ((line = reader.readLine()) != null) {
                            response.append(line);
                        }
                        reader.close();
                        return "OK: " + response.toString();
                    } else {
                        return "ERRO: HTTP " + responseCode;
                    }
                } catch (Exception e) {
                    return "ERRO: " + e.getMessage();
                }
            }
            
            @Override
            protected void onPostExecute(String result) {
                Log.d(TAG, "Teste de conectividade: " + result);
                if (result.startsWith("OK")) {
                    logSuccess("Conectividade com Flask OK");
                } else {
                    logError("Erro de conectividade com Flask", new Exception(result));
                }
            }
        }.execute();
    }
    
    /**
     * Habilitar/desabilitar logs remotos
     */
    public void setEnabled(boolean enabled) {
        this.isEnabled = enabled;
    }
} 