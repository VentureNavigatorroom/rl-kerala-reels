# raise: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rzd082', 'late_founder', 'A', 'rooftop', 'കമ്പനി ഘടന മാറുന്നത്\nഫണ്ടിംഗിനെ ബാധിക്കുമോ?', [('A', 'wide', 'ശ്യാമേ, എൽ.എൽ.പി രജിസ്റ്റർ ചെയ്താൽ നിക്ഷേപം കിട്ടുമോ?'), ('V', 'V', 'ആര്യേ, ചില ഘടനകളിൽ വെഞ്ച്വർ ക്യാപിറ്റൽ എടുക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('A', 'A', 'നിക്ഷേപകർ പ്രൈവേറ്റ് ലിമിറ്റഡ് കമ്പനിയാണ് പ്രധാനമായും നോക്കുന്നത്.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ശരിയായ ഘടന തിരഞ്ഞെടുക്കുക.')],
 'ശരിയായ ഘടന\nവളർച്ചയ്ക്ക് അടിത്തറ', topics.CTAS['raise'][1], theme='new',
 cap_ml='എൽ.എൽ.പിയും പ്രൈവേറ്റ് ലിമിറ്റഡ് കമ്പനിയും തമ്മിൽ ഫണ്ടിംഗ് സ്വീകരിക്കുന്നതിൽ എന്ത് വ്യത്യാസമുണ്ട്? ശരിയായ ഘടന തിരഞ്ഞെടുക്കുക.',
 cap_en='How company structure affects fundraising. Choose between LLP and Private Limited wisely.',
 cap_mg='Company structure funding-ne engane badhikkunnu? Sariyaana structure theredukkuka.')

duo('rzt083', 'marketplace_raise', 'A', 'library', '3 കാര്യം:\nആദ്യ നിക്ഷേപകൻ എന്തൊക്കെ നോക്കും?', [('A', 'wide', 'അനൂപേ, ആദ്യം ആശയം നോക്കുമെന്ന് കരുതുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ ടീമും പ്രൊട്ടോടൈപ്പും വളരെ പ്രധാനമാണ്.'), ('A', 'A', 'നിലവിലെ ഉപഭോക്താക്കളുടെ വളർച്ചയാണ് പ്രധാനമായും നോക്കുന്നത്.'), ('V', 'wide', 'വ്യക്തമായ ലക്ഷ്യങ്ങൾ നിക്ഷേപകരെ ആകർഷിക്കും.')],
 'ആദ്യം ഒരുക്കം\nപിന്നെ നിക്ഷേപം', topics.CTAS['raise'][1], theme='tip',
 cap_ml='ആദ്യ നിക്ഷേപകൻ സ്റ്റാർട്ടപ്പിൽ എന്തൊക്കെ കാര്യങ്ങളാണ് പ്രധാനമായും പരിശോധിക്കുന്നത്? ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.',
 cap_en='Three things first-time investors look for in a startup. Prepare your pitch well.',
 cap_mg='First investor enthorokke aanu nokkunnathu? ee moonu karyangal shradhikkuka.')

duo('rzd086', 'community_first', 'B', 'classroom', 'സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ അറിവ് പങ്കുവെക്കൂ', [('A', 'wide', 'ആദർശേ, ഫണ്ടിംഗ് എങ്ങനെ നേടണം എന്ന് പലർക്കും സംശയമുണ്ട്.'), ('V', 'V', 'നിമ്മീ, ആദ്യ ഘട്ടത്തിൽ സ്വന്തം പണവും ഗ്രാൻഡുകളും നോക്കുക.'), ('A', 'A', 'ശരിയായ രേഖകളും പ്രൊജക്ഷനും തയ്യാറാക്കുക.'), ('V', 'wide', 'കൂട്ടുകാർക്ക് ഈ വിവരം ഷെയർ ചെയ്തു കൊടുക്കൂ.')],
 'അറിവ് പങ്കുവെക്കൂ\nവളർച്ച നേടൂ', topics.CTAS['raise'][1], theme='crm',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഫണ്ടിംഗിനെക്കുറിച്ച് അറിയേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം ഒരു സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this essential startup funding knowledge with a friend who is starting out.',
 cap_mg='Startup funding-ne patti arinjirikkanulla ee vivaram koottukarkku ayachu kodukkoo.')

