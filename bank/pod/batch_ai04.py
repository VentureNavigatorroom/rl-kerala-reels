# pod: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('syd013', 'first_time_founder', 'A', 'office', 'നല്ലൊരു സ്റ്റാർട്ടപ്പ് കഥയുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, നിങ്ങളുടെ ബിസിനസ്സ് യാത്ര മറ്റുള്ളവരിലേക്ക് എത്തേണ്ടേ?'), ('V', 'V', 'നേഹ, കഥ എങ്ങനെ പങ്കുവെക്കണമെന്ന് അറിയാമോ?'), ('A', 'A', 'നിങ്ങളുടെ അനുഭവങ്ങൾ പോഡ്\u200cകാസ്റ്റിൽ പറയാം.'), ('V', 'wide', 'കഥകൾ നൽകാം മാറ്റങ്ങൾ സൃഷ്ടിക്കാം.')],
 'കഥകൾ പങ്കുവെക്കൂ\nകൂടുതൽ അറിയൂ', topics.CTAS['pod'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് യാത്ര ഞങ്ങളുടെ പോഡ്\u200cകാസ്റ്റിലൂടെ പങ്കുവെക്കൂ. മികച്ച കഥകൾ ഞങ്ങൾ തിരഞ്ഞെടുക്കുന്നു. നിങ്ങളുടെ കഥ എന്താണ്?',
 cap_en='Share your startup journey on our podcast. We review and feature inspiring founder stories. What is your story?',
 cap_mg='Ningalude business yatra njangalude podcast-il share cheyyoo. Vijayamaya katha ithil parayam. Comment cheyyoo.')

duo('syd015', 'comeback_founder', 'B', 'rooftop', 'കഥ അയക്കാൻ എന്തൊക്കെ വേണം?', [('A', 'wide', 'ശ്യാമേ, സംരംഭകർക്ക് അവരുടെ വിവരങ്ങൾ അയക്കാം.'), ('V', 'V', 'ആര്യേ, കമ്പനിയുടെ പേരും വാട്സാപ്പ് നമ്പറും നൽകണം.'), ('A', 'A', 'ഏറ്റവും കഠിനമായ നിമിഷങ്ങൾ ഇതിൽ ഉൾപ്പെടുത്താം.'), ('V', 'wide', 'ഞങ്ങളുടെ ടീം ഓരോ കഥയും പരിശോധിക്കുന്നുണ്ട്.')],
 'വിവരങ്ങൾ അയക്കൂ\nശ്രദ്ധ നേടൂ', topics.CTAS['pod'][0], theme='new',
 cap_ml='നിങ്ങളുടെ കമ്പനിയുടെ പേരും ചെയ്ത കാര്യങ്ങളും ഞങ്ങൾക്ക് അയക്കൂ. ഞങ്ങളുടെ ടീം ഓരോ കഥയും ശ്രദ്ധയോടെ വായിക്കുന്നുണ്ട്.',
 cap_en='Send your company details and story to us. Our team reads every submission carefully. Share your entrepreneurial journey.',
 cap_mg='Ningalude company details-um kathayum anachu tharoo. Njangalude team ithu vazhi evaluate cheyyum. Comment cheyyoo.')

duo('syt016', 'student_founder', 'B', 'classroom', '3 കാര്യം: കഥ അയക്കുമ്പോൾ\nശ്രദ്ധിക്കുക', [('A', 'wide', 'ആദർശേ, ആദ്യം നിങ്ങളുടെ പേരും സംരംഭത്തിന്റെ പേരും എഴുതുക.'), ('V', 'V', 'നിമ്മീ, രണ്ടാമതായി നിങ്ങൾ എന്താണ് നിർമ്മിക്കുന്നത് എന്ന് വ്യക്തമാക്കുക.'), ('A', 'A', 'മൂന്നാമതായി നിങ്ങൾ പഠിച്ച പ്രധാന പാഠം ചേർക്കുക.'), ('V', 'wide', 'ഈ വിവരങ്ങൾ കൃത്യമായി പങ്കുവെക്കുക.')],
 'കൃത്യമായ വിവരങ്ങൾ\nനൽകുക', topics.CTAS['pod'][0], theme='tip',
 cap_ml='കഥ അയക്കുമ്പോൾ ഈ മൂന്നു കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. കമ്പനി വിവരങ്ങളും പഠിച്ച പാഠങ്ങളും വ്യക്തമാക്കുക. കമന്റ് ചെയ്യൂ.',
 cap_en='Keep these three things in mind when sending your story. Include company details and key lessons learned. Comment below.',
 cap_mg='Katha anachubol ee 3 karyangal sradhikkuka. Company details-um learnings-um clear aayi ezhuthuka. Comment cheyyoo.')

duo('syd017', 'small_town_founder', 'A', 'metro', 'ആളുകൾ ശ്രദ്ധിക്കാത്ത നല്ലൊരു കഥ', [('A', 'wide', 'കിരണേ, ചെറിയ സ്ഥലങ്ങളിൽ നിന്നും വരുന്ന മികച്ച ആശയങ്ങൾ.'), ('V', 'V', 'അഞ്ജലീ, പലരും വിജയം കാണാതെ വഴിയിൽ നിന്നുപോകാറുണ്ട്.'), ('A', 'A', 'അത്തരം പ്രയാസങ്ങൾ മറികടന്നവരുടെ കഥകൾ.'), ('V', 'wide', 'അവ മറ്റുള്ളവർക്ക് വലിയ പ്രചോദനമാകും.')],
 'പ്രചോദനമാകട്ടെ\nഈ യാത്ര', topics.CTAS['pod'][0], theme='crm',
 cap_ml='ചെറിയ നഗരങ്ങളിൽ നിന്നും ബിസിനസ്സ് നടത്തുന്നവരുടെ കഥകൾ മറ്റുള്ളവർക്ക് പ്രചോദനമാണ്. നിങ്ങളുടെ കഥ ഞങ്ങളുമായി പങ്കുവെക്കൂ.',
 cap_en='Stories of founders from small towns inspire many. Share your journey and struggles with our community today.',
 cap_mg='Cheriya sthalangalil ninnulla business stories mattullavarkku inspiration aanu. Ningalude katha share cheyyoo.')

duo('syd019', 'first_time_founder', 'A', 'office', 'നിങ്ങളുടെ ബിസിനസ്സ് കഥ ലോകം അറിയട്ടെ', [('A', 'wide', 'രാഹുലേ, വലിയ ലക്ഷ്യങ്ങളുമായി മുന്നോട്ട് പോകുന്ന സംരംഭകർ.'), ('V', 'V', 'നേഹ, നിങ്ങളുടെ കഠിനാധ്വാനം മറ്റുള്ളവർ അറിയേണ്ടതുണ്ട്.'), ('A', 'A', 'ഇപ്പോൾ തന്നെ വിവരങ്ങൾ ഞങ്ങൾക്ക് അയക്കൂ.'), ('V', 'wide', 'അടുത്ത പോഡ്\u200cകാസ്റ്റിൽ നിങ്ങളും ഉണ്ടാകാം.')],
 'കൂട്ടുകാർക്ക് അയക്കൂ\nഈ വീഡിയോ', topics.CTAS['pod'][0], theme='new',
 cap_ml='ബിസിനസ്സ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. നിങ്ങളുടെ കഥ പങ്കുവെക്കൂ.',
 cap_en='Share this video with your friends who are starting a business. Send your story to us today.',
 cap_mg='Business thudangan agrahikkunna koottukarkku ee video anachukodukkoo. Ningalude katha share cheyyoo.')

