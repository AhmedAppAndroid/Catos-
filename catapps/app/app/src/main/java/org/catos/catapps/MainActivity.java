package org.catos.catapps;

import android.app.Activity;
import android.graphics.Color;
import android.graphics.Typeface;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;

public final class MainActivity extends Activity {
    private final int background = Color.rgb(13, 19, 29);
    private final int panel = Color.rgb(25, 35, 49);
    private final int accent = Color.rgb(89, 220, 196);
    private final int primary = Color.rgb(241, 245, 249);
    private final int secondary = Color.rgb(166, 180, 198);

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setStatusBarColor(background);
        getWindow().setNavigationBarColor(background);
        getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR & 0);
        ScrollView scroll = new ScrollView(this);
        scroll.setBackgroundColor(background);
        LinearLayout page = new LinearLayout(this);
        page.setOrientation(LinearLayout.VERTICAL);
        page.setPadding(dp(22), dp(30), dp(22), dp(28));
        scroll.addView(page);

        TextView title = text("CATAPPS", 30, primary, true);
        page.addView(title);
        TextView subtitle = text("The app catalog for CATOS 17", 15, accent, false);
        LinearLayout.LayoutParams subParams = params(-2, -2);
        subParams.topMargin = dp(6);
        page.addView(subtitle, subParams);
        TextView note = text("Catalog preview • Android 17 • x86_64", 12, secondary, false);
        LinearLayout.LayoutParams noteParams = params(-2, -2);
        noteParams.topMargin = dp(14);
        page.addView(note, noteParams);

        try {
            InputStream in = getAssets().open("catalog.json");
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            byte[] buffer = new byte[2048];
            int count;
            while ((count = in.read(buffer)) != -1) out.write(buffer, 0, count);
            in.close();
            JSONObject catalog = new JSONObject(out.toString(StandardCharsets.UTF_8.name()));
            JSONArray apps = catalog.getJSONArray("apps");
            for (int i = 0; i < apps.length(); i++) {
                JSONObject item = apps.getJSONObject(i);
                addCard(page, item.optString("name"), item.optString("description"),
                        item.optString("status", "planned"));
            }
        } catch (Exception e) {
            addCard(page, "Catalog unavailable", "The bundled CatApps catalog could not be read.", "error");
        }

        TextView footer = text("CATOS 17 • CatApps 1.0", 12, secondary, false);
        LinearLayout.LayoutParams footerParams = params(-2, -2);
        footerParams.topMargin = dp(22);
        page.addView(footer, footerParams);
        setContentView(scroll);
    }

    private void addCard(LinearLayout parent, String name, String description, String status) {
        LinearLayout card = new LinearLayout(this);
        card.setOrientation(LinearLayout.VERTICAL);
        card.setPadding(dp(16), dp(14), dp(16), dp(14));
        card.setBackgroundColor(panel);
        LinearLayout.LayoutParams cardParams = params(-1, -2);
        cardParams.topMargin = dp(12);
        parent.addView(card, cardParams);

        card.addView(text(name, 18, primary, true));
        TextView desc = text(description, 13, secondary, false);
        LinearLayout.LayoutParams descParams = params(-1, -2);
        descParams.topMargin = dp(7);
        card.addView(desc, descParams);

        String label;
        if ("upstream-app".equals(status)) label = "AVAILABLE IN BASE SYSTEM";
        else if ("error".equals(status)) label = "UNAVAILABLE";
        else label = "COMING SOON";
        TextView state = text(label, 11, accent, true);
        LinearLayout.LayoutParams stateParams = params(-2, -2);
        stateParams.topMargin = dp(12);
        card.addView(state, stateParams);
    }

    private TextView text(String value, int size, int color, boolean bold) {
        TextView view = new TextView(this);
        view.setText(value);
        view.setTextSize(size);
        view.setTextColor(color);
        if (bold) view.setTypeface(Typeface.DEFAULT, Typeface.BOLD);
        return view;
    }

    private LinearLayout.LayoutParams params(int width, int height) {
        return new LinearLayout.LayoutParams(width, height);
    }

    private int dp(int value) {
        return Math.round(value * getResources().getDisplayMetrics().density);
    }
}
