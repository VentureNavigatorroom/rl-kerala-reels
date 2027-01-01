# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd063', 'mvp_builder', 'B', 'office', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nഏറ്റവും റിസ്ക് ഉള്ള കാര്യം\nനേരെ ടെസ്റ്റ് ചെയ്യണം.', [('A', 'wide', 'രാഹുലേ, ആദ്യമേ ഫുൾ ആപ്പ് ഉണ്ടാക്കിയാൽ പണം തീരും.'), ('V', 'V', 'നേഹ, പിന്നെ ആളുകൾ ഇത് വാങ്ങുമോ?'), ('A', 'A', 'അത് അറിയാൻ ലാൻഡിംഗ് പേജോ വെബ്സൈറ്റോ മതിയല്ലോ.'), ('V', 'wide', 'ചെറിയ ടെസ്റ്റ് ചെയ്താൽ വലിയ നഷ്ടം ഒഴിവാക്കാം.')],
 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nചെറിയ ടെസ്റ്റ് ചെയ്യൂ', topics.CTAS['lean'][0], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങും മുൻപ് ആപ്പ് ഉണ്ടാക്കി സമയം കളയരുത്. ഏറ്റവും പ്രധാനപ്പെട്ട സംശയം ചെറിയ രീതിയിൽ ടെസ്റ്റ് ചെയ്യൂ.',
 cap_en='Test your riskiest assumption before building the full app. Save time and money.',
 cap_mg='Full app undakkum munp riskiest assumption test cheyyu. Time and money save cheyyu.')

duo('lnd064', 'preorder_test', 'A', 'library', 'വാട്സാപ്പ് കാറ്റലോഗ് വഴി\nപ്രീ-ഓർഡർ എടുത്തു.\nപിന്നെ ശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'അനൂപേ, കസ്റ്റമർ മുൻകൂറായി പണം തന്നാൽ ഉത്തരവാദിത്തം കൂടും.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഡെലിവറി തീയതി കൃത്യമായി പറയണം.'), ('A', 'A', 'റീഫണ്ട് ചെയ്യേണ്ടി വന്നാൽ വ്യവസ്ഥകൾ വ്യക്തമായി വെക്കണം.'), ('V', 'wide', 'വിശ്വാസ്യതയാണ് ഏറ്റവും വലിയ മൂലധനം.')],
 'കൃത്യമായ തീയതി നൽകുക\nവിശ്വാസം നിലനിർത്തുക', topics.CTAS['lean'][0], theme='faq',
 cap_ml='പ്രീ-ഓർഡർ എടുത്തു കഴിഞ്ഞാൽ ഡെലിവറി തീയതിയും റീഫണ്ട് വ്യവസ്ഥകളും കൃത്യമായി പാലിക്കണം.',
 cap_en='Take pre-orders with clear delivery dates and refund terms.',
 cap_mg='Pre-orders edukkuvbol delivery datesum refund termsum clear aayirikkanam.')

duo('lnd065', 'pivot_point', 'A', 'rooftop', 'ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ\nബിസിനസ് പൂട്ടണോ?', [('A', 'wide', 'ശ്യാമേ, പരീക്ഷണം തോറ്റാൽ ഐഡിയ മുഴുവൻ ഉപേക്ഷിക്കേണ്ടതില്ല.'), ('V', 'V', 'ആര്യേ, കസ്റ്റമറെ മാറ്റാം അല്ലെങ്കിൽ പ്രശ്നം മാറ്റാം.'), ('A', 'A', 'ലഭിച്ച വിവരങ്ങൾ വെച്ച് ചെറിയ മാറ്റം വരുത്താം.'), ('V', 'wide', 'ഇതിനാണ് പിവറ്റ് എന്ന് പറയുന്നത്.')],
 'പിവറ്റ് എന്നാൽ മാറ്റങ്ങൾ\nവരുത്തി മുന്നോട്ട് പോകൽ', topics.CTAS['lean'][1], theme='new',
 cap_ml='ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ ഉടൻ ബിസിനസ് മാറ്റേണ്ടതില്ല. പഠിച്ച വിവരങ്ങൾ വെച്ച് പുതിയ രീതിയിലേക്ക് മാറാം.',
 cap_en="A failed test doesn't mean failure. Pivot by changing the customer or problem.",
 cap_mg='Test fail aayaal business pootanda. Customerne athava problem marri pivot cheyyu.')

duo('lnd066', 'interview_mistake', 'B', 'classroom', 'കസ്റ്റമറോട് ചോദിക്കുമ്പോൾ\nഈ തെറ്റ് ചെയ്യരുത്.', [('A', 'wide', 'ആദർശേ, നിങ്ങൾ ഇത് വാങ്ങുമോ എന്ന് ചോദിച്ചാൽ എല്ലാവരും നല്ലത് പറയും.'), ('V', 'V', 'നിമ്മീ, അവരുടെ അഭിനന്ദനം യഥാർത്ഥ തെളിവല്ല.'), ('A', 'A', 'പണ്ട് ഇതിനായി പണം മുടക്കിയിട്ടുണ്ടോ എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'കഴിഞ്ഞകാല പ്രവൃത്തികളാണ് വിലയിരുത്തേണ്ടത്.')],
 'വാങ്ങുമോ എന്ന് ചോദിക്കരുത്\nകഴിഞ്ഞ കാലം നോക്കൂ', topics.CTAS['lean'][0], theme='crm',
 cap_ml='കസ്റ്റമറോട് അഭിപ്രായം ചോദിക്കുമ്പോൾ അവർ ഭാവിയിൽ വാങ്ങുമെന്ന് പറയുന്നതിൽ കാര്യമില്ല. കഴിഞ്ഞ കാലത്തെ രീതികൾ ചോദിച്ചറിയൂ.',
 cap_en="Don't ask customers if they would buy. Ask what they paid in the past.",
 cap_mg='Customers nodu vangumo ennu chodikkanda. Munpu enthu cheythu ennu chodikku.')

desk('lnk004', 'mvp_builder', 'A', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nറിസ്ക് ടെസ്റ്റ് ചെയ്യൂ?', [('W', 'wide', 'സത്യം പറ, ആപ്പ് ഉണ്ടാക്കാൻ ലക്ഷങ്ങൾ മുടക്കിയാൽ വിഷ്ണുവിന് കസ്റ്റമേഴ്സ് കിട്ടുമെന്ന് എങ്ങനെ അറിയും?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ വിഷ്ണു ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുൻപ് പ്രീ-ഓർഡർ എടുത്തു.'), ('W', 'close', 'ആപ്പ് ഇല്ലാതെ എങ്ങനെയാ കസ്റ്റമേഴ്സ് പണം തരുന്നത്?'), ('K', 'wide', 'അവൻ ഒരു ലാൻഡിങ് പേജ് ഉണ്ടാക്കി ഉൽപ്പന്നം വിശദീകരിച്ചു.'), ('K', 'panel:phone', 'വാട്സ്ആപ്പ് വഴി ഓർഡറുകൾ സ്വീകരിച്ച് മുൻകൂറായി പണം വാങ്ങി.'), ('W', 'think:idea', 'സാധനം കൈമാറാൻ പറ്റിയില്ലെങ്കിൽ പ്രശ്നമാകില്ലേ?'), ('K', 'panel:calendar', 'വ്യക്തമായ റീഫണ്ട് വ്യവസ്ഥകളും കൃത്യമായ ഡെലിവറി തീയതികളും നൽകി.'), ('K', 'wide', 'ആദ്യം ഏറ്റവും വലിയ റിസ്കായ പണം കൊടുക്കൽ ടെസ്റ്റ് ചെയ്തുനോക്കി.'), ('W', 'gag:papers', 'ഇത്രയും സിംപിളായി റിസ്ക് തീർക്കാൻ പറ്റുമോ?'), ('K', 'react:laugh', 'ഏറ്റവും ചെറിയ ടെസ്റ്റിൽ തുടങ്ങൂ, റിയൽ ബിഹേവിയർ അളക്കൂ.'), ('W', 'react:smile', 'ഇത് പരീക്ഷിച്ചു നോക്കാം.')],
 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nറിസ്ക് ടെസ്റ്റ് ചെയ്യൂ.', topics.CTAS['lean'][1], example='വിഷ്ണു', theme='faq', opener='phone',
 cap_ml='ആപ്പ് ഉണ്ടാക്കി സമയം കളയുന്നതിന് മുൻപ് ലാൻഡിങ് പേജ് വഴി പ്രീ-ഓർഡർ എടുത്ത് പണം തരുമോ എന്ന് ടെസ്റ്റ് ചെയ്യൂ. കൃത്യമായ റീഫണ്ട് വ്യവസ്ഥകൾ നൽകുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Test your riskiest assumption with a landing page and pre-orders before building the app.',
 cap_mg='LEAN')
