# acc tips 04 (30 Nov, 12:17 slot): tip reel as a duo3d scene. theme="tip". Facts only from topics.FACTS_ACC (curriculum angle 7).
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_ITR, CTA_ACCOUNTS = topics.CTA_ITR, topics.CTA_ACCOUNTS

# tip (explainer): "What is a Tax Year?" the Income-tax Act, 2025 replaced the 1961 Act from 1 Apr 2026
duo("act005", "freelancer_itr", "B", "canteen", "പഴയ നോട്ടിലെ\nസെക്ഷൻ നമ്പർ\nഇനി ശരിയാകണമെന്നില്ല", [
 ("V","wide","ആതിരേ, ഇന്റർനെറ്റിൽ ഒരു വീഡിയോയിൽ കണ്ട ടാക്സ് സെക്ഷൻ നമ്പർ കുറിച്ചുവെച്ചിട്ടുണ്ട്. അത് മതിയല്ലോ?"),
 ("A","A","അമലേ, 2026 ഏപ്രിൽ 1 മുതൽ പഴയ 1961-ലെ നിയമത്തിന് പകരം ഇൻകം ടാക്സ് ആക്ട്, 2025 വന്നു. സെക്ഷൻ നമ്പറുകൾ മാറി."),
 ("V","V","പിന്നെ ടാക്സ് ഇയർ എന്ന് കേട്ടു. അതെന്താ?"),
 ("A","A","വരുമാനം ഉണ്ടാക്കുന്ന വർഷത്തിന് പുതിയ നിയമത്തിലെ പേര്. പഴയ നോട്ട് കാണിച്ച് ഇപ്പോഴത്തെ നമ്പർ ടീമിനോട് ചോദിക്ക്."),
 ("V","wide","നിയമം പുതിയത്, നോട്ട് പഴയത്. ആദ്യം നോട്ട് പുതുക്കണം.")],
 "പുതിയ നിയമം,\nപുതിയ നമ്പറുകൾ", CTA_ITR, theme="tip",
 cap_ml="2026 ഏപ്രിൽ 1 മുതൽ ഇൻകം ടാക്സ് ആക്ട്, 2025 ആണ് (പഴയ 1961-ലെ നിയമത്തിന് പകരം). പുതിയ സെക്ഷൻ നമ്പറുകളും 'ടാക്സ് ഇയർ' എന്ന വാക്കും വന്നു: വരുമാനം ഉണ്ടാക്കുന്ന വർഷത്തിന്റെ പുതിയ പേര്. പഴയ വീഡിയോയിലെയോ നോട്ടിലെയോ സെക്ഷൻ നമ്പർ ഇപ്പോൾ ശരിയാകണമെന്നില്ല. നിങ്ങൾ ഏത് നമ്പറാണ് കുറിച്ചുവെച്ചത്?",
 cap_en="From 1 Apr 2026 the Income-tax Act, 2025 replaced the 1961 Act, with new section numbers and the term 'Tax Year' (the year your income is earned). A section number from an old video or note may no longer be right. Which number did you note down?",
 cap_mg="2026 April 1 muthal Income-tax Act, 2025 aanu (pazhaya 1961-ile niyamathinu pakaram). Puthiya section numbers-um 'Tax Year' enna vaakkum vannu: varumaanam undaakkunna varshathinte puthiya peru. Pazhaya video-yileyo note-ileyo section number ippol shariyaakanamennilla. Ningal ethu number aanu kurichuvechathu?")
