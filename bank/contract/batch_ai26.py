# contract: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd154', 'vendor_deal', 'B', 'metro', 'സപ്ലയർ തന്ന സാധനം കേട്.\nപണം തിരികെ കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, വെണ്ടർ എഗ്രിമെന്റിൽ കേടുവന്ന സാധനങ്ങൾ തിരികെ എടുക്കുമെന്ന് എഴുതിയിട്ടുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, കരാറിൽ അത് എഴുതിയില്ലെങ്കിൽ സപ്ലയർ സാധനം മാറില്ലേ?'), ('A', 'A', 'ഡെലിവറി ക്വാളിറ്റിയും ഡാമേജ് റീപ്ലേസ്മെന്റ് വ്യവസ്ഥയും കരാറിൽ വേണം.'), ('V', 'wide', 'നല്ല സപ്ലയർ കരാർ ഉണ്ടെങ്കിൽ നഷ്ടം ഒഴിവാക്കാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['contract'][1], theme='faq',
 cap_ml='വെണ്ടർ കരാറുകളിൽ സാധനങ്ങളുടെ ക്വാളിറ്റിയും കേടുവന്നാൽ തിരികെ നൽകാനുള്ള വ്യവസ്ഥയും ഉണ്ടാകണം. വ്യക്തമായ കരാർ ഇല്ലാതെ സാധനങ്ങൾ വാങ്ങുന്നത് ബിസിനസിന് നഷ്ടമുണ്ടാക്കും. ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Vendor agreements must include product quality specs and damage replacement terms. Buying goods without a proper contract creates huge business risk. Send this to a friend starting a business.',
 cap_mg='Vendor kararukalil sadhanangalude qualityum damagayal thirike nalkanulla vyavasthayum undakanam. Vyakthamaya karar illathe sadhanangal vangunnathu businessinullil nashtamundakkum. Business thudangunna koottukaranu ithu ayachu kodukkoo.')

duo('kcd156', 'staff_contract', 'A', 'rooftop', 'സ്റ്റാഫ് ചെയ്ത ജോലി\nസ്ഥാപനത്തിന് സ്വന്തമോ?', [('A', 'wide', 'ശ്യാമേ, എംപ്ലോയ്മെന്റ് അഗ്രിമെന്റിൽ IP അഥവാ ബൗദ്ധിക സ്വത്ത് ആരുടേതാണെന്ന് എഴുതിയിട്ടുണ്ടോ?'), ('V', 'V', 'ആര്യേ, സ്ഥാപനത്തിൽ ഇരുന്ന് ഉണ്ടാക്കിയ വർക്ക് ജീവനക്കാരന് കൊണ്ടുപോകാമോ?'), ('A', 'A', 'ജോലി സമയത്ത് ഉണ്ടാക്കുന്ന വർക്കിന്റെ അവകാശം കമ്പനിക്കാണെന്ന് കരാറിൽ വേണം.'), ('V', 'wide', 'കൃത്യമായ സ്റ്റാഫ് കരാർ കമ്പനിയുടെ സ്വത്ത് സംരക്ഷിക്കും.')],
 'IP അവകാശം\nകരാറിൽ വ്യക്തമാക്കൂ', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ജീവനക്കാർ ജോലിസമയത്ത് ഉണ്ടാക്കുന്ന കോഡ്, ഡിസൈൻ, കണ്ടന്റ് എന്നിവയുടെ IP അവകാശം കമ്പനിക്കാണെന്ന് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ഉണ്ടാകണം. ഇല്ലെങ്കിൽ ജീവനക്കാർ പോകുമ്പോൾ വർക്ക് അവകാശപ്പെടാം. നിങ്ങളുടെ സ്റ്റാഫ് അഗ്രിമെന്റിൽ ഈ ക്ലോസ് ഉണ്ടോ?',
 cap_en='An employment agreement must clearly state that IP created during work belongs to the company. Without an IP clause, exiting employees might claim ownership. Does your staff contract have an IP clause?',
 cap_mg='Jeevanakkar jolisamayathu undakkunna code, design, content ennivayude IP avakasham companykkanennu appointment letteril undakanam. Illengil jeevanakkar pokumbol work avakashappadam. Ningalude staff agreementil ee clause undo?')
