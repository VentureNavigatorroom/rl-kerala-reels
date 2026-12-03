# nda tips 04 (3 Dec, tips helper): theme="tip", 3D scenes. Facts only from topics.FACTS_NDA (define confidential information;
# exclusions: already public, independently developed). New angles: the receiver keeps dated proof of what it built before;
# what the definition leaves out (things said or shown in a meeting) may not be covered. General information, not legal advice. No fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("ndt013", "freelancer_nda", "A", "library", "എന്റെ ആപ്പ് പണ്ടേ ഉള്ളത്.\nക്ലയന്റിന്റെ എൻഡിഎ\nഇന്ന് ഒപ്പിടണം", [
 ("V","wide","ഷൈനീ, ഒരു ക്ലയന്റ് അവരുടെ ബില്ലിംഗ് സോഫ്റ്റ്‌വെയർ പ്ലാൻ കാണിക്കും മുമ്പ് എൻഡിഎ ഒപ്പിടാൻ പറഞ്ഞു. എന്റെ സ്വന്തം ആപ്പ് പകുതി റെഡിയാ."),
 ("A","A","ഫെബിനേ, എൻഡിഎ എന്നാൽ രഹസ്യം സൂക്ഷിക്കാനുള്ള കരാർ. നല്ല എൻഡിഎയിൽ ഒരു ഒഴിവുണ്ട്: നീ സ്വതന്ത്രമായി ഉണ്ടാക്കിയത് അതിൽ പെടില്ല."),
 ("V","V","അത് ഞാൻ എങ്ങനെ കാണിക്കും?"),
 ("A","wide","ഒപ്പിടും മുമ്പ് ആ ഒഴിവ് എഴുതിയിട്ടുണ്ടോ എന്ന് നോക്ക്. ഇതുവരെ ചെയ്ത കോഡും ഡിസൈനും തീയതിയോടെ സൂക്ഷിക്ക്."),
 ("V","V","അപ്പോ എന്റെ പഴയ പണി എന്റേത്, അവരുടെ രഹസ്യം അവരുടേത്."),
 ("A","wide","പഴയ പണിക്ക് തീയതി, പുതിയ രഹസ്യത്തിന് എൻഡിഎ.")],
 "പഴയ പണിക്ക് തീയതി,\nപുതിയ രഹസ്യത്തിന്\nഎൻഡിഎ", topics.CTA_NDA, theme="tip", names=("ഷൈനി", "ഫെബിൻ"),
 cap_ml="സ്വന്തം ആപ്പ് പണിയുന്ന ഫ്രീലാൻസർക്ക് ക്ലയന്റിന്റെ എൻഡിഎ (രഹസ്യം സൂക്ഷിക്കാനുള്ള കരാർ) വന്നോ? നിങ്ങൾ സ്വതന്ത്രമായി ഉണ്ടാക്കിയത് ഒഴിവാക്കുന്ന വരി അതിലുണ്ടോ എന്ന് ഒപ്പിടും മുമ്പ് നോക്കുക, ഇതുവരെ ചെയ്ത പണി തീയതിയോടെ സൂക്ഷിക്കുക. പൊതുവായ വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ എൻഡിഎയിൽ ഈ ഒഴിവുണ്ടോ?",
 cap_en="A freelancer building your own app and a client sends an NDA (non-disclosure agreement)? Before signing, check it excludes what you develop independently, and keep your earlier work with dates. General information, not legal advice. Does your NDA have that exclusion?",
 cap_mg="Swantham app paniyunna freelancer-kku client-inte NDA (rahasyam sookshikkaanulla karaar) vanno? Ningal swathanthramaayi undaakkiyathu ozhivaakkunna vari athilundo ennu oppidum munpu nokkuka, ithuvare cheytha pani theeyathiyode sookshikkuka. Pothuvaaya vivaram maathram, niyamopadeshamalla. Ningalude NDA-yil ee ozhivundo?")

duo("ndt014", "vendor_supplier", "B", "rooftop", "എൻഡിഎ: \"എഴുതി തന്നത്\nരഹസ്യം\". വാക്കാൽ\nപറഞ്ഞതോ?", [
 ("A","wide","ആൽബിനേ, ഫാക്ടറി സന്ദർശനത്തിൽ നമ്മുടെ സോപ്പ് കൂട്ടിന്റെ രീതി ഞാൻ വാക്കാൽ പറഞ്ഞുകൊടുത്തു. എൻഡിഎ ഒപ്പിട്ടതാ, സേഫ് അല്ലേ?"),
 ("V","V","ഡെൽനേ, എൻഡിഎ, അതായത് രഹസ്യ കരാറിൽ, ഏതാണ് രഹസ്യം എന്ന നിർവചനം വായിച്ചോ? സംരക്ഷണം അത്രയേ ഉള്ളൂ."),
 ("A","A","അതിൽ ഒരു വരി: രഹസ്യം എന്ന് എഴുതി നൽകിയ രേഖകൾ."),
 ("V","wide","എങ്കിൽ വാക്കാൽ പറഞ്ഞതും നേരിൽ കാണിച്ചതും അതിൽ പെടുമോ എന്ന് സംശയമാണ്. ഇനി ഒപ്പിടുന്നതിൽ അവയും പേരെടുത്ത് ചേർക്ക്."),
 ("A","A","ഇതിന്റെ കാര്യം ഒരു വക്കീലിനോട് ചോദിക്കാം. അടുത്ത തവണ പറയും മുമ്പ് വായിക്കും."),
 ("V","wide","നിർവചനത്തിൽ ഇല്ലാത്തത് സംരക്ഷണത്തിലും ഇല്ല.")],
 "നിർവചനത്തിൽ ഇല്ലാത്തത്\nസംരക്ഷണത്തിലും ഇല്ല", topics.CTA_SECRET, theme="tip", names=("ഡെൽന", "ആൽബിൻ"),
 cap_ml="എൻഡിഎ (രഹസ്യ കരാർ) സംരക്ഷിക്കുന്നത് അതിൽ രഹസ്യം എന്ന് നിർവചിച്ചത് മാത്രം. നിർവചനം എഴുതിയ രേഖകൾ മാത്രമാണെങ്കിൽ, മീറ്റിംഗിൽ പറഞ്ഞതും നേരിൽ കാണിച്ചതും പെടുമോ എന്ന് സംശയം വരാം. ഒപ്പിടും മുമ്പ് അവയും ചേർക്കുക. പൊതുവായ വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ എൻഡിഎയിലെ നിർവചനം വായിച്ചിട്ടുണ്ടോ?",
 cap_en="An NDA (non-disclosure agreement) protects only what it defines as confidential. If the definition covers only written documents, things said or shown in a meeting may be in doubt. Add them before you sign. General information, not legal advice. Have you read your NDA's definition?",
 cap_mg="NDA (rahasya karaar) samrakshikkunnathu athil rahasyam ennu nirvachichathu maathram. Nirvachanam ezhuthiya rekhakal maathramaanenkil, meeting-il paranjathum neril kaanichathum pedumo ennu samshayam varaam. Oppidum munpu avayum cherkkuka. Pothuvaaya vivaram maathram, niyamopadeshamalla. Ningalude NDA-yile nirvachanam vaayichittundo?")
