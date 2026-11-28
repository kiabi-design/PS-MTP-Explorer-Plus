from pathlib import Path

def replace_once(path, old, new):
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{path}: expected one exact match, found {count}; no commit created")
    p.write_text(text.replace(old, new, 1), encoding="utf-8")

replace_once("src/ps4/preferences.h",
    "enum {PSMTP_THEME_LIGHT=0,PSMTP_THEME_DARK,PSMTP_THEME_CLASSIC,PSMTP_THEME_COUNT};",
    "enum {PSMTP_THEME_LIGHT=0,PSMTP_THEME_DARK,PSMTP_THEME_CLASSIC,PSMTP_THEME_GLASS,PSMTP_THEME_COUNT};")

replace_once("src/ps4/preferences.c",
    'if(field(&cursor,"version=",5,&version) || version<1 ||',
    'if(field(&cursor,"version=",6,&version) || version<1 ||')
replace_once("src/ps4/preferences.c",
    '}else if(version==5 && field(&cursor,"theme=",PSMTP_THEME_COUNT-1,&theme))return MTP_PROTOCOL;',
    '}else if(version>=5 && field(&cursor,"theme=",PSMTP_THEME_COUNT-1,&theme))return MTP_PROTOCOL;')
replace_once("src/ps4/preferences.c",
    'n=snprintf(bytes,sizeof(bytes),"version=5\\nlist_view=%d\\nsort_mode=%d\\nspeed_boost=%d\\ninstall_mode=%d\\ntheme=%d\\n",',
    'n=snprintf(bytes,sizeof(bytes),"version=6\\nlist_view=%d\\nsort_mode=%d\\nspeed_boost=%d\\ninstall_mode=%d\\ntheme=%d\\n",')

replace_once("src/ps4/ui_draw.c",
    "    if(r-g>17 || g-r>17 || r-b>17 || b-r>17 || r<15)return c;\n    if(r<95){",
    "    if(r-g>17 || g-r>17 || r-b>17 || b-r>17 || r<15)return c;\n    if(theme==PSMTP_THEME_GLASS) {\n        if(c==UI_WHITE)return UI_RGB(239,246,250);\n        if(r<95)return UI_RGB(r*3/4,g*3/4+5,b*3/4+12);\n        if(r<190)return UI_RGB(r-13,g-5,b+10>255?255:b+10);\n        return UI_RGB(r,g<246?g+7:255,b<250?b+5:255);\n    }\n    if(r<95){")
replace_once("src/ps4/ui_draw.c",
    "static void reference_backdrop(int settings) {\n    int dark=theme==PSMTP_THEME_DARK;\n    uint32_t edge=dark?UI_RGB(35,39,51):UI_RGB(73,75,90);",
    "static void reference_backdrop(int settings) {\n    int dark=theme==PSMTP_THEME_DARK || theme==PSMTP_THEME_GLASS;\n    uint32_t edge=theme==PSMTP_THEME_GLASS?UI_RGB(49,91,112):dark?UI_RGB(35,39,51):UI_RGB(73,75,90);")
replace_once("src/ps4/ui_draw.c",
    "void ui_explorer_card(unsigned card,int x,int y,int w,int h,int radius,int selected){\n    const uint32_t *colors=theme==PSMTP_THEME_DARK?dark_cards[card]:light_cards[card];\n    uint32_t border=selected?UI_RGB(246,244,250):theme==PSMTP_THEME_DARK?UI_RGB(54,55,67):UI_RGB(91,93,109);",
    "void ui_explorer_card(unsigned card,int x,int y,int w,int h,int radius,int selected){\n    int dark=theme==PSMTP_THEME_DARK || theme==PSMTP_THEME_GLASS;\n    const uint32_t *colors=dark?dark_cards[card]:light_cards[card];\n    uint32_t border=selected?UI_RGB(224,247,255):theme==PSMTP_THEME_GLASS?UI_RGB(75,145,174):dark?UI_RGB(54,55,67):UI_RGB(91,93,109);")

replace_once("src/ps4/console_render.c",
    "        [PSMTP_THEME_CLASSIC]=UI_RGB(68,56,58)\n    };\n    static const uint32_t edge[PSMTP_THEME_COUNT]={\n        [PSMTP_THEME_LIGHT]=UI_RGB(153,143,163),[PSMTP_THEME_DARK]=UI_RGB(113,102,127),\n        [PSMTP_THEME_CLASSIC]=UI_RGB(132,110,112)",
    "        [PSMTP_THEME_CLASSIC]=UI_RGB(68,56,58),[PSMTP_THEME_GLASS]=UI_RGB(35,65,82)\n    };\n    static const uint32_t edge[PSMTP_THEME_COUNT]={\n        [PSMTP_THEME_LIGHT]=UI_RGB(153,143,163),[PSMTP_THEME_DARK]=UI_RGB(113,102,127),\n        [PSMTP_THEME_CLASSIC]=UI_RGB(132,110,112),[PSMTP_THEME_GLASS]=UI_RGB(91,171,202)")
replace_once("src/ps4/console_render.c",
    'static const char *const themes[PSMTP_THEME_COUNT]={"Light","Dark","Classic"};',
    'static const char *const themes[PSMTP_THEME_COUNT]={"Light","Dark","Classic","Glass"};')
replace_once("src/ps4/console_render.c",
    "                int x=752+option*116;\n                int active_theme=option==panel->theme;\n                int focused=chosen && option==panel->theme_choice;\n                if(active_theme || focused)ui_box(x,y+22,106,46,6,active_theme?RGB(58,55,60):0,focused?WHITE:LINE,focused?3:1);\n                ui_center(x,y+27,25,106,themes[option],active_theme || focused?WHITE:MUTED);",
    "                int x=744+option*94;\n                int active_theme=option==panel->theme;\n                int focused=chosen && option==panel->theme_choice;\n                if(active_theme || focused)ui_box(x,y+22,88,46,6,active_theme?RGB(58,55,60):0,focused?WHITE:LINE,focused?3:1);\n                ui_center(x,y+27,25,88,themes[option],active_theme || focused?WHITE:MUTED);")

print("All Phase 1 replacements applied successfully.")
