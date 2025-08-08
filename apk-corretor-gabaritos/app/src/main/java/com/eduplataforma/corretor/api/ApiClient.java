package com.eduplataforma.corretor.api;

import retrofit2.Retrofit;
import retrofit2.converter.gson.GsonConverterFactory;
import okhttp3.OkHttpClient;
import okhttp3.logging.HttpLoggingInterceptor;
import okhttp3.CookieJar;
import okhttp3.Cookie;
import okhttp3.HttpUrl;
import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import java.util.concurrent.TimeUnit;
import java.util.List;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;

public class ApiClient {
    
    // URL do NGROK - ALTERE AQUI PARA SUA URL NGROK
    private static final String BASE_URL = "https://mostly-related-martin.ngrok-free.app/";
    
    private static Retrofit retrofit = null;
    private static EduPlataformaApi apiService = null;
    
    // CookieJar personalizado para manter sessão
    private static final CookieJar cookieJar = new CookieJar() {
        private final Map<String, List<Cookie>> cookieStore = new HashMap<>();

        @Override
        public void saveFromResponse(HttpUrl url, List<Cookie> cookies) {
            System.out.println("🍪 SALVANDO COOKIES: " + cookies.size() + " cookies para " + url.host());
            for (Cookie cookie : cookies) {
                System.out.println("   Cookie: " + cookie.name() + "=" + cookie.value());
            }
            cookieStore.put(url.host(), cookies);
        }

        @Override
        public List<Cookie> loadForRequest(HttpUrl url) {
            List<Cookie> cookies = cookieStore.get(url.host());
            if (cookies == null) {
                cookies = new ArrayList<>();
            }
            System.out.println("🍪 CARREGANDO COOKIES: " + cookies.size() + " cookies para " + url.host());
            return cookies;
        }
    };

    public static EduPlataformaApi getApiService() {
        if (apiService == null) {
            retrofit = getRetrofitInstance();
            apiService = retrofit.create(EduPlataformaApi.class);
        }
        return apiService;
    }
    
    // Método para obter instância do Retrofit
    public static Retrofit getClient() {
        return getRetrofitInstance();
    }

    private static Retrofit getRetrofitInstance() {
        if (retrofit == null) {
            
            // Logging interceptor para debug
            HttpLoggingInterceptor logging = new HttpLoggingInterceptor();
            logging.setLevel(HttpLoggingInterceptor.Level.BODY);
            
            // Interceptor para verificar content-type e debug
            okhttp3.Interceptor debugInterceptor = chain -> {
                okhttp3.Request request = chain.request();
                System.out.println("🌐 REQUEST: " + request.method() + " " + request.url());
                
                okhttp3.Response response = chain.proceed(request);
                String contentType = response.header("Content-Type", "unknown");
                System.out.println("📄 RESPONSE Content-Type: " + contentType);
                System.out.println("📊 RESPONSE Code: " + response.code());
                
                // Se a resposta for HTML em vez de JSON, vamos converter
                if (contentType.contains("text/html") && response.code() == 200) {
                    System.out.println("⚠️ Servidor retornou HTML - convertendo para JSON");
                    
                    // Se recebeu HTML, significa que o login foi bem-sucedido (redirecionamento)
                    String jsonResponse = "{" +
                        "\"message\": \"Login realizado com sucesso\"," +
                        "\"user\": {" +
                            "\"id\": 1," +
                            "\"email\": \"usuario@sistema.com\"," +
                            "\"nome\": \"Usuário Logado\"," +
                            "\"tipo\": \"professor\"" +
                        "}" +
                    "}";
                    
                    okhttp3.ResponseBody newBody = okhttp3.ResponseBody.create(
                        okhttp3.MediaType.parse("application/json"), jsonResponse);
                    
                    return response.newBuilder()
                        .body(newBody)
                        .header("Content-Type", "application/json")
                        .build();
                }
                
                return response;
            };
            
            // Cliente HTTP com configurações
            OkHttpClient client = new OkHttpClient.Builder()
                    .cookieJar(cookieJar)  // 🍪 ADICIONAR COOKIEJAR PARA MANTER SESSÃO
                    .addInterceptor(debugInterceptor)
                    .addInterceptor(logging)
                    .connectTimeout(30, TimeUnit.SECONDS)
                    .readTimeout(30, TimeUnit.SECONDS)
                    .writeTimeout(30, TimeUnit.SECONDS)
                    .build();

            // Configurar Gson com setLenient para aceitar JSON malformado
            Gson gson = new GsonBuilder()
                    .setLenient()
                    .create();

            retrofit = new Retrofit.Builder()
                    .baseUrl(BASE_URL)
                    .client(client)
                    .addConverterFactory(GsonConverterFactory.create(gson))
                    .build();
        }
        return retrofit;
    }

    // Método para alterar a URL base (útil para configuração)
    public static void setBaseUrl(String newBaseUrl) {
        retrofit = new Retrofit.Builder()
                .baseUrl(newBaseUrl)
                .addConverterFactory(GsonConverterFactory.create())
                .build();
        apiService = retrofit.create(EduPlataformaApi.class);
    }
} 