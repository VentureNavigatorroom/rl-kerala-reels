# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd146', 'messy_shares', 'B', 'library', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്\nകമ്പനിയിൽ ഉണ്ടോ?', [('A', 'wide', 'അനൂപേ, ഓഹരി ഉടമകളുടെ കൃത്യമായ കണക്ക് എവിടെയാണ്?'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് എക്സൽ ഷീറ്റിൽ നോക്കി ചെയ്യാറില്ലേ.'), ('A', 'A', 'കമ്പനിക്ക് ഔദ്യോഗികമായി രജിസ്റ്റർ വേണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായി സൂക്ഷിച്ചില്ലെങ്കിൽ പണിയാകും.')],
 'കൃത്യമായ കണക്ക്\nവളർച്ചയ്ക്ക് അത്യാവശ്യം', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയിലെ ഓഹരി ഉടമകളുടെ വിവരങ്ങൾ എങ്ങനെ കൃത്യമായി സൂക്ഷിക്കാമെന്ന് അറിയാമോ?\nകൂടുതൽ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know how to maintain shareholder details accurately in your company?\nComment below to know more.',
 cap_mg='Kampaniyile ohari udamakalude vivarangal engane krithyamayi sookshikkamenn ariyamo?\nKooduthal ariyaan thazhe comment cheyyoo.')

duo('ctd147', 'share_transfer', 'B', 'rooftop', 'ഷെയർ കൈമാറ്റം ചെയ്തോ\nPAS-3 നൽകിയോ?', [('A', 'wide', 'ശ്യാമേ, ഞാൻ സുഹൃത്തിന് കുറച്ചു ഷെയർ നൽകി.'), ('V', 'V', 'ആര്യേ, സ്റ്റാമ്പ് പേപ്പറിൽ എഴുതി ഒപ്പിട്ടോ.'), ('A', 'A', 'അതെ, പിന്നെ സർക്കാറിലേക്ക് എന്ത് ചെയ്യണം?'), ('V', 'wide', 'റോക്കിലേക്ക് അലോട്ട്മെന്റ് വിവരം നൽകണം.')],
 'കൃത്യമായ ഫയലിംഗ്\nവളരെ പ്രധാനം', topics.CTAS['cap'][1], theme='new',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?\nകൂടുതൽ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='What are the important things to keep in mind during share transfers?\nComment below to know more.',
 cap_mg='Share kaimattam cheyumbol sraddhikkenda pradhana karyangal enthennakkandanu?\nKooduthal ariyaan thazhe comment cheyyoo.')

duo('ctd150', 'pre_round', 'B', 'office', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ\nകണക്ക് തെറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ നിക്ഷേപകൻ കമ്പനിയിലേക്ക് വരുന്നുണ്ട്.'), ('V', 'V', 'നേഹ, അതിന്റെ രേഖകൾ എല്ലാം കൃത്യമാണോ.'), ('A', 'A', 'എക്സൽ ഷീറ്റിൽ കണക്കുകൾ ഒക്കെ ഉണ്ട്.'), ('V', 'wide', 'ഡ്യൂ ഡിലിജൻസിൽ കണക്ക് നോക്കും.')],
 'കണക്കുകൾ സൂക്ഷിക്കുക\nഎല്ലാ ദിവസവും', topics.CTAS['cap'][0], theme='new',
 cap_ml='നിക്ഷേപകർ വരുമ്പോൾ കമ്പനിയുടെ രേഖകളിൽ എന്തൊക്കെയാണ് പരിശോധിക്കുന്നത്?\nകൂടുതൽ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='What do investors check in company records when they invest?\nComment below to know more.',
 cap_mg='Nishepakar varumbol kampaniyude rekhakalil enthennakkandanu parisohikkunnathu?\nKooduthal ariyaan thazhe comment cheyyoo.')
