# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd311', 'career_switch', 'A', 'office', 'ജോലി മാറാൻ ആലോചിക്കുന്നുവോ?\nആദ്യം ഇത് ടെസ്റ്റ് ചെയ്യൂ.', [('A', 'wide', 'രാഹുലേ, പുതിയ ബിസിനസ് ഐഡിയ മനസ്സിലുണ്ടോ?'), ('V', 'V', 'നേഹ, ജോലി പെട്ടെന്ന് ഉപേക്ഷിക്കേണ്ടി വരുമോ?'), ('A', 'A', 'ആദ്യം ജോലി വിടാതെ സൈഡ് പ്രൊജക്റ്റ് ആയി ചെയ്യൂ.'), ('V', 'wide', 'യഥാർത്ഥ ഓർഡറുകൾ വരുന്നുണ്ടോ എന്ന് നോക്കൂ.')],
 'ജോലി വിടും മുൻപ്\nഐഡിയ ടെസ്റ്റ് ചെയ്യൂ.', topics.CTAS['idea'][1], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹമുണ്ടോ? ജോലി പെട്ടെന്ന് ഉപേക്ഷിക്കാതെ സൈഡ് പ്രൊജക്റ്റ് ആയി ടെസ്റ്റ് ചെയ്യൂ.',
 cap_en='Thinking of starting a business? Test your idea as a side project before leaving your job.',
 cap_mg='Puthiya business thudangaan aagrahamundo? Jodi pettann upekshikkaathe side project aayi test cheyyoo.')

duo('ivd312', 'marketplace_idea', 'A', 'home', 'മാർക്കറ്റ്പ്ലേസ് ഐഡിയ ഉണ്ടോ?\nആദ്യം ആപ്പ് നിർമ്മിക്കരുത്.', [('A', 'wide', 'അരുണേ, ആപ്പ് ഉണ്ടാക്കാൻ ലക്ഷങ്ങൾ ചെലവായോ?'), ('V', 'V', 'സ്നേഹേ, കസ്റ്റമർ വന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'ആദ്യം കൈകൊണ്ട് ഓർഡറുകൾ കണക്റ്റ് ചെയ്യൂ.'), ('V', 'wide', 'വാങ്ങുന്നവരും വിൽക്കുന്നവരും ഉണ്ടോ എന്ന് നോക്കൂ.')],
 'ആപ്പിന് മുൻപ്\nകൈകൊണ്ട് ടെസ്റ്റ് ചെയ്യൂ.', topics.CTAS['idea'][0], theme='faq',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ഐഡിയക്ക് ആപ്പ് വേണോ? ആദ്യം കൈകൊണ്ട് ഓർഡറുകൾ കണക്റ്റ് ചെയ്ത് ഡിമാൻഡ് നോക്കൂ.',
 cap_en='Need an app for a marketplace idea? Connect orders by hand first to test demand.',
 cap_mg='Marketplace ideakku app veno? Aadyam kaikkondu orderukal connect cheythu demand nokkoo.')

duo('ivd313', 'side_project', 'A', 'metro', 'ഐഡിയ വാലിഡേഷൻ എങ്ങനെ?\nയഥാർത്ഥ ഓർഡറുകൾ നോക്കൂ.', [('A', 'wide', 'കിരണേ, ലൈക്കുകൾ മാത്രം കണ്ട് സന്തോഷിക്കാറുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, ലൈക്കുകൾ അല്ല യഥാർത്ഥ ഓർഡറുകളാണ് പ്രധാനം.'), ('A', 'A', 'സാമൂഹിക മാധ്യമങ്ങളിലൂടെ യഥാർത്ഥ കസ്റ്റമറെ കണ്ടെത്തൂ.'), ('V', 'wide', 'ആദ്യം പണം തരുന്ന കസ്റ്റമറെ കണ്ടെത്തൂ.')],
 'ലൈക്കുകൾ അല്ല\nഓർഡറുകൾ നോക്കൂ.', topics.CTAS['idea'][1], theme='new',
 cap_ml='സോഷ്യൽ മീഡിയയിൽ ലൈക്കുകൾ മാത്രം പോരാ. പണം തന്ന് വാങ്ങുന്ന യഥാർത്ഥ കസ്റ്റമറെ കണ്ടെത്തൂ.',
 cap_en='Likes are not enough on social media. Find real customers who pay for orders.',
 cap_mg='Social mediayil likes maathram pora. Panam thannu vaangunna yatharthaa customere kandethoo.')

duo('ivd314', 'build_first', 'A', 'library', 'ഏത് നിഷ് തിരഞ്ഞെടുക്കണം?\nഒന്നിൽ മാത്രം ശ്രദ്ധിക്കൂ.', [('A', 'wide', 'അനൂപേ, പല ഐഡിയകൾ ഒരേസമയം ചെയ്യാറുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാംകൂടി ചെയ്താൽ ശ്രദ്ധ പോകും.'), ('A', 'A', 'ആദ്യം ഒരേയൊരു നിഷ് മാത്രം തിരഞ്ഞെടുക്കൂ.'), ('V', 'wide', 'ആ നിഷിൽ വിജയം കണ്ട ശേഷം വളരൂ.')],
 'ഒന്നേ നിഷ്\nആദ്യം തിരഞ്ഞെടുക്കൂ.', topics.CTAS['idea'][0], theme='crm',
 cap_ml='പല ബിസിനസ് ഐഡിയകളും ഒരേസമയം ചെയ്യാൻ നോക്കാതെ, ഒന്നിൽ മാത്രം ശ്രദ്ധ കേന്ദ്രീകരിക്കൂ.',
 cap_en="Don't try multiple business ideas at once. Focus on one single niche first.",
 cap_mg='Pala business ideakalum oreshamayam cheykaan nokaathe, onnil maathram shraddha kendreekaroo.')

duo('ivd315', 'occasion_products', 'B', 'rooftop', 'ഗിഫ്റ്റ് ബിസിനസ് തുടങ്ങുന്നുവോ?\nറിപ്പീറ്റ് ഓർഡർ നോക്കൂ.', [('A', 'wide', 'ശ്യാമേ, ഗിഫ്റ്റ് പോലുള്ള ഉൽപ്പന്നങ്ങൾ വിൽക്കാറുണ്ടോ?'), ('V', 'V', 'ആര്യേ, സീസൺ കഴിഞ്ഞാൽ കസ്റ്റമർ വരുമോ?'), ('A', 'A', 'റിപ്പീറ്റ് കസ്റ്റമേഴ്സ് ഉണ്ടോ എന്ന് ആദ്യം നോക്കൂ.'), ('V', 'wide', 'ആവർത്തിച്ചുള്ള വാങ്ങലുകൾ ബിസിനസ് വളർത്തും.')],
 'റിപ്പീറ്റ് ഓർഡർ\nവളരെ പ്രധാനമാണ്.', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഗിഫ്റ്റ് പോലുള്ള അവസര ഉൽപ്പന്നങ്ങൾ വിൽക്കുമ്പോൾ റിപ്പീറ്റ് കസ്റ്റമേഴ്സ് ഉണ്ടെന്ന് ഉറപ്പാക്കൂ.',
 cap_en='When selling occasion products like gifts, ensure there are repeat customers.',
 cap_mg='Gift poolla avasara ulpannangal vilkkumbol repeat customers undennu urappaakoo.')

duo('ivd316', 'career_switch', 'B', 'home', 'ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹമുണ്ടോ?\nഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.', [('A', 'wide', 'അരുണേ, ബിസിനസ് തുടങ്ങാൻ ആലോചിക്കുന്ന സുഹൃത്ത് ഉണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, ഐഡിയ വാലിഡേഷൻ എങ്ങനെ ചെയ്യണമെന്ന് അറിയാമോ?'), ('A', 'A', 'ആദ്യം ചെറിയ രീതിയിൽ ടെസ്റ്റ് ചെയ്യൂ.'), ('V', 'wide', 'ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')],
 'ഈ വിവരം\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.', topics.CTAS['idea'][1], theme='new',
 cap_ml='ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വിവരം ഉടൻ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this information immediately to your friend who wants to start a business.',
 cap_mg='Business thudangaan aagrahikkunna ningalude suhruthinu ee vivaram udan ayachu kodukkoo.')

