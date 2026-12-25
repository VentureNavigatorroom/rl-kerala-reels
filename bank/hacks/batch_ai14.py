# hacks: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd049', 'idea_stage', 'A', 'office', 'കസ്റ്റമർ മാറിയാൽ ബിസിനസ് ലാഭം\nപൂട്ടിപ്പോകുമോ?', [('A', 'wide', 'രാഹുലേ, പഴയ കസ്റ്റമറെ നിലനിർത്തുന്നത് നഷ്ടമാണോ?'), ('V', 'V', 'നേഹ, പുതിയ ആളെക്കാൾ ചെലവ് കുറവല്ലേ?'), ('A', 'A', 'കസ്റ്റമറെ നിലനിർത്തിയാൽ ലാഭം 95% വരെ കൂടുമെന്ന് ബെയ്ൻ പഠനം പറയുന്നു.'), ('V', 'wide', 'പഴയ ആളുകളെ കരുതൂ ബിസിനസ് വളരും.')],
 'കസ്റ്റമറെ കാക്കൂ\nലാഭം കൂട്ടൂ', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ഹാർവാർഡ് ബിസിനസ് റിവ്യൂവിൽ പ്രസിദ്ധീകരിച്ച ബെയ്ൻ ആൻഡ് കമ്പനിയുടെ പഠനം അനുസരിച്ച് കസ്റ്റമർ റിട്ടൻഷൻ 5 ശതമാനം കൂട്ടിയാൽ ലാഭം 25 മുതൽ 95 ശതമാനം വരെ കൂടാം. പുതിയ ആളെ പിടിക്കുന്നതിനേക്കാൾ എളുപ്പമാണ് പഴയ കസ്റ്റമർക്ക് നല്ല സേവനം നൽകുന്നത്. നിങ്ങളുടെ ബിസിനസിൽ കസ്റ്റമറെ നിലനിർത്താൻ എന്ത് വഴിയാണ് ഉപയോഗിക്കുന്നത്?',
 cap_en='According to research by Bain and Company published in Harvard Business Review, increasing customer retention by 5 percent can boost profits by 25 to 95 percent. Retaining existing customers is far more cost-effective than acquiring new ones. What is your key strategy to retain existing customers?',
 cap_mg='Harvard Business Review-il vanne Bain and Company study prakaram customer retention 5 percent kootiyal profit 25 muthal 95 percent vare koodam. Puthiya aale pidikkunnathinekkal eluppam aanu pazhaya customer-ne nannayi nokkunnath. Ningalude business-il customer-ne nilanirthan enthaanu cheyyaru?')

duo('hkd050', 'proprietor', 'A', 'office', 'വ്യക്തിഗത അക്കൗണ്ടിൽ ബിസിനസ് പണം\nകലർത്താമോ?', [('A', 'wide', 'രാഹുലേ, കടയിലെ കളക്ഷൻ സ്വന്തം അക്കൗണ്ടിലാണോ വരുന്നത്?'), ('V', 'V', 'നേഹ, അങ്ങനെ ചെയ്താൽ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'ബിസിനസിന് പ്രത്യേക അക്കൗണ്ട് വേണമെന്ന് ബാങ്കുകൾ നിർദ്ദേശിക്കുന്നു.'), ('V', 'wide', 'പണം വേർതിരിച്ചു വെച്ചാൽ കണക്കുകൾ വ്യക്തമാകും.')],
 'ബിസിനസിന് വേണം\nപ്രത്യേകം അക്കൗണ്ട്', topics.CTAS['hacks'][1], theme='faq',
 cap_ml='തൃശ്ശൂരിലെ ഒരു കടയുടമ ബിസിനസ് പണവും പേഴ്സണൽ പണവും ഒരു അക്കൗണ്ടിൽ തന്നെ ഉപയോഗിച്ചാൽ ടാക്സ് സമയത്തും വായ്പ എടുക്കുമ്പോഴും കണക്കുകൾ കുഴപ്പത്തിലാകും. ബിസിനസിന് പ്രത്യേകം ബാങ്ക് അക്കൗണ്ട് സൂക്ഷിക്കുന്നത് ബാങ്കുകളും വിദഗ്ദ്ധരും നിർദ്ദേശിക്കുന്ന പ്രധാന രീതിയാണ്. നിങ്ങളുടെ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='If a shop owner in Thrissur uses a personal account for business cash flows, tax filing and loan applications become complicated. Banks and business bodies recommend a separate business bank account for clean financial records. Send this video to a friend starting a business.',
 cap_mg='Thrissurile oru kadayudama business panavum personal panavum oru account-il idunno? Tax filing-lum loan edukkumpolum ithu kuzhappamundakkum. Separate business account ullathaanu eppozhum nallath. Puthiya business thudangunna koottukaranu ee video ayachu kodukkoo.')

duo('hkd051', 'returnee', 'B', 'home', 'കയ്യിൽ എത്ര ദിവസത്തെ ക്യാഷ് ബഫർ\nഉണ്ട്?', [('A', 'wide', 'അരുണേ, ബിസിനസ് തുടങ്ങുമ്പോൾ അടിയന്തര ഫണ്ട് വേണോ?'), ('V', 'V', 'സ്നേഹേ, കയ്യിൽ കാശില്ലെങ്കിൽ എന്താ സംഭവിക്കുക?'), ('A', 'A', 'ചെറുകിട ബിസിനസുകളിൽ ശരാശരി 27 ദിവസത്തെ ക്യാഷ് മാത്രമേയുള്ളൂ എന്ന് ജെപി മോർഗൻ പഠനം.'), ('V', 'wide', 'പോതിയ ക്യാഷ് ബഫർ കരുതി വെക്കൂ.')],
 'ക്യാഷ് ബഫർ കരുതൂ\nബിസിനസ് കാക്കൂ', topics.CTAS['hacks'][1], theme='new',
 cap_ml='JPMorgan Chase Institute നടത്തിയ പഠനപ്രകാരം പകുതിയിലധികം ചെറുകിട ബിസിനസുകളുടെ കയ്യിലും ഏകദേശം 27 ദിവസത്തെ ആവശ്യത്തിനുള്ള ക്യാഷ് ബഫർ മാത്രമേയുള്ളൂ. ഗൾഫിൽ നിന്ന് വന്ന് കണ്ണൂരിൽ ബിസിനസ് തുടങ്ങുന്ന ഒരാൾ കൃത്യമായി ക്യാഷ് ബഫർ സൂക്ഷിക്കുന്നത് പ്രതിസന്ധികൾ മറികടക്കാൻ സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് HACK എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='A study by JPMorgan Chase Institute revealed that the median small business holds only about 27 days of cash buffer. Having a clear reserve of cash helps smooth out emergency situations. Comment HACK for more details.',
 cap_mg='JPMorgan Chase Institute study prakaram cheriya business-ukalude kayyil 27 divasatrathe cash buffer maathramayirikkum undavuka. Gulf-il ninnum vannu Kannur-il business thudangunna oral cash buffer karuthunnath nallathaanu. Kooduthal ariyan HACK enn comment cheyyoo.')

desk('hkk005', 'freelancer', 'A', 'ഫ്രീലാൻസ് പേയ്മെന്റ്\nവൈകിയാൽ നിയമമുണ്ടോ?', [('W', 'wide', 'ഫ്രീലാൻസ് പേയ്മെന്റ് വൈകിയാൽ തുക കിട്ടാൻ വഴിയുണ്ടോ?'), ('K', 'react:shock', 'വഴിയുണ്ട്. വ്യക്തമായ നിയമ പരിരക്ഷ നിനക്ക് ലഭിക്കും.'), ('W', 'close', 'ക്ലയന്റ് തന്നില്ലെങ്കിൽ എന്താണ് ചെയ്യേണ്ടത്?'), ('K', 'panel:docs', 'ശരത് പേയ്മെന്റ് വ്യവസ്ഥകൾ കൃത്യമായി എഴുതി വാങ്ങി.'), ('K', 'panel:approved', 'ഉദ്യം ഉള്ളതിനാൽ അവന് സമയത്തിന് പണം ലഭിച്ചു.'), ('W', 'think:calendar', 'എഴുതി വച്ചില്ലെങ്കിൽ എത്ര ദിവസം കാത്തിരിക്കണം?'), ('K', 'panel:shield', 'MSMED ആക്ട് സെക്ഷൻ 15 പ്രകാരം പരമാവധി 45 ദിവസമേ തരും.'), ('K', 'panel:office', 'കരാർ ഇല്ലെങ്കിൽ 15 ദിവസത്തിനകം തരണമെന്നാണ് നിയമം.'), ('W', 'gag:papers', 'എന്റെ കുടിശ്ശിക വാങ്ങാൻ ഇനി എന്ത് ചെയ്യണം!'), ('K', 'wide', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.')],
 'പേയ്മെന്റ് വ്യവസ്ഥകൾ\nഎഴുതി വാങ്ങൂ', topics.CTAS['hacks'][1], example='ശരത്', theme='faq', opener='notice',
 cap_ml='MSMED ആക്ട് 2006 സെക്ഷൻ 15 അനുസരിച്ച് ഉദ്യം രജിസ്റ്റർ ചെയ്ത സ്ഥാപനങ്ങൾക്ക് പേയ്മെന്റ് നൽകാൻ പരമാവധി 45 ദിവസത്തെ സാവകാശമേയുള്ളൂ. നിങ്ങളുടെ പേയ്മെന്റുകൾ വൈകാറുണ്ടോ? കമന്റ് ചെയ്യൂ.',
 cap_en='Under section 15 of the MSMED Act 2006, payments to registered micro and small suppliers must be completed within 45 days. What questions do you have about payment delays? Comment below!',
 cap_mg='MSMED Act section 15 rules on delayed payments for freelancers and micro businesses in Kerala. Comment your questions for our next reels.')

