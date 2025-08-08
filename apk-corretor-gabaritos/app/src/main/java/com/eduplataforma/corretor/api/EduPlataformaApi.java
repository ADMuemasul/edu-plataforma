package com.eduplataforma.corretor.api;

import retrofit2.Call;
import retrofit2.http.Body;
import retrofit2.http.Field;
import retrofit2.http.FormUrlEncoded;
import retrofit2.http.GET;
import retrofit2.http.POST;
import retrofit2.http.Query;
import com.google.gson.JsonObject;

public interface EduPlataformaApi {

    @FormUrlEncoded
    @POST("login")
    Call<LoginResponse> login(
            @Field("email") String email,
            @Field("password") String password
    );

    @POST("auth/login") 
    Call<LoginResponse> authLogin(
            @Body LoginRequest loginRequest
    );

    @GET("auth/test-session")
    Call<Object> testSession();

    @GET("api/escolas")
    Call<EscolasResponse> getEscolas(
            @Query("page") int page,
            @Query("per_page") int perPage
    );

    @GET("api/turmas")
    Call<TurmasResponse> getTurmas(
            @Query("escola_id") int escolaId,
            @Query("page") int page,
            @Query("per_page") int perPage
    );

    @GET("api/cadernos")
    Call<CadernosResponse> getCadernos();

    // Endpoint para enviar resultados via QR Code
    @POST("api/resultados/scan-qr")
    Call<JsonObject> enviarResultadoScanQR(@Body JsonObject requestData);
} 