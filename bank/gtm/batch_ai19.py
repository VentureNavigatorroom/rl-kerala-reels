# gtm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd126', 'local_shop_gtm', 'A', 'rooftop', 'കട തുറന്നാൽ കസ്റ്റമർ എങ്ങനെ അറിയും?', [('A', 'wide', 'ശ്യാമേ, പ്രാദേശിക കടകളുടെ കച്ചവടം കൂട്ടാൻ ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ വേണോ?'), ('V', 'V', 'ആര്യേ, കടയുടെ ബോർഡ് കണ്ടു ആളുകൾ വരില്ലേ?'), ('A', 'A', 'ഗൂഗിളിൽ ലോക്കൽ സെർച്ച് വഴിയും വാട്സാപ്പ് ലിസ്റ്റ് വഴിയും ആളുകളിലേക്ക് എത്തു.'), ('V', 'wide', 'കൃത്യമായ റിവ്യൂകൾ ബിസിനസ് വർദ്ധിപ്പിക്കും.')],
 'ലോക്കൽ സെർച്ചിൽ\nആദ്യം എത്തൂ', topics.CTAS['gtm'][1], theme='faq',
 cap_ml='പുതിയൊരു കട തുടങ്ങുമ്പോൾ ആ പ്രദേശത്തുള്ള ആളുകൾ ഓൺലൈനിൽ തിരയുമ്പോൾ ആദ്യം നിങ്ങളുടെ വിവരങ്ങൾ കാണണം. ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈലും വാട്സാപ്പ് ഗ്രൂപ്പുകളും ഇതിന് സഹായിക്കും. നിങ്ങളുടെ കട ഗൂഗിളിൽ ഉണ്ടോ?',
 cap_en='When launching a local shop, make sure local customers find you on Google Search and WhatsApp lists. Is your local shop listed on Google Business Profile?',
 cap_mg='Puthiyoru kada thudanguol aa pradesathulla aalukal onlinel thirayuol aadhyam ningalude vivarangal kaananam. Ningalude kada Google-il undo?')

duo('jmt128', 'b2b_service_gtm', 'A', 'classroom', '3 കാര്യം: GTM പ്ലാൻ', [('A', 'wide', 'ആദർശേ, ബിസിനസിന്റെ GTM പ്ലാൻ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ.'), ('V', 'V', 'നിമ്മീ, നിങ്ങളുടെ ആദ്യ കസ്റ്റമർ ആരാണെന്ന് കൃത്യമായി തിരിച്ചറിയുക.'), ('A', 'A', 'അവർ സമയം ചിലവഴിക്കുന്ന ഒരു മെയിൻ ചാനൽ മാത്രം ആദ്യം തിരഞ്ഞെടുക്കുക.'), ('V', 'wide', 'ആദ്യം ഫൗണ്ടർ നേരിട്ട് വിറ്റ് അനുഭവവും സ്ക്രിപ്റ്റും ഉണ്ടാക്കുക.')],
 'ശരിയായ പ്ലാൻ\nവിജയം തരും', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='ശരിയായ GTM പ്ലാൻ ഉണ്ടെങ്കിൽ പുതിയ ബിസിനസിന്റെ തുടക്കം എളുപ്പമാകും. കസ്റ്റമറെ കണ്ടെത്താനും അനുയോജ്യമായ ചാനൽ തിരഞ്ഞെടുക്കാനും ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. ഇതിൽ ഏതാണ് നിങ്ങൾക്ക് ബുദ്ധിമുട്ടായി തോന്നുന്നത്?',
 cap_en='A clear GTM plan makes launching your product structured and effective. Identify your target customer, test one channel, and learn directly. Which step are you working on right now?',
 cap_mg='Sariyaya GTM plan undenkil puthiya business-inte thudakkam eluppamaakum. Ithil ethaanu ningalkku budhimuttaayi thonnunnath?')

