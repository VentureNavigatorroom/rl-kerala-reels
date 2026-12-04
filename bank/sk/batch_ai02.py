# sk: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md071', 'idea_stage', 'A', 'office', 'കമ്പനി ഇല്ലാതെ\nKSUM ഗ്രാന്റ്\nകിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ഐഡിയ ഗ്രാന്റിന് കമ്പനി രജിസ്ട്രേഷൻ നിർബന്ധമാണോ?'), ('V', 'V', 'നേഹ, അപേക്ഷിക്കുമ്പോൾ വേണ്ട. പക്ഷേ തുക ലഭിക്കാൻ വേണം.'), ('A', 'A', 'എന്നുവെച്ചാൽ മുന്നേ രജിസ്റ്റർ ചെയ്യേണ്ടതില്ല അല്ലേ?'), ('V', 'wide', 'അതെ, തിരഞ്ഞെടുപ്പ് കഴിഞ്ഞ് പോർട്ടലിൽ കൊടുത്താൽ മതി.')],
 'ഐഡിയ മാത്രം പോരാ\nതുടക്കത്തിൽ തന്നെ', topics.CTAS['sk'][1], theme='faq',
 cap_ml='ഐഡിയ ഗ്രാന്റിന് അപേക്ഷിക്കാൻ കമ്പനി രജിസ്ട്രേഷൻ ആദ്യമേ വേണമെന്നില്ല. പക്ഷേ പണം അക്കൗണ്ടിൽ എത്താൻ കമ്പനിയും Unique ID യും വേണം. നിങ്ങളുടെ ഐഡിയ തയ്യാറാണോ?',
 cap_en='You can apply for the KSUM idea grant before registering your company. But company registration and Unique ID are needed before money is released. Is your idea ready?',
 cap_mg='Idea grantinu apekshikkan company registration adyame venamennilla. Pakshe panam accountil ethan companyum Unique ID yum venam. Ningalude idea ready aano?')

duo('md072', 'kerala_registered', 'B', 'library', 'KSUM ഗ്രാന്റ്\nഎന്തുകൊണ്ട് പകുതി\nമാത്രം ലഭിച്ചു?', [('A', 'wide', 'അനൂപേ, ഗ്രാന്റ് തുക മുഴുവൻ ഒറ്റയടിക്ക് അക്കൗണ്ടിൽ വന്നില്ലല്ലോ.'), ('V', 'V', 'ഗ്രീഷ്മേ, KSUM ഗ്രാന്റുകൾ ഗഡുക്കളായാണ് നൽകുന്നത്.'), ('A', 'A', 'റിപ്പോർട്ടും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും നൽകണമല്ലേ?'), ('V', 'wide', 'അതെ, ഇടക്കാല റിപ്പോർട്ട് നൽകിയാൽ ബാക്കി തുക ലഭിക്കും.')],
 'ഘട്ടം ഘട്ടമായി\nപണം വരും', topics.CTAS['sk'][1], theme='crm',
 cap_ml='KSUM ഗ്രാന്റുകൾ ഒറ്റയടിക്ക് ലഭിക്കില്ല. ആദ്യ ഗഡു ലഭിച്ച ശേഷം റിപ്പോർട്ടും സർട്ടിഫിക്കറ്റും നൽകിയാലേ അടുത്ത ഗഡു കിട്ടൂ. ഈ വിവരങ്ങൾ അറിയാമോ?',
 cap_en='KSUM grants are released in tranches. After the first payment, submit your interim report to receive the rest. Did you know this process?',
 cap_mg='KSUM grantukal ottayadikku labhikkilla. Adya gadu labhicha shesham reportum certificateum nalkiyale adutha gadu kittu. Ee vivarangal ariyaamo?')

duo('md074', 'campus', 'B', 'classroom', 'KSUM സീഡ് ഫണ്ട്\nസൗജന്യ ഗ്രാന്റ്\nആണോ?', [('A', 'wide', 'ആദർശേ, സീഡ് ഫണ്ട് കിട്ടിയാൽ അത് തിരിച്ചടക്കേണ്ടതില്ലേ?'), ('V', 'V', 'നിമ്മീ, സീഡ് ഫണ്ട് ഒരു സോഫ്റ്റ് ലോൺ ആണ്, ഗ്രാന്റല്ല.'), ('A', 'A', 'അപ്പോൾ ഇത് കൃത്യമായി തിരിച്ചടക്കേണ്ട ഒന്നാണോ?'), ('V', 'wide', 'അതെ, തിരിച്ചടവ് വ്യവസ്ഥകൾ ഉള്ള വായ്പയാണത്.')],
 'വായ്പയും ഗ്രാന്റും\nവ്യത്യസ്തമാണ്', topics.CTAS['sk'][0], theme='faq',
 cap_ml='KSUM സീഡ് ഫണ്ട് തിരികെ നൽകേണ്ടതില്ലാത്ത ഗ്രാന്റല്ല, മറിച്ച് ഒരു സോഫ്റ്റ് ലോൺ ആണ്. വായ്പയും ഗ്രാന്റും തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കൂ. എന്താണ് നിങ്ങളുടെ സംശയം?',
 cap_en='KSUM seed fund is a soft loan, not a free grant. Make sure to understand the repayment terms before applying. What is your doubt?',
 cap_mg='KSUM seed fund thirike nalkendathillatha grantalla, marichu oru soft loan aanu. Vaypayum grantum thammilulla vyathyasam manassilakku. Enthanu ningalude samshayam?')
