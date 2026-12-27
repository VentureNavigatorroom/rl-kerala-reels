# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbt209', 'mvp_founder', 'A', 'library', '3 കാര്യം: ആപ്പ് ചെയ്യും മുമ്പ് MVP', [('A', 'wide', 'അനൂപേ, വലിയ ആപ്പ് ഉണ്ടാക്കാൻ ലക്ഷങ്ങൾ മുടക്കണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അല്ല, ആദ്യമേ വലിയ ഫീച്ചറുകൾ വേണോ?'), ('A', 'A', 'പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന ചെറിയ വേർഷൻ മതി.'), ('V', 'wide', 'അതാണ് എംവിപി, അത് കസ്റ്റമേഴ്സിൽ ആദ്യം എത്തിക്കൂ.')],
 'ചെറുതായി തുടങ്ങി വളരൂ,\nആദ്യം എംവിപി ചെയ്യൂ.', topics.CTAS['web'][1], theme='tip',
 cap_ml='ആദ്യം വലിയ ആപ്പുകൾ ഉണ്ടാക്കാതെ, പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന ചെറിയ വേർഷൻ ആയ എംവിപി എങ്ങനെ തുടങ്ങാം എന്ന് നോക്കൂ.',
 cap_en='Instead of building a massive app first, start with an MVP that solves the core problem.',
 cap_mg='Valiya app undakkum munpu core problem solve cheyyunna MVP thudanguka.')

duo('wbd210', 'app_idea', 'B', 'classroom', 'ആപ്പ് ഐഡിയ ഉണ്ട്, ഏതാണ് ആദ്യം\nവേണ്ടത്?', [('A', 'wide', 'ആദർശേ, ആപ്പ് ലോഞ്ച് ചെയ്യണം, കോഡിങ് തുടങ്ങട്ടെ?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ബിസിനസ് മോഡൽ ഉറപ്പിച്ചോ?'), ('A', 'A', 'ഇല്ല, ആപ്പിലെ ഫീച്ചറുകൾ മാത്രമാണ് ആലോചിച്ചത്.'), ('V', 'wide', 'കസ്റ്റമർ ആവശ്യങ്ങളും പേയ്മെന്റും നോക്കിയ ശേഷം മതി ബാക്കി.')],
 'ഫീച്ചറുകൾ അല്ല പ്രധാനം,\nബിസിനസ് മോഡൽ ആണ്.', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഒരു ആപ്പ് അല്ലെങ്കിൽ വെബ്സൈറ്റ് പ്ലാൻ ചെയ്യുമ്പോൾ ഫീച്ചറുകൾ മാത്രം നോക്കാതെ ബിസിനസ് ലക്ഷ്യം കൂടി നോക്കുക.',
 cap_en='When planning an app or website, focus on business goals rather than just feature lists.',
 cap_mg='App plan cheyyumbol features mathram allathu business goalum nookuka.')

duo('wbd211', 'ops_software', 'B', 'metro', 'സ്റ്റോഫുകൾക്കായി സോഫ്റ്റ്\u200cവെയർ\nവേണമോ?', [('A', 'wide', 'കിരണേ, ഓർഡറുകളും സ്റ്റോക്കും ഡയറിയിലാണ് എഴുതുന്നത്.'), ('V', 'V', 'അഞ്ജലീ, വലിയ ഓർഡർ വരുമ്പോൾ തെറ്റുന്നില്ലേ?'), ('A', 'A', 'അതെ, പലപ്പോഴും കണക്കുകൾ മാറിപ്പോകുന്നു.'), ('V', 'wide', 'ടീമിനായി ഒരു ചെറിയ സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കിയാൽ പണി എളുപ്പമാകും.')],
 'കണക്കുകൾ കൃത്യമാകാൻ,\nസോഫ്റ്റ്\u200cവെയർ സഹായം തേടൂ.', topics.CTAS['web'][1], theme='faq',
 cap_ml='വളരുന്ന ബിസിനസുകളിൽ സ്റ്റോക്കും ഓർഡറുകളും മാനേജ് ചെയ്യാൻ സ്വന്തമായി സോഫ്റ്റ്\u200cവെയർ ഉപയോഗിക്കുന്നത് നല്ലതാണ്.',
 cap_en='Using software to manage stock and orders helps growing businesses stay organized.',
 cap_mg='Stockum ordersum manage cheyyan software use cheyyunnathu nallathu aanu.')

duo('wbd212', 'service_business', 'A', 'gym', 'ട്രസ്റ്റ് പേജുകൾ വെബ്സൈറ്റിൽ വേണോ?', [('A', 'wide', 'ജസ്റ്റിനേ, വെബ്സൈറ്റിൽ ടേംസ് ആൻഡ് കണ്ടീഷൻസ് വെക്കണോ?'), ('V', 'V', 'റിയാ, ആളുകൾ എന്തിനാണ് അത് നോക്കുന്നത്?'), ('A', 'A', 'പേയ്മെന്റും ഡാറ്റയും കൊടുക്കുമ്പോൾ വിശ്വാസം വേണം.'), ('V', 'wide', 'പ്രൈവസി പേജും റിഫണ്ട് പോളിസിയും നിർബന്ധമായും ചേർക്കണം.')],
 'വിശ്വാസമാണ് ബിസിനസിന്റെ\nഅടിത്തറ, ടേംസ് പേജുകൾ ചേർക്കൂ.', topics.CTAS['web'][0], theme='new',
 cap_ml='വെബ്സൈറ്റിൽ പ്രൈവസി പോളിസിയും ടേംസ് പേജുകളും നൽകുന്നത് കസ്റ്റമർമാരുടെ വിശ്വാസം കൂട്ടാൻ സഹായിക്കും.',
 cap_en='Adding privacy policy and terms pages on your website helps build customer trust.',
 cap_mg='Websiteil privacy policyum terms pagesum vekkunnathu trust kootum.')
