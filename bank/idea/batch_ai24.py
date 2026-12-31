# idea: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd324', 'side_project', 'A', 'rooftop', 'സൈഡ് പ്രോജക്റ്റ്: ജോലി വിടാതെ\nടെസ്റ്റ്', [('A', 'wide', 'ശ്യാമേ, സൈഡ് പ്രോജക്റ്റ് ചെയ്യാൻ ഭയം.'), ('V', 'V', 'ആര്യേ, ഇതേ സമയം സൈഡ് പ്രോജക്റ്റ് ചെയ്യാമോ?'), ('A', 'A', 'വാസ്തവ ഉപഭോക്താക്കൾക്ക് ആദ്യ ഓർഡർ കൈകൊണ്ട് നൽകുക.'), ('V', 'wide', 'പറയാം, ആദ്യം ചെറിയ പരീക്ഷണം, പിന്നെ തീരുമാനമെടുക്കൂ.')],
 'ചെറിയതിൽ തുടങ്ങൂ, വലിയതിലേക്ക്\nഓർഡർ നോക്കൂ, തീരുമാനമെടുക്കൂ', topics.CTAS['idea'][1], theme='faq',
 cap_ml='സൈഡ് പ്രോജക്റ്റ് വഴി ജോലി വിടാതെ ഐഡിയ ടെസ്റ്റ് ചെയ്യാം. യഥാർത്ഥ ഉപഭോക്താക്കൾക്ക് ആദ്യ ഓർഡർ കൈകൊണ്ട് നൽകുക. നിങ്ങൾക്ക് ഇത് സഹായകരമോ? കമന്റ് ചെയ്യൂ.',
 cap_en='You can test an idea with a side project without quitting your job. Provide the first order by hand to real customers. Is this helpful for you? Comment.',
 cap_mg='Side project vazhi job vidayathe idea test cheyyam. Real customersinu first order handil kodukkuka. Ithu ningalku help aakumo? Comment.')

duo('ivd325', 'build_first', 'A', 'home', 'ഉദ്യം രജിസ്ട്രേഷൻ: ബിസിനസ് ടെസ്റ്റ്\nചെയ്യാൻ മതിയേ?', [('A', 'wide', 'അരുണേ, ഉദ്യം രജിസ്ട്രേഷൻ മാത്രം, ബിസിനസ് തുടങ്ങാൻ മതിയോ?'), ('V', 'V', 'സ്നേഹേ, പക്ഷേ വ്യക്തിഗത ബാധ്യതയും കൂടുമോ?'), ('A', 'A', 'ഇത് ഏകമുതൽ ഒരു സോൾ പ്രോപ്രൈറ്റർഷിപ്പ്, നിയമം ലംഘനമില്ല.'), ('V', 'wide', 'പോസ്റ്റ്\u200cവെർ, ലിമിറ്റഡ് കമ്പനി പിന്നെ.')],
 'ഉദ്യം കൊണ്ട് ടെസ്റ്റ്, പിന്നെ\nവളർച്ച പടി പടി, ലിമിറ്റഡ്\nകമ്പനി', topics.CTAS['idea'][0], theme='new',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉപയോഗിച്ച് ബിസിനസ് ടെസ്റ്റ് ചെയ്യാം, നിയമ ബാധ്യത കുറവാണ്. വ്യക്തിഗത ബാധ്യതയും ലിങ്ക് ചെയ്യപ്പെടും. ഇത് നിങ്ങളുടെ അടുത്ത ചുവടാണോ? കമന്റ് ചെയ്യൂ.',
 cap_en='You can test a business with Udyam registration, with low legal liability. Personal liability is linked. Is this your next step? Comment.',
 cap_mg='Udyam registration use cheythu business test cheyyam, legal liability kuravanu. Personal liability linked aanu. Ithu ningalude next step ano? Comment.')

duo('ivd326', 'career_switch', 'B', 'metro', 'കാർയർ മാറ്റം: ഐഡിയ ആദ്യം വാലിഡേറ്റ്', [('A', 'wide', 'കിരണേ, കാർയർ മാറ്റം ആലോചിക്കുമ്പോൾ, ഐഡിയ വാലിഡേറ്റ്?'), ('V', 'V', 'അഞ്ജലീ, എന്തുകൊണ്ട് അതെ പ്രധാന?'), ('A', 'A', 'യഥാർത്ഥ ഓർഡർ വരുമ്പോൾ മാത്രം നിർണ്ണയം സാദ്ധ്യമാകൂ.'), ('V', 'wide', 'ഓർഡർ ഇല്ലാതെ ആപ്പ് നിർമ്മിക്കരുത്.')],
 'ഓർഡർ വന്നാൽ, തീരുമാനമെടുക്കൂ\nആപ്പ് ഇല്ല, മുൻപേ വാലിഡേറ്റ്', topics.CTAS['idea'][0], theme='faq',
 cap_ml='കാർയർ മാറ്റം ആലോചിക്കുമ്പോൾ, ആദ്യം ഐഡിയ വാലിഡേറ്റ് ചെയ്യുക. യഥാർത്ഥ ഓർഡർ വരുമ്പോൾ മാത്രം തീരുമാനം എടുക്കാം. നിങ്ങളുടെ ചോദ്യമെന്താണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='When considering a career change, first validate the idea. Make decisions only when real orders arrive. What is your question? Comment.',
 cap_mg='Career change consider cheyyumbo, aadyam idea validate cheyyuka. Real order varumbol mathram decision edukuka. Ningalude question entha? Comment.')

duo('ivd327', 'marketplace_idea', 'B', 'library', 'മാർക്കറ്റ്\u200cപ്ലേസ് ഐഡിയ: കൈകൊണ്ട്\nഓർഡർ', [('A', 'wide', 'അനൂപേ, മാർക്കറ്റ്\u200cപ്ലേസ് ഐഡിയക്ക് ആദ്യം കൈകൊണ്ട് ഓർഡർ നേടുക.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്താണ് വേണ്ടത്?'), ('A', 'A', 'സോഷ്യൽ മീഡിയയിൽ ഉപഭോക്താവുമായി ബന്ധം സ്ഥാപിച്ച് പരീക്ഷിക്കുക.'), ('V', 'wide', 'ഓർഡർ കിട്ടിയാൽ, പ്ലാറ്റ്ഫോം നിർമ്മിക്കുക.')],
 'ഓർഡർ ലഭിച്ചു, പ്ലാറ്റ്ഫോം\nനിർമ്മിക്കുക ആദ്യം കൈകൊണ്ട്,\nപിന്നെ സ്കെയിൽ', topics.CTAS['idea'][1], theme='crm',
 cap_ml='മാർക്കറ്റ്\u200cപ്ലേസ് ഐഡിയക്ക് ആദ്യം കൈകൊണ്ട് ഓർഡർ നേടുക. സോഷ്യൽ മീഡിയയിൽ ഉപഭോക്താവുമായി ബന്ധം സ്ഥാപിച്ച് പരീക്ഷിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്താണ് സംശയം? കമന്റ് ചെയ്യൂ.',
 cap_en='For a marketplace idea, first get orders by hand. Connect with customers on social media to test. What doubt do you have? Comment.',
 cap_mg='Marketplace idea kku aadyam hand order nedukuka. Social media il customerode connect aayi test cheyyuka. Ningalude doubt entha? Comment.')

duo('ivt328', 'side_project', 'A', 'gym', '3 കാര്യം: ഐഡിയ വാലിഡേറ്റ് ചെയ്യാൻ', [('A', 'wide', 'ജസ്റ്റിനേ, ഐഡിയ വാലിഡേറ്റ് ചെയ്യാതെ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹം.'), ('V', 'V', 'റിയാ, അത് പലതവണ പരാജയപ്പെടും.'), ('A', 'A', 'ഒന്ന് നിഷ്, യഥാർത്ഥ ഓർഡർ, ചെലവ്-ലാഭം ട്രാക്ക്.'), ('V', 'wide', 'ഇവ നടപ്പിലാക്കി, വിജയ സാധ്യത ഉയരും.')],
 'വാലിഡേഷൻ വിജയത്തിന്റെ ചാവി\nമൂന്ന് കാര്യങ്ങൾ പാലിക്കുക', topics.CTAS['idea'][0], theme='tip',
 cap_ml='ഐഡിയ വാലിഡേറ്റ് ചെയ്യാൻ 3 കാര്യങ്ങൾ: നിഷ് തിരഞ്ഞെടുക്കുക, യഥാർത്ഥ ഓർഡർ, ചെലവ്-ലാഭം ട്രാക്ക്. ഈ ചുവടുകൾ പിന്തുടർന്നാൽ വിജയ സാധ്യത ഉയരും. നിങ്ങൾക്ക് കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ? കമന്റ് ചെയ്യൂ.',
 cap_en='Three steps to validate an idea: pick a niche, get real orders, track cost vs profit. Following these raises success chances. Any more questions? Comment.',
 cap_mg='Idea validate cheyyan 3 steps: niche select cheyyuka, real order nedukuka, cost-profit track cheyyuka. Itha follow cheythal success chances koodum. Vere questions undo? Comment.')
