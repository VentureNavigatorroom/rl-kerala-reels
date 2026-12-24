# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd029', 'mvp_builder', 'B', 'office', 'ആപ്പ് ഉണ്ടാക്കും മുമ്പ്\nഏറ്റവും റിസ്ക് ഉള്ള കാര്യം\nതീരുമാനിച്ചോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യം ആപ്പ് ഉണ്ടാക്കിയാൽ പണം തീരും.'), ('V', 'V', 'നേഹ, പിന്നെ എന്താണ് ആദ്യം ചെയ്യേണ്ടത്?'), ('A', 'A', 'ആളുകൾ പണം തരുമോ എന്ന് നോക്കാൻ ഒരു ലാൻഡിങ് പേജ് മതിയോ?'), ('V', 'wide', 'ചെലവ് കുറഞ്ഞ ടെസ്റ്റിൽ തുടങ്ങൂ വിജയത്തിലേക്ക്.')],
 'ആപ്പ് ഉണ്ടാക്കും മുമ്പ്\nടെസ്റ്റ് ചെയ്യൂ', topics.CTAS['lean'][0], theme='crm',
 cap_ml='ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുൻപ് റിസ്ക് ഉള്ള കാര്യം ടെസ്റ്റ് ചെയ്യുക. ലാൻഡിങ് പേജ് വഴി പ്രീ-ഓർഡർ എടുത്ത് നോക്കൂ. നിങ്ങളുടെ അടുത്ത ബിസിനസ് പ്ലാൻ എന്താണ്?',
 cap_en='Test your riskiest assumption before building the app. Try a landing page to take pre-orders first. What is your next business plan?',
 cap_mg='App ഉണ്ടാക്കുന്നതിന് മുൻപ് risk ഉള്ള കാര്യം test ചെയ്യുക. Landing page വഴി pre-order എടുത്ത് നോക്കൂ. നിങ്ങളുടെ അടുത്ത business plan എന്താണ്?')

duo('lnd030', 'preorder_test', 'B', 'library', 'വാങ്ങാം എന്ന് പറഞ്ഞവർ\nപണം തന്നോ?', [('A', 'wide', 'അനൂപേ, എല്ലാവരും ഐഡിയ സൂപ്പർ എന്ന് പറഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പക്ഷേ ഓർഡർ ചോദിച്ചപ്പോൾ ആരുമില്ല.'), ('A', 'A', 'അഭിനന്ദനം അല്ല യഥാർത്ഥ സിഗ്നൽ പണമാണ്.'), ('V', 'wide', 'യഥാർത്ഥ ഉപഭോക്താക്കളെ കണ്ടെത്താൻ പണമടച്ചുള്ള ബുക്കിംഗ് നോക്കൂ.')],
 'അഭിനന്ദനങ്ങൾ അല്ല\nപണമാണ് തെളിവ്', topics.CTAS['lean'][0], theme='faq',
 cap_ml='ആളുകൾ അഭിനന്ദിക്കുമ്പോൾ അത് ബിസിനസ് വിജയത്തിന്റെ തെളിവല്ല. മുൻകൂട്ടി പണം തരുന്നവരാണ് നിങ്ങളുടെ യഥാർത്ഥ കസ്റ്റമേഴ്സ്. ഈ വിവരം ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Compliments are not proof of business success. People who pay in advance are your real customers. Send this to a friend who needs to see it.',
 cap_mg='ആളുകൾ appreciate ചെയ്യുമ്പോൾ അത് business success ന്റെ proof അല്ല. Advance pay ചെയ്യുന്നവരാണ് real customers. ഈ വിവരം ഒരു friend ന് അയച്ചു കൊടുക്കൂ.')

duo('lnd031', 'pivot_point', 'A', 'rooftop', 'ടെസ്റ്റ് പരാജയപ്പെട്ടോ\nഎങ്കിൽ അടുത്ത വഴി എന്താണ്?', [('A', 'wide', 'ശ്യാമേ, ആദ്യത്തെ പ്ലാൻ ശരിയായില്ല.'), ('V', 'V', 'ആര്യേ, എങ്കിൽ പിന്നെ എല്ലാം നിർത്തിക്കളയണോ?'), ('A', 'A', 'കസ്റ്റമറെയോ പ്രശ്നമോ മാറ്റി പുതിയ പരീക്ഷണം നടത്തൂ.'), ('V', 'wide', 'പിവറ്റ് എന്നാൽ ബിസിനസ് അവസാനിപ്പിക്കൽ അല്ല, വഴി മാറ്റലാണ്.')],
 'പിവറ്റ് എന്നാൽ\nവഴി മാറ്റലാണ്', topics.CTAS['lean'][1], theme='new',
 cap_ml='ആദ്യത്തെ പ്ലാൻ വർക്ക് ആയില്ലെങ്കിൽ ബിസിനസ് അവസാനിപ്പിക്കേണ്ടതില്ല. കസ്റ്റമറെയോ ചാനലോ മാറ്റി പുതിയ രീതി പരീക്ഷിക്കുക. ഈ മാറ്റത്തെക്കുറിച്ച് എന്താണ് അഭിപ്രായം?',
 cap_en='If the first plan fails, do not close the business. Change the customer or channel and try a new method. What is your opinion on this change?',
 cap_mg='First plan work ആയില്ലെങ്കിൽ business close ചെയ്യേണ്ടതില്ല. Customer നെയോ channel നെയോ മാറ്റി പുതിയ method try ചെയ്യുക. ഈ change നെക്കുറിച്ച് എന്താണ് opinion?')

duo('lnd033', 'app_first_trap', 'B', 'library', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ്\nകൈകൊണ്ട് ചെയ്തു നോക്കൂ', [('A', 'wide', 'അനൂപേ, തുടക്കത്തിൽ ആപ്പും വെബ്\u200cസൈറ്റും വേണമെന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നെ എങ്ങനെ സർവീസ് നൽകും?'), ('A', 'A', 'ആളുകളുടെ പ്രശ്നം നേരിട്ട് കൈകൊണ്ട് ചെയ്തു കൊടുക്കൂ.'), ('V', 'wide', 'വലിയ സംവിധാനങ്ങൾ ഉണ്ടാകും മുൻപ് ആവശ്യം മനസ്സിലാക്കൂ.')],
 'ആദ്യം സേവനം\nപിന്നെ ആപ്പ്', topics.CTAS['lean'][1], theme='faq',
 cap_ml='തുടക്കത്തിൽ വലിയ സാങ്കേതിക വിദ്യകൾ ഇല്ലാതെ കൈകൊണ്ട് ചെയ്ത് നോക്കുക. കസ്റ്റമറുടെ ആവശ്യം കൃത്യമായി മനസ്സിലാക്കാൻ ഇത് സഹായിക്കും. അടുത്തതായി എന്ത് ചെയ്യണം?',
 cap_en="Try doing it by hand initially without big tech. This helps understand the customer's exact need. What should be done next?",
 cap_mg='Beginning ൽ big tech ഇല്ലാതെ manually ചെയ്തു നോക്കുക. Customer ന്റെ need കൃത്യമായി understand ചെയ്യാൻ ഇത് help ചെയ്യും. Next என்ன செய்ய வேண்டும்?')

duo('lnd034', 'pivot_point', 'B', 'home', 'ഓരോ ടെസ്റ്റിനു ശേഷവും\nഒരു മാറ്റം മാത്രം വരുത്തുക', [('A', 'wide', 'അരുണേ, എല്ലാം ഒരേ സമയം മാറ്റിയാൽ കാര്യം മനസ്സിലാകില്ല.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഒരു കസ്റ്റമറെയോ ഒരു വിലയോ മാത്രം മാറ്റി നോക്കൂ.'), ('V', 'wide', 'ഏത് മാറ്റമാണ് ഫലം തന്നതെന്ന് വ്യക്തമായി അറിയാം.')],
 'ഒരു സമയം\nഒരു മാറ്റം മാത്രം', topics.CTAS['lean'][1], theme='new',
 cap_ml='ടെസ്റ്റ് പരാജയപ്പെടുമ്പോൾ ഒരേസമയം പല കാര്യങ്ങളും മാറ്റരുത്. ഏതെങ്കിലും ഒരു കാര്യം മാത്രം മാറ്റി വീണ്ടും പരിശ്രമിക്കുക. പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആർക്കെങ്കിലും ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When a test fails, do not change multiple things at once. Change only one factor and try again. Send this to someone starting a new business.',
 cap_mg='Test fail ആകும்போது പല കാര്യങ്ങളും ഒരുമിച്ച് change ചെയ്യരുത്. ఏదో ഒരു കാര്യം மட்டும் change చేసి try ചെയ്യുക. New business start ചെയ്യുന്ന ആർക്കെങ്കിലും ഇത് send ചെയ്യൂ.')

