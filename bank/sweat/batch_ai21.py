# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd134', 'dev_for_equity', 'A', 'office', 'ഷെയറിന് പകരം കോഡ് എഴുതാൻ ഡെവലപ്പർ', [('A', 'wide', 'രാഹുലേ, പണത്തിന് പകരം ഡെവലപ്പർക്ക് ഷെയർ കൊടുത്തു.'), ('V', 'V', 'നേഹ, ആരാണ് ഇതിന്റെ നിയമപരമായ ഉടമ?'), ('A', 'A', 'സ്വെറ്റ് ഇക്വിറ്റി നിയമപ്രകാരം ഡയറക്ടർക്കും ജീവനക്കാർക്കും മാത്രമാണ്.'), ('V', 'wide', 'പുറത്തുനിന്നുള്ള ഏജൻസിക്ക് ഇത് ബാധകമല്ല.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nഇടപാടുകൾ നടത്തുക', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='പുറത്തുനിന്നുള്ള ഡെവലപ്പർക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമമില്ലെന്ന് പലരും അറിയുന്നില്ല.\nഇത്തരം കാര്യങ്ങളിൽ കൃത്യത പാലിക്കുക.\nകൂടുതൽ അറിയാൻ സ്വെറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Sweat equity is only for employees and directors, not outside agencies.\nKnow the legal rules before issuing shares.\nComment SWEAT to learn more.',
 cap_mg='Devnu share kodukkumbol legal rules ariyuka.\nComment SWEAT for details.')

duo('swd135', 'agency_equity', 'B', 'library', 'ഏജൻസിക്ക് ESOP നൽകാൻ സുഹൃത്ത് പറഞ്ഞു', [('A', 'wide', 'അനൂപേ, വെണ്ടർമാർക്ക് ESOP നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, ഇത് ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമാണ്.'), ('A', 'A', 'പുറത്തുള്ള സ്ഥാപനങ്ങൾക്ക് മറ്റ് വഴികൾ നോക്കണം.'), ('V', 'wide', 'വിലമതിക്കുന്ന ഷെയറുകൾ നൽകുന്നതാണ് വഴി.')],
 'വ്യവസ്ഥകൾ പാലിച്ച്\nഓഹരികൾ നൽകുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='ESOP എന്നത് ജീവനക്കാർക്ക് മാത്രമുള്ളതാണ്.\nപുറത്തുള്ള ഏജൻസികൾക്ക് ഇത് നൽകാനാവില്ല.\nഇതുപോലുള്ള സംശയങ്ങൾക്ക് സ്വെറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='ESOPs are only for employees and directors, not for outside agencies.\nComment SWEAT to know the right routes.',
 cap_mg='ESOP employees nu mathram aanu.\nComment SWEAT for options.')

duo('swd137', 'tech_cofounder', 'B', 'metro', 'ആപ്പ് പണിത ഡെവലപ്പർ പാതിവഴിയിൽ പോയി', [('A', 'wide', 'കിരണേ, തുടക്കത്തിൽ കൊടുത്ത ഷെയർ മുഴുവൻ അവന് കിട്ടി.'), ('V', 'V', 'അഞ്ജലീ, വെസ്റ്റിംഗ് ക്ലിഫ് ഇല്ലാത്തതുകൊണ്ട് ഇത് സംഭവിച്ചു.'), ('A', 'A', 'മാസങ്ങളോ വർഷങ്ങളോ കഴിഞ്ഞേ ഷെയർ പൂർണ്ണമായി കിട്ടാവൂ.'), ('V', 'wide', 'അതാണ് സുരക്ഷിതമായ വഴി.')],
 'വെസ്റ്റിംഗ് ഇല്ലാതെ\nഓഹരി നൽകരുത്', topics.CTAS['sweat'][0], theme='new',
 cap_ml='വെസ്റ്റിംഗും ക്ലിഫും ഇല്ലാതെ ഓഹരി നൽകിയാൽ നഷ്ടം വരാം.\nപാതിവഴിയിൽ പോയാൽ ഓഹരി തിരികെ കിട്ടാൻ ഇത് വേണം.\nകൂടുതൽ അറിയാൻ സ്വെറ്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Without vesting and cliffs, you risk losing shares if someone leaves early.\nComment SWEAT to learn how to protect your company.',
 cap_mg='Vesting illathe share kodukkuka veendum risk aanu.\nComment SWEAT.')

desk('swk006', 'tech_cofounder', 'A', 'കോഡ് വേറെ ആരുടെയെങ്കിലും കയ്യിലാണോ?', [('W', 'wide', 'കോഡ് വേറെ ആരുടെയെങ്കിലും കയ്യിലാണോ? സത്യം പറ, ജിതിൻ കോഡ് തന്നില്ലെങ്കിൽ ഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ഐപി കമ്പനിയുടെ പേരിൽ വാങ്ങണം എന്ന് നീ തന്നെ ഓർക്കണം.'), ('W', 'close', 'അവൻ കോഡ് തന്നില്ലെങ്കിൽ ഞാൻ എന്ത് ചെയ്യും?'), ('K', 'panel:docs', 'ജിതിൻ കോഡ് എഴുതിയപ്പോൾ ഐപി അവകാശങ്ങൾ ഉടൻ കമ്പനിക്ക് കൈമാറുന്ന കരാർ ഒപ്പിട്ടു.'), ('K', 'panel:phone', 'ഗിറ്റ്ഹബ് റെപ്പോകളും ആപ്പ് സ്റ്റോർ അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ തന്നെ സൂക്ഷിച്ചു.'), ('W', 'think:idea', 'അപ്പോൾ അക്കൗണ്ടുകൾ അവന്റെ പേരിൽ അല്ലായിരുന്നോ?'), ('K', 'panel:shield', 'അല്ല, ഡെവലപ്പർമാർക്ക് ഷെയർ നൽകും മുമ്പ് ഐപി ഉറപ്പായും കമ്പനി സ്വന്തമാക്കണം.'), ('K', 'panel:tick', 'ഇല്ലെങ്കിൽ നിക്ഷേപകർ ഡ്യൂ ഡിലിജൻസിൽ ഇത് തടയും.'), ('W', 'gag:papers', 'എന്റെ സർവതും അവന്റെ കയ്യിലായല്ലോ!'), ('K', 'react:laugh', 'വിവരങ്ങൾ അറിഞ്ഞു പ്രവർത്തിച്ചാൽ വലിയ പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.'), ('W', 'close', 'ഇനി മുതൽ എല്ലാം കമ്പനിയുടെ പേരിൽ തന്നെയാക്കും.')],
 'കോഡ് കമ്പനി സ്വന്തമാക്കൂ\nഅക്കൗണ്ടുകൾ ഭദ്രമാക്കൂ', topics.CTAS['sweat'][0], example='ജിതിൻ', theme='faq', opener='laptop',
 cap_ml='ഡെവലപ്പർമാർക്ക് ഷെയർ നൽകും മുമ്പ് കോഡും ഐപിയും കമ്പനിയുടെ പേരിൽ മാറ്റുക. നിക്ഷേപകർ ഇത് പരിശോധിക്കും.',
 cap_en='Ensure code and IP are assigned to the company before issuing shares to developers.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

desk('swk007', 'agency_equity', 'A', 'ഏജൻസിക്ക് ഷെയർ കൊടുക്കാമോ?', [('W', 'wide', 'ഏജൻസിക്ക് ഷെയർ കൊടുത്താൽ\nഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമമില്ല.'), ('W', 'close', 'പിന്നെ സക്കീർക്ക് എങ്ങനെയാണ് ഷെയർ നൽകേണ്ടത്?'), ('K', 'panel:docs', 'സക്കീർ കൃത്യമായ മൂല്യം നിശ്ചയിച്ചാണ് ഓഹരി നൽകിയത്.'), ('K', 'panel:scale', 'അല്ലെങ്കിൽ ക്യാഷും കുറഞ്ഞ ഓഹരിയും നൽകാം.'), ('W', 'think:idea', 'സ്വെറ്റ് ഇക്വിറ്റി ജീവനക്കാർക്ക് അല്ലേ നൽകുന്നത്?'), ('K', 'panel:certificate', 'അതെ, അത് ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമാണ്.'), ('K', 'panel:warning', 'പുറത്തുനിന്നുള്ള ഏജൻസികൾക്ക് ഇത് ബാധകമല്ല.'), ('W', 'gag:shake', 'ഇത് ഞാൻ അറിഞ്ഞിരുന്നില്ലേ!'), ('K', 'react:laugh', 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.'), ('W', 'close', 'ശരി, ശ്രദ്ധിക്കാം.')],
 'ഏജൻസിക്ക് ഷെയർ നൽകും മുമ്പ്\nനിയമവശങ്ങൾ നോക്കൂ', topics.CTAS['sweat'][1], example='സക്കീർ', theme='faq', opener='office',
 cap_ml='പുറത്തുനിന്നുള്ള ഏജൻസികൾക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാനാവില്ല. കൃത്യമായ മൂല്യനിർണ്ണയത്തോടെ ഓഹരി നൽകുന്ന വഴികൾ നോക്കുക.',
 cap_en='Sweat equity cannot be given to outside agencies. Use valued share issues or cash arrangements instead.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

