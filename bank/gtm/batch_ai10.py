# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd078', 'd2c_launch', 'A', 'rooftop', 'പരസ്യങ്ങൾക്ക് പിന്നാലെ പണം കളയരുതേ!', [('A', 'wide', 'ശ്യാമേ, എല്ലാ പ്ലാറ്റ്\u200cഫോമിലും പരസ്യം നൽകി.'), ('V', 'V', 'ആര്യേ, എന്നിട്ട് ഓർഡർ വരുന്നുണ്ടോ?'), ('A', 'A', 'ഇല്ല, പണം മാത്രമാണ് നഷ്ടം.'), ('V', 'wide', 'ആദ്യം ഒരു ചാനൽ മാത്രം പരീക്ഷിക്കൂ.')],
 'ചെറുതായി തുടങ്ങൂ\nപണം നഷ്ടപ്പെടാതെ നോക്കൂ', topics.CTAS['gtm'][1], theme='new',
 cap_ml='എല്ലാ സാമൂഹിക മാധ്യമങ്ങളിലും ഒരേ സമയം പരസ്യം നൽകി പണം കളയരുത്. ഒരു പ്രധാന ചാനൽ തിരഞ്ഞെടുത്ത് ആദ്യം പരീക്ഷിച്ചു നോക്കൂ.',
 cap_en="Don't waste money by running ads everywhere at once. Pick one main channel to test first before spending more.",
 cap_mg='Ella platforms-ilum ads koduthu panam kalayaruth. Oru main channel thiranjeduppu aadyam parikshikkuka.')

duo('jmt080', 'distributor_route', 'B', 'metro', 'ആദ്യ വിൽപ്പന എങ്ങനെ നടത്തും?', [('A', 'wide', 'കിരണേ, ആദ്യത്തെ കസ്റ്റമർമാരെ ആര് വിൽക്കും?'), ('V', 'V', 'അഞ്ജലീ, സെയിൽസ്മാൻമാർ നോക്കട്ടെ.'), ('A', 'A', 'അതല്ല, സ്ഥാപകൻ തന്നെ നേരിട്ട് വിൽക്കണം.'), ('V', 'wide', 'തെറ്റുകൾ മനസ്സിലാക്കി സ്ക്രിപ്റ്റ് തയ്യാറാക്കൂ.')],
 'സ്ഥാപകൻ തന്നെ വിൽക്കൂ\nവഴികൾ പഠിക്കൂ', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='ആദ്യ വിൽപ്പന സ്ഥാപകൻ നേരിട്ട് ചെയ്യുക എന്നതാണ് ഏറ്റവും നല്ല വഴി. കസ്റ്റമറുടെ അഭിപ്രായങ്ങൾ നേരിട്ട് മനസ്സിലാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Founder-led sales are best for the start. Selling directly helps you understand customer objections firsthand.',
 cap_mg='Founder-led sales aadyam cheyyunnathaanu nallathu. Customersnte abhiprayangal nerittu manassilakkuka.')

duo('jmd081', 'first_customers', 'A', 'hospital', 'ചെലവ് നോക്കാതെ പരസ്യം ചെയ്യണോ?', [('A', 'wide', 'ജോസഫേ, ഓരോ കസ്റ്റമറെയും കിട്ടാൻ എത്ര ചെലവായി?'), ('V', 'V', 'ലക്ഷ്മീ, അതൊന്നും കണക്കാക്കിയിട്ടില്ല.'), ('A', 'A', 'കസ്റ്റമർ തരുന്ന തുകയേക്കാൾ കൂടുതലായാൽ?'), ('V', 'wide', 'ലാഭം ഇല്ലാത്ത ചാനലുകൾ ഉടൻ നിർത്തണം.')],
 'ചെലവും വരവും നോക്കൂ\nലാഭകരമല്ലാത്തത് നിർത്തൂ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ഓരോ കസ്റ്റമറെയും നേടാൻ ആകുന്ന ചെലവും അവർ ബിസിനസിന് നൽകുന്ന തുകയും താരതമ്യം ചെയ്യുക. ഫലം തരാത്ത ചാനലുകൾ ഒഴിവാക്കുക.',
 cap_en='Compare the cost to win a customer against what they bring over time. Stop channels that do not pay back.',
 cap_mg='Oru customer-ne nedaanaakunna selavum avar tharunna thumyum compare cheyyuka.')

duo('jmd082', 'd2c_launch', 'A', 'home', 'ഈ വീഡിയോ ആർക്കാണ് ആവശ്യം?', [('A', 'wide', 'അരുണേ, പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നില്ലേ?'), ('V', 'V', 'സ്നേഹേ, ആരെങ്കിലും കൂടെയുണ്ടോ?'), ('A', 'A', 'എന്റെ സുഹൃത്ത് ഒരു കട തുടങ്ങുന്നുണ്ട്.'), ('V', 'wide', 'എങ്കിൽ അവന് ഈ വിവരം പങ്കിടൂ.')],
 'പുതിയ കട തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='പുതിയൊരു ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this video to a friend who is planning to start a new business soon.',
 cap_mg='Puthiya business thudangaan thyaaredukkunna ningalude friendinu ee video anachhu kodukkuka.')

