# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud167', 'grant_seeker', 'A', 'rooftop', 'DPIIT കിട്ടിയാൽ ടാക്സ് ഹോളിഡേ\nഓട്ടോമാറ്റിക്കായി കിട്ടുമോ?', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാർട്ടപ്പ് അംഗീകാരം കിട്ടിയ ഉടനെ ടാക്സ് ഇളവും കിട്ടും.'), ('V', 'V', 'ആര്യേ, എല്ലാവരും പറയുന്ന ആ ധാരണ ശരിയാണോ?'), ('A', 'A', 'അല്ല, ടാക്സ് ഇളവിനായി പ്രത്യേക അപേക്ഷ നൽകണം.'), ('V', 'wide', 'ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡിന്റെ അനുമതി ഇതിന് ആവശ്യമാണ്.')],
 'ഓരോ ഘട്ടവും\nവ്യക്തമായി മനസ്സിലാക്കൂ.', topics.CTAS['sui'][1], theme='new',
 cap_ml='DPIIT അംഗീകാരം ലഭിച്ച ഉടൻ ടാക്സ് ഹോളിഡേ ഓട്ടോമാറ്റിക്കായി ലഭിക്കില്ല. അതിനായി പ്രത്യേകം അപേക്ഷ സമർപ്പിച്ച് അനുമതി നേടേണ്ടതുണ്ട്. സ്റ്റാർട്ടപ്പ് അംഗീകാരം നേടിയിട്ടുണ്ടോ?',
 cap_en='Getting DPIIT recognition does not automatically grant a tax holiday. A separate application must be approved by the board. Have you checked the specific requirements for your startup?',
 cap_mg='DPIIT recognition kittiya udan tax holiday automatically kittilla. Athinaayi separate application submit cheyyanam.')

duo('ud169', 'student_founder', 'A', 'classroom', 'പത്ത് വർഷം കഴിഞ്ഞാൽ\nസ്റ്റാർട്ടപ്പ് അംഗീകാരം പോകുമോ?', [('A', 'wide', 'ആദർശേ, കമ്പനി തുടങ്ങി വർഷങ്ങൾ ഏറെയായി.'), ('V', 'V', 'നിമ്മീ, ഈ സമയപരിധി കഴിഞ്ഞാൽ അംഗീകാരം ഉണ്ടാകുമോ?'), ('A', 'A', 'രജിസ്ട്രേഷൻ ചെയ്ത് പത്ത് വർഷം വരെയാണ് കാലാവധി.'), ('V', 'wide', 'ഡീപ് ടെക് കമ്പനികൾക്ക് ഇരുപത് വർഷം വരെയാകാം.')],
 'കാലാവധി കൃത്യമായി\nഓർത്തു വെക്കുക.', topics.CTAS['sui'][1], theme='faq',
 cap_ml='സംരംഭം രജിസ്റ്റർ ചെയ്ത് പത്ത് വർഷം വരെയാണ് DPIIT അംഗീകാരത്തിന്റെ കാലാവധി. ഡീപ് ടെക് വിഭാഗത്തിലുള്ളവയ്ക്ക് ഇത് ഇരുപത് വർഷമാണ്. നിങ്ങളുടെ കമ്പനിക്ക് എത്ര വർഷമായി?',
 cap_en='DPIIT recognition is valid for up to ten years from incorporation for regular startups. Deep tech companies get up to twenty years. How many years old is your company?',
 cap_mg='DPIIT recognition register cheythu ten years vareyullu. Deep tech companies-ukku twenty years vare kittum.')

duo('ut170', 'investor_ready', 'A', 'metro', '3 കാര്യം:\nDPIIT അംഗീകാരമുള്ളവർ\nഅറിഞ്ഞിരിക്കേണ്ടത്.', [('A', 'wide', 'കിരണേ, സ്റ്റാർട്ടപ്പ് സർട്ടിഫിക്കറ്റ് കിട്ടിയെന്ന് കരുതി എല്ലാം ആയില്ല.'), ('V', 'V', 'അഞ്ജലീ, ചില പ്രധാന കാര്യങ്ങൾ പലരും ശ്രദ്ധിക്കാറില്ല.'), ('A', 'A', 'ടേൺഓവർ പരിധിയും ഇന്നൊവേഷൻ സ്വഭാവവും നിരന്തരം പരിശോധിക്കണം.'), ('V', 'wide', 'വ്യവസ്ഥകൾ തെറ്റിയാൽ അംഗീകാരം റദ്ദാകാൻ സാധ്യതയുണ്ട്.')],
 'നിയമങ്ങൾ പാലിച്ച്\nബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകൂ.', topics.CTAS['sui'][0], theme='tip',
 cap_ml='DPIIT അംഗീകാരം ലഭിച്ച സ്ഥാപനങ്ങൾ ടേൺഓവർ പരിധിയും മറ്റ് വ്യവസ്ഥകളും കൃത്യമായി പാലിക്കേണ്ടതുണ്ട്. ഈ വിവരങ്ങൾ നിങ്ങളുടെ സുഹൃത്തുക്കൾക്കും പങ്കുവെക്കൂ.',
 cap_en='Startups with DPIIT recognition must strictly follow turnover limits and compliance rules. Share these essential points with fellow founders.',
 cap_mg='DPIIT recognition ulla firm-ukal turnover limit-um mattu rules-um strict aayi follow cheyyanam.')

duo('ud171', 'tech_founder', 'A', 'office', 'ടേൺഓവർ പരിധി കൂടിയാൽ\nസ്റ്റാർട്ടപ്പ് പദവി നഷ്ടപ്പെടുമോ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് വളരുമ്പോൾ വരുമാനവും വർദ്ധിക്കും.'), ('V', 'V', 'നേഹ, വരുമാന പരിധി കവിഞ്ഞാൽ അംഗീകാരം നിലനിൽക്കുമോ?'), ('A', 'A', 'ഒരു വർഷവും നിശ്ചിത തുകയിൽ കൂടുതൽ ടേൺഓവർ പാടില്ല.'), ('V', 'wide', 'പുതിയ നിയമപ്രകാരം ഈ പരിധി ഉയർത്തിയിട്ടുണ്ട്.')],
 'വരുമാന കണക്കുകൾ\nകൃത്യമായി സൂക്ഷിക്കുക.', topics.CTAS['sui'][1], theme='new',
 cap_ml='സ്ഥാപനത്തിന്റെ വാർഷിക വരുമാനം നിശ്ചിത പരിധി കടക്കാൻ പാടില്ലാത്തതാണ്. പുതിയ വിജ്ഞാപനപ്രകാരം ഈ കണക്കുകളിൽ മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പ് ഈ പരിധിക്കുള്ളിലാണോ?',
 cap_en='Annual turnover must not exceed the specified limit to maintain startup status. Recent notifications have updated these thresholds. Is your startup within the eligible limit?',
 cap_mg='Company-ude annual turnover limit kavadaruthu. Puthiya notification anusarichu ithil mattangal vanthundu.')

