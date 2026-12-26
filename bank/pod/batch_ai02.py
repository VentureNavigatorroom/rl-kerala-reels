# pod: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('syd002', 'first_time_founder', 'B', 'office', 'സ്റ്റാർട്ടപ്പ് കഥ പറയാൻ ആഗ്രഹമുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, നിങ്ങളുടെ ബിസിനസ്സ് യാത്ര മറ്റുള്ളവരുമായി പങ്കുവെക്കൂ'), ('V', 'V', 'നേഹ, ഞങ്ങൾ അത് പോഡ്കാസ്റ്റിൽ അവതരിപ്പിക്കുന്നു'), ('A', 'A', 'നല്ല ഐഡിയ ഉള്ളവർക്ക് ഇത് വലിയ അവസരമാണ്'), ('V', 'wide', 'നിങ്ങളുടെ കഥയും ഇനീത് ലോകം കേൾക്കട്ടെ')],
 'കഥ പങ്കുവെക്കൂ\nമറ്റുള്ളവർക്ക് പ്രചോദനമാകൂ', topics.CTAS['pod'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് യാത്ര ഞങ്ങളുടെ പോഡ്കാസ്റ്റിലൂടെ പങ്കുവെക്കൂ. ഇത് തികച്ചും സൗജന്യമാണ്. നിങ്ങളുടെ കഥ ഇന്ന് തന്നെ അയക്കൂ.',
 cap_en='Share your business journey with us through our podcast. It is completely free. Send your story today.',
 cap_mg='Ningalude business yatra njangalude podcast-il share cheyyoo. Ithu free aanu. Story innu thanne ayakku.')

duo('syd003', 'small_town_founder', 'B', 'library', 'ആളുകൾ ശ്രദ്ധിക്കാത്ത നല്ലൊരു\nസ്റ്റാർട്ടപ്പ് കഥ', [('A', 'wide', 'അനൂപേ, ചെറിയ നാടുകളിൽ നിന്ന് വലിയ സ്വപ്നം കാണുന്നവർ'), ('V', 'V', 'ഗ്രീഷ്മേ, അവരുടെ കഷ്ടപ്പാടുകൾ പലരും അറിയുന്നില്ല'), ('A', 'A', 'ആ കഥകൾക്ക് വലിയ മൂല്യമുണ്ട്'), ('V', 'wide', 'നിങ്ങളുടെ വിജയവും അതുപോലെ തന്നെ പ്രധാനമാണ്')],
 'നിങ്ങളുടെ യാത്ര\nലോകം അറിയട്ടെ', topics.CTAS['pod'][0], theme='crm',
 cap_ml='ചെറിയ നാടുകളിൽ നിന്ന് വിജയം പിടിച്ചെടുത്തവരുടെ കഥകൾ ഞങ്ങൾ കേൾക്കാൻ ആഗ്രഹിക്കുന്നു. നിങ്ങളുടെ കഥ കമന്റ് ചെയ്യൂ.',
 cap_en='We want to hear stories of those who achieved success from small towns. Comment your story.',
 cap_mg='Cheriya nadukalil ninnu vijayam pidichathuute kathakal njangal kelkkan agrahikkunnu. Story comment cheyyoo.')

duo('syd004', 'student_founder', 'B', 'classroom', 'പഠനത്തോടൊപ്പം ബിസിനസ്സ് ചെയ്യുന്ന\nവിദ്യാർത്ഥിയാണോ?', [('A', 'wide', 'ആദർശേ, പഠനകാലത്ത് തന്നെ സംരംഭം തുടങ്ങിയവർ'), ('V', 'V', 'നിമ്മീ, പലരും നേരിട്ട പ്രതിസന്ധികൾ ചെറുതല്ല'), ('A', 'A', 'ആ അനുഭവങ്ങൾ പല വിദ്യാർത്ഥികൾക്കും ഊർജ്ജമാകും'), ('V', 'wide', 'നിങ്ങളുടെ ആശയങ്ങളും വഴികളും പങ്കുവെക്കൂ')],
 'വിദ്യാർത്ഥി സംരംഭങ്ങൾ\nവളരട്ടെ ഇനിയും', topics.CTAS['pod'][0], theme='new',
 cap_ml='കോളേജ് കാലത്ത് ബിസിനസ്സ് തുടങ്ങിയ വിദ്യാർത്ഥിയാണോ നിങ്ങൾ? നിങ്ങളുടെ സ്റ്റാർട്ടപ്പ് യാത്ര ഞങ്ങളോട് പറയൂ.',
 cap_en='Are you a student who started a business during college? Tell us your startup journey.',
 cap_mg='College kalathu business tudangiya student ano ningal? Startup yatra njangalodu parayoo.')

duo('syd005', 'comeback_founder', 'B', 'rooftop', 'ബിസിനസ്സിൽ പരാജയപ്പെട്ട് തിരികെ\nവന്നവരാണോ?', [('A', 'wide', 'ശ്യാമേ, തുടക്കത്തിൽ തോറ്റ് പിന്മാറാൻ നിന്നവർ'), ('V', 'V', 'ആര്യേ, പിന്നീട് വലിയ വിജയം നേടിയ കഥകൾ'), ('A', 'A', 'അത്തരം തിരിച്ചുവരവുകൾ ആണ് മറ്റുള്ളവർക്ക് ആവശ്യം'), ('V', 'wide', 'നിങ്ങളുടെ പോരാട്ടം മറ്റുള്ളവരിലേക്ക് എത്തട്ടെ')],
 'തളരാതെ മുന്നോട്ട്\nപോയ വഴി പറയൂ', topics.CTAS['pod'][0], theme='faq',
 cap_ml='പ്രതിസന്ധികളെ തോൽപ്പിച്ച് തിരികെ വന്നവരുടെ കഥകൾ മറ്റുള്ളവർക്ക് വലിയ പാഠമാണ്. നിങ്ങളുടെ അനുഭവങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Stories of those who bounced back overcoming crises are great lessons for others. Share your experiences.',
 cap_mg='Prathisandhikaley tholppichu thirike vannavute kathakal pattularvukku valiya padam aanu. Anubhavangal share cheyyoo.')

duo('syt006', 'first_time_founder', 'A', 'home', '3 കാര്യം: നിങ്ങളുടെ സ്റ്റാർട്ടപ്പ്\nകഥ എങ്ങനെ അയക്കാം', [('A', 'wide', 'അരുണേ, കമ്പനിയുടെ പേരും നിങ്ങളുടെ വിവരങ്ങളും നൽകുക'), ('V', 'V', 'സ്നേഹേ, ഏറ്റവും കഠിനമായ നിമിഷം എന്തായിരുന്നു എന്ന് എഴുതുക'), ('A', 'A', 'നിങ്ങൾ പഠിച്ച പ്രധാന പാഠം എന്താണെന്ന് വ്യക്തമാക്കുക'), ('V', 'wide', 'ഞങ്ങളുടെ ടീം എല്ലാ കഥകളും പരിശോധിക്കുന്നതാണ്')],
 'കഥകൾ അയക്കൂ\nപോഡ്കാസ്റ്റിൽ എത്തൂ', topics.CTAS['pod'][0], theme='tip',
 cap_ml='നിങ്ങളുടെ സ്റ്റാർട്ടപ്പ് കഥ ഞങ്ങൾക്ക് അയച്ചു തരേണ്ട വിധം ഇതാണ്. വിവരങ്ങൾ അയക്കൂ, മികച്ചവയെ ഞങ്ങൾ ബന്ധപ്പെടാം.',
 cap_en='Here is how you can send your startup story to us. Send the details, and we will contact the best ones.',
 cap_mg='Ningalude startup story njangalkku ayachu tharanda vidham ithanu. Vivarangal ayakku, miguthavayey njangal bandhappendam.')

