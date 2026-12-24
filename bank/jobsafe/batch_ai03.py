# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd032', 'pf_missing', 'A', 'gym', 'പിഎഫ് വൈകി അടച്ചാൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'ജസ്റ്റിനേ, പിടിച്ചു വെച്ച പിഎഫ് തുക വൈകി അടച്ചാൽ പിഴ വരും.'), ('V', 'V', 'റിയാ, പലിശയും മറ്റ് നഷ്ടപരിഹാരങ്ങളും നൽകേണ്ടി വരും.'), ('A', 'A', 'സമയബന്ധിതമായി തുക അടയ്ക്കുന്നത് നിയമപരമായ ബാധ്യതയാണ്.'), ('V', 'wide', 'ജീവനക്കാരുടെ വിശ്വാസം നിലനിർത്താൻ ഇത് സഹായിക്കും.')],
 'കൃത്യസമയത്ത് അടയ്ക്കുക\nപിഴ ഒഴിവാക്കുക', topics.CTAS['jobsafe'][1], theme='new',
 cap_ml='പിടിച്ചു വെച്ച പിഎഫ് തുക വൈകി അടച്ചാൽ പലിശയും നഷ്ടപരിഹാരവും നൽകേണ്ടി വരും. സമയം തെറ്റിക്കാതെ തുക അടയ്ക്കുക.',
 cap_en='Delayed PF deposits attract interest and damages. Ensure timely deposits to maintain trust.',
 cap_mg='PF deposit vayiki adachal interest varum. Samayasamayam adakkuka.')
