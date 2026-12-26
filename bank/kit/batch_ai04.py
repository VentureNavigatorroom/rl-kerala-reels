# kit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd018', 'food_business', 'A', 'office', 'കഫേ തുറക്കാൻ FSSAI ലൈസൻസ് എപ്പോൾ\nവേണം?', [('A', 'wide', 'രാഹുലേ, പുതിയ കഫേയിൽ പലതരം സ്നാക്സ് ഉണ്ടാക്കുന്നുണ്ട്.'), ('V', 'V', 'നേഹ, ഇതിന് തുടക്കത്തിൽ തന്നെ ലൈസൻസ് വേണോ?'), ('A', 'A', 'വലിയ യൂണിറ്റുകൾക്ക് ലൈസൻസും ചെറിയവയ്ക്ക് രജിസ്ട്രേഷനും വേണം.'), ('V', 'wide', 'ഭക്ഷണശാലകൾക്ക് FSSAI അനുമതി നിർബന്ധമാണ്.')],
 'കൃത്യമായ ലൈസൻസ് എടുക്കൂ\nസുരക്ഷിതമായി ബിസിനസ് നടത്തൂ', topics.CTAS['kit'][0], theme='crm',
 cap_ml='കഫേ അല്ലെങ്കിൽ റെസ്റ്റോറന്റ് തുടങ്ങുമ്പോൾ FSSAI ലൈസൻസ് എങ്ങനെ എടുക്കണം എന്ന് നോക്കാം. നിങ്ങളുടെ ബിസിനസ് വളർത്താൻ ഇത് സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Learn when a food business needs an FSSAI licence or registration. Share this helpful checklist with fellow entrepreneurs.',
 cap_mg='Kafe tudangan FSSAI licence eppol venamennu nokku. ee vivaram mattulllavarkku share cheyyu.')

duo('ktd019', 'retail_shop', 'A', 'library', 'ഷോപ്പിന് ജി.എസ്.ടി നമ്പർ എടുക്കാൻ\nഎപ്പോൾ?', [('A', 'wide', 'അനൂപേ, പുതിയ കടയുടെ വിൽപ്പന പരിധി കൂടുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ തന്നെ ജി.എസ്.ടി എടുക്കണോ?'), ('A', 'A', 'വിൽപ്പന പരിധി കടക്കുമ്പോൾ ജി.എസ്.ടി നിർബന്ധമാണ്.'), ('V', 'wide', 'ചില ഓൺലൈൻ വിൽപ്പനയ്ക്ക് ആദ്യ നാൾ തൊട്ട് വേണം.')],
 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക\nവ്യാപാരം സുരക്ഷിതമാക്കുക', topics.CTAS['kit'][1], theme='faq',
 cap_ml='കട തുടങ്ങുമ്പോൾ ജി.എസ്.ടി രജിസ്ട്രേഷൻ എപ്പോൾ ആവശ്യമാണെന്ന് അറിയാമോ? ഈ നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കുക.',
 cap_en='Understand when your retail shop requires mandatory GST registration according to turnover limits.',
 cap_mg='Kada tudangumbol GST registration eppol avashyamannennu ariamo? ee niyamangal manassilakku.')

duo('ktd021', 'clinic_owner', 'B', 'hospital', 'ക്ലിനിക്ക് തുടങ്ങാൻ അനുമതികൾ\nഎന്തൊക്കെ?', [('A', 'wide', 'ജോസഫേ, പുതിയ ക്ലിനിക്ക് തുടങ്ങാൻ ഒരുങ്ങുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, എവിടെയൊക്കെയാണ് അനുമതി വാങ്ങേണ്ടത്?'), ('A', 'A', 'ക്ലിനിക്കൽ എസ്റ്റാബ്ലിഷ്മെന്റ് നിയമപ്രകാരം രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'ബയോമെഡിക്കൽ വേസ്റ്റ് അനുമതിയും നിർബന്ധമാണ്.')],
 'എല്ലാ അനുമതികളും നേടുക\nപ്രവർത്തനം തുടങ്ങുക', topics.CTAS['kit'][1], theme='crm',
 cap_ml='ക്ലിനിക്ക് അല്ലെങ്കിൽ ലബോറട്ടറി തുടങ്ങുമ്പോൾ ആവശ്യമായ പ്രധാന ലൈസൻസുകൾ എന്തൊക്കെയാണെന്ന് അറിയുക.',
 cap_en='Check out the essential registrations and biomedical waste clearances required for starting a clinic.',
 cap_mg='Clinic allengil laboratory tudangumbol avashyamaya licences entokkeyannennu ariyu.')

duo('ktd023', 'manufacturer', 'A', 'gym', 'നിർമ്മാണ യൂണിറ്റിന് മലിനീകരണ\nനിയന്ത്രണം വേണം', [('A', 'wide', 'ജസ്റ്റിനേ, ചെറിയ തോതിൽ ഉൽപ്പാദന യൂണിറ്റ് തുടങ്ങുന്നു.'), ('V', 'V', 'റിയാ, ആദ്യം ഏത് ലൈസൻസാണ് എടുക്കേണ്ടത്?'), ('A', 'A', 'ഉദ്യാം രജിസ്ട്രേഷനും മലിനീകരണ ബോർഡ് അനുമതിയും വേണം.'), ('V', 'wide', 'വ്യവസായത്തിന്റെ വലിപ്പത്തിനനുസരിച്ച് അനുമതികൾ മാറും.')],
 'വ്യവസായം നിയമപരമാക്കുക\nപ്രശ്നങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['kit'][1], theme='new',
 cap_ml='ഒരു നിർമ്മാണ യൂണിറ്റ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന അനുമതികളെക്കുറിച്ച് മനസ്സിലാക്കൂ.',
 cap_en='Understand the initial clearances and Udyam registration required for starting a manufacturing unit.',
 cap_mg='Oru nirmana unit tudangumbol arinjirikkanam pradhana anumatikale kuricchu manassilakku.')
