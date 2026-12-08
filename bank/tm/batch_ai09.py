# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd055', 'food_brand', 'B', 'home', 'കമ്പനി പേര് കിട്ടി.\nട്രേഡ്മാർക്ക് ആയി എന്ന് കരുതുന്നു.', [('A', 'wide', 'അരുണേ, കമ്പനി പേര് കിട്ടിയല്ലോ, ഇനി ബ്രാൻഡ് സുരക്ഷിതമാണ്.'), ('V', 'V', 'സ്നേഹേ, അതല്ലേ എല്ലാവരും പറയുന്നത്?'), ('A', 'A', 'അതല്ല, കമ്പനി പേര് അംഗീകാരം കിട്ടിയാലും ബ്രാൻഡ് സംരക്ഷണം കിട്ടില്ല.'), ('V', 'wide', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ আলাদা ഫയൽ ചെയ്യണം.')],
 'കമ്പനി പേര് വേറെ;\nബ്രാൻഡ് രജിസ്ട്രേഷൻ വേറെ.', topics.CTAS['tm'][1], theme='faq',
 cap_ml='കമ്പനി പേര് കിട്ടിയാൽ ബ്രാൻഡ് സേഫ് ആണെന്ന് കരുതുന്നുണ്ടോ? അതല്ല സത്യം. ട്രേഡ്മാർക്ക് വേറെ തന്നെ ഫയൽ ചെയ്യണം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='Got your company name approved? That does not mean your brand is protected. Trademark is entirely separate. Drop your questions below.',
 cap_mg='Company name kittiyal brand safe aanennu karuthunundo? Athalla sathyam. Trademark vera thanne file cheyyanam. Ningalude sanchayangal thazhe chodikko.')

duo('tmd056', 'd2c_brand', 'A', 'rooftop', '45 ക്ലാസുകളിൽ\nഏതാണ് വേണ്ടത്?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങൾ വിൽക്കുന്നത് വസ്ത്രങ്ങൾ ആണ്.'), ('V', 'V', 'ആര്യേ, ഭക്ഷണ സാധനങ്ങളുടെ ക്ലാസിൽ ഫയൽ ചെയ്താൽ മതിയോ?'), ('A', 'A', 'ഇല്ല, ഏത് ഉൽപ്പന്നമാണോ വിൽക്കുന്നത് ആ ക്ലാസിൽ തന്നെ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ആകെ 45 ക്ലാസുകൾ ഉണ്ട്.')],
 'വിൽക്കുന്ന ഉൽപ്പന്നം;\nശരിയായ ക്ലാസ്.', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്കിൽ ആകെ 45 ക്ലാസുകൾ ഉണ്ട്. നിങ്ങളുടെ ബിസിനസ് ഏത് ക്ലാസിലാണ് വരുന്നത് എന്ന് അറിയാമോ? കമെന്റ് ചെയ്യൂ.',
 cap_en='There are 45 classes in trademarks. Do you know which class your business falls under? Comment below.',
 cap_mg='Trademarkil aake 45 classukal undu. Ningalude business eith classil aanu varunnathu ennu ariyamo? Comment cheyyoo.')

duo('tmd057', 'food_brand', 'A', 'library', 'ഒബ്ജക്ഷൻ വന്നു.\n30 ദിവസം കഴിഞ്ഞു.', [('A', 'wide', 'അനൂപേ, ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ മെയിൽ വന്നിട്ട് ഒരു മാസം കഴിഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി മറുപടി കൊടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം.'), ('V', 'wide', 'സമയം കഴിഞ്ഞാൽ അപേക്ഷ തള്ളിപ്പോകും.')],
 '30 ദിവസത്തിനുള്ളിൽ\nമറുപടി നൽകുക.', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നാൽ കൃത്യസമയത്ത് മറുപടി നൽകേണ്ടത് വളരെ പ്രധാനമാണ്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Answering a trademark objection on time is crucial. Share this with others who might need to know.',
 cap_mg='Trademark objection vannal krithyasamayathu marupadi nalkendathu valiya pradhanamanu. Ee vivaram mattulllavarilekku ethikku.')

duo('tmd058', 'app_founder', 'A', 'metro', 'ബ്രാൻഡ് രജിസ്ട്രേഷൻ\nഎത്ര കാലം നിൽക്കും?', [('A', 'wide', 'കിരണേ, ഒരുതവണ ട്രേഡ്മാർക്ക് കിട്ടിയാൽ പിന്നെ നോക്കേണ്ടി വരില്ലേ?'), ('V', 'V', 'അഞ്ജലീ, ആജീവനാന്തം ആ പദവി കിട്ടുമോ?'), ('A', 'A', 'ഇല്ല, ട്രേഡ്മാർക്കിന്റെ കാലാവധി 10 വർഷം മാത്രമാണ്.'), ('V', 'wide', 'കാലാവധി കഴിയുമ്പോൾ കൃത്യമായി പുതുക്കണം.')],
 '10 വർഷം കൂടുമ്പോൾ\nപുതുക്കുക.', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ എക്കാലത്തേക്കും ഉള്ളതാണെന്ന് കരുതുന്നുണ്ടോ? കാലാവധിയെക്കുറിച്ച് അറിയാമോ? വിശദമായി അറിയാൻ കമെന്റ് ചെയ്യൂ.',
 cap_en='Do you think a trademark registration lasts forever? Do you know about its validity? Comment to learn more.',
 cap_mg='Trademark registration ekkalathekku ullathanennu karuthunundo? Kalavadhiyeppatti ariyamo? Vishadamaayi ariyaan comment cheyyoo.')

duo('tmd059', 'copied_brand', 'A', 'office', 'ജേണലിൽ വന്നാൽ\nകാര്യം കഴിഞ്ഞോ?', [('A', 'wide', 'രാഹുലേ, ട്രേഡ്മാർക്ക് ജേണലിൽ പേര് വന്നു കഴിഞ്ഞു.'), ('V', 'V', 'നേഹ, ഇനി ആർക്കും എതിർക്കാൻ പറ്റില്ലല്ലോ?'), ('A', 'A', 'അതല്ല, ജേണൽ പ്രസിദ്ധീകരിച്ച് 4 മാസത്തിനകം ആർക്കും എതിർപ്പ് ഉന്നയിക്കാം.'), ('V', 'wide', 'ഓപ്പോസിഷൻ വരാൻ സാധ്യതയുള്ള സമയമാണിത്.')],
 '4 മാസത്തെ\nഓപ്പോസിഷൻ കാലയളവ്.', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ വന്നതിനു ശേഷവും എതിർപ്പുകൾ വരാം. 4 മാസമാണ് ഇതിന്റെ സമയപരിധി. ഈ കാര്യം ശ്രദ്ധിക്കുക.',
 cap_en='Oppositions can arise even after the trademark appears in the journal. The window is 4 months. Keep this in mind.',
 cap_mg='Trademark journalil vannathinu seshavum edhippukal varam. 4 masamanu ithinte samayaparidhi. Ee karyam sraddhikkuka.')

duo('tmt060', 'food_brand', 'B', 'home', '3 കാര്യം:\nബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ.', [('A', 'wide', 'അരുണേ, പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ ബ്രാൻഡ് നെയിം ആദ്യം നോക്കണം.'), ('V', 'V', 'സ്നേഹേ, രജിസ്ട്രിയിൽ കൃത്യമായി ഫയൽ ചെയ്യുക.'), ('A', 'A', 'വരുന്ന ഒബ്ജക്ഷനുകൾക്ക് സമയത്ത് മറുപടി നൽകണം.'), ('V', 'wide', 'ലഭിച്ച ശേഷം കൃത്യമായ ഇടവേളകളിൽ പുതുക്കുക.')],
 'ബ്രാൻഡ് സംരക്ഷണം\nതുടക്കത്തിലെ കരുതൽ.', topics.CTAS['tm'][1], theme='tip',
 cap_ml='നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? ഈ റീൽ നിങ്ങളുടെ സംരംഭകനായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know the key steps to protect your brand? Send this reel to your entrepreneur friend.',
 cap_mg='Ningalude brand surakshithamaakkan sraddhikkenda pradhana karyangal enthennukal aanennu ariyamo? Ee reel ningalude samrambhakanaya suhruthinu ayachu kodukku.')

