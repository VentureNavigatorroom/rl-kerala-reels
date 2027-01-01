# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd177', 'investor_asked', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ പ്രൊജക്ഷൻ ചോദിച്ചു.\nഎന്ത് കാണിക്കും?', [('A', 'wide', 'ശ്യാമേ, ഡെക്കിലെ നമ്പറും ഫിനാൻഷ്യൽ ഫോൾഡറും തമ്മിൽ മാറ്റമുണ്ട്.'), ('V', 'V', 'ആര്യേ, ഇത് ഇൻവെസ്റ്റർ കണ്ടാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'ഡെക്കിലെ നമ്പറും പ്രൊജക്ഷനും ഒരേ പോലെ ആയിരിക്കണം.'), ('V', 'wide', 'തെറ്റായ കണക്കുകൾ വലിയ റെഡ് ഫ്ലാഗ് ഉണ്ടാക്കും.')],
 'കണക്കുകൾ തമ്മിൽ\nപൊരുത്തം വേണം', topics.CTAS['dr'][0], theme='faq',
 cap_ml='പിച്ച് ഡെക്കിലെ നമ്പറുകളും ഫിനാൻഷ്യൽ പ്രൊജക്ഷനും തമ്മിൽ വ്യത്യാസം ഉണ്ടായാൽ ഇൻവെസ്റ്റർമാർ ചോദ്യം ചെയ്യും. ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ അറിയാൻ ഡാറ്റ റൂം എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Make sure your pitch deck numbers match your financial projections to avoid red flags. Comment DATAROOM.',
 cap_mg='പിച്ച് ഡെക്കിലെ നമ്പറും പ്രൊജക്ഷനും തമ്മിൽ പൊരുത്തം ഇല്ലെങ്കിൽ എന്ത് ചെയ്യണം? ഡാറ്റ റൂം എന്ന് കമന്റ് ചെയ്യൂ.')

desk('drk004', 'raising_first', 'A', 'ഡാറ്റ റൂം\nതയ്യാറാക്കണോ?', [('W', 'wide', 'ഡാറ്റ റൂം എങ്ങനെ തയ്യാറാക്കണം?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പ്രശാന്ത് ചെയ്തതുപോലെ രേഖകൾ ക്രമീകരിക്കണം.'), ('W', 'close', 'എല്ലാ രേഖകളും ഒരുമിച്ചു വെച്ചാൽ പോരേ?'), ('K', 'panel:docs', 'കമ്പനി രജിസ്ട്രേഷൻ രേഖകളും MOA, AOA എന്നിവയും ചേർക്കണം.'), ('K', 'panel:scale', 'കാപ് ടേബിളും ഷെയർ റെക്കോർഡുകളും കൃത്യമായി നൽകുക.'), ('W', 'think:laptop', 'സാമ്പത്തിക കണക്കുകൾ എങ്ങനെ നൽകണം?'), ('K', 'panel:bank', 'ബാങ്ക് സ്റ്റേറ്റ്മെന്റും ടാക്സ് ഫയലിംഗും സുരക്ഷിതമാക്കുക.'), ('K', 'panel:tick', 'പിച്ച് ഡെക്കും പ്രൊജക്ഷനുകളും കൂടി നൽകാം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ എളുപ്പമാകും!'), ('K', 'wide', 'ശരിയായി തയ്യാറാക്കിയാൽ പരിശോധന വേഗത്തിലാകാം.'), ('W', 'close', 'ശരി, ഞാൻ ഈ രീതിയിൽ ചെയ്യാം.')],
 'ഡാറ്റ റൂം\nശരിയാക്കൂ', topics.CTAS['dr'][0], example='പ്രശാന്ത്', theme='faq', opener='notice',
 cap_ml='ഡാറ്റ റൂം എങ്ങനെ തയ്യാറാക്കണമെന്ന് അറിയാമോ? പ്രധാന രേഖകൾ കൃത്യമായി ക്രമീകരിക്കേണ്ടത് എങ്ങനെയെന്ന് കാണുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Learn how to set up your startup data room for fundraising. Comment your questions below.',
 cap_mg='startup data room setup')
