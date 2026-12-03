# acc batch 06 (3 Dec, 08:17 slot): curriculum angles 1 + 5 in a new situation (cash-only sales are not a nil month). Facts only from topics.FACTS_ACC.
# FACTS_ACC angles are nearly all covered (batches 01-05, tips, toon eps 1-12). No fixed due dates, no tax amounts, no fees of ours.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_ITR, CTA_ACCOUNTS = topics.CTA_ITR, topics.CTA_ACCOUNTS

# faq: a juice shop sells only for cash in the rainy months and plans nil returns because the bank shows nothing
duo("acd019", "nil_filer", "A", "juiceshop", "\"ബാങ്കിൽ ഒന്നും\nവന്നില്ല, അപ്പോ\nനിൽ റിട്ടേൺ\"", [
 ("A","wide","നൗഷാദേ, മഴക്കാലത്ത് ജ്യൂസ് മുഴുവൻ കാശിനാ വിറ്റത്. ബാങ്കിൽ ഒന്നും വന്നില്ല. അപ്പോ ജിഎസ്ടി നിൽ റിട്ടേൺ കൊടുത്താൽ പോരേ?"),
 ("V","V","റസിയേ, നിൽ റിട്ടേൺ എന്നാൽ ആ മാസം ഒരു വിൽപനയും ഇല്ല എന്ന്. കാശിന് വിറ്റതും വിൽപന തന്നെ."),
 ("A","A","പക്ഷേ ബാങ്കിൽ കണക്കില്ലല്ലോ."),
 ("V","wide","അതുകൊണ്ടാ ഓരോ വരവും ബുക്കിൽ എഴുതേണ്ടത്. കാശായാലും ക്യുആർ ആയാലും, ബിൽ ആയാലും."),
 ("A","A","അപ്പോ മഴ കുറച്ചത് കച്ചവടം, കണക്കല്ല."),
 ("V","wide","കാശിനും കണക്കുണ്ട്, ബാങ്ക് കാണാത്തതിനും.")],
 "കാശിനും കണക്കുണ്ട്,\nബാങ്ക് കാണാത്തതിനും", CTA_ACCOUNTS, theme="faq",
 cap_ml="കാശിന് മാത്രം വിറ്റ മാസം ജിഎസ്ടി നിൽ റിട്ടേൺ കൊടുക്കാമെന്ന് കരുതിയോ? നിൽ റിട്ടേൺ ഒരു വിൽപനയും ഇല്ലാത്ത മാസത്തിനാണ്; കാശിന് വിറ്റതും വിൽപന തന്നെ. കാശായാലും ക്യുആർ ആയാലും ഓരോ വരവും ബുക്കിൽ എഴുതുക. നിങ്ങളുടെ കാശ് വിൽപന എവിടെ എഴുതുന്നു?",
 cap_en="Planning a nil GST return for a month you sold only for cash? A nil return is for a month with no sales at all; cash sales are still sales. Write every receipt in the books, cash or QR. Where do you record your cash sales?",
 cap_mg="Cash-inu maathram vitta maasam GST nil return kodukkaamennu karuthiyo? Nil return oru vilpanayum illaatha maasathinaanu; cash-inu vittathum vilpana thanne. Cash aayaalum QR aayaalum oro varavum book-il ezhuthuka. Ningalude cash vilpana evide ezhuthunnu?")
