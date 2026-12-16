# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd043', 'raising_first', 'B', 'library', 'ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂം എന്തിനാണ്?', [('A', 'wide', 'അനൂപേ, ആദ്യമായി നിക്ഷേപകരെ കാണാൻ പോവുകയാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാ ഫയലുകളും ഒരിടത്ത് വെക്കേണ്ടത് എന്തിനാണ്?'), ('A', 'A', 'ഇൻവെസ്റ്റർമാർ പരിശോധിക്കുന്നത് സുരക്ഷിതമായ ഫോൾഡറാണ്.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ കാണിച്ചാൽ വിശ്വാസ്യത കൂടും.')],
 'വിശ്വാസം നേടാൻ\nരേഖകൾ വേണം', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ആദ്യമായി ഫണ്ട് സ്വരൂപിക്കുമ്പോൾ ഇൻവെസ്റ്റർമാർ എല്ലാ രേഖകളും പരിശോധിക്കും. സുരക്ഷിതമായ ഓൺലൈൻ ഫോൾഡർ തയ്യാറാക്കുന്നത് എങ്ങനെയെന്ന് അറിയാമോ? നിങ്ങളുടെ ഡാറ്റ റൂം റെഡിയാണോ?',
 cap_en='When raising your first round, investors review everything through a secure folder. Do you know how to organise your files properly? Is your data room ready?',
 cap_mg='Aadhyamaayi fund swaroopikkumbol investors ella rekakalum parishodhikkum. Surakshithamaaya online folder thayaarakunnathu enganeyennu ariyaamo? Ningalude data room readyyaano?')

duo('drd045', 'loan_dd', 'B', 'hospital', 'ബാങ്ക് ലോണിനും ഡാറ്റ റൂം ആവശ്യമുണ്ടോ?', [('A', 'wide', 'ജോസഫേ, ബിസിനസ് ലോണിന് അപേക്ഷിച്ചിട്ടുണ്ട് ബാങ്കിൽ.'), ('V', 'V', 'ലക്ഷ്മീ, അവർ ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റുകൾ ചോദിക്കുന്നു.'), ('A', 'A', 'ലോൺ തുക ലഭിക്കാൻ ബാങ്കുകൾ ഡ്യൂ ഡിലിജൻസ് ചെയ്യും.'), ('V', 'wide', 'കണക്കുകളും ടാക്സ് രേഖകളും കൃത്യമായി നൽകുക.')],
 'ബാങ്ക് പരിശോധനയ്ക്ക്\nകണക്കുകൾ വേണം', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ബാങ്കുകളിൽ നിന്നും വലിയ ലോണുകൾ എടുക്കുമ്പോൾ രേഖകളുടെ പരിശോധന ഉണ്ടാകും. നിങ്ങളുടെ ഫിനാൻഷ്യൽ രേഖകൾ ബാങ്കിന് നൽകാൻ പാകത്തിലാണോ? ലോൺ ആവശ്യമുണ്ടോ?',
 cap_en='Getting a bank loan involves thorough checks of your financial records. Are your tax and compliance papers ready for lenders? Do you need loan support?',
 cap_mg='Bankukalil ninnu valiya loanukal edukkumbol rekakalude parishodhana undaakum. Ningalude financial rekakal bankinu nalkaan paakathilaano? Loan aavashyamo?')

duo('drt048', 'raising_first', 'B', 'home', '3 കാര്യം: ഫണ്ടിംഗിനുള്ള ഡാറ്റ റൂം', [('A', 'wide', 'അരുണേ, ഇൻവെസ്റ്റർക്കായി ഡാറ്റ റൂം തയാറാക്കുമ്പോൾ മൂന്ന് കാര്യം.'), ('V', 'V', 'സ്നേഹേ, ഒന്ന്, കമ്പനിയുടെ രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ്.'), ('A', 'A', 'രണ്ട്, ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റും പ്രൊജക്ഷനും.'), ('V', 'wide', 'മൂന്ന്, കൃത്യമായ ടാക്സ് ഫയലിംഗ് രേഖകൾ.')],
 'മൂന്ന് കാര്യം\nശ്രദ്ധിക്കുക', topics.CTAS['dr'][0], theme='tip',
 cap_ml='ഫണ്ടിംഗിനായി ഡാറ്റ റൂം ഒരുക്കുമ്പോൾ ഈ മൂന്ന് പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. രജിസ്ട്രേഷൻ രേഖകളും കണക്കുകളും ടാക്സ് ഫയലിംഗും വളരെ മുഖ്യമാണ്. നിങ്ങളുടെ ഫോൾഡർ റെഡിയാണോ?',
 cap_en='Keep these three things in mind when preparing your data room for funding. Incorporation papers, financials, and tax filings are essential. Is your folder ready?',
 cap_mg='Fundingkaayi data room orukkumbol ee moonu pradhaana kaaryangal shraddhikkuka. Registration rekakalum kanakkukalum tax filingum valiya mukhyamaanu. Ningalude folder readyyaano?')

