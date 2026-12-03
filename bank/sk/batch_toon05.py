# Toon batch 05 for sk (3 Dec, 08:17 run), episodes 10-11 of "അഞ്ജലിയുടെ ഐഡിയ" (ep 9 teased "ഗ്രാന്റിന്റെ അടുത്ത പടി"). Facts only from topics.FACTS_SK.
# 3D angles of FACTS_SK are all used (batches 01-07); the series carries the remaining facts. Never grant amounts, never promise selection.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
SER = "അഞ്ജലിയുടെ ഐഡിയ"

toon("mx10", "kerala_registered", "B", {"A": "അഞ്ജലി", "B": "അപ്പൂപ്പൻ", "C": "കിരൺ"}, "ഐഡിയ ഗ്രാന്റ് കഴിഞ്ഞു.\n\"അടുത്തത് മുഴുവനും\nപുതിയ പണം!\"", [
 ("C", "അഞ്ജലീ, ഐഡിയ ഗ്രാന്റ് തീർന്നു. ഇനി പ്രൊഡക്ട് ഗ്രാന്റിന് അപേക്ഷിക്കാം. അത് മുഴുവനും പുതിയ പണമല്ലേ?"),
 ("A", "അപ്പൂപ്പാ, ഓരോ ഗ്രാന്റും വേറെ വേറെ മുഴുവൻ കിട്ടുമോ?"),
 ("B", "ഇല്ല മോളേ. കെഎസ്‌യുഎമ്മിന്റെ ഇന്നൊവേഷൻ ഗ്രാന്റുകൾക്ക് മൊത്തം ഒരു പരിധിയുണ്ട്. പിന്നീടുള്ളത് അതിന്റെ ബാക്കി മാത്രം."),
 ("A", "സ്വന്തം പണം എത്ര വേണം?"),
 ("B", "മാർജിൻ മണി, അതായത് നിന്റെ സ്വന്തം പങ്ക്. ഐഡിയ ഗ്രാന്റിൽ പത്ത് ശതമാനം മുതൽ, സ്കെയിൽ-അപ്പിൽ പകുതി വരെ.")],
 dict(title="അടുത്ത ഗ്രാന്റിന് മുമ്പ്", rows=[("മൊത്തം പരിധി", "എല്ലാ ഗ്രാന്റിനും ഒന്ന്"), ("അടുത്ത ഗ്രാന്റ്", "ബാക്കി മാത്രം"), ("മാർജിൻ മണി", "ഘട്ടം കൂടുമ്പോൾ കൂടും")], total=("ബജറ്റ്", "സ്വന്തം പങ്ക് ആദ്യം")),
 ["ഇതുവരെ കിട്ടിയത് മൊത്തം പരിധിയിൽ നിന്ന് കുറച്ച് കണക്കാക്കുക.", "അടുത്ത ഘട്ടത്തിലെ സ്വന്തം പങ്ക് ഇപ്പോഴേ മാറ്റിവെക്കുക."],
 "അടുത്ത ഗ്രാന്റ്\nബാക്കി മാത്രം", topics.CTA_GRANT, mentor="B", series=SER, ep=10, next="സീഡ് ഫണ്ട്: സമ്മാനമോ ലോണോ?", scene="office", theme="faq",
 cap_ml="ഓരോ KSUM (കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ) ഗ്രാന്റും വേറെ മുഴുവനായി കിട്ടും എന്ന് കരുതിയോ? ഇന്നൊവേഷൻ ഗ്രാന്റുകൾക്ക് മൊത്തം ഒരു പരിധിയുണ്ട്, പിന്നീടുള്ളത് ബാക്കി മാത്രം; മാർജിൻ മണി (സ്വന്തം പങ്ക്) ഐഡിയ ഗ്രാന്റിൽ 10% മുതൽ സ്കെയിൽ-അപ്പിൽ 50% വരെ. നിങ്ങളുടെ അടുത്ത ഘട്ടം ഏതാ?",
 cap_en="Expecting each KSUM (Kerala Startup Mission) grant in full on its own? The innovation grants share one overall cap, so later grants pay only the balance; margin money (your own share) rises from 10% for the idea grant up to 50% for scale-up. Which stage is next for you?",
 cap_mg="Oro KSUM (Kerala Startup Mission) grant-um vere muzhuvanaayi kittum ennu karuthiyo? Innovation grants-inu mottham oru paridhi undu, pinneedullathu baakki maathram; margin money (swantham panku) idea grant-il 10% muthal scale-up-il 50% vare. Ningalude adutha ghattam ethaa?")

toon("mx11", "kerala_registered", "A", {"A": "അഞ്ജലി", "B": "അപ്പൂപ്പൻ", "C": "കിരൺ"}, "\"സീഡ് ഫണ്ട് കിട്ടിയാൽ\nതിരിച്ചു കൊടുക്കേണ്ട,\nസർക്കാർ പണമല്ലേ\"", [
 ("C", "അഞ്ജലീ, കെഎസ്‌യുഎം സീഡ് ഫണ്ട് കിട്ടിയാൽ രക്ഷപ്പെട്ടു. സർക്കാർ പണമല്ലേ, തിരിച്ചു കൊടുക്കേണ്ടല്ലോ."),
 ("A", "അപ്പൂപ്പാ, സീഡ് ഫണ്ടും ഗ്രാന്റ് പോലെ തന്നെയാണോ?"),
 ("B", "അല്ല. കെഎസ്‌യുഎമ്മിന്റെ സീഡ് ഫണ്ട് സോഫ്റ്റ് ലോൺ ആണ്. എളുപ്പ നിബന്ധനയുള്ള ലോൺ, എങ്കിലും തിരിച്ചടയ്ക്കണം."),
 ("C", "അപ്പോ സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ടോ?"),
 ("B", "അത് 2026 മെയ് 31-ന് പുതിയ അപേക്ഷകൾ നിർത്തി. പഴയ വീഡിയോ കണ്ട് ഓടരുത്, ഔദ്യോഗിക പേജ് നോക്കണം.")],
 dict(title="ഫണ്ട് എന്ന വാക്ക്", rows=[("ഇന്നൊവേഷൻ ഗ്രാന്റ്", "ഘട്ടങ്ങളായി, കണക്കോടെ"), ("കെഎസ്‌യുഎം സീഡ് ഫണ്ട്", "സോഫ്റ്റ് ലോൺ"), ("സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട്", "പുതിയ അപേക്ഷ ഇല്ല")], total=("ആദ്യം ചോദിക്കുക", "ഗ്രാന്റോ ലോണോ?")),
 ["ലോൺ ആണെങ്കിൽ തിരിച്ചടവ് പ്ലാനിൽ എഴുതുക.", "തീയതിയുള്ള ഔദ്യോഗിക പേജ് മാത്രം വിശ്വസിക്കുക."],
 "ലോണിന് സമ്മാനത്തിന്റെ\nപേര് ഇടരുത്", topics.CTA_KSUM, mentor="B", series=SER, ep=11, next="അപേക്ഷയിലെ ആദ്യ വരി", scene="office", theme="faq",
 cap_ml="KSUM സീഡ് ഫണ്ട് തിരിച്ചു കൊടുക്കേണ്ടാത്ത പണമാണെന്ന് കരുതിയോ? അത് സോഫ്റ്റ് ലോൺ ആണ് (എളുപ്പ നിബന്ധനയുള്ള ലോൺ, തിരിച്ചടയ്ക്കണം). സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട് സ്കീം (SISFS) 2026 മെയ് 31-ന് പുതിയ അപേക്ഷകൾ നിർത്തി. നിങ്ങൾ നോക്കുന്നത് ഗ്രാന്റോ ലോണോ?",
 cap_en="Think the KSUM seed fund never has to be paid back? It is a soft loan (a loan on easier terms, still repaid). The Startup India Seed Fund Scheme (SISFS) closed to new applications on 31 May 2026. Are you looking at a grant or a loan?",
 cap_mg="KSUM seed fund thirichu kodukkendaatha panamaanennu karuthiyo? Athu soft loan aanu (eluppa nibandhanayulla loan, thirichadaykkanam). Startup India Seed Fund Scheme (SISFS) 2026 May 31-nu puthiya apekshakal nirthi. Ningal nokkunnathu grant-o loan-o?")
