# nda tips 04 (3 Dec, tips helper): theme="tip", 3D scenes. Facts only from topics.FACTS_NDA (define confidential information;
# exclusions: already public, independently developed). New angles: the receiver keeps dated proof of what it built before;
# what the definition leaves out (things said or shown in a meeting) may not be covered. General information, not legal advice. No fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo("ndt013", "freelancer_nda", "A", "library", "എന്റെ ആപ്പ് പണ്ടേ ഉള്ളത്.\nഇന്ന് ക്ലയന്റിന്റെ എൻഡിഎ", [
 ("V","wide","ഷൈനീ, ക്ലയന്റ് എൻഡിഎ ഒപ്പിടാൻ പറഞ്ഞു. എന്റെ സ്വന്തം ബില്ലിംഗ് ആപ്പ് പകുതി റെഡിയാ."),
 ("A","A","ഫെബിനേ, എൻഡിഎ, അതായത് രഹസ്യ കരാറിൽ, നീ സ്വന്തമായി ഉണ്ടാക്കിയത് ഒഴിവാക്കുന്ന വരി നോക്ക്."),
 ("V","V","അപ്പോ ഇതുവരെ ചെയ്ത കോഡും ഡിസൈനും തീയതിയോടെ സൂക്ഷിക്കാം."),
 ("A","wide","അതെ. പഴയ പണിക്ക് തീയതി, പുതിയ രഹസ്യത്തിന് എൻഡിഎ.")],
 "പഴയ പണിക്ക് തീയതി,\nപുതിയ രഹസ്യത്തിന്\nഎൻഡിഎ", topics.CTA_NDA, theme="tip", names=("ഷൈനി", "ഫെബിൻ"),
 cap_ml="സ്വന്തം ആപ്പ് പണിയുന്ന ഫ്രീലാൻസർക്ക് ക്ലയന്റിന്റെ എൻഡിഎ (രഹസ്യം സൂക്ഷിക്കാനുള്ള കരാർ) വന്നോ? നിങ്ങൾ സ്വതന്ത്രമായി ഉണ്ടാക്കിയത് ഒഴിവാക്കുന്ന വരി അതിലുണ്ടോ എന്ന് ഒപ്പിടും മുമ്പ് നോക്കുക, ഇതുവരെ ചെയ്ത പണി തീയതിയോടെ സൂക്ഷിക്കുക. പൊതുവായ വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ എൻഡിഎയിൽ ഈ ഒഴിവുണ്ടോ?",
 cap_en="A freelancer building your own app and a client sends an NDA (non-disclosure agreement)? Before signing, check it excludes what you develop independently, and keep your earlier work with dates. General information, not legal advice. Does your NDA have that exclusion?",
 cap_mg="Swantham app paniyunna freelancer-kku client-inte NDA (rahasyam sookshikkaanulla karaar) vanno? Ningal swathanthramaayi undaakkiyathu ozhivaakkunna vari athilundo ennu oppidum munpu nokkuka, ithuvare cheytha pani theeyathiyode sookshikkuka. Pothuvaaya vivaram maathram, niyamopadeshamalla. Ningalude NDA-yil ee ozhivundo?")

duo("ndt014", "vendor_supplier", "B", "rooftop", "എൻഡിഎ ഒപ്പിട്ടു.\nവാക്കാൽ പറഞ്ഞത് സേഫോ?", [
 ("A","wide","ആൽബിനേ, ഫാക്ടറിയിൽ സോപ്പ് കൂട്ട് വാക്കാൽ പറഞ്ഞുകൊടുത്തു. എൻഡിഎ ഉണ്ട്, സേഫ് അല്ലേ?"),
 ("V","V","ഡെൽനേ, എൻഡിഎ, അതായത് രഹസ്യ കരാർ, കാക്കുന്നത് അതിൽ രഹസ്യം എന്ന് നിർവചിച്ചത് മാത്രം."),
 ("A","A","അതിൽ പറയുന്നത് എഴുതി നൽകിയ രേഖകൾ മാത്രം!"),
 ("V","wide","എങ്കിൽ സംശയമാണ്. നിർവചനത്തിൽ ഇല്ലാത്തത് സംരക്ഷണത്തിലും ഇല്ല.")],
 "നിർവചനത്തിൽ ഇല്ലാത്തത്\nസംരക്ഷണത്തിലും ഇല്ല", topics.CTA_SECRET, theme="tip", names=("ഡെൽന", "ആൽബിൻ"),
 cap_ml="എൻഡിഎ (രഹസ്യ കരാർ) സംരക്ഷിക്കുന്നത് അതിൽ രഹസ്യം എന്ന് നിർവചിച്ചത് മാത്രം. നിർവചനം എഴുതിയ രേഖകൾ മാത്രമാണെങ്കിൽ, മീറ്റിംഗിൽ പറഞ്ഞതും നേരിൽ കാണിച്ചതും പെടുമോ എന്ന് സംശയം വരാം. ഒപ്പിടും മുമ്പ് അവയും ചേർക്കുക. പൊതുവായ വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ എൻഡിഎയിലെ നിർവചനം വായിച്ചിട്ടുണ്ടോ?",
 cap_en="An NDA (non-disclosure agreement) protects only what it defines as confidential. If the definition covers only written documents, things said or shown in a meeting may be in doubt. Add them before you sign. General information, not legal advice. Have you read your NDA's definition?",
 cap_mg="NDA (rahasya karaar) samrakshikkunnathu athil rahasyam ennu nirvachichathu maathram. Nirvachanam ezhuthiya rekhakal maathramaanenkil, meeting-il paranjathum neril kaanichathum pedumo ennu samshayam varaam. Oppidum munpu avayum cherkkuka. Pothuvaaya vivaram maathram, niyamopadeshamalla. Ningalude NDA-yile nirvachanam vaayichittundo?")
