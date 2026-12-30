# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd227', 'new_company_acc', 'A', 'home', '2026 ഏപ്രിൽ മുതൽ\nപുതിയ ഇൻകം ടാക്സ്\nആക്ട്', [('A', 'wide', 'അരുണേ, പുതിയ ഇൻകം ടാക്സ് ആക്ട് നിലവിൽ വന്നു.'), ('V', 'V', 'സ്നേഹേ, സെക്ഷൻ നമ്പറുകളിൽ മാറ്റങ്ങൾ ഉണ്ടോ?'), ('A', 'A', 'ടാക്സ് ഇയർ എന്ന പുതിയ രീതിയാണ്.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കുക.')],
 'പുതിയ നിയമങ്ങൾ\nകൃത്യമായി മനസ്സിലാക്കുക', topics.CTAS['acc'][0], theme='new',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് ആക്ട് പ്രകാരം ടാക്സ് ഇയർ രീതിയും പുതിയ സെക്ഷനുകളും നിലവിൽ വന്നിട്ടുണ്ട്. ഐ.ടി.ആർ ഫയൽ ചെയ്യുമ്പോൾ ഇത് ശ്രദ്ധിക്കുക. ഐടിആർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Under the new Income-tax Act, tax year terminology and new sections are applicable. Keep this in mind while filing ITR. Comment ITR.',
 cap_mg='Puthiya income tax act prakaram tax year reethiyum puthiya sectionukalum nilavil vannittundu. ITR file cheyyumbol ith sradhikkuka. ITR ennu comment cheyu.')
