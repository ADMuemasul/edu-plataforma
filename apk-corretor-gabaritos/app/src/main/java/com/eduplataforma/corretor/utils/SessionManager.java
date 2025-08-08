package com.eduplataforma.corretor.utils;

import android.content.Context;
import android.content.SharedPreferences;
import com.eduplataforma.corretor.models.Usuario;

public class SessionManager {
    private static final String PREF_NAME = "edu_plataforma_session";
    private static final String KEY_USER_ID = "user_id";
    private static final String KEY_USER_EMAIL = "user_email";
    private static final String KEY_USER_NOME = "user_nome";
    private static final String KEY_USER_TIPO = "user_tipo";
    private static final String KEY_IS_LOGGED_IN = "is_logged_in";

    private SharedPreferences prefs;
    private SharedPreferences.Editor editor;

    public SessionManager(Context context) {
        prefs = context.getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE);
        editor = prefs.edit();
    }

    public void saveUser(Usuario user) {
        editor.putInt(KEY_USER_ID, user.getId());
        editor.putString(KEY_USER_EMAIL, user.getEmail());
        editor.putString(KEY_USER_NOME, user.getNome());
        editor.putString(KEY_USER_TIPO, user.getTipo());
        editor.putBoolean(KEY_IS_LOGGED_IN, true);
        editor.apply();
    }

    public Usuario getUser() {
        if (isLoggedIn()) {
            Usuario user = new Usuario();
            user.setId(prefs.getInt(KEY_USER_ID, 0));
            user.setEmail(prefs.getString(KEY_USER_EMAIL, ""));
            user.setNome(prefs.getString(KEY_USER_NOME, ""));
            user.setTipo(prefs.getString(KEY_USER_TIPO, ""));
            return user;
        }
        return null;
    }

    public boolean isLoggedIn() {
        return prefs.getBoolean(KEY_IS_LOGGED_IN, false);
    }

    public void logout() {
        editor.clear();
        editor.apply();
    }
} 