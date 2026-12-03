# kl batch 06 (3 Dec, 08:17 slot): curriculum angle 6 (offices count too) as a 3D reel; only the toon lcx07 had it. Facts only from topics.FACTS_KL.
# Never a home-business rule, penalty, fee or validity period. Invented names and places.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_SHOPS, CTA_KSMART = topics.CTA_SHOPS, topics.CTA_KSMART

# faq: a three-person software startup in a rented office thinks the Shops Act is only for shops selling goods
duo("lcd015", "town_business", "B", "office", "\"നമ്മൾ സോഫ്റ്റ്‌വെയർ.\nഷോപ്സ് ആക്ട്\nകടക്കാർക്കല്ലേ?\"", [
 ("A","wide","രാഹുലേ, നമ്മൾ മൂന്നുപേർ കോഡ് എഴുതുന്ന ഓഫീസാ. ഷോപ്സ് ആക്ട് സാധനം വിൽക്കുന്ന കടക്കാർക്കല്ലേ?"),
 ("V","V","നേഹേ, പേര് കേട്ട് തെറ്റി. കേരള ഷോപ്സ് ആൻഡ് കൊമേഴ്സ്യൽ എസ്റ്റാബ്ലിഷ്മെന്റ്സ് ആക്ട്. ഓഫീസും വാണിജ്യ സ്ഥാപനം തന്നെ."),
 ("A","A","സ്റ്റാഫ് നമ്മൾ ഫൗണ്ടർമാർ മാത്രമല്ലേ?"),
 ("V","wide","ജോലിക്കാർ ഇല്ലെങ്കിലും രജിസ്ട്രേഷൻ വേണം. തുടങ്ങി 60 ദിവസത്തിനുള്ളിൽ, ലോക്കൽ ബോഡി ലൈസൻസിന്റെ കോപ്പിയോടെ, ഓൺലൈനായി."),
 ("A","A","അപ്പോ കോഡിന് മാത്രമല്ല, ഓഫീസിനും രജിസ്ട്രേഷൻ."),
 ("V","wide","കടയായാലും ക്യാബിനായാലും, ബോർഡ് വെച്ചാൽ രജിസ്ട്രേഷൻ.")],
 "കടയായാലും ക്യാബിനായാലും,\nബോർഡ് വെച്ചാൽ\nരജിസ്ട്രേഷൻ", CTA_SHOPS, theme="faq",
 cap_ml="സോഫ്റ്റ്‌വെയർ ഓഫീസിന് ഷോപ്സ് ആക്ട് വേണ്ട എന്ന് കരുതിയോ? കേരളത്തിൽ ഓരോ കടയും വാണിജ്യ സ്ഥാപനവും, ജോലിക്കാർ ഇല്ലെങ്കിലും, തുടങ്ങി 60 ദിവസത്തിനുള്ളിൽ ഷോപ്സ് ആൻഡ് കൊമേഴ്സ്യൽ എസ്റ്റാബ്ലിഷ്മെന്റ്സ് ആക്ട് പ്രകാരം ഓൺലൈനായി രജിസ്റ്റർ ചെയ്യണം, ലോക്കൽ ബോഡി ലൈസൻസിന്റെ കോപ്പിയോടെ. നിങ്ങളുടെ ഓഫീസ് രജിസ്റ്റർ ചെയ്തോ?",
 cap_en="Think a software office doesn't need the Shops Act? In Kerala every shop and commercial establishment, even with no employees, registers online under the Shops and Commercial Establishments Act within 60 days of starting, with the local-body licence copy. Is your office registered?",
 cap_mg="Software office-inu Shops Act venda ennu karuthiyo? Keralathil oro kadayum commercial establishment-um, jolikkaar illenkilum, thudangi 60 divasathinullil Shops and Commercial Establishments Act prakaaram online-aayi register cheyyanam, local body licence copy-yode. Ningalude office register cheytho?")
