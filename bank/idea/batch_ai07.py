# idea: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd246', 'marketplace_idea', 'B', 'metro', 'മാർക്കറ്റ്പ്ലേസ് ഐഡിയക്ക്\nസ്വന്തം ആപ്പ് വേണോ?', [('A', 'wide', 'കിരണേ, മാർക്കറ്റ്പ്ലേസ് ഐഡിയ തുടങ്ങാൻ വലിയ വെബ്സൈറ്റ് വേണ്ട.'), ('V', 'V', 'അഞ്ജലീ, പിന്നെ എങ്ങനെയാണ് ബൈയറും സെല്ലറും തമ്മിൽ ബന്ധപ്പെടുക?'), ('A', 'A', 'തുടക്കത്തിൽ നമ്മൾ തന്നെ നേരിട്ട് ഓർഡറുകൾ കണക്റ്റ് ചെയ്യണം.'), ('V', 'wide', 'ഡിമാൻഡ് ഉറപ്പായ ശേഷം മാത്രം ആപ്പ് ഉണ്ടാക്കാം.')],
 'ഗൾഫിലുള്ള കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['idea'][0], theme='faq',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ബിസിനസ്സ് ആരംഭിക്കുമ്പോൾ തുടക്കത്തിൽ സ്വന്തമായി ആപ്പ് ഉണ്ടാക്കേണ്ടതില്ല. കസ്റ്റമറെയും സപ്ലയറെയും നേരിട്ട് ബന്ധിപ്പിച്ച് ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്യാം. ബിസിനസ്സ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന ഗൾഫിലുള്ള കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='When starting a marketplace, you do not need an app on day one. Test the market by manually connecting buyers and sellers first. Send this video to a friend planning to start a business.',
 cap_mg='Marketplace business thudangumbol aadyam app vendilla. Buyer-um seller-um thammil nerittu connect cheythu demand nokkaam. Business thudangan agrahikkunna Gulf-ilulla koottukaaranu ee video ayachu kodukkoo.')

duo('ivd247', 'side_project', 'A', 'home', 'ജോലി രാജി വെച്ച്\nബിസിനസ് തുടങ്ങാമോ?', [('A', 'wide', 'അരുണേ, ജോലി രാജി വെക്കുന്നതിന് മുൻപ് ബിസിനസ് ഐഡിയ ടെസ്റ്റ് ചെയ്യണം.'), ('V', 'V', 'സ്നേഹേ, ജോലി ചെയ്തുകൊണ്ട് അത് എങ്ങനെ നടക്കും?'), ('A', 'A', 'സൈഡ് പ്രോജക്റ്റായി തുടങ്ങി ആദ്യ ഓർഡറുകൾ വാങ്ങി നോക്കാം.'), ('V', 'wide', 'യഥാർത്ഥ ഓർഡർ കിട്ടിയാൽ മാത്രം ജോലി വിടാം.')],
 'ആദ്യം ടെസ്റ്റ്\nപിന്നെ രാജി', topics.CTAS['idea'][1], theme='crm',
 cap_ml='നിലവിലെ ജോലി ഉപേക്ഷിക്കുന്നതിന് മുൻപ് നിങ്ങളുടെ ബിസിനസ് ഐഡിയ ഒരു സൈഡ് പ്രോജക്റ്റായി ടെസ്റ്റ് ചെയ്യുക. യഥാർത്ഥ ഉപഭോക്താക്കളിൽ നിന്ന് ഓർഡറുകൾ ലഭിക്കുന്നുണ്ടോ എന്ന് ഉറപ്പുവരുത്തുക. നിങ്ങൾ ജോലി മാറ്റത്തിന് തയ്യാറെടുക്കുകയാണോ?',
 cap_en='Test your business idea as a side project before quitting your job. Ensure real orders are coming in before taking the full-time leap. Are you planning a career switch?',
 cap_mg='Joli rajivekkunnathinu munpu business idea side project aayi test cheyyoo. Yathaartha orders kittunnu ennu urappakkiyathinu shesham mathram joli vidaam. Ningal career switch aalochikkunnoo?')

duo('ivd248', 'occasion_products', 'B', 'library', 'ഗിഫ്റ്റ് ബിസിനസിൽ\nറിപ്പീറ്റ് കസ്റ്റമർ വരുമോ?', [('A', 'wide', 'അനൂപേ, ഗിഫ്റ്റ് ബിസിനസ് തുടങ്ങുമ്പോൾ റിപ്പീറ്റ് കസ്റ്റമറെ ആദ്യം നോക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ആഘോഷങ്ങൾക്ക് മാത്രമുള്ള സാധനത്തിന് റിപ്പീറ്റ് കിട്ടുമോ?'), ('A', 'A', 'തുടക്കത്തിൽ തന്നെ വീണ്ടും വാങ്ങുന്ന ആളുകളെ കണ്ടെത്തണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കസ്റ്റമറെ പിടിക്കാൻ ചെലവ് കൂടും.')],
 'തുടക്കത്തിലേ നോക്കൂ\nറിപ്പീറ്റ് ഓർഡർ', topics.CTAS['idea'][0], theme='faq',
 cap_ml='ഗിഫ്റ്റ് അല്ലെങ്കിൽ പ്രത്യേക അവസരങ്ങൾക്കായുള്ള ഉൽപ്പന്നങ്ങൾ വിൽക്കുമ്പോൾ റിപ്പീറ്റ് കസ്റ്റമർമാർ ഉണ്ടാകുന്നുണ്ടോ എന്ന് തുടക്കത്തിലേ ശ്രദ്ധിക്കണം. ഒരേ ഉപഭോക്താവ് വീണ്ടും വാങ്ങുന്നുണ്ടോ എന്ന് പരിശോധിച്ച് ബിസിനസ് മോഡൽ ഉറപ്പിക്കാം. നിങ്ങളുടെ ഉൽപ്പന്നങ്ങൾക്ക് റിപ്പീറ്റ് കസ്റ്റമേഴ്സ് ഉണ്ടോ?',
 cap_en='For occasion-based products and custom gifts, check early whether buyers return for repeat purchases to sustain your marketing effort. Do you get repeat customers for your custom items?',
 cap_mg='Gift matthum occasion products thudangumbol repeat buyers ullathayi urappakkanam. Customer acquisition cost kurakkan ithu aavashyamaanu. Ningalude business-il repeat buyers undo?')

duo('ivd249', 'career_switch', 'A', 'rooftop', 'ബിസിനസ് ടെസ്റ്റ് ചെയ്യാൻ\nഉദ്യം രജിസ്ട്രേഷൻ മതിയോ?', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് ഐഡിയ ടെസ്റ്റ് ചെയ്യാൻ ഫ്രീ ഉദ്യം രജിസ്ട്രേഷൻ മാത്രം മതി.'), ('V', 'V', 'ആര്യേ, എന്നാൽ ഇതിന് വേറെ നിയമപരമായ ഐഡന്റിറ്റി ഉണ്ടോ?'), ('A', 'A', 'പ്രൊപ്രൈറ്റർഷിപ്പിന് വ്യക്തിഗത ബാധ്യത ബിസിനസുമായി ബന്ധപ്പെട്ടിരിക്കും.'), ('V', 'wide', 'ഇൻവെസ്റ്റർമാർ വരുമ്പോൾ പ്രൈവറ്റ് ലിമിറ്റഡിലേക്ക് മാറാം.')],
 'ആദ്യം ഉദ്യം\nപിന്നെ പ്രൈവറ്റ് ലിമിറ്റഡ്', topics.CTAS['idea'][1], theme='new',
 cap_ml='ഒരു പുതിയ ബിസിനസ്സ് ഐഡിയ ടെസ്റ്റ് ചെയ്യാൻ ആധാർ ഉപയോഗിച്ച് കേന്ദ്ര സർക്കാരിന്റെ സൗജന്യ ഉദ്യം പോർട്ടലിൽ പ്രൊപ്രൈറ്റർഷിപ്പ് രജിസ്ട്രേഷൻ ചെയ്യാം. ഭാവിയിൽ നിക്ഷേപകർ വരുമ്പോൾ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയാക്കി മാറ്റാം. നിങ്ങളുടെ രജിസ്ട്രേഷൻ പൂർത്തിയായതാണോ?',
 cap_en='A sole proprietorship with free Udyam registration is enough to test an idea initially. Later, when bringing in investors, you can transition to a private limited company. Have you registered your business structure yet?',
 cap_mg='Idea test cheyyaan free Udyam registration aavashyamaaya proprietorship mathiyaakum. Investors varumbol Private Limited aayi maattam. Ningalude business registration kazhinjo?')

duo('ivd250', 'marketplace_idea', 'B', 'beach', 'കസ്റ്റമറോ സപ്ലയറോ?\nഏതാണ് കണ്ടെത്താൻ പാട്?', [('A', 'wide', 'നിഖിലേ, പുതിയ മാർക്കറ്റ്പ്ലേസ് ഐഡിയയിൽ ഏത് വശമാണ് പ്രയാസമെന്ന് അറിയണം.'), ('V', 'V', 'ദിവ്യേ, അത് എങ്ങനെയാണ് തുടക്കത്തിൽ മനസിലാക്കുക?'), ('A', 'A', 'ആദ്യ ഓർഡറുകൾ കയ്കൊണ്ട് ചെയ്യുമ്പോൾ ഏതാണ് കഠിനമെന്ന് അറിയാം.'), ('V', 'wide', 'അതിനനുസരിച്ച് ബിസിനസ് പ്ലാൻ മാറ്റാം.')],
 'ബുദ്ധിമുട്ടുള്ള വശം\nആദ്യം കണ്ടെത്തൂ', topics.CTAS['idea'][0], theme='crm',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ബിസിനസ്സുകളിൽ കസ്റ്റമേഴ്സിനെ കിട്ടാനാണോ അതോ വിശ്വസസ്തരായ സപ്ലയർമാരെ കണ്ടെത്താനാണോ പ്രയാസമെന്ന് തുടക്കത്തിലെ മാനുവൽ ഓർഡറുകളിലൂടെ കണ്ടെത്താം. യഥാർത്ഥ അനുഭവങ്ങൾ വെച്ച് പ്ലാനുകൾ തിരുത്താം. നിങ്ങളുടെ മാർക്കറ്റ്പ്ലേസിൽ ഏതാണ് വെല്ലുവിളി?',
 cap_en='Fulfill initial orders manually to identify whether acquiring buyers or onboarding reliable suppliers is your main bottleneck. Which side of your marketplace is harder to manage?',
 cap_mg='Marketplace business-il aadyam manual aayi orders connect cheythu buyers aano suppliers aano kitthan paadennu manassilaakkoo. Ningalude business-il aaranu main challenge?')
