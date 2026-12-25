# staff: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad070', 'staff_left', 'B', 'home', 'പോയ സ്റ്റാഫ് എതിരാളിയുടെ\nസ്ഥാപനത്തിൽ?', [('A', 'wide', 'അരുണേ, പഴയ സ്റ്റാഫ് എതിരാളിയുടെ കടയിൽ ചേർന്നു.'), ('V', 'V', 'സ്നേഹേ, കരാറിലെ നോൺ-കോംപീറ്റ് വകുപ്പ് വച്ച് കേസ് കൊടുക്കാമോ?'), ('A', 'A', 'സെക്ഷൻ 27 പ്രകാരം ജോലി തടയാൻ കഴിയില്ല.'), ('V', 'wide', 'രഹസ്യവിവരങ്ങൾ ചോരാതെ കരാർ വഴി സംരക്ഷിക്കുക.')],
 'രഹസ്യങ്ങൾ കാക്കുക\nവ്യാപാരം വളർത്തുക', topics.CTAS['staff'][0], theme='crm',
 cap_ml='പോയ ജീവനക്കാരൻ പുതിയ ജോലി ചെയ്യുന്നത് തടയാൻ നോൺ-കോംപീറ്റ് വഴി കഴിയില്ല. കോൺഫിഡൻഷ്യാലിറ്റി വഴിയാണ് സ്ഥാപനം സംരക്ഷിക്കേണ്ടത്. ഈ വിവരങ്ങൾ അറിയാൻ STAFF എന്ന് കമന്റ് ചെയ്യൂ. ഇത് ആവശ്യമുള്ള ബിസിനസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Post-employment non-competes are generally void under Section 27. Protect your business via confidentiality. Send this to a business friend who needs it.',
 cap_mg='Poya jeevanakkaran adutha joliyil kayerunnad thadayaan kazhiyilla. Confidentiality vazhi business protect cheyyu. Ee reel aavashyamulla business suhruthinu ayachu kodukkoo.')

duo('sat071', 'first_hire', 'A', 'office', 'സ്റ്റാഫ് കരാറിൽ ശ്രദ്ധിക്കേണ്ട 3\nകാര്യം', [('A', 'wide', 'രാഹുലേ, ജീവനക്കാരുടെ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നേഹ, ജോലിയുടെ വിവരങ്ങളും നോട്ടീസ് പീരിയഡും നിർബന്ധമാണ്.'), ('A', 'A', 'സ്വകാര്യതയും കമ്പ്യൂട്ടർ വിവരങ്ങൾ തിരികെ നൽകലും എഴുതണം.'), ('V', 'wide', 'വ്യക്തമായ കരാറുകൾ തർക്കങ്ങൾ ഇല്ലാതാക്കും.')],
 'വ്യക്തമായ വിവരങ്ങൾ\nമികച്ച സ്ഥാപനം', topics.CTAS['staff'][0], theme='tip',
 cap_ml='സ്റ്റാഫ് കരാറുകളിൽ കൃത്യമായ നോട്ടീസ് പീരിയഡും സ്വകാര്യതാ വിവരങ്ങളും നൽകുക. കൂടുതൽ അറിയാൻ STAFF എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ഇവയെല്ലാം ഉണ്ടോ?',
 cap_en='Ensure proper notice periods and confidentiality terms in employee agreements. Comment STAFF for details. Are these included in your appointment letters?',
 cap_mg='Staff agreementsil krithyamaaya notice periodum confidentialityum ezhuthuk. Kooduthal ariyaan STAFF enn comment cheyyu. Ningalude lettersil ivayellam undo?')
