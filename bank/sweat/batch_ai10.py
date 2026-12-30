# sweat: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd075', 'agency_equity', 'B', 'metro', 'ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി\nനൽകാൻ നിയമം അനുവദിക്കുമോ?', [('A', 'wide', 'കിരണേ, ഞങ്ങളുടെ ആപ്പ് ചെയ്തു തരുന്ന ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, സ്വെറ്റ് ഇക്വിറ്റി ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമേ നൽകാൻ കഴിയൂ.'), ('A', 'A', 'അപ്പോൾ ഏജൻസിക്ക് ഷെയർ നൽകാൻ വേറെ എന്താണ് വഴി?'), ('V', 'wide', 'ശരിയായ വാല്യുവേഷൻ നടത്തി ഷെയർ ഇഷ്യൂ ചെയ്യുകയോ കരാർ ഉണ്ടാക്കുകയോ വേണം.')],
 'ഏജൻസിക്ക് നൽകാൻ\nസ്വെറ്റ് ഇക്വിറ്റി പറ്റില്ല', topics.CTAS['sweat'][1], theme='new',
 cap_ml='പുറത്തുള്ള ഒരു ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമപരമായി കഴിയില്ല. കമ്പനി നിയമം അനുസരിച്ച് ഇത് ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമുള്ളതാണ്. ഏജൻസികൾക്ക് ഷെയർ നൽകാൻ മറ്റ് വഴികൾ നോക്കണം.',
 cap_en='Legally, sweat equity cannot be issued to an outside agency. Under the Companies Act, it is reserved for employees and directors only. Look for other share issue routes for agencies.',
 cap_mg='Purathulla oru agency-kku sweat equity nalkan niyamaparamayi kazhiyilla. Company niyamam anusarichu ithu jeevanakkarkkum director-markkum mathramullathannu. Agency-kalkku share nalkan matta vazhikal nokkanam.')

duo('swd076', 'tech_cofounder', 'A', 'rooftop', 'കോഡ് ഡെവലപ്പറുടെ പേരിൽ\nആണോ? ഐപി ശ്രദ്ധിക്കുക', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ ആപ്പിന്റെ കോഡ് എല്ലാം ഡെവലപ്പറുടെ ഗിറ്റ്ഹബ്ബ് അക്കൗണ്ടിലാണ്.'), ('V', 'V', 'ആര്യേ, അത് അപകടമാണ്, എല്ലാ ഐപി അവകാശങ്ങളും കമ്പനിയുടെ പേരിലായിരിക്കണം.'), ('A', 'A', 'ഷെയർ കൊടുത്ത സ്ഥിതിക്ക് ഐപി തനിയെ കമ്പനിക്ക് കിട്ടില്ലേ?'), ('V', 'wide', 'ഇല്ല, ഐപി അസൈൻമെന്റ് കരാർ ഒപ്പിടുകയും അക്കൗണ്ടുകൾ കമ്പനി പേരിലാക്കുകയും വേണം.')],
 'ഐപി അവകാശങ്ങൾ\nകമ്പനി പേരിൽ ഉറപ്പാക്കൂ', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='ഡെവലപ്പർക്ക് ഷെയർ നൽകിയാലും കോഡിന്റെയും ഡിസൈനിന്റെയും അവകാശം കമ്പനിക്ക് ലഭിക്കണം. ഗിറ്റ്ഹബ്ബ്, ക്ലൗഡ് അക്കൗണ്ടുകൾ കമ്പനിയുടെ പേരിൽ തന്നെയാണെന്ന് ഉറപ്പാക്കുക. അല്ലെങ്കിൽ ഇൻവെസ്റ്റർമാർ വരുമ്പോൾ പ്രശ്നമാകും.',
 cap_en="Even if you give equity, ensure all IP rights belong to the company. Repositories and cloud accounts must be in the company's name. This is crucial for investor due diligence.",
 cap_mg='Developer-kku share nalkiyalum code-inteyum design-inteyum avakasham company-kku labhikkanam. GitHub, cloud account-ukal company-ude peril thanneyannu urappakkuka. Allengil investor-mar varumbol prashnamakum.')

duo('swt077', 'advisor_equity', 'A', 'library', '3 കാര്യം: അഡ്വൈസർക്ക്\nഷെയർ നൽകുമ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'അനൂപേ, കമ്പനി അഡ്വൈസർക്ക് ഷെയർ നൽകുമ്പോൾ എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യം ഒരു ക്യാപ് നിശ്ചയിക്കുക, അവർ സഹായിക്കുന്ന കാലം മാത്രം ഷെയർ നൽകുക.'), ('A', 'A', 'അവർ എപ്പോഴെങ്കിലും പോയാൽ ആ ഷെയർ തിരികെ എടുക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റും, വെസ്റ്റിംഗും ബൈ-ബാക്ക് നിബന്ധനകളും കരാറിൽ വ്യക്തമായി എഴുതണം.')],
 'അഡ്വൈസർ ഇക്വിറ്റിക്ക്\nപരിധി നിശ്ചയിക്കുക', topics.CTAS['sweat'][1], theme='tip',
 cap_ml='അഡ്വൈസർമാർക്ക് നൽകുന്ന ഷെയറുകൾക്ക് കൃത്യമായ പരിധി വേണം. അവർ കമ്പനിയെ സഹായിക്കുന്ന കാലയളവിൽ മാത്രം ഷെയർ ലഭിക്കുന്ന രീതിയിൽ വെസ്റ്റിംഗ് ക്രമീകരിക്കുക. കരാറിൽ ബൈ-ബാക്ക് വ്യവസ്ഥകൾ ഉൾപ്പെടുത്തുക.',
 cap_en='Set a cap on advisor equity and ensure it vests only while they are actively helping. Include buy-back terms in the agreement to handle departures. What terms do you have for your advisors?',
 cap_mg='Advisor-markku nalkunna share-ukalkku krithyamaya paridhi venam. Avar company-ye sahayikkunna kalayalavil mathram share labhikkunna reethiyil vesting kramikkarikkuka. Kararil buy-back vyavasthakal ulppeduthuka.')

duo('swd079', 'dev_for_equity', 'B', 'gym', 'ഷെയർ ലഭിക്കുന്നവർക്കും\nനികുതി ബാധ്യത ഉണ്ടോ?', [('A', 'wide', 'ജസ്റ്റിനേ, പണത്തിന് പകരം ഷെയർ വാങ്ങുമ്പോൾ ടാക്സ് നൽകേണ്ടി വരുമോ?'), ('V', 'V', 'റിയാ, അതെ, ഷെയർ ലഭിക്കുന്ന വ്യക്തിക്ക് അത് വരുമാനമായി കണക്കാക്കി ടാക്സ് വരാം.'), ('A', 'A', 'ഇൻവെസ്റ്റർമാർക്ക് ടാക്സ് ഒഴിവാക്കിയത് ഇതിനും ബാധകമാണോ?'), ('V', 'wide', 'ഇല്ല, സർവീസിന് പകരമായി ഷെയർ കിട്ടുമ്പോൾ അത് സ്വീകരിക്കുന്ന ആൾക്ക് ടാക്സ് വരാം.')],
 'ഷെയർ കിട്ടുമ്പോഴും\nടാക്സ് ശ്രദ്ധിക്കുക', topics.CTAS['sweat'][1], theme='new',
 cap_ml='ഷെയർ വാങ്ങുന്നത് ലാഭമാണെന്ന് കരുതുമ്പോഴും അതിന്മേലുള്ള നികുതി ബാധ്യത പലരും മറന്നുപോകുന്നു. സേവനത്തിന് പകരമായി ഷെയർ ലഭിക്കുമ്പോൾ അത് വരുമാനമായി കണ്ട് നികുതി നൽകേണ്ടി വന്നേക്കാം. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en="While receiving equity sounds like a gain, don't forget the tax implications. Shares received in exchange for services can be treated as income and taxed. Do you have questions about equity taxation?",
 cap_mg='Share vangunnathu labhamannu karuthumbolum athinmelulla nikuthi badhyatha palarum marannupokunnu. Sevanathinu pakaramayi share labhikkumbol athu varumanamayi kandu nikuthi nalkendi vannekkam. Ithinekkurichu ningalkku enthengilum samshayamundo?')

duo('swd080', 'tech_cofounder', 'A', 'home', 'ഷെയർ കൊടുത്തു തുടങ്ങും മുമ്പ്\nഈ വീഡിയോ കാണൂ', [('A', 'wide', 'അരുണേ, ടെക് പാർട്ണർക്ക് എത്ര ശതമാനം ഷെയർ നൽകണം എന്നാണ് സംശയം.'), ('V', 'V', 'സ്നേഹേ, അവർ ഫുൾ ടൈം ഉണ്ടോ അതോ വെറും വെണ്ടർ ആണോ എന്ന് ആദ്യം നോക്കൂ.'), ('A', 'A', 'അവർ വെണ്ടർ ആണെങ്കിൽ ഡയറക്ട് ഷെയർ നൽകുന്നത് റിസ്ക് അല്ലേ?'), ('V', 'wide', 'അതെ, അവർക്ക് കാഷും ചെറിയൊരു സ്റ്റേക്കും നൽകുന്നതാകും ഉചിതം.')],
 'ഷെയർ ചോദിക്കുന്ന സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='ഒരു ടെക് പാർട്ണറെ കൂടെ കൂട്ടുന്നതിന് മുമ്പ് അവരുടെ റോൾ വ്യക്തമായി മനസ്സിലാക്കണം. ഫുൾ ടൈം ജോലി ചെയ്യുന്നവരും വെറും വെണ്ടർമാരും തമ്മിൽ വ്യത്യാസമുണ്ട്. ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Understand the role before giving equity to a tech partner. There's a big difference between a full-time co-founder and a vendor. Send this to a friend who is starting a business.",
 cap_mg='Oru tech partner-e koode koottunnathinu mumpu avarude role vyakthamayi manassilakkanam. Full time joli cheyyunnavarum verum vendor-marum thammil vyathyasamundu. Business thudangan agrahikkunna ningalude suhruthinu ithu ayachu kodukkoo.')

