# kit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd043', 'food_business', 'B', 'office', 'കഫേ തുടങ്ങാൻ എന്തൊക്കെ ലൈസൻസ് വേണം?', [('A', 'wide', 'രാഹുലേ, പുതിയ കഫേ തുടങ്ങുമ്പോൾ പലർക്കും സംശയമാണ്.'), ('V', 'V', 'നേഹ, ആദ്യം എവിടെയാണ് അപേക്ഷിക്കേണ്ടത്?'), ('A', 'A', 'ആദ്യം FSSAI ലൈസൻസും പിന്നെ ലോക്കൽ ബോഡി അനുമതിയും വേണം.'), ('V', 'wide', 'ശരിയായ ക്രമത്തിൽ എടുത്താൽ തടസ്സങ്ങൾ ഒഴിവാക്കാം.')],
 'കൃത്യമായ ഘട്ടങ്ങൾ\nപാലിച്ചു തുടങ്ങൂ', topics.CTAS['kit'][0], theme='crm',
 cap_ml='കഫേ തുടങ്ങാൻ വേണ്ട ലൈസൻസുകൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Check the licensing steps for starting a café. Comment your questions below.',
 cap_mg='Cafe tudangan vendat licenses entokke aanennu nokku. Ningalude sanchayangal comment cheyyu.')

duo('ktd044', 'retail_shop', 'B', 'library', 'ഷോപ്പ് തുടങ്ങുമ്പോൾ ജി.എസ്.ടി എപ്പോൾ\nവേണം?', [('A', 'wide', 'അനൂപേ, കട തുടങ്ങുമ്പോൾ തന്നെ ജി.എസ്.ടി നിർബന്ധമാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, വിറ്റുവരവ് പരിധി കടക്കുമ്പോൾ ജി.എസ്.ടി എടുക്കണം.'), ('A', 'A', 'എന്നാൽ ചില ഓൺലൈൻ വിൽപ്പനയ്ക്ക് ആദ്യമേ വേണം.'), ('V', 'wide', 'വ്യാപാര സ്വഭാവം അറിഞ്ഞ് ജി.എസ്.ടി എടുക്കുക.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nവ്യാപാരം തുടങ്ങൂ', topics.CTAS['kit'][1], theme='faq',
 cap_ml='ഷോപ്പിന് എപ്പോഴാണ് ജി.എസ്.ടി വേണ്ടത് എന്ന് അറിയാമോ? വിശദമായി അറിയാൻ SHOPKIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know when GST is needed for a shop? Comment SHOPKIT to know in detail.',
 cap_mg='Shopinu eppozhanu GST vendathu ennariyamo? Visadamaayi ariyാൻ SHOPKIT ennu comment cheyyu.')

duo('ktd047', 'exporter', 'A', 'metro', 'വിദേശത്തേക്ക് കയറ്റുമതി ചെയ്യാൻ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'കിരണേ, പുറംനാടുകളിലേക്ക് ഉൽപ്പന്നങ്ങൾ അയക്കാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, ആദ്യം ഡയറക്ടർ ജനറൽ ഓഫ് ഫോറിൻ ട്രേഡിൽ നിന്ന് IEC എടുക്കണം.'), ('A', 'A', 'പിന്നെ ജി.എസ്.ടിയും ബാങ്കിൽ AD കോഡും ആവശ്യമാണ്.'), ('V', 'wide', 'ഓരോ രാജ്യത്തിന്റെയും നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.')],
 'കയറ്റുമതി നടപടികൾ\nകൃത്യമായി ചെയ്യൂ', topics.CTAS['kit'][0], theme='crm',
 cap_ml='കയറ്റുമതി തുടങ്ങാൻ ആവശ്യമായ പ്രധാന രേഖകൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know the key documents needed to start exporting? Comment below.',
 cap_mg='Kayatumathi tudangan avashyamaya pradhana rekhagal entokke aanennu ariyamo? Comment cheyyu.')

desk('ktk002', 'retail_shop', 'A', 'ഷോപ്പ് തുടങ്ങുമ്പോൾ\nGST എപ്പോൾ വേണം?', [('W', 'wide', 'സത്യം പറ, റോസ്മേരി പുതിയ കട തുടങ്ങുമ്പോൾ ജി.എസ്.ടി നമ്പർ നിർബന്ധമായും എടുക്കണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പരിധി കടന്നാൽ നീ തന്നെ എടുക്കണം.'), ('W', 'close', 'തുടക്കത്തിൽ തന്നെ എടുത്തുകൂടേ?'), ('K', 'panel:docs', 'ആദ്യം സ്ഥാപനത്തിന്റെ പേരും ഘടനയും തീരുമാനിക്കണം.'), ('K', 'panel:bank', 'തുടർന്ന് കറന്റ് അക്കൗണ്ട് ഓപ്പൺ ചെയ്യണം.'), ('W', 'think:shop', 'പിന്നെ എപ്പോഴാണ് ജി.എസ്.ടി വരുന്നത്?'), ('K', 'panel:tick', 'വ്യാപാര വിറ്റുവരവ് പരിധി എത്തുമ്പോൾ ജി.എസ്.ടി നിർബന്ധമാണ്.'), ('K', 'panel:shield', 'ഒപ്പം കേരള ഷോപ്സ് ആന്റ് എസ്റ്റാബ്ലിഷ്മെന്റ് രജിസ്ട്രേഷനും എടുക്കണം.'), ('W', 'gag:papers', 'ഇത്രയും കടലാസുകളോ?'), ('K', 'react:laugh', 'ആവശ്യത്തിന് അനുസരിച്ച് ചെയ്താൽ മതി.'), ('W', 'close', 'ശരി, ഇത് മനസ്സിലായി.')],
 'ചട്ടങ്ങൾ അറിഞ്ഞ്\nവ്യാപാരം തുടങ്ങാം', topics.CTAS['kit'][1], example='റോസ്മേരി', theme='faq', opener='notice',
 cap_ml='ഒരു റീട്ടെയിൽ ഷോപ്പ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട ലൈസൻസുകളും രജിസ്ട്രേഷനുകളും എന്തൊക്കെ? വിവരങ്ങൾ അറിയാം. കമന്റ് ചെയ്യൂ.',
 cap_en='Essential registrations and licences needed when starting a retail shop in Kerala.',
 cap_mg='റീട്ടെയിൽ ഷോപ്പ് തുടങ്ങുമ്പോൾ ജി.എസ്.ടിയും മറ്റ് ലൈസൻസുകളും എപ്പോൾ വേണം? അറിയാൻ കമന്റ് ചെയ്യൂ.')

