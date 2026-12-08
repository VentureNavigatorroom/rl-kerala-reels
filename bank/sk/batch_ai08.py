# sk: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md097', 'campus', 'A', 'classroom', 'ഫൗണ്ടറുടെ ശമ്പളം\nഗ്രാന്റിൽ നിന്ന് എടുക്കാമോ?', [('A', 'wide', 'ആദർശേ, ഗ്രാന്റ് തുകയിൽ നിന്ന് ഫൗണ്ടർമാർക്ക് ശമ്പളം എടുക്കാമോ?'), ('V', 'V', 'നിമ്മീ, ഇല്ല, ഗ്രാന്റ് ഫണ്ടിൽ നിന്ന് ശമ്പളമോ വാടകയോ നൽകാൻ പാടില്ല.'), ('A', 'A', 'കൂടാതെ സ്വന്തം കൈയിൽ നിന്നുള്ള മാർജിൻ പണവും ആവശ്യമാണ്.'), ('V', 'wide', 'ഫണ്ട് ഉപയോഗിക്കുന്നതിന് കർശനമായ നിയമങ്ങളുണ്ട്.')],
 'ശമ്പളത്തിനും വാടകയ്ക്കും\nഗ്രാന്റ് ഉപയോഗിക്കരുത്', topics.CTAS['sk'][0], theme='faq',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഗ്രാന്റ് തുക ഉപയോഗിച്ച് ഫൗണ്ടറുടെ ശമ്പളമോ ഓഫീസിന്റെ വാടകയോ നൽകാൻ കഴിയില്ല. കൂടാതെ പ്രൊജക്റ്റിന് അനുസരിച്ച് സ്വന്തം മാർജിൻ തുകയും കാണിക്കേണ്ടതുണ്ട്. ഈ നിയമങ്ങൾ ശ്രദ്ധിച്ചാണോ പ്ലാൻ ചെയ്യുന്നത്?',
 cap_en='You cannot use grant funds to pay founder salaries or office rent. Also, founders need to bring their own margin money depending on the grant. Are you factoring this into your plan?',
 cap_mg='Grant thuka upayogichu founder-ude sambalamo office-inte vaakayo kodukkan kazhiyilla. Koodathe swantham margin money-um avashyamanu. Ithu ariyathe plan cheyyaruthe.')

duo('md098', 'returnee', 'A', 'hospital', 'സ്റ്റാർട്ടപ്പ് പോർട്ടലിൽ\nതെറ്റായ രേഖകൾ?', [('A', 'wide', 'ജോസഫേ, പോർട്ടലിൽ തെറ്റായ വിവരങ്ങൾ നൽകിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ലക്ഷ്മീ, അപേക്ഷകൾ വൈകാനും തള്ളിക്കളയാനും ഇടയാക്കും.'), ('A', 'A', 'കമ്പനിയുടെ ആക്ടീവ് സ്റ്റാറ്റസും രേഖകളും കൃത്യമായിരിക്കണം.'), ('V', 'wide', 'അപ്ഡേറ്റ് ചെയ്ത വിവരങ്ങൾ മാത്രം നൽകുക.')],
 'കൃത്യമായ രേഖകൾ\nമാത്രം സമർപ്പിക്കുക', topics.CTAS['sk'][1], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പ് പോർട്ടലിൽ തെറ്റായ വിവരങ്ങളോ പഴയ രേഖകളോ നൽകിയാൽ അപേക്ഷ റിജക്റ്റ് ആകാം. ഗൾഫിൽ നിന്ന് വന്ന് നാട്ടിൽ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Providing wrong info or outdated documents on the startup portal can lead to rejection. Send this to your friend returning from the Gulf who is starting a business here.',
 cap_mg='Startup portal-il thettaya vivarangal nalkiyaal application reject aakam. Gulf-il ninnu vannu naattil business thudangunna ninte koottukaranu ithu anachu kodukku.')

