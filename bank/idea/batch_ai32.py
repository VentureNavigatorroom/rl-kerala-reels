# idea: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd369', 'build_first', 'A', 'home', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nഓർഡറുകൾ കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, പുതിയ ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് ഓർഡറുകൾ ടെസ്റ്റ് ചെയ്യണം.'), ('V', 'V', 'സ്നേഹേ, കസ്റ്റമർമാർ ആദ്യമേ താല്പര്യം കാണിക്കുമോ എന്ന് എങ്ങനെ അറിയും?'), ('A', 'A', 'ഇൻസ്റ്റാഗ്രാം വഴി ആദ്യ ഓർഡറുകൾ നേരിട്ട് എടുത്ത് പരിശോധിക്കാം.'), ('V', 'wide', 'ആപ്പ് നിർമ്മിക്കും മുൻപ് മാർക്കറ്റിൽ ആവശ്യക്കാരുണ്ടോ എന്ന് ഉറപ്പിക്കാം.')],
 'ഓർഡറുകൾ ആദ്യം\nആപ്പ് പിന്നെ', topics.CTAS['idea'][0], theme='faq',
 cap_ml='ബിസിനസ് ആശയം ഉള്ളവർ ആപ്പ് പണിയുന്നതിന് മുൻപ് യഥാർത്ഥ ഓർഡറുകൾ വരുന്നുണ്ടോ എന്ന് പരിശോധിക്കണം. ഇൻസ്റ്റാഗ്രാം വഴി നേരിട്ട് ഓർഡർ എടുത്ത് ഡിമാൻഡ് ഉറപ്പാക്കാം. വാലിഡേഷനെ കുറിച്ച് കൂടുതൽ അറിയാൻ VALIDATE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Before building an app or website, test demand with real orders directly on social media. Validate your idea first. Comment VALIDATE to get our validation guide.',
 cap_mg='Business idea ullavar app paniyunnathinu munpu real orders varunnundo enn ariyanam. Social media vazhi demand test cheyyam. Kuuduthal ariyan VALIDATE enn comment cheyyu.')

duo('ivd370', 'marketplace_idea', 'A', 'office', 'മാർക്കറ്റ്പ്ലേസ് തുടങ്ങുമ്പോൾ\nആദ്യം ഇത് ചെയ്യൂ', [('A', 'wide', 'രാഹുലേ, മാർക്കറ്റ്പ്ലേസ് ബിസിനസിൽ ആദ്യത്തെ ഓർഡറുകൾ നേരിട്ട് കൈകാര്യം ചെയ്യണം.'), ('V', 'V', 'നേഹ, വെബ്\u200cസൈറ്റ് ഇല്ലാതെ വാങ്ങി നൽകാൻ സാധിക്കുമോ?'), ('A', 'A', 'ബയറെയും സെല്ലറെയും വാട്സ്ആപ്പ് വഴി ബന്ധിപ്പിച്ച് ഡിമാൻഡ് അളക്കാം.'), ('V', 'wide', 'സിസ്റ്റം ഉണ്ടാക്കും മുൻപ് മാർക്കറ്റ് ആവശ്യങ്ങൾ മനസ്സിലാക്കാം.')],
 'നേരിട്ട് ചെയ്യൂ\nസിസ്റ്റം പഠിക്കൂ', topics.CTAS['idea'][1], theme='crm',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് പ്ലാറ്റ്\u200cഫോം നിർമ്മിക്കുന്നതിന് മുൻപ് ബയറെയും സെല്ലറെയും നേരിട്ട് ബന്ധിപ്പിച്ച് ഓർഡറുകൾ പൂർത്തിയാക്കുക. സപ്ലയറാണോ കസ്റ്റമറാണോ കണ്ടെത്താൻ പാടെന്ന് ഇതാണ് വ്യക്തമാക്കുന്നത്. കൂടുതൽ അറിയാൻ IDEA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Connect buyers and sellers manually before building a marketplace app. Learn whether supply or demand is harder to acquire. Comment IDEA to learn more.',
 cap_mg='Marketplace app undakkum munpe buyers highly connect chethu orders handle cheyyu. Kuuduthal ariyan IDEA enn comment cheyyuu.')

duo('ivt371', 'side_project', 'B', 'rooftop', '3 കാര്യങ്ങൾ:\nസൈഡ് പ്രൊജക്റ്റ് തുടങ്ങുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, സൈഡ് പ്രൊജക്റ്റായി ബിസിനസ് തുടങ്ങുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ നോക്കണം.'), ('V', 'V', 'ആര്യേ, ജോലി ഉപേക്ഷിക്കുന്നതിന് മുൻപ് എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('A', 'A', 'ഒരു നിഷ് തിരഞ്ഞെടുക്കുക, സോഷ്യൽ മീഡിയയിൽ ടെസ്റ്റ് ചെയ്യുക, ലാഭം അളക്കുക.'), ('V', 'wide', 'റിസ്ക് ഒഴിവാക്കി വ്യക്തമായ കണക്കുകളോടെ മുന്നോട്ട് പോകാം.')],
 'ടെസ്റ്റ് ചെയ്യൂ\nസുരക്ഷിതമാകൂ', topics.CTAS['idea'][0], theme='tip',
 cap_ml='ജോലി ഉപേക്ഷിക്കുന്നതിന് മുൻപ് സൈഡ് പ്രൊജക്റ്റുകൾ ടെസ്റ്റ് ചെയ്ത് ഡിമാൻഡ് ഉറപ്പാക്കുക. ചെറിയ രീതിയിൽ തുടങ്ങി ലാഭം അളന്ന ശേഷം മാത്രം വലിയ തീരുമാനങ്ങൾ എടുക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് VALIDATE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Test your side project before quitting your main job. Pick one niche and verify order margins early. Comment VALIDATE for our validation process.',
 cap_mg='Joli vidum munpe side project test cheyyanam. Single niche select chethu margin check cheyyu. Kuuduthal ariyan VALIDATE enn comment cheyyu.')

duo('ivd372', 'occasion_products', 'B', 'beach', 'ഗിഫ്റ്റ് ബിസിനസിൽ\nകസ്റ്റമർ തിരിച്ചുവരുമോ?', [('A', 'wide', 'നിഖിലേ, ഗിഫ്റ്റ് ബിസിനസിൽ റിപ്പീറ്റ് കസ്റ്റമേഴ്\u200cസിനെ തുടക്കത്തിലേ കണ്ടെത്തണം.'), ('V', 'V', 'ദിവ്യേ, വിശേഷദിവസങ്ങളിലെ പ്രൊഡക്റ്റുകൾക്ക് വീണ്ടും ഓർഡർ കിട്ടുമോ?'), ('A', 'A', 'ഒരു തവണ വാങ്ങിയ ആൾ വീണ്ടും വാങ്ങുന്നുണ്ടോ എന്ന് ആദ്യമേ നോക്കണം.'), ('V', 'wide', 'സ്ഥിരം കസ്റ്റമർ ഉണ്ടെങ്കിൽ മാത്രമേ ബിസിനസ് വളരൂ.')],
 'പുതിയ സ്റ്റോർ തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['idea'][1], theme='new',
 cap_ml='കസ്റ്റം ഗിഫ്റ്റുകളും വിശേഷദിവസങ്ങളിലെ പ്രൊഡക്റ്റുകളും വിൽക്കുമ്പോൾ ആളുകൾ വീണ്ടും ഓർഡർ തരുന്നുണ്ടോ എന്ന് ആദ്യമേ പരിശോധിക്കണം. തുടർച്ചയായ ഓർഡറുകളാണ് വളർച്ച നൽകുന്നത്. കടയോ സ്റ്റോറോ തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Occasion and gift businesses need repeat customers to sustain. Verify early if your buyers return for future needs. Send this to a friend who is starting a shop.',
 cap_mg='Gift business thudangumbol repeat customers varunnundo enn aadyame nokkanam. Kadha thudangan agrahikkunna suhruthin ithu ayachu kodukku.')

duo('ivd374', 'build_first', 'B', 'library', 'കസ്റ്റമറെ നേടാൻ\nഎത്ര തുക നൽകും?', [('A', 'wide', 'അനൂപേ, കസ്റ്റമറെ കിട്ടാൻ ചെലവാക്കുന്ന തുകയും ഓർഡർ ലാഭവും അളക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഓർഡർ കിട്ടിയാൽ മാത്രം പോരേ?'), ('A', 'A', 'ഒരു കസ്റ്റമറെ കിട്ടാൻ വേണ്ട ചെലവ് മാർജിനേക്കാൾ കുറവായിരിക്കണം.'), ('V', 'wide', 'പരസ്യത്തിന് മുൻപ് കണക്കുകൾ വ്യക്തമായി മനസ്സിലാക്കാം.')],
 'കണക്ക് നോക്കൂ\nലാഭം കൂട്ടൂ', topics.CTAS['idea'][1], theme='new',
 cap_ml='ഒരു കസ്റ്റമറെ നേടാൻ പരസ്യത്തിനും മറ്റും ചെലവാകുന്ന തുകയും ആ ഓർഡറിൽ നിന്ന് കിട്ടുന്ന ലാഭവും കൃത്യമായി താരതമ്യം ചെയ്യണം. എങ്കിൽ മാത്രമേ ബിസിനസ് ലാഭകരമാകൂ. കൂടുതൽ അറിയാൻ IDEA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Track the cost of winning each customer against the margin earned from their order. Make sure unit numbers work before scaling. Comment IDEA for startup guidance.',
 cap_mg='Oru customerne kittan chilaakunna thukayum order marginum tharathamayam cheyyanam. Unit economics manassilakkaan IDEA enn comment cheyyu.')

duo('ivd375', 'side_project', 'B', 'classroom', 'വരുമാനമില്ലാത്ത ബിസിനസിന്\nവാല്യുവേഷൻ എങ്ങനെ?', [('A', 'wide', 'ആദർശേ, വരുമാനം ഇല്ലാത്ത കമ്പനിയുടെ വാല്യുവേഷൻ പ്രൊജക്ഷൻ വഴിയാണ് ചെയ്യുന്നത്.'), ('V', 'V', 'നിമ്മീ, തുടക്കത്തിലെ ഫണ്ടിംഗിന് CA വാല്യുവേഷൻ മതിയോ?'), ('A', 'A', 'ആദ്യ ചർച്ചകൾക്ക് CA വാല്യുവേഷൻ സഹായിക്കും, സാഹചര്യം അനുസരിച്ച് മാറ്റം വരും.'), ('V', 'wide', 'വാല്യുവേഷൻ ഒരു നിശ്ചിത തീയതിയിലെ കണക്ക് മാത്രമാണ്.')],
 'ശരിയായ വഴി\nസുരക്ഷിത തുടക്കം', topics.CTAS['idea'][0], theme='faq',
 cap_ml='വരുമാനം തുടങ്ങാത്ത ഘട്ടത്തിൽ ഫ്യൂച്ചർ പ്രൊജക്ഷനും മാർക്കറ്റ് വലിപ്പവും നോക്കിയാണ് വാല്യുവേഷൻ കണക്കാക്കുന്നത്. CA റിപ്പോർട്ട് ആദ്യ ചർച്ചകൾക്ക് സഹായിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് VALIDATE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Early stage startup valuation relies on projections and market potential. A CA valuation report helps in initial investor talks. Comment VALIDATE to learn more.',
 cap_mg='Revenue illatha thudakka ghattathil future projections nokkiyannu valuation nokkunnath. Initial talksil CA report sahayeekkum. Kuuduthal ariyan VALIDATE enn comment cheyyu.')

