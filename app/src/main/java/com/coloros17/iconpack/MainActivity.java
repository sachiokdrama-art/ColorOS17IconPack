package com.coloros17.iconpack;

import android.app.Activity;
import android.content.*;
import android.content.pm.ResolveInfo;
import java.io.*;
import java.util.List;
import android.os.Bundle;
import android.view.*;
import android.widget.*;

public class MainActivity extends Activity {
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        final String[] names = getResources().getStringArray(R.array.icon_names);
        final float d = getResources().getDisplayMetrics().density;
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(0xFFF5F6FA);
        TextView t = new TextView(this);
        t.setText("ColorOS 17 Icon Pack\n" + names.length + " ikon • Android 8.0+\nTerapkan lewat Nova, Lawnchair, Smart Launcher, dll → Pengaturan → Icon Pack.");
        t.setTextSize(15); t.setTextColor(0xFF222222);
        t.setPadding((int)(16*d),(int)(16*d),(int)(16*d),(int)(8*d));
        root.addView(t);
        Button req = new Button(this);
        req.setText("Salin daftar aplikasi (Icon Request)");
        req.setOnClickListener(v -> copyMissingApps());
        root.addView(req);
        GridView g = new GridView(this);
        g.setNumColumns(5);
        g.setClipToPadding(false);
        g.setPadding((int)(8*d),0,(int)(8*d),(int)(8*d));
        g.setAdapter(new BaseAdapter() {
            public int getCount() { return names.length; }
            public Object getItem(int i) { return names[i]; }
            public long getItemId(int i) { return i; }
            public View getView(int i, View v, ViewGroup p) {
                ImageView iv = (ImageView) v;
                if (iv == null) {
                    iv = new ImageView(MainActivity.this);
                    int s = (int)(56*d);
                    iv.setLayoutParams(new AbsListView.LayoutParams(s + (int)(16*d), s + (int)(16*d)));
                    iv.setPadding((int)(8*d),(int)(8*d),(int)(8*d),(int)(8*d));
                }
                iv.setImageResource(getResources().getIdentifier(names[i], "drawable", getPackageName()));
                return iv;
            }
        });
        g.setOnItemClickListener((a, v, i, id) -> Toast.makeText(this, names[i], Toast.LENGTH_SHORT).show());
        root.addView(g, new LinearLayout.LayoutParams(-1, 0, 1f));
        // edge-to-edge aman untuk Android 15+
        root.setOnApplyWindowInsetsListener((v, ins) -> {
            v.setPadding(ins.getSystemWindowInsetLeft(), ins.getSystemWindowInsetTop(), ins.getSystemWindowInsetRight(), ins.getSystemWindowInsetBottom());
            return ins;
        });
        setContentView(root);
    }

    // Kumpulkan app terpasang yang belum ada di appfilter -> salin ke clipboard (tempel ke tools/apps.csv di GitHub)
    private void copyMissingApps() {
        try {
            InputStream in = getAssets().open("appfilter.xml");
            ByteArrayOutputStream bo = new ByteArrayOutputStream();
            byte[] buf = new byte[8192]; int n;
            while ((n = in.read(buf)) > 0) bo.write(buf, 0, n);
            String filter = bo.toString("UTF-8");
            Intent i = new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER);
            List<ResolveInfo> list = getPackageManager().queryIntentActivities(i, 0);
            StringBuilder sb = new StringBuilder(); int c = 0;
            for (ResolveInfo r : list) {
                String comp = r.activityInfo.packageName + "/" + r.activityInfo.name;
                if (comp.startsWith(getPackageName())) continue;
                if (!filter.contains("{" + comp + "}")) { sb.append(comp).append('\n'); c++; }
            }
            ClipboardManager cm = (ClipboardManager) getSystemService(CLIPBOARD_SERVICE);
            cm.setPrimaryClip(ClipData.newPlainText("apps", sb.toString()));
            Toast.makeText(this, c + " aplikasi disalin. Tempel ke tools/apps.csv di GitHub.", Toast.LENGTH_LONG).show();
        } catch (Exception e) {
            Toast.makeText(this, "Gagal: " + e, Toast.LENGTH_LONG).show();
        }
    }
}
