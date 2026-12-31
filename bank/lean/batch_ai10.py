# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd060', 'preorder_test', 'B', 'library', 'പ്രീ-ഓർഡർ എടുത്തു. റീഫണ്ട് വ്യവസ്ഥ\nവെച്ചോ?', [('A', 'wide', 'അനൂപേ, പണം വാങ്ങി പ്രീ-ഓർഡർ എടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നെ എന്താണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('A', 'A', 'വ്യക്തമായ റീഫണ്ട് വ്യവസ്ഥയും തീയതിയും വേണം.'), ('V', 'wide', 'സുതാര്യതയാണ് ഏറ്റവും പ്രധാനം.')],
 'വ്യക്തമായ വ്യവസ്ഥകൾ വെക്കൂ\nവിശ്വാസം നിലനിർത്തൂ', topics.CTAS['lean'][0], theme='faq',
 cap_ml='പ്രീ-ഓർഡർ എടുക്കുമ്പോൾ വ്യക്തമായ വ്യവസ്ഥകൾ അത്യാവശ്യമാണ്.',
 cap_en='Always have clear refund terms for pre-orders.',
 cap_mg='Pre-order edukumpol clear refund terms venam.')

duo('lnd062', 'interview_mistake', 'A', 'home', 'കസ്റ്റമറോട് നിങ്ങൾ വാങ്ങുമോ എന്ന്\nചോദിക്കരുത്', [('A', 'wide', 'അരുണേ, ഇന്റർവ്യൂവിൽ പലരും ചോദിക്കുന്നത് ഇതാണ്.'), ('V', 'V', 'സ്നേഹേ, അത് തെറ്റായ ചോദ്യമാണോ?'), ('A', 'A', 'അവർ മുൻപ് എന്താണ് ചെയ്തതെന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'പണം കൊടുത്ത ചരിത്രമാണ് തെളിവ്.')],
 'വാക്കുകൾ അല്ല പ്രധാനം\nപഴയ ശീലങ്ങൾ നോക്കൂ', topics.CTAS['lean'][0], theme='crm',
 cap_ml='കസ്റ്റമറുടെ പഴയ ശീലങ്ങൾ ചോദിച്ചറിയൂ.',
 cap_en='Ask about past behaviour, not hypothetical buying.',
 cap_mg='Customerode pazhaya abhiprayam alla chodikkendathu.')

desk('lnk002', 'preorder_test', 'A', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ് പണം കിട്ടുമോ?', [('W', 'wide', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ് പണം കിട്ടുമോ, സത്യം പറ ബെറ്റി എല്ലാം പൊളിയുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പ്രീ-ഓർഡർ എടുത്തു നീ തന്നെ ടെസ്റ്റ് ചെയ്യണം.'), ('W', 'close', 'ആളുകൾ വെയ്റ്റ്ലിസ്റ്റിൽ ചേർന്നാൽ മാത്രം മതിയോ?'), ('K', 'panel:phone', 'ബെറ്റി ഒരു ലാൻഡിംഗ് പേജ് ഉണ്ടാക്കി ചെറിയ തുക അഡ്വാൻസ് വാങ്ങി.'), ('K', 'panel:tick', 'പണം തന്നവരാണ് ഏറ്റവും ശക്തമായ തെളിവ് എന്ന് അവൾ കണ്ടു.'), ('W', 'think:calendar', 'റിഫണ്ട് നിബന്ധനകൾ വെച്ചില്ലെങ്കിൽ പ്രശ്നമാകുമോ?'), ('K', 'panel:certificate', 'വ്യക്തമായ റീഫണ്ട് വ്യവസ്ഥകളും കൃത്യമായ ഡെലിവറി തീയതിയും നൽകണം.'), ('K', 'panel:growth', 'ആദ്യം പണം തരുന്നവരാണ് ശരിയായ കസ്റ്റമർ എന്ന് മനസ്സിലാക്കൂ.'), ('W', 'gag:papers', 'പണം മുൻകൂട്ടി വാങ്ങി കുടുങ്ങുമോ ദൈവമേ!'), ('K', 'react:laugh', 'ചെറിയ ടെസ്റ്റുകൾ വഴി വലിയ നഷ്ടം ഒഴിവാക്കാം.'), ('W', 'close', 'ശരി, ഞാൻ ഉടൻ തന്നെ ടെസ്റ്റ് ചെയ്യാം.')],
 'ചെറിയ ടെസ്റ്റുകൾ\nവലിയ വിജയം', topics.CTAS['lean'][0], example='ബെറ്റി', theme='faq', opener='phone',
 cap_ml='ആപ്പ് ഉണ്ടാക്കും മുൻപ് പ്രീ-ഓർഡർ വഴി എങ്ങനെ ടെസ്റ്റ് ചെയ്യാം എന്ന് ബെറ്റിയുടെ ഉദാഹരണത്തിലൂടെ കാണുക.',
 cap_en='Learn how to validate your startup idea with pre-orders before building the full product.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

desk('lnk003', 'pivot_point', 'A', 'ടെസ്റ്റ് പാളിയാൽ ബിസിനസ് മാറ്റണോ?', [('W', 'wide', 'ടെസ്റ്റ് പാളിയാൽ ബിസിനസ് മാറ്റണോ, ജ്യോതി ഞാൻ എല്ലാം പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ഒരു കാര്യം മാത്രം നീ തിരുത്തണം.'), ('W', 'close', 'എല്ലാം ഒന്നുകൂടി ആദ്യം മുതൽ തുടങ്ങണോ?'), ('K', 'panel:split', 'ജ്യോതി കസ്റ്റമറെ മാറ്റി നോക്കി, പുതിയ പ്രശ്നം കണ്ടെത്തി.'), ('K', 'panel:growth', 'പിവറ്റ് എന്നാൽ എല്ലാം കളയലല്ല, പഠിച്ചവ വെച്ച് മാറലാണ്.'), ('W', 'think:search', 'ഏത് ഭാഗമാണ് ആദ്യം മാറ്റേണ്ടത്?'), ('K', 'panel:scale', 'ഓരോ ടെസ്റ്റിലും ഒരു ലക്ഷ്യം മാത്രം വെച്ച് മാറ്റം വരുത്തുക.'), ('K', 'panel:tick', 'പാസ് മാർക്ക് മുൻകൂട്ടി നിശ്ചയിച്ച് മുന്നോട്ട് പോവുക.'), ('W', 'gag:shake', 'എല്ലാം ഒരേസമയം മാറ്റാൻ നോക്കി തലവേദന എടുത്തു!'), ('K', 'wide', 'ശാന്തമായി ചിന്തിച്ച് ശരിയായ തീരുമാനങ്ങൾ എടുക്കൂ.'), ('W', 'close', 'ശരി, ഞാൻ പടിപടിയായി മാറ്റങ്ങൾ വരുത്താം.')],
 'ശരിയായ പിവറ്റ്\nബിസിനസ് വളർത്തും', topics.CTAS['lean'][1], example='ജ്യോതി', theme='faq', opener='notice',
 cap_ml='ടെസ്റ്റ് പാളിയാൽ എങ്ങനെ ശരിയായ പിവറ്റ് തീരുമാനം എടുക്കാം എന്ന് ജ്യോതിയിലൂടെ മനസ്സിലാക്കൂ.',
 cap_en='Understand how to make the right pivot decisions when your initial tests fail.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

