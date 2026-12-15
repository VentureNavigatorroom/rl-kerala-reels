# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud164', 'grant_seeker', 'B', 'rooftop', 'DPIIT കിട്ടിയാൽ ടാക്സ് ഹോളിഡേ?\nഎല്ലാവരും തെറ്റിധരിക്കുന്ന കാര്യം\nശ്രദ്ധിക്കൂ.', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാർട്ടപ്പ് അംഗീകാരം കിട്ടിയില്ലേ ഇനി ടാക്സ് ഒഴിവില്ലേ?'), ('V', 'V', 'ആര്യേ, അത് ഓട്ടോമാറ്റിക്കായി കിട്ടുമെന്ന് കരുതിയോ?'), ('A', 'A', 'അതല്ല, അതൊരു സെപ്പറേറ്റ് അപേക്ഷയാണ്.'), ('V', 'wide', 'ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡാണ് അത് അംഗീകരിക്കേണ്ടത്.')],
 'അംഗീകാരം കിട്ടിയെന്ന് കരുതി\nടാക്സ് ഇളവ് ഓട്ടോമാറ്റിക്കല്ല', topics.CTAS['sui'][1], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പ് അംഗീകാരം ലഭിച്ച ഉടനെ ടാക്സ് ഇളവ് ലഭിക്കില്ലെന്ന് അറിയാമോ? ഇതിനായി പ്രത്യേക അപേക്ഷ നൽകി ബോർഡിന്റെ അംഗീകാരം നേടേണ്ടതുണ്ട്. ഇതുപോലുള്ള നിയമങ്ങൾ അറിയാൻ ബെനിഫിറ്റ്സ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Did you know tax holiday is not automatic with startup recognition? A separate application and board approval are required. Comment BENEFITS to know more.',
 cap_mg='DPIIT കിട്ടിയാൽ ടാക്സ് ഹോളിഡേ ഓട്ടോമാറ്റിക് ആണെന്ന് കരുതുന്നുണ്ടോ? അതൊരു സെപ്പറേറ്റ് അപേക്ഷയാണ്. കൂടുതൽ അറിയാൻ BENEFITS എന്ന് കമന്റ് ചെയ്യൂ.')

duo('ud165', 'traditional_innovator', 'A', 'library', 'പത്ത് വർഷം കഴിഞ്ഞ സ്റ്റാർട്ടപ്പിന്\nDPIIT അംഗീകാരം ഉണ്ടാകുമോ?\nനിയമം എന്താണ്?', [('A', 'wide', 'അനൂപേ, ഞങ്ങളുടെ കമ്പനി തുടങ്ങിയിട്ട് പന്ത്രണ്ട് വർഷമായി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോഴും ഈ സർട്ടിഫിക്കറ്റ് കിട്ടുമോ?'), ('A', 'A', 'ഇല്ല, പത്ത് വർഷം കഴിഞ്ഞാൽ അർഹതയില്ല.'), ('V', 'wide', 'ഡീപ് ടെക് കമ്പനികൾക്ക് മാത്രമാണ് ഇളവ്.')],
 'പത്ത് വർഷത്തിന് ശേഷം\nഈ അംഗീകാരം ലഭ്യമല്ല', topics.CTAS['sui'][0], theme='crm',
 cap_ml='കമ്പനി രജിസ്റ്റർ ചെയ്ത് പത്ത് വർഷം കഴിഞ്ഞാൽ സ്റ്റാർട്ടപ്പ് അംഗീകാരം ലഭിക്കില്ല. ഡീപ് ടെക് മേഖലയിലുള്ളവക്ക് മാത്രമാണ് ഇരുപത് വർഷം വരെ ഇളവുള്ളത്. നിങ്ങളുടെ സംരംഭത്തിന് എത്ര വർഷമായി?',
 cap_en='Ten years after incorporation, standard startup recognition is no longer applicable unless it is deep tech. How old is your business?',
 cap_mg='പത്ത് വർഷം കഴിഞ്ഞ കമ്പനിക്ക് DPIIT കിട്ടുമോ? ഡീപ് ടെക് അല്ലാത്ത കമ്പനികൾക്ക് ഈ കാലാവധി ബാധകമാണ്. നിങ്ങളുടെ സംരംഭത്തിന് എത്ര വർഷമായി?')

desk('uk004', 'tech_founder', 'A', 'DPIIT കിട്ടുമോ?', [('W', 'wide', 'DPIIT അംഗീകാരം കിട്ടുമോ? സത്യം പറ, എന്റെ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പ്രൊപ്രൈറ്റർഷിപ്പിന് കിട്ടില്ല.'), ('W', 'close', 'പിന്നെ എങ്ങനെയാണ് അംഗീകാരം കിട്ടുക?'), ('K', 'panel:office', 'ഷബ്ന പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയാക്കി മാറ്റി.'), ('K', 'panel:tick', 'അങ്ങനെയാണ് അവൾ അംഗീകാരം നേടിയത്.'), ('W', 'think:docs', 'അപ്പൊ എനിക്കും കമ്പനി രജിസ്റ്റർ ചെയ്യേണ്ടി വരുമോ?'), ('K', 'panel:scale', 'പത്ത് വർഷത്തിൽ താഴെ പ്രായമുള്ള സ്ഥാപനമാകണം.'), ('K', 'panel:growth', 'ടേൺഓവർ ഇരുന്നൂറ് കോടിയിൽ താഴെയായിരിക്കണം.'), ('W', 'gag:papers', 'ഈ വ്യവസ്ഥകൾ പാലിച്ചാൽ മതിയോ സുഹൃത്തേ?'), ('K', 'react:laugh', 'തീർച്ചയായും, ഇന്നൊവേഷൻ കൂടി വേണം.'), ('W', 'close', 'ശരി, ഞാൻ ഉടൻ തന്നെ മാറ്റങ്ങൾ വരുത്താം.')],
 'വ്യവസ്ഥകൾ അറിഞ്ഞ്\nമുന്നോട്ട് പോകൂ', topics.CTAS['sui'][1], example='ഷബ്ന', theme='new', opener='rejected',
 cap_ml='DPIIT അംഗീകാരം കിട്ടുമോ എന്നറിയാം. നിബന്ധനകൾ മനസ്സിലാക്കൂ.',
 cap_en='Can proprietorship get DPIIT recognition? Know the rules.',
 cap_mg='dpiit rules for businesses')
