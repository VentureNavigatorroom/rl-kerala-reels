# hacks: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd037', 'idea_stage', 'A', 'rooftop', 'ഉൽപ്പന്നം തീർമ്മമാകാൻ മുൻപ്\n5 മിനിറ്റ് കാത്തിരിക്കരുത്\nവാശിയിൽ പണം ചെലവിടരുത്', [('A', 'wide', 'ശ്യാമേ, പേപ്പറിൽ മാത്രം ബിസിനസ് പ്ലാൻ മതിയെന്ന് ചിലർ വിശ്വസിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, പക്ഷേ ആളുകൾ എന്താണ് വാങ്ങാൻ തയ്യാറാകുന്നത് എന്ന് അറിയാൻ എങ്ങനെ?'), ('A', 'A', "സിബി ഇൻസൈറ്റ്സ് പഠനം: 42% പരാജയങ്ങൾ 'മാർക്കറ്റിൽ ആവശ്യമില്ല' എന്നതിനാലാണ്."), ('V', 'wide', 'വാശിയിൽ നിന്ന് യാഥാർത്ഥ്യങ്ങളിലേക്ക് മാറുക.')],
 'ആദ്യം ചോദിക്കൂ,\nപിന്നെ നിർമ്മിക്കൂ', topics.CTAS['hacks'][1], theme='faq',
 cap_ml="സിബി ഇൻസൈറ്റ്സ് പഠനം പ്രകാരം 42% സ്റ്റാർട്ടപ്പുകൾ പരാജയപ്പെടുന്നത് ഉൽപ്പന്നത്തിന് ആവശ്യമില്ലാത്തതിനാലാണ്. തൊട്ടടുത്തുള്ളയാളിനോട് ചോദിക്കൂ: 'ഇത് വാങ്ങാൻ നീയൊക്കെ തയ്യാറാണോ?' പുതിയ ബിസിനസ് തുടങ്ങാൻ പോകുന്നവർക്ക് ഈ വീഡിയോ അനിവാര്യം.",
 cap_en="A CB Insights study shows 42% of startups fail because there was no market need. Ask a neighbor: 'Would you buy this?' This video is a must-watch for anyone starting a new business.",
 cap_mg="CB Insights study la 42% startups fail aayithe 'no market need' anna karanathula. Aayirude oduvinte chodichu: 'Idangal vengane nee okke thayarana?' Puthiya business thudangane varkalekku idangal video anivaryam.")

duo('hkd038', 'student_founder', 'A', 'library', 'വാട്സ്ആപ്പിൽ വന്ന മെസ്സേജ്\n24 മണിക്കൂർ കാത്തിരിക്കാൻ\nപണയ്ക്കായ് പണയ്ക്കായ്', [('A', 'wide', 'അനൂപേ, ഉപഭോക്താവിന്റെ മെസ്സേജ് 24 മണിക്കൂർ കാത്തിരിക്കുന്നത് ബിസിനസിനോട് അപമാനമാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് എങ്ങനെ ബിസിനസിനെ ബാധിക്കും എന്ന് അറിയണോ?'), ('A', 'A', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം: 1 മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകിയാൽ 60 മടങ്ങ് കൂടുതൽ പ്രതിഫലം.'), ('V', 'wide', 'വേഗതയാണ് വിജയത്തിന്റെ കയ്യിലെ പൊന്നോ?')],
 'വേഗത്തിൽ മറുപടി നൽകുക\nബിസിനസ് നിലനിർത്തുക', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം പ്രകാരം 1 മണിക്കൂറിനുള്ളിൽ ഉപഭോക്താവിന് മറുപടി നൽകുന്നത് 60 മടങ്ങ് കൂടുതൽ വിജയിക്കാനുള്ള സാധ്യത വർധിപ്പിക്കുന്നു. വാട്സ്ആപ്പ് മെസ്സേജ് കാത്തിരിക്കാൻ മനസ്സില്ലാത്ത ഉപഭോക്താക്കൾക്ക് ഇത് വേണം. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പ് വേഗത്തിൽ മുന്നോട്ട് പോകണോ?',
 cap_en="A Harvard Business Review study shows responding within an hour increases success chances by 60 times. Customers won't wait for a WhatsApp reply. Do you want your startup to move fast?",
 cap_mg='Harvard Business Review study la 1 hour within reply thirikkunnathil 60 x success chance vachchirunnu. WhatsApp message kaatikkane mannasilaaathu. Neenga aari startup keezhikil vechirunna?')

duo('hkd039', 'returnee', 'B', 'beach', '27 ദിവസം മാത്രം പണം\nകയ്യിൽ ഉള്ളവർ\nബിസിനസ് കളയാം', [('A', 'wide', 'നിഖിലേ, ചെറുകിട ബിസിനസുകൾക്ക് കയ്യിൽ 27 ദിവസത്തെ പണം മാത്രമേ ഉള്ളൂ.'), ('V', 'V', 'ദിവ്യേ, ഇത് തീർന്നാൽ എന്ത് സംഭവിക്കും എന്ന് ചോദിക്കേണ്ടല്ലോ?'), ('A', 'A', 'സിബി ഇൻസൈറ്റ്സ് പഠനം: 29% പരാജയങ്ങൾ കയ്യിൽ പണം ഇല്ലാത്തതിനാലാണ്.'), ('V', 'wide', 'പണം കൃത്യമായി പ്ലാൻ ചെയ്യാം.')],
 'കാഷ് ഫ്ലോ പ്ലാൻ ചെയ്യുക\nസുരക്ഷിതമായി നിൽക്കുക', topics.CTAS['hacks'][1], theme='new',
 cap_ml='സിബി ഇൻസൈറ്റ്സ് പഠനം പ്രകാരം 29% ചെറുകിട ബിസിനസുകൾ പരാജയപ്പെടുന്നത് കയ്യിൽ പണം ഇല്ലാത്തതിനാലാണ്. ജെപിഓർഗൺ പഠനം പ്രകാരം മധ്യസ്ഥർക്ക് 27 ദിവസത്തെ പണം മാത്രമേ ഉള്ളൂ. നിങ്ങളുടെ ബിസിനസ് കാഷ് ഫ്ലോ പ്ലാൻ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='CB Insights study shows 29% small businesses fail due to lack of cash. JPMorgan study says median is only 27 days cash buffer. Have you planned your business cash flow?',
 cap_mg='CB Insights study la 29% small businesses fail aayithe cash illatha. JPMorgan study la median 27 days cash buffer mattume undu. Neenga business cash flow plan cheythi unda?')

duo('hkd040', 'women_founder', 'B', 'hospital', 'കസ്റ്റമർ വാങ്ങാൻ തയ്യാറല്ല\nബിസിനസ് തുടരാൻ കഴിയില്ല\nഎന്ന് വിശ്വസിക്കാൻ പറ്റില്ല', [('A', 'wide', 'ജോസഫേ, പുതിയ ഉപഭോക്താക്കളെ കണ്ടെത്താൻ കഴിയാത്ത ബിസിനസുകൾ പൂട്ടാറുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, പക്ഷേ പഴയ ഉപഭോക്താക്കളെ നിലനിരുത്താൻ കഴിഞ്ഞാൽ?'), ('A', 'A', 'ബെയിൻ പഠനം: 5% കൂടുതൽ ഉപഭോക്തൃ വിശ്വാസം 25-95% ലാഭം വർധിപ്പിക്കും.'), ('V', 'wide', 'കൂടുതൽ ലക്ഷ്യം വെക്കേണ്ട, നിലനിർത്തണം.')],
 'കസ്റ്റമർ വിശ്വാസം നിലനിർത്തുക\nലാഭം വർധിക്കും', topics.CTAS['hacks'][1], theme='faq',
 cap_ml='ബെയിൻ & കമ്പനി പഠനം പ്രകാരം 5% കൂടുതൽ ഉപഭോക്തൃ വിശ്വാസം 25-95% വരെ ലാഭം വർധിപ്പിക്കും. പുതിയ ഉപഭോക്താക്കളെ തേടുന്നതിന് പകരം നിലവിലുള്ളവരെ നിലനിർത്തുക. നിങ്ങളുടെ കസ്റ്റമർ വിശ്വാസം എത്ര?',
 cap_en='Bain & Company study shows 5% more customer retention increases profit by 25-95%. Instead of finding new customers, keep the existing ones. How much is your customer retention?',
 cap_mg='Bain & Company study la 5% more customer retention 25-95% profit increase. Puthiya customers theduthu pakaram nilevilukkilave nirntharkunnu. Neenga customer retention ethra?')

duo('hkd041', 'freelancer', 'B', 'office', 'പേയ്മെന്റ് വൈകി\nനിങ്ങൾക്ക് അറിയില്ല\nഎന്നത് അപകടമാണ്', [('A', 'wide', 'രാഹുലേ, ഉദാഹരണത്തിന് കൊച്ചിയിലെ ഒരു ഡിസൈനർക്ക് 45 ദിവസം വൈകി പണം വന്നു.'), ('V', 'V', 'നേഹ, അത് നിയമപരമായി ശരിയോ എന്ന് അറിയാമോ?'), ('A', 'A', 'MSMED നിയമം: എഴുതിയ പേയ്മെന്റ് കാലയളവ് അനുസരിച്ച് പണം നൽകണം.'), ('V', 'wide', 'എഴുത്ത് രേഖ മാത്രം തെളിവാണ്.')],
 'എഴുത്ത് രേഖ സൂക്ഷിക്കുക\nനിങ്ങളുടെ അവകാശം', topics.CTAS['hacks'][1], theme='faq',
 cap_ml='എംഎസ്എംഇഡി നിയമം പ്രകാരം എഴുതിയ പേയ്മെന്റ് കാലയളവ് അനുസരിച്ച് പണം നൽകണം. 45 ദിവസം വൈകിയാൽ സാധ്യതയുണ്ട്. നിങ്ങളുടെ കൺട്രാകറ്റ് ക്ലോസുകൾ എഴുതിയിട്ടുണ്ടോ?',
 cap_en='MSMED Act says payment must be made as per written terms. 45 days delay is possible. Have you written your contract terms?',
 cap_mg='MSMED Act la written terms anusari payment thirikkume. 45 days delay possible. Neenga contract terms chuthi itta?')

duo('hkd042', 'proprietor', 'A', 'classroom', 'വ്യക്തിഗത അക്കൗണ്ടിലേക്ക്\nബിസിനസ് പണം കയറുന്നത്\nവിപരീതം അനുഭവപ്പെടാം', [('A', 'wide', 'ആദർശേ, പേഴ്സണൽ അക്കൗണ്ടിലേക്ക് ബിസിനസ് പണം കയർത്തുന്നത് സൗകര്യമാണെന്ന് ചിലർ വിശ്വസിക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, പിന്നെ ടാക്സ് സമയത്ത് എന്ത് സംഭവിക്കും?'), ('A', 'A', 'ബാങ്കുകൾ: വ്യത്യസ്ത അക്കൗണ്ടുകൾ റെക്കോർഡ് കൃത്യമായി നിലനിർത്തുന്നു.'), ('V', 'wide', 'ബിസിനസ്സ് വ്യക്തിഗതം വേർതിരിക്കുക.')],
 'വ്യത്യസ്ത അക്കൗണ്ട് തുടങ്ങുക\nറെക്കോർഡ് ക്രമീകരിക്കുക', topics.CTAS['hacks'][0], theme='new',
 cap_ml='ബാങ്കുകൾ ശുപാർശ ചെയ്യുന്നത് ബിസിനസ്സും വ്യക്തിഗതവും വ്യത്യസ്ത അക്കൗണ്ടുകളിലാണെന്ന്. ഇത് ടാക്സ് സമയത്ത് റെക്കോർഡ് കൃത്യമായി നിലനിർത്തുന്നു. കൊച്ചിയിലെ ഒരു ബ്രൗണി ബേക്കറിയുടെ ഉദാഹരണം: വ്യത്യസ്ത അക്കൗണ്ട് തുടങ്ങി. നിങ്ങളുടെ അക്കൗണ്ട് ക്രമീകരിച്ചിട്ടുണ്ടോ?',
 cap_en='Banks recommend separate business and personal accounts. This keeps records clear for tax time. Example: A brownie baker in Kochi started a separate account. Have you organized your accounts?',
 cap_mg='Banks recommend separate business and personal accounts. Idangal tax time la records clear aakkum. Example: Kochi-la brownie baker separate account thanthirikkunnathu. Neenga accounts organize thirikkum?')
