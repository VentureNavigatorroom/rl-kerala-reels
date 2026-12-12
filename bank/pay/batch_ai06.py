# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd051', 'ten_staff', 'A', 'library', 'പത്ത് പേരായി, ഇഎസ്ഐ ഉടൻ വേണോ?', [('A', 'wide', 'അനൂപേ, കടയിൽ ഇപ്പോൾ പത്ത് സ്റ്റാഫായി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇഎസ്ഐ ഒക്കെ നോക്കേണ്ട സമയം കഴിഞ്ഞോ?'), ('A', 'A', 'പത്തോ അതിൽ കൂടുതലോ ആയാൽ ഇഎസ്ഐ വരും.'), ('V', 'wide', 'മാസാവസാനം കണക്കുകൾ കൃത്യമായി നോക്കണം.')],
 'പത്ത് പേർ ആയാൽ\nഇഎസ്ഐ നോക്കുക', topics.CTAS['pay'][0], theme='faq',
 cap_ml='പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉള്ള സ്ഥാപനങ്ങളിൽ ഇഎസ്ഐ ബാധകമാണ്. ശമ്പള പരിധി നോക്കി നടപടികൾ ചെയ്യുക. നിങ്ങളുടെ സ്ഥാപനത്തിൽ എത്ര സ്റ്റാഫുണ്ട്?',
 cap_en='Establishments with 10 or more employees come under ESIC rules. Check the wage ceiling and requirements. How many staff do you currently have?',
 cap_mg='പത്ത് സ്റ്റാഫുകൾ ആയാൽ ഇഎസ്ഐ നോക്കണം. ശമ്പള പരിധിയും നിയമങ്ങളും ശ്രദ്ധിക്കുക. നിങ്ങളുടെ സ്ഥാപനത്തിൽ എത്ര പേരുണ്ട്?')
