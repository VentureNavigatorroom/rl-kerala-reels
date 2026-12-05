# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pgd023', 'proprietor_pg', 'B', 'office', 'പേരിലെ ചെറിയ മാറ്റം ഗേറ്റ്\u200cവേ തടയും', [('A', 'wide', 'രാഹുലേ, രജിസ്\u200cട്രേഷനിലെ പേരും PAN പേരും ഒന്നുതന്നെയാകണം.'), ('V', 'V', 'നേഹ, ബാങ്ക് അക്കൗണ്ട് പേരും വ്യത്യാസപ്പെടാൻ പാടില്ലേ?'), ('A', 'A', 'മൂന്നിടത്തും പേര് കൃത്യമായി ഒരേപോലെ നിൽക്കണം.'), ('V', 'wide', 'പേരിൽ ചെറിയ തെറ്റ് വന്നാലും പരിശോധന വൈകും.')],
 'പേരിലെ വ്യത്യാസം\nKYC തടയും', topics.CTAS['pg'][1], theme='crm',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേയിൽ അപേക്ഷിക്കുമ്പോൾ പേരിൽ വരുന്ന ചെറിയ വ്യത്യാസങ്ങൾ KYC പരിശോധന വൈകാൻ കാരണമാകും. നിങ്ങളുടെ രേഖകളിലെ പേര് ഒന്നുപോലെ തന്നെയാണോ എന്ന് പരിശോധിക്കുക. ഇതുപോലുള്ള ബിസിനസ് വിവരങ്ങൾ അറിയാൻ പേയ്മെന്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Small name mismatches across documents can delay your online payment gateway verification. Ensure your name matches everywhere. Comment PAYMENT to learn more business tips.',
 cap_mg='Online payment gateway apekshikkumbol peril varunna cheriya vyathyasangal KYC parisodhana vaikam. Rekhakalile peru onnupole thanneyano ennu parisodhikkoo. Payment ennu comment cheyyoo.')

duo('pgt029', 'new_company_pg', 'B', 'classroom', '3 കാര്യം: ഗേറ്റ്\u200cവേ KYC എളുപ്പമാക്കാൻ', [('A', 'wide', 'ആദർശേ, രേഖകളിലെ പേര് എല്ലായിടത്തും ഒന്നുപോലെ നൽകുക.'), ('V', 'V', 'നിമ്മീ, ബിസിനസ് പേരിൽ തന്നെ സെറ്റിൽമെന്റ് അക്കൗണ്ട് തുറക്കുക.'), ('A', 'A', 'ആവശ്യമായ എല്ലാ കമ്പനി രേഖകളും ഒപ്പം കരുതുക.'), ('V', 'wide', 'ഈ മുൻകരുതലുകൾ അപേക്ഷ വേഗത്തിലാക്കാൻ സഹായിക്കും.')],
 'ശരിയായ രേഖകൾ\nKYC എളുപ്പമാക്കും', topics.CTAS['pg'][1], theme='tip',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC നടപടികൾ വേഗത്തിലാക്കാൻ പേര് കൃത്യത, ബിസിനസ് ബാങ്ക് അക്കൗണ്ട്, ശരിയായ രേഖകൾ എന്നിവ ഉറപ്പാക്കുക. ഇതുപോലുള്ള ടിപ്പുകൾക്കായി പേയ്മെന്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='To make gateway KYC smooth, ensure name consistency, a business bank account, and correct documents. Comment PAYMENT for more tips.',
 cap_mg='Payment gateway KYC nadapatikal vegathilakkan peru krithyatha, business bank account, sariya rekhakal enniva urappakkoo. Comment PAYMENT for more tips.')

toon('pgx15', 'proprietor_pg', 'B', {'A': 'ഫഹദ്', 'B': 'അപ്പൂപ്പൻ'}, 'പേര് ഒന്നാണെങ്കിലും\nMOA/AOA ചോദിക്കുന്നു.\nഎന്തുകൊണ്ട്?', [('A', 'അപ്പൂപ്പേ, പേര് ഒന്നാണെങ്കിലും പുതിയ കമ്പനിക്ക് MOA/AOA ചോദിക്കുന്നു.'), ('B', 'മകനേ, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ആണെങ്കിൽ MOAയും AOAയും നിർബന്ധമാണ്.'), ('A', 'അതുകൊണ്ടാണോ ചോദിക്കുന്നത്?'), ('B', 'അതെ, കമ്പനിയുടെ രജിസ്ട്രേഷൻ രേഖകൾ ഗേറ്റ്\u200cവേ പരിശോധിക്കും.')],
 {'title': 'കമ്പനി രേഖകൾ', 'rows': [('രേഖ', 'MOA'), ('രേഖ', 'AOA'), ('രേഖ', 'CIN')], 'total': ('ആവശ്യം', 'നിർബന്ധം')},
 ['പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് MOAയും AOAയും ആവശ്യമാണ്.', 'രജിസ്ട്രേഷൻ രേഖകൾ പരിശോധനയ്ക്ക് നൽകണം.'],
 'കമ്പനി രേഖകൾ കൃത്യമാക്കൂ.\nഗേറ്റ്\u200cവേ നടപടികൾ പൂർത്തിയാക്കൂ.', topics.CTAS['pg'][0], mentor='B', series='ഫഹദിന്റെ ഓൺലൈൻ കട', ep=15, next='പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരി ഉള്ളവരുടെ കാര്യം എന്താണ്?', scene='shop', theme='faq',
 cap_ml='ഫഹദിന്റെ ഓൺലൈൻ കട, എപ്പിസോഡ് 15: പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് MOAയും AOAയും നിർബന്ധമാണ്. എന്തുകൊണ്ട് എന്ന് അറിയാമോ?',
 cap_en="Fahadh's online shop, episode 15: Private limited companies need MOA and AOA for gateway KYC. Do you know why?",
 cap_mg='Fahadinte online kada, episode 15: Private limited companykk MOAyum AOAyum nirdambamanu. Ariyamo?')

