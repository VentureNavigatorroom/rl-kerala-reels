# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud159', 'student_founder', 'B', 'classroom', 'വരുമാന പരിധി കടന്നാൽ DPIIT പോകുമോ?', [('A', 'wide', 'ആദർശേ, നമ്മുടെ കമ്പനിയുടെ ടേൺഓവർ വലിയ രീതിയിൽ കൂടി.'), ('V', 'V', 'നിമ്മീ, ഇനി DPIIT അംഗീകാരം റദ്ദാകുമോ?'), ('A', 'A', 'ഇല്ല, ഇരുനൂറ് കോടി വരെയാണ് പുതിയ പരിധി.'), ('V', 'wide', 'അതിന് താഴെയാണെങ്കിൽ പ്രശ്നമില്ല.')],
 'പരിധിക്ക് ഉള്ളിലാണെങ്കിൽ\nഅംഗീകാരം നിലനിൽക്കും', topics.CTAS['sui'][1], theme='new',
 cap_ml='ടേൺഓവർ കൂടിയാൽ DPIIT അംഗീകാരം നഷ്ടപ്പെടുമോ? പുതിയ നിയമങ്ങൾ അറിയൂ. വിശദാംശങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Will DPIIT recognition be lost if turnover increases? Know the new rules. Comment for details.',
 cap_mg='Turnover koodiyal DPIIT recognition losss aakumo? New rules ariyoo. Comment for details.')

duo('ud161', 'tech_founder', 'A', 'home', 'ഏത് കമ്പനിക്ക് DPIIT കിട്ടും?', [('A', 'wide', 'അരുണേ, നമ്മൾ പുതിയൊരു കമ്പനി തുടങ്ങുകയല്ലേ.'), ('V', 'V', 'സ്നേഹേ, ഇതിന് DPIIT അംഗീകാരത്തിന് ആരെല്ലാം അർഹരാണ്?'), ('A', 'A', 'പ്രൈവറ്റ് ലിമിറ്റഡ്, എൽഎൽപി കമ്പനികൾക്ക് അർഹതയുണ്ട്.'), ('V', 'wide', 'കൂടാതെ രജിസ്റ്റർ ചെയ്ത പാർട്ണർഷിപ്പിനും കിട്ടും.')],
 'വ്യക്തമായ നിയമങ്ങൾ\nമനസ്സിലാക്കി തുടങ്ങുക', topics.CTAS['sui'][1], theme='crm',
 cap_ml='ഏതൊക്കെ സ്ഥാപനങ്ങൾക്ക് DPIIT അംഗീകാരത്തിന് അർഹതയുണ്ട്? സംശയങ്ങൾ തീർക്കൂ. BENEFITS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Which entities are eligible for DPIIT recognition? Clear your doubts. Comment BENEFITS.',
 cap_mg='Ethanokke entities-nu DPIIT recognition eligible aanu? Clear your doubts. Comment BENEFITS.')

duo('ut162', 'grant_seeker', 'A', 'office', 'പുതിയ സംരംഭത്തിന് DPIIT എങ്ങനെ സഹായം?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ ഉൽപ്പന്നം വിപണിയിൽ എത്തിക്കാൻ തുടങ്ങുകയാണ്.'), ('V', 'V', 'നേഹ, സർക്കാർ ടെൻഡറുകളിൽ പങ്കെടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'തീർച്ചയായും, അംഗീകാരം ഉണ്ടെങ്കിൽ പല ടെൻഡറുകളും എളുപ്പമാണ്.'), ('V', 'wide', 'സ്വയം സാക്ഷ്യപ്പെടുത്തലും സാധ്യമാണ്.')],
 'ഈ കൂട്ടുകാരന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['sui'][1], theme='tip',
 cap_ml='സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വിവരം ഉപകാരപ്പെടും. ഇത് ഉടൻ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='This info will be useful for your friend starting a business. Send this to that friend right away.',
 cap_mg='Business thudangunna your friend-inu ithu useful aakum. Send this reel to your friend now.')

