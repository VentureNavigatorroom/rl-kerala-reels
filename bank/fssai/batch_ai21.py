# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fst127', 'packaged_food', 'B', 'library', '3 കാര്യം: ലേബലിൽ FSSAI നമ്പർ ഒപ്പം', [('A', 'wide', 'അനൂപേ, പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.'), ('V', 'V', 'ഗ്രീഷ്മേ, ബ്രാൻഡ് ഉടമയുടെ വിലാസം കൃത്യമായി ചേർക്കണം.'), ('A', 'A', 'അലർജി ഉണ്ടാക്കുന്ന വിവരങ്ങളും രേഖപ്പെടുത്തണം.'), ('V', 'wide', 'തീയതിയും ബാച്ച് നമ്പറും കൃത്യമായി കൊടുക്കണം.')],
 'ഭക്ഷണ സാധനങ്ങളുടെ ലേബലിൽ\nഎല്ലാ വിവരങ്ങളും വേണം', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='പാക്കേജ്ഡ് ഭക്ഷണ സാധനങ്ങളുടെ ലേബലിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം? പ്രധാനപ്പെട്ട കാര്യങ്ങൾ അറിയാൻ ഈ വീഡിയോ കാണുക. ഇത് ഫുഡ് ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What details are mandatory on packaged food labels? Send this to a friend who sells packaged food.',
 cap_mg='Packaged food labels-il enthenkilum olppeduthanam? Send this to a friend who sells packaged food.')
